"""BuildOra VO in Prahlad's voice -> vo/voice.wav (49.77 s, 48 kHz) + vo/times.json.
9 of the 14 lines are his real recording (the WhatsApp voice note he made for the BRIDL360 version,
../bridl360-growth-reel/vo/team_vo.wav, cut at the quietest 10 ms between words, same placement as that build).
The 5 lines with words he never said are his cloned voice (Chatterbox, local; he agreed via the user, 14 Dec 2026):
vo/clone/c4.wav "Navi Mumbai is not a promise anymore." (+ his real "It is already growing."), c7 "Build Ora helps you find it.",
c8 "Panvel. Mumbai. Dholera.", c9 "Pan India, and Dubai.", c14 "Build Ora. Building spaces. Creating futures."
Each cloned line is matched to the loudness of his real lines; the whole track then gets the BRIDL build's EQ/compression,
levelled to -17.3 LUFS (assemble.sh lifts it to the reference VO level)."""
import json, subprocess, os, numpy as np
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR, DUR = 48000, 49.7667
def load(f, extra=""):
    af = "aresample=48000" + ("," + extra if extra else "")
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", af, "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
def tempo(x, k):
    return x if abs(k - 1) < 1e-3 else np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "f32le", "-"],
                                                                   input=x.tobytes(), capture_output=True).stdout, np.float32)
def rms(x):  # speech RMS: frames above -45 dBFS only
    f = x[:len(x) // 480 * 480].reshape(-1, 480); e = np.sqrt((f ** 2).mean(1)); e = e[e > 10 ** (-45 / 20)]; return float(np.sqrt((e ** 2).mean())) if len(e) else 1e-4
def trim(x, pad=.03):
    nz = np.nonzero(np.abs(x) > 10 ** (-42 / 20))[0]; return x[max(0, nz[0] - int(pad * SR)): nz[-1] + int(.08 * SR)]
def fade(x, ms=12):
    f = int(ms / 1000 * SR); x = x.copy(); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); return x
a = load("../bridl360-growth-reel/vo/team_vo.wav", "highpass=f=80,afftdn=nf=-42:nr=10")
W = json.load(open("vo/team_words.json"))
def quiet(t0, t1):
    i0, i1 = int(t0 * SR), max(int(t1 * SR), int(t0 * SR) + 480); hop = 480
    e = [np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(i0, i1 - hop + 1, hop // 4)]
    return (i0 + int(np.argmin(e)) * hop // 4 + hop // 2) / SR
def real(i, j):   # his words i..j, cut in the quiet just outside them
    s, e = W[i]["s"], W[j]["e"]
    ps = W[i - 1]["e"] if i else 0; ne = W[j + 1]["s"] if j + 1 < len(W) else len(a) / SR
    c0 = quiet(max(ps - .02, s - .16), s + .02) if i else max(0, s - .10); c1 = quiet(e - .02, min(ne + .02, e + .16))
    return fade(a[int(c0 * SR):int(c1 * SR)]), c0
# placement: (kind, source, start, latest end) - real phrases keep the BRIDL build's beats
P = [("real", (0, 15), 0.05, 5.50), ("real", (16, 25), 5.64, 8.75), ("real", (26, 36), 9.05, 12.80),
     ("clone", "c4", 13.85, 15.95), ("real", (43, 46), None, 17.85),
     ("real", (47, 50), 17.92, 20.15), ("real", (51, 57), 20.20, 23.70), ("real", (58, 62), 23.75, 25.35),
     ("clone", "c7", 25.42, 28.15), ("clone", "c8", 28.25, 30.50), ("clone", "c9", 30.58, 32.05),
     ("real", (73, 79), 32.40, 34.47), ("real", (80, 89), 34.50, 37.35), ("real", (90, 96), 37.40, 39.88),
     ("real", (97, 110), 39.92, 44.90), ("clone", "c14", 44.98, 49.50)]
segs = []
for kind, src, st, en in P:
    x = real(*src)[0] if kind == "real" else trim(load(f"vo/clone/{src}.wav", "highpass=f=80"))
    segs.append([kind, src, st, en, x])
ref_rms = np.median([rms(s[4]) for s in segs if s[0] == "real"])
out = np.zeros(int(DUR * SR) + SR, np.float32); placed = {}; prev_end = 0
for seg in segs:
    kind, src, st, en, x = seg
    if kind == "clone": x = (x * float(ref_rms / rms(x))).astype(np.float32)
    if st is None: st = max(prev_end + .28, 15.75)
    k = min(1.12, max(1.0, (len(x) / SR) / (en - st)))
    x = tempo(x, k); p = int(st * SR); out[p:p + len(x)] += x; prev_end = st + len(x) / SR
    placed[src if kind == "clone" else f"r{src[0]}"] = (st, prev_end, k)
    print(f"{kind:5s} {str(src):9s} at {st:6.2f} len {len(x) / SR:5.2f} ends {prev_end:6.2f} (room to {en:6.2f}) tempo {k:.3f}")
out = out[:int(DUR * SR)]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", "vo/_raw.wav"], input=out.tobytes())
def lufs(f):
    J = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(json.loads(J[J.rindex("{"):J.rindex("}") + 1])["input_i"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vo/_raw.wav", "-af", "equalizer=f=3200:t=q:w=1.3:g=1.5,acompressor=threshold=-26dB:ratio=2.2:attack=8:release=120", "-c:a", "pcm_f32le", "vo/_c.wav"])
g = -17.3 - lufs("vo/_c.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vo/_c.wav", "-af", f"volume={g:.2f}dB,alimiter=limit=0.94:level=0:attack=2:release=40", "-c:a", "pcm_s16le", "vo/voice.wav"])
os.remove("vo/_raw.wav"); os.remove("vo/_c.wav"); print(f"voice {lufs('vo/voice.wav'):.1f} LUFS")
# word times for the pops, from the placed track
m = WhisperModel("small.en", device="cpu", compute_type="int8")
ws = [(w.word.strip(), w.start, w.end) for s in m.transcribe("vo/voice.wav", word_timestamps=True, language="en", beam_size=5)[0] for w in s.words]
print(" ".join(w for w, *_ in ws))
s8, e8 = placed["c8"][:2]; s9 = placed["c9"][0]
w8 = [w for w in ws if s8 - .15 <= w[1] <= e8]; w9 = [w for w in ws if s9 - .15 <= w[1] <= s9 + .6]
T = {"tKom": max(w8[0][1], s8 + .03), "tGac": w8[1][1] if len(w8) > 1 else s8 + .62, "tSad": w8[2][1] if len(w8) > 2 else s8 + 1.24, "tFive": w9[0][1] if w9 else s9}
json.dump({k: round(float(v), 3) for k, v in T.items()}, open("vo/times.json", "w")); print("times", T, "line 8 words", w8)
# takes used (Chatterbox seed / similarity to his real voice, WavLM-SV; his real vs real 0.98):
# c4 = "Navi Mumbai…" seed 5, 0.95 · c7 seed 5, 0.93 · c8 seed 2, 0.95 · c9 = "Pan India, and Dubai." seed 3, 0.92 · c14 seed 5, 0.95
