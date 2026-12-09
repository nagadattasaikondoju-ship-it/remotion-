import React from 'react';
import { OffthreadVideo, Img, Sequence, staticFile, useCurrentFrame } from 'remotion';
import capData from './captions.json';
import clipsData from './clips.json';
import { C, FONT, clamp, ease, ramp } from './style';
import { FPS, HL } from './timeline';

const CLIPS = clipsData as Record<string, { file: string; w: number; h: number; dur?: number; kind: string; still?: boolean }>;
const f2t = (f: number) => f / FPS;

// ---------------------------------------------------------------- pin (billboard: always faces the camera)
export const Pin: React.FC<{ x: number; y: number; t: number; t0: number; t1: number; label: string; tone?: 'aqua' | 'gold'; big?: boolean; side?: 'r' | 'l' }> =
  ({ x, y, t, t0, t1, label, tone = 'aqua', big, side = 'r' }) => {
    if (t < t0 || t > t1) return null;
    const a = ease.out(ramp(t, t0, t0 + 10 / FPS)), out = 1 - ramp(t, t1 - 6 / FPS, t1);
    const ring = ramp(t, t0, t0 + 12 / FPS), ring2 = ramp((t - t0) % 1.6, 0.2, 1.2);
    const col = tone === 'gold' ? C.gold : C.aqua;
    const s = big ? 1.25 : 1;
    return (
      <div style={{ position: 'absolute', left: x, top: y, opacity: a * out, transform: `translate(-50%,-50%) scale(${(0.6 + 0.4 * a) * s})`, pointerEvents: 'none' }}>
        <div style={{ position: 'absolute', left: -30 - 30 * ring, top: -30 - 30 * ring, width: 60 + 60 * ring, height: 60 + 60 * ring, borderRadius: '50%', border: `3px solid ${col}`, opacity: 1 - ring }} />
        <div style={{ position: 'absolute', left: -18 - 26 * ring2, top: -18 - 26 * ring2, width: 36 + 52 * ring2, height: 36 + 52 * ring2, borderRadius: '50%', border: `2px solid ${col}`, opacity: 0.7 * (1 - ring2) }} />
        <div style={{ position: 'absolute', left: -9, top: -9, width: 18, height: 18, borderRadius: '50%', background: C.white, boxShadow: `0 0 0 4px ${col}, 0 0 18px ${col}` }} />
        <div style={{ position: 'absolute', [side === 'r' ? 'left' : 'right']: 24, top: -24, whiteSpace: 'nowrap', fontFamily: FONT, fontWeight: 800, fontSize: 27, letterSpacing: '0.06em',
          color: C.white, background: 'rgba(6,17,14,0.82)', border: `1.5px solid ${col}`, borderRadius: 10, padding: '7px 13px 6px', boxShadow: '0 6px 20px rgba(0,0,0,0.45)' }}>{label}</div>
      </div>
    );
  };

// ---------------------------------------------------------------- drive-time chip with count-up
export const Chip: React.FC<{ x: number; y: number; t: number; t0: number; t1: number; land: number; value: number; unit: string; prefix?: string }> =
  ({ x, y, t, t0, t1, land, value, unit, prefix = '' }) => {
    if (t < t0 || t > t1) return null;
    const a = ease.out(ramp(t, t0, t0 + 9 / FPS)), out = 1 - ramp(t, t1 - 6 / FPS, t1);
    const n = Math.round(value * ease.out(ramp(t, t0, land)));
    return (
      <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.7 + 0.3 * a})`, opacity: a * out, fontFamily: FONT, fontWeight: 900,
        background: 'rgba(6,17,14,0.9)', border: `2.5px solid ${C.aqua}`, borderRadius: 18, padding: '10px 22px 8px', color: C.white, boxShadow: `0 0 30px rgba(47,211,200,0.35), 0 10px 26px rgba(0,0,0,0.5)`,
        display: 'flex', alignItems: 'baseline', gap: 10, fontVariantNumeric: 'tabular-nums' }}>
        <span style={{ fontSize: 22, letterSpacing: '0.1em', color: C.aquaHi }}>{prefix}</span>
        <span style={{ fontSize: 64, letterSpacing: '-0.03em' }}>{n}</span>
        <span style={{ fontSize: 30, letterSpacing: '0.04em' }}>{unit}</span>
      </div>
    );
  };

// ---------------------------------------------------------------- media card (rect-driven; the reel computes open / move / close)
export type Rect = { x: number; y: number; w: number; h: number; sc: number; op: number; blur: number };
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
// open from a pin (12 f ease-out), close back into it (8 f ease-in); returns the card rect at time t
export function openClose(t: number, t0: number, t1: number, from: [number, number], to: { x: number; y: number; w: number; h: number }, o: { noOpen?: boolean; noClose?: boolean; closeTo?: [number, number] } = {}): Rect | null {
  if (t < t0 - 0.001 || t > t1 + 0.001) return null;
  const k1 = o.noOpen ? 1 : ease.out(ramp(t, t0, t0 + 12 / FPS));
  const k2 = o.noClose ? 1 : 1 - ease.in(ramp(t, t1 - 8 / FPS, t1));
  const opening = k1 < 1; const k = Math.min(k1, k2); const src = opening ? from : (o.closeTo ?? from);
  return { x: lerp(src[0], to.x, k), y: lerp(src[1], to.y, k), w: to.w, h: to.h, sc: 0.08 + 0.92 * k, op: ramp(k, 0, 0.35), blur: 6 * (1 - ramp(k, 0.4, 1)) };
}
// a framed card that plays one or more clips in turn (zoom-through swap: 6 f, scale 1.08 -> 1, blur 8 -> 0)
export type Item = { clip: string; t0: number; t1: number; label?: string; rate?: number; seek?: number; pos?: string; still?: boolean };
const XF = 6 / FPS;
export const Frame: React.FC<{ t: number; r: Rect | null; items: Item[]; children?: React.ReactNode; z?: number; radius?: number; push?: number }> = ({ t, r, items, children, z, radius = 30, push = 0.05 }) => {
  if (!r) return null;
  const live = items.filter((it) => t >= it.t0 - 1 / FPS && t <= it.t1 + XF);
  return (
    <div style={{ position: 'absolute', left: r.x - r.w / 2, top: r.y - r.h / 2, width: r.w, height: r.h, transform: `scale(${r.sc})`, opacity: r.op, filter: r.blur > 0.05 ? `blur(${r.blur.toFixed(2)}px)` : undefined, zIndex: z ?? 5 }}>
      <div style={{ position: 'absolute', inset: 0, borderRadius: radius, overflow: 'hidden', boxShadow: '0 26px 70px rgba(0,0,0,0.65), 0 0 0 2.5px rgba(246,242,234,0.9)', background: '#000' }}>
        {live.map((it) => {
          const first = it === items[0];
          const u = first ? 1 : ease.out(ramp(t, it.t0, it.t0 + XF));
          const clip = CLIPS[it.clip];
          const f0 = Math.round(it.t0 * FPS), n = Math.round((it.t1 - it.t0 + XF) * FPS) + 3;
          const rate = it.rate ?? (clip.dur ? Math.min(1, (clip.dur - (it.seek ?? 0)) / (it.t1 - it.t0 + 0.3)) : 1);
          const pz = 1 + push * ramp(t, it.t0, it.t1 + XF);
          return (
            <div key={it.clip + it.t0} style={{ position: 'absolute', inset: 0, opacity: u, transform: `scale(${(1 + 0.08 * (1 - u)) * pz})`, filter: u < 0.999 ? `blur(${(8 * (1 - u)).toFixed(2)}px)` : undefined }}>
              {clip.still ? <Img src={staticFile(clip.file)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: it.pos ?? 'center' }} /> : (
                <Sequence from={f0} durationInFrames={n} layout="none">
                  <OffthreadVideo src={staticFile(clip.file)} muted playbackRate={rate} trimBefore={it.seek ? Math.round(it.seek * FPS) : undefined}
                    style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: it.pos ?? 'center' }} />
                </Sequence>
              )}
            </div>
          );
        })}
        <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(0,0,0,0) 60%, rgba(0,0,0,0.34))' }} />
        {children}
      </div>
      {live.map((it, i) => {
        if (!it.label) return null;
        const a = ease.out(ramp(t, it.t0 + (it === items[0] ? 0.12 : 0), it.t0 + (it === items[0] ? 0.12 : 0) + 8 / FPS)) * (1 - ramp(t, it.t1, it.t1 + XF));
        if (a <= 0) return null;
        return (
          <div key={i} style={{ position: 'absolute', left: -200, right: -200, top: -70, display: 'flex', justifyContent: 'center', opacity: a, transform: `translateY(${10 * (1 - a)}px)` }}>
            <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 32, letterSpacing: '0.07em', color: C.ink, background: C.white, borderRadius: 12, padding: '10px 20px 8px', boxShadow: '0 8px 24px rgba(0,0,0,0.45)', whiteSpace: 'nowrap' }}>{it.label}</div>
          </div>
        );
      })}
    </div>
  );
};

// ---------------------------------------------------------------- headline: blur-in title + gold pill (wipe 6 f, then types 6 f)
export const Headline: React.FC<{ h: HL; t: number; y?: number }> = ({ h, t, y = 300 }) => {
  if (t < h.t0 || t > h.t1) return null;
  const a = ease.out(ramp(t, h.t0, h.t0 + 8 / FPS)), out = 1 - ramp(t, h.t1 - 6 / FPS, h.t1);
  const pa = h.pill ? ramp(t, h.pillT ?? h.t0, (h.pillT ?? h.t0) + 6 / FPS) : 0;
  const typed = h.pill ? Math.floor(h.pill.length * ramp(t, (h.pillT ?? h.t0) + 5 / FPS, (h.pillT ?? h.t0) + 12 / FPS)) : 0;
  return (
    <div style={{ position: 'absolute', left: 60, right: 108, top: y - 80, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: out }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: h.size ?? 104, lineHeight: 1, letterSpacing: '-0.02em', color: h.gold ? C.gold : C.white, textAlign: 'center',
        opacity: a, filter: `blur(${12 * (1 - a)}px)`, transform: `translateY(${8 * (1 - a)}px)`, textShadow: '0 4px 28px rgba(0,0,0,0.65), 0 1px 3px rgba(0,0,0,0.6)' }}>{h.title}</div>
      {h.pill && pa > 0 && (
        <div style={{ marginTop: 16, height: 52, borderRadius: 10, background: C.gold, display: 'flex', alignItems: 'center', padding: '0 22px', boxShadow: '0 6px 22px rgba(0,0,0,0.45)',
          clipPath: `inset(0 ${(100 * (1 - pa)).toFixed(1)}% 0 0 round 10px)` }}>
          <span style={{ fontFamily: FONT, fontWeight: 800, fontSize: 30, letterSpacing: '0.06em', color: C.ink, whiteSpace: 'nowrap' }}>
            {h.pill.slice(0, typed)}<span style={{ opacity: 0 }}>{h.pill.slice(typed)}</span>
          </span>
        </div>
      )}
    </div>
  );
};

// ---------------------------------------------------------------- captions (the user's MAP-CAPTION spec, from captions.json)
type CW = { word: string; start: number; end: number; role: 'big' | 'normal' | 'small'; line: number; phrase: number };
const CAP = capData as unknown as { words: CW[]; phrases: { id: number; start: number; end: number; en: string; hold: number }[] };
const SIZE = { big: 100, normal: 72, small: 44 };
const APPEAR_OVERRIDE: Record<string, number> = { '169 villas.': 33.18 };   // counted numbers appear when the counter lands
export const Captions: React.FC<{ t: number; cy?: number; hide?: boolean }> = ({ t, cy = 1330, hide }) => {
  const ph = CAP.phrases.find((p) => t >= p.start - 2 / FPS && t < p.hold);
  if (!ph || hide) return null;
  const ws = CAP.words.filter((w) => w.phrase === ph.id);
  const lines = [0, 1].map((l) => ws.filter((w) => w.line === l)).filter((l) => l.length);
  const fadeOut = ph.hold - ph.end > 0.3 ? 1 - ramp(t, ph.hold - 4 / FPS, ph.hold) : 1;
  const sub = ramp(t, ph.start, ph.start + 6 / FPS);
  const est = (l: CW[]) => l.reduce((s, w) => s + w.word.length * SIZE[w.role] * 0.5 + SIZE[w.role] * 0.18, 0);
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, top: cy - 210, height: 420, pointerEvents: 'none', opacity: fadeOut }}>
      <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(6,17,14,0) 0%, rgba(6,17,14,0.55) 50%, rgba(6,17,14,0) 100%)' }} />
      <div style={{ position: 'absolute', left: 54, right: 108, top: 0, bottom: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
        {lines.map((l, i) => {
          const sc = Math.min(1, 900 / est(l));
          return (
            <div key={i} style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'center', gap: '0 0.18em', lineHeight: 0.95, fontFamily: FONT, fontWeight: 800,
              letterSpacing: '-0.05em', transform: `scale(${sc})`, whiteSpace: 'nowrap', fontSize: 72 }}>
              {l.map((w, j) => {
                const at = (APPEAR_OVERRIDE[w.word] ?? w.start) - 2 / FPS; const u = ease.out(ramp(t, at, at + 5 / FPS));
                const gold = w.role === 'big';
                const col = gold ? `rgb(${Math.round(227 * (0.6 + 0.4 * u))},${Math.round(162 * (0.6 + 0.4 * u))},${Math.round(58 * (0.6 + 0.4 * u))})` : C.white;
                return <span key={j} style={{ fontSize: SIZE[w.role], color: col, opacity: u, filter: `blur(${6 * (1 - u)}px)`, transform: `translateY(${6 * (1 - u)}px)`, display: 'inline-block',
                  textShadow: '0 4px 24px rgba(0,0,0,0.6), 0 1px 2px rgba(0,0,0,0.5)', marginRight: '0.18em' }}>{w.word}</span>;
              })}
            </div>
          );
        })}
        <div style={{ marginTop: 18, fontFamily: FONT, fontWeight: 600, fontSize: 34, letterSpacing: '-0.02em', color: 'rgba(246,242,234,0.75)', opacity: sub, textAlign: 'center',
          textShadow: '0 2px 12px rgba(0,0,0,0.6)' }}>{ph.en}</div>
      </div>
    </div>
  );
};
export { CAP, f2t, clamp };
