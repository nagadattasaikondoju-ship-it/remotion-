"""BRIDL360 launch film: the shared timeline (pass 1 picture, pass 2 graphics, audio). Seconds; 30 fps.
Big idea: "See every side." A thin ring draws itself quadrant by quadrant (LOCATION · APPROVALS · LIFESTYLE · FUTURE),
closes into 360°, and the BRIDL360 mark sweeps in. The two projects are two lives seen through that one judgement.
Sources:
  ref/big1.mp4  Sage by Raghava walkthrough (developer's CGI film, 1312x738 recording)   time = 480p sheet time + 1.0
  ref/big2.mp4  Sage by Raghava construction update, April/May 2026 (real drone + ground)
  img/vib_*.jpg Silpa's RV Vibhuman brochure renders/photos (pdfimages from the brochure the user supplied)
"""
FPS = 30
T_END = 75.0
B1, B2 = 'ref/big1.mp4', 'ref/big2.mp4'

# clip: start, end, kind, source, in-point (video s) or crop (img), speed, grade, zoom from, zoom to, focus (x0,y0)->(x1,y1), transition in, label
#   grade: bw | bwdim (bw at 45 %, behind the ring) | bw2c (bw turning to colour from 14.9 s) | green (Vibhuman) | warm (Sage CGI) | real (drone) | photo
#   trans: cut | fadein | dissolve | iris | flashin | slide
#   label: disclaimer shown bottom-right in pass 2: art = artistic impression, site = actual site footage, rep = representative image
CLIPS = [
    # ACT 1 - the search, in black and white
    (0.00, 2.70, 'vid', B2, 120.6, 1.0, 'bw', 1.00, 1.06, (.5, .5), (.5, .5), 'fadein', 'site'),        # real drone over the site and the city
    (2.70, 5.00, 'img', 'img/vib_sketch.jpg', None, 1, 'bw', 1.02, 1.10, (.5, .55), (.52, .5), 'dissolve', 'art'),   # the architect's line drawing
    (5.00, 7.00, 'vid', B1, 24.0, 0.8, 'bw', 1.00, 1.05, (.5, .5), (.5, .5), 'dissolve', 'art'),        # a row of villas
    (7.00, 9.10, 'img', 'img/vib_day2.jpg', (0, 120, 1465, 824), 1, 'bw', 1.00, 1.08, (.5, .6), (.5, .4), 'dissolve', 'art'),  # one elevation
    (9.10, 10.25, 'vid', B2, 50.8, 1.0, 'bwdim', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'site'),     # LOCATION: the site, the lake, the city
    (10.25, 11.40, 'img', 'img/vib_night.jpg', None, 1, 'bwdim', 1.02, 1.08, (.5, .5), (.5, .5), 'cut', 'art'),  # APPROVALS
    (11.40, 12.55, 'vid', B1, 91.6, 0.9, 'bwdim', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),      # LIFESTYLE: the lap pool
    (12.55, 13.70, 'vid', B2, 64.4, 1.0, 'bwdim', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'site'),     # FUTURE: real construction
    (13.70, 16.16, 'vid', B1, 160.3, 0.9, 'bw2c', 1.00, 1.06, (.5, .5), (.5, .5), 'cut', 'art'),      # the night aerial, colour arriving
    # ACT 2 - BRIDL360 (blue ground; the ring and the mark are drawn in pass 2)
    (16.16, 19.60, 'blue', None, None, 1, None, 1, 1, None, None, 'flashin', None),
    # ACT 3 - Silpa's RV Vibhuman: the city, in green
    (19.20, 21.55, 'img', 'img/vib_leaves.jpg', (0, 220, 1152, 648), 1, 'green', 1.00, 1.10, (.5, .5), (.5, .5), 'iris', 'rep'),
    (21.55, 23.51, 'img', 'img/vib_day.jpg', (0, 300, 1466, 825), 1, 'green', 1.00, 1.06, (.5, .7), (.5, .3), 'cut', 'art'),
    (23.51, 25.47, 'img', 'img/vib_night_wide.jpg', (1240, 100, 944, 531), 1, 'green', 1.00, 1.08, (.5, .6), (.5, .4), 'cut', 'art'),  # hanging gardens
    (25.47, 27.43, 'img', 'img/vib_drive.jpg', (0, 200, 1471, 827), 1, 'green', 1.00, 1.08, (.5, .55), (.55, .5), 'cut', 'art'),
    (27.43, 29.39, 'img', 'img/vib_smart.jpg', (0, 250, 1152, 648), 1, 'photo', 1.02, 1.10, (.45, .45), (.5, .45), 'cut', 'rep'),
    (29.39, 30.60, 'img', 'img/hyd_bridge.jpg', (0, 150, 2304, 1296), 1, 'photo', 1.00, 1.05, (.5, .5), (.55, .5), 'cut', 'rep'),
    (30.60, 31.75, 'img', 'img/vib_night.jpg', (0, 130, 1817, 1022), 1, 'green', 1.00, 1.05, (.5, .5), (.5, .5), 'cut', 'art'),
    # ACT 4 - Sage by Raghava: the private estate
    (31.35, 33.70, 'vid', B1, 6.2, 0.8, 'warm', 1.00, 1.05, (.5, .5), (.5, .5), 'iris', 'art'),       # sunrise aerial
    (33.70, 35.66, 'vid', B1, 75.6, 0.9, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),       # villa reveal
    (35.66, 37.62, 'vid', B1, 86.7, 0.9, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),       # private pool courtyard
    (37.62, 39.58, 'vid', B1, 91.6, 0.8, 'warm', 1.00, 1.05, (.5, .5), (.5, .5), 'cut', 'art'),       # the lap pool, symmetrical
    (39.58, 41.54, 'vid', B1, 104.2, 0.9, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),      # the clubhouse at dusk
    (41.54, 42.80, 'vid', B1, 149.3, 0.9, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),      # night pool
    (42.80, 43.60, 'vid', B1, 169.6, 0.9, 'warm', 1.00, 1.03, (.5, .5), (.5, .5), 'cut', 'art'),      # twilight
    # ACT 5 - two lives, one judgement (split screen built in pass 1)
    (43.60, 49.00, 'split', None, None, 1, None, 1, 1, None, None, 'slide', 'art'),
    # ACT 6 - proof: the real site
    (49.00, 51.50, 'vid', B2, 117.6, 1.0, 'real', 1.00, 1.04, (.5, .5), (.5, .5), 'dissolve', 'site'),
    (51.50, 53.35, 'vid', B2, 52.18, 1.0, 'real', 1.00, 1.03, (.5, .5), (.5, .5), 'cut', 'site'),
    (53.35, 56.50, 'vid', B2, 128.9, 1.0, 'real', 1.00, 1.05, (.5, .5), (.5, .5), 'cut', 'site'),
    # ACT 7 - home
    (56.50, 58.60, 'vid', B1, 94.8, 0.85, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'dissolve', 'art'),  # couple at the glass
    (58.60, 60.60, 'vid', B1, 97.5, 0.85, 'warm', 1.00, 1.04, (.5, .5), (.5, .5), 'cut', 'art'),      # family on the balcony
    (60.60, 62.40, 'img', 'img/vib_couple.jpg', (0, 70, 881, 496), 1, 'photo', 1.00, 1.06, (.5, .5), (.5, .45), 'cut', 'rep'),
    (62.40, 63.60, 'vid', B1, 156.6, 0.85, 'warm', 1.00, 1.03, (.5, .5), (.5, .5), 'cut', 'art'),     # dusk avenue, headlights home
    # ACT 8 - BRIDL360
    (63.00, T_END, 'blue', None, None, 1, None, 1, 1, None, None, 'dissolve', None),
]
SPLIT_L = ('img', 'img/vib_night.jpg', (300, 0, 1000, 1152))   # Vibhuman at blue hour, left half
SPLIT_R = ('vid', B1, 169.6, 0.8)                                  # Sage at twilight, right half

TRANS_DUR = {'fadein': 0.6, 'dissolve': 0.4, 'iris': 0.70, 'flashin': 0.0, 'slide': 0.6, 'cut': 0.0}
IRIS_R0 = 210            # the logo ring's radius (design px, 1920x1080) that the iris opens from

# voiceover: id, start (s). Words L03 are placed one per quadrant.
VO = [('L01', 0.70), ('L02', 4.55), ('L03a', 9.20), ('L03b', 10.35), ('L03c', 11.50), ('L03d', 12.65), ('L07', 13.55),
      ('L08', 16.55), ('L09', 20.05), ('L10', 25.15), ('L11', 32.00), ('L12', 36.25), ('L13', 44.70), ('L14', 49.80),
      ('L15', 57.05), ('L16', 64.90)]
VO_TEMPO = 0.92          # slower, weightier delivery (rubberband, pitch kept)

# music: "Rise Of The Early Dawn" (antonioraymond71, CC0, editing-videos library): 0-48.03 then 75.05-end
MUSIC = '../../.claude/skills/editing-videos/library/music/music-inspiring-orchestral.mp3'
MUSIC_EDIT = [(0.0, 48.03, 0.0), (75.05, 102.0, 48.03)]   # (src in, src out, film at)

# facts shown, one per shot (pass 2 'tags'): start, end, text. Every one is sourced in DOSSIER.md.
TAGS = [
    (22.05, 23.40, '2 & 3 BHK  ·  1,314 – 1,863 SQ FT'),
    (23.70, 25.35, 'IGBC-REGISTERED  ·  60% OF HOMES FACE OPEN GREENS'),
    (25.65, 27.30, '174 HOMES  ·  1.53 ACRES  ·  NO COMMON WALLS'),
    (27.60, 29.30, 'SELECTIVE SMART-HOME AUTOMATION'),
    (29.50, 30.55, 'FINANCIAL DISTRICT  ·  ORR  ·  ~10 MIN*'),
    (30.70, 31.40, 'TS RERA  P02400004756'),
    (33.90, 35.55, '169 VILLAS  ·  20.86 ACRES'),
    (35.85, 37.50, 'A PRIVATE POOL IN EVERY VILLA'),
    (37.80, 39.45, '4 BHK  ·  G+2  ·  335 – 400 SQ YD PLOTS'),
    (39.75, 41.45, 'THE CLUBHOUSE'),
    (41.70, 42.75, '~15 MIN TO NEOPOLIS*'),
    (42.85, 43.55, 'TS RERA  P01100008686'),
    (51.65, 53.25, 'ALL 169 VILLAS: GROUND + 2 FLOOR SLABS COMPLETE  ·  AS ON 9 MAY 2026'),
    (53.55, 56.30, 'TS RERA  P01100008686  ·  P02400004756'),
]
CHAPTERS = [  # start, end, number, kicker, name, place
    (19.85, 21.95, '01', 'THE CITY, IN GREEN', "Silpa's RV Vibhuman", 'KONDAPUR  ·  HYDERABAD'),
    (31.90, 33.85, '02', 'THE PRIVATE ESTATE', 'Sage by Raghava', 'KOLLUR  ·  HYDERABAD'),
]
QUAD = [(9.10, 'LOCATION'), (10.25, 'APPROVALS'), (11.40, 'LIFESTYLE'), (12.55, 'FUTURE')]   # each quadrant draws 1.15 s
RING_CLOSE = 13.70
LOGO1 = 16.16            # mark sweeps 16.20-17.40
LOGO2 = 63.60            # final ring 63.6-64.8, mark 64.0-65.2
ENDCARD = 68.80
