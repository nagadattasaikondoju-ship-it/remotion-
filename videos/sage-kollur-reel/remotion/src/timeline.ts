// BEATSHEET.md as data. Times are seconds on the cleaned voice (words_clean.json). One continuous map camera; footage plays as cards
// that open from their pins; captions follow captions.json.
import { geo, Key, LngLat } from './geo';

export const FPS = 30, DUR = 56.4, FRAMES = Math.round(DUR * FPS);
const P = geo.places;
export const SITE = geo.site;
export const PL: Record<string, LngLat> = { ...P, Sage: geo.site, ORR: geo.orr_entry };

// camera keys: lon, lat, zoom, pitch, bearing (ease = curve INTO this key)
const site = SITE;
const PLOTC: LngLat = [78.24740, 17.42961];   // centre of the 20.86-acre plot outline (map.tsx PLOT)
export const KEYS: Key[] = [
  { t: 0.0, lon: P.Kokapet[0] + 0.004, lat: P.Kokapet[1] - 0.002, zoom: 14.75, pitch: 50, bearing: -24 },
  { t: 3.62, lon: P.Kokapet[0] + 0.001, lat: P.Kokapet[1], zoom: 15.1, pitch: 52, bearing: -16, ease: 'lin' },
  { t: 4.25, lon: site[0] + 0.002, lat: site[1], zoom: 14.7, pitch: 48, bearing: -10, ease: 'io' },              // whip west (behind the VS cards)
  { t: 7.9, lon: site[0], lat: site[1], zoom: 15.0, pitch: 50, bearing: -3, ease: 'lin' },
  { t: 8.62, lon: 78.398, lat: 17.398, zoom: 10.8, pitch: 30, bearing: 0, ease: 'io' },                           // blur-zoom out: the city
  { t: 10.45, lon: 78.392, lat: 17.400, zoom: 11.02, pitch: 33, bearing: 2, ease: 'lin' },
  { t: 11.25, lon: 78.2585, lat: 17.4318, zoom: 14.3, pitch: 50, bearing: -12, ease: 'io' },                      // fly to Kollur / ORR
  { t: 12.6, lon: 78.2595, lat: 17.4320, zoom: 14.45, pitch: 51, bearing: -9, ease: 'lin' },
  { t: 14.2, lon: 78.300, lat: 17.426, zoom: 12.75, pitch: 46, bearing: 0, ease: 'io' },                          // pull back east: FD, Gachibowli, Tellapur, Narsingi in one view
  { t: 17.55, lon: 78.301, lat: 17.427, zoom: 12.85, pitch: 46, bearing: 3, ease: 'lin' },
  { t: 20.65, lon: 78.300, lat: 17.429, zoom: 12.95, pitch: 46, bearing: 6, ease: 'lin' },
  { t: 21.4, lon: site[0] + 0.01, lat: site[1] + 0.004, zoom: 13.1, pitch: 48, bearing: 8, ease: 'io' },          // lifestyle orbit (dimmed)
  { t: 25.6, lon: site[0] + 0.01, lat: site[1] + 0.004, zoom: 13.35, pitch: 50, bearing: 30, ease: 'lin' },
  { t: 26.5, lon: 78.345, lat: 17.338, zoom: 11.3, pitch: 40, bearing: 18, ease: 'io' },                          // the airport run
  { t: 28.35, lon: 78.345, lat: 17.336, zoom: 11.4, pitch: 40, bearing: 20, ease: 'lin' },
  { t: 29.3, lon: site[0], lat: site[1] + 0.0004, zoom: 16.35, pitch: 55, bearing: -8, ease: 'in' },              // dive to Sage
  { t: 30.5, lon: PLOTC[0], lat: PLOTC[1], zoom: 17.5, pitch: 56, bearing: -8, ease: 'out' },                    // the plot, framed
  { t: 34.3, lon: PLOTC[0], lat: PLOTC[1], zoom: 17.68, pitch: 57, bearing: 12, ease: 'lin' },                     // diorama orbit
  { t: 46.0, lon: site[0], lat: site[1], zoom: 16.2, pitch: 50, bearing: 34, ease: 'io' },
  { t: 55.0, lon: site[0], lat: site[1], zoom: 15.6, pitch: 46, bearing: 44, ease: 'lin' },
];

// map look per time: dim (0 = full, 1 = black), blur px, night tint
export function mapLook(t: number) {
  const rng = (a: number, b: number, fi = 0.25, fo = 0.25) => Math.min(1, Math.max(0, Math.min((t - a) / fi, (b - t) / fo)));
  const cardDim = Math.max(rng(3.78, 7.96, .3, .4), rng(20.7, 25.4, .3, .35), rng(28.74, 30.45, .2, .3), rng(34.25, 55.5, .35, .3));
  const blur = Math.max(6 * rng(3.78, 7.96, .3, .4), 5 * rng(20.7, 25.4, .3, .35), 4 * rng(34.25, 55.5, .35, .3));
  const night = rng(46.0, 60, .8, .1);
  return { dim: 0.55 * cardDim + 0.12 * night, blur, night };
}

// ---------- events (seconds)
export const EV = {
  kokapetPin: 1.42, towerCard: [2.74, 7.96], poolCard: [4.38, 7.96], vs: 4.6, privatePool: 5.26, better: 7.0,
  zonesIn: 8.36, kollurPin: 8.5, westLift: 9.5,
  orrGlow: 11.32, toOrr: [11.32, 12.44], tenMin: 12.44,
  fdRoute: [12.44, 14.86], fdPin: 14.26, fdCard: [14.3, 15.5], gachiRoute: [14.86, 15.56], gachiPin: 15.56, twentyFive: [16.26, 16.98],
  tellapurPin: 18.06, telapurCard: [18.1, 19.2], narsingiPin: 19.24, narsingiCard: [19.28, 20.6],
  school: [21.38, 22.62], hospital: [22.62, 23.46], univ: [23.46, 25.28], nearby: 25.28,
  airRoute: [26.18, 27.0], airPin: 27.0, direct: 27.56,
  reveal: 28.74, revealCard: [28.74, 30.4], raghava: 29.48,
  plot: 30.5, acres: 31.62, villas: [31.9, 33.18], villasLand: 33.18,
  villaCard: [34.3, 37.3], rowCard: [37.3, 40.5], floors: 35.12, beds: 36.22, land: [37.34, 39.62],
  poolCard2: [40.54, 42.9], ownPool: 41.54,
  streetCard: [42.94, 44.6], fortyFt: 43.18, clubCard: [44.6, 46.04], club: 45.04,
  cta: 46.04, price: 46.48, commentPool: 48.5, send: 49.44, dm: 50.74, endHold: 52.0, endCard: 53.4,
};

export type HL = { t0: number; t1: number; title: string; pill?: string; pillT?: number; gold?: boolean; size?: number };
export const HEADLINES: HL[] = [
  { t0: 8.5, t1: 10.62, title: 'KOLLUR', pill: 'HYDERABAD WEST', pillT: 9.5 },
  { t0: 11.32, t1: 13.4, title: 'ORR' },
  { t0: 14.26, t1: 15.5, title: 'FINANCIAL DISTRICT', size: 86 },
  { t0: 15.56, t1: 17.58, title: 'GACHIBOWLI' },
  { t0: 18.06, t1: 20.62, title: 'TELLAPUR · NARSINGI', size: 82, pill: 'RIGHT NEXT DOOR', pillT: 18.6 },
  { t0: 25.28, t1: 25.78, title: 'ALL NEARBY' },
  { t0: 26.18, t1: 28.68, title: 'AIRPORT', pill: 'DIRECT VIA ORR', pillT: 27.56 },
  { t0: 28.74, t1: 30.42, title: 'SAGE', pill: 'BY RAGHAVA', pillT: 29.48 },
  { t0: 34.32, t1: 40.5, title: 'EVERY VILLA' },
  { t0: 40.54, t1: 42.9, title: 'OWN SWIMMING POOL', size: 84, gold: true },
  { t0: 43.18, t1: 44.6, title: '40 FT ROADS' },
  { t0: 45.04, t1: 46.04, title: 'CLUBHOUSE' },
  { t0: 46.48, t1: 48.45, title: 'PRICE · PLANS' },
];
