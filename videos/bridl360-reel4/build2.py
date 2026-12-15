"""BRIDL360 reel 4, version 2 (9 Dec 2026): rebuilt on the user's second reference (REF2, "THIS or THAT - Social Media Edition").
REF2 grammar (measured, see ANALYSIS_REF2.md): a persistent header "THIS or THAT" (THIS/THAT in lime #D1FF18, OR in white) with an
edition subtitle; two option labels at chest height (white extra-bold caps, two lines) with a 9:16 picture under each; the picked
label turns lime on the answer; small white sentence captions near the chin; static camera; hard swaps.
Ours: "Property Edition", the user's 12 property photos under the options, the same lime, gentle zooms only (sharper picture),
the flash paper-cut between questions (user's earlier ask), the mid-video comment hook and the BRIDL360 end card from version 1.
python3 build2.py [--stills t,...]  -> out/pic.mp4"""
import os, sys, math, subprocess, numpy as np, cv2
from PIL import Image
import build as B
from build import (W, H, FPS, DRAFT, clamp, eout, eio, back, bump, SEGS, BEATS, BEAT_T, T_END, N, seg_at, out_t, speaker, face,
                   text_mask, paste, blend, rrect, paper_fx, scene_end, draw_cta, CTA, PICKS, CAPS, WHITE)

LIME = np.array([0xD1, 0xFF, 0x18], np.float32)            # REF2's green, measured: #D1FF18
SHADOW = np.zeros(3, np.float32); STROKE = np.array([14, 18, 26], np.float32)
_st = {}
def outlined(fr, m, cx, cy, col, alpha=1.0, sc=1.0, w=5):
    """text on our white wall needs what REF2's dark hedge gave it: a dark outline and a soft shadow"""
    k = (id(m), w)
    if k not in _st:
        pad = np.pad(m, w + 8); _st[k] = (cv2.GaussianBlur(cv2.dilate(pad, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1, 2 * w + 1))), (0, 0), .9),
                                          cv2.GaussianBlur(cv2.dilate(pad, np.ones((5, 5), np.uint8)), (0, 0), 10), pad)
    stroke, soft, pad = _st[k]
    paste(fr, soft, cx + 2, cy + 5, SHADOW, .45 * alpha, sc); paste(fr, stroke, cx, cy, STROKE, .92 * alpha, sc); paste(fr, pad, cx, cy, col, alpha, sc)
B.FONTS.update({'x800': 'Poppins-800.ttf', 'x900': 'Poppins-900.ttf'})

OPTS = {   # beat: ((label lines, image), (label lines, image))
    'Q1': ((('PLOT',), 'plot'), (('FLAT',), 'flat')),
    'Q2': ((('COMMERCIAL', 'SPACE'), 'commercial'), (('RESIDENTIAL', 'FLAT'), 'residential')),
    'Q3': ((('STANDALONE', 'BUILDING'), 'standalone'), (('GATED', 'COMMUNITY'), 'gated')),
    'Q4': ((('UNDER', 'CONSTRUCTION'), 'under_construction'), (('READY', 'TO MOVE'), 'ready_to_move')),
    'Q5': ((('TOP', 'FLOOR'), 'top_floor'), (('GROUND', 'FLOOR'), 'ground_floor')),
    'Q6': ((('VILLA',), 'villa'), (('APARTMENT',), 'apartment')),
}
_img = {}
def opt_img(name):
    if name not in _img: _img[name] = np.asarray(Image.open(f'img/opts/{name}.png').convert('RGB')).astype(np.float32)
    return _img[name]

# ---------------------------------------------------------------- camera: near-native framing (no heavy zooms = no softness)
def zoom_at(t, s):
    u = (t - s['t0']) / max(s['t1'] - s['t0'], .1)
    z = 1.04 + .03 * u if s['role'] != 'a' else 1.10 + .03 * u        # question: near native; answer: a small punch (jump cut)
    for pt, st in PICKS.get(s['beat'], []): z += bump(t, out_t(s['beat'], pt), .02)
    return z
def frame_speaker(img, c, ts, z):
    fx, fy = face(c, ts); tx = W / 2 - z * fx; ty = .40 * H - z * fy
    tx = clamp(tx, W - z * img.shape[1], 0); ty = clamp(ty, H - z * img.shape[0], 0)
    out = cv2.warpAffine(img, np.float32([[z, 0, tx], [0, z, ty]]), (W, H), flags=cv2.INTER_LINEAR if DRAFT else cv2.INTER_LANCZOS4,
                         borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if not DRAFT:                                                          # edge-aware: real edges only, clamped = no halos, no noise boost
        d = out - cv2.GaussianBlur(out, (0, 0), .9); g = np.clip((np.abs(d).max(2, keepdims=True) - 1.5) / 3, 0, 1)
        out = np.clip(out + np.clip(.35 * d * g, -6, 6), 0, 255)
    return out

# ---------------------------------------------------------------- persistent header (REF2: y 19-25 % of the frame, ~80 % wide)
_hdr = None
def header():
    global _hdr
    if _hdr is None:
        px = 128
        a, aa, aw = text_mask('THIS', 'x800', px); o, oa, ow = text_mask('OR', 'x800', int(px * .62)); b, ba, bw = text_mask('THAT', 'x800', px)
        sub, sa, sw = text_mask('Property Edition', 'reg', 40)
        gap = 26; tot = aw + ow + bw + 2 * gap; x0 = W / 2 - tot / 2; base = 396
        _hdr = [(a, x0 + aw / 2, base - aa + a.shape[0] / 2, LIME), (o, x0 + aw + gap + ow / 2, base - oa + o.shape[0] / 2, WHITE),
                (b, x0 + aw + ow + 2 * gap + bw / 2, base - ba + b.shape[0] / 2, LIME),
                (sub, x0 + tot - sw / 2, base + 46 - sa + sub.shape[0] / 2, WHITE)]
    return _hdr
def draw_header(fr):
    for i, (m, cx, cy, col) in enumerate(header()): outlined(fr, m, cx, cy, col, 1.0, 1.0, 6 if i < 3 else 3)

# ---------------------------------------------------------------- options: labels + pictures (REF2 geometry scaled to 1080)
LX = (282, 798); LABEL_Y = 1128; THUMB_Y_ = 0
THUMB = (290, 500); THUMB_Y = 1458
def draw_options(fr, t):
    b = next((b for b in BEATS if BEAT_T[b[0]][0] <= t < BEAT_T[b[0]][1]), None)
    if b is None or b[0] not in OPTS: return
    bid = b[0]; bt0 = BEAT_T[bid][0]
    if bid == 'Q4' and t >= out_t('Q4', CTA[0]) - .05: return               # the comment hook takes this space
    st, tst = None, None
    for pt, s_ in PICKS.get(bid, []):
        o = out_t(bid, pt)
        if t >= o: st, tst = s_, o
    for i, (lines, img) in enumerate(OPTS[bid]):
        if t < bt0 + .03: continue                                             # hard swap on the cut, as REF2
        picked = st == 'depends' or (st == 'this' and i == 0) or (st == 'that' and i == 1)
        col = LIME if picked else WHITE
        sc = 1.0 + (.08 * (1 - eout((t - tst) / .18)) if picked and tst is not None else 0)
        # label: two lines of white extra-bold caps, picked = lime
        n = len(lines); lh = 60
        for j, ln in enumerate(lines):
            m, asc, tw = text_mask(ln, 'x800', 52 if max(len(x) for x in lines) > 9 else 58)
            cy = LABEL_Y + (j - (n - 1) / 2) * lh
            outlined(fr, m, LX[i], cy, col, 1.0, sc, 5)
        # picture: 9:16 card with a slow push-in, small radius, soft shadow
        tw_, th_ = THUMB; src = opt_img(img); ih, iw = src.shape[:2]
        z = 1.0 + .06 * clamp((t - bt0) / 6.0)
        s = max(tw_ / iw, th_ / ih) * z; cw, ch = tw_ / s, th_ / s
        x0 = (iw - cw) / 2; y0 = (ih - ch) / 2
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        card = cv2.warpAffine(src, M, (tw_, th_), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
        if not DRAFT: card = np.clip(card + .3 * (card - cv2.GaussianBlur(card, (0, 0), 1.0)), 0, 255)
        msk = rrect(tw_, th_, 14); X, Y = int(LX[i] - tw_ / 2), int(THUMB_Y - th_ / 2)
        sh = cv2.GaussianBlur(np.pad(msk, 24), (0, 0), 12); blend(fr, sh, X - 24, Y - 24 + 8, SHADOW, .35)
        blend(fr, msk, X, Y, card, 1.0)

# ---------------------------------------------------------------- small sentence captions near the chin (REF2 style)
CAP_Y = 1014
def chunks():
    out = []
    for bid, cs in CAPS.items():
        for words, hero in cs:
            ws = [(w, out_t(bid, st)) for w, st in words]
            for k in range(0, len(ws), 4):                                   # 2-4 words per caption, as REF2
                part = ws[k:k + 4]
                if k + 4 < len(ws) and len(ws) - (k + 4) == 1: part = ws[k:]   # no single orphan word
                if k > 0 and len(ws) - k == 1 and len(ws) > 4: continue
                out.append(dict(beat=bid, text=' '.join(w for w, _ in part).lower(), t0=part[0][1] - .05))
    out.sort(key=lambda c: c['t0'])
    for i, c in enumerate(out):
        nx = out[i + 1]['t0'] if i + 1 < len(out) and out[i + 1]['beat'] == c['beat'] else BEAT_T[c['beat']][1]
        c['t1'] = min(nx, c['t0'] + 2.2)
    return out
CHUNKS = chunks()
def draw_caption(fr, t):
    c = next((c for c in CHUNKS if c['t0'] <= t < c['t1']), None)
    if c is None: return
    m, asc, tw = text_mask(c['text'], 'med', 44)
    a = clamp((t - c['t0']) / .08)
    pw, ph = tw + 44, 64
    paste(fr, rrect(pw, ph, 18), W / 2, CAP_Y, STROKE, .62 * a); paste(fr, m, W / 2, CAP_Y + 2, WHITE, a)

# ---------------------------------------------------------------- compose
def compose(k):
    t = k / FPS
    if t >= T_END: fr = scene_end(t)
    else:
        s = seg_at(t); img = speaker(s, k); ts = s['a'] + (t - s['t0'])
        fr = frame_speaker(img, s['clip'], ts, zoom_at(t, s))
        draw_options(fr, t); draw_cta(fr, t); draw_caption(fr, t)
    paper_fx(fr, t)
    if t < T_END - .02: draw_header(fr)                                     # the header stays through every swap (REF2)
    return fr

def render(frames=None, out=os.environ.get('PIC', 'out/pic.mp4')):
    if frames is None:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-c:v', 'libx264', '-crf', '20' if DRAFT else '8', '-preset', 'veryfast' if DRAFT else 'medium', '-pix_fmt', 'yuv420p',
                                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
        k0, k1 = int(os.environ.get('K0', 0)), int(os.environ.get('K1', N))   # a slice, for parallel rendering
        for k in range(k0, k1):
            enc.stdin.write(np.clip(compose(k), 0, 255).astype(np.uint8).tobytes())
            if k % 90 == 0: print(f'{k}/{N}', flush=True)
        enc.stdin.close(); enc.wait()
    else:
        os.makedirs('out/stills', exist_ok=True)
        for k in frames: Image.fromarray(np.clip(compose(k), 0, 255).astype(np.uint8)).save(f'out/stills/v2_{k:04d}.png')
    for r in list(B._rd.values()): r.close()

if __name__ == '__main__':
    if '--stills' in sys.argv: render(sorted(int(round(float(x) * FPS)) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')))
    else: render()
