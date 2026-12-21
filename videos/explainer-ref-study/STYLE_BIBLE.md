# Style bible: talking-head explainer reels (BRIDL360 first)

Derived from `REFERENCE_ANALYSIS.md` (5 references) plus the brief for BRIDL360 reel 3. It assumes:
- **Brief:** a Telugu (Tenglish captions) real-estate advisory talking head; trustworthy, calm, premium.
- **Platform:** Instagram Reels / YouTube Shorts, 20–30 s.
- **Format:** 1080×1920, **30 fps** delivery (the source is 59.94: conform to 30, and use the 60 fps frames for 50 % slow-motion inserts).
- **Brand (from the BRIDL360 launch film):** blue #004AAD (logo), #2A80FF (lifted on footage), Poppins + Instrument Serif italic.

These house rules override any rule below: the sound pipeline (Openverse → Real SFX → Earshot), Tenglish romanised captions (exact words), no invented numbers, ask before name tags.

## 1. Canvas and safe zones (px)
- **Canvas:** 1080×1920 at 30 fps. **Title / text safe:** x 72–936, y 216–1480.
- **Instagram UI:**
  - top bar y 0–200;
  - bottom caption and handle y 1520–1920;
  - right action stack x 930–1080, y 1050–1750.
- **Faces:** keep the eye line at y 640–760 in A-roll (punch-ins move the frame, not the rule).

```
HOOK (0–3 s)                    EXPLAIN (body)                   CTA (last 3–4 s)
+------------------------+      +------------------------+       +------------------------+
| y0-200  IG UI (empty)  |      | y216  section chip     |       | y216  logo  (w 360)    |
| y240-520 HOOK LINE     |      |   (e.g. "RULE 1")      |       |                        |
|  2 lines, hero word    |      | y300-1100 SPEAKER /    |       | y620-1000 speaker or   |
| y560-1100 speaker face |      |   insert graphic       |       |   blurred bg           |
| y1180-1440 caption     |      | y1180-1440 caption     |       | y1080-1300 CTA text    |
|   (on chest)           |      |   (on chest)           |       | y1330-1430 keyword     |
| y1520+  IG caption     |      | y1520+  IG caption     |       |   pill "COMMENT ..."   |
+------------------------+      +------------------------+       +------------------------+
 x 72 ............. 936          right stack x930+ kept clear     all text x 72-936
```

## 2. Grid and spacing
- **Base unit:** 8 px. Side margins 72 px (9u). Gutters 24 px (3u).
- **Vertical rhythm:** caption line-height = 1.05 × font size; stacks gap 0.15 × size.
- **Alignment:**
  - Captions and titles are centred on x = 540.
  - Labels anchored to the hand sit 40 px above the hand with a 12 px offset away from the body.
  - Never closer than 24 px to the face box.

## 3. Layer stack (bottom → top)
1. Footage, graded. Normal, 100 %.
2. **Background dim band** behind the captions: black, multiply, 0–35 % vertical gradient y 1120–1480, only when the chest is bright (white shirt!).
3. Metaphor inserts / B-roll: normal 100 %, full frame or rounded card (radius 32).
4. Text **behind the subject:** captions, then the subject matte above them. Only on locked-off A-roll; the matte comes from person segmentation.
5. Captions and titles: normal 100 % + drop shadow (0, 6 px, blur 18, black 45 %).
6. Chips, tiles, counters.
7. Transition layer (blur / flash).
8. Logo bug (CTA only).

## 4. Typography

| Role | Font | Size (px @1080) | Weight | Case | Tracking | Line h | Max chars/line | Max lines |
|---|---|---|---|---|---|---|---|---|
| Hook headline | Poppins | 96–112 | 700 | Sentence | −1 % | 1.02 | 16 | 2 |
| Caption (running) | Poppins | 74 | 700 | lower/Sentence | 0 | 1.05 | 14 | 2 |
| Caption hero word | Instrument Serif Italic | 1.25 × caption (92) | 400 | as spoken | 0 | — | 12 | 1 |
| Section chip | Poppins | 34 | 600 | CAPS | +12 % | 1 | 18 | 1 |
| Tile numeral / counter | Poppins | 120 | 800 | — | −2 % | 1 | 6 | 1 |
| Label (hand-anchored) | Poppins | 44 | 600 | Sentence | +2 % | 1.1 | 16 | 2 |

- **Emphasis:** exactly one method per reel. The key word switches to **Instrument Serif Italic in the brand blue (#2A80FF), with a 6 px underline that draws on** (from REF-E's serif switch + REF-A's bar).
- **Contrast:**
  - White text on footage ≥ 4.5:1, using the dim band + shadow.
  - Blue #2A80FF on dark ≥ 4.5:1. Never put blue text on the white wall or shirt without a white or dark plate.
- **Font alternatives:** (if Poppins doesn't suit Telugu-English romanisation)
  - Inter: more neutral, narrower.
  - Manrope: rounder.
  - Plus Jakarta Sans: friendlier.

## 5. Colour

| Token | HEX | Use | Share |
|---|---|---|---|
| ink | #0B1220 | Dim plates, tiles' dark side | 60 % of graphics |
| white | #FFFFFF | Captions | 30 % |
| brand blue | #004AAD | Tiles, chips, logo, CTA pill | 7 % |
| lift blue | #2A80FF | Hero words, underline, highlights | 3 % |
| warn red | #E5484D | "compromise" / "wrong" only | ≤1 use per reel |
| ok green | #2FBF71 | "best" / "right" only | ≤1 use per reel |

- **Gradients:** tiles only (#004AAD → #2A80FF, top-left → bottom-right).
- **Shadows:** 0/6/18 px, black 45 %.
- **Glow:** only on the chart line or underline, 8 px, 40 %.

## 6. Motion presets (frames at 30 fps)

| Preset | Duration | Easing | From → to | Stagger | Allowed |
|---|---|---|---|---|---|
| ENTER-POP | 6 f | cubic-bezier(.34,1.56,.64,1) (back, overshoot about 8 %) | scale .82 → 1, opacity 0 → 1 (first 3 f) | words 2 f | captions, tiles, chips |
| ENTER-SLIDE-BLUR | 4 f | cubic-bezier(.16,1,.3,1) (expo-out) | x −120 → 0, motion blur 24 px → 0 | — | hook headline, hero titles |
| ENTER-DROP | 6 f | expo-out | y −160 → 0, blur 20 → 0 | lines 3 f | metaphor-insert text (REF-E) |
| TILE-POP | 5 f | spring stiffness 380, damping 22 (≈10 % overshoot) | scale .3 → 1 | 3 f per tile | 1-2-3 tiles |
| UNDERLINE-DRAW | 8 f | ease-out cubic | width 0 → 100 % | after the word lands +2 f | hero word |
| COUNTER | 15 f | ease-out quart | 0 → value | — | real numbers only |
| CHART-DRAW | 14 f | ease-in-out sine | path 0 → 100 % | — | rising/falling lines |
| EMPHASIS-PUNCH | 5 f in, holds | expo-out | footage scale 1.00 → 1.12 (on the cut) | — | hero words, max 1 per 3 s |
| EXIT-CUT | 0 f | — | hard off | — | default caption exit |
| EXIT-FADE | 3 f | linear | opacity 1 → 0 | — | titles before a transition |

**Global rules:**
- One easing family (expo-out for moves, back for pops).
- No preset longer than 15 f.
- Entrances overlap the previous exit by ≤2 f.
- Hold minimum = max(12 f, words × 9 f) so a 3-word chunk holds ≥27 f (≈3.3 words/s).
- Every move faster than 60 px/f gets motion blur.

## 7. Cut and transition grammar
- **Jump cut + punch-in** (1.00 ↔ 1.12–1.18): the default for trimming a single-camera talk. Alternate the scale on every cut so no two neighbours match.
- **Hard cut to an insert** on the noun (≤3 f after the word starts).
- **Zoom-blur dissolve 4–6 f:** section changes only (max 3 per reel).
- **Whip smear 4 f:** into or out of a full-screen graphic.
- **White flash 2 f:** the one big reveal per reel.
- **Forbidden:** cross-dissolves over 8 f, wipes, page curls, 3D cube transitions, glitches (wrong tone for real estate), grey strobes.
- **Transition SFX:** whoosh peak on the fastest frame; flash = a soft hit; no sound on plain jump cuts.

## 8. Pacing
- **Max shot (camera angle or scale) length:** 2.5 s.
- **Visual change:** something changes every ≤1.5 s (a caption chunk, a scale, an insert).
- **Cuts per minute:** target 20–28 (hook 30+, body 20–25, CTA 15).
- **Hook (0–3 s):**
  - frame 1 has the speaker's face plus the hook line already on screen (no fade-in);
  - first word ≤0.3 s;
  - the first visual change ≤1.2 s.
- **Pauses:** trim to 80–150 ms between phrases. Keep one deliberate 300–400 ms beat before the key reveal (REF-D, REF-E).
- **Length:** 20–30 s. End on a frame that loops back to the hook.

## 9. Information design: spoken pattern → visual

| Spoken pattern | Visual | Preset |
|---|---|---|
| "one rule / one thing" | Chip "RULE 1" + hero underline | ENTER-POP, UNDERLINE-DRAW |
| A list of N options ("good, fast, cheap") | N tiles or a **triangle** with N corners | TILE-POP |
| "if X then Y" trade-off | Two tiles light up, the third greys out (×) | TILE-POP + 3 f grey-out |
| Cost / price higher | Counter or rising line (only real figures, else "₹₹₹" icons) | COUNTER / CHART-DRAW |
| Time takes longer | Clock icon or calendar pages | ENTER-POP |
| Compromise / risk | Red underline on the word + a crack or tilt icon | UNDERLINE-DRAW (red) |
| "decide your priority" | The speaker's finger point + a checklist tick | EMPHASIS-PUNCH |
| CTA "comment your budget" | Comment bubble mock-up + keyword pill | ENTER-POP |
| A place or project name | B-roll of that project + a label | hard cut + ENTER-SLIDE-BLUR |

## 10. Sound spec
- **Loudness:** final mix −14 LUFS integrated, true peak −1.0 dBTP (two-pass loudnorm); voice peaks ≤ −3 dBFS before the master.
- **Music:** under the voice at −18 to −20 dB relative (≈ −32 to −34 LUFS-S under speech); duck 6 dB extra on hero words. A bed change or lift for the CTA third.
- **SFX levels:**
  - whoosh −12 dB (max −10);
  - pop / tick −6 to −7;
  - hit −8 under a riser;
  - riser −5;
  - at most 1 hit per section.
- **Silence:** no digital silence anywhere; room tone under trimmed joins (5 ms fades).
- **Sourcing:** Openverse CC0 → Real SFX placement → Earshot QA (house pipeline). Never paste copyrighted music into the master; trending audio goes on with Instagram's "Use audio".

## 11. Quality checklist (pass/fail)
1. 1080×1920, 30 fps CFR, yuv420p, bt709 tagged.
2. The first frame has a face and the hook text (no black, no fade).
3. The first spoken word ≤0.3 s.
4. No "3-2-1" slate, no off-camera voice, no silent head or tail.
5. Visual change ≤1.5 s everywhere.
6. No shot >2.5 s without a scale, insert or caption change.
7. Neighbouring jump cuts differ in scale by ≥10 %.
8. Every caption = the exact words, Tenglish romanised, spelling consistent.
9. Caption chunk ≤4 words, ≤2 lines, ≤14 chars per line.
10. Hold ≥ max(12 f, 9 f per word).
11. Caption offset −1 to +2 f from the word onset.
12. One emphasis method only (serif italic blue + underline).
13. ≤1 hero word per chunk.
14. All text inside x 72–936, y 216–1480.
15. Nothing over the right action stack.
16. Text contrast ≥4.5:1 (check on the white shirt and wall).
17. No text over the eyes or mouth.
18. Text-behind-subject matte has no fringing (check the hair and hands at 200 %).
19. Every insert is on screen ≤3 f after its trigger word.
20. Each metaphor matches the words literally.
21. No invented number, price or claim.
22. Real numbers carry a source in the notes.
23. Brand blue matches #004AAD / #2A80FF (eyedropper).
24. The logo appears only at the CTA (and optionally the first 0.5 s), never stretched.
25. Motion blur on every fast move.
26. One easing family; no linear moves except counters/typing.
27. No preset longer than 15 f.
28. Transitions: ≤3 section blurs, 1 flash max.
29. No forbidden transitions.
30. Punch-ins never go past 1.35× on the 1080 source (softness).
31. Grade: skin natural, white wall not clipped (max 245), shirt detail kept.
32. A-roll and inserts share a palette (blue/ink/white).
33. Distractions handled: wall CCTV dome, table edge.
34. Voice clear: no clipping, de-essed, steady level (LRA ≤6).
35. Music ≥18 dB under the voice on speech.
36. SFX only on movement or events; none on plain caption swaps.
37. Whoosh peaks on the fastest frame; hits on the event frame.
38. Mix −14 LUFS ±0.5, TP ≤ −1.0.
39. A/V sync ≤1 f at 3 checkpoints (start, middle, end).
40. CTA: one action, one keyword, readable for ≥1.5 s.
41. The last frame loops cleanly to the first (match framing or the hook line).
42. Plays correctly on a phone, muted (the story reads from the captions alone).
43. MASTER and share copies decode end to end, with the same duration.

## 12. Where the references disagree (decisions)
- **Pace (138 vs 200 WPM):** keep the speaker's natural pace and trim only dead air. An advisor should sound measured, not rushed (REF-E).
- **Caption size (tiny C vs huge D):** mid-size 74 px with one hero word. It stays readable on mute and doesn't shout.
- **Emphasis colour (yellow / blue / red):** BRIDL360 blue, since the brand owns it.
- **3D text (E) vs flat (A, B, D):** flat by default, and text-behind-subject only for the hook line. The premium touch without a 3D budget.
- **Music changes for the closing (A, D, E) vs one bed (B, C):** lift the energy for the CTA. Conversion moments need the push.
- **Loop ending (A) vs hard end (D):** loop, as it costs nothing and lifts replays.

## Always / never (paste into custom instructions)
1. ALWAYS open on the speaker's face + the hook line on frame 1.
2. ALWAYS change something on screen at least every 1.5 s.
3. ALWAYS caption the exact spoken words (Tenglish romanised), 1–4 words per chunk.
4. ALWAYS give one hero word per chunk: Instrument Serif Italic, blue, underline.
5. ALWAYS show a literal visual within 3 frames of a concept word.
6. ALWAYS alternate the punch-in scale across jump cuts.
7. ALWAYS add motion blur to fast moves, and use one easing family.
8. ALWAYS end on one keyword CTA and loop to frame 1.
9. ALWAYS mix to −14 LUFS / −1 dBTP with music ≥18 dB under the voice.
10. NEVER leave slates, countdowns, dead air or off-camera voices.
11. NEVER cover eyes or mouth, or put text under the Instagram UI.
12. NEVER invent numbers, prices or client claims.
13. NEVER use slow dissolves, wipes, glitches or template transitions.
14. NEVER put SFX on caption swaps or on movement-free moments.
15. NEVER mix more than one emphasis method in a reel.
