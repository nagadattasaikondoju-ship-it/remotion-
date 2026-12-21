---
name: zane-hoyer-styles
description: Zane Hoyer's "Library of Viral Animations" — 100 ready animation prompts (3–7.5 s shots, mostly Blender) in 10 styles - Vox Documentary, Diagram Explainers, Apple Style, 3D Documentary, Maps, 2D Storytelling, Premium SaaS, Iman Gadzhi Style, Kinetic Text, Widgets & Pop-Ups. Use when the user asks for one of these looks, names a Zane Hoyer prompt or style, or wants a short viral-style animated insert, map flight, UI pop-up or documentary shot.
---

# Zane Hoyer styles (local prompt library)

Source: https://www.zanehoyer.com/ (free, no sign-in). No licence is stated, so the copy is **local only and gitignored**: use the prompts as working briefs, don't re-publish them or their frames and videos.

## Get the library
`docs/library/zane-hoyer/` (fresh container: `python3 -I tools/zane_hoyer_library.py`, about 33 MB; `--no-video` skips the 10 demo videos).

- `INDEX.md`: the 10 styles. `01-vox-documentary.md` … `10-widgets-pop-ups.md`: every prompt in full, with its story line, length, reference frame and demo video.
- `prompts/<style-id>/NN_<title>.txt`: each prompt as a plain file.
- `media/`: the reference frame for every prompt (`<key>.jpg`), the 10 style covers, and one demo video per style.
- Style ids: `banking` Vox Documentary · `notebook` Diagram Explainers · `focus` Apple Style · `oracle` 3D Documentary · `atlas` Maps · `neon` 2D Storytelling · `zenith` Premium SaaS · `cube` Iman Gadzhi Style · `rhythm` Kinetic Text · `zaneflix` Widgets & Pop-Ups.

## How to use
1. Pick the style and the closest prompt. Read the prompt and look at its reference frame (and the style's demo video) before building.
2. The prompts are written for Blender with local rendering, as a playable film plus a separate effects track plus an editable project. Use the `blender` / `blender-motion` skills for those. For 2D, UI and kinetic-text styles, rebuild them in Remotion or HyperFrames if that fits the project better.
3. Swap in the user's subject, brand and copy. Keep the prompt's structure: visual brief, then motion beats, then sound, then delivery.
4. House rules still win. Sound goes through the repo pipeline (Openverse → real-sfx → earshot), not the prompt's own sound notes. Captions and the One Loop / BRIDL360 briefs and "no fabricated clients" rules also apply.
5. Never copy the reference frames or demo videos into a client deliverable. They are references only.
