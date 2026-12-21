# Reference breakdown: "lights on" dental reel (10.03 s) → Dr. Sri Sushma remake

**Sources.** The reference is the user's upload: 528×936, 30 fps, 10.03 s, mono AAC.

**Method.**
- **Cuts:** found by histogram and pixel difference, then checked frame by frame against a 6 fps contact sheet.
- **Palette and exposure:** measured per shot with k-means and luminance percentiles.
- **Audio:** measured with `earshot describe` / `earshot timeline`.

**How to read the labels.**
- *Observed* = measured or seen in the frames.
- *Likely / possibly* = inference.

The remake, `DrSushma_LightsOn_v3_1080x1920_30fps_*`, is built by `build.sh` in this folder.

---

## 1. High-level creative read
- **Format:** Instagram Reel / short, 9:16, 10 s. It is a brand-mood teaser for a dental clinic, not an explainer.
- **Audience:** local patients deciding where to go, especially anxious ones. The film sells calm, precision and hygiene before it ever shows treatment.
- **Core promise:** "Every detail is prepared for you." The care starts before you sit down.
- **Emotions:**
  - Primary: calm anticipation.
  - Secondary: trust (precision, cleanliness) and a soft wonder at the light coming on.
- **Tradition:** chiaroscuro product-film language (luxury watch and perfume ads) applied to a clinic. Low-key, single hard source, gloved hands as the only "actor" until the reveal.
- **Concept in one sentence:** the clinic wakes up in the dark, one instrument and one light at a time, until the lamp switches on and a dentist is at work.
- **Big idea:** withhold the face and the room. Show only hands, tools and light, so the reveal (a bright, human, working clinic) lands as a release.
- **Why it works:**
  - Mystery from frame 1: near-black with one glint makes you lean in.
  - Every cut lands on a piano note.
  - One literal "lights on" moment pays the darkness off.
- **Why it partly doesn't:**
  - No hook text and no offer.
  - The logo holds for only 0.46 s, too short to read.
  - The first shot is 3.8 s of near-black, which risks a scroll-past on mute.
- **Intended end feeling:** "This place is precise and calm," plus brand recall from the logo.

## 2. Narrative and information architecture

| Time | Section | Narrative job | Emotional job | Visual motif | Audio motif |
|---|---|---|---|---|---|
| 00:00.00–03.83 | **Darkness** | establish "before opening"; hands and tools only | curiosity, stillness | near-black, cool rim light on a gloved hand and handpieces (mean luma 10/255) | three sparse celesta notes (0.18, 1.14, 2.18 s) |
| 03.83–06.10 | **Preparation** | precision objects, one per cut, each in its own pool of light | quiet focus | hard top-down spot on teal (instrument row), backlit silhouettes | notes every ~0.5 s (4.24, 4.60, 4.97, 5.47 s): the rhythm doubles |
| 06.10–06.87 | **The light comes on** | turning point: the operatory lamp ignites | release, wonder | lamp flare blooms to white | phrase change (section break measured at 6.15 s) |
| 06.87–07.90 | **Last touch** | a final instrument is set in the light | settled, ready | gloved hand in a teal pool | grand-piano phrase starts |
| 07.90–09.57 | **Reveal** | first human face: a masked dentist treating a patient in a bright room | trust, warmth | full exposure, warm skin vs teal chair (mean luma 81) | sustained piano notes |
| 09.57–10.03 | **Brand** | logo on white | recall | white card, blue logo | last bell note, 9.73 s |

**Beat map.**
- 0–3.8 hook (what is this?)
- 3.8–6.1 escalation (faster cuts, more light)
- 6.1–6.9 turn (the lamp)
- 6.9–7.9 breath
- 7.9–9.6 payoff (people, brightness)
- 9.6–10.0 sign-off

**What changes and what stays.**
- Exposure rises across the film: luma 10 → 20 → 27 → 43 → 28 → 26 → 81 → 226.
- Shot length shortens and then relaxes.
- What stays consistent: gloves, cool teal light and the slow drift of the camera.
- What keeps you watching:
  - each shot answers "what's being prepared?" with one object;
  - the lamp shot promises "now we'll see";
  - the reveal delivers.

## 3. Shot-by-shot deconstruction
*(Camera, lens and source are inferences from the frames. Remake shots are the clinic's own clips, MVI_xxxx.)*

**SHOT 1** · 00:00.00–00:03.83 · 3.83 s
- **Framing:** ECU insert of a gloved hand and dental handpieces in a holder.
- **Action:** the hand drifts toward the handpieces and hovers.
- **Camera:** high three-quarter angle at chest height.
- **Lens and focus:** likely a phone main lens (~26 mm equivalent), shallow by darkness rather than aperture.
- **Movement:** very slow handheld or gimbal drift with a slight push.
- **Lighting:** one cool source from frame left or top. Everything else falls to black; crushed blacks (53% of pixels ≈ #000001).
- **Palette:** black, gunmetal #31393A, steel-blue highlight #7F9397.
- **Graphics:** none. A small UI glyph (bottom right) comes from the platform.
- **Sound:** celesta notes at 0.18, 1.14 and 2.18 s.
- **Purpose:** hook by withholding.
- **Removing it** would lose the dark-to-light arc.
- **Difficulty:** easy.
- **Recreate notes:** expose for the highlight on the glove and let the room go black. Grade blacks to 0 and add a vignette.
- **Remake (v2, the user's pick):** MVI_1003 from 0.86 s, the glove resting on and tapping the handpieces in their holder.
  - The in-point puts the glove's grip and touch on the piano notes at 0.14 s and 1.14 s, with a third touch near the 3.2 s note, so touch and note arrive together as in the reference.
  - It's pushed in 12% from the bottom-right so the screen in the top-left corner stays out of frame.
  - Graded low-key: brightness −0.16, gamma 0.66, contrast 1.35, cool shadows, vignette.
  - v1 used MVI_0987.

**SHOT 2** · 03.83–04.93 · 1.10 s
- **Framing:** insert of a gloved hand touching a row of instruments/burs on a tray in a hard, bright rectangular spot. The pool is teal and white (#78CAD5); the surround is black (#02070C, 89%).
- **Camera:** top-down, about 45°, static.
- **Purpose:** the first "precision object". The pool of light reads like a product shot.
- **Difficulty:** easy with a snoot or torch.
- **Remake:** MVI_1006 from 2.6 s, the VITA classical shade guide in a hard spot on black. The team shot this in the same style, and it carries the same "precision" meaning.

**SHOT 3** · 04.93–05.50 · 0.57 s
- **Framing:** MS silhouette of an arm reaching up to the dental lamp, backlit against a grey wall.
- **Camera:** low angle.
- **Purpose:** introduces the lamp (the setup for shot 5).
- **Remake:** MVI_0996 from 0.55 s, a hand on the lamp handle, backlit, graded dark.

**SHOT 4** · 05.50–06.10 · 0.60 s
- **Framing:** gloved hands in side light against a grey wall (gloving up, or a hand gesture).
- **Purpose:** the human preparing; rhythm accent.
- **Remake:** MVI_0980 from 1.0 s, a silhouetted hand holding a mouth mirror under the lamp.

**SHOT 5** · 06.10–06.87 · 0.77 s
- **Framing:** the operatory lamp from below, switching on. A bloom flares to white over about 6 frames (p95 luma 131).
- **Purpose:** the turning point; the literal "lights on".
- **Transition in:** a hard cut on the phrase change.
- **Remake:** MVI_0997 from 2.12 s, the clinic's own lamp igniting, with a real lens flare.

**SHOT 6** · 06.87–07.90 · 1.03 s
- **Framing:** a gloved hand places instruments in a teal pool (#90E6D3) on black.
- **Purpose:** a breath after the flash.
- **Remake:** MVI_1002 from 4.4 s, a gloved hand at the instrument tray beneath the lit lamp.

**SHOT 7** · 07.90–09.57 · 1.67 s
- **Framing:** MS of a masked dentist working on a patient. Normal, warm-neutral grade (#8B7A70 skin and wall, teal chair #419C9E).
- **Camera:** eye level, slight handheld.
- **Purpose:** payoff: people, care, a working clinic.
- **Remake (v3, final):** MVI_0991 from 3.9 s at 1.6×, with no person in shot. The lamp's beam glides up the empty patient chair and settles on the headrest just as the clinic card pops in.
  - The meaning: the light that switched on in shot 5 is for you, so your chair is ready. It pays off the "lights on" arc.
  - The top of the frame fades to black, hiding the counter and its laptop, and a vignette keeps the eye on the lit headrest.
  - v1 used MVI_0960 (teeth monitor in frame); v2 used MVI_0957 (Dr. Sushma at the lamp). The user preferred neither.

**SHOT 8** · 09.57–10.03 · 0.46 s
- **Framing:** white end card with a blue tooth logo, "SMILE & TEETH / DENTAL AESTHETICS" (#FAFBFB ground, #2189CD logo).
- **Remake:** the Dr. Sri Sushma clinic card used in every Dr. Sushma reel (`endcard/`, unchanged). It pops up over the reveal's last frame and holds for 4 s, so the phone, website and address can be read.

## 4. Editing grammar and rhythm

| Time | Length | Visual energy | Audio energy | Cut type | Purpose |
|---|---:|---|---|---|---|
| 0.00 | 3.83 | very low | sparse notes | open | hook by mystery |
| 3.83 | 1.10 | low–mid (hard spot) | note 4.24 | hard cut | first object |
| 4.93 | 0.57 | low | note 4.97 | hard cut on note | lamp setup |
| 5.50 | 0.60 | mid | note 5.47 | hard cut on note | human hands |
| 6.10 | 0.77 | **peak** (flare) | phrase change 6.15 | hard cut | turn |
| 6.87 | 1.03 | low | bell 6.86 | hard cut on note | breath |
| 7.90 | 1.67 | high (bright) | piano 8.06 | hard cut | reveal |
| 9.57 | 0.46 | white | bell 9.73 | hard cut | brand |

- **Shot lengths:** average 1.25 s. The longest is the opening (3.83 s); the shortest is shot 8 (0.46 s), or shot 3 (0.57 s) among footage shots.
- **Pacing:** slow → fast (0.57–0.60 s middle) → slower → stop.
- **Cut grammar:**
  - Every cut is a hard cut, and every cut lands within ±1 frame of a piano/celesta onset (4.97, 5.47, 6.15, 6.86 s). The edit follows the music's notes, not a beat grid; the track has no steady beat (pulse clarity 0.00).
  - No J/L-cuts, no dialogue.
  - Motion continuity comes from the same direction of reach (hands enter from the left or bottom).
- **The rule:** one object per shot, one light per shot. It breaks exactly once, at the reveal, where the whole room is lit, and that break is the point.

## 5. Transition forensics
All seven transitions are **hard cuts**, and all are audio-led (cut on a note).
- **06.10 → lamp:** connector is light itself. The outgoing shot is dark hands; the incoming shot grows to white. It works like a flash transition without an effect.
- **07.90 → reveal:** the exposure jump (luma 26 → 81) is the transition. It acts as a "smash to light".
- **09.57 → white card:** exposure jumps again to white (226). It's a clean brand stop.
- **Recreate:** cut on the waveform peaks of the notes. Don't use dissolves; let exposure do the transitional work.
- **Remake:** the same cut frames (30 fps: 115, 148, 165, 183, 206, 237, 287). The card uses the clinic card's own pop-up.

## 6. Camera, lens and movement
- **Movement:** all shots are handheld or gimbal with a slow drift or push (≤5% over the shot). No whips, no zooms, no rack focus is visible.
- **Lens:** a phone or small-sensor main lens is likely. Wide-ish (~24–28 mm equivalent) and close to the subject.
- **Frame rate:** 30 fps delivery. No slow motion is visible.
- **Exposure:** exposed for the highlights, with the sensor's noise floor crushed in the grade.
- **Remake:**
  - The clinic's clips are 1080p59.94, shot with the camera held sideways, so they are turned upright (`transpose=2`) and cut to 30 fps.
  - Each shot gets a 4% digital push over its length to match the drift.

## 7. Visual design system
- **Palette (measured):**
  - blacks #000001 / #0B0C0D / #02070C;
  - steel #31393A / #7F9397;
  - teal light #78CAD5 / #90E6D3 / #1E3D3B;
  - skin and wall at the reveal #8B7A70;
  - chair teal #419C9E;
  - brand white #FAFBFB with blue #2189CD.
- **Temperature:** cool (teal/cyan) throughout the dark section, warmer at the reveal. That is the emotional "warming up".
- **Contrast strategy:** extreme low-key (mean luma 10–43), then normal exposure (81), then white (226).
- **Lighting:** one hard source per shot (a snoot or torch, the lamp itself, or a window backlight).
- **Texture:**
  - Compression grain only.
  - Natural bloom on the lamp shot.
  - Vignette (likely added) on the dark shots.
- **Typography:** none until the logo. The logo is a sans-serif wordmark.
- **Motif:** gloved hands + light. Blue nitrile gloves are the only saturated colour before the reveal, and they rhyme with the blue logo.
- **AI fingerprints:** none observed. Hands, instruments and reflections are temporally stable.

## 8. Audio and sound design
- **Music:** a solo piano/celesta piece, melancholic-dreamy, with no beat.
  - Notes: 0.18, 1.14, 2.18, 3.23, 4.24, 4.60, 4.97, 5.47, 6.14, 6.86, 7.69, 8.06, 8.86, 9.29, 9.73 s.
  - Two sections: an electric-piano/celesta part from 0 to 6.15 s, then grand piano from 6.15 s.
  - Loudness −15.7 LUFS, LRA 1 LU (flat and intimate).
- **SFX, foley, voice:** none detected.
- **Mix hierarchy:** music only.
- **Audio/visual sync:** the cuts sit on note onsets, and the phrase change at 6.15 s is the lamp turning on.

**Remake audio:**
- The reference's own track, uncut, from 0 to 10.0 s (the user asked for the exact music).
- Under the 4 s end card, the track's opening phrase plays again with a 0.45 s triangle crossfade, then fades out over 1.4 s.
- Mastered to −14 LUFS / −1.5 dBTP.
- No added SFX: the reference has none, and the brief was "exact music".

**Before posting:** Instagram may mute music copied out of another video. Add the same track from Instagram's library if that happens.

## 9. Motion-graphics reconstruction
There are no motion graphics in the reference beyond the static logo card.
- **ELEMENT 1** (09.57–10.03): white solid, logo image centred at about 40% height, no animation. Recreate with a white solid and a logo PNG. A common mistake is to hold it for less than about 1.5 s, which makes the brand unreadable.
- **The remake's element:** the established Dr. Sushma card (`endcard/card.html`, a pure function of time), rendered at 2× and downscaled.
  1. It scales from 12% to 100% with overshoot over the last frame.
  2. The logo bursts in, and the name pill opens.
  3. "Act Early… Choose Wisely!" appears.
  4. BOOK AN APPOINTMENT WITH US appears.
  5. Then Dr. Sri Sushma, MDS, then the phone, website and address lines, then social icons.

## 10. Production forensics

| Element | Assessment | Evidence |
|---|---|---|
| Shots 1–6 | **filmed** practical, phone-class camera, likely | stable hands and reflections, real lamp bloom, compression noise in the blacks |
| Shot 7 | **filmed** | consistent faces and gloves; slight handheld |
| Logo card | static graphic | flat white, aliased edges |

- **Grade:** heavy, likely a curves crush plus a vignette.
- **AI generation:** not indicated (uncertain only in that the source is only 528 px wide).

## 11. Remake blueprint (what was built)
- **Brief:** "Before you arrive, the clinic gets ready for you." Dr. Sri Sushma Multispeciality Dental Clinic, using its own footage from 27 Nov.
- **Shot list and timing:** as in section 3, on the reference's exact cut frames, about 13.6 s in total with the card.
- **Grade recipe (dark shots):**
  - `eq contrast 1.35, saturation 0.85, brightness −0.02…−0.20, gamma 0.62…0.90` (per shot, so they match);
  - `colorbalance` shadows toward cyan/blue;
  - `vignette PI/3.2`.
- **Grade recipe (reveal):** contrast 1.06, saturation 1.08, a slight warm highlight.
- **Camera:** clips turned upright, 4% push per shot.
- **Audio:** section 8.
- **Export:**
  - 1080×1920, 30 fps, H.264 High, BT.709.
  - MASTER at CRF 12 (AAC 320k); share copy at CRF 18 (AAC 256k).
  - Loudness −14 LUFS.
- **Execution checklist:**
  1. Cut the clips at the reference's frames.
  2. Turn them upright.
  3. Grade.
  4. Add the push.
  5. Concatenate.
  6. Grab the last frame for the card.
  7. Render the card.
  8. Join picture and card.
  9. Lay the music and its extension.
  10. Normalise, encode, and check frames and loudness.

## 12. Editor's notes
**10 craft decisions in the reference**
1. It opens in near-black.
2. One object per shot.
3. One light per shot.
4. Cuts on notes.
5. Shots shorten in the middle.
6. A literal "lights on" turn at the phrase change.
7. Faces are withheld until the reveal.
8. The colour temperature warms at the reveal.
9. No text.
10. A white brand stop.

**5 techniques worth stealing**
1. Exposure as the transition.
2. Cutting on melodic onsets instead of beats.
3. Gloves as the colour thread.
4. A practical light switching on as the turning point.
5. Showing the patient's point of view at the reveal.

**5 weaknesses or missed opportunities**
1. A 3.8 s dark opening on mute.
2. A logo too short to read.
3. No call to action.
4. No sound design at all, so the lamp ignition is silent.
5. No clinic name before the last half-second.

**Improvements (the remake addresses 2, 3 and 5)**
1. A 4 s readable card with phone, website, address and "Book an appointment".
2. The clinic's real doctor at the reveal.
3. Optional additions: a soft click or hum under the lamp ignition; a one-line hook ("Your chair is ready.") for mute viewers.

**Adapting the style to another subject:** keep the grammar (dark, one object, one light, cut on notes, then a bright reveal) and swap the objects. For example, a salon (scissors, mirror light) or a cafe (machine, steam, first cup).

**Editorial philosophy:** precision is shown, not claimed. The film is patient with darkness so that light means something. Each cut is a single, clean object placed on a note, and the human face is the reward at the end. Calm is the product.

**Brief for an editor:**
- Make a 10 s low-key teaser.
- Six 0.6–3.8 s inserts of gloved hands, instruments and the lamp, each lit by a single hard source on black, cut on piano notes.
- The lamp turns on at the phrase change.
- Reveal the dentist and patient in natural light for 1.7 s.
- End on the clinic card.
