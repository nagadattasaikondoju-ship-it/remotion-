"""R3 helpers: (1) warp MVI_0961 onto MVI_0960's framing (v3; ECC affine on the room and the doctor, the screen masked,
0960 @ 3.30 s vs 0961 @ 0.10 s; cc 0.928) so the B&W->colour swap doesn't jump; (2) a feathered mask of the laptop screen, so the
warm grade leaves the 'after' teeth white. (v2 used 0966 -> 0967: M [[0.9842,0.0009,-47.406],[0.0491,0.9725,-84.821]].)   usage: python3 tools_r3.py warp IN OUT T0 DUR | python3 tools_r3.py screenmask OUT"""
import sys, subprocess, cv2, numpy as np
M = np.array([[0.9929, -0.0023, 21.9753], [0.0072, 0.9942, 52.5566]], np.float32)   # 0961 -> 0960 (inverse map)
if sys.argv[1] == 'warp':   # (v3; v3.1 uses stab below)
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
elif sys.argv[1] == 'screenmask':   # screen quad in 0960 framing (measured on the aligned 'after' frame by its pink screen), feathered 14 px
    m = np.zeros((1920, 1080), np.uint8)
    cv2.fillPoly(m, [np.array([[690, 1054], [1080, 1070], [1080, 1428], [608, 1346]], np.int32)], 255)
    cv2.imwrite(sys.argv[2], cv2.GaussianBlur(m, (0, 0), 7))


def stab(segments, ref_clip, ref_t, outs, fps_out=30, z0=1.16, push=0.035, push_t=2.867):
    """v3.1: lock both takes to ONE still camera (the 0960 frame at the touch), so nothing moves at the cut but her.
    Every output frame is aligned straight to that reference by ECC (affine, half res) on the background only: walls,
    ceiling, AC and the chair in front, with the doctor and the laptop screen masked out. Fits are smoothed over 5 frames
    inside each take; then the second take is snapped onto the first take's last frame (one more ECC between the two
    boundary frames, applied to the whole take), so the cut itself has no offset at all.
    The slow push (z0 -> z0*(1+push*T/push_t), centred, T running across both takes) is in the same single warp:
    one resample per frame and no ffmpeg crop drift."""
    def grab(clip, times):   # decode sequentially (exact frames), keep the 59.94p frame nearest each output time
        cap = cv2.VideoCapture(clip); fps = cap.get(5); want = {int(round(t * fps)): i for i, t in enumerate(times)}; got = [None] * len(times); i = 0
        while i <= max(want):
            ok, f = cap.read()
            if not ok: break
            if i in want: got[want[i]] = cv2.rotate(f, cv2.ROTATE_90_COUNTERCLOCKWISE)
            i += 1
        return got
    def small(f): return cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (540, 960)).astype(np.float32), (0, 0), 1.2)
    def h3(W): return np.vstack([W, [0, 0, 1]]).astype(np.float64)
    def full(Wh): Wf = Wh.copy(); Wf[:, 2] *= 2; return Wf   # half-res fit -> full-res inverse map
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    ref = small(grab(ref_clip, [ref_t])[0])
    mask = np.full((960, 540), 255, np.uint8)
    cv2.rectangle(mask, (30, 120), (370, 760), 0, -1)    # the doctor (body, arms, the reach to the laptop)
    cv2.rectangle(mask, (280, 500), (540, 740), 0, -1)   # the laptop and its screen (the teeth change)
    T0, last = 0.0, None
    for (clip, t0, dur), out in zip(segments, outs):
        n = int(round(dur * fps_out)); frames = grab(clip, [t0 + k / fps_out for k in range(n)]); Ws = []
        if clip == ref_clip: W = np.eye(2, 3, dtype=np.float32)
        else: W = M.copy(); W[:, 2] /= 2
        for f in frames:
            try: _, W = cv2.findTransformECC(ref, small(f), W.copy(), cv2.MOTION_AFFINE, crit, mask, 5)
            except cv2.error: pass
            Ws.append(W.copy())
        Ws = np.array(Ws); sm = np.array([full(Ws[max(0, k - 2):k + 3].mean(0)) for k in range(n)])
        if last is not None:   # snap this take onto the previous take's last frame
            first = cv2.warpAffine(frames[0], sm[0], (1080, 1920), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
            _, R = cv2.findTransformECC(small(last), small(first), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, crit, mask, 5)
            R = full(R); print('  boundary correction', R.round(3).tolist())
            sm = np.array([(h3(W) @ h3(R))[:2] for W in sm])
        c = np.array([540.0, 960.0])
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(fps_out), '-i', '-',
                                '-c:v', 'libx264', '-crf', '6', '-preset', 'fast', '-pix_fmt', 'yuv444p', out], stdin=subprocess.PIPE)
        for k, f in enumerate(frames):
            z = z0 * (1 + push * (T0 + k / fps_out) / push_t)
            Zi = np.array([[1 / z, 0, c[0] * (1 - 1 / z)], [0, 1 / z, c[1] * (1 - 1 / z)], [0, 0, 1]])
            Wt = (h3(sm[k]) @ Zi)[:2]
            enc.stdin.write(cv2.warpAffine(f, Wt, (1080, 1920), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).tobytes())
        enc.stdin.close(); enc.wait()
        last = cv2.warpAffine(frames[-1], sm[-1], (1080, 1920), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        print(out, 'stabilising shift px first/last:', sm[0][:, 2].round(1).tolist(), sm[-1][:, 2].round(1).tolist())
        T0 += n / fps_out


if sys.argv[1] == 'stab':   # python3 tools_r3.py stab FOOTAGE_DIR OUT1 OUT2
    d = sys.argv[2]
    stab([(f'{d}/MVI_0960.MP4', 0.263, 2.867), (f'{d}/MVI_0961.MP4', 0.05, 2.6)], f'{d}/MVI_0960.MP4', 3.10, sys.argv[3:5])
