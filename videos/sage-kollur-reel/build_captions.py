"""Sage Kollur reel: captions.json (9 Dec 2026), the user's MAP-CAPTION spec.
Timing = the cleaned voice's word stamps (words_clean.json, faster-whisper large-v3-turbo, two prompted passes).
Spelling = the user's Tenglish script; numbers are written as numerals with their unit kept together ("₹9 Cr", "10 min").
Spoken differences kept honest: the voice says "twenty point eight acres" (caption 20.8 acres; the stat card shows the developer's
20.86) and does not say "matrame".
Roles: big = gold 100 px (places, times, numbers, project, CTA word); normal = white 72 px; small = white 44 px (fillers).
Each unit: (text, role, first word index, last word index) into words_clean.json.
python3 build_captions.py -> remotion/src/captions.json"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
W = json.load(open('words_clean.json'))['words']
B, N, S = 'big', 'normal', 'small'
PH = [  # (lines: [[units...], [units...]], english sub-line)
    ([[('₹9 Cr', B, 0, 1), ('tho', S, 2, 2)], [('Kokapet', B, 3, 3), ('lo', S, 4, 4)]], 'With ₹9 crore in Kokapet'),
    ([[('oka', N, 5, 5), ('flat', N, 6, 6), ('konochu.', N, 7, 7)]], 'you can buy a flat.'),
    ([[('Leda', N, 8, 8), ('Kollur', B, 9, 9), ('lo', S, 10, 10)]], 'Or in Kollur,'),
    ([[('private pool', B, 11, 12), ('unna', S, 13, 13)], [('villa.', N, 14, 14)]], 'a villa with a private pool.'),
    ([[('Edi', N, 15, 15), ('better?', N, 16, 16)], [('Chuddam.', N, 17, 17)]], "Which is better? Let's see."),
    ([[('Kollur', N, 18, 18), ('Hyderabad', N, 19, 19)], [('West', B, 20, 20), ('lo', S, 21, 21), ('undi.', S, 22, 22)]], 'Kollur is in Hyderabad West.'),
    ([[('Ikkadi', N, 23, 23), ('nunchi', S, 24, 24), ('ORR', B, 25, 25)], [('just', S, 26, 26), ('10 min.', B, 27, 28)]], 'From here, the ORR is just 10 minutes.'),
    ([[('akkada', N, 29, 29), ('nunchi', S, 30, 30)], [('Financial District,', B, 31, 32)]], 'From there, Financial District'),
    ([[('Gachibowli', N, 33, 33)], [('25 min', B, 34, 36), ('lo.', S, 37, 37)]], 'and Gachibowli in 25 minutes.'),
    ([[('Pakkane', N, 38, 38), ('Tellapur,', B, 39, 39)], [('Narsingi', B, 40, 40), ('unnayi,', S, 41, 41)]], 'Tellapur and Narsingi are right next door,'),
    ([[('kabatti', S, 42, 42)], [('international schools,', N, 43, 44)]], 'so international schools,'),
    ([[('hospitals,', N, 45, 45)], [('universities', N, 46, 46)]], 'hospitals, universities,'),
    ([[('anni', N, 47, 47), ('mee', N, 48, 48), ('intiki', N, 49, 49)], [('daggarane.', N, 50, 50)]], 'all close to your home.'),
    ([[('Inka', N, 51, 51), ('ORR', N, 52, 52), ('tho', S, 53, 53)], [('airport', B, 54, 54), ('ki', S, 55, 55)]], 'And via the ORR, the airport:'),
    ([[('direct', N, 56, 56)], [('connectivity.', N, 57, 57)]], 'direct connectivity.'),
    ([[('Sage by Raghava', B, 58, 60)], [('chudandi.', S, 61, 61)]], 'Look at Sage by Raghava.'),
    ([[('20.8 acres', B, 62, 65), ('lo', S, 66, 66)]], 'On 20.8 acres,'),
    ([[('169 villas.', B, 67, 70)]], '169 villas.'),
    ([[('Prathi', N, 71, 71), ('villa', N, 72, 72)], [('moodu floors,', B, 73, 74)]], 'Every villa: 3 floors,'),
    ([[('4 bedrooms,', B, 75, 76)]], '4 bedrooms,'),
    ([[('335–400 sq yd', B, 77, 84)], [('land.', S, 85, 85)]], 'and 335–400 sq yd of land.'),
    ([[('Prathi', N, 86, 86), ('intiki', N, 87, 87)], [('own', N, 88, 88), ('swimming pool.', B, 89, 90)]], 'Every home has its own swimming pool.'),
    ([[('Inka', N, 91, 91), ('40 ft', B, 92, 93), ('roads,', N, 94, 94)]], 'Plus 40 ft roads'),
    ([[('pedda', N, 95, 95), ('clubhouse.', B, 96, 96)]], 'and a big clubhouse.'),
    ([[('Ee', S, 97, 97), ('villa', N, 98, 98), ('price,', N, 99, 99)], [('plans', N, 100, 100), ('chudali', N, 101, 101), ('ante,', S, 102, 102)]], "To see this villa's price and plans,"),
    ([[('POOL', B, 103, 103), ('ani', S, 104, 104)], [('comment', N, 105, 105), ('cheyandi.', N, 106, 106)]], 'comment POOL.'),
    ([[('Details', N, 107, 107), ('DM', N, 108, 108)], [('lo', S, 109, 109), ('pampistam.', N, 110, 110)]], "We'll send the details by DM."),
]
words, phrases = [], []
for pi, (lines, en) in enumerate(PH):
    for li, units in enumerate(lines):
        for text, role, a, b in units:
            words.append(dict(word=text, start=round(W[a]['start'], 3), end=round(W[b]['end'], 3), role=role, line=li, phrase=pi))
    ps = [w for w in words if w['phrase'] == pi]
    phrases.append(dict(id=pi, start=ps[0]['start'], end=ps[-1]['end'], en=en))
# phrase ends: hold until the next phrase starts unless the pause is > 0.8 s (then fade out 4 f after the last word)
for i, p in enumerate(phrases):
    nxt = phrases[i + 1]['start'] if i + 1 < len(phrases) else p['end'] + 2.0
    p['hold'] = round(nxt if nxt - p['end'] <= .8 else p['end'] + .35, 3)
gold = sum(len(w['word'].split()) for w in words if w['role'] == 'big'); allw = sum(len(w['word'].split()) for w in words)
print(f'{len(words)} units, {len(phrases)} phrases, gold words {gold}/{allw} ({100 * gold / allw:.0f} %)')
json.dump(dict(words=words, phrases=phrases, slogans=[dict(text='₹9 CR: FLAT OR POOL VILLA?', start=0.0, end=8.36),
                                                      dict(text='COMMENT POOL', start=48.50, end=55.0)]), open('remotion/src/captions.json', 'w'), indent=1)
