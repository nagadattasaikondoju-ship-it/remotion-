# One Loop SFX PACK 01: reference analysis and rebuild

**Reference:** the user's screen recording of N4's "SFX PACK 01" web showcase. It is 19.07 s long, 498×932, 30 fps, with −15.1 LUFS AAC audio. The reference media sits in `ref/` and `analysis/`; it is gitignored, so N4's audio and frames never enter the repo or the reel.

## What the reference does
- **Layout.** It is one card per sound on a dark teal grid:
  - a "N4 SFX PACK 01" pill at the top;
  - a big circle holding the number and "/07", inside a ring of audio bars;
  - the sound name, a meta line, a progress line, 7 segments, and a footer.
- **Ring.** The ring fills counter-clockwise from 12 o'clock as the sound plays. The bars are longest right behind the playhead and tail off behind it.
- **Card change.** Each change takes about 0.2 s: a bright background flash, the number popping in, and the name sharpening out of a blur.
- **End card.** The logo, "SFX PACK 01" and "7 SOUND EFFECTS" build in one after another, followed by a CTA line and a pill. The end card is silent.
- **Timeline.** One full cycle runs from 7.83 to 15.83 s, then the end card holds until 19.07 s.
- **Card lengths** (s): 1.10 · 1.00 · 1.07 · 1.40 · 1.03 · 1.37 · 1.03. Each sound starts about 50 ms after its card.

## The 7 sounds, measured in the reference and rebuilt
All rebuilt sounds are made here: an earshot `fit` code model (resynthesis aimed at the measurements, not N4's audio), a real CC0 recording layer from `assets/sfx/openverse`, then a mastering pass.

**Mel distance** is the mean dB difference between the level-matched mel spectrograms over the reference's active frames. Lower means closer. The bare code model scores 3.3–6.0 dB.

| # | Sound | Ref character | Ref peak at / active | Ours peak at / active | Ref → ours centroid | Mel dist (final) | Real layer, gain |
|---|---|---|---|---|---|---|---|
| 01 | Sand Shift | granular low pulses, no highs | 0.21 / 1.03 s | 0.21 / 1.01 s | 127 → 144 Hz | 6.4 dB | paper slide −14 st, −4 dB |
| 02 | Ground Crack | sharp hit + sub rumble | 0.20 / 0.83 | 0.20 / 0.84 | 57 → 67 Hz | 5.4 | ice crack + low impact, −26 dB |
| 03 | Ground Pulse | two pulses, rising | 0.33 / 0.82 | 0.42 / 1.00 | 141 → 102 Hz | 6.9 | pulse3d, −8 dB |
| 04 | Rotor Pulse | loud sub drone with flutter | 0.18 / 1.35 | 0.32 / 1.35 | 6 → 47 Hz | 6.8 | rocket flyby −5 st, −8 dB |
| 05 | Shield Flicker | broadband electric crackle | 0.45 / 0.96 | 0.52 / 0.92 | 1914 → 1826 Hz | 4.4 | scaler buzz (gated) + glitch, −16 dB |
| 06 | Storm Wall | rumbling swell, late peak | 0.75 / 1.37 | 0.76 / 1.36 | 135 → 159 Hz | 4.0 | deep whoosh, −4 dB |
| 07 | Worm Rise | sub rise, pitch climbing | 0.37 / 0.97 | 0.37 / 0.97 | 114 → 131 Hz | 4.5 | dark riser −12 st, −12 dB |

**Quality changes against the reference:**
- **Rotor Pulse.** The reference puts most of its energy below 20 Hz (centroid 6 Hz), which phones and most speakers can't play. Ours moves that energy to an audible 40–48 Hz sub with an 11.5 Hz rotor flutter.
- **Format.** 48 kHz / 24-bit WAV, against MP3 44.1 kHz in the reference.
- **Mastering.** A DC and sub-sonic clean-up at 24 Hz, de-click, a short room tail in place of a hard stop, slight stereo width on the highs, and a true peak of −1 dBFS.
- **Audit.** `earshot sfx check` finds no clipping or DC.
  - The "comb ring" flagged on 02 is in the reference too; it's the sound's character.
  - 03 has a click flag at −50 dBFS in its tail, which is inaudible.

## The One Loop reel
- **Palette.** Copper #E59C69 bars, number and CTA; cream #F7E8DA text; a black-brown ground with a faint copper grid.
- **Logo.** The traced One Loop mark (`logo.js`) in the header pill. The end card shows the full logo: mark, ONELOOP, and "AUDIT. BUILD. MARKET. AUTOMATE."
- **Motion.** The same as the reference: counter-clockwise progress ring, spectrum bars that react to the actual audio (`web/data.js`), a flash plus blur-in card change, and a sequential end-card build.
- **CTA.** "Comment "SFX"", with the pill "and we'll send you the full pack" and a comment-bubble nudge.
- **Length.** 12.2 s: 8.0 s of cards plus a 4.2 s end card.
- **Sound.** The 7 sounds on their cards. The end card gets one soft whoosh and one pop, both real CC0 recordings.
  - The mix is −14 LUFS with a true peak of −1.3 dBTP.

## Rebuild
```
# once per container (copies, gitignored): fonts + traced logo
cp ../oneloop-client-one/assets/fonts/Montserrat-normal-{700,800,900}.ttf web/fonts/ && cp ../oneloop-showreel/logo.js web/
python3 scripts/build_audio.py        # sounds → sfx/final, match report → analysis/match_report.json, reel audio, web/data.js
node scripts/render.cjs 2 out/video_4k.mp4   # 2160×3840 frames
```
The fits live in `sfx/fit/NN.wav` and come from `earshot fit analysis/refseg/refNN.wav --kind auto`. Openverse was rate-limited (429) during this build, so the real layers come from the existing library.
