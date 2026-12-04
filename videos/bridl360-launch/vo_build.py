"""Builds the voiceover track: each line slowed to VO_TEMPO (rubberband, pitch kept), a gentle broadcast chain
(high-pass, warmth, de-ess, light compression), placed at its start from timeline.VO. Writes out/vo.wav and vo/times.json
(start, end, romanised subtitle per line) for the subtitles in pass 2.
Voice: SYSPIN Telugu male VITS (IISc, CC BY 4.0), generated with tools/syspin_tts.py from vo/lines.tsv."""
import json, subprocess, os
import numpy as np, soundfile as sf
import timeline as T

SR = 48000
os.makedirs('out', exist_ok=True)
rows = [l.rstrip('\n').split('\t') for l in open('vo/lines.tsv', encoding='utf-8')][1:]
SUB = {r[0]: r[2] for r in rows}

def load(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af',
                        f'aresample={SR},rubberband=tempo={T.VO_TEMPO}:pitch=1:formant=preserved:transients=smooth,'
                        'highpass=f=70,equalizer=f=180:t=q:w=1.0:g=2.0,equalizer=f=3200:t=q:w=1.2:g=1.2,'
                        'deesser=i=0.35,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2',
                        '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32)

# the four words: one take, split at its pauses (measured: 0.95, 1.63, 2.78 s before the tempo change)
words = load('vo/raw_L03.wav'); s = 1 / T.VO_TEMPO
cuts = [0, int(.95 * s * SR), int(1.63 * s * SR), int(2.78 * s * SR), len(words)]
PIECES = {f'L03{c}': words[cuts[i]:cuts[i + 1]] for i, c in enumerate('abcd')}
SUBW = dict(zip(['L03a', 'L03b', 'L03c', 'L03d'], ['Location.', 'Approvals.', 'Lifestyle.', 'Future.']))

n = int((T.T_END + 1) * SR); track = np.zeros(n, np.float32); times = []
for lid, t0 in T.VO:
    y = PIECES[lid] if lid in PIECES else load(f'vo/raw_{lid}.wav')
    nz = np.where(np.abs(y) > 0.01)[0]
    if len(nz): y = y[max(0, nz[0] - int(.02 * SR)):nz[-1] + int(.08 * SR)]     # trim the model's lead and tail silence
    a = int(t0 * SR); track[a:a + len(y)] += y
    times.append({'id': lid, 'start': round(t0, 3), 'end': round(t0 + len(y) / SR, 3), 'sub': SUBW.get(lid, SUB.get(lid, ''))})
# normalise speech to about -16 LUFS (measured after placement)
sf.write('out/vo_raw.wav', track, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/vo_raw.wav', '-af', 'loudnorm=I=-16:TP=-2:LRA=7', '-ar', str(SR), 'out/vo.wav'], check=True)
json.dump(times, open('vo/times.json', 'w'), indent=1, ensure_ascii=False)
for r in times: print(f"{r['start']:6.2f}-{r['end']:6.2f} {r['id']:5s} {r['sub']}")
