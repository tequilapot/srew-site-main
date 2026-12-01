import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE } from '../lib/site';
import { catSlug } from '../lib/cats';

export const GET: APIRoute = async () => {
  const [products, projects, blogs, industries, pages] = await Promise.all([
    getCollection('products'), getCollection('projects'), getCollection('blogs'), getCollection('industries'), getCollection('pages'),
  ]);
  const today = new Date().toISOString().slice(0, 10);
  const urls: { loc: string; lastmod?: string; pri: string }[] = [
    { loc: '', pri: '1.0' },
    ...['/products', '/projects', '/blogs', '/industries', '/contact', '/videos', '/faq'].map((p) => ({ loc: p, pri: '0.8' })),
    ...products.map((p) => ({ loc: `/${p.id}`, pri: '0.9' })),
    ...projects.filter((p) => !p.data.placeholder).map((p) => ({ loc: `/${p.id}`, pri: '0.7' })),
    ...industries.map((p) => ({ loc: `/${p.id}`, pri: '0.7' })),
    ...pages.map((p) => ({ loc: `/${p.id}`, pri: '0.4' })),
    ...blogs.map((b) => ({ loc: `/blogs/${b.id}`, lastmod: b.data.updated || b.data.published, pri: '0.7' })),
    ...[...new Set(blogs.map((b) => b.data.category))].map((c) => ({ loc: `/blogs/category/${catSlug(c)}`, pri: '0.5' })),
  ];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls
    .map((u) => `  <url><loc>${SITE.url}${u.loc || '/'}</loc><lastmod>${(u.lastmod || today).slice(0, 10)}</lastmod><priority>${u.pri}</priority></url>`)
    .join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
