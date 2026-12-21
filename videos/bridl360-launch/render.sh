#!/usr/bin/env bash
# BRIDL360 launch film v2: picture (launch.py) + the reference's music with its voice removed + 16:9 and 9:16 deliveries.
#   DRAFT=1 bash render.sh [master cut30 cut15]   -> out/preview/*.mp4  (960x540 / 540x960, fast)
#   bash render.sh [edits]                       -> out/deliver/*_MASTER.mp4 (1920x1080 / 1080x1920, high bitrate) + *_share.mp4
set -euo pipefail; cd "$(dirname "$0")"
EDITS=${*:-master cut30 cut15}; NSEG=${NSEG:-4}
if [ -n "${DRAFT:-}" ]; then OUT=out/preview; else OUT=out/deliver; fi; mkdir -p "$OUT"
for E in $EDITS; do
  NAME=$(python3 -c "import edits; print(edits.EDITS['$E']['name'])")
  # picture, in NSEG parallel segments
  for i in $(seq 0 $((NSEG-1))); do python3 launch.py "$E" "$i" "$NSEG" >/dev/null & done; wait
  printf "file '%s'\n" $(for i in $(seq 0 $((NSEG-1))); do echo "${E}_$i.mp4"; done) > "out/${E}_list.txt"
  ffmpeg -nostdin -v error -y -f concat -safe 0 -i "out/${E}_list.txt" -c copy "out/${E}_pic.mp4"
  rm -f out/${E}_[0-9].mp4
  # music: the reference track (voice removed), cut to the edit's map with 40 ms equal-power seams, then -14 LUFS / -1.5 dBTP
  python3 - "$E" <<'PY'
import sys, subprocess, numpy as np, edits
E = edits.EDITS[sys.argv[1]]; SR = 48000
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'out/music_ref_novox.wav', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
m = np.frombuffer(raw, np.float32).reshape(-1, 2)
n = int(E['dur'] * SR); out = np.zeros((n + SR, 2), np.float32); X = int(.04 * SR)
for a, b, at in E['music']:
    pre = X // 2 if (a > 0 and at > 0) else 0
    seg = m[int(a * SR) - pre:int(b * SR) + X // 2].copy()
    if pre: seg[:X] *= np.sin(np.linspace(0, np.pi / 2, X))[:, None]
    elif a > 0: seg[:480] *= np.linspace(0, 1, 480)[:, None]      # a cold start mid-track: 10 ms in
    if b < len(m) / SR - .05: seg[-X:] *= np.cos(np.linspace(0, np.pi / 2, X))[:, None]
    p = int(at * SR) - pre; seg = seg[:len(out) - p]; out[p:p + len(seg)] += seg
out = out[:n]; F = int(.6 * SR); out[-F:] *= np.linspace(1, 0, F)[:, None] ** 2   # the track's own tail, eased to silence
open(f'out/{sys.argv[1]}_music.f32', 'wb').write(out.astype(np.float32).tobytes())
PY
  J=$(ffmpeg -nostdin -hide_banner -f f32le -ar 48000 -ac 2 -i "out/${E}_music.f32" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  MI=$(echo "$J" | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
  ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i "out/${E}_music.f32" -af "loudnorm=I=-14:TP=-1.5:LRA=11:$MI:linear=true,alimiter=limit=0.84:level=0" \
    -ar 48000 -c:a pcm_s24le "out/${E}_mix.wav"
  rm -f "out/${E}_music.f32"
  # deliveries: 16:9, and 9:16 with the landscape film across the middle on black (as in the reference)
  if [ -n "${DRAFT:-}" ]; then
    ffmpeg -nostdin -v error -y -i "out/${E}_pic.mp4" -i "out/${E}_mix.wav" -map 0:v -map 1:a -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p \
      -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT/${NAME}_16x9_preview.mp4"
    ffmpeg -nostdin -v error -y -i "out/${E}_pic.mp4" -i "out/${E}_mix.wav" -map 0:v -map 1:a -vf "scale=540:304:flags=lanczos,pad=540:960:0:328:black" \
      -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT/${NAME}_9x16_preview.mp4"
  else
    ffmpeg -nostdin -v error -y -i "out/${E}_pic.mp4" -i "out/${E}_mix.wav" -map 0:v -map 1:a -c:v libx264 -crf 12 -preset slow -tune film -pix_fmt yuv420p \
      -c:a aac -b:a 320k -shortest -movflags +faststart "$OUT/${NAME}_16x9_MASTER.mp4"
    ffmpeg -nostdin -v error -y -i "out/${E}_pic.mp4" -i "out/${E}_mix.wav" -map 0:v -map 1:a -vf "scale=1080:608:flags=lanczos,pad=1080:1920:0:656:black" \
      -c:v libx264 -crf 12 -preset slow -tune film -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart "$OUT/${NAME}_9x16_MASTER.mp4"
    for R in 16x9 9x16; do
      ffmpeg -nostdin -v error -y -i "$OUT/${NAME}_${R}_MASTER.mp4" -c:v libx264 -crf 20 -preset slow -maxrate 12M -bufsize 24M -pix_fmt yuv420p \
        -c:a aac -b:a 192k -movflags +faststart "$OUT/${NAME}_${R}_share.mp4"
    done
  fi
  echo "$E done"
done
ls -la "$OUT"
