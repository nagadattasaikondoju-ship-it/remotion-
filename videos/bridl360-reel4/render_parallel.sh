#!/usr/bin/env bash
# Grade the clips and render the picture on all 4 cores at once (same code, same quality, about 3x faster), then the sound and final encode.
set -euo pipefail
cd "$(dirname "$0")"
for g in 3rd 4th MVI_1823 5th,6th; do python3 grade5.py $g & done; wait
N=$(python3 -c "import os; os.environ['GRADED_DIR']='out/graded5'; import build; print(build.N)" 2>/dev/null | tail -1)
mkdir -p out/parts; P=4; S=$(( (N + P - 1) / P ))
for i in 0 1 2 3; do K0=$((i*S)); K1=$(( (i+1)*S < N ? (i+1)*S : N )); GRADED_DIR=out/graded5 K0=$K0 K1=$K1 PIC=out/parts/p$i.mp4 python3 build2.py > out/parts/p$i.log 2>&1 & done; wait
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > out/parts/list.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/parts/list.txt -c copy out/pic.mp4
SKIP_PIC=1 bash build.sh final
