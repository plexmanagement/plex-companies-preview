# Plex preview v10: every company built out (Dec 7, 2026)

Request (Dylan, pt430u): build every discipline out as a full company presence, following the recommended business plan for each, and fix the open v9 items that needed no decision.
Preview repo only. Nothing sent, nothing spent, no production, no DNS, no silent-partner-os.

## What changed, by company
| Company | Before | v10 |
|---|---|---|
| Property Management | Link out to plexpropertymanagement.com only | New page `property-management.html`: positioning by market (North Texas, North Dakota), services, property types, four-step process, flywheel handoffs, FAQ, licensing placeholder, contact. CTAs go to the existing Strategy Conversation form (`index.html#start`, goal "Lease and manage a property") and to the external PM site. |
| Hospitality | A section on the Companies page with a "placeholder" note | New page `hospitality.html`: three venues with address, phone, hours (copied from each venue's own site), positioning by market (ND home market, honest "no venue in North Texas today"), what Plex does behind the venues, three-step process, handoffs, FAQ, contact. The Companies section now links to it. |
| Real Estate | Full page, per-page market block at the bottom | New "Who Plex Real Estate serves in each market" section after the story, replacing the small block. Forms, studio and FAQ untouched. |
| Contracting | Same | New per-market section ("Who Plex Contracting builds for in each market"). Estimator and bid form untouched. |
| Development | Same | New per-market section. Pro forma, submit and capital forms untouched. |
| Companies hub, market hubs | | Property Management and Hospitality now link to their pages (nav, footer, family strip, platform cards, flywheel explorer, handoff cards, hubs). Hubs link to Hospitality venue details. Titles and descriptions say North Texas and North Dakota, and name Fargo and West Fargo. |

Every company page now has: positioning and who it serves per market, services, how it works, proof from verified facts only, flywheel handoffs, FAQs, and a call to action wired to an existing form.

## How the business plans were used
`/workspace/plex-financials/bizplan.pdf` (PLN-BIZ-01 v1.1, property management) was read for positioning only. Used: the niche (5-49 unit apartments and small commercial in North Texas; every kind of rental in Grand Forks), who each market serves, and the service scope in plain words. Not used anywhere: fees, rates, thresholds, percentages, the broker numbers, the fee schedule names, KPIs, or any figure from the financial model. The plan's own proof layer says its metrics do not exist yet, so the site shows none.
There is no equivalent written plan for Real Estate, Contracting, Development or Hospitality in the workspace. Their sections were built from the existing site copy, the SERVICES data in `src/markets.py`, and each venue's own website.
Dylan's phrase for the business model is not echoed on the site (hard rule: Plex has operated since 2018, so no newness wording). The structure behind it (positioning, services, process, proof, handoffs, FAQ, CTA per company) is what was built.

## Verified sources
- Property management: plexpropertymanagement.com (property types, four-step process, 24/7 owner portal, "we own commercial buildings and operate businesses inside them", areas served, offices).
- Venues, fetched Dec 7, 2026 from each venue's own site: Varsity Ice House (1405 Demers Ave, Grand Forks, ND 58201, (701) 757-0494, Sun-Thu 11am-12am, Fri-Sat 11am-2am); The Loft Bar (308 Demers Ave, Grand Forks, ND 58201, (701) 757-2020, Sun 12pm-1am, Mon-Wed 4pm-1am, Thu-Fri 4pm-2am, Sat 12pm-2am); Deek's Pizza (Grand Forks 512 N Washington St, (701) 772-3335; Fargo 702 University Dr N and West Fargo 635 32nd Ave E #132, (701) 235-0708; open daily 11am-3am). The page tells visitors that hours can change.
- Not copied from plexpropertymanagement.com: father/son and 1995 messaging, resident testimonials, the "free" offers, Derrick's license numbers, the Kuenzel Realty LLC d/b/a details.

## Build and rebuild safety
All changes are in `src/`: new `presence.py` (new pages and per-market sections) and `presence_css.py`, `apply_css.py` (regenerates the generated tail of `styles.css`), plus edits to `build_pages.py`, `markets.py`, `growth.py`, `growth_copy.py`, `growth_docs.py`, `brand_assets.py`. `app.js` changed only for the PM and Hospitality flywheel link targets. `growth.js` unchanged. Backup of the site before any change: `/workspace/plex-logo-family/work/site-backup-v10-pre/`.
New assets (from the brand package, not redrawn): Property Management favicons and social image, Hospitality social image. `final/` and `final-black/` untouched.

## Protected content check (against the v10 backup)
Forms, dialogs (both TREC), scripts (calculators, estimator, pro forma), inputs, selects, `data-pts`, ND Firm #2864 count and TREC link count are identical on every pre-existing page. No horizontal overflow, broken images or script errors at 1440, 1300, 1024 and 390 on 13 pages.

## Open items for Dylan (nothing was guessed)
1. **Minnesota.** The internal plan says Minnesota stays out until the licensing question (FP-ND-01 Appendix D) is resolved. The preview still lists East Grand Forks and Maple Lake, MN (hub chips, one FAQ answer, structured data) because plexpropertymanagement.com publishes them. Keep or remove?
2. **License numbers.** No Texas or North Dakota property-management license number or legal entity name is published. The PM page carries a visible placeholder. The plan names a Texas broker license number; it was not published here because it was not independently verified on the TREC lookup.
3. **Niche wording.** The PM page leads North Texas with 5-49 unit apartments and small commercial, and North Dakota with every kind of rental, from the plan. Confirm it can be public.
4. **Hospitality scope.** The four "behind the scenes" items (operating standard, people and scheduling, menu and purchasing, systems and reporting) are general. Confirm or correct them, and say whether Hospitality takes outside operators or partners (the page currently frames the process around Plex's own venues).
5. **Fargo and West Fargo in the forms.** The Real Estate, Contracting and Strategy forms only offer Frisco / North Texas and Grand Forks, ND (Development: North Texas and Grand Forks region). Form fields are off limits, so pages tell Fargo owners to choose Grand Forks, ND. Add Fargo / West Fargo options?
6. **Deek's.** Its site also lists East Grand Forks and Moorhead in its menu, but its homepage says three locations, which is what the site shows. Confirm the three. The Deek's logo file is the official one retrieved through Photon because the site blocks direct downloads; replace it with the master if you have one.
7. **Guys That Buy.** It stays a cash-offer brand described on the Real Estate page, not a company page. Say if it should have one.
8. **PM green for text.** The text accent on light backgrounds is #4A7A12, a darker tint of the PM green (#8BC445) so it passes contrast. Confirm.
