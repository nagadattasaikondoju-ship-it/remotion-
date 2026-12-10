"""Reel 3 sound: voice (the 5 takes, cut as the picture), the user's music bed, and the SFX cue list for the house pipeline.
python3 make_audio.py  ->  out/voice.wav, out/music_bed.wav, out/bed.wav, sfx_cues.json"""
import os, json, subprocess, numpy as np
os.environ.setdefault('SC', '1')
import build as B

SR = 48000; D = B.N / B.FPS
def read(path, ss, dur):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-t', f'{dur:.4f}', '-i', path, '-vn', '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
def write(path, x):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', path],
                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)

# 1. voice: each segment at its exact frame span, 12 ms fades at every join
v = np.zeros((int(D * SR) + SR, 2), np.float32)
for s in B.SEG:
    n = int(round((s['k1'] - s['k0']) / B.FPS * SR)); x = read(B.FOOT.format(s['take']), s['a'], n / SR)[:n]
    f = int(.012 * SR); r = np.linspace(0, 1, f, dtype=np.float32)[:, None]; x[:f] *= r; x[-f:] *= r[::-1]
    i0 = int(round(s['k0'] / B.FPS * SR)); v[i0:i0 + len(x)] += x
v = v[:int(D * SR)]
write('out/voice_raw.wav', v)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice_raw.wav', '-af',
                'highpass=f=85,lowpass=f=14000,afftdn=nf=-28:nr=8,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,'
                'deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=3,alimiter=limit=0.9',
                '-c:a', 'pcm_f32le', 'out/voice.wav'], check=True)

# 2. music: the triumphant section start (beat 33.414 s) lands on the end card; ducked under the voice, lifted for the end
OFF = 33.414 - B.T_END
m = read('ref/music.mp3', OFF, D)
m = np.pad(m, ((0, max(0, int(D * SR) - len(m))), (0, 0)))[:int(D * SR)]
t = np.arange(len(m)) / SR
g_db = np.where(t < B.T_END - .08, -22.0, -9.0)
g_db = np.convolve(np.pad(g_db, (2400, 2400), mode='edge'), np.ones(4801) / 4801, 'valid')[:len(m)]   # 0.1 s glide
fade_in = np.clip(t / .35, 0, 1); fade_out = np.clip((D - t) / .9, 0, 1)
m = m * (10 ** (g_db / 20) * fade_in * fade_out)[:, None]
write('out/music_bed.wav', m)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/voice.wav', '-i', 'out/music_bed.wav', '-filter_complex',
                '[1:a][0:a]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=250[mb];[0:a][mb]amix=inputs=2:normalize=0:duration=first',
                '-c:a', 'pcm_f32le', 'out/bed.wav'], check=True)

# 3. SFX cues: only the moments that matter (house rule), times from the picture's own timeline
C = [(B.t_rule, 'paper', .6, 'the triangle is drawn: "okka RULE"'),
     (B.t_dab, 'pop', .55, 'rupee coin pops: "dabbulu"'),
     (B.T2, 'whoosh', .75, 'the triangle grows into the board (split)'),
     (B.t_manchi, 'pop', .65, 'GOOD lights: "Manchi"'),
     (B.t_cheap + .05, 'click', .6, 'CHEAP crossed out: "cheap gaa dorakadu"'),
     (B.t3_comp, 'hit', .85, 'cut to close-up: "COMPROMISE"'),
     (B.T4, 'whoosh', .7, 'zoom into the full board'),
     (B.t4_oke, 'magic', .55, 'all three corners light: "oke saari"'),
     (B.t4_ivv + .05, 'hit', .9, 'the triangle breaks, red cross: "ivvaleru"'),
     (B.t4_dec, 'pop', .6, 'two corners ticked: "decide"'),
     (B.t5_comment, 'click', .7, 'Post pressed: "comment"'),
     (B.t5_short, 'pop', .65, 'SHORTLISTED stamp'),
     (B.t5_pamp, 'chime', .6, 'shortlist message sent: "pampistaam"'),
     (B.T_END, 'hit', .9, 'end card: BRIDL360 logo build (on the music swell)')]
json.dump([{'t': round(a, 3), 'type': k, 'g': g, 'note': n} for a, k, g, n in C], open('sfx_cues.json', 'w'), indent=1)
print('music offset', round(OFF, 3), 'duration', round(D, 3), 'cues', len(C))
