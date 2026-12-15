"""BuildOra version: full-frame 1080x1920 plate from Pexels 31684126 ("Residential skyscrapers in Mumbai's skyline",
photographer vitthal-dikonda, Pexels licence). A 9:16 window of the landscape photo (x from X0), scaled to 1080x1920, placed so
the towers' facades fill the key's slice region (x 126-552, y 595-1122).   python3 scripts/make_plate.py SRC.jpg [X0]"""
import cv2, sys, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "images")
src = cv2.imread(sys.argv[1]); H, W = src.shape[:2]; x0 = int(sys.argv[2]) if len(sys.argv) > 2 else 800
w = round(H * 1080 / 1920); crop = src[:, x0:x0 + w]
big = cv2.resize(crop, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
big = cv2.addWeighted(big, 1.25, cv2.GaussianBlur(big, (0, 0), 1.1), -0.25, 0)
cv2.imwrite(os.path.join(D, "plate.jpg"), big, [cv2.IMWRITE_JPEG_QUALITY, 93]); print("plate from", W, H, "x0", x0, "w", w)
