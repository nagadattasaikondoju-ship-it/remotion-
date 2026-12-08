# Talking-head grade

`grade_frame.py` grades a frame with separate subject / background adjustments, using a subject matte from
`npx hyperframes remove-background <clip-or-frame> -o matte.png` (or `.webm` for video).

Looks, with targets measured from reference stills (L = CIELAB lightness 0–100):

| Look | Background | Face | Skin a*/b* | Notes |
|---|---|---|---|---|
| `studio` | neutral, walls lifted toward white, darks kept | ~L50 | +13 / +14.5 | clean high-key, full range, crisp |
| `cinematic` | room darkened, desaturated, vignette | ~L45 | +15.5 / +24 | warm golden subject, soft highlight glow |

    python pipeline/grade/grade_frame.py frame.png matte.png studio out.png

For a full clip, run the same function per frame with the matching matte frame (or apply the global part as the
ffmpeg recipe and the local part in DaVinci Resolve with Magic Mask).
