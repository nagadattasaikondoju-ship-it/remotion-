"""BRIDL360 portfolio film (v3): BRIDL360 is the hero; Sage by Raghava and Silpa's RV Vibhuman are its portfolio.
Cut on the bars of the original score (score.py, 112 BPM, bar = 2.1429 s). Bold kinetic type carries the story; no voiceover.
  FMT=169|916 python3 portfolio.py master|cut30|cut15 [seg nseg]  -> out/v3_<fmt>_<edit>_<seg>.mp4
  FMT=169|916 python3 portfolio.py <edit> stills t1 t2 ...        -> out/v3s_<fmt>_<edit>_<t>.jpg
  DRAFT=1 -> half resolution.  916 = the 16:9 film across the middle of a 9:16 frame, with the type set large above and below it.
"""
import os, sys, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import clips as CL
BAR = 4 * 60 / 112                      # the score's bar (score.py: 112 BPM)
PLANS = {'master': [0] * 28, 'cut30': [0] * 14, 'cut15': [0] * 7}

DRAFT = bool(os.environ.get('DRAFT')); FMT = os.environ.get('FMT', '169')
SC = .5 if DRAFT else 1.0
PW, PH = int(1920 * SC), int(1080 * SC)                      # the 16:9 picture plate
if FMT == '169': CW, CH, PX, PY, PS = PW, PH, 0, 0, 1.0
else: CW, CH = int(1080 * SC), int(1920 * SC); PS = 1080 / 1920; PX, PY = 0, int(656 * SC)
DW, DH = (1920, 1080) if FMT == '169' else (1080, 1920)      # design units (= pixels at full resolution)
FPS = 30
fi = lambda t: int(round(t * FPS))
def clamp(u): return min(max(u, 0.0), 1.0)
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eout5(u): u = clamp(u); return 1 - (1 - u) ** 5
def eio(u): u = clamp(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2

# ------------------------------------------------------------------ sources
EXTRA = {'VB-TOWER': ('img/vib_day2.jpg', (430, 0, 760, 428), 'CGI'), 'VB-NIGHTTOWER': ('img/vib_night.jpg', (980, 0, 780, 439), 'CGI'),
         'VB-NIGHTWIDE': ('img/vib_night_wide.jpg', (0, 120, 1240, 698), 'CGI')}
def source(cid):
    if cid in EXTRA: p, crop, typ = EXTRA[cid]; return ('img', p, crop, typ)
    c = CL.CLIPS[cid]
    if isinstance(c[0], str) and c[0].endswith('.mp4'): return ('vid', c[0], c[1], c[2])
    return ('img', c[0], c[1], c[2])
_imgs = {}
def load_img(p, crop):
    if (p, crop) not in _imgs:
        im = cv2.imread(p)
        if crop: x, y, w, h = crop; im = im[y:y + h, x:x + w]
        _imgs[(p, crop)] = im
    return _imgs[(p, crop)]
class Vid:
    def __init__(self, path, t0, speed=1.0):
        vf = f"setpts=PTS/{speed},fps={FPS},scale={PW}:{PH}:flags=lanczos"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', path, '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.last = np.zeros((PH, PW, 3), np.uint8)
    def read(self):
        b = self.p.stdout.read(PW * PH * 3)
        if len(b) == PW * PH * 3: self.last = np.frombuffer(b, np.uint8).reshape(PH, PW, 3)
        return self.last
    def close(self):
        try: self.p.kill()
        except Exception: pass
def kb(im, z, cx, cy, ow=PW, oh=PH):
    h, w = im.shape[:2]; s = max(ow / w, oh / h) * z
    tx = ow / 2 - cx * w * s; ty = oh / 2 - cy * h * s
    tx = min(0, max(ow - w * s, tx)); ty = min(0, max(oh - h * s, ty))
    return cv2.warpAffine(im, np.float32([[s, 0, tx], [0, s, ty]]), (ow, oh), flags=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA,
                          borderMode=cv2.BORDER_REFLECT)

# ------------------------------------------------------------------ grade (colour only: renders get a rich teal/warm look, real footage stays natural)
def _curve(pts):
    x = np.arange(256) / 255; xs, ys = zip(*pts); return np.clip(np.interp(x, xs, ys) * 255, 0, 255).astype(np.uint8)
LUT_COL = _curve([(0, .015), (.18, .14), (.5, .52), (.82, .86), (1, .985)])
LUT_REAL = _curve([(0, .02), (.25, .22), (.5, .51), (.8, .82), (1, .97)])
yy, xx = np.mgrid[0:PH, 0:PW]
VIG = (1 - .30 * np.clip(np.sqrt(((xx - PW / 2) / (PW / 2)) ** 2 + ((yy - PH / 2) / (PH / 2)) ** 2) / 1.414, 0, 1) ** 2.0).astype(np.float32)[..., None]
rng = np.random.default_rng(3)
GRAIN = [rng.normal(0, 1, (PH, PW, 1)).astype(np.float32) for _ in range(6)]
def grade(f, g, k, sharpen=0.0):
    if sharpen:
        bl = cv2.GaussianBlur(f, (0, 0), 1.3 * SC + .4); f = cv2.addWeighted(f, 1 + sharpen, bl, -sharpen, 0)
    out = cv2.LUT(f, LUT_REAL if g == 'real' else LUT_COL).astype(np.float32)
    lum = out.mean(2, keepdims=True); out = lum + (out - lum) * (1.04 if g == 'real' else 1.06)
    if g != 'real':
        lw = np.clip(lum / 255, 0, 1)
        out = out * (np.array([1.04, 1.0, .965], np.float32) * (1 - lw) + np.array([.965, 1.0, 1.04], np.float32) * lw)
    out = out * VIG + GRAIN[k % 6] * 2.2
    return np.clip(out, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ type
F = 'fonts/'
FONTS = {'pl': F + 'Poppins-Light.ttf', 'pxl': F + 'Poppins-ExtraLight.ttf', 'pr': F + 'Poppins-Regular.ttf', 'pm': F + 'Poppins-Medium.ttf',
         'psb': F + 'Poppins-SemiBold.ttf', 'pb': F + 'Poppins-Bold.ttf', 'pli': F + 'Poppins-LightItalic.ttf',
         'pfd': (F + 'PlayfairDisplay-VF.ttf', 'Regular'), 'pfdi': (F + 'InstrumentSerif-Italic.ttf', None),
         'cg': (F + 'CormorantGaramond-VF.ttf', 'Medium'), 'cgs': (F + 'CormorantGaramond-VF.ttf', 'SemiBold')}
WHITE = (255, 255, 255); BLUE = (173, 74, 0); BLUE_L = (255, 128, 42)   # BGR: #004AAD (logo), #2A80FF (lifted for footage)
SOFT = (222, 222, 222); LN = ['lnum']
_fc = {}
def font(key, px):
    if (key, px) not in _fc:
        spec = FONTS[key]
        if isinstance(spec, tuple):
            f = ImageFont.truetype(spec[0], px)
            if spec[1]: f.set_variation_by_name(spec[1])
        else: f = ImageFont.truetype(spec, px)
        _fc[(key, px)] = f
    return _fc[(key, px)]
_sc = {}
PAD = 8
def sprite(text, key, size, track=0.0, color=WHITE, shadow=.45):
    k = (text, key, size, track, color, shadow)
    if k in _sc: return _sc[k]
    px = max(6, int(round(size * SC))); f = font(key, px); sp = track * px
    wid = int(sum(f.getlength(c, features=LN) for c in text) + sp * max(len(text) - 1, 0)) + 2 * PAD
    asc, desc = f.getmetrics(); hh = asc + desc + 2 * PAD
    im = Image.new('L', (max(wid, 1), hh), 0); d = ImageDraw.Draw(im); x = PAD
    for c in text: d.text((x, PAD), c, font=f, fill=255, features=LN); x += f.getlength(c, features=LN) + sp
    a = np.asarray(im, np.float32) / 255
    sh = cv2.GaussianBlur(a, (0, 0), max(1.5, px * .09)) * shadow if shadow else None
    _sc[k] = (a, sh, np.array(color, np.float32), asc); return _sc[k]
def tw(s): return (s[0].shape[1] - 2 * PAD) / SC
def put(fr, spr, x, y, alpha=1.0, anchor='l', dy=0.0, blur=0.0, clip=None, color=None):
    """y = top of the text box (design px); clip=(top, bottom) in design px hides what is outside (mask reveals)"""
    if alpha <= .003: return
    a, sh, col, _ = spr
    if color is not None: col = np.array(color, np.float32)
    if blur > .3:
        a = cv2.GaussianBlur(a, (0, 0), blur * SC); sh = cv2.GaussianBlur(sh, (0, 0), blur * SC) if sh is not None else None
    h, w = a.shape; Hh, Ww = fr.shape[:2]
    X = int(round(x * SC)) - PAD - ((w - 2 * PAD) // 2 if anchor == 'c' else ((w - 2 * PAD) if anchor == 'r' else 0)); Y = int(round((y + dy) * SC)) - PAD
    y0c, y1c = (0, Hh) if clip is None else (max(0, int(clip[0] * SC)), min(Hh, int(clip[1] * SC)))
    x0, y0, x1, y1 = max(X, 0), max(Y, y0c), min(X + w, Ww), min(Y + h, y1c)
    if x1 <= x0 or y1 <= y0: return
    sa = a[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    if sh is not None: reg *= (1 - sh[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha)
    reg[:] = reg * (1 - sa) + col * sa
def rect(fr, x0, y0, x1, y1, color, alpha=1.0):
    if alpha <= .003: return
    X0, Y0, X1, Y1 = [int(round(v * SC)) for v in (x0, y0, x1, y1)]
    X0, Y0 = max(X0, 0), max(Y0, 0); X1, Y1 = min(X1, fr.shape[1]), min(Y1, fr.shape[0])
    if X1 > X0 and Y1 > Y0: fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - alpha) + np.array(color, np.float32) * alpha
def hline(fr, x0, x1, y, alpha, color=WHITE, th=2): rect(fr, x0, y, x1, y + th, color, alpha * .9)
def capH(key, size): return sprite('H', key, size, 0, WHITE, 0)[3] / SC

def line_in(fr, t, t0, t1, text, key, size, x, y, anchor='l', color=WHITE, track=0.0, dur=.65, shadow=.45, out=.3):
    """SaaS mask reveal: the line slides up from behind its own baseline, then lifts and fades out"""
    if t < t0 or t > t1 + .02: return
    s = sprite(text, key, size, track, color, shadow); hgt = s[0].shape[0] / SC
    e = eout5((t - t0) / dur); o = ease((t1 - t) / out)
    put(fr, s, x, y, o, anchor, (1 - e) * hgt * .9 - (1 - o) * 14, clip=(y - PAD / SC - 4, y + hgt - PAD / SC + 6) if e < .999 else None)
def words_in(fr, t, t0, t1, text, key, size, x, y, anchor='l', color=WHITE, track=0.0, stagger=.08, rise=26, dur=.6, shadow=.45, hl=None):
    """word stagger: each word rises and sharpens; hl=(word index, colour) puts a wiping highlight bar behind one word"""
    if t < t0 or t > t1 + .02: return
    o = ease((t1 - t) / .3); ws = text.split(' ')
    sps = [sprite(w_, key, size, track, color, shadow) for w_ in ws]
    spc = font(key, max(6, int(round(size * SC)))).getlength(' ') / SC + track * size
    total = sum(tw(s) for s in sps) + spc * (len(ws) - 1)
    cx = x - (total / 2 if anchor == 'c' else (total if anchor == 'r' else 0))
    for i, s in enumerate(sps):
        u = (t - t0 - i * stagger) / dur
        if hl and i == hl[0]:
            hu = eout((t - t0 - .15 - i * stagger) / .45); ch = capH(key, size)
            top = y + s[3] / SC - ch - size * .16
            rect(fr, cx - size * .12, top, cx - size * .12 + (tw(s) + size * .24) * hu, y + s[3] / SC + size * .14, hl[1], .95 * o)
        if u > 0:
            e = eout(u); put(fr, s, cx, y, e * o, 'l', (1 - e) * rise - (1 - o) * 12, (1 - e) * 8)
        cx += tw(s) + spc
def outline_num(text, key, size, th=2.2):
    k = ('OUT', text, key, size, th)
    if k not in _sc:
        a, sh, col, asc = sprite(text, key, size, 0, WHITE, 0)
        r = max(1, int(th * SC)); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        o = np.clip(cv2.dilate(a, ker) - cv2.erode(a, ker), 0, 1)
        _sc[k] = (o, None, np.array(WHITE, np.float32), asc)
    return _sc[k]
def chip(fr, t, t0, t1, text, x, y, anchor='l', color=WHITE, size=20):
    """small tracked caps label in a thin rounded outline (SaaS 'pill')"""
    if t < t0 or t > t1 + .02: return
    a = ease((t - t0) / .35) * ease((t1 - t) / .3)
    s = sprite(text, 'pm', size, .22, color, 0); w = tw(s) + size * 1.6; h = size * 2.0
    X = x - (w / 2 if anchor == 'c' else 0); wv = w * eout((t - t0) / .5)
    for yy_ in (y, y + h - 2): hline(fr, X, X + wv, yy_, a, color, 1.6)
    rect(fr, X, y, X + 1.6, y + h, color, a * .9); rect(fr, X + wv - 1.6, y, X + wv, y + h, color, a * .9)
    put(fr, s, X + size * .8, y + h / 2 - s[3] / SC * .62, a * ease((t - t0 - .15) / .3))

# ------------------------------------------------------------------ the BRIDL360 mark (from the logo tile you gave: white line mark on #004AAD)
_t = cv2.imread('img/bridl_logo_tile.png', cv2.IMREAD_GRAYSCALE)
_m = (_t > 150).astype(np.float32)[55:357, 78:332]
MARK = cv2.GaussianBlur((cv2.resize(cv2.GaussianBlur(_m, (0, 0), .8), None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC) > .5).astype(np.float32), (0, 0), 1.0)
_mk = {}
def mark_mask(hgt):
    hp = max(8, int(hgt * SC))
    if hp not in _mk: _mk[hp] = cv2.resize(MARK, (int(MARK.shape[1] * hp / MARK.shape[0]), hp), interpolation=cv2.INTER_AREA)
    return _mk[hp]
def blend_mask(fr, m, cx, cy, alpha, color=WHITE, sweep=None, glow=0.0):
    h, w = m.shape; X = int(cx * SC - w / 2); Y = int(cy * SC - h / 2)
    if sweep is not None and sweep < 1:      # 360-degree clockwise reveal from 12 o'clock
        gy, gx = np.mgrid[0:h, 0:w]; ang = (np.arctan2(gx - w / 2, -(gy - h / 2)) / (2 * np.pi)) % 1.0
        m = m * np.clip((sweep - ang) / .03, 0, 1)
    if glow: m = np.clip(m + cv2.GaussianBlur(m, (0, 0), 10 * SC) * glow, 0, 1)
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, fr.shape[1]), min(Y + h, fr.shape[0])
    if x1 <= x0 or y1 <= y0: return
    A = m[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    reg[:] = reg * (1 - A) + np.array(color, np.float32) * A
def blue_ground():
    if not hasattr(blue_ground, 'g'):
        yy2, xx2 = np.mgrid[0:CH, 0:CW]
        r = np.sqrt(((xx2 - CW / 2) / CW) ** 2 + ((yy2 - CH * .45) / CH) ** 2)
        g = np.array(BLUE, np.float32)[None, None, :] * (1.18 - .75 * r)[..., None]
        blue_ground.g = np.clip(g + rng.normal(0, 1.6, (CH, CW, 1)), 0, 255).astype(np.float32)
    return blue_ground.g.copy()

def logo_build(fr, t, t0, cx, cy, size, sub=None, word_size=None):
    """the mark revealed by a 360-degree sweep, then the text logo and its line"""
    u = (t - t0)
    blend_mask(fr, mark_mask(size), cx, cy, 1.0, WHITE, sweep=eio(u / .9) * 1.03, glow=.35 * ease((u - .8) / .3) * ease((1.6 - u) / .5))
    ws = word_size or size * .36
    s = sprite('BRIDL360', 'psb', ws, .16, WHITE, .3)
    e = eout5((u - .55) / .7); put(fr, s, cx, cy + size * .62, e, 'c', (1 - e) * 30, (1 - e) * 10)
    if sub:
        w2 = tw(sprite(sub, 'pl', ws * .3, .32, WHITE, 0))
        lw = (w2 / 2 + 30) * eout((u - .9) / .6)
        hline(fr, cx - lw, cx + lw, cy + size * .62 + ws * 1.55, ease((u - .9) / .3) * .7)
        words_in(fr, t, t0 + 1.0, 1e9, sub, 'pl', ws * .3, cx, cy + size * .62 + ws * 1.75, 'c', WHITE, .32, stagger=.05, rise=10)

# ------------------------------------------------------------------ shots
class Shot:
    def __init__(self, spec, k_from):
        self.t0, self.t1, self.cid, self.o = spec; self.v = None
        skip = max(0, k_from - fi(self.t0)) / FPS; o = self.o
        if self.cid in ('BLACK', 'BLUE', 'END', 'SPLIT', 'LOGO'):
            self.src = None
            if self.cid == 'SPLIT': self.v = Vid(CL.B1, o.get('tin', 169.8) + skip)
        else:
            self.src = source(self.cid)
            if self.src[0] == 'vid': self.v = Vid(self.src[1], o.get('tin', self.src[2]) + skip * o.get('sp', 1.0), o.get('sp', 1.0))
    def plate(self, k):
        o = self.o; t = k / FPS; u = (k - fi(self.t0)) / max(fi(self.t1) - fi(self.t0) - 1, 1); e = eio(u)
        z0, z1 = o.get('z', (1.0, 1.06)); f = o.get('f', (.5, .5, .5, .5))
        z = z0 + (z1 - z0) * e; cx = f[0] + (f[2] - f[0]) * e; cy = f[1] + (f[3] - f[1]) * e
        if self.cid == 'SPLIT':
            l = kb(load_img('img/vib_night.jpg', (300, 0, 1000, 1152)), 1.02 + .04 * e, .5, .5)
            r = kb(self.v.read(), 1.02 + .03 * e, .5, .5)
            sl = eout(u / .25)
            out = np.zeros((PH, PW, 3), np.uint8); hw = PW // 2
            out[:, :hw] = l[:, PW // 4:PW // 4 + hw]; out[:, hw:] = r[:, PW // 4:PW // 4 + PW - hw]
            out = grade(out, 'col', k, .35); g = max(1, int(3 * SC))
            out[:, hw - g:hw + g] = (out[:, hw - g:hw + g] * (1 - sl) + 255 * sl).astype(np.uint8)
            return out
        if self.v is not None: base = kb(self.v.read(), z, cx, cy)
        else: base = kb(load_img(self.src[1], self.src[2]), z, cx, cy)
        if o.get('inv'): base = 255 - base
        out = grade(base, o.get('g', 'col'), k, .45 if self.v is not None else .15)
        return out
    def close(self):
        if self.v: self.v.close()

def label_for(cid):
    if cid in ('BLACK', 'BLUE', 'END', 'SPLIT', 'LOGO'): return None
    typ = source(cid)[3]
    if typ == 'REAL': return 'Actual site footage  ·  Sage by Raghava, 2026'
    if 'stock' in typ or typ in ('photo', 'graphic'): return '*Representative image'
    return '*Artistic impression'

# ------------------------------------------------------------------ type layouts (16:9 and 9:16)
V = FMT == '916'
SCRIM_L = None
def scrims():
    global SCRIM_L
    if SCRIM_L is None:
        y2, x2 = np.mgrid[0:CH, 0:CW]
        SCRIM_L = (np.clip(1 - np.sqrt(((x2 - 0) / (CW * .7)) ** 2 + ((y2 - CH * .62) / (CH * .62)) ** 2), 0, 1) ** 1.2 * .58).astype(np.float32)[..., None]
    return SCRIM_L

def draw_text(fr, t, items):
    for t0, t1, kind, d in items:
        if not (t0 - .01 <= t <= t1 + .03): continue
        a_in = ease((t - t0 + .05) / .4) * ease((t1 - t) / .35)
        if not V and kind in ('title', 'service', 'project', 'stat', 'line'): fr *= (1 - scrims() * a_in)
        if kind == 'title':          # small line + big serif statement
            if V:
                y = 300
                if d.get('a'): words_in(fr, t, t0, t1, d['a'], 'pl', 40, 540, y, 'c', WHITE, stagger=.06); y += 74
                for i, ln in enumerate(d['b'].split('\n')): line_in(fr, t, t0 + .15 + i * .12, t1, ln, 'pfd', 96, 540, y + i * 118, 'c')
            else:
                y = 560 - 70 * d['b'].count('\n')
                if d.get('a'): words_in(fr, t, t0, t1, d['a'], 'pl', 42, 120, y, 'l', WHITE, stagger=.06); y += 70
                for i, ln in enumerate(d['b'].split('\n')): line_in(fr, t, t0 + .15 + i * .12, t1, ln, 'pfd', 118, 112, y + i * 140, 'l')
        elif kind == 'service':      # "WHAT WE HANDLE 01/04" + one big line with a blue highlight on the key word
            if V:
                chip(fr, t, t0, t1, d.get('label', 'WHAT WE HANDLE'), 540, 250, 'c')
                words_in(fr, t, t0 + .1, t1, d['n'], 'pl', 30, 540, 320, 'c', WHITE, .3)
                for i, ln in enumerate(d['v'].split('\n')):
                    words_in(fr, t, t0 + .2 + i * .1, t1, ln, 'psb', 82, 540, 400 + i * 108, 'c', WHITE, stagger=.08, hl=(d.get('vhl', d['hl']), BLUE_L) if i == d.get('hl_line', 0) else None)
            else:
                chip(fr, t, t0, t1, d.get('label', 'WHAT WE HANDLE'), 120, 560)
                words_in(fr, t, t0 + .1, t1, d['n'], 'pl', 28, 120 + tw(sprite(d.get('label', 'WHAT WE HANDLE'), 'pm', 20, .22)) + 70, 562, 'l', WHITE, .3)
                words_in(fr, t, t0 + .2, t1, d['h'], 'psb', 104, 112, 640, 'l', WHITE, stagger=.08, hl=(d['hl'], BLUE_L))
        elif kind == 'project':      # the portfolio card: outline number, name in serif caps, place
            num = outline_num(d['num'], 'pfd', 260 if not V else 230); e = eout5((t - t0) / .8); o = ease((t1 - t) / .35)
            if V:
                chip(fr, t, t0, t1, 'OUR PORTFOLIO', 540, 196, 'c')
                put(fr, num, 540, 250, e * o, 'c', (1 - e) * 60)
                for i, ln in enumerate(d.get('vname', d['name']).split('\n')):
                    line_in(fr, t, t0 + .25 + i * .1, t1, ln, 'cgs', 86, 540, 1310 + i * 96, 'c', track=.04)
                nl = (d.get('vname', d['name'])).count('\n') + 1
                words_in(fr, t, t0 + .55, t1, d['place'], 'pl', 30, 540, 1310 + nl * 96 + 30, 'c', WHITE, .3, stagger=.05)
            else:
                chip(fr, t, t0, t1, 'OUR PORTFOLIO', 120, 470)
                put(fr, num, 104, 520, e * o, 'l', (1 - e) * 60)
                xn = 104 + tw(num) + 40
                nsz = min(112, int(112 * (1800 - xn) / tw(sprite(d['name'], 'cgs', 112, .04))))
                line_in(fr, t, t0 + .25, t1, d['name'], 'cgs', nsz, xn, 600 + (112 - nsz) * .6, 'l', track=.04)
                lw = tw(sprite(d['name'], 'cgs', nsz, .04)) * eout((t - t0 - .45) / .7)
                hline(fr, xn + 4, xn + 4 + lw, 745, a_in * .8)
                words_in(fr, t, t0 + .55, t1, d['place'], 'pl', 30, xn + 4, 768, 'l', WHITE, .3, stagger=.05)
        elif kind == 'stat':         # count-up number + unit + small line
            val = d['big']; u = eout((t - t0 - .1) / 1.0)
            shown = val if not d.get('count') else f"{int(round(float(val.replace(',', '')) * u)):,}"
            o = ease((t1 - t) / .35); e = eout5((t - t0) / .7)
            if V:
                put(fr, sprite(shown, 'pfd', 190, 0, WHITE), 540, 240, e * o, 'c', (1 - e) * 40)
                words_in(fr, t, t0 + .25, t1, d['unit'], 'pm', 44, 540, 500, 'c', WHITE, .02, stagger=.07)
                if d.get('sub'): words_in(fr, t, t0 + .45, t1, d['sub'], 'pl', 32, 540, 1320, 'c', WHITE, .04, stagger=.05)
            else:
                s = sprite(shown, 'pfd', 200, 0, WHITE); put(fr, s, 104, 520, e * o, 'l', (1 - e) * 40)
                xw = 104 + tw(sprite(val, 'pfd', 200)) + 36
                words_in(fr, t, t0 + .25, t1, d['unit'], 'pm', 52, xw, 640, 'l', WHITE, .02, stagger=.07)
                if d.get('sub'): words_in(fr, t, t0 + .45, t1, d['sub'], 'pl', 30, 112, 800, 'l', WHITE, .04, stagger=.05)
        elif kind == 'line':         # one statement (+ a small note)
            if V:
                for i, ln in enumerate(d.get('v', d['a']).split('\n')):
                    words_in(fr, t, t0 + i * .12, t1, ln, 'pm', 60, 540, 1320 + i * 86, 'c', WHITE, stagger=.07, hl=(d['hl'], BLUE_L) if 'hl' in d and i == d.get('hl_line', 0) else None)
                if d.get('note'): words_in(fr, t, t0 + .5, t1, d.get('vnote', d['note']), 'pl', 24, 540, 1320 + (d.get('v', d['a']).count('\n') + 1) * 86 + 26, 'c', SOFT, .04, stagger=.02)
            else:
                words_in(fr, t, t0, t1, d['a'], 'pm', 72, 112, 760, 'l', WHITE, stagger=.07, hl=(d['hl'], BLUE_L) if 'hl' in d else None)
                if d.get('note'): words_in(fr, t, t0 + .5, t1, d['note'], 'pl', 24, 116, 870, 'l', SOFT, .04, stagger=.02)
        elif kind == 'center':       # big centred serif line (over the split / the night aerial)
            if V:
                for i, ln in enumerate(d.get('v', d['a']).split('\n')): line_in(fr, t, t0 + i * .12, t1, ln, 'pfd', 104, 540, 330 + i * 124, 'c')
            else:
                fr *= (1 - .35 * a_in)
                if tw(sprite(d['a'], 'pfd', 132)) < 1700: line_in(fr, t, t0, t1, d['a'], 'pfd', 132, 960, 440, 'c')
                else:
                    for i, ln in enumerate(d.get('v', d['a']).split('\n')): line_in(fr, t, t0 + i * .15, t1, ln, 'pfd', 112, 960, 360 + i * 150, 'c')
        elif kind == 'lockup':       # the brand returns over the last aerial
            if V:
                logo_build(fr, t, t0, 540, 330, 220, None, 72)
                words_in(fr, t, t0 + 1.0, t1, d['a'], 'pfd', 64, 540, 1330, 'c', WHITE, stagger=.1)
            else:
                fr *= (1 - .4 * a_in)
                logo_build(fr, t, t0, 960, 400, 250, None, 86)
                words_in(fr, t, t0 + 1.0, t1, d['a'], 'pfd', 60, 960, 760, 'c', WHITE, stagger=.1)

def end_card(fr, t, t0):
    """BRIDL360 blue, the mark, the text logo, the two projects, contact, RERA, disclaimer"""
    fr[:] = blue_ground()
    def L(i, txt, key, size, y, track=0, col=WHITE, cx=DW / 2):
        a = ease((t - t0 - .9 - i * .09) / .5); put(fr, sprite(txt, key, size, track, col, 0), cx, y, a, 'c', (1 - eout((t - t0 - .9 - i * .09) / .6)) * 10)
    if V:
        logo_build(fr, t, t0, 540, 640, 300, None, 96)
        L(0, 'CURATED HOMES  ·  HYDERABAD', 'pm', 28, 1000, .3)
        L(1, 'SAGE BY RAGHAVA   |   SILPA\'S RV VIBHUMAN', 'pl', 24, 1080, .2)
        L(2, '+91 99666 96961', 'psb', 52, 1230); L(3, '@bridl360', 'pm', 40, 1310)
        L(4, 'TS RERA  P01100008686  ·  P02400004756', 'pl', 18, 1700, .1, SOFT)
        L(5, 'All images are artistic impressions unless marked. For illustration only.', 'pl', 16, 1740, 0, SOFT)
    else:
        logo_build(fr, t, t0, 960, 330, 250, None, 84)
        L(0, 'CURATED HOMES  ·  HYDERABAD', 'pm', 26, 650, .3)
        L(1, 'SAGE BY RAGHAVA   |   SILPA\'S RV VIBHUMAN', 'pl', 22, 712, .2)
        L(2, '+91 99666 96961     @bridl360', 'psb', 40, 800, .02)
        L(3, 'TS RERA  P01100008686  ·  P02400004756   ·   All images are artistic impressions unless marked. For illustration only.', 'pl', 15, 1010, .03, SOFT)

def logo_intro(fr, t, t0, t1):
    fr[:] = blue_ground()
    o = ease((t1 - t) / .25)
    if V: logo_build(fr, t, t0 + .1, 540, 860, 330, 'REAL-ESTATE ADVISORY  ·  HYDERABAD', 104)
    else: logo_build(fr, t, t0 + .1, 960, 420, 300, 'REAL-ESTATE ADVISORY  ·  HYDERABAD', 96)
    if o < 1: fr *= o

def bug(fr, a):
    if V:
        blend_mask(fr, mark_mask(54), 540, 92, a); put(fr, sprite('BRIDL360', 'psb', 22, .2, WHITE, .3), 540, 128, a, 'c')
    else:
        blend_mask(fr, mark_mask(44), 1800, 58, a); put(fr, sprite('BRIDL360', 'psb', 17, .18, WHITE, .35), 1800, 86, a, 'c')

# ------------------------------------------------------------------ edit decision lists (times in bars of the score)
def B(n): return n * BAR
def S(b0, b1, clip, **o): return (B(b0), B(b1), clip, o)
def T(b0, b1, kind, **d): return (B(b0), B(b1), kind, d)

MASTER = [
    S(0, 1, 'LOGO'),
    S(1, 2, 'SW-SUNRISE', z=(1.1, 1.18), f=(.5, .32, .5, .3)),
    S(2, 3, 'VB-NIGHTWIDE', z=(1.0, 1.08), f=(.4, .5, .55, .5)),
    S(3, 4, 'SW-AVENUE', tin=156.3),
    S(4, 5, 'SW-DOOR', tin=83.4, z=(1.0, 1.05)),
    S(5, 6, 'SU-SLABS', g='real', tin=52.0),
    S(6, 7, 'SU-SHELLS', g='real', tin=54.6),
    S(7, 8, 'SU-SUNSET', g='real', tin=128.6, z=(1.0, 1.04)),
    S(8, 9, 'SW-REVEAL', tin=75.3, flash=1),
    S(9, 10, 'SW-ARRIVAL', tin=12.2),
    S(10, 11, 'SW-COURTPOOL', tin=86.4),
    S(11, 12, 'SW-LAPPOOL', tin=91.3),
    S(12, 13, 'SW-COUPLE', tin=94.5),
    S(13, 14, 'SW-CLUBDUSK', tin=103.8, z=(1.0, 1.06)),
    S(14, 15, 'SU-PULLOUT', g='real', tin=117.4),
    S(15, 16, 'SW-NIGHTPOOL', tin=149.0),
    S(16, 17, 'VB-NIGHT', z=(1.0, 1.1), f=(.5, .45, .5, .4), flash=1),
    S(17, 18, 'VB-DAY', z=(1.0, 1.08), f=(.45, .6, .55, .45)),
    S(18, 19, 'VB-GARDENS', z=(1.05, 1.14), f=(.5, .6, .5, .4)),
    S(19, 20, 'VB-SKETCH', z=(1.15, 1.3), f=(.45, .6, .55, .45), inv=1),
    S(20, 21, 'VB-DRIVE', z=(1.0, 1.1), f=(.4, .5, .6, .5)),
    S(21, 22, 'VB-NIGHTTOWER', z=(1.0, 1.1), f=(.5, .7, .5, .4)),
    S(22, 23, 'SPLIT'),
    S(23, 24, 'SW-NIGHTAERIAL', tin=160.1),
    S(24, 26, 'SW-TWILIGHT', tin=169.3, z=(1.0, 1.08), flash=1),
    S(26, 28.1, 'END'),
]
TEXT_MASTER = [
    T(1.05, 2.97, 'title', a="Hyderabad's finest addresses,", b='curated.'),
    T(3.05, 3.95, 'line', a='Your partner in seamless property solutions.', v='Your partner in seamless\nproperty solutions.', hl=1, hl_line=0),
    T(4.05, 4.95, 'service', n='01 / 04', h='Handpicked projects.', v='Handpicked\nprojects.', hl=0),
    T(5.05, 5.95, 'service', n='02 / 04', h='Approvals, checked.', v='Approvals,\nchecked.', hl=0),
    T(6.05, 6.95, 'service', n='03 / 04', h='Legal clarity.', v='Legal\nclarity.', hl=1, vhl=0, hl_line=1),
    T(7.05, 7.95, 'service', n='04 / 04', h='Every site, inspected.', v='Every site,\ninspected.', hl=1, hl_line=0),
    T(8.05, 8.97, 'project', num='01', name='SAGE BY RAGHAVA', vname='SAGE BY\nRAGHAVA', place='KOLLUR, HYDERABAD'),
    T(9.05, 9.95, 'stat', big='169', count=1, unit='villas  ·  20.86 acres', sub='4 BHK  ·  G+2 villas'),
    T(10.05, 10.95, 'line', a='A private pool in every villa.', v='A private pool\nin every villa.', hl=2),
    T(11.05, 11.95, 'line', a='Light, water and space.', v='Light, water\nand space.'),
    T(12.05, 12.95, 'line', a='Made for the way you live.', v='Made for the\nway you live.'),
    T(13.05, 13.95, 'line', a='A clubhouse to come home to.', v='A clubhouse to\ncome home to.'),
    T(14.05, 14.95, 'line', a='On site. On track.', v='On site. On track.', hl=2, note="All 169 villas: G+2 slabs complete, as on 9 May 2026 (developer's update)",
      vnote="169 villas: G+2 slabs complete, 9 May 2026 (developer)"),
    T(15.05, 15.95, 'line', a='TS RERA  P01100008686', v='TS RERA  P01100008686'),
    T(16.05, 16.97, 'project', num='02', name="SILPA'S RV VIBHUMAN", vname="SILPA'S RV\nVIBHUMAN", place='KONDAPUR, HYDERABAD'),
    T(17.05, 17.95, 'stat', big='2 & 3', unit='BHK homes', sub='1,314 – 1,863 sq ft'),
    T(18.05, 18.95, 'line', a='IGBC-registered green homes.', v='IGBC-registered\ngreen homes.', hl=0),
    T(19.05, 19.95, 'line', a='60% of homes face open greens.', v='60% of homes face\nopen greens.', hl=0),
    T(20.05, 20.95, 'line', a='Selective smart-home automation.', v='Selective smart-home\nautomation.'),
    T(21.05, 21.95, 'line', a='TS RERA  P02400004756', v='TS RERA  P02400004756'),
    T(22.05, 22.95, 'center', a='Two addresses.', v='Two addresses.'),
    T(23.05, 23.95, 'center', a='One trusted partner.', v='One trusted\npartner.'),
    T(24.1, 25.95, 'lockup', a='See every side.'),
]
CUT30 = [
    S(0, 1, 'LOGO'),
    S(1, 2, 'SW-SUNRISE', z=(1.1, 1.18), f=(.5, .32, .5, .3)),
    S(2, 3, 'SU-SLABS', g='real', tin=52.0),
    S(3, 4, 'SU-SUNSET', g='real', tin=128.6, z=(1.0, 1.04)),
    S(4, 5, 'SW-REVEAL', tin=75.3, flash=1),
    S(5, 6, 'SW-ARRIVAL', tin=12.2),
    S(6, 7, 'SW-COURTPOOL', tin=86.4),
    S(7, 8, 'SU-PULLOUT', g='real', tin=117.4),
    S(8, 9, 'VB-NIGHT', z=(1.0, 1.1), f=(.5, .45, .5, .4), flash=1),
    S(9, 10, 'VB-DAY', z=(1.0, 1.08), f=(.45, .6, .55, .45)),
    S(10, 11, 'VB-GARDENS', z=(1.05, 1.14), f=(.5, .6, .5, .4)),
    S(11, 12, 'SPLIT'),
    S(12, 13, 'SW-TWILIGHT', tin=169.3, z=(1.0, 1.06), flash=1),
    S(13, 14.1, 'END'),
]
TEXT30 = [
    T(1.05, 1.95, 'title', a="Hyderabad's finest addresses,", b='curated.'),
    T(2.05, 2.95, 'service', label='WHAT WE HANDLE', n='APPROVALS  ·  LEGAL', h='Approvals, checked.', v='Approvals,\nchecked.', hl=0),
    T(3.05, 3.95, 'service', label='WHAT WE HANDLE', n='SITE VISITS', h='Every site, inspected.', v='Every site,\ninspected.', hl=1),
    T(4.05, 4.97, 'project', num='01', name='SAGE BY RAGHAVA', vname='SAGE BY\nRAGHAVA', place='KOLLUR, HYDERABAD'),
    T(5.05, 5.95, 'stat', big='169', count=1, unit='villas  ·  20.86 acres', sub='4 BHK  ·  G+2 villas'),
    T(6.05, 6.95, 'line', a='A private pool in every villa.', v='A private pool\nin every villa.', hl=2),
    T(7.05, 7.95, 'line', a='On site. On track.', hl=2, note="All 169 villas: G+2 slabs complete, as on 9 May 2026 (developer's update)",
      vnote="169 villas: G+2 slabs complete, 9 May 2026 (developer)"),
    T(8.05, 8.97, 'project', num='02', name="SILPA'S RV VIBHUMAN", vname="SILPA'S RV\nVIBHUMAN", place='KONDAPUR, HYDERABAD'),
    T(9.05, 9.95, 'stat', big='2 & 3', unit='BHK homes', sub='1,314 – 1,863 sq ft'),
    T(10.05, 10.95, 'line', a='IGBC-registered green homes.', v='IGBC-registered\ngreen homes.', hl=0),
    T(11.05, 11.95, 'center', a='Two addresses. One trusted partner.', v='Two addresses.\nOne trusted partner.'),
    T(12.1, 12.97, 'lockup', a='See every side.'),
]
CUT15 = [
    S(0, 1, 'SW-SUNRISE', z=(1.1, 1.18), f=(.5, .32, .5, .3)),
    S(1, 2, 'SW-REVEAL', tin=75.3, flash=1),
    S(2, 3, 'SW-COURTPOOL', tin=86.4),
    S(3, 4, 'VB-NIGHT', z=(1.0, 1.1), f=(.5, .45, .5, .4), flash=1),
    S(4, 5, 'VB-GARDENS', z=(1.05, 1.14), f=(.5, .6, .5, .4)),
    S(5, 6, 'SPLIT', flash=1),
    S(6, 7.1, 'END'),
]
TEXT15 = [
    T(0.0, 0.95, 'lockup', a="Hyderabad's finest addresses."),
    T(1.05, 1.97, 'project', num='01', name='SAGE BY RAGHAVA', vname='SAGE BY\nRAGHAVA', place='KOLLUR  ·  169 VILLAS'),
    T(2.05, 2.95, 'line', a='A private pool in every villa.', v='A private pool\nin every villa.', hl=2),
    T(3.05, 3.97, 'project', num='02', name="SILPA'S RV VIBHUMAN", vname="SILPA'S RV\nVIBHUMAN", place='KONDAPUR  ·  2 & 3 BHK'),
    T(4.05, 4.95, 'line', a='IGBC-registered green homes.', v='IGBC-registered\ngreen homes.', hl=0),
    T(5.05, 5.95, 'center', a='Two addresses. One trusted partner.', v='Two addresses.\nOne trusted partner.'),
]
EDITS = {'master': (MASTER, TEXT_MASTER, 'BRIDL360_Portfolio_Film_60s'),
         'cut30': (CUT30, TEXT30, 'BRIDL360_Portfolio_Film_30s'), 'cut15': (CUT15, TEXT15, 'BRIDL360_Portfolio_Film_15s')}
def dur(edit): return len(PLANS[edit]) * BAR

# ------------------------------------------------------------------ compose
def compose(edit, k, open_):
    shots, texts, _ = EDITS[edit]; t = k / FPS
    act = [s for s in shots if fi(s[0]) <= k < fi(s[1])] or [shots[-1]]
    spec = act[-1]; key = (spec[0], spec[2])
    if key not in open_: open_[key] = Shot(spec, k)
    for kk in list(open_):
        if kk != key: open_.pop(kk).close()
    sh = open_[key]
    fr = np.zeros((CH, CW, 3), np.float32)
    if spec[2] == 'LOGO': logo_intro(fr, t, spec[0], spec[1]); return fr
    if spec[2] == 'END': end_card(fr, t, spec[0]); return fr
    pl = sh.plate(k).astype(np.float32)
    if spec[3].get('flash'):
        fl = np.exp(-((k - fi(spec[0])) / 2.2)); pl = pl + (255 - pl) * fl * .85
    if V:
        ph = int(round(CW * 9 / 16)); fr[PY:PY + ph] = cv2.resize(pl, (CW, ph), interpolation=cv2.INTER_AREA)
    else: fr[:] = pl
    draw_text(fr, t, texts)
    lab = label_for(spec[2])
    if lab:
        if V: put(fr, sprite(lab, 'pl', 19, .03, SOFT, 0), 32, 656 + 608 + 10, .8)
        else: put(fr, sprite(lab, 'pl', 16, .03, SOFT, .4), 72, 1040, .8)
    if not any(s[0] - .01 <= t <= s[1] for s in texts if s[2] == 'lockup'): bug(fr, .85)
    return fr

if __name__ == '__main__':
    edit = sys.argv[1]; N = fi(dur(edit) + .6)
    os.makedirs('out', exist_ok=True)
    if sys.argv[2:3] == ['stills']:
        for tt in [float(x) for x in sys.argv[3:]]:
            so = {}; img = compose(edit, fi(tt), so); [s.close() for s in so.values()]
            cv2.imwrite(f'out/v3s_{FMT}_{edit}_{tt:05.2f}.jpg', np.clip(img, 0, 255).astype(np.uint8))
        sys.exit()
    seg, nseg = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    a, b = N * seg // nseg, N * (seg + 1) // nseg
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16' if DRAFT else '8', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv420p',
                            f'out/v3_{FMT}_{edit}_{seg}.mp4'], stdin=subprocess.PIPE)
    so = {}
    for k in range(a, b): enc.stdin.write(np.clip(compose(edit, k, so), 0, 255).astype(np.uint8).tobytes())
    for s in so.values(): s.close()
    enc.stdin.close(); enc.wait(); print(FMT, edit, seg, a, b)
