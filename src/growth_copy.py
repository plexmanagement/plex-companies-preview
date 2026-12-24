"""Per-brand story + system copy. Facts only: since 2018, Frisco TX + Grand Forks ND, ND Firm #2864,
vertically integrated PM + brokerage + contracting + development. No invented stats, reviews or prices."""
from growth import *
import growth as G
import markets as MK
import presence as PR

PM_URL = 'https://plexpropertymanagement.com'   # external site (linked from the Property Management page)
PM_PAGE = 'property-management.html'
HOSP_PAGE = 'hospitality.html'
MAGNETS = {
 'owner-playbook': {'title': 'The Owner’s 3-Option Playbook', 'url': 'guides/owner-3-option-playbook.html', 'next': 'real-estate.html#intake',
   'desc': 'Sell, take cash, or hold: a clear framework for comparing all three paths on your property, with a fill-in worksheet and the questions to ask any advisor.'},
 'rent-vs-sell': {'title': 'Frisco & Grand Forks Rent-vs-Sell Report', 'url': 'guides/rent-vs-sell-worksheet.html', 'next': 'real-estate.html#intake',
   'desc': 'The owner worksheet for deciding whether to rent or sell in North Texas or Grand Forks: the numbers to gather, the local factors to check, and how to compare them side by side.'},
 'rehab-checklist': {'title': 'Finish-Out & Rehab Budget Checklist', 'url': 'guides/rehab-budget-checklist.html', 'next': 'contracting.html#bid',
   'desc': 'A CSI-division checklist for finish-outs and rehabs: hard costs, soft costs, contingency, draw schedule, and the questions to ask before you sign a contract.'},
 'site-criteria': {'title': 'Development Site Criteria Guide', 'url': 'guides/development-site-criteria.html', 'next': 'development.html#submit',
   'desc': 'What Plex Development evaluates in a site, what to include in a submission, and how the review works, for landowners, brokers, municipalities, and capital partners.'},
}
TH_HOT = ('You’re at the top of our list.', 'A Plex principal typically reaches out within one business day to confirm the details and set up your review.')
TH_WARM = ('Request received.', 'A Plex advisor typically reaches out within one business day, prepared with the basics for your situation.')
TH_NUR = ('Thanks. You’re all set.', 'Since you’re early in the process, we’ll start with resources that help you plan, then follow up at a pace that fits your timeline.')
TIME = lambda: [('ASAP (under 30 days)', 40), ('1–3 months', 25), ('3–6 months', 10), ('Just exploring', 0)]

META = {
 'index.html': ('Plex Companies | Property Management, Brokerage, Construction & Development · North Texas & North Dakota',
   'One accountable team for the whole life of your real estate: property management, brokerage, contracting, and development in Frisco and North Texas, and in Grand Forks, Fargo, and West Fargo, ND. Operating since 2018.', 'hero-companies'),
 'real-estate.html': ('Sell, Get a Cash Offer, or Rent It Out? | Plex Real Estate · North Texas & North Dakota',
   'Owner-first brokerage in Frisco, North Texas, Grand Forks, Fargo, and West Fargo. Compare a retail sale, an as-is cash offer, and a hold-and-manage plan side by side in one 3-Option Owner Wealth Review.', 'hero-real-estate'),
 'contracting.html': ('Commercial Finish-Out, Custom Home & Rehab Contractor | Plex Contracting · North Texas & North Dakota',
   'Restaurant and commercial tenant finish-outs, custom homes, rehabs, and CapEx in North Texas and North Dakota, with CSI-line budgets, leveled bids, and lender-ready draw schedules.', 'hero-contracting'),
 'development.html': ('Real Estate Development & Land Partners | Plex Development · North Texas & North Dakota',
   'Ground-up and value-add residential and commercial development in North Texas and North Dakota, underwritten on real Plex rents and costs. Submit a site or join the capital partner list.', 'hero-development'),
}

# ============================================================== INDEX
IDX_FAQ = [
 ('Why use one company for management, brokerage, construction, and development?', 'Because every handoff between separate firms is where money, time, and accountability get lost. At Plex, the team that prices your property also knows what it rents for, what it costs to renovate, and what it takes to operate. You get one plan and one accountable point of contact.'),
 ('Isn’t there a conflict of interest when one company can sell, buy, or manage my property?', 'It’s the right question to ask. Your review lays out each path side by side, in writing, with the trade-offs, and the decision stays yours. Because Plex works across several paths, no single answer is the one we need to sell you. Any relationship between Plex companies on a transaction is disclosed to you in writing.'),
 ('What does it cost?', 'Fees depend on the service and the property, so they’re covered in your review, in writing, before you commit to anything. The review itself comes with no obligation.'),
 ('Which markets do you serve?', 'Frisco and greater North Texas (Collin, Denton, and Dallas counties) from our office at The Star, and Grand Forks, Fargo, West Fargo, and the greater Grand Forks region of North Dakota and Minnesota from our Grand Forks office.'),
 ('I’m a real estate agent. Will Plex take my client?', 'No. Our Agent Protection Guarantee is put in writing: when you refer a landlord to Plex Property Management, we manage the property, and if that owner decides to sell, the listing goes back to the referring agent.'),
 ('How quickly will someone get back to me?', 'Typically within one business day, from a member of the Plex team who can answer your question, not a call center.'),
]
def index_enhance(b):
    b = replace_hero(b, 'Own real estate that <em>compounds</em>, with one team accountable for all of it.',
        'Plex Companies brings property management, brokerage, contracting, and development under one roof in Frisco / North Texas and in North Dakota (Grand Forks, Fargo, and West Fargo), alongside Plex Hospitality for our restaurant and bar brands. One team, one dataset, and one answer when you call.',
        btn('#router', 'Find your path') + mbtn('owner-playbook', 'Free owner playbook', 'ghost', 'hero'))
    routes = [('owner', 'Owner / landlord', 'Compare selling, a cash offer, and holding with Plex management, side by side.', '3-Option Owner Wealth Review', 'real-estate.html#intake'),
              ('investor', 'Investor', 'Buy on real rents, then add capital to Plex-developed projects as a partner.', 'Investor desk &amp; capital partner list', 'real-estate.html#investors'),
              ('agent', 'Agent / broker', 'Refer the landlord and keep the listing, guaranteed in writing.', 'Agent referral partner program', 'real-estate.html#partner'),
              ('builder', 'Builder / developer / landowner', 'Bring a site, a project, or a build. We underwrite on real rents and costs.', 'Submit a site or a scope', 'development.html#submit')]
    r = ''.join(f'<a class="g-route rv d{i}" href="{h}" data-route="{k}"><span class="g-k">I am a…</span><h3>{t}</h3><p>{p}</p><span class="go">{o} {ARROW}</span></a>' for i, (k, t, p, o, h) in enumerate(routes))
    router = f'''<section class="sec tight g-router" id="router" data-offer-view><div class="wrap">{head("§", "Start here", "Tell us who you are. <em>We’ll</em> show you the fastest path.")}
<div class="g-route-grid">{r}</div></div></section>'''
    st = story('§', 'Why owners come to Plex', 'Real estate should compound. <em>Not</em> fragment.', 'You’re the one building wealth. Our job is to make every decision about the asset sharper, from the first offer to the long-term hold.',
        ('The handoff problem', 'Most owners juggle a broker, a contractor, and a property manager: three companies, three incentives, and nobody accountable for the whole asset. Every handoff leaks time, money, and information.'),
        ('Small leaks compound', 'Vacancy that drags, a renovation that runs over, a sale priced without real rent data, a property held long after it stopped working. Those costs compound just like returns do, in the wrong direction.'),
        ('One plan, one team', 'One call. One plan for the whole life of the asset, underwritten on the rents we collect and the costs we pay, carried out by the same accountable team, and reported to you in plain numbers.'), proof='companies')
    b = insert_after_section(b, '<section class="hero">', MK.selector() + router + st)
    import funnels as FN
    b = insert_after_section(b, 'id="router"', FN.tools_strip())
    loop = [('01', 'Find &amp; acquire', 'Plex Real Estate', 'Owner-first brokerage sources and prices deals on real rent data.', 'real-estate.html'),
            ('02', 'Build out', 'Plex Contracting', 'CSI-line budgets turn acquisitions into rent-ready, durable assets.', 'contracting.html'),
            ('03', 'Entitle', 'Plex Development', 'New projects underwritten on our own rents and costs, then held and managed.', 'development.html'),
            ('04', 'Run the asset', 'Plex Property Management', 'The cash-flow anchor: leasing, operations, and the data behind every decision.', PM_PAGE),
            ('05', 'Operate venues', 'Plex Hospitality', 'Restaurant and bar venues on real property. Proof that we run real businesses, not just buildings.', HOSP_PAGE)]
    li = ''.join(f'<li class="rv d{i}"><a href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""}><span class="g-n">{n}</span><h3>{t}</h3><span class="via">{v}</span><p>{p}</p></a></li>' for i, (n, t, v, p, h) in enumerate(loop))
    fly = f'''<section class="sec paper g-loop" id="plex-flywheel"><div class="wrap">{head("§", "The Plex Flywheel", "Acquire. Build. Entitle. Manage. Operate. <em>Repeat.</em>", "Each turn of the flywheel makes the next decision better informed. Plex Property Management is the anchor: real rents and real operating costs feed every valuation, budget, and pro forma. Plex Hospitality is the operating arm, where we run real businesses on real property.")}
<ol class="g-loop-list">{li}</ol><p class="g-loop-back"><span aria-hidden="true">↻</span> Stabilized assets, operating venues, and owner relationships cycle back to Plex Real Estate, and the flywheel turns again.</p></div></section>'''
    b = insert_before(b, '<section class="sec studio-sec" id="flywheel">', fly)
    pl = plan('§', 'How it works', 'Three steps to <em>one</em> honest plan.',
        [('One accountable team', 'Brokerage, construction, management, and development answer to the same leadership.'),
         ('Operating since 2018', 'Serving owners across North Texas and North Dakota, including Grand Forks, Fargo, and West Fargo.'),
         ('We own what we build', 'Plex builds, manages, and holds its own assets, so our advice is tested on our own balance sheet.'),
         ('Real data, not guesses', 'Pricing, budgets, and underwriting start from doors we manage and jobs we complete.')],
        [('Tell us where you stand', 'Two minutes: what you own or want, where, and when.'),
         ('Get one honest plan', 'A principal-led review across sell, hold, renovate, or build, with the trade-offs in writing.'),
         ('Let one team carry it out', 'Listing, leasing, construction, or development, with one point of accountability.')],
        btn('#start', 'Start the conversation'), mbtn('owner-playbook', 'Get the owner playbook', 'ghost', 'plan'))
    b = insert_before(b, '<section class="sec markets"', pl)
    begin('co-start', 'companies')
    s1 = radios('role', 'I am a…', [('Owner / landlord', 'Own one or more properties', 10, 'owner'), ('Investor', 'Buying or growing a portfolio', 10, 'investor'),
                                    ('Agent / broker', 'Referring a client', 5, 'agent'), ('Builder / developer / landowner', 'Land, sites, or projects', 10, 'builder')], cols=2)
    s1 += field('market', 'Market', opts=[('Frisco / North Texas', 5), ('Grand Forks, ND', 5), ('Both / other', 0)], full=True)
    s2 = field('goal', 'What do you want to accomplish?', full=True, opts=[('Sell a property', 15), ('Decide whether to sell or hold', 15), ('Lease and manage a property', 15),
              ('Renovate or build', 15), ('Develop or sell land', 15), ('Invest alongside Plex', 10), ('Refer a client', 10)])
    s2 += field('ptype', 'Property type', opts=[('Single-family / townhome', 5), ('Duplex–fourplex', 10), ('Multifamily (5+ units)', 10), ('Commercial / retail / office', 10), ('Land', 10), ('Not applicable', 0)])
    s2 += field('timeline', 'Timeline', opts=TIME())
    form = gform('co-start', 'companies', 'Plex Strategy Conversation', 'index.html', 'Start with one conversation', 'Three quick steps. We’ll route you to the right Plex team.',
        [('Who you are', s1), ('Your goal', s2), ('How to reach you', contact())], 'Send to Plex',
        {'hot': TH_HOT, 'warm': TH_WARM, 'nurture': TH_NUR,
         'steps': ['We route your request to the right Plex division.', 'A Plex team member reviews your goals and property details.', 'You get a call or email with a clear recommended next step.'],
         'after': f'<p class="g-after">While you wait: {mbtn("owner-playbook", "Read the owner playbook", "outline sm", "thanks")}</p>'})
    sec = f'''<section class="sec" id="start"><div class="wrap form-wrap"><div class="rv"><p class="eyebrow">Plex Strategy Conversation</p><h2 class="h2">One form. <em>The right</em> team.</h2>
<p class="lede">Owners, investors, agents, and land partners all start here. Tell us what you’re working on, and we’ll bring the right division to the conversation.</p>
<ul class="g-ticks"><li>No obligation, and no pressure to choose a path</li><li>Fees are covered in writing before you commit</li><li>Frisco (469) 224-4515 · Grand Forks (701) 356-9909 · Toll-free (888) 909-9718 · info@plexmanagement.com</li></ul></div>{form}</div></section>'''
    b = insert_before(b, '<section class="sec tight">', sec + faq(IDX_FAQ))
    return b

# ============================================================== REAL ESTATE
RE_FAQ = [
 ('How do your fees work?', 'Each path has a different cost structure, so fees are covered in your 3-Option Review, in writing, before you decide anything. The review comes with no obligation.'),
 ('You’re a brokerage and a property manager. Doesn’t that bias your recommendation?', 'We work on all three paths, which is exactly why we don’t need to push one. Your review shows the retail, cash, and hold numbers side by side, and the recommendation comes with its reasoning so you can check it. Any affiliated-business relationship is disclosed in writing.'),
 ('Who makes the cash offer?', 'The as-is cash path is offered through our sister brand, GuysThatBuy.com, a local buyer that closes with its own money. You see that offer next to your retail and hold numbers so you can compare.'),
 ('What if I’m not ready to decide?', 'That’s common. Many owners use the review to plan months ahead. We keep your numbers on file and refresh them when you’re ready.'),
 ('I’m an agent. How does the Agent Protection Guarantee work?', '“When you refer a landlord to Plex Property Management, we manage the property. We don’t take the relationship. If that owner decides to sell, the listing goes back to the referring agent.” It’s issued in writing with every referral.'),
 ('Are you licensed in both Texas and North Dakota?', 'Yes. Plex Real Estate is a licensed real estate brokerage in Texas and North Dakota (North Dakota Real Estate Firm #2864), with offices in Frisco and Grand Forks.'),
]
def re_enhance(b):
    b = replace_hero(b, 'Three paths for your property. <em>One</em> honest recommendation.',
        'Sell on the open market, take a fast as-is cash offer, or hold and let Plex Property Management run it. We put all three numbers side by side so you choose with the full picture, not a sales pitch.',
        btn('#intake', 'Get my 3-Option Review') + btn('#sell-lease-hold', 'Sell · Lease · Hold', 'ghost'))
    st = story('§', 'The owner’s dilemma', 'Every advisor has <em>one</em> answer. You deserve three.', 'You’re the decision-maker. Plex is the owner-first brokerage that lays out every path, so the choice is informed and fully yours.',
        ('Advice tilted toward one answer', 'A listing agent is paid when you list. A cash buyer profits when you sell low. A manager is paid when you hold. Most owners only hear the one option the person in front of them sells.'),
        ('Choosing blind is expensive', 'A sale that leaves equity on the table, a hold that quietly drains cash, or months lost to a listing that was never the right fit. Waiting rarely makes the decision easier.'),
        ('Three numbers, one confident choice', 'You know your retail net, your cash net, and your hold position. You pick the path that fits your goals, and one team carries it out: a listing, a closing date you choose, or a lease signed and managed.'), proof='real-estate')
    import funnels as FN
    b = insert_after_section(b, '<section class="hero">', st + FN.slh_section() + FN.gtb_entry('real-estate.html'))
    b = append_in_section(b, 'id="studio"', handoff('re-studio', 'Email me this 3-option analysis', 'Save the numbers you just modeled. A Plex advisor will check them against real comps and Plex PM rent data for your address.', 'Email me this analysis',
        ('Analysis saved.', 'Your inputs and results are attached to your request. A Plex advisor typically follows up within one business day with comps-based numbers.')))
    begin('re-partner', 'real-estate')
    p1 = field('firstname', 'First name', auto='given-name') + field('lastname', 'Last name', auto='family-name') + field('brokerage', 'Brokerage', auto='organization') + field('market', 'Market', opts=[('Frisco / North Texas', 5), ('Grand Forks, ND', 5), ('Other', 0)])
    p2 = (field('volume', 'Landlord or seller clients you could introduce this year', full=True, opts=[('1–2', 10), ('3–5', 25), ('6 or more', 40), ('Not sure yet', 5)])
          + field('pinterest', 'How you’d like to work with Plex', full=True, opts=[('Refer landlords for management', 15), ('Refer sellers who want options', 15), ('Both', 20)])
          + field('email', 'Email', 'email', auto='email') + field('phone', 'Phone', 'tel', auto='tel'))
    pform = gform('re-partner', 'real-estate', 'Agent referral partner signup', 'real-estate.html', 'Become a Plex referral partner', 'Two steps. Your guarantee is issued in writing with every referral.',
        [('About you', p1), ('Partnership', p2)], 'Join the partner program',
        {'hot': ('Welcome to the partner program.', 'A Plex principal typically calls within one business day to walk through the Agent Protection Guarantee and your first referral.'),
         'warm': ('You’re in.', 'A Plex team member typically reaches out within one business day to walk through how referrals and the written guarantee work.'),
         'nurture': ('Thanks for your interest.', 'We’ll send a short overview of how the partner program works, then follow up when the timing suits you.'),
         'steps': ['We confirm your details and market.', 'You receive the Agent Protection Guarantee terms, in writing.', 'Refer a landlord. We manage the property; the future listing returns to you.']})
    partner = f'''<section class="sec paper" id="partner"><div class="wrap form-wrap"><div class="rv"><p class="eyebrow">Referral partner program</p><h2 class="h2">Grow your book. <em>Keep</em> your clients.</h2>
<p class="lede">Landlord clients need a manager, not a new agent. Refer them to Plex Property Management and the relationship stays yours, with the listing returned to you if they decide to sell.</p>
<ul class="g-ticks"><li>Agent Protection Guarantee issued in writing with every referral</li><li>Referral terms exactly as stated above, nothing hidden</li><li>Operating in North Texas and Grand Forks since 2018</li></ul></div>{pform}</div></section>'''
    b = insert_after_section(b, 'id="agents"', partner)
    pl = plan('§', 'How the review works', 'Three steps to your <em>best</em> path.',
        [('Owner-first brokerage', 'Licensed in Texas and North Dakota (ND Firm #2864), built around the owner’s decision.'),
         ('Three paths, one review', 'Retail, as-is cash, and hold-and-manage, compared on the same page.'),
         ('Real rent data', 'Hold projections start from doors Plex Property Management manages today.'),
         ('Since 2018', 'Serving owners in Frisco / North Texas and Grand Forks.')],
        [('Share the property', 'Two minutes online, or a call to the Frisco or Grand Forks office.'),
         ('Review your three numbers', 'Retail valuation, an as-is cash offer, and a rental and management projection, side by side.'),
         ('Choose your path', 'List, sell for cash, or hold. One team carries it out, so you never start over with a new company.')],
        btn('#intake', 'Get my 3-Option Review'), mbtn('owner-playbook', 'Read the owner playbook', 'ghost', 'plan'))
    b = insert_before(b, '<section class="sec" id="intake">', pl)
    begin('re-intake', 'real-estate')
    s1 = radios('interest', 'Most interested in', [('List Retail', 'Top MLS price', 10), ('Fast Cash', 'As-is, your date', 15), ('Keep and Manage', 'Lease &amp; cash-flow', 10), ('Compare all three', 'Not sure yet', 10)], cols=2)
    s1 += field('role', 'I am a', full=True, opts=[('Owner-occupant', 5, 'owner'), ('Landlord / investor', 10, 'investor'), ('Heir / estate', 10), ('Real estate agent (referral)', 5, 'agent')])
    s2 = (field('address', 'Property address', full=True, auto='street-address') + field('market', 'Market', opts=[('Frisco / North Texas', 5), ('Grand Forks, ND', 5)])
          + field('ptype', 'Property type', opts=[('Single-family', 5), ('Townhome / condo', 5), ('Duplex–fourplex', 10), ('Multifamily (5+ units)', 10), ('Commercial', 10), ('Land', 5)])
          + field('condition', 'Condition', opts=[('Move-in ready', 0), ('Needs light updates', 5), ('Needs major repairs', 10), ('Tenant-occupied', 10)])
          + field('timeline', 'Timeline', opts=TIME()))
    form = gform('re-intake', 'real-estate', '3-Option Owner Wealth Review', 'real-estate.html', 'Owner intake', 'Three short steps, about 60 seconds.',
        [('Your goal', s1), ('The property', s2), ('How to reach you', contact())], 'Request my 3-Option Review',
        {'hot': TH_HOT, 'warm': TH_WARM, 'nurture': TH_NUR,
         'steps': ['We pull comps and Plex PM rent data for your address.', 'A Plex advisor confirms condition, goals, and timing with you.', 'You receive your retail, cash, and hold numbers side by side.'],
         'after': f'<p class="g-after">While you wait: {mbtn("rent-vs-sell", "Get the rent-vs-sell report", "outline sm", "thanks")}</p>'})
    b = replace_form(b, 're-intake', form)
    b = insert_after_section(b, 'id="intake"', cross([
        ('Hold instead', 'Plex Property Management', 'Keeping the property? Plex PM leases and operates it, and it’s the cash-flow anchor of the platform.', PM_PAGE, 'Explore Property Management'),
        ('Fix before you decide', 'Plex Contracting', 'Selling or renting after repairs? Get a CSI-line budget before you choose a path.', 'contracting.html#bid', 'Book a scope session'),
        ('Land or a tired site', 'Plex Development', 'Own land or an underused site? See whether it pencils as a new project.', 'development.html#submit', 'Submit a site'),
        ('Restaurant &amp; retail space', 'Plex Hospitality', 'Buying or leasing space for a restaurant or bar? Meet the operating company behind our venues.', HOSP_PAGE, 'Meet the venues')]) + faq(RE_FAQ))
    b = PR.add_market_section(b, 're')
    return b

# ============================================================== CONTRACTING
CON_FAQ = [
 ('How do you price projects?', 'By CSI division, from leveled trade bids and as-built costs on jobs we’ve completed. Your Scope &amp; Budget Session ends with a line-item budget, contingency, and draw schedule, so pricing is covered in writing before you commit.'),
 ('Is the online estimator a quote?', 'No. It’s an illustrative planning range to help you frame scope and budget. Your real number comes from a site walk and leveled bids.'),
 ('How do you handle change orders?', 'Changes are priced and approved in writing before the work happens, and each one appears as its own line in the budget-to-actual report, so you can see every change and its cost.'),
 ('Why hire a contractor that also manages property?', 'Because we live with what we build. Plex Property Management handles the turns, tenant calls, and maintenance afterward, so we specify durable finishes and systems that make sense to operate.'),
 ('Do you work with lenders?', 'Yes. Budgets and draw schedules are set up so a lender can follow them, with draws tied to completed work.'),
 ('What projects do you take on?', 'Restaurant and commercial tenant finish-outs, residential custom new builds, rehabs, and portfolio CapEx and turns in North Texas and North Dakota (Grand Forks, Fargo, and West Fargo).'),
]
def con_enhance(b):
    b = replace_hero(b, 'Open on schedule, with a budget you can <em>see</em>, line by line.',
        'Tenant finish-outs, custom homes, rehabs, and portfolio CapEx in North Texas and Grand Forks: estimated by CSI division, drawn on a lender-ready schedule, and built by a team that also owns and manages real estate.',
        btn('#bid', 'Book a Scope &amp; Budget Session') + mbtn('rehab-checklist', 'Budget checklist', 'ghost', 'hero'))
    st = story('§', 'Why projects go sideways', 'The black-box bid is <em>the</em> real risk.', 'You’re opening a business, finishing a rental, or building a home. Plex is the operator-built contractor that shows you every number before it’s spent.',
        ('One number, no detail', 'A lump-sum bid, vague allowances, and change orders that appear after the walls are closed. You can’t see where the money goes until it’s gone.'),
        ('Delay costs more than dollars', 'Every week of overrun is rent you don’t collect, an opening you miss, or a loan draw you can’t justify. On a finish-out or a rehab, delays and surprise costs eat the return before the doors open.'),
        ('Numbers that hold', 'You see the budget by CSI division before you sign, draws match completed work, and the weekly report tells you exactly where cost and schedule stand. The space opens, the rental leases, and the numbers hold.'), proof='contracting')
    b = insert_after_section(b, '<section class="hero">', st)
    b = append_in_section(b, 'id="estimator"', handoff('con-estimator', 'Send me this estimate', 'Save this scope and range. A Plex estimator will review it and suggest the right next step, from a scope call to a site walk.', 'Send me this estimate',
        ('Estimate saved.', 'Your scope inputs and budget range are attached to your request. A Plex estimator typically follows up within one business day.')))
    pl = plan('§', 'How we work', 'Three steps from idea to <em>keys</em>.',
        [('Operator-built', 'We own and manage real estate, so we build for what it costs to operate, not just to hand over.'),
         ('CSI-line transparency', 'Every budget is broken out by CSI division, with contingency shown, not buried.'),
         ('Leveled bids', 'Three bids on each major trade where available, compared line by line.'),
         ('Schedule control', 'Draw schedules lenders can follow and weekly budget-to-actual reporting.')],
        [('Book a Scope &amp; Budget Session', 'Share drawings, photos, or just the idea. We schedule a scope call and site walk.'),
         ('Get a CSI-line budget', 'Leveled bids, contingency, and a draw schedule you can take to your lender.'),
         ('Build with weekly reporting', 'Budget-to-actual and schedule updates every week through hand-off.')],
        btn('#bid', 'Book a Scope &amp; Budget Session'), mbtn('rehab-checklist', 'Get the budget checklist', 'ghost', 'plan'))
    b = insert_before(b, '<section class="sec" id="bid">', pl)
    begin('con-bid', 'contracting')
    s1 = (field('ptype', 'Project type', full=True, opts=[('Restaurant tenant finish-out', 10), ('Commercial / retail / office finish-out', 10), ('Residential custom new build', 10), ('Residential rehab', 5), ('Portfolio CapEx / turns', 10)])
          + field('location', 'Location', opts=[('Frisco / North Texas', 5), ('Grand Forks, ND', 5)]) + field('sqft', 'Approx. square feet', req=False)
          + field('role', 'I am a', full=True, opts=[('Business owner / tenant', 10), ('Property owner / landlord', 10, 'owner'), ('Investor', 10, 'investor'), ('Developer / builder partner', 10, 'builder'), ('Broker / tenant rep', 5, 'agent')]))
    s2 = (field('start', 'Target start', opts=[('Within 30 days', 40), ('1–3 months', 25), ('3–6 months', 10), ('6+ months', 5)])
          + field('budget', 'Budget range', opts=[('Under $100K', 5), ('$100K–$500K', 10), ('$500K–$1.5M', 15), ('$1.5M+', 15), ('Not sure yet', 5)])
          + field('drawings', 'Drawings', full=True, opts=[('Stamped drawings ready', 10), ('Plans in progress', 5), ('Idea stage', 0)]))
    form = gform('con-bid', 'contracting', 'Scope & Budget Session', 'contracting.html', 'Scope &amp; Budget Session', 'Three short steps. Plans and photos can follow by email.',
        [('The project', s1), ('Timing &amp; budget', s2), ('How to reach you', contact('Scope summary', True, company=True))], 'Book my session',
        {'hot': ('You’re on the schedule shortlist.', 'A Plex principal typically calls within one business day to schedule your scope call and site walk.'),
         'warm': ('Session request received.', 'A Plex estimator typically reaches out within one business day to schedule a scope call.'),
         'nurture': ('Thanks. Your project is saved.', 'We’ll send the budget checklist so you can shape scope, then follow up when the timing is closer.'),
         'steps': ['We review your scope and schedule a call.', 'A site walk confirms conditions and scope.', 'You receive a CSI-division budget, contingency, and draw schedule.'],
         'after': f'<p class="g-after">While you wait: {mbtn("rehab-checklist", "Get the budget checklist", "outline sm", "thanks")}</p>'})
    b = replace_form(b, 'con-bid', form)
    b = insert_after_section(b, 'id="bid"', contact_strip('Prefer to talk it through?', 'Call or email the Plex team about your scope. Published office lines, answered by the Plex team, with a typical response within one business day.', '#bid', 'Request an estimate') + cross([
        ('After the build', 'Plex Property Management', 'Finished a rental? Lease and manage it with the team that built it.', PM_PAGE, 'Explore Property Management'),
        ('Before you renovate', 'Plex Real Estate', 'Thinking about selling instead? Compare all three owner paths first.', 'real-estate.html#intake', 'Get a 3-Option Review'),
        ('Bigger than a renovation', 'Plex Development', 'Land, a pad site, or a ground-up idea? Bring it to Plex Development.', 'development.html#submit', 'Submit a site'),
        ('Restaurant &amp; bar venues', 'Plex Hospitality', 'See the restaurant and bar venues Plex operates, the kind of space our finish-out work builds.', HOSP_PAGE, 'Meet the venues')]) + faq(CON_FAQ))
    b = PR.add_market_section(b, 'con')
    return b

# ============================================================== DEVELOPMENT
DISCLAIMER = ('Indication of interest only. Nothing on this site is an offer to sell, or a solicitation of an offer to buy, any security. '
              'Any offering will be made only through definitive offering documents to eligible investors and may be limited to accredited investors.')
DEV_FAQ = [
 ('What kinds of sites are you looking for?', 'Residential and commercial sites in North Texas and North Dakota where the numbers work on real rents and real costs. Our site criteria guide explains what we evaluate.'),
 ('I own land. Will you retrade me after we agree on terms?', 'Our aim is to underwrite on real numbers before we make an offer, so the price we discuss reflects what we actually know. Diligence items and contingencies are spelled out up front, in writing.'),
 ('How do capital partners participate?', 'Joining the capital partner list is an indication of interest only. When a project is available, eligible partners receive offering documents directly. Nothing on this site is an offer to sell securities.'),
 ('Why does it matter that Plex manages what it builds?', 'Because the team that underwrites the rents has to collect them. That accountability keeps assumptions honest from the first pro forma through stabilization.'),
 ('Do you work with municipalities and brokers?', 'Yes. We welcome conversations with cities, economic development groups, and brokers about sites, infill, and community needs in our markets.'),
 ('Is the Pro Forma Studio an investment projection?', 'No. It’s an illustrative planning tool. Real underwriting is site-specific and is shared directly with qualified parties.'),
]
def dev_enhance(b):
    b = replace_hero(b, 'Turn land and capital into <em>stabilized</em> assets, built to hold.',
        'Plex Development underwrites ground-up and value-add residential and commercial projects on the rents Plex Property Management collects and the costs Plex Contracting pays, then holds and manages what it builds.',
        btn('#submit', 'Submit a site') + btn('#capital', 'Join the capital partner list', 'ghost'))
    st = story('§', 'Why projects fail', 'Pro forma fiction is <em>the</em> villain.', 'Whether you own the land, bring the capital, or steward the community, you deserve a partner whose numbers survive contact with reality.',
        ('Optimistic inputs', 'Too many projects are underwritten on hopeful rents, stale cost estimates, and an exit that assumes everything goes right. Land sellers get retraded, partners get capital calls, and cities get stalled sites.'),
        ('No room for error', 'A thin spread leaves no cushion for a rate move, a cost spike, or a slow lease-up. When the underwriting is wrong at the start, everyone at the table pays for it later.'),
        ('Numbers that survive', 'A site that pencils on real numbers, an entitlement path everyone understands, a budget that holds through construction, and a stabilized asset managed by the same team that built it.'), proof='development')
    aud = [('Land sellers', 'A straight answer on whether your site fits, and why, from a buyer that underwrites before it offers.', 'Submit a site', '#submit'),
           ('Capital partners', 'Projects underwritten on real operating data, with a long-term ownership bias.', 'Join the capital partner list', '#capital'),
           ('Municipalities &amp; brokers', 'A local, accountable partner for infill, housing, and commercial sites in our markets.', 'Start a conversation', '#submit')]
    a = ''.join(f'<a class="g-route rv d{i}" href="{h}"><span class="g-k">For</span><h3>{t}</h3><p>{p}</p><span class="go">{o} {ARROW}</span></a>' for i, (t, p, o, h) in enumerate(aud))
    audsec = f'<section class="sec tight g-router" id="partners" data-offer-view><div class="wrap">{head("§", "Who we work with", "Three partners. <em>One</em> standard.")}<div class="g-route-grid g3">{a}</div></div></section>'
    b = insert_after_section(b, '<section class="hero">', st + audsec)
    b = append_in_section(b, 'id="proforma-sec"', handoff('dev-proforma', 'Request the full underwriting', 'Save this scenario. For a real site, Plex Development will walk you through site-specific underwriting built on Plex rents and costs.', 'Request the underwriting',
        ('Scenario saved.', 'Your pro forma inputs and results are attached to your request. Our development team typically follows up within one business day.')))
    pl = plan('§', 'How to partner', 'Three steps from site to <em>stabilized</em>.',
        [('Real inputs', 'Underwriting starts from Plex PM rents and Plex Contracting costs.'),
         ('One team, site to hold', 'Sourcing, entitlement, construction, lease-up, and management under one roof.'),
         ('Built to hold', 'A long-term ownership bias keeps decisions aligned with partners.'),
         ('Since 2018', 'Operating in North Texas and North Dakota (Grand Forks, Fargo, and West Fargo).')],
        [('Submit the site or your interest', 'Share a site, a parcel, or your capital partner interest in a few minutes.'),
         ('Get a straight answer', 'We review against our site criteria and tell you whether it fits, and why.'),
         ('Build and hold together', 'Entitlement, construction, lease-up, and long-term management by one accountable team.')],
        btn('#submit', 'Submit a site'), mbtn('site-criteria', 'Read the site criteria', 'ghost', 'plan'))
    b = insert_before(b, '<section class="sec" id="submit">', pl)
    begin('dev-submit', 'development')
    s1 = (field('role', 'You are a', opts=[('Landowner', 15, 'builder'), ('Broker', 10, 'agent'), ('Municipality / EDC', 15), ('Builder / developer', 10, 'builder'), ('Lender', 5), ('Equity / LP partner', 5, 'investor')])
          + field('market', 'Market', opts=[('North Texas', 5), ('Grand Forks region', 5), ('Other', 0)]) + field('site', 'Site address or area', full=True))
    s2 = (field('acres', 'Acres / SF', req=False) + field('asking', 'Asking price', req=False)
          + field('zoning', 'Zoning / entitlement status', opts=[('Entitled', 15), ('Zoning in place, not platted', 10), ('Needs rezoning', 5), ('Unknown', 0)])
          + field('timeline', 'Timeline', opts=[('Ready to transact now', 40), ('3–6 months', 25), ('6–12 months', 10), ('Exploring', 0)]))
    form = gform('dev-submit', 'development', 'Submit a site', 'development.html', 'Site submission', 'Confidential. Three short steps. We respond to every submission.',
        [('You &amp; the site', s1), ('Site details', s2), ('How to reach you', contact('Details', True))], 'Submit to Plex Development',
        {'hot': ('Your site is in priority review.', 'A Plex principal typically reaches out within one business day to discuss the site and next steps.'),
         'warm': ('Submission received.', 'Our development team reviews every submission and typically reaches out within one business day to confirm details.'),
         'nurture': ('Thanks. Your site is on file.', 'We’ll send our site criteria guide and keep your submission on file for when the timing is right.'),
         'steps': ['We screen the site against our criteria.', 'A Plex team member confirms details and documents.', 'You get a straight answer on fit, and next steps if it pencils.'],
         'after': f'<p class="g-after">While you wait: {mbtn("site-criteria", "Read the site criteria", "outline sm", "thanks")}</p>'})
    b = replace_form(b, 'dev-submit', form)
    begin('dev-capital', 'development')
    c1 = (field('itype', 'Investor type', opts=[('Individual', 10, 'investor'), ('Family office', 15, 'investor'), ('Fund / institution', 15, 'investor'), ('Advisor representing clients', 10, 'investor')])
          + field('accredited', 'Accredited investor status', opts=[('I believe I qualify as accredited', 20), ('Not sure', 5), ('No', 0)])
          + field('focus', 'Project focus', opts=[('Ground-up residential / multifamily', 5), ('Commercial', 5), ('Value-add', 5), ('Open to all', 5)])
          + field('check', 'Typical allocation', opts=[('Under $100K', 5), ('$100K–$500K', 15), ('$500K–$1M', 20), ('$1M+', 25), ('Prefer to discuss', 10)])
          + field('timing', 'Timing', full=True, opts=[('Actively allocating now', 20), ('Within 12 months', 10), ('Just exploring', 0)]))
    cform = gform('dev-capital', 'development', 'Capital partner list', 'development.html', 'Join the capital partner list', 'Two steps. An indication of interest only.',
        [('Your interest', c1), ('How to reach you', contact())], 'Join the list',
        {'hot': ('Thank you. You’re on the priority list.', 'A Plex principal typically reaches out within one business day to learn about your goals.'),
         'warm': ('You’re on the list.', 'A member of the Plex Development team typically follows up within one business day.'),
         'nurture': ('Thanks for your interest.', 'We’ll keep you informed about how Plex Development works and reach out when it’s a fit.'),
         'steps': ['We confirm your interest and eligibility questions.', 'A short introductory conversation about goals and fit.', 'When a project is available, eligible partners receive offering documents directly.']},
        disclaimer=DISCLAIMER)
    capital = f'''<section class="sec paper" id="capital"><div class="wrap form-wrap"><div class="rv"><p class="eyebrow">Capital partners</p><h2 class="h2">Invest alongside <em>an operator</em>.</h2>
<p class="lede">Plex Development projects are underwritten on Plex PM rents and Plex Contracting costs, then held and managed by the same team. Join the list to hear about future opportunities.</p>
<ul class="g-ticks"><li>An indication of interest, not a commitment</li><li>Offering documents are shared only with eligible investors</li><li>North Texas and Grand Forks region</li></ul></div>{cform}</div></section>'''
    b = insert_after_section(b, 'id="submit"', capital + contact_strip('Prefer to start with a call?', 'Call or email the Plex team about a site or a partnership. Published office lines, with a typical response within one business day.', '#submit', 'Submit a site') + cross([
        ('Cost discipline', 'Plex Contracting', 'Every pro forma starts from Plex Contracting CSI-line costs.', 'contracting.html#bid', 'Book a scope session'),
        ('Lease-up &amp; hold', 'Plex Property Management', 'Lease-up and long-term operations by the cash-flow anchor of the platform.', PM_PAGE, 'Explore Property Management'),
        ('Sourcing &amp; exits', 'Plex Real Estate', 'Sites and exits sourced through owner relationships at Plex Real Estate.', 'real-estate.html#intake', 'Get a 3-Option Review'),
        ('Venues in the mix', 'Plex Hospitality', 'Food-and-beverage space is part of many mixed-use projects. See how Plex runs its own restaurant and bar venues.', HOSP_PAGE, 'Meet the venues')]) + faq(DEV_FAQ))
    b = PR.add_market_section(b, 'dev')
    return b

PAGES = {
 'index.html': dict(enh=index_enhance, faq=IDX_FAQ, ld=lambda: [ORG], magnet='owner-playbook', toast='Compare selling, a cash offer, and holding on one page.',
    sticky=(('#start', 'Start here'), ('#router', 'Find your path')), tool=''),
 'real-estate.html': dict(enh=re_enhance, faq=RE_FAQ, ld=lambda: [ORG] + offices('RealEstateAgent', 'Plex Real Estate', SC.public_url('real-estate.html'), 'Owner-first brokerage: retail sale, as-is cash offer, or hold and manage. Kuenzel Realty LLC. North Dakota Real Estate Firm #2864.'),
    magnet='rent-vs-sell', toast='Renting vs. selling in North Texas or North Dakota? Get the owner worksheet.', sticky=(('#intake', 'Get my 3-Option Review'), ('#sell-lease-hold', 'Sell · Lease · Hold')), tool='re-studio'),
 'contracting.html': dict(enh=con_enhance, faq=CON_FAQ, ld=lambda: [ORG] + offices('GeneralContractor', 'Plex Contracting', SC.public_url('contracting.html'), 'Tenant finish-outs, custom homes, rehabs, and CapEx with CSI-line budgets.'),
    magnet='rehab-checklist', toast='Planning a finish-out or rehab? Get the CSI budget checklist.', sticky=(('#bid', 'Book a scope session'), ('#estimator', 'Estimate')), tool='con-estimator'),
 'development.html': dict(enh=dev_enhance, faq=DEV_FAQ, ld=lambda: [ORG, {'@type': 'Organization', 'name': 'Plex Development', 'url': SC.public_url('development.html'), 'parentOrganization': {'@id': BASE_URL + '#org'}, 'areaServed': AREAS, 'address': [FRISCO, GF]}],
    magnet='site-criteria', toast='Have land or a site? See what we look for first.', sticky=(('#submit', 'Submit a site'), ('#capital', 'Capital partners')), tool='dev-proforma'),
}
def enhance(fn, body): return PAGES[fn]['enh'](body)
def head_extra(fn, title, desc):
    key = {'index.html': 'plex-companies', 'real-estate.html': 'plex-real-estate', 'contracting.html': 'plex-contracting', 'development.html': 'plex-development'}[fn]
    name = META[fn][0].split('|')[-1].split('·')[0].strip()
    img = f'{BASE_URL}assets/brand/{key}-og.jpg'   # 1200x630 social cover from the brand package
    url = SC.public_url(fn)
    return (f'<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(name)} logo">'
            f'<meta property="og:site_name" content="Plex Companies"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">'
            f'<meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{img}">'
            + jsonld(PAGES[fn]['ld']() + [faq_ld(PAGES[fn]['faq'])]))
def overlays(fn):
    P = PAGES[fn]
    m = {k: dict(v) for k, v in MAGNETS.items()}
    return (magnet_modal() + toast(P['magnet'], P['toast'], 'Get the free guide') + sticky(*P['sticky'])
            + config({'page': fn, 'magnets': m, 'exit': P['magnet'], 'toast': P['magnet'], 'tool': P['tool']}))
