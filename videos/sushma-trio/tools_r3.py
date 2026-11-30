"""R3 helpers: (1) warp MVI_0967 onto MVI_0966's framing (ECC affine, measured on the static room with the doctor and screen
masked; cc 0.915) so the B&W->colour swap doesn't jump; (2) a feathered mask of the laptop screen, so the warm grade leaves the
'after' teeth white.   usage: python3 tools_r3.py warp IN OUT T0 DUR | python3 tools_r3.py screenmask OUT"""
import sys, subprocess, cv2, numpy as np
M = np.array([[0.9842, 0.0009, -47.406], [0.0491, 0.9725, -84.821]], np.float32)   # 0967 -> 0966 (inverse map)
if sys.argv[1] == 'warp':
    src, out, t0, dur = sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
    cap = cv2.VideoCapture(src); fps = cap.get(5); cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', f'{fps}', '-i', '-',
                            '-c:v', 'libx264', '-crf', '6', '-preset', 'fast', '-pix_fmt', 'yuv444p', out], stdin=subprocess.PIPE)
    for _ in range(int(round(dur * fps))):
        ok, f = cap.read()
        if not ok: break
        f = cv2.rotate(f, cv2.ROTATE_90_COUNTERCLOCKWISE)
        enc.stdin.write(cv2.warpAffine(f, M, (1080, 1920), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).tobytes())
    enc.stdin.close(); enc.wait()
else:   # screen quad in 0966 framing (measured on the aligned frames), feathered 14 px
    m = np.zeros((1920, 1080), np.uint8)
    cv2.fillPoly(m, [np.array([[528, 978], [1080, 952], [1080, 1348], [528, 1336]], np.int32)], 255)
    cv2.imwrite(sys.argv[2], cv2.GaussianBlur(m, (0, 0), 7))
