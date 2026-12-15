#!/usr/bin/env python3
"""Builds the Oliver Wright static site into ./site. Edit SITE + content below, then run: python3 build.py"""
import json, os, html, datetime

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = {
    "name": "Oliver Wright",
    "legal": "Golden Sons Pty Ltd trading as Oliver Wright",   # registered entity (ACN 609 503 120) — confirm exact name on ASIC
    "domain": "https://www.oliverwright.com.au",
    "phone": "02 9055 9563", "tel": "+61290559563",
    "mobile": "0447 069 931", "mtel": "+61447069931",
    "whatsapp": "https://wa.me/61447069931?text=" + "Hi%20Oliver%20Wright%2C%20I%27d%20like%20to%20enquire%20about%20a%20project.",
    "notify": "accounts@oliverwright.com.au",   # set this as the Netlify form notification email
    "email": "enquiries@oliverwright.com.au",
    "instagram": "https://www.instagram.com/oliver_wright_constructions/",
    "licence": "490634C",               # NSW contractor licence number — legally required on advertising
    "abn": "63&nbsp;609&nbsp;503&nbsp;120",
    "hours": "Mon–Fri 7:00am–5:00pm",
    "address": "",   # street address intentionally not shown on the website
    "admin": "admin@oliverwright.com.au",
}
TODAY = datetime.date(2026, 12, 14)
# Social media: paste the full profile URL to switch a network on. Empty = hidden everywhere.
SOCIAL = {
    "Instagram": "https://www.instagram.com/oliver_wright_constructions/",
    "WhatsApp": SITE["whatsapp"],
    "Facebook": "https://www.facebook.com/profile.php?id=61591537437708",
    "LinkedIn": "https://www.linkedin.com/company/133405236/",
    "TikTok": "https://www.tiktok.com/@oliverwright120",
    "YouTube": "",
    "Pinterest": "",
    "Houzz": "",
}
SHOW_PROJECTS = False   # projects pages hidden until there are more case studies; set True and rebuild to bring them back
SAMPLE_GALLERY = False   # real project photography in assets/gallery/
# Gallery: (image path, category, caption, alt text). Real Oliver Wright project photos.
GALLERY_CATS = ["Kitchens", "Bathrooms & laundries", "Living & bedrooms", "Exteriors", "Duplexes", "Apartments", "Construction"]
GALLERY = [
    ("assets/gallery/kitchen-skylight-garden.webp", "Kitchens", "Timber kitchen under a skylight, opening to the garden — Summerland Point", "Open-plan kitchen with timber joinery, slatted island, brass pendants, skylight and glass doors to the lawn"),
    ("assets/gallery/living-dining-styled.webp", "Living & bedrooms", "Light-filled living and dining opening to the courtyard — Gorokan", "Styled open-plan living and dining room with sliding doors to a lawn courtyard"),
    ("assets/gallery/apartments-courtyard-aerial.webp", "Apartments", "Six-storey apartment building, courtyard elevation — Sydney", "Aerial view of a completed six-storey brick apartment building with long balconies and ground-floor car park entry"),
    ("assets/gallery/ensuite-gold-marble.webp", "Bathrooms & laundries", "Marble-look ensuite with brushed gold tapware — Summerland Point", "Ensuite with large marble-look tiles, frameless shower, brushed gold tapware and backlit round mirror"),
    ("assets/gallery/apartments-angled-balconies.webp", "Apartments", "Angled cantilevered balconies — Sydney apartments", "Stacked angled cantilever balconies with glass balustrades on a white and charcoal apartment building"),
    ("assets/gallery/sydney-formal-lounge.webp", "Living & bedrooms", "Formal lounge with bouclé armchairs — Sydney", "Styled formal lounge with cream sofa, bouclé tub chairs, round mirror and large framed artwork"),
    ("assets/gallery/summerland-point-facade.webp", "Duplexes", "Weatherboard duplex façade — Summerland Point", "Front of a white weatherboard duplex home with timber-look battens over the entry, double-hung windows and single garage"),
    ("assets/gallery/kitchen-island-brass.webp", "Kitchens", "Fluted timber island with brass globe pendants — Summerland Point", "Kitchen with fluted timber island, white stone benchtop, brushed brass tap and globe pendants beside an arched butler's pantry"),
    ("assets/gallery/sydney-kitchen-dining.webp", "Kitchens", "Matte charcoal kitchen and dining — Sydney", "Open-plan kitchen with matte charcoal cabinetry, hexagon tile splashback, timber-look peninsula and dining table"),
    ("assets/gallery/apartments-rail-frontage.webp", "Apartments", "Completed apartment building along the rail corridor — Sydney", "Completed six-storey apartment building with brick and white façade and glass balconies beside a railway line"),
    ("assets/gallery/walk-in-robe-arch-mirror.webp", "Living & bedrooms", "Walk-in robe with arched entry — Gorokan", "Walk-in wardrobe with open shelving, hanging rails and an arched doorway"),
    ("assets/gallery/construction-crane-towers.webp", "Construction", "Tower crane over two residential towers — Sydney", "Drone view of a tower crane between two scaffolded residential buildings under construction"),
    ("assets/gallery/kitchen-slat-wall-arch.webp", "Kitchens", "Slatted feature wall and arched butler’s pantry — Summerland Point", "Living area with timber slat feature wall, kitchen island and arched entry to the butler's pantry"),
    ("assets/gallery/sydney-rear-garden.webp", "Exteriors", "Brick home with covered alfresco and lawn — Sydney", "Rear of a two-storey brick home with covered alfresco area, sliding doors and a large lawn"),
    ("assets/gallery/bathroom-fluted-vanity.webp", "Bathrooms & laundries", "Fluted vanity, backlit mirror and matte black tapware — Summerland Point", "Bathroom with marble-look wall tiles, fluted white vanity with vessel basin, backlit round mirror and frameless shower"),
    ("assets/gallery/butlers-pantry-mosaic.webp", "Kitchens", "Butler’s pantry with mosaic splashback — Summerland Point", "Butler's pantry with open timber shelving, stone benchtop, mosaic splashback and brass tap"),
    ("assets/gallery/apartments-corner-balconies.webp", "Apartments", "Curved corner balconies — Sydney apartments", "Aerial view of the curved corner of an apartment building with stacked glass balconies"),
    ("assets/gallery/sydney-bedroom-rattan-balcony.webp", "Living & bedrooms", "Bedroom opening to a private terrace — Sydney", "Styled bedroom with rattan bedhead and sliding door to a tiled terrace with bistro setting"),
    ("assets/gallery/apartments-balconies-louvres.webp", "Apartments", "Corner balconies with aluminium louvre canopy — Sydney", "Corner apartment with full-height glazing, angled balcony and aluminium louvre sunshade"),
    ("assets/gallery/open-plan-kitchen-garden.webp", "Kitchens", "Open-plan kitchen and living to the rear lawn — Summerland Point", "Open-plan kitchen and living area with skylight, fluted island and sliding doors to a lawn"),
    ("assets/gallery/gorokan-duplex-street.webp", "Duplexes", "Custom duplex street frontage — Gorokan", "Street frontage of a custom duplex in Gorokan with weatherboard façade, garage and landscaped front garden"),
    ("assets/gallery/construction-crane-rooftops.webp", "Construction", "Tower crane over the rooftop slabs — Sydney", "Drone view of a tower crane over completed and scaffolded apartment buildings with rooftop slabs in progress"),
    ("assets/gallery/laundry-brass-marble.webp", "Bathrooms & laundries", "Laundry with timber cabinetry and marble-look tiles — Summerland Point", "Laundry with timber overhead cabinets, marble-look splashback and brushed brass tap"),
    ("assets/gallery/apartments-station-view.webp", "Apartments", "Apartments beside the train station — Sydney", "Completed apartment building next to a railway station and shopping strip"),
    ("assets/gallery/kitchen-arched-pantry.webp", "Kitchens", "Galley kitchen and arched pantry — Summerland Point", "Timber and stone kitchen leading to an arched pantry under a skylight"),
    ("assets/gallery/construction-site-overview.webp", "Construction", "Multi-building residential site in progress — Sydney", "Aerial view of a residential construction site with completed and scaffolded buildings"),
    ("assets/gallery/sydney-dining-alfresco.webp", "Living & bedrooms", "Dining room opening to the alfresco — Sydney", "Dining room with timber table and cross-back chairs beside sliding doors to a covered alfresco and lawn"),
    ("assets/gallery/gorokan-duplex-aerial.webp", "Duplexes", "Aerial view with central sun garden — Gorokan", "Aerial view of the Gorokan duplex showing two Torrens title lots and the shared central sun garden"),
    ("assets/gallery/bedroom-styled-balcony.webp", "Living & bedrooms", "Bedroom opening to a private balcony — Sydney", "Styled bedroom with upholstered bedhead and sliding doors to a balcony with treetop views"),
    ("assets/gallery/sydney-kitchen-peninsula.webp", "Kitchens", "Peninsula kitchen with stone waterfall end — Sydney", "Kitchen with matte charcoal cabinets, stone peninsula with waterfall end, double sink and bar stools"),
    ("assets/gallery/apartments-rooftop-screens.webp", "Apartments", "Corten-look screens and rooftop plant — Sydney apartments", "Aerial view of an apartment building roof with rust-coloured façade screens along the rail side"),
    ("assets/gallery/summerland-point-rear.webp", "Exteriors", "Private rear yard — Summerland Point", "Rear lawn of a weatherboard home with sliding doors and a covered outdoor area"),
    ("assets/gallery/apartments-white-facade-aerial.webp", "Apartments", "Completed white and charcoal façade — Sydney apartments", "Aerial view of a completed white apartment building with charcoal brick base beside a construction site"),
    ("assets/gallery/gorokan-rear-yard.webp", "Exteriors", "Private rear yard with outdoor seating — Gorokan", "Rear lawn and outdoor seating beside a white weatherboard home with sliding doors"),
    ("assets/gallery/sydney-bathroom-bath.webp", "Bathrooms & laundries", "Main bathroom with bath and floating vanity — Sydney", "Bathroom with large-format stone-look tiles, bath, shower screen and black floating vanity"),
    ("assets/gallery/sydney-living-open-plan.webp", "Living & bedrooms", "Open-plan living through to dining — Sydney", "Open-plan living room leading through to the dining area and garden"),
    ("assets/gallery/sydney-kitchen-hex-tiles.webp", "Kitchens", "U-shaped kitchen with hexagon splashback — Sydney", "U-shaped kitchen with charcoal cabinetry, grey stone benchtops and hexagon tile splashback"),
    ("assets/gallery/apartments-train-corridor.webp", "Apartments", "Six-storey apartments, rail-side elevation — Sydney", "Aerial view along the rail corridor showing a completed apartment building with timber-look screens and a passing train"),
    ("assets/gallery/sydney-alfresco.webp", "Exteriors", "Covered alfresco overlooking the garden — Sydney", "Covered alfresco dining area under the roofline, opening to a landscaped lawn"),
    ("assets/gallery/construction-crane-scaffold.webp", "Construction", "Crane, scaffold and rooftop structure — Sydney", "Aerial view of a tower crane over scaffolded apartment buildings with rooftop slabs in progress"),
    ("assets/gallery/sydney-bedroom-arched-bedhead.webp", "Living & bedrooms", "Bedroom with corner windows — Sydney", "Bright bedroom with arched upholstered bedhead and corner windows"),
    ("assets/gallery/construction-multi-residential-aerial.webp", "Construction", "Multi-residential build under construction", "Aerial view of a multi-storey residential building under construction with tower crane"),
    ("assets/gallery/sydney-living-garden-outlook.webp", "Living & bedrooms", "Family room with garden outlook — Sydney", "Family room with grey sofa, rattan armchair and large windows to the garden"),
    ("assets/gallery/sydney-bedroom-mirror-robe.webp", "Living & bedrooms", "Bedroom with mirrored robe and balcony — Sydney", "Bedroom with mirrored built-in wardrobe and sliding door to a balcony"),
    ("assets/gallery/apartments-full-length.webp", "Apartments", "Full-length view of the apartment complex — Sydney", "Wide aerial view of a completed apartment complex beside the rail line with suburbs behind"),
    ("assets/gallery/sydney-balcony-terrace.webp", "Exteriors", "Upper-level terrace among the treetops — Sydney", "Tiled upper-level terrace with privacy screen and bistro setting surrounded by trees"),
    ("assets/gallery/construction-scaffold.webp", "Construction", "Scaffold and formwork on site", "Scaffolding with safety mesh along a multi-storey residential building under construction"),
]
e = html.escape

# ---------------------------------------------------------------- shared pieces
SERVICES = [
    ("custom-home-builder", "Custom Homes", "Crafted living. No compromises.",
     "Architect-led, one-off homes designed around your site, your family and how you want to live."),
    ("duplex-builder", "Duplexes & Dual Occupancy", "Two homes. One clear plan.",
     "Torrens or strata titled duplexes designed to live in, sell or hold — from feasibility to subdivision."),
    ("multi-unit-developments", "Multi-Unit Developments", "Townhouses, terraces & small apartments.",
     "Boutique multi-dwelling projects delivered with developer-grade cost, program and risk control."),
    ("project-management", "Project Management", "Total oversight. Seamless delivery.",
     "One accountable team from feasibility and approvals through to handover, with clear reporting."),
    ("construction-management", "Construction Management", "Luxury Without Compromise.",
     "Site supervision, contractor procurement, cost control and risk mitigation, delivered on time without cutting corners."),
    ("design-management", "Design Management", "Where art meets purpose.",
     "We keep architects, engineers and consultants aligned so the design you love is the one you can build."),
    ("development-services", "Development Marketing, Sales & Finance", "Creating Demand Before It’s Built.",
     "Feasibility modelling, lender introductions, project marketing and sales strategy for developers."),
]
AREAS = [("builder-sydney", "Sydney"), ("builder-central-coast", "Central Coast"), ("builder-newcastle", "Newcastle"), ("builder-hunter-valley", "Hunter Valley"), ("builder-wollongong", "Wollongong")]
REGIONS = "Sydney, the Central Coast, Newcastle, the Hunter Valley and Wollongong"

ICON = {
 "home": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 22 24 8l18 14"/><path d="M11 19v21h26V19"/><path d="M20 40V28h8v12"/></svg>',
 "duplex": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 22 14 13l10 9 10-9 10 9"/><path d="M7 20v20h34V20"/><path d="M24 22v18"/><path d="M12 40v-9h5v9M31 40v-9h5v9"/></svg>',
 "units": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><rect x="8" y="8" width="32" height="32"/><path d="M8 19h32M8 30h32M19 8v32M30 8v32"/></svg>',
 "pm": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="8" width="30" height="34" rx="2"/><path d="M17 6h14v6H17zM15 22l4 4 8-8M15 33h18"/></svg>',
 "cm": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 34h32v6H8zM12 34V22a12 12 0 0 1 24 0v12M24 10v6M20 22h8"/></svg>',
 "design": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 40 40 8M8 40l4-12L36 4l8 8-24 24z"/><path d="M30 10l8 8"/></svg>',
 "dev": '<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 40h36M10 40V26h7v14M21 40V18h7v22M32 40V10h7v30"/></svg>',
}

SOC_ICON = {
 "Instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor"/></svg>',
 "Facebook": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8.1v3h2.5V21z"/></svg>',
 "LinkedIn": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M5 8.5h3V19H5zM6.5 4a1.7 1.7 0 1 1 0 3.4 1.7 1.7 0 0 1 0-3.4zM10 8.5h2.9v1.4c.4-.8 1.4-1.6 2.9-1.6 3.1 0 3.7 2 3.7 4.7V19h-3v-5.3c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V19h-3z"/></svg>',
 "TikTok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.3 2.2 1.6 3.6 3.9 3.8v2.6c-1.4.1-2.6-.3-3.9-1.1v5.3c0 6.7-7.3 8.8-10.2 4C4.6 14.5 5.7 9.5 11.6 9.3v2.8c-.5.1-1 .2-1.4.4-1.3.4-2 1.3-1.8 2.8.4 2.8 5.6 3.6 5.2-1.8V3z"/></svg>',
 "YouTube": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15V9l5.2 3z"/></svg>',
 "Pinterest": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-3.6 19.3c-.1-.8-.2-2 0-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.5 1.9-2.5.9 0 1.3.7 1.3 1.5 0 .9-.6 2.2-.9 3.5-.2 1 .5 1.9 1.6 1.9 1.9 0 3.3-2 3.3-4.9 0-2.6-1.8-4.4-4.5-4.4-3 0-4.8 2.3-4.8 4.6 0 .9.4 1.9.8 2.4l.1.4-.3 1.2c0 .2-.2.3-.4.2-1.4-.7-2.2-2.7-2.2-4.3 0-3.5 2.5-6.7 7.3-6.7 3.8 0 6.8 2.7 6.8 6.4 0 3.8-2.4 6.9-5.8 6.9-1.1 0-2.2-.6-2.5-1.3l-.7 2.6c-.2 1-.9 2.2-1.4 2.9A10 10 0 1 0 12 2z"/></svg>',
  "WhatsApp": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.6 11.6 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.4-.3z"/></svg>',
 "Houzz": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 3v18h4.5v-5.5h3V21H18V10.5L10.5 8V3z"/></svg>',
}
def social_links(cls="social"):
    items = "".join(f'<a href="{u}" target="_blank" rel="noopener me" aria-label="Oliver Wright on {n}">{SOC_ICON[n]}<span>{n}</span></a>' for n, u in SOCIAL.items() if u)
    return f'<div class="{cls}">{items}</div>'

SVC_ICON = dict(zip([s[0] for s in SERVICES], ["home", "duplex", "units", "pm", "cm", "design", "dev"]))

ORG = {
    "@type": ["GeneralContractor", "HomeAndConstructionBusiness"],
    "@id": SITE["domain"] + "/#business",
    "name": SITE["name"],
    "legalName": "Golden Sons Pty Ltd",
    "url": SITE["domain"] + "/",
    "logo": SITE["domain"] + "/assets/img/logo-light.png",
    "image": SITE["domain"] + "/assets/img/og-default.png",
    "telephone": SITE["tel"],
    "email": SITE["email"],
    "priceRange": "$$$$",
    "slogan": "Built for legacy. Designed for lifestyle.",
    "description": "Oliver Wright builds luxury custom homes, duplexes and multi-unit developments across Sydney, the Central Coast, Newcastle, the Hunter Valley and Wollongong, with project, construction and design management from feasibility to handover.",
    "areaServed": [{"@type": "City", "name": "Sydney"}, {"@type": "AdministrativeArea", "name": "Central Coast, NSW"}, {"@type": "City", "name": "Newcastle"}, {"@type": "AdministrativeArea", "name": "Hunter Valley, NSW"}, {"@type": "City", "name": "Wollongong"}],
    "address": {"@type": "PostalAddress", "addressRegion": "NSW", "addressCountry": "AU"},
    "openingHours": "Mo-Fr 07:00-17:00",
    "sameAs": [u for u in SOCIAL.values() if u],
    "knowsAbout": ["Custom home building", "Duplex construction", "Dual occupancy", "Torrens title subdivision", "Multi-unit development", "Project management", "Construction management"],
}

def head(title, desc, path, schema=None, noindex=False, og_type="website"):
    url = SITE["domain"] + ("/" if path in ("", "index") else "/" + path)
    graph = [ORG, {"@type": "WebSite", "@id": SITE["domain"] + "/#website", "url": SITE["domain"] + "/", "name": SITE["name"], "publisher": {"@id": ORG["@id"]}}]
    if schema: graph += schema
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Website for Oliver Wright, a luxury residential builder in Sydney and regional NSW. Visitors read about custom homes, duplexes and multi-unit developments, browse projects and articles, and request a consultation through a quote form. Soft ivory, blush and champagne-gold design with elegant serif headings.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Oliver Wright">
<meta property="og:locale" content="en_AU">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE['domain']}/assets/img/og-default.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#faf6f1">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{ld}</script>
<!-- ANALYTICS: paste Google Tag Manager (or GA4 + Google Ads + Meta Pixel) snippet here. Lead events already push to dataLayer: generate_lead, phone_click, email_click -->
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(active=""):
    svc = "".join(f'<a href="{s[0]}.html">{s[1]}</a>' for s in SERVICES)
    def a(href, label):
        cur = ' aria-current="page"' if active == href else ""
        return f'<a href="{href}.html"{cur}>{label}</a>'
    return f"""<header class="hdr">
<div class="wrap">
<a class="logo" href="index.html" aria-label="Oliver Wright home"><img src="assets/img/logo-light.webp" alt="Oliver Wright" width="900" height="190"></a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="Main">
<div class="dd"><button aria-expanded="false" aria-haspopup="true">Services ▾</button><div class="dd-menu"><a href="services.html"><b>All services</b></a>{svc}</div></div>
{a('projects','Projects') if SHOW_PROJECTS else ''}{a('gallery','Gallery')}
<div class="dd"><button aria-expanded="false" aria-haspopup="true">About ▾</button><div class="dd-menu"><a href="about.html">Who we are</a><a href="about.html#biography">Oliver Wright bio</a><a href="executive-team.html">Executive team</a><a href="faq.html">FAQs</a></div></div>
<div class="dd"><button aria-expanded="false" aria-haspopup="true">Areas ▾</button><div class="dd-menu">{''.join(f'<a href="{k}.html">{v}</a>' for k,v in AREAS)}</div></div>
{a('blog','Insights')}{a('contact','Contact')}
<a class="hdr-call" href="tel:{SITE['tel']}"><span>Call</span> {SITE['phone']}</a>
<a class="btn btn-gold hdr-cta" href="contact.html">Book a consultation</a>
</nav>
</div>
</header>
<main id="main">
"""

def footer():
    svc = "".join(f'<li><a href="{s[0]}.html">{s[1]}</a></li>' for s in SERVICES)
    return f"""</main>
<footer class="ftr">
<div class="wrap">
<div class="cols">
<div>
<a class="logo" href="index.html"><img src="assets/img/logo-dark.webp" alt="Oliver Wright" width="900" height="190" loading="lazy"></a>
<p>Luxury custom homes, duplexes and multi-unit developments across Sydney, the Central Coast, Newcastle, the Hunter Valley and Wollongong.</p>
<p>Phone: <a href="tel:{SITE['tel']}">{SITE['phone']}</a><br>Mobile: <a href="tel:{SITE['mtel']}">{SITE['mobile']}</a><br>WhatsApp: <a href="{SITE['whatsapp']}" target="_blank" rel="noopener">Message us</a><br>Email: <a href="mailto:{SITE['email']}">{SITE['email']}</a><br>{SITE['hours']}</p>
{social_links("social social-ftr")}
</div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About Oliver Wright</a></li><li><a href="executive-team.html">Executive team</a></li>{'<li><a href="projects.html">Projects</a></li>' if SHOW_PROJECTS else ''}<li><a href="gallery.html">Gallery</a></li><li><a href="blog.html">Insights &amp; guides</a></li><li><a href="faq.html">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Areas</h4><ul>{''.join(f'<li><a href="{k}.html">Builders {v}</a></li>' for k,v in AREAS)}</ul>
<h4 style="margin-top:22px">Start a project</h4><p><a class="btn btn-gold" href="contact.html">Book a consultation</a></p></div>
</div>
<div class="legal">
<span>© <span data-year>2026</span> {SITE['legal']}. NSW Contractor Licence No. {SITE['licence']} · ABN {SITE['abn']}</span>
<span><a href="privacy-policy.html">Privacy Policy</a> · <a href="terms.html">Terms &amp; Conditions</a> · <a href="sitemap.xml">Sitemap</a></span>
</div>
</div>
</footer>
<nav class="mbar" aria-label="Quick contact"><a class="c" href="tel:{SITE['tel']}">Call</a><a class="w" href="{SITE['whatsapp']}" target="_blank" rel="noopener">WhatsApp</a><a class="q" href="contact.html">Free consultation</a></nav>
<div class="fab"><a class="fab-wa" href="{SITE['whatsapp']}" target="_blank" rel="noopener" aria-label="Message Oliver Wright on WhatsApp">{SOC_ICON['WhatsApp']}</a><button class="fab-chat" type="button" aria-label="Open chat" aria-expanded="false" aria-controls="owchat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 5h16v11H9l-5 4z"/></svg><span>Ask us anything</span></button></div>
<section id="owchat" class="chat" hidden aria-label="Chat with Oliver Wright"></section>
<form name="chat-lead" data-netlify="true" netlify-honeypot="bot-field" hidden aria-hidden="true"><input name="bot-field"><input name="name"><input name="phone"><input name="email"><input name="suburb"><input name="project_type"><textarea name="question"></textarea><textarea name="transcript"></textarea><input name="consent"><input name="page"><input name="landing_page"><input name="referrer"><input name="utm_source"><input name="utm_medium"><input name="utm_campaign"><input name="utm_term"><input name="utm_content"><input name="gclid"><input name="fbclid"></form>
<script src="assets/js/main.js" defer></script>
<script src="assets/js/chat.js" defer></script>
</body>
</html>
"""

PROJECT_TYPES = ["Custom home", "Knockdown rebuild", "Duplex / dual occupancy", "Multi-unit development", "Project or construction management", "Design management", "Development marketing, sales or finance", "Other"]

def lead_form(name="quote", heading="Get a free consultation", short=False):
    opts = "".join(f"<option>{t}</option>" for t in PROJECT_TYPES)
    hp = '<p class="hp"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
    common_top = f"""<form class="lead-form" name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="thank-you.html">
<input type="hidden" name="form-name" value="{name}">{hp}{''.join(f'<input type="hidden" name="{k}">' for k in ['page','landing_page','referrer','utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'])}"""
    consent = """<label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to Oliver Wright contacting me about my enquiry and handling my details under the <a href="privacy-policy.html">Privacy Policy</a>.</span></label>"""
    if short:
        return f"""<div class="card-form">
<h2>{heading}</h2><p class="small">Tell us about your project. A senior team member will call you within 24 hours.</p>
{common_top}
<label for="{name}-n">Name</label><input id="{name}-n" name="name" autocomplete="name" required>
<div class="row"><div><label for="{name}-p">Phone</label><input id="{name}-p" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="{name}-e">Email</label><input id="{name}-e" name="email" type="email" autocomplete="email" required></div></div>
<label for="{name}-t">Project type</label><select id="{name}-t" name="project_type" required><option value="">Select…</option>{opts}</select>
<label for="{name}-s">Suburb of the site</label><input id="{name}-s" name="suburb" placeholder="e.g. Gorokan">
{consent}
<button class="btn btn-gold" type="submit">Request my consultation</button>
<p class="form-msg" role="alert"></p>
<p class="form-note">No obligation. Your details are never sold or shared.</p>
</form></div>"""
    return f"""<div class="card-form" id="enquire">
<h2>{heading}</h2><p class="small">The more you share, the more useful our first conversation will be. Fields marked * are required.</p>
{common_top}
<div class="row"><div><label for="{name}-n">Full name *</label><input id="{name}-n" name="name" autocomplete="name" required></div>
<div><label for="{name}-p">Phone *</label><input id="{name}-p" name="phone" type="tel" autocomplete="tel" required></div></div>
<div class="row"><div><label for="{name}-e">Email *</label><input id="{name}-e" name="email" type="email" autocomplete="email" required></div>
<div><label for="{name}-s">Site suburb *</label><input id="{name}-s" name="suburb" required></div></div>
<div class="row"><div><label for="{name}-t">Project type *</label><select id="{name}-t" name="project_type" required><option value="">Select…</option>{opts}</select></div>
<div><label for="{name}-l">Land status</label><select id="{name}-l" name="land_status"><option value="">Select…</option><option>I own the site</option><option>I'm buying / under contract</option><option>Still looking for land</option><option>Developer / investor site</option></select></div></div>
<div class="row"><div><label for="{name}-b">Indicative build budget</label><select id="{name}-b" name="budget"><option value="">Select…</option><option>Under $750k</option><option>$750k – $1.5m</option><option>$1.5m – $3m</option><option>$3m – $6m</option><option>$6m+</option><option>Not sure yet</option></select></div>
<div><label for="{name}-w">When do you want to start?</label><select id="{name}-w" name="timeframe"><option value="">Select…</option><option>Within 3 months</option><option>3 – 6 months</option><option>6 – 12 months</option><option>12 months +</option><option>Just researching</option></select></div></div>
<div class="row"><div><label for="{name}-d">Do you have plans / DA?</label><select id="{name}-d" name="plans"><option value="">Select…</option><option>No — starting from scratch</option><option>Concept design only</option><option>DA / CDC lodged</option><option>Approved — ready to price</option></select></div>
<div><label for="{name}-h">How did you hear about us?</label><select id="{name}-h" name="heard"><option value="">Select…</option><option>Google search</option><option>Google Maps</option><option>Instagram</option><option>Facebook</option><option>Referral</option><option>Site sign</option><option>Other</option></select></div></div>
<label for="{name}-m">Tell us about your project</label><textarea id="{name}-m" name="message" placeholder="Block size, number of bedrooms, must-haves, questions…"></textarea>
{consent}
<button class="btn btn-gold" type="submit">Send my enquiry</button>
<p class="form-msg" role="alert"></p>
<p class="form-note">We respond within 24 hours. Prefer to talk? Call <a href="tel:{SITE['tel']}">{SITE['phone']}</a>.</p>
</form></div>"""

def cta_band(h="Let’s Build Something Remarkable Together", p="Whether you’re planning a custom home, a duplex, or a multi-unit development, we’d love to hear about your vision. At Oliver Wright, we combine craftsmanship, innovation, and integrity to deliver projects that stand the test of time. Get in touch with our team today to discuss your project and discover how we can bring your ideas to life."):
    return f"""<section class="sec cta-band"><div class="wrap"><span class="kicker">Start your project</span><h2>{h}</h2><p class="lead">{p}</p>
<div class="btns"><a class="btn btn-gold" href="contact.html">Book a consultation</a><a class="btn btn-line" href="tel:{SITE['tel']}">Call {SITE['phone']}</a></div></div></section>"""

def crumbs(items):
    """items: list of (label, href or None)"""
    parts = []
    for lab, href in items:
        parts.append(f'<a href="{href}">{lab}</a>' if href else f'<span aria-current="page">{lab}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"

def crumb_ld(items):
    lst = []
    for i, (lab, href) in enumerate(items, 1):
        u = SITE["domain"] + "/" + (href.replace(".html", "") if href and href != "index.html" else ("" if href else ""))
        d = {"@type": "ListItem", "position": i, "name": lab}
        if href: d["item"] = SITE["domain"] + ("/" if href == "index.html" else "/" + href.replace(".html", ""))
        lst.append(d)
    return {"@type": "BreadcrumbList", "itemListElement": lst}

def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"

def faq_ld(faqs):
    import re
    strip = lambda s: re.sub("<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}

def page_hero(h1, lead, crumb_items, art="kitchen-skylight-garden.webp", extra=""):
    return f"""<section class="page-hero"><div class="hero-art"><img src="{('assets/img/' if art.endswith('.svg') else 'assets/gallery/') + art}" alt="" width="1600" height="1066"></div><div class="wrap">{crumbs(crumb_items)}<h1>{h1}</h1><p class="lead">{lead}</p>{extra}
<div class="btns"><a class="btn btn-gold" href="contact.html">Book a consultation</a><a class="btn btn-line" href="tel:{SITE['tel']}">Call {SITE['phone']}</a></div></div></section>"""

def trust():
    return f"""<section class="trust" aria-label="Why clients choose us"><div class="wrap">
<div><span><b>Licensed</b>NSW residential builder</span></div>
<div><span><b>Insured</b>HBCF cover on eligible contracts</span></div>
<div><span><b>One team</b>Feasibility to handover</span></div>
<div><span><b>Custom</b>Every home designed for its site</span></div>
</div></section>"""

PROCESS = [
    ("Discovery & feasibility", "We review your site, planning controls, brief and budget, and tell you plainly what's achievable."),
    ("Design & approvals", "We lead the architect and consultants, and manage the DA or CDC through to approval."),
    ("Pricing & contract", "Detailed, itemised pricing and a Home Building Act compliant contract — no vague allowances."),
    ("Construction", "A dedicated project manager, scheduled site meetings and regular photo updates at every stage."),
    ("Handover & care", "Occupation Certificate, a full walkthrough, documentation and warranty support after you move in."),
]
def process_sec():
    st = "".join(f'<div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in PROCESS)
    return f"""<section class="sec dark"><div class="wrap"><span class="kicker">How we work</span><h2>A clear process, from first call to final key</h2>
<p class="lead">Building is the biggest investment most families and developers make. Our five-stage process removes the guesswork so you always know what happens next, what it costs and who is responsible.</p>
<div class="steps">{st}</div></div></section>"""

def svc_cards(exclude=None, dark=False):
    cards = ""
    for slug, name, tag, blurb in SERVICES:
        if slug == exclude: continue
        cards += f'<a class="card" href="{slug}.html">{ICON[SVC_ICON[slug]]}<h3>{name}</h3><p class="tag">{tag}</p><p>{blurb}</p><span class="more">Learn more</span></a>'
    return cards

def slugify(t):
    import re as _re
    return _re.sub(r'[^a-z0-9]+','-',html.unescape(t).lower()).strip('-')

def write(fn, content):
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f: f.write(content)

PAGES = []  # (path, priority, changefreq)
def page(fn, title, desc, body, active="", schema=None, noindex=False, prio="0.7", og_type="website"):
    path = "" if fn == "index.html" else fn.replace(".html", "")
    write(fn, head(title, desc, path, schema, noindex, og_type) + header(active) + body + footer())
    if not noindex: PAGES.append((path, prio))

# ---------------------------------------------------------------- HOME
ORIG_FAQS = [
 ("What type of projects does Oliver Wright specialize in?", "We specialise in custom-built homes, duplexes, and multi-unit residential developments. Our focus is on delivering high-end, design-led projects that combine elegance, functionality, and long-term value."),
 ("Do you only work on large developments?", "No. While we are known for prestige multi-unit projects, we also deliver custom homes and boutique duplexes with the same craftsmanship and attention to detail as our larger developments."),
 ("Can you manage the entire project from start to finish?", "Yes. We provide end-to-end project delivery, including project management, construction management, design coordination, finance structuring, and even project marketing and sales support."),
 ("How do you ensure projects stay on time and on budget?", "We combine meticulous planning, clear communication, and rigorous cost control. Our transparent project management system ensures you are updated every step of the way, reducing risks and unexpected delays."),
 ("What makes Oliver Wright different from other builders?", "Our difference lies in our legacy and philosophy. We are builders who think like developers — meaning we balance design excellence with financial performance. We carry forward the values of Oliver Ernest Wright: craftsmanship, integrity, and building for the future, not just for today."),
 ("Do you work with architects or provide in-house design services?", "Both. We often collaborate with architects chosen by our clients, but we also offer design management to ensure the architectural vision is respected, practical, and market-ready."),
 ("Can you help with finance or funding structures?", "Yes. We assist in development finance structuring and can introduce you to our trusted network of financial partners, ensuring your project has the right funding model from the start."),
 ("Do you offer warranties on your builds?", "Absolutely. All of our projects are delivered in compliance with Australian building codes and include the required statutory warranties, along with our own commitment to quality that lasts for generations."),
 ("Where do you build?", "We are based in New South Wales, delivering projects across Sydney, the Central Coast, Newcastle, the Hunter Valley and Wollongong."),
 ("How can I get started with Oliver Wright?", "Simply contact us to arrange a consultation. Whether you have land, plans, or just an idea, we’ll guide you through the process and show you how we can bring your vision to life."),
]
home_faqs = [ORIG_FAQS[0], ORIG_FAQS[2], ORIG_FAQS[8], ORIG_FAQS[9]]
_old_home_faqs = [
 ("What does Oliver Wright build?", "We build luxury custom homes, duplexes and dual occupancies, and boutique multi-unit developments such as townhouses and terraces. We also provide project management, construction management, design management and development services for owners and developers."),
 ("Which areas do you build in?", "We build across Greater Sydney, the Central Coast, Newcastle and Lake Macquarie, the Hunter Valley, and Wollongong and the Illawarra. If your site is outside these areas, contact us — we consider select projects further afield."),
 ("Can you help if I don't have plans yet?", "Yes. Most clients come to us with a site and an idea. We start with a feasibility review, then lead the design and approval process with our architects and consultants."),
 ("Do you offer free consultations?", "Yes. Your first consultation is free and without obligation. We'll discuss your site, brief, budget and timing, and recommend the best path forward."),
]
home = f"""<section class="hero"><div class="hero-art"><img src="assets/gallery/kitchen-skylight-garden.webp" alt="Light-filled Oliver Wright kitchen with timber joinery and brass pendants opening to the garden" width="1600" height="1066" fetchpriority="high"></div>
<div class="wrap">
<div>
<span class="kicker">Luxury builders · Sydney, Central Coast, Newcastle, Hunter &amp; Wollongong</span>
<h1>Built for Legacy. Designed for Lifestyle.</h1>
<p class="lead">Luxury homes, duplexes, and multi-unit residences delivered with precision, polish, and purpose.</p>
<ul class="hero-points"><li>Architect-led custom design for your site</li><li>Transparent, itemised pricing and Home Building Act compliant contracts</li><li>A dedicated project manager and regular progress updates</li></ul>
<div class="btns"><a class="btn btn-gold" href="#hero-form">Book a free consultation</a><a class="btn btn-line" href="tel:{SITE['tel']}">Call {SITE['phone']}</a></div>
</div>
<div id="hero-form">{lead_form("callback", "Book your free consultation", short=True)}</div>
</div></section>
{trust()}
<section class="sec"><div class="wrap">
<div class="center"><span class="kicker">What we build</span><h2>Our Services</h2>
<p class="lead">Luxury homes, duplexes, and multi-unit residences delivered with precision, polish, and purpose.</p></div>
<div class="grid g3" style="margin-top:44px">{svc_cards()}<a class="card feature" href="contact.html"><h3>Not sure where to start?</h3><p>Tell us about your site. We'll tell you what you can build, roughly what it costs and how long it takes.</p><span class="more">Book a free consultation</span></a></div>
</div></section>
<section class="sec alt"><div class="wrap split">
<div class="media"><img src="assets/gallery/gorokan-duplex-street.webp" alt="Custom Torrens-title duplex in Gorokan on the NSW Central Coast" width="1600" height="1067" loading="lazy"></div>
<div><span class="kicker">Featured project</span><h2>Custom duplex, Gorokan — Central Coast</h2>
<p>A custom-built pair of 3-bedroom homes on a 550&nbsp;m²+ block, designed to feel anything but standard: entry corridors with ceilings over 3&nbsp;metres, 2.7&nbsp;metre ceilings through living and bedrooms, stone kitchens, walk-in robes and garages with mezzanine potential.</p>
<ul class="ticks"><li>Torrens title subdivision into two separate lots</li><li>Occupation Certificate issued</li><li>Designed for owner-occupiers and investors alike</li></ul>
<div class="btns">{'<a class="btn btn-dark" href="project-gorokan-duplex.html">View the project</a><a class="btn btn-line" href="projects.html">All projects</a>' if SHOW_PROJECTS else '<a class="btn btn-dark" href="gallery.html">See the gallery</a>'}</div></div>
</div></section>
{process_sec()}
<section class="sec"><div class="wrap split">
<div class="media"><img src="assets/gallery/bedroom-styled-balcony.webp" alt="Styled bedroom opening to a private balcony" width="1600" height="1067" loading="lazy"></div>
<div><span class="kicker">More about our brand</span><h2>Inspired by a Builder’s Legacy</h2>
<p>The Oliver Wright name is a tribute to Oliver Ernest Wright, a pioneering engineer and builder from 20th century New York. His belief in quality, creativity, and people first design guides every project we take on today.</p>
<p>We’ve carried his vision across generations and across oceans and now, in Australia, we are proud to build under his name.</p>
<div class="btns"><a class="btn btn-dark" href="about.html">Our story</a><a class="btn btn-line" href="about.html#biography">Read his biography</a></div></div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="center"><span class="kicker">Gallery</span><h2>Spaces designed to be lived in</h2><p class="lead">Kitchens that bring families together, ensuites that feel like a retreat, and façades that make you smile every time you pull into the driveway.</p></div>
<div class="gal-prev">{''.join(f'<a href="gallery.html" class="gp"><img src="{g[0].replace('.webp','-sm.webp')}" alt="{g[3]}" width="800" height="533" loading="lazy"><span>{g[1]}</span></a>' for g in GALLERY[:4])}</div>
<p class="center"><a class="btn btn-line" href="gallery.html">View the full gallery</a></p>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="center"><span class="kicker">Where we build</span><h2>Builders across Sydney, the Coast, the Hunter &amp; the Illawarra</h2></div>
<div class="grid g3" style="margin-top:36px">
<a class="card" href="builder-sydney.html"><h3>Sydney</h3><p>Custom homes, knockdown rebuilds, duplexes and boutique developments across Greater Sydney.</p><span class="more">Building in Sydney</span></a>
<a class="card" href="builder-central-coast.html"><h3>Central Coast</h3><p>From Gorokan and the Lakes to Gosford and the beaches — custom homes and duplexes built to a higher standard.</p><span class="more">Building on the Central Coast</span></a>
<a class="card" href="builder-newcastle.html"><h3>Newcastle &amp; Lake Macquarie</h3><p>Custom homes, duplexes and townhouse developments across Newcastle, Lake Macquarie and Port Stephens.</p><span class="more">Building in Newcastle</span></a>
<a class="card" href="builder-hunter-valley.html"><h3>Hunter Valley</h3><p>Acreage, rural-residential and family homes from Maitland to Cessnock, Pokolbin and Singleton.</p><span class="more">Building in the Hunter</span></a>
<a class="card" href="builder-wollongong.html"><h3>Wollongong &amp; Illawarra</h3><p>Escarpment, coastal and suburban homes and duplexes from Thirroul to Shellharbour and Kiama.</p><span class="more">Building in Wollongong</span></a>
<a class="card feature" href="contact.html"><h3>Building somewhere else?</h3><p>We consider select projects across NSW. Send us your site address and we'll let you know.</p><span class="more">Ask about your site</span></a>
</div></div></section>
<section class="sec follow"><div class="wrap center">
<span class="kicker">Follow us on social</span><h2>Behind the scenes, every week</h2>
<p class="lead">Site progress, finishes we love, design ideas and finished homes. Follow along and see how an Oliver Wright home comes together.</p>
<div class="ig-feed"><behold-widget feed-id="1uClZFbkZVvLhXFpwnLh"></behold-widget></div>
<script>(()=>{{if(window.__bhldScript)return;window.__bhldScript=true;const d=document,s=d.createElement("script");s.type="module";s.src="https://w.behold.so/widget.js";setTimeout(()=>{{d.head.append(s);}},0);}})();</script>
{social_links("social social-lg")}
</div></section>
<section class="sec alt"><div class="wrap" style="max-width:900px">
<div class="center"><span class="kicker">Questions</span><h2>Frequently asked questions</h2></div>
{faq_html(home_faqs)}
<p class="center" style="margin-top:28px"><a href="faq.html"><b>See all FAQs →</b></a></p>
</div></section>
{cta_band()}
"""
page("index.html", "Luxury Custom Home & Duplex Builders Sydney | Oliver Wright",
     "Oliver Wright builds luxury custom homes, duplexes and multi-unit developments across Sydney, the Central Coast, Newcastle, Hunter Valley & Wollongong. Free consultation.",
     home, schema=[faq_ld(home_faqs)], prio="1.0")

# ---------------------------------------------------------------- SERVICE PAGES
SVC_CONTENT = {
"custom-home-builder": dict(
 title="Custom Home Builders Sydney, Newcastle & NSW | Oliver Wright",
 desc="Architect-led luxury custom homes designed around your site and lifestyle. Transparent pricing, one dedicated team. Book a free consultation.",
 h1="Luxury custom home builders", lead="A one-off home designed around your block, your family and the way you want to live — built with premium materials and managed by one accountable team.",
 intro_h="A home that could only be yours", intro=[
  "No two sites are the same, so no two Oliver Wright homes are the same. We start with the land — its orientation, views, slope, planning controls and neighbours — and design a home that makes the most of every square metre.",
  "Our architect-led approach brings wellness and environmental thinking into the design from day one: natural light, cross-ventilation, thermal comfort and generous ceiling heights. Then we build it with premium materials and the kind of detailing that still looks right in 30 years."],
 incl=["Site and planning feasibility before you commit to design fees", "Architect-led concept and detailed design", "Interior design and selections guidance", "DA or CDC management and consultant coordination", "Itemised, transparent pricing with clear provisional sums", "Home Building Act compliant contract and HBCF insurance", "Dedicated project manager and scheduled site meetings", "Occupation Certificate, handover documentation and warranty support"],
 who="Families building a forever home, downsizers creating something special, and owners replacing an older house through a knockdown rebuild.",
 faqs=[("How much does a custom home cost to build?", "It depends on size, site conditions, design complexity and finishes. At your free consultation we'll talk through your brief and give you a realistic budget range before you spend money on design. We then provide detailed, itemised pricing once plans are developed."),
       ("Do you do knockdown rebuilds?", "Yes. We manage the full process — demolition, approvals, service disconnections and the new build — so you deal with one team."),
       ("Can I use my own architect?", "Absolutely. Our design management service keeps your architect's vision intact while making sure the design is buildable, compliant and on budget."),
       ("How long does a custom home take?", "Design and approvals typically take several months depending on the approval pathway and council. Construction time depends on size and complexity; we give you a realistic program before contract and report against it throughout.")]),
"duplex-builder": dict(
 title="Duplex Builders Sydney, Central Coast & NSW | Oliver Wright",
 desc="Custom duplex and dual occupancy builders. Feasibility, design, approvals, construction and Torrens title subdivision — one team. Free consultation.",
 h1="Duplex & dual occupancy builders", lead="Two quality homes on one block — designed to live in, sell or hold. We handle feasibility, design, approvals, construction and subdivision.",
 intro_h="Duplexes that don't look or feel standard", intro=[
  "A well-designed duplex can unlock the value in your land: live in one and sell the other, keep both as investments, or sell both on separate titles. The difference between a good and a great result comes down to design, cost control and buyer appeal.",
  "Our recent Gorokan duplex shows the approach: generous 3m+ entry ceilings, 2.7m living areas, stone kitchens, walk-in robes and garages with mezzanine potential — features that set the homes apart from typical product and support stronger sale and rental outcomes.",
  "NSW planning reforms now permit dual occupancies in R2 low density zones across the state, and introduced new lot size and width standards in nominated low and mid-rise housing areas. We'll check exactly what applies to your block before you commit."],
 incl=["Site feasibility: zoning, lot size, frontage, FSR and council controls", "Development feasibility: build cost, end values and returns", "Design for both owner-occupier and investor appeal", "DA or CDC (Low Rise Housing Diversity Code) management", "Torrens or strata title subdivision coordination", "Construction with a dedicated project manager", "Occupation Certificate and title registration support", "Optional marketing and sales support at completion"],
 who="Owners with a suitable block, families wanting to live in one and fund the build with the other, and investors and small developers.",
 faqs=[("Can I build a duplex on my block?", "It depends on your zoning, lot size, frontage and council controls. Since July 2024, dual occupancy is permitted in R2 zones across NSW, and in nominated low and mid-rise housing areas the state standards include a 450 m² minimum lot size and 12 m minimum lot width. Outside those areas your council's minimum lot size applies. Send us your address and we'll check."),
       ("What's the difference between Torrens and strata title?", "Torrens title gives each dwelling its own separate title with no strata scheme or levies. Strata title shares common property under an owners corporation. Torrens title is generally preferred by buyers where it's available."),
       ("Should I go through a DA or CDC?", "A Complying Development Certificate can be faster where your design meets every standard of the code. A DA allows more design flexibility. We'll recommend the best pathway for your site."),
       ("Do you build knockdown-rebuild duplexes?", "Yes. We regularly plan duplexes on sites with an existing house, managing demolition, approvals and the new build together.")]),
"multi-unit-developments": dict(
 title="Multi-Unit Development Builders NSW | Oliver Wright",
 desc="Townhouses, terraces, manor houses and boutique apartments built with developer-grade cost, program and risk control. Talk to Oliver Wright.",
 h1="Multi-unit development builders", lead="Townhouses, terraces, manor houses and boutique apartment projects — built with the cost, program and quality control developers need.",
 intro_h="Developer thinking, builder delivery", intro=[
  "Multi-unit projects live or die on feasibility, program and buyer appeal. We think like developers: buildability reviews at design stage, early trade engagement, value engineering that protects what buyers pay for, and a construction program that holds.",
  "NSW's low and mid-rise housing policy has opened up new opportunities for multi-dwelling housing and terraces near nominated stations and town centres. We help you understand what your site can support and how to deliver it profitably."],
 incl=["Early-stage buildability and cost advice", "Value engineering without compromising the product", "Trade procurement and contract administration", "Program, cashflow and lender reporting", "Quality assurance and defect management", "Coordination of certifiers, engineers and authorities", "Subdivision and title registration coordination", "Optional project marketing and sales strategy"],
 who="Developers, landowners partnering on a development, and investors delivering townhouse, terrace or small apartment projects.",
 faqs=[("Do you work with developers who already have approval?", "Yes. We can price and build approved projects, and review the documentation for buildability and savings before you commit."),
       ("Can you help with development finance?", "We can prepare feasibility and cost plans that lenders expect and introduce you to lenders and equity partners. We are not a lender or financial adviser; you should obtain your own independent financial advice."),
       ("What size projects do you take on?", "We focus on boutique projects where quality and attention to detail matter — from two to small-scale multi-dwelling and apartment developments. Contact us to discuss your project.")]),
"project-management": dict(
 title="Construction Project Management Sydney | Oliver Wright",
 desc="End-to-end project management from feasibility and approvals to handover. Clear reporting, cost control and one accountable team. Enquire today.",
 h1="Project management", lead="Total oversight, seamless delivery. One accountable team managing your project from feasibility to handover.",
 intro_h="You make the decisions. We make them happen.", intro=[
  "Building projects involve dozens of consultants, authorities and trades. Without strong management, time and money leak away. Our project management service puts an experienced team in your corner across the full project lifecycle.",
  "We plan, coordinate and report — so you always know where your project stands, what's coming next and what decisions you need to make."],
 incl=["Feasibility, budgeting and program planning", "Consultant appointment and coordination", "Approvals management with council, certifiers and authorities", "Tendering and contractor selection", "Cost reporting and variation control", "Risk and issue management", "Regular progress reporting to owners, investors and lenders", "Completion, handover and defects management"],
 who="Owners, investors and developers who want expert oversight and a single point of accountability.",
 faqs=[("What's the difference between project management and construction management?", "Project management covers the whole lifecycle — feasibility, design, approvals, procurement, construction and handover. Construction management focuses on the build phase on site."),
       ("Can you manage a project another builder is building?", "Yes, in many cases we can act as your representative to monitor progress, quality and cost. Talk to us about your situation.")]),
"construction-management": dict(
 title="Construction Management Services NSW | Oliver Wright",
 desc="Site supervision, trade procurement, quality control and cost management for residential and multi-unit builds. Quality, time and budget — controlled.",
 h1="Construction management", lead="Experienced site leadership that protects your quality, your program and your budget at every stage of the build.",
 intro_h="Where the plan meets the site", intro=[
  "The best design in the world is only as good as its construction. Our construction management team runs the site day to day: procuring and coordinating trades, inspecting every stage, managing safety and keeping the program on track.",
  "Detailed quality checklists at each stage — set-out, slab, frame, waterproofing, lock-up, fit-off — mean issues are found and fixed early, not at handover."],
 incl=["Site supervision and daily coordination", "Trade procurement, scheduling and contracts", "Stage-by-stage quality inspections", "Work health and safety management", "Cost tracking and variation management", "Program management and progress reporting", "Certifier and authority inspections", "Practical completion and defects rectification"],
 who="Owners and developers wanting a disciplined, quality-focused team running the build.",
 faqs=[("How do you control quality?", "Through stage inspection checklists, experienced supervisors, qualified trades and documented sign-offs before each stage proceeds."),
       ("How will I know how my build is going?", "You'll have a dedicated project contact, scheduled site meetings and regular updates with photos and program status.")]),
"design-management": dict(
 title="Design Management for Builds | Oliver Wright",
 desc="We coordinate architects, engineers and consultants so your design is buildable, compliant and on budget — from concept to construction documents.",
 h1="Design management", lead="Where art meets purpose. We keep your design vision aligned with buildability, compliance and budget — from concept to construction.",
 intro_h="Beautiful, buildable and on budget", intro=[
  "Too many projects are designed, approved and then priced — only to discover the design costs far more than planned. Design management fixes that by bringing builder knowledge into the design process early.",
  "We coordinate the client, architect, engineers and consultants, and review the design for cost, constructability and compliance at each stage, so the home you fall in love with is the home you can actually build."],
 incl=["Brief development and design review", "Architect and consultant coordination", "Cost planning at concept, DA and construction stages", "Buildability and value engineering reviews", "Compliance and specification review", "Construction documentation management", "Interior design and selections coordination"],
 who="Clients working with their own architect, and developers who want design and cost aligned from day one.",
 faqs=[("Can you work with my existing architect?", "Yes. We work alongside your architect and respect their design intent while advising on cost and buildability."),
       ("When should design management start?", "As early as possible — ideally before concept design is finalised, when changes cost the least.")]),
"development-services": dict(
 title="Property Development Services NSW | Oliver Wright",
 desc="Development feasibility, finance introductions, project marketing and sales strategy for residential developers. Maximise your end value.",
 h1="Development marketing, sales & finance", lead="From feasibility to final sale. We help developers fund, position and sell residential projects for the best possible result.",
 intro_h="Build demand before completion", intro=[
  "A development's success is decided long before the last tile is laid. We bring feasibility modelling, cost planning and sales strategy together so your project is funded properly, positioned correctly and in front of the right buyers.",
  "We work with lenders, sales agents and marketing specialists to build buyer interest early and drive faster sales at strong values."],
 incl=["Development feasibility modelling", "Cost planning and cashflow forecasting", "Introductions to lenders and equity partners", "Market research and product positioning", "Branding, marketing materials and 3D visuals", "Launch and event coordination", "Sales agent coordination and buyer tracking", "Display preparation and information memorandums"],
 who="Developers, landowners and investors delivering duplexes, townhouses and boutique apartment projects.",
 faqs=[("Do you provide financial or investment advice?", "No. We provide feasibility, cost planning and introductions. You should always obtain independent legal, financial and tax advice before making investment decisions."),
       ("Can you sell a completed project for me?", "We coordinate marketing and work with licensed real estate agents to sell completed projects.")]),
}

# ---- Original Oliver Wright wording (from the Squarespace site), layered over the SEO copy
_O = {
"custom-home-builder": dict(intro_h="Crafted Living. No Compromises.", intro=[
  "We don’t believe in off-the-shelf solutions. Every Oliver Wright development is uniquely crafted to reflect the sub-culture, lifestyle, and long-term needs of its location. We work closely with clients, architects, and consultants to ensure that the finished product is bespoke, considered, and future-focused.",
  "We build fully bespoke homes for clients who expect nothing less than perfection. From one-off architectural homes to luxury residences on Sydney’s most exclusive streets, we deliver handcrafted builds that reflect the personality, lifestyle, and vision of our clients built with uncompromising attention to detail."],
  pre=["Architecturally led design and detailing", "Integration of wellness, technology, and environmental considerations", "High-end materials and finishes", "Built with precision to stand the test of time"]),
"duplex-builder": dict(intro_h="Duplex Projects", intro=[
  "Duplexes are about maximizing value without sacrificing design or quality. At Oliver Wright, we deliver duplex homes that feel like high-end standalone residences complete with premium finishes, smart layouts, and a smooth handover process. Ideal for investors or owner-builders."], pre=[]),
"multi-unit-developments": dict(intro_h="Townhouse & Multi-Unit Developments", intro=[
  "Specializing in medium-density residential developments that meet the demands of modern living. From site cut to occupancy certificate, we manage the entire construction process with transparency and professionalism delivering on time, on budget, and on-brand."], pre=[]),
"project-management": dict(intro_h="Total Oversight. Seamless Delivery.", intro=[
  "Our full-service project management ensures every stakeholder is aligned, every milestone met, and every risk mitigated. From early feasibility to handover, we manage the entire lifecycle of your development with precision and care."],
  pre=["Planning, programming, and approvals", "Coordination of consultants and authorities", "Progress tracking and reporting", "End-to-end accountability"]),
"construction-management": dict(intro_h="Luxury Without Compromise.", intro=[
  "With a strong focus on quality, time, and budget, our construction management team ensures your project is delivered exactly as envisioned. We collaborate closely with trades and suppliers to maintain excellence at every phase."],
  pre=["Site supervision and quality control", "Contractor procurement and management", "Cost control and risk mitigation", "Timely delivery without cutting corners"]),
"design-management": dict(intro_h="Where Art Meets Purpose.", intro=[
  "Design is at the heart of everything we do. We manage the entire design process — from concept sketches to construction documentation — ensuring that aesthetic integrity is never lost to commercial pressure."],
  pre=["Early involvement to align vision with feasibility", "Coordination between client, architect, and builder", "Future-focused layouts and finishes", "Deep understanding of design that sells"]),
"development-services": dict(intro_h="Project Marketing, Sales &amp; Development Finance", intro=[
  "<b>Project Marketing — Creating Demand Before It’s Built.</b> We position your development to be the most desirable in its market. Through storytelling, branding, and lifestyle marketing, we connect emotionally with the target buyer — making your project the one they remember.",
  "<b>Project Sales — Results-Driven, Buyer-Focused.</b> We work with leading sales agents and in-house consultants to ensure the project reaches the right buyers. Our refined approach reduces time on market and maximises sales value.",
  "<b>Development Finance — Smart Structures for Successful Projects.</b> Finance is the engine that powers every development. We assist in structuring funding strategies that are tailored, transparent, and investor-friendly. Through our network of trusted financial partners, we ensure your capital stack is solid from the outset."],
  pre=["Market research and positioning strategy", "Brand identity and campaign development", "Marketing collateral, 3D visuals, and digital assets", "Launch strategy, media and event coordination",
       "Sales strategy development", "Coordination with agencies or in-house sales team", "Display suite and materials preparation", "Tracking buyer interest and feedback",
       "Feasibility modelling and cost planning", "Introductions to trusted lenders and equity partners", "Pre-sales and funding requirement alignment", "Advisory on funding drawdowns and cashflow"], replace=True),
}
SVC_ART = {"custom-home-builder": "kitchen-slat-wall-arch.webp", "duplex-builder": "gorokan-duplex-street.webp", "multi-unit-developments": "apartments-rail-frontage.webp", "project-management": "open-plan-kitchen-garden.webp", "construction-management": "gorokan-rear-yard.webp", "design-management": "kitchen-island-brass.webp", "development-services": "living-dining-styled.webp"}
for _k, _v in _O.items():
    c0 = SVC_CONTENT[_k]
    c0["intro"] = _v["intro"] + ([] if _v.get("replace") else c0["intro"])
    c0["intro_h"] = _v["intro_h"]
    c0["incl"] = _v["pre"] + ([] if _v.get("replace") else [i for i in c0["incl"] if i not in _v["pre"]])[: max(0, 8 - len(_v["pre"])) if _v["pre"] else 8]

for slug, name, tag, blurb in SERVICES:
    c = SVC_CONTENT[slug]
    ci = [("Home", "index.html"), ("Services", "services.html"), (name, None)]
    body = page_hero(c["h1"], c["lead"], ci, art=SVC_ART.get(slug, "kitchen-skylight-garden.webp"))
    body += f"""<section class="sec"><div class="wrap split" style="align-items:start">
<div><span class="kicker">{name}</span><h2>{c['intro_h']}</h2>{''.join(f'<p>{p}</p>' for p in c['intro'])}
<p><b>Who it's for:</b> {c['who']}</p></div>
<div class="card" style="background:var(--stone)"><h3>What's included</h3><ul class="ticks">{''.join(f'<li>{i}</li>' for i in c['incl'])}</ul>
<a class="btn btn-gold" href="contact.html">Discuss your project</a></div>
</div></section>
{process_sec()}
<section class="sec"><div class="wrap" style="max-width:900px"><div class="center"><span class="kicker">{name}</span><h2>Common questions</h2></div>{faq_html(c['faqs'])}</div></section>
<section class="sec alt"><div class="wrap"><span class="kicker">Related services</span><h2>More ways we can help</h2><div class="grid g3" style="margin-top:30px">{svc_cards(exclude=slug)}</div></div></section>
{cta_band()}"""
    svc_ld = {"@type": "Service", "name": name, "serviceType": name, "description": c["desc"], "provider": {"@id": ORG["@id"]},
              "areaServed": ORG["areaServed"], "url": SITE["domain"] + "/" + slug}
    page(slug + ".html", c["title"], c["desc"], body, schema=[svc_ld, faq_ld(c["faqs"]), crumb_ld(ci)], prio="0.9")

# services hub
ci = [("Home", "index.html"), ("Services", None)]
body = page_hero("Building, management &amp; development services", "From a single custom home to a multi-unit development, Oliver Wright provides the full spectrum of residential construction and development services.", ci)
body += f"""<section class="sec"><div class="wrap"><div class="grid g3">{svc_cards()}</div></div></section>{process_sec()}{cta_band()}"""
page("services.html", "Residential Building & Development Services | Oliver Wright",
     "Custom homes, duplexes, multi-unit developments, project, construction and design management, and development services across Sydney, the Central Coast, Newcastle, the Hunter Valley and Wollongong.",
     body, active="services", schema=[crumb_ld(ci)], prio="0.9")

# ---------------------------------------------------------------- LOCATION PAGES
LOC = {
"builder-sydney": dict(area="Sydney",
  title="Custom Home & Duplex Builders Sydney | Oliver Wright",
  desc="Luxury custom home, knockdown rebuild and duplex builders across Greater Sydney. Feasibility to handover with one team. Call 02 9055 9563.",
  h1="Custom home &amp; duplex builders in Sydney",
  lead="Luxury custom homes, knockdown rebuilds, duplexes and boutique developments across Greater Sydney.",
  p=["Building in Sydney means navigating 30-plus councils, each with its own LEP and DCP controls, alongside state policies such as the Low and Mid-Rise Housing Policy and the Codes SEPP. Getting the approval pathway right at the start saves months.",
     "Oliver Wright combines planning-led feasibility with premium construction. We look at what your site can support — a single custom home, a dual occupancy or a small multi-dwelling project — and help you choose the option that best fits your goals.",
     "From established family suburbs to growth areas near new transport, we build homes that suit their streets and stand out for the right reasons."],
  suburbs=["Inner West", "Parramatta & Western Sydney", "The Hills District", "North Shore", "Northern Beaches", "Eastern Suburbs", "St George & Sutherland Shire", "Canterbury-Bankstown"]),
"builder-central-coast": dict(area="Central Coast",
  title="Custom Home & Duplex Builders Central Coast | Oliver Wright",
  desc="Luxury custom homes and duplexes on the NSW Central Coast, from Gorokan and the Lakes to Gosford and Terrigal. Book a free consultation.",
  h1="Custom home &amp; duplex builders on the Central Coast",
  lead="Custom homes and duplexes built to a higher standard — from the Lakes district to Gosford and the beaches.",
  p=["The Central Coast offers generous blocks, lifestyle and value — and strong demand for quality new homes. It's also where Oliver Wright recently completed a custom Torrens-title duplex in Gorokan, designed with 3m+ entry ceilings, 2.7m living areas and stone kitchens.",
     "Central Coast Council has its own planning controls, and many coastal and lakeside sites carry flood, bushfire or coastal considerations. We assess these at feasibility stage so there are no surprises later.",
     "Whether you're building a forever home near the water or a duplex to live in and sell, we bring Sydney-standard design and finishes to every Central Coast project."],
  suburbs=["Gorokan", "Toukley", "Lake Haven", "Charmhaven", "The Entrance", "Tuggerah", "Wyong", "Gosford", "Erina", "Terrigal", "Woy Woy", "Umina Beach"]),
"builder-newcastle": dict(area="Newcastle",
  title="Custom Home & Duplex Builders Newcastle | Oliver Wright",
  desc="Luxury custom homes, duplexes and townhouse developments across Newcastle, Lake Macquarie and Port Stephens. Book a free consultation.",
  h1="Custom home &amp; duplex builders in Newcastle",
  lead="Custom homes, duplexes and boutique developments across Newcastle, Lake Macquarie and Port Stephens.",
  p=["Newcastle has grown into one of the strongest housing markets outside Sydney, with buyers looking for quality new homes close to the beaches, the lake and the city. Well-designed duplexes and townhouses are in particular demand.",
     "Building in the region has its own technical considerations. Parts of Newcastle and Lake Macquarie sit within mine subsidence districts, where Subsidence Advisory NSW requirements can affect footing and structural design. Coastal, flood and bushfire overlays are also common. We assess all of these at feasibility stage, before design fees are spent.",
     "Whether it's a custom home in Merewether, a lakeside build in Lake Macquarie or a duplex near the city, we bring the same design standard and project control to every site."],
  suburbs=["Newcastle", "Merewether", "The Junction", "Hamilton", "New Lambton", "Charlestown", "Lake Macquarie", "Warners Bay", "Belmont", "Toronto", "Maryland", "Port Stephens"]),
"builder-hunter-valley": dict(area="Hunter Valley",
  title="Custom Home Builders Hunter Valley | Oliver Wright",
  desc="Luxury custom homes, acreage and rural-residential builds across the Hunter Valley — Maitland, Cessnock, Pokolbin and Singleton. Free consultation.",
  h1="Custom home builders in the Hunter Valley",
  lead="Acreage, rural-residential and family homes designed for the Hunter's landscape — from Maitland and Cessnock to Pokolbin and Singleton.",
  p=["The Hunter Valley offers space that's hard to find closer to Sydney: acreage, vineyard outlooks and room for the home, sheds and outdoor living you actually want.",
     "Rural and semi-rural sites need careful planning. Bushfire-prone land assessments (BAL ratings), on-site wastewater, water tanks, access roads, flood-affected land around Maitland and mine subsidence in some areas can all shape the design and the budget. We work through these at feasibility stage so your home is designed around the site, not fighting it.",
     "We also build duplexes and townhouses in growth areas such as Maitland and Cessnock, where demand for quality new housing continues to rise."],
  suburbs=["Maitland", "East Maitland", "Thornton", "Chisholm", "Lochinvar", "Cessnock", "Pokolbin", "Branxton", "Greta", "Singleton", "Kurri Kurri", "Raymond Terrace"]),
"builder-wollongong": dict(area="Wollongong",
  title="Custom Home & Duplex Builders Wollongong | Oliver Wright",
  desc="Luxury custom homes and duplexes across Wollongong and the Illawarra, from Thirroul to Shellharbour and Kiama. Book a free consultation.",
  h1="Custom home &amp; duplex builders in Wollongong",
  lead="Escarpment, coastal and suburban homes and duplexes across Wollongong and the Illawarra.",
  p=["Between the escarpment and the ocean, Wollongong and the Illawarra offer some of NSW's most spectacular building sites — and some of the most technically demanding.",
     "Steep and sloping blocks often need geotechnical investigation, engineered retaining and careful stormwater design. Coastal sites can carry coastal hazard and corrosion considerations, and escarpment land may be bushfire-prone or subject to slip risk. Our design management approach brings engineers and the builder into the design early, so a dramatic home stays buildable and on budget.",
     "We build custom homes, knockdown rebuilds and duplexes across Wollongong, Shellharbour and Kiama."],
  suburbs=["Thirroul", "Austinmer", "Bulli", "Woonona", "Corrimal", "Wollongong", "Figtree", "Mount Keira", "Dapto", "Shellharbour", "Shell Cove", "Kiama"]),
}
for slug, area in AREAS:
    c = LOC[slug]
    ci = [("Home", "index.html"), (f"Builders {area}", None)]
    body = page_hero(c["h1"], c["lead"], ci)
    body += f"""<section class="sec"><div class="wrap split" style="align-items:start">
<div><span class="kicker">Building in {area}</span><h2>Local knowledge, premium delivery</h2>{''.join(f'<p>{p}</p>' for p in c['p'])}
<h3 style="margin-top:24px">Areas we cover</h3><div class="chips">{''.join(f'<span>{s}</span>' for s in c['suburbs'])}</div>
<p class="form-note" style="margin-top:14px">Don't see your suburb? Contact us — we consider projects across the region.</p></div>
<div>{lead_form("area-" + slug, f"Building in {area}? Let's talk", short=True)}</div>
</div></section>
<section class="sec alt"><div class="wrap"><span class="kicker">Services in {area}</span><h2>What we build in {area}</h2><div class="grid g3" style="margin-top:30px">{svc_cards()}</div></div></section>
{process_sec()}{cta_band()}"""
    page(slug + ".html", c["title"], c["desc"], body, schema=[crumb_ld(ci)], prio="0.9")

# ---------------------------------------------------------------- PROJECTS
ci = [("Home", "index.html"), ("Projects", None)]
body = page_hero("Our projects", "A selection of homes, duplexes and interiors delivered by Oliver Wright.", ci)
body += f"""<section class="sec"><div class="wrap">
<div class="grid g2">
<a class="proj" href="project-gorokan-duplex.html"><img src="assets/gallery/gorokan-duplex-street-sm.webp" alt="Custom Torrens-title duplex in Gorokan" width="800" height="533" loading="lazy"><div class="cap"><h3>Custom duplex, Gorokan</h3><span>Central Coast · Duplex · Torrens title</span></div></a>
<a class="proj" href="gallery.html"><img src="assets/gallery/kitchen-island-brass-sm.webp" alt="Fluted timber kitchen island with brass globe pendants at Summerland Point" width="800" height="533" loading="lazy"><div class="cap"><h3>Duplex, Summerland Point</h3><span>Central Coast · Timber, stone and brass finishes · See the gallery</span></div></a>
</div>
<p class="lead" style="margin-top:36px">More project case studies are being added. To see further examples of our work, including completed interiors, kitchens and bathrooms, <a href="contact.html">book a consultation</a> or follow us on <a href="{SITE['instagram']}" target="_blank" rel="noopener">Instagram</a>.</p>
</div></section>{cta_band()}"""
if SHOW_PROJECTS: page("projects.html", "Projects | Custom Homes & Duplexes | Oliver Wright",
     "See custom homes, duplexes and interiors delivered by Oliver Wright across Sydney and regional NSW.", body, active="projects", schema=[crumb_ld(ci)], prio="0.8")

ci = [("Home", "index.html"), ("Projects", "projects.html"), ("Gorokan duplex", None)]
specs = [("Location", "Gorokan, NSW Central Coast"), ("Type", "Custom-built duplex"), ("Title", "Torrens title — 2 separate lots"), ("Configuration", "2 × (3 bed · 2 bath · 1 car)"),
         ("Land", "Over 550 m²"), ("Entry ceilings", "Over 3 metres"), ("Living &amp; bedroom ceilings", "2.7 metres"), ("Status", "Complete — Occupation Certificate issued")]
body = page_hero("Custom duplex, Gorokan", "Two custom-built three-bedroom homes on a 550 m²+ Central Coast block, designed to stand clearly apart from standard residential product.", ci, art="gorokan-duplex-street.webp")
body += f"""<section class="sec"><div class="wrap split" style="align-items:start">
<div><span class="kicker">The brief</span><h2>A duplex that feels like a custom home</h2>
<p>The goal was simple: deliver two homes that owner-occupiers would fall in love with and investors would compete for. That meant spending where buyers notice — volume, light, kitchens and storage — rather than adding square metres.</p>
<h3>Design highlights</h3>
<ul class="ticks"><li>Entry corridors with ceilings over 3 metres for a dramatic arrival</li><li>2.7 metre ceilings through living and bedroom areas</li><li>High-end kitchens with stone benchtops</li><li>Generous dedicated laundries</li><li>Walk-in robe to the master and built-ins to all bedrooms</li><li>High-ceiling garages with mezzanine potential</li><li>Private backyards, generous front yards and a shared central sun garden</li></ul>
<h3>The outcome</h3>
<p>Both dwellings are complete with an Occupation Certificate issued, and Torrens title subdivision approved so each home can be owned, sold or financed independently.</p>
</div>
<div class="card" style="background:var(--stone)"><h3>Project facts</h3>
<table style="width:100%;border-collapse:collapse;font-size:15px">{''.join(f'<tr><td style="padding:9px 0;border-bottom:1px solid var(--line);color:var(--muted)">{k}</td><td style="padding:9px 0;border-bottom:1px solid var(--line);font-weight:600;text-align:right">{v}</td></tr>' for k,v in specs)}</table>
<a class="btn btn-gold" style="margin-top:22px" href="duplex-builder.html">Plan your duplex</a></div>
</div></section>
<section class="sec alt"><div class="wrap"><div class="pgal"><figure><img src="assets/gallery/gorokan-duplex-street.webp" alt="Street frontage of the Gorokan duplex" width="1600" height="1067" loading="lazy"><figcaption>Street frontage of the Gorokan duplex</figcaption></figure><figure><img src="assets/gallery/gorokan-duplex-aerial.webp" alt="Aerial view showing two Torrens title lots and the central sun garden" width="1600" height="1067" loading="lazy"><figcaption>Aerial view showing two Torrens title lots and the central sun garden</figcaption></figure><figure><img src="assets/gallery/living-dining-styled.webp" alt="Styled living and dining opening to the private courtyard" width="1600" height="1067" loading="lazy"><figcaption>Styled living and dining opening to the private courtyard</figcaption></figure><figure><img src="assets/gallery/walk-in-robe-arch-mirror.webp" alt="Walk-in robe to the master bedroom" width="1600" height="1067" loading="lazy"><figcaption>Walk-in robe to the master bedroom</figcaption></figure><figure><img src="assets/gallery/gorokan-rear-yard.webp" alt="Private rear yard" width="1600" height="1067" loading="lazy"><figcaption>Private rear yard</figcaption></figure></div></div></section>
{cta_band("Thinking about a duplex?", "Send us your address. We'll check the planning controls and tell you whether a duplex stacks up on your block.")}"""
proj_ld = {"@type": "CreativeWork", "name": "Custom duplex, Gorokan NSW", "about": "Custom-built Torrens title duplex", "creator": {"@id": ORG["@id"]}, "locationCreated": {"@type": "Place", "name": "Gorokan, NSW 2263"}}
if SHOW_PROJECTS: page("project-gorokan-duplex.html", "Custom Duplex Gorokan, Central Coast | Oliver Wright Project",
     "Case study: two custom-built 3-bedroom Torrens title homes in Gorokan with 3m+ entry ceilings, stone kitchens and mezzanine-ready garages.", body, schema=[proj_ld, crumb_ld(ci)], prio="0.7")

# ---------------------------------------------------------------- ABOUT  (original Oliver Wright wording)
ci = [("Home", "index.html"), ("About", None)]
BIO = [
 ("From Curiosity to Calling", ["Born in 1901 in Ealing, London, Oliver Wright was a child of innovation. The son of an engineer, he spent his early years dismantling clocks and sketching inventions. At just 15, driven by courage and patriotism, he enlisted in WWI alongside his brothers.",
   "The war left deep marks and deeper ambition. Oliver didn’t return to rebuild what was. He left for New York with a vision to reimagine what could be."]),
 ("Building a Future, Brick by Brick", ["In post-war New York, Oliver earned an engineering degree and secured a position with one of the city’s most prestigious development firms. His designs stood apart not just for structural brilliance but for their empathy, elegance, and human scale.",
   "By 1926, he launched his own practice, blending four timeless pillars: <b>Art</b> · <b>Creativity</b> · <b>Talent</b> · <b>Craftsmanship</b>.",
   "During the Great Depression, while others cut back, Oliver doubled down. He believed hardship was the catalyst for innovation and he was right."]),
 ("When the World Needed Builders", ["As WWII began, Oliver faced a choice: return to fight, or build to serve. He pivoted his company to manufacture tools and machines to support the war effort, employing hundreds and helping rebuild the economy from the inside out.",
   "His approach was always the same: <i>“Do it right, or don’t do it at all.”</i>"]),
 ("A Legacy Returns Home", ["Oliver passed his company to his son in 1959, who expanded the family legacy to Australia, his mother’s birthplace. There, the Oliver Wright philosophy of timeless, people-first construction was reborn.",
   "Today, that same spirit drives everything we do."]),
 ("Timeless Values in a Modern Industry", ["In an industry driven by margins and speed, the Oliver Wright name reminds us to slow down and ask: <i>“What are we really building and for who?”</i>",
   "We honor Oliver’s legacy by continuing to build with integrity, imagination, and a focus on the future."]),
]
TEAM = [
 ("Charbel Hawi", "Managing Director – Client Relations", [
  "With over 15 years of hands-on experience in the construction and development industry, I bring a rare combination of technical expertise, strategic insight, and on the ground leadership to every project I undertake.",
  "Originally qualified as a Telecommunications Engineer, I hold a Builder's License and am a fully registered Building Practitioner in New South Wales. My foundation in engineering has equipped me with a deep technical understanding of infrastructure, systems, and structural integrity skills that have proven invaluable in complex builds and large-scale developments.",
  "Over the past decade and a half, I’ve successfully delivered numerous multi-storey residential buildings, ranging from 70 to 120 units per development. My portfolio spans mixed-use complexes, multi-dwelling constructions, and premium residential buildings each one a testament to meticulous planning, budget management, and architectural excellence.",
  "In 2021, I shifted my focus to the high-end luxury market, overseeing bespoke developments in Sydney’s Eastern Suburbs and Northern Beaches. These projects required more than just construction expertise they demanded a mastery of design led thinking, attention to detail, and a commitment to working alongside skilled artisans and craftsmen to bring exceptional architectural visions to life. From refined interiors to complex façades, I’ve come to specialize in managing quality-driven, architecturally ambitious projects that exceed expectations.",
  "Earlier in my career, I also led a civil and infrastructure company for over six years, which gave me a strong grounding in underground works, contaminated material handling, drainage, and environmental risk management. This civil background enables me to approach each project from the ground up literally with a comprehensive understanding of site preparation, environmental compliance, and long-term resilience.",
  "Every project I manage reflects my values: quality, craftsmanship, and legacy. I don’t just build structures I help shape the future of how people live, work, and connect in beautifully considered spaces."]),
 ("Dominique Hawi", "Finance Director", [
  "Dominique has been the financial backbone and operational heart of the company since its inception. As both a trusted business partner and wife, she has worked alongside Charbel for years, playing a pivotal role in the day to day success and long-term sustainability of the business.",
  "With a sharp financial mind and a natural ability to bring order to complexity, Dominique oversees all financial management, budgeting, accounts, and reporting across our development and construction projects. She also manages the company’s office operations, ensuring that everything runs efficiently, securely, and in alignment with our high standards.",
  "Dominique is known for her unshakable reliability, discretion, and her talent for turning chaos into structure. Whether managing multi million dollar budgets or navigating the ever evolving demands of the construction industry, she brings a level of precision, calm, and commitment that is unmatched.",
  "Her contribution has been vital to our growth, and her presence ensures that while we build solid structures on site, the same strength and integrity is mirrored behind the scenes."]),
 ("Antonio Elhawy", "Operations Manager", [
  "Antonio brings over 20 years of experience in production, operations, and leadership, with a proven track record of driving efficiency, structure, and performance across complex business environments. With a Bachelor of Science in Biochemistry, Antonio's career began in the scientific and manufacturing sectors, where he quickly rose to lead full-scale operations across production, quality control, and process management.",
  "Prior to joining our team in 2024, Antonio successfully led a large-scale manufacturing company, where he oversaw everything from day-to-day production workflows to long-term strategic planning. His deep understanding of operational systems, quality assurance, and team leadership made him an invaluable asset known for delivering results through process discipline and intelligent problem-solving.",
  "Since becoming part of our leadership team, Antonio has made a significant impact on the way our operations are structured and run. He brings a unique mix of scientific precision and real world leadership, transforming how we manage timelines, site processes, procurement, and workforce coordination across multiple projects.",
  "Antonio is detail driven, solutions oriented, and deeply respected by both our team and external stakeholders. His ability to bring clarity to complexity and elevate operational standards has been a powerful driver of our continued success."]),
 ("John Ricci", "Senior Project Manager", [
  "With over 15 years of experience in construction and project delivery, John has established himself as a highly capable and detail-driven Project Manager with a strong reputation for precision, leadership, and execution excellence.",
  "Charbel Hawi first became acquainted with John seven years ago, recognising early on his professionalism, technical understanding, and disciplined approach to managing complex construction environments. Over the past five years, they have worked closely together across multiple residential developments, refining systems, improving site performance, and delivering projects to high standards.",
  "Throughout his career, John has successfully managed projects from early planning stages through to completion, coordinating consultants, trades, suppliers, and stakeholders to ensure programs, budgets, and quality benchmarks are consistently achieved.",
  "Today, John works full-time with Oliver Wright, leading and managing high-end residential projects. His focus is on delivering premium craftsmanship, maintaining strict quality control, and ensuring that each project reflects the brand’s commitment to excellence and architectural integrity.",
  "Known for his calm leadership style, strong site presence, and commitment to accountability, John plays a key role in driving project success and upholding the standards expected in luxury residential construction."]),
 ("Adam Sandler", "Procurement Manager", [
  "With over 9 years of experience in procurement and construction supply chain management, Adam brings a well-rounded and strategic approach to sourcing, cost control, and project delivery across multiple sectors.",
  "Having previously worked with Tier 2 builders, Adam gained extensive exposure to both commercial and residential construction, developing strong capabilities in subcontractor procurement, supplier negotiations, contract management, and cost optimisation. His experience spans a wide range of project types, including residential developments, commercial buildings, retail fit-outs, and hospitality projects, allowing him to understand the unique demands, timelines, and quality requirements of each sector.",
  "Known for his analytical mindset and attention to detail, Adam plays a critical role in ensuring projects are delivered efficiently, competitively, and in line with budget expectations. He is skilled in managing procurement from early planning through to execution coordinating with project managers, consultants, suppliers, and contractors to secure reliable partnerships and maintain smooth project flow.",
  "His practical construction knowledge, combined with strong negotiation and supplier management skills, enables him to support projects of varying complexity from high-end residential builds to large-scale commercial and mixed-use developments."]),
 ("Jolene Bailey", "Client Experience Manager", [
  "Jolene serves as the Client Experience Manager, where she plays a vital role in ensuring every client journey is smooth, transparent, and positive from the early stages of construction through to project completion and beyond.",
  "With a strong focus on communication, care, and attention to detail, Jolene manages the relationship between clients and the project team throughout the construction process. She ensures clients remain informed, supported, and confident at every milestone from planning and progress updates to final handover.",
  "Beyond construction, Jolene leads the Aftercare Team, overseeing post-completion support, defect coordination, and ongoing client assistance. Her proactive and solutions-driven approach helps maintain long-term relationships and ensures that the standard of service continues well after the project is delivered.",
  "Known for her professionalism, empathy, and commitment to excellence, Jolene is dedicated to creating a seamless and reassuring experience for every client, reflecting the company’s values of quality, trust, and accountability."]),
 ("Neil McDonald", "Head of Quality &amp; Compliance", [
  "Neil serves as the Head of Quality &amp; Compliance, bringing extensive expertise in construction standards, regulatory compliance, and quality assurance systems.",
  "For over eight years, Neil has worked closely with Charbel as a trusted consultant and advisor, playing a critical role in strengthening internal processes and elevating construction standards across projects. His deep understanding of compliance frameworks, NCC requirements, and industry best practices has enabled the company to operate with confidence, precision, and accountability.",
  "Neil has been instrumental in developing and implementing a robust quality control and assurance system, ensuring that every project is delivered in line with regulatory requirements, engineering standards, and internal benchmarks. His systematic approach covers inspection protocols, documentation control, risk mitigation, and continuous improvement practices.",
  "Known for his disciplined methodology and detail-oriented oversight, Neil ensures that quality is not left to chance but embedded into every stage of the construction lifecycle from pre-construction planning to final certification and handover.",
  "His leadership in quality and compliance reinforces the company’s commitment to delivering projects that meet the highest standards of workmanship, safety, and regulatory integrity."]),
 ("Jessica Henderson", "Interior Design Lead", [
  "Jessica is a highly regarded Interior Designer known for her refined aesthetic, attention to detail, and ability to translate vision into beautifully executed living spaces. With her oversight across design development and project execution, she plays a key role in shaping the visual identity and atmosphere of every home.",
  "Having worked on projects across Australia, Jessica brings broad experience in delivering high-end residential environments, with particular expertise in coastal and luxury homes. Her design approach balances elegance, functionality, and timelessness, ensuring each space feels both sophisticated and livable.",
  "Jessica collaborates closely with the Oliver Wright team, guiding material selection, finishes, colour palettes, and spatial harmony to ensure the design intent is preserved from concept through to completion. Her ability to align architectural form with interior expression allows projects to come to life with cohesion and distinction.",
  "Known for her creativity, precision, and passion for design excellence, Jessica contributes significantly to delivering homes that reflect quality, character, and enduring value."]),
]
WHY = [("We are builders who think beyond the bricks.", "We understand how a buyer thinks, how a design sells, and how to create value from the ground up."),
       ("We are trusted by architects and developers.", "Because we honor the design intent, manage the details, and deliver the quality their reputation depends on."),
       ("We deliver a smooth, high-end experience.", "From contract to completion, we simplify the process for our clients, coordinate all moving parts, and communicate clearly."),
       ("We build like it’s our name on the door because it is.", "Oliver Wright is a legacy brand built on craftsmanship, discipline, and integrity. Our name reflects a history of innovation and a future of excellence.")]
body = page_hero("Who we are", "Builders of Distinction. Creators of Luxury.", ci, art="kitchen-skylight-garden.webp")
body += f"""<section class="sec" id="who-we-are"><div class="wrap split">
<div><span class="kicker">Who we are</span><h2>Builders of Distinction. Creators of Luxury.</h2>
<p>At Oliver Wright, we are known for building more than just properties, we build prestige. Whether it’s a custom-designed home, a boutique duplex, or a multi-unit residential complex, we deliver superior construction with timeless quality and flawless execution.</p>
<p>We are a construction-first company, driven by a vision to bring high-end architectural concepts to life without compromise, without delay, and without cost blowouts. Our ability to merge premium craftsmanship with efficient project delivery makes us the builder of choice for developers, architects, landowners, and discerning private clients.</p>
<div class="btns"><a class="btn btn-gold" href="contact.html">Book a consultation</a><a class="btn btn-line" href="gallery.html">See our gallery</a></div></div>
<div class="media"><img src="assets/gallery/kitchen-slat-wall-arch.webp" alt="Timber slat feature wall and kitchen in an Oliver Wright home" loading="lazy" width="1600" height="1066"></div>
</div></section>
<section class="sec alt"><div class="wrap"><div class="center"><span class="kicker">What we build</span><h2>What We Build</h2></div>
<div class="grid g3" style="margin-top:40px">
<a class="card" href="custom-home-builder.html">{ICON['home']}<h3>Custom Homes</h3><p>We build fully bespoke homes for clients who expect nothing less than perfection. From one-off architectural homes to luxury residences on Sydney’s most exclusive streets, we deliver handcrafted builds that reflect the personality, lifestyle, and vision of our clients built with uncompromising attention to detail.</p><span class="more">Custom homes</span></a>
<a class="card" href="duplex-builder.html">{ICON['duplex']}<h3>Duplex Projects</h3><p>Duplexes are about maximizing value without sacrificing design or quality. At Oliver Wright, we deliver duplex homes that feel like high-end standalone residences complete with premium finishes, smart layouts, and a smooth handover process. Ideal for investors or owner-builders.</p><span class="more">Duplexes</span></a>
<a class="card" href="multi-unit-developments.html">{ICON['units']}<h3>Townhouse &amp; Multi-Unit Developments</h3><p>Specializing in medium-density residential developments that meet the demands of modern living. From site cut to occupancy certificate, we manage the entire construction process with transparency and professionalism delivering on time, on budget, and on-brand.</p><span class="more">Developments</span></a>
</div></div></section>
<section class="sec"><div class="wrap"><div class="center"><span class="kicker">Why choose us</span><h2>Why Choose Oliver Wright</h2></div>
<div class="values v4">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in WHY)}</div>
</div></section>
<section class="sec dark" id="biography"><div class="wrap">
<div class="center"><span class="kicker">The Man Behind the Name</span><h2>Oliver Ernest Wright (1901–1975)</h2><p class="lead">Visionary. Builder. Legacy.</p></div>
<ol class="timeline">{''.join('<li><h3>' + t + '</h3>' + ''.join(f'<p>{x}</p>' for x in ps) + '</li>' for t, ps in BIO)}</ol>
<blockquote class="bigquote">“Build with purpose. Build with pride. Build for the future.”<cite>— Oliver Ernest Wright</cite></blockquote>
</div></section>
<section class="sec" id="team"><div class="wrap"><div class="center"><span class="kicker">Executive team</span><h2>Meet the Team</h2>
<p class="lead">You’ll deal directly with senior people who know your project.</p></div>
<div class="grid g4 team-mini" style="margin-top:36px">{''.join(f'<a class="card person" href="executive-team.html#{slugify(n)}"><div class="avatar">{"".join(w[0] for w in n.split()[:2])}</div><h3>{n}</h3><p class="tag">{r}</p><span class="more">Read bio</span></a>' for n, r, bio in TEAM)}</div>
<p class="center" style="margin-top:30px"><a class="btn btn-dark" href="executive-team.html">Meet the full executive team</a></p>
</div></section>
<section class="sec alt follow"><div class="wrap center"><span class="kicker">Follow us on social</span><h2>See our homes come to life</h2>{social_links("social social-lg")}</div></section>
{process_sec()}{cta_band()}"""
page("about.html", "About Oliver Wright | Who We Are, Our Story & Team",
     "Builders of distinction, creators of luxury. Meet Oliver Wright: who we are, why clients choose us, the story of Oliver Ernest Wright and our executive team.",
     body, active="about", schema=[crumb_ld(ci), {"@type": "AboutPage", "url": SITE["domain"] + "/about", "about": {"@id": ORG["@id"]}}], prio="0.8")

# ---------------------------------------------------------------- EXECUTIVE TEAM
ci = [("Home", "index.html"), ("About", "about.html"), ("Executive team", None)]
body = page_hero("Meet the Team", "The executive team behind every Oliver Wright home: experienced, hands-on and personally invested in your project.", ci, art="kitchen-skylight-garden.webp")
body += f"""<section class="sec"><div class="wrap">
<nav class="team-jump" aria-label="Team members">{''.join(f'<a href="#{slugify(n)}">{n}</a>' for n, r, b in TEAM)}</nav>
<div class="exec">{''.join(f'<article class="exec-p" id="{slugify(n)}"><div class="exec-side"><div class="avatar big">{"".join(w[0] for w in n.split()[:2])}</div><h2>{n}</h2><p class="tag">{r}</p></div><div class="exec-bio">{"".join(f"<p>{x}</p>" for x in b)}</div></article>' for n, r, b in TEAM)}</div>
</div></section>{cta_band()}"""
people_ld = [{"@type": "Person", "name": html.unescape(n), "jobTitle": html.unescape(r), "worksFor": {"@id": ORG["@id"]}, "url": SITE["domain"] + "/executive-team#" + slugify(n)} for n, r, b in TEAM]
page("executive-team.html", "Executive Team | Oliver Wright",
     "Meet the Oliver Wright executive team: Charbel Hawi, Dominique Hawi, Antonio Elhawy, John Ricci, Adam Sandler, Jolene Bailey, Neil McDonald and Jessica Henderson.",
     body, active="executive-team", schema=people_ld + [crumb_ld(ci)], prio="0.7")

# ---------------------------------------------------------------- GALLERY
ci = [("Home", "index.html"), ("Gallery", None)]
filt = '<button class="on" data-f="all">All</button>' + "".join(f'<button data-f="{c}">{c}</button>' for c in GALLERY_CATS)
tiles = "".join(f'<figure class="gi" data-cat="{c}"><button class="gopen" data-i="{i}" data-full="{src}" aria-label="Open image: {cap}"><img src="{src[:-5]}-sm.webp" alt="{alt}" width="800" height="533" loading="lazy"></button><figcaption><b>{c}</b>{cap}</figcaption></figure>' for i, (src, c, cap, alt) in enumerate(GALLERY))
note = '<p class="form-note center" style="margin-top:24px">Illustrations shown — project photography coming soon.</p>' if SAMPLE_GALLERY else ""
body = page_hero("Gallery", "Kitchens, bathrooms, living spaces and façades from Oliver Wright homes. Tap any image to view it larger.", ci, art="kitchen-skylight-garden.webp")
body += f"""<section class="sec"><div class="wrap">
<div class="filters" role="toolbar" aria-label="Filter gallery">{filt}</div>
<div class="gallery">{tiles}</div>{note}
</div></section>
<dialog class="lightbox" aria-label="Image viewer"><button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous image">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-n" aria-label="Next image">›</button></dialog>
<section class="sec alt follow"><div class="wrap center"><span class="kicker">Follow us on social</span><h2>More homes, every week</h2><p class="lead">See works in progress and finished homes on our social channels.</p>{social_links("social social-lg")}</div></section>
{cta_band("Love what you see?", "Let's talk about creating something just as beautiful for you.")}"""
gal_ld = {"@type": "ImageGallery", "name": "Oliver Wright gallery", "url": SITE["domain"] + "/gallery", "image": [SITE["domain"] + "/" + g[0] for g in GALLERY]}
page("gallery.html", "Gallery | Luxury Kitchens, Bathrooms & Homes | Oliver Wright",
     "Browse kitchens, bathrooms, bedrooms, façades and duplexes built by Oliver Wright across Sydney, the Central Coast, Newcastle, the Hunter and Wollongong.",
     body, active="gallery", schema=[gal_ld, crumb_ld(ci)], prio="0.8")

# ---------------------------------------------------------------- FAQ
all_faqs = ORIG_FAQS[:] + _old_home_faqs[2:]
for s in SVC_CONTENT.values(): all_faqs += s["faqs"]
all_faqs += [
 ("Are you licensed and insured?", "Yes. Oliver Wright holds an NSW contractor licence and carries the insurances required for residential building work, including Home Building Compensation Fund (HBCF) cover for eligible residential contracts over $20,000. Our licence number is shown in the footer of every page."),
 ("How much deposit do you require?", "Under the Home Building Act 1989 (NSW) the maximum deposit for residential building work is 10% of the contract price, and HBCF cover must be in place before any money is taken. We follow these rules on every residential contract."),
 ("What warranties apply to a new home?", "NSW statutory warranties apply to residential building work: 6 years for major defects and 2 years for other defects, from completion. These cannot be excluded by contract."),
]
seen = set(); faqs_u = []
for q, a in all_faqs:
    if q not in seen: seen.add(q); faqs_u.append((q, a))
ci = [("Home", "index.html"), ("FAQ", None)]
body = page_hero("Frequently asked questions", "Straight answers about building a custom home, duplex or development with Oliver Wright.", ci)
body += f"""<section class="sec"><div class="wrap" style="max-width:900px">{faq_html(faqs_u)}
<p class="form-note" style="margin-top:24px">This information is general in nature and is not legal or financial advice. Always obtain independent advice for your circumstances.</p></div></section>{cta_band("Still have questions?", "Talk to a senior member of our team. No sales script — just honest answers about your project.")}"""
page("faq.html", "Building FAQs: Custom Homes & Duplexes NSW | Oliver Wright",
     "Answers to common questions about custom homes, duplexes, approvals, costs, deposits, insurance and warranties when building in NSW.", body, active="faq", schema=[faq_ld(faqs_u), crumb_ld(ci)], prio="0.7")

# ---------------------------------------------------------------- CONTACT
ci = [("Home", "index.html"), ("Contact", None)]
body = f"""<section class="page-hero"><div class="hero-art"><img src="assets/gallery/kitchen-skylight-garden.webp" alt="" width="1600" height="1066"></div><div class="wrap">{crumbs(ci)}<h1>Contact Us</h1><p class="lead">Please fill up your enquiry, outlining what you would like us to assist you with and the project address. If you have any relevant documents, please attach them to your email. Send your enquiry now and our team will respond within 24 hours.</p></div></section>
<section class="sec"><div class="wrap split" style="align-items:start">
<div>{lead_form("enquiry", "Project enquiry")}</div>
<div><h2>Talk to us directly</h2>
<p><b>Phone</b><br><a href="tel:{SITE['tel']}">{SITE['phone']}</a></p>
<p><b>Mobile</b><br><a href="tel:{SITE['mtel']}">{SITE['mobile']}</a></p>
<p><b>WhatsApp</b><br><a href="{SITE['whatsapp']}" target="_blank" rel="noopener">Message us on WhatsApp ({SITE['mobile']})</a></p>
<p><b>Email</b><br><a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
<p><b>Hours</b><br>{SITE['hours']}</p>
<p><b>Service areas</b><br><a href="builder-sydney.html">Sydney</a> · <a href="builder-central-coast.html">Central Coast</a> · <a href="builder-newcastle.html">Newcastle</a> · <a href="builder-hunter-valley.html">Hunter Valley</a> · <a href="builder-wollongong.html">Wollongong</a></p>
<p><b>Follow our projects</b></p>{social_links()}
<div class="callout"><p><b>What happens next?</b></p><ul class="ticks" style="margin:8px 0 0"><li>We call you to understand your goals</li><li>We review your site and planning controls</li><li>We meet to discuss options, budget and timing</li><li>You receive a clear proposal — no obligation</li></ul></div>
</div></div></section>"""
page("contact.html", "Contact Oliver Wright | Book a Free Building Consultation",
     "Book a free, no-obligation consultation for your custom home, duplex or development. Call 02 9055 9563 or send us your project details.",
     body, active="contact", schema=[crumb_ld(ci), {"@type": "ContactPage", "url": SITE["domain"] + "/contact"}], prio="0.9")

body = f"""<section class="page-hero"><div class="hero-art"><img src="assets/gallery/kitchen-skylight-garden.webp" alt="" width="1600" height="1066"></div><div class="wrap"><h1>Thank you — we've received your enquiry</h1><p class="lead">A senior member of our team will contact you within 24 hours. If your project is urgent, call us on <a href="tel:{SITE['tel']}">{SITE['phone']}</a>.</p>
<div class="btns"><a class="btn btn-gold" href="gallery.html">View our gallery</a><a class="btn btn-line" href="blog.html">Read our building guides</a></div></div></section>"""
page("thank-you.html", "Thank You | Oliver Wright", "Thank you for your enquiry.", body, noindex=True)

body = f"""<section class="page-hero"><div class="hero-art"><img src="assets/gallery/kitchen-skylight-garden.webp" alt="" width="1600" height="1066"></div><div class="wrap"><h1>Page not found</h1><p class="lead">The page you're looking for has moved or no longer exists.</p>
<div class="btns"><a class="btn btn-gold" href="index.html">Go to the home page</a><a class="btn btn-line" href="contact.html">Contact us</a></div></div></section>"""
page("404.html", "Page Not Found | Oliver Wright", "Page not found.", body, noindex=True)

# ---------------------------------------------------------------- LEGAL
def legal_page(fn, h1, updated, intro, sections, title, desc):
    ci = [("Home", "index.html"), (h1, None)]
    toc = "".join(f'<li><a href="#s{i}">{t}</a></li>' for i, (t, _) in enumerate(sections, 1))
    secs = "".join(f'<h2 id="s{i}">{i}. {t}</h2>{body}' for i, (t, body) in enumerate(sections, 1))
    html_ = f"""<section class="sec legal-doc"><div class="wrap prose">
<h1>{h1}</h1><p class="meta">Last updated: {updated}</p>{intro}
<nav class="toc" aria-label="Contents"><ol>{toc}</ol></nav>{secs}
<p class="meta" style="margin-top:2em">{SITE['legal']} · NSW Contractor Licence No. {SITE['licence']} · ABN {SITE['abn']} · {SITE['email']} · {SITE['phone']}</p>
</div></section>"""
    page(fn, title, desc, html_, schema=[crumb_ld(ci)], prio="0.2")

A = f'<a href="mailto:{SITE["admin"]}">{SITE["admin"]}</a>'
ul = lambda items: "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
TERMS = [
 ("Website Purpose", "<p>This website is provided for general information and marketing purposes only.</p><p>All content, including but not limited to text, imagery, graphics, project descriptions, case studies, brand stories, biographies, personas, and illustrative examples, is presented to communicate the nature, style, expertise, and positioning of our business.</p><p>Nothing on this website constitutes professional advice, legal advice, financial advice, engineering advice, or a binding offer of services.</p>"),
 ("Marketing &amp; Illustrative Content Disclaimer", "<p>You acknowledge and agree that:</p>" + ul([
   "Certain stories, scenarios, client journeys, personas, and illustrative examples published on this website may be adapted, anonymised, or created for marketing purposes, and will be identified as illustrative where they do not describe a real project or client.",
   "Some images, renders, descriptions, or project representations may be conceptual or used to demonstrate capability, style, or vision.",
   "Personas and example client journeys are used to illustrate typical project pathways and are not necessarily real individuals.",
   "Past performance examples are provided for illustration only and do not guarantee future outcomes.",
   "Market commentary, projections, or investment-related content is general in nature and should not be relied upon as financial advice."]) + "<p>Client testimonials and reviews published on this website are genuine.</p>"),
 ("No Reliance", "<p>All information on this website is provided “as is” and for marketing communication purposes only.</p><p>You must not rely on any content on this website as:</p>" + ul(["Investment advice", "Financial advice", "Legal advice", "Engineering advice", "Building or certification advice", "Environmental advice", "Development feasibility advice"]) + "<p>Before making any development, construction, or investment decision, you must seek independent professional advice tailored to your specific circumstances.</p>"),
 ("Accuracy of Information", "<p>While we strive to ensure the information on this website is accurate and current, we:</p>" + ul(["Do not guarantee completeness or accuracy", "Reserve the right to modify content at any time without notice", "Are not liable for any loss arising from reliance on website content, to the extent permitted by law"]) + "<p>Project details, specifications, timelines, and capabilities may change over time.</p>"),
 ("Intellectual Property", "<p>All content on this website, including:</p>" + ul(["Text", "Brand materials", "Logos", "Designs", "Graphics", "Photography", "Videos", "Layouts", "Marketing copy"]) + "<p>is owned by or licensed to us and is protected under Australian intellectual property laws.</p><p>You must not reproduce, distribute, copy, modify, or use any content without prior written consent.</p>"),
 ("Acceptable Use", "<p>You agree not to:</p>" + ul(["Use the website for unlawful purposes", "Attempt to gain unauthorised access to systems or data", "Distribute malicious software", "Copy or scrape content without permission", "Misrepresent your identity"]) + "<p>We reserve the right to restrict or terminate access if these Terms are breached.</p>"),
 ("Limitation of Liability", "<p>To the maximum extent permitted under Australian law:</p>" + ul(["We are not liable for any direct, indirect, incidental, consequential, or financial loss arising from use of this website.", "We are not responsible for business losses, loss of profits, loss of opportunity, or investment decisions made based on website content.", "We are not responsible for technical interruptions, viruses, or website downtime."]) + "<p>Nothing in these Terms excludes liability where such exclusion is unlawful under Australian Consumer Law.</p>"),
 ("No Offer of Services", "<p>Publication of information on this website does not constitute:</p>" + ul(["An offer to enter into a contract", "A binding proposal", "A formal quotation"]) + "<p>Any services must be confirmed in writing through a signed agreement. Residential building work is carried out under a written contract that complies with the <i>Home Building Act 1989</i> (NSW).</p>"),
 ("Amendments", "<p>We reserve the right to amend these Terms at any time. Updated versions will be published on this page.</p><p>Continued use of the website constitutes acceptance of any amendments.</p>"),
 ("Governing Law", "<p>These Terms are governed by the laws of New South Wales, Australia.</p><p>Any disputes arising from the use of this website shall be subject to the jurisdiction of the courts of New South Wales.</p>"),
]
legal_page("terms.html", "Terms &amp; Conditions", "15 December 2026",
  f"<p>These Terms &amp; Conditions (“Terms”) apply to this website and any associated pages operated by {SITE['legal']} (“Oliver Wright”, “we”, “us”, “our”).</p><p>By accessing or using this website, you agree to be bound by these Terms. If you do not agree, you must cease using this website immediately.</p>",
  TERMS, "Terms & Conditions | Oliver Wright", "Terms and conditions for using the Oliver Wright website.")

PRIV = [
 ("Who We Are", f"<p>{SITE['legal']} (“Oliver Wright”, “we”, “us”, “our”) is a development and construction company based in New South Wales, Australia.</p><p>Website: www.oliverwright.com.au<br>Email: {A}</p><p>We value and respect the privacy of the people we deal with. We are committed to protecting your personal information and complying with the <i>Privacy Act 1988</i> (Cth), the Australian Privacy Principles (APPs), and other applicable privacy laws and regulations.</p><p>This Privacy Policy explains how we collect, hold, use and disclose your personal information, and how we maintain its quality and security.</p>"),
 ("What Is Personal Information?", "<p>“Personal information” means information or an opinion about an identified individual, or an individual who is reasonably identifiable, whether true or not and whether recorded in material form or not.</p><p>This may include information that identifies you directly (such as your name) or indirectly.</p>"),
 ("What Personal Information We Collect", "<p>The personal information we collect depends on your interaction with us and may include:</p>" + ul(["Full name", "Email address", "Phone number", "Residential or mailing address", "Company name and role", "Date of birth (where required)", "Project or enquiry information, including the site address, budget and timing", "Employment or contractor application details", "Any other information you voluntarily provide"]) + "<p>When you use our website, we may also collect technical information such as your IP address, browser and device type, pages visited, and how you arrived at our website (including advertising campaign details).</p>"),
 ("Sensitive Information", "<p>In limited circumstances, we may collect sensitive information where required for compliance, licensing, safety, or legal obligations.</p><p>Sensitive information may include:</p>" + ul(["Health and safety details", "Criminal history (where required for licensing compliance)", "Professional memberships"]) + "<p>We will only collect sensitive information:</p>" + ul(["With your consent", "Where required or authorised by law", "Where necessary to prevent a serious threat to life or safety"]) + "<p>We take appropriate steps to protect sensitive information.</p>"),
 ("Providing Information Is Optional", "<p>You are not required to provide personal information. However, if you choose not to provide certain information, we may be unable to:</p>" + ul(["Respond to your enquiry", "Provide requested services", "Enter into agreements", "Process employment or contractor applications"]) + "<p>Where practical, you may interact with us anonymously or using a pseudonym.</p>"),
 ("How We Collect Personal Information", "<p>We collect personal information directly from you when you:</p>" + ul(["Contact us by phone, email, or in person", "Submit an enquiry through www.oliverwright.com.au", "Use the AI chat assistant or WhatsApp link on our website (chat messages are processed by our AI provider to generate replies, so please don’t share sensitive information in the chat)", "Subscribe to updates or communications", "Attend meetings or company events", "Apply for employment or contractor opportunities", "Engage our services"]) + "<p>We may also collect limited information automatically via website analytics and cookies.</p>"),
 ("How We Use Your Personal Information", "<p>We use personal information to:</p>" + ul(["Respond to enquiries", "Provide development and construction services", "Prepare proposals and contracts", "Manage projects and client relationships", "Improve our services", "Conduct internal administration", "Send marketing communications (where consent is provided)", "Assess employment or contractor applications"]) + "<p>We do not sell personal information.</p>"),
 ("Direct Marketing", "<p>We may send marketing communications relating to:</p>" + ul(["Our services", "Development opportunities", "Company updates", "Industry insights"]) + f"<p>Communications may be sent via email or other electronic methods in accordance with the <i>Spam Act 2003</i> (Cth).</p><p>You may opt out at any time by:</p>" + ul(["Clicking the unsubscribe link, or", f"Contacting us at {A}"])),
 ("Cookies &amp; Online Activity", "<p>Our website may use cookies to improve user experience and monitor website performance, including analytics and advertising tools provided by third parties such as Google and Meta. Our home page also displays our latest Instagram posts using a feed service (Behold); when that section loads, your browser connects to Behold and Instagram (Meta), which may set their own cookies and collect technical information under their privacy policies.</p><p>Cookies may:</p>" + ul(["Store user preferences", "Assist with analytics", "Improve site functionality"]) + "<p>You can disable cookies via your browser settings, though this may affect website performance.</p>"),
 ("Third-Party Websites &amp; Embedded Content", "<p>Our website may contain links to third-party websites or embedded content, including social media.</p><p>We are not responsible for the privacy practices of third-party websites and encourage you to review their privacy policies.</p>"),
 ("Data Retention", "<p>We retain personal information:</p>" + ul(["For as long as necessary to fulfil the purposes outlined in this Policy", "As required under Australian law", "For legitimate business and compliance purposes"]) + "<p>You may request access to or deletion of your personal information, subject to legal obligations.</p>"),
 ("Disclosure of Personal Information", "<p>We may disclose personal information to:</p>" + ul(["Professional advisors (lawyers, accountants, consultants)", "Contractors and subcontractors", "Insurers, including for Home Building Compensation Fund cover", "IT service providers and hosting platforms", "Our AI chat provider (Anthropic), which processes chat messages to generate replies", "Government or regulatory authorities (where required by law)"]) + "<p>Some of these providers, such as our website hosting, form, analytics and AI chat providers, may store or process information outside Australia, including in the United States. Where this occurs, we take reasonable steps to ensure the information is handled in accordance with the Australian Privacy Principles.</p><p>All third parties are expected to handle personal information in accordance with privacy laws.</p>"),
 ("Data Security", "<p>We take reasonable steps to protect personal information from:</p>" + ul(["Misuse", "Interference", "Loss", "Unauthorised access", "Modification or disclosure"]) + "<p>However, no data transmission over the internet can be guaranteed as completely secure.</p>"),
 ("Access &amp; Correction", "<p>You have the right to:</p>" + ul(["Request access to personal information we hold about you", "Request correction of inaccurate or outdated information"]) + f"<p>Requests should be sent to:<br>Email: {A}</p><p>We may require proof of identity before processing your request.</p>"),
 ("Complaints", f"<p>If you believe we have breached the Australian Privacy Principles, you may contact us at:<br>Email: {A}</p><p>We aim to respond within 30 days.</p><p>If you are not satisfied with our response, you may contact the Office of the Australian Information Commissioner (OAIC) at www.oaic.gov.au.</p>"),
 ("Changes to This Policy", "<p>We may update this Privacy Policy from time to time. The updated version will be published on www.oliverwright.com.au.</p><p>Continued use of the website constitutes acceptance of any updates.</p>"),
]
legal_page("privacy-policy.html", "Privacy Policy", "15 December 2026", "", PRIV,
  "Privacy Policy | Oliver Wright", "How Oliver Wright collects, uses and protects your personal information.")

# ---------------------------------------------------------------- BLOG
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts.py"), encoding="utf-8").read())

def post_page(p):
    ci = [("Home", "index.html"), ("Insights", "blog.html"), (p["short"], None)]
    d = datetime.date.fromisoformat(p["date"])
    body = f"""<section class="page-hero"><div class="hero-art"><img src="assets/gallery/{p.get('art','kitchen-skylight-garden.webp')}" alt="" width="1600" height="1066"></div><div class="wrap">{crumbs(ci)}<h1>{p['h1']}</h1><p class="lead">{p['lead']}</p><p class="meta">By Oliver Wright · {d.strftime('%d %B %Y')} · {p['mins']} min read</p></div></section>
<article class="sec"><div class="wrap prose">{p['body']}
<div class="callout"><p><b>Planning a project?</b> {p['cta']} <a href="contact.html">Book a free consultation</a> or call <a href="tel:{SITE['tel']}">{SITE['phone']}</a>.</p></div>
<p class="disclaimer">This article is general information only and is not legal, financial or planning advice. Rules change and every site is different — confirm requirements with your council, certifier and independent advisers before making decisions.</p>
</div></article>
<section class="sec alt"><div class="wrap"><span class="kicker">Related services</span><h2>How we can help</h2><div class="grid g3" style="margin-top:30px">{''.join(f'<a class="card" href="{s}.html">{ICON[SVC_ICON[s]]}<h3>{dict((x[0],x[1]) for x in SERVICES)[s]}</h3><span class="more">Learn more</span></a>' for s in p['related'])}</div></div></section>
{cta_band()}"""
    ld = {"@type": "BlogPosting", "headline": p["h1"], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
          "author": {"@type": "Organization", "name": "Oliver Wright", "url": SITE["domain"]}, "publisher": {"@id": ORG["@id"]},
          "mainEntityOfPage": SITE["domain"] + "/" + p["slug"], "image": SITE["domain"] + "/assets/img/og-default.png"}
    page(p["slug"] + ".html", p["title"], p["desc"], body, active="blog", schema=[ld, crumb_ld(ci)], prio="0.6", og_type="article")

for p in POSTS: post_page(p)
ci = [("Home", "index.html"), ("Insights", None)]
cards = "".join(f'<a class="card post-card" href="{p["slug"]}.html"><p class="date">{datetime.date.fromisoformat(p["date"]).strftime("%d %B %Y")} · {p["mins"]} min read</p><h3>{p["h1"]}</h3><p>{p["desc"]}</p><span class="more">Read article</span></a>' for p in sorted(POSTS, key=lambda x: x["date"], reverse=True))
body = page_hero("Insights &amp; building guides", "Practical, plain-English guides to building custom homes, duplexes and developments in NSW.", ci)
body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>{cta_band()}'
page("blog.html", "Building Guides & Insights NSW | Oliver Wright Blog",
     "Plain-English guides on building custom homes, duplexes and developments in NSW — approvals, costs, contracts and design.", body, active="blog",
     schema=[crumb_ld(ci), {"@type": "Blog", "name": "Oliver Wright Insights", "url": SITE["domain"] + "/blog"}], prio="0.8")

# ---------------------------------------------------------------- SEO files
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, prio in PAGES:
    sm.append(f"<url><loc>{SITE['domain']}/{path}</loc><lastmod>{TODAY.isoformat()}</lastmod><priority>{prio}</priority></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm))
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thank-you\n\nSitemap: {SITE['domain']}/sitemap.xml\n")
write("site.webmanifest", json.dumps({"name": "Oliver Wright", "short_name": "Oliver Wright", "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#0f0e0d", "background_color": "#0f0e0d", "display": "standalone"}, indent=1))
# Old Squarespace URLs -> new pages (301s keep your existing Google rankings)
write("_redirects", ("" if SHOW_PROJECTS else "/projects            /gallery                 302\n/projects.html       /gallery                 302\n/project-gorokan-duplex       /gallery        302\n/project-gorokan-duplex.html  /gallery        302\n") + """/home                /                        301
/about-6-1           /about#biography         301
/who-we-are          /about                   301
/our-team            /executive-team          301
/about-charbel-hawi        /executive-team#charbel-hawi       301
/about-charbel-hawi-1      /executive-team#dominique-hawi     301
/about-charbel-hawi-1-1    /executive-team#antonio-elhawy     301
/about-john-ricci          /executive-team#john-ricci         301
/about-adam-sandler        /executive-team#adam-sandler       301
/about-jolene-bailey       /executive-team#jolene-bailey      301
/about-neil-mcdonald       /executive-team#neil-mcdonald      301
/about-jessica-henderson   /executive-team#jessica-henderson  301
/faqs-3                    /faq                               301
/services-1          /services                301
/portfolio-2         /gallery                 301
/portfolio           /gallery                 301
/terms-conditions    /terms                   301
/cart                /                        301
/blog/*              /blog                    301
""")
write("netlify.toml", """[build]
  publish = "."

[functions]
  directory = "netlify/functions"
  node_bundler = "esbuild"

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    X-Frame-Options = "SAMEORIGIN"
    Permissions-Policy = "camera=(), microphone=(), geolocation=()"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
""")
# ---------------------------------------------------------------- AI CHAT KNOWLEDGE (used by netlify/functions/chat.mjs)
import re as _re
def _t(x): return _re.sub(r"\s+", " ", html.unescape(_re.sub(r"<[^>]+>", "", x))).strip()
K = []
K.append(f"""COMPANY: Oliver Wright — brand of {SITE['legal']}. NSW Contractor Licence No. 490634C. ABN 63 609 503 120.
Office phone {SITE['phone']}. Mobile/WhatsApp {SITE['mobile']}. Email {SITE['email']} (privacy: {SITE['admin']}). Hours {SITE['hours']}. Website www.oliverwright.com.au.
Tagline: Built for Legacy. Designed for Lifestyle. Luxury homes, duplexes, and multi-unit residences delivered with precision, polish, and purpose.
Service areas: Sydney, Central Coast, Newcastle & Lake Macquarie (incl. Port Stephens), Hunter Valley, Wollongong & the Illawarra (incl. Shellharbour, Kiama). Select projects elsewhere in NSW considered.
Free, no-obligation first consultation. Team responds to enquiries within 24 hours.""")
K.append("PROCESS: " + " | ".join(f"{i+1}. {t}: {d}" for i,(t,d) in enumerate(PROCESS)))
for slug, name, tag, blurb in SERVICES:
    c = SVC_CONTENT[slug]
    K.append(f"SERVICE — {name} ({tag}) page: {slug}.html\n" + " ".join(_t(p) for p in c["intro"]) + "\nIncludes: " + "; ".join(_t(i) for i in c["incl"]) + "\nWho for: " + _t(c["who"]))
for slug, area in AREAS:
    c = LOC[slug]; K.append(f"AREA — {area} (page {slug}.html): " + " ".join(_t(p) for p in c["p"]) + " Suburbs: " + ", ".join(c["suburbs"]))
K.append("FAQS:\n" + "\n".join(f"Q: {_t(q)}\nA: {_t(a_)}" for q, a_ in faqs_u))
K.append("TEAM (page executive-team.html):\n" + "\n".join(f"- {_t(n)}, {_t(r)}: {_t(b[0])}" for n, r, b in TEAM))
K.append("BRAND STORY: The Oliver Wright name honours Oliver Ernest Wright (1901–1975), engineer and builder from 20th-century New York; born Ealing, London; founded his practice in 1926; motto 'Do it right, or don't do it at all.' His son brought the family legacy to Australia. The brand is 'Oliver Wright'.")
K.append("PROJECT: Custom duplex, Gorokan (Central Coast): two custom-built 3 bed / 2 bath / 1 car homes, Torrens title (2 lots), 550 m²+ land, entry ceilings over 3 m, 2.7 m living ceilings, stone kitchens, walk-in robe, garages with mezzanine potential. OC issued. (Do not discuss sale prices or rental figures — refer to the team.)")
K.append("NSW BUILDING RULES (general info, not legal advice): max deposit 10% of contract price for residential work; HBCF (home building compensation) insurance required for residential work over $20,000 before taking money; statutory warranties 6 years major defects / 2 years other defects; written contract required over $20,000 with cooling-off period. Dual occupancy permitted in R2 zones across NSW since July 2024; in nominated low & mid-rise housing areas the state standard is 450 m² minimum lot and 12 m width (FSR 0.65:1); elsewhere council LEP minimums apply. Approval via DA (council) or CDC (Low Rise Housing Diversity Code).")
K.append("WEBSITE PAGES: services.html, custom-home-builder.html, duplex-builder.html, multi-unit-developments.html, project-management.html, construction-management.html, design-management.html, development-services.html, gallery.html, about.html, executive-team.html, faq.html, contact.html, blog.html, can-i-build-a-duplex-on-my-block-nsw.html, custom-home-vs-project-home.html, nsw-building-contract-deposit-insurance-warranties.html")
os.makedirs(os.path.join(OUT, "netlify", "functions"), exist_ok=True)
write("netlify/functions/knowledge.mjs", "export default " + json.dumps("\n\n".join(K), ensure_ascii=False) + ";\n")
print("built", len(PAGES), "indexable pages")
