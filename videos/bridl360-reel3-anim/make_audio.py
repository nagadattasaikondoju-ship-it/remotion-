"""BRIDL360 Reel 3 (animated cut) sound: the processed voice from the Reel 3 cut with breathing holds inserted (HOLDS), the user's music re-cut to the new length (25.5 s;
its big section still lands on the end card), ducked, plus the SFX cue list for the house pipeline
(real-sfx from_cues + mix, earshot critique). SFX are the user's own picks: the two SFX packs they sent (cut into
../bridl360-reel2-anim/inputs/sfx/, local only) and the info.ghar pop/swish.
  python3 make_audio.py -> out/bed.wav, sfx_cues.json, sfx_map.json"""
import os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import numpy as np
SR = 48000; HOLDS = [(4.33, .5), (9.03, .6), (12.29, .4)]                # must match HOLDS in remotion/src/Reel.tsx
def to_new(o): return o + sum(d for a, d in HOLDS if o >= a)
D_OLD = 24.0; D = to_new(D_OLD); T_END = to_new(21.2)
def read(path, ss=0.0, dur=None):
    a = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}'] + (['-t', f'{dur:.4f}'] if dur else []) + ['-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def write(path, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', path],
                                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
# 1. voice (processed, from the Reel 3 cut) with silence inserted at each hold (all three sit in natural pauses between phrases)
v = read('../bridl360-reel3/out/voice.wav'); parts, prev = [], 0
for a, d in HOLDS:
    i = int(a * SR); parts += [v[prev:i], np.zeros((int(d * SR), 2), np.float32)]; prev = i
parts.append(v[prev:]); v = np.concatenate(parts)[:int(D * SR)]; write('out/voice_held.wav', v)
# 2. music: the user's Reel 3 track; its triumphant section (beat 33.414 s) still lands on the end card; ducked under the voice, lifted at the end
m = read('../bridl360-reel3/ref/music.mp3', 33.414 - T_END, D); m = np.pad(m, ((0, max(0, int(D * SR) - len(m))), (0, 0)))[:int(D * SR)]
t = np.arange(len(m)) / SR; g = np.where(t < T_END - .08, -22.0, -9.0)
g = np.convolve(np.pad(g, (2400, 2400), mode='edge'), np.ones(4801) / 4801, 'valid')[:len(m)]
m = m * (10 ** (g / 20) * np.clip(t / .35, 0, 1) * np.clip((D - t) / .9, 0, 1))[:, None]; write('out/music_held.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice_held.wav', '-i', 'out/music_held.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=250[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

C = [  # (old voice time, kind, gain, what happens on screen) -- calm board version: fewer, softer sounds
    (1.34, 'pop', .5, '1 RULE chip on his raised finger'), (1.57, 'whoosh', .45, 'into the explainer board'),
    (1.75, 'tap', .35, 'GOOD corner'), (1.95, 'tap', .35, 'FAST corner'), (2.15, 'tap', .35, 'CHEAP corner'),
    (2.877, 'pop', .4, 'Saves money'), (3.497, 'pop', .4, 'Saves time'),
    (4.393, 'shine', .4, 'GOOD lights'), (5.083, 'shine', .4, 'FAST lights, edge glows'), (6.643, 'click', .45, 'CHEAP dims, row 1'),
    (7.443, 'click', .4, 'row 2: takes time'),
    (9.093, 'shine', .4, 'CHEAP lights'), (9.463, 'shine', .4, 'FAST lights'), (10.503, 'punch', .4, 'GOOD crossed, row 3'),
    (11.10, 'riser', .5, 'build into compromise'), (11.303, 'boom', .5, 'compromise: crack + B&W'),
    (13.437, 'punch', .5, 'all 3: red ring, not possible'),
    (15.45, 'click', .45, 'GOOD picked'), (15.62, 'click', .45, 'FAST picked'), (15.85, 'ding', .45, 'your pick badge'),
    (16.50, 'keys', .35, 'typing the comment'), (17.60, 'click', .45, 'comment posted'),
    (17.93, 'whoosh', .45, 'up to the shortlist'), (19.92, 'click', .4, 'shortlisted'), (20.62, 'ding', .5, 'shortlist sent'),
    (21.20, 'whoosh', .5, 'BRIDL360 end card'), (21.25, 'boom', .45, 'end card lands'),
]
cues = [dict(t=round(to_new(a), 3), type=k, g=gg, note=n) for a, k, gg, n in sorted(C)]
json.dump(cues, open('sfx_cues.json', 'w'), indent=1)
S = os.path.abspath('../bridl360-reel2-anim/inputs/sfx'); R = os.path.abspath('../sage-kollur-reel/inputs/sfx_ref')
MAP = {
    'pop': {'file': f'{R}/pop_infoghar.wav', 'role': 'pop', 'max_dur': 0.4},
    'swish': {'file': f'{R}/swish_infoghar.wav', 'role': 'whoosh', 'gain_db': -2},
    'whoosh': {'file': f'{S}/ts_inertia_whoosh.wav', 'role': 'whoosh'},
    'tap': {'file': f'{S}/ts_tap.wav', 'role': 'click'},
    'shutter': {'file': f'{S}/st_shutter.wav', 'role': 'camera'},
    'punch': {'file': f'{S}/st_punch.wav', 'role': 'hit', 'gain_db': -3},
    'boom': {'file': f'{S}/st_boom.wav', 'role': 'hit', 'max_dur': 1.4},
    'riser': {'file': f'{S}/st_riser.wav', 'role': 'riser', 'anchor': 'end'},
    'shine': {'file': f'{S}/ts_glass_shine.wav', 'role': 'chime', 'gain_db': -2},
    'ding': {'file': f'{S}/st_ding.wav', 'role': 'chime'},
    'click': {'file': f'{S}/st_mouse.wav', 'role': 'click'},
    'keys': {'file': f'{S}/ts_keys.wav', 'role': 'typing'},
}
json.dump(MAP, open('sfx_map.json', 'w'), indent=1)
print('cues', len(cues))
