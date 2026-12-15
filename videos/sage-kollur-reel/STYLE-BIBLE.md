# STYLE BIBLE: Sage by Raghava, Kollur (Meta ad, 9:16 map-animation reel)

Phase 1 output (9 Dec 2026). Every number below was measured from the references (ffprobe, scene detection, per-frame strips, pixel sampling).
Machine-readable values: `style.json`. References studied:
- **@info.ghar_** "West Phase Decoded" (2.2M views, 85.6K likes, 1,303 comments; 106 s); "Central Phase Decoded" (the user's 112 s screen recording, plus the 128 s original); "Big Stations" (510K views, 144 s)
- **@realtorspov.hyd** ×7 and **@yellow_yards** ×4 (`docs/playbook/map-explainer-reference.md`)
- the user's SIA Properties ORR map still
- the user's caption-style reference (45 s talking head)
- 6 B-roll clips and 2 Sage films (shot lists below)

We take the *grammar* of these reels, never their branding: no info.ghar badge, no YY logo, no copied layouts. The look below is our own build.

---

## 1. What makes these reels work (numbers)

| Measure | info.ghar_ West (2.2M) | realtorspov Kukatpally (274K) | yellow_yards ORR (3.2M) |
|---|---|---|---|
| Format | 1080×1920, 30 fps, 106 s, −14.1 LUFS | 1080×1920, 30 fps, 133 s | 1080×1920, 30 fps, 56 s |
| Hard cuts (scene > 0.3) | **0**: one continuous map camera | 0 | 1 |
| A new visual event every | 2.0–3.0 s (headline, pin, zone, counter) | 2.5–4 s | 1.5–2.5 s (an exit label pops) |
| Hook | "HYDERABAD → 1 CITY 5 REGIONS → DO YOU KNOW?" in 0–9 s | question hook | "99 % Hyderabadis…" |
| CTA | "WANT THE PDF? COMMENT 'WEST HYD'" (lead magnet) + "WHICH AREA DO YOU LIVE IN?" | "Mee area ekkada? Comment" | "save this" |

**Why they convert:** each one promises *useful local knowledge* (where, how far, how much) in the first 2 s. Then they pay it off with a constant drip of small reveals, never a static frame. They end on a comment keyword. Our script has the same shape: a ₹9 Cr dilemma, then location proof, then the product, then "comment POOL".

## 2. Map look (the base)

| Item | Measured | Our spec |
|---|---|---|
| Base imagery | satellite, darkened and desaturated | satellite tiles, brightness ×0.55, saturation ×0.70, slight teal-green cast |
| Vignette | info.ghar: centre luma 147 → top edge 28 → corner 20 (≈ −80 % at the corners); realtorspov: centre 94, bottom 4 | radial vignette, corners −75 %, plus top and bottom gradient bands for the headline and caption zones |
| Active zone | teal **#27C8C5**, rim highlight **#49EDFB**; extruded slab ≈ 18–24 px tall with a darker side wall and a soft drop shadow (the "diorama" look) | Hyderabad West zone, teal **#2FD3C8**, extrusion 22 px, side wall ×0.55 luma, shadow 30 px blur at 45 % |
| Inactive zones | yellow #56583F, pink #864C5D, blue #21353D (≈ 35 % of full saturation) | other directions at 25 % opacity, desaturated |
| Camera | pitched 3D map, slow continuous push ≈ 1–1.5 %/s even on holds; moves 0.8–1.6 s ease-in-out | MapLibre camera, pitch 35–55°, bearing drift 0.6°/s, zoom drift +0.02/s on holds; moves ease-in-out cubic |
| Scene change | **blur-zoom**: motion blur clears over **4 frames** as the camera lands, then the headline blurs in | the same: 10–14 frame zoom with radial and motion blur peaking mid-move |

## 3. Graphics kit (timings in frames at 30 fps, measured from per-frame strips)

| Element | Measured behaviour | Our spec |
|---|---|---|
| Headline | heavy geometric sans caps, ≈ 7 % of frame height, top 12–24 %; **blur-in 6 frames** (opacity 0→1, blur 12→0 px) | Inter Tight 900 caps, 92–110 px, tracking −0.02 em, white #F6F2EA or gold; 8-frame blur-in, 6-frame exit |
| Sub-pill | yellow bar **wipes 0 → full width in 6 frames (f2–f8)**, then the text **types in over 6 frames (f10–f16)** | gold pill #E3A23A, dark text #0B1410, Inter Tight 800 30 px tracked +0.06 em; wipe 6 f + type 6 f |
| Step badge | numbered circle (teal #1CB1AF) above the headline | not used (it's their signature); we use a thin gold kicker line instead |
| Pins | white dot + pulse ring (ring expands and fades over ≈ 6 f); a new pin every **≈ 10 f (0.33 s)**; the "n / 12" counter ticks with each pin | white dot 14 px + aqua ring 2 px expanding 0→60 px in 12 f; dark label pill; billboard (faces the camera); stagger 4 f |
| Counter | ₹25→70→109→142→171→195→215→230→243→252→…269 CR over **≈ 28 f**, steps shrinking (ease-out cubic); blur-in 3 f | count-ups 24–30 f, ease-out cubic, the unit stays fixed, tabular figures |
| Routes | realtorspov: glowing neon paths; yellow_yards: the line draws on, then white; SIA: thick yellow glow roads | draw-on (trim path) with a 3-layer glow (core 6 px, 14 px at 40 %, 32 px at 15 %) and a bright moving head; aqua for local roads, **gold only for the airport route** |
| Icons and inserts | IT-tower, people and apartment icons pop in a grid; PDF card; comment button | school / hospital / university icon chips; comment-bar CTA |

## 4. Type and captions (the user's caption spec, measured against their reference)
- Caption block centred, **centre at 69 % height** (reference measured: 68–70 %). Zones: headline 12–24 %, map action 26–62 %, captions 63–76 %, nothing important below 82 % or in the right 10 %.
- **Inter Tight 800**:
  - normal 72 px white #F6F2EA;
  - **big 100 px gold #E3A23A** (places, times, numbers, project, CTA word);
  - small 44 px (fillers: lo, ki, nunchi, undi…).
  - Tracking −0.05 em, line-height 0.95, shared baseline.
- **English sub-line:** Inter Tight 600, 34 px, white at 75 %, fades in over 6 f.
- **Legibility:** shadow 0 4 24 rgba(0,0,0,.6) + 0 1 2 rgba(0,0,0,.5), and a 420 px scrim (transparent → rgba(6,17,14,.55) → transparent). No boxes, no outlines, no karaoke sweep, no bounce.
- **Word entrance:** 2 f before the spoken start, over 5 f: opacity 0→1, blur 6→0, rise 6→0, cubic-out. A gold word lands on the same frame as its map event.
- **Slogans** (ALL CAPS gold, 2 per reel): "₹9 CR: FLAT OR POOL VILLA?" (hook) and "COMMENT POOL" (CTA).

## 5. Palette (only these)
| Token | Hex | Use |
|---|---|---|
| ink | #06110E | scrims, card backs, pill text |
| map-dim | satellite ×0.55 | base |
| aqua | #2FD3C8 | active zone, local routes, pins' rings |
| aqua-hi | #8FF5EE | rim lights, route heads |
| gold | #E3A23A | caption emphasis, slogans, airport route, CTA |
| white | #F6F2EA | headlines, normal caption words, pins |
| sage-green | #1F5F4E | Sage brand accent: diorama plot, end card (sampled from the Sage logo wall and end card) |

## 6. Sound (measured on the references, applied through the house pipeline)
- References sit at −14.1 LUFS. The voice dominates, and the music bed sits about 18–22 dB under it.
- SFX are sparse and real (house pipeline: Openverse → real-sfx → earshot):
  - a whoosh 3–4 f *before* each camera move;
  - a soft pop per pin;
  - a tick per counter step;
  - one riser + impact into the Sage reveal (28.7 s);
  - a UI click when the comment is sent.
- Music: see the open questions (the user supplies it, or it's composed in code).

## 7. Source footage: best picks (measured: shot detection, Laplacian sharpness, frame review)

**Sage walkthrough, `screenrec_105605` (1312×738, cleaner than the 480p download; 36 shots):**

| Use | Shot | Source time | Why |
|---|---|---|---|
| Sage reveal / pool | #17 lap pool beside the villa | 91.5–94.7 | the single "private pool" image |
| Pool + villa facade | #16 | 86.5–91.5 | villa and pool in one frame |
| Villa exterior (3 floors) | #19 | 97.4–101.2 | clean G+2 facade, daylight |
| Villa row + parking | #14 | 79.0–84.6 | shows scale; 4 cars |
| Clubhouse | #20 | 101.2–108.7 | iconic curved-balcony clubhouse at dusk |
| 40 ft roads | #34 (night street) / #2 (arrival boulevard) | 156.5–160.2 / 12.4–23.6 | wide internal road |
| Night aerial (CTA background) | #35 | 160.2–169.4 | the whole community lit, pool |
| Sunrise aerial | #1 | 0–12.3 | establishing |

**Sage construction update, `screenrec_110014` (1314×738; 33 shots; shot #33 is the YouTube end screen: excluded):**

| Use | Shot | Source time | Why |
|---|---|---|---|
| Real site from the air (map → reality bridge) | #6 drone with location pin | 15.7–21.0 | the real site; dissolves from the satellite map |
| "169 villas" (real) | #8 aerial | 28.3–41.7 | real site scale (has the developer's own "169 SIGNATURE VILLAS" text: crop or use the clean part) |
| Proof it's being built | #22 scaffold row / #19 street | 82.6–87.9 / 65.7–71.3 | optional credibility beat |

The presenter shots (#2, #7, #9) are not used: the brief is no person on screen.

**User B-roll (all phone screen recordings of other people's reels, 506–564 px wide; upscale ×2 with Real-ESRGAN for picture-in-picture cards):**

| File | Content | Clean range (no burned-in text) |
|---|---|---|
| `ref_a_1504` | Financial District / skyline at night | crop below the "Financial District" title (top 12 %) |
| `ref_b_1509` | Narsingi drone, interchange | crop below the "Narsingi" title (top 15 %) |
| `ref_c_1514` | Shrewsbury International School | **text-free:** 9 s pool, 13–14 s classroom, 22–23 s campus exterior, 30 s sports hall, 31–32 s courtyard, 38 s cafeteria. Skip every titled shot (as the user asked) |
| `refs/ref_d_204659` | Prince Medical College & Hospital | sideways: rotate 90° counter-clockwise; aerials at 0–2.5 s and 17–25 s, sign at 7–12 s |
| `refs/ref_e_205539` | ISB Hyderabad campus | crop below the small title (top 20 %) |
| `img/telapur_station_board.png` | Telapur station board | Tellapur pin card |
| `img/kollur_skyline_orr.webp` | towers behind an elevated road | looks AI-generated: not used as proof of place |

## 8. Prompt Motion (prompt-motion.com, local copy in `docs/library/prompt-motion`)
It has no map or real-estate entries. Its 236 prompts are mostly "15 s motion showreel" briefs. We take technique only:
- blur-in kinetic type;
- staggered entrances (3–4 f);
- ease-out count-ups;
- "never a static frame".
