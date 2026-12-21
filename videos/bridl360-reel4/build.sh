#!/usr/bin/env bash
# BRIDL360 reel 4: picture (build.py) + sound (make_audio.py + house SFX pipeline) -> PREVIEW / MASTER / share.
#   DRAFT=1 bash build.sh      quick 1080 preview
#   bash build.sh final        full-quality 1080x1920 final (H.264 High, CRF 16, Rec.709, AAC 48 kHz)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); cd "$HERE"
N=BRIDL360_Reel4_ThisOrThat_PropertyEdition
export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json
export GRADED_DIR=${GRADED_DIR:-out/graded5}   # natural-light grade (grade5.py)
P=${PICTURE:-build2.py}   # version 2 (REF2 layout) is the current reel; build.py = version 1
if [ -n "${SKIP_PIC:-}" ]; then :; elif [ "${1:-}" = final ]; then python3 $P; else DRAFT=${DRAFT:-1} python3 $P; fi
python3 make_audio.py
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/pic.mp4)
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/bed.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest out/pic_bed.mov
SFX=$REPO/.claude/skills/real-sfx; W=$HERE/out/sfxwork; mkdir -p "$W/work" "$W/result"
(cd "$SFX" && python3 -I scripts/from_cues.py "$HERE/sfx_cues.json" --video "$HERE/out/pic_bed.mov" --out "$W/work/cues.json" --ui library --kind pop=slices:10 --one-source pop \
 && python3 -I scripts/mix.py "$W/work/cues.json" --out "$W/result/r4.mp4" --base-audio "$HERE/out/bed.wav" --sfx-trim-db ${SFX_TRIM:-4}) 2>&1 \
 | grep -v -E "distutils|Traceback|frozen|_distutils_hack|Remainder|^\s*$" | tail -6
(cd "$SFX" && python3 -I scripts/critique.py "$W/result/r4_resolved_cues.json" "$W/result/r4_sfx_track.wav" > "$W/result/critique.txt" 2>/dev/null) || true
grep -E "^\| (sync|hierarchy|headroom|balance|pacing)" "$W/result/critique.txt" || true
ffmpeg -nostdin -v error -y -i out/bed.wav -i "$W/result/r4_sfx_track.wav" -filter_complex "[1:a]apad=whole_dur=$D[s];[0:a][s]amix=inputs=2:normalize=0:duration=first" -c:a pcm_f32le out/mix.wav
J=$(ffmpeg -nostdin -hide_banner -i out/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -nostdin -v error -y -i out/mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le out/mix_master.wav
V="-map 0:v -map 1:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -movflags +faststart -shortest"
if [ "${1:-}" = final ]; then
  ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/mix_master.wav $V -c:v libx264 -profile:v high -preset slow -crf 16 -maxrate 25M -bufsize 50M -tune film -c:a aac -b:a 320k -ar 48000 out/${N}_FINAL_1080.mp4
else
  ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/mix_master.wav $V -c:v libx264 -preset veryfast -crf 22 -c:a aac -b:a 192k out/${N}_PREVIEW.mp4
fi
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
ffmpeg -nostdin -hide_banner -i out/mix_master.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
