"""Builds the website.

  python build.py            writes the website to dist/
  python build.py --preview  writes preview/, one page that holds the whole site, for private review

Needs Python 3.10+ and Pillow (pip install pillow).
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
import content as c  # noqa: E402

# True lets search engines list the site.
LIVE = True
# The final web address, for example "https://example.com". Needed for link previews and the sitemap.
SITE_URL = "https://portfolio.rafinugraha.workers.dev"

# file, page title, description for search results, content, next page, is it a story?
STORY_NAMES = {
    "sourdough": "Sourdough: from an idea to a prototype in 6 months",
    "andalin": "Andalin: 50+ features and 2 new products",
    "popbox": "PopBox: three big brands, signed for the first time",
    "aiesec": "AIESEC: 100 internships abroad, up 30% in a year",
    "sejutacita": "SejutaCita: research that shaped the product",
    "toastmasters": "Toastmasters: leading a speaking club to an award",
}
STORY_DESCRIPTIONS = {
    "sourdough": "How Rafi Nugraha wrote the whitepaper with the founder, hired a team of 4 and led a shared crypto wallet from concept to working prototype.",
    "andalin": "How Rafi Nugraha led 25 people to make it easier for businesses to start and pay on Andalin, an Indonesian shipping platform.",
    "popbox": "How Rafi Nugraha won Sosro, Unilever and Giant as advertising customers for PopBox, through cold emails, presentations and negotiation.",
    "aiesec": "How Rafi Nugraha and a team of 2 helped 100 students secure internships abroad with AIESEC, 30% more than the year before.",
    "sejutacita": "How Rafi Nugraha led research with 15 students at SejutaCita and turned the findings into key parts of the product roadmap.",
    "toastmasters": "How Rafi Nugraha led a Toastmasters club to a Distinguished award as president, then helped the next leaders succeed.",
}
PAGES = [
    ("index", "Rafi Nugraha: I take new ideas to launch and help them grow", "Rafi Nugraha is a strategic partner to founders and product teams, with about 8 years across strategy, product, operations and Web3. Based in Jakarta.", c.home, None, False),
    ("work", "My work", "Six stories of setting direction, then making it happen, across Web3, logistics, advertising and education.", c.work, ("help", "How I can help"), False),
    *[(k, STORY_NAMES[k], STORY_DESCRIPTIONS[k], lambda k=k: c.story(k), c.SD[k]["nx"], True) for k in STORY_NAMES],
    ("help", "How I can help", "Four ways Rafi Nugraha can help your team: strategy, product, business development and operations, each with a real example.", c.help_, ("recommendations", "Recommendations"), False),
    ("recommendations", "Recommendations", "What people who have worked with Rafi Nugraha say about working together.", c.recommendations, ("trading", "Crypto trading"), False),
    ("trading", "Crypto trading", "How Rafi Nugraha trades crypto with rules: a stop-loss on every trade, and a stop at 2 trades or a 1.5% loss a day.", c.trading, ("about", "About"), False),
    ("about", "About", "Rafi Nugraha's career, from student programs and business development to leading product teams, with education and languages.", c.about, ("contact", "Get in touch"), False),
    ("contact", "Get in touch", "Have a role or a project in mind? Message Rafi Nugraha on LinkedIn. Based in Jakarta, open to remote work and relocation.", c.contact, None, False),
]
NAV = [("index" if k == "home" else k, name) for k, name in c.PAGES]


def leave_out_recommendations():
    """Used by the live build while there is no real quote, so sample cards are never published."""
    PAGES[:] = [(*p[:4], ("trading", "Crypto trading") if p[0] == "help" else p[4], p[5]) for p in PAGES if p[0] != "recommendations"]
    NAV[:] = [n for n in NAV if n[0] != "recommendations"]


def link(key, name, current, extra=""):
    here = ' aria-current="page"' if key == current else ""
    return f'<a href="{key}.html"{extra}{here}>{name}</a>'


def body(key, main, nxt, is_story):
    current = "work" if is_story else key
    nav = "\n".join(link(k, n, current) for k, n in NAV[1:-1])
    phone_nav = "\n".join(link(k, n, current) for k, n in NAV)
    foot = ""
    if nxt:
        left = '<a href="work.html">All stories</a>' if is_story else "<span></span>"
        foot = f'<footer class="foot">{left}<a href="{nxt[0]}.html">Next: {nxt[1]}</a></footer>'
    main = main.replace("<main ", '<main id="main" tabindex="-1" ', 1)
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="page">
<div class="in">
<header class="top-bar">
<a class="name" href="index.html">Rafi Nugraha</a>
<nav class="nav" aria-label="Main">
{nav}
{link("contact", "Get in touch", current, ' class="btn"')}
</nav>
<details class="menu">
<summary class="btn">Menu</summary>
<nav class="mob" aria-label="Phone menu">
{phone_nav}
</nav>
</details>
</header>
{main}
{foot}
</div>
</div>"""


def full_title(key, title):
    return title if key == "index" else f"{title} | Rafi Nugraha"


def head(key, title, description):
    tags = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{full_title(key, title)}</title>",
        f'<meta name="description" content="{description}">',
        '<meta name="theme-color" content="#ffffff">',
        f'<meta property="og:title" content="{full_title(key, title)}">',
        f'<meta property="og:description" content="{description}">',
        '<meta property="og:type" content="website">',
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">',
        '<link rel="preload" href="assets/fonts/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="style.css">',
        '<script src="site.js" defer></script>',
    ]
    if not LIVE:
        tags.append('<meta name="robots" content="noindex">')
    if SITE_URL:
        url = f"{SITE_URL}/" if key == "index" else f"{SITE_URL}/{key}"
        tags.append(f'<link rel="canonical" href="{url}">')
        tags.append(f'<meta property="og:url" content="{url}">')
    if key == "index":
        person = {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": "Rafi Nugraha",
            "address": {"@type": "PostalAddress", "addressLocality": "Jakarta", "addressCountry": "ID"},
            "alumniOf": "Universitas Bina Nusantara",
            "knowsLanguage": ["id", "en", "fr"],
            "sameAs": [c.L],
        }
        tags.append(f'<script type="application/ld+json">{json.dumps(person)}</script>')
    return "\n".join(tags)


# Cloudflare Web Analytics: counts visits without cookies. Only the published site uses it.
COUNTER = """<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "872e65fe2a4a4af8bed1feb591ce7c40"}'></script>"""


def document(head_html, body_html):
    return f'<!DOCTYPE html>\n<html lang="en">\n<head>\n{head_html}\n</head>\n<body>\n{body_html}\n</body>\n</html>\n'


def copy_files(out):
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(ROOT / "src/assets", out / "assets")
    for name in ("style.css", "site.js", "favicon.svg"):
        shutil.copy(ROOT / "src" / name, out / name)


def build_site():
    out = ROOT / "dist"
    if not c.QUOTES:
        leave_out_recommendations()
    copy_files(out)
    for key, title, description, render, nxt, is_story in PAGES:
        html = document(head(key, title, description), body(key, render(), nxt, is_story) + "\n" + COUNTER)
        (out / f"{key}.html").write_text(html)
    lost = """<main class="lost">
<h1>This page does not exist</h1>
<p class="lead">The link may be old or mistyped.</p>
<a class="btn" href="index.html">Go to the home page</a>
</main>"""
    (out / "404.html").write_text(document(head("404", "Page not found", "This page does not exist."), body("404", lost, None, False) + "\n" + COUNTER))
    (out / "robots.txt").write_text("User-agent: *\n" + ("Allow: /\n" if LIVE else "Disallow: /\n") + (f"Sitemap: {SITE_URL}/sitemap.xml\n" if SITE_URL else ""))
    if SITE_URL:
        urls = "".join(f"<url><loc>{SITE_URL}/{'' if p[0] == 'index' else p[0]}</loc></url>" for p in PAGES)
        (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    return out


def build_preview():
    """All pages in one file. Links between pages become #links, which the private viewer supports."""
    out = ROOT / "preview"
    copy_files(out)
    shutil.copy(ROOT / "src/preview.js", out / "preview.js")
    parts = []
    for key, title, _, render, nxt, is_story in PAGES:
        html = re.sub(r'href="(\w+)\.html"', r'href="#\1"', body(key, render(), nxt, is_story))
        parts.append(f'<template id="t-{key}" data-title="{full_title(key, title)}">\n{html}\n</template>')
    about = "A private preview of a personal website with thirteen pages: home, my work, six project stories, how I can help, recommendations, crypto trading, about and contact. Clean black, white and warm grey look, with company logos and simple diagrams. Use the menu to move between pages."
    top = "\n".join([
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>Rafi Nugraha website preview</title>",
        f'<meta name="claude:search" content="{about}">',
        '<link rel="stylesheet" href="style.css">',
    ])
    scripts = '<script src="site.js"></script>\n<script src="preview.js"></script>'
    (out / "index.html").write_text(document(top, '<div id="root"></div>\n' + "\n".join(parts) + "\n" + scripts))
    return out


if __name__ == "__main__":
    print("Wrote", build_preview() if "--preview" in sys.argv else build_site())
