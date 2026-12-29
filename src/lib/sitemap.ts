// Shared helpers for the split XML sitemaps. lastmod comes from frontmatter dates (blogs) or the last
// commit date recorded in src/data/lastmod.json (run node scripts/seo/lastmod.mjs); unknown dates are omitted.
import { getCollection } from 'astro:content';
import { SITE } from './site';
import { catSlug } from './cats';
import { catList, sortedBlogs } from './blogs';
import lastmod from '../data/lastmod.json';
import localPages from '../data/local-pages.json';
import africa from '../data/africa-pages.json';

export type SmUrl = { loc: string; lastmod?: string };
const lm = lastmod as Record<string, string>;
const maxDate = (xs: (string | undefined)[]) => xs.filter(Boolean).sort().at(-1);
const blogDate = (b: { id: string; data: { updated?: string; published?: string } }) => maxDate([b.data.updated, b.data.published]);

export async function sitemapSets(): Promise<Record<string, SmUrl[]>> {
  const [products, projects, industries, pages, blogs] = await Promise.all([
    getCollection('products'), getCollection('projects'), getCollection('industries'), getCollection('pages'), sortedBlogs(),
  ]);
  const coll = (c: string, list: { id: string }[]) => list.map((e) => ({ loc: `/${e.id}`, lastmod: lm[`${c}/${e.id}`] }));
  const productUrls = coll('products', products);
  const projectUrls = coll('projects', projects.filter((p) => !p.data.placeholder));
  const blogUrls = blogs.map((b) => ({ loc: `/blogs/${b.id}`, lastmod: blogDate(b) }));
  const latest = (u: SmUrl[]) => maxDate(u.map((x) => x.lastmod));
  const pageUrls: SmUrl[] = [
    { loc: '/', lastmod: maxDate([lm['page/index'], latest(productUrls)]) },
    { loc: '/products', lastmod: maxDate([lm['page/products'], latest(productUrls)]) },
    { loc: '/projects', lastmod: maxDate([lm['page/projects'], latest(projectUrls)]) },
    { loc: '/industries', lastmod: maxDate([lm['page/industries'], ...industries.map((i) => lm[`industries/${i.id}`])]) },
    { loc: '/contact', lastmod: lm['page/contact'] },
    { loc: '/videos', lastmod: lm['page/videos'] },
    { loc: '/faq', lastmod: lm['page/faq'] },
    { loc: '/glossary', lastmod: lm['page/glossary'] },
    { loc: '/crusher-price-calculator', lastmod: lm['page/crusher-price-calculator'] },
    { loc: '/sitemap', lastmod: lm['page/index'] },
    ...localPages.map((p) => ({ loc: `/${p.slug}`, lastmod: maxDate([lm[`page/${p.slug}`], lm['page/local']]) })),
    ...[africa.hub, ...africa.countries].map((p) => ({ loc: `/${p.slug}`, lastmod: maxDate([lm[`page/${p.slug}`], lm['page/africa']]) })),
    ...coll('industries', industries),
    ...coll('pages', pages),
    { loc: '/blogs', lastmod: latest(blogUrls) },
    ...catList(blogs).map((c) => ({ loc: `/blogs/category/${catSlug(c.name)}`, lastmod: maxDate(blogs.filter((b) => b.data.category === c.name).map(blogDate)) })),
  ];
  return { pages: pageUrls, products: productUrls, projects: projectUrls, blogs: blogUrls };
}

const esc = (s: string) => s.replace(/&/g, '&amp;');
export const xml = (body: string) => new Response(`<?xml version="1.0" encoding="UTF-8"?>\n${body}`, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
export const urlset = (urls: SmUrl[]) =>
  xml(`<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls
    .map((u) => `  <url><loc>${esc(SITE.url + u.loc)}</loc>${u.lastmod ? `<lastmod>${u.lastmod.slice(0, 10)}</lastmod>` : ''}</url>`)
    .join('\n')}\n</urlset>\n`);
export const SITEMAP_NAMES = ['pages', 'products', 'projects', 'blogs'] as const;
