// BRIDL360 Reel 3 "Good, Fast, Cheap: pick two", animated cut (10 Dec 2026). User's rule: the talking head appears at most 3 times
// (hook "okka rule", "compromise tappadu", the comment CTA); everything else is full-screen: the GOOD/FAST/CHEAP triangle as the
// through-line device (style bible §9), Sage by Raghava footage on the positive beats only, Pexels metaphors (money, clock, crane
// timelapse, cracked wall). Motion per the Prompt Motion / awesomeclaude rules: one read per shot, enters moving, hard cuts on the word,
// staggers in frames, hold the hero frame. Captions: the series' word-reveal + pill (as Reel 2). Voice + music bed from the Reel 3 cut.
import React from 'react';
import { AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion';

export const FPS = 30, DUR = 24.0, FRAMES = Math.round(DUR * FPS);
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

const Vid: React.FC<{ src: string; from: number; dur: number; skip?: number; rate?: number; style?: React.CSSProperties }> = ({ src, from, dur, skip = 0, rate = 1, style }) => (
  <Sequence from={Math.round(from * FPS)} durationInFrames={Math.round(dur * FPS) + 2} layout="none">
    <OffthreadVideo src={staticFile(src)} muted startFrom={Math.round(skip * FPS)} playbackRate={rate} style={{ width: '100%', height: '100%', objectFit: 'cover', ...style }} />
  </Sequence>
);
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
const AN = 1450, TH = 1480;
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
        <div style={{ flex: 1, fontFamily: F, fontWeight: 700, fontSize: 34, color: C.ink, whiteSpace: 'nowrap', overflow: 'hidden' }}>{full.slice(0, n)}{!posted && Math.floor(t * 6) % 2 ? '|' : ''}</div>
        <div style={{ padding: '14px 26px', borderRadius: 999, background: posted ? C.green : C.blue, fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff', transform: `scale(${1 + .2 * Math.sin(Math.PI * ramp(t, 17.6, 17.8))})` }}>{posted ? 'Posted ✓' : 'Post'}</div>
      </div>}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- full-screen visuals
const BoardRule: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill>
    <Stage t={t} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center', fontFamily: F, fontWeight: 800, fontSize: 40, letterSpacing: '.3em', color: 'rgba(255,255,255,.75)',
      opacity: ramp(t, 1.6, 1.8) }}>THE PROPERTY RULE</div>
    <Tri t={t} cx={540} cy={860} s={1.05} draw={eio(ramp(t, 1.57, 1.95))} pops={[1.62, 1.78, 1.94]} g={off} f={off} c={off} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 820, textAlign: 'center', fontFamily: 'Instrument Serif', fontStyle: 'italic', fontSize: 92, color: C.yellow,
      opacity: ramp(t, 2.0, 2.15), transform: `scale(${.8 + .2 * eoX(ramp(t, 2.0, 2.25))})` }}>pick 2</div>
  </AbsoluteFill>
);
const Saved: React.FC<{ t: number; src: string; t0: number; t1: number; label: string; at: number; icon: string }> = ({ t, src, t0, t1, label, at, icon }) => {
  const u = eoX(ramp(t, at, at + .3));
  return (
    <AbsoluteFill>
      <Foot src={src} t={t} t0={t0} t1={t1} z0={1.08} z1={1.2} />
      {t >= at && <div style={{ position: 'absolute', left: 540, top: 560, transform: `translate(-50%,-50%) scale(${.6 + .4 * back(u)})`, opacity: clamp(u * 3), display: 'flex', alignItems: 'center', gap: 22,
        padding: '22px 44px 22px 22px', borderRadius: 999, ...glass, background: 'rgba(8,24,16,.55)', whiteSpace: 'nowrap' }}>
        <div style={{ width: 96, height: 96, borderRadius: '50%', background: C.green, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 54 }}>{icon}</div>
        <span style={{ fontFamily: F, fontWeight: 900, fontSize: 62, color: '#fff' }}>{label}</span>
        <Tick ok size={70} />
      </div>}
    </AbsoluteFill>
  );
};
// S2: footage under a triangle HUD, one corner per spoken word
const triS2 = (t: number) => ({ g: on(t, 4.393), f: on(t, 5.083), c: t >= 6.203 ? cross(t, 6.203) : off });
const HudTri: React.FC<{ t: number; t0: number; st: { g: Corner; f: Corner; c: Corner } }> = ({ t, t0, st }) => (
  <HUD t={t} t0={t0}><Tri t={t} cx={540} cy={450} s={.66} draw={1} pops={[-9, -9, -9]} g={st.g} f={st.f} c={st.c} /></HUD>
);
const Cheap: React.FC<{ t: number }> = ({ t }) => {
  const tag = eoX(ramp(t, 6.2, 6.45)), x = ramp(t, 6.64, 6.9);
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <HudTri t={t} t0={-9} st={triS2(t)} />
      <div style={{ position: 'absolute', left: 540, top: 1050, transform: `translate(-50%,-50%) rotate(${-8 + 4 * tag}deg) scale(${.5 + .5 * back(tag)})`, width: 560, height: 300 }}>
        <div style={{ position: 'absolute', inset: 0, borderRadius: '40px 140px 140px 40px', background: C.yellow, boxShadow: '0 30px 80px rgba(0,0,0,.5)', display: 'flex', alignItems: 'center', paddingLeft: 60 }}>
          <div style={{ width: 50, height: 50, borderRadius: '50%', background: '#0A1A40', marginRight: 40 }} />
          <span style={{ fontFamily: F, fontWeight: 900, fontSize: 120, color: C.ink, letterSpacing: '-0.03em' }}>CHEAP</span>
        </div>
        {x > 0 && <svg width={560} height={300} viewBox="0 0 560 300" style={{ position: 'absolute', inset: 0 }}>
          <path d="M40 40L520 260" stroke={C.red} strokeWidth={30} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(ramp(x, 0, .5))} />
          <path d="M520 40L40 260" stroke={C.red} strokeWidth={30} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - eoX(ramp(x, .5, 1))} /></svg>}
      </div>
    </AbsoluteFill>
  );
};
const TimeTakes: React.FC<{ t: number }> = ({ t }) => {
  const months = ['JAN', 'MAR', 'JUN', 'SEP', 'DEC', 'JAN'], k = Math.min(months.length - 1, Math.floor(ramp(t, 7.1, 7.85) * months.length)), flip = ((t - 7.1) * months.length / .75) % 1;
  return (
    <AbsoluteFill>
      <Foot src="clips/px_crane.mp4" t={t} t0={7.02} t1={7.88} rate={2.5} z0={1.05} z1={1.15} />
      <HudTri t={t} t0={-9} st={triS2(t)} />
      <div style={{ position: 'absolute', left: 540, top: 1030, transform: 'translate(-50%,-50%)', width: 300, height: 330, borderRadius: 34, background: '#fff', overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.5)' }}>
        <div style={{ height: 90, background: C.red, color: '#fff', fontFamily: F, fontWeight: 800, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', letterSpacing: '.1em' }}>{months[k]}</div>
        <div style={{ fontFamily: F, fontWeight: 900, fontSize: 150, color: C.ink, textAlign: 'center', lineHeight: '230px', transform: `rotateX(${t > 7.1 && t < 7.85 ? 70 * (1 - eoX(flip)) : 0}deg)` }}>{[12, 3, 18, 7, 25, 9][k]}</div>
      </div>
    </AbsoluteFill>
  );
};
const PriceUp: React.FC<{ t: number }> = ({ t }) => {
  const u = eio(ramp(t, 7.9, 8.8)), pts: [number, number][] = [[120, 1300], [300, 1240], [440, 1180], [560, 1060], [700, 980], [830, 820], [960, 640]];
  const n = Math.max(2, Math.ceil(u * pts.length)); const sub = pts.slice(0, n);
  const lastF = u * (pts.length - 1) - (n - 2); const [ax, ay] = pts[n - 2], [bx, by] = pts[n - 1]; const hx = ax + (bx - ax) * clamp(lastF), hy = ay + (by - ay) * clamp(lastF);
  const d = 'M' + sub.slice(0, -1).map(([x, y]) => `${x} ${y}`).join('L') + `L${hx} ${hy}`;
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <HudTri t={t} t0={-9} st={triS2(t)} />
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
        {[700, 900, 1100, 1300].map((y) => <line key={y} x1={100} x2={980} y1={y} y2={y} stroke="rgba(255,255,255,.12)" strokeWidth={2} />)}
        <path d={d} stroke={C.red} strokeWidth={26} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={.3} />
        <path d={d} stroke={C.red} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={hx} cy={hy} r={22} fill="#fff" />
      </svg>
      <div style={{ position: 'absolute', left: hx - 90, top: hy - 190, fontFamily: F, fontWeight: 900, fontSize: 100, color: '#fff', textShadow: SH, opacity: ramp(t, 8.0, 8.15) }}>₹↑</div>
    </AbsoluteFill>
  );
};
// S3 board: cheap + fast light, good gets crossed (on real cracked-wall footage)
const triS3 = (t: number) => ({ c: on(t, 9.093), f: on(t, 9.463), g: t >= 10.503 ? cross(t, 10.503) : off });
const CheapFast: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill>
    <Stage t={t} />
    <Tri t={t} cx={540} cy={820} s={1.0} draw={1} pops={[9.03, 9.03, 9.03]} g={triS3(t).g} f={triS3(t).f} c={triS3(t).c} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 760, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: 160, color: '#fff', opacity: ramp(t, 9.9, 10.1),
      transform: `scale(${.6 + .4 * back(ramp(t, 9.9, 10.2))})`, textShadow: SH }}>?</div>
  </AbsoluteFill>
);
const NotGood: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill>
    <Foot src="clips/px_crack.mp4" t={t} t0={10.5} t1={11.1} z0={1.0} z1={1.12} gray={.3} />
    <HUD t={t} t0={-9}><Tri t={t} cx={540} cy={450} s={.66} draw={1} pops={[-9, -9, -9]} g={triS3(t).g} f={triS3(t).f} c={triS3(t).c} /></HUD>
  </AbsoluteFill>
);
// S4a: all three try to light, then it breaks apart on "ivvaleru"
const AllThree: React.FC<{ t: number }> = ({ t }) => {
  const sh = ramp(t, 13.437, 13.9), shake = t > 13.2 && t < 13.44 ? Math.sin(t * 90) * 10 * ramp(t, 13.2, 13.44) : 0;
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center', fontFamily: F, fontWeight: 900, fontSize: 64, color: '#fff', opacity: ramp(t, 12.33, 12.5) * (1 - sh) }}>
        ALL <span style={{ color: C.yellow }}>3</span> AT ONCE?</div>
      <AbsoluteFill style={{ transform: `translateX(${shake}px)` }}>
        <Tri t={t} cx={540} cy={860} s={1.0} draw={1} pops={[12.27, 12.27, 12.27]} g={on(t, 12.617)} f={on(t, 12.857)} c={on(t, 13.097)} shatter={sh} edgeLit={1} />
      </AbsoluteFill>
      {t >= 13.44 && <AbsoluteFill style={{ background: '#fff', opacity: 1 - ramp(t, 13.44, 13.56) }} />}
      <Stamp t={t} at={13.5} x={540} y={860} text="NOT POSSIBLE" col={C.red} size={70} rot={-6} />
    </AbsoluteFill>
  );
};
// S4b: rebuild, then you pick two
const Decide: React.FC<{ t: number }> = ({ t }) => {
  const pick = (at: number): Corner => ({ lit: eoX(ramp(t, at, at + .25)), x: 0, no: 0 });
  const grey: Corner = { lit: 0, x: 0, no: ramp(t, 15.8, 16.0) };
  const badge = eoX(ramp(t, 15.85, 16.1));
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ filter: 'blur(14px) brightness(.4) saturate(1.2)', transform: 'scale(1.15)' }}><Vid src="clips/sage_pool.mp4" from={14.0} dur={2.2} /></AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 210, textAlign: 'center', fontFamily: F, fontWeight: 800, fontSize: 46, letterSpacing: '.2em', color: '#fff', opacity: ramp(t, 14.15, 14.35) }}>
        YOUR <span style={{ fontFamily: 'Instrument Serif', fontStyle: 'italic', fontWeight: 400, letterSpacing: 0, fontSize: 84, color: C.yellow }}>priority</span></div>
      <Tri t={t} cx={540} cy={860} s={1.0} draw={eio(ramp(t, 14.0, 14.4))} pops={[14.1, 14.2, 14.3]} g={pick(15.45)} f={pick(15.62)} c={grey} />
      {badge > 0 && <div style={{ position: 'absolute', left: 540, top: 1260, transform: `translate(-50%,-50%) scale(${back(badge)})`, padding: '16px 40px', borderRadius: 999, background: C.green,
        fontFamily: F, fontWeight: 900, fontSize: 50, color: '#fff', whiteSpace: 'nowrap', boxShadow: '0 20px 50px rgba(34,197,94,.45)' }}>✓ Good + Fast</div>}
    </AbsoluteFill>
  );
};
// S5b: best properties, shortlisted and sent
const Shortlist: React.FC<{ t: number }> = ({ t }) => {
  const cards: [string, string, number][] = [['clips/sage_villa.mp4', 'Villa', -1], ['clips/sage_pool.mp4', 'Pool & clubhouse', 0], ['clips/sage_row.mp4', 'Gated community', 1]];
  const msg = eoX(ramp(t, 20.62, 20.95));
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <AbsoluteFill style={{ perspective: 1600 }}>
        {cards.map(([src, lab, k], i) => {
          const u = eoX(ramp(t, 17.95 + i * .08, 18.4 + i * .08)), st = back(ramp(t, 19.92 + i * .12, 20.2 + i * .12)), fan = eoX(ramp(t, 18.3, 18.8));
          const x = 540 + k * 300 * fan, y = 860 - (msg * 140) + (k === 0 ? -30 : 20) * fan, rot = k * 9 * fan;
          return (
            <div key={src} style={{ position: 'absolute', left: x - 200, top: y - 300, width: 400, height: 600, borderRadius: 34, overflow: 'hidden', zIndex: k === 0 ? 3 : 1,
              transform: `translateY(${500 * (1 - u)}px) rotate(${rot}deg) rotateY(${-k * 10 * fan}deg) scale(${(k === 0 ? 1.05 : .92) * (.85 + .15 * u)})`, opacity: clamp(u * 2),
              boxShadow: '0 40px 90px rgba(0,0,0,.55)', border: '4px solid rgba(255,255,255,.85)' }}>
              <Vid src={src} from={17.93} dur={3.3} />
              <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, padding: '60px 20px 18px', background: 'linear-gradient(transparent, rgba(0,0,0,.7))', fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff' }}>{lab}</div>
              {t >= 19.92 + i * .12 && <div style={{ position: 'absolute', left: 16, top: 16, display: 'flex', alignItems: 'center', gap: 10, padding: '8px 18px 8px 8px', borderRadius: 999, background: C.green,
                transform: `scale(${st})`, transformOrigin: 'left' }}><Tick ok size={38} /><span style={{ fontFamily: F, fontWeight: 800, fontSize: 24, color: '#fff' }}>SHORTLISTED</span></div>}
            </div>
          );
        })}
      </AbsoluteFill>
      {t >= 18.94 && t < 19.92 && <Stamp t={t} at={18.94} x={540} y={300} text="BEST" col={C.yellow} fg={C.ink} size={90} rot={-4} box />}
      {msg > 0 && <div style={{ position: 'absolute', right: 60, top: 1130, maxWidth: 700, transform: `translateX(${300 * (1 - msg)}px)`, opacity: clamp(msg * 2), padding: '22px 30px', borderRadius: '30px 30px 6px 30px',
        background: '#DCF8C6', boxShadow: '0 20px 50px rgba(0,0,0,.4)', fontFamily: F }}>
        <div style={{ fontWeight: 800, fontSize: 36, color: C.ink }}>Your shortlist is ready 🏡</div>
        <div style={{ fontWeight: 600, fontSize: 24, color: '#53BDEB', textAlign: 'right', marginTop: 6 }}>BRIDL360 · ✓✓</div>
      </div>}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- shot list: talking head only 3 times (hook, compromise, CTA); hard cuts on the spoken word
type Enter = 'cut' | 'L' | 'U' | 'D' | 'Z' | 'flash' | 'glitch';
type Shot = { t0: number; t1: number; enter: Enter; node: (t: number) => React.ReactNode };
const SHOTS: Shot[] = [
  { t0: 0.00, t1: 1.57, enter: 'cut', node: (t) => <Hook t={t} /> },
  { t0: 1.57, t1: 2.23, enter: 'Z', node: (t) => <BoardRule t={t} /> },
  { t0: 2.23, t1: 3.217, enter: 'L', node: (t) => <Saved t={t} src="clips/px_money.mp4" t0={2.23} t1={3.217} label="Money saved" at={2.877} icon="₹" /> },
  { t0: 3.217, t1: 4.33, enter: 'L', node: (t) => <Saved t={t} src="clips/px_clock.mp4" t0={3.217} t1={4.33} label="Time saved" at={3.497} icon="⏱" /> },
  { t0: 4.33, t1: 5.083, enter: 'Z', node: (t) => <AbsoluteFill><Foot src="clips/sage_villa.mp4" t={t} t0={4.33} t1={5.083} z0={1.04} z1={1.12} /><HudTri t={t} t0={4.33} st={triS2(t)} /></AbsoluteFill> },
  { t0: 5.083, t1: 6.20, enter: 'L', node: (t) => <AbsoluteFill><Foot src="clips/sage_row.mp4" t={t} t0={5.083} t1={6.2} rate={1.6} z0={1.1} z1={1.25} /><HudTri t={t} t0={-9} st={triS2(t)} /></AbsoluteFill> },
  { t0: 6.20, t1: 7.02, enter: 'glitch', node: (t) => <Cheap t={t} /> },
  { t0: 7.02, t1: 7.88, enter: 'U', node: (t) => <TimeTakes t={t} /> },
  { t0: 7.88, t1: 9.03, enter: 'L', node: (t) => <PriceUp t={t} /> },
  { t0: 9.03, t1: 10.50, enter: 'Z', node: (t) => <CheapFast t={t} /> },
  { t0: 10.50, t1: 11.10, enter: 'glitch', node: (t) => <NotGood t={t} /> },
  { t0: 11.10, t1: 12.27, enter: 'flash', node: (t) => <Compromise t={t} /> },
  { t0: 12.27, t1: 14.00, enter: 'U', node: (t) => <AllThree t={t} /> },
  { t0: 14.00, t1: 16.17, enter: 'Z', node: (t) => <Decide t={t} /> },
  { t0: 16.17, t1: 17.93, enter: 'cut', node: (t) => <CTA t={t} /> },
  { t0: 17.93, t1: 21.20, enter: 'U', node: (t) => <Shortlist t={t} /> },
  { t0: 21.20, t1: DUR, enter: 'Z', node: () => <Vid src="clips/bridl_end.mp4" from={21.2} dur={2.85} /> },
];
export const CUT_TIMES = SHOTS.slice(1).map((s) => s.t0);

// entry: decelerating move from offset with blur along the motion; exit (last 3 frames): accelerating move toward the next shot's entry
const motion = (t: number, i: number) => {
  const s = SHOTS[i], nx = SHOTS[i + 1];
  let tx = 0, ty = 0, sc = 1, bx = 0, by = 0, iso = 0, flash = 0, bright = 1;
  const p = 1 - eoX(ramp(t, s.t0, s.t0 + 8 / FPS));
  if (s.enter === 'L') { tx = W * .4 * p; bx = 60 * p; }
  if (s.enter === 'U') { ty = H * .3 * p; by = 60 * p; }
  if (s.enter === 'D') { ty = -H * .3 * p; by = 60 * p; }
  if (s.enter === 'Z') { sc = 1 + .35 * p; iso = 16 * p; }
  if (s.enter === 'flash') { flash = 1 - ramp(t, s.t0, s.t0 + 5 / FPS); }
  if (s.enter === 'glitch' && t - s.t0 < 4 / FPS) { tx = (Math.floor(t * FPS) % 2 ? 1 : -1) * 34; bx = 24; bright = 1.5; }
  if (nx) {
    const q = eIn(ramp(t, s.t1 - 3 / FPS, s.t1));
    if (nx.enter === 'L') { tx -= W * .3 * q; bx += 70 * q; }
    if (nx.enter === 'U') { ty -= H * .25 * q; by += 70 * q; }
    if (nx.enter === 'D') { ty += H * .25 * q; by += 70 * q; }
    if (nx.enter === 'Z') { sc *= 1 + .25 * q; iso += 14 * q; }
  }
  return { tx, ty, sc, bx, by, iso, flash, bright };
};

export const Reel: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const i = Math.max(0, SHOTS.findIndex((s) => t >= s.t0 && t < s.t1) === -1 ? SHOTS.length - 1 : SHOTS.findIndex((s) => t >= s.t0 && t < s.t1));
  const m = motion(t, i), dir = m.bx > .3 || m.by > .3;
  const filt = [dir ? 'url(#mb)' : '', m.iso > .3 ? `blur(${m.iso.toFixed(1)}px)` : '', m.bright !== 1 ? `brightness(${m.bright})` : ''].join(' ').trim();
  const endCard = t >= 21.2;
  return (
    <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
      <svg width={0} height={0} style={{ position: 'absolute' }}><defs><filter id="mb" x="-5%" y="-5%" width="110%" height="110%">
        <feGaussianBlur stdDeviation={`${m.bx.toFixed(1)} ${m.by.toFixed(1)}`} edgeMode="duplicate" /></filter></defs></svg>
      <AbsoluteFill style={{ transform: `translate(${m.tx}px,${m.ty}px) scale(${m.sc * (dir ? 1.04 : 1)})`, filter: filt || undefined }}>{SHOTS[i].node(t)}</AbsoluteFill>
      {m.flash > 0 && <AbsoluteFill style={{ background: '#fff', opacity: m.flash }} />}
      {!endCard && <AbsoluteFill style={{ pointerEvents: 'none', background: 'linear-gradient(to bottom, rgba(0,0,0,.28), rgba(0,0,0,0) 20%, rgba(0,0,0,0) 56%, rgba(0,0,0,.55))' }} />}
      {!endCard && <Captions t={t} />}
    </AbsoluteFill>
  );
};
