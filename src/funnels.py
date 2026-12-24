"""v12 interactive funnel entry points for plexcompanies.com.

Owner audit, GuysThatBuy net-proceeds calculator, and the Sell · Lease · Hold
path. Copy stays factual: no invented rents, door counts, testimonials, or fees.
Estimates on the calculator are labeled as planning figures, not offers.
"""
from growth import ARROW, btn, head
import site_config as SC

AUDIT_PAGE = 'plex-audit.html'
GTB_PAGE = 'gtb-calculator.html'
SNUG = SC.SNUG_HARBOR_URL


def _opts(name, legend, items, cols=2):
    cards = ''.join(
        f'<label><input type="radio" name="{name}" value="{v}" required>{lab}'
        f'{f"<small>{hint}</small>" if hint else ""}</label>'
        for v, lab, hint in items)
    extra = ' fn-3' if cols == 3 else ''
    return (f'<div class="field full"><fieldset class="g-fs"><legend class="g-legend">{legend}</legend>'
            f'<div class="radio-cards g-cols2{extra}">{cards}</div></fieldset>'
            f'<span class="err">Choose one to continue</span></div>')


def audit_form(fid='pm-audit'):
    steps = [
        ('Market', 'Where is the property?',
         _opts('market', 'Market', [
             ('frisco', 'Frisco / North Texas', 'Collin, Denton, and Dallas counties'),
             ('gf', 'Grand Forks / North Dakota', 'Grand Forks, Fargo, and West Fargo'),
         ])),
        ('Property', 'What type of property is it?',
         _opts('ptype', 'Property type', [
             ('sfr', 'Single-family', 'House, townhome, or condo'),
             ('mf', 'Multifamily', 'Duplex through apartment buildings'),
             ('comm', 'Small commercial', 'Office, retail, flex, or shop space'),
         ], cols=3)),
        ('Doors', 'How many doors?',
         _opts('doors', 'Door count', [
             ('1', '1 door', 'One house or one suite'),
             ('2-4', '2–4 doors', 'A small residential set'),
             ('5-19', '5–19 doors', 'A small multifamily or mixed set'),
             ('20+', '20+ doors', 'A larger portfolio'),
         ])),
        ('Situation', 'What is the current situation?',
         _opts('situation', 'Current situation', [
             ('self', 'Self-managing', 'You handle leasing, rent, and repairs'),
             ('switch', 'Switching PM', 'You already use another manager'),
             ('vacant', 'Leasing a vacancy', 'The property is empty or turning'),
             ('buying', 'Buying', 'You are acquiring and need a plan'),
         ])),
        ('Goal', 'What is the biggest goal?',
         _opts('goal', 'Biggest goal', [
             ('noi', 'Raise NOI and cash flow', 'Tighten operations and collections'),
             ('lease', 'Fill vacancies faster', 'Get a qualified tenant in place'),
             ('hands', 'Hands-off operations', 'Stop being the after-hours contact'),
         ], cols=3)),
    ]
    fs = ''
    names = ''
    for i, (label, heading, inner) in enumerate(steps):
        fs += (f'<fieldset class="fn-step" data-step="{i+1}" data-label="{label}"{"" if i == 0 else " hidden"}>'
               f'<legend class="sr">Step {i+1} of 6: {label}</legend>'
               f'<h4 class="fn-sh" tabindex="-1">{heading}</h4>{inner}</fieldset>')
        names += f'<li{" class=on" if i == 0 else ""}>{label}</li>'
    contact = f'''<fieldset class="fn-step" data-step="6" data-label="Your summary" hidden>
<legend class="sr">Step 6 of 6: Your summary</legend>
<h4 class="fn-sh" tabindex="-1">Your operator summary</h4>
<div class="fn-summary" data-summary></div>
<div class="fgrid" style="margin-top:22px">
<div class="field"><label for="{fid}-name">Name</label><input id="{fid}-name" name="name" type="text" autocomplete="name" required><span class="err">Enter your name</span></div>
<div class="field"><label for="{fid}-email">Email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required><span class="err">Enter a valid email</span></div>
<div class="field"><label for="{fid}-phone">Phone</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" required><span class="err">Enter a valid phone (10 digits)</span></div>
<div class="field"><label for="{fid}-address">Property address</label><input id="{fid}-address" name="address" type="text" autocomplete="street-address" required><span class="err">Enter the property address</span></div>
<div class="field"><label for="{fid}-zip">ZIP <span style="font-weight:400;letter-spacing:.06em;text-transform:none">(optional)</span></label><input id="{fid}-zip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="10"><span class="err">ZIP should be 5 digits</span></div>
<div class="field"><label for="{fid}-rent">Monthly gross rent</label><input id="{fid}-rent" name="rent" inputmode="numeric" placeholder="Or pick a range"><span class="err">Enter the monthly rent, or pick a range</span></div>
</div>
<div class="field full"><fieldset class="g-fs"><legend class="g-legend">Or pick a monthly rent range</legend>
<div class="radio-cards g-cols2">{''.join(f'<label><input type="radio" name="rent_band" value="{v}">{lab}</label>' for v, lab in [('u1500', 'Under $1,500'), ('1500-3000', '$1,500 – $3,000'), ('3000-7500', '$3,000 – $7,500'), ('7500-15000', '$7,500 – $15,000'), ('15000+', '$15,000+')])}</div></fieldset>
<span class="err">Enter the monthly rent, or pick a range</span></div>
<div class="field full"><fieldset class="g-fs"><legend class="g-legend">Where do you live?</legend>
<div class="radio-cards g-cols2"><label><input type="radio" name="owner_location" value="local" required>Local to the property</label><label><input type="radio" name="owner_location" value="out_of_state" required>Out of state</label></div></fieldset>
<span class="err">Choose one to continue</span></div>
<div class="field full consent-field"><label class="consent-check"><input type="checkbox" name="consent" value="yes" required> <span>I agree Plex may call or text me about this request. Message and data rates may apply. Reply STOP to opt out and HELP for help. Consent is not a condition of any purchase.</span></label> <a href="privacy.html">Privacy policy</a><span class="err">Please confirm so we can contact you</span></div>
</fieldset>'''
    names += '<li>Summary</li>'
    return f'''<div class="form-card g-card fn-card" id="{fid}-card" data-funnel="audit">
<form id="{fid}" novalidate aria-label="60-second owner rent and cash-flow audit">
<h3>60-second owner audit</h3>
<p class="sub">Five quick questions. You get a practical operator summary before you share contact details.</p>
<p class="fn-mode" data-mode hidden></p>
<div class="g-prog"><div class="g-bar" role="progressbar" aria-label="Audit progress" aria-valuemin="1" aria-valuemax="6" aria-valuenow="1"><i style="width:17%"></i></div>
<p class="g-count" aria-live="polite">Step 1 of 6 · Market</p><ol class="g-names">{names}</ol></div>
<input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign"><input type="hidden" name="utm_content"><input type="hidden" name="utm_term">
<input type="hidden" name="purl_id"><input type="hidden" name="lid">
<input type="hidden" name="page_url"><input type="hidden" name="landing_page"><input type="hidden" name="referrer">
<div class="hp" aria-hidden="true"><label for="{fid}-hp">Company website</label><input id="{fid}-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
{fs}{contact}
<p class="fn-sum err" data-sum role="alert" hidden></p>
<div class="fn-nav"><button class="btn outline sm" type="button" data-back hidden>Back</button>
<button class="btn dark" type="button" data-next>Continue {ARROW}</button>
<button class="btn dark" type="submit" data-submit hidden>Send my audit {ARROW}</button></div>
<noscript><p class="fn-note">This audit needs JavaScript. Call <a href="tel:+18889099718">(888) 909-9718</a> or email <a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a>.</p></noscript>
</form>
<div class="fn-done" data-done hidden tabindex="-1" role="status">
<p class="g-k">Audit ready</p>
<h3>Your summary is below.</h3>
<p data-done-copy></p>
<div data-done-summary></div>
<p class="fn-note">This summary is an operating recommendation, not a rent quote, appraisal, or fee proposal. Fees are covered in writing before you commit.</p>
<p style="margin-top:18px"><a class="btn dark" href="tel:+18889099718">Call (888) 909-9718 {ARROW}</a></p>
</div>
<p class="form-error" data-fail hidden role="alert"></p>
</div>'''


def gtb_form(fid='gtb-calc'):
    bands = ''.join(f'<label><input type="radio" name="retail_band" value="{v}">{lab}</label>'
                    for v, lab in [('u200', 'Under $200k'), ('200-350', '$200k – $350k'),
                                   ('350-500', '$350k – $500k'), ('500+', '$500k+')])
    cond = ''.join(f'<label><input type="radio" name="condition" value="{v}" required>{lab}<small>{h}</small></label>'
                   for v, lab, h in [
                       ('ready', 'Move-in ready', 'A buyer could close without a rehab'),
                       ('cosmetic', 'Needs cosmetic updates', 'Paint, flooring, fixtures'),
                       ('major', 'Needs major repairs', 'Roof, HVAC, foundation, or similar'),
                       ('inherited', 'Inherited, vacant, or tenant-occupied', 'As-is, with contents or a lease in place')])
    time = ''.join(f'<label><input type="radio" name="timeline" value="{v}" required>{lab}</label>'
                   for v, lab in [('asap', 'ASAP (14–30 days)'), ('30_60', '30–60 days'),
                                  ('3_6m', '3–6 months'), ('exploring', 'Just exploring')])
    mort = ''.join(f'<label><input type="radio" name="mortgage" value="{v}" required>{lab}</label>'
                   for v, lab in [('free_clear', 'Owned free and clear'), ('mortgage', 'Have a mortgage'),
                                  ('behind', 'Behind on payments or a tax lien'), ('private', 'Prefer not to say')])
    return f'''<div class="form-card g-card fn-card" id="{fid}-card" data-funnel="gtb">
<form id="{fid}" novalidate aria-label="GuysThatBuy net-proceeds calculator">
<h3>Fast offer / net-proceeds estimator</h3>
<p class="sub">Six short steps. See an illustrative listing net next to an as-is cash range. Estimates only, not an offer.</p>
<p class="fn-mode" data-mode hidden></p>
<div class="g-prog"><div class="g-bar" role="progressbar" aria-label="Calculator progress" aria-valuemin="1" aria-valuemax="6" aria-valuenow="1"><i style="width:17%"></i></div>
<p class="g-count" aria-live="polite">Step 1 of 6 · Property</p></div>
<input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign"><input type="hidden" name="utm_content"><input type="hidden" name="utm_term">
<input type="hidden" name="purl_id"><input type="hidden" name="lid">
<input type="hidden" name="page_url"><input type="hidden" name="landing_page"><input type="hidden" name="referrer">
<div class="hp" aria-hidden="true"><label for="{fid}-hp">Company website</label><input id="{fid}-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
<fieldset class="fn-step" data-step="1" data-label="Property">
<legend class="sr">Step 1 of 6: Property</legend>
<h4 class="fn-sh" tabindex="-1">Where is the property?</h4>
<div class="fgrid">
<div class="field full"><label for="{fid}-street">Street address</label><input id="{fid}-street" name="street" autocomplete="street-address" required><span class="err">Enter the property address</span></div>
<div class="field"><label for="{fid}-zip">ZIP</label><input id="{fid}-zip" name="zip" inputmode="numeric" autocomplete="postal-code" required maxlength="10"><span class="err">Enter a 5-digit ZIP</span></div>
<div class="field"><label for="{fid}-market">Market</label><select id="{fid}-market" name="market" required><option value="">Select</option><option value="gf">Grand Forks / North Dakota</option><option value="frisco">Frisco / North Texas</option></select><span class="err">Choose a market</span></div>
</div></fieldset>
<fieldset class="fn-step" data-step="2" data-label="Value" hidden>
<legend class="sr">Step 2 of 6: Value</legend>
<h4 class="fn-sh" tabindex="-1">If it were fully fixed up, what might it sell for?</h4>
<p class="fn-note">Your best guess is fine. This is not an appraisal.</p>
<div class="field full"><fieldset class="g-fs"><legend class="g-legend">Fixed-up value range</legend><div class="radio-cards g-cols2">{bands}</div></fieldset></div>
<p class="fn-note">or type an amount</p>
<div class="field full"><label for="{fid}-retail">Fixed-up value ($)</label><input id="{fid}-retail" name="retail" inputmode="numeric" placeholder="e.g. 265000"><span class="err">Pick a range or enter an amount</span></div>
</fieldset>
<fieldset class="fn-step" data-step="3" data-label="Condition" hidden>
<legend class="sr">Step 3 of 6: Condition</legend>
<h4 class="fn-sh" tabindex="-1">What shape is it in?</h4>
<div class="field full"><div class="radio-cards g-cols2">{cond}</div><span class="err">Choose one to continue</span></div>
</fieldset>
<fieldset class="fn-step" data-step="4" data-label="Timeline" hidden>
<legend class="sr">Step 4 of 6: Timeline</legend>
<h4 class="fn-sh" tabindex="-1">When would you ideally close?</h4>
<div class="field full"><div class="radio-cards g-cols2">{time}</div><span class="err">Choose one to continue</span></div>
</fieldset>
<fieldset class="fn-step" data-step="5" data-label="Mortgage" hidden>
<legend class="sr">Step 5 of 6: Mortgage</legend>
<h4 class="fn-sh" tabindex="-1">Any mortgage or liens?</h4>
<div class="field full"><div class="radio-cards g-cols2">{mort}</div><span class="err">Choose one to continue</span></div>
</fieldset>
<fieldset class="fn-step" data-step="6" data-label="Your numbers" hidden>
<legend class="sr">Step 6 of 6: Your numbers</legend>
<h4 class="fn-sh" tabindex="-1">Your side-by-side estimate</h4>
<div data-summary></div>
<div class="fgrid" style="margin-top:22px">
<div class="field"><label for="{fid}-name">Name</label><input id="{fid}-name" name="name" autocomplete="name" required><span class="err">Enter your name</span></div>
<div class="field"><label for="{fid}-phone">Phone</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" required><span class="err">Enter a valid phone (10 digits)</span></div>
<div class="field full"><label for="{fid}-email">Email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required><span class="err">Enter a valid email</span></div>
</div>
<div class="field full consent-field"><label class="consent-check"><input type="checkbox" name="consent" value="yes" required> <span>I agree Guys That Buy and Plex may call or text me about this estimate. Message and data rates may apply. Reply STOP to opt out. Consent is not a condition of getting an estimate.</span></label> <a href="privacy.html">Privacy policy</a><span class="err">Please confirm so we can contact you</span></div>
</fieldset>
<p class="fn-sum err" data-sum role="alert" hidden></p>
<div class="fn-nav"><button class="btn outline sm" type="button" data-back hidden>Back</button>
<button class="btn dark" type="button" data-next>Continue {ARROW}</button>
<button class="btn dark" type="submit" data-submit hidden>Send my estimate {ARROW}</button></div>
</form>
<div class="fn-done" data-done hidden tabindex="-1" role="status">
<p class="g-k">Estimate ready</p>
<h3>Your side-by-side is below.</h3>
<p data-done-copy></p>
<div data-done-summary></div>
<p class="fn-note">Every figure is an illustrative estimate pending a walk-through. It is not an offer, appraisal, or listing agreement. Mortgage payoffs and liens come out at closing and are not shown here.</p>
</div>
<p class="form-error" data-fail hidden role="alert"></p>
</div>'''


def tools_strip():
    return f'''<section class="sec tight fn-tools" id="diagnostics" aria-labelledby="fn-tools-h"><div class="wrap">
{head("§", "Interactive diagnostics", "Start with a <em>60-second</em> read.", "Three short tools. Each one ends with a clear next step for the right Plex team.").replace("<h2 ", '<h2 id="fn-tools-h" ')}
<div class="fn-tool-grid">
<a class="fn-tool rv d0" href="{AUDIT_PAGE}"><span class="g-k">Property Management</span><h3>Owner rent and cash-flow audit</h3><p>Market, property type, doors, situation, and goal. A practical operator summary in about a minute.</p><span class="go">Start the audit {ARROW}</span></a>
<a class="fn-tool rv d1" href="{GTB_PAGE}"><span class="g-k">GuysThatBuy</span><h3>Fast offer / net-proceeds calculator</h3><p>See an illustrative listing net next to an as-is cash range before you decide how to sell.</p><span class="go">Open the calculator {ARROW}</span></a>
<a class="fn-tool rv d2" href="real-estate.html#sell-lease-hold"><span class="g-k">Plex Real Estate</span><h3>Sell · Lease · Hold</h3><p>Pick the path that matches the property, then go to the review, the calculator, or the owner audit.</p><span class="go">Choose a path {ARROW}</span></a>
</div></div></section>'''


def audit_section(embed=True):
    form = audit_form('pm-audit') if embed else ''
    live = SC.outbound(SC.PLEX_AUDIT_PAGE, 'property-management.html')
    return f'''<section class="sec fn-audit" id="audit" aria-labelledby="fn-audit-h"><div class="wrap fn-split">
<div class="rv"><p class="eyebrow">Owner diagnostic</p>
<h2 class="h2" id="fn-audit-h">A 60-second rent and <em>cash-flow</em> audit.</h2>
<p class="lede" style="margin-top:18px">Tell us the market, the property, and the goal. You get an operator summary: how we would approach management, where leasing or vacancy work sits, and the next step. No fee quote on this screen.</p>
<ul class="g-ticks"><li>Frisco / North Texas and Grand Forks / North Dakota</li><li>Single-family, multifamily, and small commercial</li><li>Typical reply within one business day after you send the summary</li></ul>
<p class="fn-note">Prefer the dedicated page? <a href="{AUDIT_PAGE}">Open the full audit</a>. The same quiz also lives on the Plex operations app at <a href="{live}" rel="noopener">silentpartneros.com/plex-audit</a>.</p></div>
<div class="rv d1">{form}</div></div></section>'''


def gtb_entry(logical='real-estate.html'):
    live = SC.outbound(SC.GTB_CALCULATOR_PAGE, logical)
    site = SC.outbound(SC.GTB_SITE_URL, logical)
    return f'''<section class="sec paper" id="gtb-entry" aria-labelledby="gtb-entry-h"><div class="wrap">
<div class="fn-live rv"><div><p class="g-k">GuysThatBuy · motivated sellers</p>
<h2 class="h2" id="gtb-entry-h" style="color:var(--alabaster);margin:10px 0 0">Need a fast read on <em>net proceeds</em>?</h2>
<p>Run the calculator here, or open the live GuysThatBuy tool. Either path is an estimate pending a walk-through, not a written offer.</p></div>
<div class="cta-row">{btn(GTB_PAGE, "Open the calculator")}
<a class="btn ghost" href="{live}" rel="noopener">Live GuysThatBuy calculator {ARROW}</a></div></div>
<p class="fn-note" style="margin-top:14px">Guys That Buy is the sister brand that buys with its own money. Grand Forks sellers can also start at <a href="{site}" rel="noopener">guysthatbuy.com</a>.</p>
</div></section>'''


def slh_section():
    pre = SC.outbound(SC.PRE_SITE_URL, 'real-estate.html')
    snug = SC.outbound(SNUG, 'real-estate.html')
    return f'''<section class="sec fn-slh" id="sell-lease-hold" aria-labelledby="slh-h"><div class="wrap">
{head("§", "Sell · Lease · Hold", "Pick the path. <em>We’ll</em> show the next step.", "A short owner diagnostic for brokerage. The 3-Option Review still compares every path side by side.").replace("<h2 ", '<h2 id="slh-h" ')}
<div class="fn-pre rv"><div><p class="g-k">Plex Real Estate</p><p>Listings, buyer work, and the brokerage site live at plexrealestate.com. This page stays the owner review for sell, cash, and hold.</p></div>
<div class="cta-row"><a class="btn dark" href="{pre}" rel="noopener">Visit plexrealestate.com {ARROW}</a>
<a class="btn outline" href="{snug}" rel="noopener">Snug Harbor listing {ARROW}</a></div></div>
<div class="fn-slh-grid" data-slh role="group" aria-label="Sell, lease, or hold">
<button type="button" class="fn-slh-card" data-path="sell" aria-pressed="false"><b>Sell</b><span>Retail listing or a fast as-is cash conversation. Start with net proceeds, then the 3-Option Review.</span></button>
<button type="button" class="fn-slh-card" data-path="lease" aria-pressed="false"><b>Lease</b><span>Fill a vacancy and keep the asset. Start with the owner audit, then Property Management.</span></button>
<button type="button" class="fn-slh-card" data-path="hold" aria-pressed="false"><b>Hold</b><span>Keep the property and hand off operations. Start with the owner audit and a hold projection.</span></button>
</div>
<div class="fn-slh-out" data-slh-out hidden>
<p class="g-k" data-slh-k></p>
<h3 data-slh-h></h3>
<p data-slh-p></p>
<div class="cta-row" data-slh-cta></div>
<form class="fn-slh-form" id="slh-inquiry" data-funnel="slh" novalidate aria-label="Sell, lease, or hold inquiry">
<p class="g-k">Send this path to Plex Real Estate</p>
<input type="hidden" name="goal">
<input type="hidden" name="mode" value="quiz">
<input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign"><input type="hidden" name="utm_content"><input type="hidden" name="utm_term">
<input type="hidden" name="purl_id"><input type="hidden" name="lid">
<input type="hidden" name="page_url"><input type="hidden" name="landing_page"><input type="hidden" name="referrer">
<div class="hp" aria-hidden="true"><label for="slh-hp">Company website</label><input id="slh-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
<div class="fgrid">
<div class="field"><label for="slh-market">Market</label><select id="slh-market" name="market" required><option value="">Select</option><option value="frisco">Frisco / North Texas</option><option value="gf">Grand Forks / North Dakota</option><option value="other">Other</option></select><span class="err">Choose a market</span></div>
<div class="field"><label for="slh-street">Property address</label><input id="slh-street" name="street" autocomplete="street-address" required><span class="err">Enter the property address</span></div>
<div class="field"><label for="slh-zip">ZIP <span style="font-weight:400;letter-spacing:.06em;text-transform:none">(optional)</span></label><input id="slh-zip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="10"><span class="err">ZIP should be 5 digits</span></div>
<div class="field"><label for="slh-timeline">Timeline</label><select id="slh-timeline" name="timeline" required><option value="">Select</option><option value="asap">As soon as I can</option><option value="90">Within 90 days</option><option value="year">This year</option><option value="exploring">Just exploring</option></select><span class="err">Choose a timeline</span></div>
<div class="field"><label for="slh-occupancy">Occupancy</label><select id="slh-occupancy" name="occupancy" required><option value="">Select</option><option value="vacant">Vacant</option><option value="owner">I live there</option><option value="tenant">Tenant-occupied</option><option value="lot">Lot / land</option></select><span class="err">Choose occupancy</span></div>
<div class="field"><label for="slh-condition">Condition</label><select id="slh-condition" name="condition" required><option value="">Select</option><option value="ready">Move-in ready</option><option value="cosmetic">Needs cosmetic updates</option><option value="major">Needs major repairs</option><option value="land">Land only</option></select><span class="err">Choose the condition</span></div>
<div class="field"><label for="slh-name">Name</label><input id="slh-name" name="name" autocomplete="name" required><span class="err">Enter your name</span></div>
<div class="field"><label for="slh-email">Email</label><input id="slh-email" name="email" type="email" autocomplete="email" required><span class="err">Enter a valid email</span></div>
<div class="field"><label for="slh-phone">Phone</label><input id="slh-phone" name="phone" type="tel" autocomplete="tel" required><span class="err">Enter a valid phone (10 digits)</span></div>
</div>
<div class="field full consent-field"><label class="consent-check"><input type="checkbox" name="consent" value="yes" required> <span>I agree Plex may call or text me about this request. Message and data rates may apply. Reply STOP to opt out and HELP for help. Consent is not a condition of any purchase.</span></label> <a href="privacy.html">Privacy policy</a><span class="err">Please confirm so we can contact you</span></div>
<p class="fn-sum err" data-sum role="alert" hidden></p>
<p class="fn-slh-status" data-slh-status hidden role="status"></p>
<button class="btn dark" type="submit">Send this inquiry {ARROW}</button>
</form>
</div>
</div></section>'''


def audit_page_body():
    return (f'<section class="mk-hero dark pr-hero"><div class="wrap mk-hero-in"><div class="mk-hero-copy">'
            f'<p class="eyebrow">Plex Property Management · Owner audit</p>'
            f'<h1 class="display">See the operating plan <em>before</em> the sales call.</h1>'
            f'<p class="lede">Five questions, then a practical summary: management approach, leasing or vacancy focus, and the next step for your market. About 60 seconds.</p>'
            f'<div class="cta-row">{btn("#audit-form", "Start the audit")}</div></div>'
            f'<aside class="mk-office pr-offices"><p class="g-k">Two local offices</p><h2>Frisco and Grand Forks</h2>'
            f'<address><b>Frisco, TX</b><br>5 Cowboys Way #300<br><a class="mk-tel sm" href="tel:+14692244515">(469) 224-4515</a></address>'
            f'<address><b>Grand Forks, ND</b><br>510 N Washington St, Suite 4<br><a class="mk-tel sm" href="tel:+17013569909">(701) 356-9909</a></address>'
            f'<p class="mk-sub">Toll-free <a href="tel:+18889099718">(888) 909-9718</a></p></aside></div></section>'
            f'<section class="sec" id="audit-form"><div class="wrap fn-split"><div class="fn-aside rv"><p class="g-k">What you get</p>'
            f'<h3>An operator summary from the answers you give.</h3><p>The summary uses only the answers you give.</p>'
            f'<ul><li>Management approach for your situation</li><li>Leasing or vacancy focus</li><li>The office and next step for your market</li></ul></div>'
            f'<div class="rv d1">{audit_form("pm-audit")}</div></div></section>')


def gtb_page_body():
    live = SC.outbound(SC.GTB_CALCULATOR_PAGE, GTB_PAGE)
    site = SC.outbound(SC.GTB_SITE_URL, GTB_PAGE)
    return (f'<section class="mk-hero dark"><div class="wrap mk-hero-in"><div class="mk-hero-copy">'
            f'<p class="eyebrow">GuysThatBuy · Net-proceeds calculator</p>'
            f'<h1 class="display">What might you walk away with, <em>listing vs. cash</em>?</h1>'
            f'<p class="lede">A short seller estimator for owners who want a low-friction read before a walk-through. Figures are illustrative, not an offer.</p>'
            f'<div class="cta-row">{btn("#calc", "Run the numbers")}<a class="btn ghost" href="{live}" rel="noopener">Open the live calculator {ARROW}</a></div></div>'
            f'<aside class="mk-office"><p class="g-k">Guys That Buy</p><h2>As-is cash path</h2>'
            f'<address>Sister brand of Plex. Buys with its own money.<br>Grand Forks office · 510 N Washington St<br><a class="mk-tel sm" href="tel:+17017120602">(701) 712-0602</a></address>'
            f'<p class="mk-sub"><a href="{site}" rel="noopener">guysthatbuy.com</a></p></aside></div></section>'
            f'<section class="sec" id="calc"><div class="wrap fn-split"><div class="fn-aside rv"><p class="g-k">How to read it</p>'
            f'<h3>Two columns. Same property.</h3><p>Listing net subtracts typical commissions, closing, repairs, and holding. The cash range is a conservative as-is band. Neither number is a bid.</p>'
            f'<ul><li>You choose the closing path later</li><li>A walk-through still comes before any written offer</li><li>Plex Real Estate can still compare a retail listing</li></ul>'
            f'<p style="margin-top:18px">{btn("real-estate.html#intake", "Get a 3-Option Review", "dark")}</p></div>'
            f'<div class="rv d1">{gtb_form()}</div></div></section>')


def build(shell):
    extra_audit = ('<meta property="og:url" content="' + SC.public_url(AUDIT_PAGE) + '">'
                   '<meta property="og:site_name" content="Plex Companies">')
    extra_gtb = ('<meta property="og:url" content="' + SC.public_url(GTB_PAGE) + '">'
                 '<meta property="og:site_name" content="Plex Companies">')
    shell(AUDIT_PAGE, '60-Second Owner Rent & Cash-Flow Audit | Plex Property Management',
          'A short owner diagnostic for Frisco / North Texas and Grand Forks / North Dakota. Get an operator summary for management, leasing, and next steps.',
          audit_page_body(), sub='Property Management', extra=extra_audit,
          cta=(AUDIT_PAGE, 'Start the audit'), scripts='app.js growth.js funnels.js',
          dbrand='plex-property-management')
    shell(GTB_PAGE, 'Fast Offer / Net-Proceeds Calculator | GuysThatBuy · Plex Companies',
          'Compare an illustrative listing net with an as-is cash range. Estimates only, not an offer. For sellers in Grand Forks and North Texas.',
          gtb_page_body(), sub='Real Estate', extra=extra_gtb,
          cta=(GTB_PAGE, 'Run the calculator'), scripts='app.js growth.js funnels.js',
          dbrand='plex-real-estate')
