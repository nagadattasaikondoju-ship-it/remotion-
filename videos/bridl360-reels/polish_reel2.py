"""BRIDL360 Reel 2 polish pass (10 Dec 2026, the team's notes): same voice clarity chain as Reel 4 v2, music ducked under the
voice, two black-and-white accents on the "exposing" lines, exported to the series spec. No re-cut, no re-timing.

  python3 polish_reel2.py SOURCE.mp4     -> out/BRIDL360_Reel2_v2_MASTER_1080.mp4 + out/BRIDL360_Reel2_v2_share.mp4

Only the finished export exists for Reel 2 (no stems), so the voice is separated from the music with demucs htdemucs
(voice = mix - music), processed, and remixed. B&W (words from Whisper large-v3-turbo, edges on the edit's own cuts):
  1.70-3.03  "Ambani ki phone chestara? Ledu kada."      hard cut in on "Ambani", colour back on the cut at 3.03
  12.80-16.87 "cons ni hide chestaru. So final ga confusion matrame migulutundi."
             hard cut in on "cons", colour blooms back through the edit's transition into "Ade maa lanti advisor" (16.87-17.10)
Problem in black and white, the advisor (the answer) in colour. The red keyword captions stay red over the B&W picture."""
import os, sys, json, subprocess, numpy as np, soundfile as sf
SRC = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'out', 'reel2_v2'); os.makedirs(W, exist_ok=True)
SR = 44100
def run(a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y'] + a, check=True)
D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout)
b = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
mix = np.frombuffer(b, np.float32).reshape(-1, 2).copy()

# 1. separate: music = demucs (drums+bass+other), voice = mix - music
if not os.path.exists(f'{W}/music.wav'):
    import torch
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    torch.set_num_threads(4); m = get_model('htdemucs'); m.eval()
    x = torch.from_numpy(mix.T.copy()); ref = x.mean(0); xn = (x - ref.mean()) / (ref.std() + 1e-8)
    with torch.no_grad(): s = apply_model(m, xn[None], device='cpu', split=True, overlap=0.25, progress=False)[0]
    s = s * (ref.std() + 1e-8) + ref.mean(); music = (s.sum(0) - s[m.sources.index('vocals')]).T.numpy()
    sf.write(f'{W}/music.wav', music, SR, subtype='FLOAT')
music, _ = sf.read(f'{W}/music.wav', dtype='float32'); n = min(len(mix), len(music))
sf.write(f'{W}/voice_sep.wav', mix[:n] - music[:n], SR, subtype='FLOAT')

# 2. voice: the strategist chain from Reel 4 v2 (de-noise a little lighter: separated audio already lost its bed)
STRAT = ('highpass=f=90:poles=2,afftdn=nr=10:nf=-48:tn=1,equalizer=f=350:t=q:w=1.0:g=-3.5,equalizer=f=3200:t=q:w=0.9:g=6.5,'
         'highshelf=f=6500:g=5,aexciter=amount=1:drive=4:blend=0:freq=4500:ceil=12000,deesser=i=0.4,'
         'acompressor=threshold=-24dB:ratio=3.5:attack=10:release=80:makeup=4,agate=threshold=0.012:ratio=2:range=0.25:attack=5:release=120')
run(['-i', f'{W}/voice_sep.wav', '-af', STRAT, '-ar', '48000', '-c:a', 'pcm_f32le', f'{W}/voice.wav'])
# 3. music ducked under the voice, then master -14 LUFS / -1 dBTP (two-pass)
run(['-i', f'{W}/voice.wav', '-i', f'{W}/music.wav', '-filter_complex',
     '[1:a]aresample=48000[mu];[mu][0:a]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=300[md];'
     '[0:a][md]amix=inputs=2:normalize=0:duration=first', '-c:a', 'pcm_f32le', f'{W}/mix.wav'])
j = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f'{W}/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=9:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
J = json.loads(j[j.index('{'):j.rindex('}') + 1])
run(['-i', f'{W}/mix.wav', '-af', f"loudnorm=I=-14:TP=-1.0:LRA=9:measured_I={J['input_i']}:measured_TP={J['input_tp']}:measured_LRA={J['input_lra']}"
     f":measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true,alimiter=limit=0.89:level=false,aresample=48000,apad=whole_dur={D:.3f},atrim=0:{D:.3f}",
     '-c:a', 'pcm_s24le', f'{W}/mix_master.wav'])

# 4. picture: 1080x1920 30 fps (series spec) + the two B&W accents. Frames are graded in Python so the red keyword captions
#    ("cons", "confusion") stay red over the black-and-white picture (colour hold inside the caption band only).
BW = [(1.70, 3.03, 0.0, False), (12.80, 16.87, 0.23, True)]   # (in, out, colour fade-back s, hold the red/yellow caption words)
FW, FH, FPS = 1080, 1920, 30
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-vf', f'fps={FPS},scale={FW}:{FH}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       stdout=subprocess.PIPE)
INT = f'{W}/pic.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                        '-color_trc', 'bt709', INT], stdin=subprocess.PIPE)
import cv2
band = np.zeros((FH, 1), np.float32); band[880:1300] = 1                   # where the keyword captions sit
k = 0
while True:
    buf = dec.stdout.read(FW * FH * 3)
    if len(buf) < FW * FH * 3: break
    t = k / FPS; k += 1
    fr = np.frombuffer(buf, np.uint8).reshape(FH, FW, 3)
    w = None
    for a_, z_, fo, hold in BW:
        if a_ <= t < z_: w = (1.0, hold)
        elif fo and z_ <= t < z_ + fo: w = (1 - (t - z_) / fo, hold)
    if w is None: enc.stdin.write(fr.tobytes()); continue
    amt, hold = w
    f = fr.astype(np.float32)
    y = f @ np.float32([.2126, .7152, .0722]); y = np.clip((y - 128) * 1.08 + 128, 0, 255)
    gray = np.repeat(y[..., None], 3, 2)
    keep = np.zeros((FH, FW), np.float32)
    if hold:
        hsv = cv2.cvtColor(fr, cv2.COLOR_RGB2HSV_FULL).astype(np.float32); h, sat, val = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255, hsv[..., 2] / 255
        keep = (((h < 14) | (h > 340) | ((h > 38) & (h < 66))) & (sat > .55) & (val > .45)).astype(np.float32) * band
        keep = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)), (0, 0), 1.2)
    m = np.clip(keep, 0, 1)[..., None]
    out = f * m + gray * (1 - m)                      # B&W picture, caption words held in colour
    out = f * (1 - amt) + out * amt                   # colour fade-back
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
V = ['-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '320k', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
     '-movflags', '+faststart', '-shortest']
run(['-i', INT, '-i', f'{W}/mix_master.wav'] + V + ['-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '16', os.path.join(HERE, 'out', 'BRIDL360_Reel2_v2_MASTER_1080.mp4')])
run(['-i', INT, '-i', f'{W}/mix_master.wav'] + V + ['-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '19', '-maxrate', '11M', '-bufsize', '22M',
                                                    os.path.join(HERE, 'out', 'BRIDL360_Reel2_v2_share.mp4')])
print('done', D)
