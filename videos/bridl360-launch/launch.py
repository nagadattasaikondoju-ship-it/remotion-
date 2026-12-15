"""BRIDL360 launch film renderer (reference style: black-and-white search, colour on the city, the brand stamped on textures,
serif project blocks, black serif end card). No voiceover: typography carries the story.
  python3 launch.py master|cut30|cut15 [seg nseg]   -> out/<edit>_<seg>.mp4 (16:9 picture with all type)
  python3 launch.py <edit> stills t1 t2 ...         -> out/s_<edit>_<t>.jpg
  DRAFT=1 -> 960x540
"""
import os, sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import clips as CL, edits as ED

DRAFT = bool(os.environ.get('DRAFT'))
W, H = (960, 540) if DRAFT else (1920, 1080)
SC = W / 1920
FPS = 30
fi = lambda t: int(round(t * FPS))
def clamp(u): return min(max(u, 0.0), 1.0)
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eio(u): u = clamp(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2

# ---------------------------------------------------------------- sources
EXTRA = {   # crops of the brochure images used as separate clips
    'VB-TOWER': ('img/vib_day2.jpg', (430, 0, 760, 428), 'CGI'),
    'VB-NIGHTTOWER': ('img/vib_night.jpg', (980, 0, 780, 439), 'CGI'),
    'VB-NIGHTWIDE': ('img/vib_night_wide.jpg', (0, 120, 1240, 698), 'CGI'),
    'PAPER': ('img/paper.jpg', (0, 250, 1153, 649), 'graphic'),
}
def source(cid):
    if cid in EXTRA: p, crop, typ = EXTRA[cid]; return ('img', p, crop, typ)
    c = CL.CLIPS[cid]
    if isinstance(c[0], str) and c[0].endswith('.mp4'): return ('vid', c[0], c[1], c[2])
    return ('img', c[0], c[1], c[2])

_imgs = {}
def load_img(p, crop):
    k = (p, crop)
    if k not in _imgs:
        im = cv2.imread(p)
        if crop: x, y, w, h = crop; im = im[y:y + h, x:x + w]
        _imgs[k] = im
    return _imgs[k]

class Vid:
    def __init__(self, path, t0, speed=1.0):
        vf = f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:flags=lanczos"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', path, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.last = None
    def read(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return self.last
    def close(self):
        try: self.p.kill()
        except Exception: pass

def kb(im, z, cx, cy):
    h, w = im.shape[:2]; s = max(W / w, H / h) * z
    tx = W / 2 - cx * w * s; ty = H / 2 - cy * h * s
    tx = min(0, max(W - w * s, tx)); ty = min(0, max(H - h * s, ty))
    return cv2.warpAffine(im, np.float32([[s, 0, tx], [0, s, ty]]), (W, H), flags=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA,
                          borderMode=cv2.BORDER_REFLECT)

# ---------------------------------------------------------------- grades
def _curve(pts):
    x = np.arange(256) / 255; xs, ys = zip(*pts); return np.clip(np.interp(x, xs, ys) * 255, 0, 255).astype(np.uint8)
LUT_BW = _curve([(0, 0), (.12, .04), (.35, .27), (.5, .5), (.7, .76), (.88, .95), (1, 1)])     # the reference's hard monochrome
LUT_COL = _curve([(0, .01), (.2, .16), (.5, .5), (.8, .84), (1, .99)])
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - .32 * np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414, 0, 1) ** 2.0).astype(np.float32)[..., None]
SHADOW_TEAL = np.array([1.035, 1.0, 0.97], np.float32)
rng = np.random.default_rng(3)
GRAIN = [rng.normal(0, 1, (H, W, 1)).astype(np.float32) for _ in range(8)]

def grade(f, g, k):
    if g == 'bw':
        y = cv2.LUT(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), LUT_BW).astype(np.float32)
        out = np.dstack([y, y, y]); gr = 5.0
    else:
        out = cv2.LUT(f, LUT_COL).astype(np.float32)
        lum = out.mean(2, keepdims=True); sat = .94 if g == 'col' else .9
        out = lum + (out - lum) * sat
        lw = np.clip(lum / 255, 0, 1)                    # teal shadows, warm highlights (light touch)
        out = out * (SHADOW_TEAL * (1 - lw) + np.array([.96, 1.0, 1.045], np.float32) * lw)
        gr = 2.4
    out = out * VIG + GRAIN[k % 8] * gr
    return np.clip(out, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- type
F = 'fonts/'
FONTS = {'pl': F + 'Poppins-Light.ttf', 'pli': F + 'LightItalic', 'pr': F + 'Poppins-Regular.ttf', 'pm': F + 'Poppins-Medium.ttf',
         'pmi': F + 'Poppins-MediumItalic.ttf', 'psb': F + 'Poppins-SemiBold.ttf', 'pb': F + 'Poppins-Bold.ttf', 'pi': F + 'Poppins-Italic.ttf',
         'pfd': (F + 'PlayfairDisplay-VF.ttf', 'Regular'), 'cg': (F + 'CormorantGaramond-VF.ttf', 'Medium'), 'cgs': (F + 'CormorantGaramond-VF.ttf', 'SemiBold')}
FONTS['pli'] = F + 'Poppins-LightItalic.ttf'
WHITE = (255, 255, 255); ACCENT = (255, 150, 74)          # BGR: #4A96FF, the BRIDL360 blue lifted to read on footage
SOFT = (225, 225, 225)
_fc = {}
def font(key, px):
    k = (key, px)
    if k not in _fc:
        spec = FONTS[key]
        if isinstance(spec, tuple):
            f = ImageFont.truetype(spec[0], px); f.set_variation_by_name(spec[1])
        else: f = ImageFont.truetype(spec, px)
        _fc[k] = f
    return _fc[k]
LN = ['lnum']
_sc = {}
def sprite(text, key, size, track=0.0, color=WHITE, shadow=.5):
    k = (text, key, size, track, color, shadow, SC)
    if k in _sc: return _sc[k]
    px = max(6, int(round(size * SC))); f = font(key, px); sp = track * px
    wid = int(sum(f.getlength(c, features=LN) for c in text) + sp * max(len(text) - 1, 0)) + 12
    asc, desc = f.getmetrics(); hh = asc + desc + 12
    im = Image.new('L', (wid, hh), 0); d = ImageDraw.Draw(im); x = 6
    for c in text: d.text((x, 6), c, font=f, fill=255, features=LN); x += f.getlength(c, features=LN) + sp
    a = np.asarray(im, np.float32) / 255
    sh = cv2.GaussianBlur(a, (0, 0), max(1.2, px * .08)) * shadow if shadow else None
    _sc[k] = (a, sh, np.array(color, np.float32)); return _sc[k]
def tw(s): return s[0].shape[1] / SC
def put(fr, spr, x, y, alpha=1.0, anchor='l', dy=0.0, blur=0.0):
    if alpha <= .003: return
    a, sh, col = spr
    if blur > .3:
        a = cv2.GaussianBlur(a, (0, 0), blur * SC); sh = cv2.GaussianBlur(sh, (0, 0), blur * SC) if sh is not None else None
    h, w = a.shape
    X = int(round(x * SC)) - (w // 2 if anchor == 'c' else (w if anchor == 'r' else 0)); Y = int(round((y + dy) * SC))
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H)
    if x1 <= x0 or y1 <= y0: return
    sa = a[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    if sh is not None: reg *= (1 - sh[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha)
    reg[:] = reg * (1 - sa) + col * sa
def hline(fr, x0, x1, y, alpha, color=WHITE, th=1.4):
    if alpha <= .003 or x1 <= x0: return
    Y0 = int(y * SC); t = max(1, int(round(th * SC)))
    fr[Y0:Y0 + t, max(0, int(x0 * SC)):min(W, int(x1 * SC))] = fr[Y0:Y0 + t, max(0, int(x0 * SC)):min(W, int(x1 * SC))] * (1 - alpha * .9) + np.array(color, np.float32) * alpha * .9

def words_in(fr, t, t0, t1, text, key, size, x, y, anchor='l', color=WHITE, track=0.0, stagger=.07, rise=22, dur=.6, shadow=.5):
    """SaaS-style reveal: each word rises, sharpens from a blur and fades in, staggered; the line fades up on exit."""
    if t < t0 or t > t1 + .01: return
    out = ease((t1 - t) / .35); ws = text.split(' ')
    sps = [sprite(w_, key, size, track, color, shadow) for w_ in ws]; pad = 12 / SC
    spc = font(key, max(6, int(round(size * SC)))).getlength(' ') / SC * .92 + track * size * 1.4
    total = sum(tw(s) - pad for s in sps) + spc * (len(ws) - 1)
    cx = x - (total / 2 if anchor == 'c' else (total if anchor == 'r' else 0))
    for i, s in enumerate(sps):
        u = (t - t0 - i * stagger) / dur
        if u > 0:
            e = eout(u); put(fr, s, cx - pad / 2, y, e * out, 'l', (1 - e) * rise - (1 - out) * 10, (1 - e) * 9)
        cx += tw(s) - pad + spc

# ---------------------------------------------------------------- the BRIDL360 mark
_t = cv2.imread('img/bridl_logo_tile.png', cv2.IMREAD_GRAYSCALE)
_m = (_t > 150).astype(np.float32)[55:357, 78:332]
MARK = cv2.GaussianBlur((cv2.resize(cv2.GaussianBlur(_m, (0, 0), .8), None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC) > .5).astype(np.float32), (0, 0), 1.0)
_mk = {}
def mark_mask(hgt):
    hp = max(8, int(hgt * SC))
    if hp not in _mk: _mk[hp] = cv2.resize(MARK, (int(MARK.shape[1] * hp / MARK.shape[0]), hp), interpolation=cv2.INTER_AREA)
    return _mk[hp]
def blend_mask(fr, m, cx, cy, alpha, color=WHITE):
    h, w = m.shape; X = int(cx * SC - w / 2); Y = int(cy * SC - h / 2)
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H)
    if x1 <= x0 or y1 <= y0: return
    A = m[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    reg[:] = reg * (1 - A) + np.array(color, np.float32) * A

_lockup = None
def lockup():
    """Mark above the bold wordmark (like the reference's stamped logo), as one full-frame mask."""
    global _lockup
    if _lockup is None:
        m = np.zeros((H, W), np.float32); mk = mark_mask(300); h, w = mk.shape
        X = W // 2 - w // 2; Y = int(H * .40 - h / 2); m[Y:Y + h, X:X + w] = mk
        s = sprite('BRIDL360', 'pb', 112, .06, WHITE, 0)[0]; sh, sw = s.shape
        X2 = W // 2 - sw // 2; Y2 = int(H * .62); m[Y2:Y2 + sh, X2:X2 + sw] = np.maximum(m[Y2:Y2 + sh, X2:X2 + sw], s)
        _lockup = m
    return _lockup

def stamp(tex, mode, k):
    """The lockup pressed into a texture: engrave (cut into stone/wood/concrete), ink (printed on paper),
    glass (frosted), light (lighter on a dark ground)."""
    m = lockup(); f = tex.astype(np.float32)
    if mode == 'ink':
        return np.clip(f * (1 - .62 * m[..., None]), 0, 255).astype(np.uint8)
    if mode == 'glass':
        b = cv2.GaussianBlur(m, (0, 0), 2 * SC)[..., None]
        return np.clip(f * (1 - .25 * b) + 235 * .55 * b, 0, 255).astype(np.uint8)
    if mode == 'light':
        b = cv2.GaussianBlur(m, (0, 0), 1.5 * SC)[..., None]
        return np.clip(f * (1 - .3 * b) + 255 * .42 * b, 0, 255).astype(np.uint8)
    mb = cv2.GaussianBlur(m, (0, 0), 1.6 * SC); d = max(1, int(3 * SC))
    sh = np.roll(np.roll(mb, d, 0), d, 1) - np.roll(np.roll(mb, -d, 0), -d, 1)     # light from the top left
    out = f * (1 - .38 * m[..., None]) + (np.clip(sh, -1, 1) * 70)[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def blue_tex(k):
    if not hasattr(blue_tex, 'b'):
        n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2) * 10
        weave = (np.sin(np.arange(W) * .9)[None, :] * np.sin(np.arange(H) * .9)[:, None] * 6).astype(np.float32)
        base = np.array([173, 74, 0], np.float32)[None, None, :] * (VIG[..., 0][..., None] * 1.1)
        blue_tex.b = np.clip(base + (n + weave)[..., None], 0, 255).astype(np.uint8)
    return blue_tex.b

# ---------------------------------------------------------------- shots
class Shot:
    def __init__(self, spec, k_from):
        self.t0, self.t1, self.cid, self.o = spec
        self.f0, self.f1 = fi(self.t0), fi(self.t1); self.v = None; self.v2 = None
        o = self.o; skip = max(0, k_from - self.f0) / FPS
        cid = o.get('tex', self.cid) if self.cid == 'STAMP' else self.cid
        if cid == 'BR-WOODLOGO': cid = 'SW-DOOR'
        self.src = None
        if cid not in ('BLACK', 'FLASH', 'END', 'SPLIT', 'BLUE'):
            self.src = source(cid)
            if self.src[0] == 'vid':
                tin = o.get('tin', self.src[2]); sp = o.get('sp', 1.0)
                self.v = Vid(self.src[1], tin + skip * sp, sp)
        if self.cid == 'SPLIT':
            self.v = Vid(CL.B1, 169.5 + skip, 1.0)
        if o.get('sketch'):
            self.sk = cv2.cvtColor(load_img('img/vib_sketch.jpg', None), cv2.COLOR_BGR2GRAY)
    def frame(self, k):
        o = self.o; t = k / FPS; u = (k - self.f0) / max(self.f1 - self.f0 - 1, 1); e = eio(u) if self.f1 - self.f0 > 6 else u
        z0, z1 = o.get('z', (1.0, 1.05)); f = o.get('f', (.5, .5, .5, .5))
        z = z0 + (z1 - z0) * e; cx = f[0] + (f[2] - f[0]) * e; cy = f[1] + (f[3] - f[1]) * e
        g = o.get('g', 'col')
        if self.cid == 'BLACK' or self.cid == 'END': return np.zeros((H, W, 3), np.uint8)
        if self.cid == 'FLASH': return np.full((H, W, 3), 238, np.uint8)
        if self.cid == 'SPLIT':
            l = kb(load_img('img/vib_night.jpg', (300, 0, 1000, 1152)), 1.03 + .03 * e, .5, .5)
            r = kb(self.v.read(), 1.02 + .02 * e, .5, .5)
            out = np.zeros((H, W, 3), np.uint8); out[:, :W // 2] = l[:, W // 4:W // 4 + W // 2]; out[:, W // 2:] = r[:, W // 4:W // 4 + W // 2]
            out = grade(out, 'col', k); out[:, W // 2 - max(1, int(SC)):W // 2 + max(1, int(SC))] = 235
            return out
        if self.cid == 'STAMP' and o.get('tex') == 'BLUE': base = blue_tex(k)
        elif self.v is not None: base = kb(self.v.read(), z, cx, cy)
        else: base = kb(load_img(self.src[1], self.src[2]), z, cx, cy)
        if o.get('inv'): base = 255 - base   # the line drawing as white lines on black (reads like a blueprint, takes white type)
        if o.get('blur'): base = cv2.GaussianBlur(base, (0, 0), o['blur'] * SC)
        if o.get('blur_y'):   # a fast tilt: vertical motion blur
            kl = max(3, int(o['blur_y'] * SC * (1 - abs(u - .5) * 1.2)) | 1); ker = np.zeros((kl, 1), np.float32); ker[:] = 1 / kl
            base = cv2.filter2D(base, -1, ker)
        if not (self.cid == 'STAMP' and o.get('tex') == 'BLUE'): base = grade(base, g, k)
        if o.get('sketch'):   # the architect's line drawing drawn over the real site, left to right
            sk = kb(cv2.cvtColor(255 - self.sk, cv2.COLOR_GRAY2BGR), 1.1, .5, .55).astype(np.float32)
            wipe = np.clip((np.arange(W)[None, :] / W - (u * 1.4 - .2)) / -.12, 0, 1)[..., None]
            b = base.astype(np.float32); s_ = sk * .85 * wipe
            base = np.clip(255 - (255 - b) * (255 - s_) / 255, 0, 255).astype(np.uint8)
        if self.cid == 'STAMP': base = stamp(base, o.get('mode', 'engrave'), k)
        if self.cid == 'BR-WOODLOGO':   # the mark backlit on the teak door
            m = lockup(); glow = cv2.GaussianBlur(m, (0, 0), 14 * SC) * .9 + m
            a = ease((t - self.t0) / .25)
            base = np.clip(base.astype(np.float32) * (1 - .25 * m[..., None] * a) + np.array([175, 215, 255], np.float32) * glow[..., None] * .55 * a, 0, 255).astype(np.uint8)
        if o.get('fade_out') and t > o['fade_out']:
            base = (base * (1 - ease((t - o['fade_out']) / (self.t1 - o['fade_out'])))).astype(np.uint8)
        return base
    def close(self):
        if self.v: self.v.close()

def label_for(cid):
    if cid in ('BLACK', 'FLASH', 'END', 'STAMP', 'SPLIT', 'BLUE'): return None
    if cid == 'BR-WOODLOGO': return '*Artistic impression'
    typ = source(cid)[3]
    if typ == 'REAL': return 'Actual site footage  ·  Sage by Raghava, 2026'
    if 'stock' in typ or typ == 'photo' or typ == 'graphic': return '*Representative image'
    return '*Artistic impression'

SCRIM_BL = (np.clip(1 - np.sqrt(((xx - 0) / (W * .62)) ** 2 + ((yy - H) / (H * .55)) ** 2), 0, 1) ** 1.3 * .55).astype(np.float32)[..., None]
SCRIM_C = (np.clip(1 - np.sqrt(((xx - W / 2) / (W * .5)) ** 2 + ((yy - H * .44) / (H * .3)) ** 2), 0, 1) ** 1.2 * .42).astype(np.float32)[..., None]
SCRIM_TR = (np.clip(1 - np.sqrt(((xx - W) / (W * .55)) ** 2 + ((yy - 0) / (H * .5)) ** 2), 0, 1) ** 1.3 * .5).astype(np.float32)[..., None]
def scrim(fr, m, a):
    if a > .003: fr *= (1 - m * a)

# ---------------------------------------------------------------- text layer
def text_layer(fr, t, items, shot):
    for t0, t1, kind, d in items:
        if not (t0 - .01 <= t <= t1 + .02): continue
        sa = ease((t - t0 + .05) / .4) * ease((t1 - t) / .35)
        if kind in ('pair', 'lt', 'block', 'serif'): scrim(fr, SCRIM_BL, sa)
        elif kind in ('center', 'tagline'): scrim(fr, SCRIM_C, sa)
        elif kind == 'hero': scrim(fr, SCRIM_BL, sa * .6)
        if kind == 'hero':       # "Great homes / aren't found in a single search." (the reference's "Great design" layout)
            xb = 1830 - tw(sprite(d['b'], 'pfd', 210))
            words_in(fr, t, t0, t1, d['a'], 'pl', 76, xb + 14, 168, 'l', ACCENT, stagger=0)
            words_in(fr, t, t0 + .12, t1, d['b'], 'pfd', 210, xb, 196, 'l', WHITE, stagger=0, rise=26, dur=.8)
            words_in(fr, t, t0 + .45, t1, d['c'], 'pli', 44, 112, 762, 'l', WHITE, stagger=.06)
            words_in(fr, t, t0 + .62, t1, d['d'], 'pmi', 60, 108, 808, 'l', WHITE, stagger=.08)
        elif kind == 'pair':
            words_in(fr, t, t0, t1, d['a'], 'pli', 44, 112, 778, 'l', WHITE, stagger=.06)
            words_in(fr, t, t0 + .18, t1, d['b'], 'pmi', 60, 108, 824, 'l', WHITE, stagger=.08)
            if d.get('note'): words_in(fr, t, t0 + .5, t1, d['note'], 'pl', 20, 112, 912, 'l', SOFT, stagger=.02, track=.05)
        elif kind == 'lt':       # the reference's name lower third ("Hafeez Contractor")
            words_in(fr, t, t0, t1, d['a'], 'psb', 84, 112, 742, 'l', ACCENT, stagger=0)
            wa = tw(sprite(d['a'], 'psb', 84))
            words_in(fr, t, t0 + .1, t1, d['b'].strip(), 'psb', 84, 112 + wa - 12 + (18 if d['b'].startswith(' ') else 0), 742, 'l', WHITE, stagger=0)
            words_in(fr, t, t0 + .3, t1, d['c'], 'pr', 32, 116, 850, 'l', WHITE, stagger=.04)
        elif kind == 'serif':
            words_in(fr, t, t0, t1, d['a'], 'pl', 44, 112, 700, 'l', WHITE, stagger=.06)
            words_in(fr, t, t0 + .3, t1, d['b'], 'pfd', 150, 104, 748, 'l', WHITE, stagger=0, rise=26, dur=.8)
        elif kind == 'center':
            words_in(fr, t, t0, t1, d['a'], 'pfd', 120, 960, 450, 'c', WHITE, stagger=.1, rise=24, dur=.7)
        elif kind == 'tagline':
            words_in(fr, t, t0, t1, d['a'], 'pfd', 104, 960, 400, 'c', WHITE, stagger=.1, rise=24, dur=.75)
            words_in(fr, t, t0 + .55, t1, d['b'], 'pli', 46, 960, 545, 'c', WHITE, stagger=.08)
        elif kind == 'block':   # the reference's project name block, bottom left: serif caps, a rule with the mark, a sub line
            a = ease((t - t0) / .5) * ease((t1 - t) / .35)
            s = sprite(d['name'], 'cg', 66, .03, WHITE, .55); put(fr, s, 70, 905, a, 'l', (1 - eout((t - t0) / .6)) * 14)
            wn = tw(s); ln = wn * eout((t - t0 - .15) / .6)
            hline(fr, 76, 76 + ln * .45, 1000, a); hline(fr, 76 + wn * .55, 76 + wn * .55 + ln * .45, 1000, a)
            blend_mask(fr, mark_mask(22), 76 + wn * .5, 1001, a * eout((t - t0 - .4) / .4))
            cur = None
            for ts, sub in d['subs']:
                if t >= ts - .02: cur = (ts, sub)
            if cur:
                ts, sub = cur; nxt = [x for x in d['subs'] if x[0] > ts]
                te = min(nxt[0][0], t1) if nxt else t1
                words_in(fr, t, max(ts, t0) + .1, te, sub, 'pm', 19, 76, 1012, 'l', WHITE, stagger=.03, rise=10, dur=.45, track=.24)

def bug(fr, t, a=.88):
    """The reference keeps its logo top-right throughout: ours is the mark above BRIDL360."""
    blend_mask(fr, mark_mask(40), 1792, 52, a)
    put(fr, sprite('BRIDL360', 'psb', 17, .14, WHITE, .4), 1792, 76, a, 'c')

def endcard(fr, t, t0):
    def L(i, txt, key, size, y, track=0, col=WHITE):
        a = ease((t - t0 - i * .1) / .6); put(fr, sprite(txt, key, size, track, col, 0), 960, y, a, 'c', (1 - eout((t - t0 - i * .1) / .7)) * 8)
    L(0, 'BRIDL360', 'cg', 88, 300, .04)
    a = ease((t - t0 - .1) / .6); hline(fr, 960 - 260, 960 - 26, 420, a * .8); hline(fr, 960 + 26, 960 + 260, 420, a * .8)
    blend_mask(fr, mark_mask(26), 960, 421, a)
    L(1, '•  CURATED HOMES, HYDERABAD  •', 'cg', 34, 444, .1)
    L(2, "SILPA'S RV VIBHUMAN   |   SAGE BY RAGHAVA", 'pm', 18, 502, .26)
    L(3, 'S E E    E V E R Y    S I D E', 'pl', 30, 600, .35)
    L(4, '+91 99666 96961   ·   @bridl360', 'pr', 34, 668)
    L(5, 'ALL IMAGES AND VIDEOS ARE FOR ILLUSTRATIVE AND REPRESENTATIONAL PURPOSES ONLY.  TS RERA: P02400004756  ·  P01100008686', 'pl', 14, 730, .03, SOFT)

def compose(edit, k, shots_open):
    E = ED.EDITS[edit]; t = k / FPS
    act = [s for s in E['shots'] if fi(s[0]) <= k < fi(s[1])]
    if not act: return np.zeros((H, W, 3), np.uint8)
    spec = act[-1]; key = (spec[0], spec[2])
    if key not in shots_open: shots_open[key] = Shot(spec, k)
    for kk in list(shots_open):
        if kk != key: shots_open.pop(kk).close()
    sh = shots_open[key]; fr = sh.frame(k).astype(np.float32)
    if spec[2] == 'END': endcard(fr, t, spec[0]); return np.clip(fr, 0, 255).astype(np.uint8)
    fo = spec[3].get('fade_out'); dim = 1 - ease((t - fo) / (spec[1] - fo)) if fo and t > fo else 1.0
    if spec[2] not in ('BLACK', 'FLASH', 'STAMP', 'BR-WOODLOGO'): bug(fr, t, .88 * dim)
    text_layer(fr, t, E['text'], spec)
    lab = label_for(spec[2])
    if lab: put(fr, sprite(lab, 'pl', 15, .03, SOFT, .4), 72, 1044, .78 * dim)
    return np.clip(fr, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    edit = sys.argv[1]; E = ED.EDITS[edit]; N = fi(E['dur'])
    os.makedirs('out', exist_ok=True)
    if sys.argv[2:3] == ['stills']:
        for tt in [float(x) for x in sys.argv[3:]]:
            so = {}; img = compose(edit, fi(tt), so); [s.close() for s in so.values()]
            cv2.imwrite(f'out/s_{edit}_{tt:05.2f}.jpg', img)
        sys.exit()
    seg, nseg = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    a, b = N * seg // nseg, N * (seg + 1) // nseg
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16' if DRAFT else '7', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv444p',
                            f'out/{edit}_{seg}.mp4'], stdin=subprocess.PIPE)
    so = {}
    for k in range(a, b): enc.stdin.write(compose(edit, k, so).tobytes())
    for s in so.values(): s.close()
    enc.stdin.close(); enc.wait(); print(edit, seg, a, b)
