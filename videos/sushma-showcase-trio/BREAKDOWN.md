# Dr. Sri Sushma showcase trio: forensic analysis of three references and the edits built on them (3 Dec)

**Brief (the user):**
- Analyse the three uploaded references in depth (their two long prompts: edit blueprint, attention, grammar, visual and motion system, sound, adaptation, footage selection with scoring).
- Make three Dr. Sushma clinic showcase reels from the best Drive footage, one per reference.

**References** (screen recordings, kept in `ref/`, gitignored):

| File | Length | Size | Music |
|---|---|---|---|
| `r1.mp4` | 20.63 s | 510×920, 30 fps | 63 bpm, beat 0.95 s |
| `r2.mp4` | 19.25 s | 518×918 | 161.5 bpm, beat 0.372 s |
| `r3.mp4` | 55.36 s | 512×920 | about 117.5–120 bpm, beat 0.50 s |

**Method and evidence:**
- Cuts were found by frame difference (every frame, 64×116 luma plus a colour histogram), checked on contact sheets at 2 fps, and at 15–30 fps around every transition.
- Music was read with librosa (beat track, onset strength peaks, RMS per second).
- The frames are from phone screen recordings (low resolution, platform UI icons in the corners). Fine texture (grain, exact sharpening) is **UNCERTAIN**.

---

## 1. Executive creative diagnosis

All three are the same genre: the **clinic interior "tour" reel**. It's a social-first brand film for Instagram Reels whose only job is *prestige*: "this clinic is beautiful, modern and calm, you'd trust it". There's no dialogue, no claims and no on-screen copy beyond the logo. The product is the space.

What separates them is temperature and transition language:

| | r1 "ORA Dental Wellness" | r2 "Dental Vista" | r3 "Dr Farjood orthodontist" |
|---|---|---|---|
| **Promise** | calm, spa-like wellness | warm, premium craftsmanship | cinematic, modern, tech |
| **Palette** | cream, blush, sage green, lifted blacks | walnut wood, cream, warm LED coves | teal walls, grey stone, cool daylight, deep blacks |
| **Cut rhythm** | one shot per beat (0.95 s), opener and closer held | quiet 3-shot intro → stutter montage → a cut every 2 beats (0.745 s) | intro of speed-ramp whips (about 1.5–2 s per shot) → silent breath → a cut every 2 beats (about 1 s) |
| **Camera** | slow gimbal glides (push-ins, lateral slides) | gimbal slides and pull-backs | gimbal glides, fast whips, a push through the door, rack focus through plants |
| **Signature move** | the frosted glass door with the etched logo, fading to the logo on white | 2–3-frame flashes of upcoming rooms right before the beat lands | directional motion-blur whips plus a zoom-blur push through the entrance |
| **Ending** | logo on white, 2.8 s | "Film by" credit on black | creator's signature on black |

**The big idea they share:** the viewer *walks in*. Outside or door → reception → waiting → treatment rooms → details → out through the door → logo. The space is the narrative; the cut rhythm is the footsteps.

## 2. Timeline blueprints

Columns are condensed to what changes. Every time is in seconds of the reference.

### r1 (20.63 s): calm wellness tour (High confidence on cuts, ±1 frame)

| Time | Shot | Camera | Cut / transition | Music | Function |
|---|---|---|---|---|---|
| 0.00–2.33 | Reception desk under the lit "ORA DENTAL WELLNESS" wave wall | wide, centred symmetry, slow push-in | opens cold | soft hit 0.28 | establishes brand, place and calm; the logo is read in the first second |
| 2.33–3.30 | Corridor to an arched mirror niche | wide, leading lines, slow push | hard cut on the beat (2.37) | beat | depth: "there's more inside" |
| 3.30–4.30 | TV wall and shelving | medium, push | cut on beat 3.32 | beat | |
| 4.30–5.37 | Lounge, sage sofas, plant | wide, slide right | cut on beat 4.27 | beat | comfort |
| 5.37–6.17 | Logo close-up on the wall | close, slow drift | cut | | brand reminder at the 1/4 mark |
| 6.17–7.07 | Wall light and ornament | insert, static-ish | cut on beat 6.18 | | texture or detail |
| 7.07–8.10 | Operatory, green chair | wide, slide | cut on beat 7.13 | | the "dental" payoff |
| 8.10–9.17 | Handpiece holders | close detail | cut on beat 8.08 | | precision |
| 9.17–10.07 | Consultation table | medium | cut on beat 9.03 | | |
| 10.07–11.10 | Chair console buttons | close, angle | cut on beat 10.07 | music fuller from 10 s | tech detail |
| 11.10–12.53 | Operatory with basin | wide, push | cut on beat 10.94/11.10 | | longest mid shot: breathe |
| 12.53–13.87 | Lit planter (snake plants) | medium detail, slide | cut on 12.84 (off-beat by about 0.3) | | organic texture |
| 13.87–14.93 | Black steel glass doors | medium, push | cut on beat | | "doors": the exit is coming |
| 14.93–17.77 | Frosted glass doors with the etched ORA logo; we see the reception through them | wide, centred, push-out | cut on 14.74 | | the closer: brand on glass, 2.8 s hold |
| 17.5–17.9 | fade to white | | dissolve | | |
| 17.77–20.63 | ORA logo, small, centred on white | static, logo fades in over 0.4 s | | last hit 19.5, decays | sign-off |

- **Pattern:** 14 shots in 17.8 s, an average of **1.27 s**. The middle averages 0.95–1.05 s (on the beat). The opener (2.33 s) and closer (2.84 s) are held twice as long.
- **Typography:** none apart from the logo.

### r2 (19.25 s): warm tour with a stutter montage (High confidence)

| Time | Shot | Camera | Cut / transition | Music | Function |
|---|---|---|---|---|---|
| 0.00–1.63 | Through the glass entrance: waiting chairs and a reception logo wall | wide, slight push | opens | soft intro (−28 dB) | invitation, looking in |
| 1.63–3.20 | Line-art wall panel (SM monogram) and a pendant | medium, slide | cut | intro | brand ornament |
| 3.20–4.40 | Lit "DENTAL VISTA" logo on wood, "life with a smile" | medium, push | cut (beat 3.25) | first beat | the name |
| 4.40–5.17 | **Stutter montage**: 9 shots of 2–3 frames each (wall art, corridor, mirror lounge, logo lounge, corridor, logo wood, chairs, desk) | mixed | hard cuts every 0.07–0.13 s | riser into the drop at about 5.15 | pattern interrupt: a preview of the tour, the energy jump |
| 5.17–5.87 | Mirror lounge with LED curves (a person reading in the mirror) | medium | cut on the drop (5.15) | drop, −18 dB | |
| 5.87–13.47 | Operatory → consultation desk → shelves → desk → … | wide and medium, slides | **a cut every 2 beats (0.745 s)**: 5.87, 6.60, 7.40, 8.23, 9.00, 9.77, 10.47, 11.17, 11.90, 12.67 | steady groove | the tour proper |
| 13.47–13.87 | quick accent shot (0.4 s) | | 1-beat cut | | a syncopation before the close |
| 13.87–14.97 | Operatory wide | | | | |
| 14.97–17.93 | Pull back out through the entrance glass: reception and logo wall | wide, centred, pull-back | | | closes the loop with the opening frame |
| 17.93–19.25 | "Film By" + creator signature on black | static | cut | music continues | credit |

- **Pattern:** a slow intro (3 shots, about 1.5 s each) → a 0.77 s burst of 9 shots → a steady 0.745 s grid.
- The **loop** (opening and closing on the same glass entrance) makes the reel rewatchable.

### r3 (55.36 s): cinematic teal tour with whips (High on cuts, Medium on the exact ramp curves)

| Time | Shot | Camera | Cut / transition | Music | Function |
|---|---|---|---|---|---|
| 0.00–1.53 | Building sign (Arabic "Roma"), 3D letters | close, slide | opens | soft pad, hit 1.18–1.70 | location |
| 1.53–3.17 | Building entrance, steps | wide, low, push-in | **whip** (motion-blurred lateral) | beats from 1.7 | arrival |
| 3.17–3.83 | **zoom-blur push** through the entrance into the interior | | radial blur | hit 3.69 | "we walk in" |
| 3.83–5.37 | Open-plan operatories by the window | wide, dolly | | | |
| 5.37–7.10 | Handpiece holders against the city window | close, slow slide | whip | hit 5.69 | detail |
| 7.10–8.83 | Reception desk → waiting room with tree | medium, whip-pan in shot | whips (7.4–8.2 blur) | hit 7.43/7.69 | |
| 8.83–10.10 | Waiting area | wide, pan | whip | 9.2 | |
| 10.10–11.43 | Tree detail | close | whip | | texture |
| 11.43–12.57 | Shelves | medium | whip | | |
| 12.57–13.10 | Logo on the door (lit ring) | push-in | cut / push | | brand at 1/4 of the intro |
| 13.10–15.60 | Operatories, consultation room | wide | whips about every 0.5–1 s | | acceleration |
| 15.60–17.43 | Whip montage (4–5 shots, motion blur) | | whips | rising | |
| 17.43–19.50 | Slow pan across the operatories, window | wide | cut | **music drops out (−49 dB at 17 s)**, back at 19 | the breath: a reset before the main section |
| 19.50–21.40 | Handpiece holders, city behind | close | cut | groove returns | calm |
| 21.40–22.93 | **Rack focus** through foreground plants onto the window | macro → wide | 3 micro-cuts | | depth, softness |
| 22.93–51.60 | The tour proper: one shot per 2 beats (about 1 s) | glides | hard cuts on the beat; a hard-cut mini-montage 34.1–35.6 (0.2 s each) | steady groove | |
| 51.60–53.63 | Last wide of the operatories | | | music thins at 52 | |
| 53.63–55.36 | Signature on black | | | final hit 53.68 | sign-off |

- **Pattern:** the intro is about 1.5 s per shot, joined by transitions that *carry motion across the cut* (directional blur plus a speed ramp: the outgoing shot accelerates, the incoming one decelerates).
- After the silent breath, the main section is **hard cuts every 2 beats**.

## 3. Story and attention architecture (all three)

- **Hook (0–2 s):** the clinic's identity in the first frame: a logo wall (r1), the logo through glass (r2), the building sign (r3). Recognition plus beauty, no text.
- **Setup:** the entrance or reception; the viewer is "arriving".
- **Escalation:** r1 escalates by detail density (wide → detail alternation). r2 by the stutter burst at 4.4 s (the strongest retention device of the three). r3 by transition energy (whips accelerate into 15–17 s).
- **Payoff:** the treatment room (the "dental" moment) lands at about 1/3 of the runtime in all three (r1 7.07, r2 5.87, r3 3.83).
- **Climax:**
  - r2: the drop at 5.15.
  - r3: the return from silence at 19.5.
  - r1: no climax, by design (wellness: flat, calm curve).
- **Resolution / CTA:** a logo on a clean field. There's no explicit CTA in the references. Ours carry the clinic card (Book an appointment, phone, address), which adds the CTA the references lack.
- **Retention devices:** beat-locked cuts (predictable comfort), alternating wide and detail (novelty), the loop ending (r2), the silence gap (r3), the stutter preview (r2).
- **Emotional curve:**
  - r1: steady calm with a slight lift at 10 s (music fuller) and a soft landing on white.
  - r2: low → spike at 4.4–5.2 → steady high.
  - r3: medium → rising (whips) → drop to silence → steady high → soft end.

## 4. Editing grammar

- **Average shot length:**
  - r1 1.27 s (beat-locked, 0.95 s at the core).
  - r2 0.75 s at the core (excluding the stutter).
  - r3 about 1.5 s in the intro, about 1.0 s in the main section.
- **Continuity under fast cutting:** every shot *moves* (a glide). Consecutive shots alternate scale (wide → detail → wide) and often motion direction, so cuts read as steps, not jumps.
- **Pattern breaks that matter:**
  - r1: the 2.8 s door hold (it slows you down for the logo).
  - r2: the stutter (it speeds you up for the drop).
  - r3: the silence (a reset).
- **10 strongest decisions:**
  1. r2's stutter montage right before the drop: a preview of the whole tour in 0.8 s.
  2. r3's silence breath at 17–19 s.
  3. r1's etched-logo door as the closer.
  4. r2's loop ending through the same glass.
  5. r3's whips carrying motion through the cut.
  6. r3's push through the entrance.
  7. r1's beat-perfect cutting at 63 bpm, which feels like walking pace.
  8. All three: wide/detail alternation.
  9. r3's rack focus through plants for depth.
  10. All three: the logo in the first second.
- **Weaknesses:**
  - r1's middle is uniform: no accent between 2.3 s and 14.9 s.
  - r2's person in the mirror at 5.2 s is a distraction.
  - r3 at 55 s is long for a tour; the main section repeats operatory wides.
  - None of them has a CTA.

## 5. Visual and motion system

- **Lenses:** wide (about 16–24 mm full-frame equivalent) for rooms with straight verticals; about 35–50 mm feel for details. Medium depth of field; r3 adds shallow foreground macro (rack focus).
- **Light:** practicals and coves are always on; daylight from windows. r1 soft and high-key; r2 warm practicals; r3 mixed cool daylight and warm spots.
- **Grade:**
  - r1: lifted blacks, low saturation, warm-pink mids.
  - r2: warm mids, clean whites.
  - r3: teal shadows, muted saturation, deep black point, a vignette.
- **Graphics:** none except the logo. Typography only on end frames: r1 thin geometric sans with spaced caps; r2 and r3 script signatures.
- **Motion rulebook** for our versions:
  1. Every shot glides: a 5–8% push or a 20–40 px drift, eased.
  2. Cuts land on beats; transitions (r3) peak on the beat.
  3. Whips are 5 frames out and 5 frames in. Blur length is proportional to speed, the outgoing shot accelerates, the incoming one decelerates, with a 4% scale bump.
  4. Push-throughs are a 5+5-frame zoom blur.
  5. A rack focus opens defocused and resolves over 18 frames.
  6. No text over footage; the clinic card does the talking.

## 6. Sound and rhythm

- **r1:** a soft piano/pad piece with a pulse every 0.95 s. Fuller from 10 s, decaying after 19.5. Cuts sit on the pulse (Δ ≤ 1 frame on most).
- **r2:** 161.5 bpm. A quiet intro to 4.4 s, a riser into the drop at 5.15, steady groove. Cuts every 2 beats.
- **r3:** about 120 bpm cinematic electronic. Accents at 1.18–1.7, 3.69, 5.69 and 7.43 (whips land on these). Drops out at about 17 s, returns at 19, steady until 51.6, final hit at 53.68.
- **Rulebook for ours:**
  - The reference's own track, untouched apart from loudness (−14 LUFS target, −1.5 dBTP) and, for C, one bar-line edit.
  - The clinic card's usual three sounds (whoosh, logo pop, chime) at house levels.
  - No other SFX: none of the references uses any.
- **Instagram risk:** these tracks are someone else's audio and may be muted on upload. If so, pick the same track (or a similar one) from Instagram's library in the app.

## 7. Strengths, weaknesses and opportunities for Dr. Sushma's clinic

**The footage reality:**
- Dr. Sushma's clinic is white walls, frosted glass and mint-green chairs, with an etched tooth logo on the glass door. That's ideal for r1's door closer and r2's glass loop.
- The footage was shot handheld, sideways, at 60p. Some clips have their own pans; few have gimbal-smooth glides, so glides are added in post: an eased push or drift, one Lanczos resample per frame.
- There's no lit logo wall. The analogues are the nameplate (Dr. SRISUSHMA board), the etched glass logo, and the building signboard.
- The low-key "lights on" set (lamp, shade guide, tooth model, light on the chair) is the clinic's most cinematic material. It belongs in the teal version (C).

**Opportunity:** the references end on a logo with no CTA. Ours end on the clinic card with "Book an appointment" and contacts, which is stronger for a clinic.

## 8. Adaptation and footage selection

**Rules applied:**
- No teeth-monitor shots.
- No spray hitting the lit lamp (Dr. Sushma's note, 3 Dec).
- No unidentified people.
- The neighbour's sign is cropped out.
- Staff at the reception desk only small and in the background.

**Scoring** (weighted per the brief: narrative 20, music sync 15, emotion 15, visual quality 10, cinematography 10, editability 10, brand 5, originality 5, licence 5, platform 5). All footage is the clinic's own shoot, so licensing is 10 for every shot. Scores below are the weighted total out of 10.

| Rank | Clip | What | Weighted | Role |
|---|---|---|---|---|
| 1 | 0915 @ 1.4–2.9 | the etched glass door with the clinic's tooth logo | 8.9 | hero / closer (A), opener (B), push-through (C) |
| 2 | 0929 | symmetric wide operatory | 8.6 | the dental payoff |
| 3 | 0917 / 0941 | reception: desk, TV, window light | 8.3 | opener (A, B) |
| 4 | 0997 | the lamp ignites in the dark | 8.3 | C's drop after the bar edit |
| 5 | 1005 / 1009 | shade guide and tooth model in a spotlight | 8.1 | C's detail beats |
| 6 | 0910 | the "Dr. SRISUSHMA" nameplate | 7.9 | the logo-detail beat (A 5.37, B 3.20, C 12.60) |
| 7 | 0925 | operatory with the basin and mirror | 7.8 | wide beat |
| 8 | 0942 / 0943 / 0944 | the idol under the TV | 7.6 | warm accent |
| 9 | 0933 / 0937 / 0972 / 0977 | handpiece holder, console tray, instruments | 7.4 | detail beats |
| 10 | 0991 | the light settling on the empty headrest | 7.4 | C's closer (the approved ending of the "lights on" reel) |

**Rejected:**
- 0952–0954: an unidentified patient.
- 0955–0967 except 0957 @ 35: the teeth monitor is in frame.
- 0986, 0988, 0989: spray on the lamp.
- 0918: a person on the sofa.
- 0938: a person in the background.
- 0909 @ 11.4: black frames.
- 0901: the neighbour's sign in frame.

### The three edits (cut points = the reference's)

**A — "Calm tour"** (ref 1, 20.6 s; airy pastel grade: lifted blacks, warm-pink mids, −18% saturation)
- **0.00 reception 0917 → 2.33 glass corridor 0946 → 3.30 waiting sofa 0916 → 4.30 idol 0942 → 5.37 nameplate 0910:** the walk in, beat by beat, each shot gliding.
- **6.17 frosted rooms 0920 → 7.07 operatory 0929 → 8.10 handpiece holder 0933 → 9.17 operatory with basin 0925 → 10.07 console 0937 → 11.10 operatory 0926 → 12.53 instruments 0977 → 13.87 through the door 0948:** the clinic, wide and detail alternating.
- **14.93 the etched glass door 0915:** held 2.8 s with a slow push and a fade to white at 17.3–17.77.
- **17.77 clinic card on white**, to 20.6.

**B — "Warm tour"** (ref 2, 19.2 s; warm grade)
- **0.00 looking in through the etched door 0915 → 1.63 reception 0941 → 3.20 nameplate 0910:** the quiet intro.
- **4.40–5.17 stutter:** idol, sofa, corridor, operatory, basin room, console, operatory, desk, instruments, 2–3 frames each.
- **5.17 idol and TV (the drop) → then every 2 beats:** operatory 0922, tray 0924, operatory 0931, console 0940, wide through the glass 0947, handpiece holder 0933, operatory 0927, instruments 0973, operatory 0928, low-angle room 0935, idol accent 0943 (0.4 s, the reference's syncopation), reception 0919.
- **14.97 pull back from the glass door 0914** (the loop back to the opening).
- **16.49 clinic card**, 2.7 s.

**C — "Cinematic"** (ref 3, cut to 35.35 s at a bar line, 25.67 → 45.67; teal grade, low-key set crushed with teal shadows)
- **Intro, with whips and push-throughs on the reference's transition beats:**
  - signboard 0905 → *whip* → the building 0902 → *push* → through the etched glass door 0915 → *push* → operatory 0929
  - → *whip* → handpiece holder 0933 → *whip* → reception 0919 → *whip* → waiting 0916 → *whip up* → idol 0942 → *push* → nameplate 0910
  - → *whips* → operatory 0930, glass rooms 0920, basin room 0925 → whip montage (console, instruments, operatory)
- **16.80 the breath:** a slow pan across the operatory 0931 while the music drops out.
- **19.50 calm, rack focus:** tray 0923 → instruments 0972 → operatory 0927 → console 0939 → through the door 0948.
- **25.67 (the bar edit, the reference's 45.67):** the lamp ignites 0997 → shade guide 1005 → tooth model 1009 → Dr. Sushma at the lamp 0957 → glove on the handpieces 1003 → light settles on the empty chair 0991.
- **31.60 clinic card**, 3.75 s.

## 9. Production checklist (what better footage would add, if there's a reshoot)

- **Critical:** gimbal glides (slow push-ins, lateral slides) of reception, the waiting area and each operatory, at 4K 24/30p, landscape-free, phone or camera held upright.
- **High:** the etched door from inside looking out, with a slow pull-back (true loop ending). A lit sign or logo at night outside.
- **Medium:** rack-focus foreground (a plant or the shade guide) with an operatory behind. Dr. Sushma walking through (with consent), with no monitor in frame.

**QC before export:**
- 1080×1920, 30 fps, −14 to −15 LUFS, −1.5 dBTP.
- Every cut on the reference's frame.
- No monitor, no spray on the lamp, no stray people, no neighbour's sign.
- The card readable for at least 2.7 s.

## 10. Confidence report

| Conclusion | Confidence | Evidence |
|---|---|---|
| Cut times | High | frame-difference peaks, checked on 15–30 fps sheets |
| Tempos and beat grids | High (r2, r3), Medium (r1: slow piece, 3 tracked beats; the onset peaks every 0.95 s are consistent) | librosa |
| r3 silence breath (17–19 s) | High | RMS −49 dB at 17 s |
| r2 stutter is 9 shots | High | 30 fps sheet 4.2–5.6 s |
| Grade descriptions | Medium | screen-recording compression shifts colour |
| Lens and focal-length feel | Low–Medium | inferred from perspective |
| Ramp curves of r3's whips | Medium | blur frames visible; exact easing not measurable at this resolution |
| Our footage can match the references' production value | Medium | the space is clean and bright, but handheld; the simulated glides close most of the gap, a gimbal reshoot would close the rest |

## v2 (3 Dec, after the previews)

**User's notes:**
- C's transitions don't look like the reference ("swap"). Make it calmer, more cinematic, and use more of the dark and light clips.
- Drop the paper nameplate.
- Show only Dr. Sushma's part of the building, not the pet clinic below.
- B: shorten the closing door and get to the card sooner.
- Master all three at the highest quality.

**Ref 3's transition, re-measured at 30 fps:**

| Cut | Outgoing shot, last frames | The cut | Incoming shot |
|---|---|---|---|
| 1.67 | The sign shot's own move speeds up over about 6 frames and drifts; motion blur only on the last 3 (1.57–1.63) | clean hard cut | the building, already moving slowly, decelerating; no blur |
| 3.63 | The entrance push accelerates; 2 frames of strong zoom blur (3.57–3.60) | hard cut | the interior dolly, settling |
| 5.63 | The operatory shot ramps; 3 blurred frames (5.50–5.60) | hard cut | holders, clean |

- The picture never slides off-screen and there's no dissolve. My v1 whips translated the frame by 55% of its width, which is what read as a "swap".

**Rebuilt as `ramp` (build.py, `render_shot`):**
- **Outgoing shot:** its own footage time-ramps up to 4× over its last 7 frames, blending every source frame it skips (real motion blur from the shot's own movement). The push accelerates by +20% zoom (plus a 6% lateral drift for `rampL` / `rampR`), with zoom blur on the last 3 frames.
- **Incoming shot:** arrives at 3× with +12% zoom and settles over 7 frames.
- **The cut:** a clean hard cut between them.

**C v2:**
- **Intro:** the intro cuts sit on the reference's measured transition frames (1.67, 3.63, 5.63) and its accents (7.43, 9.20, 10.68, 12.19, 13.70, 15.05, 16.21). Every shot plays at 0.6× (calmer).
  - signboard 0905 → building 0902, cropped to Dr. Sushma's floors and sign → etched glass door 0915 → operatory 0929 → reception 0941 → waiting 0916 → idol 0942 → basin room 0925 → handpiece holder 0933 → wide through the glass 0947 → instruments 0972
- **The breath** (17.43): a slow pan across the operatory, 0931.
- **Calm section:** water filling the cup 0993 (rack focus) → the light glides onto the chair 0990 → shade guide in its spotlight 1006 (rack) → gloved hand and instruments under the lamp 1002 → the mirror in silhouette 0980.
- **After the bar edit:** the lamp ignites 0998 → the tooth model turns 1011 → Dr. Sushma at the lamp 0957 → glove on the handpieces 1003 → tooth model 1009 → the light settles on the chair 0991 → card at 31.60.
- The nameplate (0910) is out.

**B v2:** the closing door is 0.77 s (2 beats), so the card comes in on the beat at 15.74 and runs 3.46 s.

**Delivered (3 Dec):**

| Reel | Length | MASTER | share |
|---|---|---|---|
| A Calm | 20.6 s | 254 MB, CRF 6 | 36 MB |
| B Warm | 19.2 s | 243 MB, CRF 6 | 34 MB |
| C Cinematic | 35.35 s | 339 MB, CRF 8 | 57 MB |

- C's master at CRF 6 was 421 MB, over the app's 400 MB upload limit, so it was re-encoded at CRF 8 (`MCRF=8 bash build.sh C`). It's still visually lossless.
- Loudness: −12.4 to −13.6 LUFS, −1.5 dBTP.

**Compact masters (user: smaller files without losing quality):**
- Encoded from the same lossless edit with x264, CRF 12, preset slower, AAC at 320 kb/s.
- Sizes: A 92 MB (was 254), B 93 MB (was 243), C 153 MB (was 339).
- Measured against the lossless edit:

| Reel | Compact master | Original master |
|---|---|---|
| A | PSNR 49.7 dB, SSIM 0.992 | 55.3 dB, 0.998 |
| C | PSNR 49.5 dB, SSIM 0.992 | 52.9 dB, 0.996 |

- Above about 45 dB the difference can't be seen.

Files: `*_MASTER_compact.mp4`.
