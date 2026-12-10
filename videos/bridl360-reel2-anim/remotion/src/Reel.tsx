// BRIDL360 Reel 2, animated cut, V2 (10 Dec 2026). User notes on V1: opening too busy, motion low-key, captions average, pacing slow,
// show a real project video, a zoom-out -> zoom-in map with a budget animation, Pexels for stock.
// Method (Prompt Motion library): one idea per shot, every shot enters already moving and leaves accelerating, blur follows speed,
// no crossfades, hard cuts on spoken beats. Captions reveal word by word on Whisper word times; the keyword lands in a wiping pill.
// Talking head opens (to "Ledu kada") and closes (the EASY ask). Voice and music are mixed outside (make_audio.py).
import React from 'react';
import { AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion';
import geo from './geo.json';

export const FPS = 30, DUR = 35.4, FRAMES = Math.round(DUR * FPS);
const W = 1080, H = 1920;
const C = { blue: '#0047AB', navy: '#081C4A', sky: '#2A80FF', white: '#FFFFFF', red: '#FF3B3B', yellow: '#FFD23F', green: '#22C55E', ink: '#0B1220' };

// ---------------------------------------------------------------- fonts (Poppins, OFL; same family as the series)
if (typeof window !== 'undefined' && typeof FontFace !== 'undefined') {
  const h = delayRender('fonts');
  const faces = [['Poppins', 'Poppins-Medium.ttf', '500'], ['Poppins', 'Poppins-SemiBold.ttf', '600'], ['Poppins', 'Poppins-Bold.ttf', '700'],
    ['Poppins', 'Poppins-800.ttf', '800'], ['Poppins', 'Poppins-900.ttf', '900']];
  Promise.all(faces.map(([f, file, w]) => new FontFace(f, `url('${staticFile('fonts/' + file)}')`, { weight: w }).load()
    .then((ff) => (document.fonts as unknown as { add: (x: FontFace) => void }).add(ff)))).then(() => continueRender(h)).catch(() => continueRender(h));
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

// ---------------------------------------------------------------- captions: word-by-word reveal (Whisper word times) + keyword in a wiping pill
type Wd = [string, number];
type Grp = { t0: number; t1: number; pre?: Wd[]; key: string; kt: number; post?: Wd[]; col: 'y' | 'r' | 'g' | 'w'; y?: number };
const AN = 1450, TH = 1200, TOP = 330;
const G: Grp[] = [
  { t0: 0.0, t1: 1.64, pre: [['Mee', 0.0], ['Jio', 0.48], ['SIM', 0.80], ['ki', 0.92]], key: 'problem', kt: 1.04, post: [['vosthe', 1.30]], col: 'r', y: 1400 },
  { t0: 1.66, t1: 2.84, key: 'Ambani', kt: 1.66, post: [['ki', 2.04], ['phone', 2.16], ['chestara?', 2.32]], col: 'y' },
  { t0: 2.86, t1: 3.80, key: 'Ledu', kt: 2.86, post: [['kada', 3.38]], col: 'r', y: 1330 },
  { t0: 3.84, t1: 5.58, pre: [['Jio', 3.84]], key: 'Service Center', kt: 4.44, post: [['ki', 5.0], ['veltaru', 5.16]], col: 'y', y: 1520 },
  { t0: 5.62, t1: 7.18, pre: [['Akkada', 5.62], ['mee', 5.96], ['pani', 6.06]], key: 'sulabhanga', kt: 6.24, post: [['avutundi', 6.74]], col: 'g', y: 1520 },
  { t0: 7.22, t1: 8.45, key: 'Property', kt: 7.22, post: [['kooda', 7.72], ['ante…', 7.94]], col: 'y' },
  { t0: 8.50, t1: 10.16, pre: [['Direct', 8.52], ['ga', 8.84]], key: 'builder', kt: 8.92, post: [['daggariki', 9.24], ['velladam', 9.48], ['valla', 9.8]], col: 'y' },
  { t0: 10.18, t1: 12.80, pre: [['valla', 10.18], ['project', 10.38], ['gurinchi', 10.7]], key: 'pros', kt: 11.58, post: [['e', 11.84], ['cheptaru', 12.04]], col: 'g' },
  { t0: 12.84, t1: 14.52, key: 'cons', kt: 12.86, post: [['ni', 13.0], ['hide', 13.16], ['chestaru', 13.5]], col: 'r' },
  { t0: 14.56, t1: 17.06, pre: [['So', 14.58], ['final', 14.78], ['ga', 15.22]], key: 'confusion', kt: 15.4, post: [['matrame', 15.74], ['migulutundi', 16.12]], col: 'r' },
  { t0: 17.10, t1: 19.42, pre: [['Ade', 17.12], ['maa', 17.32], ['lanti', 17.5]], key: 'advisor', kt: 17.76, post: [['ni', 18.08], ['contact', 18.28], ['chesthe', 18.52], ['chalu', 18.9]], col: 'y' },
  { t0: 19.46, t1: 21.38, key: 'budget', kt: 19.46, post: [['&', 19.86], ['location', 20.08], ['cheppandi', 20.44]], col: 'y', y: TOP },
  { t0: 21.40, t1: 23.90, pre: [['Manchi', 21.4], ['projects', 21.68]], key: 'shortlist', kt: 22.0, post: [['chesi', 22.56], ['chupistamu', 22.78]], col: 'y', y: 1500 },
  { t0: 23.94, t1: 25.20, pre: [['Negotiation', 23.94], ['nundi', 24.24]], key: 'registration', kt: 24.5, post: [['varaku', 24.72]], col: 'y' },
  { t0: 25.22, t1: 26.32, pre: [['Anni', 25.22], ['bhadhyatalu', 25.42]], key: 'maave', kt: 25.76, col: 'y' },
  { t0: 26.36, t1: 28.60, pre: [['Oka', 26.36], ['contact,', 26.72], ['mottam', 27.48], ['process', 27.72]], key: 'easy', kt: 28.0, col: 'g' },
  { t0: 28.64, t1: 31.30, pre: [['Illu', 28.64], ['konali', 29.24], ['ante,', 29.62]], key: "'EASY'", kt: 29.94, post: [['ani', 30.36], ['comment', 30.52], ['cheyandi', 30.9]], col: 'y', y: TH },
  { t0: 31.34, t1: 32.45, key: "we'll get in touch", kt: 31.36, col: 'w', y: TH },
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

// ---------------------------------------------------------------- opening: talking head, then ONE full-frame insert at a time
const THOpen: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill style={{ transform: `scale(${1.02 + .05 * ramp(t, 0, .95)})`, transformOrigin: '60% 40%' }}><Vid src="clips/th_open_a.mp4" from={0} dur={1.0} /></AbsoluteFill>
);
const Insert: React.FC<{ t: number; t0: number; t1: number; img: string; noise?: boolean }> = ({ t, t0, t1, img, noise }) => {
  const u = ramp(t, t0, t1), jit = noise && t - t0 < 4 / FPS ? (Math.floor(t * FPS) % 2 ? 26 : -26) : 0;
  return (
    <AbsoluteFill style={{ background: '#05070D' }}>
      <AbsoluteFill style={{ filter: 'blur(40px) brightness(.45) saturate(1.3)', transform: 'scale(1.3)' }}>
        <Img src={staticFile(img)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} /></AbsoluteFill>
      <div style={{ position: 'absolute', left: 90, top: 300, width: 900, height: 900, borderRadius: 48, overflow: 'hidden', boxShadow: '0 40px 120px rgba(0,0,0,.7)',
        transform: `translateX(${jit}px) scale(${1 + .06 * u}) rotate(${-2 + 2 * u}deg)`, border: '3px solid rgba(255,255,255,.18)' }}>
        <Img src={staticFile(img)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
        {noise && jit !== 0 && <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(255,0,60,.35), rgba(0,200,255,.35))', mixBlendMode: 'screen' }} />}
      </div>
    </AbsoluteFill>
  );
};
const AmbaniCall: React.FC<{ t: number }> = ({ t }) => {
  const b = eoX(ramp(t, 1.70, 2.0));
  return (
    <AbsoluteFill>
      <Foot src="clips/ambani.mp4" t={t} t0={1.66} t1={3.0} z0={1.08} z1={1.2} ox="45% 35%" />
      <div style={{ position: 'absolute', left: 60, right: 60, top: 150, height: 150, borderRadius: 40, ...glass, background: 'rgba(10,14,24,.72)', display: 'flex', alignItems: 'center',
        padding: '0 30px', gap: 26, transform: `translateY(${-220 * (1 - b)}px)` }}>
        <div style={{ width: 96, height: 96, borderRadius: '50%', background: 'linear-gradient(135deg,#64748B,#1E293B)', display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: F, fontWeight: 800, fontSize: 40, color: '#fff' }}>MA</div>
        <div style={{ flex: 1, fontFamily: F }}>
          <div style={{ fontWeight: 500, fontSize: 28, color: '#9CA3AF' }}>calling{'.'.repeat(1 + (Math.floor(t * 4) % 3))}</div>
          <div style={{ fontWeight: 800, fontSize: 44, color: '#fff' }}>Mukesh Ambani</div>
        </div>
        <div style={{ width: 92, height: 92, borderRadius: '50%', background: C.red, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'rotate(135deg)' }}><PhoneIcon s={44} /></div>
      </div>
    </AbsoluteFill>
  );
};
const THPunch: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill style={{ transform: `scale(${1.42 + .06 * ramp(t, 3.0, 3.8)})`, transformOrigin: '63% 41%', filter: 'grayscale(1) contrast(1.12)' }}>
    <Vid src="clips/th_open_b.mp4" from={3.0} dur={0.9} />
  </AbsoluteFill>
);

// ---------------------------------------------------------------- service centre fixes it: a 3D phone, no service -> centre -> full bars
const Service: React.FC<{ t: number }> = ({ t }) => {
  const ry = 22 - 30 * eoX(ramp(t, 3.8, 4.6)) - 4 * ramp(t, 4.6, 7.2), rx = 8 - 6 * ramp(t, 3.8, 7.2);
  const shake = t < 4.4 ? Math.sin(t * 70) * 6 * (1 - ramp(t, 4.1, 4.4)) : 0;
  const card = eoX(ramp(t, 4.44, 4.8)), fix = ramp(t, 5.62, 6.22), ok = t >= 6.24;
  const bars = ok ? Math.min(4, 1 + Math.floor((t - 6.24) / .07)) : 0;
  const burst = ramp(t, 6.24, 6.9), toast = eoX(ramp(t, 6.30, 6.65));
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, bottom: 0, perspective: 1800 }}>
        <div style={{ position: 'absolute', left: 540 - 270 + shake, top: 230, width: 540, height: 1060, borderRadius: 78, background: '#05070D', padding: 16,
          transform: `rotateY(${ry}deg) rotateX(${rx}deg) scale(${1 + .04 * ramp(t, 3.8, 7.2)})`, boxShadow: '0 60px 140px rgba(0,0,0,.65), 0 0 0 3px #2B3448' }}>
          <div style={{ position: 'relative', width: '100%', height: '100%', borderRadius: 64, overflow: 'hidden', background: ok ? 'linear-gradient(170deg,#0F2A1C,#07140E)' : 'linear-gradient(170deg,#1B2133,#0A0D16)' }}>
            <div style={{ position: 'absolute', top: 26, left: 44, right: 44, display: 'flex', justifyContent: 'space-between', fontFamily: F, fontSize: 30, fontWeight: 700, color: ok ? '#fff' : C.red }}>
              <span>{ok ? 'Jio 5G' : 'No Service'}</span>
              <span style={{ display: 'flex', gap: 6, alignItems: 'flex-end' }}>{[0, 1, 2, 3].map((i) => <span key={i} style={{ width: 12, height: 14 + i * 8, borderRadius: 3, background: i < bars ? C.green : '#3A4256' }} />)}</span>
            </div>
            {/* no service glyph */}
            <div style={{ position: 'absolute', top: 170, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: 1 - card, transform: `scale(${1 - .3 * card})` }}>
              <svg width={240} height={240} viewBox="0 0 24 24"><path d="M2 20h2v-3H2zM7 20h2v-7H7zM12 20h2V9h-2zM17 20h2V5h-2z" fill="#3A4256" /><path d="M3 3l18 18" stroke={C.red} strokeWidth={2.2} strokeLinecap="round" /></svg>
            </div>
            {/* service centre card */}
            {card > 0 && (
              <div style={{ position: 'absolute', left: 30, right: 30, top: 140, borderRadius: 40, background: '#fff', padding: 30, transform: `translateY(${400 * (1 - card)}px)`, opacity: clamp(card * 2) }}>
                <div style={{ height: 260, borderRadius: 26, overflow: 'hidden', position: 'relative', background: '#DCE6F2' }}>
                  <Img src={staticFile('img/map_L14.jpg')} style={{ position: 'absolute', left: -1300, top: -1500, width: 3584, filter: 'saturate(.7) brightness(1.15)' }} />
                  <svg width={70} height={90} viewBox="0 0 24 30" style={{ position: 'absolute', left: 200, top: 60, transform: `translateY(${-60 * (1 - eoX(ramp(t, 4.6, 4.9)))}px)` }}>
                    <path d="M12 0C5.4 0 0 5.4 0 12c0 9 12 18 12 18s12-9 12-18C24 5.4 18.6 0 12 0z" fill="#E11D2E" /><circle cx={12} cy={12} r={5} fill="#fff" /></svg>
                </div>
                <div style={{ marginTop: 22, fontFamily: F, fontWeight: 800, fontSize: 40, color: C.ink }}>Jio Service Center</div>
                <div style={{ fontFamily: F, fontWeight: 600, fontSize: 28, color: '#6B7280' }}>experts handle it for you</div>
                <div style={{ marginTop: 22, height: 86, borderRadius: 43, background: fix > 0 ? (ok ? C.green : '#1D4ED8') : '#E11D2E', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16,
                  fontFamily: F, fontWeight: 800, fontSize: 34, color: '#fff', overflow: 'hidden', position: 'relative' }}>
                  {fix > 0 && !ok && <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${eio(fix) * 100}%`, background: 'rgba(255,255,255,.25)' }} />}
                  <span style={{ position: 'relative' }}>{ok ? '✓  Fixed' : fix > 0 ? 'Fixing…' : 'Visit now'}</span>
                </div>
              </div>
            )}
            {ok && <div style={{ position: 'absolute', left: 270 - 400 * burst, top: 520 - 400 * burst, width: 800 * burst, height: 800 * burst, borderRadius: '50%',
              border: `6px solid rgba(34,197,94,${.8 * (1 - burst)})` }} />}
          </div>
        </div>
      </div>
      {toast > 0 && (
        <div style={{ position: 'absolute', left: 540, top: 1180, transform: `translate(-50%,-50%) translateY(${120 * (1 - toast)}px) scale(${.7 + .3 * back(toast)})`,
          display: 'flex', alignItems: 'center', gap: 20, padding: '20px 40px 20px 20px', borderRadius: 999, background: C.green, boxShadow: '0 24px 70px rgba(34,197,94,.5)', whiteSpace: 'nowrap' }}>
          <div style={{ width: 70, height: 70, borderRadius: '50%', background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <svg width={40} height={40} viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" stroke={C.green} strokeWidth={3.6} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>
          <span style={{ fontFamily: F, fontWeight: 900, fontSize: 50, color: '#fff' }}>Problem solved</span>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- the builder's project (real footage) with pros, then cons hidden (B&W), confusion
const Project: React.FC<{ t: number }> = ({ t }) => {
  const badge = eoX(ramp(t, 10.3, 10.65));
  return (
    <AbsoluteFill>
      <Foot src="clips/px_project.mp4" t={t} t0={10.16} t1={12.82} z0={1.02} z1={1.16} ox="55% 60%" />
      <div style={{ position: 'absolute', left: 70, top: 190, transform: `translateY(${-140 * (1 - badge)}px)`, opacity: clamp(badge * 2), fontFamily: F }}>
        <div style={{ display: 'inline-block', padding: '8px 22px', borderRadius: 12, background: C.yellow, fontWeight: 800, fontSize: 30, color: C.ink, letterSpacing: '.08em' }}>NEW LAUNCH</div>
        <div style={{ marginTop: 10, fontWeight: 900, fontSize: 76, color: '#fff', textShadow: SH, letterSpacing: '-0.02em', lineHeight: 1 }}>Dream Project</div>
      </div>
      <Tag t={t} at={11.58} x={70} y={420} text="Prime location" ok />
      <Tag t={t} at={11.84} x={70} y={540} text="Luxury amenities" ok />
      <Tag t={t} at={12.04} x={70} y={660} text="Best price" ok />
    </AbsoluteFill>
  );
};
const Cons: React.FC<{ t: number }> = ({ t }) => {
  const sh = t > 13.95 && t < 14.15 ? Math.sin(t * 120) * 14 * (1 - ramp(t, 13.95, 14.15)) : 0;
  return (
    <AbsoluteFill style={{ transform: `translate(${sh}px, ${sh * .6}px)` }}>
      <Foot src="clips/px_sign.mp4" t={t} t0={12.82} t1={14.55} skip={1.5} gray={1} bright={.8} z0={1.1} z1={1.2} />
      <Tag t={t} at={12.86} x={70} y={420} text="Legal issues" ok={false} redact={eio(ramp(t, 13.5, 13.66))} />
      <Tag t={t} at={13.0} x={70} y={540} text="Hidden charges" ok={false} redact={eio(ramp(t, 13.6, 13.76))} />
      <Tag t={t} at={13.16} x={70} y={660} text="Possession delays" ok={false} redact={eio(ramp(t, 13.7, 13.86))} />
      <Stamp t={t} at={13.95} x={560} y={560} text="HIDDEN" col={C.red} size={130} />
    </AbsoluteFill>
  );
};
const Confusion: React.FC<{ t: number }> = ({ t }) => {
  const jx = Math.sin(t * 9) * 5 + Math.sin(t * 23) * 3, jy = Math.cos(t * 11) * 4;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `translate(${jx}px,${jy}px)` }}>
        <Foot src="clips/px_worried.mp4" t={t} t0={14.55} t1={17.1} gray={1} z0={1.05} z1={1.32} ox="50% 38%" bright={.85} />
      </AbsoluteFill>
      {[0, 1, 2, 3, 4].map((i) => {
        const at = 15.4 + i * .18, u = ramp(t, at, at + 1.4); if (t < at) return null;
        const x = [140, 820, 260, 700, 470][i], y0 = [760, 640, 520, 900, 380][i];
        return <div key={i} style={{ position: 'absolute', left: x, top: y0 - 260 * u, fontFamily: F, fontWeight: 900, fontSize: [150, 120, 100, 130, 90][i], color: '#fff',
          opacity: .85 * Math.min(1, u * 6) * (1 - ramp(u, .7, 1)), transform: `rotate(${(i % 2 ? 1 : -1) * (10 + 20 * u)}deg) scale(${.6 + .4 * eoX(u * 3)})`, textShadow: '0 8px 30px rgba(0,0,0,.7)' }}>?</div>;
      })}
      <AbsoluteFill style={{ background: 'radial-gradient(80% 60% at 50% 40%, transparent 40%, rgba(0,0,0,.65))' }} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- the advisor (colour returns on real footage)
const Advisor: React.FC<{ t: number }> = ({ t }) => {
  const a = eoX(ramp(t, 17.7, 18.05)), con = t >= 18.28, cu = back(ramp(t, 18.28, 18.5));
  return (
    <AbsoluteFill>
      <Foot src="clips/px_advisor.mp4" t={t} t0={17.1} t1={19.46} z0={1.15} z1={1.05} ox="50% 30%" />
      <div style={{ position: 'absolute', left: 90, right: 90, top: 880, height: 330, borderRadius: 44, ...glass, background: 'rgba(255,255,255,.9)', border: 'none',
        transform: `translateY(${260 * (1 - a)}px) scale(${.92 + .08 * a})`, opacity: clamp(a * 2), display: 'flex', alignItems: 'center', padding: '0 40px', gap: 34 }}>
        <div style={{ width: 170, height: 170, borderRadius: '50%', background: `linear-gradient(160deg, ${C.sky}, ${C.blue})`, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none' }}>
          <Img src={staticFile('img/bridl_mark.png')} style={{ width: 104 }} /></div>
        <div style={{ flex: 1, fontFamily: F }}>
          <div style={{ fontWeight: 900, fontSize: 60, color: C.blue, letterSpacing: '0.06em' }}>BRIDL360</div>
          <div style={{ fontWeight: 600, fontSize: 30, color: '#475569', marginTop: -4 }}>your property advisor</div>
          <div style={{ marginTop: 18, height: 78, width: 330, borderRadius: 39, background: con ? C.green : C.blue, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 14,
            transform: `scale(${con ? .9 + .1 * cu : 1})` }}>
            {con ? <svg width={34} height={34} viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" stroke="#fff" strokeWidth={3.4} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg> : <PhoneIcon s={32} />}
            <span style={{ fontWeight: 800, fontSize: 32, color: '#fff' }}>{con ? 'Connected' : 'Contact'}</span>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- budget + location: satellite zoom OUT to the whole city, then IN to the pin
const ZR = 15;
const merc = (lon: number, lat: number): [number, number] => { const n = 256 * Math.pow(2, ZR), s = Math.sin((lat * Math.PI) / 180);
  return [((lon + 180) / 360) * n, (0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI)) * n]; };
type MK = { t: number; x: number; y: number; z: number };
const MAPK: MK[] = [
  { t: 19.46, x: 6019735, y: 3782165, z: 14.1 },   // Financial District, close
  { t: 19.98, x: 6021300, y: 3782700, z: 11.3 },   // out: the whole city
  { t: 20.14, x: 6021100, y: 3782600, z: 11.25 },
  { t: 20.70, x: 6018150, y: 3781200, z: 14.1 },   // in: west corridor (Kollur / Tellapur)
  { t: 21.40, x: 6018150, y: 3781200, z: 14.4 },
];
const mapCam = (t: number) => {
  if (t <= MAPK[0].t) return MAPK[0];
  for (let i = 0; i < MAPK.length - 1; i++) { const a = MAPK[i], b = MAPK[i + 1]; if (t <= b.t) { const u = i % 2 === 0 ? eio(ramp(t, a.t, b.t)) : ramp(t, a.t, b.t);
    return { t, x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), z: lerp(a.z, b.z, u) }; } }
  return MAPK[MAPK.length - 1];
};
const LAYERS = [
  { z: 11, x0: 375040, y0: 234752, w: 2560, h: 3072, src: 'img/map_L11.jpg', vis: (z: number) => (z < 13 ? 1 : 0) },
  { z: 13, x0: 1503488, y0: 944128, w: 3584, h: 3072, src: 'img/map_L13.jpg', vis: (z: number) => ramp(z, 11.7, 12.3) },
  { z: 14, x0: 3008000, y0: 1889792, w: 3584, h: 4096, src: 'img/map_L14.jpg', vis: (z: number) => ramp(z, 13.2, 13.7) },
];
const FY = 860;
const ORR = (geo as unknown as { orr: [number, number][][] }).orr.map((seg) => seg.map(([lo, la]) => merc(lo, la)));
const PL = (geo as unknown as { places: Record<string, [number, number]> }).places;
const MapBudget: React.FC<{ t: number }> = ({ t }) => {
  const cam = mapCam(t), s = Math.pow(2, cam.z - ZR);
  const sx = (X: number) => (X - cam.x) * s + 540, sy = (Y: number) => (Y - cam.y) * s + FY;
  const dz = Math.abs(mapCam(t + 1 / 60).z - mapCam(t - 1 / 60).z) * 30, blur = Math.min(8, dz * 1.8);
  const orrO = ramp(t, 19.8, 19.95) * (1 - ramp(t, 20.3, 20.5));
  const orrD = ORR.map((sg) => 'M' + sg.map(([x, y]) => `${sx(x).toFixed(1)} ${sy(y).toFixed(1)}`).join('L')).join('');
  const hyd = merc(...PL.Hyderabad), kol = merc(...PL.Kollur), tel = merc(...PL.Tellapur);
  const pin = ramp(t, 20.55, 20.8), rip = ramp(t, 20.75, 21.4), lab = eoX(ramp(t, 20.62, 20.9));
  const card = eoX(ramp(t, 19.5, 19.85)), val = 0.5 + 0.7 * eio(ramp(t, 19.6, 20.35));
  return (
    <AbsoluteFill style={{ background: '#0A1424' }}>
      <AbsoluteFill style={{ filter: `${blur > .3 ? `blur(${blur.toFixed(1)}px) ` : ''}saturate(1.2) contrast(1.1) brightness(1.08)` }}>
        {LAYERS.map((L) => { const o = L.vis(cam.z); if (o <= 0) return null; const f = Math.pow(2, ZR - L.z);
          return <Img key={L.z} src={staticFile(L.src)} style={{ position: 'absolute', left: sx(L.x0 * f), top: sy(L.y0 * f), width: L.w * f * s, height: L.h * f * s, opacity: o, maxWidth: 'none' }} />; })}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: 'radial-gradient(90% 70% at 50% 45%, rgba(4,11,34,0) 45%, rgba(4,11,34,.55))' }} />
      {orrO > 0 && <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: orrO }}>
        <path d={orrD} stroke={C.yellow} strokeWidth={10} fill="none" opacity={.25} strokeLinecap="round" />
        <path d={orrD} stroke={C.yellow} strokeWidth={4} fill="none" strokeLinecap="round" /></svg>}
      {orrO > 0 && <div style={{ position: 'absolute', left: sx(hyd[0]), top: sy(hyd[1]), transform: 'translate(-50%,-50%)', opacity: orrO, fontFamily: F, fontWeight: 900, fontSize: 64,
        color: '#fff', letterSpacing: '.14em', textShadow: SH }}>HYDERABAD</div>}
      {lab > 0 && [['Kollur', kol], ['Tellapur', tel]].map(([n, p]) => { const q = p as [number, number]; return (
        <div key={n as string} style={{ position: 'absolute', left: sx(q[0]), top: sy(q[1]), transform: `translate(-50%,-50%) scale(${.8 + .2 * lab})`, opacity: lab, ...glass,
          borderRadius: 999, padding: '8px 24px', fontFamily: F, fontWeight: 700, fontSize: 32, color: '#fff' }}>{n as string}</div>); })}
      {pin > 0 && <>
        <div style={{ position: 'absolute', left: 540 - 160 * rip, top: FY - 60 * rip, width: 320 * rip, height: 120 * rip, borderRadius: '50%', border: `5px solid ${C.yellow}`, opacity: 1 - rip }} />
        <svg width={120} height={150} viewBox="0 0 24 30" style={{ position: 'absolute', left: 480, top: FY - 150 - 260 * (1 - eIn(pin)), filter: 'drop-shadow(0 12px 14px rgba(0,0,0,.5))' }}>
          <path d="M12 0C5.4 0 0 5.4 0 12c0 9 12 18 12 18s12-9 12-18C24 5.4 18.6 0 12 0z" fill={C.red} /><circle cx={12} cy={12} r={5} fill="#fff" /></svg>
        <div style={{ position: 'absolute', left: 540, top: FY - 210, transform: `translate(-50%,-100%) scale(${back(ramp(t, 20.8, 21.05))})`, transformOrigin: '50% 100%', background: '#fff',
          borderRadius: 18, padding: '10px 24px', fontFamily: F, fontWeight: 800, fontSize: 34, color: C.ink, whiteSpace: 'nowrap', boxShadow: '0 12px 30px rgba(0,0,0,.4)' }}>Your location</div>
      </>}
      <div style={{ position: 'absolute', left: 70, right: 70, top: 1330, height: 300, borderRadius: 44, ...glass, transform: `translateY(${500 * (1 - card)}px)`, padding: '34px 44px', fontFamily: F }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
          <span style={{ fontWeight: 700, fontSize: 36, color: 'rgba(255,255,255,.8)' }}>Your budget</span>
          <span style={{ fontWeight: 900, fontSize: 84, color: C.yellow, letterSpacing: '-0.02em', fontVariantNumeric: 'tabular-nums' }}>₹ {val.toFixed(2)} Cr</span>
        </div>
        <div style={{ position: 'relative', marginTop: 34, height: 18, borderRadius: 9, background: 'rgba(255,255,255,.18)' }}>
          <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${(val - .3) / 1.3 * 100}%`, borderRadius: 9, background: `linear-gradient(90deg, ${C.sky}, ${C.yellow})` }} />
          <div style={{ position: 'absolute', left: `calc(${(val - .3) / 1.3 * 100}% - 26px)`, top: -17, width: 52, height: 52, borderRadius: '50%', background: '#fff', boxShadow: '0 6px 18px rgba(0,0,0,.4)' }} />
        </div>
      </div>
      <div style={{ position: 'absolute', right: 24, bottom: 18, fontFamily: F, fontSize: 16, color: 'rgba(255,255,255,.55)' }}>Imagery: Esri, Maxar, Earthstar Geographics · © OpenStreetMap</div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- shortlist: a moving row of real project clips; two get picked and come forward
const Shortlist: React.FC<{ t: number }> = ({ t }) => {
  const items: [string, boolean, number][] = [['clips/sage_villa.mp4', true, 22.0], ['clips/px_tower.mp4', false, 0], ['clips/sage_pool.mp4', true, 22.4], ['clips/px_project.mp4', false, 0]];
  const pan = 300 - 600 * eio(ramp(t, 21.4, 22.9)), gather = eio(ramp(t, 22.95, 23.45)), drop = eIn(ramp(t, 22.9, 23.3));
  return (
    <AbsoluteFill>
      <Stage t={t} />
      <AbsoluteFill style={{ perspective: 1600 }}>
        {items.map(([src, keep, at], i) => {
          const u = eoX(ramp(t, 21.4 + i * .06, 21.8 + i * .06)), sel = keep ? eoX(ramp(t, at, at + .3)) : 0, dim = keep ? 0 : ramp(t, 22.3, 22.6);
          const bx = 540 + (i - 1.5) * 470 + pan, fx = i === 0 ? 540 - 232 : 540 + 232;
          const x = keep ? lerp(bx, fx, gather) : bx, y = 820 + (keep ? -30 * gather : 1100 * drop), ry = -(x - 540) / 540 * 16 * (1 - gather);
          return (
            <div key={src} style={{ position: 'absolute', left: x - 215, top: y - 330, width: 430, height: 660, borderRadius: 36, overflow: 'hidden', opacity: clamp(u * 2) * (1 - .55 * dim),
              transform: `translateY(${200 * (1 - u)}px) rotateY(${ry}deg) scale(${(.9 + .1 * u) * (1 + .06 * sel - .06 * dim)})`, boxShadow: '0 40px 90px rgba(0,0,0,.55)',
              outline: sel > 0 ? `${7 * sel}px solid ${C.green}` : undefined, outlineOffset: -7 }}>
              <div style={{ position: 'absolute', inset: 0, filter: `grayscale(${dim})` }}><Vid src={src} from={21.4} dur={2.6} /></div>
              {sel > 0 && <div style={{ position: 'absolute', left: 20, bottom: 22, display: 'flex', gap: 12, alignItems: 'center', background: C.green, borderRadius: 18, padding: '10px 20px 10px 10px',
                transform: `scale(${back(ramp(t, at, at + .3))})`, transformOrigin: 'left' }}><Tick ok size={44} /><span style={{ fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff' }}>Shortlisted</span></div>}
            </div>
          );
        })}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- negotiation -> registration, all handled (over real signing footage)
const Steps: React.FC<{ t: number }> = ({ t }) => {
  const steps: [string, number][] = [['Price negotiation', 24.0], ['Documentation', 24.3], ['Registration', 24.55]];
  const pan = eoX(ramp(t, 23.92, 24.3)), fill = eio(ramp(t, 24.0, 24.6));
  return (
    <AbsoluteFill>
      <Foot src="clips/px_contract.mp4" t={t} t0={23.92} t1={26.34} skip={0.5} bright={.62} z0={1.08} z1={1.18} />
      <div style={{ position: 'absolute', left: 90, right: 90, top: 300, height: 700, borderRadius: 48, ...glass, transform: `translateY(${300 * (1 - pan)}px)`, opacity: clamp(pan * 2) }}>
        <div style={{ position: 'absolute', left: 107, top: 150, width: 10, height: 400, borderRadius: 5, background: 'rgba(255,255,255,.2)' }}>
          <div style={{ width: '100%', height: `${fill * 100}%`, borderRadius: 5, background: C.green, boxShadow: '0 0 20px rgba(34,197,94,.8)' }} /></div>
        {steps.map(([s, at], i) => { const d = t >= at; return (
          <div key={s} style={{ position: 'absolute', left: 52, top: 90 + i * 200, display: 'flex', alignItems: 'center', gap: 36 }}>
            <div style={{ transform: `scale(${d ? back(ramp(t, at, at + .25)) : 1})` }}>{d ? <Tick ok size={120} /> :
              <div style={{ width: 120, height: 120, borderRadius: '50%', background: 'rgba(255,255,255,.12)', border: '5px solid rgba(255,255,255,.5)' }} />}</div>
            <span style={{ fontFamily: F, fontWeight: 800, fontSize: 54, color: d ? '#fff' : 'rgba(255,255,255,.55)' }}>{s}</span>
          </div>); })}
      </div>
      <Stamp t={t} at={25.76} x={540} y={1130} text="BRIDL360 handles it" col={C.yellow} fg={C.ink} size={66} rot={-5} box />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- "one contact, the whole process easy": the user's handshake clip (AI-upscaled x4 from 568x314)
const Deal: React.FC<{ t: number }> = ({ t }) => {
  const u = ramp(t, 26.34, 28.62);
  return (
    <AbsoluteFill style={{ background: '#0E8FB0' }}>
      <AbsoluteFill style={{ filter: 'blur(60px) saturate(1.1) brightness(1.1)', transform: 'scale(1.6)' }}><Vid src="clips/deal_up.mp4" from={26.34} dur={2.3} skip={0.3} /></AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 280, height: 1300, overflow: 'hidden', transform: `scale(${1.0 + .08 * u})`, transformOrigin: '45% 40%',
        maskImage: 'linear-gradient(to bottom, transparent, #000 8%, #000 90%, transparent)', WebkitMaskImage: 'linear-gradient(to bottom, transparent, #000 8%, #000 90%, transparent)' }}>
        <div style={{ position: 'absolute', top: 0, height: 1300, width: 1342, left: 540 - 0.45 * 1342 }}><Vid src="clips/deal_up.mp4" from={26.34} dur={2.3} skip={0.3} /></div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- closing talking head with the EASY comment bar
const Closing: React.FC<{ t: number }> = ({ t }) => {
  const a = eoX(ramp(t, 29.7, 29.95)), n = t >= 30.02 ? Math.min(4, 1 + Math.floor(4 * ramp(t, 30.02, 30.42))) : 0, typed = 'EASY'.slice(0, n), sent = t >= 30.84, sp = ramp(t, 30.84, 31.1);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${1.02 + .06 * ramp(t, 28.62, 32.45)})` }}><Vid src="clips/th_end.mp4" from={28.4} dur={4.3} /></AbsoluteFill>
      {a > 0 && (
        <div style={{ position: 'absolute', left: 70, right: 130, top: 1450, height: 116, borderRadius: 58, background: 'rgba(255,255,255,.97)', display: 'flex', alignItems: 'center',
          padding: '0 18px 0 22px', gap: 18, transform: `translateY(${160 * (1 - a)}px)`, opacity: clamp(a * 2), boxShadow: '0 16px 40px rgba(0,0,0,.45)' }}>
          <div style={{ width: 72, height: 72, borderRadius: '50%', background: `linear-gradient(135deg, ${C.sky}, ${C.blue})`, flex: 'none' }} />
          <div style={{ flex: 1, fontFamily: F, fontWeight: 800, fontSize: 48, color: typed ? C.ink : 'rgba(11,18,32,.4)' }}>
            {sent ? <span>EASY <span style={{ fontWeight: 500, fontSize: 28, color: '#6B7280' }}>· just now</span></span> : (typed ? typed + (Math.floor(t * 6) % 2 ? '|' : '') : 'Add a comment…')}
          </div>
          <div style={{ width: 84, height: 84, borderRadius: '50%', background: sent ? C.green : C.blue, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 + .3 * Math.sin(Math.PI * sp)})` }}>
            <svg width={38} height={38} viewBox="0 0 24 24"><path d={sent ? 'M4 12.5l5 5L20 6.5' : 'M3 11.5L21 3l-8.5 18-2.2-7.3L3 11.5z'} fill={sent ? 'none' : '#fff'} stroke={sent ? '#fff' : 'none'} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" /></svg>
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- shot list: hard cuts on spoken beats, each shot enters already moving
type Enter = 'cut' | 'L' | 'U' | 'D' | 'Z' | 'flash' | 'glitch';
type Shot = { t0: number; t1: number; enter: Enter; node: (t: number) => React.ReactNode };
const SHOTS: Shot[] = [
  { t0: 0.00, t1: 0.95, enter: 'cut', node: (t) => <THOpen t={t} /> },
  { t0: 0.95, t1: 1.30, enter: 'Z', node: (t) => <Insert t={t} t0={0.95} t1={1.30} img="img/jiosim.webp" /> },
  { t0: 1.30, t1: 1.66, enter: 'glitch', node: (t) => <Insert t={t} t0={1.30} t1={1.66} img="img/nosignal.webp" noise /> },
  { t0: 1.66, t1: 3.00, enter: 'L', node: (t) => <AmbaniCall t={t} /> },
  { t0: 3.00, t1: 3.80, enter: 'flash', node: (t) => <THPunch t={t} /> },
  { t0: 3.80, t1: 7.20, enter: 'U', node: (t) => <Service t={t} /> },
  { t0: 7.20, t1: 8.45, enter: 'Z', node: (t) => <Foot src="clips/hyd_charminar.mp4" t={t} t0={7.2} t1={8.45} rate={1.2} z0={1.0} z1={1.2} /> },
  { t0: 8.45, t1: 10.16, enter: 'L', node: (t) => <Foot src="clips/px_pitch.mp4" t={t} t0={8.45} t1={10.16} skip={0.6} z0={1.06} z1={1.16} ox="60% 40%" /> },
  { t0: 10.16, t1: 12.82, enter: 'Z', node: (t) => <Project t={t} /> },
  { t0: 12.82, t1: 14.55, enter: 'glitch', node: (t) => <Cons t={t} /> },
  { t0: 14.55, t1: 17.10, enter: 'D', node: (t) => <Confusion t={t} /> },
  { t0: 17.10, t1: 19.46, enter: 'flash', node: (t) => <Advisor t={t} /> },
  { t0: 19.46, t1: 21.40, enter: 'cut', node: (t) => <MapBudget t={t} /> },
  { t0: 21.40, t1: 23.92, enter: 'L', node: (t) => <Shortlist t={t} /> },
  { t0: 23.92, t1: 26.34, enter: 'U', node: (t) => <Steps t={t} /> },
  { t0: 26.34, t1: 28.62, enter: 'L', node: (t) => <Deal t={t} /> },
  { t0: 28.62, t1: 32.45, enter: 'Z', node: (t) => <Closing t={t} /> },
  { t0: 32.45, t1: DUR, enter: 'Z', node: (t) => <Vid src="clips/bridl_end.mp4" from={32.45} dur={3.0} /> },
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
  const endCard = t >= 32.45;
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
