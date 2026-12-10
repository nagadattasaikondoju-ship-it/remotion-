#!/usr/bin/env bash
# One Loop before/after feed reel: picture (build.py) + the reference's own music, normalised. -> out/deliver/*
set -euo pipefail; cd "$(dirname "$0")"
python3 build.py
# music: the reference's track (music only, no voice), -14 LUFS / -1.5 dBTP, two-pass loudnorm
ffmpeg -nostdin -v error -y -i ref/reference.mp4 -vn -ac 2 -ar 48000 -c:a pcm_f32le out/music_raw.wav
J=$(ffmpeg -nostdin -hide_banner -i out/music_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
MI=$(echo "$J" | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -nostdin -v error -y -i out/music_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:$MI:linear=true,alimiter=limit=0.84:level=0" -ar 48000 -c:a pcm_s24le out/music.wav
mkdir -p out/deliver
ffmpeg -nostdin -v error -y -i out/pic.mp4 -i out/music.wav -map 0:v -map 1:a -c:v libx264 -crf 12 -preset slow -tune film -pix_fmt yuv420p \
  -c:a aac -b:a 320k -shortest -movflags +faststart out/deliver/OneLoop_Feeds_Before_After_MASTER.mp4
ffmpeg -nostdin -v error -y -i out/deliver/OneLoop_Feeds_Before_After_MASTER.mp4 -c:v libx264 -crf 20 -preset slow -maxrate 10M -bufsize 20M \
  -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/deliver/OneLoop_Feeds_Before_After_share.mp4
ls -la out/deliver
