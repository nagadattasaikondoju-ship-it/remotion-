# BuildOra: "Land around growth" (spec version, 14 Dec 2026)

BuildOra (@buildd_ora) version of the BRIDL360 land reel (`../bridl360-growth-reel`). Spec / pitch work: only BuildOra's public facts
(see `../buildora-brandkit/README.md`); every stock photo is marked "for representation".

- **Picture:** the reference (AI-upscaled base of the BRIDL360 build) with its red graphics recoloured to BuildOra navy (`recolor.py`, CIELAB
  hue swap; the family photo keeps its natural clothes and skin, only the arc behind them turns navy) + the BuildOra layer (`brand.html`):
  Navi Mumbai (14 s), the BuildOra mark on the growth arrows (23-26 s), the map pin with land + BuildOra label (27-28 s),
  Panvel / Mumbai / Dholera (28-30 s), "Pan India & Dubai" with three opportunity cards (30-32 s), BuildOra end card (45 s on).
  Two Hyderabad landmarks in the reference's 13.2 s city flashes (Charminar, Telangana Secretariat) are replaced with Mumbai stock.
  The BRIDL360 presenter photo is dropped; the reference's own stock presenter stays.
- **Voice:** Kokoro `hm_omega` (local), lines in `vo/lines.tsv` (4th column = speed), `build_vo.py` (trim, 48 kHz, fit to each slot,
  Whisper word times for the pops). Checked by transcription: "Navi Mumbai … Panvel, Mumbai, Dholera … Pan India and Dubai … BuildOra".
- **Sound:** the reference's music stem (processed bed of the BRIDL360 build), SFX through real-sfx (library recordings), loudnorm -14 LUFS.
- **Build:** `python3 recolor.py video ../bridl360-growth-reel/out/base_smooth.mp4 out/base_navy.mp4 12`, `node tts.mjs vo/lines.tsv vo hm_omega`
  (rename l*.wav to t*.wav), `python3 build_vo.py`, `node render.cjs overlay`, `MODE=preview|master bash assemble.sh`.
- Stock: `PEXELS_CREDITS.csv`.
