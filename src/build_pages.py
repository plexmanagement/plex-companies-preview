#!/usr/bin/env python3
"""Generates the 4 static pages. Run: python3 src/build_pages.py"""
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
ARROW='<svg viewBox="0 0 16 10" width="16" height="10" fill="none" stroke="currentColor" aria-hidden="true"><path d="M0 5h15M11 1l4 4-4 4"/></svg>'
import re as _re0
# ---- Brand system (Plex brand package v1): logos live in assets/brand/ (see src/brand_assets.py) ----
BRAND_KEY={'Companies':'plex-companies','Real Estate':'plex-real-estate','Contracting':'plex-contracting','Development':'plex-development','Property Management':'plex-property-management','Hospitality':'plex-hospitality'}
FAMILY=[('plex-companies','Plex Companies','index.html'),('plex-property-management','Plex Property Management','property-management.html'),
        ('plex-real-estate','Plex Real Estate','real-estate.html'),('plex-contracting','Plex Contracting','contracting.html'),
        ('plex-development','Plex Development','development.html'),('plex-hospitality','Plex Hospitality','hospitality.html')]
def _aspect(key):
    vb=[float(x) for x in _re0.search(r'viewBox="([^"]+)"',open(D+f'assets/brand/{key}-horizontal-reversed.svg').read()).group(1).split()]
    return vb[2]/vb[3]
def logo_img(key,h,cls='logo',alt=''):
    return f'<img class="{cls}" src="assets/brand/{key}-horizontal-reversed.svg" alt="{alt}" width="{round(h*_aspect(key))}" height="{h}">'
def brand(sub='Companies',href='index.html'):
    return f'<a class="brand" href="{href}" aria-label="Plex {sub} home">{logo_img(BRAND_KEY[sub],60)}</a>'
def favicons(sub):
    k=BRAND_KEY[sub]
    return (f'<link rel="icon" href="assets/brand/{k}-favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/brand/{k}-favicon-32.png" type="image/png" sizes="32x32">'
            f'<link rel="apple-touch-icon" href="assets/brand/{k}-favicon-180.png">')
def social(sub,base):
    k=BRAND_KEY[sub]; img=f'{base}assets/brand/{k}-og.jpg'
    return (f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="Plex {sub} logo"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">')
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">'
NAV=[('index.html','Companies'),('property-management.html','Property Mgmt'),('real-estate.html','Real Estate'),('contracting.html','Contracting'),('development.html','Development'),('hospitality.html','Hospitality')]
def header(cur,sub,cta,home=None):
    links=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}{" rel=\"noopener\"" if h.startswith("http") else ""}>{t}</a></li>' for h,t in NAV)
    mk=''.join(f'<li><a href="{m["path"]}"{" aria-current=\"page\"" if m["path"]==cur else ""}>{m["name"]}</a></li>' for m in MK.MARKETS.values())
    mkli=f'<li class="has-sub"><a href="index.html#markets-choose"{" aria-current=\"true\"" if cur in [m["path"] for m in MK.MARKETS.values()] else ""}>Markets</a><ul class="sub" aria-label="Markets">{mk}</ul></li>'
    links=links.replace('</li>','</li>'+mkli,1)
    # v11: Hospitality carries a small dropdown (venues, operators, Silent Partner OS) so the 8th link never crowds the CTA
    _ho=f'<li><a href="hospitality.html"{" aria-current=\"page\"" if cur=="hospitality.html" else ""}>Hospitality</a></li>'
    assert _ho in links
    _hs=[('hospitality.html','Venues'),('hospitality.html#operators','Operators and partners'),('silent-partner-os.html','Silent Partner OS')]
    _hsub=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for h,t in _hs)
    links=links.replace(_ho,f'<li class="has-sub"><a href="hospitality.html"{" aria-current=\"page\"" if cur=="hospitality.html" else (" aria-current=\"true\"" if cur=="silent-partner-os.html" else "")}>Hospitality</a><ul class="sub" aria-label="Hospitality">{_hsub}</ul></li>',1)
    return f"""<header class="site-header"><div class="wrap nav">{brand(sub,home or cur)}
<nav aria-label="Primary"><ul class="nav-links" id="nav-links">{links}<li class="nav-cta"><a class="btn sm" href="{cta[0]}" style="opacity:1">{cta[1]}</a></li></ul></nav>
<button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav-links"><span></span></button></div></header>"""
EHO='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" aria-hidden="true"><path d="M2 7.5L8 2.5l6 5"/><path d="M3.5 6.5V14h9V6.5"/><path d="M6 9h4M6 11.5h4"/></svg>'
TRUST='''<section class="trust" aria-labelledby="trust-h"><div class="wrap trust-in"><h2 class="trust-k" id="trust-h">Memberships &amp; fair housing</h2>
<ul class="trust-logos"><li><img src="assets/brand/equal-housing-logo_small-150x150-1.jpg" width="150" height="150" alt="Equal Housing Opportunity logo" loading="lazy" decoding="async"></li>
<li><img src="assets/brand/small_commercial_R_black_jpg-150x150-1-e1766221740575.jpg" width="98" height="130" alt="REALTOR&reg; logo" loading="lazy" decoding="async"></li>
<li><img src="assets/brand/ccar-logo.jpg" width="945" height="398" alt="Collin County Association of REALTORS&reg; logo" loading="lazy" decoding="async"></li>
<li><img src="assets/brand/NDAR_UPPER-CMYK.png" width="1348" height="471" alt="North Dakota Association of REALTORS&reg; logo" loading="lazy" decoding="async"></li></ul></div></section>'''
FAMILY_STRIP='<nav class="foot-family" aria-label="The Plex family"><h4>The Plex family</h4><ul>'+''.join(f'<li><a href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""} aria-label="{n}">{logo_img(k,34)}</a></li>' for k,n,h in FAMILY)+'<li class="fam-txt"><a href="silent-partner-os.html" aria-label="Silent Partner OS, a Plex product"><span>Silent Partner OS</span><small>A Plex product</small></a></li></ul></nav>'
def footer(sub):
    return TRUST+f'''<footer class="site-footer"><div class="wrap">
<div class="foot-top"><p class="display">Find it. Build it.<br><em>Manage it.</em> Hold it.</p>{brand(sub)}</div>
{FAMILY_STRIP}
<div class="foot-cols">
<div><h4>Platform</h4><ul><li><a href="index.html">Plex Companies</a></li><li><a href="property-management.html">Plex Property Management</a></li><li><a href="real-estate.html">Plex Real Estate</a></li><li><a href="contracting.html">Plex Contracting</a></li><li><a href="development.html">Plex Development</a></li><li><a href="hospitality.html">Plex Hospitality</a></li><li><a href="silent-partner-os.html">Silent Partner OS</a></li><li><a href="https://guysthatbuy.com" rel="noopener">Guys That Buy</a></li></ul><h4 style="margin-top:22px">Markets</h4><ul><li><a href="north-texas.html">North Texas</a></li><li><a href="north-dakota.html">North Dakota</a></li></ul></div>
<div><h4>Frisco / North Texas</h4><address>5 Cowboys Way #300<br>Frisco, TX 75034<br>At The Star<br><a href="tel:+14692244515">(469) 224-4515</a></address><a class="mk-link" href="north-texas.html">North Texas market</a></div>
<div><h4>Grand Forks, ND</h4><address>510 N Washington St, Suite 4<br>Grand Forks, ND 58203<br><a href="tel:+17013569909">(701) 356-9909</a></address><a class="mk-link" href="north-dakota.html">North Dakota market</a></div>
<div><h4>Corporate</h4><address><a href="tel:+18889099718">(888) 909-9718</a><br><a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a><br>Serving owners since 2018</address></div>
</div>
<div class="legal"><span>&copy; <span id="yr">2026</span> Plex Companies. All rights reserved.</span>
<nav aria-label="Legal"><a href="#trec-iabs" data-dialog="trec-iabs">Texas Real Estate Commission Information About Brokerage Services</a><a href="#trec-cpn" data-dialog="trec-cpn">Texas Real Estate Commission Consumer Protection Notice</a><span class="eho">{EHO} Equal Housing Opportunity</span></nav></div>
<p class="license">Plex Real Estate is a licensed real estate brokerage in Texas and North Dakota (North Dakota Real Estate Firm #2864). Brokerage services in Texas are provided under the supervision of the designated sponsoring broker. Calculators and benchmarks on this site are illustrative estimates for planning purposes only and are not appraisals, offers, bids, or investment advice.</p>
</div></footer>
<dialog class="legal-modal" id="trec-iabs" aria-labelledby="iabs-h"><button class="modal-x" data-close aria-label="Close">&times;</button><div class="modal-in"><div class="k">Texas Real Estate Commission</div><h3 id="iabs-h">Information About Brokerage Services</h3><p>Texas law requires all real estate license holders to give this information to prospective buyers, tenants, sellers, and landlords. It explains the types of brokerage representation, a broker’s minimum duties, and how to contact the brokerage and its supervising broker.</p><p>The completed Information About Brokerage Services form for Plex Real Estate, including the broker’s name, license number, and contact information, is available for download.</p><div class="actions"><a class="btn dark sm" href="https://www.trec.texas.gov/forms/information-about-brokerage-services" rel="noopener" target="_blank">View IABS form {ARROW}</a><button class="btn sm" data-close style="border-color:var(--line)">Close</button></div></div></dialog>
<dialog class="legal-modal" id="trec-cpn" aria-labelledby="cpn-h"><button class="modal-x" data-close aria-label="Close">&times;</button><div class="modal-in"><div class="k">Texas Real Estate Commission</div><h3 id="cpn-h">Consumer Protection Notice</h3><p>The Texas Real Estate Commission (TREC) regulates real estate brokers and sales agents, real estate inspectors, home warranty companies, easement and right-of-way agents, and timeshare interest providers. You can find more information and check the status of a license holder at www.trec.texas.gov.</p><p>You can send a complaint against a license holder to TREC. A complaint form is available on the TREC website. TREC administers a Real Estate Recovery Trust Account which may be used to satisfy a civil court judgment against a broker, sales agent, real estate inspector, or easement or right-of-way agent, if certain requirements are met.</p><p>Texas Real Estate Commission · P.O. Box 12188, Austin, Texas 78711-2188 · (512) 936-3000</p><div class="actions"><a class="btn dark sm" href="https://www.trec.texas.gov/forms/consumer-protection-notice" rel="noopener" target="_blank">View official notice {ARROW}</a><button class="btn sm" data-close style="border-color:var(--line)">Close</button></div></div></dialog>'''
import sys as _sys, re as _re
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_copy as GC, growth_docs as GD, site_config as SC, markets as MK
def _doc(title,desc,sub,cta,body,extra='',robots='',scripts='app.js',bodycls='',dbrand=''):
    rb=f'<meta name="robots" content="{robots}">' if robots else ''
    sc=''.join(f'<script src="{s}" defer></script>' for s in scripts.split())
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0A0A0B">{rb}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
{favicons(sub)}
{FONTS}<link rel="stylesheet" href="styles.css">{extra}{SC.head_html()}</head>
<body{bodycls} data-brand="{dbrand or BRAND_KEY[sub]}"><a class="skip" href="#main">Skip to content</a>
{{HEADER}}
<main id="main">{body}</main>
{footer(sub)}
{sc}</body></html>'''
def page(fn,title,desc,sub,cta,body):
    title,desc=GC.META[fn][0],GC.META[fn][1]
    body=GC.enhance(fn,body)+GC.overlays(fn)
    html=_doc(title,desc,sub,cta,body,extra=GC.head_extra(fn,title,desc),scripts='app.js growth.js').replace('{HEADER}',header(fn,sub,cta))
    open(D+fn,'w').write(html)
def _relink(html,prefix):
    return _re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|data:|/|\.\./)([^"]+)"',lambda m:f'{m.group(1)}="{prefix}{m.group(2)}"',html)
def shell(path,title,desc,body,robots='noindex, follow',sub='Companies',extra='',cta=None,scripts='app.js growth.js',dbrand=''):
    depth=path.count('/');prefix='../'*depth
    home={'Companies':'index.html','Real Estate':'real-estate.html','Contracting':'contracting.html','Development':'development.html','Property Management':'property-management.html','Hospitality':'hospitality.html'}[sub]
    cta=cta or ('index.html#start','Start here')
    html=_doc(title,desc,sub,cta,body,extra=social(sub,GC.BASE_URL)+extra,robots=robots,scripts=scripts,bodycls=' class="g-docpage"',dbrand=dbrand).replace('{HEADER}',header('silent-partner-os.html' if path=='silent-partner-os.html' else '',sub,cta,home=home))
    html=_relink(html,prefix)
    os.makedirs(os.path.dirname(D+path),exist_ok=True)
    open(D+path,'w').write(html)

def hero(img,alt,eyebrow,h1,lede,ctas,metrics,cue=True):
    m=''.join(f'<div class="metric"><b>{a}</b><span>{b}</span></div>' for a,b in metrics)
    return f'''<section class="hero"><div class="hero-media"><img src="assets/img/{img}.jpg" alt="{alt}" fetchpriority="high"></div>
<div class="wrap hero-inner"><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="lede">{lede}</p><div class="cta-row">{ctas}</div></div>
{'<div class="scroll-cue">Scroll</div>' if cue else ''}<div class="metrics"><div class="wrap">{m}</div></div></section>'''
def btn(h,t,cls=''): return f'<a class="btn {cls}" href="{h}">{t} {ARROW}</a>'
def head(idx,label,h2,lede='',extra=''):
    return f'<div class="sec-head rv"><div class="idx"><b>{idx}</b>{label}</div><div><h2 class="h2">{h2}</h2>{f"<p class=\"lede\">{lede}</p>" if lede else ""}{extra}</div></div>'
def studio_bar(name):
    return f'<div class="studio-bar"><div class="dots"><i></i><i></i><i></i></div><span>{name}</span><span class="live">Live model</span></div>'
HIDDEN=''.join(f'<input type="hidden" name="{k}">' for k in ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','purl','hsa_ref','page_url','referrer'])
def field(name,label,typ='text',req=True,full=False,opts=None,ph='',auto=''):
    r=' required' if req else ''
    cls='field full' if full else 'field'
    a=f' autocomplete="{auto}"' if auto else ''
    if opts:
        o=''.join(f'<option>{x}</option>' for x in opts)
        inp=f'<select id="{name}" name="{name}"{r}><option value="">Select</option>{o}</select>'
    elif typ=='textarea': inp=f'<textarea id="{name}" name="{name}" placeholder="{ph}"{r}></textarea>'
    else: inp=f'<input id="{name}" name="{name}" type="{typ}" placeholder="{ph}"{a}{r}>'
    return f'<div class="{cls}"><label for="{name}">{label}{"" if req else " <span style=\"font-weight:400;letter-spacing:.06em;text-transform:none\">(optional)</span>"}</label>{inp}<span class="err">{"Enter a valid email" if typ=="email" else "Enter a valid phone" if typ=="tel" else "Required"}</span></div>'
def form_card(fid,title,sub,fields,btn_t,done_t,done_p):
    return f'''<div class="form-card rv d1"><form id="{fid}" data-lead novalidate aria-label="{title}">
<h3>{title}</h3><p class="sub">{sub}</p>
<input type="hidden" name="form_id" value="{fid}">{HIDDEN}
<div class="hp" aria-hidden="true"><label for="{fid}-hp">Company website</label><input id="{fid}-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
<div class="fgrid">{fields}</div>
<p class="consent">By submitting, you agree Plex may contact you by phone, text, or email about your request. Message and data rates may apply. Reply STOP to opt out.</p>
<div class="form-foot"><button class="btn dark" type="submit">{btn_t} {ARROW}</button><span class="secure">Response within one business day</span></div></form>
<div class="success" role="status" aria-live="polite"><svg viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="28" cy="28" r="27" opacity=".35"/><path d="M17 29l7 7 15-16"/></svg><h3>{done_t}</h3><p>{done_p}</p><p class="ref"></p><p style="margin-top:22px"><button class="link" type="button" data-reset style="background:none;border-top:0;border-left:0;border-right:0;cursor:pointer;color:var(--ink)">Submit another</button></p></div></div>'''
ICO={
'sign':'<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M5 24V2M5 4h16v9H5"/><path d="M9 8.5h8"/></svg>',
'bolt':'<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M14.5 2L5 15h7l-1 9 10-13h-7z"/></svg>',
'key':'<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.2"><circle cx="8" cy="13" r="5"/><path d="M13 13h11M20 13v4M23 13v3"/></svg>',
'grid':'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="1.1"><rect x="2" y="2" width="30" height="30"/><path d="M2 12h30M2 22h30M12 2v30M22 2v30"/></svg>',
'scale':'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="1.1"><path d="M17 3v28M7 31h20M5 9h24"/><path d="M5 9l-4 10h8zM29 9l-4 10h8z"/></svg>',
'draw':'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="1.1"><path d="M2 32h30"/><rect x="4" y="22" width="5" height="10"/><rect x="12" y="15" width="5" height="17"/><rect x="20" y="9" width="5" height="23"/><path d="M28 3v29"/></svg>',
'turn':'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="1.1"><path d="M4 16L17 4l13 12"/><path d="M7 14v17h20V14"/><path d="M14 31v-9h6v9"/><path d="M27 4v6"/></svg>',
}
SEAL='<svg class="seal" viewBox="0 0 92 92" fill="none" stroke="currentColor"><circle cx="46" cy="46" r="45" stroke-width=".8"/><circle cx="46" cy="46" r="38" stroke-width=".5" stroke-dasharray="1 3"/><image href="assets/brand/plex-companies-mark-black.svg" x="24" y="24" width="44" height="30"/><text x="46" y="76" font-family="Inter,sans-serif" font-weight="500" font-size="6" letter-spacing="2" text-anchor="middle" fill="currentColor" stroke="none">IN WRITING</text></svg>'

# =========================== INDEX ===========================
# Five-step cycle, in order: Real Estate (find and acquire) -> Contracting (build out) -> Development (entitle) -> Property Management (run the asset) -> Hospitality (operate venues)
FLY_ORDER=[('re','01','Real Estate'),('con','02','Contracting'),('dev','03','Development'),('pm','04','Property Mgmt'),('hosp','05','Hospitality')]
import math as _m
fly_nodes=[(k,n,lbl,round(260+196*_m.cos(_m.radians(-90+72*i))),round(260+196*_m.sin(_m.radians(-90+72*i)))) for i,(k,n,lbl) in enumerate(FLY_ORDER)]
pos={k:(x,y) for k,_,_,x,y in fly_nodes}
edges=''
keys=[k for k,_,_ in FLY_ORDER]
for i in range(5):
    for j in range(i+1,5):
        a_,b_=keys[i],keys[j];(x1,y1),(x2,y2)=pos[a_],pos[b_]
        if (j-i) in (2,3):   # non-adjacent: straight chord
            d=f'M{x1} {y1} L{x2} {y2}'
        else:                # adjacent on the cycle: gentle curve toward the core
            mx,my=(x1+x2)/2,(y1+y2)/2; cx,cy=260+(mx-260)*0.55,260+(my-260)*0.55
            d=f'M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2}'
        edges+=f'<path class="edge" data-a="{a_}" data-b="{b_}" d="{d}"/>'
nodes=''
for k,n,lbl,x,y in fly_nodes:
    ly=y-58 if k=='re' else y+66
    lx=x
    nodes+=f'<g class="node" data-k="{k}" role="button" tabindex="0" aria-label="{lbl}" aria-pressed="false"><circle cx="{x}" cy="{y}" r="40" stroke-width="1"/><text class="nno" x="{x}" y="{y+4}">{n}</text><text class="nlabel" x="{lx}" y="{ly}">{lbl}</text></g>'
flysvg=f'''<svg class="fly-svg" viewBox="-40 -30 600 600" role="group" aria-label="Plex flywheel diagram: Real Estate, Contracting, Development, Property Management, Hospitality"><circle class="ring" cx="260" cy="260" r="196"/><circle class="ring2" cx="260" cy="260" r="250"/>{edges}<circle class="core" cx="260" cy="260" r="70"/><image href="assets/brand/plex-companies-mark-reversed.svg" x="212" y="210" width="96" height="64"/><text x="260" y="300" text-anchor="middle" fill="#B3AEA5" font-family="Inter,sans-serif" font-weight="500" font-size="9" letter-spacing="2.4">PLEX DATA CORE</text>{nodes}</svg>'''

body=hero('hero-companies','Twilight view of a modern limestone and glass mixed-use residential community in North Texas','Frisco, Texas &nbsp;·&nbsp; Grand Forks, North Dakota',
 'One accountable team. <em>Four</em> integrated disciplines.',
 'Plex Companies is a vertically integrated real estate platform. Property management, brokerage, contracting, and development operate as a single team on shared data.',
 btn('#platform','Explore the platform')+btn('#flywheel','See how it compounds','ghost'),
 [('2 <small>Markets</small>','Frisco, TX &amp; Grand Forks, ND'),('5 <small>Companies</small>','Operating brands under one standard'),('100<small>%</small>','Vertically integrated'),('2018 <small>Since</small>','Operating in Frisco, TX &amp; Grand Forks, ND')])

body+=f'''<section class="sec" id="platform"><div class="wrap">{head('01','The platform','Five companies.<br>One <em>standard</em> of accountability.','Most owners juggle a broker, a contractor, and a property manager who blame each other. At Plex, one team answers for the whole life of the asset.')}
<div class="divisions">'''
divs=[('property-management.html','hero-companies-sm','Property Management','Plex Property Management','Leasing, rent collection, maintenance, and owner reporting for residential, multifamily, commercial, and industrial property.','Explore property management'),
('real-estate.html','hero-real-estate-sm','Brokerage','Plex Real Estate','The 3-Option Owner Play: list retail, take a fast as-is cash offer, or keep the asset and cash-flow it.','plexrealestate.com'),
('contracting.html','hero-contracting-sm','Construction','Plex Contracting','Restaurant and commercial finish-outs, residential new builds, rehabs, and portfolio CapEx.','plexcontracting.com'),
('development.html','hero-development-sm','Development','Plex Development','Ground-up, value-add, and build-to-hold projects underwritten on our own rents and costs.','plexcompanies.com/development'),
('hospitality.html',None,'Hospitality','Plex Hospitality','The operating company for our restaurant and bar brands, and a partner for outside operators. Each venue keeps its own name and character.','Meet the venues')]
for i,(h,img,tag,name,p,dom) in enumerate(divs):
    rel=' rel="noopener"' if h.startswith('http') else ''
    ph=f'<img src="assets/img/{img}.jpg" alt="" loading="lazy">' if img else f'<span class="ph-brand">{logo_img("plex-hospitality",72,alt="Plex Hospitality")}</span>'
    body+=f'<a class="division rv d{i}{" hosp" if not img else ""}" href="{h}"{rel}><div class="ph">{ph}<span class="no">0{i+1} / 05</span></div><div class="body"><span class="tag">{tag}</span><h3>{name}</h3><p>{p}</p><span class="go">{dom} {ARROW}</span></div></a>'
body+='</div></div></section>'

VCITY={'varsity-ice-house':'Grand Forks, ND','the-loft-bar':'Grand Forks, ND','deeks-pizza':'Grand Forks, Fargo & West Fargo, ND'}
VENUES=[('varsity-ice-house','Varsity Ice House',720,224),('the-loft-bar','The Loft Bar',720,719),('deeks-pizza',"Deek's Pizza",640,641)]
body+=f'''<section class="sec dark hosp-sec" id="hospitality" data-brand="plex-hospitality" aria-labelledby="hosp-h"><div class="wrap hosp-grid">
<div class="rv"><div class="eyebrow">Plex Hospitality</div>{logo_img("plex-hospitality",84,"logo hosp-logo","Plex Hospitality")}
<h2 class="h2" id="hosp-h">Neighborhood restaurants and bars, run to <em>one standard</em>.</h2>
<p class="lede">Plex Hospitality is the operating company for our restaurant and bar brands. Every venue keeps its own name and character. Plex keeps the operation steady behind it. Outside operators and partners can work with the same team and tools: consulting, operations support, management partnerships, and <a class="link" href="silent-partner-os.html">Silent Partner OS</a>.</p>
<div class="cta-row">{btn('hospitality.html','Meet the venues')}{btn('hospitality.html#operators','Operators and partners','ghost')}</div></div>
<ul class="venues rv d1" aria-label="Plex Hospitality venues">'''
for k,n,w,h in VENUES:
    body+=f'<li><span class="plate"><img src="assets/brand/venues/{k}.png" alt="{n} logo" width="{w}" height="{h}" loading="lazy"></span><span class="vn">{n}<small>{VCITY[k]}</small></span></li>'
body+='</ul></div></section>'

body+=f'''<section class="sec studio-sec" id="flywheel"><div class="wrap">{head('02','Flywheel explorer','Every company makes the other four <em>sharper</em>.','Select a company to see exactly how it feeds the rest of the platform: the hand-offs, the data, and the deal flow.')}
<div class="fly"><div class="rv">{flysvg}</div>
<div class="rv d1"><div class="fly-tabs" role="tablist" aria-label="Companies"><button role="tab" data-k="re" aria-selected="true">Real Estate</button><button role="tab" data-k="con" aria-selected="false">Contracting</button><button role="tab" data-k="dev" aria-selected="false">Development</button><button role="tab" data-k="pm" aria-selected="false">Property</button><button role="tab" data-k="hosp" aria-selected="false">Hospitality</button></div>
<div class="fly-panel" id="fly-panel" aria-live="polite"></div></div></div></div></section>'''

body+=f'''<section class="sec paper"><div class="wrap statement"><figure class="rv"><img src="assets/img/detail-bronze.jpg" alt="Limestone panels meeting a bronze fin and dark glass curtain wall at golden hour" loading="lazy"><figcaption><span>Material discipline</span><span>Plex / 2026</span></figcaption></figure>
<div class="rv d1"><div class="eyebrow">Our operating thesis</div><p class="quote">Services create the deal flow. Ownership creates the wealth. <em>Data keeps us disciplined.</em></p>
<div class="principles"><div class="principle"><span class="n">I.</span><h4>Real rents</h4><p>Underwriting starts from live rent rolls on doors we manage today.</p></div><div class="principle"><span class="n">II.</span><h4>Real $/SF</h4><p>Budgets start from bid-leveled, as-built costs on jobs we completed.</p></div><div class="principle"><span class="n">III.</span><h4>Real deal flow</h4><p>Owner relationships surface opportunities before they reach the market.</p></div></div></div></div></section>'''

body+=f'''<section class="sec"><div class="wrap">{head('03','Portfolio &amp; capability','Built, managed, and held to one <em>standard</em>.')}
<div class="port">
<figure class="tile t1 rv"><img src="assets/img/hero-development.jpg" alt="Five-story concrete and cedar mixed-use development at golden hour" loading="lazy"><figcaption><div><b>Mixed-use &amp; multifamily</b></div><span>Development</span></figcaption></figure>
<figure class="tile t2 rv d1"><img src="assets/img/hero-real-estate-sm.jpg" alt="Modern limestone custom residence at dusk" loading="lazy"><figcaption><div><b>Custom residential</b></div><span>Brokerage</span></figcaption></figure>
<figure class="tile t3 rv d2"><img src="assets/img/market-frisco-gf-sm.jpg" alt="Twilight aerial of a North Texas growth corridor" loading="lazy"><figcaption><div><b>North Texas growth corridor</b></div><span>Markets</span></figcaption></figure>
<figure class="tile t4 rv"><img src="assets/img/hero-contracting-sm.jpg" alt="Restaurant buildout with timber beams and walnut millwork" loading="lazy"><figcaption><div><b>Restaurant finish-out</b></div><span>Contracting</span></figcaption></figure>
<figure class="tile t5 rv d1"><img src="assets/img/residential-build-sm.jpg" alt="Custom home great room under construction with limestone fireplace" loading="lazy"><figcaption><div><b>Custom new build</b></div><span>Contracting</span></figcaption></figure>
<figure class="tile t6 rv d2"><img src="assets/img/detail-bronze-sm.jpg" alt="Limestone, bronze and dark glass architectural detail" loading="lazy"><figcaption><div><b>Material standards</b></div><span>Plex Companies</span></figcaption></figure>
</div></div></section>'''

body+=f'''<section class="sec markets" id="markets"><div class="bg"><img src="assets/img/market-frisco-gf.jpg" alt="" loading="lazy"></div><div class="wrap">{head('04','Two-market command','Two markets. <em>One</em> operating system.','Local teams on the ground in both markets, running on one shared playbook, dataset, and standard.')}
<div class="mkt-grid rv"><div class="mkt"><span class="k">Market 01 · Headquarters</span><h3>Frisco /<br>North Texas</h3><dl><dt>Office</dt><dd>5 Cowboys Way #300<br>Frisco, TX 75034 · The Star</dd><dt>Direct</dt><dd><a href="tel:+14692244515">(469) 224-4515</a></dd><dt>Counties</dt><dd>Collin, Denton &amp; Dallas</dd></dl><a class="btn ghost sm" href="north-texas.html">Explore North Texas</a><div class="chips"><span>Frisco</span><span>Plano</span><span>Prosper</span><span>McKinney</span><span>Allen</span><span>Celina</span><span>The Colony</span><span>Little Elm</span><span>Lewisville</span></div></div>
<div class="mkt"><span class="k">Market 02 · Upper Midwest</span><h3>Grand Forks,<br>North Dakota</h3><dl><dt>Office</dt><dd>510 N Washington St, Suite 4<br>Grand Forks, ND 58203</dd><dt>Direct</dt><dd><a href="tel:+17013569909">(701) 356-9909</a></dd><dt>Region</dt><dd>Grand Forks, Fargo, West Fargo, and Greater Grand Forks, ND &amp; MN</dd></dl><a class="btn ghost sm" href="north-dakota.html">Explore North Dakota</a><div class="chips"><span>Grand Forks</span><span>Fargo</span><span>West Fargo</span><span>East Grand Forks</span><span>Grand Forks AFB</span><span>Red River Valley</span></div></div></div>
<div class="corp rv"><span class="k">Corporate · Toll-free</span><a href="tel:+18889099718">(888) 909-9718</a><a class="btn ghost sm" href="mailto:info@plexmanagement.com">info@plexmanagement.com</a></div></div></section>'''

body+=f'''<section class="sec tight"><div class="wrap cta-band"><div class="rv"><div class="eyebrow">Start a conversation</div><h2 class="h2" style="margin-top:22px">Own property in North Texas or North Dakota? <em>Let’s compare your options.</em></h2></div>
<div class="actions rv d1">{btn('real-estate.html#intake','Get a 3-Option Review','dark')}{btn('development.html#submit','Submit a site','dark')}</div></div></section>'''
page('index.html','Plex Companies | Vertically Integrated Real Estate, Frisco TX & Grand Forks ND','One accountable team across property management, brokerage, contracting, and development in Frisco / North Texas and Grand Forks, ND.','Companies',('real-estate.html#intake','Owner Review'),body)

# =========================== REAL ESTATE ===========================
body=hero('hero-real-estate','Modern limestone and white brick custom residence in Frisco, Texas at dusk','Plex Real Estate &nbsp;·&nbsp; Frisco &amp; Grand Forks',
 'Three paths for your property. <em>One</em> honest recommendation.',
 'List it retail, take a fast as-is cash offer, or keep it and let Plex manage it. We run the numbers on all three so you can decide with the full picture.',
 btn('#studio','Run your numbers')+btn('#intake','Request a 3-Option Review','ghost'),
 [('3 <small>Paths</small>','One owner conversation'),('$0','Repairs on the cash path'),('2018','Managing for owners since'),('2 <small>Markets</small>','North Texas &amp; Grand Forks')])

body+=f'''<section class="sec" id="options"><div class="wrap">{head('01','The 3-Option Owner Play','Your property. Your goals. <em>Every</em> option on the table.','Most agents only sell listings, and most cash buyers only make offers. Plex can do all three, so the advice isn’t tilted toward one answer.')}
<div class="options">
<article class="option rv"><div class="top"><div class="ico">{ICO['sign']}</div><span class="n">Option 01</span></div><span class="via">Plex Real Estate · MLS</span><h3>List Retail</h3><p>Maximize your sale price on the open market with lean, zero-overhead execution.</p><ul><li>Pricing grounded in real comps and Plex PM rent data</li><li>Editorial photography, video &amp; targeted marketing</li><li>Disciplined negotiation through closing</li></ul><p class="best"><b>Best for</b>Move-in-ready homes and owners with time to market</p></article>
<article class="option feature rv d1"><div class="top"><div class="ico">{ICO['bolt']}</div><span class="n">Option 02</span></div><span class="via">Direct · GuysThatBuy.com</span><h3>Fast As-Is Cash Offer</h3><p>A written cash offer from a local buyer who closes with its own money.</p><ul><li>No repairs, no cleaning, no showings</li><li>No commission and no wholesaling</li><li>You choose the closing date</li></ul><p class="best"><b>Best for</b>Inherited homes, heavy repairs, tenant-occupied rentals, tight timelines</p></article>
<article class="option rv d2"><div class="top"><div class="ico">{ICO['key']}</div><span class="n">Option 03</span></div><span class="via">Plex Property Management</span><h3>Keep &amp; Cash-Flow</h3><p>Hold the asset and hand off the work: turnkey leasing and full-service management.</p><ul><li>Rent-ready make-ready through Plex Contracting</li><li>Tenant screening, leasing &amp; 24/7 owner portal</li><li>Keep equity, principal paydown, and appreciation</li></ul><p class="best"><b>Best for</b>Owners with low-rate debt, strong rent, and a long-term view</p></article>
</div></div></section>'''

def rng(id_,label,mn,mx,step,val):
    return f'<div class="ctl"><label for="{id_}">{label}<output for="{id_}"></output></label><input type="range" id="{id_}" min="{mn}" max="{mx}" step="{step}" value="{val}"><div class="scale"><span>{mn:,}</span><span>{mx:,}</span></div></div>'
body+=f'''<section class="sec studio-sec" id="studio"><div class="wrap">{head('02','Owner Wealth Studio','See all three outcomes, <em>side by side</em>.','Move the sliders. Net proceeds today and your five-year hold position update instantly.')}
<div class="studio rv" id="owner-studio">{studio_bar('Plex · 3-Option Owner Wealth &amp; Net Proceeds Studio')}
<div class="studio-body"><div class="controls">
<div><span class="seg-label">Market</span><div class="seg" id="o-market"><button type="button" data-v="frisco" aria-pressed="true">Frisco / N. Texas</button><button type="button" data-v="gf" aria-pressed="false">Grand Forks</button></div></div>
{rng('o-value','Property value',150000,1500000,5000,425000)}
{rng('o-loan','Loan balance',0,1200000,5000,180000)}
{rng('o-rent','Monthly market rent',1000,8000,25,2950)}
{rng('o-rehab','Estimated rehab',0,150000,1000,18000)}
</div>
<div class="outputs">
<div class="kpis"><div class="kpi"><span class="k"><i style="background:var(--bronze)"></i>Retail MLS net</span><div class="v" id="k-retail">$0</div><div class="s" id="k-retail-s"></div></div>
<div class="kpi"><span class="k"><i style="background:rgba(244,242,238,.55)"></i>Fast cash net</span><div class="v" id="k-cash">$0</div><div class="s" id="k-cash-s"></div></div>
<div class="kpi"><span class="k"><i style="background:var(--bronze-lt)"></i>5-yr hold position</span><div class="v" id="k-hold">$0</div><div class="s" id="k-hold-s"></div></div></div>
<div class="panel"><div class="panel-h"><b>Outcome comparison</b><span>Illustrative estimate</span></div>
<div class="bars">
<div class="bar-row"><span class="lbl">Retail MLS sale<small>Plex Real Estate</small></span><div class="track"><div class="fill" id="bar-retail"></div></div><span class="val" id="bv-retail"></span></div>
<div class="bar-row"><span class="lbl">Fast as-is cash<small>GuysThatBuy.com</small></span><div class="track"><div class="fill b2" id="bar-cash"></div></div><span class="val" id="bv-cash"></span></div>
<div class="bar-row"><span class="lbl">Keep 5 years<small>Plex Property Mgmt</small></span><div class="track"><div class="fill b3" id="bar-hold"><span class="seg2"></span></div></div><span class="val" id="bv-hold"></span></div>
</div><div class="legend"><span><i style="background:var(--bronze-lt)"></i>Equity retained</span><span><i style="background:repeating-linear-gradient(135deg,#555 0 3px,var(--bronze-lt) 3px 6px)"></i>Cash flow + principal paydown</span><span id="hold-break"></span></div></div>
<p class="assume"><b>Illustrative estimates, not an offer, appraisal, or guarantee.</b> Retail: 6% commission + 1.5% closing, rehab paid before listing. Cash: 80% of value less rehab, 1% closing, no commission. Hold: 5% vacancy, 8% management, 6% maintenance, property tax &amp; insurance of 2.45% (Frisco) or 1.85% (Grand Forks) of value, 3% annual rent growth, 6.5% loan with 27 years remaining. Hold position = today’s equity + 5-yr net cash flow after rehab + principal paydown; appreciation and future sale costs excluded.</p>
</div></div></div></div></section>'''

body+=f'''<section class="sec paper" id="investors"><div class="wrap split"><figure class="rv"><img src="assets/img/hero-companies-sm.jpg" alt="Modern residential community at blue hour" loading="lazy"></figure>
<div class="rv d1"><div class="eyebrow">Turnkey investor &amp; builder-incentive lane</div><h2 class="h2" style="margin-top:22px">Buy on <em>real</em> rents, not pro forma promises.</h2><p class="lede" style="margin-top:22px">We help investors acquire North Texas and Grand Forks rentals using rent comps from doors we manage, then hand off the keys on day one.</p>
<ol class="steps"><li><div><h4>Underwrite on Plex PM comps</h4><p>Actual achieved rents, days on market, and operating costs by submarket.</p></div></li><li><div><h4>Capture builder incentives</h4><p>New-construction rate buydowns and closing credits, where builders offer them.</p></div></li><li><div><h4>Make-ready by Plex Contracting</h4><p>Durable rental-grade finish specs, priced before you close.</p></div></li><li><div><h4>Lease &amp; manage from day one</h4><p>Marketing, screening, leasing, and reporting through Plex Property Management.</p></div></li></ol>
<p style="margin-top:32px">{btn('#intake','Talk to the investor desk','dark')}</p></div></div></section>'''

body+=f'''<section class="sec dark" id="agents"><div class="wrap">{head('03','For outside agents','Refer the landlord. <em>Keep</em> the listing.','Our Agent Protection Guarantee is put in writing for every outside agent who refers a landlord to Plex Property Management.')}
<div class="pledge rv">{SEAL}<span class="k">Agent Protection Guarantee</span><h3>Your client stays <em style="color:var(--bronze-dk)">your</em> client.</h3>
<blockquote>“When you refer a landlord to Plex Property Management, we manage the property. We don’t take the relationship. If that owner decides to sell, the listing goes back to the referring agent.”</blockquote>
<div class="terms"><div class="term"><b>Referral fee</b><span>Paid per door placed under management; terms in writing</span></div><div class="term"><b>100%</b><span>Of the future listing returns to the referring agent</span></div><div class="term"><b>In writing</b><span>Signed guarantee issued with every referral</span></div></div>
<div class="sigs"><div class="sig"><b>Dylan Kuenzel</b>Founder and Principal, Plex Companies</div><div class="sig"><b>Plex Real Estate</b>Designated Broker</div></div>
<p style="margin-top:36px">{btn('#intake','Refer a landlord','dark')}</p></div></div></section>'''

body+=f'''<section class="sec" id="intake"><div class="wrap form-wrap"><div class="rv"><div class="eyebrow">3-Option Owner Intake</div><h2 class="h2" style="margin-top:22px">Get all three numbers for <em>your</em> property.</h2><p class="lede" style="margin-top:22px">Tell us about the property. Within one business day you’ll get a retail valuation, a written as-is cash offer, and a rental and management projection, with no obligation.</p>
<ul class="contact-list"><li><span>Frisco</span><a href="tel:+14692244515">(469) 224-4515</a></li><li><span>Grand Forks</span><a href="tel:+17013569909">(701) 356-9909</a></li><li><span>Toll-free</span><a href="tel:+18889099718">(888) 909-9718</a></li><li><span>Email</span><a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a></li></ul></div>
{form_card('re-intake','Owner intake','Takes about 60 seconds.',
 '<div class="field full"><label>Most interested in</label><div class="radio-cards"><label><input type="radio" name="interest" value="List Retail" required>List Retail<small>Top MLS price</small></label><label><input type="radio" name="interest" value="Fast Cash">Fast Cash<small>As-is, your date</small></label><label><input type="radio" name="interest" value="Keep and Manage">Keep &amp; Manage<small>Lease &amp; cash-flow</small></label></div><span class="err">Choose one (or pick the closest)</span></div>'+
 field('firstname','First name',auto='given-name')+field('lastname','Last name',auto='family-name')+field('email','Email','email',auto='email')+field('phone','Phone','tel',auto='tel')+
 field('address','Property address',full=True,auto='street-address')+field('market','Market',opts=['Frisco / North Texas','Grand Forks, ND'])+field('timeline','Timeline',opts=['ASAP (under 30 days)','1–3 months','3–6 months','Just exploring'])+
 field('relationship','I am a',opts=['Owner-occupant','Landlord / investor','Heir / estate','Real estate agent (referral)'],full=True)+field('notes','Anything we should know?','textarea',False,True,ph='Condition, tenants, mortgage, goals…'),
 'Request my 3-Option Review','Request received.','A Plex advisor will reach out within one business day with your retail, cash, and keep-and-manage numbers.')}</div></section>'''
page('real-estate.html','Plex Real Estate | The 3-Option Owner Play · Frisco & Grand Forks','List retail, take a fast as-is cash offer, or keep and cash-flow with Plex Property Management. Frisco / North Texas and Grand Forks, ND.','Real Estate',('#intake','Owner Review'),body)

# =========================== CONTRACTING ===========================
body=hero('hero-contracting','Restaurant buildout with exposed timber beams, walnut millwork bar, and polished concrete','Plex Contracting &nbsp;·&nbsp; Frisco / North TX &amp; Grand Forks, ND',
 'Precision buildouts. <em>Budgets</em> that hold.',
 'Restaurant and commercial tenant finish-outs, custom residential builds, rehabs, and portfolio CapEx, all estimated by CSI division and tracked to the dollar.',
 btn('#estimator','Open the estimator')+btn('#bid','Request a bid','ghost'),
 [('CSI <small>01–33</small>','Division-level estimating'),('3 <small>Bids</small>','Leveled per major trade'),('Draw','Lender-ready schedules'),('2 <small>Markets</small>','North Texas &amp; Grand Forks')])

body+=f'''<section class="sec" id="tracks"><div class="wrap">{head('01','Dual-track practice','Commercial precision. <em>Residential</em> craft.')}
<div class="tracks"><article class="track-card rv"><img src="assets/img/hero-contracting-sm.jpg" alt="" loading="lazy"><div class="inner"><span class="eyebrow">Track 01</span><h3>Commercial &amp; Restaurant Tenant Finish-Out</h3><p>From LOI to certificate of occupancy: landlord work-letter coordination, food-service MEP, and storefront, delivered on schedule for opening day.</p><div class="chips"><span>01 General Req.</span><span>06 Millwork</span><span>08 Storefront</span><span>09 Finishes</span><span>11 Food Service</span><span>22 Plumbing</span><span>23 HVAC</span><span>26 Electrical</span><span>28 Life Safety</span></div></div></article>
<article class="track-card rv d1"><img src="assets/img/residential-build-sm.jpg" alt="" loading="lazy"><div class="inner"><span class="eyebrow">Track 02</span><h3>Residential Custom Builds, Rehabs &amp; Portfolio CapEx</h3><p>Custom and spec homes, full-gut rehabs, and scheduled capital programs across rental portfolios, built to finish specs that hold up.</p><div class="chips"><span>New construction</span><span>Full rehab</span><span>Make-ready turns</span><span>Roof &amp; envelope</span><span>Kitchens &amp; baths</span><span>Portfolio CapEx</span></div></div></article></div></div></section>'''

body+=f'''<section class="sec paper"><div class="wrap">{head('02','How we control cost','The discipline behind <em>every</em> number.')}
<div class="caps"><div class="cap rv">{ICO['grid']}<span class="n">01</span><h3>CSI division estimating</h3><p>Line-item budgets by CSI division, benchmarked against our own completed jobs.</p></div>
<div class="cap rv d1">{ICO['scale']}<span class="n">02</span><h3>Subcontractor bid leveling</h3><p>Side-by-side scope comparison, so the low bid is also a complete bid.</p></div>
<div class="cap rv d2">{ICO['draw']}<span class="n">03</span><h3>Lender draw tracking</h3><p>Estimated, committed, paid, and variance by trade, packaged for your lender every draw.</p></div>
<div class="cap rv d3">{ICO['turn']}<span class="n">04</span><h3>Turnkey portfolio turns</h3><p>Standardized make-ready and CapEx for owners managed by Plex Property Management.</p></div></div></div></section>'''

body+=f'''<section class="sec studio-sec" id="estimator"><div class="wrap">{head('03','Scope &amp; CSI cost estimator','Shape the scope. Watch the <em>budget</em> build itself.','Choose a project type, finish level, and square footage to see a division-level budget and a lender draw schedule.')}
<div class="studio rv" id="estimator-studio">{studio_bar('Plex · Scope &amp; CSI Division Cost Estimator')}
<div class="studio-body"><div class="controls">
<div><span class="seg-label">Project type</span><div class="seg" id="e-mode" style="flex-direction:column"><button type="button" data-v="commercial" aria-pressed="true" style="border-right:0;border-bottom:1px solid var(--line-dk2)">Commercial finish-out</button><button type="button" data-v="newbuild" aria-pressed="false" style="border-right:0;border-bottom:1px solid var(--line-dk2)">Residential new build</button><button type="button" data-v="rehab" aria-pressed="false">Rehab / CapEx</button></div></div>
<div><span class="seg-label">Finish level</span><div class="seg" id="e-tier"><button type="button" data-v="std" aria-pressed="true">Standard</button><button type="button" data-v="prem" aria-pressed="false">Premium</button></div></div>
<div class="ctl"><label for="e-sf">Square footage<output for="e-sf"></output></label><input type="range" id="e-sf" min="1000" max="12000" step="100" value="3200"><div class="scale"><span id="e-sf-min">1,000</span><span id="e-sf-max">12,000</span></div></div>
<div class="ctl-panel"><div class="panel-h"><b>Lender draw schedule</b><span>Incl. contingency</span></div><div class="draw-line" id="draw-line"></div><div class="draws" id="draws"></div></div>
</div>
<div class="outputs">
<div class="kpis k4"><div class="kpi"><span class="k">Total budget</span><div class="v" id="e-total"></div><div class="s" id="e-total-s"></div></div><div class="kpi"><span class="k">All-in $/SF</span><div class="v" id="e-psf"></div><div class="s" id="e-psf-s"></div></div><div class="kpi"><span class="k">Contingency</span><div class="v" id="e-cont"></div><div class="s" id="e-cont-s"></div></div><div class="kpi"><span class="k">Duration</span><div class="v" id="e-wks"></div><div class="s" id="e-wks-s"></div></div></div>
<div class="panel"><div class="panel-h"><b>CSI division breakdown</b><span>Hard cost by division</span></div><div class="stack" id="stack"></div><div class="csi" id="csi"></div></div>
<p class="assume"><b>Illustrative planning benchmarks, not a bid.</b> Ranges reflect typical North Texas and Grand Forks costs for the selected scope and finish level. They exclude land, design and permit fees, owner FF&amp;E, and sales tax. A formal estimate follows a site walk and leveled subcontractor bids.</p>
</div></div></div></div></section>'''

body+=f'''<section class="sec" id="bid"><div class="wrap form-wrap"><div class="rv"><div class="eyebrow">Project bid / estimate request</div><h2 class="h2" style="margin-top:22px">Bring us the drawings, or just the <em>idea</em>.</h2><p class="lede" style="margin-top:22px">Share the basics and a Plex estimator will schedule a site walk, confirm scope, and return a CSI-division budget.</p>
<ol class="steps"><li><div><h4>Scope call &amp; site walk</h4><p>Within one week of your request.</p></div></li><li><div><h4>Leveled bids</h4><p>Three bids on each major trade where available.</p></div></li><li><div><h4>Budget &amp; schedule</h4><p>CSI budget, contingency, and draw schedule.</p></div></li></ol></div>
{form_card('con-bid','Estimate request','Plans and photos can follow by email.',
 field('c-name','Full name',auto='name')+field('c-company','Company',req=False,auto='organization')+field('c-email','Email','email',auto='email')+field('c-phone','Phone','tel',auto='tel')+
 field('c-type','Project type',opts=['Restaurant tenant finish-out','Commercial / retail / office finish-out','Residential custom new build','Residential rehab','Portfolio CapEx / turns'])+field('c-market','Location',opts=['Frisco / North Texas','Grand Forks, ND'])+
 field('c-sf','Approx. square feet','number',False,ph='3,200')+field('c-start','Target start',opts=['Within 30 days','1–3 months','3–6 months','6+ months'],req=False)+
 field('c-budget','Budget range',opts=['Under $100K','$100K–$500K','$500K–$1.5M','$1.5M+','Not sure yet'],req=False,full=True)+field('c-scope','Scope summary','textarea',True,True,ph='Space, use, landlord work letter, drawings status…'),
 'Request estimate','Estimate request received.','A Plex estimator will contact you within one business day to schedule a scope call and site walk.')}</div></section>'''
page('contracting.html','Plex Contracting | Tenant Finish-Out, Custom Builds, Rehabs & CapEx','Commercial and restaurant tenant finish-outs, residential custom builds, rehabs, and portfolio CapEx in Frisco / North Texas and Grand Forks, ND.','Contracting',('#bid','Request a Bid'),body)

# =========================== DEVELOPMENT ===========================
body=hero('hero-development','Modern concrete and cedar mixed-use multifamily development at golden hour','Plex Development',
 'Disciplined development. <em>Built</em> to hold.',
 'Ground-up, value-add, and build-to-hold real estate underwritten on actual Plex PM rents and Plex Contracting costs, then managed by our own team.',
 btn('#proforma-sec','Open the Pro Forma Studio')+btn('#submit','Submit a site','ghost'),
 [('150 <small>bps</small>','Minimum target spread'),('Real','Rents &amp; $/SF from our ops'),('Hold','Long-term ownership bias'),('2 <small>Markets</small>','North Texas &amp; Grand Forks')])

body+=f'''<section class="sec"><div class="wrap">{head('01','Strategies','Three strategies. <em>One</em> underwriting standard.')}
<div class="options">
<article class="option rv"><div class="top"><div class="ico">{ICO['grid']}</div><span class="n">01</span></div><span class="via">Ground-up</span><h3>Residential &amp; Commercial</h3><p>Site selection through stabilization: small multifamily, build-to-rent, retail pads, and flex. In-house construction keeps costs in check.</p></div></article>
<article class="option feature rv d1"><div class="top"><div class="ico">{ICO['turn']}</div><span class="n">02</span></div><span class="via">Value-add</span><h3>Repositioning</h3><p>Acquire under-managed assets, renovate to a durable spec, re-lease at market, and lift NOI through Plex PM operations.</p></div></article>
<article class="option rv d2"><div class="top"><div class="ico">{ICO['key']}</div><span class="n">03</span></div><span class="via">Long-term</span><h3>Build-to-Hold</h3><p>Stabilize, refinance, and keep. Assets hand off to Plex Property Management and compound inside the portfolio.</p></div></article>
</div></div></section>'''.replace('</p></div></article>','</p></article>')

body+=f'''<section class="sec studio-sec" id="proforma-sec"><div class="wrap">{head('02','Institutional Pro Forma &amp; Sensitivity Studio','Test the deal before it <em>tests</em> you.','Yield on cost, development spread, refi-out, and a live sensitivity matrix, all from four inputs.')}
<div class="studio rv" id="proforma">{studio_bar('Plex · Development Pro Forma &amp; Sensitivity Studio')}
<div class="studio-body"><div class="controls">
<div class="ctl"><label for="p-cost">Total project cost<output for="p-cost"></output></label><input type="range" id="p-cost" min="2000000" max="60000000" step="250000" value="18500000"><div class="scale"><span>$2M</span><span>$60M</span></div></div>
<div class="ctl"><label for="p-noi">Stabilized annual NOI<output for="p-noi"></output></label><input type="range" id="p-noi" min="100000" max="5000000" step="5000" value="1420000"><div class="scale"><span>$100K</span><span>$5M</span></div></div>
<div class="ctl"><label for="p-cap">Exit cap rate<output for="p-cap"></output></label><input type="range" id="p-cap" min="4" max="8.5" step="0.05" value="5.75"><div class="scale"><span>4.00%</span><span>8.50%</span></div></div>
<div class="ctl"><label for="p-ltc">Construction loan-to-cost<output for="p-ltc"></output></label><input type="range" id="p-ltc" min="40" max="80" step="1" value="65"><div class="scale"><span>40%</span><span>80%</span></div></div>
<p class="assume" style="margin:0">Refinance assumes 65% LTV on stabilized value, 6.25% rate, 30-year amortization.</p>
</div>
<div class="outputs">
<div class="kpis k4"><div class="kpi"><span class="k">Yield on cost</span><div class="v" id="p-yoc"></div><div class="s">Stabilized NOI ÷ total cost</div></div>
<div class="kpi"><span class="k">Development spread</span><div class="v" id="p-spread"></div><span id="p-badge" class="badge pass">Pass</span><div class="s" id="p-spread-s"></div></div>
<div class="kpi"><span class="k">Stabilized value</span><div class="v" id="p-val"></div><div class="s" id="p-val-s"></div></div>
<div class="kpi"><span class="k">Value created</span><div class="v" id="p-created"></div><div class="s" id="p-created-s"></div></div></div>
<div class="two"><div class="panel"><div class="panel-h"><b>Capital stack &amp; refi-out</b><span>At stabilization</span></div>
<div class="csi"><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm">Construction loan</span><span class="amt" id="p-loan"></span></div><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm">Sponsor / LP equity</span><span class="amt" id="p-equity"></span></div><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm">Refinance loan (65% LTV)</span><span class="amt" id="p-refi"></span></div><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm">Net refi proceeds after payoff</span><span class="amt" id="p-net"></span></div><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm" id="p-left-l">Cash left in deal</span><span class="amt" id="p-left" style="color:var(--bronze-lt)"></span></div><div class="csi-row" style="grid-template-columns:1fr auto"><span class="nm">Stabilized DSCR</span><span class="amt" id="p-dscr"></span></div></div>
<div style="margin-top:18px"><div class="track" style="height:10px"><div class="fill" id="p-eqbar"></div></div><p class="assume" style="border:0;padding-top:8px;margin:0" id="p-eqpct"></p></div></div>
<div class="panel"><div class="panel-h"><b>Sensitivity · value created</b><span>Exit cap × cost variance</span></div>
<table class="sens"><thead><tr><th class="rh">Exit cap</th><th>Cost −5%</th><th>Base cost</th><th>Cost +10%</th></tr></thead><tbody id="sens-body"></tbody><caption>Each cell shows value created and, below it, the development spread in bps. Base case outlined.</caption></table></div></div>
<p class="assume"><b>Illustrative screening model, not investment advice or an offer of securities.</b> It excludes lease-up timing, carry, interest reserve, fees, and taxes. Full underwriting uses Plex PM operating data and Plex Contracting CSI budgets.</p>
</div></div></div></div></section>'''

body+=f'''<section class="sec dark"><div class="wrap">{head('03','Deal pipeline','From site to <em>stabilized</em> hand-off.')}
<div class="pipeline rv">
<div class="stage"><span class="n">01</span><h4>Site ID</h4><p>Off-market sourcing through owner relationships and Plex Real Estate.</p></div>
<div class="stage"><span class="n">02</span><h4>Feasibility</h4><p>Zoning, utilities, and a pro forma built on Plex PM rent comps.</p></div>
<div class="stage"><span class="n">03</span><h4>Entitlement</h4><p>Design, permitting, and a final CSI budget from Plex Contracting.</p></div>
<div class="stage"><span class="n">04</span><h4>Construction</h4><p>Draw-tracked delivery with weekly budget-to-actual reporting.</p></div>
<div class="stage"><span class="n">05</span><h4>Lease-up</h4><p>Marketing and leasing to stabilization through Plex PM.</p></div>
<div class="stage"><span class="n">06</span><h4>Hold</h4><p>Refinance, return capital, and manage for the long term.</p></div>
</div></div></section>'''

body+=f'''<section class="sec" id="submit"><div class="wrap form-wrap"><div class="rv"><div class="eyebrow">Land &amp; equity partners</div><h2 class="h2" style="margin-top:22px">Have land, a site, or capital? <em>Let’s</em> talk.</h2><p class="lede" style="margin-top:22px">We partner with landowners, brokers, and aligned capital on projects in North Texas and the Grand Forks region. Every submission gets a response.</p>
<figure style="margin:36px 0 0"><img src="assets/img/detail-bronze-sm.jpg" alt="Architectural detail of limestone and bronze" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover"></figure></div>
{form_card('dev-submit','Site or partnership submission','Confidential. We respond to every submission.',
 field('d-name','Full name',auto='name')+field('d-email','Email','email',auto='email')+field('d-phone','Phone','tel',auto='tel')+
 field('d-role','You are a',opts=['Landowner','Broker','Equity / LP partner','Lender','Builder / developer'])+field('d-location','Site address or area',full=True)+
 field('d-size','Acres / SF',req=False,ph='e.g. 4.2 acres')+field('d-price','Asking price / check size',req=False)+
 field('d-zoning','Zoning / entitlement status',opts=['Entitled','Zoning in place, not platted','Needs rezoning','Unknown','N/A (capital partner)'],req=False,full=True)+
 field('d-details','Details','textarea',True,True,ph='Timing, utilities, existing improvements, investment criteria…'),
 'Submit to Plex Development','Submission received.','Our development team reviews every submission and will respond within one business day.')}</div></section>'''
page('development.html','Plex Development | Ground-Up, Value-Add & Build-to-Hold Real Estate','Institutional development backed by real Plex PM rent data and Plex Contracting cost discipline. North Texas and Grand Forks, ND.','Development',('#submit','Submit a Site'),body)

GD.build(shell)
MK.build(shell,logo_img)
import presence as PR
PR.build(shell,logo_img)
import spos as SP
SP.build(shell)
print('built')
