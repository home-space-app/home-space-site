"""Shared page chrome (head, header, footer) for the generated pages: docs and news."""
import html, pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
GITHUB_SYMBOL = next(l for l in (SITE/"src"/"index.html").read_text().splitlines() if 'id="i-github"' in l)

# Main navigation: (href, label, section). `section` marks the link of the page being built.
MAIN_NAV = [
    ("/#deploy", "Deploy", None),
    ("/#features", "Features", None),
    ("/#apps", "Apps", None),
    ("/docs/", "Docs", "docs"),
    ("/news/", "News", "news"),
    ("/#roadmap", "Roadmap", None),
]


def head(title, desc, url, og_type="article", extra=""):
    t, d = html.escape(title), html.escape(desc)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#2563eb">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Home Space">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="https://home-space.app/og-image.png">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/styles.css">{extra}
</head>"""


def header(section):
    cur = ' aria-current="page"'
    links = "\n      ".join(
        f'<a href="{href}"{cur if s and s == section else ""}>{label}</a>'
        for href, label, s in MAIN_NAV)
    return f"""<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
{GITHUB_SYMBOL}
  </defs>
</svg>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/"><img src="/favicon.svg" alt="">Home Space</a>
    <nav class="nav" aria-label="Main">
      {links}
    </nav>
    <a class="button" href="https://github.com/home-space-app/home-space" rel="noopener">
      <svg class="ic"><use href="#i-github"/></svg>GitHub
    </a>
  </div>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <a class="brand brand--small" href="/"><img src="/favicon.svg" alt="">Home Space</a>
    <span>Free software · AGPL-3.0</span>
    <nav aria-label="Footer">
      <a href="/docs/">Docs</a>
      <a href="/docs/configuration/">Configuration</a>
      <a href="/news/">News</a>
      <a href="https://github.com/home-space-app/home-space" rel="noopener">GitHub</a>
      <a href="https://github.com/home-space-app/home-space/issues" rel="noopener">Report an issue</a>
    </nav>
  </div>
</footer>"""
