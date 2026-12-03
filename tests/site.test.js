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

test('every product page has Product, FAQPage and BreadcrumbList JSON-LD and one h1', { skip: !has }, () => {
  const ids = fs.readdirSync('src/content/products').map((f) => f.replace(/\.md$/, ''));
  assert.ok(ids.length >= 30);
  for (const id of ids) {
    const html = read(`${id}.html`);
    const t = types(html);
    for (const need of ['Product', 'FAQPage', 'BreadcrumbList', 'Organization']) assert.ok(t.includes(need), `${id} missing ${need}`);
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

test('sitemap lists products and blogs, robots points to sitemap', { skip: !has }, () => {
  const sm = read('sitemap.xml');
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
  const sm = read('sitemap.xml');
  for (const f of fs.readdirSync('src/content/blogs')) assert.ok(sm.includes(`/blogs/${f.replace(/\.md$/, '')}<`), `${f} not in sitemap`);
  if (n > 24) assert.ok(fs.existsSync('dist/blogs/page/2.html'), 'page 2 exists');
});

test('C&D and glass buyer pages have project proof and product-specific quote entry points', { skip: !has }, () => {
  const cd = read('cd-recycling-plant.html');
  const glass = read('glass-crusher-machine.html');
  const other = read('stone-crusher-plant.html');
  for (const html of [cd, glass]) {
    assert.match(html, /href="#quote"/);
    assert.match(html, /id="quote"/);
    assert.match(html, /<select name="requirement"/);
    assert.match(html, /data-lead="quote"/);
    assert.match(html, /name="location"/);
  }
  assert.match(cd, /href="\/project-hyderabad-recycling"/);
  assert.match(cd, /href="\/project-100-tph-cd-recycling"/);
  assert.match(cd, /Dry crushing and screening/);
  assert.match(glass, /href="\/project-glass-pulverizer"/);
  assert.match(glass, /200–500 kg\/hr/);
  assert.match(glass, /Complete line with screening and washing/);
  assert.doesNotMatch(other, /<select name="requirement"/);
  assert.match(other, /href="\/contact\?product=Stone%20Crusher%20Plant"/);
});
