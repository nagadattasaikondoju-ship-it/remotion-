"""BRIDL360 reel 4, natural-light grade (9 Dec 2026, user: "the colour correction is worsening it when I zoom in").
grade4 lifted the face from L 16 to 42 with a steep curve: the camera's compression blocks became blotches, the sharpening drew halos.
This grade:
 1. motion-adaptive temporal denoise: each output frame = the two 59.94 fps camera frames averaged ONLY where nothing moves
    (wall, still face), the single frame where something moves -> less noise, no motion blur
 2. white balance on the wall (faded out in the blacks), light chroma denoise
 3. a gentle, smooth lift in 16-bit float: face to L ~32-36 (natural indoor light), wall to ~89, shadows keep beard detail,
    highlights roll off (shirt keeps its folds) -- no flattening filter
 4. natural colour: +5 % saturation, a touch of warmth in skin tones only
 5. edge-aware sharpening: only real edges above the noise floor, clamped so it cannot draw halos
python3 grade5.py [--test] -> out/graded5/<clip>.mp4"""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from edl import CLIPS, FOOT
OUT = 'out/graded5'; os.makedirs(OUT, exist_ok=True); os.makedirs('out/grade5', exist_ok=True)
W0, H0 = 1080, 1920

def curve(pts):
    x, y = np.array(pts, np.float32).T; xs = np.linspace(0, 100, 4001, dtype=np.float32)
    ys = np.interp(xs, x, y)                                            # linear, then smoothed: no kinks = no banding
    k = np.exp(-np.linspace(-2.5, 2.5, 161) ** 2); k /= k.sum()
    return np.convolve(np.pad(ys, 80, mode='edge'), k, 'valid').astype(np.float32)
TONE = curve([(0, 0), (4, 1.5), (10, 11), (16.5, 33), (24, 44), (35, 55), (50, 67), (62, 78), (70, 86.5), (80, 93), (90, 97.5), (100, 99.5)])
def apply(L): return TONE[np.clip(L * 40, 0, 4000).astype(np.int32)]

def wall_wb(clip, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', FOOT.format(clip), '-frames:v', '1', '-vf', 'transpose=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    lab = cv2.cvtColor(np.frombuffer(b, np.uint8).reshape(H0, W0, 3).astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    w = lab[300:800, 720:1000].reshape(-1, 3); return float(np.median(w[:, 1])), float(np.median(w[:, 2]))

def temporal(f1, f2):
    d = cv2.GaussianBlur(np.abs(f1 - f2).max(2), (0, 0), 2.0)
    w = np.clip(1 - (d - 3) / 9, 0, 1)[..., None] * .5                   # 0.5 = full average where static
    return f1 * (1 - w) + f2 * w

def grade(f1, f2, wb):
    rgb = temporal(f1.astype(np.float32), f2.astype(np.float32)) / 255
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab); L, A, Bb = lab[..., 0], lab[..., 1], lab[..., 2]
    w = np.clip((L - 8) / 20, 0, 1)
    A = cv2.GaussianBlur(A, (0, 0), 1.2) - wb[0] * w; Bb = cv2.GaussianBlur(Bb, (0, 0), 1.2) - wb[1] * w
    L2 = apply(L)
    skin = np.clip((A - 3) / 6, 0, 1) * np.clip((L2 - 15) / 10, 0, 1) * np.clip((80 - L2) / 10, 0, 1)
    bright = np.clip((L2 - 75) / 15, 0, 1)
    A = A * 1.05 * (1 - .8 * bright) + 1.5 * skin; Bb = Bb * 1.05 * (1 - .8 * bright) + 2.5 * skin
    # edge-aware sharpening: detail above the noise floor only, clamped (no halos)
    base = cv2.GaussianBlur(L2, (0, 0), 1.1); d = L2 - base
    gate = np.clip((np.abs(d) - .6) / 1.2, 0, 1)
    L2 = L2 + np.clip(.55 * d * gate, -2.5, 2.5)
    out = cv2.cvtColor(np.dstack([np.clip(L2, 0, 100), A, Bb]).astype(np.float32), cv2.COLOR_Lab2RGB)
    return np.clip(out * 255 + np.random.default_rng().uniform(-.5, .5, out.shape), 0, 255).astype(np.uint8)

def pair(clip, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', FOOT.format(clip), '-frames:v', '2', '-vf', 'transpose=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = np.frombuffer(b, np.uint8).reshape(-1, H0, W0, 3); return fr[0], fr[1]

if __name__ == '__main__':
    WB = {c: wall_wb(c, (a + b) / 2) for c, a, b in CLIPS}
    if '--test' in sys.argv:
        from PIL import Image
        f1, f2 = pair('2nd', 6.5); g = grade(f1, f2, WB['2nd']); Image.fromarray(g).save('out/grade5/test_2nd.png')
        lab = cv2.cvtColor(g.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
        print('wall', np.round(np.median(lab[300:800, 720:1000].reshape(-1, 3), 0), 1), 'black/white', round(float(np.percentile(lab[..., 0], .1)), 1), round(float(np.percentile(lab[..., 0], 99.9)), 1))
    else:
        only = sys.argv[1].split(',') if len(sys.argv) > 1 and not sys.argv[1].startswith('-') else None   # parallel workers: python3 grade5.py 3rd,4th
        for c, a, b in CLIPS:
            if only and c not in only: continue
            dst = f'{OUT}/{c}.mp4'
            if os.path.exists(dst): continue
            n = int((b - a) * 30) + 3
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.4f}', '-i', FOOT.format(c), '-t', f'{b - a + .3:.3f}', '-an', '-vf', 'transpose=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W0}x{H0}', '-r', '30', '-i', '-',
                                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '4', '-pix_fmt', 'yuv444p', dst + '.part.mp4'], stdin=subprocess.PIPE)
            sz = W0 * H0 * 3
            for i in range(n):
                b1 = p.stdout.read(sz); b2 = p.stdout.read(sz)
                if len(b1) < sz: break
                f1 = np.frombuffer(b1, np.uint8).reshape(H0, W0, 3); f2 = np.frombuffer(b2, np.uint8).reshape(H0, W0, 3) if len(b2) == sz else f1
                enc.stdin.write(grade(f1, f2, WB[c]).tobytes())
            p.kill(); enc.stdin.close(); enc.wait(); os.replace(dst + '.part.mp4', dst); print('graded', c, flush=True)
