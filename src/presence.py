"""v10 company presence layer.

1. add_market_section(b, co): the "Who we serve in each market" section on the Real Estate, Contracting and
   Development pages (positioning per market, what is available there, the local office, and the right form).
2. build(shell, logo_img): the Property Management page (property-management.html) and the Hospitality page
   (hospitality.html), each a full company presence: positioning, services, how it works, proof, flywheel
   handoffs, FAQs, and calls to action wired to the EXISTING forms.

Rules carried from earlier stages: no pricing or fee numbers, no plan financials, no competitors, no invented
people, phones, addresses, hours or stats. Every venue phone and hour below is copied from that venue's own
website (fetched 7 Dec 2026). Property management facts come from plexpropertymanagement.com; the niche
positioning comes from Dylan's own positioning document (shareable copy only, no financials, no fees).
Company-age wording stays factual: Plex has operated since 2018."""
from growth import (ARROW, btn, head, faq, faq_ld, cross, contact_strip, proofbar, plan, jsonld, esc, BASE_URL,
                    ORG, offices, FRISCO, GF, insert_after_section)
import markets as MK

PM_SITE = 'https://plexpropertymanagement.com'
START = 'index.html#start'

# --------------------------------------------------------------------------- by-market section (RE / CON / DEV)
BYM = {
 're': dict(
   h2='Who Plex Real Estate serves in <em>each market</em>.',
   lede='One owner-first approach in two licensed markets. Pick the one where your property is, and the same three-option review follows.',
   nt=dict(who='Owners, investors, and agents with property in Frisco and across North Texas.',
           pts=['Compare a retail sale, an as-is cash offer, and holding with Plex management, side by side.',
                'Texas brokerage with the required Texas Real Estate Commission disclosures in the footer.',
                'Investor desk and agent referral partner program, run from the Frisco office at The Star.'],
           cta=('#intake', 'Get my 3-Option Review'), hint='On the intake form, choose <b>Frisco / North Texas</b> under Market.'),
   nd=dict(who='Owners, investors, and agents with property in Grand Forks, Fargo, West Fargo, and the greater Grand Forks area.',
           pts=['The same three-option review: retail sale, as-is cash offer, or hold and manage.',
                'North Dakota brokerage, with the licensing disclosure in the footer.',
                'Investor desk and agent referral partner program, run from the downtown Grand Forks office.'],
           cta=('#intake', 'Get my 3-Option Review'), hint='On the intake form, choose <b>Grand Forks, ND</b> under Market and enter your Fargo or West Fargo address.')),
 'con': dict(
   h2='Who Plex Contracting builds for in <em>each market</em>.',
   lede='The same line-by-line budget and weekly reporting in both markets, with a local team and a local office behind it.',
   nt=dict(who='Restaurant and retail tenants, commercial landlords, homeowners, and rehab investors in Frisco and North Texas.',
           pts=['Restaurant and commercial tenant finish-outs.',
                'Custom homes, rehabs, and portfolio CapEx and turns.',
                'A CSI-line budget, leveled bids, and a draw schedule before you commit. Local office at The Star in Frisco.'],
           cta=('#bid', 'Book a Scope &amp; Budget Session'), hint='On the session form, choose <b>Frisco / North Texas</b> under Market.'),
   nd=dict(who='Restaurant and commercial tenants, landlords, homeowners, and investors in Grand Forks, Fargo, West Fargo, and the region.',
           pts=['Restaurant and commercial tenant finish-outs. Plex also operates restaurants and bars in North Dakota through Plex Hospitality.',
                'Custom homes, rehabs, and portfolio CapEx and turns.',
                'A CSI-line budget, leveled bids, and a draw schedule before you commit. Local office in downtown Grand Forks.'],
           cta=('#bid', 'Book a Scope &amp; Budget Session'), hint='On the session form, choose <b>Grand Forks, ND</b> under Market and enter your Fargo or West Fargo address.')),
 'dev': dict(
   h2='Who Plex Development works with in <em>each market</em>.',
   lede='Land owners, capital partners, municipalities, and brokers: the same underwriting standard in both markets.',
   nt=dict(who='Land owners, capital partners, municipalities, and brokers in Frisco and North Texas.',
           pts=['Sites reviewed against real Plex Property Management rents and Plex Contracting costs.',
                'Residential and commercial projects: ground-up, repositioning, and build-to-hold.',
                'A land partner path and a capital partner list, run from the Frisco office at The Star.'],
           cta=('#submit', 'Submit a site'), hint='On the site form, choose <b>North Texas</b> under Market.'),
   nd=dict(who='Land owners, capital partners, municipalities, and brokers in Grand Forks, Fargo, West Fargo, and the region.',
           pts=['Sites reviewed against real Plex Property Management rents and Plex Contracting costs.',
                'Residential and commercial projects: ground-up, repositioning, and build-to-hold.',
                'A land partner path and a capital partner list, run from the downtown Grand Forks office.'],
           cta=('#submit', 'Submit a site'), hint='On the site form, choose <b>Grand Forks region</b> under Market.')),
}

def _mk_card(i, mk, d):
    m = MK.MARKETS[mk]
    return (f'<article class="pr-mk rv d{i}"><p class="g-k">Market {m["num"]} · {m["badge"]}</p><h3>{m["name"]}</h3>'
            f'<p class="pr-who">{d["who"]}</p><ul>{"".join(f"<li>{p}</li>" for p in d["pts"])}</ul>'
            f'<p class="pr-office">{m["city"]} office · <a href="tel:{m["office"][3]}">{m["office"][2]}</a></p><p class="pr-hint">{d["hint"]}</p>'
            f'<div class="pr-mk-cta"><a class="btn dark sm" href="{d["cta"][0]}">{d["cta"][1]} {ARROW}</a>'
            f'<a class="go" href="{m["path"]}">{m["name"]} market {ARROW}</a></div></article>')

def market_section(co):
    d = BYM[co]
    cards = _mk_card(0, 'nt', d['nt']) + _mk_card(1, 'nd', d['nd'])
    return (f'<section class="sec paper pr-bym" id="by-market" aria-labelledby="bym-h"><div class="wrap">'
            f'{head("§", "By market", d["h2"], d["lede"]).replace("<h2 ", "<h2 id=\"bym-h\" ")}'
            f'<div class="pr-mk-grid">{cards}</div></div></section>')

def add_market_section(b, co):
    return insert_after_section(b, 'id="story"', market_section(co))

# --------------------------------------------------------------------------- shared page parts
def _hero(kicker, h1, lede, ctas, aside):
    return (f'<section class="mk-hero dark pr-hero"><div class="wrap mk-hero-in"><div class="mk-hero-copy"><p class="eyebrow">{kicker}</p>'
            f'<h1 class="display">{h1}</h1><p class="lede">{lede}</p><div class="cta-row">{ctas}</div></div>{aside}</div></section>')

def _band(proof_key, extra_cls=''):
    return f'<section class="sec tight pr-proof"><div class="wrap">{proofbar(proof_key)}</div></section>'

def _svc_grid(items):
    c = ''.join(f'<article class="pr-svc-card rv d{i % 3}"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{p}</p></article>' for i, (t, p) in enumerate(items))
    return f'<div class="pr-svc-grid{" c4" if len(items) == 4 else ""}">{c}</div>'

def _ph(text):
    return f'<p class="pr-ph"><b>Placeholder</b> {text}</p>'

def _ext(href, text, cls='btn ghost'):
    return f'<a class="{cls}" href="{href}" rel="noopener">{text} {ARROW}</a>'

def _head_extra(path, title, desc, key, ld, faq_items):
    img = f'{BASE_URL}assets/brand/{key}-og.jpg'; url = BASE_URL + path
    return (f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="Plex Companies">'
            f'<meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">'
            + jsonld(ld + [faq_ld(faq_items)]))

# --------------------------------------------------------------------------- PROPERTY MANAGEMENT
PM_NT_CITIES = ['Frisco', 'Plano', 'Prosper', 'McKinney', 'Allen', 'Celina', 'Carrollton', 'The Colony', 'Little Elm', 'Lewisville', 'Denton', 'Flower Mound']
PM_FAQ = [
 ('What kinds of property do you manage?', 'Residential (single-family homes, condos, and 2–4 unit properties), multifamily (apartment buildings from 5 units up), commercial (office, retail, and flex space), and industrial (warehouses, shop buildings, and NNN industrial).'),
 ('Where do you manage property?', 'In North Texas, Collin, Denton, and Dallas counties from the Frisco office at The Star. In North Dakota, Grand Forks, Fargo, West Fargo, and the greater Grand Forks area from the downtown Grand Forks office, with commercial management across the Red River Valley.'),
 ('How do I get started?', 'Start a conversation, choose “Lease and manage a property” as your goal, and tell us the property type and market. A member of the Plex team typically replies within one business day to review the property, the rent range, and a plan. Or call the Frisco or Grand Forks office.'),
 ('How will I see what is happening with my property?', 'Through the 24/7 owner portal: statements, payments, and portfolio oversight in one place, whether you own one property or many. That is especially useful for owners who live out of the area.'),
 ('What does management cost?', 'It depends on the property class and the market, so fees are covered in writing before you commit. The first conversation comes with no obligation.'),
 ('Can Plex also help me renovate, sell, or build?', 'Yes. Plex Contracting can scope and budget renovations and turns, Plex Real Estate can compare a sale, a cash offer, and holding, and Plex Development works with owners on sites. Any relationship between Plex companies on a transaction is disclosed to you in writing.'),
]

def pm_body():
    off = (f'<aside class="mk-office pr-offices" aria-label="Plex Property Management offices"><p class="g-k">Two local offices</p><h2>Frisco and Grand Forks</h2>'
           f'<address><b>Frisco, TX</b><br>5 Cowboys Way #300, Frisco, TX 75034<br>At The Star<br><a class="mk-tel sm" href="tel:+14692244515">(469) 224-4515</a></address>'
           f'<address><b>Grand Forks, ND</b><br>510 N Washington St, Suite 4, Grand Forks, ND 58203<br><a class="mk-tel sm" href="tel:+17013569909">(701) 356-9909</a></address>'
           f'<p class="mk-sub">Toll-free <a href="tel:+18889099718">(888) 909-9718</a></p></aside>')
    hero = _hero('Plex Property Management · Since 2018',
                 'Property management, run by people who <em>own property too</em>.',
                 'Leasing, rent collection, maintenance, compliance, and owner reporting for residential, multifamily, commercial, and industrial property in North Texas and North Dakota. Plex owns commercial buildings and operates businesses inside them, and manages every property type for other owners to the same standard.',
                 btn(START, 'Request a management review') + _ext(PM_SITE, 'Visit plexpropertymanagement.com'), off)
    # positioning by market
    nt_chips = ''.join(f'<span>{c}</span>' for c in PM_NT_CITIES) + '<span>and more</span>'
    nd_chips = ''.join(f'<span>{c}</span>' for c in ['Grand Forks', 'Fargo', 'West Fargo', 'Greater Grand Forks area', 'Red River Valley (commercial)'])
    def card(i, mk, who, pts, chips, hint):
        m = MK.MARKETS[mk]
        return (f'<article class="pr-mk rv d{i}"><p class="g-k">Market {m["num"]} · {m["badge"]}</p><h3>{m["name"]}</h3><p class="pr-who">{who}</p>'
                f'<ul>{"".join(f"<li>{p}</li>" for p in pts)}</ul><div class="chips pr-chips">{chips}</div>'
                f'<p class="pr-office">{m["city"]} office · <a href="tel:{m["office"][3]}">{m["office"][2]}</a></p><p class="pr-hint">{hint}</p>'
                f'<div class="pr-mk-cta"><a class="btn dark sm" href="{START}">Request a management review {ARROW}</a><a class="go" href="{m["path"]}">{m["name"]} market {ARROW}</a></div></article>')
    pos = (f'<section class="sec paper pr-bym" id="positioning" aria-labelledby="pmp-h"><div class="wrap">'
           f'{head("01", "Who we serve", "Built for the buildings that need <em>real</em> attention.", "Plex manages every property type. In each market, the focus is where an owner’s thinking and a local team make the biggest difference.").replace("<h2 ", "<h2 id=\"pmp-h\" ")}'
           f'<div class="pr-mk-grid">'
           + card(0, 'nt', 'Owners of apartment buildings and small commercial property across Collin, Denton, and Dallas counties.',
                  ['Focus: 5–49 unit apartment buildings and small commercial (strip retail, flex, shop, and single-tenant industrial).',
                   'Investors with several houses or 2–4 unit properties are welcome too.',
                   'Owners who live out of the area see everything in the owner portal.'], nt_chips,
                  'On the form, choose <b>Frisco / North Texas</b> as the market and <b>Lease and manage a property</b> as the goal.')
           + card(1, 'nd', 'Rental owners in Grand Forks, Fargo, West Fargo, and the greater Grand Forks area.',
                  ['Every kind of rental: houses, 2–4 unit properties, small apartment buildings, and commercial across the Red River Valley.',
                   'A local team in the downtown Grand Forks office for leasing, maintenance, and day-to-day care.',
                   'Maintenance planned around North Dakota seasons, with the owner portal for owners who are out of town.'], nd_chips,
                  'On the form, choose <b>Grand Forks, ND</b> as the market and <b>Lease and manage a property</b> as the goal.')
           + '</div></div></section>')
    svc = _svc_grid([
        ('Leasing and tenant placement', 'Marketing, showings, and tenant screening (credit, background, income, and rental history), with compliant leases. You review the candidates and choose with confidence.'),
        ('Rent collection and reporting', 'Rent collection, owner statements, and financial reporting, available any time in the 24/7 owner portal.'),
        ('Maintenance and vendors', 'Maintenance requests, vendor coordination, and tenant communication handled by the local team. Turns and repairs can run through Plex Contracting.'),
        ('Compliance and fair housing', 'Leases, notices, and daily operations handled with fair housing and local rules in mind. Plex is an Equal Housing Opportunity business.'),
        ('Multifamily and commercial operations', 'Building-level operations for apartments and for office, retail, flex, and industrial property: lease administration, recoveries, and owner reporting.'),
        ('Renovation and capital planning', 'When a building needs more than upkeep, Plex Contracting scopes and budgets the work line by line, so capital decisions are made with real numbers.'),
    ])
    types = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in [
        ('Residential', 'Single-family homes, condos, and 2–4 unit properties.'),
        ('Multifamily', 'Apartment buildings from 5 units up.'),
        ('Commercial', 'Office, retail, and flex space.'),
        ('Industrial', 'Warehouses, shop buildings, and NNN industrial.')])
    svc_s = (f'<section class="sec pr-svc" id="services" aria-labelledby="pms-h"><div class="wrap">'
             f'{head("02", "Services", "Everything the property needs, <em>in one place</em>.", "One local team and one owner portal for the whole life of the lease.").replace("<h2 ", "<h2 id=\"pms-h\" ")}'
             f'{svc}<ul class="pr-types rv" aria-label="Property types we manage">{types}</ul></div></section>')
    pl = plan('03', 'How it works', 'Four steps from <em>first call</em> to a managed property.',
              [('Owners who own too', 'Plex owns commercial buildings and operates businesses inside them, so advice comes from the owner’s side of the table.'),
               ('One portal, one picture', 'A 24/7 owner portal for statements, payments, and portfolio oversight, for one property or many.'),
               ('Construction on call', 'Turns, repairs, and capital work can run through Plex Contracting, so the team that manages the building can also renovate it.'),
               ('Two local offices', 'Frisco and Grand Forks, with local teams for each market.')],
              [('Share the property', 'Tell us the address, the property type, and what you want from it. Use the Plex Strategy Conversation form or call the nearest office.'),
               ('Meet your team', 'A local Plex team member reviews the property and its rent potential, then talks through pricing, presentation, and any small improvements worth making.'),
               ('Place the tenant', 'We market the property, run showings, screen applicants, and prepare a compliant lease. You review the candidates.'),
               ('We manage the rest', 'Rent collection, maintenance, tenant communication, compliance, and reporting, with everything visible in your owner portal.')],
              btn(START, 'Request a management review'), _ext(PM_SITE, 'See plexpropertymanagement.com'), dark=True)
    fx = cross([
        ('Selling instead', 'Plex Real Estate', 'Not sure whether to keep it? Compare a retail sale, an as-is cash offer, and holding, with the numbers side by side.', 'real-estate.html#intake', 'Get a 3-Option Review'),
        ('Renovate or turn', 'Plex Contracting', 'Turns, rehabs, and capital projects scoped line by line by the team that builds what Plex manages.', 'contracting.html#bid', 'Request an estimate'),
        ('New projects', 'Plex Development', 'Plex rents and operating costs underwrite every Plex Development pro forma, and stabilized projects return to management.', 'development.html#submit', 'Submit a site'),
        ('Commercial tenants', 'Plex Hospitality', 'Plex owns commercial buildings and operates restaurants and bars. See the venues Plex runs.', 'hospitality.html', 'Meet the venues')])
    legal = ('<section class="sec tight pr-legal" id="licensing" aria-labelledby="pml-h"><div class="wrap"><div class="pr-legal-in rv"><p class="eyebrow">Licensing and memberships</p>'
             '<h2 class="h3" id="pml-h">Licensed brokerage, fair housing, and local associations.</h2>'
             '<p>Plex Real Estate is a licensed real estate brokerage in Texas and North Dakota. The full brokerage disclosures, the Texas Real Estate Commission notices, and our association and fair housing memberships are in the footer of every page.</p>'
             + _ph('The license number and legal entity name for Plex Property Management in each state will appear here once confirmed for publication.')
             + '</div></div></section>')
    fq = faq(PM_FAQ, 'FAQ', 'Questions owners <em>actually</em> ask.', 'If yours isn’t here, ask it in your first conversation. Fees are always covered in writing before you commit.')
    ct = contact_strip('Own property in North Texas or North Dakota? <em>Let’s talk.</em>', 'Call the nearest office, or start a conversation and we will route you to the right Plex team. Typical response within one business day.', START, 'Request a management review')
    return hero + _band('property-management') + pos + svc_s + pl + fx + legal + fq + ct

# --------------------------------------------------------------------------- HOSPITALITY
VENUE_DISCLAIMER = 'Hours and phone numbers are copied from each venue’s own website and can change. Please confirm with the venue before you visit.'
HOSP_VENUES = [
 dict(k='varsity-ice-house', name='Varsity Ice House', w=720, h=224, url='https://varsityicehouse.com/', kind='Sports bar',
      line='A sports bar on Demers Ave with big screens, UND hockey, and bar food: wings, burgers, and Wisconsin cheese curds.',
      where=['1405 Demers Ave', 'Grand Forks, ND 58201'], tel=('+17017570494', '(701) 757-0494'),
      hours=['Sun–Thu 11am–12am', 'Fri–Sat 11am–2am'], note='Takeout, delivery, and catering are offered.'),
 dict(k='the-loft-bar', name='The Loft Bar', w=720, h=719, url='https://theloftbargf.com/', kind='Bar',
      line='A second-floor bar above Demers Ave in downtown Grand Forks with free games, 40+ TVs, and a full bar-food menu.',
      where=['308 Demers Ave', 'Grand Forks, ND 58201'], tel=('+17017572020', '(701) 757-2020'),
      hours=['Sun 12pm–1am', 'Mon–Wed 4pm–1am', 'Thu–Fri 4pm–2am', 'Sat 12pm–2am'], note='Takeout and delivery are offered.'),
 dict(k='deeks-pizza', name="Deek's Pizza", w=640, h=641, url='https://deekspizza.com/', kind='Pizza delivery and carryout',
      line='Pizza delivery and carryout in Grand Forks, Fargo, and West Fargo, open late with delivery until 3am.',
      where=['Grand Forks: 512 N Washington St, 58203', 'Fargo: 702 University Dr N, 58102', 'West Fargo: 635 32nd Ave E #132, 58078'],
      tel=None, tels=[('Grand Forks', '+17017723335', '(701) 772-3335'), ('Fargo and West Fargo', '+17012350708', '(701) 235-0708')],
      hours=['Open daily 11am–3am at all three locations'], note='Order online, in the app, or by phone.'),
]
HOSP_FAQ = [
 ('Which venues does Plex Hospitality operate?', 'Varsity Ice House and The Loft Bar on Demers Ave in Grand Forks, and Deek’s Pizza in Grand Forks, Fargo, and West Fargo. Every venue keeps its own name and character.'),
 ('Does Plex Hospitality work with outside operators and partners?', 'Yes. Outside operators, owners, and silent partners can work with Plex Hospitality on consulting, operations support, management partnerships, and Silent Partner OS, the software behind Varsity Ice House and The Loft Bar. Start a conversation and tell us about your venue or idea.'),
 ('What do consulting and operations support include?', 'Consulting is an operator’s review of your concept, menu, staffing, purchasing, and numbers. Operations support puts working routines in place: pre-shift meetings, scheduling templates, inventory counts and reorder points, and nightly reporting. Scope is agreed in writing before work starts.'),
 ('What is a management partnership?', 'A working arrangement where Plex Hospitality helps run the day-to-day operation of your bar or restaurant alongside you. Every partnership is scoped case by case, and the structure is agreed in writing before anything starts.'),
 ('Can I use Silent Partner OS without a partnership?', 'That is the intent. Silent Partner OS is the operating system Plex built for its own venues, and onboarding for outside operators is by request while it opens up. Some capabilities are live at Plex’s venues today and others are marked coming soon on the Silent Partner OS page.'),
 ('Where are the venues, and what are the hours?', 'Addresses, phones, and hours are listed on this page, copied from each venue’s own website. Hours can change, so check the venue’s site before you visit.'),
 ('Is there a Plex Hospitality venue in North Texas?', 'Not today. Plex Hospitality’s venues are in North Dakota. Operators in North Texas can still work with Plex Hospitality on consulting, operations support, and Silent Partner OS. Plex Contracting builds restaurant and commercial finish-outs there, and Plex Real Estate and Plex Property Management work with owners and tenants on space.'),
 ('How do I order, reserve, or book catering?', 'Contact the venue directly. Each venue’s website and phone number are on this page. Plex Hospitality does not take guest orders.'),
 ('Can Plex build out my restaurant or bar space?', 'Yes. Plex Contracting handles restaurant and commercial tenant finish-outs in both markets, with a line-by-line budget before you commit. Start with a Scope &amp; Budget Session.'),
 ('Who do I contact about partnerships, space, or something else?', 'Call the Plex office in Grand Forks at (701) 356-9909 or the Frisco office at (469) 224-4515, email info@plexmanagement.com, or start a conversation. Typical response within one business day.'),
]

def _venue_card(v):
    addr = '<br>'.join(v['where'])
    if v['tel']:
        tel = f'<a href="tel:{v["tel"][0]}">{v["tel"][1]}</a>'
    else:
        tel = '<br>'.join(f'{n}: <a href="tel:{t}">{d}</a>' for n, t, d in v['tels'])
    hours = '<br>'.join(v['hours'])
    return (f'<article class="pr-venue rv" id="{v["k"]}"><a class="pr-plate" href="{v["url"]}" rel="noopener" aria-label="{v["name"]} website"><img src="assets/brand/venues/{v["k"]}.png" alt="{v["name"]} logo" width="{v["w"]}" height="{v["h"]}" loading="lazy"></a>'
            f'<p class="g-k">{v["kind"]}</p><h3>{v["name"]}</h3><p class="pr-vline">{v["line"]}</p>'
            f'<dl><div><dt>Address</dt><dd>{addr}</dd></div><div><dt>Phone</dt><dd>{tel}</dd></div><div><dt>Hours</dt><dd>{hours}</dd></div></dl>'
            f'<p class="pr-vnote">{v["note"]}</p><a class="go" href="{v["url"]}" rel="noopener">{v["name"]} website {ARROW}</a></article>')

def hosp_body():
    aside = ('<aside class="mk-office pr-offices" aria-label="Plex Hospitality at a glance"><p class="g-k">At a glance</p><h2>Based in North Dakota</h2>'
             '<address>Varsity Ice House · Grand Forks<br>The Loft Bar · Grand Forks<br>Deek’s Pizza · Grand Forks, Fargo, West Fargo</address>'
             '<p class="mk-sub">Operators and partners: <a href="#operators">consulting, operations support, management partnerships, and Silent Partner OS</a>.</p>'
             '<p class="mk-sub">Business inquiries: Grand Forks office <a href="tel:+17013569909">(701) 356-9909</a></p></aside>')
    hero = _hero('Plex Hospitality · North Dakota',
                 'Neighborhood restaurants and bars, run to <em>one standard</em>.',
                 'Plex Hospitality is the operating company for Plex’s restaurant and bar brands: Varsity Ice House and The Loft Bar on Demers Ave in Grand Forks, and Deek’s Pizza in Grand Forks, Fargo, and West Fargo. Every venue keeps its own name and character. Plex keeps the operation steady behind it, and now works with outside operators and partners too.',
                 btn('#venues', 'Meet the venues') + btn('#operators', 'For operators and partners', 'ghost'), aside)
    pos = (f'<section class="sec paper pr-bym" id="positioning" aria-labelledby="hp-h"><div class="wrap">'
           f'{head("01", "Where we operate", "A North Dakota operator, <em>with Plex behind it</em>.", "Plex Hospitality runs venues that guests actually visit, on real property, as one part of the Plex cycle.").replace("<h2 ", "<h2 id=\"hp-h\" ")}'
           '<div class="pr-mk-grid">'
           '<article class="pr-mk rv d0"><p class="g-k">Market 02 · Grand Forks</p><h3>North Dakota</h3><p class="pr-who">Guests in Grand Forks, Fargo, West Fargo, and the Red River Valley.</p>'
           '<ul><li>Varsity Ice House and The Loft Bar, two bars on Demers Ave in Grand Forks.</li><li>Deek’s Pizza, with three locations in Grand Forks, Fargo, and West Fargo.</li><li>Business inquiries go to the downtown Grand Forks office.</li></ul>'
           '<p class="pr-office">Grand Forks office · <a href="tel:+17013569909">(701) 356-9909</a></p>'
           f'<div class="pr-mk-cta"><a class="btn dark sm" href="#venues">Meet the venues {ARROW}</a><a class="go" href="north-dakota.html">North Dakota market {ARROW}</a></div></article>'
           '<article class="pr-mk rv d1"><p class="g-k">Market 01 · Headquarters</p><h3>North Texas</h3><p class="pr-who">Restaurant and bar operators, tenants, and owners in Frisco and North Texas.</p>'
           '<ul><li>There is no Plex Hospitality venue in North Texas today. Operators here can still work with Plex Hospitality on consulting, operations support, and Silent Partner OS.</li><li>Plex Contracting builds restaurant and commercial tenant finish-outs in North Texas.</li><li>Plex Real Estate and Plex Property Management work with owners and tenants on restaurant and retail space.</li></ul>'
           '<p class="pr-office">Frisco office · <a href="tel:+14692244515">(469) 224-4515</a></p>'
           f'<div class="pr-mk-cta"><a class="btn dark sm" href="contracting.html#bid">Request a finish-out estimate {ARROW}</a><a class="go" href="north-texas.html">North Texas market {ARROW}</a></div></article>'
           '</div></div></section>')
    cards = ''.join(_venue_card(v) for v in HOSP_VENUES)
    ven = (f'<section class="sec dark hosp-sec pr-venue-sec" id="venues" data-brand="plex-hospitality" aria-labelledby="hv-h"><div class="wrap">'
           f'{head("02", "The venues", "Three brands. <em>Five locations.</em>", "Each venue has its own site, menu, and team. Start with the venue, and visit its own site for the full menu, specials, and ordering.").replace("<h2 ", "<h2 id=\"hv-h\" ")}'
           f'<div class="pr-venues">{cards}</div><p class="pr-vdisc rv">{VENUE_DISCLAIMER}</p></div></section>')

    track = ''.join(f'<li class="rv d{i}"><a href="#{k}"><b>{n}</b><span>{t}</span></a></li>' for i, (k, n, t) in enumerate([
        ('varsity-ice-house', 'Varsity Ice House', 'A sports bar on Demers Ave: open until 2am on weekends, with takeout, delivery, and catering.'),
        ('the-loft-bar', 'The Loft Bar', 'A second-floor bar on Demers Ave with 40+ TVs and free games, open until 2am Thursday to Saturday.'),
        ('deeks-pizza', 'Deek’s Pizza', 'Three locations across Grand Forks, Fargo, and West Fargo, open daily until 3am.')]))
    offers = _svc_grid([
        ('Consulting', 'An operator’s review of your concept, menu, staffing, purchasing, and numbers, from a team that runs bars and restaurants.'),
        ('Operations support', 'Working routines for your team: pre-shift meetings, scheduling templates, inventory counts and reorder points, and nightly reporting. Built from the routines used at Plex venues.'),
        ('Management partnerships', 'A working partnership where Plex Hospitality helps run the day-to-day operation of your bar or restaurant. Scoped case by case and agreed in writing first.'),
        ('Silent Partner OS', 'The operating software behind Varsity Ice House and The Loft Bar: owner dashboards, reviews, digital signage, and pre-shift boards. Use it on its own or alongside a partnership.')])
    ops = (f'<section class="sec paper pr-ops" id="operators" aria-labelledby="ho-h"><div class="wrap">'
           f'{head("03", "For operators and partners", "Run a bar or restaurant? <em>Work with operators who do.</em>", "Plex Hospitality is more than the group behind three brands. Outside operators, owners, and silent partners can work with the same team, and the same systems, that keep Varsity Ice House, The Loft Bar, and Deek’s Pizza running.").replace("<h2 ", "<h2 id=\"ho-h\" ")}'
           f'<p class="g-k pr-ops-k rv">Our track record, in public</p><ul class="pr-track">{track}</ul>'
           f'{offers}'
           '<div class="pr-ops-foot rv"><p><b>Who this is for.</b> Independent bar and restaurant operators, owners and silent partners who are not in the building every night, and landlords with food-and-beverage space to fill. Every engagement is scoped in writing before work starts.</p>'
           f'<div class="cta-row">{btn("#contact", "Talk to Plex Hospitality", "dark")}{btn("silent-partner-os.html", "Explore Silent Partner OS", "outline")}</div></div>'
           '</div></section>')
    svc = _svc_grid([
        ('One operating standard', 'Shared expectations for service, cleanliness, and safety, so a guest gets the same care at every venue.'),
        ('People and scheduling', 'Hiring, training, and scheduling support so shifts are covered and teams know what is expected.'),
        ('Menu, purchasing, and vendors', 'Menu development and purchasing support, with vendor relationships managed once for the group.'),
        ('Systems and reporting', 'Shared systems and clear reporting, so owners and managers see how each venue is doing.')])
    svc_s = (f'<section class="sec pr-svc" id="services" aria-labelledby="hs-h"><div class="wrap">'
             f'{head("04", "Behind the venues", "What Plex does <em>behind the scenes</em>.", "Guests see the venue. Plex handles the operating company behind it.").replace("<h2 ", "<h2 id=\"hs-h\" ")}{svc}</div></section>')
    pl = plan('05', 'How it works', 'Four steps from <em>first call</em> to a steadier operation.',
              [('Operators first', 'Plex runs its own restaurants and bars, so every conversation starts from how a venue actually operates.'),
               ('Tools we use ourselves', 'Silent Partner OS was built to run Varsity Ice House and The Loft Bar, so what we offer is what we rely on.'),
               ('Local and connected', 'A downtown Grand Forks office and a Frisco office, plus Plex companies for space and build-outs.')],
              [('Start a conversation', 'Tell us about your venue or idea: what you run, what is working, and where you want help. Call an office or use the form.'),
               ('Review the operation', 'We look at the concept, the team, and the numbers with you, then agree on the right scope: consulting, operations support, a management partnership, or Silent Partner OS.'),
               ('Set it up', 'Routines, schedules, and reporting go in place, with Silent Partner OS onboarding if you choose it. Need space or a build-out? Plex Real Estate and Plex Contracting handle that.'),
               ('Operate with support', 'Plex Hospitality stays involved at the level you agreed, from periodic reviews to day-to-day management.')],
              btn(START, 'Start a conversation'), btn('silent-partner-os.html', 'Explore Silent Partner OS', 'ghost'), dark=True)
    fx = cross([
        ('Build it', 'Plex Contracting', 'Restaurant and commercial tenant finish-outs, budgeted line by line and reported weekly.', 'contracting.html#bid', 'Request an estimate'),
        ('Find the space', 'Plex Real Estate', 'Buying or leasing space for a restaurant or bar? Compare your options with an owner-first team.', 'real-estate.html#intake', 'Get a 3-Option Review'),
        ('Plan the project', 'Plex Development', 'Food-and-beverage space is part of many mixed-use projects. Bring a site or a partnership idea.', 'development.html#submit', 'Submit a site'),
        ('Manage the building', 'Plex Property Management', 'Leasing, maintenance, and reporting for the buildings around the venues.', 'property-management.html', 'Explore Property Management')])
    fq = faq(HOSP_FAQ, 'FAQ', 'Questions guests and partners <em>actually</em> ask.', 'For orders and reservations, contact the venue. For operator partnerships, Silent Partner OS, space, or finish-outs, talk to the Plex team.')
    ct = contact_strip('Operating a venue, or planning one? <em>Talk to Plex.</em>', 'Guests: call the venue directly (numbers above). Operators and partners: call the Grand Forks or Frisco office, email us, or start a conversation. Typical response within one business day.', START, 'Start a conversation')
    return hero + _band('hospitality') + pos + ven + ops + svc_s + pl + fx + fq + ct

# --------------------------------------------------------------------------- build
PM_T = 'Property Management in North Texas & North Dakota | Plex Property Management · Frisco, Grand Forks & Fargo'
PM_D = 'Residential, multifamily, commercial, and industrial property management from Plex, with offices in Frisco, TX and Grand Forks, ND. Leasing, rent collection, maintenance, and a 24/7 owner portal. Operating since 2018.'
HO_T = 'Plex Hospitality | Restaurants & Bars in Grand Forks, Fargo & West Fargo, ND'
HO_D = 'Plex Hospitality is the operating company behind Varsity Ice House, The Loft Bar, and Deek’s Pizza in North Dakota. Venue addresses, phones, and hours, plus consulting, operations support, and partnerships for outside operators, and Silent Partner OS.'

def _venue_ld():
    ld = []
    for v in HOSP_VENUES:
        addr = {'varsity-ice-house': ('1405 Demers Ave', 'Grand Forks', '58201'), 'the-loft-bar': ('308 Demers Ave', 'Grand Forks', '58201')}.get(v['k'])
        node = {'@type': 'BarOrPub' if v['k'] != 'deeks-pizza' else 'Restaurant', 'name': v['name'], 'url': v['url'],
                'parentOrganization': {'@id': BASE_URL + '#org'}}
        if addr:
            node['address'] = {'@type': 'PostalAddress', 'streetAddress': addr[0], 'addressLocality': addr[1], 'addressRegion': 'ND', 'postalCode': addr[2], 'addressCountry': 'US'}
            node['telephone'] = '+1-701-757-0494' if v['k'] == 'varsity-ice-house' else '+1-701-757-2020'
        ld.append(node)
    return ld

def build(shell, logo_img):
    shell('property-management.html', PM_T, PM_D, pm_body(), robots='', sub='Property Management',
          extra=_head_extra('property-management.html', PM_T, PM_D, 'plex-property-management',
                            [ORG] + offices('LocalBusiness', 'Plex Property Management', BASE_URL + 'property-management.html', 'Residential, multifamily, commercial, and industrial property management in North Texas and North Dakota.'), PM_FAQ))
    shell('hospitality.html', HO_T, HO_D, hosp_body(), robots='', sub='Hospitality',
          extra=_head_extra('hospitality.html', HO_T, HO_D, 'plex-hospitality',
                            [ORG, {'@type': 'Organization', 'name': 'Plex Hospitality', 'url': BASE_URL + 'hospitality.html', 'parentOrganization': {'@id': BASE_URL + '#org'}, 'subOrganization': _venue_ld()}], HOSP_FAQ))
