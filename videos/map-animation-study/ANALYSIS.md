# Map reel analysis: "North, West, South or East Hyderabad?" (yellow_yards)

Source: `ref/reference.mp4`, the user's WhatsApp upload of 5 Dec 2026. It's a phone screen recording of an Instagram Reel: the Reels UI and status bar are visible, and the last second shows the phone's lock screen.
576×1280, about 53 fps, 79.1 s. Read at 1 fps across the whole film and at 5 fps around six key animations.

## What it is
A data-led real-estate explainer: **one satellite map of Hyderabad, split into 4 coloured markets** (North yellow, West blue, South green, East purple).
It visits each market with a headline, numbers, pins and routes, over a Tenglish voiceover with word-by-word captions and a funk music bed.
It ends on a comment prompt ("MEERU EKKADA?" = "Where would you invest?").

## Beat sheet (s)
| Time | Headline (top) | What the map does |
|---|---|---|
| 0–10 | **HYDERABAD** · 4 DIRECTIONS · 4 MARKETS | the 4 zones appear one at a time as the VO names them (South last, at 9.2 s) |
| 11–15 | **EKKADA INVEST?** · where are homebuyers buying? (yellow) | all zones, then a blur-out |
| 15–17 | **3,760 → 13,000** · homes sold in just 3 months | the map dims; a dot grid of house icons fills up |
| 18–20 | **61%** of all sales · West Hyderabad | the camera moves to the blue West zone, the others fade |
| 22–25 | **JOBS + GCCs** · driving residential demand | pins pop in: HITEC City, Gachibowli, Financial District |
| 26–29 | **₹151 CR** per acre · Kokapet Neopolis auction | the number counts ₹13 → ₹56 → ₹97 → ₹139 → ₹151 CR in about 0.8 s; a **cyan glowing parcel** pops in |
| 31–34 | **PRICE / SFT** | yellow price tags pop in at their locations (₹12,000/SFT, ₹15,000/SFT) |
| 35–37 | **AIRPORT CORRIDOR** · Shamshabad → Tukkuguda → Adibatla | blur-zoom into green South; a **yellow route draws on** from the AIRPORT pin to Tukkuguda |
| 38–40 | **NEXT GROWTH** · Tellapur · Kollur · Nallagandla | West, with three pins |
| 41–44 | **36,458** unsold flats in West (red) | the zone recolours blue → purple → **red**; the number counts 9,036 → 36,379 → 36,458 |
| 45–53 | **NORTH** · mid-budget opportunities; **+54%** Bachupally 2021–25 | pins: Miyapur, Bachupally, Kompally, Medchal |
| 55–56 | **200+** life-sciences companies | Genome Valley pin |
| 57–62 | **SOUTH** · established markets | pins: LB Nagar, Saroornagar, Dilsukhnagar … |
| 63–67 | **FUTURE CITY** · AWS data centre · Skills University · airport | a **dashed route draws on** from the airport to Bharat Future City |
| 68–75 | **EAST** · affordable homes · metro + flyovers; **JUST 5%** of sales | pins: Uppal, Nagole, Ghatkesar, Pocharam |
| 76–78 | **MEERU EKKADA?** · comments lo cheppandi | all 4 zones again, plus a mock comment box: "Meeru ekkada invest…" |

## The animation kit (everything is a small set of reusable moves)
1. **Base map:** a satellite photo of Hyderabad, darkened and desaturated (about 40 % brightness), so the colours pop. A thin yellow outline traces the Outer Ring Road.
2. **Zones:** soft-edged polygons at about 60 % opacity (yellow #E3B53A, blue #4A7FD0, green #3FBF6A, purple #8A4FD6).
   - Each enters with its outline first, then the fill fades in over about 0.4 s.
   - Its label is bold white caps with a tiny tracked subtitle ("IT + AIRPORT GROWTH").
3. **Camera:** a slow push or pan between zones. Scene changes use a **blur-zoom**: about 0.3–0.4 s of motion blur and scale, then a crossfade.
4. **Headline:** heavy condensed sans caps at the top (about 7 % of the frame height), white or tinted with the zone's colour. Under it sits a small tracked line ("WHERE ARE HOMEBUYERS BUYING?").
   - It fades in and fades or blurs out with the scene.
5. **Count-ups:** about 0.8 s, ease-out, with the unit fixed ("₹… CR", "… UNSOLD FLATS"). Negative numbers are red.
6. **Pins:** a white dot with a ring, plus a dark pill label in tiny white caps. They pop in with a slight scale overshoot, one per VO mention.
7. **Routes:** a curved line (yellow solid, or green dashed) that draws on from pin to pin in about 0.8–1 s. The end pin pops when the line arrives.
8. **Highlights:** a single parcel in neon cyan with an outer glow, popped in with a scale overshoot. Or a zone recoloured to signal good or bad news (blue → red).
9. **Infographic insert:** a dot or icon grid that fills to show volume (13,000 homes).
10. **Price tags:** yellow pills with dark text, anchored to map points.
11. **Captions:** Tenglish VO, 2–4 words at a time, white bold at the bottom. The key word gets a **yellow highlight box** ("nearly **13,000**", "acre ki **₹151**").
12. **Sound:** the VO, plus a funk / vocal-chop music bed at about −14 LUFS, plus soft UI pops on pins.

## Can we make this? Yes
Every move above is code-renderable with the tools already in this repo: Python/OpenCV frame compositing (the BRIDL360 and Sushma builds), Remotion, or HyperFrames.
The installed `map-animation` skill covers pins, routes, region highlights and camera moves. The house rules still apply: real recordings for sound, and no fabricated numbers.

What I need per video:
1. **The map:**
   - a screenshot or export of the area (Google Earth / Maps screenshots are fine for your own posts, with their attribution), or
   - I build it from open data: Sentinel-2 cloudless satellite imagery (EOX, CC BY 4.0) plus OpenStreetMap roads and place names (ODbL), each credited.
2. **The zones:** drawn on a screenshot, or just named (e.g. "West = Gachibowli, Kokapet, Tellapur"). I draw the polygons and pin the places.
3. **The numbers and their sources:** every count-up has to be a real figure; I won't invent stats.
4. **The script or VO:** your recording, or a Tenglish line-by-line script. Telugu TTS (SYSPIN) is available locally if you want a generated voice.
5. **Format:** 9:16, 30 or 60 fps, and roughly how long.
