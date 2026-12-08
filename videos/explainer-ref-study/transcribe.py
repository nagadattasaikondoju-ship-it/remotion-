"""word-level transcripts of the references (faster-whisper large-v3-turbo, local CPU) -> out/<REF>_words.json"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8")
for r in sys.argv[1:]:
    segs, info = m.transcribe(f"ref/{r}.mp4", word_timestamps=True, vad_filter=False, beam_size=5)
    out = {"lang": info.language, "p": round(info.language_probability, 2), "segments": []}
    for s in segs:
        out["segments"].append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                                "words": [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in s.words]})
    json.dump(out, open(f"out/{r}_words.json", "w"), ensure_ascii=False, indent=0)
    print(r, info.language, round(info.language_probability, 2), " | ".join(f"{s['start']:.1f} {s['text']}" for s in out["segments"]), flush=True)
