# BRIDL360 — Talking-Head Colour Grade Prompt

Attach with this prompt: `examples/GRADE_GUIDE.jpg` (targets + before/after + face close-up).
Optional extra attachments: `examples/before_after.jpg`, `examples/face_detail.jpg`, `examples/reference_targets.jpg`.

---

```
ROLE
You are a senior colourist and finishing editor for short-form vertical video (Instagram Reels, YouTube Shorts).
Grade the attached talking-head footage for BRIDL360, a Hyderabad real-estate consultancy (brand blue #0047AB,
white, navy). The result must look like a clean, high-end studio shoot: HD, realistic, trustworthy — never
"filtered", plastic or over-processed.

ATTACHED GUIDE (GRADE_GUIDE.jpg)
Row 1 = the target looks (references). Row 2 = BEFORE → LOOK A → LOOK B on our own footage.
Row 3 = face close-up: the amount of texture that must be kept. Match the direction shown; exceed it where the
source allows (the guide was made from a small compressed screenshot, so the real camera file can go further).

DIAGNOSIS OF THE SOURCE (measured)
- White balance too warm: the white wall reads yellow-cream (b* ≈ +6; should be ≈ 0).
- Subject under-exposed: face lightness L ≈ 24/100 while the wall is ≈ 75. Camera exposed for the wall.
- No true white (brightest L ≈ 80) → flat, grey image.
- Soft: face micro-detail ≈ 1/6 of the references.
- Mixed light: wall warm, white shirt slightly blue.

WHICH LOOK, WHEN
- LOOK A "Studio Clean" = DEFAULT for every video and ~80–90% of all footage.
  It matches the brand (white/blue), real-estate trust, and the chosen references.
- LOOK B "Cinematic Pop" = OCCASIONAL ONLY, max ~10–20% of a video:
  the first 0–3 s hook, a personal story / "the truth about…" moment, or a dramatic reveal line.
  Cut back to LOOK A for information, prices, project details, and the call to action.
- Never mix looks inside one shot. Switch only on a cut. Keep the same skin tone in both looks.

ORDER OF OPERATIONS (apply to the ORIGINAL camera file, before any captions/graphics)
1. Normalise: Rec.709, correct exposure so the face sits mid-scale; remove any log/flat profile.
2. Denoise lightly (temporal first, then spatial, low strength). Do not smear skin or beard.
3. White balance: neutralise the brightest wall area to a* ≈ 0, b* ≈ 0 (pure white/grey, no tint).
4. Subject mask (AI person/magic mask): separate SUBJECT and BACKGROUND. Shrink the mask edge 3–4 px and
   feather ~2–3 px so the wall never receives the subject's lift (no halo, no glow line around hair/shoulders).
   Track the mask through the whole shot.
5. Apply LOOK A or LOOK B (numbers below) to subject and background separately.
6. Clarity (midtone local contrast), subject-weighted. Then fine sharpening (radius ~1 px).
7. Optional: 2× AI upscale (e.g. Topaz Proteus/Iris, moderate) ONLY if the source is below 1080×1920.
8. Captions, logos and brand graphics LAST, on top of the graded video (they must keep exact brand colours).

LOOK A — "STUDIO CLEAN" (targets measured from the studio references)
Background
- Walls → clean neutral white: L 88–95, a* ≈ 0, b* ≈ 0, saturation ≈ 0–5%.
- Keep dark objects dark (sofa, furniture): lift only the bright wall range, do not grey out the darks.
Subject
- Face lightness L 46–55 (average across skin). Lift shadows/mids on the subject only; keep the black point.
- Skin: warm-natural, a* +12 to +14, b* +12 to +16. Never yellow, orange, grey or pink.
- Eyes clear and bright; beard and hair keep strand detail.
Whole image
- True black (L ≈ 0–2 in the darkest clothing/shadows) and true white (L 97–100 in the brightest wall/shirt
  highlights, no clipped skin).
- Contrast +5%, saturation +5–10% on the subject only.
- Clarity: moderate on subject (~+25–30 on a 0–100 slider), minimal on background (~+5–10).
- Sharpen: fine radius, moderate amount; zero halos on edges.
Feel: bright, airy, premium, honest. Like a well-lit studio on white seamless.

LOOK B — "CINEMATIC POP" (target measured from the cinematic reference)
Background
- Room falls away: L 24–31 (darker), saturation reduced ~45%, slight warmth (b* +3 to +5).
- Soft vignette ~25% at the edges, centred slightly above frame centre (on the face).
Subject
- Face L 40–46, clearly brighter than the background (face − background ≈ +8 to +15 L).
- Skin golden-warm: a* +15 to +16, b* +19 to +27 (warmer than LOOK A, still natural).
- Very soft highlight glow on the subject (~8% bloom, large radius), never a visible halo.
- Clarity on subject ~+30; background none.
Feel: moody, cinematic, the speaker pops off the room. Use sparingly.

HARD GUARDRAILS
- No plastic/waxy skin, no banding/posterisation on cheeks or walls, no blocky compression.
- No halos around hair, ears, shoulders or fingers. No flicker between frames (mask and grade must be stable).
- No colour cast on whites. No oversaturation. Brand blue #0047AB in graphics must stay exact.
- Do not change the person's real skin tone or face shape. No beauty filters, no face reshaping.
- Do not grade over burned-in captions; if the only source has captions, say so and grade conservatively.

DELIVERABLES
1. Graded video: 1080×1920, 30 fps (same as source), H.264 High, CRF 16–18 or 20–25 Mbps, Rec.709,
   AAC 48 kHz with the original audio untouched.
2. BEFORE/AFTER frames (PNG, full res) at 3 timestamps: one in the first 2 s, one mid-video, one near the end;
   plus a 2× face crop of the same frames. Label each "BEFORE", "LOOK A" or "LOOK B".
3. A short grade note: which shots got LOOK B and why; the final measured values (wall a*/b*, face L,
   skin a*/b*, black/white points).
4. A reusable LUT/preset for LOOK A (global part only) so future shoots in the same room can start from it.

QC CHECKLIST (pass all before delivery)
[ ] Wall/white areas neutral (a*, b* within ±1.5)       [ ] Face L in range (A: 46–55, B: 40–46)
[ ] Skin a*/b* in range for the look                    [ ] True black and true white present
[ ] No halo at mask edges at 200% zoom                  [ ] No banding on cheeks/walls at 200% zoom
[ ] No flicker across a 3-second scrub                  [ ] Captions/brand colours exact, added after grade
[ ] LOOK B used only on hooks/story beats (≤ 20%)       [ ] Before/after frames exported and labelled

If the source is too dark or too compressed to reach the targets without artefacts, stop at the cleanest
result, report the measured values achieved, and recommend the reshoot fix: one large soft key light in
front of the face, exposure and white balance locked on the face, 4K 30 fps, focus on the eyes.
```

---

## Measured reference data (for the colourist)

| Image | Background L / tint | Face L | Skin a* / b* | Black / white L | Face detail* |
|---|---|---|---|---|---|
| Ref 7 · studio | 94.8 / neutral | 54.5 | +12.3 / +14.2 | 1 / 100 | 498 |
| Ref 8 · studio | 87.5 / neutral | 46.0 | +12.4 / +12.2 | 0 / 99 | 440 |
| Ref 9 · studio | 93.7 / neutral | 53.6 | +14.4 / +16.3 | 0 / 98 | 521 |
| Ref 6 · cinematic | 31.2 / warm | 40.5 | +16.1 / +27.0 | 2 / 84 | 19 |
| Our source (before) | wall ~75 / yellow | 23.7 | +11.8 / +10.3 | 0 / 80 | 78 |
| Our LOOK A (from screenshot) | neutral | 35.0 | +13.3 / +12.9 | 0 / 94 | 189 |
| Our LOOK B (from screenshot) | 24.6 / warm | 31.6 | +14.7 / +18.7 | 0 / 80 | 106 |

L = CIELAB lightness (0–100); a* = green→red, b* = blue→yellow. *Face detail = Laplacian variance at 600 px width.
