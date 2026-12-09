"""Sage Kollur reel: route clean-up after build_map.py (9 Dec 2026). The routes are forced through the Kollur ORR interchange
(site -> entry -> destination, OSRM); this removes the out-and-back spur the via-point creates and simplifies the lines.
python3 fix_routes.py   (edits remotion/src/geo.json in place)"""
import json, math, numpy as np, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def km(a, b): return math.hypot((a[0] - b[0]) * 106.3, (a[1] - b[1]) * 110.6)
def despur(c, r=.03, span=60):
    out = list(c); i = 0
    while i < len(out):
        cut = next((j for j in range(min(len(out) - 1, i + span), i + 2, -1) if km(out[j], out[i]) < r), None)
        if cut: out = out[:i + 1] + out[cut + 1:]
        i += 1
    return out
def rdp(line, tol=0.00004):
    if len(line) < 3: return line
    a, b = np.array(line[0]), np.array(line[-1]); P = np.array(line); ab = b - a
    d = np.abs(ab[0] * (P[:, 1] - a[1]) - ab[1] * (P[:, 0] - a[0])) / (np.hypot(*ab) + 1e-12); i = int(np.argmax(d))
    return rdp(line[:i + 1], tol)[:-1] + rdp(line[i:], tol) if d[i] > tol else [line[0], line[-1]]
g = json.load(open('remotion/src/geo.json'))
for k in ['to_orr', 'fd_full', 'gachibowli_full', 'airport_full']:
    c = g['routes'][k]['coords']; n0 = len(c); c = rdp(despur(c)); g['routes'][k]['coords'] = [list(map(float, p)) for p in c]
    print(k, n0, '->', len(c))
for k in ['fd', 'gachibowli', 'airport', 'fd_orr', 'gachibowli_orr', 'airport_orr']: g['routes'].pop(k, None)
json.dump(g, open('remotion/src/geo.json', 'w')); print('routes:', list(g['routes']))
