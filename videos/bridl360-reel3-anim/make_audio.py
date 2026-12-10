"""BRIDL360 Reel 3 (animated cut) sound: the processed voice and the music bed from the Reel 3 cut (same 24.0 s timeline:
out/voice.wav + out/music_bed.wav, copied from ../bridl360-reel3/out), ducked, plus the SFX cue list for the house pipeline
(real-sfx from_cues + mix, earshot critique). SFX are the user's own picks: the two SFX packs they sent (cut into
../bridl360-reel2-anim/inputs/sfx/, local only) and the info.ghar pop/swish.
  python3 make_audio.py -> out/bed.wav, sfx_cues.json, sfx_map.json"""
import os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music_bed.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=250[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

C = [  # (time, kind, gain, what happens on screen)
    (1.34, 'pop', .55, '1 RULE chip on his raised finger'), (1.57, 'whoosh', .6, 'zoom into the triangle board'),
    (1.62, 'tap', .4, 'GOOD corner'), (1.78, 'tap', .4, 'FAST corner'), (1.94, 'tap', .4, 'CHEAP corner'),
    (2.23, 'swish', .5, 'whip to the rupee notes'), (2.877, 'pop', .5, 'Money saved'), (3.217, 'swish', .5, 'whip to the clock'), (3.50, 'ding', .5, 'Time saved'),
    (4.33, 'whoosh', .55, 'zoom into the villa (good)'), (4.393, 'pop', .45, 'GOOD lights'), (5.083, 'whoosh', .5, 'fast drone run'), (5.09, 'pop', .45, 'FAST lights'),
    (6.20, 'punch', .55, 'glitch to the CHEAP tag'), (6.64, 'click', .5, 'CHEAP crossed out'),
    (7.02, 'swish', .5, 'up to the crane timelapse'), (7.88, 'swish', .45, 'whip to the price chart'),
    (9.03, 'whoosh', .55, 'zoom into the cheap + fast board'), (9.093, 'pop', .45, 'CHEAP lights'), (9.463, 'pop', .45, 'FAST lights'),
    (10.50, 'punch', .5, 'glitch to the cracked wall: GOOD crossed'), (11.10, 'riser', .65, 'build into compromise'), (11.10, 'shutter', .6, 'flash: punch on his face'),
    (11.303, 'boom', .6, 'compromise: crack + B&W'),
    (12.27, 'whoosh', .5, 'up to all three'), (12.617, 'tap', .4, 'GOOD tries'), (12.857, 'tap', .4, 'FAST tries'), (13.097, 'tap', .4, 'CHEAP tries'),
    (13.44, 'boom', .7, 'triangle shatters (ivvaleru)'), (13.50, 'punch', .5, 'NOT POSSIBLE stamp'),
    (14.00, 'shine', .5, 'triangle rebuilds'), (15.45, 'click', .5, 'GOOD picked'), (15.62, 'click', .5, 'FAST picked'), (15.85, 'ding', .45, 'Good + Fast badge'),
    (16.17, 'tap', .4, 'hard cut back to him'), (16.50, 'keys', .4, 'typing the comment'), (17.60, 'click', .5, 'comment posted'),
    (17.93, 'whoosh', .55, 'up to the shortlist cards'), (18.94, 'punch', .5, 'BEST stamp'), (19.92, 'click', .45, 'shortlisted'), (20.62, 'ding', .55, 'shortlist sent'),
    (21.20, 'whoosh', .6, 'BRIDL360 end card'), (21.25, 'boom', .5, 'end card lands'),
]
cues = [dict(t=round(a, 3), type=k, g=gg, note=n) for a, k, gg, n in sorted(C)]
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
