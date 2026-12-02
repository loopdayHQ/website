"""
Shared head, nav and footer for every generated page (legal, support and the SEO one-pagers).

Pages live at <slug>/index.html, so links are written relative to the site root as "../<slug>/".
The home page (index.html) is hand-written; keep its nav and footer in step with NAV and FOOT here.
"""
import html
import json

SITE = "https://loopdayapp.com"
STORE = "https://apps.apple.com/us/app/loopday/id6754866075"
EMAIL = "hello@onloopday.com"
OG_IMAGE = f"{SITE}/assets/img/og-v3.jpg"

CUR = ' aria-current="page"'

# Top nav: the pages people look for before downloading.
NAV = [("features", "Features"), ("pricing", "Pricing"), ("faq", "FAQ"), ("about", "About")]

# Footer columns.
FOOT = [
    ("Product", [("features", "Features"), ("pricing", "Pricing"), ("faq", "FAQ")]),
    ("Company", [("about", "About"), ("press", "Press"), ("support", "Support")]),
    ("Legal", [("privacy-policy", "Privacy"), ("terms-of-service", "Terms"), ("refund-policy", "Refunds")]),
]

APPLE_SVG = (
    '<svg viewBox="0 0 17 20" aria-hidden="true"><path d="M14.1 10.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 '
    "0-2.1-.9-3.4-.9C3.5 4.8 1.9 5.8 1 7.4c-1.9 3.2-.5 8 1.3 10.6.9 1.3 1.9 2.7 3.3 2.6 1.3-.1 1.8-.9 3.4-.9s2 .9 3.4.8c1.4 0 2.3-1.3 "
    "3.2-2.6 1-1.5 1.4-2.9 1.4-3-.1 0-2.9-1.1-2.9-4.3zM11.5 3c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.2.1 2.3-.6 "
    '3-1.5z"/></svg>'
)
STORE_BUTTON = (
    f'<a class="store" href="{STORE}" aria-label="Download on the App Store">\n      {APPLE_SVG}\n'
    "      <span><small>Download on the</small>App Store</span>\n    </a>"
)


def nav(slug, root="../"):
    links = "\n    ".join(
        f'<a href="{root}{s}/"{CUR if s == slug else ""}>{n}</a>' for s, n in NAV
    )
    return f"""<header class="nav">
  <a class="nav__brand" href="{root}" aria-label="Loopday home">Loopday</a>
  <nav class="nav__links" aria-label="Pages">
    {links}
  </nav>
  <a class="nav__cta" href="{STORE}">Download</a>
</header>"""


def foot(slug, root="../"):
    cols = []
    for head, links in FOOT:
        items = "".join(
            f'<a href="{root}{s}/"{CUR if s == slug else ""}>{n}</a>' for s, n in links
        )
        cols.append(f'<div><p class="foot__h">{head}</p>{items}</div>')
    cols = "\n      ".join(cols)
    return f"""<footer class="foot wrap">
  <div class="foot__top">
    <a class="foot__brand" href="{root}">Loopday</a>
    <nav class="foot__cols" aria-label="Footer">
      {cols}
    </nav>
  </div>
  <span class="foot__legal">Loopday (Loop Day) is made by Loopday Labs Private Limited. © 2026</span>
</footer>"""


def page(slug, *, title, description, body, h1=None, lede="", schema=None, body_class="page-legal", main_class="legal wrap"):
    """A full page. `title` is the <title> and share title; `h1` and `lede` head the page."""
    t, d = html.escape(title), html.escape(description)
    head = (
        f"""  <header class="legal__head">
    <h1 class="h1">{h1}</h1>
    {f'<p class="legal__lede">{lede}</p>' if lede else ''}
  </header>
"""
        if h1
        else ""
    )
    ld = (
        f'\n<script type="application/ld+json">\n{json.dumps(schema, ensure_ascii=False, indent=1)}\n</script>'
        if schema
        else ""
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{SITE}/{slug}/">{ld}
<meta name="theme-color" content="#1d1e23">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Loopday">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}/{slug}/">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="../assets/img/favicon-96.png">
<link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css">
</head>
<body class="{body_class}">

{nav(slug)}

<main class="{main_class}">
{head}{body}
</main>

{foot(slug)}

</body>
</html>
"""
