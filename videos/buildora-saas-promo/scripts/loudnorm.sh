#!/usr/bin/env bash
# Two-pass loudnorm of a rendered MP4's audio to -14 LUFS / -1.5 dBTP (house standard), picture copied untouched.
#   bash scripts/loudnorm.sh IN.mp4 OUT.mp4
set -euo pipefail; IN=$1; OUT=$2
J=$(ffmpeg -nostdin -hide_banner -i "$IN" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
m() { echo "$J" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -nostdin -v error -y -i "$IN" -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000" -c:a aac -b:a ${ABR:-256k} -movflags +faststart "$OUT"
ffmpeg -nostdin -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:"
