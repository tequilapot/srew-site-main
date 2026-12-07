// Source-of-truth checks for the glossary and the crusher price calculator. Runs without a build.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const read = (p) => fs.readFileSync(p, 'utf8');
const json = (p) => JSON.parse(read(p));
// Indian digit grouping: 12345678 -> 1,23,45,678
const inr = (n) => {
  const s = String(Math.round(n));
  if (s.length <= 3) return s;
  return s.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + s.slice(-3);
};
const pages = new Set(['', 'products', 'projects', 'industries', 'blogs', 'faq', 'contact', 'videos', 'sitemap', 'glossary', 'crusher-price-calculator', 'stone-crusher-manufacturer-hyderabad', 'stone-crusher-plant-telangana']);
const hasEntry = (href) => {
  const path = href.split('#')[0].replace(/^\//, '');
  if (pages.has(path)) return true;
  if (path.startsWith('blogs/')) return fs.existsSync('src/content/' + path + '.md');
  return ['products', 'projects', 'industries', 'pages'].some((c) => fs.existsSync('src/content/' + c + '/' + path + '.md'));
};

test('every calculator price is published on its source product page', () => {
  const list = json('src/data/price-list.json');
  assert.ok(list.items.length >= 40);
  const ids = new Set();
  for (const it of list.items) {
    assert.ok(!ids.has(it.id), 'duplicate id ' + it.id);
    ids.add(it.id);
    const file = 'src/content/products/' + it.source + '.md';
    assert.ok(fs.existsSync(file), it.id + ' source missing');
    const text = read(file);
    assert.ok(text.includes('\u20B9' + inr(it.price)), it.id + ': \u20B9' + inr(it.price) + ' not found in ' + it.source);
    // The page must also state the GST-inclusive amount we derive, so both figures stay consistent with the site.
    const incl = '\u20B9' + inr(it.price * (1 + list.gstRate));
    if (!/per sq ft/.test(text)) assert.ok(text.includes(incl), it.id + ': incl. GST ' + incl + ' not found in ' + it.source);
  }
  for (const q of list.quoteOnly) {
    const text = read('src/content/products/' + q.source + '.md');
    assert.ok(!/\u20B9\s?[\d,]{4,}/.test(text), q.id + ' now publishes a price: move it into items');
  }
});

test('glossary is alphabetical, unique, linked to real pages and cross-referenced', () => {
  const terms = json('src/data/glossary.json');
  assert.ok(terms.length >= 50);
  const key = (t) => t.term.replace(/[^A-Za-z0-9]/g, '').toLowerCase();
  const sorted = [...terms].sort((a, b) => key(a).localeCompare(key(b)));
  assert.deepEqual(terms.map((t) => t.id), sorted.map((t) => t.id), 'terms must be alphabetical');
  const ids = new Set(terms.map((t) => t.id));
  assert.equal(ids.size, terms.length);
  for (const t of terms) {
    assert.match(t.id, /^[a-z0-9-]+$/);
    assert.ok(t.definition.length >= 60 && t.definition.length <= 520, t.id + ' definition length');
    assert.ok(!/[\u2014\u2013]/.test(t.definition), t.id + ' has an em or en dash');
    assert.ok(t.links.length >= 1, t.id + ' needs a link');
    for (const l of t.links) assert.ok(hasEntry(l.href), t.id + ' bad link ' + l.href);
    for (const r of t.related) assert.ok(ids.has(r), t.id + ' bad related ' + r);
  }
});
