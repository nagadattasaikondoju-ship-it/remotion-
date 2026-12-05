# Sage by Raghava: 4 BHK villas walkthrough, editing contact sheet

**Source:** `ref/sage.mp4`, a 480p (854×480, 30 fps) web download of the 3:15.5 walkthrough film. It's a full CGI architectural-visualisation render.

**How it was measured:**
- **Cuts:** frame difference on every frame (5,864 frames). Times are ±1 frame.
- **Camera moves:** ORB feature tracking between 25% and 75% of each shot. Push/pull is in % scale per second, truck/pan in px/s on the 854 px frame, and orbit as image rotation.
- **Audio:** earshot (loudness, sections, event tags, speech detector) and librosa (beat grid).
- **Look:** contact sheets at 1 fps plus one still per shot (`out/Sage_shot_contact_sheet.jpg`).

**UNCERTAIN:**
- Fine text on the map and end card, because the source is 480p.
- The render engine.
- The original master's frame rate and colour space.

---

## Global read

| Item | Finding |
|---|---|
| **Format** | 16:9, 30 fps (as delivered), 3:15.5, 45 shots |
| **Average shot length** | 4.3 s. The core grid is **3.6–3.8 s = 2 bars at 130 BPM** (1 bar = 1.846 s). Long-take exceptions: S03 11.2 s, S10 7.3 s, S40 9.2 s, S43 7.5 s |
| **Camera language** | 100% slow synthetic dolly / drone moves, no handheld. Typical push 1–3%/s; trucks and pans 5–30 px/s (0.6–3.5% of the width per second); aerial orbits 3–4.6°. Every shot moves; none is locked off except the end card |
| **Transitions** | Hard cuts on the bar, plus **dip-to-black** (6–8 frames) at section changes: 3.8, 11.1, 33.6, 74.2, 102.6, 174.1. One **architectural wipe** through timber fins into the interior (S18). Fade to black into the map (2:54) |
| **Story arc** | Brand → sunrise aerial → arrival boulevard → landscape amenities (day) → villa exterior and interior → clubhouse (dusk) → evening and night community → connectivity map → logo → legal end card. **The day runs sunrise → golden → dusk → night**, which is the film's emotional spine |
| **Audio** | **Music only: no voiceover, no foley, no ambience** (speech probability 0.01 throughout). A licensed "inspirational corporate" cue at ~130 BPM in five sections. Integrated −14.0 LUFS, **true peak −0.1 dBTP (too hot: risk of overs after platform re-encode; master to −1 dBTP)**, LRA 12.7 LU |
| **On-screen text** | **None during the walkthrough**: no amenity labels, no specs. Text appears only on the brand wall (S01, in-render), the map (S42), the logo (S43) and the legal end card (S45: office address, TS RERA no. P01100008686, HMDA ref, site address, phone, web) |

### Music map (earshot sections, measured)

| Time | Section | Level | Picture it carries |
|---|---|---|---|
| 0:00.0–0:26.3 | Intro: plucked synth arpeggio and a light beat. Lead-in 1.1 s; **stop-down 0:09.4–0:11.1** (1.7 s) | −23 LUFS | brand wall, sunrise aerial; the gap lands on the dip-to-black at 11.1 → arrival boulevard |
| 0:26.3–1:14.3 | Main theme: strings ensemble, confident. Stabs at 0:33.5 and 0:53.8 | −16 LUFS | landscape amenities |
| 1:14.3–1:39.7 | Darker string variation; stab plus riser at 1:14.3 | −14 LUFS | villa exterior and interior (the riser lands on the villa reveal S16) |
| 1:39.7–2:16.8 | Tender and tense strings; risers at 1:51.2 and 2:06.0 | −15 LUFS | clubhouse |
| 2:16.8–3:03.4 | Climax: orchestral percussion, **cinematic boom at 2:17.0** | −12 LUFS (loudest 2:57.5–3:00.5) | evening, night, aerial, map |
| 3:03.4–3:05.0 | Stop-down 1.65 s | — | the 3D logo forms |
| 3:05.0–3:08.0 | Three booms (3:05.2, 3:05.8, 3:06.2) | — | logo lands |
| 3:08.0–3:15.5 | Tail and digital silence | — | end card |

---

## A. Establishing and brand (0:00–0:22.5)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 01 \| 00:00.0–00:03.8** | MCU of the stone monument wall with backlit brass "sage by RAGHAVA" lettering; a raking warm light band sweeps across the stone. Slow push-in (+1.7%/s) with a slight downward drift | 1.1 s silent lead-in, then glockenspiel and pluck notes (0:01.9, 0:02.3) | Opens on picture; **dip-to-black 3.83–4.10** (8 frames) | Night, low key: warm 2700–3000 K practical glow on dark stone, crushed blacks | Brand lettering is part of the render (diegetic logo). *Rec:* none; let the brand breathe |
| **Sheet 02 \| 00:04.1–00:11.1** | Aerial XWS, sunrise over the villa community and green belt; sun flare top-centre. Drone push (+2.8%/s) with a slow left yaw | Arpeggio builds; **music stops at 0:09.4** (1.7 s gap) | 7.2 s establishing hold; **dip-to-black 11.07–11.27** on the musical gap | Golden hour backlight, warm highlights, cool haze in the shadows; heavy atmospheric depth | *Rec:* project lower third "Sage by Raghava · 4 BHK Premium Villas" at 0:06, 1.5 s in / 3 s hold |
| **Sheet 03 \| 00:11.3–00:22.5** | WS arrival boulevard: a long lateral **truck left** (image +37 px/s) along the frontage. A white sports car passes, then the bus shelter, the "sage" signage wall and boundary planting. Strong foreground parallax | Re-entry hit at 0:11.6; pluck theme continues; note at 0:18.8 | **11.2 s single take** (the longest landscape shot); hard cut out | Clean mid-morning daylight about 5600 K, neutral whites, saturated foliage | *Rec:* geo tag "Kollur, Hyderabad" (from the end-card site address) at 0:13 |

## B. Landscape and outdoor amenities, day (0:22.5–1:14.4)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 04 \| 00:22.5–00:26.1** | Low-angle WS villa row, street level, timber-clad facades, car in the driveway; slow crane-up with a slight right drift | Onset 0:22.5 (cut on it) | 3.6 s (2 bars) | Warm golden side light, long shadows | *Rec:* "Villa Row · G+2 4 BHK" tag |
| **Sheet 05 \| 00:26.1–00:29.8** | MS water feature: a sculpted fountain jet in a black stone channel, path leading off, villas behind; gentle push (+1%/s) | **Section change 0:26.3**: strings enter | Cut on the downbeat 26.17 | Dappled daylight, specular water highlights | *Rec:* foley of running water (see the audio section) |
| **Sheet 06 \| 00:29.8–00:33.6** | High-angle WS stepped landscape terraces and walkway, villa edge in frame left; slow push and yaw | Strings; **stab 0:33.5** | **Dip-to-black 33.6–33.83** on the stab | Bright day, rich greens | — |
| **Sheet 07 \| 00:33.8–00:37.2** | WS kids' play zone: a pink rubberised track looping through trees; slow truck | Main theme | 3.3 s | Soft day, magenta accent against green | *Rec:* "Kids' Play Zone" |
| **Sheet 08 \| 00:37.2–00:40.9** | MWS curved timber-canopy pavilion with hanging swings and seating; push (+2.5%/s) | — | 3.7 s | Warm under-canopy fill | *Rec:* "Swing Pavilion" |
| **Sheet 09 \| 00:40.9–00:44.6** | Top-down aerial **orbit (+4.6°)** over a parametric pink skywalk loop with white ribbed shell canopy wrapped around a tree | Onset 0:40.7 | 3.8 s; the orbit gives the fastest perceived motion in section B | High sun, hard shadows; the magenta deck pops | *Rec:* "Elevated Sky Walk" |
| **Sheet 10 \| 00:44.6–00:51.9** | Ground-level walkway, sculpture (animal figure) in a planted court, residents walking; slow push (+3.4%/s) with a drift | Onsets 48.2, 50.2 | 7.3 s (4 bars): a breather | Dappled tree light | *Rec:* "Sculpture Garden" |
| **Sheet 11 \| 00:51.9–00:55.7** | Top-down **pickleball / tennis court** framed by tree canopy; slow crane-down | Stab 0:53.8 | 3.7 s | Bright overhead sun, blue court | *Rec:* "Pickleball Court"; foley of a ball pop |
| **Sheet 12 \| 00:55.7–01:01.1** | WS futsal / football lawn, players, goal in the foreground; near-static (−0.8%/s pull) | — | 5.4 s (3 bars) | Daylight, saturated lawn | *Rec:* "Turf Arena"; foley of a distant kick and calls |
| **Sheet 13 \| 01:01.1–01:06.7** | WS timber pergola on a lawn, residents seated, textured stone wall; slow push | — | 5.6 s | Soft afternoon light | *Rec:* "Party Lawn & Pergola" |
| **Sheet 14 \| 01:06.7–01:10.5** | WS plaza: circular planter, sculptural stone seats, elevated walk behind; truck (+24 px/s) | — | 3.8 s | Overcast-soft daylight | — |
| **Sheet 15 \| 01:10.5–01:14.4** | Low-angle timber deck walkway with a slatted screen, villas behind; truck right (−15 px/s) | Stab and riser 1:14.2 | **Dip-to-black 74.17–74.43** on the stab | Back-lit sun flare through the trees | *Rec:* "Walking & Jogging Trail" |

## C. Villa exterior and interior (1:14.4–1:42.9)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 16 \| 01:14.4–01:18.0** | High-angle aerial over a villa corner: terraces, balconies, driveway; **crane-down with a 3.3° orbit** | **Section change 1:14.3**: darker strings, riser | 3.6 s; the villa reveal lands on the riser | Golden late afternoon | *Rec:* "4 BHK Villas · G+2 + Terrace" |
| **Sheet 17 \| 01:18.0–01:21.6** | Frontal elevation of a villa row: timber fins, glass balconies, **cars in the stilt / driveway bays**; slow truck | — | 3.8 s; **dip 81.6–81.7** (3 frames) | Warm daylight, clean whites | **USP: multi-car parking.** *Rec:* callout pins on the bays: "Covered parking · 3+ cars" (confirm the spec with the client) |
| **Sheet 18 \| 01:21.8–01:22.5** | **Architectural wipe**: the camera passes through vertical timber fins (a door or screen) | Continuous strings | 0.7 s wipe (match-move transition from exterior to interior) | Warm wood fill | — |
| **Sheet 19 \| 01:22.5–01:25.4** | Interior foyer: digital lock on a timber door, corridor to the living area, sculpture, floor lamp; push-in through the door (+8.4%/s) | — | 2.9 s | Warm tungsten interior about 3000 K, soft cove light | *Rec:* "Smart Home Entry" |
| **Sheet 20 \| 01:25.4–01:30.5** | **Private pool courtyard**: plunge pool in the foreground, double-height timber soffit, couple on the deck; truck left (−28 px/s) | — | 5.1 s | Mixed: warm interior practicals and cool sky fill | **USP: private plunge pool.** *Rec:* "Private Pool in Every Villa" (verify) |
| **Sheet 21 \| 01:30.5–01:33.7** | Symmetrical one-point perspective down a **lap pool** to the glazed facade; slow push | — | 3.2 s | Cyan water against warm timber, high clarity | Same USP, second angle; no new text needed |
| **Sheet 22 \| 01:33.7–01:36.4** | MS bedroom: sheer curtain foreground, couple at the glass slider looking out; slight tilt | — | 2.7 s | Soft diffuse window light, warm skin | *Rec:* "Master Suite" |
| **Sheet 23 \| 01:36.4–01:40.1** | Low-angle rear elevation: curved balconies, roof garden, family on the balcony; slight pull-out | **Section change 1:39.7** | 3.8 s | Golden-hour rim light | **USP: biophilic roof gardens.** *Rec:* "Terrace Garden" |
| **Sheet 24 \| 01:40.1–01:42.9** | WS pond garden and pavilion, transitioning toward the clubhouse grounds; truck (−29 px/s) | Tender strings | **Dip-to-black 102.63–102.77** | Early dusk, warm lamps on | — |

## D. Clubhouse experience (1:42.9–2:20.7)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 25 \| 01:42.9–01:47.6** | Low-angle hero of the **parametric clubhouse**: flowing white ribbon slabs with LED edge lines, solar pergola roof, external stair; slow orbit (+2.6°) | Riser builds | 4.7 s; the clubhouse is held longer than other shots | **Blue hour**: about 7000 K sky against 2700 K linear LEDs | **USP: parametric clubhouse.** *Rec:* "The Clubhouse · [area] sq ft" (get the figure) |
| **Sheet 26 \| 01:47.6–01:51.1** | Double-height lobby: sculptural reception, organic ceiling cut-outs; slow pull (−1.4%/s) | **Riser 1:51.2** | 3.5 s | High-key white, warm accents | *Rec:* "Grand Lobby" |
| **Sheet 27 \| 01:51.1–01:54.4** | Banquet hall: wave-form timber ceiling, set tables, guests; push (+2.4%/s) | Cut on the riser peak | 3.3 s | Warm 3000 K, golden wood | *Rec:* "Banquet Hall" |
| **Sheet 28 \| 01:54.4–01:58.5** | Lounge: teal parametric wave wall, leaf-form pendant cluster, family; truck (−27 px/s) | — | 4.1 s | Teal against warm floor | *Rec:* "Residents' Lounge" |
| **Sheet 29 \| 01:58.5–02:01.9** | **Tree-trunk column** (timber-stacked, real foliage canopy) as the centrepiece of a lounge; slow drift | — | 3.4 s | Warm, daylight through glazing | **USP: biophilic interior.** *Rec:* "Biophilic Atrium" |
| **Sheet 30 \| 02:01.9–02:05.9** | Bowling alley: LED ceiling lines, lanes, screen, player; slow truck | **Riser 2:06.0** | 4.0 s | Cool-white LEDs, glossy maple | *Rec:* "Bowling Alley"; foley of a strike |
| **Sheet 31 \| 02:05.9–02:09.6** | Indoor **badminton** court, symmetrical; slow push | — | 3.7 s | Clean neutral sports lighting | *Rec:* "Indoor Badminton"; foley of shuttle hits and a squeak |
| **Sheet 32 \| 02:09.6–02:13.3** | **Squash court**, symmetrical, two players; push (+2.9%/s) | — | 3.7 s | High-key white | *Rec:* "Squash Court" |
| **Sheet 33 \| 02:13.3–02:17.0** | **Gymnasium**: rows of treadmills under a skylight, free weights foreground; static | Builds to the drop | 3.7 s | Daylight skylight plus cool LEDs | *Rec:* "Fully Equipped Gym" |
| **Sheet 34 \| 02:17.0–02:20.7** | **Yoga / meditation hall**: curved glazing at dusk, Buddha niche, practitioners; slow pull (−2.1%/s) | **Climax section 2:16.8; cinematic boom 2:17.0** | Cut on the boom | Blue-hour exterior against a warm niche glow | *Rec:* "Yoga & Meditation Deck" |

## E. Evening atmosphere (2:20.7–2:54.2)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 35 \| 02:20.7–02:24.5** | Café / lounge bar, curved ceiling lights, dusk glazing; slight truck | Orchestral percussion | 3.8 s | Warm 2700 K interior, blue exterior | *Rec:* "Café Lounge" |
| **Sheet 36 \| 02:24.5–02:28.1** | Covered amphitheatre / pergola: graffiti mural, festoon lights, hanging blossoms; static-ish | — | 3.6 s | Night: warm string lights, cool fill | *Rec:* "Amphitheatre" |
| **Sheet 37 \| 02:28.1–02:31.7** | Clubhouse **pool at night**, loungers, lit trees; push (+2.3%/s) | **Riser 2:37.3** builds across 37–39 | 3.6 s | Night cyan pool against warm landscape lights | *Rec:* "Infinity Pool" (verify the type) |
| **Sheet 38 \| 02:31.7–02:35.5** | WS evening landscape lawn with villas lit behind; slow push | — | 3.8 s | Night, warm uplights | — |
| **Sheet 39 \| 02:35.5–02:39.2** | Street-level one-point perspective down the villa avenue; car headlights approaching; slight pull | — | 3.7 s | Dusk: headlight flare, warm facade lights | *Rec:* "40 ft Internal Roads" (verify) |
| **Sheet 40 \| 02:39.2–02:48.4** | Aerial **descending orbit (+4.3°) and pull-back** over the clubhouse pool and landscape at night | Percussion climax | **9.2 s (5 bars)**: the showpiece aerial | Night aerial, cyan pool as the focal point | — |
| **Sheet 41 \| 02:48.4–02:54.2** | XWS twilight aerial of the whole community: pink-magenta sky band, lit villas; pull-back (−3.2%/s) | Loudest passage 2:57.5–3:00.5 starts building | 5.8 s; **fade to black 2:54.1** | Magenta / violet sky against warm city lights: bookends the sunrise of S02 | *Rec:* "Total units · Acres" stat card (get the figures) |

## F. Connectivity and outro (2:54.2–3:15.5)

| Sheet # & timestamp | Visual description / camera framing | Audio and music cues | Edit pacing and transition | Colour grade and lighting | Motion graphics / on-screen text |
|---|---|---|---|---|---|
| **Sheet 42 \| 02:54.2–03:00.9** | **2D location map**: teal road network on black, "HYDERABAD" centre, landmark pins (airport, university, lakes, ORR: names UNCERTAIN at 480p), sage logo top left with a pulsing site marker; slow push (+4.4%/s) | Loudest bars | 6.7 s; lines draw on, pins pop | Graphic: teal #2BB5C0 (approx.) on black | Existing: landmark labels. *Rec:* add drive-time tags ("Airport · 35 min") and animate the route from the site pin |
| **Sheet 43 \| 03:00.9–03:08.4** | **3D chrome logo reveal**: extruded "sage" swings in on white, settles, then a light-burst flare | **Stop-down 3:03.4**, then booms at 3:05.2 / 3:05.8 / 3:06.2 | 7.5 s; a camera move on the logo (−26%/s scale settle) | White studio, chrome reflections, bloom on the flare | 3D logo |
| **Sheet 44 \| 03:08.4–03:09.5** | Flat logo frame on grey → dissolve | Tail | 1.1 s dissolve | — | — |
| **Sheet 45 \| 03:09.5–03:15.5** | **Legal end card**: flat teal "sage by RAGHAVA", office address, site address, TS RERA no., HMDA ref, phone, website | Silence (digital, from 3:12.2) | 6.0 s static hold | Light grey card | All mandatory text (RERA). *Rec:* hold at least 4 s for reading; 24 px minimum at 1080p |

---

## Luxury USP highlighting (where, and how)

| USP | Best shots | Treatment |
|---|---|---|
| **Private plunge or lap pools** | S20 (courtyard pool), S21 (symmetrical lap pool), S37 (night pool) | Open the villa section on S21's one-point symmetry (the strongest frame in the film). Slow it to 0.8× and add a 2% push. Water foley and a soft "Private Pool" tag on the left third, away from the vanishing point. |
| **Biophilic design** | S10, S23 (terrace garden), S29 (tree column), S36 (hanging blossoms) | Cut S29 on a downbeat after a hard architectural shot (S28) for contrast. Add a gentle birdsong and wind bed at −30 dBFS so the interiors "breathe". |
| **Parametric clubhouse** | S25 (hero exterior), S26, S28 | Give S25 6 bars, not 2.5: orbit plus the LED edge-light glow. Optional 1–2-frame light-sweep (specular pass) along the ribbons on the beat. Callout: "The Clubhouse · [x] sq ft". |
| **Multi-car parking** | S17 (cars in the bays), S04 | The film never states it. Add 3 pin callouts on the bays (scale-in 8 frames, ease-out) and a spec line. Verify the bay count with the developer before publishing. |
| **Sports and wellness** | S11, S12, S30–S34 | Make a 6-shot rapid montage on beats (1 beat = 0.46 s) for social: court → turf → bowling → badminton → squash → gym, each with its own sound (ball, kick, pins, shuttle, squeak, weights). |

**Do not invent specs:** no unit counts, acreage, distances or "infinity" or "private" claims appear in the film. Get them from the client brochure or RERA filing before writing tags.

## Audio mix balance (score against spatial foley)

The delivered film is **music-only**. For a premium version, add a spatial layer under the score:

| Layer | Content | Level (peaks, dBFS) | Notes |
|---|---|---|---|
| Score | The existing cue (or a re-licensed cue at ~130 BPM) | Integrated −16 LUFS under picture, −14 at the climax | Master to **−1 dBTP** (currently −0.1) |
| Ambience beds | Morning birds and light breeze (S02–S15); pool lapping and distant chatter (S20, S37); interior room tone (S19, S26–S35); night crickets (S38–S41) | −30 to −26 | Crossfade beds over 12 frames at each cut; never under the brand wall or the map |
| Diegetic foley | Fountain water (S05), car pass-by (S03, S39; Doppler panned L→R with the truck), ball and kick (S11, S12), bowling strike (S30), shuttle (S31), squash and shoe squeak (S32), treadmill hum (S33) | −18 to −12 | One hero sound per shot, placed on the visual action frame |
| Transitions | Low whoosh on the timber-fin wipe (S18); a soft sub-hit under each dip-to-black (33.6, 74.2, 102.6) | Whoosh −12, hit −10 | Peak on the darkest frame |
| Logo | Keep the score's booms; add one metallic shimmer on the light-burst (3:05.2) | −10 | — |
| Voiceover (optional) | "What life should be" tagline, 3–4 lines max | −16 LUFS dialogue | Duck the score by 6 dB under VO (sidechain, 120 ms release) |

**Spatial:** pan the car pass-bys with the truck direction (S03 image moves left to right, so pan L→R). Keep beds stereo-wide and foley mono-centred. For a binaural or 5.1 version, the aerials (S02, S40, S41) take height and wide reverbs; interiors take short rooms (RT60 about 0.6 s).

## Social cutdowns (9:16, beat grid 130 BPM: beat 0.462 s, bar 1.846 s)

The source is 16:9 CGI. **Re-render vertical 1080×1920 from the 3D scenes if available.** Otherwise centre-crop the 16:9 at 1080p (only 34% of the width survives) and choose shots with centred subjects: S01, S21, S25, S31, S32, S33, S39, S43 crop cleanly.

| Cut | Structure (bars = 1.846 s) | Shots | Pacing |
|---|---|---|---|
| **15 s** (8 bars) | Hook 1 bar → USPs 6 bars → logo 1 bar | S21 lap pool (hook, 1 bar) · S25 clubhouse (1) · S17 parking with pins (1) · S29 tree atrium (1) · S09 skywalk (1) · S37 night pool (1) · S40 night aerial (1) · S43 logo (1) | One cut per bar; text tags 2–3 words each; end on "Sage by Raghava · Kollur" plus the CTA |
| **30 s** (16 bars) | Hook 2 → day 4 → villa 4 → clubhouse 3 → night 2 → logo and CTA 1 | S02 sunrise (2 bars, 1.5× speed) · S03 boulevard (2) · S05, S09, S11 (1 each) · S16, S17, S20, S21 (1 each) · S25 (1) · sports montage S30–S33 on beats (1 bar, 4 shots) · S29 (1) · S40 (1) · S41 (1) · S43 (1) | Accelerate in the middle (beat cuts in the sports montage), decelerate into night |
| **60 s** (32 bars) | Follows the film's own arc at half length | Brand S01 (1) → S02 (2) → S03 (2) → landscape S05–S15 picks (7) → villa S16–S23 (8) → clubhouse S25–S34 (7) → night S37, S39–S41 (4) → logo S43 (1) | 2-bar grid like the original; keep 2 dip-to-blacks (into villa, into night) |

**For all cutdowns:**
- Hook in the first 1.0 s. Avoid the brand wall as the first frame on social; open on the pool symmetry or the clubhouse.
- Captions inside the 9:16 safe area (top 250 px and bottom 400 px clear).
- RERA number on the end card (mandatory for Telangana real-estate ads).
- −14 LUFS, −1 dBTP.

## Grade and LUT notes

- **Day:** neutral-warm, about 5600 K. Lift greens slightly in saturation, not luminance. Keep timber at hue 25–30°.
- **Interiors:** keep the tungsten warmth (3000 K) and protect the whites. A gentle print emulation (for example Kodak 2383 at 20–30% opacity) adds richness without crushing.
- **Dusk and night:** split-tone, with cyan-teal shadows and the pool against amber practicals. Watch banding in the gradient skies (S41); add 1–2% grain before encode.
- **The film's colour story:** sunrise gold → day neutral → dusk blue / amber → night teal → teal brand. The teal map and logo (S42–S45) close it, so keep brand teal consistent across graphics.
