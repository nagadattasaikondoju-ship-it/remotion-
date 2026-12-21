"""Sage Kollur reel: footage cards (9 Dec 2026) -> remotion/public/clips/*.mp4 (30 fps, no audio, CRF 14) + manifest.json.
Phone clips are other reels' screen recordings: crops remove their burned-in titles and the Instagram UI (measured on gridded frames:
FD/skyline title at 20-24 % height, Narsingi 8-14 %, ISB 17-23 %, mute icon ~95 %). The school clip uses text-free shots only.
The hospital clip is filmed sideways: transpose=2. Sage shots come from the 1312x738 screen recordings (cleaner than the 480p film).
python3 prep_clips.py"""
import os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
OUT = 'remotion/public/clips'; os.makedirs(OUT, exist_ok=True)
I = 'inputs'; W = f'{I}/screenrec_105605.mp4'; U = f'{I}/screenrec_110014.mp4'
PW, PH = 600, 822                     # portrait card (aspect 0.73)
LW, LH = 1280, 720                    # landscape card

# name: (src, [(in, out), ...], crop/extra filter (before scale) or None, kind)
CLIPS = {
    'tower_night':   (f'{I}/ref_a_1504.mp4', [(6.0, 9.5)], 'crop=iw*0.86:ih*0.62:iw*0.07:ih*0.29', 'p'),
    'fd_night':      (f'{I}/ref_a_1504.mp4', [(0.3, 3.9)], 'crop=iw*0.86:ih*0.62:iw*0.07:ih*0.29', 'p'),
    'narsingi':      (f'{I}/ref_b_1509.mp4', [(0.0, 3.6)], 'crop=iw*0.94:ih*0.74:iw*0.03:ih*0.17', 'p'),
    'school':        (f'{I}/ref_c_1514.mp4', [(21.95, 23.6), (13.45, 14.85)], 'crop=iw:ih*0.86:0:ih*0.05', 'p'),
    'hospital':      (f'{I}/refs/ref_d_204659.mp4', [(0.05, 1.1), (9.0, 10.6)], 'transpose=2,crop=iw*0.94:ih*0.90:0:ih*0.02', 'l'),
    'isb':           (f'{I}/refs/ref_e_205539.mp4', [(1.0, 2.35), (3.72, 5.1)], 'crop=iw:ih*0.66:0:ih*0.26', 'p'),
    'sage_pool':     (W, [(91.6, 94.6)], None, 'l'),
    'sage_poolvilla':(W, [(86.6, 91.4)], None, 'l'),
    'sage_villa':    (W, [(97.5, 101.1)], None, 'l'),
    'sage_row':      (W, [(79.1, 84.5)], None, 'l'),
    'sage_club':     (W, [(104.0, 108.0)], None, 'l'),
    'sage_street':   (W, [(156.6, 160.1)], None, 'l'),
    'sage_night':    (W, [(160.3, 169.3)], None, 'l'),
    'sage_logo':     (W, [(1.0, 4.6)], None, 'l'),
    'sage_sunrise':  (W, [(5.0, 11.9)], None, 'l'),
    'sage_sitepin':  (U, [(15.8, 20.9)], None, 'l'),
    'sage_aerial169':(U, [(28.4, 30.8)], 'setpts=PTS/0.7', 'l'),   # clean part only (developer text from 30.9 s), slowed 0.7x
}
man = {}
for name, (src, segs, crop, kind) in CLIPS.items():
    w, h = (PW, PH) if kind == 'p' else (LW, LH)
    fit = f'scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}'
    chain = ','.join(x for x in [crop, fit, 'unsharp=5:5:0.45:5:5:0.0', 'fps=30', 'format=yuv420p', 'setsar=1'] if x)
    parts = []
    for k, (a, b) in enumerate(segs):
        p = f'{OUT}/_{name}_{k}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', src, '-vf', chain, '-an',
                        '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', p], check=True)
        parts.append(p)
    dst = f'{OUT}/{name}.mp4'
    if len(parts) == 1: os.replace(parts[0], dst)
    else:
        open(f'{OUT}/_list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/_list.txt', '-c', 'copy', dst], check=True)
        for p in parts: os.remove(p)
        os.remove(f'{OUT}/_list.txt')
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst], capture_output=True, text=True).stdout)
    man[name] = dict(file=f'clips/{name}.mp4', w=w, h=h, dur=round(d, 3), kind=kind, cuts=[round(sum(b - a for a, b in segs[:i + 1]), 3) for i in range(len(segs) - 1)])
    print(name, man[name], flush=True)
# Telapur station board still -> portrait card
from PIL import Image
im = Image.open(f'{I}/img/telapur_station_board.png').convert('RGB'); s = max(PW / im.width, PH / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); x = (im.width - PW) // 2; y = (im.height - PH) // 2
im.crop((x, y, x + PW, y + PH)).save('remotion/public/clips/telapur.jpg', quality=92); man['telapur'] = dict(file='clips/telapur.jpg', w=PW, h=PH, kind='p', still=True)
json.dump(man, open('remotion/src/clips.json', 'w'), indent=1)
