// Map engine: Web-Mercator world px at ZR, a CSS matrix3d camera (pitch/bearing/zoom/perspective), and project() that applies the
// exact same matrix, so every pin, route and zone drawn in screen space sits on the satellite plane that Chrome renders in 3D.
import geoData from './geo.json';

export const ZR = 15;
export const W = 1080, H = 1920;
export const FOCUS: [number, number] = [540, 840];   // camera target on screen (centre of the 26-62 % map-action zone)
export const PERSP = 2400;                             // perspective distance, px (≈ 44° vertical FOV)

export type LngLat = [number, number];
export type Cam = { lon: number; lat: number; zoom: number; pitch: number; bearing: number };

export const geo = geoData as unknown as {
  site: LngLat; places: Record<string, LngLat>; orr: LngLat[][]; orr_entry: LngLat; credit: string;
  layers: Record<string, { z: number; x0: number; y0: number; w: number; h: number; file: string }>;
  routes: Record<string, { coords: LngLat[]; km?: number; min?: number }>;
};

export function merc(lon: number, lat: number, z = ZR): [number, number] {
  const n = 256 * Math.pow(2, z);
  const s = Math.sin((lat * Math.PI) / 180);
  return [((lon + 180) / 360) * n, (0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI)) * n];
}
export function unmerc(x: number, y: number, z = ZR): LngLat {
  const n = 256 * Math.pow(2, z);
  const lon = (x / n) * 360 - 180;
  const lat = (Math.atan(Math.sinh(Math.PI * (1 - (2 * y) / n))) * 180) / Math.PI;
  return [lon, lat];
}
export const ORIGIN = merc(geo.site[0], geo.site[1]);
export const world = (p: LngLat): [number, number] => { const m = merc(p[0], p[1]); return [m[0] - ORIGIN[0], m[1] - ORIGIN[1]]; };
export const mPerPx = (lat: number, z = ZR) => (156543.03392 * Math.cos((lat * Math.PI) / 180)) / Math.pow(2, z);

// 4x4 row-major helpers
type M4 = number[];
const mul = (a: M4, b: M4): M4 => {
  const r = new Array(16).fill(0);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[i * 4 + k] * b[k * 4 + j]; r[i * 4 + j] = s; }
  return r;
};
const T = (x: number, y: number, z = 0): M4 => [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, z, 0, 0, 0, 1];
const S = (s: number): M4 => [s, 0, 0, 0, 0, s, 0, 0, 0, 0, s, 0, 0, 0, 0, 1];
const RX = (deg: number): M4 => { const a = (deg * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, 0, c, -s, 0, 0, s, c, 0, 0, 0, 0, 1]; };
const RZ = (deg: number): M4 => { const a = (deg * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a); return [c, -s, 0, 0, s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; };
const P = (d: number): M4 => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, -1 / d, 1];

export type View = { m: M4; css: string; scale: number; cam: Cam; project: (p: LngLat, h?: number) => [number, number, number]; projectW: (x: number, y: number, h?: number) => [number, number, number] };

export function makeView(cam: Cam, focus = FOCUS): View {
  const c = world([cam.lon, cam.lat]);
  const s = Math.pow(2, cam.zoom - ZR);
  // screen = T(focus) · P · Rx(pitch) · Rz(-bearing) · S(s) · T(-c)
  const m = mul(T(focus[0], focus[1]), mul(P(PERSP), mul(RX(cam.pitch), mul(RZ(-cam.bearing), mul(S(s), T(-c[0], -c[1]))))));
  const col = [0, 4, 8, 12, 1, 5, 9, 13, 2, 6, 10, 14, 3, 7, 11, 15].map((i) => m[i]);
  const projectW = (x: number, y: number, h = 0): [number, number, number] => {
    // h = height above the map in world px (ZR); CSS +z points at the viewer, so a raised point moves up the screen when pitched
    const X = m[0] * x + m[1] * y + m[2] * h + m[3], Y = m[4] * x + m[5] * y + m[6] * h + m[7], Wv = m[12] * x + m[13] * y + m[14] * h + m[15];
    return [X / Wv, Y / Wv, Wv];
  };
  return { m, css: `matrix3d(${col.join(',')})`, scale: s, cam, projectW, project: (p, h = 0) => { const w = world(p); return projectW(w[0], w[1], h); } };
}

// ---------- camera keys
export type Key = { t: number; lon: number; lat: number; zoom: number; pitch: number; bearing: number; ease?: 'io' | 'in' | 'out' | 'lin' };
const E = {
  io: (u: number) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2),
  in: (u: number) => u * u * u,
  out: (u: number) => 1 - Math.pow(1 - u, 3),
  lin: (u: number) => u,
};
export function camAt(keys: Key[], t: number): Cam {
  if (t <= keys[0].t) return keys[0];
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i], b = keys[i + 1];
    if (t <= b.t) {
      const u = E[b.ease ?? 'io']((t - a.t) / (b.t - a.t));
      const wa = merc(a.lon, a.lat), wb = merc(b.lon, b.lat);
      const [lon, lat] = unmerc(wa[0] + (wb[0] - wa[0]) * u, wa[1] + (wb[1] - wa[1]) * u);
      return { lon, lat, zoom: a.zoom + (b.zoom - a.zoom) * u, pitch: a.pitch + (b.pitch - a.pitch) * u, bearing: a.bearing + (b.bearing - a.bearing) * u };
    }
  }
  return keys[keys.length - 1];
}
// camera speed in screen px/frame (for motion blur): sample the projected focus of the neighbouring frames
export function camSpeed(keys: Key[], t: number, fps: number): number {
  const a = makeView(camAt(keys, t - 0.5 / fps)), b = makeView(camAt(keys, t + 0.5 / fps));
  const p = world([camAt(keys, t).lon, camAt(keys, t).lat]);
  const pa = a.projectW(p[0], p[1]), pb = b.projectW(p[0], p[1]);
  const dz = Math.abs(Math.log2(b.scale / a.scale)) * 900;
  return Math.hypot(pb[0] - pa[0], pb[1] - pa[1]) + dz;
}

// ---------- geometry helpers
export function lineLen(pts: [number, number][]): number[] {
  const acc = [0];
  for (let i = 1; i < pts.length; i++) acc.push(acc[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return acc;
}
export function slice(pts: [number, number][], u: number): [number, number][] {
  if (u <= 0) return [pts[0]];
  const acc = lineLen(pts), L = acc[acc.length - 1] * Math.min(1, u);
  const out: [number, number][] = [pts[0]];
  for (let i = 1; i < pts.length; i++) {
    if (acc[i] <= L) out.push(pts[i]);
    else { const f = (L - acc[i - 1]) / (acc[i] - acc[i - 1] || 1); out.push([pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f]); break; }
  }
  return out;
}
