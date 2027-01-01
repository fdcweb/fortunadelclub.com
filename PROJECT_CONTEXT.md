# FortunaDelClub — Project Context

**Status:** Authoritative project policy and technical context for contributors
**Maintained by:** FDC Web Manager and approved contributors
**Last updated:** 2027-01-01
**Repository:** https://github.com/fdcweb/fortunadelclub.com
**Live site:** https://fortunadelclub.com

This document is the operational source of truth for future work. Current policy and verified implementation are in the first sections; dated implementation history is retained at the end. A historical entry records what was reported at that time and does not, by itself, prove current status.

## 1. Positioning and compliance policy — do not weaken

FortunaDelClub (FDC) is an **independent lottery assistance and informational service** for Goa State Lottery and Kerala State Lottery.

- FDC is not a ticket seller, lottery operator, government authority, government agent, or official partner.
- FDC does not conduct draws, influence outcomes, predict results, or guarantee winnings or earnings.
- Do not imply government affiliation, privileged access, certainty of results, or influence over lottery outcomes.
- Describe services as **participation assistance**, **participation guidance**, **procedural support**, **draw schedule information**, and **result verification**.
- Use “Lottery Assistance Service” and “Participation Assistance” consistently in visitor-facing content. Keep announcements approachable and reserve technical scheme terminology for clearly labelled official references.
- Prefer neutral, factual language. Never describe FDC as a ticket seller, lottery agent, betting/gambling platform, or official partner. Do not use “book tickets,” “buy now,” “ticket selling,” “guaranteed winnings,” “win assured,” “best winning numbers,” “prediction,” “lucky numbers,” “jackpot tricks,” “fast winnings,” “easy money,” or “secured participation.”
- Participation is voluntary and at the participant’s discretion. Participants are responsible for following laws and regulations applicable in their own jurisdiction.
- Draws, schedules, results, prize declarations, and claim procedures are determined by the relevant state authorities. Advise readers to verify current information with official sources.
- Clearly distinguish FDC’s independent assistance from official lottery information. Never present FDC as an authority or imply that its information supersedes a government notification.

**Approved positioning statement**

> FortunaDelClub is an independent lottery assistance and informational service. We provide guidance on official draw schedules, prize structures, participation procedures, and result verification for Goa State Lottery and Kerala State Lottery.

**Approved transparency language**

- **Official authority:** Lottery draws are conducted exclusively by the Directorate of Goa State Lotteries and Kerala State Lottery Department. Official results, prize declarations, and draw schedules are governed by these government authorities.
- **Affiliation:** FortunaDelClub is not affiliated with Goa State Lotteries or Kerala State Lotteries. It is not a government agent, official partner, or lottery operator. Lottery operations are conducted by the government authorities.
- **Participant responsibility:** Participants are responsible for ensuring compliance with laws and regulations applicable in their own jurisdiction. Participation is voluntary and at personal discretion.
- Public lottery content must not publish agent commission or other commercial commission information. Show participant prize amounts only, and keep any internal reconciliation separate from visitor-facing pages, metadata, structured data, and `llms.txt`.

**Required publication checks**

Before any content or code change is approved for publication, verify that:

1. The disclaimer is present, accurate, and consistent with FDC’s independent status.
2. No ticket-selling language, winning/earning claims, predictions, or government-affiliation implications have been introduced.
3. Lottery facts and external references are checked against current official notifications or government sources; dates and statuses are not copied forward without rechecking.
4. WhatsApp and other calls to action use neutral language and the correct contact role.
5. Participants are reminded to confirm official information and follow applicable laws.
6. Canonical URLs, accessibility, structured data, and internal links remain accurate.
7. The change is documented here or in an approved history document, reviewed by the FDC Web Manager, and explicitly approved before deployment or publication. Do not push or deploy work without approval.
8. Every new public content page must include a contextual WhatsApp information CTA and, except for `404.html`, the static floating WhatsApp icon. Direct enquiries must use `919645049039`, relevant page-specific prefilled text, and existing GA4 tracking conventions. Community invitations are tracked separately.
9. For every new or revised page, review CTA placement at the hero/introduction, key information sections and closing point. Long or multi-draw pages require relevant sectional CTAs, not just a bottom or floating button.

For official lottery schedules, results, prize structures, and rules, use the relevant government source as the authority. Existing social, community, and service links are not official information sources. The older blanket wording “external links point to official government sources only” needs clarification before applying it to all outbound links; see **Open verification and policy questions**.

Current official reference URLs in the site include [Goa State Lotteries](https://statelotteries.goa.gov.in/) and [Kerala State Lotteries](https://statelottery.kerala.gov.in/). Recheck accessibility and the relevant official page before citing either.

Where relevant, major pages should provide contextual links to About, FAQs, Responsible Participation, Terms of Use, and Privacy Policy using descriptive anchor text (not “click here” or “learn more” without context). Page content should use a clear heading hierarchy, concise introductory hero, factual sections, related links or neutral calls to action, disclaimer, and shared footer.

## 2. Current business facts and contacts

| Role / detail | Current value |
|---|---|
| Business name | **FortunaDelClub** |
| Primary public contact | **+91 96450 49039** |
| FDC Operations | **+91 90610 39049** |
| Administrator | +91 98950 39039 |
| Email | fdc@fortunadelclub.com |
| Address | **FortunaDelClub, St. Inez, Panaji, Goa – 403001** |
| Operating since | **2017** |
| Participants assisted | **1,700+** |
| Preferred public communication channel | **WhatsApp** |

The primary public contact and Operations number have distinct roles and must not be interchanged. The administrator number remains publicly visible for transparency by owner preference, but no administrator contact button or new primary telephone call button should be introduced. WhatsApp remains the preferred public communication channel.

Use FortunaDelClub as the public business name. Do not introduce an unconfirmed registered company name, legal entity type or corporate suffix, or claim private limited company registration or other unsupported legal status. Use evergreen business experience wording based on 2017, such as “Serving since 2017.” Do not infer an establishment month or incorporation date.

The 1,700+ figure refers to participants assisted over the service history. It does not describe active members, daily customers, winners or ticket sales. Future participant-count changes require owner confirmation.

## 3. Website structure, URLs, and content organization

- The main site is a static HTML website at `https://fortunadelclub.com/`. Preserve existing page paths and canonical URLs; do not create alternate canonical forms without approval.
- There are **19 root-level HTML pages** (18 indexable pages and `404.html`) and **14 nested Kerala scheme-reference pages**. The 404 page is not an indexable sitemap URL. Four HTML fragments also live in `assets/includes/`.
- The current `sitemap.xml` contains **32 `<loc>` URLs**: the 18 existing pages and 14 nested Kerala reference pages. The 404 page is excluded.
- Current live checks return 301 redirects from `www` and HTTP root URLs to the apex HTTPS root. `/index.html` and `/goa-lottery` return 200 without redirecting; keep internal links and canonicals on the preferred root and `.html` URLs. Any Cloudflare redirect changes require separate approval.
- Content is organized by jurisdiction:
  - **Goa:** `goa-lottery.html`, `goa-weekly.html`, `goa-monthly.html`, and `goa-ticket-format.html`.
  - **Kerala:** `kerala-lottery.html`, `kerala-weekly.html`, `kerala-bumper.html`, `kerala-ticket-format.html`, and `kerala-gallery.html`; detailed weekly scheme references are under `kerala-weekly/`, and bumper references BR-107 through BR-113 are under `kerala-bumper/`.
- `kerala-weekly.html` and `kerala-bumper.html` are overview hubs linking to the 14 individual scheme references. No gallery-specific content or legacy gallery assets were migrated or edited in Task 07B; the existing main-site gallery received only the generated shared announcement-bar refresh.
  - Shared information and legal pages include the home page, draws, FAQ, about, contact, updates, privacy, terms, and responsible participation pages.
- Keep each page’s canonical URL self-consistent with its purpose and retain the established Goa/Kerala organization.
- A `meta keywords` tag is **not present** on the current HTML pages. Its removal is historical and must not be described as still-active metadata.

## 4. Verified technical implementation

### Styling, logo, and shared page elements

- `assets/style.css` is the shared stylesheet and the central place for common styling. The current theme is the **Coastal Elegant** palette: teal/blue primary colors with warm taupe accents and light backgrounds. Old brown/gold theme values in historical notes are not the current design specification.
- The shared stylesheet includes contrast improvements for buttons, navigation, footer branding, official references, FAQ links, and secondary labels, plus visible focus treatments for buttons and the hamburger. It retains the two-row tablet navigation, a 44px mobile hamburger target, responsive About-grid and contact wrapping, floating WhatsApp positioning, and targeted FAQ and footer clearance. Footer clearance for pages with the floating button uses CSS `:has()`; cross-browser support remains to be checked.
- The logo is implemented as `assets/logo.png` in the shared header and footer. The old “add logo” item is complete, not pending.
- Announcement bar, header, and footer source markup lives in `assets/includes/ann-bar.html`, `header.html`, and `footer.html`. `tools/render_shared_components.py` renders these fragments into the applicable static HTML pages between explicit FDC markers; generated markup is committed with each page. Run `python3 tools/render_shared_components.py` after changing a source, then run `python3 tools/render_shared_components.py --check` and review the generated changes. The script uses only the Python standard library, discovers site HTML pages, adjusts component-relative URLs for nested pages, validates the full set before staging writes, and fails on missing, duplicate, or malformed markers. It does not process disclaimers.
- The `404.html` page uses the shared header and footer and intentionally excludes the announcement bar; its generated source includes an explicit `FDC:ANN-BAR:EXCLUDED` marker. Do not remove that exclusion without approval.
- `assets/main.js` no longer fetches shared fragments. It initializes active navigation and retains mobile navigation, tab switching, and scroll effects. `assets/style.css` remains the central stylesheet; generated shared content is present in initial HTML and does not rely on hidden placeholders.

### Disclaimer and include tooling

- `assets/includes/disclaimer.html` exists as a standalone disclaimer fragment. It is not processed by `tools/render_shared_components.py`; current pages contain page-level disclaimer markup and must remain unchanged unless separately approved.
- `tools/inject_includes.py` is **not present**. `tools/render_shared_components.py` handles only the announcement bar, header, and footer. Do not claim that either tool injects disclaimers or modifies page-level disclaimer content.
- The existence of a reusable disclaimer fragment does not mean all pages use that file as a shared include. Review the rendered disclaimer on affected pages when editing it; do not introduce automated injection without an approved implementation task.

### SEO, GEO, and structured data

- Preserve unique titles and descriptions, accurate canonical URLs, crawl directives, and useful Open Graph/social metadata.
- Write clear, helpful, factual content for people first. Use natural descriptive headings and contextual internal links; do not keyword-stuff or make unsupported claims about ranking, AI visibility, or search features.
- Search metadata must accurately represent the page subject, public content, and visitor search intent. Evaluate optimization using actual post-deployment search queries, impressions, clicks, CTR, and average position. Character counts are useful editorial indicators, not mandatory ranking requirements. Preserve factual accuracy, established terminology, and FDC's independent-assistance positioning; never guarantee ranking, traffic, or CTR improvements. Keep confidential search and analytics performance data outside the public repository.
- Keep `llms.txt` concise, accurate, and aligned with current public pages. It is a discovery aid, not proof of search or AI visibility.
- Structured data currently includes `Organization`, `WebSite`, `FAQPage`, `BreadcrumbList`, `WebPage`, `AboutPage`, and `ContactPage`.
  - The shared footer defines the single `Organization` entity on each page with `@id` `https://fortunadelclub.com/#organization`; page-level publisher and contact references point to that identifier. Its two contact points distinguish the primary public contact from FDC Operations. The canonical footer `PostalAddress` contains St. Inez, Panaji, Goa, 403001 and India. Panaji is the approved spelling for both visible business content and structured data.
  - `WebSite` is defined on the homepage and uses the preferred root URL. The unsupported `SearchAction` was removed because no corresponding website-search function exists.
  - `FAQPage` is retained only on the dedicated FAQ page, where its questions and answers correspond to visible content. Duplicate homepage markup and unsupported page-level FAQ schemas on pages without visible FAQ content were removed.
  - `Event` and nested `Offer` data were removed from the BR-113 pages because FDC neither organizes official draws nor sells tickets, and the details are not fully reconciled. The updates page uses `WebPage` rather than `NewsArticle`.
  - `BreadcrumbList` is present on the 17 interior sitemap pages; the homepage and 404 page are outside that set. Publisher references, canonical URLs, page names, JSON syntax, and FAQ correspondence were locally checked for Task 05.
- Do not claim that structured data enables voice search, AI visibility, or rich-result eligibility.

### Analytics and webmaster tools

- GA4 initialization is implemented in `assets/ga4.js` with measurement ID `G-G79CKSSW2H`; the local HTML pages load this script.
- The click handler implements the event names `whatsapp_click`, `phone_click`, `email_click`, and `official_result_click`. This confirms source implementation only; it does **not** confirm events are being received or reported by GA4.
- The `official_result_click` handler recognizes HTTPS Kerala LOTIS result URLs on the exact `www.lotteryagent.kerala.gov.in` host under `/result/public`, as well as validated existing official-domain hostnames. Event parameters and WhatsApp tracking remain unchanged.
- GA4 Realtime/event receipt still requires verification in the GA4 property.
- Permanent WhatsApp rules: every public sitemap page, except `404.html`, must contain a page-specific static WhatsApp information CTA and the shared static floating information icon. Direct WhatsApp enquiries use only `919645049039` with a meaningful encoded message relevant to the page or draw. Community invitation links remain unchanged and are tracked separately.
- CTA placement must follow the visitor journey: place the opening enquiry after the introductory hero or opening content on search landing pages, next to relevant schedules, ticket, prize or assistance sections, and only where useful at the end of long pages. Multi-draw pages use draw-specific messages and compact secondary buttons outside scrollable tables. Do not add adjacent duplicate CTAs or use the floating icon as the only contextual enquiry option.
- The static CTA and floating component source and page-specific message map live in `assets/includes/whatsapp-page-cta.html`, `assets/includes/whatsapp-floating.html`, and `tools/render_shared_components.py`.
- The GA4 click handler detects direct `wa.me` links and `chat.whatsapp.com` community links from their validated hostnames. Direct enquiries emit `whatsapp_click`; community invitations emit `whatsapp_community_click`. Preserve `page_location`, `page_title`, `CTA_position`, `lottery_type`, and `draw_type`; where applicable, include `draw_code` and `enquiry_type`. A WhatsApp click records intent only; it does not confirm that a message was sent.
- Google Search Console access and the valid 18-URL sitemap have been verified. The current record does not conclusively establish the property’s ownership/verification state or whether the sitemap was submitted and accepted/processed; confirm these in GSC before marking complete. Do not reproduce the verification token in this document.
- Older notes alternately mark Bing sitemap submission complete and pending. No verification evidence is recorded here; Bing Webmaster Tools verification, site ownership, and sitemap submission/processing remain **unverified**.

## 5. Draw-content governance

- Treat official state lottery notifications as authoritative for draw dates, status, series, ticket counts, prize schedules, ticket prices, and claim procedures.
- Before updating a draw, verify the specific official notification, capture the source and publication date in the working record, and reconcile page copy, metadata, structured data, announcement bar, `draws.html`, `fdc-updates.html`, and `llms.txt` where applicable.
- Clearly distinguish “tickets open,” “upcoming,” and “concluded.” A scheduled date does not by itself prove a draw occurred; do not label it “held” without verification.
- Mark superseded draws concluded only after checking the relevant official information, except for the four historical draws covered by the specific owner-approved exception below. Retain historical scheme information when it remains useful, clearly labeled and appropriately qualified.
- FDC provides informational references and participation assistance; it does not conduct draws. The respective authorities declare results, and visitors should verify results and prizes with the relevant government authority. FDC makes no commitment to independently publish or maintain results or winning-number lists.
- **BR-107 through BR-110 — owner-confirmed exception:** on 31-Dec-2026 the FDC Web Manager confirmed completion and approved the generic public status “Draw Completed” for these four historical draws only. Independent government completion records for them were not established during the initial review. This exception establishes no actual completion dates, winning numbers, results or prize declarations, and does not apply to future draws or other historical draws. The official-source verification requirements for other lottery facts remain in effect. BR-107's 24-Jan-2026 date is scheduled in the Gazette's Annexure-I, not an independently verified actual completion date. The BR-108 through BR-110 Gazettes do not state a draw date or time.
- **BR-112 — Kerala Pooja Bumper 2026:** the [official Kerala LOTIS results listing](https://www.lotteryagent.kerala.gov.in/result/public/), checked 31-Dec-2026, includes the completed draw dated 28-Nov-2026. Its official Gazette notification, [G.O.(P) No.86/2026/TAXES](https://statelottery.kerala.gov.in/images/pdf/prize-structure/GO-BR-112.pdf), dated 19-Sep-2026, confirms the ₹300 ticket price, 45 lakh tickets across five series, and maximum totals of 342,940 prizes / ₹39,11,20,000 in participant prize amounts. The previously linked result endpoint itself was not independently verified because its TLS certificate had expired when checked; the Directorate's results listing was accessible.
- **BR-111 — Kerala Thiruvonam Bumper 2026:** the [official Kerala LOTIS results listing](https://www.lotteryagent.kerala.gov.in/result/public/), checked 31-Dec-2026, includes the completed draw dated 26-Sep-2026. The official, image-only Gazette notification [onam_bumper_structure.pdf](https://statelottery.kerala.gov.in/images/pdf/prize-structure/onam_bumper_structure.pdf), G.O.(P) No.65/2026/TAXES dated 7-Jul-2026, was visually reviewed on 4-Dec-2026. It confirms a ₹500 ticket, 90 lakh tickets across 10 series, and up to 5,34,670 prizes totaling ₹125,54,00,000.
- **BR-113 — Kerala Christmas New Year Bumper 2026-27:** the upcoming draw remains classified as such. The FDC Web Manager supplied a photograph of Annexure-I, Order No. **SLTY/3506/2026-S1**, dated 30-Oct-2026. The owner confirmed the draw date (1-Feb-2027), time (2:00 PM IST), and venue (Gorky Bhavan, Thiruvananthapuram); do not attribute those details to the Gazette. The published Gazette notification, G.O.(P) No. **110/2026/TAXES**, S.R.O. No. **929/2026**, [is available here](https://egazette.servantsofknowledge.in/details/in.gazette.keralacompose.2026-11-06.extraordinary-52204/). It confirms the ₹450 ticket price, 12 series (CA, CB, CC, CD, CE, CF, CG, CH, CJ, CK, CL, CM), 1,08,00,000 tickets printed, and prize schedule; it states Thiruvananthapuram as the draw location and that the Director will specify and announce the time. The notification does not specify the exact draw date, time, or Gorky Bhavan venue. The schedule totals a maximum of **7,66,992 prizes and ₹124,01,16,000** in participant prize amounts. Category V is drawn once; up to 108 matching prizes may apply, not 108 draws. Categories V–X are qualified as “up to.” The printed quantity is not a sales count, and actual prize awards remain subject to official results. These references were checked on 6-Dec-2026.
- **Kerala weekly schemes:** the Directorate's [current prize-structure page](https://statelottery.kerala.gov.in/index.php/prize-structure), checked 4-Dec-2026, links the seven 10-Nov-2025 Gazette notifications. Each specifies ₹50 tickets, 12 series, and 1,08,00,000 tickets printed. The row counts and participant prize totals below include the maximum “up to” last-four-digit categories. FDC's operational understanding is that regular weekly tickets are generally printed and sold in full quantities; this is not a guarantee and is not independently established by the published print totals.

  | Draw | Notification | Maximum prize count | Participant prize amount (₹) |
  |---|---|---:|---:|
  | Bhagyathara | G.O.(P) 192/2025, S.R.O. 1297/2025 | 3,93,134 | 23,30,11,000 |
  | SthreeSakthi | G.O.(P) 187/2025, S.R.O. 1292/2025 | 3,95,294 | 23,27,95,000 |
  | Dhanalekshmi | G.O.(P) 191/2025, S.R.O. 1296/2025 | 3,88,814 | 23,27,95,000 |
  | Karunya Plus | G.O.(P) 189/2025, S.R.O. 1294/2025 | 3,95,294 | 23,21,47,000 |
  | Suvarna Keralam | G.O.(P) 186/2025, S.R.O. 1291/2025 | 3,90,974 | 23,25,79,000 |
  | Karunya | G.O.(P) 190/2025, S.R.O. 1295/2025 | 3,90,974 | 23,25,79,000 |
  | Samrudhi | G.O.(P) 188/2025, S.R.O. 1293/2025 | 3,97,454 | 23,27,27,000 |

- **Goa Rajshree 10:** the official [6-Mar-2026 weekly scheme Gazette](https://statelotteries.goa.gov.in/wp-content/uploads/2026/03/Rajshree-50-weekly-Rajshree-10-Evening-weekly-Rajshree-Night-weekly-w.e.f.-30.03.26-onwards.pdf) confirms the 5:40 PM day-specific Rajshree 10 Evening weekly schemes, ₹10 price, XY-ABCD format (series 00-99, number 0000-9999), and prize total of 35,500 / ₹48,50,000. The notification lists 10,00,000 tickets, while its printing clause says quantity is conveyed according to market condition; do not treat the number as proof of actual tickets issued or sold. FDC operational information is that retailers may return unsold tickets and that some schemes may provide redraws or a first-prize allocation under specific rules; verify each procedure in the applicable notification.
- **Rajshree 10 Evening daily versus weekly terminology:** verified on 1-Jan-2027 against the 6-Mar-2026 Goa Gazette. The seven individually named schemes — SOM, MANGAL, BUDH, GURU, SHUKRA, SHANI and RAVI — recur weekly. Together they provide one scheduled draw each day at 5:40 PM IST. An individual named scheme must not be described as occurring every day. The scheme uses a ₹10 ticket and XY-ABCD format (series 00-99, number 0000-9999). The approved prize table totals 35,500 prizes and ₹48,50,000.
- **Goa Rajshree 300:** the official [8-Jan-2026 monthly scheme Gazette](https://statelotteries.goa.gov.in/wp-content/uploads/2026/01/RAJSHREE-300-MONTHLY-LOTTERY-RAJSHREE-BAISAKHI-GUDIPADWA-SPECIAL-LOTTERY.pdf), notification 1/174/2020-21/DSSL/VOL.II/30439, confirms ₹300 price, third-Tuesday monthly schedule at 6:30 PM, series A and B, numbers 200000-399999, 4,00,000 tickets printed, and 34,482 prizes totaling ₹3,92,11,111. The official Goa results page also lists other monthly products; the Rajshree 300 guide must not imply it is the only one.
- Official source review date for Task 06: **4-Dec-2026**. Scheme notifications verify only the terms and dates they state; recheck current official schedules before future publication.
- BR-110 through BR-107 Gazette scheme schedules remain available in individual reference pages, subject to the owner-confirmed status exception and date qualifications above.

## 6. Audit observations and Task 03 local validation

The following preserves the pre-change audit findings and distinguishes the Task 03 implementation from remaining work:

- **Before Task 03:** the announcement bar, header, and footer were loaded by runtime JavaScript, and each page made three fragment requests with randomized query parameters. The local baseline recorded the hero at the top of the document before insertion, then at 192 px (320 CSS px), 172.4 px (375/390), 133.2 px (1024), and 107.6 px (1280). The baseline LCP range was 248–540 ms. Its CLS signal was not reliable: 29 of 30 runs had no qualifying no-input entries, one measured 0.0382, and most observed shifts were marked `hadRecentInput`.
- **Task 03 local result:** the shared markup is now in the initial HTML, the runtime fragment loader and randomized requests were removed, and the 404 announcement exclusion is preserved. In 30 cold/warm runs across the homepage, Kerala bumper, and Goa lottery pages at 320, 375, 390, 1024, and 1280 CSS px, the hero had the same position at DOMContentLoaded and after fonts settled (192, 172.4, 172.4, 133.2, and 107.6 px respectively). No layout-shift entries were observed; standard no-input session CLS was 0 in all runs. There were no shared-fragment requests or JavaScript console errors. Lab LCP ranged 96–280 ms. All 19 pages retained unique HTML IDs; their JSON-LD blocks parsed, and each generated page gained only the one footer Organization block that was previously loaded at runtime. Existing page-level Organization references and schemas were unchanged. These are local laboratory results only; they do not prove field Core Web Vitals or CrUX improvement, nor attribute every reported CLS value to the shared components.
- A same-viewport settled homepage screenshot before and after the change was pixel-identical in the local browser test. The browser test environment aborted one routine GA4 page-view collection request during navigation; synthetic event checks used a stub and did not initiate customer communications.
- Shared navigation and footer links are in initial HTML across all site pages. Task 05 added contextual in-body links to requested homepage, draw, FAQ, updates, Goa, and Kerala page relationships; final per-page counts and validation are recorded in the Task 05 implementation report.
- Mobile Core Web Vitals still require field monitoring. The audit recorded mobile origin CLS **0.130**, Kerala bumper CLS **0.170**, and a local value of **0.4501** affecting `section.page-hero`. The Task 03 lab result does not independently verify or explain those field/local audit values.
- **Task 04:** corrected the reviewed Operations contact labels and destinations to +91 90610 39049, retaining +91 96450 49039 as the primary public contact. Updated the homepage FAQ, Kerala bumper, FDC Updates page, and relevant shared/public references. The administrator number, email, and address were retained; see open verification questions before changing them.
- **Task 04:** removed identified internal editorial wording from public content and `llms.txt`, updated duration phrasing to “Serving Since 2017,” and replaced several third-party Goa result links with the accessible Directorate results page. Response-time language now expresses an aim rather than a guarantee where reviewed.
- **Task 05:** removed the unsupported `SearchAction`, BR-113 `Event`/`Offer` markup, inaccurate or invisible FAQ schemas, duplicate homepage Organization definition, and partial page-level Organization definitions. The shared Organization now provides a consistent identifier and distinct public/Operations contact roles; the unconfirmed address locality is omitted from schema.
- **Task 05:** corrected canonical home links to `/`, retained `.html` interior links, updated metadata that contained unverified participant counts or specific unverified draw values, and aligned BR-113 social metadata with qualified page wording. Added contextual internal links, updated the 18 sitemap `lastmod` values, and refined `llms.txt` with legal-page references while omitting its unverified legal-form claim.
- **Task 06:** reconciled Goa Rajshree 10/300 facts and Kerala weekly/BR-111/BR-112 prize schedules against available official notifications; documented owner-confirmed BR-113 quantity and operational guidance separately from official facts; clarified ticket capacities, issuance, sales, and “up to” prize totals; corrected pages and `llms.txt`. No legacy-site, URL, analytics, or deployment configuration changes were made.
- **Task 07B:** added seven individual Kerala weekly references and seven bumper references; updated the weekly/bumper hubs, draw listings, updates, ticket-format guidance, `llms.txt`, and the 32-URL sitemap. Reconciled BR-113 to the owner-supplied Annexure-I and removed commercial commission details from public content. Added a provisional 38-URL legacy mapping; the Task 07A count discrepancy remains unresolved. Legacy content/assets, gallery-specific content, redirects, subdomains, DNS, Cloudflare, hosting, and deployment configuration were not changed; the generated shared announcement bar was refreshed on applicable main-site pages.
- **Task 05 local browser checks:** mobile navigation links remain visible without JavaScript; with JavaScript enabled, keyboard toggling, `aria-expanded`, active-page state, and draw tabs work at 375 CSS px, and desktop navigation works at 1280 CSS px. Homepage and Kerala bumper cold/warm lab runs at those widths recorded no layout-shift entries (standard no-input CLS 0), unchanged hero positions (172.4 px mobile, 107.6 px desktop), LCP of 60–128 ms, no shared-fragment requests, and no console/page errors. These are local lab results, not CrUX or field-level evidence.
- **Task 05:** no redirect, hosting, crawler-access, analytics, or deployment configuration was changed. The `www`/HTTP root redirects work, but `/index.html` and an extensionless interior path still serve without redirects; a Cloudflare redirect proposal remains separate work.
- Accessibility of individual official links and endpoints remains subject to rechecking; an automated 403, 429, or timeout alone is not evidence that a link is broken.

The remaining content, factual, and structured-data items are not completed by Task 03 and require separate authorization as applicable. Do not treat the lab measurements above as deployment or field-performance approval.

## 7. Legacy website policy and migration status

- `web.fortunadelclub.com` remains accessible. Operational URLs already shared through WhatsApp must continue working.
- The Task 07A crawl found **38 legacy URLs**, all returning HTTP 200 with `noindex` and no canonical detected. Two URLs are home-like routes, so this does not reconcile with the earlier “38 pages excluding homepage” statement. The `welcome.fortunadelclub.com` homepage was separately verified as `noindex`.
- No deletion, redirection, or retirement of either subdomain is authorized. Do not change their availability or existing operational URLs.
- Task 07A found 38 legacy URLs, including two home-like routes; this leaves the earlier “38 pages excluding homepage” count unresolved. `legacy-url-mapping.csv` records the 38 crawled URLs and provisional main-domain destinations. It is not a redirect configuration, a complete content audit, or approval to redirect.
- Task 07B approved and added 14 individual Kerala weekly/bumper scheme references to the main site, with overview-hub links and a 32-URL sitemap. No legacy content, gallery, subdomain, redirects, DNS, Cloudflare, hosting, or deployment architecture was changed. Do not start another legacy consolidation phase or implement redirects without separate approval.

## 8. Open verification and policy questions

These are status checks or decisions, not approved code changes:

1. **GSC:** confirm property ownership/verification status and sitemap submission/processing in the account. Access and sitemap validity alone are not recorded as proof of all three.
2. **Bing Webmaster Tools:** establish whether ownership is verified and whether the sitemap has been submitted and processed.
3. **GA4:** verify receipt of the four implemented click events in the property.
4. **Official references:** verify accessibility and the authoritative status of each external source before relying on it.
5. **Address spelling:** resolved. Panaji is the approved public and structured-data spelling. “Panjim” remains only in dated historical records where retained, if any.
6. **Outbound-link policy:** clarify whether “official government sources only” governs lottery fact citations (recommended scope) or every outbound link, given existing social, community, video, and third-party links.
7. **BR-113:** the supplied Annexure-I and published Gazette notification are reconciled as recorded above. The owner-confirmed date, time, and venue are separate from the Gazette's stated terms. Actual ticket sales and prize awards remain unverified until official records are available.
8. **BR-111:** draw completion and the 26-Sep-2026 date were verified in the official LOTIS results listing on 31-Dec-2026. Its image-only Gazette prize schedule was visually reconciled; recheck official references as appropriate.
9. **Goa lottery facts:** recheck for newer Rajshree 10/300 scheme notifications before relying on the 6-Mar-2026 and 8-Jan-2026 schedules. The Rajshree 10 notification's count does not establish tickets actually issued or sold; official results list more than one monthly scheme.
10. **Business claims:** resolved for Task 11C. The owner confirmed FortunaDelClub, 1,700+ participants assisted, the Panaji address, 2017 service history and the administrator contact. Unsupported private-company, PVT LTD and legal-registration claims were removed. Future corporate, participant-count or establishment claims require separate owner confirmation.
11. **Legacy inventory:** reconcile the 38-URL crawl count with the earlier “38 content pages excluding homepage” statement before proposing any redirects. The mapping CSV is provisional; source-page content, exact status, and owner-approved destinations still require review.
12. **Webmaster status claims:** retain no “complete” status for GSC/Bing submissions or GA4 receipt until the relevant account evidence is recorded.
## 9. Development workflow and content maintenance

1. Consult this document before planning or editing.
2. Inspect the current repository implementation and identify all affected canonical pages, shared components, and derived surfaces.
3. Verify lottery facts against current official sources. Preserve source, date, and status in the review record.
4. Make the smallest approved change, reuse existing shared components, and keep global styling centralized in `assets/style.css`.
5. For shared component updates, edit the applicable source under `assets/includes/`, run `python3 tools/render_shared_components.py`, run `python3 tools/render_shared_components.py --check`, and review the generated HTML changes.
6. Validate relevant HTML, links, metadata, accessibility, responsive behavior, structured data, and compliance before requesting publication.
7. Update the project history after approved changes. Keep implementation complete/pending/future states distinct.
8. Complete the pre-publication compliance and technical checklist, then obtain FDC Web Manager approval before pushing or deploying. Do not deploy before explicit approval.

For responsive regression checks, wait for fonts to settle before measuring layout. Compare `document.documentElement.scrollWidth` with `document.documentElement.clientWidth`, not `innerWidth` alone. Check floating elements with actual control hit-testing as well as rectangle intersection, including scroll boundaries, and preserve intentional scrolling inside responsive table containers.

**Responsive schedule requirements:** essential schedule summaries must remain readable without horizontal scrolling at narrow mobile widths. Independently check document-level and component-level overflow, including the schedule wrapper, table or card, cells, and nested content. Activate hidden tab panels before measuring them. Prefer one maintainable semantic HTML source rather than duplicate mobile and desktop schedules. Responsive cards must preserve native table header/cell associations; visually hide headers when needed rather than removing those relationships. Preserve descriptive visible link names and do not override visible dates, years, scheme names, or historical qualifications with incomplete `aria-label` values. Preserve approved alternative lottery names and terminology, including natural `<wbr>` wrapping for compound scheme names where useful. Complex detailed prize tables may retain intentional internal horizontal scrolling; this exception does not apply to essential schedule summaries.

**Enlarged-text verification:** capture and store the original computed font size of every relevant element before applying any test enlargement. Then use absolute sizes based on those originals, or a verified browser-native text resizing method; do not apply relative enlargement sequentially to nested elements. Verify each actual computed ratio numerically, and do not count an ineffective zoom command as a pass. Check text visibility, element-level clipping, overlap, and inaccessible information in addition to document/component overflow. Allow natural vertical reflow and emergency wrapping where needed. Task 11C.2A identified and corrected a test-harness rule that could enlarge nested text beyond the intended 200%; future checks must guard against this compounding.

**Schedule screenshot verification:** capture into a fresh artifact directory outside the repository. Activate the intended tab, confirm the page and component, verify unique expected content and the target's bounding rectangle/visibility, and capture the actual relevant schedule section (including first and last entries where practical). Keep normal-size and enlarged-text captures separate. Maintain a relative-path manifest with the page URL, component, selector, viewport, enlargement factor, original/enlarged computed sizes, target-content result, and SHA-256 hash. Verify archive files against manifest entries, investigate duplicate hashes, exclude obsolete/unrelated captures, and reject unsafe ZIP paths such as parent-directory references. Do not add screenshot archives, manifests, or temporary browser artifacts to the published repository.

**JSON-LD validation inventory:** compare baseline and worktree with the same parser and identical tracked-file inventory. Use tracked production HTML pages for the published-page count; report canonical include templates, test fixtures, untracked files, and temporary HTML separately. Record per-file block counts, entity types, parse results, and normalized content differences. In the Task 11C.2A audit, 33 published pages contained 92 blocks at both baseline and worktree; the six tracked canonical HTML include templates contained one additional Organization block in `assets/includes/footer.html`, making 93 across all 39 tracked HTML files. Do not count that include template as a separately published page or change production schema just to match a prior aggregate count.

The existing GitHub Pages deployment has a successful GitHub-managed `pages-build-deployment` run for `main` at commit `f6fbb3e`; no custom workflow is tracked in the repository. The exact Pages source/settings could not be independently verified. Preserve the existing publishing arrangement. No workflow or hosting-setting change is authorized by this document.

**Rollback and cache:** If the pre-rendered architecture needs to be reverted after publication, restore the generated HTML, `assets/main.js`, and `assets/style.css` together with the corresponding generator and documentation changes; do not partially restore the runtime loader. The generator does not alter Cloudflare or other cache settings. If deployed HTML remains stale, allow the current cache to expire or request an approved purge.

## 10. Repository and canonical page inventory

The 18 sitemap URLs currently correspond to:

`/`, `/goa-lottery.html`, `/kerala-lottery.html`, `/draws.html`, `/faq.html`, `/about.html`, `/contact.html`, `/fdc-updates.html`, `/goa-weekly.html`, `/goa-monthly.html`, `/goa-ticket-format.html`, `/kerala-weekly.html`, `/kerala-bumper.html`, `/kerala-ticket-format.html`, `/kerala-gallery.html`, `/privacy-policy.html`, `/terms-of-use.html`, and `/responsible-participation.html`.

Other key repository files include:

- `assets/style.css` — shared site styling.
- `assets/main.js` — active navigation and page interactions; no shared-fragment loader.
- `assets/ga4.js` — GA4 initialization and click event handlers.
- `assets/includes/ann-bar.html`, `header.html`, `footer.html` — canonical source fragments rendered into static HTML by `tools/render_shared_components.py`.
- `assets/includes/disclaimer.html` — standalone disclaimer fragment; not processed by the renderer.
- `tools/render_shared_components.py` — dependency-free renderer and `--check` validator for shared components.
- `sitemap.xml`, `robots.txt`, and `llms.txt` — discovery and crawler-facing files.
- `404.html` — not an indexable sitemap page.

## 11. Historical record

Entries below preserve the prior project history. They are not a current task list or independent verification of current implementation.

### Change history

| Date | Historical record |
|---|---|
| 2026-05-02 | Initial website published and project context created; Privacy, Terms, and Responsible Participation pages added; legal/footer column updated; copyright year changed from 2024 to 2026 on the then-current 19 HTML pages. |
| 2026-05-04 | Historical record: per-page keywords, placeholder GA4/GSC metadata, favicons, BreadcrumbList, and Open Graph image were added. Keywords were subsequently removed. |
| 2026-05-05 | Historical record: GA4 measurement ID and GSC verification tag activated; Open Graph image path standardized; favicon and image assets uploaded; medium-priority items marked complete. |
| 2026-05-06 | Historical BR-109/108/110 status updates; announcement bar updates; header/footer/announcement bar changed to runtime JavaScript includes. |
| 2026-05-07 | Standardized disclaimer guidance and a standalone disclaimer fragment added; remaining pages migrated; terminology/SEO/accessibility review, `404.html` metadata, and internal policy links recorded. History said `tools/inject_includes.py` was updated, but no such file exists in the current repository. |
| 2026-05-25 | Logo added to shared header/footer and placement adjusted. |
| 2026-06-02 | Logo issue attributed in history to oversized source dimensions and resized; include cache-busting recorded; Coastal Elegant redesign replaced the earlier dark brown/gold theme; homepage colors aligned; unused legacy Open Graph image removed. |
| 2026-06-03 | Home-page embedded CSS removed in favor of shared `assets/style.css`. |
| 2026-06-05 | BR-110 Monsoon Bumper content/status and related metadata updated. |
| 2026-06-09 | Fourteen SEO/GEO tasks and their reported completion are retained below. These historical completion claims do not override the verification status above. |
| 2026-06-26 | Historical note records sitemap regeneration and 18 main URLs. |
| 2026-08-13 | Organization/WebSite JSON-LD `@id`, publisher references, contact metadata, and positioning alignment recorded as completed. |
| 2026-09-29 | BR-111 marked concluded; BR-112 added as upcoming/open; archived BR-111 prize structure restored. |
| 2026-12-01 | BR-113 added as tickets open/upcoming and earlier bumper statuses updated. The historical note gave an incorrect total of 1,08,000 tickets; the FDC Web Manager has confirmed 1,08,00,000 tickets across 12 series. Full prize-structure and aggregate-value reconciliation remains pending. |
| 2026-12-03 | Reconciled `PROJECT_CONTEXT.md` against the current repository and supplied audit decisions; corrected status, contact roles, page/sitemap counts, and BR-113 ticket count; recorded unresolved verification items. No website implementation files changed. |
| 2026-12-03 | Task 03 implementation: added deterministic static rendering for the announcement bar, header, and footer; generated markup in all 19 site pages while preserving the 404 announcement exclusion; removed runtime fragment requests; retained page interactions; added renderer tests and maintenance/rollback instructions. The implementation was committed and pushed to `main` as `4f82d2b`; local laboratory measurements do not establish CrUX improvement. |
| 2026-12-04 | Task 04: corrected reviewed contact roles and response claims; reconciled BR-112 against its official Gazette and results listing; changed BR-111 status wording to verification-needed; retained unreconciled BR-113 and Goa lottery details with explicit verification notes; refined editorial wording and `llms.txt`; updated Goa results references. |
| 2026-12-04 | Task 05: strengthened contextual internal links; aligned metadata and sitemap URLs with canonical destinations; removed unsupported search, event, offer, and invisible FAQ markup; consolidated Organization references; refined `llms.txt`; recorded unresolved URL redirect and manager-verification items. |
| 2026-12-04 | Task 07B: added 14 individual Kerala scheme references and updated related hubs and discovery files; reconciled BR-113 to the supplied Annexure-I; removed commercial commission details from public content; recorded the provisional 38-URL legacy map and unresolved count discrepancy. No legacy content/assets, gallery-specific content, redirects, DNS, Cloudflare, hosting, or deployment configuration were changed; generated shared announcement markup was refreshed on applicable main-site pages. |
| 2026-12-18 | Task 09G: added WebPage schema to the ticket-format references without unverified publication dates; clarified Kerala LOTIS schedule and result links; added missing legal-page social previews; contained homepage table scrolling and narrow-screen service cards. Publication remains subject to the normal approval process. |
| 2026-12-31 | Task 11A: corrected outline-button contrast, footer branding and mobile hamburger visibility, removed the duplicate generated badge icon, improved official-reference, secondary-text, WhatsApp-button, table-badge and FAQ indicator/link contrast, and added focus treatments. Corrected tablet navigation clipping at 768px. The shared-component check confirmed 33 pages and all 18 automated tests passed. Implementation `69b10be840c2e25f28b33d8c2dccdce673201965` deployed successfully in GitHub Pages run `52951295519`. Production verification exposed two pre-existing issues: 320px homepage overflow and floating WhatsApp overlap with homepage and FAQ controls; these were addressed in Task 11A.1. |
| 2026-12-31 | Task 11A.1: corrected the homepage About grid's automatic minimum width and unbroken contact-text overflow, added contact wrapping, refined narrow header and hero spacing, retained a 44px mobile hamburger target, and adjusted floating WhatsApp positioning plus FAQ and footer clearance. Implementation `22c6a3ad0155cbc13cfe83e590b357f3f8d7e95e` deployed successfully in GitHub Pages run `52964760860` on 2026-12-31. At 320×568 and 320×900, homepage document `clientWidth / scrollWidth` changed from 305 / 312px to 305 / 305px. Local Chromium checks covered 33 pages at nine viewport sizes and representative interaction and landscape cases; 33 shared-component pages were current and all 18 tests passed. Production Chromium checks covered ten representative pages at nine viewport sizes and all 33 pages at 320×900, with no document overflow or tested-control hit-test failures; 27 targeted interaction checks passed. The normal and cache-busted production stylesheets matched the implementation; representative production WhatsApp destinations, messages, CTA tracking attributes and GA4 markup matched the committed files. No protected content or tracking configuration changed. |
| 2026-12-31 | Task 11B: standardized BR-107 through BR-112 as Draw Completed and preserved BR-113 as upcoming. BR-107 through BR-110 completion was confirmed by the FDC Web Manager under the specific exception in Section 5; BR-111 and BR-112 dates were verified in the official LOTIS results listing. Retained Gazette scheme information; updated the bumper hub, individual draw pages, draws listing, FAQ, homepage, FDC Updates and `llms.txt` without an ongoing result-publication commitment; added regression tests. Local Chromium checks covered 12 pages at five widths with no detected document overflow, control hit-test failures or JavaScript exceptions; 92 JSON-LD blocks on 33 pages parsed. Implementation `a370571e12d46b502a147d6406bdfed1e2073668` deployed successfully on 31-Dec-2026 in GitHub Pages run `52979768815`. Fourteen production URLs returned HTTP 200 and matched the committed content after accounting for Cloudflare HTML transformations; five representative pages passed production Chromium checks at 320, 375, 390, 768 and 1280px. |
| 2026-12-31 | Task 11B.1: extended `official_result_click` to HTTPS LOTIS result paths on the exact official host and validated existing official hostnames to exclude lookalikes. Preserved event parameters and WhatsApp events; added GA4 browser regression tests. All 25 automated tests passed and shared components were current on 33 pages; mocked browser checks covered seven local bumper pages and five production pages at five widths without sending synthetic production GA4 events. Implementation `a370571e12d46b502a147d6406bdfed1e2073668` deployed successfully on 31-Dec-2026 in GitHub Pages run `52979768815`. Client-side event behavior was verified with mocks; actual GA4 property receipt remains unverified. |
| 2027-01-01 | Task 11C: standardized FortunaDelClub business identity and the owner-confirmed Panaji address, updated the assisted participant count to 1,700+, retained service history since 2017, removed unsupported private-company and legal-registration claims and added the canonical Organization PostalAddress. Refined the About page introduction to provide independent lottery assistance and information for Goa and Kerala State Lotteries since 2017, with transparency and responsible participation. Preserved WhatsApp-first communication, the Operations and Administrator roles, existing CTAs and analytics. Updated homepage, About, Contact, privacy, terms, shared footer and llms.txt information and added business identity regression coverage. Implementation `d41d5dc1aa788302f93bb29ef67c79af780ba5f1` deployed successfully in GitHub Pages run `53111654045`. Local and production verification passed for the approved pages, 26 tests, 33 shared-component pages, 92 JSON-LD blocks and five responsive widths; the nonexistent test URL returned 404 and the live GA4 asset matched the committed implementation. |
| 2027-01-01 | Task 11C.1: verified the 6-Mar-2026 Rajshree 10 Evening and 8-Jan-2026 Rajshree 300 Goa Gazette sources, clarified the seven-name weekly/daily schedule and standardized the third-Tuesday 6:30 PM IST monthly recurrence; independently verified 35,500 / ₹48,50,000 and 34,482 / ₹3,92,11,111 prize totals. Implementation `218235fe1d1dcd1d24e240755a9affaa2798732f` deployed successfully in GitHub Pages run `53120651181`; 27 tests, 33 shared-component pages and 92 JSON-LD blocks passed locally and the live URL and schedule content were verified. |
| 2027-01-01 | Task 11C.1A: aligned the visible draw-schedule FAQ answer with FAQPage JSON-LD and refined the Goa schedule badge/classification. Implementation `218235fe1d1dcd1d24e240755a9affaa2798732f` deployed successfully in GitHub Pages run `53120651181`; visible and structured answers passed parsed comparison and the production FAQ remained aligned. |
| 2027-01-01 | Task 11C.1B: optimized Goa schedule summaries for narrow displays. The homepage uses Draw/Type/Time (IST), the dedicated draws page uses semantic responsive cards with Scheme, Frequency and Details labels and meaningful link names, and the dedicated schedule retains screen-reader header associations. Component-level measurements at nine widths showed no overflow or clipping; verified 200% text resizing passed locally and in production at 320, 390, 768 and 1280px. Implementation `218235fe1d1dcd1d24e240755a9affaa2798732f` deployed successfully in GitHub Pages run `53120651181`. |
| 2027-01-01 | Task 11C.2: improved the mobile readability of six Kerala schedule summaries across `index.html`, `draws.html`, `kerala-weekly.html`, and `kerala-bumper.html`. The homepage weekly and bumper schedules and the dedicated weekly and bumper schedules use responsive presentations; the Kerala Weekly overview and indicative Bumper annual calendar were refined. Preserved one semantic table source, accessible header/cell relationships, guide destinations, approved statuses and historical qualifications, detailed prize tables, and the previously deployed Goa schedules. Implementation `4081ca9e7a3ec73c49837faed36da2a7ef2a553e` deployed successfully on 2027-01-01 in [GitHub Pages run 53141890966](https://github.com/fdcweb/fortunadelclub.com/actions/runs/53141890966). All 32 sitemap URLs returned HTTP 200; their visible text, JSON-LD and WhatsApp link sets matched the deployed source. Those pages contained 91 matching JSON-LD blocks; the custom `/404.html` adds one matching block, for 92 published-page blocks total with no parse errors or content differences. `/404.html` returned 200, a nonexistent path returned 404, and the 404 announcement-bar exclusion remained intact. Live `assets/style.css`, `assets/ga4.js` and `llms.txt` were byte-identical to the deployed files. |
| 2027-01-01 | Task 11C.2A: added natural wrapping for compound scheme names, restored the homepage BR-111 alternative names and date, and corrected bumper-link accessible names while retaining visible dates and Gazette qualifications. Corrected the enlarged-text harness so every target uses an absolute size based on its original computed size, avoiding compounded scaling. Local verification: all 28 tests passed; all 33 shared-component pages current; 92 published-page JSON-LD blocks parsed with no baseline content changes (93 only when the separate footer include template is counted); 54 normal component checks at nine widths; 24 controlled 200% checks across four widths; 1,231 measured text elements at exactly 2.0×; 48 screenshots matched 48 manifest entries with unique hashes; 231 affected-page internal targets resolved; Chromium accessibility checks covered all six table/header/link structures, 14 bumper links and seven weekly links; and the 297 page/viewport browser sweep plus 27 interaction checks reported no failures. Production Chromium verification also passed 54 normal component checks and 24 controlled 200% checks at 320, 390, 768 and 1280px; all 1,231 measured ratios were exactly 2.0×, with no document overflow, clipping or JavaScript exceptions. The production accessibility tree confirmed descriptive names and destinations for all 21 schedule links and table/header/link roles on all six components; tab switching and 27 production interaction checks passed. A fresh archive outside the repository contains exactly 48 PNGs (24 normal, 24 enlarged), 48 matching manifest rows, unique hashes and safe paths. No synthetic events were submitted to production GA4. |
| 2027-01-01 | Task 11D.1: aligned the search and Open Graph titles and descriptions on the Goa Weekly and Goa Monthly guides with their Rajshree 10 and Rajshree 300 search intent. Preserved visible content, headings, official facts, canonical URLs, indexability, structured data, internal references, WhatsApp tracking, and existing Twitter card fields; added focused metadata regression coverage. Implementation `f0ea1201a17b731272fa9816c5db8fe6fb69e046` deployed successfully on 2027-01-01 in GitHub Pages run `53146537157`. Local validation: 29 tests passed with no skips, including all four Chromium GA4 regression tests; shared components were current on 33 pages; 32 sitemap pages had unique titles and descriptions, correct canonicals and indexability, and valid social metadata; 91 sitemap JSON-LD blocks and the separate 404 block parsed; both target schemas matched baseline; 66 local internal destinations resolved; and local Chromium checks at four widths reported correct rendered metadata, visible schedules, no document overflow, and no JavaScript exceptions. Production normal and SHA cache-busted requests returned HTTP 200 with approved metadata and matching body, JSON-LD, and WhatsApp tracking. Six representative unaffected pages returned HTTP 200 and matched local content. Production Chromium checks at 390px and 1280px found the metadata and schedules correct, without document overflow or JavaScript exceptions. Cloudflare returned `DYNAMIC` with `Age: 0`; no cache purge was performed. |

#### Task 11D.1 metadata comparison

The character counts below use decoded, human-readable values; they are editorial indicators, not ranking thresholds.

| Page and canonical URL | Previous title (characters) | Approved title (characters) |
|---|---|---|
| Goa Weekly — `https://fortunadelclub.com/goa-weekly.html` | Goa Weekly Lottery – Rajshree 10 Draw Schedule & Information \| FortunaDelClub (77) | Goa Rajshree 10 Lottery – Daily Draw Time & Prize Details (57) |
| Goa Monthly — `https://fortunadelclub.com/goa-monthly.html` | Goa Monthly Lottery – Rajshree 300 Information & Assistance \| FortunaDelClub (76) | Goa Rajshree 300 Monthly Lottery – Draw Date & Prizes (53) |

| Page | Previous description (characters) | Approved description (characters) |
|---|---|---|
| Goa Weekly | Rajshree 10 weekly draw information, the 5:40 PM day-wise schedule, ticket format, and prize structure. Verify current details with Goa State Lotteries. (152) | Explore Goa Rajshree 10 Evening weekly draws, the daily 5:40 PM schedule, ₹10 ticket format, prize structure and official references. (133) |
| Goa Monthly | Rajshree 300 ticket format, third-Tuesday schedule, and prize structure from the Goa Gazette scheme notification. Check the Directorate for current updates. (156) | Check the Goa Rajshree 300 monthly lottery schedule, third-Tuesday draw time, ₹300 ticket details, prize structure and official references. (139) |

Recommended post-deployment search review checkpoints: Day 3 for crawling and indexing; Day 7 for impressions and query movement; Day 14 for CTR and ranking comparison; and Day 28 for overall performance evaluation. These are recommendations only; monitoring has not been scheduled or completed.

Task 11A.1 verification was primarily in Chromium; cross-browser testing remains a future observation. Temporary geometric overlap with the floating button can occur while scrolling, although tested controls remained operable. The existing mobile menu does not move keyboard focus into the opened navigation; improving that behavior remains a separate accessibility opportunity. Representative contrast checks do not establish complete website-wide WCAG compliance.

### Retained historical Git references

| Commit | Historical message | Date |
|---|---|---|
| `b0918ea` | Remove duplicate nested copy | 2026-05-07 |
| `37aebdf` | Add standardized transparency & disclaimer section | 2026-05-07 |
| `bc8bd32` | Migrate index, goa-lottery, and kerala-lottery | 2026-05-07 |
| `95c5297` | Migrate all remaining pages to standardized disclaimer section — site-wide complete | 2026-05-07 |

### Retained SEO/GEO task details (2026-06-09 and 2026-06-26)

1. Fixed malformed JSON-LD in `fdc-updates.html`; corrected logo URLs and recorded updated publication/modification dates.
2. Corrected the Organization-schema logo URL in `index.html`.
3. Added Event schema for Monsoon Bumper 2026 (BR-110) to `kerala-bumper.html` and `fdc-updates.html`.
4. Updated sitemap `lastmod` values for selected active/content pages and retained older dates on stable pages.
5. Updated `llms.txt` to show BR-110 as active and BR-109 as concluded.
6. Added WebSite/SearchAction structured data to `index.html`, with a search URL template aimed at `faq.html?q={search_term_string}`. The historical claim that this enables voice search or AI intent understanding is not verified and is not current policy.
7. Added Organization JSON-LD to the shared footer fragment.
8. Added `dateModified` and publisher references to selected WebPage/NewsArticle data.
9. Updated shared header/footer logo alt text.
10. Added WebPage structured data to `kerala-weekly.html` and `goa-weekly.html`.
11. Removed keyword meta tags from the then-current 19 pages.
12. Updated context draw information and marked GSC and Bing sitemap submissions complete; those account-level claims remain unverified here.
13. Added `nofollow`, `noopener`, and/or `noreferrer` to selected outbound links.
14. On 2026-06-26, regenerated the sitemap and recorded 18 main-site URLs.

The prior task list also marked terminology review, Organization/FAQ schema checks, interior-page breadcrumbs, Organization locality, WhatsApp CTAs, and the four GA4 click-event handlers complete. Its remaining-action list included contextual internal links, disclaimer automation, an audit report, performance work, language guidance, an automated audit, metadata standardization, visual QA, content governance, blog/articles, schedule automation, language support, and Event schema expansion. These are retained as historical statuses or proposals, not as approved active development work. Current existence, behavior, and verification state are defined in the main sections above.

### Historical ideas (not approved implementation tasks)

Earlier context suggested an automated page-audit script, metadata standardization, visual QA checklist, content governance plan, blog/articles, schedule automation, language support, Event schema expansion, and performance optimization. These remain ideas or audit opportunities only; prioritize and approve them separately before implementation.

---

**Authority:** This document remains the authoritative project policy and operating context for future sessions. Keep policy, verified current facts, open verification, and historical records clearly distinguished.
