"""One Loop: "Not us." client-meeting reel. 10.08 s, 1080x1920, 60 fps.
Story for the business owner watching: most agencies pitch ads in meeting one; One Loop opens your numbers first
(the free Audit & Forensics step from oneloop.in): where leads leak, where ad money burns, what already works, then the plan.
Three phone clips from the user (7 Dec 2026), original sound muted. Cuts sit on the series song's 2-beat steps
(113 BPM, drop 2.383 s, then every 1.062 s), the same grid as the "if I handled…" episodes.
python3 build.py [--draft] -> out/pic.mp4 (see build.sh for audio and delivery)."""
import subprocess, sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

DRAFT = '--draft' in sys.argv
W, H, FPS = 1080, 1920, 60
BEAT = 60 / 113; DROP = 2.383
STEP = [DROP + 2 * n * BEAT for n in range(7)]          # 2.383 3.445 4.507 5.569 6.631 7.693 8.755
END = 10.083; N = round(END * FPS)
F = '../oneloop-explainer/fonts/'
SANS, SERIF = F + 'Almarai-ExtraBold.ttf', F + 'InstrumentSerif-Italic.ttf'
COPPER = (229, 156, 105); CREAM = (249, 246, 241)
LOGO = '../oneloop-client-one/assets/img/logo.png'
CLIP = {'A': 'src/A_over_shoulder.mp4', 'B': 'src/B_laptop_pan.mp4', 'C': 'src/C_listen_explain.mp4'}

# (start, end, clip, source in, zoom from, zoom to, zoom centre)  zoom = slow move inside the shot
SHOTS = [
    (0.000, STEP[0], 'A', 0.40, 1.00, 1.10, (560, 860)),    # hook: sitting in on the meeting, slow push
    (STEP[0], STEP[1], 'B', 0.00, 1.13, 1.09, (700, 960)),  # drop: "Not us." (crop keeps the light stand out)
    (STEP[1], STEP[2], 'B', 1.20, 1.42, 1.52, (600, 1150)), # punch-in: hands on the laptop
    (STEP[2], STEP[3], 'C', 1.00, 1.10, 1.04, (420, 900)),  # the team listening
    (STEP[3], STEP[4], 'B', 6.00, 1.08, 1.00, (600, 900)),  # pan: everyone in the room
    (STEP[4], STEP[5], 'A', 2.80, 1.12, 1.04, (560, 900)),  # over the shoulder again
    (STEP[5], STEP[6], 'C', 8.10, 1.04, 1.14, (420, 760)),  # explaining with his hands, push in
    (STEP[6], END, 'C', 9.16, 1.14, 1.20, (420, 760)),      # end card over it, blurred
]

# text per beat: list of lines, each a list of (text, 'sans'|'serif')
HOOK = [[('Most agencies', 's')], [('pitch you ', 's'), ('ads', 'i')], [('in the first meeting.', 's')]]
BEATS = [
    (STEP[0], None, [[('Not us.', 's')]], 150),
    (STEP[1], None, [[('We open your', 's')], [('numbers', 'i'), (' first.', 's')]], 102),
    (STEP[2], 'AUDIT  01', [[('Where leads ', 's'), ('leak.', 'i')]], 102),
    (STEP[3], 'AUDIT  02', [[('Where ad money', 's')], [('burns.', 'i')]], 102),
    (STEP[4], 'AUDIT  03', [[('What already ', 's'), ('works.', 'i')]], 102),
    (STEP[5], None, [[('Then we build', 's')], [('the plan.', 'i')]], 102),
]

def font(kind, size):
    return ImageFont.truetype(SANS if kind == 's' else SERIF, int(size * (1.22 if kind == 'i' else 1.0)))

def text_sprite(lines, size, lead=1.12):
    """RGBA sprite of centred lines; serif italic runs in copper with a copper underline."""
    pad = 40
    widths, d0 = [], ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    for ln in lines: widths.append(sum(d0.textlength(t, font=font(k, size)) for t, k in ln))
    lh = int(size * lead); w = int(max(widths)) + 2 * pad; h = lh * len(lines) + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = (w - widths[i]) / 2; base = pad + i * lh + size * 0.86
        for t, k in ln:
            f = font(k, size); asc = f.getmetrics()[0]
            d.text((x, base - asc), t, font=f, fill=(*COPPER, 255) if k == 'i' else (*CREAM, 255))
            tw = d.textlength(t, font=f)
            if k == 'i':
                tt = t.rstrip('.'); uw = d.textlength(tt, font=f)
                d.rounded_rectangle((x + 4, base + size * 0.16, x + uw - 2, base + size * 0.16 + max(5, size * 0.07)), radius=4, fill=(*COPPER, 255))
            x += tw
    return np.asarray(im, np.float32) / 255

def pill_sprite(text, size=34):
    f = ImageFont.truetype(SANS, size); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    tw = d0.textlength(text, font=f); w, h = int(tw + 56), int(size * 1.9)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), radius=h // 2, fill=(*COPPER, 255))
    asc = f.getmetrics()[0]; d.text((10 + 28, 10 + (h - size) / 2 + size * 0.86 - asc), text, font=f, fill=(30, 26, 24, 255))
    return np.asarray(im, np.float32) / 255

def logo_sprite(width):
    im = cv2.imread(LOGO).astype(np.float32) / 255                         # on black → alpha from brightness
    a = np.clip(im.max(2) * 1.6, 0, 1); rgb = np.where(a[..., None] > 1e-3, im / np.maximum(a[..., None], 1e-3), 0)
    rgba = np.dstack([rgb[..., ::-1], a])                                   # BGR → RGB
    ys, xs = np.where(a > 0.05); rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    hgt = int(rgba.shape[0] * width / rgba.shape[1])
    return cv2.resize(np.clip(rgba, 0, 1), (width, hgt), interpolation=cv2.INTER_AREA)

def comp(fr, spr, cx, cy, scale=1.0, alpha=1.0, shadow=True):
    """composite an RGB(A) float sprite centred at (cx, cy) onto a BGR float frame"""
    if alpha <= 0.002: return
    if abs(scale - 1) > 1e-3:
        spr = cv2.resize(spr, (max(2, int(spr.shape[1] * scale)), max(2, int(spr.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    h, w = spr.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]; a = s[..., 3:4] * alpha
    roi = fr[ya:yb, xa:xb]
    if shadow:
        sh = cv2.GaussianBlur(np.ascontiguousarray(s[..., 3]), (0, 0), 10)[..., None] * 0.6 * alpha
        roi *= (1 - sh)
    roi[:] = roi * (1 - a) + s[..., 2::-1] * 255 * a

def ease_out(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x, k=1.9):
    x = min(1, max(0, x)); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2

class Reader:
    """sequential 60 fps reader of one clip from a source time (auto-rotated to 1080x1920)"""
    def __init__(self, path, t0, dur):
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', path, '-t', f'{dur + 0.2:.3f}', '-an',
                                   '-vf', 'fps=60,scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return self.last
    def close(self): self.p.kill()

def main():
    # grade: gentle S-curve, a little warmth, +8 % saturation; vignette
    xs = np.arange(256) / 255
    curve = np.interp(xs, [0, .15, .5, .85, 1], [.02, .13, .5, .88, .985])
    lutB = np.clip(curve * 0.975 * 255, 0, 255).astype(np.uint8); lutG = np.clip(curve * 255, 0, 255).astype(np.uint8)
    lutR = np.clip(np.minimum(curve * 1.03, 1) * 255, 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.32 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2, 0, 1) ** 1.4)[..., None]
    # legibility band behind the text (lower third), on every beat
    band = np.clip(1 - np.abs((yy - 1420) / 330), 0, 1)[..., None] ** 1.2 * 0.5

    hook = text_sprite(HOOK, 100); beats = [(t, pill_sprite(p) if p else None, text_sprite(L, sz)) for t, p, L, sz in BEATS]
    logo = logo_sprite(560)
    end_l1 = text_sprite([[('Free ', 's'), ('audit', 'i')], [('for your business.', 's')]], 98)
    end_pill = pill_sprite('Comment  AUDIT', 54)

    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '20' if DRAFT else '8', '-preset', 'veryfast' if DRAFT else 'medium',
                            '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', 'out/pic.mp4'], stdin=subprocess.PIPE)
    rng = np.random.default_rng(7)
    cur, rd, prev_out = None, None, None
    for k in range(N):
        t = k / FPS
        si = max(i for i, s in enumerate(SHOTS) if s[0] <= t + 1e-9)
        t0, t1, c, sin, z0, z1, ctr = SHOTS[si]
        if si != cur:
            if rd: rd.close()
            rd = Reader(CLIP[c], sin, t1 - t0); cur = si
        src = rd.next()
        u = (t - t0) / (t1 - t0)
        z = z0 + (z1 - z0) * (u * u * (3 - 2 * u))
        dt = t - t0
        if si > 0: z *= 1 + (0.16 if si == 1 else 0.07) * math.exp(-dt / 0.09)       # punch-in on every cut, bigger on the drop
        if si == 0 and t > DROP - 0.25: z *= 1 + 0.35 * ((t - (DROP - 0.25)) / 0.25) ** 2   # hook rushes into the drop
        ox = oy = 0.0
        if si == 1 and dt < 0.35:                                                         # shake on the drop
            amp = 14 * (1 - dt / 0.35) ** 2; ox, oy = rng.uniform(-amp, amp), rng.uniform(-amp, amp)
        cx, cy = ctr
        M = np.float32([[z, 0, (1 - z) * cx + ox], [0, z, (1 - z) * cy + oy]])
        fr = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b, g, r = cv2.split(fr); fr = cv2.merge([cv2.LUT(b, lutB), cv2.LUT(g, lutG), cv2.LUT(r, lutR)])
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] = np.minimum(hsv[..., 1] * 1.08, 255)
        fr = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) * vig
        # whip smear across every cut: 2 frames each side, horizontal motion blur
        dcut = min([abs(t - s[0]) for s in SHOTS[1:]] + [9])
        if dcut < 2.5 / FPS:
            L = int(70 * (1 - dcut * FPS / 2.5)) | 1
            if L > 3: fr = cv2.filter2D(fr, -1, np.ones((1, L), np.float32) / L)
        if si == len(SHOTS) - 1:                                                          # end card: blur + darken
            e = ease_out((t - t0) / 0.3)
            fr = fr * (1 - e) + cv2.GaussianBlur(fr, (0, 0), 28) * 0.38 * e
        else:
            fr *= (1 - band * (0.9 if si == 0 else 1.0))
        # flash on the drop (and a soft one on the end card)
        fl = 0.85 * math.exp(-max(0, t - DROP) / 0.06) if t >= DROP else 0
        if t >= STEP[6]: fl += 0.35 * math.exp(-(t - STEP[6]) / 0.08)
        if fl > 0.003: fr = fr * (1 - fl) + 255 * fl

        # ---- text ----
        if si == 0:                                                                      # hook: lines arrive one by one
            # draw the hook sprite sliced per line (reveal line by line)
            lh = int(100 * 1.12); top = 40
            for i in range(3):
                ta = 0.12 + i * 0.32; p = (t - ta) / 0.2
                if p <= 0: continue
                sl = hook[top + i * lh - 12: top + (i + 1) * lh + 6].copy()
                out = max(0, (t - (DROP - 0.12)) / 0.12)
                comp(fr, sl, W / 2, 1300 - lh + i * lh + 12 * (1 - ease_out(p)), back(p) * 0.12 + 0.88, min(1, p * 2) * (1 - min(1, out)))
        elif si < len(SHOTS) - 1:
            tb, pill, spr = beats[si - 1]
            p = (t - tb) / 0.2; nxt = SHOTS[si][1]; out = max(0, (t - (nxt - 0.07)) / 0.07)
            a = min(1, p * 3) * (1 - min(1, out))
            if si == 1:
                comp(fr, spr, W / 2, 1380, 0.6 + 0.4 * back(p, 2.4), a)                # "Not us." slams in
            else:
                comp(fr, spr, W / 2, 1420 + 26 * (1 - ease_out(p)), 0.9 + 0.1 * back(p), a)
            if pill is not None:
                pp = (t - tb - 0.04) / 0.18
                comp(fr, pill, W / 2, 1420 - spr.shape[0] / 2 - 24 + 10 * (1 - ease_out(pp)), 0.8 + 0.2 * back(pp), min(1, max(0, pp) * 3) * (1 - min(1, out)), shadow=False)
        else:                                                                             # end card
            te = t - STEP[6]
            p1, p2, p3 = (te - 0.05) / 0.28, (te - 0.22) / 0.25, (te - 0.42) / 0.25
            comp(fr, logo, W / 2, 690, 0.85 + 0.15 * back(p1), min(1, max(0, p1) * 2), shadow=False)
            comp(fr, end_l1, W / 2, 1075 + 20 * (1 - ease_out(p2)), 0.9 + 0.1 * back(p2), min(1, max(0, p2) * 3))
            pulse = 1 + 0.04 * math.sin(max(0, te - 0.7) * 2 * math.pi / (2 * BEAT)) if te > 0.7 else 1
            comp(fr, end_pill, W / 2, 1320, (0.7 + 0.3 * back(p3, 2.6)) * pulse, min(1, max(0, p3) * 3), shadow=False)
        enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    rd.close(); enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    main()
