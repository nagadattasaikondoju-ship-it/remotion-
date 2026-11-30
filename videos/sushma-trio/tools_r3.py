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


def stab(segments, ref_clip, ref_t, outs, init=None, masks=None, fps_out=30, z0=1.16, push=0.035, push_t=2.867, morph_n=0, far_y=None, similarity=False):
    """Lock several takes to ONE still camera (ref_clip @ ref_t), so nothing moves at the cut but the doctor.
    Every output frame is aligned straight to the reference by ECC (affine, half res) on the background only (walls,
    ceiling, AC, the chair in front); the doctor and the laptop are masked out (masks: half-res rectangles). Fits are
    smoothed over 5 frames inside each take; each later take is then snapped onto the previous take's last frame (one
    more ECC between the two boundary frames, applied to the whole take), so the cut itself has no camera offset.
    The slow push (z0 -> z0*(1+push*T/push_t), centred, T running across all takes) is in the same single Lanczos warp.
    morph_n > 0: a morph cut. The first morph_n frames of the next take are blended from both takes, warped toward each
    other along dense optical flow (DIS), so the small pose difference between the takes slides instead of jumping;
    the room doesn't move because both takes are already locked to it.
    far_y / similarity (v3.2): when the takes were shot from slightly different positions, near (chair) and far (walls)
    move differently; an affine fit over both squashes the frame. So fit on the far background only (rows above far_y,
    half res) and keep the nearest similarity transform."""
    def grab(clip, times):   # decode sequentially (exact frames), keep the 59.94p frame nearest each output time
        cap = cv2.VideoCapture(clip); fps = cap.get(5); want = {}
        for i, t in enumerate(times): want.setdefault(int(round(t * fps)), []).append(i)
        got = [None] * len(times); i = 0
        while i <= max(want):
            ok, f = cap.read()
            if not ok: break
            for j in want.get(i, []): got[j] = cv2.rotate(f, cv2.ROTATE_90_COUNTERCLOCKWISE)
            i += 1
        return got
    def small(f): return cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (540, 960)).astype(np.float32), (0, 0), 1.2)
    def h3(W): return np.vstack([W, [0, 0, 1]]).astype(np.float64)
    def full(Wh): Wf = np.array(Wh, np.float64).copy(); Wf[:, 2] *= 2; return Wf   # half-res fit -> full-res inverse map
    def half(Wf): Wh = np.array(Wf, np.float32).copy(); Wh[:, 2] /= 2; return Wh
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    ref = small(grab(ref_clip, [ref_t])[0])
    mask = np.full((960, 540), 255, np.uint8)
    for r in masks: cv2.rectangle(mask, r[:2], r[2:], 0, -1)
    if far_y: mask[far_y:] = 0   # far background only: the chair in front sits at another depth (parallax), keep it out
    ys, xs = np.nonzero(mask); pc = np.array([xs.mean(), ys.mean()])
    def similar(W):   # nearest similarity (uniform scale + rotation), pinned at the mask's centroid: no squash, no shear
        if not similarity: return W
        A = np.array(W[:, :2], np.float64); U, S, Vt = np.linalg.svd(A); A2 = S.mean() * (U @ Vt)
        W2 = np.array(W, np.float64); W2[:, :2] = A2; W2[:, 2] = W[:, 2] + (A - A2) @ pc; return W2.astype(np.float32)
    c = np.array([540.0, 960.0])
    def zoomed(f, Wst, T):   # one Lanczos warp: stabilise + centred push
        z = z0 * (1 + push * T / push_t)
        Zi = np.array([[1 / z, 0, c[0] * (1 - 1 / z)], [0, 1 / z, c[1] * (1 - 1 / z)], [0, 0, 1]])
        return cv2.warpAffine(f, (h3(Wst) @ Zi)[:2], (1080, 1920), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    T0, last, tail = 0.0, None, None
    for si, ((clip, t0, dur), out) in enumerate(zip(segments, outs)):
        n = int(round(dur * fps_out)); frames = grab(clip, [t0 + k / fps_out for k in range(n)]); Ws = []
        W = np.eye(2, 3, dtype=np.float32) if clip == ref_clip or init is None else half(init)
        for f in frames:
            try: _, W = cv2.findTransformECC(ref, small(f), W.copy(), cv2.MOTION_AFFINE, crit, mask, 5); W = similar(W)
            except cv2.error: pass
            Ws.append(W.copy())
        Ws = np.array(Ws); sm = np.array([full(Ws[max(0, k - 2):k + 3].mean(0)) for k in range(n)])
        if last is not None:   # snap this take onto the previous take's last frame
            first = cv2.warpAffine(frames[0], sm[0], (1080, 1920), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
            _, R = cv2.findTransformECC(small(last), small(first), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, crit, mask, 5)
            R = full(similar(R)); print('  boundary correction', R.round(3).tolist())
            sm = np.array([(h3(W) @ h3(R))[:2] for W in sm])
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(fps_out), '-i', '-',
                                '-c:v', 'libx264', '-crf', '4', '-preset', 'slow', '-pix_fmt', 'yuv444p', out], stdin=subprocess.PIPE)
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        for k, f in enumerate(frames):
            T = T0 + k / fps_out; img = zoomed(f, sm[k], T)
            if tail is not None and k < morph_n:   # morph cut: previous take (continuing past its end) -> this take
                a_img = zoomed(tail[0][k], tail[1], T); al = (k + 1) / (morph_n + 1); al = al * al * (3 - 2 * al)
                ga = cv2.cvtColor(cv2.resize(a_img, (540, 960)), cv2.COLOR_BGR2GRAY); gb = cv2.cvtColor(cv2.resize(img, (540, 960)), cv2.COLOR_BGR2GRAY)
                fab = cv2.resize(dis.calc(ga, gb, None), (1080, 1920)) * 2; fba = cv2.resize(dis.calc(gb, ga, None), (1080, 1920)) * 2
                gx, gy = np.meshgrid(np.arange(1080, dtype=np.float32), np.arange(1920, dtype=np.float32))
                ia = cv2.remap(a_img, gx - al * fab[..., 0], gy - al * fab[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                ib = cv2.remap(img, gx - (1 - al) * fba[..., 0], gy - (1 - al) * fba[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                img = cv2.addWeighted(ia, 1 - al, ib, al, 0)
            enc.stdin.write(img.tobytes())
        enc.stdin.close(); enc.wait()
        last = cv2.warpAffine(frames[-1], sm[-1], (1080, 1920), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        if morph_n and si + 1 < len(segments):   # the previous take's frames just past the cut, held on its last camera fit
            tail = (grab(clip, [t0 + (n + k) / fps_out for k in range(morph_n)]), sm[-1])
        print(out, 'stabilising shift px first/last:', sm[0][:, 2].round(1).tolist(), sm[-1][:, 2].round(1).tolist())
        T0 += n / fps_out


if sys.argv[1] == 'stab':   # python3 tools_r3.py stab FOOTAGE_DIR OUT1 OUT2   (v3.2: 0966 -> 0967 with a morph cut on the touch)
    d = sys.argv[2]
    stab([(f'{d}/MVI_0966.MP4', 4.833, 2.867), (f'{d}/MVI_0967.MP4', 0.75, 2.6)], f'{d}/MVI_0966.MP4', 7.70, sys.argv[3:5],
         init=[[0.9842, 0.0009, -47.406], [0.0491, 0.9725, -84.821]],   # 0967 -> 0966, measured for v2
         masks=[(0, 90, 310, 770), (200, 410, 540, 700)],                # the doctor; the laptop and its screen (half-res px)
         morph_n=5, far_y=430, similarity=True)   # v3.2: fit on the far walls/ceiling/AC only, similarity (the takes differ in camera position)
