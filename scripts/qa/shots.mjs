// Usage: node scripts/qa/shots.mjs <baseUrl> <outDir> [paths...]
import { chromium } from 'playwright';
const [base = 'http://localhost:4321', out = '/tmp/shots', ...paths] = process.argv.slice(2);
const list = paths.length ? paths : ['/', '/stone-crusher-plant', '/project-singareni', '/blogs/jaw-crusher-vs-cone-crusher'];
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const [name, vp] of [['m', { width: 390, height: 844 }], ['d', { width: 1440, height: 900 }]]) {
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', (e) => errs.push(e.message));
  page.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
  for (const p of list) {
    await page.goto(base + p, { waitUntil: 'networkidle' });
    const slug = (p === '/' ? 'home' : p.replace(/\//g, '_').replace(/^_/, ''));
    await page.screenshot({ path: `${out}/${slug}-${name}.png`, fullPage: true });
    const ov = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    console.log(name, p, 'overflowX', ov, errs.splice(0).join(' | '));
  }
  await ctx.close();
}
await browser.close();
