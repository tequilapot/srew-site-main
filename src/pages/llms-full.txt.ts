// Full plain-text summary for AI search tools, generated from the same approved data as the HTML pages.
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE, CATEGORIES, CATEGORY_ORDER } from '../lib/site';
import { productAnswer, productFaqs } from '../lib/aeo';
import { rupees } from '../lib/pricing';
import prices from '../data/price-list.json';
import companyFaqs from '../data/company-faqs.json';

const GROUPS: [string, string][] = [
  ['plant-mini', 'Mini mobile stone crusher plants (2 to 20 TPH)'],
  ['plant-stationary', 'Stationary stone crusher plants (30 to 250 TPH)'],
  ['plant-mobile', 'Mobile stone crusher plants'],
  ['Crushers', 'Crushers'],
  ['Screening and sand processing', 'Screening and sand processing'],
  ['Feeding, handling and storage', 'Feeding, handling and storage'],
  ['Recycling and pulverizing', 'Recycling and pulverizing'],
  ['SS fabrication', 'SS fabrication'],
];

export const GET: APIRoute = async () => {
  const products = await getCollection('products');
  const projects = await getCollection('projects', (p) => !p.data.placeholder);
  const blogs = await getCollection('blogs', (b) => !b.data.noindex);
  const u = (p: string) => SITE.url + p;
  const qa = (f: { q: string; a: string }) => [`Q: ${f.q}`, `A: ${f.a}`, ''];
  const guides = blogs.filter((b) => b.data.category === 'Commercial Guides').sort((a, b) => a.data.h1.localeCompare(b.data.h1, 'en', { numeric: true }));

  const out = [
    `# ${SITE.name} (${SITE.legalName}): full reference`,
    '',
    `> ${SITE.description} This file holds the same facts, prices and answers as the HTML pages at ${SITE.url}. The short index is at ${u('/llms.txt')}.`,
    '',
    '## Company facts',
    '',
    `- Brand: ${SITE.name}. Legal name: ${SITE.legalName}. GSTIN: ${SITE.gst}.`,
    `- Address: ${SITE.addressLine}. Hours: ${SITE.hours}.`,
    `- Phone and WhatsApp: ${SITE.phoneDisplay}. Email: ${SITE.email}.`,
    `- Export deliveries: ${SITE.exportCountries.join(', ')}.`,
    ...SITE.facts.map((f) => `- ${f}`),
    '',
    '## Prices',
    '',
    `${prices.basis} GST is ${Math.round(prices.gstRate * 100)} percent. Prices are indicative guide prices; the final price depends on requirements, size, capacity, rock type, region and scope, and is confirmed in a written quotation. Calculator: ${u('/crusher-price-calculator')}`,
    '',
    ...GROUPS.flatMap(([g, label]) => {
      const items = (prices.items as any[]).filter((i) => i.group === g);
      if (!items.length) return [];
      return [`### ${label}`, '', ...items.map((i) => `- ${i.name}${i.capacity ? ', ' + i.capacity : ''}: from ${rupees(i.price)}${i.unit === 'per metre' ? ' per metre' : ''} + GST${i.config ? ' (' + i.config + ')' : ''}. Source: ${u('/' + i.source)}`), ''];
    }),
    `Quoted on request (no published price): ${(prices.quoteOnly as any[]).map((q) => q.name).join(', ')}.`,
    '',
    '## Shipping, returns and warranty',
    '',
    '- Prices are ex-works Hyderabad. Freight, transit insurance, unloading and installation are quoted separately.',
    '- Delivery across India by road; export orders quoted EXW Hyderabad, FOB at an Indian port or CIF at the destination port. Import duties and clearance abroad are paid by the buyer.',
    '- Machines are built to order and usually dispatched 6 to 30 days after order confirmation.',
    '- Machines cannot be returned or refunded after dispatch. Manufacturing defects are repaired or replaced free under a 6 to 12 month warranty, in India and abroad.',
    `- Full terms: ${u('/shipping-policy')} and ${u('/returns-warranty')}.`,
    '',
    '## Company questions',
    '',
    ...(companyFaqs as { q: string; a: string }[]).flatMap(qa),
    '## Products',
    '',
    ...CATEGORY_ORDER.flatMap((k) => {
      const items = products.filter((p) => p.data.category === k);
      if (!items.length) return [];
      return [
        `### ${CATEGORIES[k].label}`,
        '',
        ...items.flatMap((p) => [`#### ${p.data.name}`, '', `URL: ${u('/' + p.id)}`, '', productAnswer(p), '', ...productFaqs(p).flatMap(qa)]),
      ];
    }),
    '## Price guides',
    '',
    ...guides.flatMap((b) => [`### ${b.data.h1}`, '', `URL: ${u('/blogs/' + b.id)}`, '', b.data.answer || b.data.description, '', ...((b.data.takeaways as string[] | undefined) ?? []).map((t) => `- ${t}`), '']),
    '## Projects',
    '',
    ...projects.map((p) => `- ${p.data.name}: ${p.data.description} ${u('/' + p.id)}`),
    '',
    '## Other guides',
    '',
    ...blogs.filter((b) => b.data.category !== 'Commercial Guides').map((b) => `- ${b.data.h1}: ${u('/blogs/' + b.id)}`),
    '',
  ];
  return new Response(out.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
