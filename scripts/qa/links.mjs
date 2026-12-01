// Checks every internal link/src in dist resolves, and every legacy URL still exists or redirects.
import fs from 'node:fs';
import path from 'node:path';
const dist = 'dist';
const vercel = JSON.parse(fs.readFileSync('vercel.json', 'utf8'));
const redirects = (vercel.redirects || []).map((r) => r.source);
const files = [];
(function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : files.push(p); } })(dist);
const exists = (u) => {
  u = decodeURI(u.split('#')[0].split('?')[0]);
  if (u === '/' || u === '') return true;
  const p = path.join(dist, u);
  if (fs.existsSync(p) && fs.statSync(p).isFile()) return true;
  if (fs.existsSync(p + '.html')) return true;
  if (u.startsWith('/api/')) return fs.existsSync('.' + u.replace(/$/, '.js')) || fs.existsSync('.' + u + '.js');
  return redirects.some((s) => s === u || (s.includes(':') && new RegExp('^' + s.replace(/:[a-z]+\*?/g, '[^/]+') + '$').test(u)));
};
const bad = new Map();
for (const f of files.filter((f) => f.endsWith('.html'))) {
  const html = fs.readFileSync(f, 'utf8');
  for (const m of html.matchAll(/(?:href|src)="(\/[^"]*)"/g)) {
    const u = m[1].replace(/&amp;/g, '&').replace(/&#38;/g, '&');
    if (u.startsWith('//')) continue;
    if (!exists(u)) bad.set(u, (bad.get(u) || new Set()).add(f.replace('dist/', '')));
  }
  for (const m of html.matchAll(/srcset="([^"]*)"/g)) for (const part of m[1].split(',')) { const u = part.trim().split(/\s+/)[0]; if (u.startsWith('/') && !exists(u)) bad.set(u, (bad.get(u) || new Set()).add(f.replace('dist/', ''))); }
}
console.log('broken internal refs:', bad.size);
for (const [u, s] of bad) console.log(' ', u, '<-', [...s].slice(0, 3).join(', '), s.size > 3 ? `(+${s.size - 3})` : '');
// legacy URL coverage
const legacy = [];
for (const f of fs.readdirSync('legacy')) if (f.endsWith('.html')) legacy.push('/' + f.replace(/\.html$/, '').replace(/^index$/, ''));
if (fs.existsSync('legacy/blogs')) for (const f of fs.readdirSync('legacy/blogs')) if (f.endsWith('.html')) legacy.push('/blogs/' + f.replace(/\.html$/, ''));
const oldSitemap = fs.existsSync('legacy/public/sitemap.xml') ? fs.readFileSync('legacy/public/sitemap.xml', 'utf8') : '';
for (const m of oldSitemap.matchAll(/<loc>https?:\/\/[^/]+([^<]*)<\/loc>/g)) legacy.push(m[1].replace(/\/$/, '').replace(/\.html$/, ''));
const missing = [...new Set(legacy)].filter((u) => !exists(u || '/'));
console.log('legacy URLs checked:', new Set(legacy).size, 'missing:', missing.length, missing.join(' '));
