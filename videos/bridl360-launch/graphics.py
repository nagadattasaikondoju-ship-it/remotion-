"""Pass 2: every graphic, per format, over the pass-1 picture (out/pic.mp4).
  python3 graphics.py 169   -> out/g169.mp4  (1920x1080: the landscape master)
  python3 graphics.py 916   -> out/g916.mp4  (1080x1920: the landscape film in a vertical frame, text around it)
  python3 graphics.py 169 stills / 916 stills -> out/g<L>_<t>.jpg
Type: Instrument Serif (display, OFL) + Poppins (labels, OFL). Colours: white, BRIDL360 blue #004AAD, ice #DCE6F5.
"""
import os, sys, json, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import timeline as T

LAY = sys.argv[1]
DRAFT = bool(os.environ.get('DRAFT'))
FPS = T.FPS
fi = lambda t: int(round(t * FPS))
def clamp(u): return min(max(u, 0.0), 1.0)
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def eio(u): u = clamp(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def env(t, t0, t1, fin=.45, fout=.35): return eout((t - t0) / fin) * ease((t1 - t) / fout)

if LAY == '169':
    DW, DH = 1920, 1080                      # design space
    PIC = (0, 0, 1920, 1080)                 # where the picture sits (x, y, w, h)
else:
    DW, DH = 1080, 1920
    PIC = (0, 656, 1080, 608)
SC = .5 if DRAFT else 1.0
W, H = int(DW * SC), int(DH * SC)
PW, PH = (960, 540) if DRAFT else (1920, 1080)   # pass-1 size

F = 'fonts/'
SERIF, SERIF_I = F + 'InstrumentSerif-Regular.ttf', F + 'InstrumentSerif-Italic.ttf'
SANS, SANS_M, SANS_SB = F + 'Poppins-Regular.ttf', F + 'Poppins-Medium.ttf', F + 'Poppins-SemiBold.ttf'
WHITE, ICE, BLUE = (255, 255, 255), (245, 230, 220), (173, 74, 0)   # BGR

_cache = {}
def sprite(text, font, size, track=0.0, color=WHITE, shadow=True):
    """RGBA text sprite (BGR + alpha float32 0-1) at output scale, letter-spaced by `track` em."""
    key = (text, font, size, track, color, shadow, SC)
    if key in _cache: return _cache[key]
    px = max(6, int(round(size * SC))); f = ImageFont.truetype(font, px)
    sp = track * px
    wid = int(sum(f.getlength(c) for c in text) + sp * max(len(text) - 1, 0)) + 8
    asc, desc = f.getmetrics(); hh = asc + desc + 8
    im = Image.new('L', (wid, hh), 0); d = ImageDraw.Draw(im); x = 4
    for c in text:
        d.text((x, 4), c, font=f, fill=255); x += f.getlength(c) + sp
    a = np.asarray(im, np.float32) / 255
    if shadow:
        sh = cv2.GaussianBlur(a, (0, 0), max(1.0, px * .06)) * .55
    else: sh = None
    _cache[key] = (a, sh, np.array(color, np.float32)); return _cache[key]

def put(fr, spr, x, y, alpha=1.0, anchor='l', dy=0.0):
    """Blend a sprite at design coords (x, y = top of text box). anchor l / c / r."""
    if alpha <= 0.003: return
    a, sh, col = spr; h, w = a.shape
    X = int(round(x * SC)) - (w // 2 if anchor == 'c' else (w if anchor == 'r' else 0)); Y = int(round((y + dy) * SC))
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H)
    if x1 <= x0 or y1 <= y0: return
    sa = a[y0 - Y:y1 - Y, x0 - X:x1 - X, None]; reg = fr[y0:y1, x0:x1]
    if sh is not None:
        ss = sh[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * alpha; reg *= (1 - ss)
    reg[:] = reg * (1 - sa * alpha) + col * sa * alpha

def tw(spr): return spr[0].shape[1] / SC

# ---------------- the ring and the mark
def _roi_blend(fr, m, x0, y0, alpha, color):
    reg = fr[y0:y0 + m.shape[0], x0:x0 + m.shape[1]]; A = m[:reg.shape[0], :reg.shape[1], None] * alpha
    reg[:] = reg * (1 - A) + np.array(color, np.float32) * A

def ring(fr, cx, cy, r, a0, a1, alpha=1.0, thick=2.4, glow=.35, color=WHITE):
    """Arc from a0 to a1 degrees, clockwise from 12 o'clock, design coords. Drawn in its bounding box only."""
    if alpha <= 0.003 or a1 <= a0: return
    pad = int((r + 30) * SC); X0, Y0 = int(cx * SC) - pad, int(cy * SC) - pad
    x0, y0, x1, y1 = max(X0, 0), max(Y0, 0), min(X0 + 2 * pad, W), min(Y0 + 2 * pad, H)
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.float32); s = 16
    cv2.ellipse(m, (int((cx * SC - x0) * s), int((cy * SC - y0) * s)), (int(r * SC * s), int(r * SC * s)), -90, a0, a1, 1.0,
                max(1, int(round(thick * SC))), cv2.LINE_AA, 4)
    if glow: g = cv2.GaussianBlur(m, (0, 0), 6 * SC) * glow * 2.2; m = np.clip(m + g, 0, 1)
    _roi_blend(fr, m, x0, y0, alpha, color)

def dot(fr, cx, cy, r, alpha=1.0, fill=True, color=WHITE):
    m = np.zeros((H, W), np.float32)
    cv2.circle(m, (int(cx * SC * 16), int(cy * SC * 16)), int(r * SC * 16), 1.0, -1 if fill else max(1, int(1.6 * SC)), cv2.LINE_AA, 4)
    m = m[..., None] * alpha; fr[:] = fr * (1 - m) + np.array(color, np.float32) * m

def line(fr, x0, y0, x1, y1, alpha=1.0, thick=1.6, color=WHITE):
    m = np.zeros((H, W), np.float32)
    cv2.line(m, (int(x0 * SC * 16), int(y0 * SC * 16)), (int(x1 * SC * 16), int(y1 * SC * 16)), 1.0, max(1, int(round(thick * SC))), cv2.LINE_AA, 4)
    m = m[..., None] * alpha; fr[:] = fr * (1 - m) + np.array(color, np.float32) * m

# the supplied mark (white lines on #004AAD), lifted from its tile and up-sampled once
_t = cv2.imread('img/bridl_logo_tile.png', cv2.IMREAD_GRAYSCALE)
_m = (_t > 150).astype(np.float32)[55:357, 78:332]
_m = cv2.resize(cv2.GaussianBlur(_m, (0, 0), .8), None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC)
MARK = cv2.GaussianBlur((_m > .5).astype(np.float32), (0, 0), 1.0)          # 1524 x 1812, smooth edges
_mcache = {}
def mark(fr, cx, cy, hgt, sweep=360.0, alpha=1.0, color=WHITE):
    """The mark centred at (cx, cy), `hgt` design px tall, revealed by a clockwise 360-degree sweep with a bright edge."""
    if alpha <= .003 or sweep <= 0: return
    hp = max(8, int(hgt * SC)); key = hp
    if key not in _mcache:
        mm = cv2.resize(MARK, (int(MARK.shape[1] * hp / MARK.shape[0]), hp), interpolation=cv2.INTER_AREA)
        yy, xx = np.mgrid[0:mm.shape[0], 0:mm.shape[1]]
        ang = (np.degrees(np.arctan2(xx - mm.shape[1] / 2, -(yy - mm.shape[0] / 2))) + 360) % 360
        _mcache[key] = (mm, ang)
    mm, ang = _mcache[key]
    a = mm * (ang <= sweep)
    if sweep < 360:
        edge = np.clip(1 - (sweep - ang) / 25, 0, 1) * (ang <= sweep)
        a = np.clip(a + mm * edge * .0, 0, 1); glow = cv2.GaussianBlur(mm * edge, (0, 0), 3 * SC) * .8
    else: glow = None
    h, w = a.shape; X = int(cx * SC - w / 2); Y = int(cy * SC - h / 2)
    reg = fr[Y:Y + h, X:X + w]; A = a[..., None] * alpha
    reg[:] = reg * (1 - A) + np.array(color, np.float32) * A
    if glow is not None: reg[:] = np.clip(reg + glow[..., None] * 255 * alpha * .5, 0, 255)

def blue_full(fr, k, alpha=1.0):
    """Full-canvas BRIDL360 blue ground (for the vertical format the picture band is not enough)."""
    if not hasattr(blue_full, 'b'):
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W * .7)) ** 2 + ((y - H * .45) / (H * .62)) ** 2)
        a = np.clip(d, 0, 1)[..., None] ** 1.3
        blue_full.b = np.array([173, 74, 0], np.float32) * (1 - a) + np.array([52, 16, 2], np.float32) * a
    fr[:] = fr * (1 - alpha) + blue_full.b * alpha

# ---------------- layout
V = json.load(open('vo/times.json', encoding='utf-8'))
LABEL = {}
for c in T.CLIPS:
    if c[12]: LABEL[(c[0], c[1])] = c[12]
DISC = {'art': 'Artistic impression', 'site': 'Actual site footage  ·  2026', 'rep': 'Representative image'}
def disc_at(t):
    for c in reversed(T.CLIPS):
        if c[0] <= t < c[1] and c[2] != 'blue': return c[12]
    return None

if LAY == '169':
    RC = (960, 540); RR = 300                 # quadrant ring
    LC = (960, 455); LR = 205; LH = 236       # logo ring / mark height
    WM_Y, TAG_Y2 = 700, 790                   # wordmark, line under it
    SUB_Y, SUB_SIZE, SUB_W = 1000, 34, 1500
    TAG = (110, 905); CH = (110, 760)
    DISC_P = (1885, 1046, 15)
else:
    RC = (540, 960); RR = 380
    LC = (540, 760); LR = 235; LH = 270
    WM_Y, TAG_Y2 = 1050, 1150
    SUB_Y, SUB_SIZE, SUB_W = 1330, 42, 960
    TAG = (540, 1520); CH = (70, 380)
    DISC_P = (1060, 1272, 17)

def wrap(text, font, size, maxw, track=0.0):
    words = text.split(); lines = []; cur = ''
    for w_ in words:
        t2 = (cur + ' ' + w_).strip()
        if cur and tw(sprite(t2, font, size, track, shadow=False)) > maxw: lines.append(cur); cur = w_
        else: cur = t2
    if cur: lines.append(cur)
    return lines

def subtitles(fr, t):
    for v in V:
        if v['start'] - .05 <= t < v['end'] + .30 and v['sub']:
            a = env(t, v['start'] - .05, v['end'] + .30, .18, .2)
            if v['id'].startswith('L03') or v['id'] == 'L16': continue            # the four words are already on the ring
            if (16.16 <= t < 19.6 or t >= T.LOGO2) and LAY == '169': continue   # brand moments carry their own type
            lines = wrap(v['sub'], SANS_M, SUB_SIZE, SUB_W)
            y = SUB_Y - (len(lines) - 1) * SUB_SIZE * 1.3 * (1 if LAY == '169' else 0)
            for i, ln in enumerate(lines):
                put(fr, sprite(ln, SANS_M, SUB_SIZE, .01), DW / 2, y + i * SUB_SIZE * 1.32, a, 'c')

def tag(fr, t):
    for t0, t1, txt in T.TAGS:
        if t0 <= t < t1:
            a = env(t, t0, t1, .4, .3); dy = (1 - eout((t - t0) / .5)) * 14
            size = 22 if LAY == '169' else 26
            if LAY == '169':
                x, y = TAG; ln = min(1, (t - t0) / .5) * 46
                line(fr, x, y + 15, x + ln, y + 15, a * .9, 1.6)
                put(fr, sprite(txt, SANS_M, size, .16), x + 62, y, a, 'l', dy)
            else:
                lines = wrap(txt, SANS_M, size, 940, .16)
                for i, l_ in enumerate(lines):
                    put(fr, sprite(l_, SANS_M, size, .16), TAG[0], TAG[1] + i * 44, a, 'c', dy)
                line(fr, 540 - 23, TAG[1] - 22, 540 + 23, TAG[1] - 22, a * .9, 1.6)

def chapter(fr, t):
    for t0, t1, num, kick, name, place in T.CHAPTERS:
        if t0 <= t < t1:
            x, y = CH
            def el(i): return env(t, t0 + i * .12, t1, .55, .35), (1 - eout((t - t0 - i * .12) / .6)) * 18
            a, dy = el(0); put(fr, sprite(num, SANS_SB, 22 if LAY == '169' else 26, .2), x, y, a, 'l', dy)
            line(fr, x + 46, y + 17, x + 46 + 60 * clamp((t - t0) / .6), y + 17, a, 1.4)
            put(fr, sprite(kick, SANS_M, 22 if LAY == '169' else 26, .22), x + 124, y, a, 'l', dy)
            a, dy = el(1); put(fr, sprite(name, SERIF, 92 if LAY == '169' else 96, 0), x - 4, y + 34, a, 'l', dy)
            a, dy = el(2); put(fr, sprite(place, SANS, 20 if LAY == '169' else 24, .3, ICE), x, y + 150, a, 'l', dy)

def header(fr, t):
    """Corner bug (16:9) / top header (9:16): the mark + BRIDL360, from the first chapter to the final logo."""
    a = env(t, 19.9, T.LOGO2 - .4, .6, .5) * .85
    if a <= 0: return
    if LAY == '169':
        mark(fr, 1730, 74, 44, 360, a); put(fr, sprite('BRIDL360', SANS_SB, 22, .2), 1764, 58, a)
    else:
        mark(fr, 405, 190, 64, 360, a); put(fr, sprite('BRIDL360', SANS_SB, 40, .2), 450, 160, a)
        put(fr, sprite('HOMES, SEEN FROM EVERY SIDE', SANS, 18, .32, ICE), 540, 245, a * .8, 'c')

def quadrants(fr, t):
    if not (9.0 <= t < 16.5): return
    cx, cy = RC; fade = ease((16.16 - t) / .12) if t < 16.16 else 0
    # the ring: each quadrant draws over 1.15 s; complete at 13.70; holds, then flashes at the cut
    for i, (q0, word) in enumerate(T.QUAD):
        u = eio((t - q0) / 1.10)
        if u > 0: ring(fr, cx, cy, RR, i * 90, i * 90 + 90 * u, fade, 2.6, .45)
        if u > 0:   # label at the quadrant's diagonal, outside the ring
            ang = math.radians(i * 90 + 45 - 90); d = RR + (70 if LAY == '169' else 64)
            lx, ly = cx + d * math.cos(ang), cy + d * math.sin(ang)
            a = eout((t - q0 - .15) / .45) * fade
            anchor = 'l' if math.cos(ang) > 0 else 'r'
            dot(fr, cx + RR * math.cos(ang), cy + RR * math.sin(ang), 5, a)
            spw = sprite(word, SANS_M, 26 if LAY == '169' else 28, .26); wdt = tw(spw)
            lx2 = lx + (8 if anchor == 'l' else -8)
            if anchor == 'l' and lx2 + wdt > DW - 30: lx2 = DW - 30 - wdt
            if anchor == 'r' and lx2 - wdt < 30: lx2 = 30 + wdt
            put(fr, spw, lx2, ly + (-44 if math.sin(ang) < 0 else 4), a, anchor)
    if 13.55 <= t < 16.2:
        dk = ease((t - 13.55) / .5) * fade * .55
        if not hasattr(quadrants, 'pool'):
            yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt((xx - cx * SC) ** 2 + (yy - cy * SC) ** 2) / (RR * SC * 1.25)
            quadrants.pool = np.clip(1 - d ** 2, 0, 1)[..., None].astype(np.float32)
        fr *= (1 - dk * quadrants.pool)
    if t >= T.RING_CLOSE:     # 360 in the centre
        a = eout((t - T.RING_CLOSE - .1) / .6) * fade
        put(fr, sprite('360°', SERIF, 150 if LAY == '169' else 170, 0), cx, cy - (105 if LAY == '169' else 118), a, 'c')
        put(fr, sprite('EVERY SIDE. EVERY HOME.', SANS_M, 18 if LAY == '169' else 22, .34, ICE), cx, cy + (70 if LAY == '169' else 80), a * .9, 'c')
    if 15.9 <= t < 16.3:      # flash on the ring as colour arrives
        w = 1 - abs(t - 16.16) / .2
        if w > 0: fr[:] = fr * (1 - .5 * w) + 255 * .5 * w

def logo_moment(fr, t, k, t0, line2, final=False):
    """Ring settles to the logo ring, the mark sweeps 360 degrees, the wordmark and a line arrive."""
    cx, cy = LC
    if LAY == '916': blue_full(fr, k)
    if not final:   # the quadrant ring (RR at RC) eases into the logo ring
        u = eio((t - t0) / .55); r = RR + (LR - RR) * u; ccx = RC[0] + (cx - RC[0]) * u; ccy = RC[1] + (cy - RC[1]) * u
        out = ease((19.45 - t) / .25)
        ring(fr, ccx, ccy, r, 0, 360, out, 2.6, .4)
    else:
        u = eio((t - t0) / 1.2); ccx, ccy = cx, cy
        ring(fr, cx, cy, LR, 0, 360 * u, 1, 2.6, .4)
        out = 1
    sw = 360 * eio((t - (t0 + .05 if not final else t0 + .45)) / 1.2)
    mark(fr, ccx, ccy, LH, sw, out)
    a = env(t, t0 + 1.05, 1e9, .6, .3) * out; dy = (1 - eout((t - t0 - 1.05) / .7)) * 16
    put(fr, sprite('BRIDL360', SANS_SB, 64 if LAY == '169' else 84, .22), DW / 2, WM_Y, a, 'c', dy)
    a = env(t, t0 + 1.6, 1e9, .7, .3) * out; dy = (1 - eout((t - t0 - 1.6) / .8)) * 12
    if LAY == '169':
        put(fr, sprite(line2, SERIF_I, 50, 0), DW / 2, TAG_Y2, a, 'c', dy)
    else:
        for i, l_ in enumerate(wrap(line2, SERIF_I, 58, 900)):
            put(fr, sprite(l_, SERIF_I, 58, 0), DW / 2, TAG_Y2 + i * 70, a, 'c', dy)

def endcard(fr, t, k):
    if LAY == '916': blue_full(fr, k)
    u = eio((t - T.ENDCARD) / .8)
    # the logo lifts and shrinks
    if LAY == '169':
        cy0, cy1, h0, h1 = LC[1], 205, LH, 150; wy0, wy1 = WM_Y, 320
    else:
        cy0, cy1, h0, h1 = LC[1], 430, LH, 200; wy0, wy1 = WM_Y, 590
    cy = cy0 + (cy1 - cy0) * u; hh = h0 + (h1 - h0) * u; r = LR * hh / LH
    ring(fr, LC[0], cy, r, 0, 360, 1, 2.4, .35); mark(fr, LC[0], cy, hh, 360, 1)
    put(fr, sprite('BRIDL360', SANS_SB, 64 if LAY == '169' else 84, .22), DW / 2, wy0 + (wy1 - wy0) * u, 1 - .0 * u, 'c')
    put(fr, sprite('See every side. Choose with certainty.', SERIF_I, 50 if LAY == '169' else 54, 0), DW / 2,
        (T and (790 if LAY == '169' else 1150)), 1 - u, 'c')
    def L(i, txt, font, size, y, track=0, col=WHITE):
        a = env(t, T.ENDCARD + .35 + i * .12, 1e9, .6, .3); dy = (1 - eout((t - T.ENDCARD - .35 - i * .12) / .7)) * 14
        put(fr, sprite(txt, font, size, track, col), DW / 2, y, a, 'c', dy)
    if LAY == '169':
        L(0, 'CURATED BY BRIDL360', SANS_M, 20, 420, .34, ICE)
        L(1, "Silpa's RV Vibhuman  ·  Kondapur", SERIF, 52, 462)
        L(2, 'Sage by Raghava  ·  Kollur', SERIF, 52, 530)
        L(3, 'DM  @bridl360    ·    +91 99666 96961', SANS_M, 32, 660, .06)
        L(4, "Silpa's RV Vibhuman: TS RERA P02400004756     ·     Sage by Raghava: TS RERA P01100008686", SANS, 17, 905, .08, ICE)
        L(5, 'Renders and photographs are artistic impressions or representative images. Project details as published by the developers and subject to change.', SANS, 14, 950, .04, ICE)
        L(6, '*Approximate drive times.  BRIDL360 Consulting Pvt. Ltd., Hyderabad, channel partner for the projects shown.', SANS, 14, 975, .04, ICE)
    else:
        L(0, 'CURATED BY BRIDL360', SANS_M, 24, 720, .34, ICE)
        L(1, "Silpa's RV Vibhuman", SERIF, 70, 770); L(1, 'KONDAPUR', SANS_M, 20, 855, .3, ICE)
        L(2, 'Sage by Raghava', SERIF, 70, 910); L(2, 'KOLLUR', SANS_M, 20, 995, .3, ICE)
        L(3, 'DM  @bridl360', SANS_M, 40, 1120, .06); L(3, '+91 99666 96961', SANS_M, 40, 1180, .06)
        L(4, "Silpa's RV Vibhuman: TS RERA P02400004756", SANS, 20, 1560, .06, ICE)
        L(4, 'Sage by Raghava: TS RERA P01100008686', SANS, 20, 1592, .06, ICE)
        for i, l_ in enumerate(wrap('Renders and photographs are artistic impressions or representative images. Project details as published by the developers and subject to change. *Approximate drive times. BRIDL360 Consulting Pvt. Ltd., Hyderabad, channel partner for the projects shown.', SANS, 16, 940)):
            L(5, l_, SANS, 16, 1650 + i * 26, .02, ICE)

def split_g(fr, t):
    if not (43.6 <= t < 49.05): return
    a = env(t, 43.75, 49.0, .5, .3)
    x0, y0, w, h = PIC; sx = w / 1920; mid = x0 + w / 2
    def P(x, y): return x0 + x * sx, y0 + y * sx
    # divider, drawing top to bottom
    u = eout((t - 43.8) / .7); xa, ya = P(960, 0); xb, yb = P(960, 1080 * u); line(fr, xa, ya, xb, yb, a * .9, 1.6)
    # labels
    s1 = 30 if LAY == '169' else 30; s2 = 18 if LAY == '169' else 18
    lx, ly = P(110, 90); put(fr, sprite('KONDAPUR', SANS_SB, s1 * (1 if LAY == '169' else .8), .3), lx, ly, a)
    put(fr, sprite('THE CITY, IN GREEN', SANS_M, s2 * (1 if LAY == '169' else .9), .3, ICE), lx, ly + (44 if LAY == '169' else 32), a)
    rx, ry = P(1810, 90); put(fr, sprite('KOLLUR', SANS_SB, s1 * (1 if LAY == '169' else .8), .3), rx, ry, a, 'r')
    put(fr, sprite('THE PRIVATE ESTATE', SANS_M, s2 * (1 if LAY == '169' else .9), .3, ICE), rx, ry + (44 if LAY == '169' else 32), a, 'r')
    # the ring across both lives
    rc = P(960, 540); rr = 190 * sx * (1 if LAY == '169' else 1.5)
    ring(fr, rc[0], rc[1], rr, 0, 360 * eio((t - 44.2) / 1.2), a, 2.4, .4)
    # the line
    al = env(t, 45.0, 49.0, .7, .3); dy = (1 - eout((t - 45.0) / .8)) * 12
    if LAY == '169':
        put(fr, sprite('Two ways to live. One standard of judgement.', SERIF_I, 58, 0), 960, 860, al, 'c', dy)
    else:
        put(fr, sprite('Two ways to live.', SERIF_I, 72, 0), 540, 420, al, 'c', dy)
        put(fr, sprite('One standard of judgement.', SERIF_I, 72, 0), 540, 505, al, 'c', dy)

def proof(fr, t):
    if not (49.0 <= t < 56.5): return
    a = env(t, 49.3, 56.4, .5, .3)
    if LAY == '169':
        dot(fr, 118, 129, 6, a); put(fr, sprite('ACTUAL SITE  ·  SAGE BY RAGHAVA, KOLLUR  ·  2026', SANS_M, 20, .26), 140, 110, a)
        bx, by = 1500, 300
    else:
        dot(fr, 120, 391, 7, a); put(fr, sprite('ACTUAL SITE  ·  SAGE BY RAGHAVA', SANS_M, 24, .24), 145, 370, a)
        bx, by = 150, 440
    for i, (q0, word) in enumerate(T.QUAD):
        ti = 50.2 + i * .45; ai = env(t, ti, 56.4, .4, .3)
        if LAY == '169': x, y = bx, by + i * 64
        else: x, y = bx + (i % 2) * 420, by + (i // 2) * 74
        ring(fr, x + 14, y + 20, 13, 0, 360 * eio((t - ti) / .5), ai, 1.8, .2)
        dot(fr, x + 14, y + 20, 6 * eout((t - ti - .35) / .3), ai)
        put(fr, sprite(word, SANS_M, 22 if LAY == '169' else 26, .24), x + 44, y + 2, ai)

def title(fr, t):
    a = env(t, .45, 2.55, .7, .45)
    if a <= 0: return
    if LAY == '169': put(fr, sprite('HYDERABAD', SANS, 34, .62), 960, 500, a, 'c')
    else: put(fr, sprite('HYDERABAD', SANS, 44, .62), 540, 440, a, 'c')

def disclaimer(fr, t):
    lab = disc_at(t)
    if not lab or 9.0 <= t < 16.2: return
    x, y, s = DISC_P
    put(fr, sprite(DISC[lab], SANS, s, .06, ICE), x, y, .75, 'r')
    if any(t0 <= t < t1 and '*' in txt for t0, t1, txt in T.TAGS):
        put(fr, sprite('*Approximate drive time', SANS, s, .06, ICE), x, y - (s + 8), .75, 'r')

def compose(pic, k):
    t = k / FPS
    if LAY == '169':
        fr = pic.astype(np.float32)
        if DRAFT is False and fr.shape[1] != W: fr = cv2.resize(fr, (W, H))
    else:
        fr = np.zeros((H, W, 3), np.float32); fr[:] = (20, 10, 6)      # deep navy-black ground
        x0, y0, w, h = [int(v * SC) for v in PIC]
        fr[y0:y0 + h, x0:x0 + w] = cv2.resize(pic, (w, h), interpolation=cv2.INTER_AREA)
        # hairlines above and below the picture band
        line(fr, 0, PIC[1] - 1, DW, PIC[1] - 1, .18, 1); line(fr, 0, PIC[1] + PIC[3], DW, PIC[1] + PIC[3], .18, 1)
    title(fr, t)
    quadrants(fr, t)
    if T.LOGO1 <= t < 19.6: logo_moment(fr, t, k, T.LOGO1, "Hyderabad's homes, seen from every side.")
    if 19.2 <= t < 19.95:      # the ring opens as the iris into the first chapter
        r = T.IRIS_R0 + (math.hypot(960, 540) + 40 - T.IRIS_R0) * eio((t - 19.2) / T.TRANS_DUR['iris'])
        x0, y0, w, h = PIC; s_ = w / 1920
        ring(fr, x0 + 960 * s_, y0 + 540 * s_, r * s_, 0, 360, ease((19.9 - t) / .3), 2.4, .3)
    if 31.35 <= t < 32.1:
        r = T.IRIS_R0 + (math.hypot(960, 540) + 40 - T.IRIS_R0) * eio((t - 31.35) / T.TRANS_DUR['iris'])
        x0, y0, w, h = PIC; s_ = w / 1920
        ring(fr, x0 + 960 * s_, y0 + 540 * s_, r * s_, 0, 360, ease((32.05 - t) / .3) * eout((t - 31.35) / .1), 2.4, .3)
    chapter(fr, t); tag(fr, t); split_g(fr, t); proof(fr, t)
    if T.LOGO2 <= t < T.ENDCARD: logo_moment(fr, t, k, T.LOGO2, 'See every side. Choose with certainty.', final=True)
    if t >= T.ENDCARD: endcard(fr, t, k)
    header(fr, t); disclaimer(fr, t); subtitles(fr, t)
    # fade to black at the very end
    if t > T.T_END - .5: fr *= clamp((T.T_END - t) / .5)
    return np.clip(fr, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    N = fi(T.T_END)
    if sys.argv[2:3] == ['stills']:
        ts = [float(x) for x in sys.argv[3:]] or [1.2, 10.6, 14.8, 17.9, 21.0, 22.5, 33.0, 46.5, 52.5, 58.0, 66.5, 72.0]
        for tt in ts:
            k = fi(tt)
            p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', 'out/pic.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
            pic = np.frombuffer(p.stdout, np.uint8).reshape(PH, PW, 3)
            if LAY == '169' and (PW, PH) != (W, H): pic = cv2.resize(pic, (W, H))
            cv2.imwrite(f'out/g{LAY}_{tt:05.1f}.jpg', compose(pic, k))
        sys.exit()
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'out/pic.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '14' if DRAFT else '6', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv444p',
                            f'out/g{LAY}.mp4'], stdin=subprocess.PIPE)
    for k in range(N):
        b = dec.stdout.read(PW * PH * 3)
        if len(b) < PW * PH * 3: break
        pic = np.frombuffer(b, np.uint8).reshape(PH, PW, 3)
        if LAY == '169' and (PW, PH) != (W, H): pic = cv2.resize(pic, (W, H))
        enc.stdin.write(compose(pic, k).tobytes())
        if k % 300 == 0: print(LAY, k, flush=True)
    enc.stdin.close(); enc.wait(); print('out/g' + LAY + '.mp4')
