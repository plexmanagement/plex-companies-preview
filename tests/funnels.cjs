/**
 * Headless funnel checks against a local site.
 * Usage: node tests/funnels.cjs http://127.0.0.1:8777
 */
let chromium;
try { ({ chromium } = require('playwright-core')); }
catch (e) { ({ chromium } = require('/tmp/pw/node_modules/playwright-core')); }

const base = process.argv[2] || 'http://127.0.0.1:8777';

async function auditFlow(page) {
  await page.goto(base + '/plex-audit/?utm_source=postcard&utm_campaign=gf-audit', { waitUntil: 'domcontentloaded' });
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
  await form.locator('[data-next]').click().catch(() => {});
  await form.locator('#pm-audit-name').fill('Ada Owner');
  await form.locator('#pm-audit-email').fill('ada@example.com');
  await form.locator('#pm-audit-phone').fill('7013569909');
  await form.locator('#pm-audit-address').fill('510 N Washington St');
  await form.locator('input[name="consent"]').check();
  const utm = await form.locator('[name="utm_source"]').inputValue();
  if (utm !== 'postcard') throw new Error('utm_source not passed through: ' + utm);
  await form.locator('[data-submit]').click();
  await page.waitForSelector('[data-funnel="audit"] [data-done]:not([hidden])');
  const done = await page.locator('[data-funnel="audit"] [data-done]').innerText();
  if (!/nothing was filed automatically/.test(done)) throw new Error('fallback copy missing');
  if (/were sent to the Plex intake/.test(done)) throw new Error('claimed a send with blank endpoint');
}

async function gtbFlow(page) {
  await page.goto(base + '/gtb-calculator/', { waitUntil: 'domcontentloaded' });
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
}

async function slh(page) {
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
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.CHROME || '/usr/local/bin/google-chrome',
  });
  const desktop = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await auditFlow(desktop);
  await gtbFlow(desktop);
  await slh(desktop);
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await mobile.goto(base + '/property-management/', { waitUntil: 'domcontentloaded' });
  const hero = await mobile.locator('.cta-row a').first().innerText();
  if (!/audit/i.test(hero)) throw new Error('PM hero audit CTA missing on mobile');
  await mobile.goto(base + '/', { waitUntil: 'domcontentloaded' });
  if (!(await mobile.locator('#diagnostics').count())) throw new Error('home diagnostics missing');
  await browser.close();
  console.log('funnels ok');
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
