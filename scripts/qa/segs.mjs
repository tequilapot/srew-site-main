// Usage: node scripts/qa/segs.mjs <url> <out-prefix> <width> <height> [maxSegments]
import { chromium } from 'playwright';
const [url, out, w = '1440', h = '900', max = '12'] = process.argv.slice(2);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const page = await (await browser.newContext({ viewport: { width: +w, height: +h } })).newPage();
const bad = [];
page.on('response', (r) => r.status() >= 400 && bad.push(r.status() + ' ' + r.url()));
await page.goto(url, { waitUntil: 'networkidle' });
const total = await page.evaluate(() => document.documentElement.scrollHeight);
let i = 0;
for (let y = 0; y < total && i < +max; y += +h, i++) {
  await page.evaluate((y) => window.scrollTo(0, y), y);
  await page.waitForTimeout(350);
  await page.screenshot({ path: `${out}-${String(i).padStart(2, '0')}.png` });
}
console.log('height', total, 'segments', i, bad.join('\n'));
await browser.close();
