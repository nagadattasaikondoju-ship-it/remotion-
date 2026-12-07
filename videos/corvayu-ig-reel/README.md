# Corvayu Health — "if I handled your healthcare brand's Instagram… ep. 04"

10.08 s · 1080×1920 · 60 fps. The same edit as ep. 01–03 (`../morrow-ig-reel`, `../aavarya-ig-reel`, `../veridale-ig-reel`).
This time the brand and its profile are made here too (the user asked for "everything").

## The brand (a concept, made for this reel)
- **Corvayu Health** (`corvayu.health`): cor = heart, vayu = breath. A web search (7 Dec 2026) found no business using the name; "Elvanta", "Kaivora" and "Halcyra" were taken.
  Post it as a concept, not as a client case study.
- **Mark:** a soft medical cross with a heartbeat line through it. Wordmark CORVAYU in tracked caps over a small HEALTH.
- **Palette:** deep teal #0F4C47 / #17635C, mint #CBEDE3, coral #EF7A5A, cream #FBF6EE, ink #12302D, sun yellow #F4C95D.
  **Type:** Inter (UI and posts), Fraunces (post headlines).
- **Profile:** "Medical & health"; bio "Multispeciality care for every age. Consults · Diagnostics · Home sample pickup"; Hyderabad | Secunderabad; www.corvayuhealth.in.
  It ends on 386 posts, 24.8K followers and 52 following.
- **Highlights:** Doctors · Services · Health Tips · Checkups · Camps · Locations.
- **Grid (9 designed posts):**
  - Row 1: Care that listens · Full-Body Checkup · heart-attack warning signs.
  - Row 2: Our specialists · logo · free BP & Sugar camp.
  - Row 3: World Heart Day · home sample pickup · "Adults need 7+ hours of sleep".
- **Health facts on the posts are real:**
  - Heart-attack warning signs: chest pain or pressure; pain in arm, back, neck or jaw; shortness of breath; cold sweat, nausea or dizziness.
  - 108 is India's emergency ambulance number.
  - World Heart Day is 29 September.
  - Adults need 7 or more hours of sleep (CDC).

`profile.html` draws the finished profile in the ep. 03 941×1671 layout. `node render.mjs profile` renders it at DPR 1080/941 to `img/profile.png` (1080×1918).

## Hook (0–2.38 s)
- Footage: MVI_0706 from One Loop's B-roll (the local copy in `../oneloop-redesign-reel/broll/`), turned upright with `transpose=2`, from 2.00 s.
- What happens: he's thinking, hand on chin, then his hand drops and reaches for the laptop as the beat drop cuts to "his screen".
- Caption in the series style: lemon #FFE81A Fraunces Black, arched top and bottom lines, a dark outline, shadow and darkening band.
  Text: "if i handled / your healthcare / brand's / instagram... / ep. 04". "your healthcare" is at 108 px so it fits the width.
- The person isn't named on screen.

## Profile build (from the beat drop)
One step every 2 beats (113 BPM), as in ep. 03:
1. Name, logo, link, Following button, nav avatar.
2. Bio.
3. Highlights.
4. to 6. The grid, row by row, while the stats count up.

Wireframe labels: Brand promise · Health packages · Health tips · Our specialists · Brand identity · Wellness camp · Awareness days · Diagnostics · Wellness tips.

## Sound
- Real CC0 SFX through the sound pipeline (Openverse → Real SFX → Earshot), on the same cue list as ep. 03:
  - a pop on each build step;
  - the bar-chime shimmer when the grid completes.
  - The Real SFX critique scored sync 10/10.
- The SFX-only copies carry the SFX at +9 dB (peaks about −6.7 dBTP), since there's no song under them.
- **Song:** "DANCE…" (Slayyyter), the series song, taken from ep. 03's own soundtrack.
  - The only copy on this machine is `../mindly-site-reel/out/song.wav` (local, gitignored): ep. 03's audio with 6 beats repeated.
  - `assemble.sh` undoes the repeat, which gives ep. 03's exact 10.08 s: the song plus its pops and chime, on the same 2-beat steps as this reel.
  - Checked: pops within 7 ms of the steps. No extra SFX go on top. Two-pass loudnorm to −14 LUFS.
  - With the original reference recording, `REF=<file> bash assemble.sh` builds from the clean song instead.
- **Posting:** to keep the song licensed, the SFX-only copy can be posted with Instagram's "Use audio" on the reference reel.

## Outputs (`out/`)
- `…_MASTER_SFX-only-no-song.mp4` (CRF 8)
- `…_share_SFX-only-no-song.mp4`
- `…_MASTER.mp4` and `…_share.mp4`, with the song (−14 LUFS).
