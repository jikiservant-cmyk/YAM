#!/usr/bin/env python3
"""Build the Youth Aflame Ministries (YAM) site.

Design/layout comes from the shared template in layout.py; content lives in content.py.
Run:  python3 tools/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import (head, header, footer, banner, hero_pinned, quote, gallery,
                    sticky_story, SITE)
import content as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {}


def page(name, title, desc, body, active=None):
    PAGES[name] = head(title, desc, "/" + name) + header(active or "/" + name) + body + footer()


def paras(items):
    return "".join(f"<p>{p}</p>" for p in items)


def cards(items):
    """items: (heading, body-html)"""
    return '<div class="cards">' + "".join(
        f'<div class="card reveal"><h3>{h}</h3>{b}</div>' for h, b in items) + "</div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ---------------------------------------------------------------- HOME
def build_home():
    heroes = ["muk-chapel-group.jpg", "muk-congregation.jpg", "muk-choir.jpg"]
    b = [hero_pinned([(img, *s) for img, s in zip(heroes, C.SLIDES)])]
    b.append("""<nav class="index-nav" aria-label="Section navigation"><div class="index-nav__inner">
  <a href="#who">Who We Are</a><a href="#ministries">Ministries</a>
  <a href="#events">Events</a><a href="#connect">Get Connected</a>
</div></nav>""")

    b.append(f"""<section class="section" id="who"><div class="wrapper">
  <p class="section-heading center">Who We Are</p>
  <h1 class="center" style="max-width:900px;margin:0 auto 30px">Praise and worship, Youth Aflame Ministries.</h1>
  <p class="lead center" style="max-width:780px;margin:0 auto">{C.ABOUT_INTRO}</p>
  {quote('&ldquo;' + C.MISSION + '&rdquo;', 'Our Mission')}
  {quote('&ldquo;' + C.THEME + '&rdquo;', 'Theme &middot; ' + C.THEME_SCRIPTURE)}
  {gallery([("cu-full-hall.jpg", "A full hall for the ministry of the word"),
            ("cu-choir.jpg", "Praise and worship"),
            ("cu-chapel-family.jpg", "Gathered together")])}
</div></section>""")

    b.append(banner("Our Ministries", "Men &bull; Outreach &bull; Worship &bull; Youth",
                    "Each ministry is a place to serve, learn and grow in faith.", "cu-sisters.jpg",
                    short=True, anchor="ministries",
                    actions='<a class="btn" href="/ministries.html">See All Ministries</a>'))
    pics = ["muk-chapel-group.jpg", "cu-mission-outreach.jpg", "cu-choir.jpg",
            "muk-remarks.jpg", "cu-chapel-family.jpg", "cu-sisters.jpg"]
    story = [(pics[i], "Ministry", n, f"<p>{d}</p>") for i, (n, d) in enumerate(C.MINISTRIES)]
    b.append(sticky_story(story))

    b.append(banner("Events", "Revival, celebration and worship", "", "cu-openair.jpg",
                    short=True, anchor="events",
                    actions='<a class="btn" href="/events.html">View Events</a>'))

    b.append(f"""<section class="section dark center" id="connect"><div class="wrapper">
  <h1>There is a place for you here</h1>
  <p class="lead" style="max-width:660px;margin:0 auto 34px">{C.CONTACT_INTRO}</p>
  <a class="btn btn--solid" href="/contact.html">Get In Touch</a>
</div></section>""")

    page("index.html", SITE,
         "Youth Aflame Ministries (YAM), Uganda: praise, worship and raising a generation of ministers. Linked to Flames Church.",
         "".join(b), active="/index.html")


# ---------------------------------------------------------------- ABOUT
def build_about():
    b = [banner("Who We Are", "About YAM", C.TAGLINE, "muk-chapel-group.jpg", short=True)]
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>About Youth Aflame Ministries</h1>
  <p class="lead">{C.ABOUT_INTRO}</p>
  {paras(C.ABOUT_MORE)}
  {quote('&ldquo;' + C.MISSION + '&rdquo;', 'Our Mission')}
  <h2>Our Vision</h2>
  <p>{C.VISION}</p>
  {quote('&ldquo;' + C.BELIEF + '&rdquo;', 'What We Believe')}
  <h2>Our Theme</h2>
  <p>{C.THEME} &middot; {C.THEME_SCRIPTURE}</p>
  {quote('&ldquo;' + C.QUOTE_TAGLINE + '&rdquo;', 'Youth Aflame Ministries')}
  {gallery([("cu-chapel-family.jpg", "The fellowship gathered"),
            ("cu-full-hall.jpg", "Under the word"),
            ("cu-chapel-celebration.jpg", "Celebrating together")])}
</div></section>""")
    page("about.html", "Who We Are",
         "Youth Aflame Ministries (YAM) is a youth ministry in Uganda, linked to Flames Church.",
         "".join(b))


# ---------------------------------------------------------------- LEADERSHIP
def build_leadership():
    b = [banner("Leadership", "Under the oversight of Flames Church", "", "muk-remarks.jpg", short=True)]
    people = "".join(
        f'<div class="card reveal"><h3>{n}</h3><p><strong>{r}</strong></p>{paras(bio)}</div>'
        for n, r, bio in C.LEADERS)
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>Our Leadership</h1>
  <p class="lead">{C.LEADERSHIP_INTRO}</p>
  <div class="cards">{people}</div>
</div></section>""")
    page("leadership.html", "Leadership",
         "The leaders of Youth Aflame Ministries and Flames Church.", "".join(b))


# ---------------------------------------------------------------- MINISTRIES
def build_ministries():
    b = [banner("Ministries", "Men &bull; Outreach &bull; Worship &bull; Leadership &bull; Families &bull; Youth", "",
                "cu-sisters.jpg", short=True)]
    mins = [(n, f"<p>{d}</p>") for n, d in C.MINISTRIES]
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>Ways to Serve and Grow</h1>
  {cards(mins)}
  <h2>Discipleship</h2>
  {paras(C.DISCIPLESHIP)}
  <h2>Praise &amp; Worship</h2>
  {paras(C.WORSHIP)}
  <h2>Prayer</h2>
  {paras(C.PRAYER)}
</div></section>""")
    page("ministries.html", "Ministries",
         "Men 4 Jesus, Outreach, Worship, Leadership, Families (cells) and Youth ministries of Flames Church.",
         "".join(b))


# ---------------------------------------------------------------- EVENTS
def build_events():
    b = [banner("Events", "Revival, celebration and worship", "", "cu-celebration.jpg", short=True)]
    ev = [(t, f"<p><strong>{d}</strong></p><p>{desc}</p>" if d else f"<p>{desc}</p>")
          for t, d, desc in C.EVENTS]
    svc = [(n, f"<p><strong>{d}</strong> &middot; {t}</p><p>{desc}</p>") for n, d, t, desc in C.SERVICES]
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>Upcoming and Recent Events</h1>
  {cards(ev)}
  <h2>Regular Services</h2>
  {cards(svc)}
  {gallery([("cu-mission-joy.jpg", "Joy in the mission"),
            ("cu-celebration.jpg", "Celebrating together"),
            ("cu-awards.jpg", "Honouring those who serve")])}
  <p class="center" style="margin-top:34px"><a class="btn btn--dark" href="/contact.html">Ask About Events</a></p>
</div></section>""")
    page("events.html", "Events",
         "Events of Youth Aflame Ministries: Annual Revival Conference, End of Year White Party, and Campus Connect.",
         "".join(b))


# ---------------------------------------------------------------- GIVE
def build_give():
    b = [banner("Give", "Partner with the work", C.GIVING_INTRO, "muk-freedom-square.jpg", short=True)]
    camps = "".join(f"<li>{c}</li>" for c in C.GIVING_CAMPAIGNS)
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>Supporting the Ministry</h1>
  <p class="lead">{C.GIVING_INTRO}</p>
  <h2>Current Giving Campaigns</h2>
  <ul>{camps}</ul>
  {quote('<strong>Giving is an act of worship.</strong>', plain=True)}
  <h2>How to give</h2>
  <p>Giving details are published on <a href="{C.WEBSITE_URL}" target="_blank" rel="noopener">{C.WEBSITE}</a>. For help or questions, contact us using the details on our contact page.</p>
  <p class="center" style="margin-top:34px"><a class="btn btn--dark" href="/contact.html">Contact Us</a></p>
</div></section>""")
    page("give.html", "Give",
         "Support the giving campaigns of Flames Church and Youth Aflame Ministries.", "".join(b))


# ---------------------------------------------------------------- CONTACT
def build_contact():
    b = [banner("Contact", "We would love to hear from you", "", "muk-freshers.jpg", short=True)]
    visit = ul(C.VISIT)
    b.append(f"""<section class="section"><div class="wrapper">
  <h1>Get in Touch</h1>
  <p class="lead">{C.CONTACT_INTRO}</p>
  <div class="cards">
    <div class="card reveal"><h3>Call</h3><p>{C.PHONE_1}</p><p>{C.PHONE_2}</p></div>
    <div class="card reveal"><h3>Visit</h3><p>{C.LOCATION}</p></div>
    <div class="card reveal"><h3>Online</h3>
      <p><a href="{C.WEBSITE_URL}" target="_blank" rel="noopener">{C.WEBSITE}</a></p>
      <p><a href="{C.FACEBOOK}" target="_blank" rel="noopener">Facebook</a></p>
      <p><a href="{C.YOUTUBE}" target="_blank" rel="noopener">YouTube (YAM)</a></p>
      <p><a href="{C.YOUTUBE_CHURCH}" target="_blank" rel="noopener">YouTube (Flames Church)</a></p>
      <p><a href="{C.GRAVATAR}" target="_blank" rel="noopener">Gravatar profile</a></p>
    </div>
  </div>
  <h2>How to connect</h2>
  {visit}
</div></section>""")
    page("contact.html", "Contact",
         "Contact Youth Aflame Ministries in Uganda: phone, Facebook and YouTube.", "".join(b))


# ---------------------------------------------------------------- 404
def build_404():
    body = f"""<section class="section center"><div class="wrapper">
  <h1>Page not found</h1>
  <p class="lead">The page you were looking for could not be found.</p>
  <a class="btn btn--dark" href="/index.html">Return home</a>
</div></section>"""
    page("404.html", "Page Not Found", "The page you were looking for could not be found.", body)


# ---------------------------------------------------------------- SEO
def write_seo_files():
    from layout import SITE_URL
    base = SITE_URL
    urls = []
    for name in PAGES:
        if name == "404.html":
            continue
        loc = "/" if name == "index.html" else "/" + name[:-5]
        priority = "1.0" if name == "index.html" else "0.7"
        urls.append(f"  <url><loc>{base}{loc}</loc>"
                    f"<changefreq>monthly</changefreq><priority>{priority}</priority></url>")
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap)
    robots = "User-agent: *\nAllow: /\nDisallow: /404.html\nDisallow: /tools/\n"
    if base:
        robots += f"\nSitemap: {base}/sitemap.xml\n"
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)
    print(f"  {'sitemap.xml':46s} {len(urls):>7} urls")


def main():
    for fn in (build_home, build_about, build_leadership, build_ministries,
               build_events, build_give, build_contact, build_404):
        fn()
    for name, html in PAGES.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"  {name:46s} {len(html):>7,} bytes")
    write_seo_files()
    print(f"\nBuilt {len(PAGES)} pages.")


if __name__ == "__main__":
    main()
