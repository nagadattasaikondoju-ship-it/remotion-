"""Build the BRIDL360 knowledge-base PDF for Sage by Raghava + Silpa's RV Vibhuman.

Usage: python3 kb_pdf.py <workdir>   (workdir holds img/ with the downscaled photos and logos)
Writes <workdir>/kb.html; print it to PDF with print_pdf.cjs.
Facts come from out/PROJECT_DETAILS.md and ../bridl360-launch/DOSSIER.md (official sources unless tagged).
"""
import sys, html

W = sys.argv[1]
FONTS = '/home/user/remotion-/videos/bridl360-launch/fonts'

OFF = '<span class="tag off">Official</span>'
POR = '<span class="tag por">Portal: confirm</span>'
CHK = '<span class="tag chk">Confirm</span>'


def img(name, cap='', cls=''):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="img/{name}">{c}</figure>'


def table(rows, head=None, cls=''):
    h = ''
    if head:
        h = '<thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead>'
    b = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows)
    return f'<table class="{cls}">{h}<tbody>{b}</tbody></table>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def page(body, cls='', footer=True):
    f = '<div class="foot"><span>BRIDL360 · Project Knowledge Base</span><span class="pn"></span></div>' if footer else ''
    return f'<section class="page {cls}">{body}{f}</section>'


def head(kicker, title, color):
    return f'<div class="hd" style="--c:{color}"><div class="kick">{kicker}</div><h1>{title}</h1></div>'


SAGE = '#01434D'
VIB = '#B07A3C'
BR = '#004AAD'

pages = []

# ---------------- cover ----------------
pages.append(page(f'''
<div class="cover-img" style="background-image:url(img/sage_008.jpg)"></div>
<div class="cover-img2" style="background-image:url(img/vib_002.jpg)"></div>
<div class="cover-body">
  <img class="brlogo" src="img/bridl_logo_tile.png">
  <div class="kick" style="color:{BR}">BRIDL360 · Project Knowledge Base</div>
  <h1 class="ct">Sage by Raghava<br><span>&amp;</span> Silpa's RV Vibhuman</h1>
  <p class="sub">Everything about the two projects in one place: facts, approvals, floor plans, amenities, location, buyers, objections, talking points and the rules for what can and can't be said.</p>
  <div class="logos"><img src="img/01_Sage_by_Raghava_logo_teal.png"><img src="img/03_Silpas_RV_Vibhuman_logo_gold.png"></div>
  <div class="meta">Compiled 15 December 2026 · from the developers' websites, official brochures, floor-plan PDFs and films · for BRIDL360 sales, content and YouTube</div>
</div>''', 'cover', footer=False))

# ---------------- contents + how to read ----------------
toc = [
    ('1', 'The two projects at a glance', 'side-by-side comparison'),
    ('2', 'Sage by Raghava, Kollur', 'facts, villa, plans, clubhouse, amenities, specs, location, construction'),
    ('3', "Silpa's RV Vibhuman, Kondapur", 'facts, homes, plans, green and smart features, amenities, location'),
    ('4', 'The developers', 'Raghava · RV Nirmaan · Silpa Homes'),
    ('5', 'Selling with BRIDL360: "See every side"', 'the 360° check on each project, buyers, objections'),
    ('6', 'FAQ: quick answers', 'the questions buyers and viewers ask'),
    ('7', 'Say / don’t say · disclaimers', 'compliance for videos, posts and calls'),
    ('8', 'Open items and sources', 'what to confirm with the developers before quoting'),
]
pages.append(page(head('Contents', 'What is inside', BR) + '<div class="toc">' + ''.join(
    f'<div class="ti"><div class="tn">{n}</div><div><b>{t}</b><br><span>{d}</span></div></div>' for n, t, d in toc) + '</div>'
    + f'''<h2>How to read the facts</h2>
<p>Every fact is tagged by where it came from, so you know what is safe to say on camera or on a call.</p>
{table([[OFF, "From the developer's own website, brochure, floor-plan PDF or film. Safe to quote as published."],
        [POR, "From property portals (99acres, Square Yards, Housing.com, Westside Realty and others). Prices and sizes change: check with the developer's sales team before quoting."],
        [CHK, "Not stated officially, or the sources disagree. Do not quote until the developer confirms in writing."]], cls='legend')}
<div class="note"><b>All pictures in this document are the developers' artist's impressions (CGI renders) or plans</b>, unless a caption says otherwise. Say "artist's impression" whenever you show them.</div>'''))

# ---------------- 1. comparison ----------------
cmp_rows = [
    ['Where', 'Kollur, West Hyderabad (off the ORR)', 'Kondapur, in the city (HITEC City / Gachibowli belt)'],
    ['Product', '4 BHK triplex villas (G+2), private indoor pool in every villa', '2 &amp; 3 BHK apartments, 2 wings, cellar + 2 stilts + 10 floors'],
    ['Land', '20.86 acres', '1.53 acres'],
    ['Homes', '169 villas', '174 flats'],
    ['Sizes', 'Plots 335 and 400 sq yd · built-up about 5,647 / 6,370 sq ft ' + POR, '1,314–1,863 sq ft (saleable)'],
    ['Clubhouse', '28,500 sq ft, G+3 + terrace', '10,760 sq ft, first floor, indoor pool'],
    ['Approvals', 'TS RERA P01100008686', 'TS RERA P02400004756 · IGBC Pre-certified Gold · GHMC'],
    ['Hero fact', 'A private pool in every villa', '60% of flats face open greens · IGBC Gold'],
    ['Price band', '₹9.32–10.51 Cr ' + POR, '₹1.11–1.68 Cr ' + POR],
    ['Buyer', 'Villa upgraders, NRIs, CXOs, business families', 'IT / finance couples working in the west corridor, young families'],
    ['Developer', 'Raghava (Ventura Estate Developers)', 'RV Nirmaan Pvt Ltd + Silpa Homes Pvt Ltd'],
    ['Sales line', '+91 9289 21 21 21', '+91 88855 48844'],
]
pages.append(page(head('Section 1', 'The two projects at a glance', BR) + f'''
<div class="pair">{img('sage_002.jpg', 'Sage by Raghava: villa front elevation')}{img('vib_003.jpg', "Silpa's RV Vibhuman: both wings at dusk")}</div>
{table(cmp_rows, ['', '<span style="color:#7fd3dd">Sage by Raghava</span>', '<span style="color:#f2c28a">Silpa’s RV Vibhuman</span>'], 'cmp')}
<p class="small">One line each. <b>Sage:</b> a private estate where every villa has its own pool. <b>Vibhuman:</b> a green, smart home 10 minutes from the Financial District.</p>'''))

# ---------------- 2. Sage ----------------
sage_facts = [
    ['Developer', 'Raghava. Legal name on the brochure: <b>Ventura Estate Developers – Raghava</b> ' + OFF],
    ['Tagline', '"The Address of Distinction" · walkthrough film: "What life should be" ' + OFF],
    ['Address', 'Sy. No. 267, 268 &amp; 271, Kollur Village, Ramachandrapuram Mandal, Sangareddy District, Telangana 502300 ' + OFF],
    ['RERA', '<b>TS RERA P01100008686</b> ' + OFF],
    ['Land', '<b>20.86 acres</b> ' + OFF],
    ['Villas', '<b>169</b> villas, each with its own <b>private indoor swimming pool</b> ' + OFF],
    ['Type', '<b>4 BHK triplex villas, G+2</b> (some social posts say G+3; the website and brochure say G+2) ' + OFF],
    ['Plot sizes', '<b>335 sq yd</b> and <b>400 sq yd</b>, each in East- and West-facing versions ' + OFF],
    ['Built-up area', 'about 5,647 sq ft (Type A) and 6,370 sq ft (Type B) ' + POR],
    ['Price', 'from about ₹9.32 Cr (Type A) to ₹10.51 Cr (Type B) ' + POR],
    ['Every villa has', '4 bedrooms · 3 dedicated car parks · 2 rooms for domestic help · private indoor pool · EV-charging provision · lift provision ' + OFF],
    ['Roads', '40 ft internal roads, BT finish, landscaped ' + OFF],
    ['Contact', '+91 9289 21 21 21 · sales@raghava.world · sagebyraghava.world ' + OFF],
]
pages.append(page(head('Section 2 · Sage by Raghava, Kollur', 'Ultra-luxury villas with a pool in every home', SAGE) + f'''
<div class="hero">{img('sage_008.jpg', 'The whole 20.86-acre estate at sunrise (artist’s impression)')}</div>
{table(sage_facts, cls='facts')}''', 'sage'))

pages.append(page(head('Sage by Raghava · The villa', 'Inside a Sage villa', SAGE) + f'''
<div class="grid3">{img('sage_014.jpg', 'Private indoor pool, wooden-finish deck')}{img('sage_015.jpg', 'Ground-floor living')}{img('sage_025.jpg', 'Master bedroom')}</div>
<h2>The four villa plans</h2>
<p>Two plot sizes, each built East-facing and West-facing, each on three levels (ground, first, second). The official floor-plan set has 12 drawings: 335 East, 335 West, 400 East, 400 West × 3 floors.</p>
<div class="pair plans">{img('sage_059.jpg', '335 sq yd, East-facing: ground floor')}{img('sage_065.jpg', '400 sq yd, East-facing: ground floor')}</div>
<h2>Specifications worth saying</h2>
{ul(['<b>Smart home:</b> wired home automation with a smart assistant for lighting (Hager / Schneider / Lutron or equivalent), smart video door phone (Yale / Samsung or equivalent), smart lock on the main door.',
     '<b>Floors:</b> imported marble in the drawing and living rooms; vitrified tiles in bedrooms and kitchen; wood-finish tiles on balconies.',
     '<b>Doors and windows:</b> 8 ft solid-core doors with teak veneer; toughened-glass aluminium sliders; glass balcony railings.',
     '<b>Power and utilities:</b> 3-phase supply with prepaid meters; 100% DG backup; BMS for power, gas and water with centralised prepaid billing; WTP with softening; STP; heat-pump provision.',
     '<b>Safety and structure:</b> peripheral CCTV, boom barriers, clubhouse access control; RCC frame on an earthquake-resistant foundation.'])}''', 'sage'))

club = [
    ['Ground', 'Swimming pool · banquet hall · crèche · pre-function area · provisional store · reception'],
    ['1st', 'Indoor games · badminton court · squash court · outdoor café'],
    ['2nd', 'Mini bowling alley · activity room'],
    ['3rd', 'Spa · gym · salon · gentleman’s lounge · yoga deck'],
    ['Terrace', 'Open-air theatre · bar · seating area'],
]
pages.append(page(head('Sage by Raghava · Clubhouse and amenities', '28,500 sq ft clubhouse and 44 outdoor features', SAGE) + f'''
<div class="grid3">{img('sage_012.jpg', 'Clubhouse by day')}{img('sage_037.jpg', 'Clubhouse pool deck')}{img('sage_043.jpg', 'Mini bowling alley')}</div>
<h2>Clubhouse, floor by floor {OFF}</h2>
{table(club, ['Floor', "What's there"])}
<h2>Outdoor amenities (master-plan legend, 44 items) {OFF}</h2>
{ul(['<b>Arrival:</b> entry/exit arch with security cabin · water feature with bubblers · bus bay with shelter.',
     '<b>Pools:</b> pool plaza with main pool, kids’ pool, shallow pool and loungers · outdoor shower room · stepped seating.',
     '<b>Social:</b> party lawn · co-work zone · social plaza · yoga / meditation deck.',
     '<b>Sports:</b> mini soccer · tennis and basketball lawn · sand court (beach volleyball, kho kho, kabaddi) · skate park · rock-climbing wall and slide · trampoline · cricket practice net · outdoor gym.',
     '<b>Children and elders:</b> children’s play area with an elevated walkway · elders’ court.',
     '<b>Gardens:</b> fruit orchard with mound · butterfly, edible, herb, aromatic and therapeutic gardens · zen garden with water feature · reflexology path · hobby corner · tree court.'])}''', 'sage'))

loc_s = [
    ['Road and air', 'ORR 10 min · Neopolis 9 min · Financial District 20 min · RGIA airport 43 min'],
    ['Business hubs', 'Kollur SEZ 5 min · Kokapet SEZ 15 min · US Consulate 17 min · Wave Rock 21 min'],
    ['Schools', 'DPS 5 min · Birla Open Minds 5 min · Samasthi International 10 min · ICFAI 10 min · Rockwell International 15 min'],
    ['Hospitals', 'Continental 18 min · Sunshine 22 min · AIG 25 min'],
    ['Offices', 'Google 22 min · Amazon / Wipro / Infosys 23 min · Accenture / Microsoft 25 min'],
    ['Leisure', 'Gandipet Lake 10 min · Skyzone 10 min · Golkonda Resorts 15 min · Sarath City Capital Mall 30 min'],
]
cons = [
    ['Villa slabs (ground to 2nd floor)', 'All 169 villas complete'],
    ['Ground-floor brickwork', '154 villas'],
    ['1st-floor brickwork', '146 villas'],
    ['2nd-floor brickwork', '138 villas'],
    ['Internal plaster', '106 villas'],
    ['External plaster', '54 villas'],
    ['Clubhouse (G+3 slabs and terrace works)', '100% complete'],
    ['Boundary wall', 'In progress'],
]
pages.append(page(head('Sage by Raghava · Location and progress', 'Where it is and how far it has got', SAGE) + f'''
<div class="pair">{img('sage_056.jpg', 'Master plan')}{img('sage_057.jpg', 'Location map')}</div>
<h2>Drive times (developer's figures) {OFF}</h2>
{table(loc_s, cls='facts')}
<h2>Construction status, as on 9 May 2026 {OFF}</h2>
<p class="small">From the developer's own construction-update film (titled "April 2026"; the status inside is dated 9 May 2026). Check the newest monthly update on Raghava's YouTube channel before quoting progress.</p>
{table(cons, ['Work', 'Status'])}''', 'sage'))

# ---------------- 3. Vibhuman ----------------
vib_facts = [
    ['Developer', '<b>RV Nirmaan Pvt Ltd</b> with <b>Silpa Homes Pvt Ltd</b> ("A project by RV Nirmaan"; portals call it RV Silpa Homes). "60+ years of combined experience" ' + OFF],
    ['Tagline', '"Live Green, Live Smart" · "Eco-intelligent homes" · "Celebrating Luxury Living" ' + OFF],
    ['Address', 'Sy. No. 218/3, Kondapur, Serilingampally Mandal, RR District 500084. Corporate office: Road No. 3, Srinagar Colony, Banjara Hills ' + OFF],
    ['RERA', '<b>TS RERA P02400004756</b> · GHMC property no. 1/C20/00314/2022 ' + OFF],
    ['Green rating', '<b>IGBC Pre-certified Gold</b> (IGBC no. IGBCGH220106) ' + OFF],
    ['Land', '<b>1.53 acres</b> ' + OFF],
    ['Homes', '<b>174 flats</b>, <b>2 &amp; 3 BHK</b>, <b>1,314–1,863 sq ft</b> ' + OFF + ' (the microsite’s split, 2 BHK 1,314–1,323 / 3 BHK 1,617–1,847, ' + CHK + ')'],
    ['Structure', '<b>2 wings</b>, cellar + 2 stilts + <b>10 floors</b> ' + OFF],
    ['Privacy', '"3 side open residences" · "no common walls" ' + OFF],
    ['Green-facing', '<b>60% of flats face open spaces and landscaped greens</b> · hanging gardens · dual balconies · low density ' + OFF],
    ['Price', 'from about ₹1.11–1.18 Cr (the developer’s ad banners say "starting ₹1.11 Cr*" and "₹1.18 Cr onwards") up to about ₹1.68 Cr ' + POR],
    ['Possession', 'one portal says April 2028; not stated officially ' + CHK],
    ['Contact', '+91 88855 48844 · rvnirmaan.com · vibhuman.rvnirmaan.com ' + OFF],
]
pages.append(page(head("Section 3 · Silpa's RV Vibhuman, Kondapur", 'Green, smart 2 &amp; 3 BHK homes in the city', VIB) + f'''
<div class="hero">{img('vib_002.jpg', 'Both wings, three-quarter view (artist’s impression)')}</div>
{table(vib_facts, cls='facts')}''', 'vib'))

pages.append(page(head("Silpa's RV Vibhuman · Green and smart", 'Live green, live smart', VIB) + f'''
<div class="grid3">{img('vib_006.jpg', 'Podium and hanging gardens')}{img('vib_005.jpg', 'Entrance driveway at sunrise')}{img('vib_008.jpg', 'Top view')}</div>
<h2>Smart and sustainable features {OFF}</h2>
{ul(['<b>Smart home:</b> "selective smart home automation" (smart lighting and fan control) and a smart-speaker setup; home-automation-ready apartments (Pert or equivalent); video door phone and intercom provision; CC camera provision. Keep the word "selective" when you describe it.',
     '<b>Water:</b> efficient fixtures, rainwater harvesting, on-site STP whose treated water is used for landscaping and flushing.',
     '<b>Energy:</b> solar water heater for the master bath · solar fencing · LED street lights.',
     '<b>EV and power:</b> EV charging provision in visitor parking (2 spots) · power backup for common areas.',
     '<b>Access and safety:</b> 24/7 security provision · disabled-friendly ramps.'])}
<h2>Clubhouse: 10,760 sq ft on the first floor {OFF}</h2>
<div class="pair">{img('vib_014.jpg', 'Indoor swimming pool')}{img('vib_012.jpg', 'Banquet / multipurpose hall')}</div>
{ul(['Indoor swimming pool · gym · indoor games · two multipurpose halls · <b>two guest rooms</b> · yoga / meditation hall · unisex-salon provision · elders’ meeting point.'])}''', 'vib'))

loc_v = [
    ['Schools', 'Arbor International 1 min · Chirec 3 min · HCU 10 min · Oakridge 15 min · DPS 15 min'],
    ['Offices', 'BHEL 5 min · Cyber Towers 10 min · Mindspace 10 min · Financial District 10 min · ORR (Gachibowli X Road) 10 min'],
    ['Hospitals', 'KIMS Kondapur · AIG · Yashoda Hitec City · Care Gachibowli · Continental: all about 10 min'],
    ['Leisure', 'Botanical Garden 5 min · IKEA 10 min · Inorbit Mall 12 min · Durgam Cheruvu Cable Bridge 12 min'],
]
pages.append(page(head("Silpa's RV Vibhuman · Plans and location", 'Site, floors and the neighbourhood', VIB) + f'''
<div class="pair">{img('vib_017.jpg', 'Site plan, top view')}{img('vib_022.jpg', 'Location map')}</div>
{img('vib_019.jpg', 'Typical floor plan, floors 2–10 (from the official plan PDF)', 'wide')}
<h2>Outdoor amenities {OFF}</h2>
{ul(['Multi-game / basketball court · cricket practice pitch · jogging track · skating area.',
     'Party lawn · open lawn · amphitheatre · pergola · meditation deck · gazebo / toddler park · elders’ seating.',
     'Pet park · heritage tree plaza · vertical garden · tower drop-off · car parking bay.'])}
<h2>Drive times (developer's figures) {OFF}</h2>
{table(loc_v, cls='facts')}''', 'vib'))

# ---------------- 4. developers ----------------
pages.append(page(head('Section 4', 'The developers', BR) + f'''
<div class="dev"><img src="img/05_Raghava_developer_logo_gold.png"><div>
<h3>Raghava (Sage by Raghava)</h3>
<p>Hyderabad developer; the legal entity on the Sage brochure is <b>Ventura Estate Developers – Raghava</b>. Other Raghava projects named on its website: <b>IRIS</b> (three towers joined by a 1,00,000 sq ft "Sky Island") and <b>WAVE</b> (a 19th-floor Sky Bridge). Office: 4th Floor, G-Square Building, beside Raidurgam Police Station (the website also lists My Scape Road, opposite Medicover Hospital, Financial District). Publishes monthly construction-update films on YouTube. {OFF}</p></div></div>
<div class="dev"><img src="img/08_RV_Nirmaan_logo_dark_text.png"><div>
<h3>RV Nirmaan Pvt Ltd (Silpa's RV Vibhuman)</h3>
<p>Lead developer of Vibhuman ("A project by RV Nirmaan"). Corporate office: Road No. 3, Srinagar Colony, Banjara Hills. Website rvnirmaan.com; project microsite vibhuman.rvnirmaan.com. {OFF}</p></div></div>
<div class="dev"><img src="img/04_Silpa_Homes_logo.png"><div>
<h3>Silpa Homes Pvt Ltd (Silpa's RV Vibhuman)</h3>
<p>Co-developer; its name is in the project name ("Silpa's RV Vibhuman") and its logo is on the brochure cover beside RV Nirmaan's. The brochure gives the partnership "60+ years of combined experience". {OFF}</p></div></div>
<div class="note">Use the developers' logos only to identify their projects. Don't present a video or post as made or approved by them unless they have said so in writing.</div>'''))

# ---------------- 5. BRIDL360 angle ----------------
q = [
    ['Location', 'Kollur, off the ORR: 10 min to the ORR, 9 min to Neopolis, 20 min to the Financial District; schools (DPS, Birla Open Minds) 5 min.', 'Kondapur: 10 min to the Financial District, Cyber Towers, Mindspace and the ORR; Arbor International 1 min; 4 big hospitals about 10 min.'],
    ['Approvals', 'TS RERA P01100008686.', 'TS RERA P02400004756 · IGBC Pre-certified Gold · GHMC approved.'],
    ['Lifestyle', 'Private indoor pool in every villa; 28,500 sq ft clubhouse (bowling, squash, spa, rooftop theatre and bar); 44 outdoor features on 20.86 acres.', '60% of homes face greens; 3-side-open homes with no common walls; indoor pool club with guest rooms; pet park, jogging track.'],
    ['Future', 'Real progress on site: all 169 villas’ slabs done and the clubhouse structure complete (as on 9 May 2026).', 'Green building (lower water and power use), EV provision, smart-home ready, in an established IT corridor.'],
]
pages.append(page(head('Section 5 · Selling with BRIDL360', '"See every side": the 360° check', BR) + f'''
<p>BRIDL360's promise is that buyers see every side of a property, not just the brochure elevation. Use these four sides for both projects in calls, site visits, reels and YouTube videos.</p>
{table(q, ['Side', 'Sage by Raghava', "Silpa's RV Vibhuman"], 'cmp q')}
<h2>Who buys, and what they worry about</h2>
{table([
    ['<b>Who</b>', 'Entrepreneurs, CXOs, NRI families, 38–60; upgrading to a statement address, often multi-generational.', 'IT / finance couples, 30–42, working in Gachibowli, HITEC City or the Financial District; first or second home, 1–2 children.'],
    ['<b>Want</b>', 'Privacy, a pool at home, legacy, space to host.', 'Time back from the commute, a green outlook, a safe community, resale value.'],
    ['<b>Worry</b>', 'Distance from the core; delivery risk.', 'Density; build quality; "is the smart home real?".'],
    ['<b>Answer with</b>', 'RERA number; the dated construction update; drive times to the ORR and Neopolis; 20.86 acres for 169 homes.', 'RERA + IGBC Gold; 60% green-facing; 174 homes on 1.53 acres in 2 wings, 3-side open; the exact word "selective" for automation.'],
], ['', 'Sage by Raghava', "Silpa's RV Vibhuman"], 'cmp')}
<div class="note"><b>Before BRIDL360 markets either project publicly</b>, have written authorisation from each developer (channel-partner agreement) covering the use of their name, renders and footage.</div>'''))

# ---------------- 6. FAQ ----------------
faq = [
    ('Is Sage by Raghava RERA-registered?', 'Yes: TS RERA P01100008686.'),
    ('How many villas, and on how much land?', '169 villas on 20.86 acres.'),
    ('Does every Sage villa really have its own pool?', 'Yes, the developer’s website, brochure and films say every villa has a private indoor swimming pool.'),
    ('What sizes are the Sage villas?', 'Plots of 335 and 400 sq yd (East and West facing), 4 BHK on G+2. Built-up about 5,647 and 6,370 sq ft per portals: confirm with sales.'),
    ('What does a Sage villa cost?', 'Portals list about ₹9.32 Cr to ₹10.51 Cr. Always quote the developer’s current price sheet instead.'),
    ('How far has Sage been built?', 'As on 9 May 2026: all 169 villas have ground-to-2nd-floor slabs done, and the clubhouse structure is complete. Check the latest monthly update before quoting.'),
    ('Is Vibhuman RERA-registered?', 'Yes: TS RERA P02400004756.'),
    ('What is IGBC Gold?', 'A green-building rating by the Indian Green Building Council. Vibhuman is IGBC Pre-certified Gold (no. IGBCGH220106): designed to save water and energy.'),
    ('What homes does Vibhuman have?', '174 flats, 2 &amp; 3 BHK, 1,314–1,863 sq ft, in 2 wings of 10 floors on 1.53 acres.'),
    ('Is the Vibhuman smart home fully automated?', 'It is "selective smart home automation": smart lighting and fan control and a smart-speaker setup, plus automation-ready wiring. Don’t call it fully automated.'),
    ('What does a Vibhuman flat cost?', 'The developer’s ads say from ₹1.11 Cr*; portals go up to about ₹1.68 Cr. Quote the current price sheet.'),
    ('When is possession?', 'Neither developer states a date in the material we have. Check the RERA pages or ask the developers; don’t guess.'),
]
pages.append(page(head('Section 6', 'FAQ: quick answers', BR) + '<div class="faq">' + ''.join(
    f'<div class="qa"><b>{q_}</b><p>{a}</p></div>' for q_, a in faq) + '</div>'))

# ---------------- 7. say / don't say ----------------
pages.append(page(head('Section 7', "Say / don't say", BR) + f'''
<div class="two">
<div class="say"><h2>Say</h2>{ul(['The RERA number of the project, on screen as well as spoken.',
 '"Artist’s impression" on every render (nearly every picture of both projects is CGI).',
 'Construction progress <b>with its date</b> ("as on 9 May 2026").',
 'Drive times as "approximate" (they are the developers’ figures).',
 'Prices as "starting from" and "subject to change", from the current price sheet.',
 'The exact official wording: "selective smart home automation", "IGBC Pre-certified Gold", "60% of flats facing open spaces".'])}</div>
<div class="dont"><h2>Don't say</h2>{ul(['Assured returns, guaranteed appreciation or rental yield.',
 'Possession dates you can’t source.',
 '"Best", "No. 1", "cheapest" or any claim you can’t prove.',
 'That stock lifestyle photos are the project: the Vibhuman brochure’s people at the pool, gym and lawn, and the smart-speaker image, are stock.',
 'That BRIDL360 is the developer, or that the developer made your video.',
 'Customer or follower counts that aren’t verified.'])}</div></div>
<h2>Disclaimer to put on videos and posts</h2>
<div class="disc">All images are artist's impressions and are for illustration only. Prices, sizes and specifications are indicative and subject to change; please refer to the developer's latest price sheet and agreement. Drive times are approximate. Sage by Raghava: TS RERA P01100008686. Silpa's RV Vibhuman: TS RERA P02400004756.</div>'''))

# ---------------- 8. open items + sources ----------------
open_items = [
    ['Sage', 'Current price sheet and built-up areas per villa type (portal figures only so far).'],
    ['Sage', 'Latest monthly construction update (replace the 9 May 2026 status).'],
    ['Sage', 'Possession date per RERA.'],
    ['Sage', '4K masters of the walkthrough film and the raw drone footage; written OK to use them.'],
    ['Vibhuman', 'Current price sheet; the 2 BHK / 3 BHK size split.'],
    ['Vibhuman', 'Possession date per RERA (a portal says April 2028).'],
    ['Vibhuman', 'Real site photos or drone and show-flat interiors (only renders and stock exist).'],
    ['Both', 'Written channel-partner authorisation for BRIDL360 to use names, renders and footage.'],
    ['BRIDL360', 'Website URL for end cards; vector logo master.'],
]
src = ['sagebyraghava.world: Home, The Villa, Clubhouse, Location, Specifications, Floor plans',
       'Sage by Raghava official brochure (39 pages)',
       'Raghava YouTube: "What Life Should Be" walkthrough film; construction-update film (status as on 9 May 2026)',
       'rvnirmaan.com/properties/silpa-rv-vibhuman · vibhuman.rvnirmaan.com',
       "Silpa's RV Vibhuman official brochure (16 pages)",
       'RV Vibhuman typical and first-floor plan PDFs (26.12.2022, IGBC model)',
       'Portals, for prices and sizes only: westsiderealty.in, homefleet.in, jllhomes.co.in (Sage); squareyards.com, 99acres.com, housing.com, rezy.in (Vibhuman)']
pages.append(page(head('Section 8', 'Open items and sources', BR) + f'''
<h2>Confirm with the developers before quoting</h2>
{table(open_items, ['Project', 'What to get'])}
<h2>Sources</h2>{ul(src)}
<h2>Companion files</h2>
<p class="small">Already sent separately: the Sage photo zip (70 photos), the Vibhuman photo zip (24 photos) and the logo zip (8 logos, transparent PNG and SVG).</p>
<div class="end"><img src="img/bridl_logo_tile.png"><div><b>BRIDL360</b><br>See every side. Choose with certainty.</div></div>'''))

css = f'''
@font-face{{font-family:Pop;src:url({FONTS}/Poppins-Regular.ttf)}}
@font-face{{font-family:Pop;font-weight:500;src:url({FONTS}/Poppins-Medium.ttf)}}
@font-face{{font-family:Pop;font-weight:600;src:url({FONTS}/Poppins-SemiBold.ttf)}}
@font-face{{font-family:Pop;font-weight:700;src:url({FONTS}/Poppins-Bold.ttf)}}
@font-face{{font-family:Pop;font-weight:300;src:url({FONTS}/Poppins-Light.ttf)}}
@font-face{{font-family:Ser;src:url({FONTS}/InstrumentSerif-Regular.ttf)}}
@font-face{{font-family:Ser;font-style:italic;src:url({FONTS}/InstrumentSerif-Italic.ttf)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:Pop;color:#1d232b;font-size:9.6pt;line-height:1.45;counter-reset:pg}}
.page{{width:210mm;height:297mm;padding:16mm 15mm 18mm;position:relative;overflow:hidden;page-break-after:always;counter-increment:pg;background:#fff}}
.foot{{position:absolute;left:15mm;right:15mm;bottom:8mm;display:flex;justify-content:space-between;font-size:7.5pt;color:#8a93a0;border-top:0.5pt solid #e1e5ea;padding-top:2.5mm}}
.pn:after{{content:counter(pg)}}
.hd{{border-left:3.5mm solid var(--c);padding-left:5mm;margin:0 0 6mm}}
.kick{{font-size:8pt;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:#6a7480}}
h1{{font-family:Ser;font-weight:400;font-size:27pt;line-height:1.08;margin:1mm 0 0}}
h2{{font-size:11pt;font-weight:600;margin:5mm 0 2mm;color:#0f1720}}
h3{{margin:0 0 1mm;font-size:11pt}}
p{{margin:0 0 2.5mm}}
.small{{font-size:8.5pt;color:#4a5562}}
ul{{margin:0 0 2mm;padding-left:4.5mm}} li{{margin-bottom:1.3mm}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:2mm;object-fit:cover}}
figcaption{{font-size:7.3pt;color:#6a7480;margin-top:1.2mm}}
.hero figure img{{height:78mm}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:3mm}} .pair figure img{{height:52mm}}
.pair.plans figure img{{height:70mm;object-fit:contain;background:#f6f7f9}}
.grid3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3.5mm;margin-bottom:2mm}} .grid3 figure img{{height:40mm}}
figure.wide img{{height:auto;max-height:52mm;object-fit:contain;background:#f6f7f9}}
table{{width:100%;border-collapse:collapse;margin:1mm 0 3mm;font-size:8.8pt}}
td,th{{padding:1.7mm 2.2mm;vertical-align:top;border-bottom:0.5pt solid #e3e7ec;text-align:left}}
th{{font-weight:600;font-size:8pt;letter-spacing:.04em;text-transform:uppercase;color:#56606c;background:#f3f5f8}}
.facts td:first-child,.legend td:first-child{{width:31mm;font-weight:600;color:#3a4450}}
.cmp th{{background:#16202b;color:#fff}} .cmp td:first-child{{font-weight:600;width:27mm;color:#3a4450}}
.cmp.q td:first-child{{width:22mm}}
.tag{{display:inline-block;font-size:6.6pt;font-weight:600;letter-spacing:.03em;padding:.2mm 1.6mm;border-radius:5mm;vertical-align:1px;white-space:nowrap}}
.off{{background:#e3f4ea;color:#17703f}} .por{{background:#fff1d9;color:#9a5d00}} .chk{{background:#fde3e1;color:#a3261b}}
.note{{background:#f1f5fb;border-left:1.2mm solid {BR};padding:3mm 4mm;margin:4mm 0;font-size:8.8pt}}
.toc{{display:grid;grid-template-columns:1fr 1fr;gap:3mm 6mm;margin-bottom:6mm}}
.ti{{display:flex;gap:3mm;align-items:flex-start;border-top:0.5pt solid #e1e5ea;padding-top:2.5mm}}
.tn{{font-family:Ser;font-size:22pt;line-height:1;color:{BR};width:8mm}} .ti span{{font-size:8.2pt;color:#6a7480}}
.cover{{padding:0;background:#0d1520;color:#fff}}
.cover-img{{position:absolute;left:0;top:0;width:100%;height:118mm;background-size:cover;background-position:center}}
.cover-img2{{position:absolute;right:15mm;top:92mm;width:78mm;height:52mm;background-size:cover;background-position:center;border:1.5mm solid #0d1520;border-radius:2mm}}
.cover-body{{position:absolute;left:15mm;right:15mm;top:150mm}}
.brlogo{{width:18mm;border-radius:2mm;margin-bottom:4mm}}
.cover .kick{{color:#8fb6ff!important}}
.ct{{font-size:40pt;color:#fff;margin:2mm 0 4mm}} .ct span{{font-style:italic;color:#c9a46a}}
.sub{{font-size:10.5pt;color:#c9d2dd;max-width:165mm;font-weight:300}}
.logos{{display:flex;gap:6mm;margin-top:7mm;background:#f6f3ec;border-radius:2mm;padding:5mm 8mm;align-items:center;justify-content:space-around}}
.logos img{{height:24mm}}
.meta{{margin-top:7mm;font-size:7.8pt;color:#8794a3}}
.dev{{display:flex;gap:6mm;align-items:center;border-bottom:0.5pt solid #e3e7ec;padding:5mm 0}}
.dev img{{width:42mm;object-fit:contain;max-height:30mm}}
.faq{{columns:2;column-gap:7mm}} .qa{{break-inside:avoid;margin-bottom:4mm}} .qa b{{color:{BR}}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:6mm}}
.say{{background:#eef8f1;border-radius:2mm;padding:2mm 5mm}} .dont{{background:#fdf0ef;border-radius:2mm;padding:2mm 5mm}}
.say h2{{color:#17703f}} .dont h2{{color:#a3261b}}
.disc{{border:0.6pt dashed #9aa4b0;border-radius:2mm;padding:3.5mm 4mm;font-size:8.6pt;color:#3a4450}}
.end{{display:flex;gap:4mm;align-items:center;margin-top:10mm}} .end img{{width:14mm;border-radius:1.5mm}}
'''
open(f'{W}/kb.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>BRIDL360 Knowledge Base</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print('pages', len(pages))
