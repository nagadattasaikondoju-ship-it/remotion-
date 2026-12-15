# Sage by Raghava + Silpa's RV Vibhuman: photo pack (15 Dec 2026)

For the user's YouTube videos. It contains 94 official renders and plans (70 Sage, 24 Vibhuman), plus `PROJECT_DETAILS.md` (facts, with sources) and `PHOTO_LIST.md`.

The images are the developers' own marketing renders, so they're not committed: `out/` and the zip are gitignored.

**Sources:**
- **Sage:** sagebyraghava.world (WordPress uploads) and the official 39-page brochure (pdfimages).
- **Vibhuman:** rvnirmaan.com (the 6000 px "CAm" renders, the banquet, games and pool renders, and the Plan View) and vibhuman.rvnirmaan.com (gallery). Also the official 16-page brochure and the floor-plan PDFs (rendered at 300 dpi).

**Rebuild:**
1. Download into the scratchpad folders named in `assemble_pack.py`.
2. Run `python3 assemble_pack.py <scratch>`.
3. Run `/usr/bin/python3 -P upscale_still.py 3840 IN OUT …` for the `_AI-4K` files. It uses Real-ESRGAN from `tools/upscale_realesr.py`.

**Left out on purpose:** stock lifestyle photos, the price banners, the Sage specs page's Shutterstock images, and duplicates (the largest copy of each is kept).

## Logos (`flat/Logos`, zip `Project_Logos_Sage_Vibhuman.zip`, gitignored)
Transparent PNGs, about 3000 px wide, plus SVGs where the developer publishes them.
- **Sage by Raghava** (teal + white) and **Raghava** (gold + white): the official SVGs from sagebyraghava.world (`wp-content/uploads/2024/08/Group-2-1.svg`, `Group-2.svg`) and raghava.world (`logo.svg`, `logo-white.svg`).
- **Silpa's RV Vibhuman**, **Silpa Homes Pvt. Ltd** and **RV Nirmaan**: vector crops of the brochure cover, page 1.
  - Steps: `pdftocairo -svg`, then blank the paper texture image, set the brown background fill `rgb(46.665955%, 21.960449%, 20.783997%)` to none, and crop with the viewBox.
  - viewBoxes: Vibhuman `1140 612 312 126`, Silpa Homes `424 350 206 122`, RV Nirmaan `244 356 146 108`.
  - Render with headless Chromium, omitting the background.
- The RV Nirmaan wordmark is white in the original. `08_…_dark_text.png` is a recoloured copy (#1E1E1E) for light backgrounds.

## Knowledge-base PDF (`BRIDL360_Knowledge_Base_Sage_and_Vibhuman.pdf`, 15 pages A4, gitignored)
Built with `python3 kb_pdf.py <workdir>` (expects `<workdir>/img/` holding the downscaled photos and logos named in the script), then `node print_pdf.cjs <workdir>/kb.html out.pdf`.
