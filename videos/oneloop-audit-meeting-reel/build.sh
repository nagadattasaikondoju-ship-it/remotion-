#!/usr/bin/env bash
# One Loop "Not us." client-meeting reel: picture (build.py) + sound → MASTER / share (+ SFX-only copies for Instagram "Use audio").
# Song: "DANCE…" (Slayyyter), the "if I handled…" series song, as heard in ep. 03 (its pops sit on every 2-beat step = this reel's cuts).
# The only copy on hand is ../mindly-site-reel/out/song.wav (local): ep. 03 with 6 beats repeated; undone here as in ../corvayu-ig-reel.
# The clips' own sound (meeting talk) is muted.  DRAFT=1 bash build.sh → quick preview.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); cd "$HERE"
N=OneLoop_NotUs_AuditMeeting_1080x1920_60fps
EP03="${EP03:-$REPO/videos/mindly-site-reel/out/song.wav}"
export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json
python3 build.py ${DRAFT:+--draft}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/pic.mp4)
ffmpeg -nostdin -v error -y -i "$EP03" -filter_complex "[0:a]atrim=0:8.724,asetpts=PTS-STARTPTS[a];[0:a]atrim=11.898,asetpts=PTS-STARTPTS[c];[a][c]acrossfade=d=0.006:c1=tri:c2=tri,aresample=48000,apad,atrim=0:$D[o]" -map "[o]" -ac 2 -c:a pcm_f32le out/song.wav
norm() {  # two-pass loudnorm −14 LUFS / TP −1.2
  local J; J=$(ffmpeg -nostdin -hide_banner -i "$1" -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])" 2>/dev/null; }
  ffmpeg -nostdin -v error -y -i "$1" -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le "$2"
}
norm out/song.wav out/mix_master.wav
V="-map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 60 -movflags +faststart -shortest"
if [ -n "${DRAFT:-}" ]; then
  ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/mix_master.wav $V -preset veryfast -crf 24 -vf scale=720:1280 -c:a aac -b:a 192k out/${N}_PREVIEW.mp4; exit 0
fi
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/mix_master.wav $V -preset slow -crf 10 -tune film -c:a aac -b:a 320k out/${N}_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/mix_master.wav $V -preset slow -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_share.mp4

# SFX-only copy (no song), for posting with Instagram's "Use audio": real CC0 recordings via the sound pipeline
SFX=$REPO/.claude/skills/real-sfx; W=$HERE/out/sfxwork; mkdir -p "$W/work" "$W/result"
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t "$D" -c:a pcm_s16le out/silence.wav
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/silence.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest out/pic_a.mov
(cd "$SFX" && python3 -I scripts/from_cues.py "$HERE/sfx_cues.json" --video "$HERE/out/pic_a.mov" --out "$W/work/cues.json" \
   --ui library --map "$HERE/sfx_map.json" --kind pop=slices:10 --one-source pop \
 && python3 -I scripts/mix.py "$W/work/cues.json" --out "$W/result/notus_sfx.mp4" --base-audio "$HERE/out/silence.wav" --sfx-trim-db 0) 2>&1 | grep -v -E "distutils|Traceback|frozen|_distutils_hack|Remainder|^\s*$" | tail -4
ffmpeg -nostdin -v error -y -i "$W/result/notus_sfx_sfx_track.wav" -af "volume=9dB,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le out/sfx_only.wav
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/sfx_only.wav $V -preset slow -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_share_SFX-only-no-song.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
ffmpeg -nostdin -hide_banner -i out/${N}_share.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
