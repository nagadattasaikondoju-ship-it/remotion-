"""Sage Kollur sound: the cleaned voice, the user's cartoon track as a mild bed, and the SFX cue list for the house pipeline
(Openverse library -> real-sfx -> earshot).  python3 make_audio.py -> out/bed.wav, sfx_cues.json, sfx_map.json
Cue times come from remotion/src/timeline.ts (EV); whoosh times are the peak (fastest frame) of each camera or card move."""
import json, os, subprocess, numpy as np
SR = 48000; D = 56.4
def read(path, ss=0.0, dur=D):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-t', f'{dur:.4f}', '-i', path, '-vn', '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32).reshape(-1, 2).copy(); n = int(D * SR)
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
def write(path, x):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', path],
                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)

# 1. voice: already cleaned and levelled (audio_clean.py), starts at 0
v = read('out/voice_clean.wav'); write('out/voice.wav', v)
# 2. music: the user's track from its first bar; -19 dB under the voice, lifted for the end hold, 1.2 s fade out
m = read('inputs/music_cartoon.mp3')
t = np.arange(len(m)) / SR
g_db = np.where(t < 53.05, -19.0, -11.0)
g_db = np.convolve(np.pad(g_db, (9600, 9600), mode='edge'), np.ones(19201) / 19201, 'valid')[:len(m)]
m = m * (10 ** (g_db / 20) * np.clip(t / 0.08, 0, 1) * np.clip((D - t) / 1.2, 0, 1))[:, None]
write('out/music_bed.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music_bed.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

# 3. SFX: minimal, premium (user, 9 Dec 2026): only the moments that carry the story, each sound cut from the user's own reference
#    reels (voice removed with demucs, clean moments found with earshot; see REF_SFX.md). Picks live in inputs/sfx_ref (local only).
C = [
    (0.00, 'boom', .6, 'frame 1: the hook slogan is already up'),
    (2.80, 'swish', .5, 'tower card opens from the Kokapet pin'),
    (3.93, 'whip', .8, 'camera whips west to Kollur (fastest frame)'),
    (4.60, 'pop_big', .6, 'VS disc lands'),
    (8.36, 'riser', .8, 'riser 1 peaks as the cards fold into the map'),
    (8.36, 'impact', .75, 'map reveal: Hyderabad zones'),
    (10.90, 'whip', .65, 'fly in to Kollur / ORR'),
    (12.44, 'pop', .6, '10 MIN lands as the route reaches the ORR'),
    (16.98, 'pop', .6, '25 MIN lands'),
    (21.05, 'swish', .55, 'map dims; lifestyle cards open'),
    (26.05, 'whip', .6, 'zoom out for the airport run'),
    (28.74, 'riser', .9, 'riser 2 peaks on the reveal'),
    (28.74, 'impact_big', .9, 'REVEAL: Sage by Raghava (loudest stack)'),
    (33.18, 'ding', .55, '169 villas land'),
    (34.30, 'swish', .55, 'product card opens'),
    (46.04, 'whip', .55, 'into the night aerial (CTA)'),
    (48.50, 'impact', .65, 'COMMENT POOL slogan'),
    (49.44, 'click', .6, 'comment sent'),
    (50.74, 'pop', .6, 'DETAILS IN DM'),
    (53.40, 'whip', .7, 'white-flash cut to the BRIDL360 end card'),
    (53.40, 'boom', .55, 'BRIDL360 end card lands'),
]
C.sort(key=lambda c: c[0])
cues = [dict(t=round(c[0], 3), type=c[1], g=c[2], note=c[3]) for c in C]
json.dump(cues, open('sfx_cues.json', 'w'), indent=1)
# kind -> the chosen reference cut (sfx_picks.json, written after the audition: {kind: {file, role, anchor?, gain_db?}})
picks = json.load(open('sfx_picks.json'))
json.dump({k: dict(v, file=os.path.abspath(v['file'])) for k, v in picks.items()}, open('sfx_map.json', 'w'), indent=1)
print('duration', D, 'cues', len(cues))
