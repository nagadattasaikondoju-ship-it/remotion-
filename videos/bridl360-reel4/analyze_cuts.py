"""Per-reference cut detection + per-frame change curve (frame-difference on 96x170 greyscale + colour histogram distance).
python3 analyze_cuts.py REF-A  -> out/REF-A_frames.json (per-frame change), out/REF-A_cuts.json"""
import sys, json, subprocess, numpy as np, cv2
r = sys.argv[1]; W, H = 96, 170
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'ref/{r}.mp4', '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
fr = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
g = fr.mean(3)
d = np.r_[0, np.abs(np.diff(g, axis=0)).mean((1, 2))]
hs = [cv2.normalize(cv2.calcHist([f], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3), None).flatten() for f in fr]
hd = np.r_[0, [cv2.compareHist(hs[i - 1], hs[i], cv2.HISTCMP_BHATTACHARYYA) for i in range(1, len(hs))]]
med = np.median(d) + 1e-6
cuts = [i for i in range(1, len(d)) if (d[i] > max(18, 4 * med) and hd[i] > 0.18) or hd[i] > 0.35]
# merge cuts closer than 3 frames (keep the strongest)
m = []
for c in cuts:
    if m and c - m[-1] < 3:
        if d[c] > d[m[-1]]: m[-1] = c
    else: m.append(c)
json.dump({'n': len(d), 'diff': [round(float(x), 2) for x in d], 'hist': [round(float(x), 3) for x in hd]}, open(f'out/{r}_frames.json', 'w'))
json.dump(m, open(f'out/{r}_cuts.json', 'w'))
b = [0] + m + [len(d)]; L = np.diff(b)
print(r, 'frames', len(d), 'cuts', len(m), 'cpm', round(len(m) / (len(d) / 30) * 60, 1), 'shot len f: min', L.min(), 'med', int(np.median(L)), 'mean', round(L.mean(), 1), 'max', L.max())
print('  cuts@', [f'{c // 30:02d}:{c % 30:02d}' for c in m])
