// BRIDL360 reel 4 v2 "THIS or THAT - Property Edition", rebuilt in invideo from the code version's data (iv_build.py ->
// out/iv/data.json, passed as this script's inputs). Speaker = the original camera files, rotated upright, face-tracked zoom keys.
import edit, { seconds, frames } from "@iv/edit";

const S = (t: number) => seconds(t);
const STROKE = "#0E121A", LIME = "#D1FF18", WHITE = "#FFFFFF";
const SHADOW = { color: "#00000073", blur: 10, offset: [2, 5] as [number, number] };

export default (d: any) => {
  const tl = edit.timeline();
  for (const c of tl.clips()) c.delete();
  tl.setBackground("#000000");
  tl.setDuration(frames(d.frames));
  const bin = edit.bin.items();
  const byId = (id: string) => bin.find((i) => i.id === id)!;
  const byName = (n: string) => bin.find((i) => i.name === n)!;
  const cx = (x: number) => x - 540, cy = (y: number) => y - 960;
  const tEndF = Math.round(d.t_end * d.fps);

  // stacking order, bottom to top
  for (const n of ["V1", "Card A", "Card B", "Label A1", "Label A2", "Label B1", "Label B2", "Captions",
    "CTA shadow", "CTA bar", "CTA avatar", "CTA you", "CTA text", "CTA send", "CTA icon", "CTA pill", "CTA guide", "CTA tick",
    "Hdr THIS", "Hdr OR", "Hdr THAT", "Hdr sub"]) tl.track(n, "video");

  // ---- speaker: original clips, upright, framing keys, gentle natural grade
  const sp: any[] = [];
  for (const s of d.segs) {
    const c = tl.placeMedia(byId(s.media), { at: frames(s.k0), length: frames(s.k1 - s.k0), sourceIn: `${s.src_in}s`, track: "V1", audioTrack: "Voice" });
    c.setRotation(90);
    c.setKeyframes("zoom", s.keys.map((k: any) => ({ at: S(k.at), value: k.z })));
    c.setKeyframes("position", s.keys.map((k: any) => ({ at: S(k.at), value: [k.p[0], k.p[1]] as [number, number] })));
    c.grade(d.grade);
    sp.push({ clip: c, beat: s.beat });
  }
  const end = tl.placeMedia(byId("m22"), { at: frames(tEndF), length: frames(d.frames - tEndF), track: "V1", audio: false });
  // flash between questions and into the end card (white dip, 10 frames, centred on the cut)
  for (let i = 1; i < sp.length; i++)
    if (sp[i].beat !== sp[i - 1].beat) tl.dip(sp[i - 1].clip, sp[i].clip, { color: WHITE, length: frames(10) });
  tl.dip(sp[sp.length - 1].clip, end, { color: WHITE, length: frames(10) });

  // ---- header: THIS (lime) OR (white) THAT (lime) + Property Edition, through every swap until the end card
  const h = d.header;
  h.words.forEach((w: any) => {
    tl.addText(w.text, { at: frames(0), end: S(h.end), track: `Hdr ${w.text}`, font: "f13", fontSize: w.size, color: w.color,
      x: cx(w.x), y: cy(h.cap_y - 0.35 * w.size), stroke: { color: STROKE, width: 12, join: "round" }, shadow: SHADOW });
  });
  tl.addText(h.sub.text, { at: frames(0), end: S(h.end), track: "Hdr sub", font: "f15", fontSize: h.sub.size, color: WHITE,
    x: cx(h.sub.x), y: cy(h.sub.base - 0.35 * h.sub.size), stroke: { color: STROKE, width: 6, join: "round" }, shadow: SHADOW });

  // ---- options: photo cards + labels (picked label turns lime with a small pop)
  for (const c of d.cards)
    tl.placeMedia(byName(`card_${c.name}.png`), { at: S(c.t0), end: S(c.t1), track: c.track, width: 338, x: cx(c.x), y: cy(c.y) });
  for (const l of d.labels) {
    const t = tl.addText(l.text, { at: S(l.t0), end: S(l.t1), track: l.track, font: "f13", fontSize: l.size, color: l.color,
      x: cx(l.x), y: cy(l.y), stroke: { color: STROKE, width: 10, join: "round" }, shadow: SHADOW });
    if (l.pop) { const z = Number(t.inspect().zoom ?? 1); t.animate({ zoom: [z * 1.08, z] }, { over: frames(6), ease: "cubic_out" }); }
  }

  // ---- captions: 2-4 spoken words, lowercase, on a dark pill near the chin
  for (const c of d.caps) {
    const t = tl.addText(c.text, { at: S(c.t0), end: S(c.t1), track: "Captions", font: "f14", fontSize: 44, color: WHITE, x: 0, y: cy(1016) });
    t.style(c.text, { background: { color: "#0E121A9E", padding: 12, radius: 18 } });
  }

  // ---- Q4 comment hook: comment bar slides up, types COMMENT, sends, GUIDE pill pops
  const k = d.cta, Y = cy(k.y);
  const slide = (c: any, x: number, y: number) => {
    c.animate({ position: [[x, y + 60], [x, y]], opacity: [0, 1] }, { over: S(0.3), ease: "cubic_out" });
  };
  const sh = tl.addShape("rectangle", { at: S(k.t0), end: S(k.t1), track: "CTA shadow", width: 900, height: 116, roundness: 58, fill: "#00000038", x: 0, y: Y + 12 });
  slide(sh, 0, Y + 12);
  const bar = tl.addShape("rectangle", { at: S(k.t0), end: S(k.t1), track: "CTA bar", width: 900, height: 116, roundness: 58, fill: WHITE, x: 0, y: Y });
  slide(bar, 0, Y);
  const av = tl.addShape("ellipse", { at: S(k.t0), end: S(k.t1), track: "CTA avatar", width: 72, height: 72, fill: "#D4DEEE", x: -388, y: Y });
  slide(av, -388, Y);
  const you = tl.addText("you", { at: S(k.t0), end: S(k.t1), track: "CTA you", font: "Poppins", fontWeight: 600, fontSize: 22, color: "#5A6882", x: -388, y: Y + 1 });
  slide(you, -388, Y + 1);
  const ph = tl.addText("Add a comment...", { at: S(k.t0), end: S(k.tc), track: "CTA text", font: "f15", fontSize: 34, color: "#8C96A8", x: -330 + k.place_w / 2, y: Y });
  slide(ph, -330 + k.place_w / 2, Y);
  k.typed.forEach((ty: any, i: number) => {
    const t1 = i + 1 < k.typed.length ? k.typed[i + 1].t0 : k.t1;
    tl.addText(ty.text, { at: S(ty.t0), end: S(t1), track: "CTA text", font: "Poppins", fontWeight: 700, fontSize: 40, tracking: 0.04, color: "#0B1220", x: -330 + ty.w / 2, y: Y });
  });
  const send = tl.addShape("ellipse", { at: S(k.t0), end: S(k.t1), track: "CTA send", width: 84, height: 84, fill: "#0047AB", x: 384, y: Y });
  slide(send, 384, Y);
  const zs = Number(send.inspect().zoom ?? 1);
  send.animate({ zoom: [zs, zs * 0.88, zs] }, { at: S(k.tsend - k.t0), over: S(0.16), ease: "ease_in_out" });
  const arrow = tl.addShape("path", { at: S(k.t0), end: S(k.tsend + 0.2), track: "CTA icon", vertices: [[-16, 0], [16, -16], [6, 16], [0, 2]], closed: true, fill: WHITE, x: 386, y: Y });
  slide(arrow, 386, Y);
  tl.addShape("path", { at: S(k.tsend + 0.2), end: S(k.t1), track: "CTA icon", vertices: [[-10, 1], [-3, 8], [11, -7]], closed: false, fill: null,
    stroke: { color: WHITE, width: 6, cap: "round", join: "round" }, x: 384, y: Y + 1 });
  const PY = Y - 120;
  const pill = tl.addShape("rectangle", { at: S(k.tg), end: S(k.t1), track: "CTA pill", width: k.guide_w + 110, height: 70, roundness: 35, fill: "#2A80FF", x: 0, y: PY });
  const gt = tl.addText("GUIDE", { at: S(k.tg), end: S(k.t1), track: "CTA guide", font: "Bebas Neue", fontSize: 52, tracking: 0.06, color: WHITE, x: 18, y: PY + 3 });
  const gk = tl.addShape("path", { at: S(k.tg), end: S(k.t1), track: "CTA tick", vertices: [[-8, 1], [-2, 7], [9, -6]], closed: false, fill: null,
    stroke: { color: WHITE, width: 5, cap: "round", join: "round" }, x: -k.guide_w / 2 - 14, y: PY + 1 });
  for (const c of [pill, gt, gk]) {
    const z = Number(c.inspect().zoom ?? 1);
    c.animate({ zoom: [z * 1.15, z], opacity: [0, 1] }, { over: S(0.3), ease: "back_out" });
  }

  // ---- sound: voice = the clips' own sound; music (from 1.9 s) mild under the voice, lifted on the end card; SFX stem
  const a = d.audio;
  const mus = tl.placeMedia(byId("m20"), { at: frames(0), length: frames(d.frames), sourceIn: `${a.music_in}s`, audioTrack: "Music" });
  const musEnd = mus.split(frames(tEndF));
  mus.setAudioGain(a.music_db); mus.setAudioFades(S(0.25), S(0));
  musEnd.setAudioGain(a.music_end_db); musEnd.setAudioFades(S(0.15), S(1.0));
  const sfx = tl.placeMedia(byId("m21"), { at: frames(0), audioTrack: "SFX" });
  sfx.setAudioGain(a.sfx_db);

  return { clips: tl.clips().length, duration: String(tl.inspect().duration), tracks: tl.tracks().map((t) => t.name) };
};
