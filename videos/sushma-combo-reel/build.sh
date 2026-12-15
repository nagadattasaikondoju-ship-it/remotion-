#!/usr/bin/env bash
# Dr. Sri Sushma clinic reel on the user's two references (see build.py for the edit and BREAKDOWN.md for the analysis).
#   python3 build.py   (the edit, 0-23.62 s; v2 = 30 s)   then   bash build.sh   (card, music, card sounds, MASTER + share)
# Music: the main reference's own track, from its first frame (recording 0.63 s) for the reel's full 22.37 s; it ends by
# itself at 20.6 s under the card, as in the reference. Card: the same clinic end card as every Dr. Sushma reel, with its
# usual three sounds (whoosh, logo pop, chime; real recordings, house library ids 56/65/61, placed by real-sfx).
set -euo pipefail; cd "$(dirname "$0")"; REPO=$(cd ../.. && pwd); NP=$(npm root -g)
FPS=30; D=7.12; TC=27.23; DUR=30.0; CARD=$(python3 -c "print(round($DUR-$TC,3))"); N=DrSushma_ClinicTour_BentoReel_30s_1080x1920_30fps
[ -f out/picture.mp4 ] || python3 build.py
# end card over the edit's last frame
ffmpeg -nostdin -v error -y -sseof -0.04 -i out/picture.mp4 -frames:v 1 -update 1 endcard/out/last_frame.png
(cd endcard && FPS=$FPS CARD_DUR=$CARD NODE_PATH=$NP node render.cjs | tail -1)
ffmpeg -nostdin -v error -y -i out/picture.mp4 -i endcard/out/card.mp4 -filter_complex "[0:v]format=yuv444p,setpts=PTS-STARTPTS[a];[1:v]fps=$FPS,setpts=PTS-STARTPTS,format=yuv444p[b];[a][b]concat=n=2:v=1:a=0" \
  -c:v libx264 -crf 4 -preset slow -pix_fmt yuv444p out/full.mp4
# music (v2, 30 s): the reference's track with its 4-bar section from the drop (3.685 s) to the lift (10.805 s) played twice.
# Both points are the same kind of hit after the same build (-34 dB into -14 dB), so the seam reads as the song going round
# once more; cut 8 ms before each transient, 4 ms crossfade. Then the track runs to its natural end, silent under the card.
ffmpeg -nostdin -v error -y -i ref/main.mp4 -filter_complex \
  "[0:a]asplit[x][y];[x]atrim=0.63:$(python3 -c "print(0.63+10.8053-0.008)"),asetpts=PTS-STARTPTS[p];[y]atrim=$(python3 -c "print(0.63+3.6853-0.008)"):$(python3 -c "print(0.63+22.367)"),asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.004:c1=tri:c2=tri,apad,atrim=0:$DUR,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -ac 2 out/music.wav
# card sounds through the house pipeline (real-sfx from_cues + mix + critique), then under the music at house levels
W=$PWD/out/sfx; mkdir -p $W/work $W/result; cp ../sushma-resolution-reel/sfx_map.json $W/map.json
python3 -c "import json; t=$TC; json.dump([{'t':round(t+.02,3),'type':'whoosh','g':.45,'note':'the clinic card pops up'},{'t':round(t+.32,3),'type':'pop','g':.5,'note':'the logo lands'},{'t':round(t+1.12,3),'type':'chime','g':.45,'note':'BOOK AN APPOINTMENT lands'}],open('$W/cues.json','w'),indent=1)"
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t $DUR -c:a pcm_f32le $W/silence.wav
ffmpeg -nostdin -v error -y -i out/full.mp4 -i $W/silence.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $W/_a.mov
(cd $REPO/.claude/skills/real-sfx && export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json \
  && python3 -I scripts/from_cues.py $W/cues.json --video $W/_a.mov --out $W/work/cues.json --ui library --map $W/map.json \
  && python3 -I scripts/mix.py $W/work/cues.json --out $W/result/mix.mp4 --base-audio $W/silence.wav \
  && { python3 -I scripts/critique.py $W/result/mix_resolved_cues.json $W/result/mix_sfx_track.wav > $W/result/critique.txt || true; }) 2>&1 \
  | grep -v -E "distutils|_distutils_hack|frozen site|addpackage|Remainder|Traceback|File \"<|ModuleNotFound|^\s*$" | tail -1
ffmpeg -nostdin -v error -y -i out/music.wav -i $W/result/mix_sfx_track.wav -filter_complex \
  "[0:a]aresample=48000,apad,atrim=0:$DUR[m];[1:a]aresample=48000,apad,atrim=0:$DUR,volume=9dB,volume=-5.5dB:enable='lt(t,$TC+0.30)',volume=4.5dB:enable='gte(t,$TC+0.30)'[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0" \
  -ar 48000 -ac 2 -c:a pcm_s24le out/mix.wav
# quick preview first (user's rule for revisions): PREVIEW=1 stops here
if [ "${PREVIEW:-0}" = 1 ]; then ffmpeg -nostdin -v error -y -i out/full.mp4 -i out/mix.wav -map 0:v -map 1:a -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 24 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -t $DUR out/${N}_PREVIEW.mp4; ls -la out/${N}_PREVIEW.mp4; exit 0; fi
# deliver: top-quality master + share copy
O="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r $FPS -movflags +faststart -t $DUR"
ffmpeg -nostdin -v error -y -i out/full.mp4 -i out/mix.wav $O -crf 6 -c:a aac -b:a 320k out/${N}_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/full.mp4 -i out/mix.wav $O -crf 16 -maxrate 16M -bufsize 32M -c:a aac -b:a 256k out/${N}_share.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames:format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done
ffmpeg -nostdin -hide_banner -i out/${N}_share.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '; echo
