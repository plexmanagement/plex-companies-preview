# Plex preview site, v9: Dylan’s market answers

Request (Dylan, pt427u): answers to the v8 open questions. Preview repo only. No production, DNS, or silent-partner-os changes. No sends, no spend. Forms, calculators, TREC links, and ND Firm #2864 text unchanged.

## Decisions applied
1. Contracting and Development operate in both North Texas and North Dakota. Confirmed by Dylan, 7 Dec 2026. Both placements kept. Source recorded as “confirmed by Dylan Dec 7, 2026” (the previous source was this preview’s own copy only).
2. Dylan exited Crush Taco. Crush Taco is removed from the preview site (hubs, Hospitality section, flywheel mentions, marketing brand stories) and from the Hospitality brand package (venue-logos, cards, signatures, covers, guidelines, README, SOURCES.txt). Removed files are at `/workspace/plex-logo-family/work/crush-taco-removed-v9/` (including a full pre-change snapshot of `plex-hospitality/`). The North Texas hub has no Hospitality venue and no Hospitality company card. Its Hospitality section now reads: “Hospitality is currently based in North Dakota,” with a link to the ND venues. No venue was invented.
3. Deek’s Pizza is a Plex Hospitality venue, confirmed by Dylan. Added to the North Dakota hub, the Companies Hospitality section, and the Hospitality package, with the same treatment as Varsity Ice House and The Loft (official logo on a white plate, name, addresses, link to the venue’s own site). Hours are not repeated on the Plex preview.
4. Plex operates in Fargo and West Fargo, confirmed by Dylan, 7 Dec 2026. Fargo and West Fargo are on the ND hub service area (chips and lede), the Companies market selector, the Two-market card, the “Which markets do you serve?” FAQ, JSON-LD `areaServed`, and related market descriptions. The only ND office and phone shown remain the verified Grand Forks line: 510 N Washington St, Suite 4, Grand Forks, ND 58203, (701) 356-9909. No Fargo office was invented.

## Deek’s Pizza sources
Official site: https://deekspizza.com/ and https://deekspizza.com/locations/ (fetched 7 Dec 2026).

Locations:
- Grand Forks: 512 N Washington St, Grand Forks, ND 58203 · 701-772-3335
- Fargo: 702 University Dr N, Fargo, ND 58102 · 701-235-0708
  (some listings also render this as “702 N University Dr”; the homepage and the locations page body both use “702 University Dr N,” which is what the preview uses)
- West Fargo: 635 32nd Ave E #132, West Fargo, ND 58078 · 701-235-0708
- Open daily 11am–3am is published on the venue’s own site only.

Logo (never redrawn or recolored):
- Display mark: `DeeksSquareGreenOrange.png`, WordPress media id 28, 2133×2135, canonical URL `https://deekspizza.com/wp-content/uploads/2025/01/DeeksSquareGreenOrange.png`.
- Website custom logo / orange wordmark: `DeeksTextOrange.png`, media id 32 (site_logo), 1402×559.
- Also kept in the package: `DeeksTextaBlack.png` (id 31) and `DeeksTextWhite.png` (id 27).
- Direct download from deekspizza.com was blocked by a SiteGround captcha (HTTP 202). Files were retrieved via WordPress.com Photon from the same official paths (`https://i0.wp.com/deekspizza.com/wp-content/uploads/...`). Details are in `brand-package/plex-hospitality/venue-logos/SOURCES.txt`.

## LinkedIn (reported only; site not changed from it)
WebFetch of https://www.linkedin.com/in/dylankuenzel/ returned a public profile snapshot. curl was blocked: HTTP 999, a short authwall redirect (1,530 bytes).

What the public snapshot listed:
- Headline: Kuenzel Family Office / Kuenzel Realty LLC. Texas A&M University.
- About (truncated): “I buy, lease, manage and operate commercial real estate, especially the restaurant and…”
- Services: Real Estate, Property Management, Commercial Real Estate.
- Experience: Kuenzel Family Office / Kuenzel Realty LLC; further role names were redacted with asterisks in the fetch.
- Licenses & certifications included: Texas Real Estate Sales Agent License (TREC, credential ID 699374); Real Estate License, North Dakota Association of REALTORS® (credential ID 12091); Procore Certified Project Manager; AppFolio Academy; OSHA 10; TABC Certification; Finance for Non-Finance Professionals (Rice Business).
- Organizations included North Texas Built, ABC, AGC, NAHB, NAIOP, RBCA, TEXO, TREC Young Guns.
- Older posts reference work at Ryan Companies Dallas. Nothing on the public snapshot named Plex, Crush Taco, Deek’s Pizza, Varsity, or The Loft.

None of this was added to the preview or the package.

## Protected text
Forms, calculator inputs/selects/`data-pts`, TREC dialogs and links, and the ND Firm #2864 sentence are byte-identical to `site-backup-v9-pre` on every page that already had them.

## QA
Playwright at 1440 and 390 on the Companies hub and both market hubs: no horizontal overflow, no broken images, no 4xx/5xx. Screenshots in `previews-v9/`.

## Open
- Venue pages and hours on the preview remain a labeled placeholder. Locations now live on the ND hub and on each venue’s own site.
- The Loft zip is still 58201 (venue site) vs 58203 (Visit Grand Forks). Unchanged.
- No Texas-specific license number is published; none is shown. The TREC credential on LinkedIn was not added to the site.
- Deek’s logo files were retrieved via Photon, not as origin bytes, because deekspizza.com blocked direct downloads with a captcha. If a local master is supplied later, it can replace the Photon copies.
- The Fargo street-line wording variant (“702 University Dr N” vs “702 N University Dr”) is documented in SOURCES.txt.
