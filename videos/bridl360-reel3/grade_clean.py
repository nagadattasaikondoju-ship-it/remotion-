"""BRIDL360 reel 3 grade, revision 3 (user, 8 Dec 2026): ONE clean studio look, no LOOK B, no subject mask.
Matches the user's "AFTER (grade recipe)" frame: neutral white wall, natural skin, true black and white, crisp.

Per output frame (30 fps): the nearest single 59.94 fps camera frame (no frame blending = no motion blur),
then a global grade in Lab:
 1. white balance: the wall's a*/b* removed (one constant per take, faded out in the blacks so they stay neutral)
 2. tone curve: lifts the face and mids, wall to L ~93, black point kept, top end to true white
 3. skin/subject saturation +8 %, wall-bright tones desaturated
 4. detail: light chroma denoise only (no luma smoothing), then a two-radius sharpen (fine + micro-contrast)
Output: out/graded_clean/<segment>.mp4 (1080x1920, yuv444p, near-lossless).

python3 grade_clean.py          -> all segments
python3 grade_clean.py --test   -> before/after frames + 2x face crops in out/grade_clean/"""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.environ.setdefault('SC', '1')
import build as B

OUT = 'out/graded_clean'; REP = 'out/grade_clean'; os.makedirs(OUT, exist_ok=True); os.makedirs(REP, exist_ok=True)
W0, H0 = 1080, 1920
# face clean-up: Real-ESRGAN general-x4v3 (BSD-3, local) on the face area only, x4 then back to native = compression blocks gone,
# real detail kept; blended in with a soft ellipse so there is no edge
sys.path.insert(0, os.path.join(HERE, '../../tools'))
import torch, upscale_realesr as U
from safetensors.torch import load_file
torch.set_num_threads(int(os.environ.get('THREADS', os.cpu_count())))
_M = U.SRVGGNetCompact(); _M.load_state_dict(load_file(U.WEIGHTS)); _M.eval(); _M = _M.to(torch.bfloat16)
FW, FH = 400, 480
_ell = np.zeros((FH, FW), np.float32); cv2.ellipse(_ell, (FW // 2, int(FH * .47)), (int(FW * .36), int(FH * .40)), 0, 0, 360, 1.0, -1)
ELL = cv2.GaussianBlur(_ell, (0, 0), 22)[..., None]
def face_clean(rgb, fx, fy):
    x0 = int(np.clip(fx - FW / 2, 0, W0 - FW)); y0 = int(np.clip(fy - FH * .5, 0, H0 - FH))
    patch = rgb[y0:y0 + FH, x0:x0 + FW]
    t = torch.from_numpy(np.ascontiguousarray(patch)).permute(2, 0, 1)[None].to(torch.bfloat16) / 255
    with torch.inference_mode(): y = _M(t).float().clamp(0, 1)[0].permute(1, 2, 0).numpy()
    up = cv2.resize(y * 255, (FW, FH), interpolation=cv2.INTER_AREA)
    out = rgb.astype(np.float32).copy(); out[y0:y0 + FH, x0:x0 + FW] = patch * (1 - ELL) + up * ELL
    return np.clip(out + .5, 0, 255).astype(np.uint8)

def curve(pts):
    x, y = np.array(pts, np.float32).T
    xs = np.linspace(0, 100, 1001, dtype=np.float32); ys = np.interp(xs, x, y)
    ys = np.convolve(np.pad(ys, 20, mode='edge'), np.ones(41) / 41, 'valid')
    return ys.astype(np.float32)
# camera: face L 17-24, wall L 76-80, brightest L ~90
TONE = curve([(0, 0), (3, 2.6), (8, 12), (14, 28), (20, 42), (28, 53), (40, 64), (55, 77), (68, 87), (77, 93), (86, 97.5), (100, 100)])
def apply(lut, L): return lut[np.clip(L * 10, 0, 1000).astype(np.int32)]

def take_wb(take):
    seg = next(s for s in B.SEG if s['take'] == take)
    f = frame_at(take, (seg['a'] + seg['b']) / 2)
    lab = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    wall = lab[150:500, 650:1000].reshape(-1, 3)                     # plain wall above his shoulder (no person there)
    return float(np.median(wall[:, 1])), float(np.median(wall[:, 2]))

def grade(rgb, wb, face_xy=None):
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    L, A, Bb = lab[..., 0], lab[..., 1], lab[..., 2]
    L = cv2.bilateralFilter(L, 5, 2.0, 2)                              # very light deblock before the lift (the curve amplifies blocks)
    w = np.clip((L - 6) / 22, 0, 1)                                    # white balance faded out in the blacks
    A = cv2.GaussianBlur(A, (0, 0), 1.0) - wb[0] * w; Bb = cv2.GaussianBlur(Bb, (0, 0), 1.0) - wb[1] * w   # light chroma denoise
    L2 = apply(TONE, L)
    bright = np.clip((L2 - 70) / 18, 0, 1)                             # wall / shirt range: clean neutral
    sat = 1.08 * (1 - .85 * bright)
    skin = np.clip((A - 4) / 6, 0, 1) * np.clip((L2 - 18) / 10, 0, 1) * (1 - bright)   # warm-natural skin: b* towards +13
    A, Bb = A * sat, Bb * sat + 6.5 * skin
    if face_xy is not None and os.environ.get('FACE_AI'):              # off: on this footage it made skin look painted (tested 8 Dec)
                                                                       # AI face clean-up on the graded tones, before sharpening
        pre = cv2.cvtColor(np.dstack([np.clip(L2, 0, 100), A, Bb]).astype(np.float32), cv2.COLOR_Lab2RGB)
        cl = face_clean(np.clip(pre * 255 + .5, 0, 255).astype(np.uint8), *face_xy)
        lab2 = cv2.cvtColor(cl.astype(np.float32) / 255, cv2.COLOR_RGB2Lab); L2, A, Bb = lab2[..., 0], lab2[..., 1], lab2[..., 2]
    # detail: fine sharpen (radius ~1 px) + micro-contrast (radius 3 px), mid-tones weighted, clamped to avoid halos
    mid = np.clip(1 - np.abs(L2 - 45) / 55, 0, 1)
    d1 = L2 - cv2.GaussianBlur(L2, (0, 0), 1.0); d2 = L2 - cv2.GaussianBlur(L2, (0, 0), 3.0)
    L2 = L2 + np.clip(.75 * d1, -5, 5) + np.clip(.35 * d2 * mid, -5, 5)
    out = cv2.cvtColor(np.dstack([np.clip(L2, 0, 100), A, Bb]).astype(np.float32), cv2.COLOR_Lab2RGB)
    return np.clip(out * 255 + np.random.default_rng().uniform(-.5, .5, out.shape), 0, 255).astype(np.uint8)

def frame_at(take, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', B.FOOT.format(take), '-frames:v', '1', '-vf', 'transpose=1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(H0, W0, 3)

def measure(rgb, take, t):
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab); fx, fy = B.face(take, t)
    face = lab[int(fy - 40):int(fy + 40), int(fx - 45):int(fx + 45)].reshape(-1, 3); wall = lab[150:500, 650:1000].reshape(-1, 3)
    sk = face[(face[:, 0] > 25)]
    return {'face_L': round(float(np.median(face[:, 0])), 1), 'skin_a': round(float(np.median(sk[:, 1])), 1), 'skin_b': round(float(np.median(sk[:, 2])), 1),
            'wall_L': round(float(np.median(wall[:, 0])), 1), 'wall_a': round(float(np.median(wall[:, 1])), 2), 'wall_b': round(float(np.median(wall[:, 2])), 2),
            'black_L': round(float(np.percentile(lab[..., 0], .1)), 1), 'white_L': round(float(np.percentile(lab[..., 0], 99.9)), 1)}

def run_segment(seg, wb):
    n = seg['k1'] - seg['k0']
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{seg['a']:.4f}", '-i', B.FOOT.format(seg['take']), '-t', f"{n / 30 + .2:.3f}", '-an',
                          '-vf', 'transpose=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W0}x{H0}', '-r', '30', '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '4', '-pix_fmt', 'yuv444p', f"{OUT}/{seg['name']}.part.mp4"], stdin=subprocess.PIPE)
    sz = W0 * H0 * 3; stats = []
    for i in range(n + 2):
        b = p.stdout.read(sz); p.stdout.read(sz)                        # keep one frame of each 59.94 pair: sharp, no blending
        if len(b) < sz: break
        g = grade(np.frombuffer(b, np.uint8).reshape(H0, W0, 3), wb, B.face(seg['take'], seg['a'] + i / 30)); enc.stdin.write(g.tobytes())
        if i % 30 == 0: stats.append(dict(t=round(seg['t0'] + i / 30, 2), **measure(g, seg['take'], seg['a'] + i / 30)))
    p.kill(); enc.stdin.close(); enc.wait(); os.replace(f"{OUT}/{seg['name']}.part.mp4", f"{OUT}/{seg['name']}.mp4")
    return stats

if __name__ == '__main__':
    WB = {tk: take_wb(tk) for tk in sorted({s['take'] for s in B.SEG})}; print('wall a/b', WB)
    if '--test' in sys.argv:
        from PIL import Image
        rows = []
        for take, t in [('1st', 6.0), ('3rd', 4.0), ('5th', 6.5)]:
            fx, fy = B.face(take, t); f = frame_at(take, t); g = grade(f, WB[take], (fx, fy))
            print(take, 'BEFORE', measure(f, take, t)); print(take, 'AFTER ', measure(g, take, t))
            Image.fromarray(f).save(f'{REP}/{take}_{t}_BEFORE.png'); Image.fromarray(g).save(f'{REP}/{take}_{t}_AFTER.png')
            cr = [cv2.resize(x[int(fy - 170):int(fy + 170), int(fx - 150):int(fx + 150)], (600, 680), interpolation=cv2.INTER_LANCZOS4) for x in (f, g)]
            rows.append(np.hstack([cv2.resize(f, (383, 680), interpolation=cv2.INTER_AREA), cv2.resize(g, (383, 680), interpolation=cv2.INTER_AREA)] + cr))
        Image.fromarray(np.vstack(rows)).save(f'{REP}/test_sheet.jpg', quality=92)
    else:
        rep = {'wall_ab': WB, 'segments': {}}
        for s in B.SEG:
            if os.path.exists(f"{OUT}/{s['name']}.mp4"): continue
            rep['segments'][s['name']] = run_segment(s, WB[s['take']]); print(s['name'], rep['segments'][s['name']][0], flush=True)
            json.dump(rep, open(f"{REP}/report_{s['name']}.json", 'w'), indent=1)
