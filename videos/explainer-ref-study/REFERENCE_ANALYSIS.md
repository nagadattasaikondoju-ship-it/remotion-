# Explainer reel references: forensic analysis (8 Dec 2026)

Five reference reels from the user (screen recordings of Instagram reels in a phone player), studied to extract **technique only**: no script, brand or asset is reused.
The target is BRIDL360 reel 3, a Telugu talking head (`../bridl360-reels/REEL3_ANALYSIS.md`).

**How it was measured.**
- `ffprobe` for format.
- `analyze_cuts.py`: frame-difference plus colour-histogram cut detection on every frame.
- Contact sheets at 1 fps (`out/sheet_*.jpg`) and 10 fps strips around each signature move (`out/zoom_*.jpg`).
- faster-whisper large-v3-turbo word timestamps (`out/REF-*_words.json`).
- `earshot timeline` for the sound map (`out/REF-*.earshot.txt`).

**Tags.** [OBS] = observed in frames, transcript or measurement. [INF] = inferred (reason given). [UNK] = can't be known from these files.
Confidence is high/med/low. Times are mm:ss:ff at 30 fps of the **recording**, not of the original reel.

## Executive summary (10 lines)
1. All five are 30 fps vertical explainers. Four use **one subject talking to camera + full-screen proof visuals**; one (REF-C) is a fixed split screen (visual on top, speaker below).
2. Pace: **19–30 cuts/min**, median shot 0.9–2.6 s, and something on screen changes at least every **≈1.5 s** even inside a "shot" (a caption swap, a zoom, a graphic) [OBS, high].
3. **Captions carry the edit.** They're 1–4 words per chunk, placed on the speaker's chest, with one hero word per chunk enlarged, coloured or set in a serif italic [OBS, high].
4. Emphasis is a **typographic contrast system**: heavy sans for the line, serif italic or a colour bar for the key word (REF-A blue bar, REF-B yellow, REF-D blue box, REF-E red/gold serif) [OBS, high].
5. **Every concept gets a literal visual within ≤1 s of the word:**
   - numbers become counters or tiles (REF-B "1 2 3", "$0 → $10,000");
   - "down" becomes a red falling line (REF-E);
   - "better than real estate" becomes a 3D house on a hand (REF-E) [OBS, high].
6. Transitions are short (**2–8 frames**): zoom-blur dissolves, whip smears, white/grey flashes and a few glitch hits. There are no slow cross-dissolves [OBS, high].
7. Motion entrances use **motion blur + overshoot**: text slides in blurred over 2–3 frames and lands with a small overshoot; tiles pop from about 30 % scale in about 3 frames [OBS from 10 fps strips, med on exact easing].
8. Sound:
   - A steady music bed under the voice all the way through, with LRA under 2–5 LU (heavily compressed voice), switching genre or energy for the final third (A 37 s, D 28.7 s, E 24.8 s) [OBS, med on the genre labels].
   - SFX are few: hits on "step" or section words, whooshes on transitions, a pop on graphic entrances [OBS, med].
9. Structure: payoff or claim first (REF-A opens on the finished result, REF-D on "feels illegal", REF-E on "best investment") → numbered or stepped body → one CTA ("comment the word …", "can't wait to see what you create") → often a loop to frame 1 (REF-A) [OBS, high].
10. The best match for reel 3 is **REF-E** (seated talker, objects and 3D metaphors, text behind the subject), plus **REF-B** (gesture-anchored labels, a 1-2-3 tile counter) and **REF-D** (step structure, keyword CTA).

## Recording caveats (apply to every number below)
- **Lost audio at the start.** These are phone screen recordings. A, D and E start with 2.75–3.4 s of digital silence, so **the hooks' first spoken words and first sound are [UNK]**. The video plays while the audio is missing: REF-D's caption "feels" shows at 0–2 s with no voice.
- **Recording ≠ reel.**
  - REF-A's player shows 0:01 at recording 0 s (the first reel second is missing).
  - REF-B is paused for its first 0.9 s.
  - REF-B (15.6–18.3 s) and REF-A (48.5 s+) end on Instagram's end screen or loop.
- **REF-C was scrubbed by hand.** The player jumps 0:00↔0:01, then 0:28 → 0:50 → 0:41. Its timings after 28 s are [low].
- **No metadata.** Original resolution is [UNK] (the captures are 324–442 px wide). Easing curves are estimated from 10 fps strips at about ±1 frame; exact beziers are [UNK].

---

## REF-A: AI-tool tutorial (graphic-led, UI cards, kinetic titles), 46 s reel / 50 s recording

**1. Timeline** (main events)

| In | Out | Dur (f) | Type | Framing / move | Cut / transition | On-screen text | Text anim | MG | SFX | Music | Synced word | Purpose |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00:00:00 | 00:05:17 | 167 | composite: A-roll + 3D UI card + 3 panels | Speaker MCU on the left half; a tilted 3D phone/website card on the right; three small panels at the bottom | — | "AFTER" label | static | MG-A1 | [UNK] (no audio) | [UNK] | [UNK] | Hook = show the finished result first [INF: the payoff preview creates a curiosity gap] |
| 00:05:17 | 00:06:02 | 15 | A-roll full | MCU, finger up | hard cut | **FIRST** | slides in from the left, blurred, over about 3 f, white condensed italic caps | MG-A2 | hit at 05:23 (+6 f) | bed | "First" | Step marker |
| 00:06:02 | 00:08:04 | 62 | screen rec (website) | Stacked site screenshots, slow push about 3 %/s | **zoom-blur dissolve about 6 f** | **THE WEBSITE** on a blue bar | bar wipes left→right about 6 f, text rides with blur, holds about 25 f | MG-A3 | whoosh 07:14 on the bar | bed | "screenshots of the website" | Name the object |
| 00:08:04 | 00:09:29 | 55 | screen rec (tool UI) | Full UI, zoom into the logo/menu | hard cut | "SPACES" title | blur-in | MG-A2 | — | bed | "Freepik Spaces" | Orientation |
| 00:09:29 | 00:20:04 | 305 | UI top + face inset bottom | Rounded-corner inset, about 45 % of the width, bottom centre; the UI area zooms to the cursor every 1–2 s | hard cuts / zoom moves | 1–3-word caption under the inset ("AN IMAGE", "GENERATOR NODE", "THE NANO BANANA"); node labels "REFERENCE / IMG GEN / PROMPT" | caption swaps per phrase (hard); labels blur-in | MG-A4, MG-A5 | ding 17:08 (label pop) | bed | each node noun | Teach the steps without leaving the face |
| 00:20:04 | 00:22:22 | 78 | graphic | 3D tilted phone cards floating | hard cut | **GENERATE** blue pill | pill pops, a cursor click shows | MG-A6 | — | bed | "hit generate" | Action beat |
| 00:22:22 | 00:23:10 | 18 | graphic | Single 3D phone card | — | THE **BEST** ONE (BEST on blue) | per word | MG-A3 | — | bed | "pick the best one" | Emphasis |
| 00:23:01 | 00:23:10 | 9 | transition | **Grey flash strobe 3 × 3 f** + zoom-blur | flash | — | — | MG-A7 | — | bed | — | Pattern interrupt / section reset |
| 00:23:10 | 00:29:23 | 193 | UI + inset | As above | hard cuts | captions "NOW CREATE / ANOTHER IMAGE / GENERATOR NODE / AND LINK / FIRST / GENERATION / AS A REFERENCE / AT THIS PROMPT" | phrase swaps | MG-A4 | — | bed | each phrase | Step 2 |
| 00:29:23 | 00:31:08 | 45 | UI | Prompt box | hard | "AND HIT G…" | **per-letter blur-in** | MG-A2 | whoosh 29:28 + **sub drop 30:18** | bed | "hit generate" | Build → release |
| 00:31:08 | 00:35:07 | 119 | graphic | **3D cards tumble in with rotation + motion blur** | hard | "WIDE", "CLOSE-UP" labels | pop | MG-A6 | ding 32:16 | bed | "wide and close-up shot" | Show the result |
| 00:35:07 | 00:35:16 | 9 | transition | Grey flash + zoom-blur | flash | — | — | MG-A7 | — | bed | — | Section reset |
| 00:35:16 | 00:42:05 | 199 | UI + inset (top right) | Node canvas; first/last-frame thumbnails | hard | **VIDEO GEN**, FIRST FRAME, END FRAME; caption box "SMOOTH CAMERA MOTION" typed into a rounded blue outline | typewriter | MG-A8 | ding 40:26 | **music changes at 37:14** | "video generator", "smooth camera motion" | Step 3 |
| 00:42:05 | 00:42:21 | 16 | A-roll full | MCU, arms open | hard | **ET VOILÀ** blue | scale-in with blur over 3 f | MG-A2 | — | new bed | "Et voilà" | Payoff |
| 00:42:21 | 00:46:15 | 114 | graphic | Phone card + **speed-ramp curve drawing on** | zoom-blur 5 f | "SPEED RAMP" | label pop; the curve draws over about 20 f | MG-A9 | — | bed | "speed ramp" | Bonus tip |
| 00:46:15 | 00:48:17 | 62 | A-roll | MCU | hard | TO SEE WHAT / **YOU CREATE!** (blue, huge) | 2-step stack | MG-A2 | — | bed | "to see what you create" | CTA |
| 00:48:17 | 00:49:29 | 42 | composite | Back to the frame-1 layout | zoom-out | "AFTER" | — | MG-A1 | gap 48:15 (0.7 s) | out | — | **Loop to frame 1** |

**2. Rhythm** [OBS, high for counts]
- 23 detected cuts in 50.0 s = **27.6 cuts/min**. Shot length: min 3 f, median 29 f, mean 62.5 f, max 199 f.
- Inside the long UI shots the frame zooms or a caption changes every 30–60 f, so visual change about every **1.3 s**.
- A-roll : graphics/UI ≈ **20 : 80** [INF from the sheets, med].
- The rhythm breaks on purpose at the two grey-flash strobes (23 s, 35 s), each marking a new step.

**3. Structure**
- **Hook (0–5.6 s):** the finished result composite ("AFTER"); the voice is [UNK].
- **Setup:** "First…".
- **Body:** 3 tool steps, each opened by a flash + title.
- **Payoff:** "Et voilà" + the speed-ramp bonus.
- **CTA:** "Can't wait to see what you create".
- **Ending:** loop to the first frame.
- Retention devices: a curiosity gap (result shown before method), on-screen step titles, pattern interrupts (flashes), the loop.

**4. Motion-graphics catalogue**

| ID | What | Trigger | Entrance | Easing [est.] | Hold | Exit | Look |
|---|---|---|---|---|---|---|---|
| MG-A1 | Result composite (speaker + 3D card + panels) | opening / loop | — | — | 5.5 s | zoom-blur | Dark UI, 3D-tilted card about 15°, soft shadows |
| MG-A2 | Kinetic title word | step words ("FIRST", "ET VOILÀ") | slides from the left about 40 % of the width, 3 f, heavy motion blur, start opacity about 0 | fast ease-out (expo-like), tiny overshoot | 10–20 f | hard cut | White **condensed heavy italic caps**, cap height about 6–7 % of frame height, slight shadow; blue fill variant |
| MG-A3 | Blue highlight bar under a title | key noun ("THE WEBSITE", "BEST") | bar wipes left→right about 6 f, text 1–2 f behind | ease-out cubic | 25 f | cut | Blue bar about #2F5BFF [low HEX], white condensed italic |
| MG-A4 | Face inset + caption under it | whole UI sections | — | — | long | — | Rounded rect about 24 px radius, about 45 % width; 1–3 words of condensed caps under it |
| MG-A5 | Node labels + connector lines | node nouns | blur-in 3 f | ease-out | while used | cut | Small condensed caps |
| MG-A6 | 3D tilted cards (fly / tumble) | "generate", "shots" | rotate + translate in with motion blur, about 8–10 f | ease-out with settle | 1–3 s | cut | Perspective about 20°, glow edge |
| MG-A7 | Grey flash strobe | section change | 3 grey frames alternating with picture over 9 f | — | — | — | Flat grey about #8A8A8A over the frame |
| MG-A8 | Typed prompt box | "prompt smooth camera motion" | characters typed about 2 per frame | linear | ≥1 s | cut | Rounded box, blue 2 px stroke, white condensed caps |
| MG-A9 | Speed-ramp curve | "speed ramp" | path draws on about 20 f | ease-in-out | 2 s | cut | Blue glowing bezier in a dark panel |

**5. Effects and grade.** Dark, contrasty, cool UI world; the speaker warm. Zoom-blur dissolves about 5–6 f; grey flash strobes; perspective 3D cards; nothing on the speaker [OBS].

**6. Sound** (earshot): −14.8 LUFS, peak −1.1 dBTP, LRA **1.9 LU** (very compressed). The bed is "tech-house with vocal chops" until 37.45 s, then "hip-hop with heavy bass" [CLAP labels, med].

| Time | Event | Relationship to picture |
|---|---|---|
| 05:23 | hit | about 6 f after the cut [INF: a cut accent] |
| 07:14 | whoosh | on the bar wipe |
| 17:08 | ding | label pop |
| 29:28 | whoosh | — |
| 30:18 | sub drop | on "generate", 20 f before the cards fly in |
| 32:16 | ding | — |
| 40:26 | ding | — |

- Voice: **174 WPM**, pauses trimmed to almost zero (median gap 0 ms; only 1 gap over 350 ms) [OBS].
- Music level under the voice: [UNK] separately; the integrated mix suggests the bed sits about 12–18 dB under the voice [INF, low].

**7. Captions.**
- **Hero titles:** single words, centre frame, condensed italic caps.
- **Running captions:** 1–3 words under the face inset, changed per phrase. No karaoke highlight; one-line chunks.
- **Offset:** about 0–2 f after the word [INF, med].

---

## REF-B: program announcement (talking head + kinetic labels + counters), 14.6 s reel / 18.3 s recording

**1. Timeline**

| In | Out | Dur | Type | Framing / move | Cut | Text | Text anim | MG | SFX | Music | Word | Purpose |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00:00:00 | 00:00:29 | 29 | (paused player) | — | — | play icon | — | — | silence 1.25 s | — | — | recording artifact |
| 00:01:00 | 00:04:08 | 98 | A-roll | MCU, centred, static; purple/blue backlight | — | "Alright.." → "Alright.. / Ladies And / Gentlemen" → "Welcome / To" | words added per word (hard on), stacked lines in mixed sizes | MG-B1 | — | trap bed | each word | Greeting hook |
| 00:04:08 | 00:07:15 | 97 | A-roll | **Jump cut** with a slight punch-in | hard | "Nexus" → "Nexus is the / **link** between" (link yellow); "Online Business" (yellow) at his left hand, "Creator Economy" at his right hand | per word; labels **anchored to the hand gestures** | MG-B1, MG-B2 | — | bed | "online business", "creator economy" | Concept placed in space |
| 00:07:15 | 00:07:25 | 10 | transition | **Zoom-blur dissolve about 4 f** | blur | — | — | MG-B3 | whoosh 07:21 + pop 07:27 | bed | — | Section reset |
| 00:08:00 | 00:10:15 | 75 | A-roll | MCU, 3 fingers up | — | **1 2 3** purple glossy tiles top of frame | tiles pop **one by one, 3 f apart**, scale about 30 %→110 %→100 % over about 3 f; a light sweep crosses them about 1 s later | MG-B4 | pop 08:06 | bed | "three different programs" | Count the list |
| 00:10:15 | 00:13:00 | 75 | A-roll | MCU | — | tiles exit (scale down); captions continue | — | MG-B4 | — | bed | "Starting off…" | — |
| 00:13:00 | 00:14:26 | 56 | A-roll | MCU | — | **$0** → counter **$823 → $2,488 → … $10,000 /month** ("/month" serif italic) | counter about 15 f, ease-out | MG-B5 | — | bed | "$0 to $10,000 per month" | Quantify |
| 00:14:00 | 00:15:15 | 45 | overlay | **Dollar bills particle burst** across the frame | — | — | particles about 30 f | MG-B6 | — | bed | "$10,000" | Reward / energy |
| 00:15:19 | 00:18:08 | — | end screen | Instagram "Watch again" | — | — | — | — | silence | — | — | recording artifact |

**2. Rhythm.** 5 real events in 14.6 s; visual change every **≈1.0 s** from captions. A-roll **100 %** with overlays. One jump cut. Cuts/min 16.4 (counts only real cuts) [OBS].

**3. Structure.**
- **Hook:** a greeting + brand name in the first 4 s. The weakest hook of the set [INF: it relies on the creator's presence].
- **Body:** a numbered list (1-2-3 tiles) → the first item quantified with a counter.
- **Ending:** the clip ends mid-list (the series continues) [OBS].

**4. Motion graphics.**

| ID | What | Trigger | Entrance | Hold | Look |
|---|---|---|---|---|---|
| MG-B1 | Word-stack captions | every word | hard-on per word (0 f) | until the line ends | **Mixed sizes:** small italic connector words, big bold key words; white bold sans with soft shadow; key word **yellow** about #F5E400 |
| MG-B2 | Gesture-anchored labels | a concept said while the hand moves | pop at the hand position, follow the hand loosely | ≈1 s | Yellow + white bold sans, 2 lines |
| MG-B3 | Zoom-blur dissolve | section change | 4 f radial blur peak | — | — |
| MG-B4 | Number tiles 1-2-3 | "three" | per tile scale pop, 3 f stagger, overshoot about 10 % | 2.5 s | Purple gradient glossy squares about #7B2FF7 → #B98CFF [low], white heavy rounded numerals, bevel highlight + light sweep |
| MG-B5 | Money counter | the figure | count about 15 f, ease-out | 1 s | White heavy sans; unit in serif italic |
| MG-B6 | Bill particles | the money figure | burst across about 30 f | — | Photoreal bills with motion blur |

**5. Grade.** Dark room, purple/blue practical backlight, warm key, high contrast; no grain [OBS].

**6. Sound.**
- −17.9 LUFS. "Trap beat + vocal chop" bed [CLAP, med].
- Whoosh 07:21 and pops 07:27 / 08:06 at the transition and tile entrance.
- **206 WPM**, pauses trimmed (2 gaps over 350 ms).

**7. Captions.** 1–4 words built up word by word; centre at about 45–50 % of frame height (on the chest); one yellow word per line; no box.

---

## REF-C: product demo with a fixed split screen (product top / speaker bottom), 1:17 reel / 48.6 s recording (scrubbed)

**1. Timeline** (first 28 s reliable; the rest is scrubbed)

| In | Out | Type | Layout / move | Cut | Text | MG | Word | Purpose |
|---|---|---|---|---|---|---|---|---|
| 00:00 | 00:07 | split: product UI top (about 50 %), podcast MCU bottom | Fixed 50/50 split; the top panel pushes in slowly | hard cuts in the top panel every 1–2 s | Title "the **future** OF DESIGN" (big serif italic "future" + small tracked caps) over the top panel; a single-word caption at the split line | MG-C1, MG-C2 | "just launched an experimental marketing tool" | Hook = news + claim |
| 00:08 | 00:10:26 | split | Campaign cards appear in the top panel | hard | caption words "built-in", "design team" | MG-C2 | "built-in social media design team" | Proof |
| 00:10:26 | 00:13:01 | **full-frame A-roll** | MCU, mic | hard | "it works", "it's really impressive" | MG-C2 | "really impressive" | **Layout break = emphasis** |
| 00:13:01 | 00:16:26 | split / full-frame product photo (Banza box on blue) | — | hard | — | — | "share this with a friend" | Product proof |
| 00:16:26 | 00:17:25 | full graphic | "**Pomelli**" title card, serif, on dark green | hard | — | MG-C3 | "It's called Pomelli" | Name reveal |
| 00:17:25 | 00:28 | split (UI walkthrough) | UI screens step by step; the cursor visible | hard every 1–2 s | caption words | MG-C2 | "enter the URL… business DNA… style guide" | Steps |
| 00:28+ | — | [low] | Full-frame "UNLOCK YOUR BEST WORK" product render; "Make edits" serif text | — | — | — | — | (scrubbed) |

**2. Rhythm.** 24 detected cuts in 48.6 s = 29.6 cuts/min. Median shot 47 f (1.6 s), min 9 f, max 231 f. Top-panel visual change every **≈1.5 s**; the speaker is always visible (split) except for the full-frame emphasis breaks [OBS].

**3. Structure.**
- **Hook:** "X just launched…" news framing + big title.
- **Body:** "let me show you how it works".
- A "not sponsored" trust line; the name reveal; a step walkthrough; an honest limitation ("still pretty limited") = credibility.
- **Ending:** "you can imagine where this…" (vision).

**4. Motion graphics.**
- **MG-C1:** serif-italic + small-caps title lock-up, static, about 6 s.
- **MG-C2:** a **single-word caption**, about 2.5 % of frame height (small), lowercase white sans, centred on the split line, swapped per word.
- **MG-C3:** full-screen name card, serif on a solid colour, hard cut.

Little animation: the edit relies on cutting and on the product visuals [OBS].

**5. Grade.** Speaker: dark, moody, warm practical bokeh, low key. The product half is bright and clean (contrast between the halves) [OBS].

**6. Sound.**
- −20.1 LUFS (quiet). Lo-fi → "inspirational corporate" bed [CLAP, low].
- Almost no SFX (UI pop at 34.8).
- **199 WPM**, no pauses over 350 ms.
- The 4.2 s silence at 1.9 s is scrubbing [OBS].

**7. Captions.** 1 word at a time, very small, at the split line; no emphasis colour. This is the minimal end of the spectrum.

---

## REF-D: "how to" money method (talking head + white UI screens, one-word captions, step structure), 36 s reel / 38.8 s recording

**1. Timeline**

| In | Out | Dur | Type | Framing | Cut / trans | Text | Text anim | MG | SFX | Word | Purpose |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 00:00:00 | 00:03:00 | 90 | A-roll | MCU, black cap/tee, mic; desaturated cool | — | "feels" (×3) | one word, hard-on | MG-D1 | [UNK] (silent capture) | "this feels…" | Hook start |
| 00:03:00 | 00:04:12 | 42 | A-roll | same | — | **ILLEGAL** huge at the top (about 15 % of frame height) | **red echo/ghost copy flashes, then white**, about 4 f | MG-D2 | pop 04:05 | "illegal" | Taboo hook |
| 00:04:12 | 00:07:20 | 98 | A-roll | same | — | "to / share / but / how / **EXACTLY** / **MAKING MONEY** / clipping **YOUTUBE** videos" | one word; key words big caps with a small connector word stacked above/below | MG-D1, MG-D3 | — | promise | Promise |
| 00:07:20 | 00:08:28 | 38 | A-roll | slight punch-in | **white flash 2 f** | "step" + **blue box wipes behind** | box wipe about 4 f | MG-D4 | **sub drop 08:10** | "Step 1" | Section marker |
| 00:08:28 | 00:12:00 | about 92 | screen rec (YouTube search, results) | Dark UI → white; zoom-ins on links | hard / zoom | blue single words "video", "doing", "copy" over the UI | hard-on | MG-D5 | — | "find a long video… copy the link" | Proof / steps |
| 00:12:16 | 00:14:06 | 50 | A-roll | MCU, 2 fingers | hard | "step" + blue box | MG-D4 | **hits 13:15, 13:21** | "Step 2" | Section |
| 00:14:06 | 00:25:13 | 337 | screen rec (Klap site) | **White UI full screen**; push-ins; generated clip cards | hard every 1–3 s | blue words "Klap", "link", "here", "moments", "own", "vertical"; blue highlight boxes on words inside the UI | hard-on | MG-D5 | hit 19:24 | tool walkthrough | Proof |
| 00:25:13 | 00:26:15 | 32 | A-roll | MCU, 3 fingers | hard | "step" + blue box, **smear/glitch out** | — | MG-D4, MG-D6 | **hit 25:21** | "Step 3" | Section |
| 00:26:15 | 00:29:12 | 87 | graphic | white | **vertical smear/glitch about 4 f** | **AUTOMATE IT** blue, blur-in | blur-in 3 f | MG-D6 | riser 29:21 | "Automate it" | Step title |
| 00:29:12 | 00:35:02 | 175 | A-roll | MCU | hard | "This" (blue box) / **EXACT** system / quietly / to / without / filming **EVER** anything | per word, blue-box words | MG-D1, MG-D4 | — | proof claim | Social proof |
| 00:35:02 | 00:38:23 | 107 | A-roll | MCU | jump | "comment the" → **KLAP** big | hard-on | MG-D3 | **hits 35:27, 35:29** | "Comment the word Klap" | **Keyword CTA** |

**2. Rhythm.**
- 18 detected cuts in 38.8 s = **27.8 cuts/min**; median shot 26 f, min 3 f, max 230 f.
- Captions change on **every word** (about 3.3 changes/s).
- A-roll : UI ≈ **55 : 45** [INF, med].
- Each step is a rhythm break: A-roll + finger count + hit + blue box [OBS].

**3. Structure.**
- **Hook:** taboo ("feels illegal") + a money promise in under 7 s.
- **Body:** Step 1 / 2 / 3, each with a gesture count and a hit.
- **Payoff:** "this is the exact system…".
- **CTA:** "comment the word KLAP" (a keyword CTA). No loop.

**4. Motion graphics.**

| ID | What | Entrance | Look |
|---|---|---|---|
| MG-D1 | One-word caption | hard-on, 0 f | White heavy sans (Inter/Helvetica-like), about 5 % of frame height, centre at 50–55 % height, soft shadow |
| MG-D2 | Taboo word | red offset ghost then white, about 4 f | Condensed heavy caps, about 15 % of frame height, top third |
| MG-D3 | Hierarchy stack | hard-on | Key word big caps (about 9 %), small lowercase connector word above/below (about 3 %) |
| MG-D4 | Blue highlight box | box wipes left→right behind the word about 4 f, slight blur | Saturated blue about #2020FF [low HEX], white text |
| MG-D5 | Blue word on a white UI | hard-on | Blue sans on white, centred top third |
| MG-D6 | Smear/glitch transition | vertical motion smear about 4 f | — |

**5. Grade.** Desaturated, cool, slightly crushed blacks on the A-roll; UI screens bright white, which makes the A-roll ↔ UI cuts a strong contrast pulse [OBS].

**6. Sound.**
- −14.2 LUFS, true peak −0.6 (hot). Weak 78/156 BPM grid.
- Bed changes at 28.7 s ("corporate" → "lo-fi") for the closing [CLAP, med].
- **Impacts on every "Step"** (08:10, 13:15/13:21, 25:21) and on the CTA (35:27).
- **196 WPM**, 2 pauses over 350 ms (after "Step 3" and "Automate it": deliberate beats).

**7. Captions.** **1 word per chunk**, offset 0 f [INF, med]. Emphasis by size jump + blue box. No punctuation shown.

---

## REF-E: podcast clip (seated guest, 3D text behind the subject, metaphor inserts), 37 s reel / 31.7 s recording

**1. Timeline**

| In | Out | Dur | Type | Framing | Cut | Text | Text anim | MG | SFX | Word | Purpose |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 00:00:00 | 00:05:16 | 166 | A-roll guest CU | Shoulder-up, warm bokeh, mic left; holding a **prop (coin)** | — | "**Best** / investment / in the world / Today" | **3D bevelled gradient text placed BEHIND the hand/coin** (occlusion matte); words stack | MG-E1 | [UNK] silent capture | "best investment in the world today" | Superlative hook + prop |
| 00:05:16 | 00:06:00 | 14 | A-roll | same | — | "I'm not / kidding you" | stack | MG-E1 | — | "not kidding you" | Conviction |
| 00:06:00 | 00:07:00 | 30 | **graphic** | Blue grid "blueprint" background; **3D house on an open palm** rises in | hard | "Better / real / estates" drops in from the top | text falls with motion blur about 5 f, stacks | MG-E2 | — | "better than real estate" | Metaphor insert |
| 00:07:00 | 00:08:09 | 39 | graphic | same grid, **3D oil barrels** | hard | "then Oil" (gold/olive) | same | MG-E2 | — | "better than oil" | Metaphor |
| 00:08:09 | 00:09:01 | 22 | graphic over A-roll | **Silver bars + green rising line chart** | hard | "its / silver" | — | MG-E2, MG-E3 | — | "is silver" | Reveal |
| 00:09:01 | 00:10:01 | 30 | **host reaction CU** | Host, smiling | hard | "Alright" | — | MG-E1 | — | "alright" | Reaction = social proof |
| 00:10:01 | 00:16:18 | 200 | A-roll guest CU / tilt-down | same | hard | "because" / "I'm / give you / early / *warning*" (red serif italic); "the… **Down**" red 3D | stack; "Down" with a **red falling line chart** drawn over him | MG-E1, MG-E3 | pop 10:20, pop 13:26 | "early warning… going down" | Threat |
| 00:16:18 | 00:21:00 | 132 | **wide 2-shot** (side angle, blue wall) | Guest + table, **holding a dollar bill** | hard | "when this goes / *Down*" / "the **Rupee** goes *Down* with it" (gold serif) | stack | MG-E1 | note 18:04 | "rupee goes down" | Local relevance |
| 00:21:00 | 00:23:00 | 60 | host CU (wide) | — | hard | — | — | — | — | "okay okay" | Reaction |
| 00:23:00 | 00:26:18 | 108 | wide / guest | — | hard | "So / if you / wanna get / *Rich*" | stack | MG-E1 | — | "if you want to get rich" | Setup CTA |
| 00:26:18 | 00:31:20 | 152 | guest CU | Prop coin | hard | "Get / *Silver* / Today" + green rising line; "best / investment"; "This / is 3…" | stack + line chart | MG-E1, MG-E3 | note 25:29 | "get silver today" | **Call to action** |

**2. Rhythm.**
- 10 cuts in 31.7 s = **18.9 cuts/min** (the calmest): median shot 77 f (2.6 s), min 22 f, max 197 f.
- Captions change every **≈0.8–1.2 s**.
- A-roll : graphics ≈ **85 : 15** [INF, med]; 3 cameras (guest CU, wide, host CU).

**3. Structure.**
- **Hook:** superlative + prop.
- **Escalation:** 3 comparisons (real estate → oil → silver) as fast metaphor inserts.
- **Tension:** a warning (down chart).
- **Local hook:** "rupee goes down".
- **CTA:** "get silver today".
- Reaction shots of the host validate the claim.

**4. Motion graphics.**

| ID | What | Entrance | Look |
|---|---|---|---|
| MG-E1 | 3D stacked captions | words pop or fall in 3–5 f, ease-out with a small settle | **Extruded, bevelled sans**, white→steel-blue gradient, soft drop shadow, cap height 6–10 %; emphasis words in **serif italic** (red #C0161B "warning/Down", gold #C9A227 "Rupee" [low HEX]); placed at face/chest, **partly behind hands/props** (roto matte) |
| MG-E2 | 3D metaphor insert | object rises / falls into frame about 6 f, text falls from the top with blur | Deep blue grid background #0A1A6B-ish, studio-lit 3D objects (house on palm, barrels, bars) |
| MG-E3 | Line chart overlay | the line draws on about 10–15 f | Red falling / green rising thick line with glow, over the A-roll |

**5. Grade.** Warm, golden, shallow-focus podcast look (CU); teal-blue wall on the wide. High production base footage — the graphics stay inside its palette (blue, gold, red) [OBS].

**6. Sound.**
- −25.0 LUFS in the capture (quiet; the original level is [UNK]).
- Bed "inspirational corporate" → "trap" at 24.75 s for the CTA [CLAP, med].
- Soft pops on graphics (10:20, 13:26 = the "Down" chart).
- **138 WPM** (slow, deliberate speaker) with no trimmed gaps over 350 ms: the editor keeps his natural cadence.

**7. Captions.** 2–4 words stacked in 2–3 lines; each new word adds to the stack; emphasis by font switch (serif italic) + colour; offset ≈0 f; partly occluded by the subject.

---

## Cross-reference

**A. What they share**

| Rule | All 5 | Most (3–4) | One only (adopt for reel 3?) |
|---|---|---|---|
| Speaker on camera, talking straight to the viewer | ✔ | | |
| Visual change ≤1.5 s | ✔ | | |
| Short caption chunks (1–4 words) on the chest | ✔ (C tiny) | | |
| Key word emphasis by colour / size / serif | | ✔ (A, B, D, E) | |
| Full-screen proof visual within 1 s of the noun | | ✔ (A, C, D, E) | |
| Fast transitions 2–8 f (blur / flash / whip) | | ✔ (A, B, D) | |
| Music bed under the voice, switching for the closing | | ✔ (A, D, E) | |
| Pauses trimmed to ~0 (170–206 WPM) | | ✔ (A, B, C, D) | E keeps a natural 138 WPM: **adopt for reel 3** (a measured advisor voice) |
| Number tiles / counters | | | B: **adopt** (3 options: good / fast / cheap) |
| 3D text behind the subject + metaphor inserts | | | E: **adopt** (premium, fits a seated talker) |
| Keyword CTA "comment the word…" | | | D: **adopt** (reel 3 already asks for a comment) |
| Split screen | | | C: no (one talker, no UI to show) |
| Grey flash strobe | | | A: no (too techy for real estate) |

**B. Top 15 quality drivers (ranked)**
1. Visual change every ≤1.5 s: retention.
2. A hero word per caption chunk: mute viewers still get the point.
3. A literal visual for every concept word (metaphor inserts, counters): clarity.
4. Consistent emphasis grammar (one colour or font switch only): looks designed, not random.
5. Motion blur on every fast entrance: reads as "premium" rather than as a sticker.
6. Short transitions (2–8 f) tied to section changes only: rhythm without fatigue.
7. Hooks that state the payoff or a taboo in <3 s.
8. Gesture-synced graphics (a label at the hand, tiles on a finger count): the graphic feels caused by the speaker.
9. Text behind the subject (occlusion): depth, a signature look.
10. An SFX hit only on section markers: weight without noise.
11. A music bed change for the closing third: the energy lift into the CTA.
12. Trimmed pauses / tight delivery (except deliberate beats).
13. A keyword CTA (one word to comment): measurable conversion.
14. A palette for graphics drawn from the footage (E's blue/gold/red): cohesion.
15. A loop ending to frame 1 (A): replays.

**C. Mistakes the references avoid**
- **Text never overstays:** a caption is ≤1.2 s, a title ≤1 s.
- **One emphasis method per reel:** no mixed highlight styles.
- **No slow dissolves, no star wipes, no default templates.**
- **Graphics never cover the face or mouth:** text sits on the chest or behind the subject.
- **Sound effects stay sparse:** none on caption swaps, and no whoosh without movement.
- **Nothing hangs in dead air:** no silent heads or tails, and no "3-2-1" slate. Reel 3's raw takes have all of these.
- **The CTA is a single clear action.**

**D. Unknowns and what would close them**

| Unknown | Supply |
|---|---|
| The first 1–3 s of audio of A, D, E (hook words, first sound) | The original reel files (download, not screen-record), or a recording with "capture audio" on from the first frame |
| Exact easing / bezier and HEX values | Originals at full resolution (≥1080 px), or the creators' project files if available |
| Music/voice ducking dB | The original audio (stems not needed; an uncompressed download is enough) |
| REF-C after 28 s | An unscrubbed recording |
| Original fps / resolution | Originals |

## Files
- `analyze_cuts.py`: cut detection.
- `transcribe.py`: word timestamps.
- `out/` (gitignored): sheets, zoom strips, transcripts, earshot maps.
