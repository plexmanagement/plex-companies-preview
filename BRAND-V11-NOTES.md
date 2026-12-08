# Plex preview v11: outside operators + Silent Partner OS (Dec 8, 2026)

Request (Dylan): (1) Hospitality should advertise itself to outside operators and partners. (2) Give Silent Partner OS (SPOS) a product page, a business model, and an easy self-serve onboarding path.
Preview repo only. Nothing sent, nothing spent, no production, no DNS, and the `silent-partner-os` repo was only READ (README, AGENTS.md module map, four module headers, the brand guide).

## What changed
| Where | v11 |
|---|---|
| `hospitality.html` | New section 03 "For operators and partners": a public track record (Varsity, The Loft, Deek's: hours and locations from each venue's own site), four offers (consulting, operations support, management partnerships, Silent Partner OS), who it is for, two CTAs. Process rewritten to four steps (conversation, review, set up, operate with support). FAQs expanded to ten (outside operators, what consulting and ops support include, what a management partnership is, SPOS without a partnership, North Texas operators). Hero, at-a-glance card, proof bar (4th item: two venues run on SPOS), contact strip and meta description updated. |
| `silent-partner-os.html` (new) | Product page: hero with one primary CTA, who it is for, problems it solves, modules (8 live at Plex venues, 5 coming soon), 3-step onboarding, proof from Plex's own venues (no metrics, no testimonials), the onboarding wizard, a "Talk to us / see plans" pricing placeholder with no numbers, 8 FAQs, handoff cards, contact strip. JSON-LD: SoftwareApplication (no offers) + FAQPage. |
| Onboarding wizard (new, standalone) | `spos.js` + markup in `src/spos.py`. Five screens (business, locations, tools, goals, contact), progress bar, one screen at a time, mobile-first, confirmation screen with a recap. Not wired to `growth.js`, `data-lead` or any existing form. |
| `src/site_config.py` | New blank `SPOS_ONBOARDING_ENDPOINT` (same pattern as HubSpot). Emitted only on the SPOS page as an inert JSON block. |
| Companies hub | Hospitality card and section mention operators and partners, with a button to `hospitality.html#operators` and an inline link to SPOS. Flywheel explorer text for Hospitality updated. |
| North Texas and North Dakota hubs | Hospitality section links to the operators section; the North Texas empty state now says operators there can still work with Plex Hospitality (consulting, ops support, SPOS). ND service line added. |
| Navigation | Hospitality now has a small dropdown (Venues, Operators and partners, Silent Partner OS) so an eighth top-level link does not push the Start button off the header. Footer Platform list and the family strip carry Silent Partner OS ("A Plex product", text lockup). Marketing playbook has a Silent Partner OS row and an updated Hospitality row. |
| Header spacing | Between 1281 and 1420 px the nav gaps are tightened (the dropdown arrow adds about 13 px). Verified the CTA clears the edge at 1300, 1366, 1440, 1600 and 1920. |

## SPOS inventory: what the page claims, and where it comes from
Source: `plexmanagement/silent-partner-os`, read-only. Described generally. No internal names, no 701 Foundation, no Plex PM pipeline, no GTB or Plex intel, no financials.
- **Live at Plex venues (claimed):** Daily Ops (net sales, guests, ticket average, labor %, dayparts, FOH/BOH split); owner numbers, payables and cash by bucket (`cash.py`), goals board reading closed months from QuickBooks (`roadmap.py`); night and period reports drafted by an AI assistant with a rules-based fallback (`llm_router.py`: local or cloud model, then rules); Google reviews pull with plain-English failure notes and staff mentions, plus an SEO view (`review_pull.py`); digital signage per venue and an LED ticker; pre-shift check-in with game guide, positive-only leaders and a QR for team feedback, plus BOH sales boards; cost and margin views, discounts and comps; operations toolkit (disposables with reorder points, kegs, gift cards, calendar plan, hiring, event quote requests).
- **Coming soon (claimed as planned only):** self-serve onboarding; self-serve connections to your own POS and accounting; a private workspace per operator; "ask your numbers" in plain English; plans and billing in the product. None of these exist in the app today.
- **Not claimed:** "budget" as a named dashboard (not found as a standalone feature, so the page says "goals"); any conversational assistant (only report drafting exists); any POS other than Toast, any accounting other than QuickBooks (plus xtraCHEF for invoices); any customer, metric, uptime or security certification.
- **Where SPOS actually runs:** two houses (Varsity Ice House, The Loft Bar). Deek's is NOT on SPOS, so no SPOS claim touches it.

## Wizard behavior
- Preview mode is the default: validates, shows the confirmation, sends nothing, and says so on screen. Verified with Playwright: zero network requests and zero non-GET requests from load through submit, at 390 and 1440.
- Validation: required fields, email and phone format, at least one location choice, at least one goal, consent checkbox. Errors are inline with `aria-invalid` and `aria-describedby`, plus a summary. Focus moves to the step heading on each step, to the first invalid field on error, and to the confirmation. Progress bar has `role=progressbar` with `aria-valuenow`. Enter advances. Honeypot field (`company_website`). No JavaScript: a `noscript` note points to phone and email.
- Going live later: set `SPOS_ONBOARDING_ENDPOINT` in `src/site_config.py` to an HTTPS URL, run `python3 src/build_pages.py`, commit. The wizard POSTs JSON (`business_name, venue_type, locations, pos, accounting, goals[], notes, contact_name, email, phone, role, consent, source, page, submittedAt`). Failure shows a retry screen with phone and email. Do this only after a privacy policy page exists and Dylan chooses where the data lands (HubSpot form, or a new SPOS intake API). The wizard fires `spos_wizard_start` and `spos_wizard_complete` to `dataLayer` only if GTM or GA4 is later enabled.

## What real one-click onboarding would need in the SPOS app (NOT built, NOT touched)
Today SPOS is a single-tenant internal tool: FastAPI and Jinja, file-based data (JSON, JSONL, YAML), two houses in `config/locations.yaml`, house keys hard-coded in several modules (till par in `cash.py`, `LOCATION = "varsity"` in `roadmap.py`), invite-only seats with per-house roles, Toast data arriving by rclone/SFTP export plus a daily cron, QuickBooks and Toast credentials from environment variables, Central time assumed.
1. **Tenancy.** An organization > locations > people model. Move from file-per-house to a real database (or strictly scoped per-tenant storage). Remove hard-coded house constants. Per-tenant config: timezone, dayparts, labor and cost targets, goals, modules enabled, branding.
2. **Auth and accounts.** Self-serve sign-up, email verification, organization creation, owner role, invites for GMs and silent partners, MFA for owners, session management, audit log, password reset. Keep today's invite-only roles as the permission model.
3. **POS connection.** Replace SFTP exports with an authorized API or OAuth connection (Toast partner access or equivalent), plus an adapter interface so a second POS can be added. Historical backfill, per-tenant schedules in a job queue instead of one cron, rate limits, and a visible connection health view (the existing Data health page is the seed).
4. **Accounting connection.** QuickBooks Online OAuth2 per tenant: Intuit app review, redirect flow, encrypted token storage and refresh, realm id, reconnect flow. Confirm what xtraCHEF exposes before promising invoice data to outside operators.
5. **Secrets.** Per-tenant encrypted secret store (KMS or equivalent) instead of environment variables.
6. **Billing and entitlements.** Subscription checkout, plan and module gating, trials, failed-payment handling, invoices and tax, webhooks. The page deliberately shows no prices until the model is decided.
7. **Provisioning flow.** Wizard answers create a lead; a human reviews; a "provision tenant" job creates the organization, seeds defaults from the answers (venue type, locations, POS, accounting, goals), enables the matching modules and emails the invite. Fully automatic provisioning only after the guardrails above exist.
8. **AI.** The router can use a local model today; multi-tenant needs cloud models with a data-handling agreement, per-tenant usage metering and cost caps, and an opt-in.
9. **Isolation of private areas.** The Plex PM pipeline, the 701 Foundation views, GTB and Plex intel, and owner-only personal pages must be removed from any tenant code path (flag-gated) before the first outside operator is invited.
10. **Legal and ops.** Terms, privacy policy, data export and deletion, backups, staging, monitoring, support tooling with audited impersonation.
**Practical first step that avoids the rewrite:** concierge onboarding with one deployed instance per operator (its own config and data directory), provisioned by a script from the wizard answers. That gives outside operators the real product while the multi-tenant work is planned.

## Business model (shape only, no numbers)
- Software: a subscription by venue and by module group (owner view, reviews and leads, signage and pre-shift), with the Toast and QuickBooks connection as the base.
- Services: guided onboarding by the Plex team (today's reality), then consulting and operations support from Plex Hospitality.
- Partnership: management partnership as a separate agreement, with SPOS included.
- Pricing page stays "Talk to us / see plans" until Dylan picks the model.

## Business plans
`/workspace/business-plans-2027/05-Plex-Hospitality-Business-Plan-2027.md` was used for positioning only (SPOS parity work, the shared-services idea). No financial figure, fee, margin or allocation from it appears anywhere on the site. The plan documents shared services among Plex's own venues; it does not describe an outside-operator program, so the operators offer is new positioning for Dylan to confirm.

## Protected content check (against the pre-v11 backup)
Forms, dialogs (both TREC), scripts, calculator and estimator sections, ND Firm #2864 and TREC link counts are identical on every pre-existing page. The new page's only form is the wizard. `growth.js` and the form logic in `app.js` are unchanged (one data string in the Hospitality flywheel panel was edited). No pricing, competitor, start-up or father-son wording on any new or edited page.

## Decisions left for Dylan
1. **Where wizard answers go,** and when to switch it from preview to live (HubSpot form or a new SPOS intake API). Needs a privacy policy page first.
2. **Is every "Live at Plex venues" module OK to publish?** Especially the AI assistant (only report drafting exists), cash, reviews and signage. Remove any you want private.
3. **The Loft.** The page says SPOS runs at Varsity and The Loft. The internal plan describes The Loft as still being brought to Varsity parity. Confirm the wording.
4. **Deek's.** It is listed as a Plex Hospitality brand (as before) but is not on SPOS, and the internal plan marks its ownership as TBD. Confirm how Plex Hospitality may describe its relationship to Deek's in the outside-operator pitch.
5. **Is Plex Hospitality ready to offer consulting, operations support and management partnerships to outsiders?** The copy is general and promises no outcomes. Confirm scope and who answers the phone.
6. **SPOS brand.** There is no SPOS logo asset in the Plex brand package. The page uses a typographic name and the SPOS brand colors from its own brand guide (blue #1E6CFF, light blue #8DB4FF, near-black #07090E). The app has PNG marks only (vector still open in its guide). Supply an SVG lockup if you want it in the header and footer.
7. **Pricing model and plan names** (the page shows none).
8. **Hospitality form routing.** The Strategy Conversation form has no operator or hospitality option, and existing forms were not changed. Operator CTAs use the office lines, email and the SPOS wizard. Consider adding an "Operator or silent partner" role to the form later.
9. **Domain.** Should SPOS live on its own domain eventually?
10. **First outside operator process:** concierge onboarding with a per-operator instance (above), or wait for multi-tenant?
