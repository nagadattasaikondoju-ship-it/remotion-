"""BRIDL360 reel 4 "This or That" (8 Dec 2026). Recreates the reference's technique (REF: a static talking head with a frosted-glass
caption card at the top and two answer buttons at the bottom that light up on the answer, plus a white flash between beats) in
BRIDL360's palette, on our own footage and words.

Picture, top to bottom:
  speaker (graded, face-tracked; question = wide 1.12x, answer = jump-cut punch to 1.26x with a slow push, key word = small punch)
  -> glass caption card (navy glass, Bebas Neue caps, key words ice-blue with a blue glow; card shrinks to a pill and regrows per chunk)
  -> option buttons (frosted; the chosen one fills BRIDL360 blue #0047AB; "depends" = both pulse + IT DEPENDS pill)
  -> mid-video hook (Q4): comment bar types COMMENT and sends
  -> flash paper-cut transition between beats (light bloom, torn white paper sweeps over the cut and tears away)
  -> end card (BRIDL360 mark 360-degree sweep, as in reel 3)
python3 build.py [--stills t,t,...]   DRAFT=1 for a fast encode. Output out/pic.mp4 (1080x1920, 30 fps)."""
import os, sys, json, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from edl import CLIPS, BEATS, CAPS, PICKS, CTA

W, H, FPS = 1080, 1920, 30
DRAFT = bool(os.environ.get('DRAFT'))
BLUE = np.array([0, 71, 171], np.float32); LBLUE = np.array([42, 128, 255], np.float32); NAVY = np.array([8, 28, 74], np.float32)
ICE = np.array([156, 204, 255], np.float32); WHITE = np.array([255, 255, 255], np.float32); INK = np.array([11, 18, 32], np.float32)
GREEN = np.array([47, 191, 113], np.float32)

def clamp(u, a=0.0, b=1.0): return a if u < a else b if u > b else u
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eio(u): u = clamp(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def back(u, k=1.6): u = clamp(u); return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def bump(t, t0, amp=.035, d=.28):                  # key-word punch: quick rise, smooth settle
    u = t - t0
    if u < 0 or u > d * 2.2: return 0.0
    return amp * (u / .06 if u < .06 else math.exp(-(u - .06) / d * 2.2))

# ---------------------------------------------------------------- timeline
SEGS = []; t = 0.0
for bid, clip, parts, opts, ans in BEATS:
    for a, b, role in parts:
        k0 = int(round(t * FPS)); k1 = k0 + int(round((b - a) * FPS))
        SEGS.append(dict(beat=bid, clip=clip, a=a, b=b, role=role, k0=k0, k1=k1, t0=k0 / FPS, t1=k1 / FPS)); t = k1 / FPS
T_END = t; END_DUR = 2.8; N = int(round((T_END + END_DUR) * FPS))
BEAT_T = {}
for s in SEGS: BEAT_T.setdefault(s['beat'], [s['t0'], s['t1']]); BEAT_T[s['beat']][1] = s['t1']
TRANS = [BEAT_T[b[0]][0] for b in BEATS[1:]] + [T_END]           # flash paper-cut at every beat change and into the end card
CLIP_A = {c: a for c, a, b in CLIPS}
def seg_at(t):
    for s in SEGS:
        if s['t0'] <= t < s['t1']: return s
    return SEGS[-1]
def out_t(beat, src):
    ss = [s for s in SEGS if s['beat'] == beat]
    s = next((s for s in ss if s['a'] - .02 <= src <= s['b'] + .02), None)
    if s is None: s = min(ss, key=lambda s: min(abs(src - s['a']), abs(src - s['b'])))
    return s['t0'] + clamp(src - s['a'], 0, s['b'] - s['a'])

# ---------------------------------------------------------------- face track (YuNet, 10 Hz) smoothed
FT = json.load(open('out/face_track.json')); FACE = {}
for c, tr in FT.items():
    tt = np.array([r[0] for r in tr]); xs = np.array([r[1] for r in tr], float); ys = np.array([r[2] for r in tr], float)
    k = np.exp(-np.linspace(-2, 2, 13) ** 2); k /= k.sum()
    FACE[c] = (tt, np.convolve(np.pad(xs, 6, mode='edge'), k, 'valid'), np.convolve(np.pad(ys, 6, mode='edge'), k, 'valid'))
def face(c, ts): tt, xs, ys = FACE[c]; return float(np.interp(ts, tt, xs)), float(np.interp(ts, tt, ys))

# ---------------------------------------------------------------- graded speaker frames
class Reader:
    def __init__(self, path, ss):
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.k = -1; self.last = None
    def get(self, k):
        while self.k < k:
            b = self.p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            self.k += 1
        return self.last
    def close(self): self.p.kill()
_rd = {}
def speaker(s, k):
    key = (s['clip'], s['a'])
    if key not in _rd:
        for kk in list(_rd): _rd.pop(kk).close()
        _rd[key] = Reader(f"{os.environ.get('GRADED_DIR', 'out/graded')}/{s['clip']}.mp4", s['a'] - CLIP_A[s['clip']])
    return _rd[key].get(k - s['k0'])

def zoom_at(t, s):
    """the camera language: wide on questions/host lines, punch to a closer frame on the answer, slow push while he talks,
    a small punch on the word that answers, a gentle zoom out for the mid-video comment ask, a punch-in after every paper cut"""
    u = (t - s['t0']) / max(s['t1'] - s['t0'], .1); ts = s['a'] + (t - s['t0'])
    if s['beat'] == 'H': z = 1.30 - .14 * eio(u)                         # hook: slow zoom out (reveal)
    elif s['role'] == 'a': z = 1.26 + .07 * u
    else: z = 1.12 + .03 * u
    if s['beat'] == 'Q4' and s['role'] == 'a':                          # pull back for the comment hook
        z -= .14 * eio((ts - CTA[0] + .1) / .6)
    for pt, st in PICKS.get(s['beat'], []):
        z += bump(t, out_t(s['beat'], pt))
    bt0 = BEAT_T[s['beat']][0]
    if s['beat'] != 'H': z += .06 * math.exp(-max(0, t - bt0) / .12) if t >= bt0 else 0   # settle after the paper cut
    return z

def frame_speaker(img, c, ts, z):
    fx, fy = face(c, ts); tx = W / 2 - z * fx; ty = .45 * H - z * fy
    tx = clamp(tx, W - z * img.shape[1], 0); ty = clamp(ty, H - z * img.shape[0], 0)
    out = cv2.warpAffine(img, np.float32([[z, 0, tx], [0, z, ty]]), (W, H), flags=cv2.INTER_LINEAR if DRAFT else cv2.INTER_LANCZOS4,
                         borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if not DRAFT: out = np.clip(out + .25 * (out - cv2.GaussianBlur(out, (0, 0), .9)), 0, 255)
    return out

# ---------------------------------------------------------------- text and shapes
FONTS = {'bebas': 'BebasNeue-Regular.ttf', 'semi': 'Poppins-SemiBold.ttf', 'bold': 'Poppins-Bold.ttf', 'med': 'Poppins-Medium.ttf',
         'reg': 'Poppins-Regular.ttf', 'light': 'Poppins-Light.ttf', 'osw': 'Oswald-Bold.ttf'}
_fc, _tm = {}, {}
def font(key, px):
    k = (key, int(px))
    if k not in _fc: _fc[k] = ImageFont.truetype('fonts/' + FONTS[key], max(4, int(px)))
    return _fc[k]
def text_mask(text, key, px, track=0.0):
    k = (text, key, px, track)
    if k in _tm: return _tm[k]
    f = font(key, px); pad = int(px * .35); asc, desc = f.getmetrics()
    ws = [f.getlength(ch) for ch in text]; tw = sum(ws) + track * px * max(0, len(text) - 1)
    im = Image.new('L', (int(tw + 2 * pad + 4), int(asc + desc + 2 * pad)), 0); d = ImageDraw.Draw(im)
    if track == 0: d.text((pad, pad), text, font=f, fill=255)
    else:
        x = pad
        for ch, w_ in zip(text, ws): d.text((x, pad), ch, font=f, fill=255); x += w_ + track * px
    _tm[k] = (np.asarray(im, np.float32) / 255, pad + asc, tw); return _tm[k]
def blend(fr, m, X, Y, color, alpha):
    h, w = m.shape; x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, fr.shape[1]), min(Y + h, fr.shape[0])
    if x1 <= x0 or y1 <= y0 or alpha <= .003: return
    A = m[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg = fr[y0:y1, x0:x1]
    col = color[y0 - Y:y1 - Y, x0 - X:x1 - X] if (isinstance(color, np.ndarray) and color.ndim == 3) else color
    reg[:] = reg * (1 - A) + col * A
def paste(fr, m, cx, cy, color, alpha=1.0, scale=1.0, anchor='c', blur=0.0):
    if alpha <= .003: return
    if abs(scale - 1) > .004: m = cv2.resize(m, (max(2, int(m.shape[1] * scale)), max(2, int(m.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    if blur > .3: m = cv2.GaussianBlur(m, (0, 0), blur)
    h, w = m.shape; X = int(round(cx - (w / 2 if anchor == 'c' else 0))); Y = int(round(cy - h / 2))
    blend(fr, m, X, Y, color, alpha)
_rr = {}
def rrect(w, h, r):
    k = (int(w), int(h), int(r))
    if k not in _rr:
        ss = 3; im = Image.new('L', (max(1, k[0]) * ss, max(1, k[1]) * ss), 0)
        ImageDraw.Draw(im).rounded_rectangle((0, 0, k[0] * ss - 1, k[1] * ss - 1), radius=min(k[2], k[0] // 2, k[1] // 2) * ss, fill=255)
        _rr[k] = np.asarray(im.resize((max(1, k[0]), max(1, k[1])), Image.LANCZOS), np.float32) / 255
    return _rr[k]
def glass(fr, cx, cy, w, h, r, tint, tint_a, alpha=1.0, border=.28, shadow=.35):
    """frosted glass panel: the picture behind it blurred, tinted, with a soft top highlight, hairline border and shadow"""
    w, h = int(w), int(h)
    if w < 4 or h < 4 or alpha <= .003: return
    X, Y = int(cx - w / 2), int(cy - h / 2); m = rrect(w, h, r)
    if shadow:
        sm = cv2.GaussianBlur(np.pad(m, 30), (0, 0), 14); blend(fr, sm, X - 30, Y - 30 + 10, np.zeros(3, np.float32), shadow * alpha)
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H)
    if x1 <= x0 or y1 <= y0: return
    reg = fr[y0:y1, x0:x1]
    small = cv2.resize(reg, (max(2, (x1 - x0) // 6), max(2, (y1 - y0) // 6)), interpolation=cv2.INTER_AREA)
    bl = cv2.resize(cv2.GaussianBlur(small, (0, 0), 3), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    g = np.linspace(1, 0, y1 - y0, dtype=np.float32)[:, None, None] ** 2
    col = bl * (1 - tint_a) + tint * tint_a + 255 * .10 * g
    mm = m[y0 - Y:y1 - Y, x0 - X:x1 - X]
    blend(fr, mm, x0, y0, col, alpha)
    ring = np.clip(m - cv2.erode(m, np.ones((3, 3), np.uint8)), 0, 1); blend(fr, ring, X, Y, WHITE, border * alpha)

# ---------------------------------------------------------------- captions: navy glass card, Bebas Neue, key words ice-blue + glow
CARD_Y = 540; HERO_PX, SMALL_PX, MAXW = 104, 70, 860
CHUNKS = []
for bid, chunks in CAPS.items():
    for i, (words, hero) in enumerate(chunks):
        ws = [(w.upper().replace(',', '').replace('.', ''), out_t(bid, st), j in hero) for j, (w, st) in enumerate(words)]
        CHUNKS.append(dict(beat=bid, words=ws, t0=ws[0][1] - .10, first=(i == 0)))
CHUNKS.sort(key=lambda c: c['t0'])
for i, c in enumerate(CHUNKS):
    nxt = CHUNKS[i + 1]['t0'] if i + 1 < len(CHUNKS) and CHUNKS[i + 1]['beat'] == c['beat'] else BEAT_T[c['beat']][1]
    c['t1'] = nxt
    # layout: flow words left to right on a shared baseline, wrap at MAXW
    items = []; lines = [[]]; lw = 0
    for txt, ton, hero in c['words']:
        m, asc, tw = text_mask(txt, 'bebas', HERO_PX if hero else SMALL_PX)
        gap = 20
        if lines[-1] and lw + gap + tw > MAXW: lines.append([]); lw = 0
        lines[-1].append((txt, ton, hero, m, asc, tw)); lw += (gap if len(lines[-1]) > 1 else 0) + tw
    lay = []; y = 0; bw = 0
    for li, ln in enumerate(lines):
        asc_max = max(x[4] - int(x[3].shape[0] * 0) for x in ln); hero_line = any(x[2] for x in ln)
        lh = HERO_PX * .92 if hero_line else SMALL_PX * .95
        widths = sum(x[5] for x in ln) + 20 * (len(ln) - 1); bw = max(bw, widths); x = -widths / 2
        for txt, ton, hero, m, asc, tw in ln:
            lay.append(dict(m=m, ton=ton, hero=hero, x=x, base=y + lh * .82, asc=asc, tw=tw, ln=li, lh=lh)); x += tw + 20
        y += lh
    c['lay'] = lay; c['w'] = bw + 76; c['h'] = y + 40
    for it in lay: it['base'] -= y / 2 - 0                                   # centre the block vertically on the card

def draw_card(fr, t):
    c = next((c for c in CHUNKS if c['t0'] <= t < c['t1']), None)
    if c is None: return
    k = (t - c['t0']) * FPS
    # the reference's card: it collapses to a pill, then grows word by word as they are spoken (each word eases in over 5 frames)
    rv = [(it, back((t - it['ton']) * FPS / 5, 1.1)) for it in c['lay'] if t >= it['ton']]
    if rv:
        left = min(it['x'] for it, r in rv); right = max(it['x'] + it['tw'] * clamp(r, 0, 1.06) for it, r in rv)
        lines_h = {}
        for it, r in rv: lines_h[it['ln']] = max(lines_h.get(it['ln'], 0), it['lh'] * clamp(r, 0, 1))
        w = max(150, right - left + 76); h = max(52, sum(lines_h.values()) + 40); cxc = W / 2 + (left + right) / 2
        top_shift = (c['h'] - h) / 2                                         # lines stack downwards from the card's top
    else: w, h, cxc, top_shift = 150, 52, W / 2, 0
    fade = 1 - eout((t - (c['t1'] - .10)) / .10) if c['t1'] - t < .10 else 1.0
    pill_in = eout(k / 4) if c['first'] else 1.0
    cy_card = CARD_Y - top_shift
    glass(fr, cxc, cy_card, w, h, 30, NAVY, .74, alpha=pill_in, border=.32)
    for it in c['lay']:
        u = (t - it['ton']) * FPS / 4
        if u < 0: continue
        a = clamp(u) * fade; bl = 5 * (1 - clamp(u)); dy = 10 * (1 - eout(u))
        cx = W / 2 + it['x'] + it['tw'] / 2; cy = CARD_Y + it['base'] - it['asc'] + it['m'].shape[0] / 2 + dy
        if it['hero']:
            glow = cv2.GaussianBlur(it['m'], (0, 0), 9); paste(fr, glow, cx, cy, LBLUE, .85 * a)
            paste(fr, it['m'], cx, cy, ICE, a, blur=bl)
        else: paste(fr, it['m'], cx, cy, WHITE, a * .96, blur=bl)
    # progress pill (Q1/6 ... Q6/6) on the card's top edge
    bid = c['beat']
    if bid.startswith('Q'):
        pm, _, ptw = text_mask(f'{bid[1]}/6', 'semi', 24); pw = ptw + 34
        px, py = cxc - w / 2 + 26 + pw / 2, cy_card - h / 2
        paste(fr, rrect(pw, 36, 18), px, py, BLUE, pill_in); paste(fr, pm, px, py, WHITE, pill_in)

# ---------------------------------------------------------------- answer buttons
BTN_Y, BTN_W, BTN_H, BTN_GAP = 1424, 440, 118, 26
def check_mask(s, th):
    m = np.zeros((int(s), int(s)), np.float32)
    cv2.polylines(m, [np.int32([[s * .2, s * .55], [s * .42, s * .76], [s * .82, s * .28]])], False, 1.0, max(2, int(th)), cv2.LINE_AA); return m
def btn_label(txt):
    px = 72
    while True:
        m, asc, tw = text_mask(txt, 'bebas', px)
        if tw <= BTN_W - 60 or px <= 40: return m
        px -= 4
def pick_state(bid, t):
    st = None; tt = None
    for pt, s in PICKS.get(bid, []):
        o = out_t(bid, pt)
        if t >= o: st, tt = s, o
    return st, tt
def draw_buttons(fr, t):
    b = next((b for b in BEATS if BEAT_T[b[0]][0] <= t < BEAT_T[b[0]][1]), None)
    if b is None: return
    bid, opts = b[0], b[3]; bt0, bt1 = BEAT_T[bid]
    if bid == 'Q4' and t >= out_t('Q4', CTA[0]) - .05:                  # make way for the comment hook
        gone = eout((t - out_t('Q4', CTA[0]) + .05) / .25)
        if gone >= 1: return
    else: gone = 0.0
    st, tst = pick_state(bid, t)
    for i, txt in enumerate(opts):
        if bid == 'H': ta = out_t('H', 2.04 if i == 0 else 2.68) - .05
        else: ta = bt0 + .12 + .1 * i
        a = eout((t - ta) / .27) * (1 - gone)
        if a <= 0: continue
        cx = W / 2 + (i - .5) * (BTN_W + BTN_GAP); cy = BTN_Y + 34 * (1 - eout((t - ta) / .3)) + 60 * gone
        chosen = (st == 'this' and i == 0) or (st == 'that' and i == 1)
        other = st in ('this', 'that') and not chosen
        sc = 1.0
        if chosen: sc = 1.12 - .12 * back((t - tst) / .3)
        dim = .55 if other else 1.0
        if chosen:
            glow = cv2.GaussianBlur(np.pad(rrect(BTN_W * sc, BTN_H * sc, 26), 40), (0, 0), 16)
            paste(fr, glow, cx, cy, LBLUE, .7 * a)
            paste(fr, rrect(BTN_W * sc, BTN_H * sc, 26), cx, cy, BLUE, a)
            ck = check_mask(40, 6); paste(fr, rrect(52, 52, 26), cx + BTN_W * sc / 2 - 44, cy, WHITE, a); paste(fr, ck, cx + BTN_W * sc / 2 - 44, cy + 2, BLUE, a * clamp((t - tst) / .2))
        else:
            glass(fr, cx, cy, BTN_W, BTN_H, 26, np.array([150, 156, 168], np.float32), .55, alpha=a * dim, border=.45, shadow=.25)
        if st == 'depends' and not chosen:                                   # both stay possible: a soft blue pulse
            pu = .5 + .5 * math.sin((t - tst) * 2 * math.pi * 1.6)
            ring = rrect(BTN_W + 10, BTN_H + 10, 30) - np.pad(rrect(BTN_W - 2, BTN_H - 2, 24), 6)
            paste(fr, np.clip(ring, 0, 1), cx, cy, LBLUE, a * (.45 + .45 * pu) * clamp((t - tst) / .2))
        paste(fr, btn_label(txt), cx - (14 if chosen else 0), cy + 4, WHITE, a * (1.0 if not other else .75), sc)
    if st == 'depends':                                                      # IT DEPENDS pill over the seam
        pa = eout((t - tst) / .25) * (1 - gone); sc = 1.15 - .15 * back((t - tst) / .3)
        pm, _, ptw = text_mask('IT DEPENDS', 'bebas', 50, .04); pw = ptw + 56
        paste(fr, rrect(pw * sc, 62 * sc, 31), W / 2, BTN_Y - 96, BLUE, pa); paste(fr, pm, W / 2, BTN_Y - 92, WHITE, pa, sc)

# ---------------------------------------------------------------- mid-video hook (Q4): comment bar types COMMENT and sends
def draw_cta(fr, t):
    t0 = out_t('Q4', CTA[0]); t1 = BEAT_T['Q4'][1]
    if not (t0 <= t < t1): return
    a = eout((t - t0) / .3); y = BTN_Y + 10 + 60 * (1 - a)
    bw, bh = 900, 116
    paste(fr, cv2.GaussianBlur(np.pad(rrect(bw, bh, 58), 30), (0, 0), 14), W / 2, y + 10, np.zeros(3, np.float32), .35 * a)
    paste(fr, rrect(bw, bh, 58), W / 2, y, WHITE, a)
    av = rrect(72, 72, 36); paste(fr, av, W / 2 - bw / 2 + 62, y, np.array([212, 222, 238], np.float32), a)
    hm, _, _ = text_mask('you', 'semi', 22); paste(fr, hm, W / 2 - bw / 2 + 62, y + 2, np.array([90, 104, 130], np.float32), a)
    tc = out_t('Q4', 10.88); full = 'COMMENT'; n = int(clamp((t - tc) / .5) * len(full))
    if n == 0:
        pm, _, _ = text_mask('Add a comment...', 'reg', 34); paste(fr, pm, W / 2 - bw / 2 + 120, y, np.array([140, 150, 168], np.float32), a, anchor='l')
    else:
        tm, _, tw = text_mask(full[:n], 'bold', 40, .04); paste(fr, tm, W / 2 - bw / 2 + 120, y, INK, a, anchor='l')
        if t < tc + .9 and int(t * 3) % 2 == 0: paste(fr, np.ones((40, 3), np.float32), W / 2 - bw / 2 + 120 + tw + 6 - 3, y, BLUE, a)
    # send button: pressed after typing, then a tick
    ts = tc + .75; pressed = clamp((t - ts) / .12); sx = W / 2 + bw / 2 - 66
    paste(fr, rrect(84, 84, 42), sx, y, BLUE, a, 1 - .12 * math.sin(math.pi * pressed))
    if t < ts + .2:
        ar = np.zeros((44, 44), np.float32); cv2.fillPoly(ar, [np.int32([[6, 22], [38, 6], [28, 38], [22, 24]])], 1.0, cv2.LINE_AA)
        paste(fr, ar, sx + 2, y, WHITE, a)
    else: paste(fr, check_mask(44, 6), sx, y + 2, WHITE, a)
    # the promise: GUIDE pill pops on "guide"
    tg = out_t('Q4', 12.50)
    if t >= tg:
        pa = eout((t - tg) / .2); sc = 1.15 - .15 * back((t - tg) / .3)
        pm, _, ptw = text_mask('GUIDE', 'bebas', 52, .06); pw = ptw + 110
        paste(fr, rrect(pw * sc, 70 * sc, 35), W / 2, y - 120, LBLUE, pa)
        paste(fr, pm, W / 2 + 18, y - 116, WHITE, pa, sc)
        paste(fr, check_mask(36, 5), W / 2 - ptw / 2 - 14, y - 118, WHITE, pa)

# ---------------------------------------------------------------- flash paper-cut transition (the user's request)
rng = np.random.default_rng(7)
_edge = np.cumsum(rng.normal(0, 3.2, H)); _edge = _edge - np.convolve(np.pad(_edge, 60, mode='edge'), np.ones(121) / 121, 'valid')
EDGE = np.clip(_edge, -26, 26) + np.convolve(rng.normal(0, 2.2, H), np.ones(3) / 3, 'same')    # torn, fibrous edge
_ptex = None
def paper_tex():
    global _ptex
    if _ptex is None:
        n = cv2.GaussianBlur(np.random.default_rng(11).normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 1.2)
        n = cv2.resize(n, (W, H)); _ptex = (np.array([247, 249, 252], np.float32)[None, None] + 3.0 * n[..., None]).astype(np.float32)
    return _ptex
def paper_fx(fr, t):
    for tc in TRANS:
        u = (t - tc) * FPS
        if -7 <= u <= 6: break
    else: return
    yy = np.arange(H, dtype=np.float32)
    if u < 0:                                                                # bloom builds, the paper sweeps in from the left
        bl = clamp((u + 7) / 7) ** 2
        g = np.clip(1 - np.hypot(np.arange(W)[None, :] / W - .05, yy[:, None] / H - .95) / 1.1, 0, 1)
        fr[:] = fr * (1 - .5 * bl * g[..., None]) + (WHITE * .7 + LBLUE * .3) * (.5 * bl * g[..., None])
        if u >= -4:
            ex = (u + 4) / 4 * (W + 120) - 60 + EDGE * 1.0
            cover = (np.arange(W)[None, :] < ex[:, None]).astype(np.float32)
            cover = cv2.GaussianBlur(cover, (0, 0), .8)
            sh = np.clip(cv2.GaussianBlur((np.arange(W)[None, :] < ex[:, None] + 14).astype(np.float32), (0, 0), 7) - cover, 0, 1)
            fr[:] = fr * (1 - .35 * sh[..., None])
            fr[:] = fr * (1 - cover[..., None]) + paper_tex() * cover[..., None]
    elif u < 1: fr[:] = paper_tex()
    else:                                                                    # the paper tears away to the right
        ex = (u - 1) / 5 * (W + 160) - 80 + EDGE[::-1] * 1.0
        cover = (np.arange(W)[None, :] > ex[:, None]).astype(np.float32); cover = cv2.GaussianBlur(cover, (0, 0), .8)
        sh = np.clip(cv2.GaussianBlur((np.arange(W)[None, :] > ex[:, None] - 14).astype(np.float32), (0, 0), 7) - cover, 0, 1)
        fr[:] = fr * (1 - .3 * sh[..., None])
        fr[:] = fr * (1 - cover[..., None]) + paper_tex() * cover[..., None]
        fl = clamp(1 - (u - 1) / 5) ** 2                                     # the flash fades off the new shot
        fr[:] = fr * (1 - .35 * fl) + 255 * .35 * fl

# ---------------------------------------------------------------- end card (as reel 3: BRIDL360 mark, 360-degree sweep)
_bg = None
def board_bg():
    global _bg
    if _bg is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * .5) / W) ** 2 + ((yy - H * .42) / H) ** 2)
        base = BLUE[None, None] * (1.12 - .85 * r)[..., None] + NAVY[None, None] * (.75 * r)[..., None]
        g = 54; lines = ((np.abs((xx % g) - g / 2) > g / 2 - .9) | (np.abs((yy % g) - g / 2) > g / 2 - .9)).astype(np.float32)
        base = base * (1 - .06 * lines[..., None]) + 255 * .06 * lines[..., None] + np.random.default_rng(3).normal(0, 1.4, (H, W, 1))
        _bg = np.clip(base, 0, 255).astype(np.float32)
    return _bg.copy()
_mark = None
def mark_mask(hgt):
    global _mark
    if _mark is None:
        im = np.asarray(Image.open('img/logo_mark.png').convert('RGB')).astype(np.float32)
        wht = np.clip((im.min(2) - 120) / 120, 0, 1); ys, xs = np.where(wht > .2); _mark = wht[ys.min() - 2:ys.max() + 3, xs.min() - 2:xs.max() + 3]
    return cv2.resize(_mark, (int(_mark.shape[1] * hgt / _mark.shape[0]), int(hgt)), interpolation=cv2.INTER_AREA)
def scene_end(t):
    fr = board_bg(); u = t - T_END; cx, cy = W / 2, 800
    m = mark_mask(420); sweep = eio((u - .12) / .8) * 1.03
    if sweep > 0:
        h, w = m.shape; gy, gx = np.mgrid[0:h, 0:w]; ang = (np.arctan2(gx - w / 2, -(gy - h / 2)) / (2 * np.pi)) % 1.0
        blend(fr, m * np.clip((sweep - ang) / .03, 0, 1), int(cx - w / 2), int(cy - h / 2), WHITE, 1.0)
    e = eout((u - .65) / .6); wm, _, _ = text_mask('BRIDL360', 'semi', 108, .14); paste(fr, wm, cx, cy + 320 + 30 * (1 - e), WHITE, e)
    e2 = eout((u - .95) / .5); tg, _, _ = text_mask('Your trusted advisor in the home-buying process', 'light', 34)
    paste(fr, tg, cx, cy + 430 + 16 * (1 - e2), np.array([210, 226, 255], np.float32), e2)
    e3 = eout((u - 1.2) / .5)
    if e3 > 0:
        paste(fr, np.ones((2, int(600 * e3)), np.float32), cx, cy + 500, WHITE, .6 * e3)
        ct, _, _ = text_mask('@bridl360   ·   +91 99666 96961', 'med', 40); paste(fr, ct, cx, cy + 565 + 14 * (1 - e3), WHITE, e3)
    e4 = eout((u - 1.45) / .5)
    if e4 > 0:
        cm, _, ctw = text_mask('Comment below for the guide', 'semi', 38); pw = ctw + 70
        paste(fr, rrect(pw, 74, 37), cx, cy - 330 - 20 * (1 - e4), WHITE, e4); paste(fr, cm, cx, cy - 330 - 20 * (1 - e4), BLUE, e4)
    return fr

# ---------------------------------------------------------------- compose
def compose(k):
    t = k / FPS
    if t >= T_END: fr = scene_end(t)
    else:
        s = seg_at(t); img = speaker(s, k); ts = s['a'] + (t - s['t0'])
        fr = frame_speaker(img, s['clip'], ts, zoom_at(t, s))
        draw_buttons(fr, t); draw_cta(fr, t); draw_card(fr, t)
    paper_fx(fr, t)
    return fr

def render(frames=None, out='out/pic.mp4'):
    if frames is None:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-c:v', 'libx264', '-crf', '20' if DRAFT else '8', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv420p',
                                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
        for k in range(N):
            enc.stdin.write(np.clip(compose(k), 0, 255).astype(np.uint8).tobytes())
            if k % 90 == 0: print(f'{k}/{N}', flush=True)
        enc.stdin.close(); enc.wait()
    else:
        os.makedirs('out/stills', exist_ok=True)
        for k in frames: Image.fromarray(np.clip(compose(k), 0, 255).astype(np.uint8)).save(f'out/stills/f{k:04d}.png')
    for r in list(_rd.values()): r.close()

if __name__ == '__main__':
    print('beats', {b: (round(v[0], 2), round(v[1], 2)) for b, v in BEAT_T.items()}, 'end', round(T_END, 2), 'N', N)
    if '--stills' in sys.argv:
        render(sorted(int(round(float(x) * FPS)) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')))
    else: render()
