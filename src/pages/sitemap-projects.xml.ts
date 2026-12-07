import type { APIRoute } from 'astro';
import { sitemapSets, urlset } from '../lib/sitemap';
export const GET: APIRoute = async () => urlset((await sitemapSets()).projects);
