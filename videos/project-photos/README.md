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
