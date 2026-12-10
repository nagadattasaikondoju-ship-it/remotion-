"""BRIDL360 Reel 2 (animated cut) sound: the processed voice from Reel 2 v2 (same timeline), the reel's own music ducked under it,
and the SFX cue list for the house pipeline (real-sfx from_cues + mix, earshot critique).
SFX are the user's own picks: the two SFX packs they sent (cut into inputs/sfx/, local only) and the info.ghar pop/swish.
  python3 make_audio.py -> out/bed.wav, sfx_cues.json, sfx_map.json"""
import os, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR = 48000; D = 35.4
R2 = '../bridl360-reels/out/reel2_v2'
def read(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32).reshape(-1, 2).copy(); n = int(D * SR); return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
def write(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p],
                                input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
os.makedirs('out', exist_ok=True)
v = read(f'{R2}/voice.wav'); write('out/voice.wav', v)
m = read(f'{R2}/music.wav'); t = np.arange(len(m)) / SR
g = np.where(t < 32.45, -6.0, 0.0)                                      # the reel's music is already low; lifted for the end card
g = np.convolve(np.pad(g, (4800, 4800), mode='edge'), np.ones(9601) / 9601, 'valid')[:len(m)]
m = m * (10 ** (g / 20) * np.clip((D - t) / 1.0, 0, 1))[:, None]; write('out/music.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=300[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

C = [  # (time, kind, gain, what happens on screen)
    (0.45, 'pop', .55, 'Jio SIM card pops up'), (1.08, 'tap', .5, 'card glitches to NO SIGNAL'), (1.72, 'pop', .55, 'calling Mukesh Ambani'),
    (2.85, 'shutter', .7, 'punch-in on his eyebrow raise (Ledu kada)'), (2.85, 'punch', .5, 'punch-in weight'),
    (3.75, 'whoosh', .65, 'into the animation: phone, no service'), (4.30, 'pop', .5, 'Service Center card'), (6.14, 'ding', .55, 'Problem solved'),
    (7.20, 'swish', .6, 'cut to Hyderabad drone'), (8.40, 'whoosh', .6, "builder's brochure flies in"),
    (11.50, 'click', .45, 'pro 1 ticked'), (11.72, 'click', .45, 'pro 2 ticked'), (11.94, 'click', .45, 'pro 3 ticked'),
    (12.80, 'boom', .7, 'B&W: the cons appear'), (13.95, 'punch', .6, 'HIDDEN stamp'),
    (17.10, 'riser', .7, 'confusion builds into the colour return'), (17.12, 'shine', .6, 'colour returns: BRIDL360 advisor'),
    (18.26, 'pop', .5, 'Contact -> Connected'), (19.52, 'swish', .5, 'budget + location'), (20.06, 'pop', .55, 'pin drops'),
    (21.42, 'swish', .5, 'project cards'), (22.14, 'click', .45, 'shortlisted 1'), (22.50, 'click', .45, 'shortlisted 2'),
    (23.92, 'swish', .5, 'steps'), (24.08, 'click', .45, 'negotiation ticked'), (24.60, 'click', .45, 'documentation ticked'), (24.86, 'click', .45, 'registration ticked'),
    (25.22, 'punch', .55, 'BRIDL360 handles it stamp'), (26.34, 'whoosh', .55, 'villa sunrise'), (27.96, 'shine', .5, 'easy'),
    (28.40, 'swish', .5, 'back to him'), (30.02, 'keys', .45, 'typing EASY'), (30.84, 'click', .55, 'comment sent'),
    (32.45, 'whoosh', .6, 'BRIDL360 end card'), (32.50, 'boom', .55, 'end card lands'),
]
cues = [dict(t=round(a, 3), type=k, g=gg, note=n) for a, k, gg, n in sorted(C)]
json.dump(cues, open('sfx_cues.json', 'w'), indent=1)
S = os.path.abspath('inputs/sfx'); R = os.path.abspath('../sage-kollur-reel/inputs/sfx_ref')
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
