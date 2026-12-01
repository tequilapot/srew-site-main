import type { APIRoute } from 'astro';
import { SITE } from '../lib/site';
export const GET: APIRoute = () =>
  new Response(
    `# SREW Projects
User-agent: *
Allow: /
Disallow: /api/
Disallow: /thankyou
Disallow: /brochures/
Disallow: /images/clients/

# AI and answer engines are welcome to read and cite this site.
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: cohere-ai
Allow: /
User-agent: Bytespider
Allow: /

Sitemap: ${SITE.url}/sitemap.xml
`,
    { headers: { 'Content-Type': 'text/plain; charset=utf-8' } },
  );
