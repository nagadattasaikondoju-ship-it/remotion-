# BRIDL360 reel 1: footage analysis (8 Dec 2026, analysis only)

Source: the Drive folder "bridl 360" (shared by Tarun), downloaded at original quality into `footage/` with `fetch_footage.py`.
Nothing was transcribed (the user's call), so this note covers picture, sound levels and sync only, not what is said.

## What it is
A **sit-down talking head**: one man in a blue-and-white striped shirt and cream trousers, on a dark leather sofa in an office.
He's the same man who explains to clients in the 7 Dec meeting clips. He isn't named here; ask before adding a name tag.
It's shot on two cameras:
- **A-cam (the 4 "bits"):** frontal, wide-medium.
- **B-cam (the 5 "side" clips):** a 3/4-profile medium close-up from his left.

## Clips
| Clip | Length | Format | What's in it |
|---|---|---|---|
| reel1 1st bit | 14.6 s | 1080p 59.94, sideways | Frontal wide. He talks with open, two-handed gestures (strong at 0–1 s, 4 s, 13 s); a hand goes to his face at the start |
| reel1 2nd bit | 10.2 s | 1080p 59.94, sideways | Same frame. Calmer, hands mostly at his lap, one gesture about 8 s |
| reel1 3rd bit | 8.5 s | 1080p 59.94, sideways | Same frame. Arms folded / hands together, the shortest and most still take |
| reel1-4th bit | 15.0 s | 1080p 59.94, sideways | Same frame. Steady delivery, a big hand lift at about 13 s |
| reel1 side1 | 6.6 s | 1080p 29.97, sideways | Close 3/4 profile, looking off-camera, speaking, hands low |
| reel1 side2 | 9.5 s | 1080p 29.97, sideways | Wider 3/4. Hand raised to the frame edge at the start, then talking |
| reel 1 side3 | 4.7 s | 1080p 29.97, sideways | Close 3/4, hands together at his chest, speaking |
| reel1 side 4 | 6.1 s | 1080p 29.97, sideways | Close 3/4, a hand lift at the end (5 s) |
| reel1 side 5 | 12.9 s | 1080p 29.97, sideways | Close 3/4, the longest side take. Gesturing hand at 0.5 s and 12 s |

Total: about 48 s of A-cam and about 40 s of B-cam.

## Technical notes
- **Rotation:** every clip was recorded sideways. The A-cam needs `transpose=1` (clockwise) and the B-cam `transpose=2` (counter-clockwise). Both then fill 1080×1920 exactly.
- **A-cam framing:** loose. His head sits at about 48 % of the frame height, with about 40 % headroom (blinds and three framed certificates).
  - Good for top-third text.
  - For a tighter medium shot, punch in about 1.3–1.4×. That's the most before softness shows; there's no 4K to crop from.
- **Sound:**
  - The A-cam carries the good voice track (−15 LUFS). The B-cam clips are a quieter camera mic (−25 to −29 LUFS).
  - Use the A-cam audio throughout; the B-cam is picture only.
- **Sync (audio cross-correlation):**
  - Only **side2 matches confidently**: it's the same moment as **1st bit from 4.38 s** (correlation 0.87). It can be a true synced angle cut in bit 1.
  - The other side clips don't line up with any bit (0.23–0.54): they're from other takes. He's visibly talking in them, so lips won't match the A-cam audio.
  - Use them only as short (under 1 s) reaction or cutaway shots, under music, or ask whether more takes exist.
- **Frame rates:** the A-cam is 59.94, the B-cam 29.97. Deliver at 30 fps, or at 60 with the B-cam frames doubled. The 60 fps A-cam allows smooth 50 % slow-motion on gestures.
- **Look:**
  - A-cam: cooler, bright blinds behind, face slightly under the background. It needs a face lift and lower highlights.
  - B-cam: warmer and softer, with a nicer face.
  - Match the two grades before cutting between them.
- **Set:** the certificates on the wall read as credentials; keep them in frame, they help trust. There's nothing personal or client-related to blur in frame.

## Edit options (not built)
- **Structure:** the files are named in order (1st → 4th), so the bits read as a script in four parts (about 48 s together).
  A 30–45 s reel is possible by tightening pauses (auto-editor style), or a 15–20 s cut from the strongest lines.
- **Rhythm:**
  - Alternate the A-cam wide with A-cam punch-ins (1.0× / 1.35×) every 3–5 s to hide jump cuts.
  - Use side2 as a real angle change inside bit 1.
  - Punch in on the big gestures (1st bit 4 s, 4th bit 13 s).
- **Captions:** a talking head needs them for mute viewing. That needs the words, by transcription (not done) or by the user sending the script.
  House rule: Tenglish romanised, exact words.
- **Proof cutaways:** BRIDL360's own portfolio footage (Sage by Raghava, Silpa's RV Vibhuman, from `../bridl360-launch`) can cover the lines about projects.
- **Reach note** (`docs/playbook/oneloop-instagram.md`): talking heads mostly reach existing followers.
  - Open on the strongest claim, framed for the viewer ("buying a flat in Hyderabad?"), not on an introduction.
  - Keep it short.
