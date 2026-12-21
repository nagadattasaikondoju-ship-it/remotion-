"""Sage Kollur reel, Phase 2: clean and tighten the WhatsApp voiceover (9 Dec 2026).
Measured first: -22.9 LUFS, peak -5.4 dBFS, LRA 2.7 LU, noise floor -66..-78 dBFS (WhatsApp already denoised: NO extra NR,
it would only add artefacts). Spectrum: 80-200 Hz loudest band, 3-5 kHz -17.8 dB, nothing above ~12 kHz (AAC 128k lowpass).
Chain: HPF 75 Hz -> mud cut 280 Hz -2 dB -> presence +3 dB @ 3.6 kHz -> air +1.5 dB shelf @ 9 kHz -> de-ess -> comp 3:1
-> two-pass loudnorm -14 LUFS / -1 dBTP. Then dead air: lead-in trimmed to 0.12 s, pauses > 0.35 s shortened to 0.30 s
(cut from the middle of each pause, 12 ms crossfades), breaths kept. Writes out/voice_clean.wav + out/voice_timemap.json
(old->new time map for the word timings).
python3 audio_clean.py"""
import os, json, subprocess, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SRC = 'inputs/vo_whatsapp_2026-12-09.m4a'; SR = 48000
os.makedirs('out', exist_ok=True)

EQ = ('highpass=f=75:poles=2,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3600:t=q:w=1.0:g=3,'
      'highshelf=f=9000:g=1.5,deesser=i=0.35:m=0.5:f=0.5,'
      'acompressor=threshold=-24dB:ratio=3:attack=8:release=120:knee=4:makeup=2')

def run(*a): return subprocess.run(a, capture_output=True, text=True)
# pass 1: measure after EQ/comp
m = run('ffmpeg', '-hide_banner', '-nostats', '-i', SRC, '-af', EQ + ',loudnorm=I=-14:TP=-1:LRA=7:print_format=json', '-f', 'null', '-').stderr
j = json.loads(m[m.rfind('{'):m.rfind('}') + 1])
LN = (f"loudnorm=I=-14:TP=-1:LRA=7:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-af', EQ + ',' + LN + f',aresample={SR},alimiter=limit=0.87:attack=4:release=60:level=0', '-ac', '1', '-f', 'f32le', '-'],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.float32).copy()

# silence map on the processed voice: 10 ms RMS, -45 dBFS
hop = int(.01 * SR); n = len(x) // hop
rms = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, 1)) + 1e-9)
quiet = rms < -45
gaps = []; i = 0
while i < n:
    if quiet[i]:
        j0 = i
        while i < n and quiet[i]: i += 1
        gaps.append((j0 * .01, i * .01))
    else: i += 1
first_voice = next(e for s, e in gaps if s == 0.0) if gaps and gaps[0][0] == 0.0 else 0.0
last_voice = gaps[-1][0] if gaps and gaps[-1][1] >= n * .01 - .02 else len(x) / SR

# keep-segments: drop lead-in (keep 0.12 s), shorten inner pauses > 0.35 s to 0.30 s, keep 0.6 s tail
keep = []; cur = max(0.0, first_voice - .12)
for s, e in gaps:
    if s <= first_voice or e >= last_voice + .01: continue
    if e - s > .35:
        mid = (s + e) / 2; cut0, cut1 = mid - .15, mid + .15      # keep 0.15 s each side of the cut
        keep.append((cur, cut0)); cur = cut1
keep.append((cur, min(len(x) / SR, last_voice + .6)))

xf = int(.012 * SR); out = []; tmap = []; t_new = 0.0
for k, (a, b) in enumerate(keep):
    seg = x[int(a * SR):int(b * SR)].copy()
    if k > 0: seg[:xf] *= np.linspace(0, 1, xf)
    if k < len(keep) - 1: seg[-xf:] *= np.linspace(1, 0, xf)
    tmap.append(dict(old0=round(a, 3), old1=round(b, 3), new0=round(t_new, 3)))
    out.append(seg); t_new += len(seg) / SR
y = np.concatenate(out)
pk = np.abs(y).max(); print('peak dBFS %.2f' % (20 * np.log10(pk)))
import wave
with wave.open('out/voice_clean.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(dict(segments=tmap, src_dur=round(len(x) / SR, 3), new_dur=round(len(y) / SR, 3), first_voice=first_voice,
               cuts=[(round(keep[i][1], 3), round(keep[i + 1][0], 3)) for i in range(len(keep) - 1)]), open('out/voice_timemap.json', 'w'), indent=1)
print('in %.2fs -> out %.2fs, %d pauses shortened, lead trimmed from %.2fs' % (len(x) / SR, len(y) / SR, len(keep) - 1, first_voice))
