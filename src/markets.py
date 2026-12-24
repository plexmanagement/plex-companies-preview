"""v8 market-first layer: North Texas and North Dakota hub pages, the Companies market selector,
and the per-brand "Markets we serve" block.

Placement rule (Dylan, pt424u): a company is placed in a market only when a source supports it.
Sources are recorded in BRAND-V8-NOTES.md. To add or remove a placement, edit COMPANY_MARKETS below;
the hubs, the selector, and the brand-page blocks all read from it.
No pricing, no competitor names, no invented people, phones, addresses, or claims."""
from growth import ARROW, btn, head

PM_URL = 'https://plexpropertymanagement.com'
TOLL = '(888) 909-9718'
EMAIL = 'info@plexmanagement.com'
ND_LINE = 'Brokerage services are provided by Kuenzel Realty LLC, a licensed real estate brokerage in Texas and North Dakota (North Dakota Real Estate Firm #2864).'
TX_LINE = 'Brokerage services in Texas are provided under the supervision of the designated sponsoring broker.'
TREC_IABS = '<a href="assets/legal/iabs-kuenzel-realty.pdf">Texas Real Estate Commission Information About Brokerage Services</a>'
TREC_CPN = '<a href="https://www.trec.texas.gov/forms/consumer-protection-notice" rel="noopener">Texas Real Estate Commission Consumer Protection Notice</a>'

ORDER = ['re', 'pm', 'con', 'dev', 'hosp']
CO = {
 're':  dict(key='plex-real-estate', name='Plex Real Estate', short='Real Estate', step='Find and acquire', color='#1C79BE', lt='#3899E2', href='real-estate.html#intake', cta='Get a 3-Option Review',
             role='Owner-first brokerage. Compare a retail sale, an as-is cash offer, and holding with Plex management, side by side.'),
 'pm':  dict(key='plex-property-management', name='Plex Property Management', short='Property Management', step='Hold and operate', color='#8BC445', lt='#8BC445', href='property-management.html', cta='Explore Property Management',
             role='Full-service management that keeps rent, maintenance, and owner reporting in one place.'),
 'con': dict(key='plex-contracting', name='Plex Contracting', short='Contracting', step='Build and renovate', color='#D9692B', lt='#DD7841', href='contracting.html#bid', cta='Request an estimate',
             role='Tenant finish-outs, custom homes, rehabs, and CapEx with a line-by-line budget.'),
 'dev': dict(key='plex-development', name='Plex Development', short='Development', step='Develop and hold', color='#195F02', lt='#2DAA04', href='development.html#submit', cta='Submit a site',
             role='Ground-up, value-add, and build-to-hold projects, with room for land and capital partners.'),
 'hosp': dict(key='plex-hospitality', name='Plex Hospitality', short='Hospitality', step='Operate venues', color='#0E8A83', lt='#2AA89C', href='hospitality.html', cta='Meet the venues',
             role='The operating company for our restaurant and bar brands. Each venue keeps its own name and character.'),
}
# company -> markets. Evidence per placement is in BRAND-V8-NOTES.md.
COMPANY_MARKETS = {'re': ['nt', 'nd'], 'pm': ['nt', 'nd'], 'con': ['nt', 'nd'], 'dev': ['nt', 'nd'], 'hosp': ['nd']}

SERVICES = {
 ('re', 'nt'): ['3-Option Owner Wealth Review for owners in Frisco and North Texas', 'Licensed in Texas (disclosures below)', 'Investor desk and agent referral partner program'],
 ('re', 'nd'): ['3-Option Owner Wealth Review for owners in Grand Forks and the region', 'Licensed in North Dakota (Firm #2864)', 'Investor desk and agent referral partner program'],
 ('pm', 'nt'): ['Residential, multifamily, commercial, and industrial management', 'Managed from the Frisco office at The Star', 'Collin, Denton, and Dallas counties'],
 ('pm', 'nd'): ['Residential, multifamily, commercial, and industrial management', 'Managed from the downtown Grand Forks office', 'Commercial property management across Grand Forks and the Red River Valley'],
 ('con', 'nt'): ['Restaurant and commercial tenant finish-outs', 'Custom homes, rehabs, and CapEx programs', 'CSI-line budgets before you commit'],
 ('con', 'nd'): ['Restaurant and commercial tenant finish-outs', 'Custom homes, rehabs, and CapEx programs', 'CSI-line budgets before you commit'],
 ('dev', 'nt'): ['Site submissions reviewed against real Plex rent and cost data', 'Land partners and a capital partner list', 'Underwritten with Plex PM rents and Plex Contracting costs'],
 ('dev', 'nd'): ['Site submissions reviewed against real Plex rent and cost data', 'Land partners and a capital partner list', 'Underwritten with Plex PM rents and Plex Contracting costs'],
 ('hosp', 'nd'): ['Restaurant and bar operating company', 'Deek’s Pizza in Grand Forks, Fargo, and West Fargo', 'Varsity Ice House and The Loft on Demers Ave in Grand Forks'],
}

MARKETS = {
 'nt': dict(
    path='north-texas.html', name='North Texas', num='01', badge='Headquarters', city='Frisco', short='Frisco / DFW',
    title='North Texas | Plex Companies in Frisco & DFW',
    desc='Plex companies in North Texas: real estate, property management, contracting, and development, from the Frisco office at The Star.',
    h1='North Texas. The local companies, <em>one</em> office.',
    lede='Plex Real Estate, Property Management, Contracting, and Development work together in Frisco and across Collin, Denton, and Dallas counties, from our office at The Star.',
    office=('Frisco / North Texas office', ['5 Cowboys Way #300', 'Frisco, TX 75034', 'At The Star'], '(469) 224-4515', '+14692244515',
            'https://www.google.com/maps/search/?api=1&query=5+Cowboys+Way+%23300+Frisco+TX+75034'),
    where='Frisco / DFW · Collin, Denton and Dallas counties',
    areas_h='Where we work in North Texas', areas_lede='Plex Property Management serves Collin, Denton, and Dallas counties from the Frisco office. The cities below are the published service area.',
    areas=['Frisco', 'Plano', 'Prosper', 'McKinney', 'Allen', 'Celina', 'Carrollton', 'The Colony', 'Little Elm', 'Addison', 'Lewisville', 'Coppell', 'Richardson', 'Princeton', 'Anna', 'Melissa', 'Denton', 'Flower Mound', 'Highland Village', 'Wylie', 'Murphy', 'Sachse'],
    venues=[],
    venue_note='Venue pages, hours, and menus live on each venue&rsquo;s own site.',
    form_hint='On the Real Estate and Contracting forms, choose <b>Frisco / North Texas</b> under Market.',
    other='nd'),
 'nd': dict(
    path='north-dakota.html', name='North Dakota', num='02', badge='Grand Forks', city='Grand Forks', short='Grand Forks, ND',
    title='North Dakota | Plex Companies in Grand Forks',
    desc='Every Plex company in North Dakota: real estate, property management, contracting, development, and hospitality, from the Grand Forks office, serving Grand Forks, Fargo, West Fargo, and the greater Grand Forks area.',
    h1='Grand Forks. Every Plex company, <em>one</em> local office.',
    lede='Plex Real Estate, Property Management, Contracting, Development, and Hospitality work together in Grand Forks, Fargo, West Fargo, and the greater Grand Forks area, from our downtown Grand Forks office.',
    office=('Grand Forks, ND office', ['510 N Washington St, Suite 4', 'Grand Forks, ND 58203'], '(701) 356-9909', '+17013569909',
            'https://www.google.com/maps/search/?api=1&query=510+N+Washington+St+Suite+4+Grand+Forks+ND+58203'),
    where='Grand Forks, Fargo & West Fargo · Greater Grand Forks, ND & MN',
    areas_h='Where we work in North Dakota', areas_lede='Plex serves Grand Forks, Fargo, and West Fargo from the Grand Forks office, along with the greater Grand Forks area in North Dakota and Minnesota. Commercial property management also covers the Red River Valley.',
    areas=['Grand Forks, ND', 'Fargo, ND', 'West Fargo, ND', 'East Grand Forks, MN', 'Maple Lake, MN', 'Thompson, ND', 'Larimore, ND', 'Grand Forks AFB area', 'Red River Valley (commercial)'],
    venues=[('varsity-ice-house', 'Varsity Ice House', '1405 Demers Ave, Grand Forks, ND 58201', 'https://varsityicehouse.com/', 720, 224),
            ('the-loft-bar', 'The Loft Bar', '308 Demers Ave, Grand Forks, ND 58201', 'https://theloftbargf.com/', 720, 719),
            ('deeks-pizza', "Deek's Pizza", '512 N Washington St, Grand Forks, ND 58203<br>702 University Dr N, Fargo, ND 58102<br>635 32nd Ave E #132, West Fargo, ND 58078', 'https://deekspizza.com/', 640, 641)],
    venue_note='Venue pages, hours, and menus live on each venue&rsquo;s own site.',
    form_hint='On the Real Estate and Contracting forms, choose <b>Grand Forks, ND</b> under Market. That covers Fargo and West Fargo too.',
    other='nt'),
}

def _in(mk):
    return [c for c in ORDER if mk in COMPANY_MARKETS[c]]

def dots(mk):
    return ''.join(f'<li><i style="--c:{CO[c]["lt"]}"></i>{CO[c]["short"]}</li>' for c in _in(mk))

def selector():
    cards = ''
    for i, mk in enumerate(['nt', 'nd']):
        m = MARKETS[mk]; ph = m['office'][2]
        cards += (f'<a class="mk-card rv d{i}" href="{m["path"]}"><span class="g-k">Market {m["num"]} · {m["badge"]}</span><h3>{m["name"]}</h3>'
                  f'<p class="where">{m["where"]}</p><ul class="mk-dots" aria-label="Plex companies in {m["name"]}">{dots(mk)}</ul>'
                  f'<p class="office">{m["city"]} office · {ph}</p><span class="go">Explore {m["name"]} {ARROW}</span></a>')
    return (f'<section class="sec tight mk-choose" id="markets-choose" aria-labelledby="mkc-h"><div class="wrap">'
            f'{head("&sect;", "Choose your market", "Start where you <em>own, build, or operate</em>.", "Every Plex company works in a local market. Pick yours to see who serves it, the local office, and the right next step.").replace("<h2 ", "<h2 id=\"mkc-h\" ")}'
            f'<div class="mk-cards">{cards}</div></div></section>')

def block(co):
    """Small "Markets we serve" block for a brand page."""
    mks = [m for m in ['nt', 'nd'] if m in COMPANY_MARKETS[co]]
    items = ''.join(f'<li><a href="{MARKETS[m]["path"]}"><b>{MARKETS[m]["name"]}</b><span>{MARKETS[m]["city"]} office · {MARKETS[m]["office"][2]}</span><em>View market {ARROW}</em></a></li>' for m in mks)
    return (f'<section class="sec tight mk-block" aria-labelledby="mkb-h"><div class="wrap"><div class="mk-block-in rv"><div><p class="g-k" id="mkb-h">Markets we serve</p>'
            f'<p class="mk-block-t">{CO[co]["name"]} works in {" and ".join(MARKETS[m]["name"] for m in mks)}.</p></div><ul>{items}</ul></div></div></section>')

def add_block(b, co):
    k = '<section class="sec tight">'
    i = b.rfind(k)
    return b[:i] + block(co) + b[i:] if i >= 0 else b + block(co)

def _co_card(c, mk, i, logo_img):
    co = CO[c]
    ext = ' rel="noopener"' if co['href'].startswith('http') else ''
    svc = ''.join(f'<li>{s}</li>' for s in SERVICES[(c, mk)])
    return (f'<article class="mk-co rv d{i % 3}" style="--c:{co["color"]}"><div class="mk-co-logo">{logo_img(co["key"], 44, "logo", co["name"])}</div>'
            f'<p class="g-k">{co["step"]}</p><h3>{co["name"]}</h3><p class="mk-role">{co["role"]}</p><ul>{svc}</ul>'
            f'<a class="go" href="{co["href"]}"{ext}>{co["cta"]} {ARROW}</a></article>')

def hub(mk, logo_img):
    m = MARKETS[mk]; o = MARKETS[m['other']]
    t, addr, ph, tel, mapu = m['office']
    here = _in(mk)
    cards = ''.join(_co_card(c, mk, i, logo_img) for i, c in enumerate(here))
    if len(here) % 3 == 2:
        cards += f'<a class="mk-tile rv" href="index.html#start" style="--c:#B8965A"><span class="g-k">Not sure where to start?</span><b>One conversation routes you to the right Plex team.</b><span class="go">Start here {ARROW}</span></a>'
    areas = ''.join(f'<span>{a}</span>' for a in m['areas'])
    venues = ''.join(f'<li><a class="plate" href="{u}" rel="noopener" aria-label="{n} website"><img src="assets/brand/venues/{k}.png" alt="{n} logo" width="{w}" height="{h}" loading="lazy"></a>'
                     f'<span class="vn">{n}<small>{a}</small></span></li>' for k, n, a, u, w, h in m['venues'])
    if mk == 'nt':
        legal = (f'<p>{TX_LINE}</p><ul class="mk-legal-links"><li>{TREC_IABS}</li><li>{TREC_CPN}</li></ul>')
        legal_h = 'Texas licensing and disclosures'
    else:
        legal = f'<p>{ND_LINE}</p>'
        legal_h = 'North Dakota licensing'
    hero = f'''<section class="mk-hero dark"><div class="wrap mk-hero-in"><div class="mk-hero-copy"><p class="eyebrow">Market {m["num"]} · {m["badge"]}</p><h1 class="display">{m["h1"]}</h1><p class="lede">{m["lede"]}</p>
<div class="cta-row">{btn("#companies", "See who serves " + m["name"])}{btn("#hub-contact", "Talk to the local team", "ghost")}</div></div>
<aside class="mk-office" aria-label="{t}"><p class="g-k">Local office</p><h2>{t}</h2><address>{"<br>".join(addr)}</address>
<p><a class="mk-tel" href="tel:{tel}">{ph}</a></p><p class="mk-sub"><a href="{mapu}" rel="noopener">Open in Maps</a> · Toll-free <a href="tel:+18889099718">{TOLL}</a></p></aside></div></section>'''
    if len(here)==5:
        co_lede='Five companies, one cycle: find it, hold it, build it, develop it, and operate it. Each card links to the right next step.'
    else:
        co_lede='Real Estate, Property Management, Contracting, and Development, from the local office. Plex Hospitality’s venues are in North Dakota. Each card links to the right next step.'
    comp = (f'<section class="sec paper mk-companies" id="companies" aria-labelledby="mkco-h"><div class="wrap">'
            f'{head("01", "Plex in " + m["name"], "Who serves " + m["name"] + ".", co_lede).replace("<h2 ", "<h2 id=\"mkco-h\" ")}'
            f'<div class="mk-co-grid">{cards}</div></div></section>')
    area = (f'<section class="sec mk-areas" id="areas"><div class="wrap">{head("02", "Service area", m["areas_h"], m["areas_lede"])}'
            f'<div class="chips mk-chips rv">{areas}</div></div></section>')
    if m['venues']:
        ven = (f'<section class="sec dark hosp-sec mk-venues" id="venues" data-brand="plex-hospitality" aria-labelledby="mkv-h"><div class="wrap">'
               f'{head("03", "Plex Hospitality", "Venues in " + m["name"] + ".", "Every venue keeps its own name and character. Plex keeps the operation steady behind it. " + m["venue_note"]).replace("<h2 ", "<h2 id=\"mkv-h\" ")}'
               f'<ul class="venues mk-venues-list rv" aria-label="Plex Hospitality venues in {m["name"]}">{venues}</ul>'
               f'<div class="cta-row mk-hosp-cta">{btn("hospitality.html", "Venue details, hours and contact")}</div></div></section>')
    else:
        ven = (f'<section class="sec dark hosp-sec mk-venues" id="venues" data-brand="plex-hospitality" aria-labelledby="mkv-h"><div class="wrap mk-hosp-empty">'
               f'{head("03", "Plex Hospitality", "Hospitality is currently based in <em>North Dakota</em>.", "Plex Hospitality’s restaurant and bar venues are in North Dakota. There is no Plex Hospitality venue in North Texas.").replace("<h2 ", "<h2 id=\"mkv-h\" ")}'
               f'<div class="cta-row">{btn("north-dakota.html#venues", "See venues in North Dakota")}{btn("hospitality.html", "Meet the venues", "ghost")}</div></div></section>')
    legal_s = (f'<section class="sec tight mk-legal" id="licensing" aria-labelledby="mkl-h"><div class="wrap"><div class="mk-legal-in rv"><p class="eyebrow">Licensing</p>'
               f'<h2 class="h3" id="mkl-h">{legal_h}</h2><div class="mk-legal-body">{legal}</div></div></div></section>')
    contact = (f'<section class="sec dark mk-contact" id="hub-contact" aria-labelledby="mkct-h"><div class="wrap mk-contact-in"><div class="rv"><p class="eyebrow">Talk to the local team</p>'
               f'<h2 class="h2" id="mkct-h">Start in <em>{m["name"]}</em>.</h2><p class="lede">Call the {m["city"]} office, or start the form that fits your project. {m["form_hint"]}</p>'
               f'<div class="cta-row">{btn("real-estate.html#intake", "Get a 3-Option Review")}{btn("plex-audit.html", "Owner audit", "ghost")}{btn("gtb-calculator.html", "Net-proceeds calculator", "ghost")}</div></div>'
               f'<ul class="contact-list rv d1"><li><span>{m["city"]} office</span><a href="tel:{tel}">{ph}</a></li><li><span>Toll-free</span><a href="tel:+18889099718">{TOLL}</a></li>'
               f'<li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div></section>')
    other = (f'<section class="sec tight mk-other"><div class="wrap"><a class="mk-other-a rv" href="{o["path"]}"><span class="g-k">Also serving</span><b>{o["name"]}</b>'
             f'<span>{o["city"]} office · {o["office"][2]}</span><span class="go">Explore {o["name"]} {ARROW}</span></a></div></section>')
    return hero + comp + area + ven + legal_s + contact + other

def build(shell, logo_img):
    from growth import ORG, offices, jsonld, BASE_URL
    import site_config as SC
    for mk, m in MARKETS.items():
        graph = [ORG] + offices('RealEstateAgent', 'Plex Real Estate', SC.public_url('real-estate.html'),
                                'Licensed brokerage offices for Plex Real Estate. Kuenzel Realty LLC. North Dakota Real Estate Firm #2864.')
        graph += offices(['LocalBusiness'], 'Plex Companies', SC.public_url(m['path']), m['desc'])
        shell(m['path'], m['title'], m['desc'], hub(mk, logo_img), robots='',
              extra=jsonld(graph))

CSS = '''
/* ===== v8 market-first layer ===== */
.nav-links .has-sub{position:relative}
.nav-links .has-sub>a::before{content:"";position:absolute;left:0;right:-14px;top:100%;height:14px}
.nav-links .has-sub>a::after{content:"";display:inline-block;width:5px;height:5px;margin:0 0 3px 8px;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg);position:static;background:none;height:5px;opacity:.7}
.nav-links .sub{position:absolute;top:calc(100% + 10px);left:-18px;min-width:210px;list-style:none;margin:0;padding:10px 0;background:rgba(10,10,11,.98);border:1px solid var(--line-dk2);opacity:0;visibility:hidden;transform:translateY(6px);transition:opacity .2s,transform .2s,visibility .2s;z-index:60}
.nav-links .has-sub:hover .sub,.nav-links .has-sub:focus-within .sub{opacity:1;visibility:visible;transform:none}
.nav-links .sub a{display:block;padding:11px 20px;opacity:.85}
.nav-links .sub a:hover,.nav-links .sub a:focus-visible{opacity:1;background:rgba(244,242,238,.06)}
.nav-links .sub a[aria-current]::after{display:none}
.venues .vn small{display:block;margin-top:4px;font-size:.74rem;letter-spacing:.02em;line-height:1.45;color:rgba(244,242,238,.6)}
.mk-hosp-empty .cta-row{margin-top:28px}
.foot-cols address a.mk-link,.foot-cols .mk-link{display:inline-block;margin-top:8px;color:var(--bronze-lt);text-decoration:none;border-bottom:1px solid rgba(244,242,238,.25)}
.foot-cols .mk-link:hover{border-color:var(--bronze-lt)}

/* selector on the Companies hub */
.mk-choose{background:var(--paper)}
.mk-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.mk-card{display:flex;flex-direction:column;gap:12px;padding:clamp(26px,3vw,40px);background:var(--obsidian);color:var(--alabaster);text-decoration:none;border-top:3px solid var(--bronze);transition:transform .35s var(--ease),box-shadow .35s}
.mk-card:hover,.mk-card:focus-visible{transform:translateY(-4px);box-shadow:0 22px 50px -26px rgba(10,10,11,.6)}
.mk-card .g-k{color:var(--bronze-lt)}
.mk-card h3{font-family:var(--serif);font-weight:500;font-size:clamp(2rem,3.4vw,2.9rem);letter-spacing:-.02em;margin:0;color:var(--alabaster)}
.mk-card .where{margin:0;color:rgba(244,242,238,.72)}
.mk-dots{list-style:none;margin:6px 0 4px;padding:0;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:12.5px;letter-spacing:.04em;color:rgba(244,242,238,.85)}
.mk-dots li{display:inline-flex;align-items:center;gap:8px}
.mk-dots i{width:9px;height:9px;border-radius:50%;background:var(--c);display:inline-block}
.mk-card .office{margin:0;font-size:.9rem;color:rgba(244,242,238,.62)}
.mk-card .go,.mk-co .go,.mk-other-a .go,.mk-block li em{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-style:normal;margin-top:auto;padding-top:10px}
.mk-card .go{color:var(--bronze-lt)}
.mk-go-row{margin-top:18px}

/* hub pages */
.mk-hero{padding:clamp(150px,15vw,190px) 0 clamp(56px,7vw,92px);background:radial-gradient(900px 520px at 88% 0%,rgba(var(--lt-rgb),.14),transparent 62%),var(--obsidian);color:var(--alabaster)}
.mk-hero-in{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(280px,.8fr);gap:clamp(32px,5vw,72px);align-items:end}
.mk-hero .display{font-size:clamp(2.6rem,5.6vw,4.9rem);color:var(--alabaster);margin:20px 0 20px;max-width:15ch}
.mk-hero .display em{color:var(--bronze-lt)}
.mk-hero .eyebrow{color:var(--bronze-lt)}
.mk-hero .lede{max-width:52ch;color:rgba(244,242,238,.78)}
.mk-hero .cta-row{margin-top:30px}
.mk-office{padding:28px 28px 26px;border:1px solid var(--line-dk2);background:rgba(244,242,238,.04);border-top:3px solid var(--bronze)}
.mk-office .g-k{color:var(--bronze-lt)}
.mk-office h2{font-family:var(--serif);font-weight:500;font-size:1.5rem;margin:8px 0 14px;color:var(--alabaster)}
.mk-office address{font-style:normal;line-height:1.7;color:rgba(244,242,238,.85)}
.mk-office p{margin:14px 0 0}
.mk-tel{font-family:var(--serif);font-size:1.7rem;color:var(--alabaster);text-decoration:none;letter-spacing:-.01em}
.mk-sub{font-size:.85rem;color:rgba(244,242,238,.65)}
.mk-sub a,.mk-contact .contact-list a{color:inherit}
.mk-companies{background:var(--paper)}
.mk-co-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.mk-co{display:flex;flex-direction:column;gap:10px;padding:clamp(22px,2.4vw,32px);background:#fff;border:1px solid var(--line);border-top:3px solid var(--c)}
.mk-co-logo{background:var(--obsidian);padding:16px 18px;margin:-4px 0 8px;display:flex;align-items:center;min-height:76px}
.mk-co-logo .logo{height:44px;width:auto;max-width:100%}
.mk-co .g-k{color:var(--bronze-ink)}
.mk-co h3{font-family:var(--serif);font-weight:500;font-size:1.35rem;letter-spacing:-.01em;margin:0}
.mk-role{margin:0;color:var(--mute);line-height:1.6;font-size:.95rem}
.mk-co ul{margin:6px 0 4px;padding:0;list-style:none;display:grid;gap:8px;font-size:.9rem;line-height:1.5}
.mk-co li{position:relative;padding-left:16px}
.mk-co li::before{content:"";position:absolute;left:0;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--c)}
.mk-co .go{color:var(--ink);text-decoration:none;border-top:1px solid var(--line);margin-top:auto;padding-top:16px}
.mk-tile{display:flex;flex-direction:column;gap:12px;justify-content:center;padding:clamp(22px,2.4vw,32px);border:1px dashed rgba(22,22,24,.28);text-decoration:none;color:var(--ink)}
.mk-tile .g-k{color:var(--bronze-ink)}
.mk-tile b{font-family:var(--serif);font-weight:500;font-size:1.3rem;line-height:1.3;letter-spacing:-.01em}
.mk-tile .go{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;margin-top:6px}
.mk-tile:hover,.mk-tile:focus-visible{border-color:var(--bronze);background:#fff}
.mk-chips{margin-top:8px}
.mk-areas .chips span{border-color:var(--line);color:var(--ink);font-size:12px;padding:8px 14px}
.mk-venues .venues{grid-template-columns:repeat(3,minmax(0,1fr));max-width:900px}
.mk-venues .plate{display:block}
.mk-legal{background:var(--paper)}
.mk-legal-in{max-width:820px;padding:28px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.mk-legal h2{margin:12px 0 12px}
.mk-legal-body p{margin:0 0 10px;line-height:1.7}
.mk-legal-links{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}
.mk-legal-links a{color:var(--bronze-ink);text-decoration:underline;text-underline-offset:3px}
.mk-contact-in{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(260px,.9fr);gap:clamp(32px,5vw,72px);align-items:center}
.mk-contact .eyebrow{color:var(--bronze-lt)}
.mk-contact .h2 em{color:var(--bronze-lt)}
.mk-contact .contact-list{list-style:none;margin:0;padding:0;display:grid;gap:0}
.mk-contact .contact-list li{display:flex;flex-direction:column;gap:4px;padding:16px 0;border-top:1px solid var(--line-dk)}
.mk-contact .contact-list li:last-child{border-bottom:1px solid var(--line-dk)}
.mk-contact .contact-list span{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--bronze-lt)}
.mk-contact .contact-list a{font-size:1.15rem;text-decoration:none;overflow-wrap:anywhere}
.mk-other-a{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 24px;padding:26px 30px;background:var(--obsidian);color:var(--alabaster);text-decoration:none;border-top:3px solid var(--bronze)}
.mk-other-a .g-k{color:var(--bronze-lt);flex:0 0 100%}
.mk-other-a b{font-family:var(--serif);font-weight:500;font-size:1.8rem;letter-spacing:-.01em}
.mk-other-a .go{margin-left:auto;margin-top:0;padding:0;color:var(--bronze-lt)}

/* Markets we serve block on brand pages */
.mk-block{padding-top:clamp(28px,4vw,48px);padding-bottom:clamp(28px,4vw,48px)}
.mk-block-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:24px 40px;align-items:center;padding:24px 28px;border:1px solid var(--line);border-left:3px solid var(--bronze)}
.mk-block .g-k{color:var(--bronze-ink);margin:0}
.mk-block-t{margin:6px 0 0;font-family:var(--serif);font-size:1.25rem;letter-spacing:-.01em}
.mk-block ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.mk-block li a{display:flex;flex-direction:column;gap:4px;padding:14px 16px;background:var(--obsidian);color:var(--alabaster);text-decoration:none;height:100%}
.mk-block li b{font-family:var(--serif);font-weight:500;font-size:1.1rem}
.mk-block li span{font-size:.82rem;color:rgba(244,242,238,.65)}
.mk-block li em{color:var(--bronze-lt);padding-top:6px;margin-top:0}
@media(max-width:1100px){
 .mk-co-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:1280px){
 .nav-links .has-sub{display:flex;flex-direction:column;align-items:center;gap:14px}
 .nav-links .has-sub>a::before,.nav-links .has-sub>a::after{display:none}
 .nav-links .sub{position:static;opacity:1;visibility:visible;transform:none;background:none;border:0;padding:0;min-width:0;display:flex;gap:22px}
 .nav-links .sub a{padding:4px 0;font-size:12.5px;opacity:.7;background:none}
}
@media(max-width:860px){
 .mk-hero-in,.mk-contact-in,.mk-block-in{grid-template-columns:1fr}
 .mk-cards,.mk-co-grid,.mk-block ul{grid-template-columns:1fr}
 .mk-venues .venues{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mk-other-a .go{margin-left:0}
 .mk-hero .display{max-width:none}
 .mk-hero .cta-row .btn,.mk-contact .cta-row .btn{width:100%;justify-content:space-between}
}
'''

# v10: the presence layer CSS rides along in the same generated block (see apply_css.py)
from presence_css import CSS as _PRESENCE_CSS
from spos_css import CSS as _SPOS_CSS
from funnels_css import CSS as _FUNNELS_CSS
CSS = CSS + _PRESENCE_CSS + _SPOS_CSS + _FUNNELS_CSS
