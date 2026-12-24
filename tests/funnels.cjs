/**
 * Headless funnel checks against a local site.
 * Usage: node tests/funnels.cjs http://127.0.0.1:8777
 *
 * Submit endpoints are intercepted so a test run never files a live lead.
 */
let chromium;
try { ({ chromium } = require('playwright-core')); }
catch (e) { ({ chromium } = require('/tmp/pw/node_modules/playwright-core')); }

const base = process.argv[2] || 'http://127.0.0.1:8777';

function capturePosts(page) {
  const posts = [];
  return page.route('https://silentpartneros.com/api/**/submit', async (route) => {
    const req = route.request();
    posts.push({
      url: req.url(),
      method: req.method(),
      contentType: req.headers()['content-type'] || '',
      body: req.postData() || '',
    });
    await route.fulfill({
      status: 200,
      contentType: 'application/json',
      headers: { 'Access-Control-Allow-Origin': '*' },
      body: JSON.stringify({ ok: true }),
    });
  }).then(() => posts);
}

function assertPost(posts, path, expect) {
  const hit = posts.find((p) => p.url.indexOf(path) !== -1);
  if (!hit) throw new Error('missing POST ' + path);
  if (hit.method !== 'POST') throw new Error(path + ' method ' + hit.method);
  if (!/text\/plain;charset=UTF-8/i.test(hit.contentType)) {
    throw new Error(path + ' content-type ' + hit.contentType);
  }
  const body = JSON.parse(hit.body);
  Object.keys(expect).forEach((k) => {
    if (String(body[k] == null ? '' : body[k]) !== String(expect[k])) {
      throw new Error(path + ' ' + k + '=' + body[k] + ' expected ' + expect[k]);
    }
  });
  return body;
}

async function auditFlow(page, posts) {
  await page.goto(base + '/plex-audit/?utm_source=postcard&utm_medium=direct&utm_campaign=gf-audit&utm_content=hero&utm_term=rent&purl_id=purl-9&lid=LID42', { waitUntil: 'domcontentloaded' });
  const form = page.locator('#pm-audit');
  await form.locator('input[name="market"][value="gf"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="ptype"][value="sfr"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="doors"][value="2-4"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="situation"][value="vacant"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="goal"][value="lease"]').check({ force: true });
  await form.locator('[data-next]').click();
  const summary = await form.locator('[data-summary]').innerText();
  if (!/Grand Forks/.test(summary) || !/Leasing and vacancy/.test(summary)) {
    throw new Error('audit summary missing market or leasing focus: ' + summary);
  }
  await form.locator('#pm-audit-name').fill('Ada Owner');
  await form.locator('#pm-audit-email').fill('ada@example.com');
  await form.locator('#pm-audit-phone').fill('7013569909');
  await form.locator('#pm-audit-address').fill('510 N Washington St');
  await form.locator('#pm-audit-zip').fill('58201');
  await form.locator('input[name="rent_band"][value="1500-3000"]').check({ force: true });
  await form.locator('input[name="owner_location"][value="local"]').check({ force: true });
  await form.locator('input[name="consent"]').check();
  const utm = await form.locator('[name="utm_source"]').inputValue();
  if (utm !== 'postcard') throw new Error('utm_source not passed through: ' + utm);
  await form.locator('[data-submit]').click();
  await page.waitForSelector('[data-funnel="audit"] [data-done]:not([hidden])');
  const done = await page.locator('[data-funnel="audit"] [data-done]').innerText();
  if (!/were sent to the Plex intake/.test(done)) throw new Error('audit success copy missing: ' + done);
  assertPost(posts, '/api/plex-audit/submit', {
    market: 'gf', doors: '2-4', management: 'self', pain: 'vacancy',
    owner_location: 'local', rent_band: '1500-3000', name: 'Ada Owner',
    email: 'ada@example.com', phone: '7013569909', street: '510 N Washington St',
    utm_source: 'postcard', utm_medium: 'direct', utm_campaign: 'gf-audit',
    utm_content: 'hero', utm_term: 'rent', purl_id: 'purl-9', lid: 'LID42',
  });
}

async function gtbFlow(page, posts) {
  await page.goto(base + '/gtb-calculator/?utm_source=site&utm_campaign=calc&lid=GTB1', { waitUntil: 'domcontentloaded' });
  const form = page.locator('#gtb-calc');
  await form.locator('#gtb-calc-street').fill('709 Cherry St');
  await form.locator('#gtb-calc-zip').fill('58201');
  await form.locator('#gtb-calc-market').selectOption('gf');
  await form.locator('[data-next]').click();
  await form.locator('input[name="retail_band"][value="200-350"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="condition"][value="cosmetic"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="timeline"][value="asap"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="mortgage"][value="mortgage"]').check({ force: true });
  await form.locator('[data-next]').click();
  const summary = await form.locator('[data-summary]').innerText();
  if (!/listing net/i.test(summary) || !/as-is cash range/i.test(summary)) {
    throw new Error('calculator summary missing: ' + summary);
  }
  await form.locator('#gtb-calc-name').fill('Sam Seller');
  await form.locator('#gtb-calc-phone').fill('7017120602');
  await form.locator('#gtb-calc-email').fill('sam@example.com');
  await form.locator('input[name="consent"]').check();
  await form.locator('[data-submit]').click();
  await page.waitForSelector('[data-funnel="gtb"] [data-done]:not([hidden])');
  assertPost(posts, '/api/gtb-calculator/submit', {
    street: '709 Cherry St', zip: '58201', retail_band: '200-350',
    condition: 'cosmetic', timeline: 'asap', mortgage: 'mortgage',
    name: 'Sam Seller', email: 'sam@example.com', utm_source: 'site',
    utm_campaign: 'calc', lid: 'GTB1',
  });
}

async function slh(page, posts) {
  await page.goto(base + '/real-estate/#sell-lease-hold', { waitUntil: 'domcontentloaded' });
  await page.locator('[data-path="sell"]').click();
  const out = await page.locator('[data-slh-out]').innerText();
  if (!/net proceeds/i.test(out)) throw new Error('sell path copy missing');
  const href = await page.locator('[data-slh-cta] a').first().getAttribute('href');
  if (href !== '/gtb-calculator/') throw new Error('sell path calculator link ' + href);
  const pre = await page.locator('a[href*="plexrealestate.com"]').count();
  if (!pre) throw new Error('plexrealestate.com link missing');
  const snug = await page.locator('a[href*="snug-harbor"]').count();
  if (!snug) throw new Error('Snug Harbor link missing');
  await page.locator('#slh-market').selectOption('frisco');
  await page.locator('#slh-street').fill('7664 Snug Harbor Circle');
  await page.locator('#slh-zip').fill('75036');
  await page.locator('#slh-timeline').selectOption('exploring');
  await page.locator('#slh-occupancy').selectOption('vacant');
  await page.locator('#slh-condition').selectOption('ready');
  await page.locator('#slh-name').fill('Riley Owner');
  await page.locator('#slh-email').fill('riley@example.com');
  await page.locator('#slh-phone').fill('4692244515');
  await page.locator('#slh-inquiry input[name="consent"]').check();
  await page.locator('#slh-inquiry [type="submit"]').click();
  await page.waitForSelector('[data-slh-status]:not([hidden])');
  const status = await page.locator('[data-slh-status]').innerText();
  if (!/inquiry was sent/.test(status)) throw new Error('slh success missing: ' + status);
  assertPost(posts, '/api/plex-real-estate/submit', {
    mode: 'quiz', goal: 'sell', market: 'frisco', street: '7664 Snug Harbor Circle',
    timeline: 'exploring', occupancy: 'vacant', condition: 'ready',
    name: 'Riley Owner', email: 'riley@example.com',
  });
}

async function fallbackFlow(page) {
  await page.route('https://silentpartneros.com/api/plex-audit/submit', (route) => route.abort());
  await page.goto(base + '/plex-audit/', { waitUntil: 'domcontentloaded' });
  const form = page.locator('#pm-audit');
  await form.locator('input[name="market"][value="frisco"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="ptype"][value="mf"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="doors"][value="1"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="situation"][value="self"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('input[name="goal"][value="noi"]').check({ force: true });
  await form.locator('[data-next]').click();
  await form.locator('#pm-audit-name').fill('Casey Owner');
  await form.locator('#pm-audit-email').fill('casey@example.com');
  await form.locator('#pm-audit-phone').fill('4692244515');
  await form.locator('#pm-audit-address').fill('5 Cowboys Way');
  await form.locator('#pm-audit-rent').fill('2400');
  await form.locator('input[name="owner_location"][value="out_of_state"]').check({ force: true });
  await form.locator('input[name="consent"]').check();
  await form.locator('[data-submit]').click();
  await page.waitForSelector('[data-funnel="audit"] [data-done]:not([hidden])');
  const done = await page.locator('[data-funnel="audit"] [data-done]').innerText();
  if (!/nothing was filed automatically/.test(done)) throw new Error('fallback copy missing');
  if (/were sent to the Plex intake/.test(done)) throw new Error('claimed a send after a failed request');
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.CHROME || '/usr/local/bin/google-chrome',
  });
  const desktop = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  const posts = await capturePosts(desktop);
  await auditFlow(desktop, posts);
  await gtbFlow(desktop, posts);
  await slh(desktop, posts);
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await mobile.goto(base + '/property-management/', { waitUntil: 'domcontentloaded' });
  const hero = await mobile.locator('.cta-row a').first().innerText();
  if (!/audit/i.test(hero)) throw new Error('PM hero audit CTA missing on mobile');
  await mobile.goto(base + '/', { waitUntil: 'domcontentloaded' });
  if (!(await mobile.locator('#diagnostics').count())) throw new Error('home diagnostics missing');
  await mobile.goto(base + '/plex-audit/', { waitUntil: 'domcontentloaded' });
  const overflow = await mobile.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
  if (overflow) throw new Error('audit page overflows mobile viewport');
  const failPage = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await fallbackFlow(failPage);
  await browser.close();
  console.log('funnels ok');
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
