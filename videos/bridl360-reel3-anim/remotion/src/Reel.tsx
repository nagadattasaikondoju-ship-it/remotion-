// BRIDL360 Reel 3 "Good, Fast, Cheap: pick two", animated cut (10 Dec 2026). User's rule: the talking head appears at most 3 times
// (hook "okka rule", "compromise tappadu", the comment CTA); everything else is full-screen: the GOOD/FAST/CHEAP triangle as the
// through-line device (style bible §9), Sage by Raghava footage on the positive beats only, Pexels metaphors (money, clock, crane
// timelapse, cracked wall). Motion per the Prompt Motion / awesomeclaude rules: one read per shot, enters moving, hard cuts on the word,
// staggers in frames, hold the hero frame. Captions: the series' word-reveal + pill (as Reel 2). Voice + music bed from the Reel 3 cut.
import React from 'react';
import { AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion';

export const FPS = 30, DUR = 25.5, FRAMES = Math.round(DUR * FPS);
const W = 1080, H = 1920;
const C = { blue: '#0047AB', navy: '#081C4A', sky: '#2A80FF', white: '#FFFFFF', red: '#FF3B3B', yellow: '#FFD23F', green: '#22C55E', ink: '#0B1220' };

// ---------------------------------------------------------------- fonts (Poppins, OFL; same family as the series)
if (typeof window !== 'undefined' && typeof FontFace !== 'undefined') {
  const h = delayRender('fonts');
  const faces = [['Poppins', 'Poppins-Medium.ttf', '500'], ['Poppins', 'Poppins-SemiBold.ttf', '600'], ['Poppins', 'Poppins-Bold.ttf', '700'],
    ['Poppins', 'Poppins-800.ttf', '800'], ['Poppins', 'Poppins-900.ttf', '900']];
  Promise.all(faces.map(([f, file, w]) => new FontFace(f, `url('${staticFile('fonts/' + file)}')`, { weight: w }).load()
    .then((ff) => (document.fonts as unknown as { add: (x: FontFace) => void }).add(ff))).concat([new FontFace('Instrument Serif', `url('${staticFile('fonts/InstrumentSerif-Italic.ttf')}')`, { style: 'italic', weight: '400' }).load()
    .then((ff) => (document.fonts as unknown as { add: (x: FontFace) => void }).add(ff))])).then(() => continueRender(h)).catch(() => continueRender(h));
}
const F = 'Poppins';

// ---------------------------------------------------------------- helpers
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ramp = (x: number, a: number, b: number) => clamp((x - a) / (b - a || 1e-6));
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
const eoX = (u: number) => { u = clamp(u); return u >= 1 ? 1 : 1 - Math.pow(2, -10 * u); };      // expo out: arrives fast, settles
const eIn = (u: number) => { u = clamp(u); return u * u * u; };
const eio = (u: number) => { u = clamp(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
const back = (u: number, k = 1.7) => { u = clamp(u); return 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2); };

// breathing holds (user, 10 Dec: "less hurry, let it explain"): silence inserted into the voice after each idea. Scenes are written in the
// original voice timeline ("old" seconds); toNew/toOld map it onto the longer picture. During a hold the old clock waits just before the anchor.
export const HOLDS: [number, number][] = [[4.33, .5], [9.03, .6], [12.29, .4]];
export const toNew = (o: number) => o + HOLDS.reduce((s, [a, d]) => s + (o >= a ? d : 0), 0);
export const toOld = (T: number) => { let acc = 0; for (const [a, d] of HOLDS) { if (T < a + acc) return T - acc; if (T < a + acc + d) return a - 1e-3; acc += d; } return T - acc; };
const Vid: React.FC<{ src: string; from: number; dur: number; skip?: number; rate?: number; style?: React.CSSProperties }> = ({ src, from, dur, skip = 0, rate = 1, style }) => {
  const a = toNew(from), z = toNew(from + dur);
  return (
    <Sequence from={Math.round(a * FPS)} durationInFrames={Math.round((z - a) * FPS) + 2} layout="none">
      <OffthreadVideo src={staticFile(src)} muted startFrom={Math.round(skip * FPS)} playbackRate={rate} style={{ width: '100%', height: '100%', objectFit: 'cover', ...style }} />
    </Sequence>
  );
};
// footage with a continuous push (never a frozen frame) and a light grade
const Foot: React.FC<{ src: string; t: number; t0: number; t1: number; skip?: number; rate?: number; z0?: number; z1?: number; ox?: string; gray?: number; bright?: number; dx?: number }> =
  ({ src, t, t0, t1, skip, rate, z0 = 1.04, z1 = 1.14, ox = '50% 45%', gray = 0, bright = 1, dx = 0 }) => {
    const u = ramp(t, t0, t1);
    return (
      <AbsoluteFill style={{ transform: `translateX(${dx * u}px) scale(${lerp(z0, z1, u)})`, transformOrigin: ox,
        filter: `grayscale(${gray}) contrast(${1.06 + .12 * gray}) saturate(${gray ? 1 : 1.12}) brightness(${bright})` }}>
        <Vid src={src} from={t0} dur={t1 - t0} skip={skip} rate={rate} />
      </AbsoluteFill>
    );
  };
// premium dark stage for the built animations: deep navy, two drifting light pools, a receding floor grid
const Stage: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill style={{ background: 'radial-gradient(130% 85% at 50% 32%, #143A86 0%, #0A2160 42%, #040B22 100%)', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', left: 40 + 160 * Math.sin(t * .8), top: 160 + 90 * Math.cos(t * .6), width: 1000, height: 1000, borderRadius: '50%',
      background: 'radial-gradient(circle, rgba(42,128,255,.55), rgba(42,128,255,0) 62%)' }} />
    <div style={{ position: 'absolute', left: 300 - 140 * Math.sin(t * .5), top: 1000 + 80 * Math.sin(t * .9), width: 900, height: 900, borderRadius: '50%',
      background: 'radial-gradient(circle, rgba(255,210,63,.16), rgba(255,210,63,0) 60%)' }} />
    <div style={{ position: 'absolute', left: -600, right: -600, top: 1240, height: 1400, transform: 'perspective(900px) rotateX(68deg)', transformOrigin: '50% 0%', opacity: .22,
      backgroundImage: 'linear-gradient(rgba(140,190,255,.9) 2px, transparent 2px), linear-gradient(90deg, rgba(140,190,255,.9) 2px, transparent 2px)',
      backgroundSize: '120px 120px', backgroundPosition: `0px ${(t * 160) % 120}px`, maskImage: 'linear-gradient(to bottom, #000, transparent 70%)', WebkitMaskImage: 'linear-gradient(to bottom, #000, transparent 70%)' }} />
  </AbsoluteFill>
);
const Tick: React.FC<{ ok: boolean; size?: number }> = ({ ok, size = 64 }) => (
  <div style={{ width: size, height: size, borderRadius: '50%', background: ok ? C.green : C.red, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none',
    boxShadow: `0 0 ${size * .4}px ${ok ? 'rgba(34,197,94,.55)' : 'rgba(255,59,59,.55)'}` }}>
    <svg width={size * .55} height={size * .55} viewBox="0 0 24 24"><path d={ok ? 'M4 12.5l5 5L20 6.5' : 'M6 6l12 12M18 6L6 18'} stroke="#fff" strokeWidth={3.4} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
  </div>
);
const glass: React.CSSProperties = { background: 'rgba(12,20,40,.52)', backdropFilter: 'blur(22px) saturate(1.4)', WebkitBackdropFilter: 'blur(22px) saturate(1.4)',
  border: '1.5px solid rgba(255,255,255,.26)', boxShadow: '0 24px 60px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.25)' };
const PhoneIcon: React.FC<{ s?: number; c?: string }> = ({ s = 46, c = '#fff' }) => (
  <svg width={s} height={s} viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.6 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.6 3.6a1 1 0 01-.25 1z" fill={c} /></svg>
);

// glass chip that slides in already moving, blur clearing; optional black redaction bar wiping across it
const Tag: React.FC<{ t: number; at: number; x: number; y: number; text: string; ok: boolean; redact?: number; size?: number }> = ({ t, at, x, y, text, ok, redact = 0, size = 46 }) => {
  const u = eoX(ramp(t, at, at + .35)); if (t < at) return null;
  return (
    <div style={{ position: 'absolute', left: x, top: y, transform: `translateX(${-120 * (1 - u)}px) scale(${.9 + .1 * u})`, transformOrigin: 'left center', opacity: clamp(u * 2.5),
      filter: u < .98 ? `blur(${(1 - u) * 14}px)` : undefined, ...glass, borderRadius: 999, padding: '14px 34px 14px 14px', display: 'flex', alignItems: 'center', gap: 20, overflow: 'hidden' }}>
      <Tick ok={ok} size={size * 1.3} />
      <span style={{ fontFamily: F, fontWeight: 800, fontSize: size, color: '#fff', letterSpacing: '-0.01em', whiteSpace: 'nowrap' }}>{text}</span>
      {redact > 0 && <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${redact * 100}%`, background: '#050505' }} />}
    </div>
  );
};
const Stamp: React.FC<{ t: number; at: number; x: number; y: number; text: string; col: string; fg?: string; rot?: number; size?: number; box?: boolean }> =
  ({ t, at, x, y, text, col, fg, rot = -8, size = 100, box = false }) => {
    if (t < at) return null; const u = ramp(t, at, at + .16), sc = 2.4 - 1.4 * eIn(u) - 0.06 * Math.sin(ramp(t, at + .16, at + .4) * Math.PI);
    return (
      <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${sc})`, opacity: clamp(u * 3), whiteSpace: 'nowrap',
        fontFamily: F, fontWeight: 900, fontSize: size, letterSpacing: '0.05em', color: fg ?? col, padding: '6px 34px', borderRadius: 18,
        border: box ? undefined : `9px solid ${col}`, background: box ? col : 'rgba(0,0,0,.25)', boxShadow: '0 20px 60px rgba(0,0,0,.5)' }}>{text}</div>
    );
  };

// ---------------------------------------------------------------- captions: word-by-word reveal (word times from the Reel 3 cut) + keyword in a wiping pill
type Wd = [string, number];
type Grp = { t0: number; t1: number; pre?: Wd[]; key: string; kt: number; post?: Wd[]; col: 'y' | 'r' | 'g' | 'w'; y?: number };
const AN = 1660, TH = 1480;
const G: Grp[] = [
  { t0: 0.0, t1: 1.55, pre: [['Property', 0.08], ['koneppudu', 0.49], ['ee', 1.01]], key: 'okka rule', kt: 1.14, col: 'y', y: TH },
  { t0: 1.57, t1: 2.21, key: 'gurtu', kt: 1.57, post: [['pettukondi', 1.81]], col: 'y' },
  { t0: 2.23, t1: 3.20, pre: [['chaala', 2.23], ['chaala', 2.607]], key: 'dabbulu', kt: 2.877, col: 'g' },
  { t0: 3.217, t1: 4.30, key: 'time', kt: 3.217, post: [['save', 3.497], ['avutaayi', 3.867]], col: 'g' },
  { t0: 4.39, t1: 5.06, key: 'Manchi', kt: 4.393, post: [['property', 4.683]], col: 'y' },
  { t0: 5.08, t1: 6.18, key: 'fast', kt: 5.083, post: [['gaa', 5.323], ['kaavaali', 5.503], ['ante,', 5.903]], col: 'y' },
  { t0: 6.20, t1: 7.00, key: 'cheap', kt: 6.203, post: [['gaa', 6.423], ['dorakadu', 6.643]], col: 'r' },
  { t0: 7.02, t1: 7.86, key: 'time', kt: 7.023, post: [['padutundi,', 7.443]], col: 'r' },
  { t0: 7.88, t1: 9.00, key: 'price', kt: 7.883, post: [['ekkuva', 8.363], ['untundi', 8.523]], col: 'r' },
  { t0: 9.09, t1: 10.48, key: 'Cheap', kt: 9.093, post: [['gaa,', 9.283], ['fast', 9.463], ['gaa', 9.743], ['kaavaali', 9.903], ['ante,', 10.283]], col: 'y' },
  { t0: 10.50, t1: 11.08, key: 'manchidi', kt: 10.503, post: [['dorakadu', 10.903]], col: 'r' },
  { t0: 11.10, t1: 12.25, key: 'compromise', kt: 11.303, post: [['tappadu', 11.923]], col: 'r', y: TH },
  { t0: 12.33, t1: 13.98, pre: [['Moodu', 12.327], ['oke', 12.617], ['saari', 12.857], ['evaru', 13.097]], key: 'ivvaleru', kt: 13.437, col: 'r' },
  { t0: 14.04, t1: 15.43, pre: [['Mee', 14.04]], key: 'priority', kt: 14.15, post: [['enti', 14.65], ['anedi', 14.99], ['munde', 15.17]], col: 'y' },
  { t0: 15.45, t1: 16.15, key: 'decide', kt: 15.45, post: [['cheyyandi', 15.81]], col: 'g' },
  { t0: 16.22, t1: 17.93, pre: [['Mee', 16.227]], key: 'budget', kt: 16.357, post: [['mee', 16.837], ['priority', 17.037], ['comment', 17.457], ['lo', 17.897], ['cheppandi', 17.937]], col: 'y', y: 1560 },
  { t0: 18.39, t1: 19.90, pre: [['Mee', 18.397], ['kosam', 18.697]], key: 'best', kt: 18.937, post: [['properties', 19.297]], col: 'y' },
  { t0: 19.92, t1: 21.18, key: 'shortlist', kt: 19.917, post: [['chesi', 20.397], ['pampistaam', 20.617]], col: 'g' },
];

const PILL = { y: [C.yellow, C.ink], r: [C.red, '#fff'], g: [C.green, '#fff'], w: ['#fff', C.blue] } as const;
const SH = '0 4px 18px rgba(0,0,0,.65), 0 2px 3px rgba(0,0,0,.6)';
const Words: React.FC<{ t: number; ws: Wd[]; t0: number }> = ({ t, ws, t0 }) => (
  <div style={{ display: 'flex', gap: 14, justifyContent: 'center', flexWrap: 'wrap' }}>
    {ws.map(([w, at], i) => { const a = Math.max(at, t0) - .04, u = eoX(ramp(t, a, a + .22)); return (
      <span key={i} style={{ fontFamily: F, fontWeight: 800, fontSize: 52, color: '#fff', textShadow: SH, opacity: clamp(u * 2), display: 'inline-block',
        transform: `translateY(${26 * (1 - u)}px)`, filter: u < .97 ? `blur(${(1 - u) * 8}px)` : undefined }}>{w}</span>); })}
  </div>
);
const Captions: React.FC<{ t: number }> = ({ t }) => {
  const g = G.find((x) => t >= x.t0 && t < x.t1); if (!g) return null;
  const out = eIn(ramp(t, g.t1 - 3 / FPS, g.t1));
  const wipe = eoX(ramp(t, g.kt - .03, g.kt + .2)), rise = eoX(ramp(t, g.kt, g.kt + .3)), punch = 1 + .14 * (1 - eoX(ramp(t, g.kt + .06, g.kt + .4)));
  const [bg, fg] = PILL[g.col], big = g.key.length > 12 ? 92 : g.key.length > 8 ? 112 : 136;
  return (
    <div style={{ position: 'absolute', left: 50, right: 110, top: (g.y ?? AN) - 190, height: 380, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
      gap: 10, opacity: 1 - out, transform: `translateY(${-30 * out}px) scale(${1 - .06 * out})`, filter: out > 0 ? `blur(${out * 10}px)` : undefined }}>
      {g.pre && <Words t={t} ws={g.pre} t0={g.t0} />}
      <div style={{ position: 'relative', transform: `rotate(-2deg) scale(${punch})`, opacity: t >= g.kt - .03 ? 1 : 0 }}>
        <div style={{ position: 'absolute', inset: '6px -26px', borderRadius: 22, background: bg, clipPath: `inset(0 ${(1 - wipe) * 100}% 0 0 round 22px)`,
          boxShadow: '0 16px 40px rgba(0,0,0,.45)' }} />
        <div style={{ position: 'relative', overflow: 'hidden', padding: '0 4px' }}>
          <div style={{ fontFamily: F, fontWeight: 900, fontSize: big, lineHeight: 1.12, letterSpacing: '-0.035em', color: fg, whiteSpace: 'nowrap',
            transform: `translateY(${70 * (1 - rise)}%)` }}>{g.key}</div>
        </div>
      </div>
      {g.post && <Words t={t} ws={g.post} t0={g.t0} />}
    </div>
  );
};

// ---------------------------------------------------------------- the through-line device: the GOOD / FAST / CHEAP triangle
type Corner = { lit: number; x: number; no: number };    // lit 0..1, x = crossed out 0..1, no = greyed 0..1
const ICON = {
  good: 'M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6h-6v6H4a1 1 0 01-1-1z',
  fast: 'M13 2L4 14h7l-1 8 9-12h-7z',
  cheap: 'M7 4h10M7 8h10M7 4c4 0 6 2 6 4s-2 4-6 4l7 8',
};
const TriCorner: React.FC<{ x: number; y: number; s: number; label: string; icon: keyof typeof ICON; c: Corner; pop: number }> = ({ x, y, s, label, icon, c, pop }) => {
  if (pop <= 0) return null;
  const R = 74 * s, lit = c.lit * (1 - c.no);
  return (
    <div style={{ position: 'absolute', left: x - R, top: y - R, width: 2 * R, height: 2 * R, transform: `scale(${back(pop)})`, opacity: clamp(pop * 3) * (1 - .55 * c.no) }}>
      <div style={{ position: 'absolute', inset: 0, borderRadius: '50%', ...glass,
        background: lit > 0 ? `linear-gradient(145deg, rgba(42,128,255,${.35 + .65 * lit}), rgba(0,71,171,${.35 + .65 * lit}))` : 'rgba(12,20,40,.55)',
        boxShadow: lit > 0 ? `0 0 ${60 * lit * s}px rgba(42,128,255,${.8 * lit}), inset 0 1px 0 rgba(255,255,255,.35)` : glass.boxShadow,
        border: `${3 * s}px solid rgba(255,255,255,${.3 + .6 * lit})`, filter: c.no > 0 ? `grayscale(${c.no})` : undefined }} />
      <svg width={R} height={R} viewBox="0 0 24 24" style={{ position: 'absolute', left: R / 2, top: R / 2 - 14 * s }}>
        <path d={ICON[icon]} stroke="#fff" strokeWidth={2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
      <div style={{ position: 'absolute', left: -60 * s, right: -60 * s, top: 2 * R + 10 * s, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: Math.max(26, 34 * s),
        letterSpacing: '.12em', color: '#fff', textShadow: SH }}>{label}</div>
      {c.x > 0 && <svg width={2 * R} height={2 * R} viewBox="0 0 100 100" style={{ position: 'absolute', inset: 0 }}>
        <path d="M22 22L78 78" stroke={C.red} strokeWidth={10} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(ramp(c.x, 0, .5))} />
        <path d="M78 22L22 78" stroke={C.red} strokeWidth={10} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(ramp(c.x, .5, 1))} /></svg>}
    </div>
  );
};
// cx, cy = centroid; s = scale (1 = 600 px wide). draw 0..1 draws the edges; pops = when each corner appears; shatter 0..1 blows it apart
const Tri: React.FC<{ t: number; cx: number; cy: number; s: number; draw: number; pops: [number, number, number]; g: Corner; f: Corner; c: Corner; shatter?: number; edgeLit?: number }> =
  ({ t, cx, cy, s, draw, pops, g, f, c, shatter = 0, edgeLit = 0 }) => {
    const r = 300 * s, P = [[cx, cy - r], [cx - r * .866, cy + r * .5], [cx + r * .866, cy + r * .5]];
    const sh = eoX(shatter), fly = (i: number) => ({ dx: [0, -1, 1][i] * 420 * sh + (i === 0 ? 0 : 0), dy: [-1, .6, .6][i] * 420 * sh, rot: [-25, 40, -40][i] * sh });
    const pu = pops.map((p) => ramp(t, p, p + .3));
    const edges = [[0, 1], [1, 2], [2, 0]];
    return (
      <>
        <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: 1 - sh }}>
          {edges.map(([a, b], i) => { const u = clamp(draw * 3 - i); if (u <= 0) return null;
            const x2 = P[a][0] + (P[b][0] - P[a][0]) * u, y2 = P[a][1] + (P[b][1] - P[a][1]) * u;
            return <g key={i}><line x1={P[a][0]} y1={P[a][1]} x2={x2} y2={y2} stroke={edgeLit ? C.sky : '#fff'} strokeOpacity={.35 + .4 * edgeLit} strokeWidth={14 * s} strokeLinecap="round" />
              <line x1={P[a][0]} y1={P[a][1]} x2={x2} y2={y2} stroke="#fff" strokeWidth={5 * s} strokeLinecap="round" /></g>; })}
        </svg>
        {[['GOOD', 'good', g], ['FAST', 'fast', f], ['CHEAP', 'cheap', c]].map(([lab, ic, st], i) => { const fl = fly(i); return (
          <div key={i} style={{ position: 'absolute', inset: 0, transform: `translate(${fl.dx}px,${fl.dy}px) rotate(${fl.rot}deg)`, transformOrigin: `${P[i][0]}px ${P[i][1]}px`,
            opacity: 1 - ramp(sh, .6, 1), filter: sh > .05 && sh < .9 ? `blur(${10 * Math.sin(Math.PI * sh)}px)` : undefined }}>
            <TriCorner x={P[i][0]} y={P[i][1]} s={s} label={lab as string} icon={ic as keyof typeof ICON} c={st as Corner} pop={pu[i]} /></div>); })}
      </>
    );
  };
const off: Corner = { lit: 0, x: 0, no: 0 };
const on = (t: number, at: number): Corner => ({ lit: eoX(ramp(t, at, at + .25)), x: 0, no: 0 });
const cross = (t: number, at: number): Corner => ({ lit: 0, x: ramp(t, at, at + .3), no: ramp(t, at, at + .2) });
// small glass plate carrying the triangle over footage (top of frame)
const HUD: React.FC<{ t: number; t0: number; children: React.ReactNode }> = ({ t, t0, children }) => {
  const u = eoX(ramp(t, t0, t0 + .3));
  return <AbsoluteFill style={{ transform: `translateY(${-160 * (1 - u)}px)`, opacity: clamp(u * 2) }}>
    <div style={{ position: 'absolute', left: 190, right: 190, top: 100, height: 640, borderRadius: 52, ...glass, background: 'rgba(6,14,34,.5)' }} />{children}</AbsoluteFill>;
};

// ---------------------------------------------------------------- talking head: max 3 appearances (hook, compromise, CTA); punched in on the face (crops the CCTV dome)
const Talk: React.FC<{ t: number; src: string; from: number; t0: number; t1: number; skip?: number; z0?: number; z1?: number; gray?: number }> = ({ t, src, from, t0, t1, skip = 0, z0 = 1.38, z1 = 1.46, gray = 0 }) => (
  <AbsoluteFill style={{ transform: `scale(${lerp(z0, z1, ramp(t, t0, t1))})`, transformOrigin: '52% 50%', filter: `grayscale(${gray}) contrast(${1.04 + .1 * gray})` }}>
    <Vid src={src} from={from} dur={t1 - from + .2} skip={skip} />
  </AbsoluteFill>
);
const Hook: React.FC<{ t: number }> = ({ t }) => {
  const chip = ramp(t, 1.34, 1.6);
  return (
    <AbsoluteFill>
      <Talk t={t} src="clips/th_S1a.mp4" from={0} t0={0} t1={1.57} z0={1.3} z1={1.42} />
      {t >= 1.34 && <div style={{ position: 'absolute', left: 540, top: 430, transform: `translate(-50%,-50%) scale(${back(chip)}) rotate(-4deg)`, opacity: clamp(chip * 3), display: 'flex', alignItems: 'center', gap: 22,
        padding: '18px 40px 18px 18px', borderRadius: 999, background: C.yellow, boxShadow: '0 24px 60px rgba(0,0,0,.45)' }}>
        <div style={{ width: 96, height: 96, borderRadius: '50%', background: C.ink, color: C.yellow, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F, fontWeight: 900, fontSize: 60 }}>1</div>
        <span style={{ fontFamily: F, fontWeight: 900, fontSize: 72, color: C.ink, letterSpacing: '-0.02em' }}>RULE</span>
      </div>}
    </AbsoluteFill>
  );
};
const Compromise: React.FC<{ t: number }> = ({ t }) => {
  const crack = eoX(ramp(t, 11.303, 11.5)), sh = t > 11.3 && t < 11.5 ? Math.sin(t * 140) * 12 * (1 - ramp(t, 11.3, 11.5)) : 0;
  return (
    <AbsoluteFill style={{ transform: `translate(${sh}px,${sh * .5}px)` }}>
      <Talk t={t} src="clips/th_S3.mp4" from={11.1} t0={11.1} t1={12.27} skip={2.07} z0={1.55} z1={1.62} gray={ramp(t, 11.3, 11.36)} />
      {crack > 0 && <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
        <path d="M-20 560 L180 620 L260 540 L420 700 L520 640 L640 760 L760 690 L900 800 L1100 760" stroke="#fff" strokeWidth={6} fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - crack} opacity={.9} />
        <path d="M420 700 L380 860 L440 960 M760 690 L800 560 L880 500" stroke="#fff" strokeWidth={4} fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - crack} opacity={.75} />
      </svg>}
      <AbsoluteFill style={{ background: 'radial-gradient(75% 55% at 50% 45%, transparent 40%, rgba(80,0,0,.55))', opacity: crack }} />
    </AbsoluteFill>
  );
};
const CTA: React.FC<{ t: number }> = ({ t }) => {
  const a = eoX(ramp(t, 16.36, 16.6)), full = 'Budget: ₹ ___  ·  Priority: Good + Fast', n = Math.floor(full.length * ramp(t, 16.5, 17.35)), posted = t >= 17.6;
  return (
    <AbsoluteFill>
      <Talk t={t} src="clips/th_S5.mp4" from={16.17} t0={16.17} t1={17.93} z0={1.36} z1={1.44} />
      {a > 0 && <div style={{ position: 'absolute', left: 60, right: 60, top: 1150, borderRadius: 40, background: 'rgba(255,255,255,.97)', padding: '26px 30px', transform: `translateY(${200 * (1 - a)}px)`,
        opacity: clamp(a * 2), boxShadow: '0 24px 60px rgba(0,0,0,.45)', display: 'flex', alignItems: 'center', gap: 20 }}>
        <div style={{ width: 76, height: 76, borderRadius: '50%', background: `linear-gradient(135deg, ${C.sky}, ${C.blue})`, flex: 'none' }} />
        <div style={{ flex: 1, fontFamily: F, fontWeight: 700, fontSize: 29, color: C.ink, whiteSpace: 'nowrap', overflow: 'hidden' }}>{full.slice(0, n)}{!posted && Math.floor(t * 6) % 2 ? '|' : ''}</div>
        <div style={{ padding: '14px 26px', borderRadius: 999, background: posted ? C.green : C.blue, fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff', transform: `scale(${1 + .2 * Math.sin(Math.PI * ramp(t, 17.6, 17.8))})` }}>{posted ? 'Posted ✓' : 'Post'}</div>
      </div>}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- the explainer board (V2, user: "less hurry, explain the concept"):
// ONE steady layout for the whole explanation. Background clips keep running (dimmed); the triangle never moves; the two chosen corners
// light with the edge between them, the third dims and shows its consequence; a 3-row summary builds underneath as he speaks.
const BGS: [number, number, string | null, number][] = [   // old-time span, clip, playback rate
  [1.57, 2.23, null, 1], [2.23, 3.217, 'px_money', 1], [3.217, 4.393, 'px_clock', 1], [4.393, 5.083, 'sage_villa', 1], [5.083, 6.203, 'sage_row', 1.2],
  [6.203, 7.02, 'px_money', 1], [7.02, 9.093, 'px_crane', 1], [9.093, 10.503, 'px_tower', 1], [10.503, 11.10, 'px_crack', 1],
  [12.27, 14.0, null, 1], [14.0, 16.17, 'sage_pool', 1],
];
const Backdrop: React.FC<{ t: number }> = ({ t }) => {
  const b = BGS.find(([a, z]) => t >= a && t < z); if (!b || !b[2]) return null;
  const [a, z, src, rate] = b, u = ramp(t, a, z);
  return (
    <AbsoluteFill style={{ opacity: ramp(t, a, a + .3), filter: 'brightness(.5) saturate(1.15) blur(2px)', transform: `scale(${1.08 + .05 * u})` }}>
      <Vid src={`clips/${src}.mp4`} from={a} dur={z - a} rate={rate} />
    </AbsoluteFill>
  );
};
type Pt = { lit: number; dim: number; x: number };
const CornerV2: React.FC<{ x: number; y: number; label: string; icon: keyof typeof ICON; p: Pt; T: number; i: number }> = ({ x, y, label, icon, p, T, i }) => {
  const R = 78, breathe = 1 + .015 * Math.sin(T * 2.2 + i * 2.1), lit = p.lit * (1 - p.dim);
  return (
    <div style={{ position: 'absolute', left: x - R, top: y - R, width: 2 * R, height: 2 * R, transform: `scale(${breathe * (1 + .08 * lit)})`, opacity: 1 - .55 * p.dim }}>
      <div style={{ position: 'absolute', inset: 0, borderRadius: '50%',
        background: `radial-gradient(circle at 35% 30%, rgba(90,160,255,${.25 + .75 * lit}), rgba(0,71,171,${.35 + .65 * lit}))`,
        border: `3px solid rgba(255,255,255,${.35 + .6 * lit})`, boxShadow: `0 0 ${10 + 60 * lit}px rgba(42,128,255,${.25 + .6 * lit})`, filter: `grayscale(${p.dim})` }} />
      <svg width={R} height={R} viewBox="0 0 24 24" style={{ position: 'absolute', left: R / 2, top: R / 2 }}>
        <path d={ICON[icon]} stroke="#fff" strokeWidth={2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
      <div style={{ position: 'absolute', left: -80, right: -80, top: 2 * R + 14, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: 34, letterSpacing: '.14em', color: '#fff', textShadow: SH }}>{label}</div>
      {p.x > 0 && <svg width={2 * R} height={2 * R} viewBox="0 0 100 100" style={{ position: 'absolute', inset: 0 }}>
        <path d="M26 26L74 74M74 26L26 74" stroke={C.red} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(p.x)} /></svg>}
    </div>
  );
};
// state of the triangle at old time t: lit / dimmed / crossed per corner, which edge glows, the consequence badge on the dimmed corner
const triState = (t: number) => {
  const z: Pt = { lit: 0, dim: 0, x: 0 };
  let g = { ...z }, f = { ...z }, c = { ...z }, edge: [number, number] | null = null, badge: [number, string, string] | null = null, all = 0, ring = 0;
  const L = (a: number) => eoX(ramp(t, a, a + .35)), D = (a: number) => eio(ramp(t, a, a + .45));
  if (t >= 4.393 && t < 9.093) {                                  // take 2: good + fast -> not cheap (price up)
    g.lit = L(4.393); f.lit = L(5.083); edge = f.lit > .5 ? [0, 1] : null; c.dim = D(6.643);
    if (t >= 6.643) badge = [2, '₹ ↑  costly', C.red];
  } else if (t >= 9.093 && t < 12.27) {                          // take 3: cheap + fast -> not good
    c.lit = L(9.093); f.lit = L(9.463); edge = f.lit > .5 ? [1, 2] : null; g.dim = D(10.503); g.x = ramp(t, 10.6, 10.9);
    if (t >= 10.503) badge = [0, 'quality ✕', C.red];
  } else if (t >= 12.27 && t < 14.0) {                           // take 4a: all three at once -> nobody can
    g.lit = L(12.617); f.lit = L(12.857); c.lit = L(13.097); all = ramp(t, 13.1, 13.3); ring = ramp(t, 13.437, 13.8);
  } else if (t >= 14.0 && t < 16.17) {                           // take 4b: decide your two
    g.lit = L(15.45); f.lit = L(15.62); edge = f.lit > .5 ? [0, 1] : null; c.dim = D(15.75);
  }
  return { g, f, c, edge, badge, all, ring };
};
const TriV2: React.FC<{ t: number; T: number }> = ({ t, T }) => {
  const cx = 540, cy = 770, r = 290, P = [[cx, cy - r], [cx - r * .866, cy + r * .5], [cx + r * .866, cy + r * .5]];
  const st = triState(t), draw = eio(ramp(t, 1.6, 2.2)), pops = [1.75, 1.95, 2.15].map((p) => ramp(t, p, p + .4));
  const edges: [number, number][] = [[0, 1], [1, 2], [2, 0]];
  return (
    <>
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
        {edges.map(([a, b], i) => {
          const u = clamp(draw * 3 - i); if (u <= 0) return null;
          const on = (st.edge && ((st.edge[0] === a && st.edge[1] === b) || (st.edge[0] === b && st.edge[1] === a))) || st.all > 0;
          const x2 = P[a][0] + (P[b][0] - P[a][0]) * u, y2 = P[a][1] + (P[b][1] - P[a][1]) * u;
          return <g key={i}>
            <line x1={P[a][0]} y1={P[a][1]} x2={x2} y2={y2} stroke={on ? C.sky : '#fff'} strokeOpacity={on ? .55 : .12} strokeWidth={on ? 26 : 14} strokeLinecap="round" />
            <line x1={P[a][0]} y1={P[a][1]} x2={x2} y2={y2} stroke="#fff" strokeOpacity={on ? 1 : .55} strokeWidth={on ? 7 : 4} strokeLinecap="round" /></g>;
        })}
        {st.ring > 0 && <circle cx={cx} cy={cy + 20} r={r + 130} fill="none" stroke={C.red} strokeWidth={10} pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(st.ring)} opacity={.9} />}
        {st.ring > 0 && <line x1={cx - r - 40} y1={cy + r + 60} x2={cx + r + 40} y2={cy - r - 20} stroke={C.red} strokeWidth={10} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(ramp(st.ring, .4, 1))} opacity={.9} />}
      </svg>
      {[['GOOD', 'good', st.g], ['FAST', 'fast', st.f], ['CHEAP', 'cheap', st.c]].map(([lab, ic, p], i) => pops[i] > 0 && (
        <div key={i} style={{ position: 'absolute', inset: 0, opacity: clamp(pops[i] * 2.5), transform: `scale(${.9 + .1 * eoX(pops[i])})`, transformOrigin: `${P[i][0]}px ${P[i][1]}px` }}>
          <CornerV2 x={P[i][0]} y={P[i][1]} label={lab as string} icon={ic as keyof typeof ICON} p={p as Pt} T={T} i={i} /></div>))}
      {st.badge && (() => { const [k, txt, col] = st.badge!; const u = eoX(ramp(t, k === 2 ? 6.643 : 10.503, (k === 2 ? 6.643 : 10.503) + .4));
        const bx = P[k][0] + (k === 0 ? 215 : 0), by = P[k][1] + (k === 0 ? 0 : -150);
        return <div style={{ position: 'absolute', left: bx, top: by, transform: `translate(-50%,-50%) scale(${.85 + .15 * u})`, opacity: u, padding: '10px 24px', borderRadius: 999,
          background: col, fontFamily: F, fontWeight: 800, fontSize: 32, color: '#fff', whiteSpace: 'nowrap', boxShadow: '0 12px 30px rgba(0,0,0,.4)' }}>{txt}</div>; })()}
    </>
  );
};
// the summary that builds as he speaks: three "pick 2" outcomes
const ROWS: [number, string, string, string, string][] = [
  [6.643, 'GOOD', 'FAST', 'Not cheap · price ↑', C.red],
  [7.443, 'GOOD', 'CHEAP', 'Takes time', '#F59E0B'],
  [10.503, 'CHEAP', 'FAST', 'Not good · compromise', C.red],
];
const Rows: React.FC<{ t: number }> = ({ t }) => {
  const out = ramp(t, 14.0, 14.4); if (out >= 1 || t < 6.6) return null;
  const cur = ROWS.reduce((k, r, i) => (t >= r[0] ? i : k), -1);
  return (
    <div style={{ position: 'absolute', left: 40, right: 40, top: 1130, display: 'flex', flexDirection: 'column', gap: 16, opacity: 1 - out }}>
      {ROWS.map(([at, a, b, res, col], i) => { if (t < at) return null; const u = eoX(ramp(t, at, at + .45)), focus = i === cur && t < 12.27 ? 1 : .55;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: '14px 20px', borderRadius: 24, ...glass, background: 'rgba(6,14,34,.62)',
            opacity: u * focus, transform: `translateY(${30 * (1 - u)}px)` }}>
            {[a, b].map((x, j) => <React.Fragment key={j}>{j === 1 && <span style={{ fontFamily: F, fontWeight: 800, fontSize: 34, color: 'rgba(255,255,255,.7)' }}>+</span>}
              <span style={{ padding: '6px 16px', borderRadius: 12, background: C.blue, fontFamily: F, fontWeight: 800, fontSize: 34, letterSpacing: '.06em', color: '#fff' }}>{x}</span></React.Fragment>)}
            <span style={{ fontFamily: F, fontWeight: 800, fontSize: 34, color: 'rgba(255,255,255,.7)', margin: '0 4px' }}>→</span>
            <span style={{ fontFamily: F, fontWeight: 800, fontSize: 38, color: col, whiteSpace: 'nowrap' }}>{res}</span>
          </div>);
      })}
    </div>
  );
};
const Intro: React.FC<{ t: number }> = ({ t }) => {   // "it saves money and time" (take 1, before the rows)
  if (t < 2.85 || t > 4.45) return null; const out = ramp(t, 4.2, 4.45);
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1170, display: 'flex', justifyContent: 'center', gap: 24, opacity: 1 - out }}>
      {[['₹', 'Saves money', 2.877], ['⏱', 'Saves time', 3.497]].map(([ic, lab, at]) => { const u = eoX(ramp(t, at as number, (at as number) + .4)); if (t < (at as number)) return null;
        return <div key={lab as string} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: '14px 28px 14px 14px', borderRadius: 999, ...glass, background: 'rgba(8,24,16,.6)',
          opacity: u, transform: `translateY(${30 * (1 - u)}px)` }}>
          <div style={{ width: 64, height: 64, borderRadius: '50%', background: C.green, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 36, color: '#fff' }}>{ic}</div>
          <span style={{ fontFamily: F, fontWeight: 800, fontSize: 40, color: '#fff' }}>{lab}</span></div>; })}
    </div>
  );
};
const Title: React.FC<{ t: number }> = ({ t }) => {
  const txt = t < 4.39 ? 'THE PROPERTY RULE' : t < 12.27 ? 'PICK ANY 2' : t < 14.0 ? (t >= 13.437 ? 'ALL 3?  NOT POSSIBLE' : 'ALL 3 AT ONCE?') : 'YOUR PRIORITY?';
  const red = t >= 13.437 && t < 14.0, a = t < 4.39 ? 1.6 : t < 12.27 ? 4.39 : t < 14.0 ? (t >= 13.437 ? 13.437 : 12.27) : 14.0;
  const u = eoX(ramp(t, a, a + .4));
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 250, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: 52, letterSpacing: '.18em',
    color: red ? C.red : '#fff', opacity: u, transform: `translateY(${-20 * (1 - u)}px)`, textShadow: SH }}>{txt}</div>;
};
const Board: React.FC<{ t: number; T: number }> = ({ t, T }) => {
  const pick = eoX(ramp(t, 15.85, 16.2));
  return (
    <AbsoluteFill>
      <Stage t={T} />
      <Backdrop t={t} />
      <AbsoluteFill style={{ background: 'radial-gradient(70% 45% at 50% 42%, rgba(10,33,96,.55), rgba(4,11,34,.2) 70%)' }} />
      <AbsoluteFill style={{ perspective: 1800 }}>
        <AbsoluteFill style={{ transform: `translateY(${-12 * Math.sin(T * .45)}px) rotateX(${2.2 * Math.sin(T * .35)}deg) rotateY(${2.6 * Math.sin(T * .27 + 1)}deg) scale(${1 + .012 * Math.sin(T * .3)})`,
          filter: 'drop-shadow(0 30px 40px rgba(0,0,0,.35))' }}>
          <Title t={t} />
          <TriV2 t={t} T={T} />
          <Intro t={t} />
          <Rows t={t} />
        </AbsoluteFill>
      </AbsoluteFill>
      {pick > 0 && t < 16.17 && <div style={{ position: 'absolute', left: 540, top: 1200, transform: `translate(-50%,-50%) scale(${.85 + .15 * pick})`, opacity: pick, padding: '18px 44px', borderRadius: 999,
        background: C.green, fontFamily: F, fontWeight: 900, fontSize: 48, color: '#fff', whiteSpace: 'nowrap', boxShadow: '0 20px 50px rgba(34,197,94,.45)' }}>✓ Your pick: Good + Fast</div>}
    </AbsoluteFill>
  );
};
// S5b: best properties, shortlisted and sent (calmer)
const Shortlist: React.FC<{ t: number }> = ({ t }) => {
  const cards: [string, string, number][] = [['clips/sage_villa.mp4', 'Villa', -1], ['clips/sage_pool.mp4', 'Pool & clubhouse', 0], ['clips/sage_row.mp4', 'Gated community', 1]];
  const msg = eoX(ramp(t, 20.62, 21.0));
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 250, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: 52, letterSpacing: '.18em', color: '#fff',
        opacity: eoX(ramp(t, 17.93, 18.3)), textShadow: SH }}>YOUR SHORTLIST</div>
      <AbsoluteFill style={{ perspective: 1600 }}>
        {cards.map(([src, lab, k], i) => {
          const u = eoX(ramp(t, 17.93 + i * .15, 18.4 + i * .15)), st = eoX(ramp(t, 19.92 + i * .2, 20.25 + i * .2)), fan = eio(ramp(t, 18.5, 19.2));
          const x = 540 + k * 300 * fan, y = 860 - msg * 110 + (k === 0 ? -30 : 20) * fan, rot = k * 8 * fan;
          return (
            <div key={src} style={{ position: 'absolute', left: x - 200, top: y - 300, width: 400, height: 600, borderRadius: 34, overflow: 'hidden', zIndex: k === 0 ? 3 : 1,
              transform: `translateY(${160 * (1 - u)}px) rotate(${rot}deg) scale(${(k === 0 ? 1.05 : .92)})`, opacity: u, boxShadow: '0 40px 90px rgba(0,0,0,.55)', border: '4px solid rgba(255,255,255,.85)' }}>
              <Vid src={src} from={17.93} dur={3.3} />
              <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, padding: '60px 20px 18px', background: 'linear-gradient(transparent, rgba(0,0,0,.7))', fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff' }}>{lab}</div>
              {st > 0 && <div style={{ position: 'absolute', left: 16, top: 16, display: 'flex', alignItems: 'center', gap: 10, padding: '8px 18px 8px 8px', borderRadius: 999, background: C.green,
                opacity: st, transform: `scale(${.85 + .15 * st})`, transformOrigin: 'left' }}><Tick ok size={38} /><span style={{ fontFamily: F, fontWeight: 800, fontSize: 24, color: '#fff' }}>SHORTLISTED</span></div>}
            </div>
          );
        })}
      </AbsoluteFill>
      {msg > 0 && <div style={{ position: 'absolute', right: 60, top: 1150, maxWidth: 700, transform: `translateY(${60 * (1 - msg)}px)`, opacity: msg, padding: '22px 30px', borderRadius: '30px 30px 6px 30px',
        background: '#DCF8C6', boxShadow: '0 20px 50px rgba(0,0,0,.4)', fontFamily: F }}>
        <div style={{ fontWeight: 800, fontSize: 36, color: C.ink }}>Your shortlist is ready 🏡</div>
        <div style={{ fontWeight: 600, fontSize: 24, color: '#53BDEB', textAlign: 'right', marginTop: 6 }}>BRIDL360 · ✓✓</div>
      </div>}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- shot list (old timeline): talking head only 3 times; the board is ONE shot
type Enter = 'cut' | 'L' | 'U' | 'D' | 'Z' | 'flash' | 'glitch';
type Shot = { t0: number; t1: number; enter: Enter; node: (t: number, T: number) => React.ReactNode };
const SHOTS: Shot[] = [
  { t0: 0.00, t1: 1.57, enter: 'cut', node: (t) => <Hook t={t} /> },
  { t0: 1.57, t1: 11.10, enter: 'Z', node: (t, T) => <Board t={t} T={T} /> },
  { t0: 11.10, t1: 12.27, enter: 'cut', node: (t) => <Compromise t={t} /> },
  { t0: 12.27, t1: 16.17, enter: 'cut', node: (t, T) => <Board t={t} T={T} /> },
  { t0: 16.17, t1: 17.93, enter: 'cut', node: (t) => <CTA t={t} /> },
  { t0: 17.93, t1: 21.20, enter: 'U', node: (t) => <Shortlist t={t} /> },
  { t0: 21.20, t1: 24.0, enter: 'Z', node: () => <Vid src="clips/bridl_end.mp4" from={21.2} dur={2.85} /> },
];

// entry: a short, soft settle (12 frames); exit: a gentle 4-frame lean into the next shot. Shot times converted to the held timeline.
const motion = (T: number, i: number) => {
  const s = SHOTS[i], nx = SHOTS[i + 1], a = toNew(s.t0), z = toNew(s.t1);
  let tx = 0, ty = 0, sc = 1, bx = 0, by = 0, iso = 0;
  const p = 1 - eoX(ramp(T, a, a + 12 / FPS));
  if (s.enter === 'L') { tx = W * .15 * p; bx = 30 * p; }
  if (s.enter === 'U') { ty = H * .1 * p; by = 30 * p; }
  if (s.enter === 'Z') { sc = 1 + .1 * p; iso = 8 * p; }
  if (nx && nx.enter !== 'cut') { const q = eIn(ramp(T, z - 4 / FPS, z)); sc *= 1 + .06 * q; iso += 6 * q; }
  return { tx, ty, sc, bx, by, iso };
};

export const Reel: React.FC = () => {
  const T = useCurrentFrame() / FPS, t = toOld(T);
  const i = Math.max(0, SHOTS.findIndex((s) => t >= s.t0 && t < s.t1) === -1 ? SHOTS.length - 1 : SHOTS.findIndex((s) => t >= s.t0 && t < s.t1));
  const m = motion(T, i), dir = m.bx > .3 || m.by > .3;
  const filt = [dir ? 'url(#mb)' : '', m.iso > .3 ? `blur(${m.iso.toFixed(1)}px)` : ''].join(' ').trim();
  const endCard = t >= 21.2;
  return (
    <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
      <svg width={0} height={0} style={{ position: 'absolute' }}><defs><filter id="mb" x="-5%" y="-5%" width="110%" height="110%">
        <feGaussianBlur stdDeviation={`${m.bx.toFixed(1)} ${m.by.toFixed(1)}`} edgeMode="duplicate" /></filter></defs></svg>
      <AbsoluteFill style={{ transform: `translate(${m.tx}px,${m.ty}px) scale(${m.sc * (dir ? 1.04 : 1)})`, filter: filt || undefined }}>{SHOTS[i].node(t, T)}</AbsoluteFill>
      {!endCard && <AbsoluteFill style={{ pointerEvents: 'none', background: 'linear-gradient(to bottom, rgba(0,0,0,.28), rgba(0,0,0,0) 20%, rgba(0,0,0,0) 56%, rgba(0,0,0,.55))' }} />}
      {!endCard && <Captions t={t} />}
    </AbsoluteFill>
  );
};
