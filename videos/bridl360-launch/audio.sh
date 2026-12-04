#!/usr/bin/env bash
# Sound for the BRIDL360 launch film: music edit + voiceover + real-recording SFX (house pipeline: real-sfx places, earshot checks).
#   bash audio.sh  -> out/mix.wav (48 kHz, 24-bit, about -14 LUFS / -1 dBTP)
set -euo pipefail; cd "$(dirname "$0")"; REPO=$(cd ../.. && pwd)
DUR=75.0; HERE=$PWD
python3 vo_build.py >/dev/null
# music: "Rise Of The Early Dawn" (antonioraymond71, CC0): src 0-48.03 then 75.05-end, 0.4 s crossfade on the stab
M=$(python3 -c "import timeline as T; print(T.MUSIC)")
ffmpeg -nostdin -v error -y -i "$M" -filter_complex "[0:a]asplit[a][b];[a]atrim=0:48.23,asetpts=PTS-STARTPTS[p];[b]atrim=74.85,asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.4:c1=tri:c2=tri,apad,atrim=0:$DUR,afade=t=out:st=$(python3 -c "print($DUR-2.5)"):d=2.5" -ar 48000 -ac 2 out/music.wav
# sfx through real-sfx (from_cues -> mix -> critique)
W=$PWD/out/sfx; mkdir -p $W/work $W/result; cp sfx_map.json $W/map.json
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t $DUR -c:a pcm_f32le $W/silence.wav
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i $W/silence.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $W/_a.mov
(cd $REPO/.claude/skills/real-sfx && export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json \
  && python3 -I scripts/from_cues.py $HERE/sfx_cues.json --video $W/_a.mov --out $W/work/cues.json --ui library --map $W/map.json \
  && python3 -I scripts/mix.py $W/work/cues.json --out $W/result/mix.mp4 --base-audio $W/silence.wav \
  && { python3 -I scripts/critique.py $W/result/mix_resolved_cues.json $W/result/mix_sfx_track.wav > $W/result/critique.txt || true; }) 2>&1 \
  | grep -v -E "distutils|_distutils_hack|frozen site|addpackage|Remainder|Traceback|File \"<|ModuleNotFound|^\s*$" | tail -2
# mix: music ducked under the voice (sidechain), voice on top, sfx at house levels
ffmpeg -nostdin -v error -y -i out/music.wav -i out/vo.wav -i $W/result/mix_sfx_track.wav -filter_complex \
  "[0:a]aresample=48000,loudnorm=I=-19:TP=-3:LRA=11,volume=1.0[m];[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit[v][sc];\
   [m][sc]sidechaincompress=threshold=0.035:ratio=5:attack=40:release=420:makeup=1[md];\
   [2:a]aresample=48000,volume=6dB[s];[md][v][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=0" \
  -ar 48000 -ac 2 -c:a pcm_s24le out/mix.wav
ffmpeg -nostdin -hide_banner -i out/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '; echo
