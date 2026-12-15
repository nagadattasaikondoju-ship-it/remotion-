# BuildOra VO: Kokoro hm_omega takes (vo/t<N>.wav, 24 kHz, made by tts.mjs from vo/lines.tsv) -> vo/voice.wav (48 kHz, 49.77 s).
# Each take is trimmed of Kokoro's ~0.5 s lead/tail silence, resampled to 48 kHz, placed on the reference's phrase start, and sped up
# gently (atempo <= 1.12) only if it overruns the time before the next line. Word times for the place-name pops -> vo/times.json.
import subprocess, json, numpy as np, soundfile as sf
SR, DUR = 48000, 49.77
L = [l.rstrip('\n').split('\t') for l in open('vo/lines.tsv')]
out = np.zeros(int(DUR * SR), np.float32); placed = []
for i, (a, b, t, *_) in enumerate(L, 1):
    x, sr = sf.read(f'vo/t{i}.wav', dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
    nz = np.nonzero(np.abs(x) > 10 ** (-45 / 20))[0]; x = x[max(0, nz[0] - int(.03 * sr)): nz[-1] + int(.12 * sr)]
    room = (float(L[i][0]) if i < len(L) else DUR) - float(a) - 0.06
    tempo = min(1.12, max(1.0, len(x) / sr / room))
    af = f'aresample={SR}' + (f',atempo={tempo:.4f}' if tempo > 1.0005 else '')
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-'],
                                     input=x.tobytes(), capture_output=True).stdout, np.float32)
    s = int(float(a) * SR); n = min(len(y), len(out) - s); out[s:s + n] += y[:n]; placed.append((float(a), float(a) + len(y) / SR))
    print(f'{i:2d} at {float(a):6.2f} len {len(y)/SR:5.2f} ends {float(a)+len(y)/SR:6.2f} room {room:5.2f} tempo {tempo:.3f}  {t[:44]}')
sf.write('vo/voice.wav', out / max(1e-6, np.abs(out).max()) * 0.89, SR)
# word times (faster-whisper small.en) for the pops: the three places (line 8) and "Pan India" (line 9)
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe('vo/voice.wav', word_timestamps=True, language='en', beam_size=5)
W = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
json.dump([{'w': w, 's': round(s, 3), 'e': round(e, 3)} for w, s, e in W], open('vo/words.json', 'w'), indent=0)
print(' '.join(w for w, *_ in W))
p8 = [w for w in W if placed[7][0] - .1 <= w[1] <= placed[7][1] + .1]; p9 = [w for w in W if placed[8][0] - .1 <= w[1] <= placed[8][1]]
print('line 8 words', p8); print('line 9 words', p9)
T = {'tKom': p8[0][1], 'tGac': p8[1][1], 'tSad': p8[-1][1], 'tFive': p9[0][1]} if len(p8) >= 3 and p9 else {}
json.dump({k: round(v, 3) for k, v in T.items()}, open('vo/times.json', 'w')); print(T)
