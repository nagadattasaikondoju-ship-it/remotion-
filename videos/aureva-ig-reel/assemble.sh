#!/usr/bin/env bash
# Aureva Health ep. 04 (remake) — hook (MVI_0706: hand on chin, thinking, then reaches for the laptop; 143 frames = 2.383 s, ends on the beat drop)
# + profile build (462 frames) → 10.08 s, 1080×1920, 60 fps.
# Audio: real SFX (Openverse → Real SFX → Earshot) on the build steps, two-pass loudnorm −14 LUFS.
# The series song ("DANCE…", Slayyyter, 113 BPM) came from the user's ep. 01 reference recording, which isn't in this container:
# set REF=<that recording> to also write the with-song MASTER/share (song from SONG_IN). Without it: SFX-only copies, for posting
# with Instagram's "Use audio" on the reference reel (the series' posting route anyway, so the song stays licensed).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); cd "$HERE"
SRC="${SRC:-$REPO/videos/oneloop-redesign-reel/broll/MVI_0706.MP4}"   # One Loop B-roll (Drive), shot sideways → transpose=2
REF="${REF:-}"
HOOK_IN=2.00      # hand on chin, thinking → hand drops and reaches for the laptop on the cut (the redesign reel used this clip whole, behind grids)
SONG_IN=3.73
N=Aureva_IfIHandledYourHealthcareBrand_ep04_1080x1920_60fps
export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json
[ -f out/caption.png ] && [ -f out/ui/f_00461.png ] || { node render.mjs caption; node render.mjs ui; }

ffmpeg -nostdin -v error -y -ss $HOOK_IN -i "$SRC" -i out/caption.png -framerate 60 -i out/ui/f_%05d.png -filter_complex "
  [0:v]transpose=2,scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.08:gamma=0.97,fps=60,trim=end_frame=143,setpts=PTS-STARTPTS,format=rgba[h];
  [h][1:v]overlay=format=auto[hc];
  [2:v]fps=60,setpts=PTS-STARTPTS,format=rgba[u];
  [hc][u]concat=n=2:v=1:a=0,format=yuv420p[v]" -map "[v]" \
  -c:v libx264 -preset slow -crf 8 -tune film -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 60 -movflags +faststart out/video.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/video.mp4)
EP03="${EP03:-$REPO/videos/mindly-site-reel/out/song.wav}"   # the ep. 03 soundtrack (song + its pops and chime), extended for Mindly
if [ -n "$REF" ]; then
  ffmpeg -nostdin -v error -y -ss $SONG_IN -t "$D" -i "$REF" -vn -ac 2 -ar 48000 -af "afade=t=out:st=$(python3 -c "print(round($D-0.12,3))"):d=0.12" out/song.wav
elif [ -f "$EP03" ]; then
  # Mindly's song.wav = ep. 03's audio [0, 8.724) + a 6-beat repeat [5.538, 8.724) + ep. 03 from 8.724 (two 6 ms crossfades),
  # so ep. 03's t ≥ 8.724 sits 3.174 s later in it. Undo the repeat → ep. 03's own 10.08 s: "DANCE…" with its pops and chime
  # already on the same 2-beat steps as this reel (same cue times), so no SFX are added on top of it.
  ffmpeg -nostdin -v error -y -i "$EP03" -filter_complex "[0:a]atrim=0:8.724,asetpts=PTS-STARTPTS[a];[0:a]atrim=11.898,asetpts=PTS-STARTPTS[c];[a][c]acrossfade=d=0.006:c1=tri:c2=tri,aresample=48000,apad,atrim=0:$D[o]" -map "[o]" -ac 2 -c:a pcm_f32le out/song.wav
  SONG_HAS_SFX=1
else
  ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t "$D" -c:a pcm_s16le out/song.wav   # silent base: SFX only
fi
ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/song.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest out/video_song.mov

# Real SFX: the film's own cue list → Earshot-picked real recordings, placed on the frame
SFX=$REPO/.claude/skills/real-sfx; W=$HERE/out/sfxwork; mkdir -p "$W/work" "$W/result" out/stems
(cd "$SFX" && python3 -I scripts/from_cues.py "$HERE/sfx_cues.json" --video "$HERE/out/video_song.mov" --out "$W/work/cues.json" \
   --ui library --map "$HERE/sfx_map.json" --kind pop=slices:10 --one-source pop \
 && python3 -I scripts/mix.py "$W/work/cues.json" --out "$W/result/aureva_sfx.mp4" --base-audio "$HERE/out/song.wav" --sfx-trim-db 0)
(cd "$SFX" && python3 -I scripts/critique.py "$W/result/aureva_sfx_resolved_cues.json" "$W/result/aureva_sfx_sfx_track.wav" > "$W/result/critique.txt") || true; head -16 "$W/result/critique.txt"
cp "$W/result/aureva_sfx_sfx_track.wav" out/stems/sfx.wav
cp "$W/result/aureva_sfx_resolved_cues.json" "$W/result/aureva_sfx_cue_report.md" out/stems/ 2>/dev/null || true

norm() {  # two-pass loudnorm −14 LUFS / TP −1.2 (ffmpeg 6.1)
  local J; J=$(ffmpeg -nostdin -hide_banner -i "$1" -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])" 2>/dev/null; }
  ffmpeg -nostdin -v error -y -i "$1" -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le "$2"
}
V="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 60 -movflags +faststart -shortest"
# SFX-only (no song): for posting with Instagram's "Use audio" on the reference reel. SFX alone sits at the series' level
# under the song (+9 dB, so peaks land ≈ −6.7 dBTP, the textures level): it's punctuation, not a bed, so it is not loudnormed up to −14 LUFS.
ffmpeg -nostdin -v error -y -i out/stems/sfx.wav -af "volume=9dB,aresample=48000,apad=whole_dur=$D,atrim=0:$D" -c:a pcm_s24le out/sfx_only.wav
ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/sfx_only.wav $V -crf 8 -tune film -c:a aac -b:a 320k out/${N}_MASTER_SFX-only-no-song.mp4
ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/sfx_only.wav $V -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_share_SFX-only-no-song.mp4
if [ -n "${SONG_HAS_SFX:-}" ]; then
  norm out/song.wav out/mix_master.wav
  ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/mix_master.wav $V -crf 8 -tune film -c:a aac -b:a 320k out/${N}_MASTER.mp4
  ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/mix_master.wav $V -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_share.mp4
elif [ -n "$REF" ]; then
  ffmpeg -nostdin -v error -y -i out/song.wav -i out/stems/sfx.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0:duration=first" -c:a pcm_f32le out/mix.wav
  norm out/mix.wav out/mix_master.wav
  ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/mix_master.wav $V -crf 8 -tune film -c:a aac -b:a 320k out/${N}_MASTER.mp4
  ffmpeg -nostdin -v error -y -i out/video.mp4 -i out/mix_master.wav $V -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_share.mp4
fi
for f in out/${N}_*.mp4; do echo "$f"; ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,r_frame_rate,width,height:format=duration,bit_rate,size -of csv=p=0 "$f"; done
