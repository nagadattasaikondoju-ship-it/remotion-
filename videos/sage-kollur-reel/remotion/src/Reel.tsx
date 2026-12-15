// SAGE by Raghava, Kollur: one continuous satellite camera under the whole reel. Footage plays in framed cards that open from
// their pins; captions and headlines follow the cleaned voice (BEATSHEET.md, timeline.ts).
import React from 'react';
import { AbsoluteFill, Audio, continueRender, delayRender, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion';
import { camAt, camSpeed, makeView, View, world } from './geo';
import { MapOverlay, MapPlane, routeHead } from './map';
import { C, FONT, clamp, ease, ramp } from './style';
import { EV, FPS, HEADLINES, KEYS, PL, SITE, mapLook } from './timeline';
import { Captions, Chip, Frame, Headline, Item, Pin, Rect, openClose } from './ui';

// ---------------------------------------------------------------- font (Inter Tight, variable weight, OFL)
if (typeof window !== 'undefined' && typeof FontFace !== 'undefined') {
  const h = delayRender('Inter Tight');
  new FontFace('Inter Tight', `url('${staticFile('fonts/InterTight.ttf')}') format('truetype')`, { weight: '100 900' })
    .load().then((f) => { (document.fonts as unknown as { add: (x: FontFace) => void }).add(f); continueRender(h); }).catch(() => continueRender(h));
}

const HEAD_Y = 270;
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
type XY = [number, number];
const pt = (v: View, p: XY, h = 0): XY => { const q = v.project(p, h); return [q[0], q[1]]; };

// resize a card between sizes at given times (8 f ease-in-out); `base` is the size openClose() was given
type Box = { x: number; y: number; w: number; h: number };
function sized(r: Rect | null, t: number, base: Box, steps: { t: number; x?: number; y?: number; w: number; h: number }[]): Rect | null {
  if (!r) return null;
  let cur = { ...base };
  for (const s of steps) {
    const u = ease.io(ramp(t, s.t, s.t + 8 / FPS));
    if (u <= 0) break;
    cur = { x: lerp(cur.x, s.x ?? cur.x, u), y: lerp(cur.y, s.y ?? cur.y, u), w: lerp(cur.w, s.w, u), h: lerp(cur.h, s.h, u) };
  }
  return { ...r, x: r.x + cur.x - base.x, y: r.y + cur.y - base.y, w: cur.w, h: cur.h };
}

// ---------------------------------------------------------------- small pieces
const Pill: React.FC<{ text: string; a: number; gold?: boolean; size?: number; style?: React.CSSProperties }> = ({ text, a, gold, size = 30, style }) => (
  <div style={{ opacity: a, transform: `translateY(${8 * (1 - a)}px) scale(${0.9 + 0.1 * a})`, fontFamily: FONT, fontWeight: 900, fontSize: size, letterSpacing: '0.06em',
    color: C.ink, background: gold ? C.gold : C.white, borderRadius: 12, padding: '9px 18px 7px', whiteSpace: 'nowrap', boxShadow: '0 8px 24px rgba(0,0,0,0.45)', ...style }}>{text}</div>
);

const Slogan: React.FC<{ t: number }> = ({ t }) => {
  // hook slogan: on screen from frame 1; it steps aside for the first headline at 8.36
  if (t > 8.5) return null;
  const out = 1 - ramp(t, 8.2, 8.45);
  const q = ease.out(ramp(t, EV.better, EV.better + 8 / FPS)) * (1 - ramp(t, 7.9, 8.3));
  return (
    <div style={{ position: 'absolute', left: 54, right: 108, top: 150, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: out, fontFamily: FONT }}>
      <div style={{ fontWeight: 900, fontSize: 150, lineHeight: 0.95, letterSpacing: '-0.04em', color: C.gold, textShadow: '0 6px 34px rgba(0,0,0,0.7)' }}>₹9 CR</div>
      <div style={{ marginTop: 10, fontWeight: 900, fontSize: 70, lineHeight: 1, letterSpacing: '-0.03em', color: C.white, textShadow: '0 4px 26px rgba(0,0,0,0.7)', whiteSpace: 'nowrap' }}>
        FLAT OR POOL VILLA<span style={{ color: C.gold, display: 'inline-block', transform: `scale(${1 + 0.35 * q * (1 - ramp(t, EV.better + 0.25, EV.better + 0.6))})` }}>?</span>
      </div>
    </div>
  );
};

const VSDisc: React.FC<{ t: number; x: number; y: number }> = ({ t, x, y }) => {
  if (t < EV.vs || t > 8.0) return null;
  const a = ease.back(ramp(t, EV.vs, EV.vs + 9 / FPS), 1.6), out = 1 - ramp(t, 7.7, 7.96);
  const flip = ramp(t, EV.better, EV.better + 6 / FPS); const sx = Math.abs(Math.cos(flip * Math.PI));
  const txt = flip < 0.5 ? 'VS' : '?';
  const pulse = ramp(t, EV.better + 0.1, EV.better + 0.7);
  return (
    <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${a * out})`, zIndex: 8 }}>
      {t > EV.better && <div style={{ position: 'absolute', left: -62 - 50 * pulse, top: -62 - 50 * pulse, width: 124 + 100 * pulse, height: 124 + 100 * pulse, borderRadius: '50%', border: `3px solid ${C.gold}`, opacity: 1 - pulse }} />}
      <div style={{ position: 'absolute', left: -62, top: -62, width: 124, height: 124, borderRadius: '50%', background: C.gold, boxShadow: '0 0 0 6px rgba(6,17,14,0.85), 0 12px 34px rgba(0,0,0,0.6)',
        display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scaleX(${sx})` }}>
        <span style={{ fontFamily: FONT, fontWeight: 900, fontSize: txt === 'VS' ? 54 : 76, letterSpacing: '-0.03em', color: C.ink }}>{txt}</span>
      </div>
    </div>
  );
};

const Ring: React.FC<{ v: View; t: number }> = ({ v, t }) => {
  // on "daggarane": the cards fold back into the map and a pulse ring spreads around the site (no distance claimed)
  const t0 = EV.nearby; if (t < t0 || t > t0 + 1.1) return null;
  const u = ease.out(ramp(t, t0, t0 + 0.9)), o = 1 - ramp(t, t0 + 0.5, t0 + 1.1);
  const w0 = world(SITE); const R = 1100 * u;
  const pts = Array.from({ length: 73 }, (_, i) => { const a = (i * 5 * Math.PI) / 180; const q = v.projectW(w0[0] + R * Math.cos(a), w0[1] + R * Math.sin(a)); return `${i ? 'L' : 'M'}${q[0].toFixed(1)},${q[1].toFixed(1)}`; }).join('') + 'Z';
  return (
    <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0 }}>
      <path d={pts} fill={`rgba(47,211,200,${0.1 * o})`} stroke={C.aquaHi} strokeWidth={4} opacity={o} />
    </svg>
  );
};

const Plane: React.FC<{ v: View; t: number }> = ({ v, t }) => {
  const [a, b] = EV.airRoute; if (t < a || t > 28.7) return null;
  const u = ease.io(ramp(t, a, b));
  const p = routeHead(v, 'airport_full', u); const q = routeHead(v, 'airport_full', Math.max(0, u - 0.02)) ?? p;
  if (!p || !q) return null;
  const ang = (Math.atan2(p[1] - q[1], p[0] - q[0]) * 180) / Math.PI;
  const o = ramp(t, a, a + 0.15) * (1 - ramp(t, 28.4, 28.7));
  return (
    <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0, opacity: o }}>
      <g transform={`translate(${p[0]},${p[1]}) rotate(${u >= 1 ? 0 : ang + 90}) scale(1.5)`}>
        <circle r={20} fill="rgba(6,17,14,0.85)" stroke={C.gold} strokeWidth={2} />
        <path d="M0,-13 L2.4,-4 L11,1.5 L11,4 L2.4,1.5 L2,8 L5,10.5 L5,12.5 L0,11 L-5,12.5 L-5,10.5 L-2,8 L-2.4,1.5 L-11,4 L-11,1.5 L-2.4,-4 Z" fill={C.white} />
      </g>
    </svg>
  );
};

const ScaleTitle: React.FC<{ t: number }> = ({ t }) => {
  if (t < 31.4 || t > 34.3) return null;
  const out = 1 - ramp(t, 34.05, 34.3);
  const a = ease.out(ramp(t, EV.acres, EV.acres + 8 / FPS));
  const c = ease.out(ramp(t, EV.villas[0], EV.villas[0] + 8 / FPS));
  const n = Math.round(169 * ease.io(ramp(t, EV.villas[0], EV.villasLand)));
  const land = ramp(t, EV.villasLand, EV.villasLand + 0.3);
  return (
    <div style={{ position: 'absolute', left: 54, right: 108, top: HEAD_Y - 80, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: out, fontFamily: FONT }}>
      <div style={{ opacity: c, filter: `blur(${10 * (1 - c)}px)`, fontWeight: 900, fontSize: 112, lineHeight: 1, letterSpacing: '-0.03em', color: C.white, fontVariantNumeric: 'tabular-nums',
        textShadow: '0 4px 28px rgba(0,0,0,0.7)', transform: `scale(${1 + 0.06 * (1 - land) * (land > 0 ? 1 : 0)})` }}>
        <span style={{ color: n === 169 ? C.gold : C.white }}>{n}</span> VILLAS
      </div>
      <div style={{ marginTop: 14 }}><Pill text="20.86 ACRES" a={a} gold size={34} /></div>
    </div>
  );
};

const SpecChips: React.FC<{ t: number; y: number }> = ({ t, y }) => {
  if (t < EV.floors - 0.1 || t > 40.5) return null;
  const out = 1 - ramp(t, 40.3, 40.5);
  const chip = (t0: number, parts: { s: string; t: number; c?: string }[], x: number, w: number) => {
    const a = ease.back(ramp(t, t0, t0 + 8 / FPS), 1.3); if (a <= 0) return null;
    return (
      <div key={t0} style={{ position: 'absolute', left: x, top: y - 36, width: w, height: 72, transform: `scale(${a})`, opacity: Math.min(1, a), borderRadius: 16, background: 'rgba(6,17,14,0.94)',
        border: `2.5px solid ${C.aqua}`, boxShadow: '0 0 26px rgba(47,211,200,0.3), 0 10px 26px rgba(0,0,0,0.5)', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10,
        fontFamily: FONT, fontWeight: 900, fontSize: 34, letterSpacing: '0.02em', whiteSpace: 'nowrap' }}>
        {parts.map((p, i) => <span key={i} style={{ color: p.c ?? C.white, opacity: ramp(t, p.t, p.t + 5 / FPS) }}>{p.s}</span>)}
      </div>
    );
  };
  return (
    <div style={{ position: 'absolute', inset: 0, opacity: out, zIndex: 9 }}>
      {chip(EV.floors, [{ s: '3', t: EV.floors, c: C.gold }, { s: 'FLOORS', t: EV.floors }], 120, 218)}
      {chip(EV.beds, [{ s: '4', t: EV.beds, c: C.gold }, { s: 'BEDROOMS', t: EV.beds }], 354, 272)}
      {chip(EV.land[0], [{ s: '335', t: EV.land[0], c: C.gold }, { s: '–400', t: 38.6, c: C.gold }, { s: 'SQ YD', t: 39.24 }], 642, 318)}
    </div>
  );
};

const CommentBar: React.FC<{ t: number; y: number }> = ({ t, y }) => {
  const t0 = EV.commentPool; if (t < t0 - 0.2 || t > EV.endHold + 0.3) return null;
  const a = ease.out(ramp(t, t0 - 0.2, t0 + 0.05)) * (1 - ramp(t, EV.endHold, EV.endHold + 0.3));
  const typed = 'POOL'.slice(0, Math.floor(4 * ramp(t, t0 + 2 / FPS, t0 + 26 / FPS)) + (t >= t0 + 2 / FPS ? 0 : 0));
  const sent = t >= EV.send; const sp = ramp(t, EV.send, EV.send + 8 / FPS);
  const caret = !sent && Math.floor(t * 3) % 2 === 0;
  return (
    <div style={{ position: 'absolute', left: 90, right: 90, top: y - 44, height: 88, opacity: a, transform: `translateY(${20 * (1 - a)}px)`, zIndex: 9 }}>
      <div style={{ position: 'absolute', inset: 0, borderRadius: 44, background: 'rgba(246,242,234,0.97)', boxShadow: '0 14px 40px rgba(0,0,0,0.55)', display: 'flex', alignItems: 'center', padding: '0 14px 0 18px', gap: 16 }}>
        <div style={{ width: 56, height: 56, borderRadius: '50%', background: `linear-gradient(135deg, ${C.aqua}, ${C.sage})`, flex: 'none' }} />
        <div style={{ flex: 1, fontFamily: FONT, fontWeight: sent ? 800 : 700, fontSize: 40, letterSpacing: '0.02em', color: typed ? C.ink : 'rgba(6,17,14,0.4)' }}>
          {sent ? <span>POOL <span style={{ fontWeight: 600, fontSize: 28, color: 'rgba(6,17,14,0.5)' }}>· just now</span></span> : (typed || 'Add a comment…')}
          {caret && <span style={{ color: C.ink }}>|</span>}
        </div>
        <div style={{ width: 64, height: 64, borderRadius: '50%', background: sent ? C.gold : C.ink, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none',
          transform: `scale(${1 + 0.25 * Math.sin(Math.PI * sp)})` }}>
          <svg width={30} height={30} viewBox="0 0 24 24"><path d={sent ? 'M4 12.5l5 5L20 6.5' : 'M3 11.5L21 3l-8.5 18-2.2-7.3L3 11.5z'} fill={sent ? 'none' : C.white} stroke={sent ? C.ink : 'none'} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" /></svg>
        </div>
      </div>
    </div>
  );
};

const DMChip: React.FC<{ t: number; y: number }> = ({ t, y }) => {
  if (t < EV.dm - 0.05 || t > EV.endHold + 0.3) return null;
  const a = ease.back(ramp(t, EV.dm, EV.dm + 9 / FPS), 1.4) * (1 - ramp(t, EV.endHold, EV.endHold + 0.3));
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, top: y, display: 'flex', justifyContent: 'center', zIndex: 9 }}>
      <div style={{ transform: `scale(${a})`, opacity: Math.min(1, a), display: 'flex', alignItems: 'center', gap: 14, background: C.gold, borderRadius: 16, padding: '12px 24px 10px', boxShadow: '0 10px 30px rgba(0,0,0,0.5)' }}>
        <svg width={34} height={34} viewBox="0 0 24 24"><path d="M3 11.5L21 3l-8.5 18-2.2-7.3L3 11.5z" fill={C.ink} /></svg>
        <span style={{ fontFamily: FONT, fontWeight: 900, fontSize: 36, letterSpacing: '0.05em', color: C.ink }}>DETAILS IN DM</span>
      </div>
    </div>
  );
};

const PoolSlogan: React.FC<{ t: number }> = ({ t }) => {
  const t0 = EV.commentPool; if (t < t0) return null;
  const a = ease.out(ramp(t, t0, t0 + 8 / FPS)); const hit = 1 + 0.08 * (1 - ramp(t, t0, t0 + 0.35));
  return (
    <div style={{ position: 'absolute', left: 54, right: 108, top: HEAD_Y - 90, display: 'flex', justifyContent: 'center', gap: 26, fontFamily: FONT, fontWeight: 900, fontSize: 112,
      letterSpacing: '-0.03em', lineHeight: 1, opacity: a, filter: `blur(${10 * (1 - a)}px)`, transform: `scale(${hit})`, textShadow: '0 6px 32px rgba(0,0,0,0.7)' }}>
      <span style={{ color: C.white }}>COMMENT</span><span style={{ color: C.gold }}>POOL</span>
    </div>
  );
};

const EndText: React.FC<{ t: number }> = ({ t }) => {
  if (t < EV.endHold) return null;
  const a = ease.out(ramp(t, EV.endHold + 0.15, EV.endHold + 0.45));
  return (
    <div style={{ position: 'absolute', left: 54, right: 108, top: 1010, display: 'flex', justifyContent: 'center', opacity: a, transform: `translateY(${10 * (1 - a)}px)`, zIndex: 9 }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 44, letterSpacing: '0.1em', color: C.white, textShadow: '0 4px 20px rgba(0,0,0,0.7)' }}>
        KOLLUR <span style={{ color: C.gold }}>·</span> HYDERABAD WEST
      </div>
    </div>
  );
};

// small print (legibility over everything; kept above the Instagram caption area)
const Notes: React.FC<{ t: number }> = ({ t }) => {
  const lines: string[] = [];
  if (t >= 11.3 && t < 28.7) lines.push('Drive times approx.');
  if (t >= 30.5 && t < 34.3) lines.push('Illustrative layout on satellite imagery');
  if (t >= 34.3 && t < EV.endHold) lines.push("Renders: artist's impression");
  if (t >= EV.endHold) lines.push("Drive times approx. · Renders: artist's impression · TS RERA P01100008686");
  lines.push('Imagery: Esri, Maxar, Earthstar Geographics · Map data © OpenStreetMap contributors');
  return (
    <div style={{ position: 'absolute', left: 54, right: 108, top: 1556, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 4, fontFamily: FONT, fontWeight: 600,
      fontSize: 19, letterSpacing: '0.01em', color: 'rgba(246,242,234,0.62)', textAlign: 'center', textShadow: '0 1px 4px rgba(0,0,0,0.8)', zIndex: 10 }}>
      {lines.map((l) => <div key={l}>{l}</div>)}
    </div>
  );
};

// BRIDL360 end card (the agency's card from Reel 4, this reel's CTA in the pill): white-flash cut on EV.endCard
const BridlEnd: React.FC<{ t: number }> = ({ t }) => {
  const t0 = EV.endCard; if (t < t0 - 0.2) return null;
  const flash = t < t0 ? ramp(t, t0 - 0.13, t0) : 1 - ramp(t, t0, t0 + 0.3);
  const u = ease.out(ramp(t, t0, t0 + 10 / FPS));
  return (
    <>
      {t >= t0 && (
        <div style={{ position: 'absolute', inset: 0, transform: `scale(${1.05 - 0.05 * u})`, zIndex: 20 }}>
          <Sequence from={Math.round(t0 * FPS)} layout="none">
            <OffthreadVideo src={staticFile('clips/bridl_end.mp4')} muted style={{ width: '100%', height: '100%' }} />
          </Sequence>
        </div>
      )}
      <div style={{ position: 'absolute', inset: 0, background: '#FFFFFF', opacity: 0.85 * flash, zIndex: 21 }} />
    </>
  );
};

// ---------------------------------------------------------------- the reel
export const Reel: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const cam = camAt(KEYS, t); const v = makeView(cam);
  const look = mapLook(t);
  const spd = camSpeed(KEYS, t, FPS);
  const look2 = { ...look, blur: look.blur + 3.5 * clamp((spd - 28) / 90) };
  const P = (k: string): XY => pt(v, PL[k] as XY);
  const site = pt(v, SITE as XY);

  // ---- hook: tower (Kokapet) vs pool villa (Kollur)
  const towerR = (() => {
    const b = { x: 540, y: 820, w: 520, h: 680 };
    return sized(openClose(t, EV.towerCard[0], EV.towerCard[1], P('Kokapet'), b, { closeTo: site }), t, b, [{ t: EV.poolCard[0], x: 292, y: 830, w: 452, h: 600 }]);
  })();
  const poolR = openClose(t, EV.poolCard[0], EV.poolCard[1], site, { x: 788, y: 830, w: 452, h: 600 });
  const privA = ease.out(ramp(t, EV.privatePool, EV.privatePool + 8 / FPS));
  const flatA = ease.out(ramp(t, EV.towerCard[0] + 0.2, EV.towerCard[0] + 0.2 + 8 / FPS));

  // ---- map beats
  const fdR = openClose(t, EV.fdCard[0], EV.fdCard[1], P('FinancialDistrict'), { x: 750, y: 600, w: 330, h: 452 });
  const telR = openClose(t, EV.telapurCard[0], EV.telapurCard[1], P('Tellapur'), { x: 250, y: 600, w: 300, h: 410 });
  const narR = openClose(t, EV.narsingiCard[0], EV.narsingiCard[1], P('Narsingi'), { x: 250, y: 600, w: 300, h: 410 });

  // ---- lifestyle: schools, hospitals, universities
  const lifeItems: Item[] = [
    { clip: 'school', t0: EV.school[0], t1: EV.school[1], label: 'INTERNATIONAL SCHOOLS', pos: 'center 78%' },
    { clip: 'hospital', t0: EV.hospital[0], t1: EV.hospital[1], label: 'HOSPITALS' },
    { clip: 'isb', t0: EV.univ[0], t1: EV.univ[1], label: 'UNIVERSITIES' },
  ];
  const lifeB = { x: 540, y: 770, w: 620, h: 700 };
  const lifeR = sized(openClose(t, EV.school[0], EV.univ[1], [540, 900], lifeB, { closeTo: site }), t, lifeB, [
    { t: EV.hospital[0], w: 920, h: 560 }, { t: EV.univ[0], w: 620, h: 700 }]);

  // ---- reveal: the real site (developer's drone), then the diorama on the map
  const revR = openClose(t, EV.revealCard[0], EV.revealCard[1], site, { x: 540, y: 760, w: 960, h: 600 }, { closeTo: [540, 840] });

  // ---- product stack + CTA + end card (one frame, clips swap inside it)
  const prodItems: Item[] = [
    { clip: 'sage_villa', t0: EV.villaCard[0], t1: EV.villaCard[1] },
    { clip: 'sage_row', t0: EV.rowCard[0], t1: EV.poolCard2[0], rate: 0.9 },
    { clip: 'sage_poolvilla', t0: EV.poolCard2[0], t1: EV.streetCard[0] },
    { clip: 'sage_street', t0: EV.streetCard[0], t1: EV.clubCard[0] },
    { clip: 'sage_club', t0: EV.clubCard[0], t1: EV.cta },
    { clip: 'sage_night', t0: EV.cta, t1: EV.endHold },
    { clip: 'sage_logo', t0: EV.endHold, t1: EV.endCard + 0.2, rate: 0.75 },
  ];
  const prodB = { x: 540, y: 730, w: 960, h: 600 };
  const prodR = sized(openClose(t, EV.villaCard[0], 56, [540, 860], prodB, { noClose: true }), t, prodB, [
    { t: EV.cta, y: 720, w: 960, h: 690 }, { t: EV.endHold, y: 700, w: 960, h: 540 }]);
  // 40 ft measure across the road in the street clip
  const mA = ease.io(ramp(t, EV.fortyFt, EV.fortyFt + 10 / FPS)) * (1 - ramp(t, EV.clubCard[0] - 0.1, EV.clubCard[0] + 0.1));

  const pins: { k: string; t0: number; t1: number; label: string; side?: 'l' | 'r'; tone?: 'gold'; at?: XY }[] = [
    { k: 'Kokapet', t0: EV.kokapetPin, t1: 4.3, label: 'KOKAPET' },
    { k: 'Sage', t0: EV.poolCard[0] - 0.1, t1: 8.3, label: 'KOLLUR' },
    { k: 'Sage', t0: EV.kollurPin, t1: 20.75, label: 'KOLLUR' },
    { k: 'FinancialDistrict', t0: EV.fdPin, t1: 20.75, label: 'FINANCIAL DISTRICT', side: 'l' },
    { k: 'Gachibowli', t0: EV.gachiPin, t1: 20.75, label: 'GACHIBOWLI', side: 'l' },
    { k: 'Tellapur', t0: EV.tellapurPin, t1: 20.75, label: 'TELLAPUR' },
    { k: 'Narsingi', t0: EV.narsingiPin, t1: 20.75, label: 'NARSINGI', side: 'l' },
    { k: 'Sage', t0: EV.nearby, t1: 28.7, label: 'KOLLUR' },
    { k: 'RGIA', t0: EV.airPin, t1: 28.7, label: 'RGIA AIRPORT', side: 'l', tone: 'gold' },
  ];
  const orr = P('ORR');
  const gachi = P('Gachibowli');

  return (
    <AbsoluteFill style={{ background: '#05080A', overflow: 'hidden' }}>
      <Audio src={staticFile('audio/voice.wav')} />
      <MapPlane view={v} look={look2} />
      <MapOverlay view={v} t={t} dim={look.dim} />
      <Ring v={v} t={t} />
      <Plane v={v} t={t} />
      {pins.map((p, i) => { const q = p.at ?? P(p.k); return <Pin key={i} x={q[0]} y={q[1]} t={t} t0={p.t0} t1={p.t1} label={p.label} side={p.side} tone={p.tone} />; })}
      <Chip x={orr[0] + 10} y={orr[1] - 120} t={t} t0={11.75} t1={13.4} land={EV.tenMin} value={10} unit="MIN" />
      <Chip x={gachi[0] - 40} y={gachi[1] - 120} t={t} t0={16.05} t1={17.6} land={EV.twentyFive[1]} value={25} unit="MIN" />

      {/* top and bottom shade for type legibility, plus a soft vignette */}
      <div style={{ position: 'absolute', inset: 0, pointerEvents: 'none', background: 'linear-gradient(to bottom, rgba(5,8,10,0.62) 0%, rgba(5,8,10,0.0) 24%, rgba(5,8,10,0) 70%, rgba(5,8,10,0.55) 100%)' }} />
      <div style={{ position: 'absolute', inset: 0, pointerEvents: 'none', background: 'radial-gradient(ellipse 80% 62% at 50% 46%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.42) 100%)' }} />

      <Frame t={t} r={towerR} items={[{ clip: 'tower_night', t0: EV.towerCard[0], t1: EV.towerCard[1], label: 'KOKAPET' }]} z={6}>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 24, display: 'flex', justifyContent: 'center' }}><Pill text="FLAT" a={flatA} /></div>
      </Frame>
      <Frame t={t} r={poolR} items={[{ clip: 'sage_pool', t0: EV.poolCard[0], t1: EV.poolCard[1], label: 'KOLLUR', pos: '45% center' }]} z={6}>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 24, display: 'flex', justifyContent: 'center' }}><Pill text="PRIVATE POOL" a={privA} gold /></div>
      </Frame>
      <VSDisc t={t} x={540} y={830} />
      <Frame t={t} r={fdR} items={[{ clip: 'fd_night', t0: EV.fdCard[0], t1: EV.fdCard[1] }]} />
      <Frame t={t} r={telR} items={[{ clip: 'telapur', t0: EV.telapurCard[0], t1: EV.telapurCard[1], still: true }]} />
      <Frame t={t} r={narR} items={[{ clip: 'narsingi', t0: EV.narsingiCard[0], t1: EV.narsingiCard[1] }]} />
      <Frame t={t} r={lifeR} items={lifeItems} />
      <Frame t={t} r={revR} items={[{ clip: 'sage_sitepin', t0: EV.revealCard[0], t1: EV.revealCard[1], seek: 2.0 }]} />
      <Frame t={t} r={prodR} items={prodItems} push={0.06}>
        {mA > 0 && (
          <svg width={960} height={600} viewBox="0 0 960 600" style={{ position: 'absolute', left: 0, top: 0, width: '100%', height: '100%' }}>
            <g opacity={Math.min(1, mA * 1.5)}>
              <line x1={480 - 300 * mA} y1={505} x2={480 + 300 * mA} y2={505} stroke={C.gold} strokeWidth={5} strokeLinecap="round" />
              <line x1={180} y1={485} x2={180} y2={525} stroke={C.gold} strokeWidth={5} opacity={ramp(mA, 0.95, 1)} />
              <line x1={780} y1={485} x2={780} y2={525} stroke={C.gold} strokeWidth={5} opacity={ramp(mA, 0.95, 1)} />
              <rect x={410} y={430} width={140} height={54} rx={10} fill={C.gold} opacity={ramp(mA, 0.5, 1)} />
              <text x={480} y={469} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={34} fill={C.ink} opacity={ramp(mA, 0.5, 1)}>40 FT</text>
            </g>
          </svg>
        )}
      </Frame>
      <SpecChips t={t} y={1030} />
      <CommentBar t={t} y={1066} />
      <DMChip t={t} y={938} />
      <EndText t={t} />

      <Slogan t={t} />
      {HEADLINES.map((h, i) => <Headline key={i} h={h} t={t} y={HEAD_Y} />)}
      <ScaleTitle t={t} />
      <PoolSlogan t={t} />
      <Captions t={t} cy={1330} />
      <BridlEnd t={t} />
      <div style={{ position: 'absolute', inset: 0, zIndex: 22, pointerEvents: 'none' }}><Notes t={t} /></div>
    </AbsoluteFill>
  );
};
