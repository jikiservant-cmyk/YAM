"""Shared chrome (head, header, nav, footer) for the Youth Aflame Ministries site."""
import os
import time

SITE = "Youth Aflame Ministries"

# Cache-busting version: every build gets a new query string so browsers
# never keep an old stylesheet or script.
BUILD_V = str(int(time.time()))

# Absolute base for canonical tags / sitemap. Set SITE_URL when you deploy, e.g.
#   SITE_URL=https://ncf.church python3 tools/build.py
# Left empty by default so the clone never declares somebody else's domain as
# canonical (which would de-index your copy).
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")

# Site navigation.
NAV = [
    ("About", "/about.html", [
        ("Who We Are", "/about.html"),
        ("Leadership", "/leadership.html"),
    ]),
    ("Ministries", "/ministries.html", []),
    ("Events", "/events.html", []),
    ("Give", "/give.html", []),
    ("Contact", "/contact.html", []),
]


FLAME_BG = "linear-gradient(135deg,#2b0f0b 0%,#7a2a12 55%,#d9661f 100%)"


def bg_style(img, pos="center center"):
    """Image background when an image is supplied, otherwise the flame gradient."""
    if img:
        return f"background-image:url('/assets/img/{img}');background-position:{pos}"
    return f"background:{FLAME_BG}"


def head(title, desc, path="/index.html"):
    full = title if title == SITE else f"{title} — {SITE}"
    slug = "" if path == "/index.html" else path[:-5]
    canonical = (f'<link rel="canonical" href="{SITE_URL}{slug or "/"}">\n'
                 if SITE_URL else "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b0f0b">
{canonical}<link rel="preload" href="/assets/fonts/jost-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={BUILD_V}">
</head>
<body data-page="{path}">
"""


def header(active="/index.html"):
    desktop = []
    for label, href, kids in NAV:
        cls = " is-active" if href == active else ""
        if kids:
            links = "".join(f'<a href="{h}">{t}</a>' for t, h in kids)
            desktop.append(
                f'<div class="nav__item"><a class="nav__link nav__link--caret{cls}" href="{href}">{label}</a>'
                f'<div class="folder">{links}</div></div>'
            )
        else:
            desktop.append(f'<div class="nav__item"><a class="nav__link{cls}" href="{href}">{label}</a></div>')
    desktop.append('<div class="nav__item"><a class="nav__link nav__cta" href="/give.html">Give</a></div>')

    mobile = []
    for label, href, kids in NAV:
        if kids:
            links = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in kids)
            mobile.append(
                f'<li><button class="mobile-nav__toggle" type="button">{label}</button>'
                f'<ul class="sub">{links}</ul></li>'
            )
        else:
            mobile.append(f'<li><a href="{href}">{label}</a></li>')
    mobile.append('<li><a href="/give.html">Give</a></li>')

    return f"""<div class="announcement">
  Raising a generation of ministers &mdash; 2 Timothy 2:2
  <a href="/contact.html">Get connected</a>
</div>

<header class="header">
  <div class="header__inner">
    <a class="brand" href="/index.html">
      <svg class="brand__flame" viewBox="0 0 24 30" aria-hidden="true" width="26" height="32"><defs><linearGradient id="fg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffb347"/><stop offset="1" stop-color="#d9661f"/></linearGradient></defs><path d="M12 0c1 5 6 8 6 15a6 6 0 0 1-12 0c0-3 1.5-5 3-6 0 2 1 3 2 3C11 8 10 4 12 0z" fill="url(#fg)"/></svg>
      <span class="brand__text">YAM</span>
    </a>
    <nav class="nav" aria-label="Main navigation">{''.join(desktop)}</nav>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<div class="scrim"></div>
<nav class="mobile-nav" aria-label="Mobile navigation">
  <button class="mobile-nav__close" type="button" aria-label="Close menu">&times;</button>
  <ul>{''.join(mobile)}</ul>
</nav>
"""


def banner(title, sub, desc, img, short=False, cue=False, actions="", pos="center center", anchor=None):
    """Page hero as a pinned story: the photo stays on screen while the title
    and text scroll over it, then the page content follows."""
    aid = f' id="{anchor}"' if anchor else ""
    subhtml = f'<p class="hero-pin__sub">{sub}</p>' if sub else ""
    deschtml = f'<div class="banner__desc">{desc}</div>' if desc else ""
    acthtml = f'<div class="banner__actions">{actions}</div>' if actions else ""
    cuehtml = '<a class="scroll-cue" href="#what-we-do-content">Scroll Down</a>' if cue else ""
    return (f'<section class="stick stick--hero stick--page" data-stick{aid}>'
            f'<div class="stick__bg"><div class="stick__img is-active" style="{bg_style(img, pos)}"></div>'
            f'<div class="stick__shade"></div></div>'
            f'<div class="stick__copy"><div class="stick__block is-current" data-i="0">'
            f'<div class="stick__card hero-pin__card"><h1 class="banner__title">{title}</h1>'
            f'{subhtml}{deschtml}{acthtml}</div></div></div>{cuehtml}</section>')


def hero_pinned(slides):
    """Home hero as a pinned story: the photo stays on screen while the hero
    text scrolls over it. slides: (image, title, subtitle, description, label, href)."""
    bgs = "".join(
        f'<div class="stick__img{" is-active" if i == 0 else ""}" data-i="{i}" '
        f'style="{bg_style(img)}"></div>'
        for i, (img, *_r) in enumerate(slides))
    blocks = []
    for i, (_img, title, sub, desc, label, href) in enumerate(slides):
        subhtml = f'<p class="hero-pin__sub">{sub}</p>' if sub else ""
        blocks.append(
            f'<div class="stick__block{" is-current" if i == 0 else ""}" data-i="{i}">'
            f'<div class="stick__card hero-pin__card">'
            f'<h1 class="banner__title">{title}</h1>{subhtml}'
            f'<div class="banner__desc">{desc}</div>'
            f'<div class="banner__actions"><a class="btn" href="{href}">{label}</a></div>'
            f'</div></div>')
    return (f'<section class="stick stick--hero" data-stick id="what-we-do">'
            f'<div class="stick__bg">{bgs}<div class="stick__shade"></div></div>'
            f'<div class="stick__copy">{"".join(blocks)}</div>'
            f'<a class="scroll-cue" href="#what-we-do-content">Scroll Down</a></section>')


def sticky_story(items):
    """Pinned photo with text scrolling over it.

    items: (image, eyebrow, title, body-html). The photo stays fixed to the
    viewport while the cards scroll across it; the photo cross-fades as each
    card reaches the middle of the screen.
    """
    bgs = "".join(
        f'<div class="stick__img{" is-active" if i == 0 else ""}" data-i="{i}" '
        f'style="background-image:url(\'/assets/img/{img}\')"></div>'
        for i, (img, _e, _t, _b) in enumerate(items))
    blocks = "".join(
        f'<div class="stick__block{" is-current" if i == 0 else ""}" data-i="{i}"><div class="stick__card">'
        f'<p class="stick__eyebrow">{e}</p><h2>{t}</h2><div class="stick__body">{b}</div>'
        f'</div></div>'
        for i, (_img, e, t, b) in enumerate(items))
    return (f'<section class="stick" data-stick>'
            f'<div class="stick__bg">{bgs}<div class="stick__shade"></div></div>'
            f'<div class="stick__copy">{blocks}</div></section>')


def gallery(images, cols=3):
    """images: list of (filename, caption)."""
    cls = "gallery" if cols == 3 else f"gallery gallery--{cols}"
    figs = "".join(
        f'<figure><img src="/assets/img/{fn}" alt="{cap}" loading="lazy">'
        + (f"<figcaption>{cap}</figcaption>" if cap else "")
        + "</figure>"
        for fn, cap in images
    )
    return f'<div class="{cls}">{figs}</div>'


def table(headers, rows, caption=None, num_cols=(), index=False, foot=None):
    """Data table matching the site's type scale. num_cols are right-aligned."""
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = []
    if index:
        th.append('<th class="idx" scope="col">No.</th>')
    for i, h in enumerate(headers):
        cls = ' class="num"' if i in num_cols else ""
        th.append(f'<th scope="col"{cls}>{h}</th>')
    body = []
    for n, row in enumerate(rows, 1):
        tds = [f'<td class="idx">{n}</td>'] if index else []
        for i, c in enumerate(row):
            cls = ' class="num"' if i in num_cols else ""
            tds.append(f"<td{cls}>{c}</td>")
        body.append("<tr>" + "".join(tds) + "</tr>")
    tf = ""
    if foot:
        cells = []
        if index:
            cells.append("<td></td>")
        for i, c in enumerate(foot):
            cls = ' class="num"' if i in num_cols else ""
            cells.append(f"<td{cls}>{c}</td>")
        tf = "<tfoot><tr>" + "".join(cells) + "</tr></tfoot>"
    return (f'<div class="table-wrap"><table class="data">{cap}'
            f'<thead><tr>{"".join(th)}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody>{tf}</table></div>')


def meta(items):
    """items: (number, label) — small stat cards."""
    return '<div class="meta-grid">' + "".join(
        f'<div class="meta reveal"><span class="meta__n">{n}</span>'
        f'<span class="meta__l">{l}</span></div>' for n, l in items) + "</div>"


def quote(text, cite=None, plain=False):
    cls = "quote quote--plain" if plain else "quote"
    c = f"<cite>&mdash; {cite}</cite>" if cite else ""
    return f'<blockquote class="{cls}"><p>{text}</p>{c}</blockquote>'


def person(img, name, role, bio):
    paras = "".join(f"<p>{p}</p>" for p in bio)
    return f"""<article class="person reveal">
  <img class="person__photo" src="/assets/img/{img}" alt="{name}" loading="lazy">
  <h3 class="person__name">{name}</h3>
  <p class="person__role">{role}</p>
  <div class="person__bio">{paras}</div>
</article>"""


def footer():
    import content as C
    return f"""<footer class="footer">
  <div class="wrapper">
    <div class="footer__grid">
      <div>
        <div class="footer__brand">
          <span>Youth Aflame<br>Ministries</span>
        </div>
        <p>{C.TAGLINE}</p>
        <p><em>{C.QUOTE_TAGLINE}</em></p>
        <div class="socials">
          <a href="{C.FACEBOOK}" aria-label="Facebook" target="_blank" rel="noopener">
            <svg viewBox="0 0 24 24"><path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/></svg>
          </a>
          <a href="{C.YOUTUBE}" aria-label="YouTube" target="_blank" rel="noopener">
            <svg viewBox="0 0 24 24"><path d="M23 12s0-3.2-.4-4.7a2.5 2.5 0 0 0-1.8-1.8C19.3 5 12 5 12 5s-7.3 0-8.8.5a2.5 2.5 0 0 0-1.8 1.8C1 8.8 1 12 1 12s0 3.2.4 4.7a2.5 2.5 0 0 0 1.8 1.8C4.7 19 12 19 12 19s7.3 0 8.8-.5a2.5 2.5 0 0 0 1.8-1.8C23 15.2 23 12 23 12zM9.8 15.3V8.7l6 3.3-6 3.3z"/></svg>
          </a>
        </div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="/about.html">Who We Are</a></li>
          <li><a href="/leadership.html">Leadership</a></li>
          <li><a href="/ministries.html">Ministries</a></li>
          <li><a href="/events.html">Events</a></li>
          <li><a href="/give.html">Give</a></li>
          <li><a href="/contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Get In Touch</h4>
        <p><strong>Phone</strong><br>{C.PHONE_1}<br>{C.PHONE_2}</p>
        <p>{C.LOCATION}</p>
        <p><a href="{C.WEBSITE_URL}" target="_blank" rel="noopener">{C.WEBSITE}</a></p>
        <p><a href="/contact.html">Contact us &rarr;</a></p>
      </div>
    </div>
    <div class="footer__bottom">
      <span>&copy; <span data-year>2027</span> {C.NAME}.</span>
      <span>Flames Church &middot; Uganda</span>
    </div>
  </div>
</footer>

<div class="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer">
  <button class="lightbox__close" type="button" aria-label="Close">&times;</button>
  <button class="lightbox__nav lightbox__prev" type="button" aria-label="Previous">&#8249;</button>
  <img alt="">
  <button class="lightbox__nav lightbox__next" type="button" aria-label="Next">&#8250;</button>
  <div class="lightbox__cap"></div>
</div>
<script src="/assets/js/site.js?v={BUILD_V}"></script>
</body>
</html>"""
