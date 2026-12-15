"""Clip library for the BRIDL360 launch film: every usable clip with its ID, source, in-point, and scores.
IDs: SW = Sage by Raghava walkthrough (developer CGI film, ref/big1.mp4 = 480p sheet time + 1.0 s)
     SU = Sage by Raghava construction update (real drone/ground, ref/big2.mp4)
     VB = Silpa's RV Vibhuman brochure (renders and photos, img/)
     BR = BRIDL360 brand device (built here)
Scores (0-10): story, emotion, brand, project, cinematic, technical, editability, compliance.
Weighted: story 25 % · emotion 20 % · brand 20 % · cinematic 15 % · technical 10 % · edit 5 % · project 3 % · compliance 2 %.
"""
B1, B2 = 'ref/big1.mp4', 'ref/big2.mp4'
W = dict(story=.25, emo=.20, brand=.20, cine=.15, tech=.10, edit=.05, proj=.03, comp=.02)

# id: (source, in s or image crop, type, class, what it shows, scores story, emo, brand, proj, cine, tech, edit, comp)
CLIPS = {
 'SW-SUNRISE':  (B1, 5.6,  'CGI', 'HERO / LOCATION', 'sunrise over the 169-villa estate, sun in frame, slow drone push', (8, 9, 7, 8, 9, 7, 9, 8)),
 'SW-ARRIVAL':  (B1, 12.4, 'CGI', 'SUPPORTING', 'arrival boulevard: long lateral truck past the frontage, a sports car', (7, 7, 6, 8, 8, 7, 8, 8)),
 'SW-VILLAROW': (B1, 23.6, 'CGI', 'SUPPORTING', 'low-angle villa row, timber facades, car in the driveway', (7, 7, 6, 8, 8, 7, 8, 8)),
 'SW-WALK':     (B1, 46.0, 'CGI', 'HUMAN', 'garden walkway, sculpture court, residents walking', (7, 7, 6, 7, 8, 7, 8, 8)),
 'SW-PICKLE':   (B1, 53.0, 'CGI', 'DETAIL', 'top-down pickleball court framed by tree canopy', (6, 6, 6, 6, 9, 8, 9, 8)),
 'SW-REVEAL':   (B1, 75.5, 'CGI', 'HERO', 'aerial crane-down onto a villa corner: terraces, balconies, driveway', (9, 8, 7, 9, 9, 7, 8, 8)),
 'SW-FACADE':   (B1, 79.1, 'CGI', 'SUPPORTING', 'villa elevation: timber fins, glass balconies, cars in the bays', (8, 8, 7, 9, 9, 7, 8, 8)),
 'SW-FINS':     (B1, 82.0, 'CGI', 'CONNECTOR', 'camera passes through vertical timber fins (texture / wipe)', (7, 7, 8, 6, 9, 7, 9, 8)),
 'SW-DOOR':     (B1, 83.6, 'CGI', 'DETAIL / BRAND', 'teak front door with a digital lock: the logo-on-wood moment', (8, 8, 9, 7, 9, 7, 9, 8)),
 'SW-COURTPOOL': (B1, 86.6, 'CGI', 'EMOTIONAL PEAK', 'private pool courtyard under a timber soffit, couple on the deck', (9, 9, 7, 10, 9, 7, 8, 7)),
 'SW-LAPPOOL':  (B1, 91.5, 'CGI', 'HERO', 'symmetrical one-point lap pool to the glazed facade, resident at the end', (9, 9, 7, 10, 10, 7, 8, 7)),
 'SW-COUPLE':   (B1, 94.7, 'CGI', 'HUMAN / EMOTIONAL PEAK', 'couple embracing at the glass slider, sheer curtain foreground', (8, 9, 7, 7, 9, 7, 8, 8)),
 'SW-BALCONY':  (B1, 97.4, 'CGI', 'HUMAN', 'family on the curved balcony at golden hour', (8, 9, 7, 8, 8, 7, 8, 8)),
 'SW-CLUBDUSK': (B1, 104.0, 'CGI', 'HERO / CLOSING', 'the white ribbon clubhouse at blue hour, LED edge lines, slow orbit', (8, 9, 7, 8, 10, 7, 9, 8)),
 'SW-LOBBY':    (B1, 108.7, 'CGI', 'SUPPORTING', 'double-height lobby, sculptural reception, a guest', (7, 7, 6, 7, 8, 7, 8, 8)),
 'SW-BANQUET':  (B1, 112.3, 'CGI', 'DETAIL', 'banquet hall, wave-form timber ceiling (texture)', (6, 6, 6, 6, 8, 7, 7, 8)),
 'SW-YOGA':     (B1, 138.1, 'CGI', 'HUMAN', 'yoga hall at dusk, curved glazing, practitioners', (7, 8, 6, 7, 8, 7, 8, 8)),
 'SW-NIGHTPOOL': (B1, 149.2, 'CGI', 'SUPPORTING', 'clubhouse pool at night, loungers, lit trees', (7, 8, 6, 7, 8, 7, 8, 8)),
 'SW-AVENUE':   (B1, 156.5, 'CGI', 'CONNECTOR', 'one-point dusk avenue, headlights coming home', (8, 8, 7, 8, 9, 7, 9, 8)),
 'SW-NIGHTAERIAL': (B1, 160.3, 'CGI', 'HERO', 'descending night aerial over the cyan pool and lit landscape', (8, 9, 7, 8, 9, 7, 8, 8)),
 'SW-TWILIGHT': (B1, 169.5, 'CGI', 'CLOSING', 'twilight aerial: magenta sky band, the whole estate lit', (8, 9, 8, 8, 9, 6, 8, 8)),
 'SW-STONE':    (B1, 2.2,  'CGI', 'BRAND (texture)', 'dark stone of the entrance wall, right of the lettering', (6, 6, 8, 5, 8, 7, 9, 8)),
 'SU-LAKE':     (B2, 50.8, 'REAL', 'LOCATION', 'high real aerial: the site, the lake, the city skyline', (8, 7, 8, 7, 8, 7, 8, 10)),
 'SU-SLABS':    (B2, 52.15, 'REAL', 'HERO (proof)', 'real drone push over the completed villa slabs', (9, 7, 9, 8, 8, 7, 8, 10)),
 'SU-SHELLS':   (B2, 54.3, 'REAL', 'SUPPORTING (proof)', 'real ground wide: villa shells, tower crane, wide lens', (8, 6, 8, 7, 7, 7, 8, 10)),
 'SU-ROW':      (B2, 58.0, 'REAL', 'SUPPORTING (proof)', 'real ground: villa row, earth mounds', (7, 6, 8, 7, 7, 7, 8, 10)),
 'SU-EXCAV':    (B2, 61.0, 'REAL', 'DETAIL (proof)', 'real: villa shells and an excavator; concrete texture', (7, 6, 8, 7, 7, 7, 8, 10)),
 'SU-CLUBFRAME': (B2, 114.9, 'REAL', 'SUPPORTING (proof)', 'real top-down drone over the clubhouse slabs', (8, 6, 8, 7, 8, 7, 8, 10)),
 'SU-PULLOUT':  (B2, 117.55, 'REAL', 'HERO (proof)', 'real high aerial pull-out: the whole grid and the city', (9, 8, 9, 8, 8, 7, 9, 10)),
 'SU-WIDE':     (B2, 120.5, 'REAL', 'LOCATION', 'real wide aerial of the site and its boundary', (8, 7, 8, 7, 8, 7, 8, 10)),
 'SU-DUSK':     (B2, 124.3, 'REAL', 'CONNECTOR', 'real dusk on site: transit mixer, villa silhouettes', (7, 8, 8, 6, 8, 6, 8, 10)),
 'SU-SUNSET':   (B2, 128.8, 'REAL', 'EMOTIONAL PEAK (proof)', 'real sunset aerial over the villa shells, sun in frame', (9, 9, 9, 7, 9, 7, 8, 10)),
 'VB-DAY':      ('img/vib_day.jpg', (0, 300, 1466, 825), 'CGI', 'HERO', 'Vibhuman day elevation, palms, entry arch', (8, 7, 7, 9, 8, 8, 7, 8)),
 'VB-NIGHT':    ('img/vib_night.jpg', None, 'CGI', 'HERO / CLOSING', 'Vibhuman at blue hour: towers lit, vertical gardens', (8, 8, 7, 9, 9, 8, 7, 8)),
 'VB-GARDENS':  ('img/vib_night_wide.jpg', (1240, 100, 944, 531), 'CGI', 'DETAIL', 'hanging gardens on every floor, lit at dusk', (9, 8, 7, 10, 9, 7, 7, 8)),
 'VB-DRIVE':    ('img/vib_drive.jpg', (0, 200, 1471, 827), 'CGI', 'SUPPORTING', 'golden-hour cobbled drive, sculpture wall, grass strips', (7, 8, 6, 8, 9, 8, 7, 8)),
 'VB-SKETCH':   ('img/vib_sketch.jpg', None, 'CGI line art', 'BRAND / CONNECTOR', 'the architect line drawing of the elevation', (9, 7, 9, 7, 8, 9, 9, 9)),
 'VB-PLAN':     ('img/vib_masterplan.jpg', None, 'CGI plan', 'DETAIL', 'top-down master plan render (site plan)', (7, 6, 8, 7, 7, 7, 8, 9)),
 'VB-LEAVES':   ('img/vib_leaves.jpg', None, 'graphic', 'DETAIL', 'dense monstera leaves (brochure green)', (6, 7, 6, 7, 8, 8, 9, 8)),
 'VB-SMART':    ('img/vib_smart.jpg', None, 'stock photo', 'DETAIL', 'a finger touching a smart speaker', (7, 6, 7, 7, 8, 8, 8, 6)),
 'VB-BRIDGE':   ('img/hyd_bridge.jpg', None, 'photo', 'LOCATION', 'Durgam Cheruvu cable bridge, Hyderabad', (7, 7, 7, 5, 8, 8, 7, 7)),
 'VB-COUPLE':   ('img/vib_couple.jpg', (0, 70, 881, 496), 'stock photo', 'HUMAN', 'couple lying on a lawn under a frangipani', (7, 8, 6, 5, 8, 6, 7, 6)),
 'BR-STAMP':    (None, None, 'graphic', 'BRAND', 'the BRIDL360 mark + name embossed on six textures (one per 3-6 frames)', (9, 7, 10, 5, 9, 9, 10, 10)),
 'BR-WOODLOGO': (B1, 83.6, 'graphic on CGI', 'BRAND', 'the BRIDL360 mark backlit on the teak door', (8, 8, 10, 6, 9, 8, 9, 9)),
 'BR-END':      (None, None, 'graphic', 'CLOSING', 'black end card in serif caps: BRIDL360, curated homes, phone, RERA', (9, 7, 10, 7, 8, 10, 10, 10)),
}

def score(c):
    s = dict(zip(['story', 'emo', 'brand', 'proj', 'cine', 'tech', 'edit', 'comp'], c[5]))
    return round(sum(W[k] * v for k, v in s.items()), 2)

if __name__ == '__main__':
    rows = sorted(CLIPS.items(), key=lambda kv: -score(kv[1]))
    for k, c in rows: print(f'{k:15s} {score(c):5.2f}  {c[3]:22s} {c[4]}')
