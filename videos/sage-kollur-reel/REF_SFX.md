# Sound for the Sage reel: SFX cut from the user's own reference reels (9 Dec 2026)

The user asked for minimal, premium SFX taken from the reference videos they had shared. Method:
1. **Voice removed** from each reference with demucs `htdemucs` (CPU), keeping the music + SFX remainder.
2. **Events found** with `earshot timeline`. Only clean moments were cut: tagged events at least 24 dB above their surroundings (`cut.py` logic in the session scratchpad; picks re-cut by hand where a pop followed a whoosh).
3. **Ranked by ear** with `earshot rank` per role.
4. **Placed** with the house pipeline (real-sfx `from_cues.py` + `mix.py`, then the earshot critique).

References processed: info.ghar_ reels DgPXDt_TgZB, DgFHe4tT5aa and DgkBMxKB6dB; ref_g_1730 (caption reference); map-animation-study reference; BRIDL360 launch reference.

| Kind | Source (reference @ time) | Ear-model verdict |
|---|---|---|
| pop | info.ghar DgkBMxKB6dB @ 37.24 s | cork / bubble pop, strong match |
| swish | info.ghar DgPXDt_TgZB @ 32.64 s | quick swipe, strong |
| whip | info.ghar DgPXDt_TgZB @ 34.55–34.75 s | quick swipe, plausible |
| pop_big (VS) | info.ghar DgPXDt_TgZB @ 0.35 s | heavy thud |
| impact | BRIDL360 launch ref @ 8.31 s | big cinematic hit, real/pro p 0.98 |
| impact_big (reveal) | BRIDL360 launch ref @ 24.81 s | sub bass drop |
| boom (frame 1, end card) | ref_g_1730 @ 7.79 s | deep sub bass drop |
| ding (169 villas) | BRIDL360 launch ref @ 17.25 s | notification ding |
| click (comment sent) | info.ghar DgFHe4tT5aa @ 122.83 s | soft key click |

- The cut files are in `inputs/sfx_ref/`, which is git-ignored: they come from third-party reels, are used locally only and are not re-published.
- No reference had a clean riser, so the minimal cut has no risers.
- Twenty cues in 56.4 s. The final mix is −14.0 LUFS, −1.2 dBFS peak. Earshot critique: launch-grade, 22 of 23 metrics in range, realness 0.97.
