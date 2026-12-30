// Every rupee amount in the reconciled cost guides must be a price published on a product page (src/data/price-list.json),
// either the ex-works price or its 18% GST-inclusive amount.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const GUIDES = [
  '50-tph-crusher-plant-cost', '100-tph-crusher-plant-cost', '120-tph-crusher-plant-cost',
  '200-tph-crusher-plant-cost', 'm-sand-plant-price-guide', 'stone-crusher-plant-investment-guide',
];
// Figures in the investment guide that are not equipment prices: site costs and an illustrative worked example.
const NON_PRICE = {
  'stone-crusher-plant-investment-guide': new Set([1500000, 850000, 140, 45, 380, 195000,
    // Worked example at 195 per tonne: daily and 25-day margins, and 25-day sales.
    195, 98000, 146000, 2438000, 3656000, 4875000, 9500000]),
};
// Guides revised after the 8 Dec 2026 price reconciliation.
const UPDATED = { 'stone-crusher-plant-investment-guide': '2026-12-30' };
const list = JSON.parse(fs.readFileSync('src/data/price-list.json', 'utf8'));
const published = new Set();
for (const i of list.items) { published.add(i.price); published.add(Math.round(i.price * (1 + list.gstRate))); }

const amounts = (text) => [...text.matchAll(/\u20B9\s*([\d,]+(?:\.\d+)?)\s*(L\b|Lakhs?|lakhs?|Cr\b|crores?)?/g)].map((m) => {
  let v = Number(m[1].replace(/,/g, ''));
  const u = (m[2] || '').toLowerCase();
  if (u.startsWith('l')) v *= 1e5; else if (u.startsWith('c')) v *= 1e7;
  return Math.round(v);
});

test('reconciled cost guides only quote published product-page prices and link to the price calculator', () => {
  for (const g of GUIDES) {
    const text = fs.readFileSync(`src/content/blogs/${g}.md`, 'utf8');
    const skip = NON_PRICE[g] || new Set();
    const bad = amounts(text).filter((v) => !published.has(v) && !skip.has(v));
    assert.deepEqual(bad, [], `${g} has prices not on a product page: ${bad.join(', ')}`);
    assert.ok(text.includes('href="/crusher-price-calculator"'), `${g} does not link to the price calculator`);
    assert.ok(text.includes(`"updated": "${UPDATED[g] || '2026-12-08'}"`), `${g} updated date`);
  }
});
