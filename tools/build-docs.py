"""Builds the docs pages in src/docs/*/index.html from the fragments in tools/docs.

Run after editing a fragment:  python3 tools/build-docs.py
The configuration reference is written by tools/docs/configuration.py, which this runs first.

Fragment syntax: first line `title|description`, then HTML. Code blocks:
  @@code LABEL        ... literal text ...   @@end
  @@file LABEL PATH   (inlines a file from src/docs, escaped)
"""
import html, pathlib, re, subprocess, sys
import layout

SITE = pathlib.Path(__file__).resolve().parent.parent
PAGES = SITE / "tools" / "docs"
subprocess.run([sys.executable, str(PAGES / "configuration.py")], check=True)
DOCS = SITE / "src" / "docs"

NAV = [
    ("Get started", [("", "Install the server"), ("installer/", "Guided install")]),
    ("Guides", [("nginx/", "Reverse proxy with nginx"), ("host-folders/", "Data in host folders"), ("keycloak/", "Sign in with Keycloak"), ("oidc/", "Other OIDC providers")]),
    ("Reference", [("configuration/", "Environment variables")]),
]

def code_block(label, text):
    return (f'<div class="terminal"><div class="terminal__bar"><span>{html.escape(label)}</span>'
            f'<button class="terminal__copy" type="button" data-copy-block>Copy</button></div>'
            f'<pre>{html.escape(text.strip(chr(10)))}</pre></div>')

def render(body):
    body = re.sub(r"@@code ([^\n]*)\n(.*?)\n@@end", lambda m: code_block(m[1], m[2]), body, flags=re.S)
    body = re.sub(r"@@file (\S+) (\S+)", lambda m: code_block(m[1], (DOCS / m[2]).read_text()), body)
    return body

def page(slug, title, desc, body):
    url = f"https://home-space.app/docs/{slug}"
    nav = []
    for section, items in NAV:
        nav.append(f'<p class="docs-nav__title">{section}</p>')
        for s, label in items:
            cur = ' aria-current="page"' if s == slug else ""
            nav.append(f'<a href="/docs/{s}"{cur}>{label}</a>')
    nav.append('<p class="docs-nav__title">Apps</p>')
    nav.append('<a href="https://github.com/home-space-app/home-space/releases/latest" rel="noopener">Download the apps ↗</a>')
    nav = "\n      ".join(nav)
    return f"""{layout.head(f"{title} · Home Space docs", desc, url)}
<body>
<!-- Generated page: shared header, docs navigation and footer around the page content. -->
{layout.header("docs")}
<main class="wrap docs">
  <nav class="docs-nav" aria-label="Documentation">
      {nav}
  </nav>
  <article class="doc">
{render(body)}
  </article>
</main>
{layout.FOOTER}
<script src="/docs/docs.js"></script>
</body>
</html>
"""

for frag in sorted(PAGES.glob("*.html")):  # configuration.html is generated, not kept
    slug = "" if frag.stem == "index" else frag.stem + "/"
    head, body = frag.read_text().split("\n", 1)
    title, desc = head.split("|", 1)
    out = DOCS / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(slug, title, desc, body))
    print("wrote", out.relative_to(SITE))
