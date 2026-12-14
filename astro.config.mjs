// Static site: `npm run build` writes plain HTML to dist/, which Cloudflare serves as assets.
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://home-space.app',
  output: 'static',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
