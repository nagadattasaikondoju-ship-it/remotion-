export const C = {
  ink: '#06110E', aqua: '#2FD3C8', aquaHi: '#8FF5EE', gold: '#E3A23A', white: '#F6F2EA', sage: '#1F5F4E',
};
export const FONT = 'Inter Tight';
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ramp = (x: number, a: number, b: number) => clamp((x - a) / (b - a || 1e-6));
export const ease = {
  out: (u: number) => 1 - Math.pow(1 - clamp(u), 3),
  io: (u: number) => { u = clamp(u); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; },
  in: (u: number) => Math.pow(clamp(u), 3),
  back: (u: number, k = 1.2) => { u = clamp(u); return 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2); },
};
// critically-damped style spring (no wobble): 0 -> 1 over ~n frames
export const settle = (f: number, n = 12) => { const u = clamp(f / n); return 1 - Math.pow(1 - u, 3) * (1 + 0.0 * u); };
