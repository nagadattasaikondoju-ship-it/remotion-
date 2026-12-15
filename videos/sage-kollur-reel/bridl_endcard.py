"""BRIDL360 end card for the Sage reel: the same card as BRIDL360 Reel 4 (blue board, mark sweep, wordmark, tagline, contact),
with this reel's call to action in the pill. Renders remotion/public/clips/bridl_end.mp4 (1080x1920, 30 fps, 3.0 s)."""
import os, sys, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R4 = os.path.join(HERE, '..', 'bridl360-reel4')
os.chdir(R4); sys.path.insert(0, R4)
import build as B                                      # Reel 4's own drawing helpers (fonts, mark, board)
W, H, FPS, DUR = 1080, 1920, 30, 3.0
CTA = sys.argv[1] if len(sys.argv) > 1 else 'Comment POOL for price & plans'
def card(u):
    fr = B.board_bg(); cx, cy = W / 2, 800
    m = B.mark_mask(420); sweep = B.eio((u - .12) / .8) * 1.03
    if sweep > 0:
        h, w = m.shape; gy, gx = np.mgrid[0:h, 0:w]; ang = (np.arctan2(gx - w / 2, -(gy - h / 2)) / (2 * np.pi)) % 1.0
        B.blend(fr, m * np.clip((sweep - ang) / .03, 0, 1), int(cx - w / 2), int(cy - h / 2), B.WHITE, 1.0)
    e = B.eout((u - .65) / .6); wm, _, _ = B.text_mask('BRIDL360', 'semi', 108, .14); B.paste(fr, wm, cx, cy + 320 + 30 * (1 - e), B.WHITE, e)
    e2 = B.eout((u - .95) / .5); tg, _, _ = B.text_mask('Your trusted advisor in the home-buying process', 'light', 34)
    B.paste(fr, tg, cx, cy + 430 + 16 * (1 - e2), np.array([210, 226, 255], np.float32), e2)
    e3 = B.eout((u - 1.2) / .5)
    if e3 > 0:
        B.paste(fr, np.ones((2, int(600 * e3)), np.float32), cx, cy + 500, B.WHITE, .6 * e3)
        ct, _, _ = B.text_mask('@bridl360   ·   +91 99666 96961', 'med', 40); B.paste(fr, ct, cx, cy + 565 + 14 * (1 - e3), B.WHITE, e3)
    e4 = B.eout((u - 1.45) / .5)
    if e4 > 0:
        cm, _, ctw = B.text_mask(CTA, 'semi', 38); pw = ctw + 70
        B.paste(fr, B.rrect(pw, 74, 37), cx, cy - 330 - 20 * (1 - e4), B.WHITE, e4); B.paste(fr, cm, cx, cy - 330 - 20 * (1 - e4), B.BLUE, e4)
    return fr
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'remotion', 'public', 'clips', 'bridl_end.mp4')
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
                        '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out],
                       stdin=subprocess.PIPE)
for k in range(int(DUR * FPS)):
    enc.stdin.write(np.clip(card(k / FPS), 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('wrote', out)
