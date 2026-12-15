# Real-ESRGAN x4 (tools/upscale_realesr.py model) on still images, RGB in/out via ffmpeg, then Lanczos down to max width.
#   /usr/bin/python3 -P up_still.py MAXW IN1 OUT1 [IN2 OUT2 ...]
import sys, subprocess, json, numpy as np, torch
sys.path.insert(0, '/home/user/remotion-/tools'); import upscale_realesr as U
from safetensors.torch import load_file
m = U.SRVGGNetCompact(); m.load_state_dict(load_file(U.WEIGHTS)); m.eval(); torch.set_num_threads(4)
maxw = int(sys.argv[1]); args = sys.argv[2:]
for src, dst in zip(args[::2], args[1::2]):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(','))
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(h, w, 3)
    t = torch.from_numpy(x.astype(np.float32) / 255).permute(2, 0, 1)[None]
    with torch.no_grad():
        y = torch.zeros(1, 3, h * 4, w * 4); T = 256; P = 16   # tiles with overlap
        for y0 in range(0, h, T):
            for x0 in range(0, w, T):
                a0, b0 = max(0, y0 - P), max(0, x0 - P); a1, b1 = min(h, y0 + T + P), min(w, x0 + T + P)
                o = m(t[:, :, a0:a1, b0:b1])
                oy, ox = (y0 - a0) * 4, (x0 - b0) * 4; hh, ww = (min(h, y0 + T) - y0) * 4, (min(w, x0 + T) - x0) * 4
                y[:, :, y0 * 4:y0 * 4 + hh, x0 * 4:x0 * 4 + ww] = o[:, :, oy:oy + hh, ox:ox + ww]
    out = (y[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255 + .5).astype(np.uint8)
    W2 = min(maxw, w * 4); H2 = round(h * 4 * W2 / (w * 4) / 2) * 2
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w*4}x{h*4}', '-i', '-', '-vf', f'scale={W2}:{H2}:flags=lanczos',
                    '-q:v', '2', dst], input=out.tobytes())
    print(f'{src.split("/")[-1]} {w}x{h} -> {W2}x{H2}', flush=True)
