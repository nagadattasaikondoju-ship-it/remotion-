# Grade note: BRIDL360 reel 3 (talking head)

> **Superseded by revision 3 (user, 8 Dec 2026):** no LOOK B, no subject mask. The final uses one clean studio grade
> (`grade_clean.py`): wall a*/b* 0.0/0.0, wall L 93–96, skin a* +14…+16 / b* +12, black L 0.5, white L 98.
> It also uses single sharp camera frames (no frame blending) and gentler zooms, delivered at 1080p (`final1080.sh`).
> The notes below describe revision 2.

Graded to the user's **BRIDL360 TALKING-HEAD GRADE GUIDE** (8 Dec 2026). Code: `grade.py`. QC: `qc_grade.py`.

## Which look where

| Look | Where | Share | Why |
|---|---|---|---|
| **LOOK A "Studio Clean"** | S1b, S2, S3 (up to "compromise"), S4a (speaker card), S4b, S5 | 83.3 % of talking-head frames | The default: clean white wall, bright natural skin, reads as the brand. |
| **LOOK B "Cinematic Pop"** | **S1a, the hook** ("Property koneppudu ee okka rule…", 0–2.6 s) | 77 frames | The scroll-stopper. A darker room makes him and the triangle pop. |
| **LOOK B** | **The COMPROMISE close-up** (11.3–12.3 s) | 29 frames | The story beat, with the red underline and the hit. |

- LOOK B total: **106 of 636 frames = 16.7 %**, inside the guide's 10–20 %.
- Every switch happens on a cut: S1a → S1b is a jump cut, and the close-up starts on a hard cut from the split.

## Order of operations (as the guide asks)

1. **Normalise + temporal denoise.** The camera's 59.94 fps frames are averaged in pairs into 30 fps.
2. **Light denoise.** Edge-preserving luma denoise before the lift (the curve multiplies shadow noise about 2.7×), plus light chroma denoise.
3. **White balance.**
   - The wall's measured a\*/b\* is removed, one constant per take, so there's no flicker.
   - The shift fades out in the blacks: they're neutral in camera and would otherwise turn blue.
4. **Subject mask.**
   - MODNet portrait matting (Apache-2.0, run locally).
   - A guided filter snaps the matte to image edges; then it shrinks 4 px, feathers 2.5 px and is smoothed over time.
   - LOOK B only:
     - Where shirt and wall are both bright, the edge is made crisp so it can't glow.
     - Bright patches the matte dropped below the chin are recovered as shirt.
     - Wall pixels in the soft edge around the head are kept out of the subject.
5. **Looks.** Separate curves and colour for the subject and the background.
6. **Clarity.** Midtone local contrast, subject-weighted. A fine sharpen is applied later, at output size, after the zoom.
7. **AI upscale.** Real-ESRGAN x4 (BSD-3, local) on the graded frames, only on the crop each shot shows, for the 4K master.
8. **Graphics last.** Captions, triangle, cards and the end card are drawn on top.
   - Brand blue **#0047AB** is exact on pills, stamps, buttons and the caption gradient.
   - The board is a soft gradient around it.

## Measured values (CIELAB, on the graded frames)

Camera (before): face L 17–19, wall L 76–80 with b\* +2.3…+3.5 (warm), white point L 90.

| | Target | **LOOK A** (measured) | Target | **LOOK B** (measured) |
|---|---|---|---|---|
| Face L | 46–55 | **46.3–54.3** | 40–46 | **41.4–46.1** |
| Skin a\* | +12…+14 | **+11.6…+14.2** | +15…+16 | **+14.3…+15.9** |
| Skin b\* | +12…+16 | **+12.7…+14.5** | +19…+27 | **+20.7…+21.7** |
| Wall / background L | 88–95 | **92.9–94.5** | 24–31 | **29.3–30.5** |
| Wall a\* / b\* | ≈ 0 / ≈ 0 | **0.0 / 0.0** | b\* +3…+5 | **a\* 0.05, b\* +4.0** |
| Face − background | n/a | n/a | +8…+15 | **+12.1…+15.6** |
| Black point (L, 0.1 %) | 0–2 | **0.5–0.7** | 0–2 | **0.4–0.5** |
| White point (L, 99.9 %) | 97–100 | **97.1–98.5** | n/a | **94.0–96.7** |

- **Near misses:**
  - Skin a\* in LOOK A dips to +11.6 on one sampled frame.
  - LOOK B skin a\* reaches +14.3 on take 1.
  - Both are inside what the eye reads as the same skin. Pushing further made the beard edges red.
- **LOOK B face − background** on the close-up can reach +15.6 when his face catches the most light (target ≤ +15). The background sits at L 30.5, at the top of its range.

## QC checklist

| Check | Result |
|---|---|
| Wall neutral (a\*/b\* ≈ 0) | ✅ 0.0 / 0.0 in every LOOK A segment |
| Skin natural, no plastic skin | ✅ The denoise is edge-preserving and light, and beard and pore texture stay. Clarity is midtone-only. |
| True black and true white, no clipped skin | ✅ Black L 0.4–0.7, white L 94–98.5; face highlights peak at L 71–76 (99.5th percentile), well below clipping |
| No banding | ✅ The wall histogram has 0–1 empty 8-bit levels (dithered output) |
| No halos | ✅ Sharpening is 0.85 px radius after the zoom; LOOK B edges were hardened where shirt meets wall; the bloom stays inside the subject |
| No flicker | ✅ The wall level never moves inside a segment (max jump 0.0–0.7 L). Face jumps (≤ 2.8 L per frame) follow his head moves. |
| No colour cast | ✅ The blacks are neutral after the fix (camera b\* +1, graded ≈ 0). LOOK B's warm background is intended (+4 b\*). |
| No beauty filter or face reshaping | ✅ None |
| LOOK B ≤ 20 %, switches only on cuts | ✅ 16.7 %, both switches on cuts |
| Graphics last, brand blue exact | ✅ #0047AB |
| Delivery spec | ✅ 1080×1920 30 fps H.264 (CRF 17), Rec.709 tags, AAC 48 kHz, original voice. Master at 2160×3840. |

## Deliverables

- **Video:** `BRIDL360_Reel3_GoodFastCheap_1080_share.mp4` (HD) and `…_4K_MASTER.mp4`.
- **Frames** (BEFORE / LOOK A / LOOK B at 3 moments, each with a 2× face crop, labelled): `grade_compare_take1_6.0s.png`, `…take3_5.3s.png`, `…take5_6.5s.png`, plus the single frames.
- **LUT:** `BRIDL360_LookA_global.cube` (33³, Rec.709 in and out).
  - It holds LOOK A's *global* part only (white balance, the wall/shadow curve, neutral highlights) for future shoots on this sofa set.
  - The subject lift needs the mask, so a LUT can't carry it: use it as the base node, then lift the face with a qualifier or a person mask.

## Reshoot fixes (what would make this easier and cleaner)

This set is a white shirt on a white wall, with a dark face and a dark sofa. The face sat at L 17–19 in camera, about 30 L under target, and the shirt and wall are the same brightness. That's why the grade needs a mask, and why LOOK B's edge needed the extra work.

1. **Key light on the face.** A soft key from 45° (a 60–90 cm softbox or a bounce) lifts the face to about L 45 in camera, with no lift needed in the grade.
2. **Expose for the face, not the wall.** About +1.5 stops; the wall can go to L 95.
3. **Separation.** Sit 1.5–2 m off the wall, or add a darker or textured backdrop behind him, so the shirt and wall don't merge.
4. **A coloured shirt** (navy or BRIDL360 blue) instead of white on white.
5. **Shoot 4K** (the camera recorded 1080p sideways). The 4K master would need no AI upscale.
