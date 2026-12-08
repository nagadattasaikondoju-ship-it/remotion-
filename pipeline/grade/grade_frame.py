"""Mask-based colour grade for talking-head frames.

Two looks, both targets measured from reference stills:
  studio    - clean high-key studio (refs: white seamless, neutral bg L~90, face L~50, warm-natural skin, full range, crisp)
  cinematic - subject pops off a darker, muted room (ref: dark warm bg, golden skin, glow)

usage: python grade_frame.py <image> <matte.png with alpha> <look> <out.png>
The matte comes from `npx hyperframes remove-background <image> -o matte.png` (or one frame of a matte video).
"""
import sys, numpy as np, cv2
from PIL import Image

def load(img, matte):
    im = np.array(Image.open(img).convert("RGB")).astype(np.float32) / 255
    a = np.array(Image.open(matte).convert("RGBA"))[..., 3].astype(np.float32) / 255
    if a.shape != im.shape[:2]:
        a = cv2.resize(a, (im.shape[1], im.shape[0]))
    a = cv2.erode(a, np.ones((7, 7), np.uint8))  # pull the edge in so the wall never gets the subject's lift (no halo)
    a = cv2.GaussianBlur(a, (0, 0), 2.5)  # then feather it
    return im, a[..., None]

def to_lab(rgb): return cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)          # float: L 0..100, a/b ~ -128..127
def to_rgb(lab): return np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)

def curve(x, pts):
    xs, ys = zip(*pts); return np.interp(x, xs, ys)

def white_balance(rgb, a):
    # neutralise using the brightest background pixels (the wall) as the white reference
    bg = (a[..., 0] < 0.05)
    lum = rgb.mean(2)
    ref = rgb[bg & (lum > np.percentile(lum[bg], 80))].mean(0)
    return np.clip(rgb * (ref.mean() / ref), 0, 1)

def clarity(L, amount, sigma):
    # midtone local contrast (the "Clarity" slider): unsharp on L with a wide radius, weighted to midtones
    blur = cv2.GaussianBlur(L, (0, 0), sigma)
    mid = 1 - np.abs(L / 50 - 1) ** 2
    return L + amount * (L - blur) * np.clip(mid, 0, 1)

def detail(rgb, amount=0.7, sigma=1.0):
    blur = cv2.GaussianBlur(rgb, (0, 0), sigma)
    return np.clip(rgb + amount * (rgb - blur), 0, 1)

def skin_toward(lab, mask, a_t, b_t, strength):
    lab[..., 1] += (a_t - (lab[..., 1] * mask[..., 0]).sum() / mask.sum()) * strength * mask[..., 0]
    lab[..., 2] += (b_t - (lab[..., 2] * mask[..., 0]).sum() / mask.sum()) * strength * mask[..., 0]
    return lab

def grade(im, a, look):
    rgb = cv2.fastNlMeansDenoisingColored((im * 255).astype(np.uint8), None, 1.6, 1.6, 5, 11).astype(np.float32) / 255
    rgb = white_balance(rgb, a)
    lab = to_lab(rgb); L = lab[..., 0]
    hsv = cv2.cvtColor((rgb * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    skin = ((hsv[..., 0] <= 22) & (hsv[..., 1] > 40) & (hsv[..., 2] > 25)).astype(np.float32)[..., None] * a
    if look == "studio":
        # subject: lift the face to ~L50, keep blacks (black clothes stay black)
        Ls = curve(L, [(0, 0), (8, 12), (18, 34), (30, 49), (48, 64), (72, 83), (100, 99)])
        # background: walls toward clean white, darks held (sofa stays a sofa)
        Lb = curve(L, [(0, 0), (20, 18), (45, 55), (65, 85), (80, 95), (100, 100)])
        lab[..., 0] = Ls * a[..., 0] + Lb * (1 - a[..., 0])
        lab[..., 1] = lab[..., 1] * (a[..., 0] + (1 - a[..., 0]) * 0.25)   # background almost colourless
        lab[..., 2] = lab[..., 2] * (a[..., 0] + (1 - a[..., 0]) * 0.25)
        lab = skin_toward(lab, skin, 13.0, 14.5, 0.8)
        lab[..., 0] = clarity(lab[..., 0], 0.28 * a[..., 0] + 0.08, 10)
    else:  # cinematic
        Ls = curve(L, [(0, 0), (8, 11), (18, 30), (30, 44), (50, 61), (100, 97)])
        Lb = curve(L, [(0, 0), (30, 16), (60, 34), (80, 46), (100, 60)])   # room falls away
        lab[..., 0] = Ls * a[..., 0] + Lb * (1 - a[..., 0])
        lab[..., 1] = lab[..., 1] * (a[..., 0] + (1 - a[..., 0]) * 0.55)
        lab[..., 2] = lab[..., 2] * (a[..., 0] + (1 - a[..., 0]) * 0.55) + (1 - a[..., 0]) * 4
        lab = skin_toward(lab, skin, 15.5, 24.0, 0.7)
        lab[..., 0] = clarity(lab[..., 0], 0.3 * a[..., 0], 12)
        h, w = L.shape
        yy, xx = np.mgrid[0:h, 0:w]
        vig = 1 - 0.28 * np.clip(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h * 0.42) / (h * 0.62)) ** 2, 0, 1)
        lab[..., 0] *= vig
    rgb = to_rgb(lab)
    if look == "cinematic":  # soft glow from the subject's highlights
        hi = np.clip((rgb - 0.6) / 0.4, 0, 1) * a
        rgb = np.clip(rgb + 0.08 * cv2.GaussianBlur(hi, (0, 0), 12), 0, 1)
    rgb = detail(rgb, 0.5 * a + 0.2 * (1 - a), 1.2)
    return rgb

if __name__ == "__main__":
    img, matte, look, out = sys.argv[1:5]
    im, a = load(img, matte)
    Image.fromarray((grade(im, a, look) * 255).round().astype(np.uint8)).save(out)
