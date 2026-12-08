// Build-output checks. Run after `npm run build`; skipped when dist/ is missing.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const has = fs.existsSync('dist/index.html');
const read = (p) => fs.readFileSync(`dist/${p}`, 'utf8');
const ld = (html) => [...html.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs)].flatMap((m) => {
  const j = JSON.parse(m[1]);
  return j['@graph'] || [j];
});
const types = (html) => ld(html).flatMap((n) => [].concat(n['@type']));

test('core files exist', { skip: !has }, () => {
  for (const f of ['index.html', 'products.html', 'projects.html', 'blogs.html', 'contact.html', 'sitemap.xml', 'robots.txt', 'llms.txt', '404.html']) assert.ok(fs.existsSync(`dist/${f}`), f);
});

test('Google Maps links open in the current tab on home, contact and local pages', { skip: !has }, () => {
  for (const [file, minimum] of [['index.html', 4], ['contact.html', 5], ['stone-crusher-manufacturer-hyderabad.html', 5]]) {
    const maps = [...read(file).matchAll(/<a\b[^>]*\bhref="https:\/\/www\.google\.com\/maps\/(?:search|dir)\/\?[^"]+"[^>]*>/g)];
    assert.ok(maps.length >= minimum, `${file}: missing Google map actions`);
    for (const [anchor] of maps) {
      assert.doesNotMatch(anchor, /\btarget\s*=/i, `${file}: ${anchor} must navigate in the current tab`);
    }
  }
});

test('every product page has Product or Thing, FAQPage and BreadcrumbList JSON-LD and one h1', { skip: !has }, () => {
  const ids = fs.readdirSync('src/content/products').map((f) => f.replace(/\.md$/, ''));
  assert.ok(ids.length >= 30);
  for (const id of ids) {
    const html = read(`${id}.html`);
    const t = types(html);
    // Product (with an Offer) when a price is published; otherwise a plain Thing, since Google requires offers on Product.
    assert.ok(t.includes('Product') ? html.includes('"@type":"Offer"') : t.includes('Thing'), `${id} needs Product with Offer, or Thing`);
    for (const need of ['FAQPage', 'BreadcrumbList', 'Organization']) assert.ok(t.includes(need), `${id} missing ${need}`);
    assert.equal((html.match(/<h1[\s>]/g) || []).length, 1, `${id} h1 count`);
    assert.match(html, /<link rel="canonical" href="https:\/\/www\.srewprojects\.com\//);
  }
});

test('every blog has Article JSON-LD and links to at least one product', { skip: !has }, () => {
  const ids = fs.readdirSync('src/content/blogs').map((f) => f.replace(/\.md$/, ''));
  const products = new Set(fs.readdirSync('src/content/products').map((f) => f.replace(/\.md$/, '')));
  for (const id of ids) {
    const html = read(`blogs/${id}.html`);
    assert.ok(types(html).includes('Article'), `${id} Article`);
    const links = [...html.matchAll(/href="\/([a-z0-9-]+)"/g)].map((m) => m[1]);
    assert.ok(links.some((l) => products.has(l)), `${id} has no product link`);
  }
});

const allSitemaps = () => ['pages', 'products', 'projects', 'blogs'].map((n) => read(`sitemap-${n}.xml`)).join('\n');
test('sitemap index lists the four child sitemaps', { skip: !has }, () => {
  const idx = read('sitemap.xml');
  for (const n of ['pages', 'products', 'projects', 'blogs']) assert.match(idx, new RegExp(`sitemap-${n}\\.xml`));
});

test('sitemap lists products and blogs, robots points to sitemap', { skip: !has }, () => {
  const sm = allSitemaps();
  assert.match(sm, /\/stone-crusher-plant</);
  assert.match(sm, /\/blogs\/jaw-crusher-vs-cone-crusher</);
  assert.match(read('robots.txt'), /Sitemap: https:\/\/www\.srewprojects\.com\/sitemap\.xml/);
});

test('new program articles: FAQPage, Article, BreadcrumbList, takeaways, CTA, no em or en dashes', { skip: !has }, () => {
  const ids = fs.readdirSync('src/content/blogs').filter((f) => /"topicNo"/.test(fs.readFileSync(`src/content/blogs/${f}`, 'utf8'))).map((f) => f.replace(/\.md$/, ''));
  for (const id of ids) {
    const html = read(`blogs/${id}.html`);
    const t = types(html);
    for (const need of ['Article', 'FAQPage', 'BreadcrumbList']) assert.ok(t.includes(need), `${id} missing ${need}`);
    assert.match(html, /class="takeaways"/, `${id} takeaways`);
    assert.match(html, /class="art-cta"/, `${id} cta`);
    const main = html.split('<article>')[1]?.split('class="art-cta"')[0] || '';
    assert.ok(!/[\u2014\u2013]/.test(main), `${id} has an em or en dash in the article body`);
    assert.equal((html.match(/<h1[\s>]/g) || []).length, 1, `${id} h1 count`);
  }
});

test('blog hub paginates and every article is in the sitemap', { skip: !has }, () => {
  const n = fs.readdirSync('src/content/blogs').length;
  const sm = read('sitemap-blogs.xml');
  for (const f of fs.readdirSync('src/content/blogs')) {
    const id = f.replace(/\.md$/, '');
    if (/"noindex": true/.test(fs.readFileSync('src/content/blogs/' + f, 'utf8'))) { assert.ok(!sm.includes(`/blogs/${id}<`), `${f} is noindex and must not be in the sitemap`); continue; }
    assert.ok(sm.includes(`/blogs/${id}<`), `${f} not in sitemap`);
  }
  if (n > 24) assert.ok(fs.existsSync('dist/blogs/page/2.html'), 'page 2 exists');
});

test('glossary page: DefinedTermSet with every term, anchors, one h1, in sitemap and HTML sitemap', { skip: !has }, () => {
  const terms = JSON.parse(fs.readFileSync('src/data/glossary.json', 'utf8'));
  const html = read('glossary.html');
  const set = ld(html).find((n) => n['@type'] === 'DefinedTermSet');
  assert.ok(set, 'DefinedTermSet');
  assert.equal(set.hasDefinedTerm.length, terms.length);
  for (const t of terms) {
    assert.ok(html.includes(`id="${t.id}"`), t.id + ' anchor');
    assert.ok(set.hasDefinedTerm.some((d) => d.url.endsWith('#' + t.id) && d.description === t.definition), t.id + ' DefinedTerm');
  }
  assert.equal((html.match(/<h1[\s>]/g) || []).length, 1);
  assert.match(html, /<link rel="canonical" href="https:\/\/www\.srewprojects\.com\/glossary"/);
  assert.match(read('sitemap-pages.xml'), /\/glossary</);
  assert.match(read('sitemap.html'), /href="\/glossary"/);
  assert.match(read('index.html'), /href="\/glossary"/);
  assert.match(read('stone-crusher-plant.html'), /href="\/glossary#/, 'product page links back to the glossary');
  assert.match(read('blogs/closed-circuit-crushing-vs-open-circuit-crushing-yield-oversize.html'), /href="\/glossary#closed-circuit-crushing"/);
});

test('crusher price calculator: WebApplication + FAQPage, disclaimer, WhatsApp CTA, in sitemaps, no unpublished prices', { skip: !has }, () => {
  const html = read('crusher-price-calculator.html');
  const t = types(html);
  for (const need of ['WebApplication', 'FAQPage', 'BreadcrumbList']) assert.ok(t.includes(need), need);
  assert.equal((html.match(/<h1[\s>]/g) || []).length, 1);
  assert.match(html, /ex-works Hyderabad, GST extra/);
  assert.match(html, /wa\.me\/918790759460/);
  assert.match(read('sitemap-pages.xml'), /\/crusher-price-calculator</);
  assert.match(read('sitemap.html'), /href="\/crusher-price-calculator"/);
  const list = JSON.parse(fs.readFileSync('src/data/price-list.json', 'utf8'));
  for (const q of list.quoteOnly) assert.ok(!new RegExp(q.name + '[^<]{0,40}\\u20B9').test(html), q.name + ' must not show a price');
});

test('RSS feed lists real posts, head links to it, internal posts are noindex and excluded', { skip: !has }, () => {
  const rss = read('rss.xml');
  assert.match(rss, /<rss version="2\.0"/);
  assert.ok((rss.match(/<item>/g) || []).length >= 20);
  assert.match(read('index.html'), /<link rel="alternate" type="application\/rss\+xml"[^>]+href="\/rss\.xml"/);
  for (const id of ['53-day-content-execution-blueprint-publishing-10-articles-daily-this', 'b2b-buyers-research-technical-specs-plant-videos-online-calling']) {
    const html = read(`blogs/${id}.html`);
    assert.match(html, /<meta name="robots" content="noindex, follow"/);
    for (const f of ['rss.xml', 'sitemap-blogs.xml', 'llms.txt', 'sitemap.html', 'blogs.html']) assert.ok(!read(f).includes(id), `${id} listed in ${f}`);
  }
});
