# BRIDL360 reel 4: "This or That" (rapid-fire Q&A)

42.4 s · 1080×1920 · 30 fps. The user's 7 clips (`../bridl360-reels/footage/reel4 *.MP4`, MVI_1823 = Q4), the user's reference reel
(`ref/REF.mp4`, "True or Myth challenge") and music (`ref/music.mp3`, the same track as reel 3).

See `ANALYSIS.md` for the reference breakdown, what was adapted for BRIDL360, the edit plan, the captions and the sound plan.

- `edl.py`: clips, beats, exact spoken words with times, answer picks, the mid-video call to action.
- `grade4.py`: clean studio grade (no mask), single sharp camera frames → `out/graded/`.
- `build.py`: picture: face-tracked speaker with the zoom language, navy glass caption card, option buttons, the comment hook, flash paper-cut transitions, the BRIDL360 end card. `--stills t,…` for review frames.
- `make_audio.py`: voice, music bed (mild, sidechained), SFX cues for the house pipeline.
- `build.sh`: `bash build.sh` = quick preview; `bash build.sh final` = full-quality 1080p (H.264 High, CRF 16, AAC 48 kHz).
- Fonts (OFL, `fonts/`): Bebas Neue, Oswald, Poppins.
