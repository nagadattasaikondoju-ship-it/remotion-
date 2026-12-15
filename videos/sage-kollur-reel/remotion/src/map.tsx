import React from 'react';
import { Img, staticFile } from 'remotion';
import { geo, View, world, merc, unmerc, ZR, slice, LngLat, W, H, mPerPx } from './geo';
import { PL, EV, SITE } from './timeline';
import { C, clamp, ease, ramp } from './style';

// ---------------------------------------------------------------- satellite plane (CSS 3D, the same matrix project() uses)
const LAYERS = Object.values(geo.layers).sort((a, b) => a.z - b.z);
const ORG = merc(SITE[0], SITE[1]);
export const MapPlane: React.FC<{ view: View; look: { dim: number; blur: number; night: number } }> = ({ view, look }) => {
  const z = view.cam.zoom, s = view.scale;
  const op = (lz: number) => (lz <= 13 ? 1 : lz === 14 ? ramp(z, 12.3, 12.9) : lz === 15 ? ramp(z, 13.3, 13.9) : ramp(z, 15.2, 15.8));
  const feather = 'linear-gradient(to right, transparent 0%, #000 9%, #000 91%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 9%, #000 91%, transparent 100%)';
  // Chrome rasterises a perspective-transformed layer at scale 1, so the plane's own px must be close to screen px: draw the
  // content at q layer-px per world px and fold 1/q into the matrix (same projection as view.project). q <= 4 = native z17.
  const q = Math.min(4, s * 1.35);
  const col = [0, 4, 8, 12, 1, 5, 9, 13, 2, 6, 10, 14, 3, 7, 11, 15].map((i) => view.m[i]).map((v, i) => (i < 12 ? v / q : v));
  const c = world([view.cam.lon, view.cam.lat]); const R = 4200 / s;          // world window that covers the screen at this pitch
  return (
    <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: '#0A0F0C',
      filter: `brightness(${1 - look.dim}) blur(${look.blur.toFixed(2)}px) saturate(${1 - 0.25 * look.night})` }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 0, height: 0, transformOrigin: '0 0', transform: `matrix3d(${col.join(',')})` }}>
        {LAYERS.map((L) => {
          const o = op(L.z); if (o <= 0.001) return null;
          const k = Math.pow(2, ZR - L.z);
          const lx0 = L.x0 * k - ORG[0], ly0 = L.y0 * k - ORG[1], lx1 = lx0 + L.w * k, ly1 = ly0 + L.h * k;
          const ix0 = Math.max(lx0, c[0] - R), iy0 = Math.max(ly0, c[1] - R), ix1 = Math.min(lx1, c[0] + R), iy1 = Math.min(ly1, c[1] + R);
          if (ix1 <= ix0 || iy1 <= iy0) return null;
          return (
            <div key={L.z} style={{ position: 'absolute', left: ix0 * q, top: iy0 * q, width: (ix1 - ix0) * q, height: (iy1 - iy0) * q, overflow: 'hidden', opacity: o }}>
              <Img src={staticFile(L.file)} style={{ position: 'absolute', left: (lx0 - ix0) * q, top: (ly0 - iy0) * q, width: L.w * k * q, height: L.h * k * q, maxWidth: 'none',
                WebkitMaskImage: L.z === 11 ? undefined : feather, WebkitMaskComposite: 'source-in', maskComposite: 'intersect' }} />
            </div>
          );
        })}
      </div>
      {look.night > 0 && <div style={{ position: 'absolute', inset: 0, background: `rgba(10,24,52,${0.35 * look.night})`, mixBlendMode: 'multiply' }} />}
    </div>
  );
};

// ---------------------------------------------------------------- zones from the real ORR ring (sectors around the city centre)
const CEN = world(PL.Hyderabad);
const BIN = 3, NB = 360 / BIN;
const ring = (() => {
  const r = new Array(NB).fill(0);
  for (const line of geo.orr) for (const p of line) {
    const w = world(p); const dx = w[0] - CEN[0], dy = w[1] - CEN[1];
    const a = ((Math.atan2(dy, dx) * 180) / Math.PI + 360) % 360; const i = Math.floor(a / BIN) % NB;
    r[i] = Math.max(r[i], Math.hypot(dx, dy));
  }
  for (let k = 0; k < 3; k++) for (let i = 0; i < NB; i++) if (!r[i]) r[i] = (r[(i + NB - 1) % NB] + r[(i + 1) % NB]) / 2 || r.find((v) => v) || 1;
  return r.map((_, i) => [-2, -1, 0, 1, 2].reduce((s, d) => s + r[(i + d + NB) % NB], 0) / 5);
})();
const meanR = ring.reduce((a, b) => a + b, 0) / NB;
function sector(a0: number, a1: number, k = 1.16): [number, number][] {
  const pts: [number, number][] = [[CEN[0], CEN[1]]];
  for (let a = a0; a <= a1 + 0.01; a += 1.5) {
    const aa = ((a % 360) + 360) % 360; const r = ring[Math.floor(aa / BIN) % NB] * k;
    pts.push([CEN[0] + r * Math.cos((aa * Math.PI) / 180), CEN[1] + r * Math.sin((aa * Math.PI) / 180)]);
  }
  return pts;
}
// screen angles: 0 = east, 90 = south (y down), 180 = west, 270 = north
const labelAt = (a: number, k: number): [number, number] => { const r = ring[Math.floor((((a % 360) + 360) % 360) / BIN) % NB] * k; return [CEN[0] + r * Math.cos((a * Math.PI) / 180), CEN[1] + r * Math.sin((a * Math.PI) / 180)]; };
export const ZONES = [
  { id: 'west', pts: sector(140, 222), label: 'WEST', at: labelAt(176, 0.5) },
  { id: 'north', pts: sector(222, 318), label: 'NORTH', at: labelAt(270, 0.62) },
  { id: 'east', pts: sector(318, 400), label: 'EAST', at: labelAt(359, 0.62) },
  { id: 'south', pts: sector(40, 140), label: 'SOUTH', at: labelAt(90, 0.62) },
];
const circle = (r: number): [number, number][] => Array.from({ length: 73 }, (_, i) => [CEN[0] + r * Math.cos((i * 5 * Math.PI) / 180), CEN[1] + r * Math.sin((i * 5 * Math.PI) / 180)]);
export const CENTRAL = circle(meanR * 0.3);

// ---------------------------------------------------------------- plot + villas (illustrative diorama on the real site)
// plot rectangle read off the z17 mosaic (villa grid west of the pin), sized to 20.86 acres ≈ 84,400 m²
const L17 = geo.layers['17'];
const z17 = (px: number, py: number): [number, number] => { const ll = unmerc(L17.x0 + px, L17.y0 + py, 17); return world(ll as LngLat); };
export const PLOT: [number, number][] = [z17(565, 655), z17(975, 655), z17(975, 815), z17(565, 815)];
const m15 = mPerPx(SITE[1], ZR);
export const VILLAS = (() => {
  const out: { c: [number, number]; w: number; d: number; i: number; delay: number }[] = [];
  const [a, b, , d] = PLOT; const cols = 25, rows = 7;
  const ux = [(b[0] - a[0]) / cols, (b[1] - a[1]) / cols], uy = [(d[0] - a[0]) / rows, (d[1] - a[1]) / rows];
  let n = 0;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    if (n >= 169) break;
    if ((r === 3 && c >= 10 && c <= 14)) continue;                                  // the clubhouse block in the middle (illustrative)
    const cx = a[0] + ux[0] * (c + 0.5) + uy[0] * (r + 0.5), cy = a[1] + ux[1] * (c + 0.5) + uy[1] * (r + 0.5);
    out.push({ c: [cx, cy], w: 13 / m15, d: 17 / m15, i: n, delay: 0 }); n++;
  }
  const pin = world(SITE);
  const far = Math.max(...out.map((v) => Math.hypot(v.c[0] - pin[0], v.c[1] - pin[1])));
  out.forEach((v) => (v.delay = Math.hypot(v.c[0] - pin[0], v.c[1] - pin[1]) / far));
  return out;
})();
export const CLUB: [number, number] = [(PLOT[0][0] + PLOT[2][0]) / 2 + (PLOT[1][0] - PLOT[0][0]) * 0.0, (PLOT[0][1] + PLOT[2][1]) / 2];

// ---------------------------------------------------------------- screen-space overlay (zones, ORR, routes, plot, villas)
const RT = Object.fromEntries(Object.entries(geo.routes).map(([k, r]) => [k, r.coords.map((c) => world(c))]));
const ORRW = geo.orr.map((l) => l.map((p) => world(p)));
const toD = (pts: number[][]) => pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join('') ;

const Glow: React.FC<{ d: string; color: string; w: number; o?: number }> = ({ d, color, w, o = 1 }) => (
  <g opacity={o} fill="none" strokeLinecap="round" strokeLinejoin="round">
    <path d={d} stroke={color} strokeWidth={w * 5.2} opacity={0.14} filter="url(#gb)" />
    <path d={d} stroke={color} strokeWidth={w * 2.4} opacity={0.42} filter="url(#gs)" />
    <path d={d} stroke={color} strokeWidth={w} />
    <path d={d} stroke="#FFFFFF" strokeWidth={w * 0.34} opacity={0.75} />
  </g>
);

export function routeHead(view: View, key: string, u: number): [number, number] | null {
  if (u <= 0) return null; const s = slice(RT[key] as [number, number][], u); const p = s[s.length - 1]; const q = view.projectW(p[0], p[1]); return [q[0], q[1]];
}

export const MapOverlay: React.FC<{ view: View; t: number; dim: number }> = ({ view, t, dim }) => {
  const pr = (p: number[], h = 0) => view.projectW(p[0], p[1], h);
  const poly = (pts: number[][], h = 0) => toD(pts.map((p) => pr(p, h))) + 'Z';
  const vis = 1 - 0.85 * dim;
  // zones: in at 8.36 (outline then fill), out as we fly in (11.25)
  const zIn = ramp(t, EV.zonesIn, EV.zonesIn + 0.45), zOut = 1 - ramp(t, 10.7, 11.25);
  const zo = zIn * zOut;
  const lift = ease.out(ramp(t, EV.westLift, EV.westLift + 0.45)) * zOut;
  const hWest = (22 / view.scale) * lift;
  // ORR glow: draws around from 11.32 over 0.7 s, holds through the airport beat, fades for the dive
  const orrU = ease.io(ramp(t, EV.orrGlow, EV.orrGlow + 0.7)) * (1 - ramp(t, 28.6, 29.2));
  const ru = (a: number[], tt = t) => ease.io(ramp(tt, a[0], a[1]));
  const routes: { k: string; u: number; color: string; w: number; fade: number }[] = [
    { k: 'to_orr', u: ru(EV.toOrr), color: C.aqua, w: 7, fade: 1 - ramp(t, 25.6, 26.2) },
    { k: 'fd_full', u: ru(EV.fdRoute), color: C.aqua, w: 6, fade: 1 - ramp(t, 17.8, 18.3) },
    { k: 'gachibowli_full', u: ru([EV.fdRoute[0], EV.gachiRoute[1]]), color: C.aqua, w: 6, fade: 1 - ramp(t, 17.8, 18.3) },
    { k: 'airport_full', u: ru(EV.airRoute), color: C.gold, w: 7.5, fade: 1 - ramp(t, 28.6, 29.2) },
  ];
  // plot + villas
  const plotIn = ease.out(ramp(t, EV.plot, EV.plot + 0.5)) * (1 - ramp(t, 34.0, 34.4));
  const vt = (v: { delay: number }) => ease.out(ramp(t, EV.villas[0] + v.delay * (EV.villas[1] - EV.villas[0] - 0.35), EV.villas[0] + v.delay * (EV.villas[1] - EV.villas[0] - 0.35) + 0.35));
  const villaFade = 1 - ramp(t, 34.0, 34.4);
  const boxes = plotIn > 0 ? VILLAS.map((v) => ({ v, k: vt(v), depth: pr(v.c)[2] })).filter((b) => b.k > 0.01).sort((a, b) => b.depth - a.depth) : [];
  return (
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: vis }}>
      <defs>
        <filter id="gb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" /></filter>
        <filter id="gs" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" /></filter>
        <filter id="zs" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="16" /></filter>
      </defs>
      {zo > 0 && (
        <g opacity={zo}>
          {ZONES.filter((z) => z.id !== 'west').map((z) => (
            <path key={z.id} d={poly(z.pts)} fill="rgba(246,242,234,0.07)" stroke="rgba(246,242,234,0.55)" strokeWidth={2} strokeDasharray="2 7" strokeLinecap="round" />
          ))}
          <path d={poly(CENTRAL)} fill="rgba(246,242,234,0.06)" stroke="rgba(246,242,234,0.45)" strokeWidth={2} strokeDasharray="2 7" strokeLinecap="round" />
          {/* West: extruded slab (shadow, walls, lit top) */}
          {(() => {
            const pts = ZONES[0].pts; const base = pts.map((p) => pr(p)); const top = pts.map((p) => pr(p, hWest));
            const walls = pts.map((p, i) => {
              const q = pts[(i + 1) % pts.length]; const nx = q[1] - p[1], ny = -(q[0] - p[0]); const L = Math.hypot(nx, ny) || 1;
              const lit = 0.45 + 0.4 * Math.max(0, (nx * 0.3 + ny * 0.95) / L);
              const a = base[i], b = base[(i + 1) % pts.length], c = top[(i + 1) % pts.length], d = top[i];
              return <path key={i} d={`M${a[0]},${a[1]}L${b[0]},${b[1]}L${c[0]},${c[1]}L${d[0]},${d[1]}Z`} fill={`rgb(${Math.round(20 * lit)},${Math.round(150 * lit)},${Math.round(142 * lit)})`} />;
            });
            return (
              <g>
                <path d={toD(base.map((p) => [p[0] + 10, p[1] + 26])) + 'Z'} fill="rgba(0,0,0,0.5)" filter="url(#zs)" opacity={lift} />
                {lift > 0.01 && walls}
                <path d={toD(top) + 'Z'} fill={`rgba(47,211,200,${0.18 + 0.34 * lift})`} stroke={C.aquaHi} strokeWidth={2.5} />
              </g>
            );
          })()}
          {ZONES.map((z) => {
            // label at the sector's centroid (projected), West slightly larger
            const q = pr(z.at, z.id === 'west' ? hWest : 0);
            return <text key={z.id} x={q[0]} y={q[1]} fill="#F6F2EA" fontFamily="Inter Tight" fontWeight={900} fontSize={z.id === 'west' ? 44 : 30} textAnchor="middle"
              letterSpacing="0.06em" opacity={z.id === 'west' ? 1 : 0.75} style={{ paintOrder: 'stroke', stroke: 'rgba(6,17,14,0.7)', strokeWidth: 6 }}>{z.label}</text>;
          })}
        </g>
      )}
      {orrU > 0 && ORRW.map((l, i) => <Glow key={i} d={toD(slice(l as [number, number][], 1).map((p) => pr(p)))} color={C.aqua} w={3} o={0.75 * orrU} />)}
      {routes.map((r) => r.u > 0 && r.fade > 0 && <Glow key={r.k} d={toD(slice(RT[r.k] as [number, number][], r.u).map((p) => pr(p)))} color={r.color} w={r.w} o={r.fade} />)}
      {plotIn > 0 && (
        <g opacity={plotIn}>
          <path d={poly(PLOT)} fill="rgba(47,211,200,0.16)" stroke={C.aquaHi} strokeWidth={3} />
          {boxes.map(({ v, k }) => {
            const hh = (11 / m15) * 1.15 * k; const hw = v.w / 2, hd = v.d / 2;
            const cs = [[v.c[0] - hw, v.c[1] - hd], [v.c[0] + hw, v.c[1] - hd], [v.c[0] + hw, v.c[1] + hd], [v.c[0] - hw, v.c[1] + hd]];
            const b = cs.map((p) => pr(p)), tp = cs.map((p) => pr(p, hh));
            const wall = (i: number, shade: number) => { const j = (i + 1) % 4; return <path key={i} d={`M${b[i][0]},${b[i][1]}L${b[j][0]},${b[j][1]}L${tp[j][0]},${tp[j][1]}L${tp[i][0]},${tp[i][1]}Z`} fill={`rgb(${Math.round(232 * shade)},${Math.round(226 * shade)},${Math.round(214 * shade)})`} />; };
            return (
              <g key={v.i} opacity={villaFade}>
                {wall(0, 0.55)}{wall(1, 0.72)}{wall(2, 0.86)}{wall(3, 0.64)}
                <path d={toD(tp) + 'Z'} fill="#F4EFE6" stroke="rgba(31,95,78,0.55)" strokeWidth={0.8} />
              </g>
            );
          })}
        </g>
      )}
    </svg>
  );
};
