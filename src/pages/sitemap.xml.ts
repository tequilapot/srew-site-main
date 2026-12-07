// Sitemap index: one child sitemap each for pages, products, projects and blog articles.
import type { APIRoute } from 'astro';
import { SITE } from '../lib/site';
import { sitemapSets, xml, SITEMAP_NAMES } from '../lib/sitemap';

export const GET: APIRoute = async () => {
  const sets = await sitemapSets();
  const items = SITEMAP_NAMES.map((n) => {
    const last = sets[n].map((u) => u.lastmod).filter(Boolean).sort().at(-1);
    return `  <sitemap><loc>${SITE.url}/sitemap-${n}.xml</loc>${last ? `<lastmod>${last}</lastmod>` : ''}</sitemap>`;
  });
  return xml(`<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${items.join('\n')}\n</sitemapindex>\n`);
};
