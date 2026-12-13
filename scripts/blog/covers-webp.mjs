// Convert the SVG covers from covers.py into WebP files under public/images/blog/covers.
import { readdirSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const src = join(root, '.covers-svg');
const out = join(root, 'public/images/blog/covers');
mkdirSync(out, { recursive: true });
const only = process.argv.slice(2);
let n = 0;
for (const f of readdirSync(src).filter((f) => f.endsWith('.svg'))) {
  const slug = f.slice(0, -4);
  if (only.length && !only.includes(slug)) continue;
  await sharp(join(src, f), { density: 72 }).webp({ quality: 82 }).toFile(join(out, slug + '.webp'));
  n++;
}
console.log(n, 'webp covers written');
