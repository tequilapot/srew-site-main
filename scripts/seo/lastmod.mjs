// Writes src/data/lastmod.json: the last git commit date of each content entry and page template.
// Run before committing content changes: node scripts/seo/lastmod.mjs
// Vercel builds from a shallow clone, so the sitemap reads this committed file instead of git.
import { execSync } from 'node:child_process';
import { readdirSync, writeFileSync } from 'node:fs';

const out = {};
const date = (p) => execSync(`git log -1 --format=%cs -- "${p}"`, { encoding: 'utf8' }).trim();
for (const c of ['products', 'projects', 'industries', 'pages', 'blogs']) {
  for (const f of readdirSync(`src/content/${c}`)) {
    if (!f.endsWith('.md')) continue;
    const d = date(`src/content/${c}/${f}`);
    if (d) out[`${c}/${f.slice(0, -3)}`] = d;
  }
}
for (const f of readdirSync('src/pages')) {
  if (!f.endsWith('.astro') || f.startsWith('[')) continue;
  const d = date(`src/pages/${f}`);
  if (d) out[`page/${f.slice(0, -6)}`] = d;
}
const local = date('src/data/local-pages.json');
if (local) out['page/local'] = local;
const africa = [date('src/data/africa-pages.json'), date('src/views/AfricaView.astro')].filter(Boolean).sort().at(-1);
if (africa) out['page/africa'] = africa;
writeFileSync('src/data/lastmod.json', JSON.stringify(out, null, 1) + '\n');
console.log(Object.keys(out).length, 'dates written');
