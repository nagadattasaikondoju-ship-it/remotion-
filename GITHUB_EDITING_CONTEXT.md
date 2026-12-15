# GITHUB_EDITING_CONTEXT.md

Context file for any AI assistant continuing this user's work. Read it completely before acting. Where this file and the repo's `CLAUDE.md` disagree, `CLAUDE.md` in the repo is newer and wins.

Compiled 10 Dec 2026 from:
- the long-running Claude Code session `session_01UuWqPt3n61QZk8EuteSYDJ` (user messages from 16 Nov to 10 Dec 2026, 518 genuine messages);
- the repo's git history (248 commits since 23 Sep 2026);
- `CLAUDE.md` and the playbooks in `docs/playbook/`;
- the project folders under `videos/`.

Messages from before 16 Nov exist only as commits and `CLAUDE.md` rules, not as transcript.

---

## 1. Purpose and overview

### Who the user is
- **Name:** Naga Datta (K. Naga Datta Sai). Founder of **One Loop**, a Hyderabad "growth intelligence collective": web, marketing, automation and branding for businesses.
- **Clients and brands they produce video for through this repo:**
  - **One Loop** (their own brand);
  - **Dr. Sri Sushma Multispeciality Dental Clinic** (Moula Ali, Hyderabad; dental client);
  - **BRIDL360** (Hyderabad real-estate discovery and advisory platform; the client contact is Raghavendra), with its portfolio projects **Sage by Raghava** (Kollur premium villas) and **Silpa's RV Vibhuman**;
  - **Siyari** (lab-grown diamonds);
  - a kennel / pet client;
  - the "if I handled your … brand's Instagram" episode series (Corvayu, Veridale, Morrow, Aavarya), with their own fictional brands.
- **How they talk:** they talk to the assistant mostly by **voice dictation**, so messages are long, conversational and repetitive, full of "Okay", "See", "the thing is that", "right?" and typos.
  - They write in **English mixed with Telugu ("Tenglish"/"Tinglish")**: "okkasari" = once, "chesi group lo pettu" = put it in the group.
  - Brand names often come out misspelled by dictation: "Biddle 360" / "Bridal 360" = BRIDL360, "Saga by Raghava" = Sage by Raghava, "Web Human" = Vibhuman, "Shushma" = Sushma.
- **Location / time zone:** India (IST). WhatsApp timestamps are in IST.

### What the GitHub repo is for
- A **video-editing workspace**, not a software product. Every deliverable is a video (Instagram Reel / Short, sometimes 16:9 or 4K) built in code:
  - Remotion (React);
  - HyperFrames (HTML);
  - Python and FFmpeg pipelines;
  - three.js / WebGL;
  - Manim, Lemo-Opuscar and similar tools.
- The assistant acts as **editor, motion designer and sound designer**. The repo stores the code, scripts, briefs, cue sheets and playbooks so any edit can be re-rendered. Big media stays out of git.
- **Overall goals:**
  - premium, reference-matched short-form videos for clients;
  - quick previews to approve;
  - full-quality masters delivered as files;
  - captions and ad copy that convert;
  - a growing house playbook (sound, captions, brand data) so quality stays consistent.

---

## 2. Repository inventory

### 2.1 `nagadattasaikondoju-ship-it/remotion-` (the only repo in scope)

| Field | Value |
|---|---|
| URL | https://github.com/nagadattasaikondoju-ship-it/remotion- |
| Purpose | Video-editing workspace: a Remotion talking-head auto-edit pipeline at the root, plus one folder per video project under `videos/` |
| Default work branch | `claude/zen-mccarthy-53cko2`. Every session commits and pushes here. |
| Other branches | `claude/affectionate-maxwell-ttglh2` (PR #1, draft, "Auto-edit pipeline for talking-head vertical shorts"; already an ancestor of the work branch). `claude/vibrant-edison-ae7gxa` (PR #7, draft, "Add bridl360-key-reel: 14s Hyderabad key-reveal brand reel"; not checked out here). |
| Pull requests | #2–#5 merged from `claude/zen-mccarthy-53cko2` (Sep–Oct 2026). **#6 is open** on `claude/zen-mccarthy-53cko2`, title "ai-voice-agent-reel call screen + new claude-website-listicle-2 reel". The title is stale: the branch now carries ~200 more commits. #1 and #7 are open drafts. |
| Commit authors | 245 by `Claude <noreply@anthropic.com>`, 3 by the user |
| First commit | `31be62f 2026-09-23 Scaffold Remotion Hello World project with create-video` |
| Latest commit (10 Dec 2026) | `d00a1fa BRIDL360 Reel 3 animated: calm explainer board (one steady triangle, trade-off rows, breathing holds), 4 critique rounds` |

**Tech stack**
- Node 22.23.5, npm (`package.json` / `package-lock.json`); Remotion 4.0.527 (`remotion`, `@remotion/cli`); React 19.2.3; TypeScript; ESLint.
- Python 3.11 (plus 3.12 for some tools), FFmpeg 6.1.1, Playwright + preinstalled Chromium.
- HyperFrames skills.
- Python audio: librosa, faster-whisper; Real-ESRGAN upscaler; Chatterbox voice clone (`tools/voice-clone`); SYSPIN Telugu TTS (`tools/syspin_tts.py`).
- `earshot` (sound measuring and generation) and `real-sfx` (Clipwing sound placement).

**Folder structure**
```
CLAUDE.md                 # repo memory: house rules (most important file)
README.md                 # root pipeline: talking-head -> vertical short (stages 1-4)
src/  pipeline/  scripts/ # root Remotion auto-edit pipeline (transcribe, EDL, faces, render)
docs/
  playbook/               # house standards: sound-design.md, short-form-editing.md, kallaway-style.md,
                          # oneloop-brand.md, oneloop-broll-catalogue.md, oneloop-instagram.md,
                          # kennel-shoot-catalogue.md, map-explainer-reference.md
  library/prompt-motion/  # 236 Prompt Motion entries + 5 skills
  skills-knowledge-base.md
tools/                    # installers + helpers: install_skill_repos.py, skill-repos.json, setup_skill_clis.sh,
                          # setup_sfx.sh, openverse_sfx.py, real-sfx.config.json, real-sfx.index.json,
                          # upscale_realesr.py, syspin_tts.py, voice-clone/, openmotion-local/, lemo-opuscar/ (gitignored)
assets/sfx/               # openverse/ (CC0 library with credits.json), earshot/
.claude/skills/           # ~200 installed skills (real-sfx, earshot, hyperframes, remotion-*, …)
videos/<project>/         # one folder per video (≈60 projects)
research/  public/  voice-test/
```

**Typical project folder** (example: `videos/bridl360-reel3-anim/`)
```
BRIEF.md            # brief in TOPIC/STORY/FORMAT/LOOK/MOTION/SOUND/QUALITY CHECK/RULES form + critique-round log
README.md           # research applied, shot list, how to build
build.sh            # `bash build.sh preview|final` (SKIP_PIC=1 reuses the last picture)
make_audio.py       # voice + music bed + sidechain, writes out/bed.wav
sfx_cues.json       # cue list for real-sfx
sfx_map.json        # kind -> chosen recording map
PEXELS_CREDITS.csv  # stock footage credits
remotion/           # Remotion app (src/Reel.tsx, src/Root.tsx, scripts/stills.mjs, public/clips + public/img gitignored)
inputs/             # gitignored source media
out/                # gitignored renders
```
Other projects add `BEATSHEET.md`, `PLAN.md`, `STYLE-BIBLE.md`, `BREAKDOWN.md` (forensic reference analysis), `REF_SFX.md` and `style.json`. Seven projects have their own `CLAUDE.md`.

**Projects in `videos/` (by brand)**

| Brand | Projects |
|---|---|
| BRIDL360 / real estate | `bridl360-launch`, `bridl360-growth-reel`, `bridl360-reels` (raw cuts, CEO_REFERENCES.md), `bridl360-reel3`, `bridl360-reel3-anim`, `bridl360-reel4`, `bridl360-reel2-anim`, `sage-kollur-reel`, `sage-villas-breakdown`, `map-animation-study`, `explainer-ref-study` |
| Dr. Sri Sushma (dental) | `sushma-clinic-reel` (approved v3), `sushma-trio`, `sushma-showcase-trio`, `sushma-combo-reel`, `sushma-clock-reel`, `sushma-gum-anime`, `sushma-implant-anime`, `sushma-jerry-reel`, `sushma-resolution-reel`, `sushma-sensitivity-explainer`, `sushma-wegotyou-reel`, `sushma-wisdom-reel`, `clinic-yellow-wall-explainer` |
| One Loop | `oneloop-client-one`, `oneloop-explainer`, `oneloop-showreel`, `oneloop-swiss-growth`, `oneloop-9posts-reel`, `oneloop-adaudit-reel`, `oneloop-audit-meeting-reel`, `oneloop-build-reel`, `oneloop-day-brolls`, `oneloop-docs-reel`, `oneloop-intro-reel`, `oneloop-meme-reel`, `oneloop-network-reel`, `oneloop-pet-client-reel`, `oneloop-redesign-reel`, `oneloop-scale-reel`, `oneloop-story-reel` |
| Instagram "if I handled your brand" series | `corvayu-ig-reel` (ep. 04 healthcare), `veridale-ig-reel`, `morrow-ig-reel`, `aavarya-ig-reel` |
| Siyari diamonds | `siyari-reel`, `siyari-reels2` |
| Kennel | `kennel-babies-reel`, `kennel-bobbattu-reel`, `kennel-story-reel` |
| Misc / early | `unapologetic-reel`, `iphone-duo-reel`, `iphone-duo-landscape`, `claude-website-listicle`, `claude-website-listicle-2`, `claude-website-reel-fix`, `ai-voice-agent-reel`, `hat-fellows-reel`, `mindly-site-reel`, `three-angle-reel`, `three-angle-stickman`, `why-venture-reel`, `deploy-act` |

**Current state (10 Dec 2026)**
- BRIDL360 Reel 3 animated: master delivered (`out/BRIDL360_Reel3_Animated_MASTER_1080x1920.mp4`, 25.5 s, −13.7 LUFS, plus `_INSTAGRAM` and `_phone`).
- BRIDL360 Reel 2 animated: master delivered (35.4 s).
- Reel 4 and the Sage Kollur map reel: delivered.

**Known issues**
- **Disk is very tight:** ~1.5 GB free of the session allowance. Remotion leaves `/tmp/remotion-webpack-bundle-*` folders (each copies `public/`, 179–317 MB); the build scripts now delete them.
- `.claude/skills/real-sfx/scripts/__pycache__/common.cpython-311.pyc` changes on every run. Restore it with `git checkout -- …` before committing.
- Python prints a harmless `_distutils_hack` traceback on every run.
- Google Drive connector downloads are capped at ~10 MB per file. Larger clips need a direct upload to chat, or a public share link.
- Freesound CDN and Wikimedia downloads return 403 from cloud sessions.
- PR #6's title and description no longer describe the branch.

---

## 3. Editing style and preferences

### 3.1 Code style (as practised in this repo)

**Remotion projects**
- One `Reel.tsx` per project holds every scene as a component.
- Small helpers sit at the top: `clamp`, `ramp`, easing functions (`eoX`, `eIn`, `eio`, `back`).
- Constants are in CAPS: `DUR`, `FPS`, `HOLDS`, `SHOTS`, `ROWS`, `BGS`.
- Scene timing comes from **word timings of the voice** (old/new clocks with `toNew` / `toOld` when holds are inserted).
- Composition IDs are PascalCase (`Reel3Anim`).

**Python helpers**
- Python is for the pipeline: `make_audio.py`, `prep_clips.py`, `build_captions.py`.
- Run them with `python3 -I` when they touch downloaded data.

**Build scripts**
- `build.sh` with `set -euo pipefail`, modes `preview` and `final`, and a `SKIP_PIC=1` env knob.
- Fixed order: picture render → audio → real-sfx placement and mix → critique → two-pass loudnorm to −14 LUFS / −1.2 dBTP → encodes.

**Comments**
- Short, and they explain *why*: `# render leftovers copy public/ (clips) into /tmp`.

**File naming of deliverables**

| File | Spec |
|---|---|
| `<NAME>_MASTER_1080x1920.mp4` | H.264 High, CRF 16, AAC 320k |
| `<NAME>_INSTAGRAM.mp4` | ≤ 11 Mbps |
| `<NAME>_phone.mp4` | < 30 MB |
| `<NAME>_PREVIEW.mp4` | half resolution, fast encode |
| `_share.mp4` | used in older projects |
| 4K masters | `2160x3840` when 4K is asked for |

**Assets**
- Big media goes in gitignored `inputs/`, `out/` and `remotion/public/clips`.
- Reuse assets by hard-linking them between projects instead of copying (disk).
- Credit stock footage in `PEXELS_CREDITS.csv`.

### 3.2 Documentation style
- Markdown, plain and factual, with tables for shot lists, cue sheets and credits.
- Every project gets a `README.md` covering story, look, sound and how to build, plus a `BRIEF.md` or `BREAKDOWN.md` when references are involved.
- `CLAUDE.md` is the repo memory. Each new standing rule the user gives becomes **one bullet there**, dated, with the user's wording. Example: "**BRIDL360 talking-head reels (user's rule, 10 Dec 2026):** the talking head is on screen at most 2–3 times…"
- Reference studies are "forensic": timecodes, measured cut lengths, fonts, colours (hex), SFX per cut.

### 3.3 How much to change per edit
- **Revisions are targeted.** The user usually says "just a small change" and lists exact fixes ("At from 4 second to 6 or 7 second … in the triangle … blurry"). Change only that, and keep everything they liked.
- **Rebuilds happen only when the user rejects the whole thing.** Examples:
  - "Oh my god … kind of worse … Just do how the exactly the reference video is";
  - "Rod, this is not the launching video I am expecting".
- When the user says the edit is near final ("we gave it to its maximum", "we can't do many changes"), give only small refinements: no restructuring, no new footage, runtime within ±2 s.

### 3.4 Always / never

**Always**
- Study the reference video frame by frame before editing, and match it closely: cut points, transitions, music, SFX, caption style. User: "do exactly like the reference video how the transitions are."
- Send a **quick low-quality preview first** for revisions, then render the full-quality master after approval. User: "okay send preview first next time"; "give me one more edit with only the preview, and afterwards we can do the master".
- Send finished videos **as files in the chat** (master + share copy). User: "send me the file once it's done"; "give that video in this chat".
- Give a time estimate up front and on request, in one line. User: "more how much time ?just one line"; "how much timr just number".
- Run long renders in the background so other work can continue. User: "run it in background so that we could work on the next reel"; "can u do another video edit simuntanesoly?"
- Use real recorded SFX through the house sound pipeline: minimal, premium, only on moments that matter.
- Use the existing end cards (Dr. Sushma clinic end card, BRIDL360 end card) instead of new logo endings.
- Keep text crisp, footage clear and colour natural. Upscale low-res footage with AI.
- Captions in Tenglish romanised Telugu (not translations) for Telugu speakers.
- Reuse assets already downloaded (Pexels, Sage footage, SFX packs) before fetching more.
- Commit and push after every meaningful change.

**Never**
- Never make SFX that sound synthetic, "repeating", or cluttered. User: "the SFX that you have done is worse … use the exact, exact SFX or sound or music that it has instead of you creating one more".
- Never loop the reel. User: "I need one reel. I just don't need that running in a loop."
- Never use blurred fills or blur effects on clips the user gave. User: "What's that blurry effect … I don't want that blurry … I just need clean … video".
- Never apply a colour grade that degrades footage. User: "this is some color correction that's actually worsening the whole video … make it clearer in the natural light".
- Never pace explainers in a rush. User: "we need the explanation, not the fastiness or the hurry burry".
- Never show the talking head more than 2–3 times in BRIDL360 reels.
- Never say the doctor's name in synthesised voice when it's mispronounced; put it on screen instead.
- Never fabricate client identity, results, press or payment records.
- Never use paid APIs or credits without asking (Higgsfield, ElevenLabs, Gemini, invideo generation, etc.).
- Never run `earshot llm`: it uploads audio to Google.
- Never add huashu-motion's "Made with huashu-motion" signature.
- Never put a secret in chat, commits or env files.

---

## 4. Commit, branch and PR conventions

### Commit messages
- **Format:** `<Project or area>: <what changed, in plain words, with the key specifics>`.
- New project: `Add <folder>: <one-line description>`.
- Present tense, no trailing period, often with parentheses or a list after a colon.
- No conventional-commit prefixes (`feat:` etc.).

Real examples:
```
BRIDL360 Reel 3 animated: calm explainer board (one steady triangle, trade-off rows, breathing holds), 4 critique rounds
BRIDL360 Reel 2 animated: handshake shot clean (no blur fill, hard cuts)
BRIDL360 Reel 2 animated: user's handshake clip (AI-upscaled) on 'oka contact, mottam process easy'
Repo memory: BRIDL360 talking-head rule (TH max 2-3 times, visually heavy, reuse assets)
Add bridl360-reel3: Good/Fast/Cheap triangle explainer (BRIDL360), renderer, sound, 4K upscale
bridl360 reel 3: take 2 wording confirmed by the user
BRIDL360 reel 4: parallel grading and rendering on all cores (same output, ~3x faster)
Showcase trio: compact masters (CRF 12 slower, about 60% smaller, PSNR 49.5+ dB)
CLAUDE.md: send a quick preview first for revisions, then the full-quality master
Install make-the-film skill (jamesdimachkie/make-the-film @ 04f6df4, Apache-2.0)
Smile Swap v3.3 (work in progress, not yet rendered): one continuous take of MVI_0966 ...
```

**Trailer** on every commit (from the session's attribution rule):
```
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01UuWqPt3n61QZk8EuteSYDJ
```
Never put a model ID in commit messages, PR titles or bodies, or code comments.

### Branches
- Work on `claude/zen-mccarthy-53cko2`. Push with `git push -u origin HEAD:claude/zen-mccarthy-53cko2`, retrying network failures up to 4 times with backoff.
- Don't push to any other branch without explicit permission.
- If a push is rejected because the remote has new commits: `git fetch origin <branch> && git merge --no-edit FETCH_HEAD`, then push again. Never force-push or rebase.

### Pull requests
- After a push, open a **draft** PR if none is open for the branch. Here PR #6 is already open, so keep pushing to it.
- PR descriptions end with:
  ```
  🤖 Generated with [Claude Code](https://claude.com/claude-code)

  https://claude.ai/code/session_01UuWqPt3n61QZk8EuteSYDJ
  ```
- GitHub comments end with the footer `---` + `_Generated by [Claude Code](https://claude.ai/code)_`.
- Merge strategy seen: merge commits ("Merge pull request #N from …"). The user merges; the assistant never merges or approves.
- No PR template exists in the repo.
- Review expectations: the user reviews the **video**, not the code. They have never commented on code diffs.

### Before committing
1. `git checkout -- .claude/skills/real-sfx/scripts/__pycache__/common.cpython-311.pyc`
2. Don't commit media, `out/`, `inputs/`, third-party SFX, licensed or unlicensed downloads, or private voice audio (`ref.wav`). Add to `.gitignore` per project (90 rules exist, e.g. `videos/bridl360-reel3/out/`).
3. A Stop hook (`~/.claude/stop-hook-git-check.sh`) blocks ending a turn with uncommitted, untracked or unpushed work: "There are uncommitted changes in the repository. Please commit and push these changes to the remote branch." Commit and push, or gitignore.

---

## 5. Workflow and process

### How the user gives tasks
1. **Uploads** raw footage, reference reels, music or images (`@"/root/.claude/uploads/…mp4"`), shares Drive folders or links, or pastes Instagram profile links.
2. Pastes a **long role prompt** ("ROLE Act as a senior motion-graphics director…") or dictates a long voice message describing the edit.
3. Often asks for **analysis only first**: "start with reel 1, analyse all the clips just analysis dont execute"; "Don't execute it. Just say me yes or no."
4. Gives approvals in short phrases: "yes render the master", "approved, render the full quality master", "this is perfect good job claude".
5. Polls progress: "how much time left?", "is it done?", "any update ?", "send me the file once it's done".
6. Asks for side deliverables: reel captions ("give me presise annd high converting"), scripts in Tinglish, Meta ad plans, Instagram broadcast messages.

### What to confirm first
- **Confirm before:** spending money or credits; uploading to a third-party service; sending email; choosing B-roll when they asked to be told first ("before you choose a b-roll, just let me know"); tagging a face with a name; using an unclear spoken word (give your best guess and flag it, e.g. "time paDutundi").
- **Don't block on:** small creative choices. They want work done ("start directly" means skip questions but still deliver the cue sheet).

### Handling ambiguity
- Pick the best option, say which you chose in one line, and proceed.
- When the meaning of Telugu speech is uncertain, transcribe (Whisper `large-v3-turbo`), mark the doubt, and ask. The user answers precisely: "the thing is that time పడుతుంది and price ekkuva untundi".

### Standard pipeline for a new reel
1. **Forensic reference analysis** (`BREAKDOWN.md` / `BRIEF.md`): measure cuts, transitions, caption fonts and colours, music, and SFX per cut.
2. **Footage analysis and asset list:** what's in each clip and what's missing. Ask for missing assets in one list.
3. **Script** (Tenglish when Telugu) with a meaning table if asked.
4. **Storyboard / style frames or a contact sheet** for big new looks. Wait for approval when the user's prompt says so.
5. **Build** (Remotion / HyperFrames / Python), then critique frames every 0.5 s in ≥ 4 rounds, logging the fixes in `BRIEF.md`.
6. **Sound pipeline:** Openverse / real recordings → real-sfx placement → earshot QA. Loudness −14 LUFS, peak ≤ −1.2 dBTP.
7. **Preview** at half resolution with a fast encode, sent as a file.
8. **After approval:** full master + Instagram + phone copies, QA'd (ffprobe, blackdetect / freezedetect, sample frames). Send them, then commit and push.

### How to report back
- **Short.** Show results, not process.
  - "Keep messages short: show results, not process."
  - "Tell me up front roughly how long rendering will take."
- For time questions, answer in one line or just a number.
- On delivery: what changed (bullets), the measured QA (loudness, sync score, no black or frozen frames), then the files.
- "stop updates" means stop the interim progress messages.
- The user can't receive files on their desktop directly; they download from the app. When asked, deliver by Gmail or Drive to the address they gave ([REDACTED – the user's Gmail they provided for deliveries]).

---

## 6. Prompt library

### 6.1 Reference-matched edits
- **Original (28 Nov):** "ROLE Act as a senior motion-graphics director, video editor, sound designer, and post-production supervisor. Your task is to analyze the provided raw footage and create a COMPLETE, broadcast-quality motion-graphics edit. Do not give generic advice. …" (used 27–28 Nov for Dr. Sushma and Siyari, with a reference video and images attached)
  - Intent: a full edit that copies a reference's structure, using their footage.
  - Good output: `BREAKDOWN.md` with timecodes; the edit on the reference's cut points and music; the clinic end card; master + share.
  - Improved version: "Analyse the reference frame by frame (cuts, transitions, music, SFX, captions) and write BREAKDOWN.md. Rebuild it with my footage on the same cut points and with the same music. Use my existing end card. Send a half-res preview first; master after I approve."
- **Original (30 Nov):** "You are a senior video editor, motion designer, fi…" (3 reference videos → Dr. Sushma "showcase trio": calm / warm / cinematic).
- **Original (3 Dec):** "ROLE You are a world-class video editor, motion de…" (3 references → showcase trio v2).
- **Original (8 Dec):** "ROLE You are a lead editor, motion designer and sound designer with 15 years of experience in short-form explainer content. You work forensically. You never summarize when you could measure, …" (5 explainer references → `explainer-ref-study`, style bible REF-A–E).
- **Original (9 Dec):** "Okay, do some in-depth analysis on the video reference that I gave you. Do a lot of depth, understand the whatever the caption that they gave. Okay, keep the green color exact the same, and keep instead of social media edition, keep property edition." → Reel 4 "This or That: Property Edition".

### 6.2 Revisions / small changes
- **Original:** "Hey, just a small change. So while in the mainframe, you see this guy, right? … replace and swap with the image that I gave you. … Okay, just do this small change and start. Give me a file."
  - Intent: a surgical swap; nothing else changes.
- **Original:** "It's just a small change. At the last, you logo, right? So instead of showing the logo, you already have the end card sheet here, right? … Just keep that end card".
- **Original:** "So just a small change. At from 4 second to 6 or 7 second, there's a in the triangle, you show animation in the middle which is blurry … just use images instead".
- **Original:** "Oh, when the dialogue says contact hassle free … you can use these two videos or use any one video that actually best fits … give me a master one right now."
  - Good output: the handshake clip upscaled, placed on the line, hard cuts, preview then master.
- **Original (10 Dec):** "Can you optimize this even more better animation with good layout, good structure, good understanding … we need the explanation, not the fastiness or the hurry burry … background clips keep make it running, no problem in that … the concept is more important … give me one more edit with only the preview, and afterwards we can do the master".
  - Good output: one steady explainer board, breathing holds (+1.5 s), slower motion, a summary of rows building as he speaks, the talking head 3×, preview only.

### 6.3 Analysis-only prompts
- "start with reel 1, analyse all the clips just analysis dont execute"
- "for the ree2 analaysis it and give me the assests that u need that u make the best of the best edit"
- "So remember, you have done a reel regarding if I handled your cafe … Do you remember those all details … Just answer. That's it. Don't need to execute it."
- "https://www.instagram.com/realtorspov.hyd/ https://www.instagram.com/yellow_yards/ Can you just do a detailed analysis … how do they doing this map animations … is there any GitHub people … Tell me how to do." → `docs/playbook/map-explainer-reference.md`.
- "Give me what all the apps that you need for you to make visually heavy and good. … give me a number of how many context videos that I gave you … and then remember this rule." → answer with a count (25 visual references + 2 SFX videos) and save the rule to `CLAUDE.md`.

### 6.4 Raw cut / assembly
- "do one thing give me the reel 3 raw clips combigned in an order if there are side angles alos add them and give me a final eversion whitout editing much" → `bridl360-reels` raw-cut script (clips in order, upright, tails trimmed, −14 LUFS).

### 6.5 Scripts and copy
- "give me ree3 script" / "give me reel 2 script" / "can u give me the script in tinglish": the script in romanised Tenglish, plus a meaning table.
- "can u send the script … i mea give the script as a paragrapg ro copy and paste": plain paragraph form.
- "give me caption" / "give me presise annd high converting": an Instagram caption with a hook, value, CTA and hashtags; Dr. Sushma captions use the clinic's line: "📲 Call +91 79958 15454 … 📍 Dr. Sri Sushma Multispeciality Dental Clinic".
- "Act as a senior Meta Ads strategist … Analyse my reel and prepare an actionable Meta advertising plan with a ₹500 budget …" then "okay gove me ad settings" / "can u give me the primary text high converting".
- "So one loop even has network channel in Instagram … what kind of first message …": an Instagram broadcast-channel opener.

### 6.6 Production prompts (big builds)
- **3D launch film (10 Dec, pending):** "ROLE You are a senior motion designer, 3D artist and creative technologist. Turn my attached reference images into a premium, "$1M launch film" quality software ad … Brand / product: auto … ~30 s, 3840x2160, 30 fps … PHASE 1 ANALYZE … PHASE 2 STORYBOARD (stop for approval) … PHASE 3 ANIMATE …".
  - Their full motion spec includes damped springs (heavy f 0.9–1.2 Hz, ζ 0.55–0.8; UI f 2.0–2.6 Hz, ζ 0.38–0.5), a WebGL2 rasterizer, `window.SCENE.frame(t)`, rendering at DPR 2, and designed match cuts.
  - They added: "if u want to do any optimiation yiu can do wityh these prompot … Lemo Opuscar, Manim, pixelfx, librosa, Video ShotCraft, Blender MCP, React Three Rapier".
  - **Status: blocked. The reference images were not attached.**
- **"Claude Opus 5.5 Motion Graphics: Every Prompt From the Video"** (pasted twice on 10 Dec), with the structure PRODUCT / STORY / FORMAT / LOOK / MOTION / SOUND / QUALITY CHECK / RULES: one through-line idea, scenes transform, the camera always moving slowly, depth, ≥ 4 critique rounds rendering a frame every 0.5 s.
  - User: "use these prompts also for understand and improve the motion graphics in detail. Don't think about the Hickfield right now".
- **Kallaway style** (30 Nov): the user pasted a long description of Kallaway's talking-head editing → `docs/playbook/kallaway-style.md`.
- **The CHESI group feedback brief** (10 Dec), sections BACKGROUND / CONSTRAINTS / REQUESTS:
  - "Do NOT re-structure, re-order or re-write. Do NOT propose new footage or reshoots. Keep runtime within ±2 seconds … Every suggestion must be specific: a timestamp, the exact line or shot, and the exact fix."
  - Request A: B&W on "off" dialogue (e.g. "cons ni hide chestaru").
  - Also asked: louder, clearer voice for Reel 4's quiet speaker.

### 6.7 Tool / repo installs
- "https://github.com/nexu-io/openmotion install this repo for motion" → self-hosted OpenMotion.
- "https://github.com/jamesdimachkie/make-the-film install tthis and give me a list of repos skills that u have ?"
- Lists of skill repos to install (Nov 13, Nov 16 with 61 repos, Dec 10). Install pinned, record licence and source, update `docs/skills-knowledge-base.md` and `CLAUDE.md`.

### 6.8 Voice
- "can u clone voice ??" → "So the above is my voice …" → approved:
  > "damnnn great job claude 3_CLONE_your_paragraph.mp3 this feet a lot more better … save this as naga datta voice founnder of oneloop and when ever i nneed to use it use this"
- Then: "okay waiut use my voice instarted of ai voicve then".

---

## 7. Corrections and feedback history

| Date | Mistake | User's words | Rule implied |
|---|---|---|---|
| 20 Nov | Dr. Sushma video looked dim and soft | "there's no clarity, there's a lot of dim clarity … more depth of HDness, or the text precise" | Deliver crisp, bright, sharp masters; render high and check text sharpness. |
| 21 Nov | TTS mispronounced the doctor's name | "my name pronounciation is not proper … remove that and keep it as book your appointment … pop it on the screen" | Names go on screen, not in synthetic voice; verify names with Whisper. |
| 21 Nov | Clinic name wrong / short | "Here my clinic name should come Dr.Sri Sushma Multispeciality Dental Clinic" | Use full official names exactly. |
| 22 Nov | Brand name inconsistent between "AI slop" and modern website mocks | "The brand name should be same in sloppy website and in modern website" | Keep fictional brand names consistent across a comparison. |
| 22 Nov | Too much gap between texts in the first B-roll screen | "there's a lot of gap between one text to other text. Can we reduce it?" | Tighten text spacing and timing. |
| 25 Nov | Audio dropout / disturbance at 20–25 s | "I'm not able to listen the audio in middle" … "still some distance in the audio from 20 to 25 … recheck again" | QA the whole mix by measurement (earshot) before delivering; re-check reported spots fully. |
| 26 Nov | Line rushed before the end card | "there's a rush in that … let it complete, and visit the clinic comes second" | Let voice lines finish before the CTA and end card; don't overlap them. |
| 27 Nov | A new logo ending instead of the existing end card | "you already have the end card … Just keep that end card" | Reuse the approved end cards. |
| 27 Nov | "Maula Ali" locality and "happy smiles" text | "remove the happy smiles … Instead of Maulali, just keep Hyderabad" | Follow copy changes exactly; prefer the city over the locality for reach. |
| 28 Nov | Synthesised SFX "worse", and the reel looped | "the SFX that you have done is worse … use the exact, exact SFX or sound or music that it has … I just don't need that running in a loop" | Use reference-sourced or real recordings; one-pass reels, no loops. |
| 28 Nov | Siyari ring-chain curve too curvy; missed the zoom-linked ring swaps | "only the end curves are there … it's minimal … while they zoom in zoom out, there's a change of rings" | Match the reference's geometry and timing exactly; analyse frame by frame. |
| 28 Nov | Reference length treated as target length | "that is 17 seconds because I wanted to have you the whole understanding … That doesn't mean that you have to make it kind of look bigger" | A reference shows the pattern, not a required duration. |
| 30 Nov | Before/after cut broke continuity; colour change felt fake | "it's not matching the flow and the continuity … keep the original color that has a camera that we shot … I only need the laptop one … with the hand … kept and taken" | Use one continuous take; change only the target element; keep the camera's own colour. |
| 30 Nov | Weak last doctor shot | "that last shot that where you show the doctor, that is kind of not good … choose anything that gives a better" | Pick the strongest closing shot from the catalogue. |
| 30 Nov | Too slow to see results | "okay send preview first next time" | Send a preview before the master (saved to `CLAUDE.md` 30 Nov). |
| 3 Dec | Bento reel felt too fast and short for the doctor | "it feels like too small … faster … make it to 30 seconds … doesn't feel like a faster thing, but showing according to the music" | Pace to the music; give shots room; end card 2–3 s. |
| 3 Dec | Water spray hitting the lamp | "the water sprinklers are actually falling on the light … replace" | Check every shot for unflattering details the client will notice. |
| 3 Dec | Cinematic transitions didn't match the reference; a wall notice and a neighbour's shop were in shot | "do exactly like the reference video how the transitions are. Why you have to do that swap … remove that clip … only show only the Dr. Shushma part and the building" | Copy reference transitions exactly; crop out other businesses and stray text. |
| 4 Dec | BRIDL360 launch film rejected, with voice mumble | "Oh my god … kind of worse … Just do how the exactly the reference video is … remove the voice over … It's the worst thing ever" / "Rod, this is not the launching video I am expecting … first, before you start editing, just let me know what's the problem" | When rejected: state the problem honestly first, then rebuild to the reference; no TTS voice on launch films; music + kinetic type. |
| 4 Dec | Portfolio framing | "we are promoting [BRIDL360] and [Sage by Raghava] and [Vibhuman] … this is our portfolio" | BRIDL360 is the hero; the projects are its portfolio. |
| 7 Dec | Transcribed captions added to a showcase edit | "dont add any trancribe just pure edit and showcase" | Showcase/B-roll edits have no transcript captions unless asked. |
| 8 Dec | Blurry animation inside the triangle at 4–7 s; triangle off-centre | "animation in the middle which is blurry … use images instead" / "make sure that is in the middle of the grid" | No soft video inside graphics; use sharp stills; centre graphics on the grid. |
| 8 Dec | 4K upscale too slow | "why so much time isnt can we do fast" | Offer a fast path (e.g. skip the speaker AI upscale) and parallelise across cores. |
| 9 Dec | Colour grade worsened footage; blur | "this is some color correction that's actually worsening the whole video … clearer in the natural light" | Natural-light grade only; no blotches or halos. |
| 9 Dec | SFX "kind of not good" | "give minimal SFX … take all the references … premium SFX … Download those SFX … don't make it more complicated" | Source SFX from the user's reference videos and packs; minimal and premium. |
| 10 Dec | Talking head overused | "1 to 2 or 3 times the talking head … Not more than 2 or 3 … visually heavy" | Saved to `CLAUDE.md` as the BRIDL360 rule. |
| 10 Dec | Animations "low key", captions weak | "This animation feels so low key, not so good. Please optimize the captions … Make it good level, great level … zoom out to zoom in map animation or the budget" | Premium kinetic captions; map and budget animations on location and price lines. |
| 10 Dec | Blurred fill on the handshake clip | "What's that blurry effect … I don't want that blurry" | Clean full-frame clips; hard cuts. |
| 10 Dec | Reel 3 animated too fast | "it goes really fast paced … go minimal … not the fastiness or the hurry burry" | Explainers breathe: one steady board, holds after each idea. |

**Approvals (keep doing this)**
- "damnnn great job claude": the voice clone.
- "this is perfect good job claude" (30 Nov): the Dr. Sushma clinic reel v3 with opener 1003 and the light-on-headrest ending.
- "yes render the master" (3 Dec): the bento preview.
- "approved, render the full quality master" (9 Dec): the Sage Kollur map reel.
- "yea full-quality master is rendering with this fix give me" (10 Dec): the clean handshake.
- "give me this master render video" (10 Dec): the calm Reel 3 preview.

---

## 8. Standing rules (checklist for every session)

1. Read `CLAUDE.md` and the playbooks it links (`sound-design.md`, `short-form-editing.md`, `oneloop-brand.md`) before any edit or sound work.
2. Analyse references frame by frame and match them: cuts, transitions, music, SFX, caption style. A reference's length is not a target length.
3. Send a fast half-resolution preview for every revision; render the full master only after approval.
4. Deliver every finished video as files in chat: master 1080×1920 (or 4K when asked), plus an Instagram/share copy and a phone copy.
5. QA every master: ffprobe specs, blackdetect / freezedetect, sample frames around every cut, −14 LUFS ±0.5, peak ≤ −1.2 dBTP, text not clipped.
6. Sound: real recordings through the pipeline (Openverse → real-sfx → earshot). Minimal, premium, on moments that matter. No music under graphics unless the project says otherwise. The voice is always on top.
7. Never use paid APIs, credits or generation without asking. Keys only via `request_credential`, never in chat.
8. Never run `earshot llm`.
9. Never fabricate client names, results, numbers or press; blur personal details; ask before name tags.
10. Use full official names on screen (e.g. "Dr. Sri Sushma Multispeciality Dental Clinic"). Never rely on TTS for names.
11. BRIDL360 talking-head reels: the talking head at most 2–3 times (hook, one mid beat, CTA); the rest is visually heavy. Partner/Sage footage only on positive beats.
12. Reuse downloaded assets (hard-link) before fetching more. Pexels for stock, credited in `PEXELS_CREDITS.csv`.
13. Tenglish captions are romanised Telugu exactly as spoken, not English translations.
14. No blurred fills, no degrading grades, no looping reels, no rushed lines before the CTA.
15. Use the approved end cards (BRIDL360 `bridl_endcard.py`, the Dr. Sushma clinic card) unless told otherwise.
16. Answer "how much time" in one line; give a time estimate before long renders; run renders in the background and keep working.
17. Keep messages short: results, not process.
18. Commit after each meaningful step with a descriptive message and the attribution trailer. Restore the real-sfx `.pyc` first. Push to `claude/zen-mccarthy-53cko2`.
19. Never commit media, private voice audio, unlicensed or third-party SFX, or secrets; gitignore them.
20. Watch disk: delete `/tmp/remotion-webpack-bundle-*` and intermediates; ask before deleting other projects' folders.
21. When the user rejects an edit, first state plainly what went wrong, then rebuild.
22. Save every new standing rule the user gives as a dated bullet in `CLAUDE.md`.
23. Use Naga Datta's cloned voice only for One Loop content.
24. Say which skill or tool you chose when skills overlap; house rules in `CLAUDE.md` win over any skill.

---

## 9. Tools, environment and constraints

**Environment**
- Claude Code on the web (cloud container), Linux, bash; working directory `/home/user/remotion-`.
- The user reaches sessions from the Claude app (phone and desktop) and downloads files from the app.
- Ephemeral container, so anything worth keeping must be committed and pushed.
- Small disk allowance (about 1.5 GB free at times).
- No GPU: WebGL is software (SwiftShader / ANGLE), so 3D renders slowly. Real-ESRGAN takes about 2 s per frame on CPU.

**Versions**

| Tool | Version / path |
|---|---|
| Node | 22.23.5 |
| Remotion | 4.0.527 |
| React | 19.2.3 |
| Python | 3.11.18 (3.12 for lemo-opuscar, pyopenvdb) |
| FFmpeg | 6.1.1 |
| Chromium | `/opt/pw-browsers/chromium-1194/chrome-linux/chrome` |
| Headless shell (Remotion) | `/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell` with `--gl=angle` |

**Remotion projects**
- `node_modules` is symlinked from `videos/sage-kollur-reel/remotion`.
- Stills: `scripts/stills.mjs` (`SCALE` env var).

**Sound tools**
- `tools/openverse_sfx.py`.
- `.claude/skills/real-sfx` (`from_cues.py --ui library --map`, `mix.py --base-audio`, `critique.py`). Needs `REAL_SFX_CONFIG=tools/real-sfx.config.json REAL_SFX_INDEX=tools/real-sfx.index.json`.
- `earshot`: never `earshot llm`. Only append to `real-sfx.index.json`, never rebuild it.

**Voice tools**
- Chatterbox clone at `tools/voice-clone` (profile `naga-datta`).
- SYSPIN Telugu VITS at `tools/syspin_tts.py` (credit "Telugu TTS voice: SYSPIN, IISc Bangalore").
- faster-whisper `large-v3-turbo` for transcripts.

**Other tools**
- Upscaling: `tools/upscale_realesr.py` (Real-ESRGAN general-x4v3).
- Video Upscale connector: Lanczos, not AI.
- Stock: Pexels via `curl -sSL -A "Mozilla/5.0" https://www.pexels.com/download/video/<id>/`.
- Map imagery: Sentinel-2 (free, commercial OK) was recommended over Esri (needs a key) or Google Earth Studio.

**Skill installs and local runtimes**
- About 200 skills, pinned through `tools/install_skill_repos.py` with licences in `tools/skill-repos.json`; knowledge base at `docs/skills-knowledge-base.md`.
- OpenMotion runs locally: `bash tools/openmotion-local/start.sh`.

**Connectors used**
- Google Drive: read and list; downloads are capped at about 10 MB, so larger files go through upload or a public link.
- Gmail: sending deliveries when asked.
- invideo: rebuilt Reel 4 as an editable timeline; generation costs credits, so ask first.
- Firecrawl: research and scraping (about 1 credit per scrape).
- Video Upscale.

**GitHub**
- Use `gh api` REST only; `gh pr` / GraphQL is refused.
- Watch PRs with `subscribe_pr_activity`.

**Constraints**
- The Freesound CDN and Wikimedia return 403.
- Paid APIs need approval: Higgsfield ("Don't think about the Hickfield right now"), ElevenLabs, Gemini, OpenAI, fal.ai, invideo generation, RunPod, Ideogram.
- The user sometimes hits usage limits or sees worker restarts: "I hit my usage limit … Please continue from where you left off" / "Try again". In that case, resume the previous task.

---

## 10. Terminology and shorthand

| Term | Meaning |
|---|---|
| TH | talking head (on-camera speaker) |
| master | full-quality final render (1080×1920, CRF 16, or 4K) |
| preview | fast, half-res encode for approval |
| share / Instagram copy | smaller upload copy (≤ 11 Mbps) |
| B-roll / "b roles" | cutaway footage; the One Loop B-roll catalogue is in `docs/playbook/oneloop-broll-catalogue.md` |
| end card | brand closing card (BRIDL360 `bridl_endcard.py`, Dr. Sushma clinic card) |
| SS | screenshot |
| ref / reference video | a reel to copy the style from |
| forensic analysis / detailed analysis | frame-by-frame breakdown with timecodes and measured values |
| Tenglish / Tinglish | Telugu + English speech; captions romanised |
| "okkasari" | once / one time (Telugu) |
| "chesi group lo pettu" | do it and post it in the group |
| "ree2 / ree3 / reel 4" | BRIDL360 Reels 2, 3 and 4 |
| "Biddle 360 / Bridal 360 / bridl" | BRIDL360 |
| "Saga / Sage" | Sage by Raghava (Kollur villas) |
| "Web Human / Shilpa" | Silpa's RV Vibhuman project |
| "Dr. Shushma / Sushma" | Dr. Sri Sushma (dental client) |
| "Hickfield" | Higgsfield (paid AI video) |
| "AI slop / sloppy website" | generic AI-built website shown as the "before" |
| MVI_xxxx | camera clip IDs (Dr. Sushma 0901–1011, kennel 0768–0838, BRIDL360 MVI_1823, One Loop MVI_0706) |
| CHESI group | the team WhatsApp group where reels are posted |
| Raghavendra | BRIDL360 client contact who sends reference links |
| "Prahlad / Prahaladh" | One Loop co-founder S.L.N Prahaladh |
| "how much time left?" | wants a one-line ETA |
| "send me the file once it's done" | deliver the file in chat when the render finishes |
| "just a small change" | surgical revision, nothing else touched |
| "make it great level" | premium motion and captions |

---

## 11. Ongoing tasks and next steps

1. **3D "$1M launch film" software ad** (requested 10 Dec): blocked on reference images, which weren't attached.
   - Next: the user sends images, or says "go without refs".
   - Then Phase 1 (style bible), then Phase 2 (six 4K storyboard frames + contact sheet). Stop for approval.
   - Then Phase 3 (animation, 3840×2160 30 fps, plus a 1080p preview copy).
   - Estimates given: about 1–1.5 h to the storyboard and 2–3 h for the final render. Disk is tight, so stream scenes straight into the encoder.
2. **BRIDL360 Reel 3 "old polish pass"** (voice clarity chain + B&W accents on the original `bridl360-reel3`): not done, and not re-asked since the animated version shipped.
3. **CHESI group feedback** (10 Dec): B&W on "off" dialogue and a louder, clearer Reel 4 voice. Reels 2 and 4 v2 polish were delivered; confirm whether Reel 3 needs the same treatment.
4. **PR #6** title and description are stale. Update them to describe the branch if the user wants the PR used.
5. **`videos/bridl360-reel3-anim/README.md`** shot list still describes V1; update it to the calm version.
6. **Kennel shoot reels, the One Loop episode series, Dr. Sushma anime explainers:** no open requests.

---

## 12. Open questions and gaps

- The user's work before 16 Nov 2026 (Sep–Nov) is known only from commit messages and `CLAUDE.md`, not from their own words.
- Should PR #6 ever be merged, or is the branch just a long-running workspace? PRs #2–#5 were merged in September; none since.
- PR #7 (`claude/vibrant-edison-ae7gxa`, bridl360-key-reel) came from another session. Is it still wanted?
- The 3D launch film: which references, which brand (auto-invented?), and should it have sound? (The brief doesn't mention sound; the house rule says every video goes through the sound pipeline.)
- Does the "talking head max 2–3 times" rule apply only to BRIDL360, or to Dr. Sushma and One Loop talking-head reels too?
- Preferred delivery channel: chat files are the default. Gmail and Drive were used on request. Should every master also go to Drive?
- Ultimate Editors SFX library: still not connected. `CLAUDE.md` says to ask for its Drive folder before a sound pass.
- The full visual brief PDF/board referenced in `short-form-editing.md` was never provided.
- Whether the "short-form-editing" two-font caption rule (sans + script accent) should apply to BRIDL360 (which used Instrument Serif italic accents) and to all clients.

---

## 13. Ready-to-use starter prompt

```text
You are continuing my video-editing work in the GitHub repo nagadattasaikondoju-ship-it/remotion-.
First read GITHUB_EDITING_CONTEXT.md (repo root) completely, then CLAUDE.md and the playbooks it links.
Follow them exactly: work on branch claude/zen-mccarthy-53cko2, match my reference videos frame by frame,
send a fast preview before any full master, deliver finished videos as files in chat (master + Instagram + phone),
use only real recorded SFX through the house sound pipeline, never spend paid credits without asking,
never fabricate client facts, keep replies short (results, not process), and answer "how much time" in one line.
Commit and push after every meaningful step with a descriptive message.
If something is unclear, pick the best option, say it in one line, and continue.
```
