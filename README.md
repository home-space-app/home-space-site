# Home Space Site

Product site for Home Space.

The site describes **Home Space v0.15.1**. [UPDATES.md](UPDATES.md) records the version the site
was last brought in line with and what each update added.

## Designs

The designs live in Penpot, the single source of truth, and are not kept in this repository.

- The site itself: the Penpot file **Web Site** ([open](https://design.penpot.app/?screen=workspace&team-id=d3aee43a-8d21-8092-8008-e8ca87f0cb91&project-id=124ca123-b2be-80ce-8008-e8cc36166a1c&file-id=d3aee43a-8d21-8092-8008-e94f65479b3a&page-id=d3aee43a-8d21-8092-8008-e94f65479b3b)).
- The app designs shown on the site (desktop, web, Android and iOS): the Penpot file **Home Space Client**, one page per platform. The colour tokens in `public/styles.css` mirror its token set `core` plus `mode/light` and `mode/dark`.

Home Space Client pages:

- [Desktop](https://design.penpot.app/?screen=workspace&team-id=d3aee43a-8d21-8092-8008-e8ca87f0cb91&project-id=124ca123-b2be-80ce-8008-e8cc36166a1c&file-id=124ca123-b2be-80ce-8008-e8e7873acf90&page-id=124ca123-b2be-80ce-8008-e8e7873acf91)
- [Web](https://design.penpot.app/?screen=workspace&team-id=d3aee43a-8d21-8092-8008-e8ca87f0cb91&project-id=124ca123-b2be-80ce-8008-e8cc36166a1c&file-id=124ca123-b2be-80ce-8008-e8e7873acf90&page-id=a1e49826-f19a-8041-8008-e92a55d71661)
- [Android](https://design.penpot.app/?screen=workspace&team-id=d3aee43a-8d21-8092-8008-e8ca87f0cb91&project-id=124ca123-b2be-80ce-8008-e8cc36166a1c&file-id=124ca123-b2be-80ce-8008-e8e7873acf90&page-id=a1e49826-f19a-8041-8008-e92a486bc5c1)
- [iOS](https://design.penpot.app/?screen=workspace&team-id=d3aee43a-8d21-8092-8008-e8ca87f0cb91&project-id=124ca123-b2be-80ce-8008-e8cc36166a1c&file-id=124ca123-b2be-80ce-8008-e8e7873acf90&page-id=a1e49826-f19a-8041-8008-e92a50a1d5a8)

## Build

The site is built with [Astro](https://astro.build) into plain static HTML (no client-side framework):

```sh
npm install
npm run dev       # http://localhost:4321, reloads on change
npm run build     # writes dist/
npm run preview   # serves dist/
```

Cloudflare Workers Builds deploys `dist/`: `wrangler.jsonc` runs `npm run build` before each deploy and branch preview.

| Where | What |
|---|---|
| `src/layouts/Base.astro` | Every page: head (canonical, Open Graph), icon sprite, header, footer |
| `src/layouts/Docs.astro` | Docs pages: the docs navigation around the page |
| `src/data/site.ts` | Main, footer and docs navigation |
| `src/components/` | Header, footer, icon sprite (`Icons.astro`), code block with copy button (`Terminal.astro`) |
| `src/pages/` | One file per page; `sitemap.xml.ts` and `news/feed.xml.ts` are generated files |
| `public/` | Copied as is: `styles.css`, images, `robots.txt`, docs downloads |

## Docs

The docs at `/docs/` are `src/pages/docs/*.astro`. Code blocks use ``<Terminal label="shell" code={String.raw`…`} />``. The environment variable reference is data in `src/data/configuration.ts`.

`public/docs/compose.yaml`, `compose.override.yaml` and `homespace.nginx.conf` are served for download and inlined into the pages (imported with `?raw`), so edit them in place. Keep them in step with the server's `compose.yaml`, `docs/nginx` and `server/crates/app/src/config.rs`.

## News

The News page at `/news/` and its Atom feed `/news/feed.xml` are built from one Markdown file per day in `src/content/news/`, named `YYYY-MM-DD.md`, newest first. To add news, create the day's file:

```md
---
title: Home Space 0.17.0
summary: One sentence for the feed.
---

### Version 0.17.0

Changes since version 0.16.1.

- **Feature.** What it does.
```

The sitemap's `/news/` `<lastmod>` follows the newest day by itself.

## SEO assets

`public/og-image.png` (social preview, 1200×630) and `public/apple-touch-icon.png` are generated from `tools/og-image.html` and `public/favicon.svg`. Regenerate them after changing the hero copy or the web screenshots:

```sh
node tools/render-og.cjs
```

When a page's content changes, update its `lastmod` in `src/pages/sitemap.xml.ts`.
