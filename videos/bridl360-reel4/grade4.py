"""BRIDL360 reel 4 grade: the same clean studio look as the final reel 3 (one look, no mask, no LOOK B), tuned for this room.
Camera (measured): wall L 65-71 with b* +2.3, face L 16-17, black point L 4.5, brightest L 86.
Target: wall L ~92 neutral, face L ~42-48 warm-natural, true black, true white; single sharp frames (no frame blending).

python3 grade4.py          -> out/graded/<clip>.mp4 (1080x1920 30 fps, from each clip's first used second to its last)
python3 grade4.py --test   -> out/grade/before_after_<clip>.png"""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from edl import CLIPS, FOOT
OUT = 'out/graded'; REP = 'out/grade'; os.makedirs(OUT, exist_ok=True); os.makedirs(REP, exist_ok=True)
W0, H0 = 1080, 1920

def curve(pts):
    x, y = np.array(pts, np.float32).T
    xs = np.linspace(0, 100, 1001, dtype=np.float32); ys = np.interp(xs, x, y)
    ys = np.convolve(np.pad(ys, 20, mode='edge'), np.ones(41) / 41, 'valid'); return ys.astype(np.float32)
TONE = curve([(0, 0), (4.5, .8), (8, 6.5), (12, 21), (16.5, 42), (22, 51), (30, 60), (45, 72), (58, 84), (68, 92), (78, 96.5), (86, 99), (100, 100)])
def apply(lut, L): return lut[np.clip(L * 10, 0, 1000).astype(np.int32)]

def frame_at(clip, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', FOOT.format(clip), '-frames:v', '1', '-vf', 'transpose=1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(H0, W0, 3)

def wall_wb(clip, t):
    lab = cv2.cvtColor(frame_at(clip, t).astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    w = lab[300:800, 720:1000].reshape(-1, 3); return float(np.median(w[:, 1])), float(np.median(w[:, 2]))

def grade(rgb, wb):
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    L, A, Bb = lab[..., 0], lab[..., 1], lab[..., 2]
    L = cv2.bilateralFilter(L, 5, 2.0, 2)                              # very light deblock before the lift
    w = np.clip((L - 8) / 20, 0, 1)                                    # white balance, faded out in the blacks
    A = cv2.GaussianBlur(A, (0, 0), 1.0) - wb[0] * w; Bb = cv2.GaussianBlur(Bb, (0, 0), 1.0) - wb[1] * w
    L2 = apply(TONE, L)
    bright = np.clip((L2 - 70) / 18, 0, 1)
    skin = np.clip((A - 3) / 5, 0, 1) * np.clip((L2 - 18) / 10, 0, 1) * (1 - bright)      # warm-natural skin, b* towards +13
    A, Bb = A * 1.08 * (1 - .85 * bright) + 4.2 * skin, Bb * 1.08 * (1 - .85 * bright) + 7.0 * skin
    mid = np.clip(1 - np.abs(L2 - 45) / 55, 0, 1)
    d1 = L2 - cv2.GaussianBlur(L2, (0, 0), 1.0); d2 = L2 - cv2.GaussianBlur(L2, (0, 0), 3.0)
    L2 = L2 + np.clip(.75 * d1, -5, 5) + np.clip(.35 * d2 * mid, -5, 5)
    out = cv2.cvtColor(np.dstack([np.clip(L2, 0, 100), A, Bb]).astype(np.float32), cv2.COLOR_Lab2RGB)
    return np.clip(out * 255 + np.random.default_rng().uniform(-.5, .5, out.shape), 0, 255).astype(np.uint8)

def measure(rgb, cx, cy, w):
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    face = lab[int(cy - w * .3):int(cy + w * .2), int(cx - w * .3):int(cx + w * .3)].reshape(-1, 3); wall = lab[300:800, 720:1000].reshape(-1, 3)
    return {'face_L': round(float(np.median(face[:, 0])), 1), 'skin_a': round(float(np.median(face[:, 1])), 1), 'skin_b': round(float(np.median(face[:, 2])), 1),
            'wall_L': round(float(np.median(wall[:, 0])), 1), 'wall_a': round(float(np.median(wall[:, 1])), 2), 'wall_b': round(float(np.median(wall[:, 2])), 2),
            'black_L': round(float(np.percentile(lab[..., 0], .1)), 1), 'white_L': round(float(np.percentile(lab[..., 0], 99.9)), 1)}

if __name__ == '__main__':
    ft = json.load(open('out/face_track.json'))
    WB = {c: wall_wb(c, (a + b) / 2) for c, a, b in CLIPS}; print('wall a/b', {k: tuple(round(x, 2) for x in v) for k, v in WB.items()})
    if '--test' in sys.argv:
        from PIL import Image
        rows = []
        for c, a, b in CLIPS[:4:2] + CLIPS[4:5]:
            t = (a + b) / 2; f = frame_at(c, t); g = grade(f, WB[c]); r = min(ft[c], key=lambda r: abs(r[0] - t))
            print(c, 'BEFORE', measure(f, *r[1:])); print(c, 'AFTER ', measure(g, *r[1:]))
            cx, cy = r[1], r[2]
            cr = [cv2.resize(x[int(cy - 170):int(cy + 170), int(cx - 150):int(cx + 150)], (600, 680), interpolation=cv2.INTER_LANCZOS4) for x in (f, g)]
            rows.append(np.hstack([cv2.resize(f, (383, 680), interpolation=cv2.INTER_AREA), cv2.resize(g, (383, 680), interpolation=cv2.INTER_AREA)] + cr))
            Image.fromarray(f).save(f'{REP}/{c}_BEFORE.png'); Image.fromarray(g).save(f'{REP}/{c}_AFTER.png')
        Image.fromarray(np.vstack(rows)).save(f'{REP}/test_sheet.jpg', quality=92)
    else:
        for c, a, b in CLIPS:
            dst = f'{OUT}/{c}.mp4'
            if os.path.exists(dst): continue
            n = int((b - a) * 30) + 3
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.4f}', '-i', FOOT.format(c), '-t', f'{b - a + .3:.3f}', '-an', '-vf', 'transpose=1',
                                  '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W0}x{H0}', '-r', '30', '-i', '-',
                                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '4', '-pix_fmt', 'yuv444p', dst + '.part.mp4'], stdin=subprocess.PIPE)
            sz = W0 * H0 * 3
            for i in range(n):
                fb = p.stdout.read(sz); p.stdout.read(sz)                 # one frame of each 59.94 pair: sharp, no blending
                if len(fb) < sz: break
                enc.stdin.write(grade(np.frombuffer(fb, np.uint8).reshape(H0, W0, 3), WB[c]).tobytes())
            p.kill(); enc.stdin.close(); enc.wait(); os.replace(dst + '.part.mp4', dst); print('graded', c, flush=True)
