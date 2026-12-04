"""Original cinematic score for the BRIDL360 portfolio film, in the reference's palette (pizzicato strings, glockenspiel,
string ensemble, reverse cymbal swells, deep hits), E minor, 112 BPM. Composed in code, so there is no voice anywhere in it.
  python3 score.py master|cut30|cut15   -> out/score_<edit>.wav (48 kHz stereo, -14 LUFS / -1.5 dBTP after render.sh)
Bars are 2.1429 s; the film cuts on them (see BARS / plan below).
"""
import sys, numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

SR = 48000; BPM = 112; BEAT = 60 / BPM; BAR = 4 * BEAT
rng = np.random.default_rng(7)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def sec(n): return int(round(n * SR))
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x, axis=0)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x, axis=0)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)

class Bus:
    def __init__(s, dur): s.x = np.zeros((sec(dur + 8), 2), np.float32)
    def add(s, t, sig, gain=1.0, pan=0.0):
        if sig.ndim == 1: sig = np.stack([sig * np.sqrt(.5 - pan / 2), sig * np.sqrt(.5 + pan / 2)], 1)
        i = sec(t)
        if i < 0: sig = sig[-i:]; i = 0
        n = min(len(sig), len(s.x) - i)
        if n > 0: s.x[i:i + n] += (sig[:n] * gain).astype(np.float32)

# ------------------------------------------------------------------ instruments
def saw_blep(f, n, phase0=0.0):
    """band-limited sawtooth (polyBLEP); f may be an array (vibrato)"""
    dt = np.broadcast_to(np.asarray(f, np.float64) / SR, (n,))
    ph = (phase0 + np.cumsum(dt)) % 1.0
    y = 2 * ph - 1
    m = ph < dt; tt = ph[m] / dt[m]; y[m] -= tt + tt - tt * tt - 1
    m = ph > 1 - dt; tt = (ph[m] - 1) / dt[m]; y[m] -= tt * tt + tt + tt + 1
    return y

def strings(midis, dur, vel=.5, att=.7, rel=1.4, bright=3200, voices=6, vib=.10, legato=False):
    """string-ensemble chord: detuned band-limited saws, delayed vibrato, slow bow attack, body EQ, wide stereo"""
    n = sec(dur + rel); t = np.arange(n) / SR
    out = np.zeros((n, 2)); voices = voices + 2
    for m in midis:
        f0 = mtof(m)
        for v in range(voices):
            det = 2 ** (rng.uniform(-14, 14) / 1200); d0 = rng.uniform(0, .07)
            vrate = rng.uniform(4.4, 5.8); vd = np.clip((t - .3 - d0) / .9, 0, 1) * vib * rng.uniform(.6, 1.3)
            drift = np.cumsum(rng.normal(0, 1, n // 4800 + 2)).repeat(4800)[:n] * .6   # slow pitch wander (cents)
            f = f0 * det * 2 ** ((vd * np.sin(2 * np.pi * vrate * t + rng.uniform(0, 6)) + drift / 100) / 12)
            s = saw_blep(f, n, rng.uniform()) * np.clip((t - d0) / .03, 0, 1)
            pan = (v / (voices - 1) - .5) * 1.5
            out[:, 0] += s * np.sqrt(.5 - pan / 2); out[:, 1] += s * np.sqrt(.5 + pan / 2)
    a = np.clip(t / att, 0, 1) ** 1.6 if att > 0 else np.ones(n)
    r = np.clip((dur + rel - t) / rel, 0, 1) ** 1.3
    env = (a * r)[:, None]
    out = lp(out, bright, 4); out = hp(out, 75)
    body = .55 * bp(out, 250, 330) + .4 * bp(out, 420, 560) + .3 * bp(out, 950, 1250) + .22 * bp(out, 2300, 3100)
    out = .55 * out + body                         # violin-family body resonances
    bow = bp(rng.normal(0, 1, (n, 2)), 1200, 5200) * .018 * len(midis) ** .5   # rosin / bow noise
    out = out + bow
    return out * env * vel / (voices * len(midis) ** .5) * .62

def pizz(m, vel=.6, dec=.45):
    """plucked string (Karplus-Strong with fractional-delay allpass) + body resonance"""
    f = mtof(m); L = SR / f; N = int(np.floor(L - .5 - .1)); d = L - .5 - N
    C = (1 - d) / (1 + d); g = .5 ** (1 / (f * dec / 6.9 * 1.0)) if dec else .995
    g = min(g, .9995)
    n = sec(dec * 2.2 + .1)
    exc = rng.normal(0, 1, N + 2) * np.hanning(N + 2); exc = lfilter([1], [1, -(0.3 + .55 * (1 - vel))], exc)
    x = np.zeros(n); x[:len(exc)] = exc
    a = np.zeros(N + 3); a[0] = 2; a[1] = 2 * C; a[N] -= g * C; a[N + 1] -= g * (1 + C); a[N + 2] -= g
    y = lfilter([2, 2 * C], a, x)
    y = y + .6 * bp(y, 250, 520) + .35 * bp(y, 900, 1500)
    y = lp(y, 2400 + 2600 * vel)
    y *= np.exp(-np.arange(n) / SR / (dec * .9))
    return y / (np.abs(y).max() + 1e-9) * vel

def glock(m, vel=.5):
    f = mtof(m); n = sec(2.6); t = np.arange(n) / SR
    y = np.zeros(n)
    for ratio, amp, dec in ((1, 1, 1.5), (2.756, .45, .55), (5.404, .22, .25), (8.933, .09, .12), (2, .12, .9)):
        y += amp * np.sin(2 * np.pi * f * ratio * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    click = hp(rng.normal(0, 1, sec(.006)), 3000) * .15
    y[:len(click)] += click
    y *= np.clip(t / .0015, 0, 1)
    return y * vel * .5

def harp(m, vel=.45):
    y = pizz(m, vel, 1.5); return y * .8

def celesta(m, vel=.45):
    f = mtof(m); n = sec(2.0); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / d) for k, a, d in ((1, 1, 1.2), (2, .35, .6), (3, .12, .3), (4, .1, .2)))
    return y * np.clip(t / .002, 0, 1) * vel * .45

def boom(vel=1.0, f0=72, f1=36, dec=2.2):
    n = sec(dec * 1.6); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / .09)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / dec)
    y += .5 * np.sin(2 * np.pi * np.cumsum(f * .5) / SR) * np.exp(-t / (dec * .7))
    nz = lp(rng.normal(0, 1, n), 900) * np.exp(-t / .05) * .6
    y = np.tanh((y + nz) * 1.4)
    return y * vel * .9

def taiko(vel=.7, f0=120):
    n = sec(.9); t = np.arange(n) / SR
    f = 62 + (f0 - 62) * np.exp(-t / .03)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .28)
    y += bp(rng.normal(0, 1, n), 180, 900) * np.exp(-t / .045) * .7
    return np.tanh(y * 1.5) * vel * .7

def tick(vel=.3):
    n = sec(.09); t = np.arange(n) / SR
    return bp(rng.normal(0, 1, n), 3500, 9000) * np.clip(t / .008, 0, 1) * np.exp(-t / .03) * vel * .3

def swell(dur=1.8, vel=.6):
    """reverse cymbal swell ending exactly at t + dur"""
    n = sec(dur); t = np.arange(n) / SR; u = t / dur
    y = hp(rng.normal(0, 1, (n, 2)), 1800)
    y = y * (u ** 3)[:, None]
    y = lp(y, 9000)
    y[-sec(.012):] *= np.linspace(1, 0, sec(.012))[:, None]
    return y * vel * .45

def braam(midi=28, dur=2.6, vel=.7):
    n = sec(dur); t = np.arange(n) / SR
    y = sum(saw_blep(mtof(midi) * 2 ** (d / 1200), n, rng.uniform()) for d in (-9, 0, 7, 1200 - 4, 1200 + 6))
    fc = 180 + 2400 * np.exp(-t / .35)
    # time-varying lowpass in blocks
    out = np.zeros(n); B = 2048; zi = None
    for i in range(0, n, B):
        sos = butter(2, fc[i], 'low', fs=SR, output='sos')
        out[i:i + B] = sosfilt(sos, y[i:i + B])
    out = np.tanh(out * .6) * np.exp(-t / (dur * .55)) * np.clip(t / .01, 0, 1)
    return out * vel * .5

def reverb_ir(rt=2.8, n_s=4.0):
    n = sec(n_s); t = np.arange(n) / SR
    ir = rng.normal(0, 1, (n, 2))
    lo = lp(ir, 600); mid = bp(ir, 600, 4000); hi = hp(ir, 4000)
    k = 6.91 / rt
    ir = lo * np.exp(-t * k * .8)[:, None] + mid * np.exp(-t * k)[:, None] + hi * np.exp(-t * k * 1.9)[:, None]
    ir[:sec(.012)] *= np.linspace(0, 1, sec(.012))[:, None]
    return ir / np.sqrt((ir ** 2).sum(0))

# ------------------------------------------------------------------ the music
CH = {  # E minor colours (add9 / sus for the 'luxury' sheen), low to high
    'Em': [40, 52, 55, 59, 66, 67], 'C': [36, 48, 52, 55, 62, 64], 'G': [43, 50, 55, 59, 62, 69], 'D': [38, 50, 54, 57, 64, 66],
    'Am': [45, 52, 57, 60, 64, 71], 'Bm': [47, 54, 59, 62, 66], 'Cmaj7': [36, 48, 55, 59, 64, 67], 'Dsus': [38, 50, 55, 57, 62, 69],
}
ROOT = {'Em': 40, 'C': 36, 'G': 43, 'D': 38, 'Am': 45, 'Bm': 47, 'Cmaj7': 36, 'Dsus': 38}
ARP = {'Em': [64, 67, 71, 74, 71, 67, 66, 67], 'C': [64, 67, 72, 74, 72, 67, 64, 62], 'G': [62, 67, 71, 74, 71, 69, 67, 66],
       'D': [62, 66, 69, 74, 73, 69, 66, 64], 'Am': [64, 69, 72, 76, 72, 69, 67, 69], 'Cmaj7': [64, 67, 71, 76, 71, 67, 64, 67],
       'Dsus': [62, 67, 69, 74, 69, 67, 66, 62], 'Bm': [62, 66, 71, 74, 71, 66, 62, 66]}
MEL_A = [(0, 79, 2), (2, 78, 1), (3, 76, 1), (4, 76, 3), (7, 74, 1), (8, 74, 2), (10, 76, 1), (11, 78, 1), (12, 78, 4)]  # per 4 bars, in beats
MEL_B = [(0, 83, 3), (3, 81, 1), (4, 79, 2), (6, 78, 2), (8, 79, 3), (11, 78, 1), (12, 76, 4)]

# section types per bar: intro, build, A, B, out
PLANS = {
    'master': ['intro'] * 4 + ['build'] * 4 + ['A'] * 8 + ['B'] * 8 + ['out'] * 4,      # 28 bars = 60.0 s
    'cut30': ['intro'] * 2 + ['build'] * 2 + ['A'] * 4 + ['B'] * 4 + ['out'] * 2,       # 14 bars = 30.0 s
    'cut15': ['build'] * 1 + ['A'] * 2 + ['B'] * 2 + ['out'] * 2,                       # 7 bars = 15.0 s
}
PROG = {'intro': ['Em', 'C', 'G', 'D'], 'build': ['Em', 'C', 'G', 'D'], 'A': ['Em', 'C', 'G', 'D'], 'B': ['C', 'G', 'D', 'Em'], 'out': ['Em', 'Cmaj7', 'Em', 'Em']}

def compose(edit):
    plan = PLANS[edit]; nb = len(plan); dur = nb * BAR
    dry, wet, drums = Bus(dur), Bus(dur), Bus(dur)
    sec_start = {}
    for i, s in enumerate(plan): sec_start.setdefault(s, i)
    for b, s in enumerate(plan):
        t = b * BAR; k = (b - sec_start[s]) % 4; ch = PROG[s][k]; last = b == nb - 1
        nxt = plan[b + 1] if b + 1 < nb else None
        if s == 'out' and k >= 2: ch = 'Em'
        # strings bed
        if s == 'intro':
            dry.add(t, strings(CH[ch][1:5], BAR, vel=.32 + .05 * k, att=1.0, bright=1900), 1.0)
        elif s == 'out':
            if b == sec_start['out']: dry.add(t, strings(CH['Em'][:6], BAR * (nb - b - 1.6), vel=.6, att=.08, rel=2.4, bright=3000), 1.0)
            if last:
                for j, m in enumerate([52, 59, 64, 67, 71, 74, 79]): wet.add(t + j * BEAT / 3, harp(m, .5 - j * .03), .85, pan=(-.3, .3)[j % 2])
        else:
            dry.add(t, strings(CH[ch], BAR, vel=.42 if s == 'build' else .58, att=.35 if s != 'B' else .25, bright=2600 if s == 'build' else 3400), 1.0)
        # celesta arpeggio (intro, A) / glock (B)
        if s in ('intro', 'build', 'A'):
            for j, m in enumerate(ARP[ch]):
                if s == 'intro' and j % 2: continue
                wet.add(t + j * BEAT / 2, harp(m - (12 if s == 'intro' else 0), .55 if s == 'intro' else .42), .8, pan=.35 if j % 2 else -.35)
                if j == 0 and s != 'build': wet.add(t, glock(m + 12, .22), .8)
        # pizzicato ostinato
        if s in ('build', 'A', 'B'):
            r = ROOT[ch]
            pat = [r + 12, r + 19, r + 24, r + 19, r + 12, r + 19, r + 24, r + 26] if s != 'B' else [r + 12, r + 19, r + 24, r + 28, r + 24, r + 19, r + 24, r + 31]
            for j, m in enumerate(pat):
                v = (.62 if j % 2 == 0 else .48) * (1.0 if s != 'build' else .85)
                dry.add(t + j * BEAT / 2, pizz(m, v, .38), .55, pan=-.25 if j % 2 else .2)
                if s == 'B': dry.add(t + j * BEAT / 2, pizz(m - 12, v * .8, .5), .45, pan=-.1)
        # melody
        if s in ('A', 'B') and k == 0:
            mel = MEL_A if s == 'A' else MEL_B
            for bt, m, ln in mel:
                if s == 'A':
                    wet.add(t + bt * BEAT, glock(m, .38), .9, pan=.1)
                dry.add(t + bt * BEAT, strings([m - 12], ln * BEAT, vel=.5 if s == 'B' else .4, att=.2, rel=.8, bright=3000, voices=5, vib=.14), .9)
                if s == 'B':
                    dry.add(t + bt * BEAT, strings([m - 24], ln * BEAT, vel=.38, att=.2, rel=.8, bright=2200, voices=5, vib=.12), .8)
                    wet.add(t + bt * BEAT, glock(m, .34), .9, pan=-.1)
        if s == 'out' and b == sec_start['out']:
            for j, m in enumerate([83, 79, 76, 71, 79, 76, 71, 67]):
                wet.add(t + BAR * .5 + j * BEAT / 2, glock(m, .30 - j * .02), .9, pan=(-.3, .3)[j % 2])
        # percussion
        if s == 'build' and k >= 2:
            for j in range(8): drums.add(t + j * BEAT / 2 + BEAT / 4, tick(.22 + .08 * (j % 2)), 1, pan=.3)
            drums.add(t, taiko(.45), 1)
        if s in ('A', 'B'):
            for bt, v in ((0, .8), (1.5, .45), (2, .6), (3, .5), (3.5, .4)) if s == 'A' else ((0, .9), (.75, .4), (1.5, .55), (2, .75), (2.75, .4), (3, .6), (3.5, .55)):
                drums.add(t + bt * BEAT, taiko(v, 120 if v > .6 else 150), 1, pan=-.1)
            if s == 'A':
                for j in range(8): drums.add(t + j * BEAT / 2 + BEAT / 4, tick(.2), 1, pan=.35)
        # section entrances: hit on the downbeat, swell into it
        if b == sec_start.get(s) and s in ('build', 'A', 'B', 'out'):
            drums.add(t, boom({'build': .55, 'A': .95, 'B': 1.0, 'out': 1.0}[s], dec=2.6 if s == 'out' else 2.0), 1)
            if s in ('A', 'B', 'out'): dry.add(t, braam(28, 3.0, {'A': .55, 'B': .7, 'out': .75}[s]), 1)
        if nxt and nxt != s:
            sw = 1.9 if nxt in ('A', 'B', 'out') else 1.3
            dry.add(t + BAR - sw, swell(sw, .75 if nxt != 'build' else .5), 1)
    # final soft boom under the end card
    drums.add((nb - 2) * BAR, boom(.6, 60, 33, 3.0), 1)
    # mix: reverb sends, glue, master
    ir = reverb_ir(2.9)
    def verb(x, amt): return fftconvolve(x, ir, axes=0)[:len(x)] * amt
    mix = dry.x + verb(dry.x, .32) + wet.x * .75 + verb(wet.x, .6) + drums.x + verb(drums.x, .22)
    mix = hp(mix, 28)
    n = sec(dur + 3.2); mix = mix[:n]
    mix[-sec(3.0):] *= np.linspace(1, 0, sec(3.0))[:, None] ** 2
    pk = np.abs(mix).max(); mix = mix / pk * .7
    mix = np.tanh(mix * 1.25) / np.tanh(1.25)       # gentle glue
    return mix.astype(np.float32), dur

if __name__ == '__main__':
    import soundfile as sf
    e = sys.argv[1]; x, dur = compose(e)
    sf.write(f'out/score_{e}.wav', x, SR, subtype='FLOAT')
    print(e, f'{dur:.2f}s music, file {len(x) / SR:.2f}s')
