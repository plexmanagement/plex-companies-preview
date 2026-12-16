"""Plex growth layer (v4): story sections, multi-step lead forms with scoring,
lead magnets, calculator hand-off, cross-sell, FAQ + JSON-LD, engagement overlays.
Builders only. Copy lives in growth_copy.py, guides/playbook in growth_docs.py."""
import json, html as _h
import site_config as SC
BASE_URL = SC.base_href()
ARROW = '<svg viewBox="0 0 16 10" width="16" height="10" fill="none" stroke="currentColor" aria-hidden="true"><path d="M0 5h15M11 1l4 4-4 4"/></svg>'
TIERS = {'hot': 60, 'warm': 30}
PHONE_PTS = 5
SCORING = []   # registry for the marketing playbook: (form_id, brand, question, option, pts)
FORMS = []     # (form_id, brand, offer, page)

def esc(s): return _h.escape(s, quote=True)
def btn(h, t, cls=''): return f'<a class="btn {cls}" href="{h}">{t} {ARROW}</a>'
def mbtn(slug, t, cls='', placement='inline'):
    return f'<button type="button" class="btn {cls}" data-magnet="{slug}" data-placement="{placement}">{t} {ARROW}</button>'
def head(idx, label, h2, lede=''):
    return (f'<div class="sec-head rv"><div class="idx"><b>{idx}</b>{label}</div><div><h2 class="h2">{h2}</h2>'
            + (f'<p class="lede">{lede}</p>' if lede else '') + '</div></div>')

# ------------------------------------------------------------------ fields
_CUR = {'fid': '', 'brand': ''}
def _reg(q, opt, pts):
    if pts: SCORING.append((_CUR['fid'], _CUR['brand'], q, opt, pts))
def _opt(o):
    # o: 'Label' or ('Label', pts) or ('Label', pts, 'persona')
    if isinstance(o, str): return o, 0, ''
    return o[0], (o[1] if len(o) > 1 else 0), (o[2] if len(o) > 2 else '')
def field(name, label, typ='text', req=True, full=False, opts=None, ph='', auto=''):
    fid = _CUR['fid']; iid = f'{fid}-{name}'
    r = ' required' if req else ''
    a = f' autocomplete="{auto}"' if auto else ''
    if opts:
        o = ''
        for x in opts:
            lab, pts, per = _opt(x); _reg(label, lab, pts)
            o += f'<option value="{esc(lab)}"' + (f' data-pts="{pts}"' if pts else '') + (f' data-persona="{per}"' if per else '') + f'>{lab}</option>'
        inp = f'<select id="{iid}" name="{name}"{r}><option value="">Select</option>{o}</select>'
    elif typ == 'textarea':
        inp = f'<textarea id="{iid}" name="{name}" placeholder="{ph}"{r}></textarea>'
    else:
        inp = f'<input id="{iid}" name="{name}" type="{typ}" placeholder="{ph}"{a}{r}>'
    opt = '' if req else ' <span class="opt">(optional)</span>'
    err = 'Enter a valid email' if typ == 'email' else 'Enter a valid phone (10 digits)' if typ == 'tel' else 'Required'
    return f'<div class="field{" full" if full else ""}"><label for="{iid}">{label}{opt}</label>{inp}<span class="err">{err}</span></div>'
def radios(name, label, opts, cols=3):
    """opts: (value, small, pts, persona)"""
    fid = _CUR['fid']; items = ''
    for i, o in enumerate(opts):
        val, small, pts, per = (tuple(o) + ('', 0, ''))[:4]
        _reg(label, val, pts)
        items += (f'<label><input type="radio" name="{name}" value="{esc(val)}"' + (' required' if i == 0 else '')
                  + (f' data-pts="{pts}"' if pts else '') + (f' data-persona="{per}"' if per else '')
                  + f'>{val}' + (f'<small>{small}</small>' if small else '') + '</label>')
    return (f'<div class="field full"><fieldset class="g-fs"><legend class="g-legend">{label}</legend>'
            f'<div class="radio-cards g-cols{cols}">{items}</div></fieldset><span class="err">Choose one (or pick the closest)</span></div>')
def contact(notes_label='Anything we should know?', notes_req=False, company=False):
    out = (field('firstname', 'First name', auto='given-name') + field('lastname', 'Last name', auto='family-name')
           + field('email', 'Email', 'email', auto='email') + field('phone', 'Phone', 'tel', auto='tel'))
    if company: out += field('company', 'Company', req=False, full=True, auto='organization')
    out += field('notes', notes_label, 'textarea', req=notes_req, full=True)
    return out

HIDDEN_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'purl', 'ref', 'code', 'hsa_ref',
               'gclid', 'page_url', 'referrer', 'landing_page', 'first_touch', 'last_touch', 'page']
def hidden(fid, brand, offer):
    h = f'<input type="hidden" name="form_id" value="{fid}"><input type="hidden" name="brand" value="{brand}"><input type="hidden" name="offer" value="{esc(offer)}">'
    h += ''.join(f'<input type="hidden" name="{k}">' for k in HIDDEN_KEYS)
    h += f'<div class="hp" aria-hidden="true"><label for="{fid}-hp">Company website</label><input id="{fid}-hp" name="company_website" tabindex="-1" autocomplete="off"></div>'
    return h
CONSENT = ('<div class="field full consent-field"><label class="consent-check"><input type="checkbox" name="consent" value="yes" required> '
           '<span>I agree Plex may call or text me about this request. Message and data rates may apply. Reply STOP to opt out and HELP for help. Consent is not a condition of any purchase.</span></label> '
           '<a href="privacy.html">Privacy policy</a><span class="err">Please confirm so we can contact you</span></div>')

def begin(fid, brand): _CUR['fid'] = fid; _CUR['brand'] = brand
def gform(fid, brand, offer, page, title, sub, steps, submit, thanks, disclaimer='', card_cls=''):
    """steps: list of (label, fields_html) built after begin(fid, brand)."""
    FORMS.append((fid, brand, offer, page))
    n = len(steps)
    st = ''.join(f'<fieldset class="g-step" data-step="{i+1}" data-label="{esc(l)}"{" hidden" if i else ""}><legend class="sr">Step {i+1} of {n}: {l}</legend><div class="fgrid">{f}</div></fieldset>'
                 for i, (l, f) in enumerate(steps))
    names = ''.join(f'<li{" class=\"on\"" if i == 0 else ""}>{l}</li>' for i, (l, _) in enumerate(steps))
    tiers = ''
    for t in ('hot', 'warm', 'nurture'):
        h, p = thanks[t]
        tiers += f'<div class="g-tier" data-tier="{t}" hidden><h3>{h}</h3><p>{p}</p></div>'
    nxt = ''.join(f'<li><b>{i+1:02d}</b><span>{s}</span></li>' for i, s in enumerate(thanks['steps']))
    after = thanks.get('after', '')
    disc = f'<p class="g-disclaimer">{disclaimer}</p>' if disclaimer else ''
    return f'''<div class="form-card g-card rv d1 {card_cls}" data-gform="{fid}" data-brand="{brand}" data-offer="{esc(offer)}" data-offer-view>
<form id="{fid}" data-slot="{SC.FORM_SLOTS.get(fid, '')}" novalidate aria-label="{esc(title)}">
<h3>{title}</h3><p class="sub">{sub}</p>
<div class="g-prog"><div class="g-bar" role="progressbar" aria-label="Form progress" aria-valuemin="1" aria-valuemax="{n}" aria-valuenow="1"><i style="width:{100/n:.0f}%"></i></div><p class="g-count" aria-live="polite">Step 1 of {n} · {steps[0][0]}</p><ol class="g-names">{names}</ol></div>
{hidden(fid, brand, offer)}{st}
{CONSENT}{disc}
<p class="form-error" role="alert" hidden></p>
<div class="form-foot g-nav"><button class="btn outline sm" type="button" data-back hidden>Back</button><button class="btn dark" type="button" data-next>Continue {ARROW}</button><button class="btn dark" type="submit" data-submit hidden>{submit} {ARROW}</button><span class="secure">Typically a reply within one business day</span></div>
</form>
<div class="g-thanks" hidden role="status" aria-live="polite" tabindex="-1"><svg viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="28" cy="28" r="27" opacity=".35"/><path d="M17 29l7 7 15-16"/></svg>
{tiers}<p class="g-k">What happens next</p><ol class="g-next">{nxt}</ol>{after}<p class="ref"></p></div></div>'''

# ------------------------------------------------------------------ calculator hand-off
def handoff(tool, title, sub, button, done):
    begin(f'handoff-{tool}', tool)
    flds = (field('firstname', 'First name', auto='given-name') + field('email', 'Email', 'email', auto='email')
            + field('phone', 'Phone', 'tel', req=False, auto='tel')
            + field('horizon', 'When are you looking to act?', opts=[('Within 90 days', 30), ('3–12 months', 15), ('Just researching', 0)]))
    FORMS.append((f'handoff-{tool}', tool, title, ''))
    hid = f'handoff-{tool}'
    return f'''<div class="g-handoff rv" data-handoff="{tool}" data-base="30" data-offer-view>
<div class="g-handoff-copy"><p class="eyebrow">Keep this analysis</p><h3>{title}</h3><p>{sub}</p></div>
<form id="{hid}" data-slot="{SC.FORM_SLOTS.get(hid, '')}" novalidate aria-label="{esc(title)}">{hidden(hid, tool, title)}<div class="fgrid">{flds}</div>
{CONSENT}<p class="form-error" role="alert" hidden></p><div class="form-foot"><button class="btn dark" type="submit">{button} {ARROW}</button></div></form>
<div class="g-thanks" hidden role="status" aria-live="polite" tabindex="-1"><h3>{done[0]}</h3><p>{done[1]}</p><p class="g-k">Saved with your request</p><dl class="g-snap"></dl><p class="ref"></p></div></div>'''

# ------------------------------------------------------------------ story blocks
# Verifiable proof points only (no testimonials, ratings, client names, or invented stats). Every item is sourced:
#  - operating since 2018 and the two offices: plexpropertymanagement.com About/Contact pages + brand-package CONTACT-DETAILS-SOURCES.md
#  - Texas + North Dakota licensure: the footer disclosure on every page (ND Real Estate Firm #2864)
#  - five operating companies incl. Plex Hospitality: the Companies hub
#  - response time: the "typically within one business day" promise used on every form
PROOF_ITEMS = {
 'companies': [('2018', 'Operating since'), ('2 offices', 'Frisco, TX (The Star) and Grand Forks, ND'), ('5 companies', 'Real Estate, Contracting, Development, Property Management, Hospitality')],
 'real-estate': [('2018', 'Operating since'), ('TX + ND', 'Licensed brokerage in both states'), ('2 offices', 'Frisco, TX (The Star) and Grand Forks, ND')],
 'contracting': [('2018', 'Operating since'), ('2 offices', 'Frisco, TX (The Star) and Grand Forks, ND'), ('1 business day', 'Typical response to every estimate request')],
 'development': [('2018', 'Operating since'), ('2 offices', 'Frisco, TX (The Star) and Grand Forks, ND'), ('1 business day', 'Typical response to every site submission')],
 'property-management': [('2018', 'Operating since'), ('4 property types', 'Residential, multifamily, commercial, and industrial'), ('2 offices', 'Frisco, TX (The Star) and Grand Forks, ND'), ('24/7', 'Owner portal for statements, payments, and portfolio oversight')],
 'spos': [('2 venues', 'Varsity Ice House and The Loft Bar run on it today'), ('3 tools', 'Connects to Toast, xtraCHEF, and QuickBooks'), ('Daily', 'Night reports are drafted after each close')],
 'hospitality': [('3 brands', 'Varsity Ice House, The Loft Bar, and Deek’s Pizza'), ('5 locations', 'Grand Forks, Fargo, and West Fargo, ND'), ('Late night', 'Deek’s is open daily until 3am'), ('2 bars', 'Varsity Ice House and The Loft Bar on Demers Ave')],
}
def proofbar(key):
    items = ''.join(f'<div><dt>{v}</dt><dd>{l}</dd></div>' for v, l in PROOF_ITEMS[key])
    n4 = ' n4' if len(PROOF_ITEMS[key]) == 4 else ''
    return f'''<dl class="g-proofbar{n4} rv" aria-label="Plex at a glance">{items}</dl>'''
CONTACT_LINES = [('Frisco, TX', 'tel:+14692244515', '(469) 224-4515'), ('Grand Forks, ND', 'tel:+17013569909', '(701) 356-9909'), ('Toll-free', 'tel:+18889099718', '(888) 909-9718')]
def contact_strip(h2, lede, anchor_href, anchor_text):
    """Published office lines only (plexpropertymanagement.com). No personal lines, no named reps unless verified."""
    li = ''.join(f'<li><span>{k}</span><a href="{h}">{t}</a></li>' for k, h, t in CONTACT_LINES)
    return f'''<section class="sec tight g-contact" id="contact"><div class="wrap g-contact-in"><div class="rv"><p class="eyebrow">Talk to the team</p><h2 class="h2">{h2}</h2><p class="lede">{lede}</p></div>
<div class="rv d1"><ul class="contact-list">{li}<li><span>Email</span><a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a></li></ul>
<p class="g-contact-cta"><a class="btn dark sm" href="{anchor_href}">{anchor_text} {ARROW}</a></p></div></div></section>'''
CYCLE = [('01', 'Real Estate', 'Find and acquire', 'real-estate.html'), ('02', 'Contracting', 'Build out', 'contracting.html'), ('03', 'Development', 'Entitle', 'development.html'),
         ('04', 'Property Management', 'Run the asset', 'property-management.html'), ('05', 'Hospitality', 'Operate venues', 'hospitality.html')]
def cycle_strip(intro='Plex’s five companies work as one cycle, so the plan you make for one asset carries through every step.'):
    li = ''.join(f'<li{" class=hosp" if n == "05" else ""}><a href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""}><span class="n">{n}</span><b>{t}</b><span class="d">{d}</span></a></li>' for n, t, d, h in CYCLE)
    return f'''<div class="g-cycle" role="group" aria-label="The Plex cycle"><p class="g-k">The Plex cycle</p><p>{intro}</p><ol>{li}</ol>
<p class="g-cycle-note">Plex Hospitality is the operating arm of the cycle: proof that we run real businesses on real property.</p></div>'''
def story(idx, label, h2, lede, problem, stakes, success, proof='companies'):
    def card(k, t, p): return f'<article class="g-sc rv"><p class="g-k">{k}</p><h3>{t}</h3><p>{p}</p></article>'
    return f'''<section class="sec g-story" id="story"><div class="wrap">{head(idx, label, h2, lede)}
<div class="g-story-grid">{card("The problem", *problem)}{card("What waiting costs", *stakes)}{card("What success looks like", *success)}</div>
{proofbar(proof)}</div></section>'''
def plan(idx, label, h2, guide, steps, direct, transitional, dark=True):
    g = ''.join(f'<li><b>{t}</b><span>{p}</span></li>' for t, p in guide)
    s = ''.join(f'<li class="rv d{i}"><span class="g-n">Step {i+1:02d}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(steps))
    return f'''<section class="sec {"dark" if dark else "paper"} g-plan" id="plan"><div class="wrap">{head(idx, label, h2)}
<div class="g-plan-grid"><div class="g-guide rv"><p class="g-k">Why Plex is the right guide</p><ul>{g}</ul></div>
<div><ol class="g-steps">{s}</ol><div class="cta-row g-cta">{direct}{transitional}</div></div></div></div></section>'''
def cross(items, h2='One platform. <em>Every</em> next step.'):
    c = ''.join(f'<a class="g-x rv" href="{href}"{" rel=\"noopener\"" if href.startswith("http") else ""}><span class="g-k">{k}</span><h3>{t}</h3><p>{p}</p><span class="go">{cta} {ARROW}</span></a>'
                for k, t, p, href, cta in items)
    return f'''<section class="sec paper g-cross" id="flywheel-next"><div class="wrap">{head("↻", "The Plex flywheel", h2, "Each company feeds the next. When your goal changes, you don’t have to start over with a new company.")}
<div class="g-x-grid{' g4' if len(items) > 3 else ''}">{c}</div></div></section>'''
def faq(items, idx='FAQ', h2='Questions owners <em>actually</em> ask.', lede='If yours isn’t here, ask it in your review. Fee and structure questions are always covered in writing before you commit.'):
    d = ''.join(f'<details class="g-q rv"><summary><span>{q}</span><i aria-hidden="true"></i></summary><div class="g-a"><p>{a}</p></div></details>' for q, a in items)
    return f'''<section class="sec g-faq" id="faq"><div class="wrap">{head(idx, "Straight answers", h2, lede)}
<div class="g-faq-list">{d}</div></div></section>'''
def faq_ld(items):
    import re
    strip = lambda s: _h.unescape(re.sub(r'<[^>]+>', '', s))
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in items]}

# ------------------------------------------------------------------ structured data (real facts only)
FRISCO = {'@type': 'PostalAddress', 'streetAddress': '5 Cowboys Way #300', 'addressLocality': 'Frisco', 'addressRegion': 'TX', 'postalCode': '75034', 'addressCountry': 'US'}
GF = {'@type': 'PostalAddress', 'streetAddress': '510 N Washington St, Suite 4', 'addressLocality': 'Grand Forks', 'addressRegion': 'ND', 'postalCode': '58203', 'addressCountry': 'US'}
AREAS = [{'@type': 'City', 'name': n} for n in ['Frisco, TX', 'Plano, TX', 'Prosper, TX', 'McKinney, TX', 'Allen, TX', 'Celina, TX', 'Grand Forks, ND', 'Fargo, ND', 'West Fargo, ND', 'East Grand Forks, MN']]
ORG = {'@type': 'Organization', '@id': BASE_URL + '#org', 'name': 'Plex Companies', 'url': SC.public_url('index.html'), 'foundingDate': '2018',
       'email': 'info@plexmanagement.com', 'telephone': '+1-888-909-9718', 'address': [FRISCO, GF], 'areaServed': AREAS,
       'logo': BASE_URL + 'assets/brand/plex-companies-favicon-180.png',
       'subOrganization': [{'@type': 'Organization', 'name': 'Plex Property Management', 'url': SC.public_url('property-management.html'), 'sameAs': ['https://plexpropertymanagement.com']},
                           {'@type': 'RealEstateAgent', 'name': 'Plex Real Estate', 'legalName': 'Kuenzel Realty LLC', 'url': SC.public_url('real-estate.html')},
                           {'@type': 'GeneralContractor', 'name': 'Plex Contracting', 'url': SC.public_url('contracting.html')},
                           {'@type': 'Organization', 'name': 'Plex Development', 'url': SC.public_url('development.html')},
                           {'@type': 'Organization', 'name': 'Plex Hospitality', 'url': SC.public_url('hospitality.html')}]}
def offices(typ, name, url, desc):
    types = list(typ) if isinstance(typ, (list, tuple)) else [typ]
    if 'RealEstateAgent' in types and 'LocalBusiness' not in types:
        types.append('LocalBusiness')
    out = []
    for city, addr, tel in [('Frisco', FRISCO, '+1-469-224-4515'), ('Grand Forks', GF, '+1-701-356-9909')]:
        node = {'@type': types if len(types) > 1 else types[0], 'name': f'{name} — {city}', 'url': url, 'description': desc,
                'telephone': tel, 'email': 'info@plexmanagement.com', 'address': addr, 'areaServed': AREAS,
                'parentOrganization': {'@id': BASE_URL + '#org'}}
        if 'RealEstateAgent' in types:
            node['legalName'] = 'Kuenzel Realty LLC'
            node['identifier'] = {'@type': 'PropertyValue', 'name': 'North Dakota Real Estate Firm', 'value': '2864'}
        out.append(node)
    return out
def jsonld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'

# ------------------------------------------------------------------ overlays
def magnet_modal():
    begin('magnet', 'magnet')
    flds = (field('firstname', 'First name', auto='given-name') + field('email', 'Email', 'email', auto='email')
            + field('market', 'Market', opts=[('Frisco / North Texas', 10), ('Grand Forks, ND', 10), ('Other', 0)])
            + field('role', 'I am a', opts=[('Property owner', 20, 'owner'), ('Investor', 20, 'investor'), ('Real estate agent', 10, 'agent'),
                                            ('Business owner / tenant', 15), ('Landowner or developer', 20, 'builder'), ('Capital partner', 15, 'investor')]))
    FORMS.append(('magnet-*', 'all', 'Gated guide download', ''))
    return f'''<dialog class="g-modal" id="g-magnet" aria-labelledby="g-mg-h"><button class="modal-x" type="button" data-gclose aria-label="Close">&times;</button>
<div class="g-modal-in"><div class="g-mg-form"><p class="k" id="g-mg-k">Free guide</p><h3 id="g-mg-h">Guide</h3><p class="g-mg-d" id="g-mg-d"></p>
<form id="magnet" data-slot="{SC.FORM_SLOTS.get('magnet', '')}" novalidate aria-label="Get the guide">{hidden("magnet", "magnet", "guide")}<input type="hidden" name="magnet">
<div class="fgrid">{flds}</div>{CONSENT}<p class="form-error" role="alert" hidden></p><div class="form-foot"><button class="btn dark" type="submit">Send me the guide {ARROW}</button></div></form></div>
<div class="g-thanks" hidden role="status" aria-live="polite" tabindex="-1"><p class="k">Unlocked</p><h3>Your guide is ready.</h3><p>Open it now, print it, or save it as a PDF. A copy of your request is saved with your details.</p>
<div class="cta-row"><a class="btn dark" id="g-mg-open" href="#" target="_blank" rel="noopener">Open the guide {ARROW}</a><a class="btn outline" id="g-mg-next" href="#">Book a review instead</a></div><p class="ref"></p></div></div></dialog>'''
def toast(slug, line, cta):
    return f'''<aside class="g-toast" id="g-toast" hidden aria-label="Free guide offer"><button type="button" class="g-x-close" data-gclose aria-label="Dismiss offer">&times;</button>
<p class="g-k">Free guide</p><p class="g-toast-t">{line}</p><button type="button" class="btn sm" data-magnet="{slug}" data-placement="scroll_toast">{cta} {ARROW}</button></aside>'''
def sticky(primary, secondary):
    (h1, t1), (h2, t2) = primary, secondary
    return f'''<div class="g-sticky" id="g-sticky" role="region" aria-label="Quick actions"><a class="btn sm" href="{h1}" data-cta="sticky_primary">{t1}</a><a class="btn sm ghost" href="{h2}" data-cta="sticky_secondary">{t2}</a><button type="button" class="g-x-close" data-gclose aria-label="Hide quick actions">&times;</button></div>'''
def config(d):
    d = dict(d); d['tiers'] = TIERS; d['phonePts'] = PHONE_PTS
    return '<script type="application/json" id="g-config">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def insert_before(t, anchor, html, required=True):
    i = t.find(anchor)
    if i < 0:
        if required: raise SystemExit(f'anchor not found: {anchor[:60]}')
        return t
    return t[:i] + html + t[i:]
def insert_after_section(t, anchor, html):
    i = t.find(anchor); assert i >= 0, anchor
    j = t.find('</section>', i) + len('</section>')
    return t[:j] + html + t[j:]
def append_in_section(t, anchor, html):
    i = t.find(anchor); assert i >= 0, anchor
    j = t.find('</section>', i); assert t[j-6:j] == '</div>', t[j-30:j]
    return t[:j-6] + html + t[j-6:]
def replace_form(t, fid, new):
    s = t.find(f'<div class="form-card rv d1"><form id="{fid}"'); assert s >= 0, fid
    end_marker = 'Submit another</button></p></div></div>'
    e = t.find(end_marker, s); assert e > 0
    return t[:s] + new + t[e + len(end_marker):]
def replace_hero(t, h1, lede, ctas):
    import re
    hs = t.find('<section class="hero">'); he = t.find('</section>', hs)
    hero = t[hs:he]
    hero = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', hero, count=1, flags=re.S)
    hero = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{lede}</p>', hero, count=1, flags=re.S)
    hero = re.sub(r'<div class="cta-row">.*?</div>', f'<div class="cta-row">{ctas}</div>', hero, count=1, flags=re.S)
    return t[:hs] + hero + t[he:]
