import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const image = z.object({ src: z.string(), alt: z.string().default(''), srcset: z.string().optional().default('') });
const faq = z.object({ q: z.string(), a: z.string() });
const video = z.object({ id: z.string(), title: z.string().default(''), desc: z.string().optional().default(''), duration: z.string().optional().default(''), uploadDate: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional() });
const download = z.object({ name: z.string(), href: z.string(), meta: z.string().optional().default('PDF') });

const shared = {
  title: z.string(),
  description: z.string().default(''),
  h1: z.string(),
  lead: z.string().optional().default(''),
  hero: image.optional(),
  ogImage: z.string().optional(),
  faqs: z.array(faq).optional().default([]),
  videos: z.array(video).optional().default([]),
  downloads: z.array(download).optional().default([]),
  gallery: z.array(image).optional().default([]),
  legacyLinks: z.array(z.string()).optional().default([]),
  tags: z.array(z.string()).optional().default([]),
  // Show a YouTube Short as the hero media: true uses the site default (src/data/hero-video.json),
  // an object gives this page its own Short (poster = path prefix of -400/-720 .avif/.webp/.jpg files).
  heroVideo: z.union([z.boolean(), z.object({ id: z.string(), title: z.string(), desc: z.string(), poster: z.string(), url: z.string(), uploadDate: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional() })]).optional().default(false),
};

const products = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/products' }),
  schema: z.object({
    ...shared,
    name: z.string(),
    category: z.enum(['crushers', 'screens', 'sand', 'material-handling', 'plants', 'recycling', 'automation', 'fabrication']),
    crumbCategory: z.string().optional(),
    bullets: z.array(z.string()).optional().default([]),
    keySpecs: z.array(z.object({ label: z.string(), value: z.string() })).optional().default([]),
    bestFor: z.array(z.string()).optional().default([]),
    materials: z.array(z.string()).optional().default([]),
    related: z.array(z.string()).optional().default([]),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/projects' }),
  schema: z.object({
    ...shared,
    name: z.string(),
    industry: z.string(),
    capacity: z.string().optional(),
    location: z.string().optional(),
    deliveryYear: z.number().int().min(1900).max(2100).optional(),
    placeholder: z.boolean().optional().default(false),
  }),
});

const blogs = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/blogs' }),
  schema: z.object({
    ...shared,
    category: z.string().default('Guides'),
    published: z.string().optional(),
    updated: z.string().optional(),
    author: z.string().optional().default('SREW Projects Engineering Team'),
    keyword: z.string().optional(),
    answer: z.string().optional(),
    relatedProducts: z.array(z.string()).optional().default([]),
    relatedProjects: z.array(z.string()).optional().default([]),
    isNew: z.boolean().optional().default(false),
    // Internal posts: still built (direct URL works) but noindex and left out of sitemaps, listings, feeds and llms.txt.
    noindex: z.boolean().optional().default(false),
    takeaways: z.array(z.string()).optional().default([]),
    secondaryKeywords: z.array(z.string()).optional().default([]),
    fit: z.enum(['core', 'partial', 'outside']).optional(),
    scopeNote: z.string().optional(),
    topicNo: z.number().optional(),
    family: z.string().optional(),
  }),
});

const industries = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/industries' }),
  schema: z.object({ ...shared, name: z.string(), key: z.string() }),
});

const pages = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/pages' }),
  schema: z.object({ ...shared }),
});

export const collections = { products, projects, blogs, industries, pages };
