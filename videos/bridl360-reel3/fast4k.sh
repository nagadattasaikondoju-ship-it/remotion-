#!/usr/bin/env bash
# Fast 4K (no AI upscale on the speaker): graded 1080 footage, Lanczos to 4K + fine sharpen; stills are AI-upscaled.
# Uses the existing final mix (out/mix_master.wav). Outputs go to out/fast/ so the full AI master (build.sh master) never collides.
set -euo pipefail
cd "$(dirname "$0")"; N=BRIDL360_Reel3_GoodFastCheap; mkdir -p out/fast
SC=2 PIC=out/fast/pic.mp4 python3 build.py > out/fast/render.log 2>&1
V="-map 0:v -map 1:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -movflags +faststart -shortest"
ffmpeg -nostdin -v error -y -i out/fast/pic.mp4 -i out/mix_master.wav $V -c:v libx264 -preset slow -crf 14 -maxrate 60M -bufsize 120M -c:a aac -b:a 320k -ar 48000 out/fast/${N}_4K.mp4
ffmpeg -nostdin -v error -y -i out/fast/pic.mp4 -i out/mix_master.wav $V -vf scale=1080:1920:flags=lanczos -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k -ar 48000 out/fast/${N}_HD_1080.mp4
for f in out/fast/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
