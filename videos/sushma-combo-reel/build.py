"""Dr. Sri Sushma clinic reel, the user's two references combined (30 Nov):
  ref/main.mp4   (26.6 s screen recording of a 22.37 s dental-clinic reel): its music, its structure and its cut points.
  ref/design.mp4 (6 s): the bento-grid layout (rounded tiles on black, hard pops on the beat, a logo tile), used in place of
                 the main reference's three-panel splits, in three different layouts.
Footage: the clinic's own shoot (../sushma-clinic-reel/footage, sideways camera -> transpose=2). No teeth-monitor shots
(user's rule for reels other than the swap). End: the same clinic end card as every Dr. Sushma reel.

  python3 build.py            -> out/picture.mp4 (the edit up to the card, 1080x1920, 30 fps)
Then build.sh adds the card, the music and the card sounds, and delivers MASTER + share.
Timeline is in reel seconds (= recording time - 0.63: the reel loops at 23.00 in the recording, its first hit lands 0.29 s in).
"""
import subprocess, sys, json, os
import numpy as np, cv2

F = '../sushma-clinic-reel/footage'; FPS = 30; W, H = 1080, 1920
LOGO = cv2.imread('../sushma-clinic-reel/endcard/out/logo.png')

BRIGHT = "hqdn3d=2:1.5:5:4,eq=contrast=1.07:brightness=0.012:gamma=0.98:saturation=1.1,colorbalance=bh=0.02:rh=-0.01"
LOW = "hqdn3d=2:1.5:5:4,eq=contrast=1.32:brightness=-0.09:gamma=0.8:saturation=0.82,curves=all='0/0 0.2/0.05 0.7/0.62 1/0.97'"
EXT = "hqdn3d=2:1.5:5:4,eq=contrast=1.08:saturation=1.12:gamma=0.97"
TILE_LOW = "hqdn3d=2:1.5:5:4,eq=contrast=1.12:brightness=-0.01:gamma=0.95:saturation=0.95"   # low-key clips inside a grid on black: lifted, so a tile never reads as an empty slot
GRADE = lambda c: LOW if int(c) >= 980 else (EXT if int(c) <= 913 else BRIGHT)


def frames(clip, t_in, n, speed=1.0, grade=None):
    """n output frames at 30 fps from MVI_<clip> starting at t_in, played at `speed`, graded, upright, BGR."""
    vf = f"setpts=PTS/{speed},transpose=2,fps={FPS},{grade or GRADE(clip)},format=bgr24"
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t_in), '-i', f'{F}/MVI_{clip}.MP4', '-an', '-vf', vf, '-frames:v', str(n),
                        '-f', 'rawvideo', '-'], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3)
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])   # a short clip holds its last frame (reported)
    return a


def warp(f, z, cx=0.5, cy=0.5):
    """Centre-zoom about (cx, cy) of the frame, one Lanczos resample (sub-pixel smooth push, no crop drift)."""
    px, py = cx * W, cy * H
    M = np.float32([[z, 0, px - z * px], [0, z, py - z * py]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


def rounded(w, h, r=34):
    """Anti-aliased rounded-rectangle alpha (drawn at 4x and reduced)."""
    s = 4; m = np.zeros((h * s, w * s), np.uint8); R = r * s
    cv2.rectangle(m, (R, 0), (w * s - R, h * s), 255, -1); cv2.rectangle(m, (0, R), (w * s, h * s - R), 255, -1)
    for cx, cy in [(R, R), (w * s - R - 1, R), (R, h * s - R - 1), (w * s - R - 1, h * s - R - 1)]: cv2.circle(m, (cx, cy), R, 255, -1, cv2.LINE_AA)
    return (cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255)[..., None]


def cover(f, w, h, fx=0.5, fy=0.5, z=1.0):
    """Crop the source frame to the tile's aspect around focus (fx, fy), with extra zoom z, and resize to the tile."""
    a = w / h; sw, sh = (W, W / a) if W / H < a else (H * a, H)
    sw, sh = sw / z, sh / z
    x0 = np.clip(fx * W - sw / 2, 0, W - sw); y0 = np.clip(fy * H - sh / 2, 0, H - sh)
    M = np.float32([[w / sw, 0, -x0 * w / sw], [0, h / sh, -y0 * h / sh]])
    return cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_AREA if sw > w else cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


def logo_tile(w, h, t):
    """White tile with the clinic's logo (its own artwork), breathing in very slightly."""
    tile = np.full((h, w, 3), 255, np.uint8)
    s = min(w * 0.86 / LOGO.shape[1], h * 0.86 / LOGO.shape[0]) * (1 + 0.025 * min(t / 1.5, 1))
    lw, lh = int(LOGO.shape[1] * s), int(LOGO.shape[0] * s); lg = cv2.resize(LOGO, (lw, lh), interpolation=cv2.INTER_AREA)
    x, y = (w - lw) // 2, (h - lh) // 2
    tile[max(0, y):y + lh, max(0, x):x + lw] = lg[max(0, -y):max(0, -y) + min(h, lh), max(0, -x):max(0, -x) + min(w, lw)]
    return tile


# ---------------------------------------------------------------- the edit (v2, 30 s: Dr. Sushma's note "too fast, too short")
# Music: the reference's 4-bar section from the drop (3.685 s) to the lift (10.805 s) plays twice (build.sh), so everything
# from the lift on moves D = 7.12 s later. Cuts now land on every second beat (0.88 s) instead of every beat, the tour on
# half-beats (7 frames) instead of 2-6 frames, and the repeat carries new visuals: Dr. Sushma at work, the clinic's spaces.
D = 7.12
# full-frame shots: (start, clip, in s, speed, zoom, focus x, focus y)   each runs to the next start
FULL = [
    # two hits on the opening hit (0.29 s)
    (0.290, '0998', 2.0, 1.0, 1.05, .5, .45), (0.540, '0986', 1.5, 1.0, 1.0, .5, .5),
    # 0.80-1.89 black (the reference's breath)
    # the tour on the second hit (1.89 s), one shot per half-beat: outside -> door -> inside -> the rooms
    (1.890, '0901', 2.0, 1.0, 1.6, .5, .08), (2.125, '0910', 6.6, 1.0, 1.25, .5, .45), (2.345, '0914', 3.0, 1.0, 1.0, .5, .5),
    (2.578, '0916', 2.0, 1.0, 1.0, .5, .5), (2.810, '0941', 1.0, 1.0, 1.05, .5, .5), (3.030, '0942', 3.0, 1.0, 1.1, .5, .55),
    (3.251, '0925', 1.5, 1.0, 1.0, .5, .5), (3.470, '0937', 1.0, 1.0, 1.05, .5, .5),
    # 3.67-8.67 the bento grids A, B, C (below)
    # every second beat: the operatories
    (8.670, '0929', 1.0, 0.75, 1.0, .5, .5), (9.497, '0932', 1.0, 0.75, 1.0, .5, .5), (10.379, '0946', 0.6, 1.0, 1.0, .5, .5),
    # 10.80 the drop again: grids D, E (below); then the work, one shot per two beats, slow motion from the 60p source
    (7.25 + D, '0975', 0.5, 0.75, 1.05, .5, .55), (8.15 + D, '0977', 0.6, 0.75, 1.15, .5, .62),
    (9.03 + D, '0926', 0.8, 0.75, 1.0, .5, .5), (9.91 + D, '0939', 0.6, 0.75, 1.05, .5, .5),
    # the lift (10.805 + D): the lights come on
    (10.80 + D, '0997', 2.3, 1.0, 1.0, .5, .5), (11.70 + D, '0986', 1.2, 0.75, 1.0, .5, .5),
    (12.58 + D, '1005', 1.5, 1.0, 1.05, .5, .5), (13.47 + D, '0957', 35.0, 0.75, 1.08, .5, .42),
    # the slow close: the glove on the handpieces, then the light settling on the empty chair (the approved ending shot)
    (14.44 + D, '1003', 0.86, 0.6, 1.05, .5, .5), (15.32 + D, '0991', 3.6, 1.2, 1.08, .5, .62),
    # v2.1 (user: "end card only 2-3 s, fill it with more good shots of the whole clinic"): the reference's logo hit
    # (16.585 + D) now opens a slow walk through the bright clinic, one shot per two beats, until the card on the beat at 27.23
    (16.59 + D, '0948', 10.2, 0.6, 1.0, .5, .5), (17.47 + D, '0941', 0.8, 0.6, 1.05, .5, .5),
    (18.35 + D, '0944', 0.8, 0.6, 1.0, .5, .5), (19.23 + D, '0930', 0.8, 0.6, 1.0, .5, .5),
]
BLACK = [(0.80, 1.89)]
T_CARD = 27.23                     # v2.1: the card on the beat at 27.23, 2.77 s to 30.0 (was 6.4 s)

# bento layouts (x, y, w, h) on 1080x1920, measured off ref/design.mp4 (410x738: margins ~1.8 %, gutters ~2 %, radius ~3 % width)
L, R_, CW = 20, 541, 519
LAYOUT_A = dict(big=(L, 48, CW, 880), b=(R_, 48, CW, 286), c=(R_, 356, CW, 286), d=(R_, 664, CW, 791), e=(L, 950, CW, 505), logo=(L, 1477, 1040, 420))
LAYOUT_B = dict(logo=(L, 48, 1040, 300), big=(R_, 370, CW, 900), u=(L, 370, CW, 439), v=(L, 831, CW, 439), wide=(L, 1292, 1040, 605))
LAYOUT_C = dict(r1=(L, 48, 1040, 600), r2=(L, 670, 1040, 600), r3=(L, 1292, 1040, 605))
LAYOUT_D = dict(big=(L, 48, 1040, 760), l=(L, 830, CW, 560), r=(R_, 830, CW, 560), wide=(L, 1412, 1040, 485))   # wide hero on top, a pair, a strip
LAYOUT_E = dict(a=(L, 48, CW, 740), b=(R_, 48, CW, 740), c=(L, 810, CW, 740), d=(R_, 810, CW, 740), logo=(L, 1572, 1040, 325))   # 2x2 over a logo strip
# tiles: (layout key, pop time, [(from time, clip, in s, speed, focus x, focus y, zoom)])
BENTO = [
    ('O', 0.00, 0.29, LAYOUT_C, {   # the opening frame (the reference opens on a three-panel split before its first hit)
        'r1': (0.0, [(0.0, '0901', 2.0, 1.0, .5, .42, 1.0)]),
        'r2': (0.0, [(0.0, '0909', 7.0, 1.0, .5, .45, 1.6)]),
        'r3': (0.0, [(0.0, '0917', 2.0, 1.0, .5, .5, 1.0)]),
    }),
    ('A', 3.67, 5.75, LAYOUT_A, {   # the drop: tiles pop on the beats like the design reference (0.3 / 0.8 / 1.5 / 1.8 s there)
        'big': (3.67, [(3.67, '0957', 34.6, 0.75, .5, .42, 1.0)]),
        'logo': (3.67, None),
        'b': (4.16, [(4.16, '0930', 1.0, 1.0, .5, .5, 1.0)]),
        'e': (4.16, [(4.16, '0989', 4.0, 1.0, .5, .45, 1.0)]),
        'c': (4.62, [(4.62, '0924', 1.0, 1.0, .5, .55, 1.0)]),
        'd': (4.84, [(4.84, '1004', 2.0, 0.75, .5, .5, 1.0)]),
    }),
    ('B', 5.75, 7.25, LAYOUT_B, {   # out of the flash: a different layout, logo on top
        'logo': (5.75, None),
        'big': (5.75, [(5.75, '0929', 1.0, 0.75, .5, .5, 1.0)]),
        'u': (6.39, [(6.39, '0917', 2.0, 1.0, .5, .5, 1.0)]),
        'v': (6.60, [(6.60, '0942', 3.0, 1.0, .5, .58, 1.1)]),
        'wide': (6.82, [(6.82, '0905', 1.5, 1.0, .5, .45, 1.0)]),
    }),
    ('C', 7.25, 8.67, LAYOUT_C, {   # three stacked panels (the main reference's triptych) in the bento style; they change on the beats, cascading
        'r1': (7.25, [(7.25, '0927', 2.0, 1.0, .5, .5, 1.0), (7.80, '0931', 1.0, 1.0, .5, .5, 1.0), (8.20, '1000', 1.5, 1.0, .5, .42, 1.0)]),
        'r2': (7.25, [(7.25, '0937', 1.0, 1.0, .5, .5, 1.0), (7.867, '0972', 2.0, 1.0, .5, .5, 1.0), (8.267, '0986', 1.5, 1.0, .5, .45, 1.0)]),
        'r3': (7.25, [(7.25, '0933', 1.0, 1.0, .5, .5, 1.0), (7.933, '0978', 4.0, 1.0, .5, .5, 1.0), (8.333, '1009', 2.0, 1.0, .5, .5, 1.0)]),
    }),
    ('D', 3.67 + D, 5.75 + D, LAYOUT_D, {   # the drop again: Dr. Sushma at work (no monitor in any tile), popping on the same beats as grid A
        'big': (3.67 + D, [(3.67 + D, '0957', 37.4, 0.75, .5, .3, 1.0)]),
        'l': (4.16 + D, [(4.16 + D, '1001', 1.5, 1.0, .5, .5, 1.0)]),
        'r': (4.62 + D, [(4.62 + D, '0969', 7.0, 1.0, .5, .55, 1.0)]),
        'wide': (4.84 + D, [(4.84 + D, '0987', 8.0, 0.75, .5, .45, 1.0)]),
    }),
    ('E', 5.75 + D, 7.25 + D, LAYOUT_E, {   # out of the second flash: the clinic's spaces, 2x2 over the logo
        'logo': (5.75 + D, None),
        'a': (5.75 + D, [(5.75 + D, '0925', 1.5, 0.75, .5, .5, 1.0)]),
        'b': (6.39 + D, [(6.39 + D, '0941', 1.0, 1.0, .5, .5, 1.0)]),
        'c': (6.60 + D, [(6.60 + D, '0947', 3.0, 1.0, .45, .5, 1.0)]),
        'd': (6.82 + D, [(6.82 + D, '0916', 2.0, 1.0, .5, .5, 1.0)]),
    }),
]
FLASHES = [(5.00, 5.75, 6.12), (5.00 + D, 5.75 + D, 6.12 + D)]   # white light-flash: ramps up over the grid, peaks at the switch, clears into the next

fi = lambda t: int(round(t * FPS))
N = fi(T_CARD)


def render():
    out = np.zeros((N, H, W, 3), np.uint8)
    # full shots
    starts = sorted([s[0] for s in FULL] + [b[0] for b in BLACK] + [b[1] for b in BENTO] + [T_CARD])
    from concurrent.futures import ThreadPoolExecutor
    def shot(sh):
        t0, clip, tin, sp, z, cx, cy = sh
        t1 = min(x for x in starts if x > t0 + 1e-6); a, b = fi(t0), fi(t1); n = b - a
        fr = frames(clip, tin, n, sp)
        for k in range(n):
            out[a + k] = warp(fr[k], z * (1 + 0.04 * k / max(n - 1, 1)), cx, cy)
        print(f'{t0:6.2f}-{t1:6.2f} {clip} @{tin} x{sp} ({n} f)', flush=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(shot, FULL)); list(ex.map(lambda g: render_grid(out, g), BENTO))
    # the white light-flashes between the grids
    for f0, fm, f1 in FLASHES:
        for k in range(fi(f0), fi(f1)):
            t = k / FPS
            u = (t - f0) / (fm - f0) if t < fm else 1 - (t - fm) / (f1 - fm)
            u = np.clip(u, 0, 1); e = u * u * (3 - 2 * u)
            f = out[k].astype(np.float32)
            if e > 0.02: f = cv2.GaussianBlur(f, (0, 0), 1 + 38 * e)
            out[k] = np.clip(f * (1 - 0.88 * e) + 255 * 0.88 * e, 0, 255).astype(np.uint8)
    return out


def render_grid(out, g):
        name, t0, t1, lay, tiles = g
        a, b = fi(t0), fi(t1)
        canvas = np.zeros((b - a, H, W, 3), np.uint8)
        for key, (tpop, src) in tiles.items():
            x, y, w, h = lay[key]; m = rounded(w, h); p = fi(tpop)
            if src is None:   # logo tile
                for k in range(p, b): canvas[k - a, y:y + h, x:x + w] = (logo_tile(w, h, (k - p) / FPS) * m + canvas[k - a, y:y + h, x:x + w] * (1 - m)).astype(np.uint8)
                continue
            for j, (ts, clip, tin, sp, fx, fy, zz) in enumerate(src):
                s0 = max(fi(ts), p); s1 = fi(src[j + 1][0]) if j + 1 < len(src) else b
                fr = frames(clip, tin, s1 - s0, sp, TILE_LOW if int(clip) >= 980 else None)
                for k in range(s0, s1):
                    q = (k - s0) / max(s1 - s0 - 1, 1)
                    tile = cover(fr[k - s0], w, h, fx, fy, zz * (1 + 0.05 * q))
                    canvas[k - a, y:y + h, x:x + w] = (tile * m + canvas[k - a, y:y + h, x:x + w] * (1 - m)).astype(np.uint8)
            print(f'  bento {name} tile {key} pops {tpop}')
        out[a:b] = canvas


def storyboard(path='out/storyboard.png'):
    """Preview before rendering: one still per shot (bento grids at their fullest), with its time, in a contact sheet. ~1 min."""
    cards = []
    for (t0, clip, tin, sp, z, cx, cy) in FULL:
        cards.append((t0, f'{clip}', warp(frames(clip, tin + 0.3 * sp, 1, sp)[0], z, cx, cy)))
    for name, t0, t1, lay, tiles in BENTO:
        c = np.zeros((H, W, 3), np.uint8)
        for key, (tpop, src) in tiles.items():
            x, y, w, h = lay[key]; m = rounded(w, h)
            if src is None: tile = logo_tile(w, h, 1.0)
            else:
                ts, clip, tin, sp, fx, fy, zz = src[-1]
                tile = cover(frames(clip, tin, 1, sp, TILE_LOW if int(clip) >= 980 else None)[0], w, h, fx, fy, zz)
            c[y:y + h, x:x + w] = (tile * m + c[y:y + h, x:x + w] * (1 - m)).astype(np.uint8)
        cards.append((t0, f'grid {name}', c))
    cards.append((T_CARD, 'END CARD', np.full((H, W, 3), 40, np.uint8)))
    cards.sort(key=lambda c: c[0]); tw, th, cols = 216, 384, 8
    rows = (len(cards) + cols - 1) // cols; sheet = np.full((rows * (th + 34), cols * tw, 3), 20, np.uint8)
    for i, (t, lab, im) in enumerate(cards):
        r, q = divmod(i, cols); y0, x0 = r * (th + 34), q * tw
        sheet[y0:y0 + th, x0:x0 + tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.putText(sheet, f'{t:5.2f}s  {lab}', (x0 + 6, y0 + th + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (230, 230, 230), 1, cv2.LINE_AA)
    cv2.imwrite(path, sheet); print(path, len(cards), 'shots')


if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    if sys.argv[1:] == ['storyboard']: storyboard(); sys.exit()
    pic = render()
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'cas=0.35', '-c:v', 'libx264', '-crf', '14' if os.environ.get('DRAFT') else '4', '-preset', 'veryfast' if os.environ.get('DRAFT') else 'slow', '-pix_fmt', 'yuv444p', 'out/picture.mp4'], stdin=subprocess.PIPE)
    for f in pic: enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()
    print('out/picture.mp4', len(pic), 'frames', len(pic) / FPS, 's')
