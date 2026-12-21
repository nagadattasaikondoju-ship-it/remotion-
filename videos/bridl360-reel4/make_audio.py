"""Reel 4 sound: voice (cut exactly as the picture), the user's music bed kept mild under the voice, and the SFX cue list for the
house pipeline (Openverse library -> real-sfx -> earshot). python3 make_audio.py -> out/voice.wav, out/music_bed.wav, out/bed.wav, sfx_cues.json"""
import os, json, subprocess, numpy as np
import build as B
from edl import FOOT, PICKS, CTA
SR = 48000; D = B.N / B.FPS
def read(path, ss, dur):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-t', f'{dur:.4f}', '-i', path, '-vn', '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
def write(path, x):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', path],
                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
# 1. voice: every segment at its frame span, 12 ms fades at the joins
v = np.zeros((int(D * SR) + SR, 2), np.float32)
for s in B.SEGS:
    n = int(round((s['k1'] - s['k0']) / B.FPS * SR)); x = read(FOOT.format(s['clip']), s['a'], n / SR)[:n]
    f = int(.012 * SR); r = np.linspace(0, 1, f, dtype=np.float32)[:, None]; x[:f] *= r; x[-f:] *= r[::-1]
    i0 = int(round(s['k0'] / B.FPS * SR)); v[i0:i0 + len(x)] += x
write('out/voice_raw.wav', v[:int(D * SR)])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice_raw.wav', '-af',
                'highpass=f=85,lowpass=f=14000,afftdn=nf=-28:nr=8,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,'
                'deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=3,alimiter=limit=0.9',
                '-c:a', 'pcm_f32le', 'out/voice.wav'], check=True)
# 2. music: the user's track (suspenseful, 107.7 BPM) from just after its quiet intro; mild under the voice, lifted for the end card
OFF = 1.9
m = read('ref/music.mp3', OFF, D); m = np.pad(m, ((0, max(0, int(D * SR) - len(m))), (0, 0)))[:int(D * SR)]
t = np.arange(len(m)) / SR
g_db = np.where(t < B.T_END - .05, -23.0, -10.0)
g_db = np.convolve(np.pad(g_db, (2400, 2400), mode='edge'), np.ones(4801) / 4801, 'valid')[:len(m)]
m = m * (10 ** (g_db / 20) * np.clip(t / .25, 0, 1) * np.clip((D - t) / 1.0, 0, 1))[:, None]
write('out/music_bed.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music_bed.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=250[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)
# 3. SFX: few, real recordings, only where the picture moves (house rule)
C = []
for tc in B.TRANS[:-1]: C.append((tc - .10, 'whoosh', .65, 'flash paper-cut into the next question'))
C.append((B.T_END - .10, 'whoosh', .7, 'flash paper-cut into the end card'))
for bid, ps in PICKS.items():
    for pt, st in ps: C.append((B.out_t(bid, pt), 'pop' if st != 'depends' else 'click', .55, f'{bid}: answer button {st}'))
C.append((B.out_t('Q4', 10.88), 'click', .5, 'Q4 hook: typing COMMENT'))
C.append((B.out_t('Q4', 10.88) + .75, 'pop', .6, 'Q4 hook: comment sent'))
C.append((B.T_END + .12, 'hit', .85, 'end card: BRIDL360 mark sweep'))
C.sort()
json.dump([{'t': round(a, 3), 'type': k, 'g': g, 'note': n} for a, k, g, n in C], open('sfx_cues.json', 'w'), indent=1)
print('duration', round(D, 3), 'cues', len(C))
