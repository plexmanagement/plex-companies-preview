"""Single site config for the Plex Companies umbrella site.

Rebuild after editing this file:

    python3 src/build_pages.py

The generator writes only the public site to site/. GitHub Actions publishes that
folder. Do not put a CNAME in site/ and do not set a GitHub Pages custom domain
in this change. See CNAME.example at the repo root for the later step.

Canonical host
    SITE_BASE_URL is the production origin (no path). Pages, canonicals, Open Graph
    URLs, sitemap entries, and schema.org @id values all come from it.
    Division pages are folders: https://plexcompanies.com/real-estate/ and so on.

Indexing
    ALLOW_INDEXING stays False while this build is served from GitHub Pages on a
    host other than SITE_BASE_URL (the plexmanagement.github.io preview).
    robots.txt then Disallows everything, and each page starts with noindex.
    A tiny script in each page also sets noindex when location.host is not the
    SITE_BASE_URL host, and index,follow when it is (except pages marked held).
    Silent Partner OS is always noindex and is omitted from the sitemap.
    Set ALLOW_INDEXING = True only when you rebuild for a server whose host is
    plexcompanies.com.

HubSpot Forms Submission API v3
    POST https://api.hsforms.com/submissions/v3/integration/submit/{portalId}/{formGuid}
    Portal 244677561, region na2. Each form GUID below is intentionally empty.
    An empty GUID does not submit. The page shows an error with the toll-free
    number and info@plexmanagement.com and keeps what the visitor typed.
    There is no property-management slot. Owner and management leads go to
    https://plexpropertymanagement.com/contact-us/ (the flagship site).

    Create one HubSpot form per slot. Each form needs these fields:
      email, firstname, lastname, phone, message
    and these hidden fields:
      brand, market, page, utm_source, utm_medium, utm_campaign, utm_content, utm_term
    The browser also sends context.hutk (the hubspotutk cookie, when present),
    context.pageUri, and context.pageName. message carries the rest of the
    answers (role, property, timeline, lead score, and so on) as plain text.
    Do not add a separate property-management form. The hospitality slot is
    reserved; the public hospitality page does not post a form while the
    outside-operator pitch is held back.

Owner audit, GuysThatBuy calculator, and Sell · Lease · Hold
    These POST URLs are the Silent Partner OS public funnel endpoints.
    The browser sends JSON as text/plain so the request stays a simple
    CORS POST. A blank endpoint, or a failed request, still finishes the
    quiz on the page and offers email/phone follow-up.
    Live pages (noindex on the SPOS host):
      https://silentpartneros.com/plex-audit
      https://silentpartneros.com/gtb-calculator
      https://silentpartneros.com/plex-real-estate
    On-site pages:
      https://plexcompanies.com/plex-audit/
      https://plexcompanies.com/gtb-calculator/

GA4
    GA4_MEASUREMENT_ID is the measurement ID to use when tracking is turned on.
    GA4_ENABLED must be True before gtag.js is added. It is False so the GitHub
    Pages preview is not tracked. generate_lead fires only after HubSpot accepts
    a form. Set GA4_ENABLED = True on the production build when Dylan wants
    plexcompanies.com measured.
"""
SITE_BASE_URL = 'https://plexcompanies.com'
ALLOW_INDEXING = True
# Written to site/CNAME by src/publish.py. Empty string skips the file.
CUSTOM_DOMAIN = 'plexcompanies.com'

HUBSPOT_PORTAL_ID = '244677561'
HUBSPOT_REGION = 'na2'
HUBSPOT_FORM_GUIDS = {
    'companies-contact': '3545d54a-13c3-4fe5-8524-cc9ce946d798',
    'real-estate': '5f3695a3-3577-4830-b669-434bf438a382',
    'contracting': '3d6ebb54-3422-46b1-b724-08d32e0b588a',
    'development': 'f29d5bc6-97d0-4909-befb-7032eb33304f',
    'hospitality': '',
    'guides-download': '880250ba-a27a-4292-b873-dbd9bd019953',
    'silent-partner-os': '',
}
# form id on the page -> GUID slot. No property-management key.
FORM_SLOTS = {
    'co-start': 'companies-contact',
    're-intake': 'real-estate',
    're-partner': 'real-estate',
    'handoff-re-studio': 'real-estate',
    'con-bid': 'contracting',
    'handoff-con-estimator': 'contracting',
    'dev-submit': 'development',
    'dev-capital': 'development',
    'handoff-dev-proforma': 'development',
    'magnet': 'guides-download',
    'spos-form': 'silent-partner-os',
}

GA4_MEASUREMENT_ID = 'G-ET0MP28638'
GA4_ENABLED = True

# Public URL paths. Keys are the logical page ids the generators still use.
ROUTES = {
    'index.html': '',
    'property-management.html': 'property-management/',
    'real-estate.html': 'real-estate/',
    'contracting.html': 'contracting/',
    'development.html': 'development/',
    'hospitality.html': 'hospitality/',
    'north-texas.html': 'north-texas/',
    'north-dakota.html': 'north-dakota/',
    'privacy.html': 'privacy/',
    'terms.html': 'terms/',
    'silent-partner-os.html': 'silent-partner-os/',
    'guides/owner-3-option-playbook.html': 'guides/owner-3-option-playbook/',
    'guides/rent-vs-sell-worksheet.html': 'guides/rent-vs-sell-worksheet/',
    'guides/rehab-budget-checklist.html': 'guides/rehab-budget-checklist/',
    'guides/development-site-criteria.html': 'guides/development-site-criteria/',
    'plex-audit.html': 'plex-audit/',
    'gtb-calculator.html': 'gtb-calculator/',
}
HELD = {'silent-partner-os.html'}

PPM_ORIGIN = 'https://plexpropertymanagement.com/'

# Live Silent Partner OS tools. CORS on the SPOS host allows
# https://plexcompanies.com to POST JSON as text/plain.
# A failed request still completes the quiz: the visitor sees the summary,
# the answers stay on the page, and a mailto fallback is offered.
SPOS_ORIGIN = 'https://silentpartneros.com'
PLEX_AUDIT_PAGE = SPOS_ORIGIN + '/plex-audit'
PLEX_AUDIT_ENDPOINT = 'https://silentpartneros.com/api/plex-audit/submit'
GTB_CALCULATOR_PAGE = SPOS_ORIGIN + '/gtb-calculator'
GTB_CALCULATOR_ENDPOINT = 'https://silentpartneros.com/api/gtb-calculator/submit'
PLEX_REAL_ESTATE_PAGE = SPOS_ORIGIN + '/plex-real-estate'
PLEX_REAL_ESTATE_ENDPOINT = 'https://silentpartneros.com/api/plex-real-estate/submit'
PRE_SITE_URL = 'https://plexrealestate.com'
SNUG_HARBOR_URL = 'https://plexpropertymanagement.com/rentals/7664-snug-harbor-circle-frisco-tx-75036/'
GTB_SITE_URL = 'https://guysthatbuy.com'


def origin():
    return SITE_BASE_URL.rstrip('/')


def base_href():
    """Trailing slash, for asset and @id joins."""
    return origin() + '/'


def host():
    from urllib.parse import urlparse
    return urlparse(origin()).hostname or ''


def public_url(logical):
    route = ROUTES.get(logical, logical)
    return origin() + '/' + route


def campaign(logical):
    if not logical or logical == 'index.html':
        return 'home'
    if logical.startswith('guides/'):
        return 'guides'
    name = logical.split('/')[-1]
    if name == 'index.html':
        return 'home'
    return name.replace('.html', '')


def ppm_href(logical, contact=False):
    """Flagship property-management site. contact=True opens the owner form."""
    path = 'contact-us/' if contact else ''
    camp = campaign(logical)
    return f'{PPM_ORIGIN}{path}?utm_source=plexcompanies&utm_medium=referral&utm_campaign={camp}'


def outbound(url, logical, extra=''):
    """External URL with the site's referral UTMs. extra is appended as-is."""
    camp = campaign(logical)
    join = '&' if '?' in url else '?'
    href = f'{url}{join}utm_source=plexcompanies&utm_medium=referral&utm_campaign={camp}'
    return href + extra


def robots_content(held):
    if held or not ALLOW_INDEXING:
        return 'noindex, nofollow'
    return 'index, follow'


def host_guard_script():
    return (
        '<script>(function(){var host=document.documentElement.getAttribute("data-base-host");'
        'var held=document.documentElement.getAttribute("data-held")==="1";'
        'var meta=document.querySelector(\'meta[name="robots"]\');if(!meta)return;'
        'meta.setAttribute("content",(held||location.host!==host)?"noindex, nofollow":"index, follow");})();</script>'
    )


def config_json():
    import json
    return json.dumps({
        'siteBaseUrl': origin(),
        'hubspotPortalId': HUBSPOT_PORTAL_ID,
        'hubspotRegion': HUBSPOT_REGION,
        'hubspotFormGuids': HUBSPOT_FORM_GUIDS,
        'formSlots': FORM_SLOTS,
        'ga4Id': GA4_MEASUREMENT_ID,
        'ga4Enabled': GA4_ENABLED,
        'plexAuditEndpoint': PLEX_AUDIT_ENDPOINT,
        'gtbCalculatorEndpoint': GTB_CALCULATOR_ENDPOINT,
        'plexRealEstateEndpoint': PLEX_REAL_ESTATE_ENDPOINT,
        'plexAuditPage': PLEX_AUDIT_PAGE,
        'gtbCalculatorPage': GTB_CALCULATOR_PAGE,
        'plexRealEstatePage': PLEX_REAL_ESTATE_PAGE,
    }, separators=(',', ':'))


def head_html():
    """Config object always. gtag.js only when GA4_ENABLED is True."""
    out = (
        '<!-- Analytics and form GUIDs: src/site_config.py. Empty GUIDs do not submit. GA4 loads only when GA4_ENABLED is true. -->'
        f'<script>window.PLEX_CONFIG={config_json()};</script>'
    )
    if GA4_ENABLED and GA4_MEASUREMENT_ID:
        gid = GA4_MEASUREMENT_ID
        out += (
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{gid}');</script>"
        )
    return out
