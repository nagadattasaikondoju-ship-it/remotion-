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
shot() { local o=$1 c=$2 a=$3 d=$4 sp=$5 z=$6 ax=$7 ay=$8; shift 8; local g="$*" src=$F/MVI_$c.MP4; [ -f "$c" ] && src=$c
  ffmpeg -nostdin -v error -y -ss $a -i $src -an -vf "setpts=PTS/$sp,transpose=2,fps=$FPS,trim=duration=$d,setpts=PTS-STARTPTS,format=yuv420p10le,hqdn3d=2:1.5:5:4,$g,scale=w='1080*$z*(1+0.035*t/$d)':h='1920*$z*(1+0.035*t/$d)':eval=frame:flags=lanczos,crop=1080:1920:$ax:$ay,cas=0.45,setsar=1" \
    -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 $o; }
C='(iw-1080)/2'; M='(ih-1920)/2'
join() { local o=$1; shift; : > out/_list.txt; for s in "$@"; do echo "file '$(basename $s)'" >> out/_list.txt; done
  ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_list.txt -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 -r $FPS $o; }
deliver() { local name=$1 pic=$2 aud=$3
  O="-map 0:v -map 1:a -c:v libx264 -preset slow -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r $FPS -movflags +faststart -shortest"
  ffmpeg -nostdin -v error -y -i $pic -i $aud $O -crf ${MCRF:-12} -c:a aac -b:a 320k out/${name}_MASTER.mp4
  ffmpeg -nostdin -v error -y -i $pic -i $aud $O -crf ${SCRF:-18} -maxrate ${SMAX:-12M} -bufsize 32M -c:a aac -b:a 256k out/${name}_share.mp4
  for f in out/${name}_*.mp4; do echo "$f $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames:format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done; }
# endcard <picture in> <picture out>: the clinic card (same card.html as every Dr. Sushma reel) pops up over the last frame, 3.8 s
endcard() { mkdir -p endcard/out; cp -n ../sushma-clinic-reel/endcard/out/logo.png endcard/out/ 2>/dev/null || true
  ffmpeg -nostdin -v error -y -sseof -0.04 -i $1 -frames:v 1 -update 1 endcard/out/last_frame.png
  (cd endcard && FPS=$FPS CARD_DUR=3.8 NODE_PATH=$NP node render.cjs | tail -1)
  ffmpeg -nostdin -v error -y -i $1 -i endcard/out/card.mp4 -filter_complex "[0:v]format=yuv420p10le[a];[1:v]fps=$FPS,setpts=PTS-STARTPTS,format=yuv420p10le[b];[a][b]concat=n=2:v=1:a=0" \
    -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 $2; }
music() { ffmpeg -nostdin -v error -y -i ref/$1.mp4 -vn -af "$2,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 out/$1_music.wav; }
# v3 (user): the reference music stops with the edit; nothing loops on under the card. The card gets its own sounds, the same three as on
# every Dr. Sushma reel (sushma-resolution-reel): whoosh as the card pops up (+0.02 s), pop as the logo lands (+0.32), chime as
# BOOK AN APPOINTMENT lands (+1.12). Real recordings from the house library (real-sfx ids 56/65/61, same map), placed by real-sfx.
# cardmix <reel> <card start s> <total s>: out/<reel>_music.wav (body only) + card SFX -> out/<reel>_mix.wav
cardmix() { local r=$1 tc=$2 dur=$3 REPO=$(cd ../.. && pwd); local W=$PWD/out/sfx_$1
  mkdir -p $W/work $W/result; cp ../sushma-resolution-reel/sfx_map.json $W/map.json
  python3 -c "import json; t=$tc; json.dump([{'t':round(t+.02,3),'type':'whoosh','g':.45,'note':'the clinic card pops up'},{'t':round(t+.32,3),'type':'pop','g':.5,'note':'the logo lands'},{'t':round(t+1.12,3),'type':'chime','g':.45,'note':'BOOK AN APPOINTMENT lands'}],open('$W/cues.json','w'),indent=1)"
  ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t $dur -c:a pcm_f32le $W/silence.wav
  ffmpeg -nostdin -v error -y -i out/${r}_full.mp4 -i $W/silence.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $W/_a.mov
  (cd $REPO/.claude/skills/real-sfx && export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json \
    && python3 -I scripts/from_cues.py $W/cues.json --video $W/_a.mov --out $W/work/cues.json --ui library --map $W/map.json \
    && python3 -I scripts/mix.py $W/work/cues.json --out $W/result/mix.mp4 --base-audio $W/silence.wav \
    && { python3 -I scripts/critique.py $W/result/mix_resolved_cues.json $W/result/mix_sfx_track.wav > $W/result/critique.txt || true; }) 2>&1 \
    | grep -v -E "distutils|_distutils_hack|frozen site|addpackage|Remainder|Traceback|File \"<|ModuleNotFound|^\s*$" | tail -2
  # the card sounds at the house levels (sound playbook): whoosh about -12 dBFS peak, pop and chime (textures) about -6.5/-7.5; then a peak ceiling
  ffmpeg -nostdin -v error -y -i out/${r}_music.wav -i $W/result/mix_sfx_track.wav -filter_complex \
    "[0:a]aresample=48000,apad,atrim=0:$dur[m];[1:a]aresample=48000,apad,atrim=0:$dur,volume=${CARD_SFX_DB:-9}dB,volume=-5.5dB:enable='lt(t,$tc+0.30)',volume=4.5dB:enable='gte(t,$tc+0.30)'[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0" \
    -ar 48000 -ac 2 -c:a pcm_s24le out/${r}_mix.wav
  ffmpeg -nostdin -hide_banner -i out/${r}_mix.wav -af "atrim=start=$tc,astats=measure_overall=Peak_level:measure_perchannel=0" -f null - 2>&1 | grep -E "Peak level" | sed "s/^.*Peak/  card peak/"; }

# ---------- grades (measured targets in BREAKDOWN.md §7)
LOWKEY="eq=contrast=1.45:brightness=-0.16:gamma=0.62:saturation=0.72,colorbalance=rs=0.02:bs=-0.01:rh=0.01,curves=all='0/0 0.18/0.02 0.6/0.42 1/0.95',vignette=angle=PI/3.3"
DARK2="eq=contrast=1.4:brightness=-0.14:gamma=0.66:saturation=0.6,curves=all='0/0 0.2/0.03 0.65/0.5 1/0.94',vignette=angle=PI/3.4"
G1="eq=contrast=1.2:brightness=-0.03:gamma=0.92:saturation=0.85,colorbalance=rs=0.09:gs=-0.03:bs=0.06:rm=0.07:gm=-0.02:bm=0.04,format=gbrp,geq=r=r(X\,Y)*clip((Y-260)/620\,0.05\,1):g=g(X\,Y)*clip((Y-260)/620\,0.05\,1):b=b(X\,Y)*clip((Y-260)/620\,0.05\,1),format=yuv420p10le,curves=all='0/0 0.25/0.1 0.7/0.62 1/0.97',vignette=angle=PI/3.6"
G2="eq=contrast=1.35:brightness=-0.11:gamma=0.72:saturation=0.75,curves=all='0/0 0.22/0.03 0.65/0.52 1/0.97',vignette=angle=PI/2.6"
G3="eq=contrast=1.25:brightness=-0.06:gamma=0.9:saturation=0.75,colorbalance=rh=0.04:gh=0.02:bh=-0.03,curves=all='0/0 0.22/0.05 0.65/0.57 1/0.97',vignette=angle=PI/3.2"
G5="eq=contrast=1.35:brightness=-0.11:gamma=0.74:saturation=0.7,colorbalance=rs=-0.03:bs=0.06:rm=-0.02:bm=0.04,curves=all='0/0 0.22/0.04 0.68/0.58 1/0.97',vignette=angle=PI/3.0"
G4="eq=contrast=1.4:brightness=-0.15:gamma=0.64:saturation=0.8,colorbalance=rs=-0.03:bs=0.07:rm=-0.02:bm=0.05,format=gbrp,geq=r=r(X\,Y)*clip((Y-240)/640\,0.1\,1):g=g(X\,Y)*clip((Y-240)/640\,0.1\,1):b=b(X\,Y)*clip((Y-240)/640\,0.1\,1),format=yuv420p10le,curves=all='0/0 0.2/0.02 0.6/0.42 1/0.96',vignette=angle=PI/3.3"
PEDAL="eq=contrast=1.45:brightness=-0.16:gamma=0.66:saturation=0.75,curves=all='0/0 0.22/0.03 0.7/0.55 1/0.96',vignette=angle=PI/2.5:x0=w*0.55:y0=h*0.8,vignette=angle=PI/3.2"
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
  ffmpeg -nostdin -v error -y -i out/r1_pic.mp4 -i out/r1_ov.mov -filter_complex "[0][1]overlay=format=auto,format=yuv420p10le" -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r1_body.mp4
  endcard out/r1_body.mp4 out/r1_full.mp4
  # music: the reference track as it is (its own tail dies away by 7.3 s), then the card's own sounds
  music r1 "atrim=0:7.384"
  cardmix r1 7.384 11.184
  deliver DrSushma_WeAreCallingYou_1080x1920_30fps out/r1_full.mp4 out/r1_mix.wav ;;
2) # ---------- Reference 2 (one pass of its 9.9 s loop): lamp ignites -> handpieces -> spray in the light, fixed title
  ffmpeg -nostdin -v error -y -f lavfi -i "color=c=black:s=1080x1920:r=$FPS:d=0.333,format=yuv420p10le" -c:v libx264 -crf 8 -pix_fmt yuv420p10le -profile:v high10 out/r2_s0.mp4
  shot out/r2_s1.mp4 0997 0.20 2.637 1.0 1.0 "$C" "$M" "$DARK2"         # lamp off -> flickers on at ~2.4 s (as the reference); cut on the roar onset (2.97 s)
  # v3 (user): the engine in the track revs three times inside the roar (2.97-5.80 s; surges peak at 3.30, 4.25 and 5.09 s, measured on
  # the 250-8000 Hz bands) but MVI_0999 has only one press (the shoe goes down 0.95->1.42 s, yellow pedal area 7.0%->4.5%, and lifts at 3.8 s).
  # So the press is played three times, one per rev: down (1.5-1.8x), a short hold, then the same frames reversed to ease the foot back up
  # (every join continues on the frame where the last piece ended), and a quick lift (reversed, 3.2x) exactly as the roar cuts at 5.80 s.
  #   seg: src in-out s, speed, direction        lands at (film time)
  ffmpeg -nostdin -v error -y -i $F/MVI_0999.MP4 -an -filter_complex "[0:v]split=10[i0][i1][i2][i3][i4][i5][i6][i7][i8][i9];
    [i0]trim=0.95:1.42,setpts=(PTS-STARTPTS)/1.5[p0];            [i1]trim=1.42:1.53,setpts=PTS-STARTPTS[p1];
    [i2]trim=0.97:1.53,setpts=PTS-STARTPTS,reverse,setpts=(PTS-STARTPTS)/0.971[p2];
    [i3]trim=0.97:1.42,setpts=(PTS-STARTPTS)/1.5[p3];            [i4]trim=1.42:1.50,setpts=PTS-STARTPTS[p4];
    [i5]trim=0.97:1.50,setpts=PTS-STARTPTS,reverse[p5];
    [i6]trim=0.97:1.42,setpts=(PTS-STARTPTS)/1.72[p6];           [i7]trim=1.42:1.7495,setpts=PTS-STARTPTS[p7];
    [i8]trim=1.42:1.7495,setpts=PTS-STARTPTS,reverse[p8];        [i9]trim=0.97:1.42,setpts=PTS-STARTPTS,reverse,setpts=(PTS-STARTPTS)/3.2[p9];
    [p0][p1][p2][p3][p4][p5][p6][p7][p8][p9]concat=n=10:v=1:a=0,fps=60000/1001,tpad=stop_mode=clone:stop_duration=0.15[v]" -map "[v]" -c:v libx264 -crf 4 -preset fast out/r2_pedal_src.mp4
  # press 1 2.97->3.28 (rev 3.30), ease up 3.50-3.97, press 2 3.97->4.27 (rev 4.25), ease up 4.43-4.88, press 3 4.88->5.14 (rev 5.09), lift 5.80
  # (the pieces round to 2.90 s, so the lifted last frame is held 2 frames; framed 1.25x from the bottom-right so the whole shoe and the pedal are in shot)
  shot out/r2_s2.mp4 out/r2_pedal_src.mp4 0 2.970 1.0 1.25 "iw-1080" "ih-1920" "$PEDAL"
  # v4 (Dr. Sushma: the spray falling on the lit lamp in 0988 doesn't look good): MVI_0989, the handpiece head close up, its
  # spray rising against the bright frosted glass; framed 1.3x from the bottom so the lamp's light is out of shot (only its dark
  # underside stays at the top, behind the title). A lighter low-key grade than DARK2 so the mist reads.
  SPRAY="eq=contrast=1.25:brightness=-0.07:gamma=0.8:saturation=0.6,curves=all='0/0 0.25/0.08 0.7/0.62 1/0.95',vignette=angle=PI/3.4"
  shot out/r2_s3.mp4 0989 2.6 3.993 1.0 1.3 "$C" "ih-1920" "$SPRAY"
  join out/r2_pic.mp4 out/r2_s{0,1,2,3}.mp4
  (R=2 T1=9.933 OUT=out/r2_ov.mov NODE_PATH=$NP node render_overlay.cjs)
  ffmpeg -nostdin -v error -y -i out/r2_pic.mp4 -i out/r2_ov.mov -filter_complex "[0][1]overlay=format=auto,format=yuv420p10le" -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r2_body.mp4
  endcard out/r2_body.mp4 out/r2_full.mp4
  music r2 "atrim=0:10.2,afade=t=out:st=10.0:d=0.2"   # v3: the phrase finishes at its own break (10.2 s, the loop seam) and stops; no next loop under the card
  cardmix r2 9.933 13.733
  deliver DrSushma_DentalEngine_1080x1920_30fps out/r2_full.mp4 out/r2_mix.wav ;;
3) # ---------- Reference 3 (the laptop swap), v3.3: ONE continuous take; only the laptop picture changes.
  # The user: the whole-frame switch between takes (even morphed) reads as a transition; what they want is the screen image
  # changing under her finger, then the finger taken away. So everything is MVI_0966 (the preferred performance) and the
  # 'after' photo is put onto its screen (tools_r3.py onetake):
  #  - 4.833 -> 7.667 s forward: she works, turns, sees the laptop, raises her finger and touches the top edge (the cut beat, 2.867 s).
  #  - on the touch the new photo (straightened off MVI_0967's screen, 9-frame median, sharpened to 0966's detail) spreads out
  #    of her finger in 0.4 s, tracked to the screen frame by frame (homography on the old photo) and kept behind her glove.
  #  - 0966 has no lift (her hand stays on the laptop to the end), so the touch then plays back in reverse: the finger lifts
  #    and the hand goes back to her instruments (7.70 -> 5.93 s).
  #  - the camera is locked to the far background (similarity fit) with one centred push in the same Lanczos warp; colour is
  #    the camera's own, the 'before' is the same picture in B&W, and the colour returns out of her fingertip.
  python3 tools_r3.py onetake $F out/r3_one.mp4
  NAT="hqdn3d=2:1.5:5:4,eq=contrast=1.05:gamma=0.98:saturation=1.06,vignette=angle=PI/5"
  ffmpeg -nostdin -v error -y -i out/r3_one.mp4 -vf "trim=end_frame=86,setpts=PTS-STARTPTS,format=yuv420p10le,$NAT,hue=s=0,cas=0.4,setsar=1" \
    -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r3_s1.mp4
  # colour reveal: a soft circle (400 px feather) grows from her fingertip on the laptop's top edge (852,998), eased out over 0.45 s
  RR="2300*(1-pow(1-min(T/0.45\,1)\,2))"; RV="255*clip(($RR-hypot(X-852\,Y-998))/400\,0\,1)"
  ffmpeg -nostdin -v error -y -i out/r3_one.mp4 -f lavfi -i "color=c=black:s=1080x1920:r=$FPS:d=2.6,format=gbrp" -filter_complex \
    "[0:v]trim=start_frame=86,setpts=PTS-STARTPTS,format=yuv420p10le,$NAT,split=2[a][c];[a]format=gbrp[col];[c]hue=s=0,format=gbrp[bw];
     [1:v]geq=r='$RV':g='$RV':b='$RV',format=gbrp[rm];[bw][col][rm]maskedmerge,format=yuv420p10le,cas=0.4,setsar=1[v]" \
    -map "[v]" -c:v libx264 -crf ${Q:-8} -preset fast -pix_fmt yuv420p10le -profile:v high10 out/r3_s2.mp4
  join out/r3_pic.mp4 out/r3_s{1,2}.mp4
  endcard out/r3_pic.mp4 out/r3_full.mp4
  music r3 "atrim=0:5.92,afade=t=out:st=5.467:d=0.45"   # v3: the reference track to the card, easing out under the card's whoosh; no repeat
  cardmix r3 5.467 9.267
  MCRF=${MCRF:-6} SCRF=${SCRF:-16} SMAX=${SMAX:-16M} deliver DrSushma_SmileSwap_1080x1920_30fps out/r3_full.mp4 out/r3_mix.wav ;;   # v3.2: top quality
esac; done
