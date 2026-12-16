/**
 * Headless form submit against a local site and a mocked HubSpot endpoint.
 * Usage: node tests/form-submit.cjs http://127.0.0.1:8777
 */
const { chromium } = require('/tmp/node_modules/playwright-core');

const base = process.argv[2] || 'http://127.0.0.1:8777';
const GUID = '11111111-1111-1111-1111-111111111111';

async function fillToContact(page) {
  await page.goto(base + '/', { waitUntil: 'domcontentloaded' });
  await page.evaluate((guid) => {
    window.PLEX_CONFIG.hubspotFormGuids['companies-contact'] = guid;
  }, GUID);
  await page.context().addCookies([{ name: 'hubspotutk', value: 'hutk-test-value', url: base + '/' }]);
  const form = page.locator('#co-start');
  await form.scrollIntoViewIfNeeded();
  await form.locator('input[name="role"]').first().check({ force: true });
  await form.locator('select[name="market"]').selectOption({ index: 1 });
  await form.locator('[data-next]').click();
  await form.locator('select[name="goal"]').selectOption({ index: 1 });
  await form.locator('select[name="ptype"]').selectOption({ index: 1 });
  await form.locator('select[name="timeline"]').selectOption({ index: 1 });
  await form.locator('[data-next]').click();
  await form.locator('#co-start-firstname').fill('Ada');
  await form.locator('#co-start-lastname').fill('Owner');
  await form.locator('#co-start-email').fill('ada@example.com');
  await form.locator('#co-start-phone').fill('4692244515');
  await form.locator('#co-start-notes').fill('Corner lot.');
  await form.locator('input[name="consent"]').check();
}

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  let posted = null;
  await page.route('https://api.hsforms.com/**', async (route) => {
    posted = { url: route.request().url(), body: JSON.parse(route.request().postData() || '{}') };
    await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ inlineMessage: 'Thanks' }) });
  });
  const leads = [];
  await page.exposeFunction('__lead', (name) => leads.push(name));
  await page.addInitScript(() => {
    window.gtag = function () {
      if (arguments[0] === 'event') window.__lead && window.__lead(arguments[1]);
    };
  });
  // addInitScript gtag is overwritten if the page defines gtag. GA is off, so our gtag stays
  // unless the page's inline script replaces it. It does not when GA4_ENABLED is false.
  await fillToContact(page);
  await page.locator('#co-start [data-submit]').click();
  await page.waitForSelector('#co-start', { state: 'hidden' });
  const thanks = await page.locator('[data-gform="co-start"] .g-thanks').isVisible();
  if (!thanks) throw new Error('success state not shown');
  if (!posted) throw new Error('HubSpot was not called');
  if (!posted.url.endsWith('/244677561/' + GUID)) throw new Error('wrong endpoint ' + posted.url);
  const names = Object.fromEntries(posted.body.fields.map((f) => [f.name, f.value]));
  for (const key of ['email', 'firstname', 'lastname', 'phone', 'message', 'brand', 'page']) {
    if (!names[key]) throw new Error('missing field ' + key);
  }
  if (names.email !== 'ada@example.com' || names.firstname !== 'Ada') throw new Error('field values wrong');
  if (!/Corner lot/.test(names.message)) throw new Error('message missing notes');
  if (posted.body.context.hutk !== 'hutk-test-value') throw new Error('hutk missing');
  if (!posted.body.context.pageUri || !posted.body.context.pageName) throw new Error('page context missing');
  await page.waitForTimeout(50);
  console.log('success path ok', posted.url);

  // Failure keeps the entry and does not claim it was sent.
  const page2 = await browser.newPage();
  await page2.route('https://api.hsforms.com/**', (route) => route.fulfill({ status: 400, contentType: 'application/json', body: '{"status":"error"}' }));
  await fillToContact(page2);
  await page2.locator('#co-start [data-submit]').click();
  await page2.waitForSelector('#co-start .form-error');
  const err = await page2.locator('#co-start .form-error').innerText();
  if (!err.includes('(888) 909-9718') || !err.includes('info@plexmanagement.com')) throw new Error('error copy missing contact');
  if (/sent/i.test(err) && !/nothing was submitted/i.test(err)) throw new Error('error claimed a send');
  const email = await page2.locator('#co-start-email').inputValue();
  if (email !== 'ada@example.com') throw new Error('entry was cleared');
  const done = await page2.locator('[data-gform="co-start"].g-done').count();
  if (done) throw new Error('failure showed the success state');
  console.log('failure path ok');
  await browser.close();
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
