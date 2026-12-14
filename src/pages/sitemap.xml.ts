// sitemap.xml. Update a page's lastmod when its content changes; News follows its newest day.
import type { APIRoute } from 'astro';
import { newsDays } from '../data/news';
import { SITE_URL } from '../data/site';

const PAGES: [path: string, lastmod: string][] = [
  ['/', '2026-11-28'],
  ['/docs/', '2026-11-28'],
  ['/docs/installer/', '2026-11-28'],
  ['/docs/nginx/', '2026-11-28'],
  ['/docs/host-folders/', '2026-11-15'],
  ['/docs/keycloak/', '2026-11-28'],
  ['/docs/oidc/', '2026-11-28'],
  ['/docs/configuration/', '2026-11-28'],
];

export const GET: APIRoute = async () => {
  const [latest] = await newsDays();
  const pages = [...PAGES];
  if (latest) pages.splice(1, 0, ['/news/', latest.id]);
  const urls = pages.map(([path, lastmod]) => `  <url>
    <loc>${SITE_URL}${path}</loc>
    <lastmod>${lastmod}</lastmod>
  </url>`).join('\n');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls}
</urlset>
`, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
