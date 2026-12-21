"""One Loop SFX PACK 01: build the 7 sounds, compare them with the reference, mix the reel track, write web/data.js.

Each sound = an earshot `fit` model (code resynthesis aimed at the measured reference sound, never its audio)
+ real CC0 recordings from assets/sfx/openverse (credits.json) and the earshot bank, then a mastering pass:
DC/sub-rumble clean-up, short room tail, mild stereo width on the highs, true-peak -1 dBFS, 48 kHz / 24-bit.

python3 scripts/build_audio.py            (run from videos/oneloop-sfx-reel; fits in sfx/fit/NN.wav)
"""
import json, os, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, stft, resample_poly, fftconvolve
import pyloudnorm as pyln

SR = 48000
LIB = os.path.abspath('../../assets/sfx')
rng = np.random.default_rng(7)

def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
def db(x): return 10 ** (x / 20)
def hp(x, f, o=4): return sosfiltfilt(butter(o, f, 'hp', fs=SR, output='sos'), x)
def lp(x, f, o=4): return sosfiltfilt(butter(o, f, 'lp', fs=SR, output='sos'), x)
def bp(x, a, b, o=3): return sosfiltfilt(butter(o, [a, b], 'bp', fs=SR, output='sos'), x)
def pitch(x, semis):  # varispeed (pitch + length together, like tape)
    if not semis: return x
    r = 2 ** (semis / 12); up, down = int(round(1000 / r)), 1000
    return resample_poly(x, up, down)
def norm(x): return x / (np.abs(x).max() + 1e-12)
def place(buf, x, at):
    i = int(at * SR); n = min(len(x), len(buf) - i)
    if n > 0: buf[i:i + n] += x[:n]
def env_follow(x, ms=10):
    k = int(SR * ms / 1000); e = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, 'same')); return e / (e.max() + 1e-12)
def fade(x, fi=0.003, fo=0.08):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 2; return x
def room_tail(x, t60=0.7, wet=-20):
    n = int(t60 * SR); ir = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n); ir = lp(ir, 6000); ir /= np.sqrt((ir ** 2).sum())
    y = np.concatenate([x, np.zeros(n)]); return y + db(wet) * fftconvolve(y, ir)[:len(y)]
def true_peak(x):
    return np.abs(resample_poly(x, 4, 1)).max()

# ---- the 7 designs ------------------------------------------------------------------------------------------
OV = lambda p: os.path.join(LIB, 'openverse', p)
def sub_tremolo(n, f0, f1, rate, depth):  # sine sub with a rotor-like amplitude flutter
    t = np.arange(n) / SR; f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * (1 - depth * 0.5 * (1 + np.sin(2 * np.pi * rate * t)))

def design(num, fit):
    n = len(fit); out = np.zeros(n); L = lambda p, g, at=0.0, semi=0, f=None: (p, g, at, semi, f)
    layers = []
    if num == '01':   # Sand Shift: granular friction, low and dry
        g = pitch(load(OV('paper-slide/paper-slide-wav_05745f.mp3')), -14); g = lp(hp(g, 60), 2500)
        place(out, norm(g)[:n] * db(-14) * env_follow(fit, 30), 0)
    if num == '02':   # Ground Crack: crack transient + low impact body
        c = pitch(load(OV('ice-crack/ice-crack-5-wav_d0d5da.mp3')), -7); c = hp(c, 120)
        on = np.argmax(np.abs(c) > 0.3 * np.abs(c).max()); place(out, norm(c[max(0, on - 200):]) * db(-11), max(0, np.argmax(env_follow(fit)) / SR - 0.01))
        b = load(OV('impact/low-impact-wav_a48224.mp3')); b = lp(b, 400)
        on = np.argmax(np.abs(b) > 0.3 * np.abs(b).max()); place(out, norm(b[max(0, on - 100):]) * db(-10), max(0, np.argmax(env_follow(fit)) / SR - 0.005))
    if num == '03':   # Ground Pulse: two sub pulses with a rising tone
        p = load(OV('impact/pulse3d-wav_e4d7ff.mp3')); p = lp(p, 900)
        place(out, norm(p) * db(-12), 0.0)
    if num == '04':   # Rotor Pulse: the reference parks its energy below 20 Hz (inaudible on phones) -> move it to a 40-48 Hz sub
        e = env_follow(fit, 40); s = sub_tremolo(n, 48, 40, 11.5, 0.55) * e
        fit = hp(fit, 30, 2) + db(-4) * s
        out = out + db(-18) * hp(pitch(load(OV('airplane-flyby/powerful-starship-rocket-flyby_97a511.mp3')), -5), 80)[:n] * e
    if num == '05':   # Shield Flicker: electric crackle, gated buzz
        bz = load(OV('electric-toothbrush/scaler_buzz.wav')); bz = hp(bz, 400)
        gate = (rng.random(n // 480 + 1) > 0.35).repeat(480)[:n].astype(float); gate = np.convolve(gate, np.ones(48) / 48, 'same')
        bz = np.resize(bz, n) * gate * env_follow(fit, 20); out = out + db(-14) * norm(bz)
        gl = load(os.path.join(LIB, 'earshot/glitch/glitch_burst.wav')); place(out, norm(gl) * db(-16), 0.05)
    if num == '06':   # Storm Wall: wind wall swelling late
        w = load(OV('whoosh/deep-whoosh-3_dabfec.mp3')); w = lp(w, 3000)
        pk = np.argmax(env_follow(w, 30)); at = max(0, np.argmax(env_follow(fit, 30)) / SR - pk / SR)
        place(out, norm(w) * db(-12), at)
    if num == '07':   # Worm Rise: sub swelling up in pitch
        r = pitch(load(OV('riser/dark-riser_418cfc.mp3')), -12); r = lp(r, 1200)
        pk = np.argmax(env_follow(r, 30)); place(out, norm(r)[max(0, pk - int(np.argmax(env_follow(fit, 30)))):] * db(-12), 0)
    if num == '01': out = lp(out, 900); fit = lp(fit, 3500)   # the reference has nothing above ~3 kHz here; this also removes the model's onset click
    return fit, out

def declick(x):  # replace isolated high-band spikes (>14 dB over the local level) with a low-passed patch
    h = hp(x, 3000); k = int(0.002 * SR); e = np.sqrt(np.convolve(h ** 2, np.ones(k) / k, 'same')) + 1e-9
    loc = np.sqrt(np.convolve(h ** 2, np.ones(20 * k) / (20 * k), 'same')) + 1e-9; bad = np.where(e > loc * db(14))[0]
    d = np.abs(np.diff(x)); med = np.convolve(d, np.ones(480) / 480, 'same') + 1e-9
    for j in np.where(d > 25 * med)[0]:          # waveform steps: bridge 1.5 ms either side with a cubic
        a, b = max(2, j - 72), min(len(x) - 3, j + 72)
        xs = [a - 2, a - 1, b + 1, b + 2]; c = np.polyfit(xs, x[xs], 3); x = x.copy(); x[a:b + 1] = np.polyval(c, np.arange(a, b + 1))
    if len(bad) == 0: return x
    smooth = lp(x, 2500); w = np.zeros(len(x)); w[bad] = 1; w = np.clip(np.convolve(w, np.hanning(4 * k), 'same'), 0, 1)
    return x * (1 - w) + smooth * w

def master(x):
    x = declick(fade(x, 0.002, 0.05))    # no hard edges, no isolated clicks
    x = hp(x, 24, 4)                     # DC and sub-sonic rumble out
    x = room_tail(x, 0.6, -22)           # short natural tail instead of a hard stop
    # trim: keep until the level falls 50 dB below the peak, +60 ms
    e = 20 * np.log10(env_follow(x, 10) + 1e-9); last = np.where(e > -50)[0][-1]
    x = fade(x[:min(len(x), last + int(0.06 * SR))], 0.002, 0.12)
    hi = hp(x, 1500, 2); L = x + 0.18 * np.roll(hi, int(0.007 * SR)); R = x - 0.18 * np.roll(hi, int(0.007 * SR))
    st = np.stack([L, R], 1); st *= db(-1) / max(true_peak(L), true_peak(R)); return st

# ---- features + similarity ----------------------------------------------------------------------------------
def mel_db(x, sr=SR):
    f, t, Z = stft(x, sr, nperseg=2048, noverlap=1536); P = np.abs(Z) ** 2
    edges = np.geomspace(30, 16000, 41); M = np.array([P[(f >= a) & (f < b)].sum(0) for a, b in zip(edges[:-1], edges[1:])])
    return 10 * np.log10(M + 1e-10)
def feats(x):
    f, t, Z = stft(x, SR, nperseg=2048, noverlap=1536); P = np.abs(Z) ** 2
    cen = (f[:, None] * P).sum(0) / (P.sum(0) + 1e-12); tot = 10 * np.log10(P.sum() + 1e-12)
    band = lambda lo, hi: round(10 * np.log10(P[(f >= lo) & (f < hi)].sum() + 1e-12) - tot, 1)
    e = env_follow(x, 10); act = np.where(20 * np.log10(e + 1e-9) > -30)[0]
    return dict(peak_at=round(int(np.argmax(e)) / SR, 2), active=round((act[-1] - act[0]) / SR, 2), centroid=int(np.median(cen[P.sum(0) > P.sum(0).max() * 1e-3])),
                sub=band(20, 80), low=band(80, 300), mid=band(300, 2000), high=band(2000, 8000))
def mel_dist(a, b):  # mean |dB| between level-matched mel spectrograms over the reference's active frames
    A, B = mel_db(a), mel_db(b); n = min(A.shape[1], B.shape[1]); A, B = A[:, :n], B[:, :n]
    act = A.max(0) > A.max() - 40; A = A - A[:, act].mean(); B = B - B[:, act].mean()
    return round(float(np.abs(np.clip(A, -60, None) - np.clip(B, -60, None))[:, act].mean()), 2)

NAMES = {'01': 'Sand Shift', '02': 'Ground Crack', '03': 'Ground Pulse', '04': 'Rotor Pulse', '05': 'Shield Flicker', '06': 'Storm Wall', '07': 'Worm Rise'}
CARD_DUR = {'01': 1.10, '02': 1.00, '03': 1.07, '04': 1.40, '05': 1.03, '06': 1.37, '07': 1.03}

if __name__ == '__main__':
    os.makedirs('sfx/final', exist_ok=True); rows = []; finals = {}
    for num, name in NAMES.items():
        fit, sr = sf.read(f'sfx/fit/{num}.wav'); fit = fit if fit.ndim == 1 else fit.mean(1)
        if sr != SR: fit = resample_poly(fit, SR, sr)
        ref, _ = sf.read(f'analysis/refseg/ref{num}.wav')
        base, layer = design(num, fit)
        # loudest real-recording layer that keeps the match within 0.6 dB of the fit alone
        best = None; d0 = mel_dist(ref, master(base).mean(1))
        for g in (-4, -8, -12, -16, -20, -26):
            d = mel_dist(ref, master(base + db(g) * layer).mean(1))
            if d <= d0 + 0.6: best = (g, d); break
        g = best[0] if best else -26
        st = master(base + db(g) * layer); finals[num] = st
        fn = f"sfx/final/OneLoop_SFX01_{num}_{name.replace(' ', '_')}.wav"; sf.write(fn, st, SR, subtype='PCM_24')
        m = st.mean(1)
        rows.append(dict(num=num, name=name, length_s=round(len(st) / SR, 2), layer_gain_db=g, mel_dist_fit=mel_dist(ref, fit), mel_dist_final=mel_dist(ref, m),
                         ref=feats(ref), ours=feats(m[:len(ref)])))
        print(num, name, rows[-1])
    json.dump(rows, open('analysis/match_report.json', 'w'), indent=1)

    # ---- reel track ----
    t0, cards = 0.0, []
    for num, name in NAMES.items():
        st = finals[num]; cards.append(dict(num=num, name=name, start=round(t0, 3), dur=CARD_DUR[num],
                                            meta=f"{len(st) / SR:.2f} s   •   WAV   •   48 kHz"))
        t0 += CARD_DUR[num]
    END, TOTAL = t0, t0 + 4.2
    mix = np.zeros((int(TOTAL * SR) + SR, 2))
    for i, c in enumerate(cards):
        st = finals[c['num']].copy(); a = c['start'] + 0.05
        cut = int((c['dur'] + 0.04) * SR)                      # each sound hands over at the next card
        if i < len(cards) - 1 and len(st) > cut: st = st[:cut]; st[-int(0.06 * SR):] *= np.linspace(1, 0, int(0.06 * SR))[:, None]
        i0 = int(a * SR); mix[i0:i0 + len(st)] += st
    # end card: one soft whoosh on the move in, one pop under the CTA (real CC0 recordings, sound-design levels)
    wh = load(OV('whoosh/little-whoosh-3_96814a.mp3')); wh = norm(wh) * db(-14)
    pk = np.argmax(env_follow(wh, 10)); i0 = int((END + 0.08) * SR) - pk; mix[max(0, i0):max(0, i0) + len(wh)] += wh[:, None]
    pop = load(os.path.join(LIB, 'openverse/soft-pop/single-pop_fa52a6.wav')); pop = norm(pop) * db(-12)
    i0 = int((END + 1.0) * SR); mix[i0:i0 + len(pop)] += pop[:, None]
    mix = mix[:int(TOTAL * SR)]
    meter = pyln.Meter(SR)
    from scipy.ndimage import maximum_filter1d
    for _ in range(4):  # loudness to -14 LUFS, then a 5 ms look-ahead peak limiter at -1.2 dBFS (80 ms release)
        mix *= db(-14 - meter.integrated_loudness(mix))
        pk = maximum_filter1d(np.abs(mix).max(1), int(0.005 * SR)); g = np.minimum(1, db(-1.5) / (pk + 1e-12))
        a = np.exp(-1 / (0.08 * SR)); gs = g.copy()
        for i in range(1, len(gs)): gs[i] = min(g[i], a * gs[i - 1] + (1 - a) * g[i])
        mix *= gs[:, None]
    sf.write('out/reel_audio.wav', mix, SR, subtype='PCM_24')
    print('reel loudness', round(meter.integrated_loudness(mix), 1), 'LUFS  true peak', round(20 * np.log10(max(true_peak(mix[:, 0]), true_peak(mix[:, 1]))), 2), 'dBTP')

    # ---- per-frame spectrum for the visualiser ----
    fps, m = 30, mix.mean(1); hopn = SR // fps; edges = np.geomspace(30, 12000, 49); win = np.hanning(4096)
    spec, rms = [], []
    for k in range(int(TOTAL * fps)):
        c = k * hopn; seg = m[max(0, c - 2048):c + 2048]; seg = np.pad(seg, (0, 4096 - len(seg)))
        F = np.abs(np.fft.rfft(seg * win)); fr = np.fft.rfftfreq(4096, 1 / SR)
        bands = np.array([F[(fr >= a) & (fr < b)].mean() if ((fr >= a) & (fr < b)).any() else 0 for a, b in zip(edges[:-1], edges[1:])])
        spec.append(20 * np.log10(bands + 1e-9)); rms.append(np.sqrt(np.mean(m[c:c + hopn] ** 2) + 1e-12))
    S = np.array(spec); S = np.clip((S - (S.max() - 60)) / 60, 0, 1); S = S ** 1.6
    r = np.array(rms); r = np.clip(20 * np.log10(r / r.max()) / 40 + 1, 0, 1)
    data = dict(fps=fps, total=TOTAL, cards=cards, end=dict(start=round(END, 3), dur=4.2),
                spec=[[round(float(v), 3) for v in row] for row in S], rms=[round(float(v), 3) for v in r])
    open('web/data.js', 'w').write('window.REEL = ' + json.dumps(data, separators=(',', ':')) + ';\n')
    print('cards', [(c['num'], c['start']) for c in cards], 'end', END, 'total', TOTAL)
