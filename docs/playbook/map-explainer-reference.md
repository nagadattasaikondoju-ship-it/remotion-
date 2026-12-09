# Map explainer reels: @realtorspov.hyd and @yellow_yards (analysed 9 Dec 2026)

Source: 11 reels downloaded with yt-dlp and measured. Measurements: cuts with ffmpeg scene detection (threshold 0.3), loudness with ebur128, plus contact sheets and full-resolution crops of each reel's credit line.
Files are in the session scratchpad only, not in the repo, because they are third-party content. Use this page for technique, never to copy their branding.

## The numbers (what works)

| Account | Reel | Length | Result |
|---|---|---|---|
| Realtor's POV (26.2K followers, run by @noirehouse.in) | "Hyderabad isn't just Hyderabad" (GHMC zones, CURE Act) | 105 s | 101,905 likes · 792 comments |
| | Metro Phase 2 lines and stations | 137 s | 166,955 views |
| | Episode 11: Kukatpally (area-decode series) | 133 s | 273,691 views |
| | Listings, HMDA plots, "follow us" posts | — | 4–8K views |
| Yellow Yards (30.1K followers, verified) | ORR exit names | 56 s | 3,219,787 views · 171K likes · 782 comments |
| | Narsingi circle routes | 30 s | 53K likes |
| | RGIA "5 facts" in a 3D city | 104 s | 161,895 views |
| | Street interviews, villa tours | — | 6–11K views |

Map and explainer reels get 20–50x the views of their listing and tour posts. The biggest hit, ORR exits, is pure utility: "save this", not an ad.

## Technical facts (measured)

- 1080×1920. Realtor's POV runs at 30 fps; Yellow Yards' 3D reels run at 60 fps. Instagram's copies are 1.2–5 Mbps and about −14 LUFS.
- **No hard cuts.** Every map reel is one continuous "camera": 0–1 cuts in 90–180 s. Change comes from camera moves (zoom, pan, tilt) and overlays building on the map, not from editing.
- Voiceover is Tenglish. Captions are romanised Tenglish with one keyword in the accent colour.
- Every Realtor's POV scene prints a source line. The imagery and data it names:
  - "Imagery: Esri, Maxar"
  - "Copernicus Sentinel 2026, Google Earth"
  - "© OpenStreetMap contributors"
  - "Data: ANAROCK · Knight Frank · JLL · HMDA … Zone lines indicative"
  - "Routes & stations approximate · Sources: HMRL …"

## Realtor's POV: the "data-journalism map" look

- **Base map:** satellite imagery graded dark and desaturated, with a heavy vignette, so the overlays glow. The camera is pitched in 3D (tilted, like Google Earth). Some shots use Google 3D buildings.
- **Overlays:**
  - zones as translucent colour fills (gold, blue, purple, green) with dotted white borders;
  - metro lines as glowing neon paths; one reel extrudes them into a 3D elevated viaduct with station blocks;
  - dark pill labels with a green edge;
  - numbered red markers;
  - ₹ price tags.
- **Inserted graphics on the same map:**
  - a dot matrix ("1 dot = 1 lakh people");
  - document cards (GHMC Act struck out, "CURE Act PASSED");
  - a status checklist panel (✓ / ✕ / ! rows);
  - counters ("~1,839 km²", "1.3 crore+", "70+").
- **Type:** an Inter-style sans. One big white headline at top centre with a tiny letter-spaced kicker. The Tenglish caption sits at the bottom with its key word in green. The logo is small, top right.
- **Story:**
  - a question hook ("Mee area ye city lo?");
  - one idea per camera move;
  - an honest status line ("Okka nijam: … tentative");
  - comment and share CTAs ("Mee area ekkada? Comment cheyyandi", "family group lo share").
  - The source lines and "indicative" labels build trust.
- **How it's made (inferred, high confidence):** a programmatic web-map pipeline. A map engine (MapLibre/Mapbox GL or deck.gl) runs on satellite tiles with GeoJSON from OpenStreetMap, and is rendered frame by frame (Remotion-style). Google Earth Studio covers the 3D-building flyovers. Four things point to this:
  - the identical design-system layout across every episode;
  - the Inter type;
  - the data-style credit lines;
  - camera moves that are pure pitch, bearing and zoom.

## Yellow Yards: three different methods

1. **Flat 2D satellite tracing (ORR exits):**
   - saturated orange-graded satellite map;
   - the ORR loop draws on in cyan, then turns white;
   - exit labels pop in one by one, and a red dot travels the ring;
   - cloud intro with a Telangana outline and "ORR" in bold.
   - The classic After Effects + GEOlayers / Mapbox path animation. Simple and very effective.
2. **Route strokes on a real aerial (Narsingi circle):**
   - one drone shot of the interchange;
   - each ramp gets a coloured stroke drawn along it (blue, yellow, green, magenta, orange);
   - bold white italic labels: Gachibowli, Kokapet, Airport.
   - Trim paths over footage. Cheap and very shareable.
3. **Stylised 3D city (RGIA "5 facts"):**
   - low-poly white buildings, trees, golden-hour sky;
   - the airport plan outlined in yellow, a 3D plane, a coloured plot grid;
   - "5,500 ACRES" counters; a glowing India-map intro.
   - Blender (BlenderGIS or Blosm OSM extrusions) or Cinema 4D / Unreal. The heaviest method.

Brand: yellow highlight pills behind the key phrase, YY logo top right, end card on black.

## How to make these here (free and open first)

| Look | Tool (licence) | Notes |
|---|---|---|
| Pitched satellite map, glowing routes, zone fills, labels | **Remotion + MapLibre GL** (BSD); official guide at remotion.dev/docs/maps | Frame-exact camera. `turf` slices the line for the draw-on; React overlays for type. Render with `--gl=angle --concurrency=1`. |
| 3D extruded lines and viaducts, arcs, trips | **deck.gl** (MIT) + **hubble.gl** (MIT, visgl) | hubble.gl keyframes the deck.gl camera and layers and encodes video in the browser. |
| Photoreal 3D flyover (Google 3D buildings) | **Google Earth Studio** (free, attribution required); repo skill `map-animation` covers Earth Studio → After Effects | Or CesiumJS (Apache-2.0) + Google Photorealistic 3D Tiles (API key, free tier). |
| Stylised 3D city | **Blender + BlenderGIS** (GPL, github.com/domlysz/BlenderGIS) | Satellite basemap + OSM buildings (extruded by height or levels) + SRTM terrain. Repo skills `blender`, `blender-motion`. |
| Route strokes on drone footage | Remotion/HTML SVG path draw, or After Effects trim paths | Track the drone shot, or use a still. |
| Road, metro and boundary data | OpenStreetMap via Overpass or **osmnx** (MIT) → GeoJSON | ORR, metro lines, GHMC/HMDA boundaries. Label official data "indicative" as they do. |

**Imagery licences: check before commercial use.**
- Sentinel-2 (Copernicus) is free with attribution.
- EOX Sentinel-2 cloudless: 2016 is CC BY; later years are CC BY-NC-SA, which is non-commercial.
- Esri World Imagery and Mapbox/MapTiler satellite tiles need an account and their terms, usually with a key.
- Google Earth Studio footage needs the on-screen Google attribution.

**House rules still apply:** sound pipeline, captions as the exact spoken Tenglish, source line on data claims, no invented numbers.

## Recipe for a 60–90 s reel in our pipeline

1. **Script:** one hook question, 4–6 beats (one idea per camera move), an honest status line, a comment CTA.
2. **Data:** pull GeoJSON (OSM or official PDFs traced), list price/area claims with their sources.
3. **Base map:** MapLibre, satellite tiles, dark grade (brightness −30 to −40 %, saturation −30 %, vignette), pitch 45–60°.
4. **Camera:** a keyframe list of (lng, lat, zoom, pitch, bearing) per beat with slow eased moves, so it reads as one continuous shot.
5. **Overlays:** zone fills (20–30 % opacity, dotted border), glowing lines (2–3 stacked widths + blur), pill labels, counters, a source line.
6. **Voice and captions:** Naga's clone or SYSPIN Telugu; romanised Tenglish captions with one accent word.
7. **Sound:** house pipeline. A low bed, a soft whoosh on each camera move, a tick on each label pop.
8. **Render:** 1080×1920 at 30 fps (60 for 3D), high-bitrate master + share copy.
