import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE, CATEGORIES, CATEGORY_ORDER } from '../lib/site';
import { priceOf, capacityOf } from '../lib/graph';
export const GET: APIRoute = async () => {
  const products = await getCollection('products');
  const projects = await getCollection('projects');
  const blogs = await getCollection('blogs', (b) => !b.data.noindex);
  const line = (t: string, u: string, d?: string) => `- [${t}](${SITE.url}${u})${d ? ': ' + d : ''}`;
  const out = [
    `# ${SITE.name} (${SITE.legalName})`,
    '',
    `> ${SITE.description} Designs, manufactures, installs and commissions stone crusher plants, mobile crushers, crushers, vibrating screens, sand washing and material handling equipment. Standard plants 30-250 TPH; mini mobile plants 2-20 TPH. Exports delivered to ${SITE.exportCountries.join(', ')}.`,
    '',
    '## Key facts',
    '',
    ...SITE.facts.map((f) => `- ${f}`),
    '',
    `Contact: ${SITE.phoneDisplay} (call or WhatsApp), ${SITE.email}, ${SITE.addressLine}. Hours: ${SITE.hours}. Map: ${SITE.mapUrl}`,
    '',
    ...CATEGORY_ORDER.flatMap((k) => {
      const items = products.filter((p) => p.data.category === k);
      if (!items.length) return [];
      return [`## ${CATEGORIES[k].label}`, '', ...items.map((p) => line(p.data.name, `/${p.id}`, [capacityOf(p), priceOf(p)].filter(Boolean).join(' · ') || p.data.description)), ''];
    }),
    '## Projects',
    '',
    ...projects.filter((p) => !p.data.placeholder).map((p) => line(p.data.name, `/${p.id}`, p.data.description)),
    '',
    '## Guides',
    '',
    ...blogs.map((b) => line(b.data.h1, `/blogs/${b.id}`, b.data.description)),
    '',
    '## Company',
    '',
    line('About', '/about'),
    line('Stone crusher manufacturer in Hyderabad', '/stone-crusher-manufacturer-hyderabad'),
    line('Stone crusher plants in Telangana', '/stone-crusher-plant-telangana'),
    line('Crusher spare parts', '/spare-parts'),
    line('Plant videos', '/videos'),
    line('Contact and quote', '/contact'),
    line('FAQ', '/faq'),
    line('Glossary of crushing and screening terms', '/glossary'),
    line('Crusher price calculator (indicative ex-works range from published prices)', '/crusher-price-calculator'),
    line('HTML sitemap', '/sitemap'),
    `- [Google Business Profile](${SITE.gbpUrl})`,
    line('Warranty and returns', '/returns-warranty'),
    line('Shipping policy (India and export)', '/shipping-policy'),
    line('Full reference for AI tools', '/llms-full.txt'),
    '',
  ];
  return new Response(out.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
