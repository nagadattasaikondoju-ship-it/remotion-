#!/usr/bin/env bash
# BRIDL360 reel 4 "raw cut" (This or That): the 7 clips (1st → 4th, MVI_1823, 5th, 6th), each "3, 2, 1, go" countdown cut off,, turned upright (transpose=1), each tail trimmed
# tail trimmed 0.3 s after the last word (no cuts inside an answer), 15 ms audio fades at the joins,
# two-pass loudnorm −14 LUFS. No grade, no captions, no music.
set -euo pipefail
cd "$(dirname "$0")"
F=footage; N=BRIDL360_Reel4_RawCut_1080x1920
# clip : start (first word after the countdown − 0.1 s) : end (last word + 0.3 s)
CLIPS=("reel4 1st.MP4:1.90:6.20" "reel4 2nd.MP4:2.50:9.44" "reel4 3rd.MP4:3.15:10.42" "reel4 4th.MP4:2.72:9.28" "reel4 MVI_1823.MP4:4.35:14.00" "reel4 5th.MP4:2.50:8.64" "reel4 6th.MP4:3.15:9.96")   # MVI_1823 (under construction or ready to move) goes after the 4th take (user, 8 Dec)
IN=(); FC=""; CAT=""
for i in "${!CLIPS[@]}"; do
  IFS=: read -r f s e <<< "${CLIPS[$i]}"; IN+=(-i "$F/$f")
  FC+="[$i:v]trim=$s:$e,setpts=PTS-STARTPTS,transpose=1,fps=60000/1001,format=yuv420p[v$i];"
  FC+="[$i:a]atrim=$s:$e,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print(round($e-$s-0.015,3))"):d=0.015[a$i];"
  CAT+="[v$i][a$i]"
done
FC+="${CAT}concat=n=${#CLIPS[@]}:v=1:a=1[v][a]"
ffmpeg -nostdin -v error -y "${IN[@]}" -filter_complex "$FC" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 10 -c:a pcm_s24le out/reel4_join.mov
J=$(ffmpeg -nostdin -hide_banner -i out/reel4_join.mov -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
LN="loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000"
V="-map 0:v -map 0:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart"
ffmpeg -nostdin -v error -y -i out/reel4_join.mov -af "$LN" $V -c:v libx264 -preset slow -crf 14 -c:a aac -b:a 320k out/${N}_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/reel4_join.mov -af "$LN" $V -c:v libx264 -preset slow -crf 20 -maxrate 10M -bufsize 20M -c:a aac -b:a 192k out/${N}_share.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
ffmpeg -nostdin -hide_banner -i out/${N}_share.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
