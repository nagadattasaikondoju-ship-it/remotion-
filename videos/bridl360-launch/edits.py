"""Edit decision lists for the three BRIDL360 launch films, on the reference's own cut points (Homeland Infinia teaser).
Reference cut grid (s): .10 .63 .80 1.90 2.07 2.27 2.43 3.43 4.47 4.63 5.00 5.37 5.93 6.33 6.53 7.10 7.33 8.07 8.67 9.23 10.03
  11.50 11.63 13.33 14.10 14.80 15.10(colour) 15.47 16.60-17.60(logo stamps) 17.60 18.83 20.77 21.63 22.40 23.07 23.67 24.60 25.90
  28.00 ~29.85(black) 30.3(end card).
Music: the reference's own track with its voiceover removed (demucs htdemucs, out/music_ref_novox.wav).
  MASTER (62.78 s): music 0-24.12 | 8.98-24.12 | 8.98-24.12 | 24.12-32.50 (24.12 -> 8.98 is the most similar point in the track,
  0.90 chroma+MFCC match), so film = ref + 15.14 in part 2 and + 30.28 in parts 3-4.
  CUT30 (32.5 s): the reference, cut for cut.   CUT15 (15.93 s): music 16.60-32.50, film = ref - 16.60.
Shot: (t0, t1, clip, opts). Clip ids are in clips.py; specials: BLACK, FLASH, STAMP, SPLIT, END.
opts: g grade (bw / col / real), z (z0, z1), f focus (x0, y0, x1, y1), tin in-point override, sp speed, crop, blur_y,
      tex (STAMP texture clip), mode (engrave / ink / glass / light), sketch (double exposure), fade_out (t).
"""
BW = 'bw'

PART1 = [   # 0 - 17.60: the black-and-white search, colour on the city, BRIDL360 on six textures (film = reference time)
    (0.00, 0.10, 'BLACK', {}),
    (0.10, 0.63, 'VB-TOWER', dict(g=BW, z=(1.0, 1.28), f=(.5, .7, .5, .3), blur_y=14)),
    (0.63, 0.80, 'SW-CLUBDUSK', dict(g=BW, tin=104.4, z=(1.7, 1.75), f=(.42, .35, .42, .35))),
    (0.80, 1.90, 'SU-SLABS', dict(g=BW, z=(1.0, 1.06))),
    (1.90, 2.07, 'STAMP', dict(g=BW, tex='SU-EXCAV', z=(2.4, 2.45), f=(.3, .6, .3, .6), mode='engrave')),
    (2.07, 2.27, 'STAMP', dict(g=BW, tex='PAPER', mode='ink')),
    (2.27, 2.43, 'STAMP', dict(g=BW, tex='SW-COUPLE', z=(2.8, 2.85), f=(.1, .45, .1, .45), mode='engrave')),
    (2.43, 3.43, 'VB-SKETCH', dict(g=BW, inv=1, z=(1.06, 1.12), f=(.5, .55, .52, .55))),
    (3.43, 4.47, 'VB-SKETCH', dict(g=BW, inv=1, z=(1.75, 1.85), f=(.28, .45, .3, .45))),
    (4.47, 4.63, 'VB-PLAN', dict(g=BW, z=(1.4, 1.42), f=(.5, .45, .5, .45))),
    (4.63, 5.00, 'VB-SKETCH', dict(g=BW, inv=1, z=(1.55, 1.6), f=(.76, .45, .76, .45))),
    (5.00, 5.37, 'VB-SKETCH', dict(g=BW, inv=1, z=(2.4, 2.5), f=(.56, .62, .56, .6))),
    (5.37, 5.93, 'VB-PLAN', dict(g=BW, z=(2.4, 2.55), f=(.45, .32, .45, .34))),
    (5.93, 6.33, 'VB-LEAVES', dict(g=BW, z=(1.1, 1.14))),
    (6.33, 6.53, 'SW-CLUBDUSK', dict(g=BW, tin=105.2, z=(1.35, 1.37), f=(.62, .4, .62, .4))),
    (6.53, 7.10, 'VB-NIGHTTOWER', dict(g=BW, z=(1.0, 1.08), f=(.5, .8, .5, .5))),
    (7.10, 7.33, 'SW-PICKLE', dict(g=BW)),
    (7.33, 8.07, 'VB-SMART', dict(g=BW, z=(1.25, 1.35), f=(.4, .42, .42, .42))),
    (8.07, 8.67, 'SW-WALK', dict(g=BW)),
    (8.67, 9.23, 'VB-GARDENS', dict(g=BW, z=(1.0, 1.06))),
    (9.23, 10.03, 'SW-AVENUE', dict(g=BW)),
    (10.03, 11.50, 'SU-PULLOUT', dict(g=BW)),
    (11.50, 11.63, 'FLASH', {}),
    (11.63, 13.33, 'SU-SHELLS', dict(g=BW, sketch=True)),
    (13.33, 14.10, 'SW-LOBBY', dict(g=BW)),
    (14.10, 14.80, 'SW-YOGA', dict(g=BW)),
    (14.80, 15.10, 'SU-LAKE', dict(g=BW)),
    (15.10, 15.47, 'SU-LAKE', dict(g='real', tin=51.1)),
    (15.47, 16.60, 'VB-BRIDGE', dict(g='col', z=(1.0, 1.08))),
    (16.60, 16.77, 'STAMP', dict(g='col', tex='SW-STONE', z=(3.0, 3.02), f=(.81, .5, .81, .5), mode='engrave')),
    (16.77, 17.00, 'STAMP', dict(g='col', tex='SW-LOBBY', blur=14, mode='glass')),
    (17.00, 17.10, 'STAMP', dict(g='col', tex='PAPER', mode='ink')),
    (17.10, 17.33, 'STAMP', dict(g='col', tex='BLUE', mode='light')),
    (17.33, 17.50, 'STAMP', dict(g='col', tex='SW-BANQUET', blur=10, mode='glass')),
    (17.50, 17.60, 'STAMP', dict(g='col', tex='SU-EXCAV', z=(2.0, 2.0), f=(.35, .6, .35, .6), mode='engrave')),
]
TEXT1 = [
    (2.55, 5.30, 'hero', dict(a='Great', b='homes', c="aren't found in a", d='single search.')),
    (6.45, 9.15, 'pair', dict(a="They're found by someone", b='who sees every side.')),
    (10.25, 11.45, 'lt', dict(a='BRIDL', b='360', c='Real-estate advisory  ·  Hyderabad')),
    (11.75, 13.25, 'pair', dict(a='From the first sketch', b='to the final signature.')),
    (15.18, 16.55, 'serif', dict(a="Hyderabad's finest addresses,", b='curated.')),
]

MASTER = PART1 + [
    (17.60, 18.83, 'SW-SUNRISE', dict(g='col', z=(1.12, 1.16), f=(.5, .32, .5, .32))),
    (18.83, 20.77, 'VB-DAY', dict(g='col', z=(1.0, 1.07), f=(.5, .62, .5, .4))),
    (20.77, 21.63, 'VB-GARDENS', dict(g='col', z=(1.02, 1.07))),
    (21.63, 22.40, 'VB-DRIVE', dict(g='col', z=(1.0, 1.05))),
    (22.40, 23.07, 'VB-SMART', dict(g='col', z=(1.2, 1.26), f=(.42, .42, .44, .42))),
    (23.07, 24.12, 'VB-NIGHT', dict(g='col', z=(1.0, 1.05))),
    # part 2 (music 8.98-24.12): the real site, then Sage by Raghava
    (24.12, 24.37, 'SU-DUSK', dict(g='real')),
    (24.37, 25.17, 'SU-EXCAV', dict(g='real')),
    (25.17, 26.64, 'SU-PULLOUT', dict(g='real')),
    (26.64, 26.77, 'FLASH', {}),
    (26.77, 28.47, 'SU-SLABS', dict(g='real')),
    (28.47, 29.24, 'SU-ROW', dict(g='real')),
    (29.24, 29.94, 'SU-CLUBFRAME', dict(g='real')),
    (29.94, 31.74, 'SU-SUNSET', dict(g='real', z=(1.0, 1.05))),
    (31.74, 31.91, 'STAMP', dict(g='col', tex='SW-DOOR', z=(1.6, 1.62), f=(.3, .5, .3, .5), mode='engrave')),
    (31.91, 32.14, 'STAMP', dict(g='col', tex='SW-LAPPOOL', z=(2.0, 2.02), f=(.5, .85, .5, .85), mode='glass')),
    (32.14, 32.24, 'STAMP', dict(g='col', tex='SW-STONE', z=(3.0, 3.02), f=(.81, .5, .81, .5), mode='engrave')),
    (32.24, 32.47, 'STAMP', dict(g='col', tex='SW-FINS', z=(1.4, 1.42), mode='engrave')),
    (32.47, 32.64, 'STAMP', dict(g='col', tex='SW-NIGHTPOOL', blur=12, mode='glass')),
    (32.64, 32.74, 'STAMP', dict(g='col', tex='PAPER', mode='ink')),
    (32.74, 33.97, 'SW-SUNRISE', dict(g='col', tin=7.4, z=(1.0, 1.04))),
    (33.97, 35.91, 'SW-REVEAL', dict(g='col')),
    (35.91, 36.77, 'SW-ARRIVAL', dict(g='col')),
    (36.77, 37.54, 'SW-COURTPOOL', dict(g='col')),
    (37.54, 38.21, 'SW-LAPPOOL', dict(g='col')),
    (38.21, 38.81, 'BR-WOODLOGO', dict(g='col')),
    (38.81, 39.26, 'SW-FACADE', dict(g='col')),
    # part 3 (music 8.98-24.12 again): the lives, the two addresses, one guide
    (39.26, 39.51, 'SW-FINS', dict(g='col', tin=82.3)),
    (39.51, 40.31, 'SW-CLUBDUSK', dict(g='col', tin=103.6)),
    (40.31, 41.78, 'SW-YOGA', dict(g='col')),
    (41.78, 41.91, 'FLASH', {}),
    (41.91, 43.61, 'SW-COUPLE', dict(g='col')),
    (43.61, 44.38, 'SW-BALCONY', dict(g='col')),
    (44.38, 45.08, 'VB-COUPLE', dict(g='col', z=(1.0, 1.05))),
    (45.08, 45.75, 'SW-NIGHTPOOL', dict(g='col')),
    (45.75, 46.88, 'SPLIT', dict(g='col')),
    (46.88, 47.05, 'STAMP', dict(g='col', tex='VB-LEAVES', mode='light')),
    (47.05, 47.28, 'STAMP', dict(g='col', tex='SW-DOOR', z=(1.6, 1.6), f=(.3, .5, .3, .5), mode='engrave')),
    (47.28, 47.38, 'STAMP', dict(g='col', tex='PAPER', mode='ink')),
    (47.38, 47.61, 'STAMP', dict(g='col', tex='BLUE', mode='light')),
    (47.61, 47.78, 'STAMP', dict(g='col', tex='VB-GARDENS', blur=10, mode='glass')),
    (47.78, 47.88, 'STAMP', dict(g='col', tex='SW-STONE', z=(3.0, 3.02), f=(.81, .5, .81, .5), mode='engrave')),
    (47.88, 49.11, 'SW-TWILIGHT', dict(g='col', z=(1.1, 1.14), f=(.5, .3, .5, .3))),
    (49.11, 51.05, 'VB-NIGHTWIDE', dict(g='col', z=(1.0, 1.06))),
    (51.05, 51.91, 'VB-DRIVE', dict(g='col', z=(1.15, 1.2), f=(.6, .55, .62, .55))),
    (51.91, 52.68, 'SW-AVENUE', dict(g='col')),
    (52.68, 53.35, 'SW-NIGHTAERIAL', dict(g='col')),
    (53.35, 53.95, 'BR-WOODLOGO', dict(g='col', tin=83.9)),
    (53.95, 54.88, 'SW-LAPPOOL', dict(g='col', tin=92.3)),
    # part 4 (music 24.12-32.50): the hero and the card
    (54.88, 56.18, 'SW-FACADE', dict(g='col', tin=79.6)),
    (56.18, 58.28, 'SW-CLUBDUSK', dict(g='col', z=(1.0, 1.08))),
    (58.28, 60.13, 'SW-TWILIGHT', dict(g='col', z=(1.0, 1.06), fade_out=59.55)),
    (60.13, 60.58, 'BLACK', {}),
    (60.58, 62.78, 'END', {}),
]
TEXT_MASTER = TEXT1 + [
    (18.90, 24.05, 'block', dict(name="SILPA'S RV VIBHUMAN", subs=[(18.83, 'KONDAPUR, HYDERABAD'), (20.77, 'IGBC-REGISTERED  ·  60% OF HOMES FACE OPEN GREENS'),
                                                                 (21.63, '2 & 3 BHK  ·  1,314 – 1,863 SQ FT'), (22.40, 'SELECTIVE SMART-HOME AUTOMATION'),
                                                                 (23.07, 'TS RERA  P02400004756')])),
    (25.25, 26.60, 'lt', dict(a='REAL', b=' PROGRESS', c='Sage by Raghava, Kollur  ·  actual site footage, 2026')),
    (26.85, 28.40, 'pair', dict(a='All 169 villas: ground + 2 floor', b='slabs complete.', note='As on 9 May 2026, per the developer\'s update')),
    (29.30, 31.65, 'pair', dict(a='Renders show the promise.', b='We check the progress.')),
    (34.00, 39.20, 'block', dict(name='SAGE BY RAGHAVA', subs=[(33.97, 'KOLLUR, HYDERABAD'), (35.91, '169 VILLAS  ·  20.86 ACRES'),
                                                             (36.77, 'A PRIVATE POOL IN EVERY VILLA'), (37.54, '4 BHK  ·  G+2 VILLAS'),
                                                             (38.21, 'CURATED BY BRIDL360'), (38.81, 'TS RERA  P01100008686')])),
    (40.35, 41.72, 'pair', dict(a='Some lives want the city', b='at their door.')),
    (41.95, 43.55, 'pair', dict(a='Some want the world', b='to wait outside.')),
    (43.65, 45.70, 'pair', dict(a='Both deserve', b='certainty.')),
    (45.80, 46.86, 'center', dict(a='Two addresses.')),
    (47.92, 49.06, 'center', dict(a='One trusted guide.')),
    (49.15, 51.86, 'block', dict(name="SILPA'S RV VIBHUMAN", subs=[(49.11, 'THE CITY, IN GREEN  ·  KONDAPUR')])),
    (51.95, 53.30, 'block', dict(name='SAGE BY RAGHAVA', subs=[(51.91, 'THE PRIVATE ESTATE  ·  KOLLUR')])),
    (53.98, 54.85, 'block', dict(name='BRIDL360', subs=[(53.95, 'CURATED HOMES  ·  HYDERABAD')])),
    (55.00, 59.40, 'tagline', dict(a='See every side.', b='Choose with certainty.')),
]

CUT30 = PART1 + [
    (17.60, 18.83, 'SW-SUNRISE', dict(g='col', z=(1.12, 1.16), f=(.5, .32, .5, .32))),
    (18.83, 20.77, 'VB-DAY', dict(g='col', z=(1.0, 1.07), f=(.5, .62, .5, .4))),
    (20.77, 21.63, 'VB-GARDENS', dict(g='col', z=(1.02, 1.07))),
    (21.63, 22.40, 'VB-NIGHT', dict(g='col', z=(1.0, 1.04))),
    (22.40, 23.07, 'SW-REVEAL', dict(g='col', tin=76.3)),
    (23.07, 23.67, 'BR-WOODLOGO', dict(g='col')),
    (23.67, 24.60, 'SW-COURTPOOL', dict(g='col')),
    (24.60, 25.90, 'SW-LAPPOOL', dict(g='col')),
    (25.90, 28.00, 'SW-CLUBDUSK', dict(g='col', z=(1.0, 1.08))),
    (28.00, 29.85, 'SW-TWILIGHT', dict(g='col', z=(1.0, 1.06), fade_out=29.30)),
    (29.85, 30.30, 'BLACK', {}),
    (30.30, 32.53, 'END', {}),
]
TEXT30 = TEXT1 + [
    (18.90, 22.37, 'block', dict(name="SILPA'S RV VIBHUMAN", subs=[(18.83, 'KONDAPUR, HYDERABAD'), (20.77, 'IGBC-REGISTERED GREEN HOMES'), (21.63, 'TS RERA  P02400004756')])),
    (22.45, 26.00, 'block', dict(name='SAGE BY RAGHAVA', subs=[(22.40, 'KOLLUR, HYDERABAD'), (23.07, 'CURATED BY BRIDL360'), (23.67, 'A PRIVATE POOL IN EVERY VILLA'),
                                                             (24.60, '169 VILLAS  ·  20.86 ACRES  ·  TS RERA P01100008686')])),
    (26.05, 29.10, 'tagline', dict(a='See every side.', b='Choose with certainty.')),
]

def shift(lst, d): return [(a + d, b + d, c, o) for a, b, c, o in lst]
CUT15 = shift([s for s in PART1 if s[0] >= 16.60], -16.60) + [
    (1.00, 2.23, 'SW-SUNRISE', dict(g='col', z=(1.12, 1.16), f=(.5, .32, .5, .32))),
    (2.23, 4.17, 'VB-DAY', dict(g='col', z=(1.0, 1.07), f=(.5, .62, .5, .4))),
    (4.17, 5.03, 'VB-GARDENS', dict(g='col', z=(1.02, 1.07))),
    (5.03, 5.80, 'SW-REVEAL', dict(g='col', tin=76.3)),
    (5.80, 6.47, 'BR-WOODLOGO', dict(g='col')),
    (6.47, 7.40, 'SW-COURTPOOL', dict(g='col')),
    (7.40, 8.70, 'SW-LAPPOOL', dict(g='col')),
    (8.70, 10.80, 'SW-CLUBDUSK', dict(g='col', z=(1.0, 1.08))),
    (10.80, 12.65, 'SW-TWILIGHT', dict(g='col', z=(1.0, 1.06), fade_out=12.10)),
    (12.65, 13.10, 'BLACK', {}),
    (13.10, 15.93, 'END', {}),
]
TEXT15 = [
    (1.05, 2.20, 'serif', dict(a="Hyderabad's finest addresses,", b='curated.')),
    (2.28, 5.00, 'block', dict(name="SILPA'S RV VIBHUMAN", subs=[(2.23, 'KONDAPUR  ·  2 & 3 BHK'), (4.17, 'IGBC-REGISTERED GREEN HOMES')])),
    (5.08, 8.65, 'block', dict(name='SAGE BY RAGHAVA', subs=[(5.03, 'KOLLUR  ·  4 BHK VILLAS'), (5.80, 'CURATED BY BRIDL360'), (6.47, 'A PRIVATE POOL IN EVERY VILLA')])),
    (8.85, 12.00, 'tagline', dict(a='See every side.', b='Choose with certainty.')),
]

EDITS = {
    'master': dict(shots=MASTER, text=TEXT_MASTER, dur=62.78, music=[(0.0, 24.12, 0.0), (8.98, 24.12, 24.12), (8.98, 24.12, 39.26), (24.12, 32.50, 54.40)],
                   name='BRIDL360_LaunchFilm_Master'),
    'cut30': dict(shots=CUT30, text=TEXT30, dur=32.53, music=[(0.0, 32.53, 0.0)], name='BRIDL360_LaunchFilm_30s'),
    'cut15': dict(shots=CUT15, text=TEXT15, dur=15.93, music=[(16.60, 32.53, 0.0)], name='BRIDL360_LaunchFilm_15s'),
}
