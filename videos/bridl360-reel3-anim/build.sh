#!/usr/bin/env bash
# BRIDL360 Reel 3 animated: picture (Remotion) + sound (make_audio.py + house SFX pipeline: real-sfx -> earshot critique).
#   bash build.sh preview     540x960 picture, fast encode (for approval)
#   bash build.sh final       1080x1920 master (H.264 High CRF 16, AAC 320k) + Instagram copy (<=12 Mbps) + phone preview (<30 MB)
#   SKIP_PIC=1 bash build.sh ...   reuse the last picture render
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); cd "$HERE"
MODE=${1:-preview}; N=BRIDL360_Reel3_Animated
export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json
CHROME=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
PIC=out/pic_$MODE.mp4
if [ -z "${SKIP_PIC:-}" ]; then
  if [ "$MODE" = final ]; then R="--scale=1 --codec=h264 --crf=12 --x264-preset=slow"; else R="--scale=0.5 --codec=h264 --crf=26"; fi
  (cd remotion && npx remotion render src/index.ts Reel3Anim ../$PIC $R --muted --concurrency=${CONC:-4} --gl=angle --browser-executable=$CHROME --log=error)
fi
rm -rf /tmp/remotion-webpack-bundle-* 2>/dev/null || true   # render leftovers copy public/ (clips) into /tmp
python3 make_audio.py
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $PIC)
ffmpeg -nostdin -v error -y -i $PIC -i out/bed.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest out/pic_bed.mov
SFX=$REPO/.claude/skills/real-sfx; W=$HERE/out/sfxwork; mkdir -p "$W/work" "$W/result"
(cd "$SFX" && python3 -I scripts/from_cues.py "$HERE/sfx_cues.json" --video "$HERE/out/pic_bed.mov" --out "$W/work/cues.json" --ui library --map "$HERE/sfx_map.json" \
 && python3 -I scripts/mix.py "$W/work/cues.json" --out "$W/result/r3.mp4" --base-audio "$HERE/out/bed.wav" --sfx-trim-db ${SFX_TRIM:-4}) 2>&1 \
 | grep -v -E "distutils|Traceback|frozen|_distutils_hack|Remainder|^\s*$" | tail -8
(cd "$SFX" && python3 -I scripts/critique.py "$W/result/r3_resolved_cues.json" "$W/result/r3_sfx_track.wav" > "$W/result/critique.txt" 2>/dev/null) || true
grep -E "^\| (sync|hierarchy|headroom|balance|pacing)" "$W/result/critique.txt" || true
ffmpeg -nostdin -v error -y -i out/bed.wav -i "$W/result/r3_sfx_track.wav" -filter_complex "[1:a]apad=whole_dur=$D[s];[0:a][s]amix=inputs=2:normalize=0:duration=first" -c:a pcm_f32le out/mix.wav
J=$(ffmpeg -nostdin -hide_banner -i out/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -nostdin -v error -y -i out/mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le out/mix_master.wav
V="-map 0:v -map 1:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -movflags +faststart -shortest"
if [ "$MODE" = final ]; then
  ffmpeg -nostdin -v error -y -i $PIC -i out/mix_master.wav $V -c:v libx264 -profile:v high -preset slow -crf 16 -tune film -c:a aac -b:a 320k -ar 48000 out/${N}_MASTER_1080x1920.mp4
  ffmpeg -nostdin -v error -y -i $PIC -i out/mix_master.wav $V -c:v libx264 -profile:v high -preset slow -crf 18 -maxrate 11M -bufsize 22M -c:a aac -b:a 256k -ar 48000 out/${N}_INSTAGRAM.mp4
  ffmpeg -nostdin -v error -y -i $PIC -i out/mix_master.wav $V -c:v libx264 -profile:v high -preset slow -b:v 3.6M -maxrate 4.5M -bufsize 9M -c:a aac -b:a 160k -ar 48000 out/${N}_phone.mp4
else
  ffmpeg -nostdin -v error -y -i $PIC -i out/mix_master.wav $V -c:v libx264 -preset veryfast -crf 24 -c:a aac -b:a 160k out/${N}_PREVIEW.mp4
fi
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
ffmpeg -nostdin -hide_banner -i out/mix_master.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
