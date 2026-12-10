"""BRIDL360 talking-head grade (the user's GRADE_GUIDE, 8 Dec 2026): LOOK A "Studio Clean" by default, LOOK B
"Cinematic Pop" only on the hook (S1a) and the "compromise" close-up (end of S3). Applied to the camera files before
any graphics or upscaling.

Per output frame (30 fps):
 1. Normalise + temporal denoise: the two 59.94 fps source frames of each output frame are averaged.
 2. Chroma denoise (light).
 3. White balance: the wall's a*/b* are neutralised (a per-take constant, so there is no flicker).
 4. Subject mask: MODNet portrait matting (Apache-2.0, local), eroded 4 px, feathered 2.5 px, temporally smoothed.
 5. LOOK A / B curves and colour, separately on the subject and the background.
 6. Clarity: midtone local contrast, subject-weighted. Fine sharpening happens later, at output resolution.
 7. True black / true white, then dithered to 8 bits.

python3 grade.py            -> out/graded/<segment>.mp4 (1080x1920, 30 fps) + out/grade/report.json
python3 grade.py --test     -> before / A / B frames + face crops for review"""
import os, sys, json, subprocess, numpy as np, cv2, onnxruntime as ort
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.environ.setdefault('SC', '1')
import build as B

OUT = 'out/graded'; REP = 'out/grade'; os.makedirs(OUT, exist_ok=True); os.makedirs(REP, exist_ok=True)
SESS = ort.InferenceSession('/home/user/remotion-/tools/models/modnet/modnet.onnx', providers=['CPUExecutionProvider'])
W0, H0 = 1080, 1920

def matte(rgb):
    x = cv2.resize(rgb, (512, 896), interpolation=cv2.INTER_AREA).astype(np.float32) / 127.5 - 1
    a = SESS.run(None, {'input': x.transpose(2, 0, 1)[None]})[0][0, 0]
    return cv2.resize(a, (W0, H0), interpolation=cv2.INTER_LINEAR)
def guided(I, p, r=6, eps=2e-3):
    """He et al. guided filter: snaps the soft MODNet alpha to the real image edges (hair against the wall)"""
    bf = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mI, mp = bf(I), bf(p); cov = bf(I * p) - mI * mp; var = bf(I * I) - mI * mI
    a_ = cov / (var + eps); b_ = mp - a_ * mI
    return bf(a_) * I + bf(b_)
def refine(a, rgb=None):
    """snap to image edges, then shrink the edge 4 px and feather 2.5 px so the wall never receives the subject's lift"""
    if rgb is not None: a = guided(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255, a.astype(np.float32))
    a = np.clip((a - .5) * 1.7 + .5, 0, 1)                                 # firmer edge (MODNet's soft fringe caused a rim in LOOK B)
    a = cv2.erode(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    return np.clip(cv2.GaussianBlur(a, (0, 0), 2.5), 0, 1)

def curve(pts):
    x, y = np.array(pts, np.float32).T
    xs = np.linspace(0, 100, 1001, dtype=np.float32)
    ys = np.interp(xs, x, y)
    ys = np.convolve(np.pad(ys, 15, mode='edge'), np.ones(31) / 31, 'valid')     # smooth the knees (no banding steps)
    return ys.astype(np.float32)
def apply(lut, L): return lut[np.clip(L * 10, 0, 1000).astype(np.int32)]

LOOKS = {
 'A': dict(sub=curve([(0, 0), (4, 3.6), (10, 22), (18, 47), (25, 57), (40, 70), (60, 83), (78, 93), (90, 97), (100, 99.4)]),
           bg=curve([(0, 0), (15, 14), (30, 30), (50, 58), (65, 80), (76, 92), (88, 97), (100, 99.6)]),
           skin=(13.5, 16.5), bg_desat=.92, bg_warm=0.0, clar_s=.28, clar_b=.08, sat_s=1.07, vign=0.0, bloom=0.0),
 'B': dict(sub=curve([(0, 0), (4, 3.4), (10, 19), (18, 41), (28, 54), (45, 68), (65, 82), (80, 90), (100, 98)]),
           bg=curve([(0, 0), (15, 8.5), (40, 19.5), (76, 29.6), (90, 34.5), (100, 40)]),
           skin=(15.5, 26.0), bg_desat=.45, bg_warm=4.0, clar_s=.30, clar_b=.0, sat_s=1.08, vign=.25, bloom=.08),
}

def look_for(seg, t):
    if seg['name'] == 'S1a': return 'B'
    if seg['name'] == 'S3' and t >= B.t3_comp - .02: return 'B'
    return 'A'

def wb_weight(L):
    """how much of the wall's white-balance shift a tone gets: none in the blacks (they are neutral in camera and would turn blue),
    all of it from the mid-tones up"""
    return np.clip((L - 6) / 22, 0, 1)

_vig = None
def vignette():
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H0, 0:W0].astype(np.float32)
        r = np.sqrt(((xx - W0 / 2) / (W0 * .72)) ** 2 + ((yy - H0 * .45) / (H0 * .62)) ** 2)
        _vig = np.clip(r - .35, 0, 1) ** 1.6
    return _vig

def grade(rgb, a, look, P_, head_y=None):
    """rgb uint8 HxWx3, a subject alpha HxW, look 'A'/'B', P_ = per-take constants (white balance, skin offsets)"""
    Lk = LOOKS[look]
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    L, A_, B_ = lab[..., 0], lab[..., 1], lab[..., 2]
    L = cv2.bilateralFilter(L, 7, 3.5, 3)                                  # light luma denoise BEFORE the lift (the curve multiplies noise ~2.7x)
    # chroma denoise + white balance (wall to neutral)
    wsh = wb_weight(L)                                                     # the wall's white balance, faded out in the deep shadows
    A_ = cv2.GaussianBlur(A_, (0, 0), 1.1) - P_['wall_a'] * wsh; B_ = cv2.GaussianBlur(B_, (0, 0), 1.1) - P_['wall_b'] * wsh
    # subject: lift, neutral shirt, skin towards target, +saturation; background: lift/darken, neutral wall
    if look == 'B':                                                        # LOOK B pulls the wall down hard: where shirt and wall are both bright
        bright = np.clip((L - 55) / 15, 0, 1)                              # the soft matte edge would glow, so it is made crisp there
        a = a * (1 - bright) + np.clip((a - .5) / .12 + .5, 0, 1) * bright
        if head_y is not None:                                             # below the chin the background is the dark sofa: a bright patch
            hy = int(min(H0, max(0, head_y)))                              # touching him that the matte dropped is his shirt, not the wall
            wallish = ((L > 50) & (a < .5)).astype(np.uint8)
            n, lab = cv2.connectedComponents(wallish, connectivity=4)
            top = np.unique(lab[0][wallish[0] > 0])                        # the wall reaches the top of the frame
            near = cv2.dilate((a > .5).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
            cand = (wallish > 0) & ~np.isin(lab, top); cand[:hy] = False
            keep = np.unique(lab[cand & near]); isl = cand & np.isin(lab, keep)
            a = np.maximum(a, isl.astype(np.float32))
        a = cv2.GaussianBlur(a, (0, 0), .8)
    if head_y is not None:                                                 # edge decontamination: around the head, bright pixels in the soft edge are wall, not person
        hy = int(min(H0, max(0, head_y))); band = a[:hy] < .995
        a = a.copy(); a[:hy] = np.where(band, a[:hy] * (1 - np.clip((L[:hy] - 42) / 18, 0, 1)), a[:hy])
    Ls = apply(Lk['sub'], L * P_['expo']); Lb = apply(Lk['bg'], L)
    shirt = np.clip((L - 55) / 15, 0, 1)                                   # bright, near-neutral subject areas = the white shirt
    skin_w = np.exp(-((L - 19) / 14) ** 2) * (1 - shirt)                   # skin-tone luminance band of the source
    As = (A_ + skin_w * P_['skin_da']) * Lk['sat_s'] * (1 - .85 * shirt)
    Bs = (B_ + skin_w * P_['skin_db']) * Lk['sat_s'] * (1 - .85 * shirt)
    bw = np.clip((L - 55) / 17, 0, 1)                                      # wall-bright background areas lose their tint
    Ab = A_ * (1 - Lk['bg_desat'] * bw) * (1 - .45 * (look == 'B'))
    Bb = B_ * (1 - Lk['bg_desat'] * bw) * (1 - .45 * (look == 'B')) + Lk['bg_warm']
    L2 = Ls * a + Lb * (1 - a); A2 = As * a + Ab * (1 - a); B2 = Bs * a + Bb * (1 - a)
    # clarity: midtone local contrast (subject-weighted)
    det = L2 - cv2.GaussianBlur(L2, (0, 0), 10)
    mid = np.clip(1 - np.abs(L2 - 50) / 50, 0, 1) ** .6
    L2 = L2 + det * mid * (Lk['clar_s'] * a + Lk['clar_b'] * (1 - a)) * 1.6
    if Lk['vign']: L2 = L2 * (1 - Lk['vign'] * vignette() * (1 - a))
    if Lk['bloom']:                                                        # very soft subject glow, large radius, no halo
        hl = np.clip((L2 - 60) / 40, 0, 1) * a
        L2 = L2 + Lk['bloom'] * 100 * cv2.GaussianBlur(hl, (0, 0), 24) * a * (1 - L2 / 100)   # kept inside the subject
    L2 = np.clip(L2, 0, 100)
    out = cv2.cvtColor(np.dstack([L2, A2, B2]).astype(np.float32), cv2.COLOR_Lab2RGB)
    rng = np.random.default_rng()
    return np.clip(out * 255 + rng.uniform(-.5, .5, out.shape), 0, 255).astype(np.uint8)   # dither: no banding

def take_constants(take):
    """per-take white balance and skin offsets, measured once (no per-frame auto adjustments = no flicker)"""
    seg = next(s for s in B.SEG if s['take'] == take); t = (seg['a'] + seg['b']) / 2
    f = src_pair(take, t); a = matte(f)
    lab = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    wall = lab[(a < .05) & (lab[..., 0] > 55)]
    fx, fy = B.face(take, t); w = 170
    box = (slice(int(fy - w * .35), int(fy + w * .45)), slice(int(fx - w * .32), int(fx + w * .32)))
    face = lab[box][(a[box] > .9) & (lab[box][..., 0] > 8) & (lab[box][..., 0] < 60)]
    wa, wb = float(np.median(wall[:, 1])), float(np.median(wall[:, 2]))
    wf = float(wb_weight(np.median(face[:, 0])))
    fa, fb = float(np.median(face[:, 1])) - wa * wf, float(np.median(face[:, 2])) - wb * wf
    return dict(wall_a=wa, wall_b=wb, face_a=fa + wa, face_b=fb + wb, face_L=float(np.median(face[:, 0])), wall_L=float(np.median(wall[:, 0])),
                fa_wb=fa, fb_wb=fb, expo=float(np.clip(19.4 / float(np.median(face[:, 0])), .97, 1.2)))

def skin_offsets(Pc, look):
    tgt = LOOKS[look]['skin']; sat = LOOKS[look]['sat_s']
    return dict(Pc, skin_da=float(np.clip(tgt[0] / sat - Pc['fa_wb'], -8, 8)), skin_db=float(np.clip(tgt[1] / sat - Pc["fb_wb"], -4, 26)))

def src_pair(take, t):
    """the two 59.94 fps camera frames at output time t, averaged (temporal denoise)"""
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', B.FOOT.format(take), '-frames:v', '2', '-vf', 'transpose=1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = np.frombuffer(b, np.uint8).reshape(-1, H0, W0, 3).astype(np.float32)
    return np.clip(fr.mean(0) + .5, 0, 255).astype(np.uint8)

def measure(rgb, a, take, t):
    lab = cv2.cvtColor(rgb.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
    fx, fy = B.face(take, t); w = 170
    box = (slice(int(fy - w * .35), int(fy + w * .45)), slice(int(fx - w * .32), int(fx + w * .32)))
    face = lab[box][(a[box] > .9)]; face = face[(face[:, 0] > 12)]
    bg = lab[(a < .05)]; wall = bg[bg[:, 0] > np.percentile(bg[:, 0], 60)]
    L = lab[..., 0]
    return {'face_L': round(float(np.median(face[:, 0])), 1), 'skin_a': round(float(np.median(face[:, 1])), 1), 'skin_b': round(float(np.median(face[:, 2])), 1),
            'wall_L': round(float(np.median(wall[:, 0])), 1), 'wall_a': round(float(np.median(wall[:, 1])), 2), 'wall_b': round(float(np.median(wall[:, 2])), 2),
            'black_L': round(float(np.percentile(L, .1)), 1), 'white_L': round(float(np.percentile(L, 99.9)), 1)}

def run_segment(seg, Pc):
    n = seg['k1'] - seg['k0']
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{seg['a']:.4f}", '-i', B.FOOT.format(seg['take']), '-t', f"{n / 30 + .2:.3f}", '-an',
                          '-vf', 'transpose=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W0}x{H0}', '-r', '30', '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '4', '-pix_fmt', 'yuv444p', f"{OUT}/{seg['name']}.part.mp4"], stdin=subprocess.PIPE)
    prev = None; stats = []
    for i in range(n + 2):
        fr = []
        for _ in range(2):                                               # 59.94 -> 30: average each pair
            b = p.stdout.read(W0 * H0 * 3)
            if len(b) == W0 * H0 * 3: fr.append(np.frombuffer(b, np.uint8).reshape(H0, W0, 3).astype(np.float32))
        if not fr: break
        f = np.clip(np.mean(fr, 0) + .5, 0, 255).astype(np.uint8)
        a = matte(f); a = a if prev is None else .55 * a + .45 * prev; prev = a       # temporal smoothing: no edge flicker
        t = seg['t0'] + i / 30; lk = look_for(seg, t)
        ra = refine(a, f); g = grade(f, ra, lk, skin_offsets(Pc, lk), B.face(seg['take'], seg['a'] + i / 30)[1] + 95)
        enc.stdin.write(g.tobytes())
        if i % 20 == 0: stats.append(dict(t=round(t, 2), look=lk, **measure(g, ra, seg['take'], seg['a'] + i / 30))); print(seg['name'], i, '/', n, stats[-1], flush=True)
    p.kill(); enc.stdin.close(); enc.wait(); os.replace(f"{OUT}/{seg['name']}.part.mp4", f"{OUT}/{seg['name']}.mp4")
    return stats

def write_cube(Pc, path='out/grade/BRIDL360_LookA_global.cube', n=33):
    """LOOK A global part only (white balance + background curve, no mask) as a 3D LUT for future shoots in this room"""
    Lk = LOOKS['A']; g = np.linspace(0, 1, n, dtype=np.float32)
    bb, gg, rr = np.meshgrid(g, g, g, indexing='ij')
    rgb = np.stack([rr, gg, bb], -1).reshape(-1, 1, 3)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab); L = lab[..., 0]
    blend = np.clip((L - 30) / 40, 0, 1)                                 # darks follow the subject curve, brights the wall curve
    L2 = apply(Lk['sub'], L) * (1 - blend) + apply(Lk['bg'], L) * blend
    wsh = wb_weight(L)
    A2 = (lab[..., 1] - Pc['wall_a'] * wsh) * (1 - .6 * np.clip((L - 60) / 20, 0, 1)); B2 = (lab[..., 2] - Pc['wall_b'] * wsh) * (1 - .6 * np.clip((L - 60) / 20, 0, 1))
    out = np.clip(cv2.cvtColor(np.dstack([L2, A2, B2]).astype(np.float32), cv2.COLOR_Lab2RGB), 0, 1).reshape(-1, 3)
    with open(path, 'w') as f:
        f.write('TITLE "BRIDL360 LOOK A (global) - office sofa set"\nLUT_3D_SIZE %d\n' % n)
        for r_, g_, b_ in out: f.write(f'{r_:.6f} {g_:.6f} {b_:.6f}\n')

if __name__ == '__main__':
    takes = sorted({s['take'] for s in B.SEG}); PC = {tk: take_constants(tk) for tk in takes}
    print({k: {kk: round(v, 2) for kk, v in d.items()} for k, d in PC.items()})
    if '--test' in sys.argv:
        from PIL import Image, ImageDraw, ImageFont
        rows = []
        for take, t in [('1st', 6.0), ('3rd', 5.3), ('5th', 6.5)]:
            f = src_pair(take, t); a = refine(matte(f), f)
            imgs = [f] + [grade(f, a, lk, skin_offsets(PC[take], lk), B.face(take, t)[1] + 95) for lk in 'AB']
            for lab_, im in zip(['BEFORE', 'LOOK A', 'LOOK B'], imgs):
                Image.fromarray(im).save(f'{REP}/{take}_{t}_{lab_.replace(" ", "")}.png')
                print(take, lab_, measure(im, a, take, t))
            fx, fy = B.face(take, t)
            crops = [cv2.resize(im[int(fy - 170):int(fy + 170), int(fx - 150):int(fx + 150)], (450, 510), interpolation=cv2.INTER_LANCZOS4) for im in imgs]
            row = np.hstack([cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA) for im in imgs] + [np.pad(c, ((65, 65), (0, 0), (0, 0))) for c in crops])
            rows.append(row)
        Image.fromarray(np.vstack(rows)).save(f'{REP}/test_sheet.jpg', quality=90)
            # 1:1 edge check (hair + shoulder against the wall) in LOOK B
        f = src_pair('3rd', 5.3); a = refine(matte(f), f); fx, fy = B.face('3rd', 5.3); g = grade(f, a, 'B', skin_offsets(PC['3rd'], 'B'), fy + 95)
        Image.fromarray(np.hstack([g[int(fy - 160):int(fy + 40), int(fx - 200):int(fx + 200)], g[int(fy + 140):int(fy + 340), int(fx + 60):int(fx + 460)]])).resize((1600, 400)).save(f'{REP}/edge_check_B.png')
        write_cube(PC['1st'])
    else:
        report = {'constants': PC, 'segments': {}}
        for s in B.SEG:
            if os.path.exists(f"{OUT}/{s['name']}.mp4"): continue
            report['segments'][s['name']] = run_segment(s, PC[s['take']])
            json.dump(report, open(f'{REP}/report_{s["name"]}.json', 'w'), indent=1)
        write_cube(PC['1st'])
