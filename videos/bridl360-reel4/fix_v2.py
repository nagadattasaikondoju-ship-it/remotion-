"""Reel 4 polish pass v2 (10 Dec 2026, the team's notes): clearer, louder-sounding strategist voice + one black-and-white accent.
No re-cut: the picture is the delivered invideo export; only its audio is rebuilt from the stems and one span is desaturated.

  python3 fix_v2.py            -> out/BRIDL360_Reel4_v2_MASTER_1080.mp4 + out/BRIDL360_Reel4_v2_share.mp4

Why (measured): every line already sits within 3 dB in the old mix (-14.1 LUFS), but the strategist's answers carry 9 dB less
energy at 2-5 kHz and 13 dB less at 5-10 kHz than the host's questions: a soft, muffled delivery, not a quiet one. So his lines
get a clarity chain (box cut, presence lift, air shelf, a little harmonic excitement, firmer compression); the host only gets a
light clean-up. Music is ducked a further 4-6 dB under speech; the mix is mastered to -14 LUFS / -1 dBTP like Reels 2 and 3."""
import subprocess, numpy as np, os
import build as B                                     # segment roles and output times (SEGS)
SR = 48000; SRC = 'out/BRIDL360_Reel4_ThisOrThat_PropertyEdition_INVIDEO_1080.mp4'
D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout)
def run(args): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y'] + args, check=True)
def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32).reshape(-1, 2).copy(); n = int(D * SR); return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
def save(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p],
                               input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
os.makedirs('out/v2', exist_ok=True)

# 1. two voice chains on the raw voice stem (already cut to the timeline, in sync with the invideo picture within 13 ms)
COMMON = 'highpass=f=90:poles=2,afftdn=nr=8:nf=-50:tn=1'
HOST = COMMON + (',equalizer=f=300:t=q:w=1.2:g=-2,equalizer=f=3000:t=q:w=1:g=2,deesser=i=0.3,'
                 'acompressor=threshold=-20dB:ratio=3:attack=8:release=90:makeup=2')
STRAT = ('highpass=f=90:poles=2,afftdn=nr=16:nf=-48:tn=1'      # stronger de-noise BEFORE the lift, so the hiss is not boosted
         ',equalizer=f=350:t=q:w=1.0:g=-3.5'                      # boxiness / room
         ',equalizer=f=3200:t=q:w=0.9:g=6.5'                      # presence: the consonants he swallows
         ',highshelf=f=6500:g=5'                                  # air
         ',aexciter=amount=1:drive=4:blend=0:freq=4500:ceil=12000'  # rebuild the upper harmonics a soft voice lacks
         ',deesser=i=0.4'
         ',acompressor=threshold=-24dB:ratio=3.5:attack=10:release=80:makeup=4'   # 10 ms attack keeps the consonant edges
         ',agate=threshold=0.012:ratio=2:range=0.25:attack=5:release=120')       # gentle: dips room noise between words
run(['-i', 'out/voice_raw.wav', '-af', HOST, '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_f32le', 'out/v2/voice_host.wav'])
run(['-i', 'out/voice_raw.wav', '-af', STRAT, '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_f32le', 'out/v2/voice_strat.wav'])
h, s = load('out/v2/voice_host.wav'), load('out/v2/voice_strat.wav')

# role mask: 1 on the strategist's answers, 15 ms ramps at the joins
m = np.zeros(len(h), np.float32)
for g in B.SEGS:
    if g['role'] == 'a': m[int(g['k0'] / B.FPS * SR):int(g['k1'] / B.FPS * SR)] = 1
k = int(.015 * SR); m = np.convolve(m, np.ones(k) / k, 'same')[:, None]
def act_db(x, mask):                                   # speech level (loudest 60 % of 50 ms frames) where mask holds
    y = x[mask[:, 0] > .5].mean(1); f = y[:len(y) // 2400 * 2400].reshape(-1, 2400); r = np.sort(np.sqrt((f ** 2).mean(1)))[int(len(f) * .4):]
    return 20 * np.log10(np.sqrt((r ** 2).mean()) + 1e-9)
# match the strategist's speech level to the host's, then lift him 1 dB: his lines are the answers people stay for
g_s = act_db(h, 1 - m) - act_db(s, m) + 1.0
v = h * (1 - m) + s * (10 ** (g_s / 20)) * m
save('out/v2/voice.wav', v)
print(f'strategist gain {g_s:+.1f} dB')

# 2. bed: music ducked harder under the voice (sidechain), SFX as delivered; then master -14 LUFS / -1 dBTP (two-pass)
run(['-i', 'out/v2/voice.wav', '-i', 'out/music_bed.wav', '-i', 'out/sfxwork/result/r4_sfx_track.wav', '-filter_complex',
     '[1:a]aresample=48000,apad=whole_dur=%.3f[mu];[2:a]aresample=48000,apad=whole_dur=%.3f[sx];'
     '[mu][0:a]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300:makeup=1[md];'
     '[0:a][md][sx]amix=inputs=3:normalize=0:duration=first' % (D, D), '-c:a', 'pcm_f32le', 'out/v2/mix.wav'])
import json
j = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', 'out/v2/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=9:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
J = json.loads(j[j.index('{'):j.rindex('}') + 1])
run(['-i', 'out/v2/mix.wav', '-af', f"loudnorm=I=-14:TP=-1.0:LRA=9:measured_I={J['input_i']}:measured_TP={J['input_tp']}:measured_LRA={J['input_lra']}"
     f":measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true,alimiter=limit=0.89:level=false,aresample=48000",
     '-c:a', 'pcm_s24le', 'out/v2/mix_master.wav'])

# 3. picture: one black-and-white accent on the third "depends" (Q5 answer), 3-frame fade in, colour back on the cut to Q6
q5a = next(g for g in B.SEGS if g['beat'] == 'Q5' and g['role'] == 'a'); t0, t1 = q5a['k0'] / B.FPS, q5a['k1'] / B.FPS
sat = f"if(lt(t,{t0:.3f}),1,if(lt(t,{t0 + 0.1:.3f}),1-(t-{t0:.3f})/0.1,if(lt(t,{t1:.3f}),0,1)))"
VF = f"hue=s='{sat}',eq=contrast=1.08:enable='between(t,{t0:.3f},{t1:.3f})'"
V = ['-map', '0:v', '-map', '1:a', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', '30', '-movflags', '+faststart', '-shortest']
run(['-i', SRC, '-i', 'out/v2/mix_master.wav', '-vf', VF] + V + ['-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '16', '-c:a', 'aac', '-b:a', '320k', 'out/BRIDL360_Reel4_v2_MASTER_1080.mp4'])
run(['-i', SRC, '-i', 'out/v2/mix_master.wav', '-vf', VF] + V + ['-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '19', '-maxrate', '11M', '-bufsize', '22M',
     '-c:a', 'aac', '-b:a', '320k', 'out/BRIDL360_Reel4_v2_share.mp4'])
print(f'B&W {t0:.2f}-{t1:.2f} s')
