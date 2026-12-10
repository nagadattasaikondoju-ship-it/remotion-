# BRIDL360 reel 4 "This or That": reference analysis and edit plan

Tags: **[O]** observed in frames or audio, **[I]** inferred (reason given), **[U]** unknown.

## 1. The reference (REF, the user's upload, 8 Dec 2026)

- **Format [O]:** 502×908 (a screen capture of a 9:16 reel), 30 fps, 36.9 s, AAC 48 kHz.
- **Show:** "True or Myth challenge". One speaker in a white suit at a desk, in a static wide-medium shot.

### Timeline (frame-accurate where measured)

| Time | Event | Evidence |
|---|---|---|
| 0:00–3:02 | Hook. Static shot. A frosted card types "TRUE OR MYTH / CHALLENGE", then "PUNE'S BIGGEST DEVELOPER". | [O] 2 fps sheet |
| 2:24–3:02 | **Flash.** About 6 frames of warm pink/orange light-leak bloom from the lower left. | [O] frame tile |
| 3:03–3:05 | 3 frames of pure white. | [O] |
| 3:06–3:14 | The new state appears: TRUE / MYTH buttons, a warm tint fading over about 8 frames, the card rebuilt word by word. | [O] |
| 3:15–36:27 | One continuous take. | [O] Cut detector: 5 "cuts", all inside 3:03–3:18, i.e. only the flash. 8.1 cuts/min overall, but effectively 0 after the hook. |

### Rhythm comes from the graphics, not cuts [O]

- **Statements:** about 15 short statements, each on the caption card, about 2 s each.
- **Answers:** the chosen button lights on the answer word:
  - TRUE turns green (#5EF03A-ish);
  - MYTH turns red (#E41A1A-ish);
  - it holds about 0.5 s, then goes back to grey.
- **Visual change:** something changes on the card every 0.3–0.6 s, with words entering one at a time.

### Caption card [O]

- **Position and size:**
  - Centred, top third (y ≈ 18–25 % of the frame).
  - Width 60–80 % of the frame.
  - Radius about 6 % of the card height.
- **Material:**
  - Frosted light glass: the background blurred, light tint, hairline white border, soft shadow.
  - A gloss highlight sweeps across it on resize.
- **Text:**
  - Condensed bold caps, Bebas Neue or Anton family [I].
  - Key words are yellow (#F4F27A-ish) with a soft yellow glow.
  - Secondary words are white and smaller (about 0.6× height), on their own line or inline.
- **Motion:**
  - On a new chunk, the card **collapses to a small pill (≈4 frames)**, then **grows to fit the words as they are spoken**.
  - Each word **blurs in** over about 3–4 frames (blur → sharp, small upward drift).
  - The card's width follows the words revealed so far.

### Answer buttons [O]

- **Layout:** two side-by-side rounded rects at about 78 % of the frame height, each about 40 % of the width, in frosted grey with white Poppins-style bold caps.
- **On the answer word:** the chosen button fills its colour (green/red) with a slight scale pop. No transition SFX was audible [U] (the capture's audio is music-dominant).
- **Camera [O]:** no zooms, no punch-ins; the frame is static. The reference relies on its UI for motion.
- **Grade [O]:** neutral-cool office with warm skin, moderate contrast, no vignette.
- **Sound [I]:**
  - A music bed throughout, with the voice on top.
  - The flash has a whoosh-like swell.
  - There are no audible clicks on the buttons [U].
- **Overlays [O]:** a money-flying cutaway at 13:15–14:10 appears once, as a pattern interrupt.

### Why it feels premium [I]

1. Consistent easing: everything eases out, with a small overshoot on the card size.
2. Nothing starts and stops together: the card resizes while the words blur in.
3. One focus at a time: the card on the statement, the button on the answer.
4. Restraint: one transition style and one colour code.

## 2. What we take, and what we change for BRIDL360

| Reference | Reel 4 | Why |
|---|---|---|
| Frosted light card, yellow key words | **Navy glass** card, **ice-blue key words with a BRIDL360-blue glow**, white secondary words, Bebas Neue caps | BRIDL360 palette (blue #0047AB, navy, white). Navy glass reads on our bright white wall. |
| TRUE / MYTH buttons, green/red | The **two options of each question** (PLOT / FLAT …). The chosen one fills **#0047AB** with a white tick. For "it depends" answers, **both pulse** and an **IT DEPENDS** pill appears. | Our questions are "this or that", not true/false. Brand colour, no red/green. |
| Card collapses to a pill, grows word by word | Same behaviour, same timings (4-frame collapse, 5-frame word ease with a small overshoot) | That's the reference's signature. |
| Warm light-leak flash → white | **Flash paper-cut** (user's request): a white/blue bloom (7 frames), torn white paper sweeps in (4 frames), 1 white frame on the cut, then the paper tears away to the right (5 frames) as the flash fades | Continuous, "so instant it's one move". Hides every beat change. |
| Static camera | Static base, plus a camera language from the user's glossary (below) | The user asked for zoom in/out where it matters. |
| No progress cue | **1/6 … 6/6** pill on the card | Retention: an on-screen progress cue, and it pays off the host's "two more questions to go". |
| — | **Mid-video hook** at Q4: a comment bar types **COMMENT**, sends, and a **GUIDE ✓** pill pops | His call to action ("Comments lo comment pettandi, we will send you the guide") sits mid-video, as the user wanted. |
| — | End card from reel 3 (BRIDL360 mark 360° sweep, tagline, contacts) + "Comment below for the guide" | The user's ask. It repeats the call to action. |

### Camera language (from the user's glossary)

| Moment | Zoom (× of the 1080 camera frame) | Cut | Purpose |
|---|---|---|---|
| Hook (host line) | slow **zoom out** 1.30 → 1.16 over 4 s | — | Reveals the setting |
| Question / host line | wide 1.12 → 1.15 (slow push) | Paper-cut **flash** into the beat; **punch-in settle** (+6 % → 0 in 0.12 s) | Reset attention (pattern interrupt) |
| Answer | **Jump cut + punch-in** to 1.26, slow push to 1.33 | Jump cut removes the 0.4–1.5 s pause after the question | Pace; hides the jump cut |
| The answering word | **Key-word punch** +3.5 % (60 ms rise, smooth settle) on the button pick | — | Sync emphasis to the word |
| Q4 call to action | **Slow zoom out** −14 % over 0.6 s | — | Room for the comment bar; signals "this one's for you" |

## 3. Edit plan (output timeline, 30 fps; total 42.4 s)

| Beat | Out (s) | Clip, source in–out | Cuts inside | Buttons | Pick (word) |
|---|---|---|---|---|---|
| Hook | 0.00–4.07 | 1st 1.92–5.98 | — | THIS / THAT (pop on "this", "that") | — |
| Q1 | 4.07–10.23 | 2nd 2.55–3.55 · 4.06–9.22 | 1 jump (0.51 s pause removed) | PLOT / FLAT | PLOT on "plot", then FLAT on "flat (is recommended)" |
| Q2 | 10.23–16.77 | 3rd 3.12–5.36 · 6.00–10.30 | 1 jump (0.64 s) | COMMERCIAL / RESIDENTIAL | COMMERCIAL on "rent" |
| Q3 | 16.77–21.83 | 4th 2.66–5.16 · 6.48–9.06 | 1 jump (1.32 s) | STANDALONE / GATED | IT DEPENDS on "depends" |
| Q4 | 21.83–29.17 | MVI_1823 4.74–7.02 · 7.78–12.86 | 1 jump (0.76 s) | UNDER CONSTRUCTION / READY TO MOVE | IT DEPENDS on "depends", then the comment hook from "Comments" |
| Q5 | 29.17–34.17 | 5th 2.92–4.40 · 4.56–5.98 · 6.36–8.46 | 2 jumps | TOP FLOOR / GROUND FLOOR | IT DEPENDS on "depends" |
| Q6 | 34.17–39.63 | 6th 3.46–4.62 · 4.74–5.92 · 6.66–9.80 | 2 jumps | VILLA / APARTMENT | VILLA on "villa (is recommended)" |
| End | 39.63–42.43 | End card | Paper-cut flash in | — | — |

**Metrics:**
- 6 paper-cut transitions and 9 jump cuts.
- Median shot 2.3 s, longest 5.16 s (Q1 answer).
- The card changes every 0.3–1.5 s; a visual event happens at least every 1.5 s.

## 4. Captions: exactly what is said (Tenglish, romanised)

- **Hook:** This or that · with a leading real estate strategist · from Hyderabad · Let's go!
- **Q1:** Plot or flat? · Meeku already residential house unte · go for plot · or else flat is recommended
- **Q2:** Commercial space or residential flat? · Commercial space lo rent vastai · so already flat unnavallu · invest cheyyochu *(user-confirmed)*
- **Q3:** Standalone building or gated community? · This depends upon budget · and your lifestyle
- **Q4:** Under construction or ready to move? · This depends on a lot of factors · Comments lo comment pettandi · we will send you the guide
- **Q5:** Yes, two more questions to go · Top floor or ground floor? · It depends on the client preferences
- **Q6:** Okay, last one sir · Villa or apartment? · If you prefer individuality · villa is recommended

## 5. Grade (same clean studio look as the final reel 3)

| | Camera (measured) | Graded (measured) |
|---|---|---|
| Wall L | 65–71 | 93 |
| Wall a\*/b\* | −0.9/+2.3 | 0.0/0.0 |
| Face L | 16–17 | 40–44 |
| Black / white L | 4.5 / 86 | 0.7 / 98.5 |

- One global look, no mask, no LOOK B (the user's call for reel 3, kept here).
- Single sharp camera frames (no frame blending). Fine sharpening at output.
- **Limit:** the face is under-lit in camera (L 16). A soft key light on the face would let it sit at L 50 without lifting noise.

## 6. Sound

- **Voice:** cut exactly as the picture (12 ms join fades); high-pass, light denoise, EQ, de-ess, compression.
- **Music:** the user's track, the same one as reel 3 (107.7 BPM, suspenseful).
  - It starts 1.9 s in, after the silent intro.
  - It sits at −23 dB under the voice with a sidechain, so it's mild and never on top, and lifts to −10 dB for the end card.
- **SFX:** about 18 real CC0 recordings through the house pipeline (Openverse library → real-sfx → earshot critique):
  - a whoosh on each paper-cut flash, peaking just before the cut;
  - a pop on a chosen button, a click on "it depends";
  - a type click and a send pop on the comment hook;
  - a hit on the end card.
- **Master:** −14 LUFS, −1.2 dBTP.
