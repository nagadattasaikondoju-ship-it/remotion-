"""Save Zane Hoyer's "Library of Viral Animations" (zanehoyer.com) locally.

100 animation prompts in 10 styles, plus each one's reference frame and demo video.
The site publishes them free, without sign-in, but states no licence, so the
output folder is gitignored: use locally, don't re-publish.

Usage:
  python3 -I tools/zane_hoyer_library.py [--no-video]

Reads the site's catalog.js as DATA (JSON after `window.catalog=`); it never runs it.
Writes docs/library/zane-hoyer/: one .md per style (every prompt in full), prompts/<style>/NN_<slug>.txt,
media/ (frames, covers, videos), catalog.json, INDEX.md.
"""
import json, os, re, sys, urllib.request

BASE = 'https://www.zanehoyer.com/'
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'library', 'zane-hoyer')
NO_VIDEO = '--no-video' in sys.argv
MIN_FREE = 400 * 1024 * 1024  # stop fetching videos below this much free disk


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (library fetch)'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def main():
    os.makedirs(ROOT, exist_ok=True)
    js = get(BASE + 'catalog.js').decode('utf-8').strip()
    cat = json.loads(js[js.index('['):js.rindex(']') + 1])
    json.dump(cat, open(os.path.join(ROOT, 'catalog.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    media = os.path.join(ROOT, 'media'); os.makedirs(media, exist_ok=True)
    index = ['# Zane Hoyer: Library of Viral Animations (local copy)', '',
             'Source: https://www.zanehoyer.com/ (free, no sign-in; no licence stated, so this folder is gitignored).', '',
             '| # | Style | Prompts | File |', '|---|---|---|---|']
    for i, st in enumerate(cat, 1):
        sdir = os.path.join(ROOT, 'prompts', st['id']); os.makedirs(sdir, exist_ok=True)
        md = [f"# {st['style']} (`{st['id']}`)", '', f"Cover: `media/{st['cover']}`", '']
        for j, sl in enumerate(st['slots'], 1):
            name = f"{j:02d}_{slug(sl['title'])}"
            open(os.path.join(sdir, name + '.txt'), 'w', encoding='utf-8').write(sl['text'].rstrip() + '\n')
            md += [f"## {j}. {sl['title']}", '',
                   f"*{sl['story']}* · {sl.get('seconds', '?')} s · frame `media/{sl['image']}`"
                   + (f" · video `media/{sl['video']}`" if sl.get('video') else ''), '',
                   '```text', sl['text'].rstrip(), '```', '']
        fn = f"{i:02d}-{slug(st['style'])}.md"
        open(os.path.join(ROOT, fn), 'w', encoding='utf-8').write('\n'.join(md))
        index.append(f"| {i} | {st['style']} | {len(st['slots'])} | [{fn}]({fn}) |")
    open(os.path.join(ROOT, 'INDEX.md'), 'w', encoding='utf-8').write('\n'.join(index) + '\n')
    print('prompts written:', sum(len(s['slots']) for s in cat))

    want = []
    for st in cat:
        want.append(st['cover'])
        for sl in st['slots']:
            want.append(sl['image'])
            if sl.get('video') and not NO_VIDEO:
                want.append(sl['video'])
    got = skipped = 0
    for key in dict.fromkeys(want):
        out = os.path.join(media, key)
        if os.path.exists(out) and os.path.getsize(out) > 0:
            got += 1; continue
        if key.endswith('.mp4'):
            fs = os.statvfs(ROOT)
            if fs.f_bavail * fs.f_frsize < MIN_FREE:
                skipped += 1; continue
        try:
            data = get(BASE + 'media/' + key)
        except Exception as e:  # noqa: BLE001
            print('failed', key, e); continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'wb').write(data); got += 1
    print('media saved:', got, 'skipped for disk space:', skipped)


if __name__ == '__main__':
    main()
