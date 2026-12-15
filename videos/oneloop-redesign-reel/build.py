"""One Loop "before / after" feed reel, cut frame for frame to the reference (ANALYSIS.md).
B-roll: MVI_0706 (floral shirt typing, thinking, typing), one continuous shot, as in the reference.
BEFORE grids: the reference's three, cropped and upscaled x4 (img/before*_x4.png). AFTER grids: the user's three design sets.
Music: the reference's own track, normalised.  python3 build.py -> out/pic.mp4 ; see build.sh for the mux.
"""
import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
N = 259                                     # 8.633 s, the reference's length
FONT = '../sushma-resolution-reel/fonts/Inter-var.ttf'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'

# ---- timing (reference frame numbers at 30 fps)
HOOK_END = 85
BEFORE = [(85, 102, 'img/before1_x4.png', (79, 253, 365)), (102, 121, 'img/before2_x4.png', (82, 252, 359)),
          (121, 135, 'img/before3_x4.png', (77, 243, 368))]          # (x, y, width) in the 518x928 reference
LABEL_FLIP = 128                            # "AFTER" appears 7 frames before the first after-grid, as in the reference
AFTER = [(135, 176, 'img/after_68_raw.png'), (176, 217, 'img/after_69_raw.png'), (217, N, 'img/after_70_raw.png')]
CAPTION = ['Your brand\u2019s feed', 'before and after', 'working with us']

def font(size, wght=800):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_axes([32, wght])          # Inter axes: optical size, weight
    return f

def text_layer():
    """RGBA layers: caption (with eyes emoji), BEFORE label, AFTER label"""
    def blank(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cap = blank(); d = ImageDraw.Draw(cap); f = font(60, 800)
    y = 838 - 42 + 40
    for ln in CAPTION:
        w = d.textlength(ln, font=f); d.text(((W - w) / 2, y), ln, font=f, fill=(255, 255, 255, 255)); y += 83
    ef = ImageFont.truetype(EMOJI, 109)
    em = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(em).text((0, 0), '\U0001F440', font=ef, embedded_color=True)
    em = em.crop(em.getbbox()).resize((66, int(66 * em.crop(em.getbbox()).height / em.crop(em.getbbox()).width)), Image.LANCZOS)
    cap.alpha_composite(em, (int((W - em.width) / 2), y + 8))
    labels = {}
    for word in ('BEFORE', 'AFTER'):
        L = blank(); d = ImageDraw.Draw(L); f = font(96, 850)
        w = d.textlength(word, font=f); bb = d.textbbox((0, 0), word, font=f)
        d.text(((W - w) / 2, 434 - (bb[1] + bb[3]) / 2), word, font=f, fill=(255, 255, 255, 255)); labels[word] = L
    def with_shadow(L, r=7, a=.6):
        A = np.asarray(L, np.float32) / 255
        sh = cv2.GaussianBlur(A[..., 3], (0, 0), r) * a
        return A, sh
    return with_shadow(cap, 9, .85), with_shadow(labels['BEFORE'], 9, .7), with_shadow(labels['AFTER'], 9, .7)

def over(fr, layer):
    A, sh = layer
    fr *= (1 - sh[..., None])
    a = A[..., 3:4]; fr[:] = fr * (1 - a) + A[..., 2::-1] * 255 * a      # RGBA -> BGR

def grid_img(path, box):
    im = cv2.imread(path)
    if box[0] == 'ref':                          # BEFORE: the reference's own placement, scaled to 1080 wide
        x, y, w = box[1]; s = W / 518; tw = int(round(w * s)); th = int(round(im.shape[0] * tw / im.shape[1]))
        return cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA), int(round(x * s)), int(round(y * s))
    bw, bh, top = 861, 1068, 490                 # AFTER box: the reference's after-grid area (x 10.6-90.2 %, y 25.5-81 %)
    s = min(bw / im.shape[1], bh / im.shape[0]); tw, th = int(im.shape[1] * s), int(im.shape[0] * s)
    return cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4), (W - tw) // 2, top

def main():
    cap, lb, la = text_layer()
    grids = {}
    for a, b, p, xyw in BEFORE: grids[p] = grid_img(p, ('ref', xyw))
    for a, b, p in AFTER: grids[p] = grid_img(p, ('after', None))
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'broll/MVI_0706.MP4', '-an', '-vf', 'transpose=2,fps=30,scale=1080:1920:flags=lanczos',
                            '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '8', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'out/pic.mp4'], stdin=subprocess.PIPE)
    lut = np.clip(np.interp(np.arange(256) / 255, [0, .2, .5, .8, 1], [.01, .19, .51, .82, .99]) * 255, 0, 255).astype(np.uint8)
    last = None
    for k in range(N):
        b = src.stdout.read(W * H * 3)
        if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        fr = cv2.LUT(last, lut).astype(np.float32)
        if k < HOOK_END: over(fr, cap)
        else:
            seg = [s for s in BEFORE if s[0] <= k < s[1]] or [s for s in AFTER if s[0] <= k < s[1]]
            p = seg[0][2]; g, x, y = grids[p]
            fr[y:y + g.shape[0], x:x + g.shape[1]] = g
            over(fr, la if k >= LABEL_FLIP else lb)
        enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    src.kill(); enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    main()
