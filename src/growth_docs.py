"""Printable lead-magnet guides + internal marketing playbook (noindex). No invented market stats."""
from growth import ARROW, esc, btn
import growth as G
from growth_copy import MAGNETS, DISCLAIMER

def checklist(items): return '<ul class="g-check">' + ''.join(f'<li><span class="box" aria-hidden="true"></span><span>{i}</span></li>' for i in items) + '</ul>'
def ws(rows, cols=('Your number',)):
    hd = '<tr><th scope="col">Item</th>' + ''.join(f'<th scope="col">{c}</th>' for c in cols) + '</tr>'
    return '<div class="g-tw"><table class="g-ws">' + hd + ''.join('<tr><th scope="row">' + r + '</th>' + '<td></td>' * len(cols) + '</tr>' for r in rows) + '</table></div>'
def sec(n, t, inner): return f'<article class="g-doc-sec"><p class="g-k">{n}</p><h2 class="h3">{t}</h2>{inner}</article>'
def doc(kicker, title, intro, sections, cta):
    return f'''<section class="g-doc-hero dark"><div class="wrap"><p class="eyebrow">{kicker}</p><h1 class="display">{title}</h1><p class="lede">{intro}</p>
<div class="cta-row g-noprint"><button type="button" class="btn" data-print>Print or save as PDF {ARROW}</button>{cta}</div></div></section>
<section class="sec g-doc"><div class="wrap g-doc-wrap">{"".join(sections)}
{G.cycle_strip()}
<p class="g-fine">Educational guide from Plex Companies. Not legal, tax, appraisal, or investment advice; talk with your CPA or attorney about your situation. Plex Real Estate is a licensed real estate brokerage in Texas and North Dakota (North Dakota Real Estate Firm #2864).</p></div></section>'''

def owner_playbook():
    return doc('Free guide · Plex Real Estate', 'The Owner’s <em>3-Option</em> Playbook',
      'Sell retail, take an as-is cash offer, or hold and have it managed. Use this playbook to compare all three on one page before anyone asks you to sign anything.',
      [sec('How to use it', 'Start with your numbers, then compare paths', '<p>Fill in Step 1 with what you know today. Estimates are fine. Then work through each path and bring the completed comparison to any advisor, including us.</p>'),
       sec('Step 1', 'Know your starting point', ws(['Property address', 'Estimated value, as-is', 'Estimated value after light updates', 'Mortgage balance', 'Interest rate and remaining term', 'Monthly principal, interest, taxes, insurance, and HOA', 'Current or achievable monthly rent', 'Known repairs and condition notes', 'Your timeline', 'Your goal, in one sentence'])),
       sec('Step 2 · Path A', 'List retail on the open market', checklist(['Pricing grounded in recent comparable sales, not list prices', 'Prep, repairs, and staging before listing', 'Carrying costs while on the market: mortgage, utilities, taxes, insurance, HOA', 'Commissions, title, and closing costs (ask for them in writing)', 'Time to close, and the chance of renegotiation after inspection']) + '<p class="g-best"><b>Often fits</b> move-in-ready homes and owners with time to market.</p>'),
       sec('Step 2 · Path B', 'Take a fast as-is cash offer', checklist(['Speed and certainty of closing', 'No repairs, cleaning, or showings', 'Price reflects condition and the buyer’s risk', 'You choose the closing date', 'Confirm the buyer closes with its own funds, not by assigning your contract']) + '<p class="g-best"><b>Often fits</b> inherited homes, heavy repairs, tenant-occupied rentals, and tight timelines.</p>'),
       sec('Step 2 · Path C', 'Keep it and have it managed', checklist(['Achievable rent, plus a vacancy allowance you’re comfortable with', 'Management, leasing, and maintenance costs', 'Reserves for big-ticket items: roof, HVAC, water heater, appliances', 'Debt service at your current rate', 'Principal paydown and appreciation assumptions you’re comfortable with (talk with your CPA about taxes)']) + '<p class="g-best"><b>Often fits</b> owners with low-rate debt, strong rent, and a long-term view.</p>'),
       sec('Step 3', 'Compare side by side', ws(['Estimated gross', 'Costs to get there', 'Estimated net today (or position after 5 years for Hold)', 'Time until cash in hand', 'Effort required from you', 'Risk and uncertainty', 'Fit with your goal'], ('Retail', 'Cash', 'Hold'))),
       sec('Step 4', 'Questions to ask any advisor', checklist(['Which of these paths do you offer, and how are you paid on each?', 'What comparable sales and rent data support your numbers?', 'What would change your recommendation?', 'Who is accountable after the decision: the listing, the closing, or the management?', 'Are any affiliated relationships disclosed to me in writing?'])),
       sec('Next step', 'Want the numbers filled in for you?', '<p>In a Plex 3-Option Owner Wealth Review, we fill in this comparison for your property with a retail valuation, a written as-is cash offer, and a rental and management projection built on rents from doors Plex Property Management manages.</p>' + btn('../real-estate.html#intake', 'Request my 3-Option Review', 'dark'))],
      btn('../real-estate.html#intake', 'Get my numbers', 'ghost'))

def rent_vs_sell():
    return doc('Free report · Frisco / North Texas &amp; Grand Forks', 'Rent vs. sell: the <em>owner</em> worksheet',
      'A practical framework for deciding whether to rent out or sell a property in North Texas or the Grand Forks region. Your personalized numbers come in the 3-Option Review.',
      [sec('Part 1', 'Monthly hold math', ws(['A · Achievable monthly rent', 'B · Vacancy and credit-loss allowance (your %)', 'C · Management and leasing', 'D · Repairs and maintenance reserve', 'E · Capital reserve (roof, HVAC, appliances)', 'F · Property taxes (monthly)', 'G · Insurance (monthly)', 'H · HOA dues', 'I · Mortgage principal and interest', 'Monthly cash flow = A − B − C − D − E − F − G − H − I'])),
       sec('Part 2', 'Sell-today math', ws(['Expected sale price', 'Less prep and repairs', 'Less commissions and closing costs', 'Less mortgage payoff', 'Estimated net proceeds'])),
       sec('Part 3 · Frisco / North Texas', 'Local factors to check', checklist(['HOA leasing rules and rental restrictions in your community', 'Your annual appraisal notice and the protest deadline', 'Renter demand drivers: school district, commute, employers nearby', 'New-construction competition nearby (builder incentives can affect both rents and resale)', 'Insurance premiums and deductibles, including wind and hail coverage'])),
       sec('Part 3 · Grand Forks region', 'Local factors to check', checklist(['Leasing seasonality and when your lease ends', 'Winter readiness: snow removal responsibility, heating system, freeze protection', 'Renter demand drivers near UND and Grand Forks Air Force Base', 'If the property is in East Grand Forks, Minnesota rules apply instead of North Dakota rules', 'Utility responsibilities and seasonal operating costs'])),
       sec('Part 4', 'Decision signals', '<div class="g-two"><div><h3>Lean toward holding when…</h3>' + checklist(['Your rate is low relative to today’s market', 'Monthly cash flow is positive with realistic reserves', 'You’re comfortable with a long-term view', 'Someone else handles the day-to-day']) + '</div><div><h3>Lean toward selling when…</h3>' + checklist(['Cash flow is negative after reserves', 'Major repairs are coming due', 'You need the equity for another goal', 'Managing it is costing you time you don’t have']) + '</div></div>'),
       sec('Next step', 'Get this worksheet filled in for your address', '<p>In your 3-Option Review, Plex fills in Part 1 with actual achieved rents from doors Plex Property Management manages in your submarket, and Part 2 with a retail valuation and a written as-is cash offer.</p>' + btn('../real-estate.html#intake', 'Request my 3-Option Review', 'dark'))],
      btn('../real-estate.html#intake', 'Get my numbers', 'ghost'))

def rehab_checklist():
    csi = [('01 · General requirements', ['Supervision and project management', 'Permits, inspections, and temporary utilities', 'Dumpsters, cleaning, and site protection']),
           ('02 · Existing conditions', ['Demolition and haul-off', 'Hazardous materials survey where required']),
           ('03–05 · Concrete &amp; metals', ['Slab cutting, trenching, and patching for plumbing', 'Structural steel, lintels, and supports']),
           ('06 · Wood &amp; composites', ['Framing and blocking', 'Millwork, casework, and trim']),
           ('07 · Thermal &amp; moisture', ['Insulation and air sealing', 'Roofing and flashing', 'Sealants and waterproofing']),
           ('08 · Openings', ['Doors, frames, and hardware', 'Storefront, windows, and glazing']),
           ('09 · Finishes', ['Drywall and ceilings', 'Flooring and base', 'Paint and wall coverings', 'Tile']),
           ('10–12 · Specialties, equipment &amp; furnishings', ['Signage, restroom accessories, and lockers', 'Kitchen hood, walk-ins, and food-service equipment (restaurants)', 'Window treatments and fixed furnishings']),
           ('21–23 · Fire suppression, plumbing &amp; HVAC', ['Sprinkler modifications', 'Plumbing fixtures, grease trap, and water heater', 'HVAC units, ductwork, and controls']),
           ('26–28 · Electrical, communications &amp; safety', ['Panels, circuits, and lighting', 'Data, low-voltage, and security', 'Fire alarm and life-safety devices']),
           ('31–33 · Site work &amp; utilities', ['Grading, drainage, and flatwork', 'Exterior improvements and landscaping', 'Utility connections and taps'])]
    divs = ''.join(f'<h3 class="g-div">{d}</h3>' + ws(items, ('Included?', 'Budget')) for d, items in csi)
    return doc('Free checklist · Plex Contracting', 'Finish-out &amp; rehab <em>budget</em> checklist',
      'Budget by CSI division so nothing hides in a lump sum. Use it to shape scope before you ask for bids, and to compare bids line by line.',
      [sec('Part 1', 'Hard costs by CSI division', divs),
       sec('Part 2', 'Soft costs', ws(['Architecture and design', 'MEP engineering', 'Permit and plan-review fees', 'Impact and utility fees', 'Builder’s risk insurance', 'Financing and draw-inspection fees', 'Landlord review and work-letter requirements'], ('Included?', 'Budget'))),
       sec('Part 3', 'Contingency &amp; allowances', checklist(['Set a contingency percentage you’re comfortable with, shown as its own line', 'List every allowance with what it does and doesn’t cover', 'Agree on how unused contingency is handled', 'Price change orders in writing before the work happens'])),
       sec('Part 4', 'Draw schedule', checklist(['Draws tied to completed, inspectable work', 'Retainage terms written down', 'Lien waivers collected with each draw', 'Lender inspection timing built into the schedule'])),
       sec('Part 5', 'Schedule control', checklist(['Long-lead items identified and ordered early (equipment, HVAC, storefront, electrical gear)', 'Inspection milestones on the schedule', 'Weekly budget-to-actual and schedule report', 'A single accountable point of contact'])),
       sec('Part 6', 'Questions to ask before you sign', checklist(['Is the bid broken out by CSI division, or is it a lump sum?', 'Were major trades bid competitively and leveled?', 'What’s excluded?', 'How are change orders priced and approved?', 'Who manages the site day to day?'])),
       sec('Next step', 'Turn this checklist into a real budget', '<p>A Plex Scope &amp; Budget Session ends with a CSI-division budget, contingency, and a draw schedule your lender can follow.</p>' + btn('../contracting.html#bid', 'Book a Scope &amp; Budget Session', 'dark'))],
      btn('../contracting.html#bid', 'Book a session', 'ghost'))

def site_criteria():
    return doc('Free guide · Plex Development', 'Development <em>site</em> criteria',
      'What Plex Development evaluates in a site, what to include in a submission, and how the review works, for landowners, brokers, municipalities, and capital partners.',
      [sec('Part 1', 'What we evaluate', checklist(['Location and access: visibility, ingress and egress, proximity to employment and services', 'Size, shape, and topography', 'Zoning and entitlement path, including platting and variances', 'Utility availability and capacity: water, sewer, power, gas', 'Floodplain, drainage, and environmental conditions', 'Market fit, tested against rents Plex Property Management achieves on comparable doors', 'Cost to build, from a CSI-division budget by Plex Contracting', 'Capital structure and a realistic schedule', 'Alignment with municipal plans and community needs'])),
       sec('Part 2', 'What to include in a submission', checklist(['Address, parcel ID, or a map pin', 'Acreage or square footage', 'Survey and plat, if available', 'Title commitment, if available', 'Current zoning and any zoning letters', 'Environmental reports, if available', 'Utility letters or known capacity constraints', 'Asking price or terms, if known', 'Photos and any prior plans'])),
       sec('Part 3', 'How the review works', '<ol class="g-ol"><li>We screen the site against these criteria.</li><li>A Plex team member confirms details and requests any missing documents.</li><li>You get a straight answer on fit, and next steps if it pencils.</li></ol><p>Every submission gets a response.</p>'),
       sec('For municipalities &amp; brokers', 'Working together', '<p>We welcome early conversations about infill, housing, and commercial sites in North Texas and the Grand Forks region, including sites that need a creative entitlement path.</p>'),
       sec('For capital partners', 'Interest list', f'<p>Partners can join the Plex capital partner list to hear about future projects.</p><p class="g-disclaimer">{DISCLAIMER}</p>' + btn('../development.html#capital', 'Join the capital partner list', 'outline')),
       sec('Next step', 'Have a site in mind?', btn('../development.html#submit', 'Submit a site', 'dark'))],
      btn('../development.html#submit', 'Submit a site', 'ghost'))

GUIDES = [('guides/owner-3-option-playbook.html', 'owner-playbook', owner_playbook), ('guides/rent-vs-sell-worksheet.html', 'rent-vs-sell', rent_vs_sell),
          ('guides/rehab-budget-checklist.html', 'rehab-checklist', rehab_checklist), ('guides/development-site-criteria.html', 'site-criteria', site_criteria)]

# ============================================================== marketing playbook
BRANDS = [
 ('Plex Companies', 'index.html', 'One accountable team for the whole life of your real estate.',
  'The vertically integrated hub: management, brokerage, contracting, and development in Frisco / North Texas and Grand Forks, ND, operating since 2018.',
  'Owners and landlords with 1–20+ doors, investors, agents and brokers with landlord clients, landowners and builders.',
  'The handoff problem: three firms, three incentives, nobody accountable for the whole asset.',
  'Tell us where you stand → get one honest plan → let one team carry it out.',
  'Plex Strategy Conversation (3-step router form)', 'The Owner’s 3-Option Playbook', '“I am a…” audience router + flywheel explorer', 'Routes to each brand’s partner offer'),
 ('Plex Property Management', 'property-management.html', 'Property management, run by people who own property too.',
  'Leasing, rent collection, maintenance, compliance, and owner reporting for residential, multifamily, commercial, and industrial property, with a 24/7 owner portal. Operating since 2018. The full service site stays at plexpropertymanagement.com.',
  'Owners of apartment buildings and small commercial property in Collin, Denton, and Dallas counties; rental owners of every kind in Grand Forks, Fargo, West Fargo, and the greater Grand Forks area; out-of-area owners who want visibility.',
  'Owners who are tired of self-managing, or whose manager is not built for their kind of building.',
  'Share the property → meet your team → place the tenant → we manage the rest.',
  'Plex Strategy Conversation (goal: Lease and manage a property)', 'The Owner’s 3-Option Playbook', 'None', 'Handoffs to Real Estate, Contracting, Development, and Hospitality'),
 ('Plex Real Estate', 'real-estate.html', 'Three paths for your property. One honest recommendation.',
  'Owner-first brokerage that compares a retail sale, an as-is cash offer (via GuysThatBuy.com), and hold-and-manage (via Plex PM) on one page.',
  'Owner-occupants, landlords, heirs and estates, and tired landlords in Collin, Denton, and Dallas counties and in Grand Forks, Fargo, West Fargo, and greater Grand Forks.',
  'Advice tilted toward one answer: every advisor only sells their own path.',
  'Share the property → review your three numbers → choose your path.',
  '3-Option Owner Wealth Review', 'Frisco &amp; Grand Forks Rent-vs-Sell Report (+ Owner Playbook)', 'Owner Studio calculator → “Email me this analysis”', 'Agent referral partner signup (Agent Protection Guarantee)'),
 ('Plex Contracting', 'contracting.html', 'Open on schedule, with a budget you can see, line by line.',
  'Operator-built construction: CSI-line budgets, leveled bids, lender-ready draws, and weekly reporting from a team that owns and manages real estate.',
  'Restaurant and retail tenants, commercial landlords, residential custom-home clients, rehab investors, and portfolio owners needing CapEx.',
  'The black-box bid: lump sums, vague allowances, and change orders after the walls close.',
  'Book a Scope &amp; Budget Session → get a CSI-line budget → build with weekly reporting.',
  'Scope &amp; Budget Session', 'Finish-Out &amp; Rehab Budget Checklist', 'CSI estimator → “Send me this estimate”', 'Broker / tenant-rep referrals'),
 ('Plex Hospitality', 'hospitality.html', 'Neighborhood restaurants and bars, run to one standard.',
  'The operating arm of the Plex cycle: the company behind Varsity Ice House, The Loft Bar, and Deek’s Pizza. Proof that Plex runs real businesses on real property, and a partner for outside operators (consulting, operations support, management partnerships, Silent Partner OS).',
  'Guests of the venues; outside operators, owners, and silent partners; landlords with food-and-beverage space; future venue partners.',
  'Operations that drift: inconsistent standards behind every venue name.',
  'Each venue keeps its own name and character → Plex keeps the operation steady behind it → outside operators can work with the same team and tools.',
  'Venue addresses, phones, and hours (from each venue’s own site) on the Hospitality page; operator and partner inquiries go to the office lines or the Plex Strategy Conversation.', 'None', 'None', 'Finish-out and space handoffs to Contracting, Real Estate, and Development; Silent Partner OS onboarding'),
 ('Silent Partner OS', 'silent-partner-os.html', 'See your whole bar in one place.',
  'The operating system Plex built for its own venues: live owner numbers, leads and reviews, digital signage, pre-shift boards, and AI-written reports. Onboarding for outside operators is by request (preview mode: the wizard sends nothing until an endpoint is set in src/site_config.py).',
  'Independent bar and restaurant operators, and the owners and silent partners who are not in the building every night.',
  'Numbers scattered across the POS, invoices, the books, and spreadsheets, so owners hear about problems days late.',
  'Tell us about your venue (5-step wizard) → we connect your tools with you → see your numbers and the morning report.',
  'Silent Partner OS onboarding wizard', 'None', 'Onboarding wizard (placeholder endpoint)', 'Plex Hospitality partnerships and consulting'),
 ('Plex Development', 'development.html', 'Turn land and capital into stabilized assets, built to hold.',
  'Institutional discipline for ground-up and value-add residential and commercial projects, underwritten on Plex rents and costs and held long term.',
  'Landowners, land brokers, municipalities and EDCs, and capital partners (family offices, individuals, advisors).',
  'Pro forma fiction: optimistic rents, stale costs, and an exit that assumes everything goes right.',
  'Submit the site or your interest → get a straight answer → build and hold together.',
  'Submit a site', 'Development Site Criteria Guide', 'Pro Forma Studio → “Request the full underwriting”', 'Capital partner list (indication of interest only)'),
]
SEQ = {
 'Plex Companies': [
  ('SMS · within 5 minutes', '', 'Hi {first_name}, this is {rep_name} with Plex Companies. Thanks for reaching out about {goal}. Is now a good time for a quick call, or is later today better? Reply STOP to opt out.'),
  ('Email 1 · immediately', 'Your Plex request ({ref})', 'Hi {first_name},\n\nThanks for telling us about {goal} in {market}. Here’s what happens next: we route your request to the right Plex team, someone reviews your details, and you get a clear recommended next step, typically within one business day.\n\nWhile you wait, here’s the Owner’s 3-Option Playbook: {guide_link}\n\n{rep_name}\nPlex Companies · {office_phone}'),
  ('Email 2 · day 2', 'One team for the whole life of your property', 'Hi {first_name},\n\nMost owners juggle a broker, a contractor, and a manager. At Plex, one team handles brokerage, construction, management, and development, and real rents from the doors we manage inform every number we give you.\n\nIf it would help, reply with a good time and we’ll walk through your options.\n\n{rep_name}'),
  ('Email 3 · day 5', 'The question we get most', 'Hi {first_name},\n\n“Isn’t it a conflict when one company can sell, buy, or manage my property?” It’s a fair question. Our answer: we lay every path out side by side, in writing, with the trade-offs, and the decision stays yours. Any affiliated relationship is disclosed in writing.\n\nWant to see it for your property? {booking_link}\n\n{rep_name}'),
  ('Email 4 · day 10', 'Should we keep your file open?', 'Hi {first_name},\n\nI don’t want to clutter your inbox. Should I keep your file open, check back next quarter, or close it out? A one-word reply is perfect.\n\n{rep_name}')],
 'Plex Real Estate': [
  ('SMS · within 5 minutes', '', 'Hi {first_name}, {rep_name} at Plex Real Estate. I’m pulling comps and rent data for {address} for your 3-Option Review. When’s a good time for a 10-minute call to confirm a few details? Reply STOP to opt out.'),
  ('Email 1 · immediately', 'Your 3-Option Review for {address}', 'Hi {first_name},\n\nThanks for requesting your 3-Option Review. We’ll prepare three numbers side by side: a retail valuation, a written as-is cash offer, and a rental and management projection based on Plex PM rent data.\n\nTo speed things up, reply with any recent updates, known repairs, or lease details.\n\n{rep_name}\nPlex Real Estate · {office_phone}'),
  ('Email 2 · day 2', 'Retail, cash, or hold: how we compare them', 'Hi {first_name},\n\nEach path trades price, speed, and effort differently. Retail usually maximizes price but takes prep and time. Cash trades price for speed and certainty. Holding keeps the equity working while Plex PM handles the day-to-day. Your review puts real numbers on each.\n\n{booking_link}\n\n{rep_name}'),
  ('Email 3 · day 4', 'What could {address} rent for?', 'Hi {first_name},\n\nIf you’ve wondered whether to hold, the rent number matters most. We base it on achieved rents from doors we manage, not online estimates. Want us to include a full hold projection in your review?\n\n{rep_name}'),
  ('Email 4 · day 8', 'Not ready yet? Here’s the worksheet', 'Hi {first_name},\n\nIf you’re still weighing it, here’s our Rent-vs-Sell worksheet for Frisco and Grand Forks owners: {guide_link}. When you’re ready, we’ll fill it in for your address.\n\n{rep_name}'),
  ('Email 5 · day 14', 'Close the loop?', 'Hi {first_name},\n\nShould I keep your 3-Option file open, check back in a few months, or close it out? Just reply with whichever works.\n\n{rep_name}'),
  ('Agent partner · Email 1', 'Your Agent Protection Guarantee', 'Hi {first_name},\n\nThanks for joining the Plex referral partner program. Here’s how it works: when you refer a landlord to Plex Property Management, we manage the property. We don’t take the relationship. If that owner decides to sell, the listing goes back to you. The guarantee is issued in writing with every referral.\n\nGot a landlord client in mind? Reply with their first name and property area and we’ll take it from there.\n\n{rep_name}'),
  ('Agent partner · Email 2 · day 7', 'Who to refer (and who not to)', 'Hi {first_name},\n\nThe best referrals are landlords who are tired of self-managing, accidental landlords, and out-of-area owners. Buyers and sellers stay with you. Questions? Reply anytime.\n\n{rep_name}')],
 'Plex Contracting': [
  ('SMS · within 5 minutes', '', 'Hi {first_name}, {rep_name} with Plex Contracting. Got your {project_type} request. Can we set a 15-minute scope call? What day works this week? Reply STOP to opt out.'),
  ('Email 1 · immediately', 'Your Scope & Budget Session ({ref})', 'Hi {first_name},\n\nThanks for your request. To make the scope call productive, reply with anything you have: drawings, photos, the landlord work letter or lease exhibit, and your target opening or move-in date.\n\nNext: a scope call, a site walk, then a CSI-division budget, contingency, and draw schedule.\n\n{rep_name}\nPlex Contracting · {office_phone}'),
  ('Email 2 · day 2', 'How to read a CSI-line budget', 'Hi {first_name},\n\nA CSI-line budget breaks your project into standard divisions, from general requirements to finishes to MEP, so you can see exactly where the money goes and compare bids line by line. Here’s our checklist version: {guide_link}\n\n{rep_name}'),
  ('Email 3 · day 5', 'Why the lowest bid can cost more', 'Hi {first_name},\n\nA low lump-sum number can hide exclusions and allowances that come back as change orders. We level bids by trade so you compare like with like before you sign.\n\nReady to schedule your site walk? {booking_link}\n\n{rep_name}'),
  ('Email 4 · day 10', 'Ready when you are', 'Hi {first_name},\n\nWhenever the timing is right, we’re here. Should I check back next month, or close out your request for now?\n\n{rep_name}')],
 'Plex Development': [
  ('SMS · within 5 minutes', '', 'Hi {first_name}, {rep_name} with Plex Development. Thanks for submitting {site}. We’re screening it against our criteria. Can we schedule a short call to confirm a few details? Reply STOP to opt out.'),
  ('Email 1 · immediately', 'We received your site submission', 'Hi {first_name},\n\nThanks for submitting {site}. To speed up our review, reply with any of the following you have: survey or plat, title commitment, zoning letters, environmental reports, utility letters, and asking terms.\n\nOur site criteria guide: {guide_link}\n\n{rep_name}\nPlex Development · {office_phone}'),
  ('Email 2 · day 3', 'How we underwrite, and why it protects you', 'Hi {first_name},\n\nWe underwrite on rents Plex Property Management actually achieves and costs Plex Contracting actually pays. That way the number we discuss reflects what we know, and diligence items are spelled out up front.\n\n{rep_name}'),
  ('Email 3 · when screened', 'Our answer on {site}', 'Hi {first_name},\n\n[FIT] Your site fits our criteria. Next step: a feasibility conversation. Here are a few times: {booking_link}\n[NOT A FIT] Thanks for thinking of us. This site doesn’t fit our current criteria because {reason}. We’ll keep it on file and reach out if that changes.\n\n{rep_name}'),
  ('Capital partner · Email 1', 'Thanks for joining the Plex capital partner list', 'Hi {first_name},\n\nThanks for your interest in Plex Development. We’ll be in touch to learn about your goals. When a project is available, eligible partners receive offering documents directly.\n\nIndication of interest only. This email is not an offer to sell, or a solicitation of an offer to buy, any security.\n\n{rep_name}'),
  ('Capital partner · Email 2 · day 7', 'How Plex Development thinks about risk', 'Hi {first_name},\n\nOur approach: underwrite on real operating data, keep a long-term ownership bias, and keep one team accountable from site to stabilization. Happy to walk through it on a call.\n\nNot an offer to sell securities. Any offering will be made only through definitive offering documents.\n\n{rep_name}')],
}
CHANNELS = [
 ('Google Local Services Ads (where eligible)', 'Owners and landlords searching locally', '3-Option Review / Strategy Conversation', 'real-estate.html#intake, index.html#start', 'google / lsa / {brand}-{offer}-{market}-{yyyymm}'),
 ('Google Search', 'High-intent searches: sell vs. rent, property management, finish-out contractor, land buyers (Frisco, DFW, Grand Forks)', 'Primary offer per brand', 'Matching brand page, anchored to form', 'google / cpc / {brand}-{offer}-{market}-{yyyymm}'),
 ('Postcard + pURL direct mail', 'Absentee owners, landlords, heirs (lists to be sourced)', '3-Option Review + Rent-vs-Sell Report', 'real-estate.html?ref={CODE}#intake', 'mail / postcard / re-3option-{market}-{yyyymm} + ref={CODE}'),
 ('Agent referral outreach', 'Agents and brokers with landlord clients', 'Agent referral partner program', 'real-estate.html?code={AGENT}#partner', 'partner / referral / re-agent-{market}-{yyyymm} + code={AGENT}'),
 ('LinkedIn (organic + paid)', 'Capital partners, family offices, municipalities, commercial tenants', 'Capital partner list / Submit a site / Scope session', 'development.html#capital, contracting.html#bid', 'linkedin / paid-social / {brand}-{offer}-{yyyymm}'),
 ('SEO pages + guides', 'Owners researching options; landowners; tenants planning a finish-out', 'Lead magnets', 'Brand pages + /guides/', 'organic (auto)'),
 ('Plex PM owner base', 'Current Plex PM owners (existing relationships)', 'Cross-sell: 3-Option Review, CapEx, development', 'Brand pages with ?ref=pm-{segment}', 'email / owner-newsletter / flywheel-{offer}-{yyyymm}'),
 ('Google Business Profiles', 'Local searchers in Frisco and Grand Forks', 'Call or primary offer', 'index.html with UTM', 'google / gbp / {office}'),
]
KPIS = [('Sessions', 'Visits to brand pages', 'GA4'), ('Leads (total)', 'All submitted forms (primary, magnet, hand-off, partner)', 'CRM / localStorage export until wired'),
        ('Leads by tier', 'Hot / warm / nurture counts', 'lead_tier field'), ('Cost per lead', 'Channel spend ÷ leads', 'Ad platforms + CRM'),
        ('Speed-to-lead', 'Median minutes from submit to first human touch', 'CRM activity log'), ('Contact rate', 'Leads reached ÷ leads', 'CRM'),
        ('Booked reviews / sessions', 'Reviews, scope sessions, site calls booked', 'Calendar / CRM'), ('Show rate', 'Held ÷ booked', 'Calendar / CRM'),
        ('Close rate', 'Won ÷ held', 'CRM'), ('Pipeline value', 'Open opportunity value', 'CRM'),
        ('Magnet downloads', 'download_magnet events', 'GA4'), ('Calculator → lead', 'Hand-off leads ÷ calculator_used', 'GA4'),
        ('Partner referrals', 'Agent and broker referrals received', 'CRM'), ('Cross-division referrals', 'Leads passed between Plex divisions', 'CRM')]
SUPPLY = ['Optional: client stories or case studies, only with written permission and verified numbers. Until then the pages show only verifiable proof points (operating since 2018, offices in Frisco and Grand Forks, Texas and North Dakota licensure) and no testimonials',
          'Verified numbers for any added proof: doors managed, projects completed, outcomes, dates, and sources',
          'HubSpot portal ID, region, and form GUIDs per form (co-start, re-intake, re-partner, con-bid, dev-submit, dev-capital, magnet, handoff-*): enter them in src/site_config.py. All blank today, so nothing fires',
          'SMS-capable phone number and texting platform, with TCPA consent workflow confirmed by counsel',
          'GA4 measurement ID or GTM container ID: enter in src/site_config.py (blank today), plus a privacy policy page before any tracking goes live',
          'Optional calendar booking link. Until then every booking CTA, and the {booking_link} merge field in the drafts, points to the contact form on each page (real-estate.html#intake, contracting.html#bid, development.html#submit, index.html#start)',
          'Rep names and routing rules per brand and market',
          'Production domain and canonical URLs (currently the GitHub Pages preview)',
          'Counsel review of the capital partner language and the agent referral terms',
          'Direct-mail list source and budget; ad budgets per channel']

def points_table():
    rows = ''; seen = set()
    for fid, brand, q, opt, pts in G.SCORING:
        if (fid, q, opt) in seen: continue
        seen.add((fid, q, opt))
        rows += f'<tr><td>{fid}</td><td>{q}</td><td>{opt}</td><td class="num">+{pts}</td></tr>'
    return f'<div class="g-tw g-scroll"><table class="g-ws g-pts"><tr><th scope="col">Form</th><th scope="col">Question</th><th scope="col">Answer</th><th scope="col">Points</th></tr>{rows}</table></div>'

def marketing():
    stories = ''.join(f'''<article class="g-brand rv"><p class="g-k">{n}</p><h3>{one}</h3><dl>
<dt>Positioning</dt><dd>{pos}</dd><dt>Ideal customer</dt><dd>{icp}</dd><dt>Villain</dt><dd>{vil}</dd><dt>Plan</dt><dd>{pl}</dd>
<dt>Primary offer</dt><dd>{off}</dd><dt>Lead magnet</dt><dd>{mag}</dd><dt>Tool</dt><dd>{tool}</dd><dt>Partner offer</dt><dd>{part}</dd></dl>
<a class="link" href="{href}">Open page</a></article>''' for n, href, one, pos, icp, vil, pl, off, mag, tool, part in BRANDS)
    stack = ''.join(f'<tr><th scope="row">{n}</th><td>{off}</td><td>{mag}</td><td>{tool}</td><td>{part}</td></tr>' for n, href, one, pos, icp, vil, pl, off, mag, tool, part in BRANDS)
    funnel = ['Traffic<small>LSA · Search · pURL mail · agents · LinkedIn · SEO · Plex PM owners</small>', 'Landing page<small>Story-led brand page, UTM + pURL captured</small>',
              'Engage<small>Router · calculator · guide · FAQ</small>', 'Capture<small>Multi-step form · hand-off · gated guide · partner signup</small>',
              'Score<small>Hot ≥ 60 · Warm 30–59 · Nurture &lt; 30</small>', 'Follow up<small>SMS + email sequences, human call</small>',
              'Booked review<small>3-Option Review · Scope session · Site call</small>', 'Win<small>Listing · cash close · management · contract · deal</small>',
              'Flywheel<small>Cross-sell to the next Plex division</small>']
    fl = ''.join(f'<li><span class="g-n">{i+1:02d}</span><b>{s}</b></li>' for i, s in enumerate(funnel))
    seqs = ''
    for b, items in SEQ.items():
        it = ''.join(f'<details class="g-q"><summary><span>{w}{(" · “" + esc(s) + "”") if s else ""}</span><i aria-hidden="true"></i></summary><div class="g-a"><pre class="g-pre">{esc(body)}</pre></div></details>' for w, s, body in items)
        seqs += f'<h3 class="g-div">{b}</h3><div class="g-faq-list">{it}</div>'
    ch = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td><td><code>{e}</code></td><td class="blank"></td><td class="blank"></td></tr>' for a, b, c, d, e in CHANNELS)
    kp = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td>' + '<td class="blank"></td>' * 5 + '</tr>' for a, b, c in KPIS)
    events = [('view_offer', 'An offer (form, router, guide, toast, exit modal) enters view or opens', 'offer, slug, placement, form_id'), ('start_form', 'First interaction with a multi-step form', 'form_id, brand, offer'),
              ('step_n', 'Each step reached (step_1, step_2, step_3)', 'form_id, step'), ('submit_lead', 'Any lead stored', 'form_id, brand, lead_tier, lead_score'),
              ('download_magnet', 'Gated guide unlocked', 'slug, lead_tier'), ('calculator_used', 'First interaction with a calculator', 'tool'),
              ('router_select', '“I am a…” choice', 'persona'), ('cta_click', 'Sticky bar CTA', 'placement')]
    ev = ''.join(f'<tr><th scope="row"><code>{a}</code></th><td>{b}</td><td><code>{c}</code></td></tr>' for a, b, c in events)
    sup = ''.join(f'<li><span class="box" aria-hidden="true"></span><span>{s}</span></li>' for s in SUPPLY)
    return f'''<section class="g-doc-hero dark"><div class="wrap"><p class="eyebrow">Internal · noindex · draft for Dylan</p><h1 class="display">Plex growth <em>playbook</em></h1>
<p class="lede">The story and the system for each Plex brand: positioning, offers, funnel, scoring, follow-up, channels, attribution, and the weekly scorecard. Targets are intentionally blank. Fill them in with real numbers only.</p></div></section>
<section class="sec g-doc"><div class="wrap g-doc-wrap g-wide">
{sec("01", "North star: the Plex Flywheel", "<p>The cycle, in order: find and acquire (Plex Real Estate) → build out (Plex Contracting) → entitle (Plex Development) → run the asset (Plex Property Management, the cash-flow anchor) → operate venues (Plex Hospitality, the operating arm and proof that we run real businesses on real property) → back to Real Estate. Every page tells the customer-as-hero story with Plex as the guide, captures intent with a multi-step form, scores it, and routes it to the next division when goals change.</p>" + G.cycle_strip("The five companies, in order."))}
{sec("02", "Brand stories", f'<div class="g-brands">{stories}</div>')}
{sec("03", "Offer stack", f'<div class="g-tw"><table class="g-ws"><tr><th scope="col">Brand</th><th scope="col">Direct offer</th><th scope="col">Lead magnet</th><th scope="col">Tool hand-off</th><th scope="col">Partner offer</th></tr>{stack}</table></div>')}
{sec("04", "Funnel map", f'<ol class="g-funnel">{fl}</ol>')}
{sec("05", "Lead scoring rules", f'<p>Score = sum of answer points + {G.PHONE_PTS} if a valid phone is given. Calculator hand-off leads start at 30 (they’ve engaged with a tool). Tiers: <b>Hot ≥ {G.TIERS["hot"]}</b> · <b>Warm {G.TIERS["warm"]}–{G.TIERS["hot"]-1}</b> · <b>Nurture &lt; {G.TIERS["warm"]}</b>. Timeline answers carry the most weight by design. Points live in the HTML as <code>data-pts</code>; adjust there after reviewing real close rates.</p><ul class="g-ticks"><li><b>Hot:</b> principal call; speed-to-lead target ____ minutes</li><li><b>Warm:</b> advisor call within ____ hours + nurture sequence</li><li><b>Nurture:</b> guide + email sequence; re-score on any new activity</li></ul>{points_table()}')}
{sec("06", "Follow-up sequences (drafts, not sent)", f'<p>Merge fields in braces. SMS only with express consent (consent copy is on every form). Every email needs an unsubscribe link and the office address once wired to HubSpot.</p>{seqs}')}
{sec("07", "Channel plan", f'<div class="g-tw g-scroll"><table class="g-ws"><tr><th scope="col">Channel</th><th scope="col">Audience</th><th scope="col">Offer</th><th scope="col">Landing</th><th scope="col">UTM convention</th><th scope="col">Owner</th><th scope="col">Monthly budget</th></tr>{ch}</table></div>')}
{sec("08", "Attribution &amp; events", f'<p>Stored in <code>localStorage</code>: <code>plex_attr</code> (first touch, last touch, UTM, pURL <code>?ref=</code>/<code>?code=</code>, referrer, landing page, sessions), <code>plex_leads</code> (last 50 submissions with scores, attribution, and calculator snapshots), and <code>plex_persona</code> (router choice). Every submission carries the attribution object. Events go to <code>window.dataLayer</code> for GA4/GTM. Nothing is sent anywhere until IDs are entered in <code>src/site_config.py</code> (see section 11).</p><div class="g-tw"><table class="g-ws"><tr><th scope="col">Event</th><th scope="col">When</th><th scope="col">Parameters</th></tr>{ev}</table></div><p><b>CRM hook:</b> <code>sendToCRM()</code> in <code>growth.js</code> has the <code>// TODO: wire to HubSpot form endpoint</code> marker.</p>')}
{sec("09", "Weekly KPI dashboard spec", f'<div class="g-tw g-scroll"><table class="g-ws"><tr><th scope="col">Metric</th><th scope="col">Definition</th><th scope="col">Source</th><th scope="col">Companies</th><th scope="col">Real Estate</th><th scope="col">Contracting</th><th scope="col">Development</th><th scope="col">Target</th></tr>{kp}</table></div><p>Review weekly: leads by tier and channel, speed-to-lead, booked reviews, and close rate. Targets are blank on purpose; set them from your own baseline after four weeks.</p>')}
{sec("10", "Compliance guardrails", '<ul class="g-ticks"><li>No invented stats, testimonials, reviews, client names, awards, or case-study numbers</li><li>TREC Information About Brokerage Services and Consumer Protection Notice linked in every footer</li><li>North Dakota Real Estate Firm #2864 and Equal Housing Opportunity in footers and print</li><li>Use the REALTOR® marks only as permitted by membership; never as a generic term</li><li>Capital partner materials: indication of interest only, not an offer to sell securities; counsel review before any outreach</li><li>SMS: express written consent, STOP opt-out, quiet hours</li></ul>')}
{sec("11", "What Dylan needs to supply", f'<ul class="g-check">{sup}</ul>')}
</div></section>'''

# which brand identity each guide is presented under (matches the eyebrow on each guide)
GUIDE_BRAND = {'owner-playbook': 'Real Estate', 'rent-vs-sell': 'Real Estate', 'rehab-checklist': 'Contracting', 'site-criteria': 'Development'}
def build(shell):
    for path, slug, fn in GUIDES:
        m = MAGNETS[slug]
        shell(path, f'{m["title"]} | Plex Companies', m['desc'], fn(), robots='noindex, follow', sub=GUIDE_BRAND[slug])
    shell('marketing/index.html', 'Plex Growth Playbook (internal)', 'Internal marketing playbook for Plex Companies.', marketing(), robots='noindex, nofollow')
