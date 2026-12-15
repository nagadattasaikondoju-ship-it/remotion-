#!/usr/bin/env bash
# Reel 3 final, revision 3: clean studio grade (grade_clean.py), full-quality 1080x1920 render, existing final mix.
set -euo pipefail
cd "$(dirname "$0")"; N=BRIDL360_Reel3_GoodFastCheap; mkdir -p out/final
SC=1 PIC=out/final/pic.mp4 python3 build.py > out/final/render.log 2>&1
ffmpeg -nostdin -v error -y -i out/final/pic.mp4 -i out/mix_master.wav -map 0:v -map 1:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 \
  -color_trc bt709 -r 30 -movflags +faststart -shortest -c:v libx264 -profile:v high -preset slow -crf 16 -maxrate 25M -bufsize 50M -tune film \
  -c:a aac -b:a 320k -ar 48000 out/final/${N}_FINAL_1080.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/final/${N}_FINAL_1080.mp4
