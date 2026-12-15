# BuildOra brand kit (for the BuildOra versions of the three BRIDL360 reels)

Source: BuildOra's public Instagram, @buildd_ora (profile and posts, 14 Dec 2026). Only facts from those posts are used in the films.

## Logo
- `src/profile_logo_150.jpg`: their profile picture (150 px, the only logo file found).
- `src/profile_logo_x4.png`: the same, AI-upscaled ×4 (`tools/upscale_realesr.py`).
- `src/mark_keyed.png`: the skyline + house + crescent mark keyed off its cream background (their own artwork, not redrawn).
- `out/buildora_badge.png`: round badge rebuilt from that mark: cream disc, gold ring, "BUILD ORA" (Cinzel 600, BUILD navy / ORA gold), "BUILDING SPACES. CREATING FUTURES" (Poppins 600). The wordmark and tagline are re-typeset because the 150 px original is unreadable when enlarged.
- `out/buildora_lockup_light.png`: mark + wordmark for light backgrounds. `out/buildora_wordmark_dark.png`: wordmark for navy backgrounds.
- Rebuild: `node render_logo.cjs` (from `logo.html`).

## Colours (sampled from the logo and posts)
Navy #0E1C2E · Gold #C99A3E · Light gold #EBC77A · Cream #F1E8D8

## Type
Cinzel (OFL, google/fonts) for the wordmark and headlines; Poppins (OFL) for UI and body.

## Facts (from their posts)
- "BuildOra — Real Estate Consultant", "Channel Partner | Franchise", "Your Trusted Partner for Smart Investments".
- Taglines: "Building Spaces. Creating Futures", "Beyond Real Estate, Building Opportunities", "Invest · Own · Grow", "Let's Build a Better Tomorrow Together".
- Areas: Thane, Navi Mumbai, Pune, Mumbai (Dadar, Vikhroli), Panvel; Maharashtra & Gujarat (Dholera); "Pan India & Dubai".
- Offer seen: Panvel, 101 acres (plan pass), JV 50:50, "Investment & Development or Exclusive JV Proposal".
- Contact (public, on their posts): +91 91376 10669 · buildora.connect@gmail.com · Instagram @buildd_ora.
- Not found / not used: RERA number, company registration, website.
