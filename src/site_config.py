"""Single place for third-party IDs. NOTHING fires until a value below is filled in.

To go live later (do not do this until Dylan supplies the IDs and a privacy policy page exists):
  1. Fill in the values below.
  2. Run:  python3 src/build_pages.py
  3. Commit the regenerated HTML.
Blank values produce no <script> tags and no network calls; the page only carries an inert
`window.PLEX_CONFIG` object and an HTML comment so the swap points are easy to find.

Example (placeholders only, not real IDs):
  HUBSPOT_PORTAL_ID  = '12345678'          # HubSpot > Settings > Account > Account ID
  HUBSPOT_REGION     = 'na1'               # region shown in the portal URL
  GA4_MEASUREMENT_ID = 'G-XXXXXXXXXX'      # GA4 > Admin > Data streams
  GTM_CONTAINER_ID   = 'GTM-XXXXXXX'       # optional; use GTM or GA4, not both
"""
HUBSPOT_PORTAL_ID = ''
HUBSPOT_REGION = ''
HUBSPOT_FORM_GUIDS = {}   # {'co-start': '<guid>', 're-intake': '<guid>', 're-partner': '<guid>', 'con-bid': '<guid>', 'dev-submit': '<guid>', 'dev-capital': '<guid>', 'magnet': '<guid>'}
GA4_MEASUREMENT_ID = ''
GTM_CONTAINER_ID = ''

# Silent Partner OS onboarding wizard (silent-partner-os.html, v11). Same blank-placeholder pattern as HubSpot above.
# Blank = the wizard runs in PREVIEW MODE: it validates, shows its confirmation screen, and sends NOTHING (no network call).
# To go live later: put the HTTPS URL that will receive the answers (a HubSpot form-submission URL, or a future SPOS intake
# API) in SPOS_ONBOARDING_ENDPOINT, rebuild, and commit. The wizard POSTs JSON: {fields..., source, page, submittedAt}.
# Do this only after a privacy policy page exists and Dylan approves where the data lands.
SPOS_ONBOARDING_ENDPOINT = ''

def spos_config_json():
    import json
    return json.dumps({'endpoint': SPOS_ONBOARDING_ENDPOINT}, separators=(',', ':'))

def spos_head_html():
    """Inert JSON config for the SPOS wizard. Emitted on silent-partner-os.html only; read by spos.js."""
    return ('<!-- SPOS onboarding endpoint lives in src/site_config.py (SPOS_ONBOARDING_ENDPOINT). Blank = preview mode, nothing is sent. -->'
            f'<script id="spos-config" type="application/json">{spos_config_json()}</script>')

def config_json():
    import json
    return json.dumps({'hubspotPortalId': HUBSPOT_PORTAL_ID, 'hubspotRegion': HUBSPOT_REGION, 'hubspotFormGuids': HUBSPOT_FORM_GUIDS,
                       'ga4Id': GA4_MEASUREMENT_ID, 'gtmId': GTM_CONTAINER_ID}, separators=(',', ':'))

def head_html():
    """Inert config object always; tracking tags only when the matching ID is filled in."""
    out = ('<!-- Analytics and CRM IDs live in src/site_config.py. They are blank, so nothing below loads or fires until they are filled in. -->'
           f'<script>window.PLEX_CONFIG={config_json()};</script>')
    if GTM_CONTAINER_ID:
        out += (f"<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);"
                f"j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_CONTAINER_ID}');</script>")
    elif GA4_MEASUREMENT_ID:
        out += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>'
                f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4_MEASUREMENT_ID}');</script>")
    if HUBSPOT_PORTAL_ID:
        out += f'<script type="text/javascript" id="hs-script-loader" async defer src="https://js.hs-scripts.com/{HUBSPOT_PORTAL_ID}.js"></script>'
    return out
