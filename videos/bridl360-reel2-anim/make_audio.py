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

C = [  # (time, kind, gain, what happens on screen) -- V2 shot list
    (0.95, 'swish', .5, 'Jio SIM insert zooms in'), (1.30, 'tap', .55, 'glitch to NO SIGNAL'), (1.66, 'whoosh', .55, 'whip to Ambani'), (1.72, 'pop', .45, 'calling banner drops'),
    (3.00, 'shutter', .7, 'flash: punch-in on his face, B&W (Ledu kada)'), (3.00, 'punch', .5, 'punch-in weight'),
    (3.80, 'whoosh', .6, 'up into the phone animation'), (4.44, 'pop', .5, 'Jio Service Center card'), (5.62, 'click', .4, 'Fixing'), (6.24, 'ding', .55, 'Fixed / Problem solved'),
    (7.20, 'swish', .55, 'zoom into Hyderabad drone'), (8.45, 'whoosh', .55, 'whip to the builder pitch'), (10.16, 'swish', .55, 'zoom into the project aerial'),
    (11.58, 'click', .45, 'pro 1'), (11.84, 'click', .45, 'pro 2'), (12.04, 'click', .45, 'pro 3'),
    (12.82, 'boom', .7, 'glitch to B&W: the cons'), (13.95, 'punch', .6, 'HIDDEN stamp'), (14.55, 'whoosh', .5, 'drop to the worried buyer'),
    (17.10, 'riser', .7, 'confusion builds into the colour return'), (17.12, 'shine', .6, 'flash: colour returns, the advisor'),
    (17.76, 'pop', .5, 'BRIDL360 card'), (18.28, 'click', .5, 'Connected'),
    (19.46, 'whoosh', .6, 'map zooms out to the whole city'), (20.14, 'whoosh', .5, 'map dives in to the west corridor'), (20.55, 'pop', .55, 'pin drops'),
    (21.40, 'whoosh', .55, 'whip to the project row'), (22.0, 'click', .45, 'shortlisted 1'), (22.4, 'click', .45, 'shortlisted 2'),
    (23.92, 'whoosh', .5, 'up to the steps'), (24.0, 'click', .45, 'negotiation ticked'), (24.3, 'click', .45, 'documentation ticked'), (24.55, 'click', .45, 'registration ticked'),
    (25.76, 'punch', .55, 'BRIDL360 handles it stamp'), (26.34, 'tap', .5, 'hard cut to the handshake deal'), (27.96, 'shine', .5, 'easy'),
    (28.62, 'tap', .4, 'hard cut back to him'), (30.02, 'keys', .45, 'typing EASY'), (30.84, 'click', .55, 'comment sent'),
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
