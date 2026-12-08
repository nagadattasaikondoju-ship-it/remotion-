# BRIDL360 reel 3: "Good / Fast / Cheap, pick two" (property buying)

24 s · 9:16 · 30 fps. Preview at 1080×1920; the master is 2160×3840 (4K) from AI-upscaled sources.

**Inputs**
- **Speaker:** the 5 takes in `../bridl360-reels/footage/`. Each one opened with an off-camera "3, 2, 1, go!", now cut out.
- **Reference material:** the user's triangle drawing (`img/triangle_ref.webp`), logo (`img/logo_mark.png`), music (`ref/music.mp3`), and two caption references (`ref/CAP-1.mp4`, `ref/CAP-2.mp4`).
- **Analysis it builds on:** the 5-reference study and style bible in `../explainer-ref-study/`.

## Story (through-line: the user's triangle)

| Time (s) | Words (Tenglish, exact) | Picture |
|---|---|---|
| 0–2.6 | Property koneppudu ee okka RULE gurtu pettukondi… | Medium shot, his finger up. A small navy hand-drawn triangle (Good / Fast / Cheap) draws itself above his head on "rule" |
| 2.6–4.3 | …chaala DABBULU, TIME save avutaayi | Punch-in. A ₹ coin and a clock pop beside his head, then both get green ticks on "save" |
| 4.3–9.0 | Manchi property FAST gaa kaavaali ante, CHEAP gaa dorakadu. TIME padutundi, PRICE ekkuva untundi | **Split.** The small triangle grows into the blue board. "Property" fills with Sage by Raghava: the villa on *Manchi*, the fast drone run over the villa rows on *fast*, the lap-pool villa after. GOOD and FAST light up; CHEAP is crossed out; a clock and a ₹↑ tag appear |
| 9.0–11.3 | CHEAP gaa, FAST gaa kaavaali ante, MANCHIDI dorakadu | Board resets: CHEAP and FAST light up, a "?" sits inside, GOOD is crossed out |
| 11.3–12.3 | COMPROMISE tappadu | Close-up punch with a hit and a red underline; the cracked triangle sits above |
| 12.3–14.0 | Moodu OKE SAARI evaru IVVALERU | Full board, speaker in a rounded card (CAP-2 style). All three corners light, the triangle shakes, cracks and breaks under a big red ✕ |
| 14.0–16.2 | Mee PRIORITY enti anedi munde DECIDE cheyyandi | The triangle rebuilds above his head; two corners get ticks on "decide" |
| 16.2–21.2 | Mee BUDGET, mee PRIORITY COMMENT lo cheppandi. Mee kosam BEST properties SHORTLIST chesi pampistaam | **Split.** A comment box types "Budget: ₹ ___ · Priority: Good + Fast", and Post is pressed. A Sage by Raghava shortlist card follows (3-photo carousel; Kollur · 4 BHK villas · private pool) with a SHORTLISTED stamp. Then a "Your shortlist is ready ✓✓" message |
| 21.2–24.0 | (music swell) | The triangle badge flies into the BRIDL360 mark; 360° sweep logo build (as in the launch film); "Your trusted advisor in the home-buying process"; @bridl360 · +91 99666 96961 |

## Choices
- **Captions (CAP-1 style):**
  - A small Poppins Italic connector word in navy, stacked with a big Poppins Black Italic keyword in a BRIDL360 blue gradient.
  - Placed on his chest, or just under the seam in split shots. One hero word per chunk, no punctuation.
  - On the blue board the keyword turns white/ice blue.
- **The triangle** is drawn from the user's sketch:
  - same corner positions, hand-drawn wobble, Caveat labels;
  - navy on the wall, white on the board;
  - a lit corner becomes a pill.
- **Sage footage** (BRIDL360 portfolio) only illustrates GOOD (finished villas) and FAST (the real drone run over the rows).
  - CHEAP / compromise is graphic-only, so the client's project is never shown as the bad option.
  - No frame with the developer's text or presenter is used.
- **Shortlist card:** real project facts only, from the developer's own film: Kollur, 4 BHK villas, private pool. No prices.
- **End card:** BRIDL360's own tagline and contacts from its Facebook, LinkedIn and X pages.
- **Speaker:**
  - YuNet face tracking (`../bridl360-reels/out/reel3_face_track.json`) keeps the face placed in every zoom.
  - Framings: medium 1.2× → MCU 1.5× → close-up 1.85×, with a punch-in on every cut.
  - The security camera on the wall is left as is (the user's call).

## Sound
- **Voice:** the takes cut like the picture with 12 ms join fades; high-pass, light de-noise, EQ, de-ess, compression.
- **Music:** the user's track (`ref/music.mp3`, 107.7 BPM) starts at 12.214 s, so its triumphant section (beat at 33.414 s) lands on the end card.
  - Ducked 22 dB under the voice plus a sidechain, lifted to −9 dB for the end card.
- **SFX:** 14 real CC0 recordings through the house pipeline (Openverse library → Real SFX `from_cues` → `mix` → Earshot `critique`: 10/10 on sync, hierarchy, headroom and balance).
  - Pops are locked to "3 Popping Pops".
- **Master:** two-pass loudnorm −14 LUFS / −1.2 dBTP.

## Files
- `build.py`: the picture. `SC=1|2`, `DRAFT=1`, `UPS=out/ups` for the 4K sources, `--stills t,t,…` for review frames.
- `make_audio.py`: voice, music bed, SFX cue list.
- `build.sh`: `DRAFT=1 bash build.sh` makes the preview; `bash build.sh master` makes the 4K master + 1080 share.
- `upscale.py`: Real-ESRGAN x4 (BSD-3, local CPU) on only the crop each segment uses (measured frame by frame), stored at x2, plus the Sage clips and stills.
- Fonts (OFL, in `fonts/`): Poppins, Caveat, Instrument Serif.
