#!/usr/bin/env bash
# BuildOra version of the land reel (spec work, 14 Dec 2026). Voice: Prahlad (build_vo_prahlad.py). Picture: the reference (AI-upscaled, smoothed: ../bridl360-growth-reel/
# out/base_smooth.mp4) with its red recoloured to BuildOra navy (recolor.py -> out/base_navy.mp4) + the BuildOra layer (brand.html ->
# out/overlay.mov). Sound: new Kokoro VO (vo/voice.wav, build_vo.py), the reference's music stem as the bed (the processed bed of
# the BRIDL360 build: ../bridl360-growth-reel/out/bed.wav, same picture, same dips), SFX through real-sfx (library recordings).
#   python3 recolor.py video ../bridl360-growth-reel/out/base_smooth.mp4 out/base_navy.mp4 12; node tts.mjs ...; python3 build_vo.py
#   node render.cjs overlay; MODE=preview|master bash assemble.sh
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); cd "$HERE"
MODE=${MODE:-preview}; N=BuildOra_LandAroundGrowth; DUR=49.7667
BASE=out/base_navy.mp4; BED=${BED:-../bridl360-growth-reel/out/bed.wav}
FIXV="crop=1050:1867:0:0,scale=1080:1920:flags=lanczos,setsar=1"
if [ "$MODE" = preview ]; then
  ffmpeg -nostdin -v error -y -i $BASE -i out/overlay.mov -filter_complex "[0:v]$FIXV,trim=0:$DUR,setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0:format=auto:shortest=1,scale=540:960,format=yuv420p[v]" \
    -map "[v]" -c:v libx264 -preset veryfast -crf 24 -r 30 out/picture.mp4
else
  ffmpeg -nostdin -v error -y -i $BASE -i out/overlay.mov -filter_complex "[0:v]$FIXV,trim=0:$DUR,setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0:format=auto:shortest=1,format=yuv420p,noise=c0s=3:c0f=t[v]" \
    -map "[v]" -c:v libx264 -preset slow -crf 10 -tune film -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 out/picture.mp4
fi
# voice: levelled to the reference VO's loudness (-13.8 LUFS integrated; the bed sits ~6 LU under it), rumble cut, a little presence
I=$(ffmpeg -nostdin -hide_banner -i vo/voice.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-13.8 - ($I), 2))"); echo "voice $I LUFS -> gain $G dB"
ffmpeg -nostdin -v error -y -i vo/voice.wav -af "aresample=48000,highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=1.5,volume=${G}dB,alimiter=limit=0.9:level=disabled,apad,atrim=0:$DUR" -ac 2 -c:a pcm_f32le out/voice.wav
ffmpeg -nostdin -v error -y -i "$BED" -af "aresample=48000,apad,atrim=0:$DUR" -ac 2 -c:a pcm_f32le out/bed.wav
python3 - <<'PY'
import json
T = json.load(open("vo/times.json"))
C = [(14.14, "pop", .4, "Navi Mumbai pops in"), (26.88, "pop", .35, "BuildOra land photo in the map pin"),
     (T["tKom"] - .04, "pop", .45, "Panvel"), (T["tGac"] - .04, "pop", .45, "Mumbai"), (T["tSad"] - .04, "pop", .45, "Dholera"),
     (30.44, "swipe", .4, "places slide out, opportunities slide in"), (T["tFive"] + .04, "pop", .5, "Pan India & Dubai"),
     (45.42, "softwhoosh", .35, "end card rises"), (46.78, "chime", .45, "DM US OR CALL NOW lands")]
json.dump([{"t": round(t, 3), "type": k, "g": g, "note": n} for t, k, g, n in C], open("sfx_cues.json", "w"), indent=1)
json.dump({"pop": {"ids": [65], "role": "ui"}, "swipe": {"ids": [53], "role": "whoosh"}, "softwhoosh": {"ids": [57], "role": "whoosh"}, "chime": {"ids": [61], "role": "ui"}},
          open("sfx_map.json", "w"), indent=1)
PY
ffmpeg -nostdin -v error -y -i out/voice.wav -i out/bed.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0:duration=first" -c:a pcm_f32le out/base.wav
export REAL_SFX_CONFIG=$REPO/tools/real-sfx.config.json REAL_SFX_INDEX=$REPO/tools/real-sfx.index.json
SFX=$REPO/.claude/skills/real-sfx; W=$HERE/out/sfxwork; mkdir -p "$W/work" "$W/result"
ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/base.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest out/_a.mov
(cd "$SFX" && python3 -I scripts/from_cues.py "$HERE/sfx_cues.json" --video "$HERE/out/_a.mov" --out "$W/work/cues.json" --ui library --map "$HERE/sfx_map.json" \
 && python3 -I scripts/mix.py "$W/work/cues.json" --out "$W/result/mix.mp4" --base-audio "$HERE/out/base.wav" --sfx-trim-db ${SFX_TRIM:--3}) 2>&1 \
 | grep -v -E "distutils|_distutils_hack|frozen site|addpackage|Remainder|Traceback|File \"<|ModuleNotFound|^\s*$" | tail -3
(cd "$SFX" && python3 -I scripts/critique.py "$W/result/mix_resolved_cues.json" "$W/result/mix_sfx_track.wav" > "$W/result/critique.txt") 2>/dev/null || true
grep -E "^\| (sync|balance|headroom|loudness)" "$W/result/critique.txt" || true
rm -f out/_a.mov "$W/result/mix.mp4"
ffmpeg -nostdin -v error -y -i out/base.wav -i "$W/result/mix_sfx_track.wav" -filter_complex "[1:a]volume=12dB,apad=whole_dur=$DUR[s];[0:a][s]amix=inputs=2:normalize=0:duration=first,atrim=0:$DUR" -c:a pcm_f32le out/_pre.wav
J=$(ffmpeg -nostdin -hide_banner -i out/_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
m() { echo "$J" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])" 2>/dev/null; }
ffmpeg -nostdin -v error -y -i out/_pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh):offset=$(m target_offset):linear=true,aresample=48000,apad,atrim=0:$DUR" -c:a pcm_s24le out/mix.wav
rm -f out/_pre.wav out/base.wav
O="-map 0:v -map 1:a -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -movflags +faststart -t $DUR"
if [ "$MODE" = preview ]; then
  ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/mix.wav $O -c:v copy -c:a aac -b:a 160k out/${N}_PREVIEW.mp4
else
  ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/mix.wav $O -c:v libx264 -preset slow -profile:v high -crf 12 -maxrate 60M -bufsize 120M -tune film -c:a aac -b:a 320k out/${N}_1080x1920_MASTER.mp4
  ffmpeg -nostdin -v error -y -i out/picture.mp4 -i out/mix.wav $O -c:v libx264 -preset slow -profile:v high -crf 17 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k out/${N}_1080x1920_share.mp4
fi
rm -f out/picture.mp4
for f in out/${N}_*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f")"; done
ffmpeg -nostdin -hide_banner -i $(ls -t out/${N}_*.mp4 | head -1) -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:"
