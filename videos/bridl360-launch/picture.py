"""Pass 1: the picture only (footage, grades, Ken Burns, iris / dissolve / split transitions, the blue brand ground).
No text: all graphics are drawn per format in pass 2 (graphics.py).
  python3 picture.py [seg_index n_segs]    -> out/pic_<i>.mp4 (one segment of the timeline)
  DRAFT=1 ...                              -> 960x540 for previews
"""
import os, sys, subprocess, math
import numpy as np, cv2
import timeline as T

DRAFT = bool(os.environ.get('DRAFT'))
W, H = (960, 540) if DRAFT else (1920, 1080)
K = W / 1920
FPS = T.FPS
fi = lambda t: int(round(t * FPS))
ease = lambda u: u * u * (3 - 2 * u)
def ease_io(u): u = min(max(u, 0), 1); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2

# ---------------- grades (LUTs on 8-bit BGR)
def _curve(pts):
    x = np.arange(256) / 255; xs, ys = zip(*pts); return np.clip(np.interp(x, xs, ys) * 255, 0, 255).astype(np.uint8)
LUT_BW = _curve([(0, .02), (.18, .12), (.5, .5), (.82, .88), (1, .98)])
LUT_CON = _curve([(0, .015), (.2, .17), (.5, .5), (.8, .83), (1, .985)])
GRADES = {   # saturation, (b, g, r) gain, contrast LUT
    'green': (1.06, (0.99, 1.01, 1.00), LUT_CON),
    'warm':  (1.04, (0.96, 1.00, 1.04), LUT_CON),
    'real':  (0.88, (0.99, 1.00, 1.01), LUT_CON),
    'photo': (1.00, (0.98, 1.00, 1.02), LUT_CON),
}
VIG = None
def vignette(strength=.22):
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
        VIG = (1 - strength * np.clip(d, 0, 1) ** 2.2).astype(np.float32)[..., None]
    return VIG
rng = np.random.default_rng(7)
GRAIN = [rng.normal(0, 1, (H, W, 1)).astype(np.float32) for _ in range(6)]

def grade(f, g, t, k):
    if g in ('bw', 'bwdim', 'bw2c'):
        gray = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        bw = cv2.LUT(gray, LUT_BW).astype(np.float32)
        out = np.dstack([bw * 1.03, bw * 1.0, bw * 0.97])               # a breath of cool in the blacks / warm in the whites
        if g == 'bw2c':                                                 # colour arrives from the centre as the ring closes
            m = ease(min(max((t - 14.9) / 1.2, 0), 1))
            if m > 0:
                col = grade(f, 'warm', t, k).astype(np.float32)
                y, x = np.ogrid[0:H, 0:W]; d = np.sqrt((x - W / 2) ** 2 + (y - H / 2) ** 2) / (W * .62)
                a = np.clip((m * 1.25 - d) / .25, 0, 1)[..., None] * m
                out = out * (1 - a) + col * a
        if g == 'bwdim': out *= .42
        f2 = out
    else:
        sat, gain, lut = GRADES[g]
        f2 = cv2.LUT(f, lut).astype(np.float32)
        if sat != 1:
            gray = f2.mean(2, keepdims=True); f2 = gray + (f2 - gray) * sat
        f2 *= np.array(gain, np.float32)
    f2 = f2 * vignette()
    f2 += GRAIN[k % 6] * (3.2 if g and g.startswith('bw') else 1.8)
    return np.clip(f2, 0, 255).astype(np.uint8)

# ---------------- sources
class Img:
    def __init__(self, path, crop):
        im = cv2.imread(path)
        if crop: x, y, w, h = crop; im = im[y:y + h, x:x + w]
        self.im = im
    def frame(self, k): return self.im

class Vid:
    """Sequential reader from in-point `tin` at `speed` (setpts), scaled to W x H."""
    def __init__(self, path, tin, speed, skip_frames=0, nframes=10 ** 6):
        t0 = tin + skip_frames / FPS * speed
        vf = f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:flags=lanczos"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', path, '-an', '-vf', vf, '-frames:v', str(nframes),
                                   '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        self.last = None
    def frame(self, k):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return self.last

def kb(im, z, cx, cy):
    """Cover-fit the source into W x H, zoom z about focus (cx, cy) in source-relative coords. One resample."""
    h, w = im.shape[:2]; s = max(W / w, H / h) * z
    fx, fy = cx * w, cy * h
    tx = W / 2 - fx * s; ty = H / 2 - fy * s
    tx = min(0, max(W - w * s, tx)); ty = min(0, max(H - h * s, ty))
    M = np.float32([[s, 0, tx], [0, s, ty]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)

def blue_ground(k):
    """BRIDL360 blue (#004AAD) radial ground, deep at the edges, with fine grain."""
    if not hasattr(blue_ground, 'base'):
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W * .62)) ** 2 + ((y - H * .46) / (H * .75)) ** 2)
        c0 = np.array([173, 74, 0], np.float32); c1 = np.array([52, 16, 2], np.float32)
        a = np.clip(d, 0, 1)[..., None] ** 1.3
        blue_ground.base = c0 * (1 - a) + c1 * a
    return np.clip(blue_ground.base + GRAIN[k % 6] * 2.2, 0, 255).astype(np.uint8)

class Clip:
    def __init__(self, spec, f_from):
        (self.t0, self.t1, self.kind, self.src, self.tin, self.speed, self.g, self.z0, self.z1,
         self.c0, self.c1, self.trans, self.label) = spec
        self.f0, self.f1 = fi(self.t0), fi(self.t1)
        skip = max(0, f_from - self.f0)
        if self.kind == 'img': self.s = Img(self.src, self.tin)
        elif self.kind == 'vid': self.s = Vid(self.src, self.tin, self.speed, skip, self.f1 - self.f0 - skip + 2)
        elif self.kind == 'split':
            L = T.SPLIT_L; R = T.SPLIT_R
            self.sl = Img(L[1], L[2]); self.sr = Vid(R[1], R[2], R[3], skip, self.f1 - self.f0 - skip + 2)
    def render(self, k):
        t = k / FPS; u = (k - self.f0) / max(self.f1 - self.f0 - 1, 1); e = ease_io(u)
        if self.kind == 'blue': return blue_ground(k)
        if self.kind == 'split':
            half = W // 2
            l = kb(self.sl.frame(k), 1.03 + .04 * e, .5, .5)[:, W // 4:W // 4 + half]
            r = kb(self.sr.frame(k), 1.02 + .03 * e, .5, .5)[:, W // 4:W // 4 + half]
            full = np.zeros((H, W, 3), np.uint8); full[:, :half] = l; full[:, half:] = r
            gl = grade(full, 'green', t, k); gr = grade(full, 'warm', t, k)
            l, r = gl[:, :half], gr[:, half:]
            out = np.zeros((H, W, 3), np.uint8)
            s = ease_io(min((t - self.t0) / T.TRANS_DUR['slide'], 1))      # the two halves slide in from the sides
            ox = int(round((1 - s) * half))
            if ox < half:
                out[:, :half - ox] = l[:, ox:]
                out[:, half + ox:] = r[:, :half - ox]
            return out
        z = self.z0 + (self.z1 - self.z0) * e
        cx = self.c0[0] + (self.c1[0] - self.c0[0]) * e; cy = self.c0[1] + (self.c1[1] - self.c0[1]) * e
        return grade(kb(self.s.frame(k), z, cx, cy), self.g, t, k)

def iris_radius(t, t0):
    """Shared with pass 2: the ring opens from the logo ring to past the corners."""
    u = ease_io((t - t0) / T.TRANS_DUR['iris']); rmax = math.hypot(960, 540) + 40
    return T.IRIS_R0 + (rmax - T.IRIS_R0) * u

def composite(prev, cur, clip, k):
    t = k / FPS; d = T.TRANS_DUR.get(clip.trans, 0)
    if prev is None or d == 0 or t >= clip.t0 + d: return cur
    u = (t - clip.t0) / d
    if clip.trans in ('dissolve', 'fadein'):
        a = ease(u); return cv2.addWeighted(prev, 1 - a, cur, a, 0)
    if clip.trans == 'iris':
        r = iris_radius(t, clip.t0) * K
        m = np.zeros((H, W), np.float32); cv2.circle(m, (W // 2, H // 2), int(r), 1.0, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
        return (prev * (1 - m) + cur * m).astype(np.uint8)
    return cur

def render_range(f_a, f_b, out_path):
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '14' if DRAFT else '6', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv444p', out_path],
                           stdin=subprocess.PIPE)
    clips = {}
    for k in range(f_a, f_b):
        t = k / FPS
        active = [i for i, c in enumerate(T.CLIPS) if fi(c[0]) <= k < fi(c[1])]
        for i in active:
            if i not in clips: clips[i] = Clip(T.CLIPS[i], k)
        for i in list(clips):
            if i not in active: clips.pop(i)
        frame = None
        if not active: frame = np.zeros((H, W, 3), np.uint8)
        prev = None
        for i in active:   # in timeline order: a later clip transitions over the earlier one
            cur = clips[i].render(k)
            if k == fi(T.CLIPS[i][0]) and T.CLIPS[i][11] == 'fadein' and T.CLIPS[i][0] == 0: prev = np.zeros_like(cur)
            frame = composite(prev if prev is not None else (np.zeros_like(cur) if T.CLIPS[i][11] == 'fadein' else None), cur, clips[i], k)
            prev = frame
        enc.stdin.write(np.ascontiguousarray(frame).tobytes())
    enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    N = fi(T.T_END)
    if len(sys.argv) == 3:
        i, n = int(sys.argv[1]), int(sys.argv[2])
        a, b = N * i // n, N * (i + 1) // n
        render_range(a, b, f'out/pic_{i}.mp4'); print('segment', i, a, b)
    elif len(sys.argv) == 2 and sys.argv[1] == 'stills':
        for t in [1.0, 3.5, 11.0, 15.6, 22.5, 24.5, 36.5, 46.0, 52.0]:
            k = fi(t); active = [c for c in T.CLIPS if fi(c[0]) <= k < fi(c[1])]
            frame = Clip(active[-1], k).render(k); cv2.imwrite(f'out/still_{t:05.1f}.jpg', frame)
        print('stills')
