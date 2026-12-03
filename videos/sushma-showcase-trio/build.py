"""Dr. Sri Sushma clinic showcase trio (3 Dec), each reel cut on one of the user's three references (ref/r1-r3.mp4,
analysed in BREAKDOWN.md): same cut points, same transition language, same music, the clinic's own footage and end card.

  A  (ref r1, 20.6 s, 63 bpm)  "Calm tour": bright airy pastel grade, one gliding shot per beat, the etched glass door,
                               a fade to white, the card.
  B  (ref r2, 19.2 s, 161 bpm) "Warm tour": warm grade, quiet 3-shot intro, a 2-3-frame stutter montage into the drop,
                               then a cut every 2 beats.
  C  (ref r3 cut to 35.4 s, 120 bpm) "Cinematic": teal grade, speed-ramp whips and zoom-blur push-throughs in the intro,
                               a calm rack-focus section, then the low-key lights-on set.

  python3 build.py A|B|C            -> out/<R>_picture.mp4 (the edit up to the card)
  python3 build.py A|B|C storyboard -> out/<R>_storyboard.png (one still per shot, before any render)
  DRAFT=1 ...                       -> fast encode for previews
Footage: ../sushma-clinic-reel/footage (sideways -> transpose=2). No teeth-monitor shots, no spray hitting the lamp
(Dr. Sushma's note on the Dental Engine reel), no unidentified people, the neighbour's sign cropped out.
"""
import subprocess, sys, os
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor

F = '../sushma-clinic-reel/footage'; FPS = 30
W, H = (540, 960) if os.environ.get('DRAFT') else (1080, 1920)   # DRAFT: half-res preview, ~4x faster
DN = "hqdn3d=2:1.5:5:4"
GR = {
    # A: bright, airy, pastel-warm (ref 1: cream walls, soft daylight, lifted blacks, low saturation)
    'airy': f"{DN},eq=contrast=0.94:brightness=0.035:gamma=1.06:saturation=0.82,colorbalance=rs=0.02:bs=-0.02:rm=0.025:bm=-0.03:rh=0.02:bh=-0.02,curves=all='0/0.04 0.5/0.53 1/0.98'",
    # B: warm, clean, a touch of contrast (ref 2: wood and cream, warm practicals)
    'warm': f"{DN},eq=contrast=1.06:brightness=0.01:gamma=1.0:saturation=0.92,colorbalance=rs=0.03:bs=-0.03:rm=0.05:bm=-0.05:rh=0.03:bh=-0.03,curves=all='0/0.01 0.5/0.5 1/0.97'",
    # C: teal cinematic (ref 3: teal walls, cool shadows, muted, deep blacks, a vignette)
    'teal': f"{DN},eq=contrast=1.14:brightness=-0.03:gamma=0.94:saturation=0.78,colorbalance=rs=-0.05:gs=0.01:bs=0.05:rm=-0.03:bm=0.03:rh=0.02:bh=-0.01,curves=all='0/0 0.25/0.2 0.75/0.76 1/0.95',vignette=angle=PI/4.2",
    # the low-key lights-on set (0980-1011) inside C: crushed, teal shadows
    'tealow': f"{DN},eq=contrast=1.3:brightness=-0.08:gamma=0.8:saturation=0.75,colorbalance=rs=-0.05:bs=0.05,curves=all='0/0 0.2/0.05 0.7/0.62 1/0.97',vignette=angle=PI/4",
    'ext': f"{DN},eq=contrast=1.06:saturation=0.95:gamma=0.98",
}


def frames(clip, t_in, n, speed, grade):
    vf = f"setpts=PTS/{speed},transpose=2,fps={FPS},scale={W}:{H}:flags=bicubic,{GR[grade]},format=bgr24"
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t_in), '-i', f'{F}/MVI_{clip}.MP4', '-an', '-vf', vf, '-frames:v', str(n),
                        '-f', 'rawvideo', '-'], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3)
    if len(a) < n:
        print(f'  ! {clip}@{t_in}: {len(a)}/{n} frames, holding the last', flush=True)
        a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a


def warp(f, z, cx, cy, dx=0.0, dy=0.0):
    """Zoom z about (cx, cy) of the frame plus a shift (dx, dy) px: one Lanczos resample."""
    px, py = cx * W, cy * H
    M = np.float32([[z, 0, px - z * px + dx], [0, z, py - z * py + dy]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


ease = lambda u: u * u * (3 - 2 * u)

# ------------------------------------------------------------------ the reels
# shot: (start s, clip, in s, speed, zoom from, zoom to, focus x, focus y, drift x px, drift y px, grade, transition INTO this shot)
# transitions: 'cut' | 'whipL' / 'whipR' / 'whipU' (directional speed-ramp whip) | 'push' (zoom-blur push-through) | 'rack' (opens defocused)
REELS = {
 'A': dict(ref='r1', card=17.77, white=(17.30, 17.77), shots=[
    # ref 1: one gliding shot per beat (0.95 s), the opener held 2.3 s, the door 2.8 s, then white and the logo
    (0.00, '0917', 1.0, 0.75, 1.00, 1.07, .5, .5, -30, 0, 'airy', 'cut'),     # reception: desk, TV, the window
    (2.33, '0946', 0.2, 0.75, 1.02, 1.08, .5, .5, 0, 0, 'airy', 'cut'),       # glass corridor
    (3.30, '0916', 2.6, 0.75, 1.00, 1.05, .5, .5, 25, 0, 'airy', 'cut'),      # waiting area: sofa, TV
    (4.30, '0942', 2.0, 0.75, 1.05, 1.11, .5, .55, 0, 0, 'airy', 'cut'),      # the idol under the TV
    (5.37, '0910', 6.6, 0.75, 1.30, 1.36, .5, .45, 0, 0, 'airy', 'cut'),      # the nameplate (ref: logo detail)
    (6.17, '0920', 3.5, 0.75, 1.00, 1.05, .5, .5, 20, 0, 'airy', 'cut'),      # frosted glass rooms
    (7.07, '0929', 1.0, 0.75, 1.00, 1.06, .5, .5, 0, 0, 'airy', 'cut'),       # operatory, symmetric
    (8.10, '0933', 2.2, 0.75, 1.05, 1.10, .5, .45, 0, 0, 'airy', 'cut'),      # handpiece holder (ref: detail)
    (9.17, '0925', 1.5, 0.75, 1.00, 1.06, .5, .5, -20, 0, 'airy', 'cut'),     # operatory with the basin and mirror
    (10.07, '0937', 0.6, 0.75, 1.03, 1.09, .5, .5, 0, 0, 'airy', 'cut'),      # the console tray
    (11.10, '0926', 0.8, 0.75, 1.00, 1.06, .5, .5, 0, 0, 'airy', 'cut'),      # operatory, side angle
    (12.53, '0977', 0.4, 0.75, 1.15, 1.21, .5, .62, 0, 0, 'airy', 'cut'),     # instruments laid out
    (13.87, '0948', 10.4, 0.75, 1.00, 1.06, .5, .5, 0, 0, 'airy', 'cut'),    # through the door into the operatory
    (14.93, '0915', 0.3, 0.55, 1.00, 1.08, .5, .5, 0, 0, 'airy', 'cut'),     # the etched glass door with the clinic's tooth logo
 ]),
 'B': dict(ref='r2', card=16.49, white=None, shots=[
    # ref 2: quiet intro (3 shots), a 2-3-frame stutter into the drop (4.40-5.17), then a cut every 2 beats (0.745 s)
    (0.00, '0915', 0.2, 0.75, 1.00, 1.06, .5, .5, 0, 0, 'warm', 'cut'),      # looking in through the etched glass door
    (1.63, '0941', 0.8, 0.75, 1.00, 1.06, .5, .5, -25, 0, 'warm', 'cut'),    # reception
    (3.20, '0910', 6.6, 0.75, 1.30, 1.36, .5, .45, 0, 0, 'warm', 'cut'),    # the nameplate (ref: logo wall)
    (4.40, '0942', 2.0, 1.0, 1.05, 1.05, .5, .55, 0, 0, 'warm', 'cut'), (4.47, '0916', 2.0, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'),
    (4.57, '0946', 0.5, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'), (4.63, '0929', 1.0, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'),
    (4.70, '0925', 1.5, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'), (4.80, '0937', 0.6, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'),
    (4.87, '0930', 1.0, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'), (4.97, '0919', 1.0, 1.0, 1.05, 1.05, .5, .5, 0, 0, 'warm', 'cut'),
    (5.03, '0972', 1.0, 1.0, 1.0, 1.0, .5, .5, 0, 0, 'warm', 'cut'),
    (5.17, '0944', 1.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),      # the drop lands: TV and the idol
    (5.87, '0922', 2.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),      # operatory
    (6.60, '0924', 0.4, 0.75, 1.02, 1.07, .5, .5, 0, 0, 'warm', 'cut'),      # tray from above
    (7.40, '0931', 1.0, 0.75, 1.00, 1.05, .5, .5, 20, 0, 'warm', 'cut'),     # operatory
    (8.23, '0940', 0.6, 0.75, 1.02, 1.07, .5, .5, 0, 0, 'warm', 'cut'),      # console and instruments
    (9.00, '0947', 3.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),      # wide through the glass
    (9.77, '0933', 2.2, 0.75, 1.05, 1.10, .5, .45, 0, 0, 'warm', 'cut'),     # handpiece holder
    (10.47, '0927', 2.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),     # operatory
    (11.17, '0973', 1.6, 0.75, 1.05, 1.10, .5, .55, 0, 0, 'warm', 'cut'),    # instruments on the tray
    (11.90, '0928', 2.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),     # operatory
    (12.67, '0935', 2.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),     # treatment room, low angle
    (13.47, '0943', 1.0, 0.75, 1.05, 1.10, .5, .55, 0, 0, 'warm', 'cut'),    # the idol (ref: a 0.4 s accent)
    (13.87, '0919', 1.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'warm', 'cut'),     # the reception desk
    (14.97, '0914', 0.3, 0.6, 1.08, 1.00, .5, .5, 0, 0, 'warm', 'cut'),      # pull back from the glass door (ref's closing pull-back)
 ]),
 'C': dict(ref='r3', card=31.60, white=None, shots=[
    # intro (ref 0-17.4): shots joined by speed-ramp whips and push-throughs
    (0.00, '0905', 1.6, 0.75, 1.55, 1.70, .5, .30, 0, 0, 'ext', 'cut'),     # the clinic's signboard
    (1.60, '0902', 3.0, 0.75, 1.30, 1.40, .5, .25, 0, 0, 'ext', 'whipR'),   # the building, looking up
    (3.50, '0915', 0.1, 0.75, 1.00, 1.12, .5, .5, 0, 0, 'teal', 'push'),    # through the etched glass door
    (5.60, '0929', 1.0, 0.75, 1.00, 1.06, .5, .5, -30, 0, 'teal', 'push'),  # operatory
    (7.50, '0933', 2.0, 0.75, 1.05, 1.12, .5, .45, 0, 0, 'teal', 'whipL'),  # handpiece holder
    (9.00, '0919', 1.0, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipR'),   # reception desk
    (10.40, '0916', 2.4, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipL'),  # waiting area
    (11.50, '0942', 2.0, 0.75, 1.05, 1.10, .5, .55, 0, 0, 'teal', 'whipU'), # the idol
    (12.60, '0910', 6.6, 0.75, 1.30, 1.36, .5, .45, 0, 0, 'teal', 'push'), # the nameplate (ref: the logo door)
    (13.40, '0930', 0.8, 0.75, 1.00, 1.06, .5, .5, 0, 0, 'teal', 'whipR'),  # operatory
    (14.20, '0920', 3.5, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipL'),  # frosted glass rooms
    (14.65, '0925', 1.5, 0.75, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipR'),  # operatory, basin and mirror
    (15.50, '0937', 0.6, 1.0, 1.03, 1.08, .5, .5, 0, 0, 'teal', 'whipL'),   # the whip montage into the breath
    (15.95, '0972', 1.0, 1.0, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipR'),
    (16.40, '0926', 0.8, 1.0, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'whipL'),
    (16.80, '0931', 0.6, 0.5, 1.00, 1.04, .5, .5, -40, 0, 'teal', 'whipR'), # the breath (music drops out): a slow pan
    # the calm section (ref 19.5-25.7): rack focus, slow
    (19.50, '0923', 1.0, 0.6, 1.05, 1.10, .5, .5, 0, 0, 'teal', 'rack'),   # tray and console by the light
    (21.40, '0972', 2.0, 0.6, 1.05, 1.10, .5, .5, 0, 0, 'teal', 'rack'),   # instruments, focus pulls in
    (22.93, '0927', 2.0, 0.6, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'cut'),    # operatory
    (23.70, '0939', 0.6, 0.6, 1.02, 1.07, .5, .5, 0, 0, 'teal', 'cut'),    # console
    (24.70, '0948', 10.4, 0.6, 1.00, 1.05, .5, .5, 0, 0, 'teal', 'cut'),   # through the door
    # music jumps (ref 45.7 -> here 25.7, 10 bars on): the lights-on set, one shot per two beats
    (25.67, '0997', 2.3, 1.0, 1.00, 1.05, .5, .5, 0, 0, 'tealow', 'cut'),  # the lamp ignites
    (26.60, '1005', 1.5, 0.75, 1.05, 1.10, .5, .5, 0, 0, 'tealow', 'cut'), # shade guide in its light
    (27.67, '1009', 2.0, 0.75, 1.05, 1.10, .5, .5, 0, 0, 'tealow', 'cut'), # the tooth model
    (28.57, '0957', 35.0, 0.6, 1.08, 1.12, .5, .42, 0, 0, 'teal', 'cut'),  # Dr. Sushma at the lamp
    (29.67, '1003', 0.86, 0.6, 1.05, 1.10, .5, .5, 0, 0, 'tealow', 'cut'), # glove on the handpieces
    (30.57, '0991', 3.6, 1.0, 1.08, 1.12, .5, .62, 0, 0, 'tealow', 'cut'), # the light settles on the empty chair
 ]),
}

fi = lambda t: int(round(t * FPS))


def render_shot(i, shots, t_end, n_handle=0):
    t0, clip, tin, sp, z0, z1, cx, cy, dx, dy, g, _ = shots[i]
    t1 = shots[i + 1][0] if i + 1 < len(shots) else t_end
    n = fi(t1) - fi(t0)
    fr = frames(clip, tin, n, sp, g)
    out = np.empty_like(fr)
    for k in range(n):
        u = ease(k / max(n - 1, 1)) if n > 8 else k / max(n - 1, 1)
        out[k] = warp(fr[k], z0 + (z1 - z0) * u, cx, cy, dx * (u - .5) * W / 1080, dy * (u - .5) * W / 1080)
    print(f'{t0:6.2f}-{t1:6.2f} {clip} @{tin} x{sp} {g} ({n} f)', flush=True)
    return out


def blur_dir(f, vx, vy, m=9):
    """Directional motion blur of length (vx, vy) px."""
    if abs(vx) + abs(vy) < 1: return f
    acc = np.zeros(f.shape, np.float32)
    for s in np.linspace(-.5, .5, m):
        M = np.float32([[1, 0, vx * s], [0, 1, vy * s]])
        acc += cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (acc / m).astype(np.uint8)


def zoom_blur(f, z, spread, m=8):
    acc = np.zeros(f.shape, np.float32)
    for s in np.linspace(0, spread, m):
        acc += warp(f, z * (1 + s), .5, .5)
    return (acc / m).astype(np.uint8)


def transition(a, b, kind, n=5):
    """Shape the last n frames of shot a and the first n of shot b (in place) for a whip or a push-through."""
    if kind.startswith('whip'):
        d = {'whipR': (-1, 0), 'whipL': (1, 0), 'whipU': (0, 1)}[kind]   # picture moves this way (camera whips the other)
        D = 0.55 * (W if d[1] == 0 else H)
        for j in range(1, n + 1):                      # out: accelerate away
            u = j / n; off = D * u * u; v = D * 2 * u / n * 1.6
            k = len(a) - n - 1 + j
            a[k] = blur_dir(warp(a[k], 1 + .04 * u, .5, .5, d[0] * off, d[1] * off), d[0] * v, d[1] * v)
        for j in range(n):                             # in: arrive from the other side, decelerate
            u = 1 - j / n; off = -D * u * u; v = D * 2 * u / n * 1.6
            b[j] = blur_dir(warp(b[j], 1 + .04 * u, .5, .5, d[0] * off, d[1] * off), d[0] * v, d[1] * v)
    elif kind == 'push':
        for j in range(1, n + 1):
            u = j / n; k = len(a) - n - 1 + j
            a[k] = zoom_blur(a[k], 1 + .5 * u * u, .25 * u)
        for j in range(n):
            u = 1 - j / n
            b[j] = zoom_blur(b[j], 1 + .35 * u * u, .2 * u)
    elif kind == 'rack':
        m = 18
        for j in range(min(m, len(b))):
            s = 14 * W / 1080 * (1 - ease(j / m))
            if s > .3: b[j] = cv2.GaussianBlur(b[j], (0, 0), s)


def build(R):
    cfg = REELS[R]; shots = cfg['shots']; T = cfg['card']
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'cas=0.3', '-c:v', 'libx264', '-crf', '16' if os.environ.get('DRAFT') else '4',
                            '-preset', 'veryfast' if os.environ.get('DRAFT') else 'slow', '-pix_fmt', 'yuv444p', f'out/{R}_picture.mp4'], stdin=subprocess.PIPE)
    total = 0; prev = None
    with ThreadPoolExecutor(4) as ex:
        for c0 in range(0, len(shots), 6):           # 6 shots at a time in parallel, written in order (bounded memory)
            chunk = list(ex.map(lambda i: render_shot(i, shots, T), range(c0, min(c0 + 6, len(shots)))))
            for j, cur in enumerate(chunk):
                kind = shots[c0 + j][11]
                if prev is not None:
                    if kind != 'cut' and kind != 'rack' and len(prev) > 6 and len(cur) > 6: transition(prev, cur, kind)
                    if kind == 'rack': transition(prev, cur, 'rack')
                    for f in prev: enc.stdin.write(f.tobytes())
                    total += len(prev)
                elif kind == 'rack': transition(None, cur, 'rack')
                prev = cur
    if cfg['white']:                                   # fade to white into the card (ref 1)
        w0, w1 = cfg['white']; base = total
        for k in range(len(prev)):
            t = (base + k) / FPS
            if t >= w0:
                e = ease(min((t - w0) / (w1 - w0), 1))
                prev[k] = (prev[k] * (1 - e) + 250 * e).astype(np.uint8)
    for f in prev: enc.stdin.write(f.tobytes())
    total += len(prev); enc.stdin.close(); enc.wait()
    print(f'out/{R}_picture.mp4', total, 'frames', total / FPS, 's (card at', T, ')')


def storyboard(R):
    cfg = REELS[R]; shots = cfg['shots']; cards = []
    def one(s):
        t0, clip, tin, sp, z0, z1, cx, cy, dx, dy, g, tr = s
        return (t0, f'{clip} {tr}', warp(frames(clip, tin + 0.3 * sp, 1, sp, g)[0], (z0 + z1) / 2, cx, cy))
    with ThreadPoolExecutor(4) as ex: cards = list(ex.map(one, shots))
    cards.append((cfg['card'], 'END CARD', np.full((H, W, 3), 40, np.uint8)))
    tw, th, cols = 180, 320, 10
    rows = (len(cards) + cols - 1) // cols; sheet = np.full((rows * (th + 30), cols * tw, 3), 20, np.uint8)
    for i, (t, lab, im) in enumerate(cards):
        r, q = divmod(i, cols); y0, x0 = r * (th + 30), q * tw
        sheet[y0:y0 + th, x0:x0 + tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.putText(sheet, f'{t:5.2f} {lab}', (x0 + 4, y0 + th + 21), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (230, 230, 230), 1, cv2.LINE_AA)
    cv2.imwrite(f'out/{R}_storyboard.png', sheet); print(f'out/{R}_storyboard.png', len(cards))


if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    R = sys.argv[1]
    if sys.argv[2:] == ['storyboard']: storyboard(R)
    else: build(R)
