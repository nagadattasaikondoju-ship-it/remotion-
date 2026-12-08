"""4K master sources: Real-ESRGAN (realesr-general-x4v3, BSD-3, local CPU) on only what the edit shows.
1. Measure, frame by frame, which part of each take the edit uses (build.py's own framing), union per segment + margin.
2. Upscale that crop x4 and store it at x2 (= 2160-wide scale), with its offset, as out/ups/<segment>.mp4 + .json.
3. Upscale the Sage by Raghava clips (villa / drone / pool) and the 3 shortlist stills the same way.
/usr/bin/python3 -P upscale.py   (resumable: finished files are skipped)"""
import os, sys, json, subprocess, time, numpy as np, cv2, torch
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.environ['SC'] = '1'; os.environ['DRAFT'] = '1'
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '../../tools'))
import build as B
import upscale_realesr as U
from safetensors.torch import load_file
OUT = 'out/ups'; os.makedirs(OUT, exist_ok=True)

# ---- 1. measure the source rect each frame shows
rects = {s['name']: [] for s in B.SEG}
_orig = B.frame_speaker; _cur = {'seg': None}
def rec_frame_speaker(img, take, ts, z, face_y, w, h, punch=1.0, xoff=0.0):
    fx, fy = B.face(take, ts); s = z * punch * B.SC
    tx = w / 2 + B.P(xoff) - s * fx; ty = face_y * h - s * fy
    tx = B.clamp(tx, w - s * 1080, 0); ty = B.clamp(ty, h - s * 1920, 0)
    rects[_cur['seg']].append((-tx / s, -ty / s, (w - tx) / s, (h - ty) / s))
    return np.zeros((int(h), int(w), 3), np.uint8)
def fake_speaker_frame(seg, k):
    _cur['seg'] = seg['name']; return np.zeros((1920, 1080, 3), np.uint8)
B.frame_speaker = rec_frame_speaker; B.speaker_frame = fake_speaker_frame
B.grade_speaker = lambda img: img
for k in range(0, B.END_K0):
    B.compose(k)
CROPS = {}
for n, rs in rects.items():
    a = np.array(rs); m = 28
    x0, y0 = max(0, int(a[:, 0].min()) - m), max(0, int(a[:, 1].min()) - m)
    x1, y1 = min(1080, int(np.ceil(a[:, 2].max())) + m), min(1920, int(np.ceil(a[:, 3].max())) + m)
    x0 -= x0 % 2; y0 -= y0 % 2; x1 += x1 % 2; y1 += y1 % 2
    CROPS[n] = (x0, y0, x1, y1); print(n, 'crop', CROPS[n], (x1 - x0, y1 - y0), flush=True)
for r in list(B._readers.values()): r.close()
B._readers.clear()

# ---- 2. the model
torch.set_num_threads(os.cpu_count())
model = U.SRVGGNetCompact(); model.load_state_dict(load_file(U.WEIGHTS)); model.eval()
try: model = model.to(torch.bfloat16); DT = torch.bfloat16
except Exception: DT = torch.float32
def up2(rgb):
    """x4 Real-ESRGAN, then an area downscale to x2"""
    x = torch.from_numpy(np.ascontiguousarray(rgb)).permute(2, 0, 1)[None].to(DT) / 255
    with torch.inference_mode(): y = model(x).float().clamp(0, 1)[0].permute(1, 2, 0).numpy()
    y = (y * 255 + .5).astype(np.uint8)
    return cv2.resize(y, (rgb.shape[1] * 2, rgb.shape[0] * 2), interpolation=cv2.INTER_AREA)

def frames(path, ss, dur, vf, w, h):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', path, '-t', f'{dur:.3f}', '-an', '-vf', vf, '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.kill()

def encode(path, w, h):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '30', '-i', '-',
                             '-c:v', 'libx264', '-preset', 'medium', '-crf', '6', '-pix_fmt', 'yuv444p', path + '.part.mp4'], stdin=subprocess.PIPE)

t0 = time.time()
for s in B.SEG:
    n = s['name']; dst = f'{OUT}/{n}.mp4'
    if os.path.exists(dst): continue
    x0, y0, x1, y1 = CROPS[n]; nf = s['k1'] - s['k0']; enc = encode(f'{OUT}/{n}', (x1 - x0) * 2, (y1 - y0) * 2); done = 0
    for f in frames(B.FOOT.format(s['take']), s['a'], s['b'] - s['a'] + .2, 'transpose=1,fps=30', 1080, 1920):
        enc.stdin.write(up2(f[y0:y1, x0:x1]).tobytes()); done += 1
        if done % 10 == 0: print(f'{n} {done}/{nf}  {time.time() - t0:.0f}s', flush=True)
        if done >= nf + 2: break
    enc.stdin.close(); enc.wait(); os.replace(f'{OUT}/{n}.part.mp4', dst)
    json.dump({'ox': x0, 'oy': y0}, open(f'{OUT}/{n}.json', 'w'))
for name, (src, a, b) in B.SAGE.items():
    dst = f'{OUT}/sage_{name}.mp4'
    if os.path.exists(dst): continue
    enc = encode(f'{OUT}/sage_{name}', 2624, 1476); done = 0
    for f in frames(src, a, b - a + .1, 'fps=30', 1312, 738):
        enc.stdin.write(up2(f).tobytes()); done += 1
        if done % 10 == 0: print(f'sage_{name} {done}  {time.time() - t0:.0f}s', flush=True)
    enc.stdin.close(); enc.wait(); os.replace(f'{OUT}/sage_{name}.part.mp4', dst)
for name in B.STILLS:
    dst = f'{OUT}/still_{name}.png'
    if os.path.exists(dst): continue
    cv2.imwrite(dst, cv2.cvtColor(up2(B.sage_still(name)), cv2.COLOR_RGB2BGR))
print('done', f'{time.time() - t0:.0f}s')
