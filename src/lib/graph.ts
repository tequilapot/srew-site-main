// Content graph: computes cross-links between products, projects, blogs and industries.
// Score = explicit links (frontmatter / legacy in-body links) + shared topic tags.
import { getCollection, type CollectionEntry } from 'astro:content';

export type Product = CollectionEntry<'products'>;
export type Project = CollectionEntry<'projects'>;
export type Blog = CollectionEntry<'blogs'>;
export type Industry = CollectionEntry<'industries'>;

let cache: Awaited<ReturnType<typeof load>> | null = null;

async function load() {
  const [products, projects, blogs, industries, pages] = await Promise.all([
    getCollection('products'),
    getCollection('projects'),
    getCollection('blogs', (b) => !b.data.noindex),
    getCollection('industries'),
    getCollection('pages'),
  ]);
  return { products, projects, blogs, industries, pages };
}
export async function all() {
  if (!cache) cache = await load();
  return cache;
}

export const productUrl = (id: string) => `/${id}`;
export const projectUrl = (id: string) => `/${id}`;
export const blogUrl = (id: string) => `/blogs/${id}`;
export const industryUrl = (id: string) => `/${id}`;

const overlap = (a: string[] = [], b: string[] = []) => a.filter((t) => b.includes(t)).length;

function rank<T extends { id: string; data: any }>(
  items: T[],
  score: (x: T) => number,
  n: number,
  min = 1,
): T[] {
  return items
    .map((x) => ({ x, s: score(x) }))
    .filter((r) => r.s >= min)
    .sort((a, b) => b.s - a.s || a.x.id.localeCompare(b.x.id))
    .slice(0, n)
    .map((r) => r.x);
}

const links = (e: { data: any }) => [
  ...(e.data.legacyLinks ?? []),
  ...(e.data.related ?? []),
  ...(e.data.relatedProducts ?? []),
  ...(e.data.relatedProjects ?? []),
];
const linksTo = (from: { data: any }, id: string, prefix = '') => links(from).includes(prefix + id) || links(from).includes(id);

// Weight primary-topic tags (first tag) higher.
function tagScore(a: string[] = [], b: string[] = []) {
  let s = overlap(a, b);
  if (a[0] && b.includes(a[0])) s += 1;
  if (b[0] && a.includes(b[0])) s += 1;
  return s;
}

export async function relatedForProduct(p: Product) {
  const { products, projects, blogs } = await all();
  const relProducts = rank(
    products.filter((x) => x.id !== p.id),
    (x) => (p.data.related.includes(x.id) ? 6 : 0) + tagScore(p.data.tags, x.data.tags) + (x.data.category === p.data.category ? 1 : 0),
    4,
    2,
  );
  const relProjects = rank(
    projects,
    (x) => (linksTo(x, p.id) ? 6 : 0) + tagScore(p.data.tags, x.data.tags) - (x.data.placeholder ? 2 : 0),
    3,
    2,
  );
  const relBlogs = rank(
    blogs,
    (x) => (linksTo(x, p.id) ? 6 : 0) + (x.data.relatedProducts?.[0] === p.id ? 3 : 0) + (x.data.category === 'Commercial Guides' && x.data.relatedProducts?.includes(p.id) ? 4 : 0) + tagScore(p.data.tags, x.data.tags) + (x.data.isNew ? 0.5 : 0),
    6,
    2,
  );
  return { relProducts, relProjects, relBlogs };
}

export async function relatedForProject(pr: Project) {
  const { products, projects, blogs } = await all();
  const used = rank(
    products,
    (x) => (linksTo(pr, x.id) ? 6 : 0) + tagScore(pr.data.tags, x.data.tags),
    6,
    2,
  );
  const relBlogs = rank(blogs, (x) => (linksTo(x, pr.id) ? 6 : 0) + tagScore(pr.data.tags, x.data.tags), 3, 2);
  const relProjects = rank(
    projects.filter((x) => x.id !== pr.id && !x.data.placeholder),
    (x) => (linksTo(pr, x.id) ? 4 : 0) + tagScore(pr.data.tags, x.data.tags) + (x.data.industry === pr.data.industry ? 1 : 0),
    3,
    1,
  );
  return { used, relBlogs, relProjects };
}

export async function relatedForBlog(b: Blog) {
  const { products, projects, blogs } = await all();
  const relProducts = rank(
    products,
    (x) => (b.data.relatedProducts.includes(x.id) ? 10 : 0) + (linksTo(b, x.id) ? 4 : 0) + tagScore(b.data.tags, x.data.tags),
    4,
    2,
  );
  const relProjects = rank(
    projects.filter((x) => !x.data.placeholder),
    (x) => (b.data.relatedProjects.includes(x.id) ? 10 : 0) + (linksTo(b, x.id) ? 4 : 0) + tagScore(b.data.tags, x.data.tags),
    3,
    2,
  );
  const relBlogs = rank(
    blogs.filter((x) => x.id !== b.id),
    (x) => tagScore(b.data.tags, x.data.tags) + (x.data.category === b.data.category ? 1 : 0),
    3,
    1,
  );
  return { relProducts, relProjects, relBlogs };
}

export async function relatedForIndustry(i: Industry) {
  const { products, projects, blogs } = await all();
  return {
    relProducts: rank(products, (x) => tagScore(i.data.tags, x.data.tags), 8, 2),
    relProjects: rank(projects.filter((x) => !x.data.placeholder), (x) => (x.data.industry === i.data.key ? 3 : 0) + overlap(i.data.tags, x.data.tags), 4, 2),
    relBlogs: rank(blogs, (x) => overlap(i.data.tags, x.data.tags), 4, 1),
  };
}

// Key spec helpers
export const spec = (p: Product, re: RegExp) => p.data.keySpecs.find((k) => re.test(k.label))?.value;
export const priceOf = (p: Product) => spec(p, /price/i);
export const capacityOf = (p: Product) => spec(p, /capacity/i);

export function stripTags(s: string) {
  return s.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
}
