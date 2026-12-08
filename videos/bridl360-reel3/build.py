"""BRIDL360 reel 3: "Good / Fast / Cheap, pick two" (property buying), 24 s, 9:16, 30 fps.

Speaker: the BRIDL360 advisor, 5 takes (Telugu/Tenglish), countdowns and dead air cut (see EDL).
Through-line object: the user's hand-drawn triangle (Good / Fast / Cheap, "Property" inside).
  - It's born at "okka RULE", opens into the explainer board, and breaks at "ivvaleru".
  - It rebuilds as "your pick", then flies into the BRIDL360 mark's flag on the end card.
Captions: the user's caption references (CAP-1: small italic connector + big heavy blue keyword on the chest;
  CAP-2: comparison cards). Tenglish, exact words (take 2 confirmed by the user, 8 Dec).
Property visuals: Sage by Raghava only (BRIDL360 portfolio).
  - The villa CGI is GOOD; the real fast drone run over the villa rows is FAST.
  - CHEAP / compromise is graphic-only, so the client's project is never shown as the bad option.
Palette: BRIDL360 blue #004AAD, lift #2A80FF, navy, white; red only for the cross on "compromise / ivvaleru".

SC=1 (1080x1920) preview/share, SC=2 (2160x3840) master. DRAFT=1 = fast encode.
python3 build.py [--stills t1,t2,...]
"""
import os, sys, json, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SC = float(os.environ.get('SC', '1')); W, H = int(round(1080 * SC)), int(round(1920 * SC)); FPS = 30
DRAFT = bool(os.environ.get('DRAFT'))
UPS = os.environ.get('UPS')                      # dir of AI-upscaled sources (4K master); None = lanczos from the camera files
FOOT = '../bridl360-reels/footage/reel3 {}.MP4'
B1, B2 = '../bridl360-launch/ref/big1.mp4', '../bridl360-launch/ref/big2.mp4'
FD = 'fonts/'

BLUE = np.array([0, 71, 171], np.float32); LBLUE = np.array([42, 128, 255], np.float32)   # BLUE = #0047AB (brand blue, exact)
NAVY = np.array([8, 28, 74], np.float32); WHITE = np.array([255, 255, 255], np.float32)
RED = np.array([229, 72, 77], np.float32); GREEN = np.array([47, 191, 113], np.float32); INK = np.array([11, 18, 32], np.float32)

def P(v): return v * SC
def clamp(u, a=0.0, b=1.0): return a if u < a else b if u > b else u
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eout5(u): u = clamp(u); return 1 - (1 - u) ** 5
def eio(u): u = clamp(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def back(u, k=1.35):                              # small overshoot (about 6 %), the style bible's ENTER-POP
    u = clamp(u); return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def spring(u, f=1.6, d=5.5):                       # closed-form settle, tiny overshoot
    u = max(0.0, u); return 1 - math.exp(-d * u) * math.cos(2 * math.pi * f * u) if u < 3 else 1.0

# ---------------------------------------------------------------- edit decision list (source times, measured onsets)
EDL = [('1st', 5.16, 7.72, 'S1a'), ('1st', 8.10, 9.88, 'S1b'), ('2nd', 3.76, 8.46, 'S2'), ('3rd', 2.70, 5.94, 'S3'),
       ('4th', 4.04, 5.78, 'S4a'), ('4th', 6.06, 8.24, 'S4b'), ('5th', 3.56, 8.60, 'S5')]
SEG = []; k = 0
for take, a, b, name in EDL:
    n = int(round((b - a) * FPS)); SEG.append(dict(take=take, a=a, b=b, name=name, k0=k, k1=k + n, t0=k / FPS, t1=(k + n) / FPS)); k += n
END_K0 = k; END_N = int(round(2.8 * FPS)); N = k + END_N
S = {s['name']: s for s in SEG}
T_END = END_K0 / FPS

# words per take: (text, src start, src end); first-word starts and pauses corrected to the measured onsets
WORDS = {
 '1st': [('Property', 5.24, 5.65), ('koneppudu', 5.65, 6.17), ('ee', 6.17, 6.30), ('okka', 6.30, 6.50), ('rule', 6.50, 6.73),
         ('gurtu', 6.73, 6.97), ('pettukondi', 6.97, 7.39), ('chaala', 7.39, 7.70), ('chaala', 8.14, 8.41), ('dabbulu', 8.41, 8.75),
         ('time', 8.75, 9.03), ('save', 9.03, 9.40), ('avutaayi', 9.40, 9.84)],
 '2nd': [('Manchi', 3.82, 4.11), ('property', 4.11, 4.51), ('fast', 4.51, 4.75), ('gaa', 4.75, 4.93), ('kaavaali', 4.93, 5.33),
         ('ante,', 5.33, 5.63), ('cheap', 5.63, 5.85), ('gaa', 5.85, 6.07), ('dorakadu.', 6.07, 6.45), ('time', 6.45, 6.87),
         ('padutundi,', 6.87, 7.31), ('price', 7.31, 7.79), ('ekkuva', 7.79, 7.95), ('untundi.', 7.95, 8.42)],
 '3rd': [('Cheap', 2.76, 2.95), ('gaa,', 2.95, 3.13), ('fast', 3.13, 3.41), ('gaa', 3.41, 3.57), ('kaavaali', 3.57, 3.95),
         ('ante,', 3.95, 4.17), ('manchidi', 4.17, 4.57), ('dorakadu.', 4.57, 4.97), ('compromise', 4.97, 5.59), ('tappadu.', 5.59, 5.90)],
 '4th': [('Moodu', 4.10, 4.39), ('oke', 4.39, 4.63), ('saari', 4.63, 4.87), ('evaru', 4.87, 5.21), ('ivvaleru.', 5.21, 5.74),
         ('Mee', 6.10, 6.21), ('priority', 6.21, 6.71), ('enti', 6.71, 7.05), ('anedi', 7.05, 7.23), ('munde', 7.23, 7.51),
         ('decide', 7.51, 7.87), ('cheyyandi.', 7.87, 8.20)],
 '5th': [('Mee', 3.62, 3.75), ('budget,', 3.75, 4.23), ('mee', 4.23, 4.43), ('priority', 4.43, 4.85), ('comment', 4.85, 5.29),
         ('lo', 5.29, 5.33), ('cheppandi.', 5.33, 5.79), ('Mee', 5.79, 6.09), ('kosam', 6.09, 6.33), ('best', 6.33, 6.69),
         ('properties', 6.69, 7.31), ('shortlist', 7.31, 7.79), ('chesi', 7.79, 8.01), ('pampistaam.', 8.01, 8.56)],
}
def out_t(take, ts):
    """source time -> output time (first segment of that take containing ts, else the nearest)"""
    best = None
    for s in SEG:
        if s['take'] == take:
            if s['a'] - 0.05 <= ts <= s['b'] + 0.05: return s['t0'] + (ts - s['a'])
            d = min(abs(ts - s['a']), abs(ts - s['b']))
            if best is None or d < best[0]: best = (d, s['t0'] + (ts - s['a']))
    return best[1]
def wt(take, i): return out_t(take, WORDS[take][i][1])

# caption chunks: (take, [(word index | (i, j) for a two-word hero, role 'h' hero / 's' small)])
CHUNKS = [
 ('1st', [(0, 'h'), (1, 's')]), ('1st', [(2, 's'), ((3, 4), 'h')]), ('1st', [(5, 'h'), (6, 's')]),
 ('1st', [((7, 8), 's'), (9, 'h')]), ('1st', [(10, 'h'), ((11, 12), 's')]),
 ('2nd', [(0, 'h'), (1, 's')]), ('2nd', [(2, 'h'), ((3, 5), 's')]), ('2nd', [(6, 'h'), ((7, 8), 's')]),
 ('2nd', [(9, 'h'), (10, 's')]), ('2nd', [(11, 'h'), ((12, 13), 's')]),
 ('3rd', [(0, 'h'), (1, 's')]), ('3rd', [(2, 'h'), ((3, 5), 's')]), ('3rd', [(6, 'h'), (7, 's')]), ('3rd', [(8, 'h'), (9, 's')]),
 ('4th', [(0, 's'), ((1, 2), 'h')]), ('4th', [(3, 's'), (4, 'h')]), ('4th', [(5, 's'), (6, 'h'), ((7, 8), 's')]),
 ('4th', [(9, 's'), (10, 'h'), (11, 's')]),
 ('5th', [(0, 's'), (1, 'h')]), ('5th', [(2, 's'), (3, 'h')]), ('5th', [(4, 'h'), ((5, 6), 's')]),
 ('5th', [((7, 8), 's'), (9, 'h'), (10, 's')]), ('5th', [(11, 'h'), ((12, 13), 's')]),
]

# ---------------------------------------------------------------- layout timeline (output seconds)
t_rule = wt('1st', 4); t_dab = wt('1st', 9); t_time1 = wt('1st', 10); t_save = wt('1st', 11)
T2 = S['S2']['t0']; t_manchi = wt('2nd', 0); t_fast = wt('2nd', 2); t_cheap = wt('2nd', 6); t_time2 = wt('2nd', 9); t_price = wt('2nd', 11)
T3 = S['S3']['t0']; t3_cheap = wt('3rd', 0); t3_fast = wt('3rd', 2); t3_manchi = wt('3rd', 6); t3_comp = wt('3rd', 8)
T4 = S['S4a']['t0']; t4_oke = wt('4th', 1); t4_evaru = wt('4th', 3); t4_ivv = wt('4th', 4)
T4b = S['S4b']['t0']; t4_pri = wt('4th', 6); t4_dec = wt('4th', 10)
T5 = S['S5']['t0']; t5_budget = wt('5th', 1); t5_pri = wt('5th', 3); t5_comment = wt('5th', 4); t5_best = wt('5th', 9)
t5_short = wt('5th', 11); t5_pamp = wt('5th', 13)

BOARD_TRI = (446, 420, .82)                        # triangle + labels centred on the 1080 x 840 board
SPLIT_PH = 840                                     # board height in the split (the speaker panel below is 1080 tall)
def layout(t):
    """which composition is on screen: FULL (speaker full frame), SPLIT (board top / speaker bottom), GRAPHIC (board + card), END"""
    if t < T2: return 'FULL'
    if t < t3_comp - 0.02: return 'SPLIT'
    if t < T4: return 'FULL'
    if t < T4b: return 'GRAPHIC'
    if t < T5: return 'FULL'
    if t < T_END: return 'SPLIT'
    return 'END'

# speaker framing per segment: zoom (source px -> 1080 px) and the face's target height in the output frame
FRAMING = {'S1a': (1.20, 1.25, .42), 'S1b': (1.50, 1.55, .43), 'S3': (1.85, 1.92, .44), 'S4b': (1.55, 1.62, .44)}   # head stays below the triangle

# ---------------------------------------------------------------- face track (YuNet, 10 Hz, 1080x1920 upright coordinates)
FT = json.load(open('../bridl360-reels/out/reel3_face_track.json'))
def _smooth(tr):
    t = np.array([r[0] for r in tr]); xs = np.array([r[1] if r[1] is not None else np.nan for r in tr], float)
    ys = np.array([r[2] if r[2] is not None else np.nan for r in tr], float)
    for a in (xs, ys):
        m = np.isnan(a)
        if m.any(): a[m] = np.interp(t[m], t[~m], a[~m])
    k = np.exp(-np.linspace(-2, 2, 9) ** 2); k /= k.sum()
    return t, np.convolve(np.pad(xs, 4, mode='edge'), k, 'valid'), np.convolve(np.pad(ys, 4, mode='edge'), k, 'valid')
FACE = {n: _smooth(tr) for n, tr in FT.items()}
def face(take, ts):
    t, xs, ys = FACE[take]; return float(np.interp(ts, t, xs)), float(np.interp(ts, t, ys))

# ---------------------------------------------------------------- video readers
class Reader:
    def __init__(self, path, t0, dur, vf, size):
        self.size = size
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', path, '-t', f'{dur + 0.3:.3f}', '-an', '-vf', vf,
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.last = None; self.k = -1
    def get(self, k):
        while self.k < k:
            b = self.p.stdout.read(self.size[0] * self.size[1] * 3)
            if len(b) == self.size[0] * self.size[1] * 3: self.last = np.frombuffer(b, np.uint8).reshape(self.size[1], self.size[0], 3)
            self.k += 1
        return self.last
    def close(self): self.p.kill()

_readers = {}; CUR_OFF = [0.0, 0.0]; GRADED = set(); CUR_SEG = ['']
def speaker_frame(seg, k):
    key = ('spk', seg['name'])
    if key not in _readers:
        for kk in [x for x in _readers if x[0] == 'spk']: _readers.pop(kk).close()
        src = FOOT.format(seg['take']); vf = 'transpose=1,fps=30'; size = (1080, 1920); ss = seg['a']
        if os.path.exists(f"out/graded/{seg['name']}.mp4"):   # LOOK A / B grade (grade.py), 30 fps, upright, starts at seg['a']
            src = f"out/graded/{seg['name']}.mp4"; vf = 'null'; ss = 0; GRADED.add(seg['name'])
        if UPS:                                    # AI-upscaled crop (x2) of exactly the region the edit shows, with its offset
            src = f"{UPS}/{seg['name']}.mp4"; vf = 'fps=30'; ss = 0; GRADED.add(seg['name'])
            o = json.load(open(f"{UPS}/{seg['name']}.json"))
            wh = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                          '-of', 'csv=p=0', src], text=True).strip().split(',')
            size = (int(wh[0]), int(wh[1])); _readers[('off', seg['name'])] = (o['ox'], o['oy'])
        _readers[key] = Reader(src, ss, seg['b'] - seg['a'], vf, size)
    CUR_OFF[:] = _readers.get(('off', seg['name']), (0.0, 0.0)); CUR_SEG[0] = seg['name']
    return _readers[key].get(k - seg['k0'])

# Sage by Raghava stills (BRIDL360 portfolio), from the developer's launch films
STILLS = {'villa': (B1, 80.5), 'drone': (B2, 65.4), 'pool': (B1, 92.7), 'night': (B1, 158.0)}   # sharpest frame in each shot
_still = {}
def sage_still(name):
    if name not in _still:
        src, t = STILLS[name]; p = f'{UPS or "out/ups"}/still_{name}.png'   # AI-upscaled stills whenever they exist
        if p and os.path.exists(p): _still[name] = np.asarray(Image.open(p).convert('RGB'))
        else:
            b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', src, '-frames:v', '1', '-vf', 'crop=1312:738', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                               capture_output=True).stdout
            _still[name] = np.frombuffer(b, np.uint8).reshape(738, 1312, 3)
    return _still[name]

# ---------------------------------------------------------------- grading
_lut = None
def grade_speaker(img):
    """the real grade is grade.py (LOOK A/B with a subject mask); this simple LUT is only a fallback for ungraded sources"""
    global _lut
    if CUR_SEG[0] in GRADED: return img
    if _lut is None:
        x = np.arange(256) / 255
        c = np.interp(x, [0, .12, .45, .8, .93, 1], [.015, .10, .46, .80, .905, .955])
        _lut = [np.clip(c * m * 255, 0, 255).astype(np.uint8) for m in (1.025, 1.0, .965)]
    out = np.dstack([cv2.LUT(img[..., i], _lut[i]) for i in range(3)])
    return out

def cover(img, w, h, zoom=1.0, fx=.5, fy=.5):
    """scale-to-cover crop (with a push-in factor) around a focus point, cv2 resize"""
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * zoom
    cw, ch = w / s, h / s; x0 = clamp(fx * iw - cw / 2, 0, iw - cw); y0 = clamp(fy * ih - ch / 2, 0, ih - ch)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(img, M, (int(w), int(h)), flags=cv2.INTER_LANCZOS4 if not DRAFT else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def frame_speaker(img, take, ts, z, face_y, w, h, punch=1.0, xoff=0.0):
    """place the speaker: zoom z (relative to the 1080-wide source), face at height face_y of the w x h panel, face-tracked"""
    fx, fy = face(take, ts)
    src_scale = 2.0 if UPS else 1.0
    s = z * punch * SC / src_scale
    fxs, fys = (fx - CUR_OFF[0]) * src_scale, (fy - CUR_OFF[1]) * src_scale
    tx = w / 2 + P(xoff) - s * fxs; ty = face_y * h - s * fys
    tx = clamp(tx, w - s * img.shape[1], 0); ty = clamp(ty, h - s * img.shape[0], 0)
    M = np.float32([[s, 0, tx], [0, s, ty]])
    out = cv2.warpAffine(img, M, (int(w), int(h)), flags=cv2.INTER_LANCZOS4 if not DRAFT else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if DRAFT: return out
    o = out.astype(np.float32); return np.clip(o + .32 * (o - cv2.GaussianBlur(o, (0, 0), .85 * SC)), 0, 255)

# ---------------------------------------------------------------- board background (BRIDL360 blue, blueprint grid)
_bg = {}
def board_bg(w, h):
    key = (w, h)
    if key not in _bg:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((xx - w * .5) / w) ** 2 + ((yy - h * .42) / max(h, w)) ** 2)
        base = BLUE[None, None] * (1.12 - .85 * r)[..., None] + NAVY[None, None] * (.75 * r)[..., None]
        g = P(54); lines = ((np.abs((xx % g) - g / 2) > g / 2 - P(.9)) | (np.abs((yy % g) - g / 2) > g / 2 - P(.9))).astype(np.float32)
        base = base * (1 - .06 * lines[..., None]) + 255 * .06 * lines[..., None]
        rng = np.random.default_rng(3); base += rng.normal(0, 1.4, (h, w, 1))
        _bg[key] = np.clip(base, 0, 255).astype(np.float32)
    return _bg[key].copy()

# ---------------------------------------------------------------- text
FONTS = {'hero': 'Poppins-900i.ttf', 'heavy': 'Poppins-900.ttf', 'small': 'Poppins-Italic.ttf', 'semi': 'Poppins-SemiBold.ttf',
         'med': 'Poppins-Medium.ttf', 'reg': 'Poppins-Regular.ttf', 'bold': 'Poppins-Bold.ttf', 'hand': 'Caveat-700.ttf', 'handm': 'Caveat-500.ttf',
         'light': 'Poppins-Light.ttf'}
_fc = {}
def font(key, px):
    k = (key, int(px))
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + FONTS[key], max(4, int(px)))
    return _fc[k]
_sc = {}
def text_mask(text, key, size, track=0.0):
    """alpha mask (float32 0..1) of a text line at output scale, with padding; returns (mask, ascent_px)"""
    k = (text, key, size, track)
    if k in _sc: return _sc[k]
    px = P(size); f = font(key, px); pad = int(px * .35)
    asc, desc = f.getmetrics(); sp = track * px
    widths = [f.getlength(ch) for ch in text]; tw = sum(widths) + sp * max(0, len(text) - 1)
    im = Image.new('L', (int(tw + 2 * pad + px * .3), int(asc + desc + 2 * pad)), 0); d = ImageDraw.Draw(im)
    if track == 0: d.text((pad, pad), text, font=f, fill=255)
    else:
        x = pad
        for ch, w_ in zip(text, widths): d.text((x, pad), ch, font=f, fill=255); x += w_ + sp
    a = np.asarray(im, np.float32) / 255
    _sc[k] = (a, pad + asc); return _sc[k]

def paste(fr, mask, cx, cy, color, alpha=1.0, scale=1.0, shadow=0.0, sh_off=(0, 6), sh_blur=12, vblur=0.0, grad=None, anchor='c'):
    """composite a mask in a colour (or a vertical gradient grad=(top, bottom)) centred at (cx, cy) output px"""
    if alpha <= .003: return
    m = mask
    if abs(scale - 1) > .004: m = cv2.resize(m, (max(2, int(m.shape[1] * scale)), max(2, int(m.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    if vblur > .5: kz = int(vblur) | 1; m = cv2.blur(m, (1, kz))
    h, w = m.shape
    X = int(cx - (w / 2 if anchor == 'c' else 0 if anchor == 'l' else w)); Y = int(cy - h / 2)
    if shadow > 0:
        sm = cv2.GaussianBlur(m, (0, 0), P(sh_blur) / 2)
        _blend(fr, sm, X + int(P(sh_off[0])), Y + int(P(sh_off[1])), np.zeros(3, np.float32), alpha * shadow)
    if grad is not None:
        g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
        col = grad[0][None, None] * (1 - g) + grad[1][None, None] * g
        _blend(fr, m, X, Y, col, alpha)
    else: _blend(fr, m, X, Y, color, alpha)
def _blend(fr, m, X, Y, color, alpha):
    h, w = m.shape; x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, fr.shape[1]), min(Y + h, fr.shape[0])
    if x1 <= x0 or y1 <= y0: return
    A = m[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    col = color[y0 - Y:y1 - Y] if (isinstance(color, np.ndarray) and color.ndim == 3) else color
    reg[:] = reg * (1 - A) + col * A

def rrect_mask(w, h, r):
    """anti-aliased rounded rectangle mask at output scale (w, h, r in output px)"""
    ss = 3; im = Image.new('L', (int(w * ss), int(h * ss)), 0)
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=int(r * ss), fill=255)
    return np.asarray(im.resize((int(w), int(h)), Image.LANCZOS), np.float32) / 255

# ---------------------------------------------------------------- captions (CAP-1 style)
def chunk_words(take, spec):
    out = []
    for idx, role in spec:
        a, b = (idx, idx) if isinstance(idx, int) else idx
        txt = ' '.join(WORDS[take][i][0] for i in range(a, b + 1))
        txt = txt.replace('.', '').replace(',', '')                    # no punctuation on screen
        out.append((txt.upper() if role == 'h' else txt.lower(), role, out_t(take, WORDS[take][a][1])))
    return out
CAPS = []
for take, spec in CHUNKS:
    ws = chunk_words(take, spec); CAPS.append(dict(take=take, words=ws, t0=ws[0][2]))
for i, c in enumerate(CAPS):
    nxt = CAPS[i + 1]['t0'] if i + 1 < len(CAPS) else T_END
    li = CHUNKS[i][1][-1][0]; li = li if isinstance(li, int) else li[1]
    last_end = out_t(c['take'], WORDS[c['take']][li][2])
    c['t1'] = min(nxt, last_end + .45)

def caption_y(t):
    L = layout(t)
    if L == 'SPLIT': return 1040
    if L == 'GRAPHIC': return 1040
    seg = seg_at(t)
    return {'S1a': 1180, 'S1b': 1255, 'S3': 1235, 'S4b': 1270}.get(seg['name'], 1200)   # below the chin (faces sit lower now)

def draw_caption(fr, t):
    c = next((c for c in CAPS if c['t0'] - .02 <= t < c['t1']), None)
    if c is None: return
    L = layout(t); dark = L == 'GRAPHIC'
    small_col = np.array([225, 236, 255], np.float32) if dark else NAVY
    hero_grad = (np.array([140, 195, 255], np.float32), WHITE) if dark else (LBLUE, BLUE)
    # lines: smalls before the hero / hero / smalls after
    hi = next(i for i, w in enumerate(c['words']) if w[1] == 'h')
    lines = []
    if hi > 0: lines.append(('s', c['words'][:hi]))
    lines.append(('h', [c['words'][hi]]))
    if hi + 1 < len(c['words']): lines.append(('s', c['words'][hi + 1:]))
    HS, SS = 118, 50
    hero_txt = c['words'][hi][0]; hm, _ = text_mask(hero_txt, 'hero', HS)
    hscale = min(1.0, P(900) / hm.shape[1])
    heights = [P(SS * 1.12) if r == 's' else hm.shape[0] * hscale * .80 for r, _ in lines]
    y = P(caption_y(t)) - sum(heights) / 2
    if L == 'SPLIT': y = max(y, P(SPLIT_PH + 45))                    # never on the board above the seam, always above the head
    for (role, ws), lh in zip(lines, heights):
        cy = y + lh / 2
        if role == 'h':
            txt, _, ton = ws[0]; u = (t - ton) / .18
            if u < 0: y += lh; continue
            sc = (1.22 - .22 * back(u)) * hscale; vb = P(26) * (1 - eout(u)) if not DRAFT else 0
            paste(fr, hm, P(540), cy, None, min(1, u * 3), sc, shadow=.28, sh_off=(0, 5), sh_blur=14, vblur=vb, grad=hero_grad)
            if txt == 'COMPROMISE':                          # the one red accent: a cracked underline
                lw = hm.shape[1] * hscale * .86 * eout((t - ton - .15) / .3)
                if lw > 2:
                    ul = np.ones((max(2, int(P(10))), max(2, int(lw))), np.float32)
                    paste(fr, ul, P(540) - hm.shape[1] * hscale * .43, cy + lh * .56, RED, 1, anchor='l')
        else:
            # small words appear word by word, rising 14 px
            parts = [(w[0], w[2]) for w in ws]; masks = [text_mask(p[0], 'small', SS)[0] for p in parts]
            gap = P(SS * .28); tot = sum(m.shape[1] for m in masks) - P(SS * .7) * (len(masks) - 1) + gap * (len(masks) - 1)
            x = P(540) - tot / 2
            for (txt, ton), m in zip(parts, masks):
                u = (t - ton) / .16
                if u >= 0:
                    paste(fr, m, x + m.shape[1] / 2, cy + P(14) * (1 - eout(u)), small_col, min(1, u * 2.5), shadow=.0 if not dark else .25)
                x += m.shape[1] - P(SS * .7) + gap
        y += lh

def seg_at(t):
    for s in SEG:
        if s['t0'] <= t < s['t1']: return s
    return SEG[-1]

# ---------------------------------------------------------------- the triangle (through-line object)
TRI_N = np.array([[-178, -262], [313, -6], [-137, 268]], np.float32)   # Good, Fast, Cheap (user's drawing, centred)
LABELS = ['Good', 'Fast', 'Cheap']
LAB_OFF = np.array([[-40, -78], [118, 2], [-30, 82]], np.float32)
def wobble_path(p0, p1, seed, n=48, amp=2.4):
    t = np.linspace(0, 1, n, dtype=np.float32)[:, None]; pts = p0 * (1 - t) + p1 * t
    d = p1 - p0; nrm = np.array([-d[1], d[0]], np.float32) / (np.linalg.norm(d) + 1e-6)
    w = amp * (np.sin(t * 7.1 + seed) * .6 + np.sin(t * 13.7 + seed * 2.3) * .4)
    return pts + nrm * w

class Tri:
    """state for one moment: positions in output px; lit/crossed 0..1 per corner"""
    def __init__(self, cx, cy, s): self.cx, self.cy, self.s = cx, cy, s
    def verts(self): return np.array([[P(self.cx) + P(v[0]) * self.s, P(self.cy) + P(v[1]) * self.s] for v in TRI_N], np.float32)

def draw_tri(fr, tri, draw=1.0, lit=(0, 0, 0), crossed=(0, 0, 0), edge=None, fill=None, fill_a=0.0, label_a=1.0, show_center=0.0,
             line_col=None, crack=0.0, apart=0.0, t=0.0, label_scale=1.0, ticks=(0, 0, 0), theme='dark', dim=(0, 0, 0)):
    light = theme == 'light'
    if line_col is None: line_col = NAVY if light else WHITE
    idle = NAVY if light else WHITE; pill_c = BLUE if light else WHITE; pill_t = WHITE if light else BLUE
    V = tri.verts(); cen = V.mean(0)
    if apart > 0:                                   # break apart: each corner drifts out from the centre and spins
        V = V + (V - cen) * apart * .22 + np.array([[-P(20), P(40)], [-P(30), -P(30)], [-P(10), P(30)]], np.float32) * apart
    # fill (property image clipped to the triangle)
    if fill is not None and fill_a > .01:
        x0, y0 = np.floor(V.min(0)).astype(int); x1, y1 = np.ceil(V.max(0)).astype(int)
        x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, fr.shape[1]), min(y1, fr.shape[0])
        if x1 - x0 > 4 and y1 - y0 > 4:
            src_, z_, fx_, fy_ = fill if isinstance(fill, tuple) else (fill, 1.0, .5, .5)
            img = cover(src_, x1 - x0, y1 - y0, z_, fx_, fy_).astype(np.float32)
            m = np.zeros((y1 - y0, x1 - x0), np.float32)
            cv2.fillPoly(m, [np.round((V - [x0, y0]) * 4).astype(np.int32)], 1.0, cv2.LINE_AA, shift=2)
            m = cv2.GaussianBlur(m, (0, 0), P(1.2)) * fill_a
            reg = fr[y0:y1, x0:x1]; reg[:] = reg * (1 - m[..., None]) + img * m[..., None]
    # edges (hand-drawn), stroke-on
    edges = [(0, 1), (1, 2), (2, 0)]
    total = 3.0; prog = draw * total
    lay = np.zeros(fr.shape[:2], np.float32); hl = np.zeros(fr.shape[:2], np.float32)
    th = max(1, int(round(P(5.0) * max(tri.s, .55))))
    for ei, (a, b) in enumerate(edges):
        f = clamp(prog - ei)
        if f <= 0: continue
        pts = wobble_path(V[a], V[b], seed=ei * 1.7 + 0.3, amp=P(2.4) * tri.s)
        n = max(2, int(len(pts) * f)); pts = pts[:n]
        if crack > 0 and ei == 0:                   # a crack: the edge splits near its middle
            mid = len(pts) // 2; g = int(crack * 6)
            for seg_pts in (pts[:max(2, mid - g)], pts[min(len(pts) - 2, mid + g):]):
                cv2.polylines(lay, [np.round(seg_pts * 4).astype(np.int32)], False, 1.0, th, cv2.LINE_AA, shift=2)
        else:
            cv2.polylines(lay, [np.round(pts * 4).astype(np.int32)], False, 1.0, th, cv2.LINE_AA, shift=2)
        if edge is not None and edge[ei] > 0:
            cv2.polylines(hl, [np.round(pts * 4).astype(np.int32)], False, float(edge[ei]), th * 3, cv2.LINE_AA, shift=2)
    if hl.max() > 0:
        _blend(fr, cv2.GaussianBlur(hl, (0, 0), P(1.0)), 0, 0, np.array([120, 185, 255], np.float32), .9)
    _blend(fr, lay, 0, 0, line_col, 1.0)
    # corners + labels
    for i in range(3):
        appear = clamp((draw * 3 - i * .9) / .6)
        if appear <= 0: continue
        vx, vy = V[i]; L = lit[i]; X = crossed[i]
        r = P(13) * max(tri.s, .5) * (1 + .35 * L)
        dot = np.zeros((int(r * 2 + 6), int(r * 2 + 6)), np.float32)
        cv2.circle(dot, (int(r + 3), int(r + 3)), int(r), 1.0, -1, cv2.LINE_AA)
        paste(fr, dot, vx, vy, idle * (1 - L) + LBLUE * L if L > 0 else idle, appear * (1 - .55 * X) * (1 - dim[i]))
        if L > .05:
            ring = np.zeros_like(dot); cv2.circle(ring, (int(r + 3), int(r + 3)), int(r), 1.0, max(1, int(P(3))), cv2.LINE_AA)
            paste(fr, ring, vx, vy, WHITE, appear * L)
        # label: hand-written; lit = white pill with blue text
        ls = 78 * tri.s * label_scale; lm, _ = text_mask(LABELS[i], 'hand', ls)
        lx, ly = vx + P(LAB_OFF[i][0]) * tri.s * label_scale, vy + P(LAB_OFF[i][1]) * tri.s * label_scale
        pop = back((L - .0) / .6) if L > 0 else 0
        if L > .02:
            pw, ph = lm.shape[1] * .92 + P(24) * tri.s, lm.shape[0] * .62
            pm = rrect_mask(pw, ph, ph / 2)
            paste(fr, pm, lx, ly + P(4) * tri.s, pill_c, appear * clamp(L * 1.6), 1 + .08 * (1 - pop))
        colr = pill_t * clamp(L * 1.6) + idle * (1 - clamp(L * 1.6))
        paste(fr, lm, lx, ly, colr, appear * label_a * (1 - .6 * X) * (1 - dim[i]), 1 + .08 * (1 - pop) if L > .02 else 1.0, shadow=.25 if (L < .5 and not light) else 0)
        if X > 0:                                       # red cross drawn over the label
            cr = np.zeros((int(lm.shape[0] * 1.0), int(lm.shape[1] * .95)), np.float32); hh, ww = cr.shape
            a1 = clamp(X * 2); a2 = clamp(X * 2 - 1); tw_ = max(2, int(P(7) * tri.s))
            if a1 > 0: cv2.line(cr, (int(ww * .12), int(hh * .22)), (int(ww * .12 + ww * .76 * a1), int(hh * .22 + hh * .56 * a1)), 1.0, tw_, cv2.LINE_AA)
            if a2 > 0: cv2.line(cr, (int(ww * .88), int(hh * .22)), (int(ww * .88 - ww * .76 * a2), int(hh * .22 + hh * .56 * a2)), 1.0, tw_, cv2.LINE_AA)
            paste(fr, cr, lx, ly, RED, appear)
        if ticks[i] > 0:
            dtk = int(max(lm.shape[0] * .62 * .95, P(20))); tk = np.zeros((dtk, dtk), np.float32); hh, ww = tk.shape   # as tall as the pill
            half = max(lm.shape[1] * .92 + P(24) * tri.s, lm.shape[1]) / 2          # beside the pill, on its centre line
            tkx, tky = lx + half + P(9) * max(tri.s, .4) + ww / 2, ly + P(4) * tri.s
            pts = np.array([[ww * .2, hh * .55], [ww * .42, hh * .76], [ww * .82, hh * .28]], np.float32); f = clamp(ticks[i])
            cv2.circle(tk, (ww // 2, hh // 2), int(ww * .48), 1.0, -1, cv2.LINE_AA)
            paste(fr, tk, tkx, tky, GREEN, f)
            chk = np.zeros_like(tk)
            seg1 = clamp(f * 2); seg2 = clamp(f * 2 - 1)
            p1 = pts[0] + (pts[1] - pts[0]) * seg1
            cv2.line(chk, tuple(np.round(pts[0]).astype(int)), tuple(np.round(p1).astype(int)), 1.0, max(2, int(P(5) * tri.s)), cv2.LINE_AA)
            if seg2 > 0:
                p2 = pts[1] + (pts[2] - pts[1]) * seg2
                cv2.line(chk, tuple(np.round(pts[1]).astype(int)), tuple(np.round(p2).astype(int)), 1.0, max(2, int(P(5) * tri.s)), cv2.LINE_AA)
            paste(fr, chk, tkx, tky, WHITE, f)
    if show_center > 0:
        cm, _ = text_mask('Property', 'hand', 84 * tri.s); paste(fr, cm, cen[0], cen[1], WHITE, show_center, shadow=.35)

# ---------------------------------------------------------------- icons
def icon_coin(fr, cx, cy, s, a, tick=0.0):
    r = P(50) * s; m = np.zeros((int(r * 2 + 8), int(r * 2 + 8)), np.float32); cv2.circle(m, (int(r + 4), int(r + 4)), int(r), 1.0, -1, cv2.LINE_AA)
    paste(fr, m, cx, cy, None, a, shadow=.3, sh_blur=14, grad=(LBLUE, BLUE))
    rm, _ = text_mask('₹', 'heavy', 60 * s); paste(fr, rm, cx, cy + P(2) * s, WHITE, a)
    if tick > 0: _tick(fr, cx + r * .75, cy - r * .75, s * .8, tick * a)
def icon_clock(fr, cx, cy, s, a, t, tick=0.0, on_blue=False):
    r = P(50) * s; m = np.zeros((int(r * 2 + 8), int(r * 2 + 8)), np.float32); c = int(r + 4)
    cv2.circle(m, (c, c), int(r), 1.0, -1, cv2.LINE_AA)
    if on_blue: paste(fr, m, cx, cy, WHITE, a, shadow=.3, sh_blur=14)
    else: paste(fr, m, cx, cy, None, a, shadow=.3, sh_blur=14, grad=(LBLUE, BLUE))
    hd = np.zeros_like(m); ang = t * 5.0
    cv2.line(hd, (c, c), (int(c + r * .62 * math.sin(ang)), int(c - r * .62 * math.cos(ang))), 1.0, max(2, int(P(6) * s)), cv2.LINE_AA)
    cv2.line(hd, (c, c), (int(c + r * .40 * math.sin(ang / 12)), int(c - r * .40 * math.cos(ang / 12))), 1.0, max(2, int(P(7) * s)), cv2.LINE_AA)
    cv2.circle(hd, (c, c), int(r * .86), 1.0, max(1, int(P(3) * s)), cv2.LINE_AA)
    paste(fr, hd, cx, cy, BLUE if on_blue else WHITE, a)
    if tick > 0: _tick(fr, cx + r * .75, cy - r * .75, s * .8, tick * a)
def _tick(fr, cx, cy, s, a):
    r = P(24) * s; m = np.zeros((int(r * 2 + 6), int(r * 2 + 6)), np.float32); c = int(r + 3)
    cv2.circle(m, (c, c), int(r), 1.0, -1, cv2.LINE_AA); paste(fr, m, cx, cy, GREEN, a)
    k_ = np.zeros_like(m); cv2.line(k_, (int(c - r * .45), c), (int(c - r * .1), int(c + r * .38)), 1.0, max(2, int(P(4) * s)), cv2.LINE_AA)
    cv2.line(k_, (int(c - r * .1), int(c + r * .38)), (int(c + r * .5), int(c - r * .4)), 1.0, max(2, int(P(4) * s)), cv2.LINE_AA)
    paste(fr, k_, cx, cy, WHITE, a)
def up_arrow(hh, th):
    m = np.zeros((int(hh), int(hh * .8)), np.float32); w = m.shape[1]
    cv2.line(m, (w // 2, int(hh * .9)), (w // 2, int(hh * .12)), 1.0, th, cv2.LINE_AA)
    cv2.line(m, (w // 2, int(hh * .1)), (int(w * .12), int(hh * .45)), 1.0, th, cv2.LINE_AA)
    cv2.line(m, (w // 2, int(hh * .1)), (int(w * .88), int(hh * .45)), 1.0, th, cv2.LINE_AA)
    return m
def price_tag(fr, cx, cy, s, a):
    tm, _ = text_mask('₹', 'heavy', 50 * s); ar = up_arrow(P(40) * s, max(2, int(P(6) * s)))
    w, h = tm.shape[1] + ar.shape[1] + P(26) * s, tm.shape[0] * .78
    paste(fr, rrect_mask(w, h, h / 2), cx, cy, WHITE, a, shadow=.3)
    paste(fr, tm, cx - ar.shape[1] * .45, cy, RED, a); paste(fr, ar, cx + tm.shape[1] * .32, cy + P(2) * s, RED, a)
def check_mask(w, h, th):
    m = np.zeros((int(h), int(w)), np.float32)
    cv2.line(m, (int(w * .08), int(h * .55)), (int(w * .38), int(h * .85)), 1.0, th, cv2.LINE_AA)
    cv2.line(m, (int(w * .38), int(h * .85)), (int(w * .92), int(h * .15)), 1.0, th, cv2.LINE_AA)
    return m

# ---------------------------------------------------------------- the board scenes
def kb(name, u, fx, fy):
    """a still with a slow push-in (Ken Burns): (image, zoom, focus x, focus y) for draw_tri's fill"""
    return (sage_still(name), 1.03 + .07 * eio(clamp(u, 0, 1.3) / 1.3), fx, fy)

def tri_state(t):
    """the triangle's state on the board (S2 to S4a), by time"""
    st = dict(lit=[0, 0, 0], crossed=[0, 0, 0], edge=[0, 0, 0], fill=None, fill_a=0.0, crack=0.0, apart=0.0, show_center=0.0)
    if t < T3:
        st['lit'] = [eout((t - t_manchi) / .3), eout((t - t_fast) / .3), 0]
        st['crossed'][2] = clamp((t - t_cheap - .05) / .35)
        st['edge'][0] = eout((t - t_fast - .1) / .35)
        if t < t_manchi: st['show_center'] = 1.0
        else: st['show_center'] = 1 - clamp((t - t_manchi) / .2)
        if t >= t_manchi:
            # GOOD = the finished villa, FAST = the aerial of all the villas going up, then the pool (the price of having both)
            if t < t_fast: st['fill'] = kb('villa', (t - t_manchi) / (t_fast - t_manchi), .50, .56); st['fill_a'] = eout((t - t_manchi) / .25)
            elif t < t_time2: st['fill'] = kb('drone', (t - t_fast) / (t_time2 - t_fast), .52, .55); st['fill_a'] = 1.0
            else: st['fill'] = kb('pool', (t - t_time2) / (T3 - t_time2), .55, .55); st['fill_a'] = 1.0
    else:
        reset = clamp((t - T3) / .2)
        st['lit'] = [0, eout((t - t3_fast) / .3), eout((t - t3_cheap) / .3)]
        st['crossed'][0] = clamp((t - t3_manchi - .05) / .35)
        st['edge'][1] = eout((t - t3_fast - .1) / .35)
        st['crossed'][2] = 0.0
        if t < T3 + .2: st['fill'] = kb('pool', 1 + (t - T3) / (T3 - t_time2), .55, .55); st['fill_a'] = 1 - reset
    return st

def board_split(t, panel_h):
    """top panel of the SPLIT layout: blue board with the triangle (S2-S3) or the comment / shortlist (S5)"""
    bg = board_bg(W, int(panel_h))
    if t < T4:
        m_ = eio((t - T2) / .38)                       # the mini triangle grows into the board triangle (through-line)
        tri = Tri(500 + (BOARD_TRI[0] - 500) * m_, 340 + (BOARD_TRI[1] - 340) * m_, .50 + (BOARD_TRI[2] - .50) * m_)
        st = tri_state(t)
        draw_tri(bg, tri, 1.0, st['lit'], st['crossed'], st['edge'], st['fill'], st['fill_a'], show_center=st['show_center'], t=t)
        if t >= t_time2 and t < T3:
            a = back((t - t_time2) / .35); V = tri.verts()
            icon_clock(bg, (V[0][0] + V[2][0]) / 2 - P(70), (V[0][1] + V[2][1]) / 2, .95 * a, clamp((t - t_time2) / .15), t, on_blue=True)
        if t >= T3 + .15:
            qa = eout((t - T3 - .15) / .3) * (1 - .5 * clamp((t - t3_manchi) / .3))
            qm, _ = text_mask('?', 'hand', 190); cen_ = tri.verts().mean(0); paste(bg, qm, cen_[0], cen_[1], WHITE, .55 * qa)
        if t >= t_price and t < T3:
            a = back((t - t_price) / .35); V = tri.verts()
            price_tag(bg, V[2][0] + P(150), V[2][1] + P(20), 1.0 * a, clamp((t - t_price) / .15))
    else:
        scene_s5(bg, t)
    return bg

BADGE = (215, 238, .30)                            # S5 triangle badge (your pick), inside the 72 px side margin

def scene_s5(bg, t):
    """board 1080 x 840: badge (your pick) top-left, comment box -> shortlist card centre, sent message top-right"""
    hh = bg.shape[0]
    m_ = eio((t - T5) / .38); bx, by, bs = BADGE
    tri = Tri(500 + (bx - 500) * m_, 340 + (by - 340) * m_, .50 + (bs - .50) * m_)
    draw_tri(bg, tri, 1.0, (1, 1, 0), (0, 0, 0), (1, 0, 0), label_scale=1.25, ticks=(1, 1, 0), dim=(0, 0, .62))
    # 1. comment box
    ca = eout((t - t5_budget + .1) / .3) * (1 - eout((t - t5_best + .05) / .25))   # posted: it gives way to the shortlist
    cy0 = 575 - 60 * eout((t - t5_best + .05) / .25)
    cw, ch = P(860), P(190); X, Y = P(540), P(cy0)
    if ca > 0:
        paste(bg, rrect_mask(cw, ch, P(36)), X, Y + P(30) * (1 - ca), WHITE, ca, shadow=.35, sh_off=(0, 14), sh_blur=30)
        av = np.zeros((int(P(76)), int(P(76))), np.float32); cv2.circle(av, (int(P(38)), int(P(38))), int(P(36)), 1.0, -1, cv2.LINE_AA)
        paste(bg, av, X - cw / 2 + P(70), Y - P(20) + P(30) * (1 - ca), np.array([210, 220, 235], np.float32), ca)
        nm, _ = text_mask('you', 'semi', 30); paste(bg, nm, X - cw / 2 + P(128), Y - P(48) + P(30) * (1 - ca), INK, ca, anchor='l')
        full = 'Budget: ₹ ___  ·  Priority: Good + Fast'
        n1 = int(clamp((t - t5_budget - .05) / .55) * 13)
        n2 = int(clamp((t - t5_pri) / .55) * (len(full) - 13))
        typed = full[:n1 + (n2 if n1 >= 13 else 0)]
        if typed:
            tm, _ = text_mask(typed, 'reg', 29); paste(bg, tm, X - cw / 2 + P(128), Y + P(8) + P(30) * (1 - ca), INK, ca, anchor='l')
            caret = (int(t * 2.5) % 2 == 0) and t < t5_comment + .3
            if caret:
                cm_ = np.ones((int(P(34)), max(2, int(P(3)))), np.float32)
                paste(bg, cm_, X - cw / 2 + P(128) + tm.shape[1] - P(6), Y + P(8), BLUE, ca)
        pa = eout((t - t5_comment) / .2)                 # Post button pressed on "comment"
        pm, _ = text_mask('Post', 'bold', 30)
        paste(bg, pm, X + cw / 2 - P(62), Y - P(48) + P(30) * (1 - ca), BLUE * pa + np.array([150, 170, 200], np.float32) * (1 - pa), ca, 1 + .15 * math.sin(clamp((t - t5_comment) / .25) * math.pi))
    # 2. shortlist card (Sage by Raghava, real facts from the developer's film): photo on top, title row, facts row, no dead space
    sa = eout((t - t5_best) / .35)
    if sa > 0:
        cw2, ch2 = P(860), P(450); X2, Y2 = P(540), P(602) + P(100) * (1 - sa)
        top = Y2 - ch2 / 2
        paste(bg, rrect_mask(cw2, ch2, P(40)), X2, Y2, WHITE, sa, shadow=.4, sh_off=(0, 18), sh_blur=36)
        names = ['villa', 'pool', 'night']; dt = max(0, t - t5_best); idx = int(dt / .6) % 3
        ph = cover(sage_still(names[idx]), int(cw2 - P(36)), int(P(280)), 1.04 + .05 * ((dt % .6) / .6), .5, .55).astype(np.float32)
        pmask = rrect_mask(ph.shape[1], ph.shape[0], P(26))
        _blend(bg, pmask * sa, int(X2 - ph.shape[1] / 2), int(top + P(18)), ph, 1.0)
        for j in range(3):                               # carousel dots
            dm = np.zeros((int(P(16)), int(P(16))), np.float32); cv2.circle(dm, (int(P(8)), int(P(8))), int(P(6)), 1.0, -1, cv2.LINE_AA)
            paste(bg, dm, X2 + P((j - 1) * 26), top + P(18) + ph.shape[0] - P(24), WHITE, sa * (1 if j == idx else .5))
        ty1 = top + P(18 + 280 + 52); ty2 = ty1 + P(50)
        tm, _ = text_mask('Sage by Raghava', 'bold', 40); paste(bg, tm, X2 - cw2 / 2 + P(36), ty1, INK, sa, anchor='l')
        sm_, _ = text_mask('Kollur  ·  4 BHK villas  ·  private pool', 'reg', 27)
        paste(bg, sm_, X2 - cw2 / 2 + P(36), ty2, np.array([70, 84, 110], np.float32), sa, anchor='l')
        st = back((t - t5_short) / .3)                   # stamp: Shortlisted, right end of the title row
        if t >= t5_short:
            lm_, _ = text_mask('SHORTLISTED', 'bold', 26, .06); ck = check_mask(P(30), P(24), max(2, int(P(4))))
            w_, h_ = lm_.shape[1] + ck.shape[1] + P(30), lm_.shape[0] * .78; cxp = X2 + cw2 / 2 - P(36) - w_ / 2; ap = clamp((t - t5_short) / .1)
            paste(bg, rrect_mask(w_, h_, h_ / 2), cxp, ty1, BLUE, ap, 1.3 - .3 * st)
            paste(bg, ck, cxp - w_ / 2 + P(16) + ck.shape[1] / 2, ty1, WHITE, ap, 1.3 - .3 * st)
            paste(bg, lm_, cxp + ck.shape[1] / 2 + P(4), ty1, WHITE, ap, 1.3 - .3 * st)
    # 3. sent message (BRIDL360 blue bubble) top-right, level with the badge
    ma = eout((t - t5_pamp) / .3)
    if ma > 0:
        bw, bh = P(560), P(100); X3, Y3 = P(1080 - 72) - bw / 2, P(by) + P(30) * (1 - ma)
        paste(bg, rrect_mask(bw, bh, P(30)), X3, Y3, LBLUE, ma, shadow=.35, sh_off=(0, 10), sh_blur=22)
        mm, _ = text_mask('Your shortlist is ready', 'semi', 32); paste(bg, mm, X3 - bw / 2 + P(30), Y3 - P(4), WHITE, ma, anchor='l')
        ticks_c = WHITE if t - t5_pamp < .35 else np.array([150, 230, 255], np.float32)
        ck = check_mask(P(26), P(20), max(2, int(P(3.5))))
        paste(bg, ck, X3 + bw / 2 - P(58), Y3 + P(22), ticks_c, ma); paste(bg, ck, X3 + bw / 2 - P(44), Y3 + P(22), ticks_c, ma)

def scene_graphic(t):
    """S4a: full board, triangle lights all three at 'oke saari', breaks at 'ivvaleru'; speaker in a CAP-2 style card"""
    fr = board_bg(W, H)
    u_in = eout((t - T4) / .3)
    apart = eout((t - t4_ivv - .05) / .45)
    shake = P(9) * math.sin(t * 60) * clamp((t - t4_evaru) / .1) * (1 - clamp((t - t4_ivv) / .05))
    tri = Tri(470 + shake / SC, 470, 1.0 * (1.10 - .10 * u_in))
    allon = eout((t - t4_oke) / .25)
    draw_tri(fr, tri, 1.0, (allon, allon, allon), (0, 0, 0), (allon, allon, allon), crack=clamp((t - t4_evaru) / .3), apart=apart, t=t,
             line_col=WHITE * (1 - apart) + RED * apart * .0 + WHITE * 0)
    if apart > 0:                                      # the big red cross
        a = back((t - t4_ivv - .1) / .3); cr = np.zeros((int(P(420)), int(P(420))), np.float32); n_ = cr.shape[0]
        th = max(2, int(P(30)))
        f1 = clamp((t - t4_ivv - .05) / .15); f2 = clamp((t - t4_ivv - .17) / .15)
        if f1 > 0: cv2.line(cr, (int(n_ * .1), int(n_ * .1)), (int(n_ * (.1 + .8 * f1)), int(n_ * (.1 + .8 * f1))), 1.0, th, cv2.LINE_AA)
        if f2 > 0: cv2.line(cr, (int(n_ * .9), int(n_ * .1)), (int(n_ * (.9 - .8 * f2)), int(n_ * (.1 + .8 * f2))), 1.0, th, cv2.LINE_AA)
        paste(fr, cr, P(470), P(470), RED, 1.0, .9 + .1 * a, shadow=.35)
    # speaker card
    seg = S['S4a']; k = int(round(t * FPS)); img = speaker_frame(seg, k)
    ts = seg['a'] + (t - seg['t0'])
    cw, ch = P(620), P(700); spk = frame_speaker(grade_speaker(img), seg['take'], ts, 1.45, .42, cw, ch, 1.0 + .03 * (t - T4))
    m = rrect_mask(cw, ch, P(44)); X = int(P(540) - cw / 2); Y = int(P(1170) + P(60) * (1 - u_in))
    ring = cv2.dilate(m, np.ones((int(P(7)), int(P(7))), np.uint8)) - m
    _blend(fr, cv2.GaussianBlur(m, (0, 0), P(22)), X, Y + int(P(16)), np.zeros(3, np.float32), .45 * u_in)
    _blend(fr, m * u_in, X, Y, spk.astype(np.float32), 1.0)
    _blend(fr, np.clip(ring, 0, 1), X, Y, WHITE, .9 * u_in)
    return fr

# ---------------------------------------------------------------- mini triangle (FULL layouts) and the hook icons
def mini_tri(fr, t):
    """S1: drawn at 'okka RULE' above the head. S4b: rebuilt from the pieces at 'priority', two corners ticked at 'decide'"""
    if t < T2:
        d = eout((t - t_rule) / .55)
        if d <= 0: return
        cy = 360 if seg_at(t)['name'] == 'S1a' else 340
        draw_tri(fr, Tri(540 - 40, cy, .50), d, t=t, label_scale=1.25, theme='dark' if seg_at(t)['name'] == 'S1a' else 'light')   # LOOK B room is dark: white lines
    elif T4b <= t < T5:
        a = eout((t - t4_pri) / .4)
        if a <= 0: return
        tri = Tri(500, 330, .50)
        draw_tri(fr, tri, 1.0, (eout((t - t4_dec) / .3), eout((t - t4_dec - .18) / .3), 0), (0, 0, 0),
                 (eout((t - t4_dec - .2) / .3), 0, 0), apart=1 - a, label_scale=1.35,
                 ticks=(clamp((t - t4_dec) / .3), clamp((t - t4_dec - .18) / .3), 0), theme='light', dim=(0, 0, .62 * eout((t - t4_dec - .35) / .3)))
    elif t3_comp - .02 <= t < T4:                      # cracked badge during COMPROMISE
        draw_tri(fr, Tri(500, 320, .48), 1.0, (0, 1, 1), (1, 0, 0), (0, 1, 0), crack=1.0, label_scale=1.25, theme='dark')   # LOOK B: white on the dark wall

def hook_icons(fr, t):
    if not (S['S1b']['t0'] <= t < T2): return
    a1 = back((t - t_dab) / .35); a2 = back((t - t_time1) / .35)
    if t >= t_dab: icon_coin(fr, P(215), P(660), 1.3 * a1, clamp((t - t_dab) / .1), tick=eout((t - t_save) / .3))
    if t >= t_time1: icon_clock(fr, P(865), P(660), 1.3 * a2, clamp((t - t_time1) / .1), t, tick=eout((t - t_save - .1) / .3))

# ---------------------------------------------------------------- end card (BRIDL360 logo build, as in the launch film)
_mark = None
def mark_mask(hgt):
    global _mark
    if _mark is None:
        im = np.asarray(Image.open('img/logo_mark.png').convert('RGB')).astype(np.float32)
        wht = np.clip((im.min(2) - 120) / 120, 0, 1)            # white lines on #004AAD
        ys, xs = np.where(wht > .2); _mark = wht[ys.min() - 2:ys.max() + 3, xs.min() - 2:xs.max() + 3]
    hp = max(8, int(hgt)); return cv2.resize(_mark, (int(_mark.shape[1] * hp / _mark.shape[0]), hp), interpolation=cv2.INTER_AREA)

def scene_end(t):
    fr = board_bg(W, H); u = t - T_END
    # the triangle badge flies into the mark (through-line), then the 360-degree sweep reveals the mark
    size = P(420); cx, cy = P(540), P(800)
    fly = eio(u / .35)
    if fly < 1:
        tx, ty = BADGE[0] + (540 - 150 - BADGE[0]) * fly, BADGE[1] + (800 - 130 - BADGE[1]) * fly
        draw_tri(fr, Tri(tx, ty, BADGE[2] * (1 - .5 * fly)), 1.0, (1 - fly, 1 - fly, 0), label_a=1 - fly, label_scale=1.25,
                 ticks=(1 - fly, 1 - fly, 0), dim=(0, 0, .62))
    m = mark_mask(size); sweep = eio((u - .12) / .8) * 1.03
    if sweep > 0:
        h, w = m.shape; gy, gx = np.mgrid[0:h, 0:w]; ang = (np.arctan2(gx - w / 2, -(gy - h / 2)) / (2 * np.pi)) % 1.0
        mm = m * np.clip((sweep - ang) / .03, 0, 1)
        _blend(fr, mm, int(cx - w / 2), int(cy - h / 2), WHITE, 1.0)
    e = eout5((u - .65) / .6)
    wm, _ = text_mask('BRIDL360', 'semi', 108, .14); paste(fr, wm, cx, cy + P(320) + P(30) * (1 - e), WHITE, e)
    e2 = eout((u - .95) / .5)
    tg, _ = text_mask('Your trusted advisor in the home-buying process', 'light', 34)
    paste(fr, tg, cx, cy + P(430) + P(16) * (1 - e2), np.array([210, 226, 255], np.float32), e2)
    e3 = eout((u - 1.2) / .5)
    if e3 > 0:
        lw = P(300) * e3; ln = np.ones((max(2, int(P(2))), max(2, int(lw * 2))), np.float32)
        paste(fr, ln, cx, cy + P(500), WHITE, .6 * e3)
        ct, _ = text_mask('@bridl360   ·   +91 99666 96961', 'med', 40); paste(fr, ct, cx, cy + P(565) + P(14) * (1 - e3), WHITE, e3)
    return fr

# ---------------------------------------------------------------- compose one frame
def speaker_full(t, k, seg):
    z0, z1, fy = FRAMING[seg['name']]; u = (t - seg['t0']) / max(seg['t1'] - seg['t0'], .1)
    z = z0 + (z1 - z0) * eio(u)
    punch = 1 + .08 * math.exp(-(t - seg['t0']) / .09)        # punch-in on every cut
    if seg['name'] == 'S3':                                    # S3 full frame begins at COMPROMISE: punch from there
        punch = 1 + .10 * math.exp(-(t - t3_comp) / .09)
    img = speaker_frame(seg, k); ts = seg['a'] + (t - seg['t0'])
    return frame_speaker(grade_speaker(img), seg['take'], ts, z, fy, W, H, punch).astype(np.float32)

def compose(k):
    t = k / FPS; L = layout(t); seg = seg_at(t)
    if L == 'END': fr = scene_end(t)
    elif L == 'GRAPHIC': fr = scene_graphic(t)
    elif L == 'FULL':
        fr = speaker_full(t, k, seg); mini_tri(fr, t); hook_icons(fr, t)
    else:                                                      # SPLIT
        ph = int(round(P(SPLIT_PH))); fr = np.zeros((H, W, 3), np.float32)
        img = speaker_frame(seg, k); ts = seg['a'] + (t - seg['t0'])
        punch = 1 + .06 * math.exp(-(t - seg['t0']) / .09)
        bot = frame_speaker(grade_speaker(img), seg['take'], ts, 1.15 + .04 * (t - seg['t0']) / 5, .56, W, H - ph, punch)
        fr[ph:] = bot
        fr[:ph] = board_split(t, ph)
        sep = np.ones((max(2, int(P(4))), W), np.float32); _blend(fr, sep, 0, ph - int(P(2)), WHITE, .9)
    draw_caption(fr, t)
    # the end-card transition: the split board grows over the frame (last .3 s of S5)
    return fr

def render(frames=None, out=os.environ.get('PIC', 'out/pic.mp4')):
    ks = range(N) if frames is None else frames
    if frames is None:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-c:v', 'libx264', '-crf', '20' if DRAFT else ('10' if SC > 1 else '8'), '-preset', 'veryfast' if DRAFT else 'medium',
                                '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
        for k in ks:
            enc.stdin.write(np.clip(compose(k), 0, 255).astype(np.uint8).tobytes())
            if k % 60 == 0: print(f'{k}/{N}', flush=True)
        enc.stdin.close(); enc.wait()
    else:
        os.makedirs('out/stills', exist_ok=True)
        for k in ks:
            Image.fromarray(np.clip(compose(k), 0, 255).astype(np.uint8)).save(f'out/stills/f{k:04d}.png')
    for r in list(_readers.values()):
        if isinstance(r, Reader): r.close()

if __name__ == '__main__':
    print('segments', [(s['name'], round(s['t0'], 2), round(s['t1'], 2)) for s in SEG], 'end', round(T_END, 2), 'N', N)
    if '--stills' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
        render(sorted(int(round(x * FPS)) for x in ts))
    else: render()
