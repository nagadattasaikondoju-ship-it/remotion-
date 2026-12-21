"""Writes CLIP_SELECTION.md (sections A-J) from the scored library (clips.py) and the edit lists (edits.py).
  python3 make_selection.py
"""
import clips as CL, edits as ED

PURPOSE = {'BLACK': 'breath / reset', 'FLASH': 'flash frame (the reference\'s cut accent)', 'STAMP': 'BRIDL360 pressed into a texture',
           'SPLIT': 'both addresses side by side', 'END': 'end card', 'BR-WOODLOGO': 'the mark backlit on the teak door'}
SRC = {CL.B1: 'Sage walkthrough', CL.B2: 'Sage construction update'}
GR = {'bw': 'B&W (hard mono)', 'col': 'colour, teal/warm', 'real': 'colour, natural (real footage)'}
EXTRA = {'VB-TOWER': 'Vibhuman day render, tower top', 'VB-NIGHTTOWER': 'Vibhuman blue-hour render, right tower',
         'VB-NIGHTWIDE': 'Vibhuman wide night render', 'PAPER': 'brochure paper texture', 'BLUE': 'BRIDL360 blue ground'}

def mmss(t): return f'{int(t // 60)}:{t % 60:05.2f}'
def src_of(cid, o, dur):
    c = 'SW-DOOR' if cid == 'BR-WOODLOGO' else cid
    if c in CL.CLIPS and isinstance(CL.CLIPS[c][0], str) and CL.CLIPS[c][0].endswith('.mp4'):
        tin = o.get('tin', CL.CLIPS[c][1]); return f"{SRC[CL.CLIPS[c][0]]} {mmss(tin)}–{mmss(tin + dur * o.get('sp', 1))}"
    if c in CL.CLIPS and CL.CLIPS[c][0]: return f"{CL.CLIPS[c][0].split('/')[-1]} (still, push {o.get('z', (1, 1.05))[0]:.2f}→{o.get('z', (1, 1.05))[1]:.2f})"
    return EXTRA.get(c, '—')
def text_at(items, t0, t1):
    out = []
    for a, b, kind, d in items:
        if a < t1 - .05 and b > t0 + .05:
            if kind == 'block':
                subs = [s for ts, s in d['subs'] if t0 - .05 <= ts < t1 - .05]
                out.append(d['name'] + (f" / {subs[0]}" if subs else ''))
            else: out.append(' '.join(str(d[k]) for k in ('a', 'b', 'c', 'd') if k in d).replace('  ', ' '))
    return '; '.join(dict.fromkeys(out)) or '—'
def music_at(E, t):
    for a, b, at in E['music']:
        if at <= t < at + (b - a): return f'ref {a + t - at:5.2f}s'
    return '—'

def seq_table(key):
    E = ED.EDITS[key]; rows = ['| # | Film in–out | Clip | Source in–out | Purpose | On-screen text | Music (ref track) | Transition | Grade |',
                               '|---|---|---|---|---|---|---|---|---|']
    for i, (t0, t1, cid, o) in enumerate(E['shots'], 1):
        name = f"STAMP on {o.get('tex')} ({o.get('mode', 'engrave')})" if cid == 'STAMP' else cid
        purpose = PURPOSE.get(cid) or (CL.CLIPS[cid][3].lower() if cid in CL.CLIPS else 'texture / connector')
        tr = 'fade to black' if o.get('fade_out') else ('white flash' if cid == 'FLASH' else 'hard cut on the reference cut')
        if o.get('sketch'): tr += '; the line drawing wipes on over it'
        rows.append(f"| {i} | {t0:5.2f}–{t1:5.2f} | {name} | {src_of(o.get('tex', cid) if cid == 'STAMP' else cid, o, t1 - t0) if cid not in ('BLACK', 'FLASH', 'END', 'SPLIT') else '—'} | "
                    f"{purpose} | {text_at(E['text'], t0, t1)} | {music_at(E, t0)} | {tr} | {GR.get(o.get('g'), '—')} |")
    return '\n'.join(rows)

rank = sorted(CL.CLIPS.items(), key=lambda kv: -CL.score(kv[1]))
used = {s[2] for E in ED.EDITS.values() for s in E['shots']} | {s[3].get('tex') for E in ED.EDITS.values() for s in E['shots']}
short = ['| Rank | ID | Source | In | Type | Class | What it shows | S | E | B | P | C | T | Ed | Co | **Score** | Used |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for i, (k, c) in enumerate(rank[:40], 1):
    src = SRC.get(c[0], (c[0] or 'built here').split('/')[-1]); tin = f'{mmss(c[1])}' if isinstance(c[1], float) else ('crop' if c[1] else '—')
    s = c[5]; short.append(f"| {i} | {k} | {src} | {tin} | {c[2]} | {c[3]} | {c[4]} | {' | '.join(str(x) for x in (s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7]))} | **{CL.score(c):.2f}** | {'✅' if k in used else '—'} |")

md = f"""# BRIDL360 launch film: clip selection (v2, no voiceover)

The film follows the reference (Homeland Infinia teaser, 32.5 s) cut for cut. Its own music runs underneath, voice removed with demucs.
It opens with a black-and-white search, switches to colour on the city at 15.1 s, presses BRIDL360 into six textures, shows the project blocks in serif and ends on a black serif card.
There's no voiceover: typography tells the story, rising word by word.

Files: `clips.py` (scored library) · `edits.py` (the three edit lists) · `launch.py` (renderer) · `render.sh` (music + deliveries).
Sources: **SW** = Sage by Raghava walkthrough (developer CGI, 3:00) · **SU** = Sage construction update (real drone and ground, 2:30) · **VB** = Silpa's RV Vibhuman brochure (renders and photos) · **BR** = BRIDL360 brand devices built here.

## A. Selection criteria

| Weight | Criterion | What scores 10 |
|---|---|---|
| 25 % | **Story** (S) | moves the line "Great homes aren't found in a single search → BRIDL360 sees every side" forward |
| 20 % | **Emotion** (E) | makes you want to live there: light, people, water, dusk |
| 20 % | **Brand** (B) | carries or frames BRIDL360 (stamps, the wood logo, the blue, the end card) or proves its promise (real progress) |
| 15 % | **Cinematic** (C) | composition, camera move and light worthy of a launch trailer |
| 10 % | **Technical** (T) | sharp, stable, clean exposure, no burned-in text, survives the 9:16 frame |
| 5 % | **Editability** (Ed) | clean in/out on the reference's cut points; a usable 0.2–2 s window |
| 3 % | **Project** (P) | shows what is actually sold (villa, pool, tower, clubhouse) |
| 2 % | **Compliance** (Co) | real or clearly labelled; no faces without consent; no unverified claims |

Every frame carries a label: "Actual site footage · Sage by Raghava, 2026" on real drone shots, "*Artistic impression" on renders and "*Representative image" on stock photos.

## B. Hero shortlist (top 40 of {len(rank)} scored clips)

{chr(10).join(short)}

## C. Master sequence (62.78 s, 16:9 and 9:16)

Music map: reference 0–24.12 → 8.98–24.12 → 8.98–24.12 → 24.12–32.50. The 24.12 → 8.98 jump is the closest match in the track (chroma + MFCC), with a 40 ms equal-power seam.
So every cut still lands on the reference's own cut points (film = ref + 15.14 s in part 2, + 30.28 s in parts 3–4).

| Part | Film | Job |
|---|---|---|
| 1 | 0–17.60 | The search in black and white: sketch, plans, details, the real site. Colour arrives on the Hyderabad skyline at 15.10, then BRIDL360 lands on six textures |
| 2a | 17.60–24.12 | Silpa's RV Vibhuman: sunrise, day elevation, hanging gardens, drive, smart home, blue hour, with the project block |
| 2b | 24.12–39.26 | Real progress at Sage (actual drone footage), then the walkthrough: crane-down reveal, private-pool courtyard, lap pool, the logo on the teak door |
| 3 | 39.26–54.88 | The lives: city or private estate, "Two addresses. One trusted guide.", both projects named |
| 4 | 54.88–62.78 | The hero line "See every side. Choose with certainty." over the clubhouse at dusk, then the end card |

{seq_table('master')}

## D. 30-second cutdown (32.53 s: the reference music as is)

{seq_table('cut30')}

## E. 15-second cutdown (15.93 s: reference music 16.60–32.53)

It opens on the stamps, so BRIDL360 is on screen from frame 1: the scroll-stopper in under a second.

{seq_table('cut15')}

## F. Do-not-use list

| What | Where | Why |
|---|---|---|
| The presenter (Aishwarya from Raghava) | construction update 0:06–0:09, 0:21–0:29, 0:42–0:44, later inserts | no consent for BRIDL360 use |
| Developer lower thirds (progress figures) | construction update ~1:06–1:52 | someone else's graphics; the facts are restated in our own type with a source note |
| Developer title card "Sage Project Progress April 2026" | construction update ~0:45–0:51 | burned-in text; its date also disagrees with the "as on 9 May 2026" figures |
| The developer's 3D logo animation and the "sage by RAGHAVA" entrance lettering | walkthrough 0:00–0:05; end of both films | their brand device; we stamp BRIDL360 only on clean marble to the right of it |
| Banquet hall | walkthrough 1:52 | lowest score (6.49); flat light; only used blurred, as a glass-stamp texture |
| Any stock photo presented as the project | VB-SMART, VB-COUPLE, VB-LEAVES | always labelled "*Representative image" |
| Unverified numbers | "300+ customers", "1.2M views" | not confirmed: kept out |
| Prices, possession dates, returns | — | not in the sources; never implied |
| Shaky or soft drone frames | construction update 0:56–0:58 (gimbal correction) | technical score < 6 |

## G. First 3 seconds: ten options (ranked)

1. ★ **The reference's own open (used):** black, a fast vertical tilt up the Vibhuman tower (motion blur), the Sage clubhouse in B&W, the real slab drone, then three BRIDL360 stamps at 1.90–2.43. Brand by 2 s.
2. Cold open on the stamps (used in the 15 s): BRIDL360 on marble, glass, paper and blue in the first second.
3. The real sunset aerial (SU-SUNSET) with "Great homes aren't found in a single search." over it.
4. The architect's sketch drawing itself onto the real site (the 11.63 s double exposure), moved to the top.
5. A white flash into the lap pool's one-point perspective.
6. The teak door with the mark lighting up (BR-WOODLOGO) as the first image.
7. A split screen: Vibhuman tower | Sage villas, "Two addresses."
8. Top-down pickleball court in B&W turning to colour.
9. The real pull-out drone (SU-PULLOUT) rising to show the whole grid and the city.
10. Finger on the smart speaker in B&W with "Great homes…" (strong but stock: lowest of the ten).

## H. BRIDL360 bridge selection (ten brand moments)

1. Six-texture stamp burst, B&W (1.90–2.43): concrete, paper, curtain.
2. Six-texture stamp burst, colour (16.60–17.60): marble, frosted lobby glass, paper, BRIDL360 blue, banquet ceiling glass, concrete.
3. "BRIDL 360" lower third in the reference's name style (10.25–11.45), "Real-estate advisory · Hyderabad".
4. The mark backlit on the teak door (master 38.21 and 53.35; 30 s 23.07; 15 s 5.80).
5. "CURATED BY BRIDL360" inside the Sage project block.
6. "REAL PROGRESS" lower third over actual drone footage: BRIDL360 checks what renders promise.
7. "Two addresses. / One trusted guide." over the split screen and the twilight aerial.
8. BRIDL360 project block over the lap pool (CURATED HOMES · HYDERABAD).
9. The logo bug top-right on every picture shot (as the reference keeps its logo).
10. The black serif end card: BRIDL360, the mark, "• CURATED HOMES, HYDERABAD •", both projects, "S E E  E V E R Y  S I D E", +91 99666 96961 · @bridl360, RERA numbers and the disclaimer.

## I. Missing assets / reshoot list

- **Real footage of Vibhuman.** We only have brochure renders and stock: a 20 s drone pass and three ground shots of the actual site would let it match Sage's "real progress" beat.
- **BRIDL360's own people on site** (with consent), e.g. an advisor walking a client through a villa: the human proof the brand needs.
- **A vector BRIDL360 logo** (SVG/AI). The mark here is traced from the 400 px Instagram tile.
- **Confirm the phone number** (+91 99666 96961) is the sales line, and the Instagram handle for the card.
- **The developers' approval** to use their renders and drone footage in BRIDL360's ad (written OK from Raghava and Silpa).
- **Vibhuman RERA and the Sage progress date**: the Sage film's title says April 2026 while its figures say 9 May 2026.
- **Licensed music for paid ads.** The reference's track is used as you asked, but it is someone else's music (the Homeland teaser's). For a boosted or paid post, replace it with a licensed track that has the same cut points.

## J. Editor notes

- **Cuts:** every cut sits on a reference cut (list at the top of `edits.py`); in the master the middle music repeats, so the same grid continues. Don't nudge single cuts: re-time the grid.
- **Grade:** part 1 is hard B&W (crushed blacks, a lifted mid curve, grain 5); colour starts at 15.10 on the real Hyderabad aerial. Renders use a light teal-shadow / warm-highlight grade; real footage stays natural. A vignette is applied throughout.
- **Type:** Poppins Light Italic + Medium Italic for the bottom-left pairs; Playfair Display for the big serif words; Cormorant Garamond caps for project names and the card (lining figures, so "360" doesn't drop). Accent: BRIDL360 blue lifted to #4A96FF. Words rise 22 px, unblur and fade in, staggered 0.06–0.1 s; lines leave in 0.35 s. A soft scrim sits under text only while it is on screen.
- **Stamps:** engrave (light from the top left) on stone, concrete and wood; ink on paper; frosted on glass; lighter-on-dark on the blue. 3–7 frames each, like the reference.
- **Sound:** the reference music only, voice removed (demucs htdemucs, no residual speech per Whisper), −14 LUFS / −1.5 dBTP. The house SFX pass is held: the reference is music-only, and Openverse is rate-limiting. If you want SFX, the plan is a real camera-shutter click on the three flash frames and nothing else.
- **9:16:** the 16:9 film sits across the middle (1080×608 at y 656) on black, as in the reference.
- **Re-render:** `DRAFT=1 bash render.sh` makes previews (≈2 min for all three); `bash render.sh` makes the 1080p masters and share copies.
"""
open('CLIP_SELECTION.md', 'w').write(md)
print(len(md), 'chars')
