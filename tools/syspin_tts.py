"""Telugu TTS with SYSPIN's VITS voices (IISc SPIRE lab; licence CC BY 4.0, credit "Telugu TTS voice: SYSPIN, IISc Bangalore").
Weights (TorchScript) and the character list are downloaded into tools/models/syspin_te/ (gitignored):
  https://huggingface.co/SYSPIN/tts_vits_coquiai_TeluguFemale -> te_female.pt (te_female_vits_30hrs.pt) + chars.txt
  https://huggingface.co/SYSPIN/tts_vits_coquiai_TeluguMale   -> te_male.pt   (te_male_vits_30hrs.pt)   + chars_male.txt
The tokenizer below is re-implemented from the repos' extra.py (reviewed, not imported): vocab = <PAD> + punctuation +
characters + <BLNK>, text lower-cased, ';' and ':' -> ',', '-' -> ' ', brackets and quotes removed, blanks interspersed.
Telugu script only: write English words in Telugu script ("అడ్రస్", "హోమ్").

  tools/voice-clone/.venv/bin/python tools/syspin_tts.py male|female OUT.wav "తెలుగు వాక్యం"
"""
import sys, os, re, argparse
import numpy as np, torch, soundfile as sf

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models', 'syspin_te')
PUNCT = "!¡'(),-.:;¿? "

ap = argparse.ArgumentParser()
ap.add_argument('voice', choices=['male', 'female']); ap.add_argument('out'); ap.add_argument('text')
a = ap.parse_args()

letters = open(os.path.join(D, 'chars.txt' if a.voice == 'female' else 'chars_male.txt'), encoding='utf-8').read().strip('\n')
vocab = ['<PAD>'] + list(PUNCT) + list(letters) + ['<BLNK>']
c2i = {c: i for i, c in enumerate(vocab)}
blank = c2i['<BLNK>']

t = a.text.lower().replace(';', ',').replace(':', ',').replace('-', ' ')
t = re.sub(r'[<>()\[\]"]+', '', t)
t = re.sub(r'\s+', ' ', t).strip()
missing = sorted({c for c in t if c not in c2i})
if missing: print('warning: not in the voice vocabulary (dropped):', ''.join(missing), file=sys.stderr)
ids = [c2i[c] for c in t if c in c2i]
seq = [blank] * (len(ids) * 2 + 1); seq[1::2] = ids

net = torch.jit.load(os.path.join(D, f'te_{a.voice}.pt'), map_location='cpu')
with torch.no_grad():
    y = net(torch.tensor([seq], dtype=torch.long)).squeeze().cpu().numpy()
sf.write(a.out, y, 22050)
print(a.out, round(len(y) / 22050, 2), 's')
