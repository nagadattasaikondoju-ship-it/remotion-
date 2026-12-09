"""Reel 4 v2 rebuilt in invideo (9 Dec 2026): turns the code version's edit (edl.py + build2.py) into data for one invideo
script (iv_timeline.ts), so the invideo timeline uses the same cuts, framing, captions, picks and timing as the coded reel.
  python3 iv_build.py            -> out/iv/data.json (the script's inputs) and out/iv/cards/*.png (option cards, 2x)
Speaker = the ORIGINAL camera files (1920x1080 sideways, 59.94 fps), rotated 90 degrees in invideo; framing = build2's
face-tracked zoom (question 1.04->1.07, answer 1.10->1.13, +0.02 punch on picks), written as zoom/position keys."""
import os, json, math, numpy as np, cv2
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import build2 as V
from build import SEGS, BEATS, BEAT_T, T_END, N, out_t, face, bump, clamp, CTA, PICKS, FPS, W, H

CLIP_ID = {'1st': 'm1', '2nd': 'm2', '3rd': 'm3', '4th': 'm4', 'MVI_1823': 'm5', '5th': 'm6', '6th': 'm7'}
IMG_ID = {}                     # filled from the bin by the script (card names)
F = lambda n, s: ImageFont.truetype(f'fonts/{n}', s)
def tw(text, font, size, tracking=0.0):
    f = F(font, size); w = f.getlength(text)
    return w + tracking * size * max(len(text) - 1, 0)

# ---- speaker: zoom/position keys per segment (centre-origin px; upright pixel p lands at centre + pos + z*(p - centre))
def zoom_at(t, s):
    u = (t - s['t0']) / max(s['t1'] - s['t0'], .1)
    z = 1.04 + .03 * u if s['role'] != 'a' else 1.10 + .03 * u
    for pt, st in PICKS.get(s['beat'], []): z += bump(t, out_t(s['beat'], pt), .02)
    return z
def pos_for(z, fx, fy):
    tx = W / 2 - z * fx; ty = .40 * H - z * fy
    tx = clamp(tx, W - z * 1080, 0); ty = clamp(ty, H - z * 1920, 0)
    return [round(tx + z * 540 - 540, 2), round(ty + z * 960 - 960, 2)]
segs = []
for s in SEGS:
    L = s['t1'] - s['t0']; ts = set(np.round(np.arange(0, L, .5), 3)) | {round(L - 1 / FPS, 3)}
    for pt, st in PICKS.get(s['beat'], []):           # the punch on the answer word: up in 2 frames, settle in ~0.6 s
        o = out_t(s['beat'], pt) - s['t0']
        if 0 <= o < L: ts |= {round(o - 1 / FPS, 3), round(o + .06, 3), round(o + .3, 3), round(o + .62, 3)}
    keys = []; fr = sorted({int(round(x * FPS)) for x in ts if 0 <= x < L})
    for u in [f / FPS for f in fr]:
        t = s['t0'] + u; z = zoom_at(t, s); fx, fy = face(s['clip'], s['a'] + u)
        keys.append(dict(at=round(u, 3), z=round(z, 4), p=pos_for(z, fx, fy)))
    segs.append(dict(beat=s['beat'], role=s['role'], media=CLIP_ID[s['clip']], src_in=s['a'], src_out=s['b'],
                     k0=s['k0'], k1=s['k1'], keys=keys))

# ---- header: THIS (lime) OR (white, 62 %) THAT (lime) + "Property Edition", as build2.header()
px = 128; gap = 26
aw, ow, bw = tw('THIS', 'Poppins-800.ttf', px), tw('OR', 'Poppins-800.ttf', int(px * .62)), tw('THAT', 'Poppins-800.ttf', px)
tot = aw + ow + bw + 2 * gap; x0 = W / 2 - tot / 2; base = 396
sw = tw('Property Edition', 'Poppins-Regular.ttf', 40)
header = dict(words=[dict(text='THIS', x=x0 + aw / 2, size=px, color='#D1FF18'), dict(text='OR', x=x0 + aw + gap + ow / 2, size=int(px * .62), color='#FFFFFF'),
                     dict(text='THAT', x=x0 + aw + ow + 2 * gap + bw / 2, size=px, color='#D1FF18')],
              cap_y=base, sub=dict(text='Property Edition', x=x0 + tot - sw / 2, base=base + 46, size=40), end=round(T_END - .02, 3))

# ---- options: labels (white, picked = lime with a 1.08 -> 1 pop) and photo cards, hard swap on the beat cut
labels, cards = [], []
for bid, opts in V.OPTS.items():
    b0, b1 = BEAT_T[bid]
    if bid == 'Q4': b1 = out_t('Q4', CTA[0]) - .05
    picks = sorted((out_t(bid, pt), st) for pt, st in PICKS.get(bid, []))
    for i, (lines, img) in enumerate(opts):
        # spans of the label's state: white until it is picked, lime while picked (a later 'that' un-picks 'this')
        edges = [b0 + .03] + [t for t, _ in picks if b0 < t < b1] + [b1]; states = [None] + [s for t, s in picks if b0 < t < b1]
        size = 52 if max(len(x) for x in lines) > 9 else 58; n = len(lines)
        for k in range(len(edges) - 1):
            st = states[k]; picked = st == 'depends' or (st == 'this' and i == 0) or (st == 'that' and i == 1)
            for j, ln in enumerate(lines):
                labels.append(dict(track=f'Label {"AB"[i]}{j + 1}', text=ln, x=V.LX[i], y=V.LABEL_Y + (j - (n - 1) / 2) * 60, size=size, t0=round(edges[k], 3), t1=round(edges[k + 1], 3),
                                   color='#D1FF18' if picked else '#FFFFFF', pop=bool(picked and k > 0)))
        cards.append(dict(track=f'Card {"AB"[i]}', name=img, x=V.LX[i], y=V.THUMB_Y, t0=round(b0 + .03, 3), t1=round(b1, 3)))

# ---- captions: build2's chunks (2-4 words, lowercase, exact spoken Tenglish)
caps = [dict(text=c['text'], t0=round(max(c['t0'], 0), 3), t1=round(c['t1'], 3)) for c in V.CHUNKS]

# ---- the Q4 comment hook (build.draw_cta geometry)
t0c, t1c = out_t('Q4', CTA[0]), BEAT_T['Q4'][1]; tc = out_t('Q4', 10.88); tsend = tc + .75; tg = out_t('Q4', 12.50)
cta = dict(t0=round(t0c, 3), t1=round(t1c, 3), y=1424 + 10, tc=round(tc, 3), tsend=round(tsend, 3), tg=round(tg, 3),
           place_w=tw('Add a comment...', 'Poppins-Regular.ttf', 34), guide_w=tw('GUIDE', 'BebasNeue-Regular.ttf', 52, .06),
           typed=[dict(text='COMMENT'[:n], w=tw('COMMENT'[:n], 'Poppins-Bold.ttf' if os.path.exists('fonts/Poppins-Bold.ttf') else 'Poppins-800.ttf', 40, .04),
                       t0=round(tc + (n - 1) / 7 * .5, 3)) for n in range(1, 8)])

# ---- grade: grade5's tone curve (Lab L*) as an sRGB master curve, plus the wall's tiny warm/green cast neutralised
def L2v(L):
    y = ((L + 16) / 116) ** 3 if L > 8 else L / 903.3
    return 12.92 * y if y <= .0031308 else 1.055 * y ** (1 / 2.4) - .055
TONE = [(0, 0), (4, 1.5), (10, 11), (16.5, 33), (24, 44), (35, 55), (50, 67), (62, 78), (70, 86.5), (80, 93), (90, 97.5), (100, 99.5)]
curve = [[round(L2v(a), 4), round(L2v(b), 4)] for a, b in TONE]
grade = dict(master_curve=curve, red_curve=[[0, 0], [.68, .682], [1, 1]], green_curve=[[0, 0], [.682, .678], [1, 1]],
             blue_curve=[[0, 0], [.667, .68], [1, 1]], saturation=.525, sharpness=.12)

data = dict(fps=FPS, frames=N, t_end=round(T_END, 3), trans=[round(BEAT_T[b[0]][0], 3) for b in BEATS[1:]], segs=segs, header=header,
            labels=labels, cards=cards, caps=caps, cta=cta, grade=grade,
            audio=dict(voice_db=0.0, music_db=-26.0, music_end_db=-13.0, music_in=1.9, sfx_db=-3.0))
os.makedirs('out/iv', exist_ok=True); json.dump(data, open('out/iv/data.json', 'w'), indent=1)

# ---- option cards, baked at 2x: build2's crop (cover 290x500), light sharpen, radius 14, soft shadow 8 px down
os.makedirs('out/iv/cards', exist_ok=True); S2 = 2; PAD = 24 * S2
for name in sorted({c['name'] for c in cards}):
    src = np.asarray(Image.open(f'img/opts/{name}.png').convert('RGB')).astype(np.float32); ih, iw = src.shape[:2]
    tw_, th_ = V.THUMB[0] * S2, V.THUMB[1] * S2; s = max(tw_ / iw, th_ / ih)
    M = np.float32([[s, 0, -(iw - tw_ / s) / 2 * s], [0, s, -(ih - th_ / s) / 2 * s]])
    card = cv2.warpAffine(src, M, (tw_, th_), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    card = np.clip(card + .3 * (card - cv2.GaussianBlur(card, (0, 0), 1.0 * S2)), 0, 255)
    m = np.zeros((th_, tw_), np.uint8); r = 14 * S2
    cv2.rectangle(m, (r, 0), (tw_ - r - 1, th_ - 1), 255, -1); cv2.rectangle(m, (0, r), (tw_ - 1, th_ - r - 1), 255, -1)
    for cx, cy in [(r, r), (tw_ - r - 1, r), (r, th_ - r - 1), (tw_ - r - 1, th_ - r - 1)]: cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    out = np.zeros((th_ + 2 * PAD, tw_ + 2 * PAD, 4), np.float32)
    sh = np.zeros(out.shape[:2], np.float32); sh[PAD + 8 * S2:PAD + 8 * S2 + th_, PAD:PAD + tw_] = m / 255.
    sh = cv2.GaussianBlur(sh, (0, 0), 12 * S2) * .35
    a = np.zeros(out.shape[:2], np.float32); a[PAD:PAD + th_, PAD:PAD + tw_] = m / 255.
    rgb = np.zeros(out.shape[:2] + (3,), np.float32); rgb[PAD:PAD + th_, PAD:PAD + tw_] = card
    alpha = a + sh * (1 - a)
    out[..., :3] = np.where(alpha[..., None] > 0, rgb * (a / np.maximum(alpha, 1e-6))[..., None], 0)
    out[..., 3] = alpha * 255
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(f'out/iv/cards/card_{name}.png', optimize=True)
print(json.dumps(dict(segs=len(segs), labels=len(labels), cards=len(cards), caps=len(caps), cta=cta, header=header), indent=None)[:1500])
