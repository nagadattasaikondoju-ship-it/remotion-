#!/usr/bin/env bash
# Dr. Sri Sushma trio: three references (ref/r1-r3.mp4) rebuilt shot for shot with the clinic's own footage
# (../sushma-clinic-reel/footage, Drive 1ymYrREx6de8sIKTpBL7RMyC9I-aWlX33, camera held sideways -> transpose=2).
#   bash build.sh [1] [2] [3]      (default: all three)
# Each reel keeps its reference's cut frames and music. Quality pass on every shot: the 1080x1920 camera frame is used natively
# (the references are ~530 px wide), temporal+spatial denoise before the grade (crushed shadows stay clean), CAS sharpening after
# the push, 10-bit intermediates, CRF 10-12 masters.
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p out
F=../sushma-clinic-reel/footage; FPS=30; NP=$(npm root -g)
REELS=${*:-1 2 3}

# shot <out> <clip> <in s> <dur s> <speed> <zoom> <anchor x expr> <anchor y expr> <grade filter chain>
shot() { local o=$1 c=$2 a=$3 d=$4 sp=$5 z=$6 ax=$7 ay=$8; shift 8; local g="$*"
  ffmpeg -nostdin -v error -y -ss $a -i $F/MVI_$c.MP4 -an -vf "setpts=PTS/$sp,transpose=2,fps=$FPS,trim=duration=$d,setpts=PTS-STARTPTS,format=yuv420p10le,hqdn3d=2:1.5:5:4,$g,scale=w='1080*$z*(1+0.035*t/$d)':h='1920*$z*(1+0.035*t/$d)':eval=frame:flags=lanczos,crop=1080:1920:$ax:$ay,cas=0.45,setsar=1" \
    -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 $o; }
C='(iw-1080)/2'; M='(ih-1920)/2'
join() { local o=$1; shift; : > out/_list.txt; for s in "$@"; do echo "file '$(basename $s)'" >> out/_list.txt; done
  ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_list.txt -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 -r $FPS $o; }
deliver() { local name=$1 pic=$2 aud=$3
  O="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r $FPS -movflags +faststart -shortest"
  ffmpeg -nostdin -v error -y -i $pic -i $aud $O -crf 12 -c:a aac -b:a 320k out/${name}_MASTER.mp4
  ffmpeg -nostdin -v error -y -i $pic -i $aud $O -crf 18 -maxrate 12M -bufsize 24M -c:a aac -b:a 256k out/${name}_share.mp4
  for f in out/${name}_*.mp4; do echo "$f $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames:format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done; }
# endcard <picture in> <picture out>: the clinic card (same card.html as every Dr. Sushma reel) pops up over the last frame, 3.8 s
endcard() { mkdir -p endcard/out; cp -n ../sushma-clinic-reel/endcard/out/logo.png endcard/out/ 2>/dev/null || true
  ffmpeg -nostdin -v error -y -sseof -0.04 -i $1 -frames:v 1 -update 1 endcard/out/last_frame.png
  (cd endcard && FPS=$FPS CARD_DUR=3.8 NODE_PATH=$NP node render.cjs | tail -1)
  ffmpeg -nostdin -v error -y -i $1 -i endcard/out/card.mp4 -filter_complex "[0:v]format=yuv420p10le[a];[1:v]fps=$FPS,setpts=PTS-STARTPTS,format=yuv420p10le[b];[a][b]concat=n=2:v=1:a=0" \
    -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 $2; }
music() { ffmpeg -nostdin -v error -y -i ref/$1.mp4 -vn -af "$2,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/$1_music.wav; }

# ---------- grades (measured targets in BREAKDOWN.md §7)
LOWKEY="eq=contrast=1.45:brightness=-0.16:gamma=0.62:saturation=0.72,colorbalance=rs=0.02:bs=-0.01:rh=0.01,curves=all='0/0 0.18/0.02 0.6/0.42 1/0.95',vignette=angle=PI/3.3"
DARK2="eq=contrast=1.4:brightness=-0.14:gamma=0.66:saturation=0.6,curves=all='0/0 0.2/0.03 0.65/0.5 1/0.94',vignette=angle=PI/3.4"
G1="eq=contrast=1.2:brightness=-0.03:gamma=0.92:saturation=0.85,colorbalance=rs=0.09:gs=-0.03:bs=0.06:rm=0.07:gm=-0.02:bm=0.04,format=gbrp,geq=r=r(X\,Y)*clip((Y-260)/620\,0.05\,1):g=g(X\,Y)*clip((Y-260)/620\,0.05\,1):b=b(X\,Y)*clip((Y-260)/620\,0.05\,1),format=yuv420p10le,curves=all='0/0 0.25/0.1 0.7/0.62 1/0.97',vignette=angle=PI/3.6"
G2="eq=contrast=1.35:brightness=-0.11:gamma=0.72:saturation=0.75,curves=all='0/0 0.22/0.03 0.65/0.52 1/0.97',vignette=angle=PI/2.6"
G3="eq=contrast=1.25:brightness=-0.06:gamma=0.9:saturation=0.75,colorbalance=rh=0.04:gh=0.02:bh=-0.03,curves=all='0/0 0.22/0.05 0.65/0.57 1/0.97',vignette=angle=PI/3.2"
G5="eq=contrast=1.35:brightness=-0.11:gamma=0.74:saturation=0.7,colorbalance=rs=-0.03:bs=0.06:rm=-0.02:bm=0.04,curves=all='0/0 0.22/0.04 0.68/0.58 1/0.97',vignette=angle=PI/3.0"
G4="eq=contrast=1.4:brightness=-0.15:gamma=0.64:saturation=0.8,colorbalance=rs=-0.03:bs=0.07:rm=-0.02:bm=0.05,format=gbrp,geq=r=r(X\,Y)*clip((Y-240)/640\,0.1\,1):g=g(X\,Y)*clip((Y-240)/640\,0.1\,1):b=b(X\,Y)*clip((Y-240)/640\,0.1\,1),format=yuv420p10le,curves=all='0/0 0.2/0.02 0.6/0.42 1/0.96',vignette=angle=PI/3.3"
PEDAL="eq=contrast=1.45:brightness=-0.16:gamma=0.66:saturation=0.75,curves=all='0/0 0.22/0.03 0.7/0.55 1/0.96',vignette=angle=PI/2.5:x0=w*0.3:y0=h*0.8,vignette=angle=PI/3.2"
SPOT="eq=contrast=1.45:brightness=-0.13:gamma=0.68:saturation=0.6,curves=all='0/0 0.22/0.03 0.7/0.56 1/0.96',vignette=angle=PI/2.4:x0=w*0.37:y0=h*0.52,vignette=angle=PI/3.2"
BW="hue=s=0,eq=contrast=0.9:brightness=-0.08:gamma=0.92,curves=all='0/0.07 0.5/0.3 1/0.66',vignette=angle=PI/4.5"
WARM="colorchannelmixer=rr=0.8:rg=0.26:rb=0.06:gr=0.2:gg=0.7:gb=0.06:br=0.12:bg=0.26:bb=0.48,eq=contrast=1.0:brightness=-0.03:gamma=0.95:saturation=1.38,colorbalance=rs=0.1:bs=-0.1:rm=0.1:gm=0.01:bm=-0.11:rh=0.06:bh=0.04,curves=all='0/0.05 0.5/0.35 1/0.78',vignette=angle=PI/4.5"

for R in $REELS; do case $R in
1) # ---------- Reference 1 (7.384 s): 4 shots, italic serif caption per shot, starburst on the instrument tip
  shot out/r1_s1.mp4 0991 3.90 1.600 1.6 1.0 "$C" "$M" "$G1"            # WE ARE CALLING YOU...  the lamp's light glides up the empty chair (mauve, like the reference)
  shot out/r1_s2.mp4 0994 1.20 2.333 1.0 1.42 "$C" "ih-1920" "$G2"       # ITS TIME               water pours into the cup at the spittoon; pushed in so the bright wall leaves
  shot out/r1_s3.mp4 0979 4.00 1.434 1.0 1.15 "$C" "$M" "$G3"           # TO SCHEDULE            instrument tray under a light streak
  shot out/r1_s4.mp4 0989 4.00 2.017 1.0 1.0 "$C" "$M" "$G5"            # YOUR APPOINTMENT!      v2 (user): the handpiece spraying water, the mist backlit by the lamp; no star
  join out/r1_pic.mp4 out/r1_s{1,2,3,4}.mp4
  (R=1 T1=7.384 SX=${SX:-540} SY=${SY:-760} OUT=out/r1_ov.mov NODE_PATH=$NP node render_overlay.cjs)
  ffmpeg -nostdin -v error -y -i out/r1_pic.mp4 -i out/r1_ov.mov -filter_complex "[0][1]overlay=format=auto,format=yuv420p10le" -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r1_body.mp4
  endcard out/r1_body.mp4 out/r1_full.mp4
  # music: the reference beat (95.7 bpm, beat 0.627 s) to its beat at 7.407 s, then 8 beats back (2.368 s, the big kick) under the card
  ffmpeg -nostdin -v error -y -i ref/r1.mp4 -i ref/r1.mp4 -filter_complex "[0:a]atrim=0:7.43,asetpts=PTS-STARTPTS[a];[1:a]atrim=2.345:7.5,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.045,atrim=0:11.184,afade=t=out:st=10.0:d=1.18,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/r1_music.wav
  deliver DrSushma_WeAreCallingYou_1080x1920_30fps out/r1_full.mp4 out/r1_music.wav ;;
2) # ---------- Reference 2 (one pass of its 9.9 s loop): lamp ignites -> handpieces -> spray in the light, fixed title
  ffmpeg -nostdin -v error -y -f lavfi -i "color=c=black:s=1080x1920:r=$FPS:d=0.333,format=yuv420p10le" -c:v libx264 -crf 8 -pix_fmt yuv420p10le -profile:v high10 out/r2_s0.mp4
  shot out/r2_s1.mp4 0997 0.20 2.637 1.0 1.0 "$C" "$M" "$DARK2"         # lamp off -> flickers on at ~2.4 s (as the reference); cut on the roar onset (2.97 s)
  shot out/r2_s2.mp4 0999 1.02 2.970 1.0 1.4 "0" "ih-1920" "$PEDAL"     # v2 (user): the foot presses the pedal as the engine roars (2.97-5.94 s) and lifts as it stops
  shot out/r2_s3.mp4 0988 0.05 3.993 1.0 1.0 "$C" "$M" "$DARK2"         # gloved hand, handpiece spraying against the lamp
  join out/r2_pic.mp4 out/r2_s{0,1,2,3}.mp4
  (R=2 T1=9.933 OUT=out/r2_ov.mov NODE_PATH=$NP node render_overlay.cjs)
  ffmpeg -nostdin -v error -y -i out/r2_pic.mp4 -i out/r2_ov.mov -filter_complex "[0][1]overlay=format=auto,format=yuv420p10le" -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r2_body.mp4
  endcard out/r2_body.mp4 out/r2_full.mp4
  music r2 "atrim=0:13.733,afade=t=out:st=12.7:d=1.03"   # under the card the reference simply runs on into its next loop's opening stabs
  deliver DrSushma_DentalEngine_1080x1920_30fps out/r2_full.mp4 out/r2_music.wav ;;
3) # ---------- Reference 3 (the laptop swap), v2: a true match cut.
  # The two takes are aligned (MVI_0967 warped onto MVI_0966's framing, ECC affine cc 0.915) and cut on the same action: her hand
  # comes to rest on the laptop corner (0966 @ 7.40 s, hand moving to the laptop = 0967 @ 0.60 s, hand landing on it; torso aligned). Colour then spreads out from the laptop screen in 0.35 s,
  # and the screen keeps a neutral grade so the 'after' teeth stay white. One continuous push (base 1.1x) runs across the cut.
  P1="scale=w='1080*1.1*(1+0.035*t/2.867)':h='1920*1.1*(1+0.035*t/2.867)':eval=frame:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)/2"
  P2="scale=w='1080*1.1*(1.035+0.035*t/2.867)':h='1920*1.1*(1.035+0.035*t/2.867)':eval=frame:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)/2"
  ffmpeg -nostdin -v error -y -ss 4.533 -i $F/MVI_0966.MP4 -an -vf "transpose=2,fps=$FPS,trim=duration=2.867,setpts=PTS-STARTPTS,format=yuv420p10le,hqdn3d=2:1.5:5:4,$BW,$P1,cas=0.45,setsar=1" \
    -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r3_s1.mp4
  python3 tools_r3.py screenmask out/r3_screenmask.png
  python3 tools_r3.py warp $F/MVI_0967.MP4 out/r3_0967_warp.mp4 0.60 2.7
  NEUTRAL="eq=contrast=1.06:brightness=0.035:gamma=1.08:saturation=0.97,vignette=angle=PI/4.5"
  RING="geq=r='255*clip((2300*pow(min(T/0.35\,1)\,1.25)-hypot(X-800\,Y-1150))/240\,0\,1)':g='255*clip((2300*pow(min(T/0.35\,1)\,1.25)-hypot(X-800\,Y-1150))/240\,0\,1)':b='255*clip((2300*pow(min(T/0.35\,1)\,1.25)-hypot(X-800\,Y-1150))/240\,0\,1)'"
  ffmpeg -nostdin -v error -y -i out/r3_0967_warp.mp4 -loop 1 -i out/r3_screenmask.png -f lavfi -i "color=c=black:s=1080x1920:r=$FPS:d=2.6,format=gbrp" -filter_complex \
    "[0:v]fps=$FPS,trim=duration=2.6,setpts=PTS-STARTPTS,format=yuv420p10le,hqdn3d=2:1.5:5:4,split=3[a][b][c];
     [a]$WARM,format=gbrp[w];[b]$NEUTRAL,format=gbrp[n];[1:v]format=gray,scale=1080:1920,format=gbrp,trim=duration=2.6,setpts=PTS-STARTPTS[sm];
     [w][n][sm]maskedmerge[col];[c]$BW,format=gbrp[bw];[2:v]$RING,format=gbrp[rm];[bw][col][rm]maskedmerge,format=yuv420p10le,$P2,cas=0.45,setsar=1[v]" \
    -map "[v]" -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r3_s2.mp4
  join out/r3_pic.mp4 out/r3_s{1,2}.mp4
  endcard out/r3_pic.mp4 out/r3_full.mp4
  # music: the reference track (0-8.21 s); under the longer card its groove bar (4.55-6.30) plays once more, crossfaded, then fades
  ffmpeg -nostdin -v error -y -i ref/r3.mp4 -i ref/r3.mp4 -filter_complex "[0:a]atrim=0:7.6,asetpts=PTS-STARTPTS[a];[1:a]atrim=4.45:6.4,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.25,atrim=0:9.267,afade=t=out:st=8.3:d=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/r3_music.wav
  deliver DrSushma_SmileSwap_1080x1920_30fps out/r3_full.mp4 out/r3_music.wav ;;
esac; done
