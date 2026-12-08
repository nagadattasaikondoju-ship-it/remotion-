"""QC for the graded segments (out/graded/*.mp4): flicker (frame-to-frame jumps of the face and wall levels), banding (gaps in the
wall's luminance histogram), the share of LOOK B, and the LUT's neutrality. Writes out/grade/qc.json."""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.environ.setdefault('SC', '1')
import build as B
import grade as G

res = {}
for s in B.SEG:
    n = s['name']; nf = s['k1'] - s['k0']
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'out/graded/{n}.mp4', '-frames:v', str(nf), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
    face, wall, gaps, hi = [], [], [], []
    for i, f in enumerate(fr):
        L = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)[..., 0]
        fx, fy = B.face(s['take'], s['a'] + i / 30)
        fb = L[int(fy - 60):int(fy + 60), int(fx - 60):int(fx + 60)]
        face.append(float(np.median(L[int(fy - 40):int(fy + 40), int(fx - 45):int(fx + 45)]))); hi.append(float(np.percentile(fb, 99.5)))
        wall.append(float(np.median(L[120:420, 700:1000])))                       # wall above his right shoulder, away from the matte edge
        if i % 15 == 0:                                                           # banding: empty 8-bit levels inside the wall's range
            g = f[120:420, 700:1000].mean(2).astype(np.uint8); h = np.bincount(g.ravel(), minlength=256)
            g_lo, g_hi = np.percentile(g, 2), np.percentile(g, 98)
            gaps.append(int(((h[int(g_lo):int(g_hi) + 1]) == 0).sum()))
    d = lambda a: float(np.max(np.abs(np.diff(a)))) if len(a) > 1 else 0.0
    looks = [G.look_for(s, s['t0'] + i / 30) for i in range(len(fr))]
    res[n] = dict(frames=len(fr), face_L_range=[round(min(face), 1), round(max(face), 1)], face_max_jump=round(d(face), 2),
                  wall_L_range=[round(min(wall), 1), round(max(wall), 1)], wall_max_jump=round(d(wall), 2), wall_hist_gaps=max(gaps),
                  lookB_frames=looks.count('B'), face_highlight_p995=round(max(hi), 1))
    print(n, res[n], flush=True)
talk = sum(r['frames'] for r in res.values()); lb = sum(r['lookB_frames'] for r in res.values())
res['_summary'] = dict(talking_head_frames=talk, lookB_frames=lb, lookB_share=round(lb / talk, 3))
# the LUT: a neutral grey in must come out neutral
lut = np.loadtxt('out/grade/BRIDL360_LookA_global.cube', skiprows=2).reshape(33, 33, 33, 3)
greys = [lut[i, i, i] for i in range(33)]
res['_lut'] = dict(max_grey_cast=round(float(max(np.ptp(g) for g in greys)), 4), black=[round(x, 4) for x in greys[0]], white=[round(x, 4) for x in greys[-1]])
print(res['_summary'], res['_lut'])
json.dump(res, open('out/grade/qc.json', 'w'), indent=1)
