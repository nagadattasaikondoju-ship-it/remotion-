"""Sage Kollur reel: map assets (9 Dec 2026).
- Satellite: Esri World Imagery tiles (credit on screen: "Imagery: Esri, Maxar, Earthstar Geographics"), fetched once, stitched into
  graded mosaics per zoom layer -> remotion/public/tiles/L{z}.jpg + bounds in remotion/src/geo.json (global Web-Mercator px at that z).
- ORR: OpenStreetMap motorway ways tagged "Outer Ring Road" (Overpass mirror, cached in out/motorways.json).
- Routes: OSRM (OpenStreetMap road graph) from the Sage site to the ORR, Financial District, Gachibowli and RGIA.
python3 build_map.py [--no-tiles]"""
import os, sys, json, math, io, time, urllib.request, concurrent.futures as cf
import numpy as np
from PIL import Image, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
PUB = 'remotion/public/tiles'; os.makedirs(PUB, exist_ok=True); os.makedirs('out/tilecache', exist_ok=True)
UA = {'User-Agent': 'sage-kollur-reel/1.0 (map animation build)'}

SITE = (78.2498125, 17.4294375)                    # SAGE by Raghava, Google Maps pin from the user (9 Dec 2026)
PLACES = {                                          # OSM Nominatim (BEATSHEET.md); Kokapet/FD/Narsingi are area centres
    'Sage': SITE, 'Kollur': (78.2516, 17.4445), 'Tellapur': (78.2863, 17.4655), 'TelapurStation': (78.2850, 17.4750),
    'FinancialDistrict': (78.3390, 17.4127), 'Gachibowli': (78.3520, 17.4436), 'Kokapet': (78.3384, 17.4008),
    'Narsingi': (78.3580, 17.3890), 'ISB': (78.3394, 17.4352), 'RGIA': (78.4294, 17.2403), 'Hyderabad': (78.4747, 17.3850),
}
LAYERS = {   # z: (lon0, lat0, lon1, lat1)
    11: (77.60, 16.60, 79.20, 18.45),                  # wide base under the city and airport views
    13: (78.10, 17.16, 78.68, 17.64),
    14: (78.18, 17.20, 78.47, 17.50),
    15: (78.205, 17.375, 78.395, 17.490),
    17: (78.2405, 17.4225, 78.2590, 17.4365),
}

def merc(lon, lat, z):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    s = math.sin(math.radians(lat)); y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y

def tile(z, x, y):
    p = f'out/tilecache/{z}_{x}_{y}.jpg'
    if not os.path.exists(p):
        u = f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
        for k in range(4):
            try:
                b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read(); open(p, 'wb').write(b); break
            except Exception as e:
                time.sleep(1 + k * 2)
    return Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB', (256, 256), (20, 24, 18))

def grade(im):
    a = np.asarray(im).astype(np.float32) / 255
    lum = a @ np.float32([.299, .587, .114])
    a = lum[..., None] + (a - lum[..., None]) * .72                      # saturation x0.72
    a = np.clip((a - .5) * 1.10 + .5, 0, 1) * .80                         # contrast +10 %, brightness x0.80
    a *= np.float32([.96, 1.0, .97])                                      # slight teal-olive cast (refs)
    return Image.fromarray(np.clip(a * 255 + .5, 0, 255).astype(np.uint8))

geo = {'site': SITE, 'places': PLACES, 'layers': {}, 'credit': 'Imagery: Esri, Maxar, Earthstar Geographics · Map data © OpenStreetMap contributors'}
if '--no-tiles' not in sys.argv:
    for z, (lo0, la0, lo1, la1) in LAYERS.items():
        x0, y0 = merc(lo0, la1, z); x1, y1 = merc(lo1, la0, z)
        tx0, ty0, tx1, ty1 = int(x0 // 256), int(y0 // 256), int(x1 // 256), int(y1 // 256)
        jobs = [(tx, ty) for ty in range(ty0, ty1 + 1) for tx in range(tx0, tx1 + 1)]
        with cf.ThreadPoolExecutor(8) as ex: ims = dict(zip(jobs, ex.map(lambda j: tile(z, *j), jobs)))
        W, H = (tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256
        mos = Image.new('RGB', (W, H))
        for (tx, ty), im in ims.items(): mos.paste(im, ((tx - tx0) * 256, (ty - ty0) * 256))
        mos = grade(mos)
        mos.save(f'{PUB}/L{z}.jpg', quality=90, optimize=True, progressive=True)
        geo['layers'][str(z)] = dict(z=z, x0=tx0 * 256, y0=ty0 * 256, w=W, h=H, file=f'tiles/L{z}.jpg')
        print(f'L{z}: {len(jobs)} tiles -> {W}x{H}', flush=True)
    # colour-match the wide z11 base to the z13 layer over their overlap (different Esri sources; keeps the seam quiet)
    a = np.asarray(Image.open(f'{PUB}/L13.jpg')).astype(np.float32); B = Image.open(f'{PUB}/L11.jpg'); b = np.asarray(B).astype(np.float32)
    L11, L13 = geo['layers']['11'], geo['layers']['13']
    ox, oy = L13['x0'] / 4 - L11['x0'], L13['y0'] / 4 - L11['y0']
    ov = b[int(oy):int(oy + L13['h'] / 4), int(ox):int(ox + L13['w'] / 4)]
    ma, sa = a.reshape(-1, 3).mean(0), a.reshape(-1, 3).std(0); mb, sb = ov.reshape(-1, 3).mean(0), ov.reshape(-1, 3).std(0)
    b = np.clip((b - mb) / sb * sa + ma, 0, 255)
    Image.fromarray(b.astype(np.uint8)).save(f'{PUB}/L11.jpg', quality=90, optimize=True, progressive=True)
    print('L11 matched to L13', mb.round(1), '->', ma.round(1), flush=True)
else:
    geo['layers'] = json.load(open('remotion/src/geo.json'))['layers']
if '--tiles-only' in sys.argv:                       # rebuild the mosaics only; keep routes and ORR as they are
    g = json.load(open('remotion/src/geo.json')); g['layers'] = geo['layers']
    json.dump(g, open('remotion/src/geo.json', 'w'), separators=(',', ':')); print('layers updated'); sys.exit(0)

# ---- ORR from OSM motorways
mw = json.load(open('out/motorways.json'))
orr = [[(round(p['lon'], 6), round(p['lat'], 6)) for p in e['geometry']] for e in mw['elements']
       if e.get('tags', {}).get('ref') == 'ORR' or e.get('tags', {}).get('name') == 'Outer Ring Road']
def simplify(line, tol=0.00015):            # Ramer-Douglas-Peucker in degrees
    if len(line) < 3: return line
    a, b = np.array(line[0]), np.array(line[-1]); P = np.array(line)
    d = np.abs(np.cross(b - a, P - a)) / (np.linalg.norm(b - a) + 1e-12)
    i = int(np.argmax(d))
    if d[i] > tol: return simplify(line[:i + 1], tol)[:-1] + simplify(line[i:], tol)
    return [line[0], line[-1]]
geo['orr'] = [simplify(l) for l in orr if len(l) > 1]
print('ORR ways', len(geo['orr']), 'pts', sum(len(l) for l in geo['orr']))

# ---- OSRM routes (real roads)
def osrm(a, b, via=None):
    pts = [a] + ([via] if via else []) + [b]
    u = 'https://router.project-osrm.org/route/v1/driving/' + ';'.join(f'{p[0]},{p[1]}' for p in pts) + '?overview=full&geometries=geojson'
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))['routes'][0]
    return dict(coords=[[round(c[0], 6), round(c[1], 6)] for c in r['geometry']['coordinates']], km=round(r['distance'] / 1000, 1), min=round(r['duration'] / 60))
geo['routes'] = {}
# The ORR is 1.4 km east of the site (Kollur interchange). Snapping straight onto the ORR carriageway makes OSRM detour 16 km to a
# ramp, so the "to ORR" leg ends on the local road beside the interchange (point picked from 7 candidates: 1.6 km, 3 min, 0.35 km
# from the ORR), and every long route is forced through it: site -> entry -> destination. fix_routes.py then removes the via spur.
ENTRY_Q = (78.259572, 17.433359)
geo['routes']['to_orr'] = osrm(SITE, ENTRY_Q); time.sleep(1)
entry = geo['routes']['to_orr']['coords'][-1]; geo['orr_entry'] = entry
for name, b in [('fd', PLACES['FinancialDistrict']), ('gachibowli', PLACES['Gachibowli']), ('airport', PLACES['RGIA'])]:
    geo['routes'][name + '_full'] = osrm(SITE, b, via=entry); time.sleep(1)
    print(name, geo['routes'][name + '_full']['km'], 'km', geo['routes'][name + '_full']['min'], 'min free-flow')
json.dump(geo, open('remotion/src/geo.json', 'w'))
print('wrote remotion/src/geo.json')

