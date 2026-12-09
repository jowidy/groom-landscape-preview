"""Render the v02 Groom website from its shared layout and area copy."""

from html import escape
from json import loads
from pathlib import Path
from posixpath import relpath


REPO = Path(__file__).resolve().parents[1]
VERSION = REPO / "site" / "reviews" / "v02"
AREAS = loads((REPO / "design" / "v02" / "areas.json").read_text(encoding="utf-8"))
SERVICE = "services/landscape-design-installation/"
AREA_HUB = "areas/"
FACEBOOK = "https://www.facebook.com/p/Groom-Landscape-Designs-100093136226378/"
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
    responsive = ""
    if key == "hero":
        responsive = (f' srcset="{base}assets/hero-small.webp 820w, {base}assets/hero.webp 1672w"'
                      ' sizes="100vw"')
    return f'<img src="{base}assets/{key}.webp" alt="{escape(alt)}" {priority}{responsive}>'


def quote_link(label="Request an Estimate", style="button button-primary"):
    return f'<a class="{style}" href="#estimate">{label}</a>'


def site_header(base):
    return f"""
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand header-brand" href="{base}" aria-label="Groom Landscape Designs home">
      <img src="{base}assets/groom-logo-horizontal.png" alt="" width="520" height="120">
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
      <div class="mobile-nav">
        <button class="mobile-nav-button" type="button" aria-controls="mobile-links" aria-expanded="false" hidden>Menu <span aria-hidden="true"></span></button>
        <nav id="mobile-links" aria-label="Mobile navigation">
          <ul>
            <li><a href="{base}">Home</a></li>
            <li><a href="{base}{SERVICE}">Design &amp; installation</a></li>
            <li><a href="{base}{AREA_HUB}">Service areas</a></li>
            <li><a href="{base}#meet-conner">Meet Conner</a></li>
          </ul>
        </nav>
      </div>
    </div>
  </div>
</header>"""


def site_footer(base):
    return f"""
<footer class="site-footer">
  <div class="shell footer-inner">
    <div class="footer-brand">
      <a class="brand" href="{base}" aria-label="Groom Landscape Designs home">
        <img src="{base}assets/groom-logo-stacked-cream.png" alt="" width="440" height="330" loading="lazy" decoding="async">
      </a>
      <p>Georgetown, Texas</p>
    </div>
    <nav aria-label="Footer navigation">
      <a href="{base}{SERVICE}">Design &amp; installation</a>
      <a href="{base}{AREA_HUB}">Service areas</a>
      <a href="{base}#meet-conner">Meet Conner</a>
      <a href="{FACEBOOK}">Facebook</a>
    </nav>
    {quote_link(style="button button-light")}
  </div>
</footer>"""


def estimate_form(prompt="Share your project location and what you’d like to change.", location=""):
    return f"""
<section class="estimate-section" id="estimate" aria-labelledby="estimate-heading">
  <div class="shell estimate-inner">
    <div class="estimate-intro">
      <h2 id="estimate-heading">Let’s talk about your yard.</h2>
      <p>{escape(prompt)}</p>
      <p class="estimate-note">Have a question? <a href="{FACEBOOK}">Find us on Facebook</a>.</p>
    </div>
    <form class="estimate-form" aria-label="Request an Estimate" autocomplete="off" data-estimate>
      <div class="field">
        <label for="quote-name">Name</label>
        <input id="quote-name" aria-describedby="quote-name-error" data-required-message="Enter your name." required>
        <p class="field-error" id="quote-name-error"></p>
      </div>
      <div class="field">
        <label for="quote-email">Email</label>
        <input id="quote-email" type="email" aria-describedby="quote-email-error" data-required-message="Enter your email address." required>
        <p class="field-error" id="quote-email-error"></p>
      </div>
      <div class="field">
        <label for="quote-location">Project town or ZIP</label>
        <input id="quote-location" value="{escape(location)}" aria-describedby="quote-location-error" data-required-message="Enter the project town or ZIP." required>
        <p class="field-error" id="quote-location-error"></p>
      </div>
      <div class="field">
        <label for="quote-phone">Phone <span>(optional)</span></label>
        <input id="quote-phone" type="tel">
      </div>
      <div class="field field-wide">
        <label for="quote-focus">What are you interested in? <span>(optional)</span></label>
        <select id="quote-focus">
          <option value="">Choose an option</option>
          <option value="full-yard">Full yard redesign</option>
          <option value="planting">Planting and beds</option>
          <option value="stone">Stonework and paths</option>
          <option value="living">Outdoor living areas</option>
          <option value="unsure">Still deciding</option>
        </select>
        <p class="focus-status" role="status"></p>
      </div>
      <div class="field field-wide">
        <label for="quote-project">Tell us about your project</label>
        <textarea id="quote-project" rows="3" aria-describedby="quote-project-error" data-required-message="Describe what you’d like to change." required></textarea>
        <p class="field-error" id="quote-project-error"></p>
      </div>
      <div class="estimate-action field-wide">
        <button class="button button-primary" type="submit">Request an Estimate</button>
        <p class="form-error" role="alert"></p>
        <div class="form-result">
          <p class="form-status" role="status"></p>
          <a class="form-contact" href="{FACEBOOK}" hidden>Contact Groom on Facebook</a>
        </div>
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
  <link rel="icon" type="image/png" href="{base}assets/groom-oak-icon.png" sizes="64x64">
  <link rel="stylesheet" href="{base}assets/groom.css">
  <script src="{base}assets/groom.js" defer></script>
</head>
<body>
{site_header(base)}
<main id="main" tabindex="-1">{content}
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
</figure>"""


def area_links(base, entries):
    return "".join(
        f'<li><a href="{base}areas/{area["slug"]}/">{escape(area["name"])}'
        '<span class="link-arrow" aria-hidden="true"></span></a></li>'
        for area in entries
    )


def concepts_section(base):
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
    <a class="text-link" href="#estimate" data-apply-concept="{key}">Add this idea to my estimate<span class="link-arrow" aria-hidden="true"></span></a>
  </div>
</article>"""
        for i, (key, _, heading, description, alt) in enumerate(CONCEPTS)
    )
    return f"""
<section class="shell concepts-section" aria-labelledby="concepts-heading" data-concepts>
  <div class="editorial-heading">
    <h2 id="concepts-heading">What would you change?</h2>
    <p>Explore planting, stonework and outdoor living. Carry an idea into your estimate request if it fits your yard.</p>
  </div>
  <div class="concept-picker" role="group" aria-label="Explore landscaping ideas" hidden>{buttons}</div>
  <div class="concept-display">{panels}</div>
</section>"""


def project_start(base):
    return f"""
<section class="how-section" id="what-to-expect" aria-labelledby="how-heading">
  <div class="shell">
    <div class="editorial-heading">
      <h2 id="how-heading">How a project starts</h2>
      <p>Bring a sketch, a few photos or a list of things you’d like to fix.</p>
    </div>
    <ol class="project-steps">
      <li><h3>Tell us about the yard</h3><p>Share the town, what gets in the way today and how you want to use the space.</p></li>
      <li><h3>Talk through the options</h3><p>Discuss what’s already there, how sun and water affect the yard, and what should change.</p></li>
      <li><h3>Agree on the work</h3><p>Use that conversation to decide what belongs in the design and installation.</p></li>
    </ol>
    <a class="text-link" href="{base}{SERVICE}">Explore design &amp; installation<span class="link-arrow" aria-hidden="true"></span></a>
  </div>
</section>"""


def estimate_questions(base):
    return f"""
<section class="shell questions-section" aria-labelledby="questions-heading">
  <div class="questions-heading">
    <h2 id="questions-heading">Before you ask for an estimate</h2>
    <a class="text-link" href="#estimate">Start an estimate<span class="link-arrow" aria-hidden="true"></span></a>
  </div>
  <div class="questions">
    <details><summary>Do I need a finished landscape plan?</summary><p>You can bring a plan you already have or tell us what you want to change. Include any features you want to keep.</p></details>
    <details><summary>Do you work in my area?</summary><p>We’re based in Georgetown. Tell us your town or ZIP and what you have in mind so we can let you know if we can help. <a href="{base}{AREA_HUB}">See service areas</a>.</p></details>
    <details><summary>What should I include in the request?</summary><p>Include your town or ZIP, a way to reach you and what you’d like to change. A detail like a shady corner or a path that floods helps us understand the property.</p></details>
  </div>
</section>"""


def home():
    base = prefix("")
    content = f"""
<section class="home-hero" aria-labelledby="home-heading">
  <figure class="hero-visual">
    {picture(base, "hero", "Hill Country landscape with a limestone path, native planting and a live oak", eager=True)}
  </figure>
  <div class="shell hero-content">
    <h1 id="home-heading">Landscape design<br> &amp; installation.</h1>
    <p>Custom residential landscapes from a Georgetown, Texas team.</p>
    <div class="hero-actions">
      {quote_link(style="button button-light")}
      <a class="text-link hero-link" href="#what-to-expect">See how it works<span class="link-arrow" aria-hidden="true"></span></a>
    </div>
  </div>
</section>
{project_start(base)}
<div id="possibilities">{concepts_section(base)}</div>
<section class="about-section" id="meet-conner" aria-labelledby="about-heading">
  <div class="shell about-inner">
    <div class="about-copy">
      <h2 id="about-heading">Meet Conner Groom.</h2>
      <p>Landscaping runs in Conner’s family. His great-grandfather ran a landscape company, his grandfather owned a plant nursery, and his dad was a landscape architect. Conner grew up around the work and spent four years working alongside his dad.</p>
      <p>These days, Conner leads Groom Landscape Designs and still works out in the field with his crew. He wants you to know who’s behind the work and feel comfortable talking with him about what you have in mind for your yard.</p>
      {quote_link("Talk about your project", "text-link")}
    </div>
    <figure class="about-portrait">
      <img src="{base}assets/conner-groom-family.webp" alt="Conner Groom with his family outdoors" width="1040" height="1041" loading="lazy" decoding="async">
    </figure>
  </div>
</section>
<section class="home-areas" aria-labelledby="home-areas-heading">
  <div class="shell home-areas-inner">
    <div>
      <img class="area-oak" src="{base}assets/groom-oak-cream.png" alt="" width="256" height="128" loading="lazy" decoding="async">
      <h2 id="home-areas-heading">Rooted in Georgetown.</h2>
      <p>Planning a project near Georgetown? Tell us where your yard is and what you’d like to change. If you’re in Tarrytown, Lakeway, Steiner Ranch or <a href="{base}areas/cedar-park/">Cedar Park</a>, we’d be glad to hear what you have in mind.</p>
      <a class="text-link" href="{base}{AREA_HUB}">See all service areas<span class="link-arrow" aria-hidden="true"></span></a>
    </div>
    <ul class="area-link-list">{area_links(base, AREAS[:4])}</ul>
  </div>
</section>
{estimate_questions(base)}
{estimate_form()}"""
    document("", "Landscape Design & Installation in Georgetown, TX",
             "Custom residential landscape design and installation from Groom Landscape Designs, based in Georgetown, Texas.", content)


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
        "Groom is based in Georgetown and designs and builds custom residential landscapes. Tell us what you want to keep and how you’d like to use the finished space.",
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
  <a class="text-link" href="{base}{AREA_HUB}">See service areas<span class="link-arrow" aria-hidden="true"></span></a>
</section>
{concepts_section(base)}
{estimate_questions(base)}
{estimate_form("Tell us what you want to change. Include your town or ZIP and a few details about your yard.")}"""
    document(route, "Custom Landscape Design & Installation",
             "Explore custom residential landscape design and installation with Groom Landscape Designs of Georgetown.", content)


def service_areas():
    route = AREA_HUB
    base = prefix(route)
    content = interior_intro(
        base, "Landscapes close to home.",
        "We’re based in Georgetown. Tell us where your project is and what you have in mind, and we’ll let you know if we can help.",
        "planting", "Native plants and grasses surrounding a Hill Country garden path",
    )
    content += f"""
<section class="shell area-directory" aria-labelledby="directory-heading">
  <h2 id="directory-heading">Explore by location</h2>
  <ul class="area-link-list directory-grid">{area_links(base, AREAS)}</ul>
  <p class="directory-note">Have a project in Tarrytown, Lakeway or Steiner Ranch? Tell us what you have in mind. For South Austin, get in touch to discuss a larger landscape project.</p>
</section>
{estimate_form("Share your town or ZIP and what you’d like to change about your yard.")}"""
    document(route, "Service Areas",
             "Explore locations near Georgetown and ask Groom Landscape Designs about your landscape project.", content)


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
        base, f"Planning a landscape in {name}?",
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
  <div class="area-actions">
    <a class="text-link" href="{base}{SERVICE}">Explore design &amp; installation<span class="link-arrow" aria-hidden="true"></span></a>
    <a class="text-link" href="{base}{AREA_HUB}">See all service areas</a>
  </div>
</section>
{estimate_form(area["prompt"], area["name"])}"""
    document(route, f'Planning a Landscape in {area["name"]}',
             f'Planning a landscape in {area["name"]}? Find ideas for your yard and tell Groom Landscape Designs what you have in mind.', content)


if __name__ == "__main__":
    home()
    service()
    service_areas()
    for index, area in enumerate(AREAS):
        area_page(area, index)
    print(f"Wrote {3 + len(AREAS)} Groom review pages.")
