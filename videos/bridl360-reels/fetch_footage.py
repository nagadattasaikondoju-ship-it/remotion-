"""Download the "bridl 360" Drive folder's clips (link-shared by the owner) at original quality into footage/.
The Drive connector caps downloads at 10 MB, so this uses Drive's public download endpoint; each file's size is checked.
python3 fetch_footage.py   (re-run safely: finished files are skipped)"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "footage")
URL = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"

def fetch(row):
    fid, size, name = row
    dst = os.path.join(OUT, name)
    if os.path.exists(dst) and os.path.getsize(dst) == size:
        return f"have {name}"
    for i in range(4):
        subprocess.run(["curl", "-sS", "-L", "-o", dst, URL.format(fid)])
        if os.path.exists(dst) and os.path.getsize(dst) == size:
            return f"ok   {name}"
        time.sleep(3 * (i + 1))
    return f"FAIL {name} ({os.path.getsize(dst) if os.path.exists(dst) else 0} of {size} bytes)"

def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for line in open(os.path.join(HERE, "files.tsv"), encoding="utf-8"):
        fid, size, name = line.rstrip("\n").split("\t")
        rows.append((fid, int(size), name))
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(fetch, rows))
    print("\n".join(res))
    sys.exit(1 if any(r.startswith("FAIL") for r in res) else 0)

if __name__ == "__main__":
    main()
