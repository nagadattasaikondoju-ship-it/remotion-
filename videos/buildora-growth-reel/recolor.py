# Red -> BuildOra navy recolour of the reference's own graphics (its red backgrounds, arcs, text and pins).
# Works in CIELAB: pixels whose hue sits in the red window are rotated to the navy hue; lightness and chroma are scaled by how
# red they are (chroma / the reference red's chroma), so anti-aliased edges and the radial gradients keep their shape.
# Skin, gold coins, brass and wood sit outside the hue window (measured on the family and hourglass frames).
#   python3 recolor.py img IN.png OUT.png         one still (plates)
#   python3 recolor.py video IN.mp4 OUT.mp4       the whole base (1080x1920, 30 fps)
import sys, subprocess, numpy as np, cv2
def lab(rgb): return cv2.cvtColor(np.ascontiguousarray(rgb.astype(np.float32) / 255), cv2.COLOR_RGB2LAB)
def stats(hexc):
    c = np.array([[[int(hexc[i:i + 2], 16) for i in (1, 3, 5)]]], np.uint8); L, a, b = lab(c)[0, 0]
    return L, np.hypot(a, b), np.degrees(np.arctan2(b, a))
LR, CR, HR = stats('#DD2648')            # the reference red
LT, CT, HT = stats('#1C355E')            # BuildOra navy, a touch lighter than the logo's #0E1C2E so text keeps its form
H0, H1 = 22.0, 34.0                       # full rotation within +-22 deg of the red hue, none past +-34
KS = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))
def recolor(rgb, faces=False, faint=False):
    x = lab(rgb); L, a, b = x[..., 0], x[..., 1], x[..., 2]
    C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)); d = (h - HR + 180) % 360 - 180
    hw = np.clip((H1 - np.abs(d)) / (H1 - H0), 0, 1); wf = hw * np.clip((C - 2.5) / 4, 0, 1)
    wh = wf if faint else hw * np.clip((C - 6) / 10, 0, 1)
    # faint=True also takes the arcs' pale fade-ins (the satin is C < 3); off in shots with people, where pale skin sits in the same hues
    if faces:   # the family shot: only the red arc behind them turns navy; their clothes and skin stay as photographed.
        # arc = red regions of the arc's own colour that reach the band just under its top edge (the people sit lower, inside
        # a white cut-out outline), grown a little to take the anti-aliased edges
        red = (np.abs(d) < 25) & (C > 45)
        rows = np.nonzero(red[800:, 200:880].sum(1) > 40)[0] + 800   # below the headline
        if len(rows):
            top = rows[0]; band = red[top + 6:top + 30, 200:880]
            hr = np.median(h[top + 6:top + 30, 200:880][band]); cr = np.median(C[top + 6:top + 30, 200:880][band]); lr = np.median(L[top + 6:top + 30, 200:880][band])
            # the arc is one flat colour (hue within 1 deg, measured); the pink shirt touching it is 10+ deg away
            cand = (np.abs((h - hr + 180) % 360 - 180) < 3.5) & (np.abs(C - cr) < 9) & (np.abs(L - lr) < 7)
            n, lab_ = cv2.connectedComponents(cand.astype(np.uint8), connectivity=4)
            # keep the pieces that reach the arc's top edge or the frame's sides (the boy's polo, same red, touches neither)
            edge = np.zeros(lab_.shape, bool); edge[top:top + 60] = True; edge[top:top + 420, :10] = True; edge[top:top + 420, 1028:1049] = True
            ids = np.unique(lab_[edge & cand]); sizes = np.bincount(lab_.ravel()); ids = ids[(ids > 0) & (sizes[ids] > 800)]
            arc = np.isin(lab_, ids).astype(np.uint8)
            near = cv2.dilate(arc, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
            dE = np.abs((h - hr + 180) % 360 - 180)
            near = near & (dE < 12)
            m = cv2.GaussianBlur(near.astype(np.float32), (5, 5), 0)
        else: m = np.zeros_like(C)
        top_text = np.zeros_like(C); top_text[:760] = 1   # the headline above the photo recolours as everywhere else, faint fade-ins too
        wh = np.maximum(wh * m, wf * top_text)
    al = np.clip(C / CR, 0, 1)
    Lf = L * (1 - al * (1 - LT / LR)); Cf = C * (CT / CR); hf = np.radians(HT + d * .5)
    y = np.stack([Lf, Cf * np.cos(hf), Cf * np.sin(hf)], -1).astype(np.float32)
    full = np.clip(cv2.cvtColor(y, cv2.COLOR_LAB2RGB) * 255, 0, 255)
    out = rgb.astype(np.float32) * (1 - wh[..., None]) + full * wh[..., None]
    return np.clip(out + .5, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    mode, src, dst = sys.argv[1:4]
    if mode == 'img':
        im = cv2.imread(src, cv2.IMREAD_UNCHANGED); rgb = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB)
        o = cv2.cvtColor(recolor(rgb, faces=len(sys.argv) > 4 and sys.argv[4] == 'faces'), cv2.COLOR_RGB2BGR)
        if im.shape[2] == 4: o = np.dstack([o, im[..., 3]])
        cv2.imwrite(dst, o)
    else:
        W, H = 1080, 1920
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                                '-c:v', 'libx264', '-preset', 'medium', '-crf', sys.argv[4] if len(sys.argv) > 4 else '12', '-pix_fmt', 'yuv420p',
                                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', dst], stdin=subprocess.PIPE)
        n = 0
        while True:
            buf = dec.stdout.read(W * H * 3)
            if len(buf) < W * H * 3: break
            t = n / 30; people = 31.9 <= t <= 35.3 or 40.3 <= t <= 45.5   # family, presenter (the 18-22 s crowd is too small to tint)
            enc.stdin.write(recolor(np.frombuffer(buf, np.uint8).reshape(H, W, 3), faces=32.0 <= t <= 35.2, faint=not people).tobytes()); n += 1
            if n % 150 == 0: print('frame', n, flush=True)
        enc.stdin.close(); enc.wait(); print('frames', n)
