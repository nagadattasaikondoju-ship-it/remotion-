# Repo memory

Video editing workspace: Remotion app (`src/`, `pipeline/`) plus HyperFrames projects under `videos/<project>/`
(each has its own CLAUDE.md and scripts).

## House standards (read before any edit or sound work)
- Sound design: @docs/playbook/sound-design.md
- Short-form editing brief (captions, hooks, animations): @docs/playbook/short-form-editing.md
- Kallaway style (talking head → 72% full-screen animation; 5 fundamentals, 17 scene types, plan-first workflow): `docs/playbook/kallaway-style.md`
- One Loop brand, palette, logo and client-portfolio data: @docs/playbook/oneloop-brand.md
- One Loop B-roll (Drive): every clip described, renamed in Drive, best picks by job: `docs/playbook/oneloop-broll-catalogue.md`
- Kennel shoot (Tarun's Drive folder, MVI_0768–0838, dogs): every clip described, cute picks starred: `docs/playbook/kennel-shoot-catalogue.md`
- One Loop Instagram: what gets views and leads (measured Nov 2026), episode slate: `docs/playbook/oneloop-instagram.md`
- Skills knowledge base (all project skills by job, with sources and routing): `docs/skills-knowledge-base.md`. Regenerate with `python3 tools/build_skills_kb.py` after installs.
- Motion-graphics reference library: `docs/library/prompt-motion/README.md`.
  - Contents: all 236 Prompt Motion entries, one file per category with full prompt text, plus the site's 5 skills.
  - Installed skills: `cinetic` (cinematic launch/product films, Remotion or HyperFrames) and `product-film` (Remotion films from a product's own design system). Use them for product and launch videos.
  - taste-skill, session-story and generative-film are reference copies only.
- Wants the work done, not a long pre-approval loop. If they say "start directly", skip the blocking questions,
  but still deliver the cue sheet/breakdown alongside the result.
- Always send the finished video as a file (share copy + high-bitrate 1080×1920 master).
  They can't receive files on their desktop directly; they download from the app.
- For revisions, send a quick low-quality preview first (fast encode, about 2 min) so the user can approve the edit; render the full-quality master after (user, 1 Dec 2026).
- **Naga Datta's cloned voice (One Loop founder; approved by them 28 Nov 2026 for their own One Loop content).** Whenever a One Loop video needs Naga Datta's voice, use this clone. Don't use it for anyone else's words or brand without asking.
  - Profile: `tools/voice-clone/voices/naga-datta/voice.json` (settings exaggeration 0.4, cfg 0.35, seed 2: the take Naga liked best). Speak with `tools/voice-clone/.venv/bin/python tools/voice-clone/say.py naga-datta OUT.wav "text"`, one sentence per call, numbers written as words.
  - The audio (`ref.wav`, source note) is private and gitignored. In a fresh container, download `ref.wav` from the Drive folder "One Loop - Naga Datta voice (private)" (file id in `voice.json`) into that folder; check its sha256.
  - Engine: Chatterbox 0.1.7 (MIT, local CPU). Fresh container: `python3.11 -m venv tools/voice-clone/.venv`, then `pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu` and `pip install chatterbox-tts==0.1.7`. About 30 s per sentence. English works best; it adds an inaudible AI watermark.
- Dr. Sri Sushma clinic shoot (27 Nov 2026, Drive folder 1ymYrREx6de8sIKTpBL7RMyC9I-aWlX33): 100 clips MVI_0901–1011 + 11 photos. 1080p59.94, shot sideways, so turn them upright with `transpose=2`.
  - What's in it: exterior 0901–0907; reception/waiting 0914–0919, 0941–0945; operatories 0921–0948; Dr. Sushma at the chair 0955–0967 (most show a teeth monitor, which the user doesn't want in other reels); instrument trays 0968–0979.
  - Low-key "lights on" set 0980–1011: lamp ignition 0995–0998, handpiece spray 0986–0989, light gliding onto the chair 0990–0991, shade guide in a spotlight 1005–1008, tooth model 1009/1011.
  - The approved cut (v3) is `videos/sushma-clinic-reel`: opener 1003, ending 0991 (light settling on the empty headrest), and the clinic end card.
- Never fabricate client identity, payment records or press. Blur personal and client details.
  Ask before adding name tags.
- Project briefs override the house standard for that project (e.g. One Loop: no music bed, dialogue dominant).
- Ultimate Editors SFX library: not yet available in this repo. Ask for its Drive folder before a sound pass.
  Synthesised SFX are a fallback only, and the user must be told when they're used.
- Lemo-Opuscar (github.com/lemomo-ai/lemo-opuscar, MIT; films and styles CC BY 4.0): skill `lemo-opuscar` with 99 code-made film styles (library updated to f2471ca, 12 Nov 2026).
  - Keep the library in the repo: `LEMO_OPUSCAR_HOME=/home/user/remotion-/tools/lemo-opuscar sh .claude/skills/lemo-opuscar/scripts/setup.sh` (gitignored, re-fetch per container).
  - The user approved its render packages (Oct 2026). In a fresh container, `cd tools/lemo-opuscar`, then run `npm install` and create `.venv` with python3.12 from `requirements.txt`.
    Skip `setup.sh deps`: it downloads a second browser.
  - Use the preinstalled browser with `PLAYWRIGHT_CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. A test render of swiss-motion works.
  - Fonts aren't in the library: download each film's OFL fonts from github.com/google/fonts into its `fonts/` folder.
  - WebGL is software-rendered here, so 3D styles render slowly. Its ffmpeg check wants 7+; this container has 6.1.
  - Its sound still goes through the sound pipeline below.
- Imported motion and editing skills (Oct 2026): 119 skills from 30 repos.
  - `tools/skill-repos.json` lists each skill's source repo and licence. `python3 tools/install_skill_repos.py` re-installs them all at pinned commits.
  - Unlicensed repos (krusemediallc, tenfoldmarc, iart generative-illustration) are git-ignored: used locally, not re-published.
  - Reference-only clones (After Effects MCP and aftr need the user's desktop After Effects; Claude-Editor) live in `tools/skill-repos/`.
  - Routing when skills overlap: this repo's house rules and playbooks win.
    - Talking-head reels: `branded-ad-edit`, `reel-recut`, `tenfold-video-edit`; QA with `video-qa`.
    - Charts and stats: `chart-animation`, `animated-chart`.
    - Captions: `caption-animation`, `embedded-captions`.
    - Remotion: `remotion-best-practices` (router). Brand system: `brand-intake`, `brand-motion-guidelines`.
    - Critique: `motion-design-critique`.
  - Sound always goes through the pipeline below, not `km-sound-design` or `dsk-elevenlabs`. ElevenLabs, Arcads, RunPod and Ideogram need paid API keys; ask first.
- Nov 2026 skills (7 repos, all MIT, read for hooks / settings / prompt-steering, pinned in `tools/install_skill_repos.py`):
  `huashu-motion`, `rossark-motion-skill`, `take-one`, `reanimate`, `argo-guide`, `explainroo`, `video-director`. earshot (same batch) was already installed.
  - Fresh container: `python3 tools/install_skill_repos.py --only <owner/repo,…>` re-clones them, then `bash tools/setup_skill_clis.sh` builds `om`, `explainroo`, `argo` from those clones (never from npm), installs reanimate's bun deps, links Chromium paths and fixes Pillow.
  - Browsers (no second download): `OM_CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome` for `om`; `EXPLAINROO_CHROME=` the same path for explainroo; `PLAYWRIGHT_BROWSERS_PATH=tools/pw-compat` for reanimate's scripts (never run its `setup.sh`, it downloads Chromium).
  - **Never add huashu-motion's "Made with huashu-motion" end signature** to the user's or a client's film unless the user asks.
  - Use `om` from PATH, not `npx huashu-motion` (that pulls unreviewed code from npm).
  - Paid generation (take-one's Higgsfield/Seedance/Kling/Suno/ElevenLabs routes, argo's OpenAI/ElevenLabs/Gemini TTS): ask first, as for every paid API. Local voices only by default (explainroo Kokoro, argo `kokoro-js`).
  - Routing: launch film from a site → `huashu-motion`; product-in-use / ad / music video with a reviewer → `take-one`; app demo with voiceover → `argo-guide`; word-synced explainer → `explainroo`;
    copy an animation from a site/video/GIF → `reanimate`; mascot/icon/logo idle motion → `rossark-motion-skill`; direction + QA on any coded video → `video-director` (`scripts/qa_video.py`, `check_timeline.py`).
  - House rules still win (sound pipeline, captions, One Loop brief, no fabricated clients). Their sound goes through the pipeline below.
- `directing-stickman-videos` (kaomei/stickman-video-director @ eb4bb37, MIT; Nov 2026). Installed with `python3 tools/install_skill_repos.py --only kaomei/stickman-video-director`.
  - **Director mode (A1–A5):** approved storyboards plus standalone ~10 s prompts for Gemini Omni Flash clips. Free to use here.
  - **Autopilot (B1–B4) and A6:** call Google's Gemini API (`scripts/gemini-media.mjs`, needs `GEMINI_API_KEY`) for images, TTS and video. This is paid generation that uploads prompts and media to Google, so ask first. The key goes through `request_credential`, never the chat.
  - Its sound rules don't replace this repo's sound pipeline.
- Nov 13 2026 skills (user's list for split screen / overlays / captions; all MIT, pinned in `tools/install_skill_repos.py`):
  `ultimate-video-editor` (Rajbharti06), `free247editor` (riecodes), `animate` (cth9191), `chorono` + `chorono-setup` (codie1982, needs the user's local Chorono editor),
  and HyperFrames' `captions-overlay`, `motion-doctrine`, `cut-the-curve`, `seam-craft`, `oversized-cursor`, `changelog-video`, `style-sampling`, `reverse-any-video`.
  `davidcervinka/vibe-editing` has no SKILL.md: reference clone in `tools/skill-repos/`. House rules still win (sound pipeline, captions, no fabricated clients).
- Nov 16 2026 skills (user's list of 61 editing / motion / shot-design repos; 24 installed, the rest skipped with reasons in `docs/skills-knowledge-base.md`, "Considered and not installed"). Pinned in `tools/install_skill_repos.py` with sparse checkouts.
  - Footage: `auto-editor` (+ `-effects`, `-transitions`, `-export`, `-transcribe`), `ffmpeg-skill` (probe/reframe/loudness/`check.py --platform reels`), `boring-tools`, `beat-sync-edit` (song + footage → beat EDL; scripts in its folder), `editing-videos` (editor judgment + a 128-file CC0 SFX/music library).
  - Motion: `remotion-ffmpeg-skill`, `remotion-bits`, `video-shotcraft` (web page → cinematic promo; its Mixkit BGM is left out), `hyperframes-motion-reel`, `motion-video-production` (reference → measured targets), `reel-editor`, `youtube-editor`, `video-design`, plus `motion-reel`, `motion-video`, `adu-motion-video`, `extreme-motion-design`, `video-motion-craft`, `video-production`, `remotion-video-director`, `blender`, `parody-short`, `youtube-stats`. Unlicensed (git-ignored): `motion-video-director`, `jhonty-video-editing`, `arthur-explainer-video`.
  - AutoMontage-Agent (MIT, Russian-language skills): `reel-turnkey`, `reel-from-donor`, `am-motion-reel`, `ai-promo`, `lead-magnet` drive the engine in `tools/skill-repos/mcdenil-skills_AutoMontage-Agent` (global `automontage`; `automontage doctor`; demo render tested). Its Remotion uses the preinstalled headless shell via a cache link (set up by the script below; never let it download Chrome). `reel-turnkey` claims every "edit this reel" request: this file's routing still wins. `ai-promo` spends Higgsfield credits: ask first.
  - CLIs: `bash tools/setup_skill_clis.sh` also pip-installs auto-editor, scenedetect, moviepy, ffmpeg-python, librosa (`~/.local/bin`; tested on the kennel footage).
  - Ask first: ElevenLabs / Gemini / OpenAI / fal.ai / Fish Audio routes in these skills. Never publish or host without an explicit ask (`video-shotcraft`'s Upload-Post publisher, `video-production`'s Tailscale hosting).
  - `video-motion-craft` says "load ALWAYS before video code": it doesn't override this file's routing. House rules still win (sound pipeline, captions, no fabricated clients); their sound goes through the pipeline below.
- OpenMotion (nexu-io/openmotion @ ff8f564, Apache-2.0; Nov 30 2026, user's request "for motion"): an agentic video studio that recreates a reference video or template as an editable HTML project with a Studio timeline and MP4 export. It uses Motion.md for shot order, timing and transitions.
  - Skills: the 9 core ones (`openmotion`, `-director`, `-recreate`, `-template-to-video`, `-video-to-template`, `-production`, `-media`, `-design`, `-game`), pinned in `tools/install_skill_repos.py`. The 104 template-style skills stay in the clone under `library/skills/`.
  - Runtime (self-hosted here, the user's choice on 30 Nov 2026): `bash tools/openmotion-local/start.sh` brings up Studio and MCP at http://127.0.0.1:4173 (`… stop` stops it).
    - It runs the 291-template catalog, an api process, and media and render workers (Chromium at `/opt/pw-browsers/chromium`), on PostgreSQL 16 + Redis 7 + s3rver (MIT, disk-backed S3; RustFS/MinIO binaries aren't reachable from here). There's no Docker daemon here.
    - Model generation is in mock mode. State is in `tools/openmotion-local/data/` (gitignored).
    - Call the MCP with `bash tools/openmotion-local/mcp.sh tools | call <tool> '<json>' | read <uri>`. Its 22 tools aren't loaded as native MCP tools.
    - Fresh container: in the clone, run `npm ci && npm run build:studio`, then `npm ci` in `tools/openmotion-local`, then `start.sh`.
  - Its main skill tells the agent to connect to OpenMotion **Cloud MCP** (OAuth) and not to run locally. Here, use the local runtime by default. The cloud route uploads media to their servers, so ask first. Its GPT Image / Seedance / Suno / Eleven generation is paid: ask first.
  - House rules still win: sound pipeline, captions, One Loop brief, no fabricated clients.
- `make-the-film` (jamesdimachkie/make-the-film @ 04f6df4, Apache-2.0; Dec 8 2026, user's request): a 57-line working loop for code-made short films. The steps: find what happens ("this happens, so that happens") → proof the biggest doubt → workprint with synced sound → look, name, change → deliver what you saw (measured + eyeballed).
  Two markdown files (SKILL.md, TOOLING.md), no scripts, no paid APIs. Use it as the working method for original films from an open brief. House rules still win: sound pipeline (its "synthesized score" advice yields to it), captions, One Loop brief.
- Zane Hoyer "Library of Viral Animations" (zanehoyer.com, Dec 21 2026, user's request): 100 animation prompts in 10 styles (Vox Documentary, Diagram Explainers, Apple Style, 3D Documentary, Maps, 2D Storytelling, Premium SaaS, Iman Gadzhi Style, Kinetic Text, Widgets & Pop-Ups), mostly Blender briefs.
  - Each prompt comes with its reference frame, plus one demo video per style.
  - Skill: `zane-hoyer-styles`. The library is in `docs/library/zane-hoyer/`, fetched with `python3 -I tools/zane_hoyer_library.py`.
  - No licence is stated, so the library is gitignored and for local use only. House rules still win.
- `video-replicate` (Vivek Mishra's skill; Dec 21 2026, user's request "download this skills file whenever you need"): copies a reference video's editing. It works in four steps:
  1. Fetch and study the reference: shots, motion, colour, OCR and sound hits.
  2. Keep each effect by name in a catalogue: 68 effects E001–E068, most with HyperFrames templates, plus proven reels and 3 themes.
  3. Apply an effect by name to new footage.
  4. Cut, mix, cross-check against the reference, then run a privacy blur/check and export per platform.
  - Source: Drive folder `1Jt8C-E42qjJPv3o7nM-F3Uu3KMJP5Zjq` (`replicate-editing.zip`, 222 MB).
  - Fresh container: `bash tools/fetch_video_replicate.sh` installs it into `.claude/skills/video-replicate` and sets the work folder to `tools/video-replicate-work`. Both are gitignored: there's no licence, and its clips mustn't be reused.
  - Run it from the skill folder as `python3 scripts/vr.py <cmd>`.
  - Its HyperFrames renders call `npx -y hyperframes@0.8.138`.
  - Its own sounds and the music beds are a fallback. Sound still goes through this repo's pipeline, and the house rules win.
- Open-source animation tools (Nov 16 2026, user's list): `synfig` (vector 2D CLI renderer), `pencil2d` (hand-drawn 2D, `QT_QPA_PLATFORM=offscreen`), `pyopenvdb` (OpenVDB volumes, python3.12) via apt;
  Theatre.js + SVG.js in `tools/web-anim` (`npm ci`). All in `bash tools/setup_skill_clis.sh`. OpenToonz (GUI only), Natron (~600 MB portable, ask first) and FreeMoCap (needs multi-camera footage) are not installed; reasons in the KB.
- `ten-styles-reel` (the user's "10 Claude Animation Styles: Jatayu × Pushpak Viman" PDF, 20 Nov 2026): one 5 s shot (strike at 2.0 s) in ten styles
  (Madhubani, Ink Wash, Shadow Puppet, Paper Cut-out, Stained Glass, Anime, Warli, Blueprint, Ukiyo-e, Pahari Miniature) with shared shapes + per-style paint,
  cut into a 26 s listicle reel (cards every 2 s, each clip from 1.05 s). Palettes, strikes and checks per style are in the skill.
- Freesound CDN and Wikimedia downloads return 403 from cloud sessions: SFX the library lacks are made with `earshot forge` into `assets/sfx/earshot/` and
  APPENDED to `tools/real-sfx.index.json` (never rebuild the index: `build_index.py` renumbers every id and breaks older reels' `sfx_map.json`). Music is composed in code.
- Low-res footage (WhatsApp 480p): AI-upscale ×4 with `tools/upscale_realesr.py` (Real-ESRGAN general-x4v3, BSD-3; safetensors weights
  from Hugging Face into gitignored `tools/models/`, URL at the top of the script; CPU bf16, ~2 s/frame). The user wants HD or 4K:
  render at 4K and downscale the HD copies (pattern: `videos/oneloop-build-reel`). Disk is tight (a few GB free): delete intermediates.
- Telugu / Tenglish voiceover (Dec 2026): `tools/syspin_tts.py` (SYSPIN IISc VITS, male or female, CC BY 4.0, local CPU). Write English words in Telugu script; weights go in gitignored `tools/models/syspin_te/` (download URLs in the script). Credit "Telugu TTS voice: SYSPIN, IISc Bangalore" in the post description. Check each line by transcribing it back with Whisper `large-v3-turbo` (faster-whisper); names come out weakest, so put them on screen too.
  - Tenglish subtitles (user, 4 Dec 2026): show the spoken words romanised in English letters ("Mee next address ni, anni vaipula nunchi choodandi"), not an English translation.
- **BRIDL360 talking-head reels (user's rule, 10 Dec 2026):** the talking head is on screen at most 2–3 times (hook, one mid beat, CTA). Everything else is visually heavy: full-screen motion graphics, real or Pexels footage, kinetic type, one idea per shot.
  - Reuse what is already downloaded before fetching more (`videos/bridl360-reel2-anim/remotion/public/clips` Pexels + Sage + handshake, `sage-kollur-reel` map tiles and Sage footage, the SFX packs).
  - Use Pexels for stock (credits in `PEXELS_CREDITS.csv`). Partner/Sage footage only on positive beats, never as the bad option.
  - Style references the user gave: `explainer-ref-study` REF-A–E, `bridl360-reel3/ref` CAP-1/2, `sage-kollur-reel/inputs/refs` (7), `bridl360-reels/CEO_REFERENCES.md` (11 links), and two SFX demo videos.
- Skits / acted scenes: keep them in story order and caption exactly what is said (Whisper turbo, cross-checked); never reorder lines or
  guess unclear words. Add story labels (roles, time jumps) so it reads on mute. The user rejected a chopped, reordered skit (Nov 13).
- **Sound pipeline for EVERY video (user's standing rule):**
  1. Openverse API (`tools/openverse_sfx.py`): search and fetch real recorded SFX (CC0).
  2. Real SFX skill (`real-sfx`): analyse the video and place the sounds on the timeline.
  3. Earshot (`earshot` / `real-sound`): analyse the placed sounds, generate and refine any missing ones, and QA the mix.

  The output is a professionally sound-designed video. Don't hand-synthesise SFX outside this pipeline.
- Real-recording SFX tools (installed Oct 2026):
  - Skills: `real-sfx` (Clipwing: places real sounds on frames), `real-sound` and `earshot` (earshot: measures sounds the agent can't hear).
  - Library: `assets/sfx/openverse/`, CC0 sounds from Openverse/Freesound. Per-file source and licence are in `credits.json`.
    Grow it with `python3 tools/openverse_sfx.py ["query" N]`; the API is flaky, so re-run to fill categories.
  - Fresh container: `bash tools/setup_sfx.sh` installs the earshot package (pinned).
    For real-sfx, set `REAL_SFX_CONFIG=tools/real-sfx.config.json` and `REAL_SFX_INDEX=tools/real-sfx.index.json`.
  - Never run `earshot llm`: it uploads audio to Google's Gemini. Use it only if the user explicitly asks.
  - User's verdict on the story reel: few SFX, real recordings, placed only on moments that matter. 100+ synthesised clicks read as cheap.
