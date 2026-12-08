"""v11: Silent Partner OS product page (silent-partner-os.html) and its standalone onboarding wizard.

Facts come from a READ-ONLY inventory of the plexmanagement/silent-partner-os repo (README, AGENTS.md module map and a
few module headers), fetched 8 Dec 2026. Claims are limited to what that code does today, described generally:
no internal people, no 701 Foundation, no GTB / Plex intel, no financials, no metrics, no prices.
Anything that does not exist yet (self-serve onboarding, per-operator workspaces, other POS/accounting connections, plain-English
questions, in-app billing) is labelled "Coming soon".

The wizard is NEW and standalone (spos.js). It does not use growth.js form logic. It posts to SPOS_ONBOARDING_ENDPOINT in
src/site_config.py; blank (the default) means PREVIEW MODE and nothing is sent."""
from growth import ARROW, btn, head, faq, faq_ld, cross, contact_strip, proofbar, jsonld, esc, BASE_URL, ORG
import presence as PR
import site_config as SC

PATH = 'silent-partner-os.html'
T = 'Silent Partner OS | Operating Software for Independent Bars & Restaurants · A Plex Product'
D = ('Silent Partner OS is the operating system Plex built to run Varsity Ice House and The Loft Bar: live owner numbers, leads and reviews, '
     'digital signage, pre-shift boards, and AI-written reports. Onboarding for outside operators is by request.')

SP_FAQ = [
 ('What is Silent Partner OS?', 'It is the operating system Plex built to run its own bars: one place for the owner and manager to see daily operations, cash, reviews, signage, and pre-shift boards, drawing on the tools the bar already uses. It is not a guest-facing app.'),
 ('Is it available to outside operators today?', 'By request. Silent Partner OS runs Varsity Ice House and The Loft Bar today, and Plex is opening it to outside operators. The Plex team onboards each operator personally while self-serve sign-up is built, which is why those items are marked coming soon.'),
 ('Which POS and accounting systems does it work with?', 'It is built around Toast, xtraCHEF, and QuickBooks today. If you use something else, tell us in the onboarding form and we will say plainly what works now and what does not.'),
 ('Does it replace my POS or my accountant?', 'No. It reads from the tools you already use and shows the picture in one place. Your POS still runs the register and your books stay your books.'),
 ('Who can see my numbers?', 'Access is by invitation, with a role for each person and access set per venue. The owner decides who sees what.'),
 ('What does the AI assistant do?', 'It drafts night and period reports from your numbers. If the AI service is unavailable, a rules-based summary is used so the report still arrives. Asking questions in plain English is coming soon.'),
 ('Does the onboarding form sign me up automatically?', 'Not yet. Submitting it starts a conversation with the Plex team, and nothing is set up automatically. While this site is in preview, the form does not send anything at all.'),
 ('How much does it cost?', 'Plans are not published yet. Use the form or call the Plex office and we will walk through options with you.'),
]

LIVE = [
 ('Daily Ops', 'Net sales, guests, ticket average, labor percent, and dayparts for the last close, with labor split between front and back of house.'),
 ('Owner numbers and cash', 'Owner views of sales and payables, cash tracked by till, safe, ATM, and deposits in transit, and a goals board that reads closed months from QuickBooks.'),
 ('Night and period reports', 'Written summaries of the night and the period, drafted by an AI assistant with a rules-based fallback so a report always arrives.'),
 ('Reviews and SEO', 'Google reviews pulled into one view with staff mentions, plain-English notes when a pull fails, and an SEO view.'),
 ('Digital signage and LED ticker', 'Per-venue playlists for vestibule, restroom, and pre-shift screens, plus an LED ticker for scores, lines, and promos.'),
 ('Pre-shift check-in and boards', 'A pre-shift screen with the game guide, positive-only leaderboards, and a QR for quick team feedback, plus back-of-house sales boards.'),
 ('Cost and margin', 'Food and beverage cost views fed by invoices, with discounts and comps in view.'),
 ('Operations toolkit', 'Disposables counts with reorder points, keg tracking, gift cards, a calendar plan, a hiring pipeline, and event quote requests.'),
]
SOON = [
 ('Self-serve onboarding', 'Sign up, connect your tools, and go live without waiting on a person. Today the Plex team guides onboarding.'),
 ('Connect your own tools', 'Self-serve connections to your POS and accounting system with a secure sign-in.'),
 ('A workspace for each operator', 'A separate, private workspace for every operator, with its own people and access.'),
 ('Ask your numbers', 'Ask questions in plain English and get answers from your own data.'),
 ('Plans and billing', 'Choose a plan and manage billing inside the product.'),
]
PROBLEMS = [
 ('Your numbers live in four places.', 'Sales and labor sit in the POS, invoices in one tool, the books in another, and a spreadsheet ties them together. Silent Partner OS reads from them and puts the picture in one view.'),
 ('You hear about a bad night days later.', 'A daily ops view and an AI-written night report land after the close: net sales, guests, ticket average, labor, and dayparts.'),
 ('Cash is a black box.', 'Tills, safe, ATMs, and deposits in transit are tracked as counts, fills, drops, and deposits, with stale counts flagged.'),
 ('The floor never sees the plan.', 'Digital signage and pre-shift boards put the game guide, sales boards, and positive-only leaderboards where the team already looks.'),
 ('Reviews and leads slip through.', 'Google reviews come into one place, and event quote requests are captured from a public form.'),
]

def _chip(kind):
    return ('<span class="sp-chip live">Live at Plex venues</span>' if kind == 'live' else '<span class="sp-chip soon">Coming soon</span>')

def _mod(i, t, p, kind):
    return f'<article class="sp-mod {kind} rv d{i % 3}"><h4>{t}</h4><p>{p}</p>{_chip(kind)}</article>'

# ---------------------------------------------------------------------------------------------- wizard
POS = ['Toast', 'Square', 'Clover', 'Aloha or NCR', 'Lightspeed', 'SpotOn', 'Another POS', 'No POS yet']
ACCT = ['QuickBooks Online', 'QuickBooks Desktop', 'Xero', 'Another system', 'Spreadsheets only', 'None yet']
VENUE = ['Sports bar', 'Bar or tavern', 'Restaurant', 'Brewery or taproom', 'Nightclub or music venue', 'Other']
LOCS = [('1', 'One venue'), ('2–3', 'Two or three'), ('4–10', 'Four to ten'), ('11+', 'Eleven or more')]
GOALS = ['See sales, labor, and cash in one place', 'Keep owners and silent partners informed', 'Digital signage and pre-shift boards',
         'Track reviews and leads', 'AI-written night and period reports', 'Not sure yet, show me what is possible']
ROLES = ['Owner', 'Silent partner or investor', 'General manager or manager', 'Other']
STEP_NAMES = ['Your business', 'Locations', 'Your tools', 'Your goals', 'How to reach you']

def _sel(id_, name, label, opts, ph='Select'):
    o = ''.join(f'<option value="{esc(x)}">{x}</option>' for x in opts)
    return (f'<div class="field full"><label for="{id_}">{label}</label><select id="{id_}" name="{name}" required aria-describedby="{id_}-e"><option value="">{ph}</option>{o}</select>'
            f'<span class="err" id="{id_}-e">Please choose one</span></div>')

def _txt(id_, name, label, type_='text', ac='', req=True, err='This field is required', extra=''):
    return (f'<div class="field full"><label for="{id_}">{label}{"" if req else " (optional)"}</label>'
            f'<input id="{id_}" name="{name}" type="{type_}"{f" autocomplete=\"{ac}\"" if ac else ""}{" required" if req else ""} aria-describedby="{id_}-e"{extra}>'
            f'<span class="err" id="{id_}-e">{err}</span></div>')

def wizard():
    ids = 'spw'
    names = ''.join(f'<li{" class=on" if i == 0 else ""}>{n}</li>' for i, n in enumerate(STEP_NAMES))
    loc = ''.join(f'<label><input type="radio" name="locations" value="{v}" required>{v}<small>{t}</small></label>' for v, t in LOCS)
    goals = ''.join(f'<label><input type="checkbox" name="goals" value="{esc(g)}">{g}</label>' for g in GOALS)
    steps = [
      ('Tell us about your business',
       _txt('spw-biz', 'business_name', 'Business name', ac='organization', err='Enter your business name')
       + _sel('spw-type', 'venue_type', 'Venue type', VENUE)),
      ('How many locations?',
       f'<div class="field full" data-group="locations"><fieldset class="g-fs"><legend class="g-legend">Number of locations</legend><div class="radio-cards g-cols2">{loc}</div></fieldset><span class="err" id="spw-loc-e">Choose one</span></div>'),
      ('Which tools do you use today?',
       _sel('spw-pos', 'pos', 'Point of sale (POS)', POS) + _sel('spw-acct', 'accounting', 'Accounting system', ACCT)
       + '<p class="sp-hint full">Silent Partner OS is built around Toast, xtraCHEF, and QuickBooks today. Tell us what you use and we will say plainly what works now.</p>'),
      ('What would you like it to do?',
       f'<div class="field full" data-group="goals"><fieldset class="g-fs"><legend class="g-legend">Pick everything that applies</legend><div class="radio-cards g-cols2">{goals}</div></fieldset><span class="err" id="spw-goals-e">Choose at least one</span></div>'
       '<div class="field full"><label for="spw-notes">Anything else we should know? (optional)</label><textarea id="spw-notes" name="notes" rows="3" maxlength="600"></textarea></div>'),
      ('How should we reach you?',
       _txt('spw-name', 'contact_name', 'Your name', ac='name', err='Enter your name')
       + _txt('spw-email', 'email', 'Email', 'email', 'email', err='Enter a valid email address')
       + _txt('spw-phone', 'phone', 'Phone', 'tel', 'tel', req=False, err='Enter a valid phone number')
       + _sel('spw-role', 'role', 'Your role', ROLES)
       + '<div class="field full" data-group="consent"><label class="sp-consent"><input type="checkbox" id="spw-consent" name="consent" value="yes" required aria-describedby="spw-consent-e"><span>I agree to be contacted by Plex about Silent Partner OS.</span></label><span class="err" id="spw-consent-e">Please confirm so we can contact you</span></div>'),
    ]
    fs = ''
    for i, (h, inner) in enumerate(steps):
        fs += (f'<fieldset class="sp-step" data-step="{i+1}" data-label="{STEP_NAMES[i]}"{"" if i == 0 else " hidden"}><legend class="sr">Step {i+1} of 5: {STEP_NAMES[i]}</legend>'
               f'<h4 class="sp-sh" tabindex="-1">{h}</h4><div class="fgrid">{inner}</div></fieldset>')
    return f'''<div class="form-card g-card sp-wiz" id="spos-wizard" data-brand="silent-partner-os">
<form id="spos-form" novalidate aria-labelledby="spw-h">
<h3 id="spw-h">Start your onboarding</h3><p class="sub">Five short steps, about two minutes. A Plex team member follows up personally.</p>
<div class="g-prog"><div class="g-bar" role="progressbar" aria-label="Onboarding progress" aria-valuemin="1" aria-valuemax="5" aria-valuenow="1"><i style="width:20%"></i></div>
<p class="g-count" aria-live="polite">Step 1 of 5 · {STEP_NAMES[0]}</p><ol class="sp-names" aria-hidden="true">{names}</ol></div>
<p class="sp-preview" data-preview role="note"><b>Preview mode.</b> This form checks your answers and shows the confirmation screen, but sends nothing yet.</p>
<div class="hp" aria-hidden="true"><label for="spw-hp">Company website</label><input id="spw-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
{fs}
<p class="sp-sum err" id="spw-sum" role="alert" hidden></p>
<div class="sp-nav"><button type="button" class="btn outline sm" data-back hidden>Back</button><button type="button" class="btn dark" data-next>Next {ARROW}</button><button type="submit" class="btn dark" data-submit hidden>Send my answers {ARROW}</button></div>
<noscript><p class="sp-ns">This short form needs JavaScript. You can also email <a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a> or call <a href="tel:+17013569909">(701) 356-9909</a>.</p></noscript>
</form>
<div class="sp-done" id="spw-done" hidden tabindex="-1"><p class="g-k">Step 5 of 5 complete</p><h3>Thanks. We have your answers.</h3>
<p class="sp-done-mode" data-live hidden>A Plex team member will review them and reach out, typically within one business day.</p>
<p class="sp-done-mode" data-preview hidden><b>This site is in preview, so nothing was sent.</b> When onboarding opens, a Plex team member will review answers like these and reach out. To talk now, call <a href="tel:+17013569909">(701) 356-9909</a> or email <a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a>.</p>
<dl class="sp-recap" id="spw-recap"></dl>
<h4>What happens next</h4><ol class="sp-next"><li>A Plex team member reviews your answers.</li><li>We reach out to talk through your venue and what works with your tools today.</li><li>If it is a fit, we connect your tools with you and set up access for your people.</li></ol>
<button type="button" class="btn outline sm" data-restart>Start over</button></div>
<div class="sp-fail" id="spw-fail" hidden role="alert"><p><b>We could not send that.</b> Please try again, or call <a href="tel:+17013569909">(701) 356-9909</a> or email <a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a>.</p><button type="button" class="btn outline sm" data-retry>Try again</button></div>
</div>'''

# ---------------------------------------------------------------------------------------------- page
def body():
    aside = ('<aside class="mk-office pr-offices sp-aside" aria-label="Silent Partner OS at a glance"><p class="g-k">Early access</p><h2>Onboarding by request</h2>'
             '<address>Runs today at Varsity Ice House and The Loft Bar, Grand Forks, ND<br>Connects to Toast, xtraCHEF, and QuickBooks<br>Built and used by Plex Hospitality</address>'
             '<p class="mk-sub">Plans: <a href="#plans">talk to us</a>. Questions: <a href="tel:+17013569909">(701) 356-9909</a></p></aside>')
    hero = PR._hero('Silent Partner OS · A Plex product', 'See your whole bar <em>in one place</em>.',
                    'Silent Partner OS is the operating system Plex built to run Varsity Ice House and The Loft Bar: live owner numbers, leads and reviews, digital signage, pre-shift boards, and AI-written reports, connected to the tools your bar already uses.',
                    btn('#get-started', 'Get started') + '<a class="sp-textlink" href="#modules">See what is inside</a>', aside)
    band = PR._band('spos')
    who = (f'<section class="sec paper sp-who" id="who" aria-labelledby="sw-h"><div class="wrap">'
           f'{head("01", "Who it is for", "Built for the operator <em>and the owner</em>.", "Independent bars and restaurants, and the people who own them.").replace("<h2 ", "<h2 id=\"sw-h\" ")}'
           + PR._svc_grid([
               ('Independent bar and restaurant operators', 'One venue or a few, a POS, invoices, and books, and no time to stitch them together. You get the whole picture without another spreadsheet.'),
               ('Owners and silent partners', 'You are not in the building every night and still need to know how it went. Sales, cash, labor, and reviews, without a phone call.'),
               ('Operators with more than one venue', 'Plex runs two venues on one system today, with access set per person and per venue.')])
           + '<p class="sp-notfit rv"><b>Not built for guests.</b> Silent Partner OS is for the people who run and own the venue. It is not an ordering, reservation, or loyalty app.</p></div></section>')
    probs = ''.join(f'<li class="rv d{i % 3}"><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(PROBLEMS))
    prob = (f'<section class="sec dark sp-prob" id="problems" aria-labelledby="spp-h"><div class="wrap">'
            f'{head("02", "What it solves", "The problems every owner <em>already knows</em>.", "Each one is something Plex needed solved at its own bars first.").replace("<h2 ", "<h2 id=\"spp-h\" ")}'
            f'<ol class="sp-probs">{probs}</ol></div></section>')
    live = ''.join(_mod(i, t, p, 'live') for i, (t, p) in enumerate(LIVE))
    soon = ''.join(_mod(i, t, p, 'soon') for i, (t, p) in enumerate(SOON))
    mods = (f'<section class="sec paper sp-mods" id="modules" aria-labelledby="spm-h"><div class="wrap">'
            f'{head("03", "What is inside", "Modules that run <em>real venues</em> today.", "Everything marked live is running at Plex venues now. Everything marked coming soon is planned and not available yet.").replace("<h2 ", "<h2 id=\"spm-h\" ")}'
            f'<h3 class="sp-gh rv">Live at Plex venues today</h3><div class="sp-mod-grid">{live}</div>'
            f'<h3 class="sp-gh rv">Coming soon</h3><div class="sp-mod-grid soon">{soon}</div></div></section>')
    steps = [('Tell us about your venue', 'Answer five short questions: your business, locations, POS and accounting system, goals, and how to reach you. About two minutes.'),
             ('Connect your tools', 'A Plex team member walks through connecting your POS and accounting system with you and sets up access for your people. Self-serve connections are coming soon.'),
             ('See your numbers', 'Your owner view, your morning report, and the modules you chose go live. Signage and pre-shift boards come next if you want them.')]
    sl = ''.join(f'<li class="rv d{i}"><span class="g-n">Step {i+1:02d}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(steps))
    onb = (f'<section class="sec sp-onb" id="onboarding" aria-labelledby="spo-h"><div class="wrap">'
           f'{head("04", "How onboarding works", "Three steps from <em>hello</em> to your first report.", "The goal is one-click onboarding. Today the Plex team guides each operator through it.").replace("<h2 ", "<h2 id=\"spo-h\" ")}'
           f'<ol class="sp-steps">{sl}</ol></div></section>')
    proof_cards = ''.join(f'<article class="sp-pf rv d{i}"><p class="g-k">{k}</p><h3>{n}</h3><p>{t}</p><a class="go" href="hospitality.html#{a}">{c} {ARROW}</a></article>'
                          for i, (k, n, t, a, c) in enumerate([
        ('Flagship house', 'Varsity Ice House', 'Daily ops, owner numbers, cash, signage, and pre-shift boards run here every day.', 'varsity-ice-house', 'See Varsity Ice House'),
        ('The second house', 'The Loft Bar', 'On the same system, with access set per person and per venue.', 'the-loft-bar', 'See The Loft Bar'),
        ('Built inside the business', 'Plex Hospitality', 'The software is built by the same company that runs the venues, so what we offer is what we use.', 'operators', 'Work with Plex Hospitality')]))
    proof = (f'<section class="sec dark sp-proof" id="proof" aria-labelledby="spr-h"><div class="wrap">'
             f'{head("05", "Proof from our own doors", "Built by operators. <em>Used every day.</em>", "No customer logos or testimonials yet. Silent Partner OS is only now opening to outside operators.").replace("<h2 ", "<h2 id=\"spr-h\" ")}'
             f'<div class="sp-pf-grid">{proof_cards}</div></div></section>')
    get = (f'<section class="sec paper sp-get" id="get-started" aria-labelledby="spg-h"><div class="wrap form-wrap"><div class="rv"><p class="eyebrow">Get started</p>'
           '<h2 class="h2" id="spg-h">Tell us about your venue. <em>Two minutes.</em></h2>'
           '<p class="lede">Answer five short questions and a Plex team member follows up personally. No obligation, and no prices to wade through.</p>'
           '<ul class="g-ticks"><li>One question group per screen, so it works well on a phone</li><li>You can go back and change any answer</li><li>Prefer to talk first? Grand Forks (701) 356-9909 · Frisco (469) 224-4515 · info@plexmanagement.com</li></ul></div>'
           f'<div class="rv d1">{wizard()}</div></div></section>')
    plans = (f'<section class="sec sp-plans" id="plans" aria-labelledby="spl-h"><div class="wrap">'
             f'{head("06", "Plans", "Plans are <em>coming soon</em>.", "Plan details are not published yet. Tell us about your venue and we will talk through options with you.").replace("<h2 ", "<h2 id=\"spl-h\" ")}'
             '<div class="sp-plan-card rv"><p class="g-k">Pricing</p><h3>Talk to us</h3><p>We would rather understand your venue before we suggest a plan.</p>'
             f'<div class="cta-row">{btn("#get-started", "Talk to us / see plans", "dark")}</div>{PR._ph("Plan details are not published. No prices are shown on this page.")}</div></div></section>')
    fq = faq(SP_FAQ, 'FAQ', 'Questions operators <em>actually</em> ask.', 'If yours is not here, ask it in the form or call. We will answer plainly, including when the answer is not yet.')
    fx = cross([
        ('Operators and partners', 'Plex Hospitality', 'Consulting, operations support, and management partnerships from the team that runs Varsity Ice House, The Loft Bar, and Deek’s Pizza.', 'hospitality.html#operators', 'See how we work with operators'),
        ('Build it', 'Plex Contracting', 'Restaurant and commercial tenant finish-outs, budgeted line by line and reported weekly.', 'contracting.html#bid', 'Request an estimate'),
        ('Find the space', 'Plex Real Estate', 'Buying or leasing space for a restaurant or bar? Compare your options with an owner-first team.', 'real-estate.html#intake', 'Get a 3-Option Review'),
        ('Manage the building', 'Plex Property Management', 'Leasing, maintenance, and reporting for the buildings around the venues.', 'property-management.html', 'Explore Property Management')])
    ct = contact_strip('Questions before you start? <em>Talk to Plex.</em>', 'Call an office, email us, or start the onboarding form. Typical response within one business day.', '#get-started', 'Get started')
    return hero + band + who + prob + mods + onb + proof + get + plans + fq + fx + ct

def build(shell):
    app = {'@type': 'SoftwareApplication', 'name': 'Silent Partner OS', 'url': BASE_URL + PATH, 'applicationCategory': 'BusinessApplication',
           'operatingSystem': 'Web', 'description': D, 'provider': {'@id': BASE_URL + '#org'}}
    extra = (f'<link rel="canonical" href="{BASE_URL + PATH}"><meta property="og:url" content="{BASE_URL + PATH}"><meta property="og:site_name" content="Plex Companies">'
             f'<meta name="twitter:title" content="{esc(T)}"><meta name="twitter:description" content="{esc(D)}">'
             + jsonld([ORG, app, faq_ld(SP_FAQ)]) + SC.spos_head_html())
    shell(PATH, T, D, body(), robots='', sub='Companies', extra=extra, cta=('#get-started', 'Get started'),
          scripts='app.js growth.js spos.js', dbrand='silent-partner-os')
