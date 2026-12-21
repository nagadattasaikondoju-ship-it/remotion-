#!/usr/bin/env bash
# Re-install the video-replicate skill (Vivek Mishra's, shared with the user via Drive folder
# 1Jt8C-E42qjJPv3o7nM-F3Uu3KMJP5Zjq "video-replicate", file replicate-editing.zip, 222 MB zip / 300 MB unpacked).
# Not committed (no licence; CREDITS: don't reuse its clips). Usage: bash tools/fetch_video_replicate.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; DEST="$ROOT/.claude/skills/video-replicate"
[ -f "$DEST/SKILL.md" ] && { echo "already installed: $DEST"; exit 0; }
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
curl -sL -o "$TMP/r.zip" "https://drive.usercontent.google.com/download?id=1rC34EyoQjngHbtdGD9UZIkUyGmiw5H8R&export=download&confirm=t"
file -b "$TMP/r.zip" | grep -q '^Zip archive' || { echo "download is not a zip (Drive refused?)"; exit 1; }
unzip -q "$TMP/r.zip" -d "$TMP/x" && rm "$TMP/r.zip" && mv "$TMP/x/video-replicate" "$DEST"
cd "$DEST" && python3 scripts/vr.py config --work "$ROOT/tools/video-replicate-work" >/dev/null && python3 scripts/vr.py build --quiet || true
python3 scripts/vr.py doctor || true
