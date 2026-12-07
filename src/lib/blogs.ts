import { getCollection } from 'astro:content';
import type { Blog } from './graph';
export const PER_PAGE = 24;
const byDate = (a: Blog, b: Blog) =>
  (b.data.published || '').localeCompare(a.data.published || '') || (b.data.topicNo ?? 0) - (a.data.topicNo ?? 0) || a.id.localeCompare(b.id);
export async function sortedBlogs() {
  return (await getCollection('blogs', (b) => !b.data.noindex)).sort(byDate);
}
export function pages(n: number) {
  return Math.max(1, Math.ceil(n / PER_PAGE));
}
const ORDER = ['Buyer Guides', 'Costs & ROI', 'Engineering Deep-Dives', 'Maintenance & Wear Parts', 'Industry Applications', 'Comparisons', 'Regional Guides', 'Case Studies & Worked Examples', 'Site, Safety & Compliance', 'Future Tech & Sustainability'];
export function catList(blogs: Blog[]) {
  const names = [...new Set(blogs.map((b) => b.data.category))];
  names.sort((a, b) => ((ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99)) || a.localeCompare(b));
  return names.map((name) => ({ name, count: blogs.filter((b) => b.data.category === name).length }));
}
