// @ts-check
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://www.srewprojects.com',
  output: 'static',
  // Keep the local preview toolbar clear of the fixed mobile contact bar.
  devToolbar: { enabled: false },
  trailingSlash: 'never',
  build: {
    // dist/jaw-crusher-manufacturer.html -> served at /jaw-crusher-manufacturer (vercel.json cleanUrls)
    format: 'file',
    inlineStylesheets: 'always',
  },
  compressHTML: true,
  prefetch: { prefetchAll: false, defaultStrategy: 'hover' },
});
