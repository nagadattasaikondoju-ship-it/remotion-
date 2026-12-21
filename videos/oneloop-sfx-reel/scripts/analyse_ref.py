"""Measure the reference: per-frame RMS + onsets, and per-sound features for the 7 SFX (cycle 2, 7.7–15.9 s)."""
import json, sys, numpy as np, soundfile as sf
from scipy.signal import stft
x, sr = sf.read('analysis/ref_audio.wav'); x = x.astype(np.float64)
hop = sr // 100
rms = np.array([np.sqrt(np.mean(x[i:i+hop]**2) + 1e-12) for i in range(0, len(x) - hop, hop)])
db = 20 * np.log10(rms)
# onsets: rise of >9 dB over 50 ms after a dip
on = []
for i in range(5, len(db)):
    if db[i] - db[i-5] > 9 and db[i] > -45 and (not on or i/100 - on[-1] > 0.35):
        on.append(round(i / 100, 2))
print('onsets', on)
def feat(a, b):
    seg = x[int(a*sr):int(b*sr)]
    f, t, Z = stft(seg, sr, nperseg=2048, noverlap=1536); P = np.abs(Z)**2
    cen = (f[:, None] * P).sum(0) / (P.sum(0) + 1e-12)
    band = lambda lo, hi: 10*np.log10(P[(f>=lo)&(f<hi)].sum() + 1e-12)
    tot = 10*np.log10(P.sum() + 1e-12)
    env = 20*np.log10(np.array([np.sqrt(np.mean(seg[i:i+hop]**2)+1e-12) for i in range(0, len(seg)-hop, hop)]))
    pk = int(np.argmax(env))
    active = np.where(env > env.max() - 30)[0]
    return dict(start=a, end=b, peak_dbfs=round(float(20*np.log10(np.abs(seg).max()+1e-9)),1),
                rms_dbfs=round(float(20*np.log10(np.sqrt(np.mean(seg**2))+1e-9)),1),
                peak_at=round(pk/100, 2), active_len=round((active[-1]-active[0])/100, 2) if len(active) else 0,
                centroid_hz=int(np.median(cen)), centroid_start=int(np.median(cen[:5])), centroid_end=int(np.median(cen[-8:])),
                sub_lt80=round(band(20,80)-tot,1), low_80_300=round(band(80,300)-tot,1), mid_300_2k=round(band(300,2000)-tot,1),
                high_2k_8k=round(band(2000,8000)-tot,1), air_8k=round(band(8000,20000)-tot,1),
                env_10ms=[round(float(v),1) for v in env[::5]])
json.dump(dict(onsets=on, db_10ms=[round(float(v),1) for v in db]), open('analysis/ref_envelope.json','w'))
print(json.dumps({'onsets': on}))

CARDS = [('01', 'Sand Shift', 7.83, 8.93), ('02', 'Ground Crack', 8.93, 9.93), ('03', 'Ground Pulse', 9.93, 11.00),
         ('04', 'Rotor Pulse', 11.00, 12.40), ('05', 'Shield Flicker', 12.40, 13.43), ('06', 'Storm Wall', 13.43, 14.80),
         ('07', 'Worm Rise', 14.80, 15.83)]
out = []
for n, name, a, b in CARDS:
    fe = feat(a, b); fe.update(num=n, name=name); out.append(fe)
    print(n, name, {k: v for k, v in fe.items() if k not in ('env_10ms', 'num', 'name')})
    print('   env(50ms):', fe['env_10ms'])
json.dump(out, open('analysis/ref_sounds.json', 'w'), indent=1)
