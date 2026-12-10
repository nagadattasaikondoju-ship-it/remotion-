// BRIDL360 Reel 2, animated cut (10 Dec 2026). Talking head opens (to his eyebrow raise on "Ledu kada") and closes (the EASY ask);
// everything between is full-screen animation or clips, timed to the spoken words. Voice and music are mixed outside (make_audio.py).
import React from 'react';
import { AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion';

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
const eo = (u: number) => 1 - Math.pow(1 - clamp(u), 3);
const eio = (u: number) => { u = clamp(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
const back = (u: number, k = 1.6) => { u = clamp(u); return 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2); };
const pop = (t: number, t0: number, d = 0.28) => back(ramp(t, t0, t0 + d));
const inOut = (t: number, a: number, b: number, fi = 0.18, fo = 0.18) => Math.min(ramp(t, a, a + fi), 1 - ramp(t, b - fo, b));

const Vid: React.FC<{ src: string; from: number; dur: number; style?: React.CSSProperties; rate?: number }> = ({ src, from, dur, style, rate }) => (
  <Sequence from={Math.round(from * FPS)} durationInFrames={Math.round(dur * FPS) + 2} layout="none">
    <OffthreadVideo src={staticFile(src)} muted playbackRate={rate ?? 1} style={{ width: '100%', height: '100%', objectFit: 'cover', ...style }} />
  </Sequence>
);

// brand board behind the animated scenes: deep blue gradient + faint grid (the end card's world)
const Board: React.FC<{ t: number; gray?: number }> = ({ t, gray = 0 }) => (
  <AbsoluteFill style={{ background: `radial-gradient(120% 80% at 50% 35%, ${C.sky} 0%, ${C.blue} 45%, ${C.navy} 100%)`, filter: `grayscale(${gray})` }}>
    <AbsoluteFill style={{ opacity: .14, backgroundImage: 'linear-gradient(rgba(255,255,255,.5) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.5) 1px, transparent 1px)',
      backgroundSize: '90px 90px', backgroundPosition: `${(t * 12) % 90}px ${(t * 20) % 90}px` }} />
  </AbsoluteFill>
);
const Card: React.FC<{ x: number; y: number; w: number; h: number; s?: number; r?: number; rot?: number; o?: number; children?: React.ReactNode; bg?: string; shadow?: boolean }> =
  ({ x, y, w, h, s = 1, r = 34, rot = 0, o = 1, children, bg = C.white, shadow = true }) => (
    <div style={{ position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, borderRadius: r, background: bg, overflow: 'hidden', opacity: o,
      transform: `scale(${s}) rotate(${rot}deg)`, boxShadow: shadow ? '0 30px 80px rgba(0,0,0,.45)' : undefined }}>{children}</div>
  );
const Tick: React.FC<{ ok: boolean; size?: number }> = ({ ok, size = 64 }) => (
  <div style={{ width: size, height: size, borderRadius: '50%', background: ok ? C.green : C.red, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none' }}>
    <svg width={size * .55} height={size * .55} viewBox="0 0 24 24"><path d={ok ? 'M4 12.5l5 5L20 6.5' : 'M6 6l12 12M18 6L6 18'} stroke="#fff" strokeWidth={3.4} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
  </div>
);

// ---------------------------------------------------------------- captions: series style (small line + big keyword, red = problem, yellow = answer)
type Cap = { t0: number; t1: number; pre?: string; key: string; post?: string; kt: number; col: string; y?: number };
const TH = 1170, AN = 1440;          // caption centre on the talking head / on the animations
const CAPS: Cap[] = [
  { t0: 0.0, t1: 1.70, pre: 'Mee Jio SIM ki', key: 'problem', post: 'vosthe', kt: 1.02, col: C.red, y: TH },
  { t0: 1.70, t1: 2.85, key: 'Ambani', post: 'ki phone chestara?', kt: 1.74, col: C.yellow, y: TH },
  { t0: 2.85, t1: 3.75, key: 'Ledu', post: 'kada', kt: 2.88, col: C.red, y: TH + 120 },
  { t0: 4.24, t1: 5.56, pre: 'Jio', key: 'Service Center', post: 'ki veltaru', kt: 4.42, col: C.yellow },
  { t0: 5.58, t1: 7.18, pre: 'Akkada mee pani', key: 'sulabhanga', post: 'avutundi', kt: 6.14, col: C.yellow },
  { t0: 7.20, t1: 8.38, key: 'Property', post: 'kooda ante…', kt: 7.22, col: C.yellow },
  { t0: 8.40, t1: 10.16, pre: 'Direct ga', key: 'builder', post: 'daggariki velladam valla', kt: 8.96, col: C.yellow },
  { t0: 10.18, t1: 12.80, pre: 'valla project gurinchi', key: 'pros', post: 'e cheptaru', kt: 11.5, col: C.green },
  { t0: 12.82, t1: 14.50, key: 'cons', post: 'ni hide chestaru', kt: 12.84, col: C.red },
  { t0: 14.52, t1: 17.06, pre: 'So final ga', key: 'confusion', post: 'matrame migulutundi', kt: 15.36, col: C.red },
  { t0: 17.10, t1: 19.50, pre: 'Ade maa lanti', key: 'advisor', post: 'ni contact chesthe chalu', kt: 17.72, col: C.yellow },
  { t0: 19.52, t1: 21.40, key: 'budget & location', post: 'cheppandi', kt: 19.54, col: C.yellow },
  { t0: 21.42, t1: 23.90, pre: 'Manchi projects', key: 'shortlist', post: 'chesi chupistamu', kt: 22.14, col: C.yellow },
  { t0: 23.92, t1: 26.32, pre: 'Negotiation nundi registration varaku', key: 'anni maave', kt: 25.22, col: C.yellow },
  { t0: 26.34, t1: 28.56, pre: 'Oka contact, mottam process', key: 'easy', kt: 27.96, col: C.yellow },
  { t0: 28.60, t1: 31.30, pre: 'Illu konali ante,', key: "'EASY'", post: 'ani comment cheyandi', kt: 30.02, col: C.yellow, y: TH },
  { t0: 31.32, t1: 32.45, key: "we'll get in touch", kt: 31.34, col: C.white, y: TH },
];
const Captions: React.FC<{ t: number }> = ({ t }) => {
  const c = CAPS.find((x) => t >= x.t0 && t < x.t1); if (!c) return null;
  const a = ramp(t, c.t0, c.t0 + 4 / FPS), k = pop(t, c.kt - 2 / FPS, .22), out = 1 - ramp(t, c.t1 - 3 / FPS, c.t1);
  const big = c.key.length > 12 ? 104 : 150;
  const sh = '0 6px 26px rgba(0,0,0,.55), 0 2px 4px rgba(0,0,0,.5)';
  return (
    <div style={{ position: 'absolute', left: 60, right: 120, top: (c.y ?? AN) - 170, height: 340, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
      opacity: out, fontFamily: F, textAlign: 'center' }}>
      {c.pre && <div style={{ fontWeight: 600, fontSize: 42, color: C.white, opacity: a, textShadow: sh, lineHeight: 1.1 }}>{c.pre}</div>}
      <div style={{ fontWeight: 900, fontSize: big, lineHeight: 1.02, letterSpacing: '-0.03em', color: c.col, transform: `scale(${0.6 + 0.4 * k})`, opacity: clamp(k * 2),
        textShadow: sh, WebkitTextStroke: c.col === C.white ? undefined : '2px rgba(0,0,0,.15)' }}>{c.key}</div>
      {c.post && <div style={{ fontWeight: 600, fontSize: 42, color: C.white, opacity: a, textShadow: sh, lineHeight: 1.1 }}>{c.post}</div>}
    </div>
  );
};

// ---------------------------------------------------------------- S0: talking head (opening) with phone pop-ups, punch-in on the eyebrow raise
const Opening: React.FC<{ t: number }> = ({ t }) => {
  if (t > 3.8) return null;
  const z = 1 + 0.42 * eio(ramp(t, 2.85, 3.05));                   // punch-in on "Ledu kada" (hides the jump cut at 3.0)
  const bw = t >= 2.85 ? 1 : 0;
  const sim = inOut(t, 0.45, 1.74, .2, .12), ns = ramp(t, 1.08, 1.16), call = inOut(t, 1.72, 2.86, .2, .1);
  const glitch = t > 1.06 && t < 1.2 ? (Math.floor(t * 60) % 2 ? 14 : -14) : 0;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: '63% 41%', filter: `grayscale(${bw}) contrast(${1 + .1 * bw})` }}>
        {t < 3.0 ? <Vid src="clips/th_open_a.mp4" from={0} dur={3.05} /> : <Vid src="clips/th_open_b.mp4" from={3.0} dur={0.9} />}
      </AbsoluteFill>
      {sim > 0 && (
        <Card x={540} y={520} w={470} h={600} s={0.5 + 0.5 * pop(t, .45)} o={sim} rot={-3}>
          <Img src={staticFile('img/jiosim.webp')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', opacity: 1 - ns }} />
          <Img src={staticFile('img/nosignal.webp')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', opacity: ns, transform: `translateX(${glitch}px)` }} />
        </Card>
      )}
      {call > 0 && (
        <Card x={540} y={520} w={520} h={640} s={0.6 + 0.4 * pop(t, 1.72)} o={call} r={48} bg="#111827">
          <div style={{ position: 'absolute', top: 40, width: '100%', textAlign: 'center', fontFamily: F, color: '#9CA3AF', fontSize: 30, fontWeight: 500 }}>calling…</div>
          <div style={{ position: 'absolute', top: 90, width: '100%', textAlign: 'center', fontFamily: F, color: '#fff', fontSize: 46, fontWeight: 700 }}>Mukesh Ambani</div>
          {[0, 1, 2].map((i) => { const u = ((t - 1.72) * 0.9 + i / 3) % 1; return (
            <div key={i} style={{ position: 'absolute', left: 260 - 140 - 90 * u, top: 330 - 140 - 90 * u, width: 280 + 180 * u, height: 280 + 180 * u, borderRadius: '50%',
              border: '3px solid rgba(34,197,94,.7)', opacity: 1 - u }} />); })}
          <div style={{ position: 'absolute', left: 120, top: 190, width: 280, height: 280, borderRadius: '50%', overflow: 'hidden', border: '4px solid #fff' }}>
            <Vid src="clips/ambani.mp4" from={1.72} dur={1.2} style={{ objectPosition: '30% 30%' }} />
          </div>
          <div style={{ position: 'absolute', bottom: 50, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 120 }}>
            <div style={{ width: 96, height: 96, borderRadius: '50%', background: C.red, transform: `rotate(135deg)`, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <svg width={48} height={48} viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.6 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.6 3.6a1 1 0 01-.25 1z" fill="#fff" /></svg>
            </div>
          </div>
        </Card>
      )}
      {t >= 2.85 && t < 2.95 && <AbsoluteFill style={{ background: '#fff', opacity: 1 - ramp(t, 2.85, 2.95) }} />}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S1: service centre fixes it (phone: no service -> full bars, "problem solved")
const Service: React.FC<{ t: number }> = ({ t }) => {
  const a = eo(ramp(t, 3.75, 4.05)), bars = Math.floor(clamp((t - 5.75) / 0.25, 0, 4) + (t >= 5.75 ? 1 : 0));
  const ok = pop(t, 6.14), store = pop(t, 4.30);
  return (
    <AbsoluteFill>
      <Board t={t} />
      <Card x={540} y={700} w={520} h={900} r={70} s={0.85 + 0.15 * a} bg="#0B1220">
        <div style={{ position: 'absolute', top: 30, left: 40, right: 40, display: 'flex', justifyContent: 'space-between', fontFamily: F, color: '#fff', fontSize: 30, fontWeight: 600 }}>
          <span>{bars ? 'Jio 5G' : 'No Service'}</span>
          <span style={{ display: 'flex', gap: 6, alignItems: 'flex-end' }}>{[0, 1, 2, 3].map((i) => <span key={i} style={{ width: 12, height: 14 + i * 8, borderRadius: 3, background: i < bars ? C.green : '#374151' }} />)}</span>
        </div>
        <div style={{ position: 'absolute', top: 170, left: 0, right: 0, display: 'flex', justifyContent: 'center', transform: `scale(${store})`, opacity: clamp(store) }}>
          <div style={{ width: 380, borderRadius: 30, background: '#fff', padding: 30, textAlign: 'center', fontFamily: F }}>
            <div style={{ width: 120, height: 120, margin: '0 auto', borderRadius: 28, background: '#E11D2E', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <svg width={70} height={70} viewBox="0 0 24 24"><path d="M3 9l1.5-5h15L21 9M3 9h18v11H3zM9 20v-6h6v6" stroke="#fff" strokeWidth={1.8} fill="none" strokeLinejoin="round" /></svg>
            </div>
            <div style={{ marginTop: 18, fontSize: 38, fontWeight: 800, color: C.ink }}>Service Center</div>
            <div style={{ fontSize: 26, fontWeight: 500, color: '#6B7280' }}>experts handle it</div>
          </div>
        </div>
        {ok > 0 && (
          <div style={{ position: 'absolute', bottom: 120, left: 40, right: 40, borderRadius: 26, background: C.green, padding: '24px 28px', display: 'flex', gap: 18, alignItems: 'center',
            transform: `translateY(${60 * (1 - ok)}px)`, opacity: clamp(ok) }}>
            <Tick ok size={60} /><span style={{ fontFamily: F, fontSize: 36, fontWeight: 800, color: '#fff' }}>Problem solved</span>
          </div>
        )}
      </Card>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S3/S4/S5: the builder's brochure, pros, hidden cons, confusion (B&W from "cons")
const Brochure: React.FC<{ t: number }> = ({ t }) => {
  const gray = ramp(t, 12.80, 12.86);
  const a = eo(ramp(t, 8.40, 8.75));
  const pros = ['Prime location', 'Luxury amenities', 'Best price'], cons = ['Legal issues', 'Hidden charges', 'Possession delays'];
  const conf = ramp(t, 14.5, 14.9);
  const shake = t > 14.5 && t < 17.05 ? Math.sin(t * 40) * 3 : 0;
  return (
    <AbsoluteFill style={{ filter: `grayscale(${gray})` }}>
      <AbsoluteFill style={{ filter: 'blur(10px) brightness(.45)', transform: 'scale(1.1)' }}><Vid src="clips/hyd_flyover.mp4" from={8.4} dur={8.7} rate={0.19} /></AbsoluteFill>
      {/* builder's glossy brochure */}
      <Card x={540 + shake} y={620} w={760} h={720} s={(0.8 + 0.2 * a) * (1 - 0.25 * conf)} rot={-2 + 6 * conf} o={1 - 0.6 * conf} bg="linear-gradient(160deg,#fef3c7,#fde68a 40%,#f59e0b)">
        <div style={{ position: 'absolute', top: 36, left: 44, fontFamily: F, fontWeight: 900, fontSize: 50, color: C.ink, letterSpacing: '-0.02em' }}>DREAM PROJECT</div>
        <div style={{ position: 'absolute', top: 100, left: 46, fontFamily: F, fontWeight: 600, fontSize: 26, color: '#78350F' }}>by the builder · launch offer</div>
        <svg width={760} height={300} style={{ position: 'absolute', top: 150 }} viewBox="0 0 760 300">
          {[[60, 120, 90, 180], [170, 60, 110, 240], [300, 100, 90, 200], [410, 30, 120, 270], [550, 90, 90, 210], [650, 140, 70, 160]].map(([x, y, w, h], i) => (
            <g key={i}><rect x={x} y={y} width={w} height={h} rx={6} fill="#1E3A8A" opacity={.85} />
              {Array.from({ length: Math.floor(h / 30) }).map((_, j) => <rect key={j} x={x + 12} y={y + 14 + j * 30} width={w - 24} height={12} rx={2} fill="#FDE68A" opacity={.8} />)}</g>))}
        </svg>
        <div style={{ position: 'absolute', top: 470, left: 44, right: 44, display: 'flex', flexDirection: 'column', gap: 16 }}>
          {pros.map((p, i) => { const u = pop(t, 11.5 + i * .22); return (
            <div key={p} style={{ display: 'flex', gap: 18, alignItems: 'center', opacity: clamp(u), transform: `translateX(${-40 * (1 - u)}px)` }}>
              <Tick ok size={52} /><span style={{ fontFamily: F, fontSize: 38, fontWeight: 800, color: C.ink }}>{p}</span></div>); })}
        </div>
      </Card>
      {/* the cons: slide up, then get redacted and stamped HIDDEN */}
      {t >= 12.8 && t < 14.6 && (
        <div style={{ position: 'absolute', left: 140, right: 140, top: 1020, display: 'flex', flexDirection: 'column', gap: 18, opacity: 1 - conf }}>
          {cons.map((c, i) => { const u = pop(t, 12.86 + i * .14), red = eio(ramp(t, 13.5 + i * .12, 13.75 + i * .12)); return (
            <div key={c} style={{ position: 'relative', display: 'flex', gap: 18, alignItems: 'center', background: '#fff', borderRadius: 20, padding: '16px 22px', opacity: clamp(u),
              transform: `translateY(${50 * (1 - u)}px)` }}>
              <Tick ok={false} size={50} /><span style={{ fontFamily: F, fontSize: 36, fontWeight: 800, color: C.red }}>{c}</span>
              <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${red * 100}%`, background: '#000', borderRadius: 20 }} />
            </div>); })}
          {t > 13.95 && (
            <div style={{ position: 'absolute', left: '50%', top: '50%', transform: `translate(-50%,-50%) rotate(-12deg) scale(${1.6 - 0.6 * eo(ramp(t, 13.95, 14.12))})`,
              opacity: ramp(t, 13.95, 14.02), border: `8px solid ${C.red}`, borderRadius: 18, padding: '6px 34px', fontFamily: F, fontWeight: 900, fontSize: 96, color: C.red, letterSpacing: '0.06em' }}>HIDDEN</div>
          )}
        </div>
      )}
      {/* confusion: brochures and question marks everywhere */}
      {conf > 0 && Array.from({ length: 9 }).map((_, i) => {
        const ang = i * 40 + (t - 14.5) * (i % 2 ? 22 : -18), r = 330 + 60 * Math.sin(i * 1.7 + t * 2), u = pop(t, 14.55 + i * .07);
        const x = 540 + r * Math.cos(ang * Math.PI / 180), y = 760 + r * 1.15 * Math.sin(ang * Math.PI / 180);
        return i % 3 === 0
          ? <div key={i} style={{ position: 'absolute', left: x - 60, top: y - 90, fontFamily: F, fontWeight: 900, fontSize: 170, color: '#fff', transform: `scale(${u}) rotate(${(i - 4) * 8}deg)`, textShadow: '0 8px 30px rgba(0,0,0,.6)' }}>?</div>
          : <Card key={i} x={x} y={y} w={230} h={300} r={20} s={u * .9} rot={(i - 4) * 9 + Math.sin(t * 3 + i) * 6} bg="linear-gradient(160deg,#fff,#e5e7eb)">
              <div style={{ margin: 22, height: 120, borderRadius: 12, background: '#cbd5e1' }} />
              <div style={{ margin: '0 22px', fontFamily: F, fontWeight: 800, fontSize: 34, color: C.ink }}>₹ ??</div>
              <div style={{ margin: '10px 22px', height: 14, borderRadius: 7, background: '#cbd5e1' }} /><div style={{ margin: '0 22px', height: 14, width: 120, borderRadius: 7, background: '#cbd5e1' }} />
            </Card>;
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S6: the advisor (colour returns)
const Advisor: React.FC<{ t: number }> = ({ t }) => {
  const a = pop(t, 17.12, .4), call = t >= 18.26, cu = pop(t, 18.26);
  return (
    <AbsoluteFill>
      <Board t={t} />
      <AbsoluteFill style={{ background: '#fff', opacity: 0.8 * (1 - ramp(t, 17.06, 17.4)) }} />
      <Card x={540} y={700} w={700} h={820} s={a} r={50}>
        <div style={{ position: 'absolute', top: 60, left: 0, right: 0, display: 'flex', justifyContent: 'center' }}>
          <div style={{ width: 300, height: 300, borderRadius: '50%', background: `linear-gradient(160deg, ${C.sky}, ${C.blue})`, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Img src={staticFile('img/bridl_mark.png')} style={{ width: 180 }} />
          </div>
        </div>
        <div style={{ position: 'absolute', top: 400, width: '100%', textAlign: 'center', fontFamily: F }}>
          <div style={{ fontWeight: 900, fontSize: 64, color: C.blue, letterSpacing: '0.12em' }}>BRIDL360</div>
          <div style={{ fontWeight: 600, fontSize: 32, color: '#6B7280' }}>your property advisor</div>
        </div>
        <div style={{ position: 'absolute', bottom: 60, left: 80, right: 80, height: 110, borderRadius: 55, background: call ? C.green : C.blue, display: 'flex', alignItems: 'center',
          justifyContent: 'center', gap: 18, transform: `scale(${call ? 0.9 + 0.1 * cu : 1})` }}>
          <svg width={46} height={46} viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.6 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.6 3.6a1 1 0 01-.25 1z" fill="#fff" /></svg>
          <span style={{ fontFamily: F, fontWeight: 800, fontSize: 40, color: '#fff' }}>{call ? 'Connected' : 'Contact'}</span>
        </div>
      </Card>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S7: budget + location
const BudgetLoc: React.FC<{ t: number }> = ({ t }) => {
  const a = eo(ramp(t, 19.5, 19.8)), knob = eio(ramp(t, 19.6, 20.3)), pin = pop(t, 20.06, .35), rip = ramp(t, 20.2, 21.0);
  return (
    <AbsoluteFill>
      <Board t={t} />
      <Card x={540} y={560} w={900} h={640} s={0.9 + 0.1 * a} r={40}>
        <Img src={staticFile('img/hyd_map.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${2.2 - 0.25 * a})`, filter: 'saturate(1.2) brightness(1.2)' }} />
        <div style={{ position: 'absolute', left: 450 - 110 * rip, top: 360 - 110 * rip * .5, width: 220 * rip, height: 110 * rip, borderRadius: '50%', border: `4px solid ${C.yellow}`, opacity: 1 - rip }} />
        <svg width={110} height={140} viewBox="0 0 24 30" style={{ position: 'absolute', left: 395, top: 220 - 200 * (1 - clamp(pin)), transform: `scale(${pin})` }}>
          <path d="M12 0C5.4 0 0 5.4 0 12c0 9 12 18 12 18s12-9 12-18C24 5.4 18.6 0 12 0z" fill={C.red} /><circle cx={12} cy={12} r={5} fill="#fff" /></svg>
        <div style={{ position: 'absolute', left: 30, top: 30, background: 'rgba(255,255,255,.95)', borderRadius: 16, padding: '10px 20px', fontFamily: F, fontWeight: 800, fontSize: 32, color: C.ink }}>📍 Your location</div>
      </Card>
      <Card x={540} y={1040} w={900} h={190} s={0.9 + 0.1 * a} r={36}>
        <div style={{ position: 'absolute', left: 40, top: 26, fontFamily: F, fontWeight: 800, fontSize: 34, color: C.ink }}>Your budget</div>
        <div style={{ position: 'absolute', left: 40, right: 40, top: 110, height: 16, borderRadius: 8, background: '#E5E7EB' }}>
          <div style={{ width: `${15 + 55 * knob}%`, height: '100%', borderRadius: 8, background: C.blue }} />
          <div style={{ position: 'absolute', left: `calc(${15 + 55 * knob}% - 24px)`, top: -16, width: 48, height: 48, borderRadius: '50%', background: '#fff', border: `6px solid ${C.blue}` }} />
        </div>
      </Card>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S8: shortlist (good projects picked for you)
const Shortlist: React.FC<{ t: number }> = ({ t }) => {
  const clips = ['clips/sage_villa.mp4', 'clips/sage_pool.mp4', 'clips/sage_club.mp4', 'clips/sage_row.mp4'];
  const keep = [true, false, true, false];
  return (
    <AbsoluteFill>
      <Board t={t} />
      {clips.map((c, i) => {
        const u = pop(t, 21.44 + i * .1), sel = ramp(t, 22.14 + i * .18, 22.3 + i * .18);
        const x = i % 2 ? 790 : 290, y = i < 2 ? 470 : 1000, dim = keep[i] ? 0 : sel;
        return (
          <Card key={c} x={x} y={y} w={460} h={480} s={u * (keep[i] ? 1 + 0.05 * sel : 1 - 0.08 * sel)} r={30} o={1 - 0.55 * dim}>
            <div style={{ position: 'absolute', inset: 0, filter: `grayscale(${dim})` }}><Vid src={c} from={21.4} dur={2.6} /></div>
            {keep[i] && sel > 0 && (
              <div style={{ position: 'absolute', left: 20, bottom: 20, display: 'flex', gap: 12, alignItems: 'center', background: C.green, borderRadius: 18, padding: '10px 18px',
                transform: `scale(${back(sel)})`, transformOrigin: 'left' }}>
                <Tick ok size={40} /><span style={{ fontFamily: F, fontWeight: 800, fontSize: 30, color: '#fff' }}>Shortlisted</span></div>
            )}
            <div style={{ position: 'absolute', inset: 0, border: keep[i] && sel > 0 ? `6px solid ${C.green}` : 'none', borderRadius: 30 }} />
          </Card>
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S9: negotiation -> registration, all handled
const Steps: React.FC<{ t: number }> = ({ t }) => {
  const steps = [['Price negotiation', 24.08], ['Documentation', 24.6], ['Registration', 24.86]] as const;
  const fill = eio(ramp(t, 24.0, 25.1)), stamp = pop(t, 25.22, .3);
  return (
    <AbsoluteFill>
      <Board t={t} />
      <div style={{ position: 'absolute', left: 230, top: 330, width: 10, height: 640, borderRadius: 5, background: 'rgba(255,255,255,.25)' }}>
        <div style={{ width: '100%', height: `${fill * 100}%`, borderRadius: 5, background: C.green }} />
      </div>
      {steps.map(([s, at], i) => { const u = pop(t, 23.94 + i * .08), d = t >= at; return (
        <div key={s} style={{ position: 'absolute', left: 170, top: 290 + i * 300, display: 'flex', alignItems: 'center', gap: 34, opacity: clamp(u), transform: `translateX(${-60 * (1 - u)}px)` }}>
          <div style={{ transform: `scale(${d ? back(ramp(t, at, at + .25)) : 1})` }}>{d ? <Tick ok size={130} /> :
            <div style={{ width: 130, height: 130, borderRadius: '50%', background: 'rgba(255,255,255,.2)', border: '6px solid rgba(255,255,255,.6)' }} />}</div>
          <div style={{ background: '#fff', borderRadius: 26, padding: '22px 34px', fontFamily: F, fontWeight: 800, fontSize: 46, color: C.ink, boxShadow: '0 20px 50px rgba(0,0,0,.35)' }}>{s}</div>
        </div>); })}
      {stamp > 0 && (
        <div style={{ position: 'absolute', left: 540, top: 1160, transform: `translate(-50%,-50%) rotate(-6deg) scale(${stamp})`, background: C.yellow, borderRadius: 20, padding: '14px 36px',
          fontFamily: F, fontWeight: 900, fontSize: 54, color: C.ink, boxShadow: '0 20px 50px rgba(0,0,0,.4)', whiteSpace: 'nowrap' }}>BRIDL360 handles it</div>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S11: closing talking head with the EASY comment bar
const Closing: React.FC<{ t: number }> = ({ t }) => {
  if (t < 28.4 || t > 32.6) return null;
  const a = ramp(t, 29.7, 29.9), n = t >= 30.02 ? Math.min(4, 1 + Math.floor(4 * ramp(t, 30.02, 30.42))) : 0, typed = 'EASY'.slice(0, n), sent = t >= 30.84, sp = ramp(t, 30.84, 31.1);
  const z = 1 + 0.06 * ramp(t, 28.4, 32.5);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${z})` }}><Vid src="clips/th_end.mp4" from={28.4} dur={4.3} /></AbsoluteFill>
      {a > 0 && (
        <div style={{ position: 'absolute', left: 80, right: 140, top: 1440, height: 110, borderRadius: 55, background: 'rgba(255,255,255,.97)', display: 'flex', alignItems: 'center',
          padding: '0 18px 0 22px', gap: 18, opacity: a, transform: `translateY(${30 * (1 - a)}px)`, boxShadow: '0 16px 40px rgba(0,0,0,.45)' }}>
          <div style={{ width: 70, height: 70, borderRadius: '50%', background: `linear-gradient(135deg, ${C.sky}, ${C.blue})`, flex: 'none' }} />
          <div style={{ flex: 1, fontFamily: F, fontWeight: 800, fontSize: 46, color: typed ? C.ink : 'rgba(11,18,32,.4)' }}>
            {sent ? <span>EASY <span style={{ fontWeight: 500, fontSize: 28, color: '#6B7280' }}>· just now</span></span> : (typed || 'Add a comment…')}
          </div>
          <div style={{ width: 80, height: 80, borderRadius: '50%', background: sent ? C.green : C.blue, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 + .25 * Math.sin(Math.PI * sp)})` }}>
            <svg width={38} height={38} viewBox="0 0 24 24"><path d={sent ? 'M4 12.5l5 5L20 6.5' : 'M3 11.5L21 3l-8.5 18-2.2-7.3L3 11.5z'} fill={sent ? 'none' : '#fff'} stroke={sent ? '#fff' : 'none'} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" /></svg>
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- transitions: a 6-frame zoom-blur between scenes
const CUTS = [3.75, 7.20, 8.40, 17.10, 19.52, 21.42, 23.92, 26.34, 28.40, 32.45];
const zoomBlur = (t: number) => { let b = 0, s = 1; for (const c of CUTS) { const u = 1 - Math.abs(t - c) / (4 / FPS); if (u > 0) { b = Math.max(b, 14 * u); s = Math.max(s, 1 + .08 * u); } } return { b, s }; };

export const Reel: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const zb = zoomBlur(t);
  let scene: React.ReactNode = null;
  if (t < 3.75) scene = <Opening t={t} />;
  else if (t < 7.20) scene = <Service t={t} />;
  else if (t < 8.40) scene = (<AbsoluteFill style={{ transform: `scale(${1 + .1 * ramp(t, 7.2, 8.4)})` }}><Vid src="clips/hyd_charminar.mp4" from={7.2} dur={1.3} rate={1.2} /></AbsoluteFill>);
  else if (t < 17.10) scene = <Brochure t={t} />;
  else if (t < 19.52) scene = <Advisor t={t} />;
  else if (t < 21.42) scene = <BudgetLoc t={t} />;
  else if (t < 23.92) scene = <Shortlist t={t} />;
  else if (t < 26.34) scene = <Steps t={t} />;
  else if (t < 28.40) scene = (<AbsoluteFill style={{ transform: `scale(${1.04 + .08 * ramp(t, 26.34, 28.4)})` }}><Vid src="clips/sage_sunrise.mp4" from={26.34} dur={2.1} />
    <AbsoluteFill style={{ background: 'linear-gradient(to bottom, rgba(0,0,0,0) 50%, rgba(0,0,0,.5))' }} /></AbsoluteFill>);
  else if (t < 32.45) scene = <Closing t={t} />;
  else scene = <Vid src="clips/bridl_end.mp4" from={32.45} dur={3.0} />;
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <AbsoluteFill style={{ filter: zb.b > .2 ? `blur(${zb.b.toFixed(1)}px)` : undefined, transform: `scale(${zb.s})` }}>{scene}</AbsoluteFill>
      {t < 32.45 && <AbsoluteFill style={{ pointerEvents: 'none', background: 'linear-gradient(to bottom, rgba(0,0,0,.25), rgba(0,0,0,0) 18%, rgba(0,0,0,0) 62%, rgba(0,0,0,.45))' }} />}
      {t < 32.45 && <Captions t={t} />}
    </AbsoluteFill>
  );
};
