#!/usr/bin/env bash
# Dr. Sri Sushma showcase trio: card, music, card sounds and delivery for one reel (see build.py for the edits, BREAKDOWN.md for the analysis).
#   python3 build.py A && bash build.sh A          full quality (MASTER + share)
#   DRAFT=1 python3 build.py A && PREVIEW=1 bash build.sh A    quick 720p preview first (user's rule for revisions)
# Music: each reference's own track (C: ref 3 with 10 bars, 25.67 -> 45.67 s, taken out at a bar line; both seam points are the
# same hit at the same level). It may be muted on Instagram as it's someone else's audio: swap it in the app if so.
# Card: the same clinic end card as every Dr. Sushma reel, with its usual three sounds (whoosh, logo pop, chime; real recordings,
# house library ids 56/65/61, placed by real-sfx).
set -euo pipefail; cd "$(dirname "$0")"; REPO=$(cd ../.. && pwd); NP=$(npm root -g); FPS=30; R=$1
case $R in
  A) REF=r1; TC=17.77; DUR=20.6;  NAME=DrSushma_ClinicTour_Calm;      MF="atrim=0:$DUR" ;;
  B) REF=r2; TC=15.74; DUR=19.2;  NAME=DrSushma_ClinicTour_Warm;      MF="atrim=0:$DUR" ;;
  C) REF=r3; TC=31.60; DUR=35.35; NAME=DrSushma_ClinicTour_Cinematic; MF="SEAM" ;;
esac
N=${NAME}_1080x1920_30fps; CARD=$(python3 -c "print(round($DUR-$TC,3))")
[ -f out/${R}_picture.mp4 ] || python3 build.py $R
EC=out/endcard_$R; rm -rf "${EC:?}"; cp -r endcard $EC; mkdir -p $EC/out   # a copy per reel, so reels can render in parallel
ffmpeg -nostdin -v error -y -sseof -0.04 -i out/${R}_picture.mp4 -frames:v 1 -update 1 $EC/out/last_frame.png
(cd $EC && FPS=$FPS CARD_DUR=$CARD NODE_PATH=$NP node render.cjs | tail -1)
ffmpeg -nostdin -v error -y -i out/${R}_picture.mp4 -i $EC/out/card.mp4 -filter_complex "[0:v]scale=1080:1920:flags=lanczos,format=yuv444p,setpts=PTS-STARTPTS[a];[1:v]fps=$FPS,setpts=PTS-STARTPTS,format=yuv444p[b];[a][b]concat=n=2:v=1:a=0" \
  -c:v libx264 -crf 4 -preset ${PRESET:-slow} -pix_fmt yuv444p out/${R}_full.mp4
if [ "$MF" = SEAM ]; then
  ffmpeg -nostdin -v error -y -i ref/$REF.mp4 -filter_complex "[0:a]asplit[x][y];[x]atrim=0:25.6613,asetpts=PTS-STARTPTS[p];[y]atrim=45.6613,asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.004:c1=tri:c2=tri,apad,atrim=0:$DUR,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/${R}_music.wav
else
  ffmpeg -nostdin -v error -y -i ref/$REF.mp4 -vn -af "$MF,apad,atrim=0:$DUR,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/${R}_music.wav
fi
# card sounds through the house pipeline (real-sfx from_cues + mix + critique), then under the music at house levels
W=$PWD/out/sfx_$R; mkdir -p $W/work $W/result; cp ../sushma-resolution-reel/sfx_map.json $W/map.json
python3 -c "import json; t=$TC; json.dump([{'t':round(t+.02,3),'type':'whoosh','g':.45,'note':'the clinic card pops up'},{'t':round(t+.32,3),'type':'pop','g':.5,'note':'the logo lands'},{'t':round(t+1.12,3),'type':'chime','g':.45,'note':'BOOK AN APPOINTMENT lands'}],open('$W/cues.json','w'),indent=1)"
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t $DUR -c:a pcm_f32le $W/silence.wav
ffmpeg -nostdin -v error -y -i out/${R}_full.mp4 -i $W/silence.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $W/_a.mov
(cd $REPO/.claude/skills/real-sfx && export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json \
  && python3 -I scripts/from_cues.py $W/cues.json --video $W/_a.mov --out $W/work/cues.json --ui library --map $W/map.json \
  && python3 -I scripts/mix.py $W/work/cues.json --out $W/result/mix.mp4 --base-audio $W/silence.wav \
  && { python3 -I scripts/critique.py $W/result/mix_resolved_cues.json $W/result/mix_sfx_track.wav > $W/result/critique.txt || true; }) 2>&1 \
  | grep -v -E "distutils|_distutils_hack|frozen site|addpackage|Remainder|Traceback|File \"<|ModuleNotFound|^\s*$" | tail -1
ffmpeg -nostdin -v error -y -i out/${R}_music.wav -i $W/result/mix_sfx_track.wav -filter_complex \
  "[0:a]aresample=48000,apad,atrim=0:$DUR[m];[1:a]aresample=48000,apad,atrim=0:$DUR,volume=9dB,volume=-5.5dB:enable='lt(t,$TC+0.30)',volume=4.5dB:enable='gte(t,$TC+0.30)'[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0" \
  -ar 48000 -ac 2 -c:a pcm_s24le out/${R}_mix.wav
if [ "${PREVIEW:-0}" = 1 ]; then
  ffmpeg -nostdin -v error -y -i out/${R}_full.mp4 -i out/${R}_mix.wav -map 0:v -map 1:a -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 24 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -t $DUR out/${N}_PREVIEW.mp4
  echo "out/${N}_PREVIEW.mp4"; exit 0; fi
O="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r $FPS -movflags +faststart -t $DUR"
ffmpeg -nostdin -v error -y -i out/${R}_full.mp4 -i out/${R}_mix.wav $O -crf ${MCRF:-6} -c:a aac -b:a 320k out/${N}_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/${R}_full.mp4 -i out/${R}_mix.wav $O -crf 16 -maxrate 16M -bufsize 32M -c:a aac -b:a 256k out/${N}_share.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames:format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done
ffmpeg -nostdin -hide_banner -i out/${N}_share.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '; echo
