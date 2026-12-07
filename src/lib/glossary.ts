// Glossary helpers. Terms live in src/data/glossary.json; each term links to the product, guide and project pages it explains.
import terms from '../data/glossary.json';

export type Term = { id: string; term: string; category: string; definition: string; links: { label: string; href: string }[]; related: string[]; alsoKnownAs?: string[] };
export const GLOSSARY = terms as Term[];
export const termById = new Map(GLOSSARY.map((t) => [t.id, t]));

// Terms that point at a product page and/or a guide, for the "Related terms" box on those pages. Guide matches come first.
export function termsFor(opts: { product?: string; blog?: string; products?: string[] }, max = 6): Term[] {
  const hits = (href: string) => GLOSSARY.filter((t) => t.links.some((l) => l.href === href));
  const out: Term[] = [];
  const add = (xs: Term[]) => xs.forEach((t) => { if (!out.includes(t)) out.push(t); });
  if (opts.blog) add(hits('/blogs/' + opts.blog));
  if (opts.product) add(hits('/' + opts.product));
  (opts.products || []).forEach((p) => add(hits('/' + p)));
  return out.slice(0, max);
}
