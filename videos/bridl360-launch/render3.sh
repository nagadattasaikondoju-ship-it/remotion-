#!/usr/bin/env bash
# BRIDL360 portfolio film (v3): original score (score.py) + picture (portfolio.py) in 16:9 and 9:16.
#   DRAFT=1 bash render3.sh [master cut30 cut15]   -> out/preview3/*_preview.mp4 (half resolution, fast)
#   bash render3.sh [edits]                       -> out/deliver3/*_MASTER.mp4 (1920x1080 / 1080x1920) + *_share.mp4
set -euo pipefail; cd "$(dirname "$0")"
EDITS=${*:-master cut30 cut15}; NSEG=${NSEG:-4}
if [ -n "${DRAFT:-}" ]; then OUT=out/preview3; else OUT=out/deliver3; fi; mkdir -p "$OUT"
for E in $EDITS; do
  NAME=$(python3 -c "import portfolio as P; print(P.EDITS['$E'][2])" 2>/dev/null | tail -1)
  LEN=$(python3 -c "import portfolio as P; print(f'{P.fi(P.dur(\"$E\") + .6) / P.FPS:.3f}')" 2>/dev/null | tail -1)
  # music: compose, cut to the film, fade the last 1.2 s, -14 LUFS / -1.5 dBTP (two-pass loudnorm)
  [ -f "out/score_$E.wav" ] || python3.13 score.py "$E"
  FST=$(python3 -c "print(f'{$LEN - 1.2:.3f}')")
  ffmpeg -nostdin -v error -y -i "out/score_$E.wav" -af "atrim=0:$LEN,afade=t=out:st=$FST:d=1.2" -ar 48000 -c:a pcm_f32le "out/v3_${E}_pre.wav"
  J=$(ffmpeg -nostdin -hide_banner -i "out/v3_${E}_pre.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  MI=$(echo "$J" | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
  ffmpeg -nostdin -v error -y -i "out/v3_${E}_pre.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:$MI:linear=true,alimiter=limit=0.84:level=0" -ar 48000 -c:a pcm_s24le "out/v3_${E}_mix.wav"
  for F in 169 916; do
    for i in $(seq 0 $((NSEG-1))); do FMT=$F python3 portfolio.py "$E" "$i" "$NSEG" >/dev/null & done; wait
    printf "file '%s'\n" $(for i in $(seq 0 $((NSEG-1))); do echo "v3_${F}_${E}_$i.mp4"; done) > "out/v3_${F}_${E}_list.txt"
    ffmpeg -nostdin -v error -y -f concat -safe 0 -i "out/v3_${F}_${E}_list.txt" -c copy "out/v3_${F}_${E}_pic.mp4"; rm -f out/v3_${F}_${E}_[0-9].mp4
    R=$([ $F = 169 ] && echo 16x9 || echo 9x16)
    if [ -n "${DRAFT:-}" ]; then
      ffmpeg -nostdin -v error -y -i "out/v3_${F}_${E}_pic.mp4" -i "out/v3_${E}_mix.wav" -map 0:v -map 1:a -c:v libx264 -crf 22 -preset veryfast -pix_fmt yuv420p \
        -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/${NAME}_${R}_preview.mp4"
    else
      ffmpeg -nostdin -v error -y -i "out/v3_${F}_${E}_pic.mp4" -i "out/v3_${E}_mix.wav" -map 0:v -map 1:a -c:v libx264 -crf 12 -preset slow -tune film -pix_fmt yuv420p \
        -c:a aac -b:a 320k -shortest -movflags +faststart "$OUT/${NAME}_${R}_MASTER.mp4"
      ffmpeg -nostdin -v error -y -i "$OUT/${NAME}_${R}_MASTER.mp4" -c:v libx264 -crf 20 -preset slow -maxrate 12M -bufsize 24M -pix_fmt yuv420p \
        -c:a aac -b:a 192k -movflags +faststart "$OUT/${NAME}_${R}_share.mp4"
    fi
  done
  echo "$E done"
done
ls -la "$OUT"
