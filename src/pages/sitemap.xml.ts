// Fresh sitemap generated at build time from every content collection (products, projects, industries,
// policy pages, every blog article, blog hub + category pages and their pagination).
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE } from '../lib/site';
import { catSlug } from '../lib/cats';
import { catList, pages as pageCount, sortedBlogs } from '../lib/blogs';

export const GET: APIRoute = async () => {
  const [products, projects, industries, pages, blogs] = await Promise.all([
    getCollection('products'), getCollection('projects'), getCollection('industries'), getCollection('pages'), sortedBlogs(),
  ]);
  const today = new Date().toISOString().slice(0, 10);
  const latest = (list: typeof blogs) => list.map((b) => b.data.updated || b.data.published || today).sort().at(-1) || today;
  const urls: { loc: string; lastmod?: string; pri: string }[] = [
    { loc: '', pri: '1.0' },
    ...['/products', '/projects', '/industries', '/contact', '/videos', '/faq'].map((p) => ({ loc: p, pri: '0.8' })),
    { loc: '/blogs', lastmod: latest(blogs), pri: '0.8' },
    ...Array.from({ length: pageCount(blogs.length) - 1 }, (_, i) => ({ loc: `/blogs/page/${i + 2}`, lastmod: latest(blogs), pri: '0.3' })),
    ...products.map((p) => ({ loc: `/${p.id}`, pri: '0.9' })),
    ...projects.map((p) => ({ loc: `/${p.id}`, pri: '0.7' })),
    ...industries.map((p) => ({ loc: `/${p.id}`, pri: '0.7' })),
    ...pages.map((p) => ({ loc: `/${p.id}`, pri: '0.4' })),
    ...blogs.map((b) => ({ loc: `/blogs/${b.id}`, lastmod: b.data.updated || b.data.published, pri: '0.7' })),
    ...catList(blogs).flatMap((c) => {
      const items = blogs.filter((b) => b.data.category === c.name);
      const base = `/blogs/category/${catSlug(c.name)}`;
      return [{ loc: base, lastmod: latest(items), pri: '0.5' }, ...Array.from({ length: pageCount(c.count) - 1 }, (_, i) => ({ loc: `${base}/page/${i + 2}`, lastmod: latest(items), pri: '0.3' }))];
    }),
  ];
  const esc = (s: string) => s.replace(/&/g, '&amp;');
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls
    .map((u) => `  <url><loc>${esc(SITE.url + (u.loc || '/'))}</loc><lastmod>${(u.lastmod || today).slice(0, 10)}</lastmod><priority>${u.pri}</priority></url>`)
    .join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
