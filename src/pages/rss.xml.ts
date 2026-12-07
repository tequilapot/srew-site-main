// RSS 2.0 feed of the latest Insights guides, generated from the blog collection at build time (no extra dependency).
import type { APIRoute } from 'astro';
import { sortedBlogs } from '../lib/blogs';
import { SITE } from '../lib/site';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const FEED_LIMIT = 50;

export const GET: APIRoute = async () => {
  const posts = (await sortedBlogs()).filter((b) => b.data.published).slice(0, FEED_LIMIT);
  const last = posts[0]?.data.updated || posts[0]?.data.published;
  const items = posts.map((b) => {
    const url = `${SITE.url}/blogs/${b.id}`;
    const when = new Date(b.data.updated || b.data.published!);
    return `<item><title>${esc(b.data.h1)}</title><link>${url}</link><guid isPermaLink="true">${url}</guid><pubDate>${new Date(b.data.published!).toUTCString()}</pubDate><category>${esc(b.data.category)}</category><description>${esc(b.data.description)}</description></item>`;
  });
  const body = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>SREW Projects: Crusher, M-Sand and Plant Guides</title><link>${SITE.url}/blogs</link><description>Engineering guides from SREW Projects, Hyderabad: crusher plant costs, M-sand, sand washing and equipment selection.</description><language>en-IN</language><atom:link href="${SITE.url}/rss.xml" rel="self" type="application/rss+xml"/>${last ? `<lastBuildDate>${new Date(last).toUTCString()}</lastBuildDate>` : ''}
${items.join('\n')}
</channel></rss>
`;
  return new Response(body, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
};
