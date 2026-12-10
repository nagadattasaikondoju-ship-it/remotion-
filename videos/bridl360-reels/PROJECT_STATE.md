# PROJECT_STATE: BRIDL360 reels + explainer style system (updated 8 Dec 2026)

Paste this into a new session to resume. Repo: `nagadattasaikondoju-ship-it/remotion-`, branch `claude/zen-mccarthy-53cko2`.

## Inventory (resources the user has given)

| ID | Type | Name / path | What it's for | Access |
|---|---|---|---|---|
| R1 | GitHub repo | this repo (`/home/user/remotion-`) | Video workspace: Remotion app, HyperFrames projects, tools, playbooks | fully available |
| R2 | Skills | `.claude/skills/` (195), indexed in `docs/skills-knowledge-base.md`; sources in `tools/skill-repos.json` | Motion, editing, captions, sound, delivery | indexed; read per task (not every SKILL.md is read up front) |
| R3 | Skill | `make-the-film` (jamesdimachkie, Apache-2.0, installed 8 Dec) | Working loop: idea → doubt test → workprint → look/fix → verified delivery | fully read |
| R4 | Docs | `CLAUDE.md`, `docs/playbook/*` (sound design, short-form editing, Kallaway, One Loop brand/IG, B-roll catalogues) | House rules (they win over skills) | fully read |
| R5 | Drive folder | "bridl 360" (Tarun): 24 clips, reels 1–4 | Footage | downloaded at original quality to `footage/` (`fetch_footage.py`) |
| R6 | Uploads | 5 explainer references (8 Dec) | Style study | analysed: `../explainer-ref-study/REFERENCE_ANALYSIS.md` |
| R7 | Uploads | 7 Dec client-meeting clips (3) | Proof B-roll | used in `../oneloop-audit-meeting-reel` |
| R8 | Earlier project | `../bridl360-launch` (v3 film: logo, fonts, palette, Sage/Vibhuman footage) | Brand source | available locally (footage reuse needs the user's OK) |
| R9 | User prompts | 5 production prompts + the "lead technical editor" prompt (8 Dec) | Method | applied (see the coverage audit) |

## Capability matrix

| Stage | Primary | Backup | Command / skill | Needs from user | Risk |
|---|---|---|---|---|---|
| Reference analysis | `explainer-ref-study/analyze_cuts.py` + contact sheets | `motion-video-production`, `reanimate` | `python3 analyze_cuts.py REF-X` | Original reel files for exact audio/HEX | Screen recordings lose the first 3 s of audio |
| Transcript + word timing | faster-whisper large-v3-turbo (local) | `auto-editor-transcribe` | `transcribe.py` | Confirmed Telugu wording | Telugu accuracy is medium: user confirms |
| Cut / silence detection | ffmpeg silencedetect, `analyze_cuts.py` | `auto-editor`, scenedetect | — | — | — |
| Edit planning | Style bible + JSON edit plan | `video-director` (qa_video.py), `make-the-film` loop | — | Answers to the asset sheet | — |
| Layout + captions | Python/PIL/OpenCV compositor (as in `../oneloop-audit-meeting-reel/build.py`) | Remotion (`caption-animation`, `embedded-captions`), HyperFrames `captions-overlay` | — | Exact script | Telugu → Tenglish romanisation must be confirmed |
| Motion graphics (triangle, tiles, counters, charts) | Python compositor presets | Remotion + `remotion-bits`, `animated-chart` | — | — | — |
| Person segmentation (text behind subject, background blur) | **gap: no matting model installed** | OpenCV GrabCut (weak) | — | OK to download a small open model (e.g. MediaPipe selfie segmentation, Apache-2.0) | Hair/hand fringing |
| VFX + grade | OpenCV LUT / curves (house pattern) | ffmpeg `eq`/`curves` | — | — | White shirt on a white wall |
| Paint-out (CCTV dome) | OpenCV inpaint / patch track (locked-off shot) | crop | — | OK to paint out | Low on a static shot |
| SFX | Openverse → `real-sfx` → `earshot` (house pipeline) | `earshot forge` | `tools/openverse_sfx.py`, `from_cues.py`, `mix.py` | — | Openverse rate limits |
| Music | Composed in code (`../bridl360-launch/score.py` style) | Trending audio via "Use audio" | `python3.13 score.py` | Music choice | Copyright: never bake trending audio into the master |
| Mixing / loudness | two-pass loudnorm −14 LUFS / −1 dBTP | earshot critique | — | — | — |
| Render / export | ffmpeg x264 MASTER (CRF 8–14) + share (CRF 17–20) | Remotion render | — | — | App upload ≤400 MB |
| QA | Style bible checklist (43) + earshot + frame sheets | `video-director` scripts | — | — | — |
| Revision | Preview (720p fast) → master | — | `DRAFT=1` pattern | Frame-level notes | — |

**Gap:** person segmentation. The smallest fix is a local open-licence selfie-segmentation model (ask before downloading).
Everything else is covered by existing tools.

## Decisions made
- Reel 3 style: REF-E (seated talker + metaphor inserts + text behind subject) + REF-B (1-2-3 tiles → **triangle device**) + REF-D (keyword CTA).
- Style bible: `../explainer-ref-study/STYLE_BIBLE.md` (30 fps delivery, BRIDL360 blue, Poppins + Instrument Serif italic, −14 LUFS).
- No transcription-based captions for the 7 Dec meeting reel (user's call). Reel 3 was transcribed **for analysis only**; captions wait for the user's wording.

## Open questions (reel 3)
The 25 numbered items in `REEL3_ANALYSIS.md`. The top 5:
1. #17 — confirm the script.
2. #18 — confirm the third pair.
3. #5/#8/#11 — proof footage and photos.
4. #13 — CCTV paint-out.
5. #15 — music.

## Known issue
The reel 3 raw cut (8 Dec) still includes the "3-2-1-go" countdowns at each take head. #25 offers a clean re-render.

## Coverage audit of the user's prompts
| Prompt | Status |
|---|---|
| 1. Forensic analysis | **Done**: `REFERENCE_ANALYSIS.md`. Timelines are event-level (not every frame), with confidence tags and unknowns listed |
| 2. Style bible | **Done**: `STYLE_BIBLE.md` (12 sections, 43 checks, always/never) |
| 3. Motion-graphics engineering | **Planned**: build the presets (triangle, tiles, caption engine, punch/shake, ducking) once the assets are in. The toolchain is the house Python/OpenCV compositor (proven here), not mixed |
| 4. Sound brief | **Partly done**: style bible §10. The full SFX cue sheet follows the edit timeline (house pipeline replaces stock-library sourcing) |
| 5. Asset interview | **Phase 1 done** (25 questions); phases 2–4 wait for the answers |
| Lead-editor inventory | **Done** in compact form (this file) |

## Next steps
1. User answers the asset sheet.
2. JSON edit plan + table.
3. Self-review against the checklist.
4. 720p preview.
5. Master + share.
