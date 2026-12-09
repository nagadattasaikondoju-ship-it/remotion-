"""Sage Kollur sound: the cleaned voice, the user's cartoon track as a mild bed, and the SFX cue list for the house pipeline
(Openverse library -> real-sfx -> earshot).  python3 make_audio.py -> out/bed.wav, sfx_cues.json, sfx_map.json
Cue times come from remotion/src/timeline.ts (EV); whoosh times are the peak (fastest frame) of each camera or card move."""
import json, subprocess, numpy as np
SR = 48000; D = 55.0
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
g_db = np.where(t < 53.05, -19.0, -9.0)
g_db = np.convolve(np.pad(g_db, (9600, 9600), mode='edge'), np.ones(19201) / 19201, 'valid')[:len(m)]
m = m * (10 ** (g_db / 20) * np.clip(t / 0.08, 0, 1) * np.clip((D - t) / 1.2, 0, 1))[:, None]
write('out/music_bed.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music_bed.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

# 3. SFX: few, real recordings, only where the picture moves or something lands (house rule + the user's verdict)
C = [
    (0.00, 'softboom', .55, 'frame 1: the hook slogan is already up (soft low hit)'),
    (1.42, 'pop', .5, 'Kokapet pin'),
    (2.80, 'whoosh', .45, 'tower card opens from the Kokapet pin'),
    (3.93, 'whoosh', .75, 'camera whips west to Kollur (fastest frame)'),
    (4.60, 'metalhit', .55, 'VS disc lands'),
    (5.26, 'pop', .5, 'PRIVATE POOL chip'),
    (7.00, 'click', .5, 'VS flips to ?'),
    (8.36, 'riser_short', .8, 'riser 1 into the map (peaks as the cards fold away)'),
    (8.36, 'maphit', .7, 'map reveal: Hyderabad zones'),
    (8.50, 'pop', .5, 'Kollur pin'),
    (9.50, 'lowthump', .55, 'West zone lifts as a 3D slab'),
    (10.90, 'whoosh', .7, 'fly in to Kollur / ORR'),
    (11.32, 'magic', .4, 'ORR ring lights up'),
    (12.44, 'pop', .55, '10 MIN lands as the route reaches the ORR'),
    (13.45, 'whoosh', .55, 'camera pulls back east'),
    (14.26, 'pop', .45, 'Financial District pin'),
    (15.56, 'pop', .45, 'Gachibowli pin'),
    (16.98, 'pop', .5, '25 MIN lands'),
    (18.06, 'pop', .45, 'Tellapur pin'),
    (19.24, 'pop', .45, 'Narsingi pin'),
    (21.05, 'whoosh', .5, 'map dims; school card opens'),
    (22.62, 'whoosh', .35, 'card swap: hospitals'),
    (23.46, 'whoosh', .35, 'card swap: universities'),
    (25.28, 'lowthump', .5, 'cards fold into the map; ring pulse'),
    (27.00, 'jet', .5, 'airport route: real jet pass, peak as the plane lands on RGIA'),
    (27.00, 'pop', .45, 'airport pin'),
    (28.74, 'riser_long', .85, 'riser 2 into the dive (peaks on the reveal)'),
    (28.74, 'reveal', .85, 'REVEAL: Sage by Raghava (loudest stack)'),
    (30.50, 'magic', .4, 'plot outline draws on the satellite'),
    (31.62, 'pop', .5, '20.86 ACRES'),
    (33.18, 'twinkle', .45, '169 villas land'),
    (34.30, 'whoosh', .5, 'product card opens'),
    (35.12, 'pop', .45, '3 FLOORS'), (36.22, 'pop', .45, '4 BEDROOMS'), (37.34, 'pop', .45, '335-400 SQ YD'),
    (41.54, 'splash', .4, 'own swimming pool: real water'),
    (43.18, 'click', .45, '40 FT measure line'),
    (46.04, 'riser_short', .7, 'riser 3 into the CTA (peaks on the night aerial)'),
    (48.50, 'slogan', .6, 'COMMENT POOL slogan'),
    (48.57, 'key', .4, 'typing P'), (48.77, 'key', .4, 'typing O'), (48.97, 'key', .4, 'typing O'), (49.17, 'key', .4, 'typing L'),
    (49.44, 'click', .55, 'comment sent'),
    (50.74, 'pop', .5, 'DETAILS IN DM'),
    (52.05, 'whoosh', .4, 'end card: Sage logo wall'),
]
C.sort(key=lambda c: c[0])
cues = [dict(t=round(c[0], 3), type=c[1], g=c[2], note=c[3], **({'len': c[4]} if len(c) > 4 else {})) for c in C]
json.dump(cues, open('sfx_cues.json', 'w'), indent=1)
# each kind -> the recording chosen by ear-proxy (index traits: length, where it peaks, weight); ids are tools/real-sfx.index.json
MAP = {
    'softboom': {'id': 27, 'role': 'hit', 'gain_db': -6, 'max_dur': 2.0},          # impact-downer: dark, instant, for frame 1
    'metalhit': {'id': 25, 'role': 'hit', 'gain_db': -3, 'max_dur': 1.4},          # low metal hit: the VS disc
    'maphit': {'id': 28, 'role': 'hit', 'gain_db': -2, 'max_dur': 2.5},            # cinematic impact: the city map opens
    'lowthump': {'id': 29, 'role': 'hit', 'gain_db': -6, 'max_dur': 1.6},          # low impact: slab lift, ring pulse
    'reveal': {'id': 32, 'role': 'hit', 'gain_db': 0, 'max_dur': 3.5},             # big cinematic impact: the loudest stack
    'slogan': {'id': 27, 'role': 'hit', 'gain_db': -3, 'max_dur': 2.0},            # impact-downer: COMMENT POOL
    'riser_short': {'id': 43, 'role': 'riser', 'anchor': 'peak'},                  # 2 s riser that peaks at its end
    'riser_long': {'id': 44, 'role': 'riser', 'anchor': 'peak', 'max_dur': 3.6, 'fade_in': 1.2},   # bright riser, 3.3 s build
    'jet': {'id': 83, 'role': 'vehicle', 'anchor': 'peak', 'fade_in': 2.5, 'max_dur': 8.0, 'gain_db': 2},  # real airplane fly-by
    'splash': {'id': 78, 'role': 'water', 'max_dur': 1.3},                         # short real splash
    'twinkle': {'id': 86, 'role': 'chime', 'gain_db': -4, 'max_dur': 2.0},         # crystal twinkle: 169 villas land
    'whoosh': {'pick': {'role': 'whoosh', 'query': 'whoosh', 'max_dur': 1.3}},     # whoosh folder only (no paper slides)
}
json.dump(MAP, open('sfx_map.json', 'w'), indent=1)
print('duration', D, 'cues', len(cues))
