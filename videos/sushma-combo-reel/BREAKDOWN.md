# Dr. Sri Sushma clinic reel: two references combined (30 Nov)

**Brief (the user):**
- Analyse both references.
- Use the **6 s reference's edit design** inside a video built on the **main reference's music and structure**, with different designs.
- Use the best clinic shots and keep the same end card.

**Output:** `DrSushma_ClinicTour_BentoReel_1080x1920_30fps_{MASTER,share}.mp4`, 22.37 s.

## The references

**`ref/main.mp4` (26.6 s screen recording).**
- **The reel itself is 22.37 s.**
  - It loops at 23.00 s in the recording: the opening split returns and the audio restarts at 23.29 s.
  - So reel time = recording time − 0.63 s.
- **Music** (librosa onsets and beats, 136 bpm, beat 0.44 s), in reel time:
  - opening hit at 0.29 s;
  - a decaying tail, then a second hit at 1.89 s;
  - the drop at 3.67 s;
  - steady beats, with a lift at 10.87 s;
  - the logo hit at 16.58 s;
  - it dies away by 20.6 s, and the end card runs silent to 22.37 s.
- **Structure** (reel s):

  | Time | Picture |
  |---|---|
  | 0–0.29 | Three-panel split |
  | 0.29–0.80 | 3 quick hits |
  | 0.80–1.89 | Black |
  | 1.89–3.67 | 15 lightning cuts, 2–6 frames each |
  | 3.67–9.3 | Three-panel splits, with a white light-flash at 5.0–6.1 |
  | 8.67–14.44 | Full-frame cuts on every beat |
  | 14.44–16.5 | Slower shots |
  | 16.5 | Logo reveal on blue |
  | 18.4 | End card |

**`ref/design.mp4` (6 s): the bento grid.**
- Rounded tiles (radius about 3% of the width) on black, with margins about 1.8% and gutters about 2%.
- Layout: a big left tile, two small tiles at top right, a tall tile at right, a left-lower tile, and a full-width logo tile at the bottom.
- Tiles hard-pop in (no scale or fade) in groups: at 0.3 s (big + logo), 0.8 s (two), 1.5 s and 1.8 s.
- They hold, then all cut out at 5.7 s. Every tile plays its own clip.

## The edit (build.py; reel seconds)

| Time | What | Shots |
|---|---|---|
| 0–0.29 | Opening grid: three stacked rounded panels | building 0901 · nameplate door 0909 · reception 0917 |
| 0.29–0.80 | Three hits | lamp blaze 0998 · handpiece spray 0986 · hand under the lamp 1001 |
| 0.80–1.89 | Black (the reference's breath) | |
| 1.89–3.67 | 15 lightning cuts on the reference's exact frames | exterior 0901/0905 → nameplate 0909 → walking in 0914 → waiting 0916 → reception 0917 → idol 0942 → operatories 0921/0927/0930 → console 0937 → instruments 0972/0979 → shade guide 1006 → tooth model 1011 |
| 3.67 | **Grid A** (the design reference's layout), tiles popping on the beats (3.67 / 4.16 / 4.62 / 4.84) | big: Dr. Sushma reaching for the lamp (0957 @ 34.6 s, no monitor in shot) · operatory 0930 · console 0924 · hand on handpieces 1004 · spray 0989 · clinic logo tile |
| 5.00–6.12 | White light-flash (blur + white), switching to grid B at its peak | |
| 5.75 | **Grid B**: a different layout, logo on top, pops at 6.39 / 6.60 / 6.82 | big operatory 0929 · reception 0917 · idol 0942 · building sign 0905 |
| 7.25 | **Grid C**: three stacked panels (the main reference's split, in the bento style), each changing on the beats with a 2-frame cascade | 0927 → 0931 → 1000 · 0937 → 0972 → 0986 · 0933 → 0978 → 1009 |
| 8.67–14.44 | Full-frame beat cuts: the bright clinic, then the lights-on set from the music's lift | 0929, 0922, 0933, 0939, 0976 · lamp ignites on the lift (0997) · spray 0986, shade guide 1005, tooth model 1009, light on instruments 0978, mirror 1000, water 0993, Dr. Sushma at the lamp 0957 |
| 14.44–16.5 | Slower close (slow motion from the 60p source) | glove on handpieces 1003 · hand on the lamp 0996 · mirror silhouette 0980 · light settling on the empty headrest 0991 (the approved ending shot) |
| 16.5–22.37 | The clinic end card (same `card.html`), on the reference's logo hit | |

**Rules followed:**
- No teeth-monitor shots, and no unidentified people (0952–0954 left out).
- Every cut lands within 0–1 frames of the reference's cut (scene-detection comparison). The grid section is different by design.

**Picture and sound:**
- **Grades:** bright clinic (light clean-up, +10% saturation, slightly cool highlights); exterior; the low-key set (crushed). Low-key clips inside a grid are lifted, so a tile never reads as an empty slot.
- **Processing:** every shot is decoded once and resampled once (Lanczos push or tile crop); intermediates at CRF 4, 4:4:4.
- **Masters:** MASTER at CRF 6, share copy at CRF 16 / 16 Mb/s.
- **Sound:**
  - The main reference's own track, untouched apart from loudness.
  - The card's usual three sounds (whoosh, logo pop, chime; house library ids 56/65/61, placed by real-sfx) sit under it at house levels.
  - −15.1 LUFS, −1.5 dBTP.

## v2.1 (3 Dec): 30 s, slower, card 2.8 s

**Note from Dr. Sushma (via the user):** it felt too short and too fast for the music. Make it 30 s with the ending, more good clinic shots, longer holds. Then: the end card only 2–3 s, fill the time with slow shots of the whole clinic.

**Output:** `DrSushma_ClinicTour_BentoReel_30s_1080x1920_30fps_{MASTER,share}.mp4`, 30.0 s. v1 (22.37 s) stays in git history.

**Music:**
- The reference's 4-bar section from the drop (3.685 s) to the lift (10.805 s) plays twice, so everything from the lift on moves 7.12 s later.
- Both seam points are the same kind of hit after the same build (−34 dB into −14 dB). The cut is 8 ms before each transient with a 4 ms crossfade, and the beat grid runs straight through (10.368 → 10.805 → 11.264).
- After that the track plays to its natural end (about 27.7 s), into the card.

**Pace:**
- Full-frame cuts land on every second beat (0.88 s) instead of every beat.
- The opening tour cuts on half-beats (7 frames) instead of 2–6 frames.
- Most new shots play in slow motion (0.6–0.75×, from the 60p source).

**Timeline (reel s):**

| Time | What |
|---|---|
| 0–10.8 | As v1 (grids A, B, C), with the slower tour and operatory cuts |
| 10.80 | The drop again: **grid D** (wide hero over a pair and a strip), Dr. Sushma at work: 0957 @ 37.4 (no monitor in frame), 1001, 0969, 0987 |
| 12.0–13.2 | Second white light-flash |
| 12.87 | **Grid E** (2×2 over a logo strip): 0925, 0941, 0947, 0916 |
| 14.37–17.92 | The work, two beats each: 0975 (gauze), 0977 (instruments), 0926, 0939 |
| 17.92 | The lift: lights on: 0997, 0986, 1005, 0957 at the lamp, 1003, 0991 |
| 23.71 | The reference's logo hit opens a slow walk through the bright clinic: 0948, 0941, 0944, 0930 |
| 27.23–30.0 | The clinic end card (2.77 s), on the beat, with its usual three sounds |

**Fixes found on the storyboard:**
- The neighbour's "PETWELL CLINIC" sign is cropped out of 0901.
- 0938 (a person in the background) is swapped for 0939.

**Tools:**
- `python3 build.py storyboard`: one still per shot with its time, in about 30 s, before any render.
- `DRAFT=1 python3 build.py && PREVIEW=1 bash build.sh`: a 720p preview in about 2 min.
- The render runs shots and grids in parallel.
