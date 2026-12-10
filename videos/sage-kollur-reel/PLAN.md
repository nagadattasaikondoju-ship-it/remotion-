# HOW IT'S BUILT: Sage Kollur map reel (build plan, ready to start once the beat sheet is approved)

## Engine: Remotion 4 + MapLibre GL (data-driven, frame-exact)
- **Remotion project** `videos/sage-kollur-reel/remotion/`. The single composition `SageKollur` is 1080×1920, 30 fps, 1,650 f. Everything is driven by:
  - `beats.json` (the camera keys, graphics-by-word and SFX cues from `BEATSHEET.md`);
  - `captions.json` (word timings plus roles).
- **Map:** MapLibre GL inside Remotion, as in the official remotion.dev/docs/maps pattern.
  - Each frame calls `map.jumpTo()` with the interpolated camera, then `delayRender` until the map is idle. Frame-accurate, no live animation.
  - Render with `--gl=angle --concurrency=4` and a long timeout (WebGL is software-rendered here; I'll measure the speed on the first proxy).
- **Imagery:** a local tile cache in `remotion/public/tiles/{z}/{x}/{y}.jpg` (z10 / 12 / 13 / 15 / 17) for the corridor Kollur → Gachibowli → RGIA.
  - Downloaded once, then served offline, so there's no tile pop-in mid-render.
  - Coarse tiles are skipped under covering fine ones.
  - Source per the licence decision (see the open questions).
- **The diorama zones** (the info.ghar look): MapLibre `fill-extrusion` layers. A real 3D slab with lit walls rises 0 → 22 px-equivalent on the word.
  - Shadow is a blurred `fill` layer offset by +8 px.
  - The West polygon is hand-drawn from the ORR plus administrative boundaries (OSM) and labelled "indicative".
- **Routes:** OSRM / OpenStreetMap road geometry (real roads).
  - The draw-on is `turf.lineSliceAlong` per frame.
  - Glow is three stacked line layers (6 px core, 14 px at 40 %, 32 px at 15 %) with `line-blur`.
  - A React "head" dot is projected with `map.project()`.
  - Aqua for local routes, gold only for the airport route.
- **Pins, labels, chips, picture-in-picture cards:** React components positioned with `map.project(lnglat)`, so they billboard (always face the camera).
  - A collision pass keeps them out of the caption zone (63–76 %).
  - The camera is framed so the focus place sits at 26–62 %.
- **Project diorama** (169 villas on 20.86 acres): a three.js isometric scene (@remotion/three) aligned to the satellite plot.
  - Villa blocks populate in a staggered grid; a counter runs 0 → 169.
  - Labelled "Illustrative".
- **Footage beats:** the Sage renders (1312×738 screen recordings) are cropped to 9:16 (centre or subject-tracked).
  - Lifted to 1080 wide with Real-ESRGAN ×2 (`tools/upscale_realesr.py`, free, local).
  - The user's 500–564 px phone clips are upscaled ×2 for picture-in-picture cards.
  - The school clip uses only text-free shots.
  - The hospital clip is rotated 90° counter-clockwise.
- **Blur-zoom transitions and motion blur:** a per-frame CSS `filter: blur()` keyed to the camera's velocity; peak blur scales with speed (shutter-180 look).
- **Captions:** a `<Captions>` component reading `captions.json` (the user's spec: Inter Tight 800, gold big words, small fillers, English sub-line, scrim, 5-frame blur-rise entrance). Editable and re-renderable.

## Audio
1. `out/voice_clean.wav`, already done:
   - −14.9 LUFS, LRA 1.8, tight;
   - lead-in trimmed 1.65 s → 0.12 s, so the hook is on frame 1;
   - no noise reduction needed: the floor is −66 to −78 dBFS.
2. **SFX:** the house pipeline. Openverse CC0 library → `real-sfx` placement on the exact frames from `beats.json` → `earshot` QA (sync, masking, loudness). Whoosh 4 frames before each move, pop per pin, ticks on counters, one riser + impact into the Sage reveal, a click on send.
3. **Music bed:** ducked 18–22 dB under the voice, swelling only in the gaps. The source is the open question below.
4. **Master:** −14 LUFS, −1 dBTP, AAC 320k.

## QA (Phase 5) and delivery (Phase 6)
- **Proxy render:** 540×960, every frame.
- **Automatic checks:**
  - SSIM / mean-absolute-difference jumps;
  - `freezedetect` (> 1 s) and `blackdetect`;
  - tile pop-in (local brightness spikes);
  - luma flicker;
  - safe zones;
  - caption timing vs word stamps (±2 f);
  - LUFS / true peak.
- **Then:** stills at the hook, a place-name gold word, a drive-time phrase, a 2-line caption over a bright patch, the diorama, and the CTA. Fix everything, then re-check.
- **Deliver:**
  - master: 1080×1920, H.264 High CRF 16, +faststart;
  - Instagram copy: ≤ 12 Mbps;
  - phone preview: < 30 MB;
  - files: `captions.json`, `STYLE-BIBLE.md`, `BEATSHEET.md`, the QA report.
