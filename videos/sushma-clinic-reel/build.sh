#!/usr/bin/env bash
# Dr. Sri Sushma clinic reel: the reference's 7-shot "lights-on" edit, cut on its exact frames, rebuilt with the clinic's own
# footage (Drive folder 1ymYrREx6de8sIKTpBL7RMyC9I-aWlX33, shot sideways -> transpose=2), the reference's music, and the clinic
# end card used in every Dr. Sushma reel (endcard/, unchanged from sushma-resolution-reel).
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p out
F=footage; FPS=30; CARD=4.0; T_CARD=9.567
# low-key grade for the "before the lights" shots: crushed blacks, cool teal shadows, vignette (strength per shot)
dark() { echo "eq=brightness=$1:contrast=1.35:gamma=$2:saturation=0.85,colorbalance=rs=-0.06:gs=0.02:bs=0.10:rm=-0.04:bm=0.05,vignette=angle=PI/3.2"; }
# clip in-point duration grade
SHOTS=(
  "1003 0.86 3.833 $(dark -0.16 0.66)"   # v2: the glove touches the handpieces on the piano notes (0.14, 1.14, ~3.0 s)
  "1006 2.60 1.100 $(dark -0.02 0.90)"
  "0996 0.55 0.567 $(dark -0.16 0.70)"
  "0980 1.00 0.600 $(dark -0.14 0.72)"
  "0997 2.12 0.767 $(dark -0.08 0.85)"
  "1002 4.40 1.033 $(dark -0.12 0.75)"
  "0991 3.90 1.667 eq=contrast=1.08:saturation=1.05:gamma=0.98,colorbalance=rh=0.03:bh=-0.02,format=gbrp,geq=r=r(X\\,Y)*clip((Y-260)/560\\,0.04\\,1):g=g(X\\,Y)*clip((Y-260)/560\\,0.04\\,1):b=b(X\\,Y)*clip((Y-260)/560\\,0.04\\,1),format=yuv420p,vignette=angle=PI/3.6"   # v3: the lamp light glides up the empty chair onto the headrest ("your chair is ready"), 1.6x; the top fades to black so the counter (laptop) disappears
)
i=0; : > out/list.txt
for s in "${SHOTS[@]}"; do set -- $s; c=$1 a=$2 d=$3; shift 3; g="$*"
  # 9:16 from the upright 1080x1920 frame, slow 4% push like the reference's drifting camera
  Z=1; X='(iw-1080)/2'; Y='(ih-1920)/2'
  [ $c = 1003 ] && { Z=1.12; X='iw-1080'; Y='ih-1920'; }   # 1003: push in from the bottom-right so the screen in the top-left corner stays out
  SP=1; [ $c = 0991 ] && { SP=1.6; Z=1.08; Y='ih-1920'; }   # 0991: sped up so the light reaches the headrest as the card comes in; pushed in from the bottom so the counter (and its laptop) leaves the frame
  ffmpeg -nostdin -v error -y -ss $a -i $F/MVI_$c.MP4 -an -vf "setpts=PTS/$SP,transpose=2,fps=$FPS,trim=duration=$d,setpts=PTS-STARTPTS,$g,scale=w='1080*$Z*(1+0.04*t/$d)':h='1920*$Z*(1+0.04*t/$d)':eval=frame,crop=1080:1920:$X:$Y,setsar=1" \
    -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p out/s$i.mp4
  echo "file 's$i.mp4'" >> out/list.txt; i=$((i+1)); done
ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/list.txt -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p -r $FPS out/edit.mp4
# end card over the edit's last frame (same card.html as the other Dr. Sushma reels)
ffmpeg -nostdin -v error -y -sseof -0.04 -i out/edit.mp4 -frames:v 1 -update 1 endcard/out/last_frame.png
(cd endcard && FPS=$FPS CARD_DUR=$CARD NODE_PATH=$(npm root -g) node render.cjs | tail -1)
ffmpeg -nostdin -v error -y -i out/edit.mp4 -i endcard/out/card.mp4 -filter_complex "[0:v]trim=0:$T_CARD,setpts=PTS-STARTPTS,fps=$FPS[a];[1:v]fps=$FPS,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 10 -preset slow -r $FPS out/picture.mp4
# music: the reference's own track, then its opening phrase again under the card (acrossfade), fading out
END=$(python3 -c "print(round($T_CARD+$CARD,3))")
ffmpeg -nostdin -v error -y -i ref/reference.mp4 -i ref/reference.mp4 -filter_complex \
 "[0:a]atrim=0:10.0,asetpts=PTS-STARTPTS[a];[1:a]atrim=0.08:5.0,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.45:c1=tri:c2=tri,atrim=0:$END,afade=t=out:st=$(python3 -c "print($END-1.4)"):d=1.4,loudnorm=I=-14:TP=-1.5:LRA=11" \
 -ar 48000 -ac 2 out/music.wav
N=DrSushma_LightsOn_v3_1080x1920_30fps
O="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r $FPS -movflags +faststart -shortest"
ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/music.wav $O -crf 12 -c:a aac -b:a 320k out/${N}_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/music.wav $O -crf 18 -maxrate 12M -bufsize 24M -c:a aac -b:a 256k out/${N}_share.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames:format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done
