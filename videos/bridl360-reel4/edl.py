"""BRIDL360 reel 4 "This or That": the edit decision list and the spoken words (source seconds), shared by grade4.py, build.py
and make_audio.py. Words are exactly what is said (Whisper large-v3-turbo, cross-checked by ear and confirmed by the user on 8 Dec:
plot/flat line as in the script; "Commercial space lo rent vastai, so already flat unnavallu invest cheyyochu").
Pauses between a question and its answer are removed (jump cuts, hidden by a punch-in)."""
FOOT = '../bridl360-reels/footage/reel4 {}.MP4'

# clip, source in, source out: the graded range of each clip (covers all its segments)
CLIPS = [('1st', 1.92, 5.98), ('2nd', 2.55, 9.22), ('3rd', 3.12, 10.30), ('4th', 2.66, 9.06), ('MVI_1823', 4.74, 12.86),
         ('5th', 2.92, 8.46), ('6th', 3.46, 9.80)]

# beats: (id, clip, [(src in, src out, role)], options (THIS, THAT) or None, answer)
# role: 'host' = the off-camera host line, 'q' = the question, 'a' = the answer
BEATS = [
    ('H',  '1st',      [(1.92, 5.98, 'host')], ('THIS', 'THAT'), None),
    ('Q1', '2nd',      [(2.55, 3.55, 'q'), (4.06, 9.22, 'a')], ('PLOT', 'FLAT'), 'plot-then-flat'),
    ('Q2', '3rd',      [(3.12, 5.36, 'q'), (6.00, 10.30, 'a')], ('COMMERCIAL', 'RESIDENTIAL'), 'this'),
    ('Q3', '4th',      [(2.66, 5.16, 'q'), (6.48, 9.06, 'a')], ('STANDALONE', 'GATED'), 'depends'),
    ('Q4', 'MVI_1823', [(4.74, 7.02, 'q'), (7.78, 12.86, 'a')], ('UNDER CONSTRUCTION', 'READY TO MOVE'), 'depends'),
    ('Q5', '5th',      [(2.92, 4.40, 'host'), (4.56, 5.98, 'q'), (6.36, 8.46, 'a')], ('TOP FLOOR', 'GROUND FLOOR'), 'depends'),
    ('Q6', '6th',      [(3.46, 4.62, 'host'), (4.74, 5.92, 'q'), (6.66, 9.80, 'a')], ('VILLA', 'APARTMENT'), 'this'),
]

# caption chunks per beat: list of (words [(text, src time)], hero word indices)  -- exact spoken words, Tenglish romanised
CAPS = {
    'H':  [([('This', 2.04), ('or', 2.48), ('that', 2.68)], [0, 2]),
           ([('with', 2.90), ('a', 3.26), ('leading', 3.38), ('real', 3.70), ('estate', 4.02), ('strategist', 4.22)], [3, 4, 5]),
           ([('from', 4.70), ('Hyderabad', 4.82)], [1]),
           ([("Let's", 5.48), ('go!', 5.70)], [0, 1])],
    'Q1': [([('Plot', 2.62), ('or', 3.00), ('flat?', 3.12)], [0, 2]),
           ([('Meeku', 4.16), ('already', 4.40), ('residential', 4.60), ('house', 5.04), ('unte', 5.50)], [2, 3]),
           ([('go', 6.56), ('for', 6.70), ('plot', 6.92)], [2]),
           ([('or', 7.62), ('else', 7.78), ('flat', 8.36), ('is', 8.62), ('recommended', 8.74)], [2, 4])],
    'Q2': [([('Commercial', 3.22), ('space', 3.50), ('or', 3.98), ('residential', 4.26), ('flat?', 4.64)], [0, 3]),
           ([('Commercial', 6.10), ('space', 6.40), ('lo', 6.74), ('rent', 6.90), ('vastai', 7.24)], [3]),
           ([('so', 7.98), ('already', 8.10), ('flat', 8.52), ('unnavallu', 8.86)], [2]),
           ([('invest', 9.40), ('cheyyochu', 9.72)], [0])],
    'Q3': [([('Standalone', 2.78), ('building', 3.58), ('or', 3.92), ('gated', 4.22), ('community?', 4.52)], [0, 3]),
           ([('This', 6.60), ('depends', 6.85), ('upon', 7.10), ('budget', 7.50)], [1, 3]),
           ([('and', 7.94), ('your', 8.18), ('lifestyle', 8.40)], [2])],
    'Q4': [([('Under', 4.86), ('construction', 5.12), ('or', 5.62), ('ready', 6.24), ('to', 6.48), ('move?', 6.66)], [1, 3]),
           ([('This', 7.88), ('depends', 8.06), ('on', 8.38), ('a', 8.66), ('lot', 8.88), ('of', 9.38), ('factors', 9.56)], [4, 6]),
           ([('Comments', 10.20), ('lo', 10.62), ('comment', 10.88), ('pettandi', 11.08)], [2]),
           ([('we', 11.76), ('will', 11.92), ('send', 12.04), ('you', 12.24), ('the', 12.38), ('guide', 12.50)], [5])],
    'Q5': [([('Yes,', 3.02), ('two', 3.24), ('more', 3.54), ('questions', 3.74), ('to', 3.94), ('go', 4.14)], [1, 3]),
           ([('Top', 4.64), ('floor', 4.80), ('or', 5.04), ('ground', 5.38), ('floor?', 5.60)], [0, 3]),
           ([('It', 6.44), ('depends', 6.56), ('on', 6.88), ('the', 7.10), ('client', 7.30), ('preferences', 7.70)], [4, 5])],
    'Q6': [([('Okay,', 3.58), ('last', 3.90), ('one', 4.06), ('sir', 4.38)], [1, 2]),
           ([('Villa', 4.84), ('or', 5.06), ('apartment?', 5.34)], [0, 2]),
           ([('If', 6.76), ('you', 7.00), ('prefer', 7.16), ('individuality', 7.64)], [3]),
           ([('villa', 8.68), ('is', 8.92), ('recommended', 9.16)], [0, 2])],
}
# moments the option buttons react (clip source time): (beat, src time, state)
PICKS = {'Q1': [(6.92, 'this'), (8.36, 'that')], 'Q2': [(6.90, 'this')], 'Q3': [(6.85, 'depends')], 'Q4': [(8.06, 'depends')],
         'Q5': [(6.56, 'depends')], 'Q6': [(8.68, 'this')]}
CTA = (10.20, 12.86)                                  # Q4's comment ask: the mid-video hook graphic
