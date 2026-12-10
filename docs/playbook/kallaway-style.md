# Kallaway editing style (talking head → animated explainer reel)

Source: an Ultimate Editors breakdown video the user pasted as a transcript (30 Nov 2026). It is the same UE school as
`sound-design.md` and `short-form-editing.md`. This file holds only what the transcript states. Exact hex values, the
font name and the motion timings are **not** in it: pin them from real Kallaway reels before claiming a match (see "Gaps").

## Why it works
- Only **28%** of a video is A-roll + text. **72%** is full-screen animation.
- Something new (an element or a whole scene) appears every **0.5–1 s**.
- Each visual does a storytelling job: it shows what is being said, so the viewer always has a reason to keep watching.
- Transitional lines ("These are three things I have to tackle") snap back to **A-roll + text** to reset attention between sections.

## The five fundamentals (every scene)
1. **Layout:** a fixed three-band frame.
   - Top third: cinematic headline text.
   - Centre: the animation.
   - Bottom: the speaker, **masked out of the background**, sitting at the bottom of the frame.
   - Shoot or clip the raw video horizontally so there's room to mask and place him low.
2. **Text:**
   - One simple sans family.
   - 6–7 words. The key phrase sits on the bottom line with a **red underline**.
3. **Colour:**
   - Ground: dark grey or light off-white (backgrounds and most elements).
   - **Red accent** on the single focus object of the scene, the one place the viewer should look. Only one.
4. **Backgrounds:** two only.
   - Dark: dark grey with a dotted texture and a vignette.
   - Light: off-white with a halftone texture and a grid that fades out toward the centre.
5. **Shapes:**
   - Circles for profiles and avatars; rounded squares everywhere; pills for emphasis.
   - Corner radius **20 px**, thin strokes, modern and clean.

## The 17 scene types (when each is used)

| # | Scene | Centre content | Use when he says… |
|---|---|---|---|
| 1 | Object showcase | a real object or document, rounded corners | shows proof or a real thing (credibility) |
| 2 | iPhone / video showcase | a phone or rounded video | talks about a piece of content or a video style |
| 3 | Circular previews | avatars or reels rotating in a circle around an object | creators, multiple reels |
| 4 | Listicle / chapters | rounded text rectangles, or a funnel split into labelled segments | progression, "3 things", the structure of the video |
| 5 | Script animation | a big script box, key words coloured | storytelling, writing, content |
| 6 | Graphs and numbers | a simple UI graph, coloured lines | growth, progress, results |
| 7 | Personal brand card | an Instagram-style profile card | personal brands, profiles |
| 8 | Claude / AI prompt | a prompt box or a document, rounded | a prompt or document he built |
| 9 | Element pipeline | logos or UI nodes joined by drawn lines | automations, systems, workflows, funnels ("you watch → you click → I get your email → you pay") |
| 10 | UI selectors | rounded options, the chosen one glows | choices or options |
| 11 | User field | a field of user icons, coloured by the logic | audience, how people react ("a circle closes in and selects the buyers") |
| 12 | Brain | a realistic 3D brain with icons or text | viewer psychology, "the mind of" |
| 13 | Circular lines | orbit lines with users or icons around a centre | the relationship between things and a core |
| 14 | Line roadmap | dots joined by a line, gaps filling in | story arcs, roadmaps, steps over time |
| 15 | Calendar | a calendar UI; days or months react to the words | days, months, timelines |
| 16 | Artistic illustration | a metaphor drawing (bullseye, road, horses) | an analogy |
| 17 | CTA end card | headline "Comment the word ___" plus a visual of the thing (YouTube preview, document) | every ending |

Each scene type is the five fundamentals in a different arrangement. Keep the headline, background, palette and layout constant; only the centre changes.

## Workflow (how to run an edit here)
1. **Plan first:** a two-column planning doc, with script lines on the right and the visual plan per line on the left.
   - Each line gets a scene type, the headline text (red-underlined phrase) and a reference image where possible.
   - Mark transitional lines as A-roll + text.
   - The user fills in or approves the plan before anything is built ("15 minutes of planning, 10× the result").
2. **Speaker:** mask the speaker out (person segmentation) and track him into the bottom band.
3. **Build scene by scene** in Remotion with the five fundamentals as shared components (Headline, Background dark/light, Avatar, RoundedCard, Pill, Line). Send a still or preview of each scene as it's finished.
4. **Render a full review cut.** Sound only after the picture is approved.
5. **Sound:**
   - A cue sheet: every on-screen event with its time and the SFX assigned.
   - Then place the sounds through the house sound pipeline (`sound-design.md`): whooshes on moves, textures on pops/clicks/line draws, risers into section changes.
6. Deliver a quick preview, then the 1080×1920 master + share copy (house rule).

Re-using elements across the video is part of the style: e.g. the hook's funnel returns later, everything but "OFFER" fades out, and that word slides to the top to open the section.

## Gaps (ask or measure before claiming "exact Kallaway")
- The exact red, greys and off-white hex values.
- The headline font and weight. The transcript says only "one simple sans".
- Animation timings and easing: text pop-up, UI slide-in, glitch on elements, line draws, arrow transitions.
- A reference set: the video's method is 10–20 downloaded Kallaway reels, broken down per scene type (design / animation / when used) and turned into a skill. Ask the user for the reels (or a Drive folder) to build a `kallaway-style` skill with measured values.
- Speaker masking tool: not yet chosen in this repo.
