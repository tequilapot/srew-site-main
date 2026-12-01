import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
for (const u of process.argv.slice(2)) {
  await p.goto('http://localhost:4321' + u);
  const r = await p.evaluate(() => [...document.querySelectorAll('body *')].filter((e) => !e.closest('.mnav') && e.getBoundingClientRect().right > window.innerWidth + 1).slice(0, 8).map((e) => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().right)));
  console.log(u, r);
}
await b.close();
