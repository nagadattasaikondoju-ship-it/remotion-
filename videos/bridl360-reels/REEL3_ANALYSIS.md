# BRIDL360 reel 3: raw-cut analysis and asset request (8 Dec 2026, analysis only, no edit)

Source: the 5 takes `footage/reel3 1st–5th.MP4` and the raw cut `out/BRIDL360_Reel3_RawCut_1080x1920_*.mp4` (42.4 s).
Method:
- silencedetect;
- Whisper large-v3-turbo in auto, Telugu and English modes (analysis only, no captions added; `out/reel3_transcripts.json`);
- frame review.

Standards: `../explainer-ref-study/STYLE_BIBLE.md`, measured against `../explainer-ref-study/REFERENCE_ANALYSIS.md`.

## What it is
- One locked-off camera, the same set in all 5 takes: the man from reels 1–2, now in a white shirt and cream trousers.
  - He's seated on a dark leather sofa with hands clasped, in front of a white wall.
  - A floor lamp and flowers sit on the left; a ceiling **CCTV dome is in frame at top centre**; a dark table edge runs along the bottom.
- Language: **Telugu with English words** (property, rule, fast, cheap, time, compromise, priority, budget, comment, shortlist, best).
  Whisper's script output is weak, so the reading below is an editor's romanisation. **Confidence is medium; the user must confirm the wording.**

## The script, as heard (Tenglish, romanised: please correct)

| Take | Speech in take (s) | In raw cut (s) | Romanised (best reading) | Meaning |
|---|---|---|---|---|
| 1 | 5.24–9.81 | 5.24–9.81 | "Property konEppuDu ee okka rule gurtu peTTukONDi. Chaala chaala Dabbulu, time save avutaayi." | "When you buy property, remember this one rule. It saves a lot of money and time." |
| 2 | 3.82–8.39 | 13.94–18.51 | "Manchi property fast gaa kaavaali ante, cheap gaa dorakadu. Time paDutundi, price ekkuva untundi." (**confirmed by the user, 8 Dec**) | "Want a good property fast? It won't come cheap. Otherwise it takes time, and the price is higher." |
| 3 | 2.50–5.89 | 21.32–24.71 | "Cheap gaa, fast gaa kaavaali ante manchidi dorakadu. Compromise tappadu." | "Want it cheap and fast? You won't get a good one. Compromise is unavoidable." |
| 4 | 2.82–8.18 | 27.83–33.19 | "MooDu oke saari evaru ivvaleru. Mee priority enti anedi munde decide cheyyandi." | "Nobody can give all three at once. Decide your priority up front." |
| 5 | 3.42–8.53 | 36.93–42.04 | "Mee budget, mee priority comment lo cheppandi. Mee kosam best properties shortlist chesi pampistaam." | "Tell us your budget and priority in the comments; we'll shortlist the best properties and send them to you." |

**The idea:** the "Good / Fast / Cheap, pick two" triangle applied to buying property, ending in a comment-to-get-a-shortlist CTA. It's a strong, visual concept.

**Third pair:** the user confirmed take 2 ends "time paDutundi, price ekkuva untundi", so "good + cheap → it takes time" is covered in take 2's second half.

## Problems in the raw material (measured)
1. **Every take opens with an off-camera "3, 2, 1, go!" countdown** (take 1: 0–3.7 s; 2: 0–2.8; 3: 0–1.9; 4: 0–3.2; 5: 0–2.6), then silence until he speaks.
   **The raw cut sent on 8 Dec still contains all five**: about 15 s of the 42.4 s is countdown or dead air.
2. **Usable speech is only ≈23 s** (4.6 + 4.6 + 3.4 + 5.4 + 5.1). The finished reel lands at about **24–27 s**.
3. **The framing is one static wide-medium shot:**
   - large headroom (his eyes at about 45 % of frame height), a low camera, the table edge at the bottom.
   - With one angle, jump cuts need alternating punch-ins (1.0 / 1.15 / 1.3); 1.35× is the softness limit on the 1080 source.
4. **The white shirt sits against a white wall:** low separation and flat light. It needs:
   - contrast and a warmth grade, plus a vignette;
   - a shallow-focus look (person segmentation + background blur) to lift him off the wall;
   - a dark plate behind the captions (white text on a white shirt fails contrast).
5. **The CCTV dome at top centre** distracts. Crop it out with the punch-ins, or paint it out (it's on a flat wall: an easy patch).
6. **Delivery is calm, seated, hands clasped** with few gestures. Energy has to come from the edit (graphics, punch-ins, music), not the performance. That's the REF-E model.

## Recommended treatment (for approval later; not built)
- **Hook (take 1, about 4.6 s):**
  - Frame 1: his face + "**1 rule**" in the hero style.
  - The triangle teaser (3 greyed corners) appears on "rule".
  - "Dabbulu" pops a ₹ icon, "time" a clock (REF-B-style gesture-anchored labels), both landing with a soft pop.
- **The triangle device** (REF-B tiles + style bible §9) is the spine of the reel. Corners: MANCHI (good) · FAST · CHEAP.
  - Take 2: GOOD + FAST light up blue, CHEAP greys out, price ↑.
  - Take 3: CHEAP + FAST light up, GOOD greys out with a red "compromise" underline.
  - Take 4: all three try to light → "×" → "decide your priority" with a tick and a finger-point punch-in.
- **Proof inserts** (REF-E metaphor inserts, but real): BRIDL360 project B-roll under "manchi property", a site-visit clip under "fast", a budget/price visual under "cheap" (real figures only).
- **CTA (take 5):**
  - A comment-bubble mock-up "Budget: ___ · Priority: ___".
  - Then "**shortlist**" as 3 real property cards sliding in.
  - Then the BRIDL360 logo, and a loop back to the hook.
- **Captions:** Tenglish romanised, exact words, 1–4 words per chunk, hero word in Instrument Serif Italic blue with an underline.
- **Sound:**
  - A light, confident bed that lifts for the CTA.
  - Pops on the triangle corners; one whoosh per insert; one soft hit on "compromise tappadu".
  - Pipeline: Openverse → Real SFX → Earshot. −14 LUFS.

## Asset request sheet (answer like "1 yes, 4 here's the file")
Marking: **R** = Required, **Rec** = Recommended, **O** = Optional. Fallbacks are only used if you decline. No stock or AI visuals without your OK.

### A. Brand and identity
| # | Item | Need | Why it improves the edit | Fallback if missing | For |
|---|---|---|---|---|---|
| 1 | BRIDL360 logo, high-res PNG with a transparent background or vector (SVG/AI/PDF) | R | A sharp logo on the end card and loop | The logo from the launch film + the text logo | CTA, last 2 s |
| 2 | Brand colours and fonts (if fixed) | Rec | Matches their other posts | #004AAD / Poppins + Instrument Serif (launch film) | All text |
| 3 | Instagram handle, WhatsApp/phone, website to show | R | A CTA people can act on | Comment-only CTA | CTA |
| 4 | The speaker's name and title, **and your OK to show a name tag** | O | Authority on first appearance | No name tag | 0.5–2.5 s |

### B. Footage
| # | Item | Need | Why | Fallback | For |
|---|---|---|---|---|---|
| 5 | BRIDL360 project B-roll: finished homes, gated communities, interiors (vertical or 4K, ≥1080p, any fps) | R | Shows "manchi property" literally | Sage by Raghava / RV Vibhuman footage from the launch film, **if you confirm it's OK to reuse here** | Take 2 |
| 6 | A site-visit clip (him or the team walking a site, pointing) | Rec | A visual for "fast" and for "we shortlist" | The 7 Dec client-meeting clips | Takes 2 and 5 |
| 7 | Under-construction / budget-project clips | Rec | A visual for "cheap" and "compromise" (contrast with #5) | A greyed graphic only | Take 3 |
| 8 | **OK to use the 7 Dec meeting clips** (him explaining to clients) as the "we shortlist for you" insert | Rec | Real proof of the service | Graphic cards only | Take 5 |
| 9 | A 2–3 s pickup take: a direct-to-camera line or gesture (a finger point / "one rule" with 1 finger raised), same set and shirt | O | Adds energy to a calm, static delivery; a natural punch-in point | Digital punch-ins only | Hook |
| 10 | Any 4K version of the reel 3 takes (if the camera recorded 4K) | O | Cleaner punch-ins past 1.35× | Limit punch-ins to 1.35× | Whole reel |

### C. Stills and graphics
| # | Item | Need | Why | Fallback | For |
|---|---|---|---|---|---|
| 11 | 3–5 photos of real properties BRIDL360 has shortlisted for clients (with permission to show; addresses can be blurred) | R | The "shortlist" cards in the CTA are real, not invented | Labelled placeholder cards ("Property 1/2/3"), no photos | Take 5 |
| 12 | A real shortlist message/PDF the team sends (client details blurred) | Rec | Strong proof: "this is what you'll receive" | Comment-bubble mock-up only | Take 5 |
| 13 | **OK to paint out the CCTV dome** on the wall | R | Removes a distraction from every frame | Crop it with the punch-ins (limits framing) | Whole reel |
| 14 | OK to use person segmentation for background blur + text behind him | Rec | Lifts the white shirt off the white wall; the premium REF-E look | A grade + vignette only | Whole reel |

### D. Audio
| # | Item | Need | Why | Fallback | For |
|---|---|---|---|---|---|
| 15 | Music: (a) an original score in the style of the launch film, (b) a trending Instagram audio posted with "Use audio", or (c) a royalty-free bed you have a licence for | R | Sets the energy and the CTA lift | (a) composed in code, a light, confident pulse | Whole reel |
| 16 | The Ultimate Editors SFX library Drive folder (if it exists now) | O | The house SFX palette | CC0 Openverse library (house pipeline) | Pops, whooshes |

### E. Facts to verify
| # | Item | Need | Why | Fallback | For |
|---|---|---|---|---|---|
| 17 | **Confirm or correct the 5 romanised lines above**, especially take 2 ("…cheap gaa dorakadu, time paDutundi, price ekkuva untundi"?) | R | Captions must be the exact words | I caption only the words I'm sure of | All captions |
| 18 | Is the third pair (good + cheap → takes time) said? If not, should the triangle show it anyway (graphics only)? | R | The triangle logic must be complete and honest | Show only the two pairs he says | Takes 2–4 |
| 19 | Any real numbers to show (typical price/sqft difference, how long a good deal takes, number of properties shortlisted so far), **with sources** | O | Numbers make the trade-off concrete | No numbers: icons only (₹, clock) | Takes 2–3 |

### F. Preferences
| # | Item | Need | Why | Fallback | For |
|---|---|---|---|---|---|
| 20 | Length: tight ≈25 s (recommended) or longer with B-roll breathing room | R | Pacing plan | ≈25 s | — |
| 21 | CTA keyword: keep "comment your budget + priority", or a single keyword like "SHORTLIST" (REF-D style, easier to automate DMs) | R | Conversion; single keywords are measurable | His spoken line + a "BUDGET" keyword pill | Take 5 |
| 22 | Caption style: mid-size clean (style bible default) or bigger, bolder, one word at a time (REF-D) | Rec | Look | Style bible default | All |
| 23 | Platform(s): Instagram only, or also YouTube Shorts / WhatsApp status | O | Safe zones and export copies | Instagram | Export |
| 24 | Cover / thumbnail text (e.g. "Good, Fast, Cheap: pick 2") | O | Profile-grid click-through | I propose 2 options | Cover |
| 25 | Should I re-render the plain raw cut without the countdowns now (about 10 min)? | O | A clean reference while you decide | — | — |
