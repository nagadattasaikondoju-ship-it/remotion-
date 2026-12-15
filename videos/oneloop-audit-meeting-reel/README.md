# One Loop: "Not us." client-meeting reel (7 Dec 2026)

10.08 s · 1080×1920 · 60 fps. Three phone clips from the user, showing a One Loop client meeting: an over-the-shoulder shot, a laptop shot that pans the room, and the team listening and then explaining.
It's a pure edit: the meeting's own sound is muted, and nothing anyone says is transcribed or captioned (the user's call).

**Story.** The viewer is the business owner (`docs/playbook/oneloop-instagram.md`: "about us" stalls; the subject must be the viewer's business).
The contrast is the hook, and One Loop's free first step (Audit & Forensics, oneloop.in) is the payoff and the call to action.

| Time (s) | Clip | Text |
|---|---|---|
| 0–2.38 | A, over the shoulder, slow push that rushes into the drop | "Most agencies / pitch you *ads* / in the first meeting." |
| 2.38 (drop) | B, laptop | **Not us.** White flash, shake, big punch-in |
| 3.44 | B, punch-in on hands and laptop | "We open your *numbers* first." |
| 4.51 | C, team listening | AUDIT 01 · "Where leads *leak*." |
| 5.57 | B, pan across the room | AUDIT 02 · "Where ad money *burns*." |
| 6.63 | A, over the shoulder | AUDIT 03 · "What already *works*." |
| 7.69 | C, explaining with his hands, push-in | "Then we build *the plan*." |
| 8.76–10.08 | C, blurred and darkened | One Loop logo, "Free *audit* for your business.", a pulsing "Comment AUDIT" pill |

**Look**
- Cuts on every 2-beat step of the series song (113 BPM).
- A punch-in on each cut and a 2-frame horizontal whip-smear across it.
- Warm S-curve grade, +8 % saturation, vignette, and a soft dark band behind the text.
- Fonts: Almarai ExtraBold in cream, with Instrument Serif italic in copper #E59C69 (underlined) for the key word. These are the One Loop site fonts.
- The light stand on the left of clip B is cropped out.
- Nobody is named on screen.

**Sound**
- "DANCE…" (Slayyyter) from ep. 03's soundtrack: its pops land on these cuts. It's taken from `../mindly-site-reel/out/song.wav`, as in `../corvayu-ig-reel`. Loudness −14 LUFS.
- The no-song copy has real CC0 pops on the drop and on each step, plus the bar-chime on the end card, through the sound pipeline (`sfx_cues.json`).
  Post it with Instagram's "Use audio" on the reference reel.

`bash build.sh` gives `out/…_MASTER.mp4`, `…_share.mp4` and `…_share_SFX-only-no-song.mp4`. `DRAFT=1` gives a quick 720p preview.
The clips sit in `src/` (gitignored), linked from the user's uploads.
