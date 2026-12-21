# BRIDL360 Reel 3, animated cut: "Good, Fast, Cheap: pick two" (10 Dec 2026)

Same voice and timeline as the delivered Reel 3 (24.0 s), rebuilt visually heavy under the user's rule:
**the talking head is on screen only 3 times** (hook, "compromise tappadu", the comment CTA, about 4.4 s of 21.2 s).
Everything else is full-screen motion graphics or footage.

## Research applied
- **Creator forensics** (`../explainer-ref-study/REFERENCE_ANALYSIS.md`, `STYLE_BIBLE.md`):
  - REF-E: metaphor inserts on the noun, hard cut ≤3 f after the word.
  - REF-B: N options become N tiles or a triangle; "decide" gets a tick.
  - REF-D: the keyword CTA.
  - Style bible §9 decides each spoken pattern's visual (trade-off = two corners lit and the third crossed; cost = a rising line with no invented figures; time = a calendar).
- **awesomeclaude.ai motion-graphics skill:**
  - Storyboard first; one "read" per shot.
  - Style as numbers (frames, easings, hex); every frame a pure function of time.
  - Contact-sheet review before the render.
  - Avoid list: no lens flares, no neon, no glitch for its own sake (glitch is used only on the two "bad option" cuts).
- **Prompt Motion library:** every shot enters already moving and leaves accelerating, blur follows speed, no crossfades.
- **claude-animation-skill (Blender):** offset elements by 3–8 frames so nothing resolves on the same frame; hold the hero frame.
  - Applied: corner pops 0.16 s apart; the shortlist stamps 0.12 s apart.
- **brief2motion** (websites) and **effipreneur/claude-motion-skills** (a fork of the iart-ai packs, overlapping the installed skills) were read for ideas only. Nothing was installed.

## Shot list (edit seconds)
| In | Out | Shot | Visual |
|---|---|---|---|
| 0.00 | 1.57 | TH 1 | Punch-in on his raised finger; "1 RULE" chip on "rule" |
| 1.57 | 2.23 | Board | "THE PROPERTY RULE": triangle draws, GOOD / FAST / CHEAP pop, "pick 2" |
| 2.23 | 3.22 | Pexels rupee notes | "Money saved ✓" on "dabbulu" |
| 3.22 | 4.33 | Pexels clock | "Time saved ✓" on "save" |
| 4.33 | 5.08 | Sage villa | Triangle HUD: GOOD lights on "Manchi" |
| 5.08 | 6.20 | Sage drone run (1.6×) | FAST lights on "fast" |
| 6.20 | 7.02 | Board | CHEAP price tag crossed out on "dorakadu" |
| 7.02 | 7.88 | Pexels crane timelapse | Calendar flipping on "time padutundi" |
| 7.88 | 9.03 | Board | Red rising price line "₹↑" (no figures) |
| 9.03 | 10.50 | Board | CHEAP + FAST light, "?" |
| 10.50 | 11.10 | Pexels cracked wall | GOOD crossed on "manchidi dorakadu" |
| 11.10 | 12.27 | TH 2 | Flash, B&W punch, crack drawn across on "compromise" |
| 12.27 | 14.00 | Board | All three light, the triangle shatters on "ivvaleru", NOT POSSIBLE |
| 14.00 | 16.17 | Sage pool (blurred) | Triangle rebuilds, GOOD + FAST picked on "decide" |
| 16.17 | 17.93 | TH 3 | Comment box types "Budget: ₹ ___ · Priority: Good + Fast", Posted |
| 17.93 | 21.20 | Board | Three Sage cards fan in, BEST, SHORTLISTED, "Your shortlist is ready" |
| 21.20 | 24.00 | End card | BRIDL360 card: "Comment your budget & priority" |

- Sage by Raghava footage appears only on the positive beats (good, fast, shortlist).
- The "bad" options are graphics or generic Pexels footage.

## Credits
- Pexels clips are listed in `PEXELS_CREDITS.csv`, plus the Reel 2 project's for the reused clips.
- SFX come from the user's two SFX packs and the info.ghar pop/swish (local only).

## Build
`bash build.sh preview|final` (Remotion picture → `make_audio.py` → real-sfx `from_cues` + `mix` → loudnorm −14 LUFS).
