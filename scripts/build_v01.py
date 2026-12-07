"""Render the archived v01 static review from its shared layout and area copy."""

from html import escape
from json import loads
from pathlib import Path
from posixpath import relpath


REPO = Path(__file__).resolve().parents[1]
VERSION = REPO / "site" / "reviews" / "v01"
AREAS = loads((REPO / "design" / "v01" / "areas.json").read_text(encoding="utf-8"))
SERVICE = "services/landscape-design-installation/"
AREA_HUB = "areas/"
CONCEPTS = (
    ("planting", "Planting", "A softer edge to the yard",
     "Native grasses, flowering plants and evergreen structure can make a space feel settled in every season.",
     "Flowering plants and airy grasses beside a pale limestone garden path"),
    ("stone", "Stone & paths", "A path worth taking",
     "Limestone, gravel and clean edges can shape the way you move from the house into the yard.",
     "Limestone garden steps and a low seat wall beside native grasses"),
    ("living", "Outdoor living", "A place to slow down",
     "A little shade, a comfortable place to sit and room to gather can make the outdoors part of everyday life.",
     "A shaded limestone patio with a timber bench and planting borders"),
)


def prefix(route):
    if not route:
        return "./"
    return relpath(".", route) + "/"


def picture(base, key, alt, eager=False):
    priority = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{base}assets/{key}.webp" alt="{escape(alt)}" {priority}>'


def quote_link(label="Request an Estimate", style="button button-primary"):
    return f'<a class="{style}" href="#estimate">{label}</a>'


def site_header(base):
    return f"""
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{base}" aria-label="Groom Landscape Designs home">
      <span class="brand-name">Groom</span>
      <span class="brand-detail">Landscape Designs</span>
    </a>
    <div class="header-actions">
      <nav class="desktop-nav" aria-label="Main navigation">
        <a href="{base}{SERVICE}">Design &amp; installation</a>
        <a href="{base}{AREA_HUB}">Service areas</a>
        <a href="{base}#meet-conner">Meet Conner</a>
      </nav>
      <a class="button header-cta" href="#estimate" aria-label="Request an Estimate">
        <span class="header-cta-full">Request an Estimate</span>
        <span class="header-cta-short" aria-hidden="true">Estimate</span>
      </a>
      <details class="mobile-nav">
        <summary>Menu <span aria-hidden="true"></span></summary>
        <nav aria-label="Mobile navigation">
          <a href="{base}">Home</a>
          <a href="{base}{SERVICE}">Design &amp; installation</a>
          <a href="{base}{AREA_HUB}">Service areas</a>
          <a href="{base}#meet-conner">Meet Conner</a>
        </nav>
      </details>
    </div>
  </div>
</header>"""


def site_footer(base):
    return f"""
<footer class="site-footer">
  <div class="shell footer-inner">
    <div class="footer-brand">
      <a class="brand" href="{base}" aria-label="Groom Landscape Designs home">
        <span class="brand-name">Groom</span>
        <span class="brand-detail">Landscape Designs</span>
      </a>
      <p>Georgetown, Texas</p>
    </div>
    <nav aria-label="Footer navigation">
      <a href="{base}{SERVICE}">Design &amp; installation</a>
      <a href="{base}{AREA_HUB}">Service areas</a>
      <a href="{base}#meet-conner">Meet Conner</a>
      <a href="https://www.facebook.com/p/Groom-Landscape-Designs-100093136226378/">Facebook</a>
    </nav>
    {quote_link(style="button button-light")}
  </div>
</footer>"""


def estimate_form(prompt="Tell us what you’d like to change about your outdoor space.", location=""):
    return f"""
<section class="estimate-section" id="estimate" aria-labelledby="estimate-heading">
  <div class="shell estimate-inner">
    <div class="estimate-intro">
      <h2 id="estimate-heading">Let’s talk about your yard.</h2>
      <p>{escape(prompt)}</p>
      <p class="estimate-note">This preview won’t send an estimate request.</p>
    </div>
    <form class="estimate-form" aria-label="Request an Estimate" autocomplete="off" data-estimate>
      <div class="field">
        <label for="quote-name">Name</label>
        <input id="quote-name" required>
      </div>
      <div class="field">
        <label for="quote-email">Email</label>
        <input id="quote-email" type="email" required>
      </div>
      <div class="field">
        <label for="quote-location">Project town or ZIP</label>
        <input id="quote-location" value="{escape(location)}" required>
      </div>
      <div class="field">
        <label for="quote-phone">Phone <span>(optional)</span></label>
        <input id="quote-phone" type="tel">
      </div>
      <div class="field field-wide">
        <label for="quote-project">Tell us about your project</label>
        <textarea id="quote-project" rows="3" required></textarea>
      </div>
      <div class="estimate-action field-wide">
        <button class="button button-primary" type="submit">Request an Estimate</button>
        <p class="form-status" role="status" aria-live="polite"></p>
      </div>
    </form>
  </div>
</section>"""


def document(route, title, description, content):
    directory = VERSION / route
    directory.mkdir(parents=True, exist_ok=True)
    base = prefix(route)
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <meta http-equiv="Content-Security-Policy" content="form-action 'none'; object-src 'none'; base-uri 'none'">
  <meta name="theme-color" content="#182f22">
  <meta name="description" content="{escape(description)}">
  <title>{escape(title)} | Groom Landscape Designs</title>
  <link rel="stylesheet" href="{base}assets/groom.css">
  <script src="{base}assets/groom.js" defer></script>
</head>
<body>
{site_header(base)}
<main id="main">{content}
</main>
{site_footer(base)}
</body>
</html>
"""
    page = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
    (directory / "index.html").write_text(page, encoding="utf-8", newline="\n")


def image_frame(base, key, alt, style=""):
    return f"""<figure class="image-frame {style}">
  {picture(base, key, alt)}
  <figcaption>Landscape concept illustration</figcaption>
</figure>"""


def area_links(base, entries):
    return "".join(
        f'<li><a href="{base}areas/{area["slug"]}/">{escape(area["name"])}'
        '<span class="link-arrow" aria-hidden="true"></span></a></li>'
        for area in entries
    )


def concepts_section(base, *, service_page=False):
    target = "#estimate" if service_page else f"{base}{SERVICE}"
    label = "Ask about this approach" if service_page else "Explore design &amp; installation"
    buttons = "".join(
        f'<button type="button" aria-pressed="{str(i == 0).lower()}" data-concept="{key}">{label}</button>'
        for i, (key, label, _, _, _) in enumerate(CONCEPTS)
    )
    panels = "".join(
        f"""<article class="concept-panel" data-panel="{key}"{' hidden' if i else ''}>
  {image_frame(base, key, alt)}
  <div class="concept-story">
    <h3>{heading}</h3>
    <p>{description}</p>
    <a class="text-link" href="{target}">{label}<span class="link-arrow" aria-hidden="true"></span></a>
  </div>
</article>"""
        for i, (key, _, heading, description, alt) in enumerate(CONCEPTS)
    )
    return f"""
<section class="shell concepts-section" aria-labelledby="concepts-heading" data-concepts>
  <div class="editorial-heading">
    <h2 id="concepts-heading">Picture the possibilities.</h2>
    <p>Explore three ways to bring a Central Texas yard to life.</p>
  </div>
  <div class="concept-picker" role="group" aria-label="Choose a landscape concept" hidden>{buttons}</div>
  <div class="concept-display">{panels}</div>
</section>"""


def home():
    base = prefix("")
    content = f"""
<section class="home-hero" aria-labelledby="home-heading">
  <figure class="hero-visual">
    {picture(base, "hero", "An illustrated Hill Country landscape with a limestone path, native planting and a live oak", eager=True)}
    <figcaption>Landscape concept illustration</figcaption>
  </figure>
  <div class="shell hero-content">
    <h1 id="home-heading">A better place<br> to be outside.</h1>
    <p>Custom landscape design and installation in Georgetown and across the north Austin area.</p>
    <div class="hero-actions">
      {quote_link(style="button button-light")}
      <a class="text-link hero-link" href="#possibilities">Explore the possibilities<span class="link-arrow" aria-hidden="true"></span></a>
    </div>
  </div>
</section>
<div class="service-intro shell">
  <h2>Make the yard part of home.</h2>
  <div>
    <p>From a front yard that needs a fresh start to a backyard you want to spend time in, we bring the design and the build together around the way you live.</p>
    <a class="text-link" href="{base}{SERVICE}">See what we do<span class="link-arrow" aria-hidden="true"></span></a>
  </div>
</div>
<div id="possibilities">{concepts_section(base)}</div>
<section class="about-section" id="meet-conner" aria-labelledby="about-heading">
  <div class="shell about-inner">
    <div class="about-mark"><img src="{base}assets/groom-logo.webp" alt="Groom Landscape Designs. Your Plan or Ours." loading="lazy" decoding="async"></div>
    <div class="about-copy">
      <h2 id="about-heading">Meet Conner Groom.</h2>
      <p>Conner leads Groom Landscape Designs in Georgetown and works alongside the crew in the field. Start with a plan you’ve been thinking through or with a yard you know could be better. We’ll start by talking through the property and what you want it to become.</p>
      {quote_link("Talk about your project", "text-link")}
    </div>
  </div>
</section>
<section class="home-areas" aria-labelledby="home-areas-heading">
  <div class="shell home-areas-inner">
    <div>
      <h2 id="home-areas-heading">Rooted in Georgetown.</h2>
      <p>Explore our core service areas. For projects in Tarrytown, Lakeway, Steiner Ranch or <a href="{base}areas/cedar-park/">Cedar Park</a>, tell us about your location and plans so we can discuss fit.</p>
      <a class="text-link" href="{base}{AREA_HUB}">See all service areas<span class="link-arrow" aria-hidden="true"></span></a>
    </div>
    <ul class="area-link-list">{area_links(base, AREAS[:4])}</ul>
  </div>
</section>
{estimate_form()}"""
    document("", "Landscape Design & Installation in Georgetown, TX",
             "Groom Landscape Designs offers custom residential landscape design and installation in Georgetown and the north Austin area.", content)


def interior_intro(base, heading, intro, key, alt, breadcrumb=None):
    crumb = ""
    if breadcrumb:
        href, label, current = breadcrumb
        crumb = f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{href}">{label}</a><span aria-hidden="true">/</span><span aria-current="page">{current}</span></nav>'
    return f"""
<section class="interior-hero">
  <div class="shell interior-grid">
    <div class="interior-copy">
      {crumb}
      <h1>{heading}</h1>
      <p>{intro}</p>
      {quote_link()}
    </div>
    {image_frame(base, key, alt, "interior-image")}
  </div>
</section>"""


def service():
    route = SERVICE
    base = prefix(route)
    content = interior_intro(
        base, "Custom landscape design &amp; installation.",
        "A new layout can change how your whole yard feels. Groom helps Georgetown-area homeowners think through the space, plan the details and bring the landscape to life.",
        "stone", "Limestone steps and a planted garden pathway",
    )
    content += f"""
<section class="shell service-details" aria-labelledby="service-heading">
  <div class="editorial-heading">
    <h2 id="service-heading">What we can plan together.</h2>
    <p>Tell us what’s working, what gets in the way and how you want to use the space.</p>
  </div>
  <dl class="detail-list">
    <div><dt>Planting that fits the site</dt><dd>Plan the beds and planting around the sun, shade, existing trees and the look you want.</dd></div>
    <div><dt>Paths that connect the yard</dt><dd>Think through access, gathering spots and the hardscape that ties those spaces together.</dd></div>
    <div><dt>A plan for the whole space</dt><dd>Talk through how the existing yard, layout and materials can work together before the build.</dd></div>
  </dl>
  <a class="text-link" href="{base}{AREA_HUB}">Find your service area<span class="link-arrow" aria-hidden="true"></span></a>
</section>
{concepts_section(base, service_page=True)}
{estimate_form("Tell us about your property, what you want to change and how you hope to use the space.")}"""
    document(route, "Custom Landscape Design & Installation",
             "Explore custom residential landscape design and installation with Groom Landscape Designs of Georgetown.", content)


def service_areas():
    route = AREA_HUB
    base = prefix(route)
    content = interior_intro(
        base, "Landscapes close to home.",
        "Based in Georgetown, we focus on custom residential landscapes around the north Austin area. Tell us where you’re located and what you have in mind.",
        "planting", "Native plants and grasses surrounding a Hill Country garden path",
    )
    content += f"""
<section class="shell area-directory" aria-labelledby="directory-heading">
  <h2 id="directory-heading">Service areas</h2>
  <div class="directory-grid">
    <div><h3>Core service areas</h3><ul class="area-link-list">{area_links(base, AREAS[:4])}</ul></div>
    <div><h3>Additional areas</h3><ul class="area-link-list">{area_links(base, AREAS[4:])}</ul>
    <p>For Tarrytown, Lakeway and Steiner Ranch, share your location and plans so we can discuss fit. Larger projects in South Austin are considered individually.</p></div>
  </div>
</section>
{estimate_form("Share your project location and what you have in mind. We’ll use those details to start the conversation.")}"""
    document(route, "Service Areas",
             "Explore the Georgetown and greater north Austin service areas for Groom Landscape Designs.", content)


def area_page(area, index):
    name = escape(area["name"])
    route = f'areas/{area["slug"]}/'
    base = prefix(route)
    key, alt = (
        ("planting", "Native grasses and flowers beside a pale garden path"),
        ("living", "A limestone patio in filtered live-oak shade"),
        ("stone", "Textured limestone garden steps on a gentle slope"),
    )[index % 3]
    content = interior_intro(
        base, f"Landscape design in {name}.",
        escape(area["intro"]), key, alt, (f"{base}{AREA_HUB}", "Service areas", name),
    )
    details = "".join(
        f'<div><dt>{escape(detail["title"])}</dt><dd>{escape(detail["text"])}</dd></div>'
        for detail in area["details"]
    )
    content += f"""
<section class="shell area-detail" aria-labelledby="area-detail-heading">
  <h2 id="area-detail-heading">{escape(area["headline"])}.</h2>
  <dl class="detail-list">{details}</dl>
  <a class="text-link" href="{base}{SERVICE}">Explore design &amp; installation<span class="link-arrow" aria-hidden="true"></span></a>
</section>
{estimate_form(area["prompt"], area["name"])}"""
    document(route, f'Landscape Design & Installation in {area["name"]}',
             f'Explore custom residential landscape design and installation for your {area["name"]} property.', content)


if __name__ == "__main__":
    home()
    service()
    service_areas()
    for index, area in enumerate(AREAS):
        area_page(area, index)
    print(f"Wrote {3 + len(AREAS)} Groom review pages.")
