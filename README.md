# Oliver Wright website — launch & growth guide

## What's in this folder
A complete static website (22 indexable pages) ready to host: home, 7 service pages, 2 area pages (Sydney, Central Coast), projects + Gorokan case study, about, FAQ, contact/quote, blog + 3 articles, privacy policy, website terms, thank-you and 404 pages. Also: `sitemap.xml`, `robots.txt`, `_redirects` (301s from your old Squarespace URLs), `netlify.toml`, schema markup (LocalBusiness/GeneralContractor, Service, FAQ, Breadcrumb, BlogPosting) on every page.

Source files to regenerate the site: `build.py` (pages + text) and `posts.py` (blog posts). Run `python3 build.py`.

## BEFORE LAUNCH — must do (legal & accuracy)
1. **Licence 490634C and ABN 63 609 503 120** — now shown in the footer, privacy policy and terms. Confirm both belong to the same legal entity named on your contracts (or edit `SITE` in build.py). NSW law requires your contractor licence number on advertising, including your website.
2. **Registered company name** — set to "Golden Sons Pty Ltd trading as Oliver Wright". Check the exact spelling on ASIC Connect and that licence 490634C is held by Golden Sons Pty Ltd.
3. **Team** — confirm names, spelling (Antonio Elhawy vs Elhawi) and roles on the About page. Only list real people.
4. **Service areas** — the site covers Sydney, Central Coast, Newcastle (incl. Lake Macquarie & Port Stephens), Hunter Valley and Wollongong (incl. Shellharbour & Kiama). Check the suburb lists on each area page.
5. **Gorokan case study** — confirm you're happy to publish it (no price or street address is shown).
6. **Real photos** — replace the illustrations in `assets/img/` with professional photos of your work (hero, projects, interiors). Use WebP, ~1600px wide, under 300 KB, with descriptive file names (e.g. `gorokan-duplex-street-view.webp`) and alt text.
7. **Social media** — in `_source/build.py`, paste your Facebook, LinkedIn, TikTok, YouTube, Pinterest and Houzz profile URLs into `SOCIAL` and rebuild. Only networks with a URL are shown.
8. **Gallery** — add photos to `assets/gallery/`, list them in `GALLERY` in build.py, set `SAMPLE_GALLERY = False` and rebuild.
9. **Oliver Ernest Wright biography** — only publish the brand history if it is accurate. Presenting an inaccurate company history as fact could breach the Australian Consumer Law (misleading conduct).
10. **Reviews** — add genuine Google reviews/testimonials only. Never write or edit reviews yourself (ACCC rules).
11. Have your solicitor review the Privacy Policy and Website Terms.

## Hosting (recommended: Netlify — free tier is enough)
1. Create a Netlify account → "Add new site" → "Deploy manually" → drag this whole folder in.
2. Forms: Netlify detects the forms automatically. Site settings → Forms → Form notifications → add email notification to enquiries@oliverwright.com.au (and SMS/Slack if you want).
3. Domain: Domain settings → add `oliverwright.com.au` and `www.oliverwright.com.au` → follow the DNS instructions at your domain registrar. HTTPS is automatic.
4. Turn on "Pretty URLs" (Site configuration → Build & deploy → Post processing) so `/duplex-builder.html` serves as `/duplex-builder`.
5. Cancel Squarespace **only after** the new site is live and you've checked it. Keep your email (Google Workspace/Outlook) DNS records — don't delete MX records when changing DNS.

## Analytics & conversion tracking (do on launch day)
- Create Google Tag Manager → paste the snippet where `<!-- ANALYTICS -->` appears in each page's `<head>` (or add once in build.py `head()`).
- In GTM add GA4, Google Ads conversion and Meta Pixel tags. Triggers already exist in the site's dataLayer: `generate_lead` (form submitted), `phone_click`, `email_click`.
- Mark `generate_lead` and `phone_click` as conversions in GA4 and Google Ads.
- Every enquiry also captures UTM source, gclid/fbclid, landing page and referrer — you'll see in each lead email where it came from.
- Add a cookie/consent banner if you run Meta or Google remarketing ads.

## Enquiries, chat and WhatsApp (added 15 Dec 2026)
- **Where enquiries go:** in Netlify, open the site, go to **Forms**, then **Form notifications**, choose **Add notification**, then **Email notification**, and enter **accounts@oliverwright.com.au**. Leave the form selector on "Any form" so the quote forms AND the chat leads (`chat-lead`) all arrive there.
- **Chat assistant:** answers common questions from Oliver Wright's own content (services, areas, process, licence, deposits, warranties, approvals, finance, team). If it doesn't know, or the visitor wants a consultation, it collects name, phone, email and suburb (with privacy consent) and sends them, with the full chat transcript, to the `chat-lead` form. To change answers, edit the KB list at the top of `assets/js/chat.js`.
- **WhatsApp:** 0447 069 931 (wa.me/61447069931). Make sure WhatsApp or WhatsApp Business is installed on that number.
- **Phone links:** office 02 9055 9563 and mobile 0447 069 931 are tap-to-call on every page.

## AI chat assistant: setup (added 15 Dec 2026)
The chat uses Claude (Anthropic) through a small server function in `netlify/functions/chat.mjs`. It answers from the company knowledge in `netlify/functions/knowledge.mjs` (generated by build.py from the website content), says the office will follow up on anything complex, and collects name, phone, email and suburb. The visitor confirms privacy consent, then the lead and transcript go to the `chat-lead` form, which emails accounts@oliverwright.com.au.
If the AI isn't set up or is unavailable, the chat automatically falls back to the built-in answers in `assets/js/chat.js`.

One-time setup:
1. **Anthropic API key:** at console.anthropic.com, create an account for the business, add billing, **set a monthly spend limit**, then create an API key. Paste the key only into Netlify, never into chat or email.
2. **GitHub:** create an empty private repository (e.g. `charbel-rgb/oliverwright-website`). Claude pushes the site files to it.
3. **Netlify:** open the existing site, go to **Site configuration**, then **Build & deploy**, then **Link repository**, and choose that GitHub repository. Leave the publish directory as `.` and the build command empty. Then go to **Site configuration**, then **Environment variables**, and add `ANTHROPIC_API_KEY` with the key. Redeploy.
   - Drag-and-drop deploys do **not** run server functions, so the AI chat only works once the site deploys from GitHub. After that, every change Claude pushes goes live automatically, with no more zip files.
4. Test: open the chat on the live site, ask a question, then leave test details and check the email arrives at accounts@.
Optional: set `CHAT_MODEL` in Netlify to change the AI model (default `claude-haiku-5-5`, fast and low-cost).

## SEO launch checklist
- Google Search Console: verify domain → submit `https://www.oliverwright.com.au/sitemap.xml`.
- Bing Webmaster Tools: import from Search Console.
- **Google Business Profile** (biggest local win): service-area business, categories "Custom home builder" (primary), "Home builder", "Construction company", "General contractor". Add service areas, photos weekly, posts fortnightly, and ask every happy client for a review with a direct review link.
- Same name / phone / website on every listing (NAP consistency): Houzz, hipages, ArchiPro, Yellow Pages, True Local, Master Builders / HIA member directories, LinkedIn, Facebook.
- Fix: the old site's "CALL NOW" button dialled 9055 9563 without the 02 — the new site uses +61 2 9055 9563.

## Lead generation built in
- Quote form in the hero of the home page and on area pages (short), full qualifying form on Contact (budget, land status, timing, plans, source).
- Sticky "Call / Free consultation" bar on mobile; click-to-call everywhere.
- Thank-you page for conversion tracking; spam honeypot.

## Growth plan (next 90 days)
1. **Content**: 2 blog posts per month, each targeting one search question (see topic list below). Link each post to the relevant service page.
2. **Project case studies**: one page per completed project — photos, brief, specs, suburb. These rank for "[suburb] builder" searches and convert well.
3. **More location pages** once you have projects there (e.g. "Duplex builders Parramatta", "Custom homes Terrigal") — only for real service areas, with unique content.
4. **Lead magnet**: "Duplex Feasibility Checklist" PDF in exchange for an email; follow up with a 3-email sequence.
5. **Google Ads**: start with exact/phrase keywords ("custom home builder sydney", "duplex builders central coast", "knock down rebuild duplex") → send to the matching service page, not the home page.
6. **Instagram/Facebook**: weekly site progress reels; link to case studies; run lead ads to the contact page.
7. **Reviews**: aim for 20+ genuine Google reviews.

### Blog topic ideas
- How much does it cost to build a duplex in NSW? (cost guide — use your real numbers)
- Knockdown rebuild vs renovate: which makes more sense?
- Torrens vs strata title for duplexes
- CDC vs DA: which approval pathway is faster?
- Building on a sloping block: costs and design tips
- What's included in a luxury home build (and what isn't)
- How long does it take to build a custom home in Sydney?
- Building a duplex on the Central Coast: council rules and flood/bushfire overlays
- Questions to ask a builder before signing
- Designing a duplex that sells: features buyers pay more for
