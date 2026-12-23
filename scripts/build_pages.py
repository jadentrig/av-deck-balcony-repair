#!/usr/bin/env python3
"""Generate the static HTML pages for Antelope Valley Deck & Balcony Repair."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "/av-deck-balcony-repair"
ORIGIN = "https://jadentrig.github.io/av-deck-balcony-repair"
UPDATED = "2026-12-23"

NAV = [
    ("/", "Home"),
    ("/services/", "Services"),
    ("/palmdale/", "Palmdale"),
    ("/lancaster/", "Lancaster"),
    ("/cost-guide/", "Cost guide"),
    ("/quote/", "Get a quote"),
]


def href(path: str) -> str:
    if path.startswith("http") or path.startswith("#"):
        return path
    if not path.startswith("/"):
        path = "/" + path
    if path == "/":
        return BASE + "/"
    return BASE + path


def canonical(path: str) -> str:
    if path == "/":
        return ORIGIN + "/"
    return ORIGIN + path


def nav_html(current: str) -> str:
    items = []
    for path, label in NAV:
        current_attr = ' aria-current="page"' if path == current else ""
        extra = ' class="btn"' if path == "/quote/" else ""
        items.append(f'<a href="{href(path)}"{current_attr}{extra}>{label}</a>')
    return "\n        ".join(items)


def faq_schema(faqs: list[tuple[str, str]]) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }


def service_schema(name: str, description: str, path: str) -> dict:
    return {
        "@type": "Service",
        "name": name,
        "description": description,
        "url": canonical(path),
        "serviceType": "Deck and balcony repair referral",
        "areaServed": [
            {"@type": "City", "name": "Palmdale", "containedInPlace": {"@type": "State", "name": "California"}},
            {"@type": "City", "name": "Lancaster", "containedInPlace": {"@type": "State", "name": "California"}},
        ],
        "provider": {
            "@type": "Organization",
            "name": "Antelope Valley Deck & Balcony Repair",
            "url": ORIGIN + "/",
            "description": "A referral service that connects Palmdale and Lancaster homeowners, landlords, and HOAs with independent local contractors. This site is not a licensed contractor.",
        },
    }


def page(
    *,
    path: str,
    title: str,
    description: str,
    body: str,
    current: str | None = None,
    schemas: list[dict] | None = None,
    extra_js: list[str] | None = None,
) -> str:
    current = current if current is not None else path
    graph = [
        {
            "@type": "WebSite",
            "name": "Antelope Valley Deck & Balcony Repair",
            "url": ORIGIN + "/",
        },
        {
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": canonical(path),
        },
    ]
    if schemas:
        graph.extend(schemas)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2)
    scripts = [
        f'<script src="{href("/js/config.js")}"></script>',
        f'<script src="{href("/js/site.js")}"></script>',
    ]
    for src in extra_js or []:
        scripts.append(f'<script src="{href(src)}"></script>')
    script_html = "\n  ".join(scripts)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical(path)}">
  <link rel="icon" href="{href("/favicon.svg")}" type="image/svg+xml">
  <link rel="stylesheet" href="{href("/css/site.css")}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical(path)}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_US">
  <script type="application/ld+json">
{ld}
  </script>
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <div class="disclosure-bar">
    <div class="wrap">Referral service: this site connects you with independent local contractors. It is not a licensed contractor and does not perform the repair. <a href="{href("/about/")}">How referrals work</a></div>
  </div>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="{href("/")}">
        <svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="12" fill="#3d2a1f"/><rect x="8" y="14" width="48" height="8" rx="1.5" fill="#d7a15a"/><rect x="8" y="26" width="48" height="8" rx="1.5" fill="#c4843d"/><rect x="8" y="38" width="48" height="8" rx="1.5" fill="#d7a15a"/><rect x="14" y="12" width="3" height="38" fill="#8a5a32"/><rect x="47" y="12" width="3" height="38" fill="#8a5a32"/></svg>
        <span>AV Deck &amp; Balcony Repair<small>Palmdale &amp; Lancaster</small></span>
      </a>
      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" data-nav aria-label="Site">
        {nav_html(current)}
      </nav>
    </div>
  </header>
  <main id="content" class="wrap">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <h2>Antelope Valley Deck &amp; Balcony Repair</h2>
        <p>A local referral guide for deck and balcony repair in Palmdale and Lancaster, California. No contractor license, street address, or phone number is published on this site.</p>
      </div>
      <div>
        <h2>Repair pages</h2>
        <ul>
          <li><a href="{href("/services/board-replacement/")}">Board replacement</a></li>
          <li><a href="{href("/services/railings-stairs/")}">Railings and stairs</a></li>
          <li><a href="{href("/services/structural-repair/")}">Structural repair</a></li>
          <li><a href="{href("/services/composite-decks/")}">Composite decks</a></li>
          <li><a href="{href("/services/balcony-sb721-sb326/")}">Balcony SB 721 / SB 326</a></li>
        </ul>
      </div>
      <div>
        <h2>Site</h2>
        <ul>
          <li><a href="{href("/about/")}">About and disclosure</a></li>
          <li><a href="{href("/privacy/")}">Privacy</a></li>
          <li><a href="{href("/contact/")}">Contact</a></li>
          <li><a href="{href("/quote/")}">Quote request</a></li>
        </ul>
      </div>
    </div>
  </footer>
  {script_html}
</body>
</html>
"""


def quote_form(compact: bool = False) -> str:
    desc_rows = "5" if compact else "7"
    return f"""<form class="quote-card" data-quote-form action="https://api.web3forms.com/submit" method="post">
      <h2>{"Fast quote request" if compact else "Request a local quote"}</h2>
      <p class="muted">Tell us what is failing. If you send this form, your details can be shared with an independent local contractor. This site does not perform the work.</p>
      <input type="hidden" name="access_key" value="">
      <input type="hidden" name="subject" value="AV deck repair quote request">
      <input type="hidden" name="from_name" value="AV Deck &amp; Balcony Repair">
      <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off">
      <label>Project type
        <select name="project_type" required>
          <option value="">Choose one</option>
          <option>Deck board replacement</option>
          <option>Railing or stair repair</option>
          <option>Structural deck repair</option>
          <option>Composite deck repair</option>
          <option>Balcony repair</option>
          <option>SB 721 / SB 326 inspection repairs</option>
          <option>Not sure yet</option>
        </select>
      </label>
      <label>City
        <select name="city" required>
          <option value="">Choose one</option>
          <option>Palmdale</option>
          <option>Lancaster</option>
          <option>Quartz Hill</option>
          <option>Rosamond</option>
          <option>Other Antelope Valley</option>
        </select>
      </label>
      <label>Brief description
        <textarea name="description" required maxlength="2000" rows="{desc_rows}" placeholder="What is loose, cracked, soft, or failing? About how large is the deck or balcony?"></textarea>
      </label>
      <label>Name
        <input name="name" required maxlength="120" autocomplete="name">
      </label>
      <label>Phone
        <input name="phone" type="tel" maxlength="40" autocomplete="tel">
      </label>
      <label>Email
        <input name="email" type="email" maxlength="160" autocomplete="email">
      </label>
      <p class="fineprint">Add a phone number, an email, or both.</p>
      {"" if compact else '''<label>ZIP code
        <input name="zip" maxlength="10" inputmode="numeric" autocomplete="postal-code">
      </label>
      <label>Rough size
        <input name="size" maxlength="80" placeholder="Example: 12 by 16 ft deck, 8 stair treads">
      </label>
      <label>Photo link (optional)
        <input name="photo_link" type="url" maxlength="400" placeholder="https://">
      </label>
      <label>Best time to reach you
        <input name="best_time" maxlength="80" placeholder="Weekday evenings, Saturday morning">
      </label>'''}
      <label class="checkbox">
        <input type="checkbox" name="consent" value="yes" required>
        <span>I agree to be contacted about this request and to have my name, contact details, city, and project notes shared with an independent local contractor who may quote the work. I understand Antelope Valley Deck &amp; Balcony Repair is a referral service, not the contractor performing the repair.</span>
      </label>
      <button class="btn" type="submit">Send quote request</button>
      <p class="form-status" data-form-status role="status"></p>
    </form>"""


HOME_FAQS = [
    (
        "Is this a deck contractor?",
        "No. Antelope Valley Deck & Balcony Repair is a referral service. It publishes local repair notes and can pass a quote request to an independent contractor. The contractor is the one who inspects, bids, and performs the work.",
    ),
    (
        "Why do Palmdale and Lancaster decks fail differently than coastal decks?",
        "The Antelope Valley is high desert. Strong UV, dry air, and hot summers dry and check wood. Winter nights can drop below freezing. Irrigation overspray and rare hard rain still wet ledgers, posts, and stair stringers, so rot shows up where water sits even though the climate is dry.",
    ),
    (
        "How much does deck board replacement cost in Palmdale or Lancaster?",
        "Published local cost pages commonly put deck board replacement around $1,000 to $2,500. Structural repairs are commonly listed around $2,500 to $5,000. Those are planning ranges, not a bid for your deck.",
    ),
    (
        "Do I need a permit?",
        "Cosmetic board swaps sometimes stay simple. Structural work, ledger repairs, stairs, and railing replacements often need a permit from the City of Palmdale or the City of Lancaster. HOAs may also require architectural approval. The contractor who takes the job should confirm current local rules.",
    ),
    (
        "What are SB 721 and SB 326?",
        "They are California inspection laws for certain exterior elevated wood elements on multi-unit buildings. SB 721 covers many apartment buildings with three or more units. SB 326 covers many condominium HOAs. Single-family backyard decks are usually outside those inspection programs, but the same dry-rot and flashing problems still matter.",
    ),
]


def write(path: str, html: str) -> None:
    target = ROOT / path.lstrip("/")
    if path.endswith("/"):
        target = target / "index.html"
    elif path == "/":
        target = ROOT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    print("wrote", target.relative_to(ROOT))


def home() -> None:
    faqs = HOME_FAQS
    faq_html = "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs
    )
    body = f"""
    <section class="hero">
      <div class="hero-copy">
        <p class="kicker">Palmdale · Lancaster · Antelope Valley</p>
        <h1>Deck and balcony repair in Palmdale and Lancaster</h1>
        <p class="lede">High-desert sun, dry wood, and worn framing are hard on Antelope Valley decks. Loose boards, checked rails, soft stair stringers, and leaking ledgers show up fast. This site explains the common failures and can connect your quote request with an independent local contractor.</p>
        <div class="hero-actions">
          <a class="btn" href="{href("/quote/")}">Request a quote</a>
          <a class="btn btn-secondary" href="{href("/cost-guide/")}">See local cost ranges</a>
        </div>
        <p class="fineprint">Form-only at launch. No phone number is listed on this site.</p>
      </div>
      {quote_form(compact=True)}
    </section>

    <section class="section">
      <h2>What the high desert does to a deck</h2>
      <div class="grid-3">
        <article class="card service-card">
          <h3>UV and drying</h3>
          <p>Palmdale and Lancaster summers bake unprotected wood. Boards cup, crack, and pull fasteners. A finish that lasted on the coast often fails sooner here.</p>
        </article>
        <article class="card service-card">
          <h3>Water where it sits</h3>
          <p>The climate is dry, but sprinklers, swamp-cooler overflow, and winter storms still wet ledger flashing, post bases, and stair cuts. That is where dry rot starts.</p>
        </article>
        <article class="card service-card">
          <h3>Framing and connections</h3>
          <p>Once boards come up, joists, beams, hangers, and the ledger tell the real story. Soft framing is a structural repair, not a stain job.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <h2>Repair services</h2>
      <div class="service-grid">
        <article class="service-card"><h3><a href="{href("/services/board-replacement/")}">Board replacement</a></h3><p>Split, cupped, or spongy deck boards, including fastener upgrades.</p></article>
        <article class="service-card"><h3><a href="{href("/services/railings-stairs/")}">Railings and stairs</a></h3><p>Loose rails, failed posts, worn treads, and unsafe stair geometry.</p></article>
        <article class="service-card"><h3><a href="{href("/services/structural-repair/")}">Structural repair</a></h3><p>Joists, beams, posts, ledgers, and connections that carry the deck.</p></article>
        <article class="service-card"><h3><a href="{href("/services/composite-decks/")}">Composite decks</a></h3><p>Loose clips, heat movement, stained boards, and hidden frame issues.</p></article>
        <article class="service-card"><h3><a href="{href("/services/balcony-sb721-sb326/")}">Balcony repairs</a></h3><p>Waterproofing, railings, and SB 721 / SB 326 inspection repairs.</p></article>
        <article class="service-card"><h3><a href="{href("/services/")}">All services</a></h3><p>See how the repair types differ before you request a quote.</p></article>
      </div>
    </section>

    <section class="section">
      <h2>Service area</h2>
      <div class="city-grid">
        <article class="city-card"><h3><a href="{href("/palmdale/")}">Palmdale deck repair</a></h3><p>Tract-home decks, HOA rules, and City of Palmdale permit questions for structural work.</p></article>
        <article class="city-card"><h3><a href="{href("/lancaster/")}">Lancaster deck repair</a></h3><p>North-valley sun exposure, older wood stairs, and City of Lancaster inspection notes.</p></article>
      </div>
      <p class="muted">Nearby Antelope Valley communities such as Quartz Hill and Rosamond can use the same quote form. A contractor still has to confirm they serve the address.</p>
    </section>

    <section class="section">
      <h2>Planning ranges</h2>
      <p>Published Palmdale cost pages commonly list deck board replacement at <strong>$1,000–$2,500</strong> and structural repairs at <strong>$2,500–$5,000</strong>. Use the <a href="{href("/cost-guide/")}">cost guide and estimate calculator</a> for a planning range, then get a contractor to look at the framing.</p>
    </section>

    <section class="section faq">
      <h2>Questions homeowners ask first</h2>
      {faq_html}
    </section>
"""
    write(
        "/",
        page(
            path="/",
            title="Deck & Balcony Repair in Palmdale & Lancaster | Antelope Valley",
            description="Local deck and balcony repair guide for Palmdale and Lancaster. High-desert wood damage, cost ranges, and a quote request that can be sent to an independent local contractor.",
            body=body,
            schemas=[
                service_schema(
                    "Deck and balcony repair referral in Palmdale and Lancaster",
                    "Referral service for deck board replacement, railings, stairs, structural repair, composite decks, and balcony repairs in the Antelope Valley.",
                    "/",
                ),
                faq_schema(faqs),
            ],
            extra_js=["/js/quote.js"],
        ),
    )


def city_page(city: str, path: str, extra: str) -> None:
    other = "Lancaster" if city == "Palmdale" else "Palmdale"
    other_path = "/lancaster/" if city == "Palmdale" else "/palmdale/"
    faqs = [
        (
            f"Do I need a permit for deck repair in {city}?",
            f"Board replacement that does not change the structure is often simpler than a rebuild. Ledger, stair, railing, and framing repairs frequently need a permit from the City of {city}. Confirm current rules with the city and with the contractor who would do the work.",
        ),
        (
            f"Why is my {city} deck cracking if it rarely rains?",
            "High-desert UV and dry air pull moisture out of wood. Boards check and cup even when rot is limited. Irrigation and brief storms still wet connections, so both drying damage and hidden water damage show up on the same deck.",
        ),
        (
            "Can this website send someone to my house?",
            "The quote form can pass your request to an independent local contractor. This website does not employ a crew and does not guarantee that a contractor will accept the job.",
        ),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / {city}</p>
    <header class="page-hero prose">
      <p class="kicker">{city}, California</p>
      <h1>Deck repair in {city}</h1>
      <p class="lede">A local guide to wood-deck and balcony problems in {city}, written for high-desert sun, dry framing, and the repair questions that come up before a contractor visit.</p>
    </header>
    <article class="prose">
      <p>{city} sits in the Antelope Valley, a high-desert basin north of the San Gabriel Mountains. Summer UV is hard on unprotected lumber. Winter nights can freeze. Wind drives dust into checks and fastener holes. That combination ages a wood deck faster than many owners expect, especially if the last stain or sealer has worn off.</p>
      {extra}
      <h2>Common {city} deck problems</h2>
      <ul>
        <li>Checked, splintered, or cupped walking boards on south- and west-facing decks</li>
        <li>Popped nails and loose screws after seasonal wood movement</li>
        <li>Soft spots at the ledger, where missing or failed flashing lets water into the house rim</li>
        <li>Wobbly guard posts and stair stringers that have dried, split, or taken irrigation spray</li>
        <li>Composite boards that have loosened at hidden fasteners after heat cycles</li>
      </ul>
      <h2>HOA and permit notes</h2>
      <p>Many {city} neighborhoods use HOA architectural rules for visible changes such as railing style, stain color, or composite conversions. Structural repairs, new stairs, and ledger work often need a city permit. This site cannot approve either one. Ask the contractor who bids the job to confirm current City of {city} requirements and any HOA packet.</p>
      <h2>Nearby pages</h2>
      <p>See <a href="{href("/services/")}">repair services</a>, the <a href="{href("/cost-guide/")}">cost guide</a>, and <a href="{href(other_path)}">{other} deck repair</a>. When you are ready, send a <a href="{href("/quote/")}">quote request</a>.</p>
    </article>
    <section class="section faq">
      <h2>{city} deck repair questions</h2>
      {faq_html}
    </section>
    <p class="cta-row"><a class="btn" href="{href("/quote/")}">Request a {city} quote</a></p>
"""
    write(
        path,
        page(
            path=path,
            title=f"Deck Repair in {city}, CA | Antelope Valley Guide",
            description=f"Deck and balcony repair notes for {city}, CA: high-desert UV damage, dry rot at ledgers, HOA and permit questions, and a referral quote request.",
            body=body,
            current=path,
            schemas=[
                service_schema(
                    f"Deck repair referral in {city}",
                    f"Referral information for deck and balcony repair in {city}, California.",
                    path,
                ),
                faq_schema(faqs),
            ],
        ),
    )


def services_index() -> None:
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / Services</p>
    <header class="page-hero prose">
      <p class="kicker">Repair types</p>
      <h1>Deck and balcony repair services</h1>
      <p class="lede">These pages describe the work an independent local contractor may quote. Antelope Valley Deck &amp; Balcony Repair does not perform the repairs.</p>
    </header>
    <div class="service-grid">
      <article class="service-card"><h3><a href="{href("/services/board-replacement/")}">Board replacement</a></h3><p>Replace failed walking boards and reset fasteners after UV checking and cupping.</p></article>
      <article class="service-card"><h3><a href="{href("/services/railings-stairs/")}">Railings and stairs</a></h3><p>Guards, posts, treads, and stringers that people lean on and walk every day.</p></article>
      <article class="service-card"><h3><a href="{href("/services/structural-repair/")}">Structural repair</a></h3><p>Ledgers, joists, beams, posts, and hardware that keep the deck attached and level.</p></article>
      <article class="service-card"><h3><a href="{href("/services/composite-decks/")}">Composite decks</a></h3><p>Heat movement, clip systems, surface wear, and the wood frame under composite boards.</p></article>
      <article class="service-card"><h3><a href="{href("/services/balcony-sb721-sb326/")}">Balcony SB 721 / SB 326</a></h3><p>Inspection-driven repairs for many apartments, condos, and HOAs.</p></article>
    </div>
    <section class="section prose">
      <h2>How to use these pages</h2>
      <p>Start with the symptom: a spongy board, a loose rail, a sagging corner, or a balcony inspection report. Then read the matching page and the <a href="{href("/cost-guide/")}">cost guide</a>. A quote still depends on access, height, material, and what the framing looks like after boards come up.</p>
    </section>
"""
    write(
        "/services/",
        page(
            path="/services/",
            title="Deck Repair Services in Palmdale & Lancaster",
            description="Deck board replacement, railing and stair repair, structural deck repair, composite decks, and balcony SB 721 / SB 326 repairs in the Antelope Valley.",
            body=body,
            schemas=[
                service_schema(
                    "Antelope Valley deck and balcony repair services",
                    "Overview of deck and balcony repair types that independent local contractors may quote in Palmdale and Lancaster.",
                    "/services/",
                )
            ],
        ),
    )


def service_page(path: str, title: str, h1: str, description: str, article: str, faqs: list[tuple[str, str]]) -> None:
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / <a href="{href("/services/")}">Services</a> / {h1}</p>
    <header class="page-hero prose">
      <p class="kicker">Palmdale and Lancaster</p>
      <h1>{h1}</h1>
      <p class="lede">{description}</p>
    </header>
    <article class="prose">
      {article}
      <p>This page is educational. A licensed contractor has to inspect the deck or balcony before anyone treats a range as a price. Send a <a href="{href("/quote/")}">quote request</a> if you want to be connected with an independent local contractor.</p>
    </article>
    <section class="section faq">
      <h2>Questions</h2>
      {faq_html}
    </section>
"""
    write(
        path,
        page(
            path=path,
            title=title,
            description=description,
            body=body,
            current="/services/",
            schemas=[service_schema(h1, description, path), faq_schema(faqs)],
        ),
    )


def cost_guide() -> None:
    faqs = [
        (
            "How much does deck repair cost in Palmdale?",
            "Published local pages commonly list deck board replacement around $1,000 to $2,500 and structural repairs around $2,500 to $5,000. Full replacement is a different, larger project. Your bid depends on size, height, access, and what the framing looks like.",
        ),
        (
            "Is the calculator a quote?",
            "No. The calculator returns a planning range from those published bands and a few size and extent adjustments. It is not a contractor bid and not a promise that a local crew will take the job at that price.",
        ),
        (
            "Why can two similar decks cost different amounts?",
            "A ground-level platform with easy access is simpler than a second-story deck with a damaged ledger, tight side yards, or HOA finish rules. Hidden rot often appears only after boards come up.",
        ),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / Cost guide</p>
    <header class="page-hero prose">
      <p class="kicker">Palmdale and Lancaster planning ranges</p>
      <h1>Deck repair cost guide</h1>
      <p class="lede">Use these published ranges to budget. They are not bids. A contractor still has to see the deck.</p>
    </header>
    <article class="prose">
      <p>Local cost pages for Palmdale commonly list <strong>deck board replacement at $1,000–$2,500</strong> and <strong>structural repairs at $2,500–$5,000</strong>. One published Palmdale average for deck repair sits near $1,887. Full deck replacement is a larger project; one contractor cost tool has listed a Palmdale full replacement around $15,700–$31,400. Those figures come from public cost pages, not from jobs booked through this site.</p>
      <table class="price-table">
        <thead>
          <tr><th>Repair</th><th>Planning range</th><th>What usually moves the price</th></tr>
        </thead>
        <tbody>
          <tr>
            <td data-label="Repair">Board replacement</td>
            <td data-label="Planning range">$1,000–$2,500</td>
            <td data-label="What usually moves the price">How many boards failed, wood vs composite, fastener condition, and whether joists underneath are still sound.</td>
          </tr>
          <tr>
            <td data-label="Repair">Structural repair</td>
            <td data-label="Planning range">$2,500–$5,000</td>
            <td data-label="What usually moves the price">Ledger flashing, joist or beam replacement, post bases, height, and permit or inspection needs.</td>
          </tr>
          <tr>
            <td data-label="Repair">Full replacement</td>
            <td data-label="Planning range">Often well above repair bands</td>
            <td data-label="What usually moves the price">Size, material, stairs, railings, demolition, and engineering if the original deck was undersized.</td>
          </tr>
        </tbody>
      </table>
      <p class="fineprint">Sources for the repair bands: published Palmdale deck cost pages summarized in local research for this project, including palmdaledecks.com figures of $1,000–$2,500 for board replacement and $2,500–$5,000 for structural repair. Aqualityassured has listed an average Palmdale deck repair near $1,887. Contractor+ has listed a Palmdale full replacement around $15.7k–$31.4k. Recheck current prices before you budget a job.</p>
    </article>

    <section class="section calc">
      <h2>Quick repair estimate range calculator</h2>
      <p class="muted">Choose the closest repair type, size, and extent. The result is a planning range for Palmdale or Lancaster, not a quote.</p>
      <form data-estimate-form>
        <label>Repair type
          <select name="repairType">
            <option value="boards">Board replacement</option>
            <option value="railings">Railings or stairs</option>
            <option value="structural">Structural repair</option>
            <option value="composite">Composite deck repair</option>
            <option value="balcony">Balcony repair</option>
          </select>
        </label>
        <label>Approximate size
          <select name="size">
            <option value="small">Small: under about 150 sq ft, or a short stair run</option>
            <option value="medium" selected>Medium: about 150–300 sq ft</option>
            <option value="large">Large: more than about 300 sq ft, or several areas</option>
          </select>
        </label>
        <label>Extent of damage
          <select name="extent">
            <option value="localized">Localized: a few boards, one rail, or one soft spot</option>
            <option value="moderate" selected>Moderate: a walking surface or several connections</option>
            <option value="widespread">Widespread: many boards plus framing or waterproofing</option>
          </select>
        </label>
      </form>
      <div class="calc-result" data-estimate-result></div>
    </section>

    <section class="section faq">
      <h2>Cost questions</h2>
      {faq_html}
    </section>
    <p class="cta-row"><a class="btn" href="{href("/quote/")}">Ask for a contractor quote</a></p>
"""
    write(
        "/cost-guide/",
        page(
            path="/cost-guide/",
            title="Deck Repair Cost in Palmdale & Lancaster | Estimate Range",
            description="Palmdale and Lancaster deck repair cost guide with $1,000–$2,500 board replacement and $2,500–$5,000 structural repair ranges, plus a quick estimate calculator.",
            body=body,
            schemas=[
                service_schema(
                    "Deck repair cost guide for Palmdale and Lancaster",
                    "Planning ranges and a calculator for deck repair costs in the Antelope Valley.",
                    "/cost-guide/",
                ),
                faq_schema(faqs),
            ],
            extra_js=["/js/estimate.js"],
        ),
    )


def quote_page() -> None:
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / Quote</p>
    <header class="page-hero prose">
      <p class="kicker">Referral request</p>
      <h1>Get a deck or balcony repair quote</h1>
      <p class="lede">Send the project type, city, and a short description. If the form is active, those details can be shared with an independent local contractor. This site does not perform the repair.</p>
    </header>
    {quote_form(compact=False)}
    <p class="fineprint">Until a Web3Forms access key is pasted into the site config, the form will not send. No phone number or email address is published here.</p>
"""
    write(
        "/quote/",
        page(
            path="/quote/",
            title="Request a Deck Repair Quote | Palmdale & Lancaster",
            description="Quote request form for deck and balcony repair in Palmdale and Lancaster. Consent is required before details are shared with an independent local contractor.",
            body=body,
            extra_js=["/js/quote.js"],
            schemas=[
                service_schema(
                    "Deck repair quote referral",
                    "Quote request form that can connect Antelope Valley homeowners with an independent local contractor.",
                    "/quote/",
                )
            ],
        ),
    )


def about() -> None:
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / About</p>
    <header class="page-hero prose">
      <p class="kicker">Disclosure</p>
      <h1>About this referral service</h1>
      <p class="lede">Antelope Valley Deck &amp; Balcony Repair is a local information and referral site for Palmdale and Lancaster. It is not a contractor, and it does not claim a contractor license.</p>
    </header>
    <article class="prose">
      <h2>What this site does</h2>
      <p>The pages explain common deck and balcony problems in the Antelope Valley: UV checking, failed finishes, ledger leaks, loose rails, worn stairs, and inspection repairs on some multi-unit buildings. The quote form is meant to collect a homeowner, landlord, or HOA request so it can be passed to an independent local contractor.</p>
      <h2>What this site does not do</h2>
      <ul>
        <li>It does not perform construction, inspections, or engineering.</li>
        <li>It does not publish a contractor license number, because this site is not the contractor.</li>
        <li>It does not publish a street address, phone number, or customer testimonials.</li>
        <li>It does not guarantee that a contractor will accept a lead, match a calculator range, or finish on a given date.</li>
      </ul>
      <h2>How a referral works</h2>
      <p>If you submit the quote form and check the consent box, the project notes and contact details you entered can be shared with an independent local contractor who may contact you. You choose whether to hire that contractor. Any contract, permit, insurance, and workmanship duty sits with the contractor you hire, not with this website.</p>
      <h2>Money</h2>
      <p>This site may later receive a referral fee or a monthly rental from a contractor who wants the leads. If that happens, the homeowner still pays the contractor for the repair, not this website, unless a later page says otherwise. There is no paid placement claimed on the current pages.</p>
      <h2>Accuracy</h2>
      <p>Cost ranges are planning figures from published local cost pages. Building rules change. Confirm permits with the City of Palmdale or the City of Lancaster, and confirm SB 721 or SB 326 duties with the inspector and the local enforcement agency. Read the <a href="{href("/privacy/")}">privacy page</a> for form and counter details.</p>
    </article>
"""
    write(
        "/about/",
        page(
            path="/about/",
            title="About and Referral Disclosure | AV Deck & Balcony Repair",
            description="Honest disclosure: Antelope Valley Deck & Balcony Repair is a referral service for Palmdale and Lancaster, not a licensed contractor.",
            body=body,
        ),
    )


def privacy() -> None:
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / Privacy</p>
    <header class="page-hero prose">
      <h1>Privacy</h1>
      <p class="lede">This policy covers the Antelope Valley Deck &amp; Balcony Repair site at {ORIGIN}/.</p>
    </header>
    <article class="prose">
      <h2>What this site is</h2>
      <p>The site is static files on GitHub Pages. There is no account and no comment box. GitHub, as the host, may keep standard web logs that can include an IP address, browser type, and the page requested. This project does not copy those logs.</p>
      <h2>Quote form</h2>
      <p>The quote form asks for a name, phone or email, city, project type, and a short description. Optional fields include ZIP, rough size, a photo link, and a best time to call. If you check the consent box and the form is active, those details are sent through Web3Forms so they can be read and, when appropriate, shared with an independent local contractor. Do not send details you do not want used for that referral.</p>
      <p>Until a Web3Forms access key is added, the form will refuse to send. This site does not publish its own inbox address.</p>
      <h2>Page-load tally</h2>
      <p>When a public page loads in a normal browser, the page may ask <a href="https://abacus.jasoncameron.dev">abacus.jasoncameron.dev</a> to add one to a public counter in the namespace <code>jadentrig-av-deck-repair</code>. A session note in the browser stops a second load of the same page in the same tab from adding again. The counter operator can see a normal web request, including an IP address. This site does not receive that log. Anyone can read or inflate a public counter, so it is a rough tally.</p>
      <h2>Cookies and advertising</h2>
      <p>This site does not set an advertising cookie today. If ads are added later, this page will be updated in the same change. You can review Google ad settings at <a href="https://adssettings.google.com/">Google Ads Settings</a>.</p>
      <h2>Questions</h2>
      <p>Privacy questions can go through the <a href="{href("/contact/")}">contact page</a>. Last updated December 23, 2026.</p>
    </article>
"""
    write(
        "/privacy/",
        page(
            path="/privacy/",
            title="Privacy | AV Deck & Balcony Repair",
            description="Privacy policy for the Antelope Valley Deck & Balcony Repair referral site, including the quote form, Web3Forms, GitHub Pages logs, and the public page counter.",
            body=body,
        ),
    )


def contact() -> None:
    body = f"""
    <p class="crumbs"><a href="{href("/")}">Home</a> / Contact</p>
    <header class="page-hero prose">
      <h1>Contact</h1>
      <p class="lede">This site does not publish a phone number, email address, street address, or contractor license.</p>
    </header>
    <article class="prose">
      <h2>Repair quotes</h2>
      <p>For a deck or balcony repair request in Palmdale, Lancaster, or a nearby Antelope Valley community, use the <a href="{href("/quote/")}">quote form</a>. That is the path meant for project details. Read the <a href="{href("/about/")}">referral disclosure</a> before you send it.</p>
      <h2>Site corrections and privacy</h2>
      <p>For a broken page, a factual correction, or a privacy question, open an issue on the public repository:</p>
      <p><a href="https://github.com/jadentrig/av-deck-balcony-repair/issues">github.com/jadentrig/av-deck-balcony-repair/issues</a></p>
      <p>Say which page you mean and what should change. Do not put a home address or private phone number in a public issue if you can avoid it.</p>
      <h2>Contractors</h2>
      <p>A local contractor who wants to talk about referrals can use the same issue tracker and mark the note as a business inquiry. Nothing on this page is an offer to rent the site.</p>
    </article>
"""
    write(
        "/contact/",
        page(
            path="/contact/",
            title="Contact | AV Deck & Balcony Repair",
            description="Contact the Antelope Valley Deck & Balcony Repair site through the quote form or the public GitHub issue tracker. No phone number or email is published.",
            body=body,
        ),
    )


def not_found() -> None:
    html = page(
        path="/404.html",
        title="Page not found | AV Deck & Balcony Repair",
        description="That page is not on the Antelope Valley Deck & Balcony Repair site.",
        body=f"""
    <header class="page-hero prose">
      <h1>Page not found</h1>
      <p class="lede">That address is not on this site. Start from the <a href="{href("/")}">home page</a> or send a <a href="{href("/quote/")}">quote request</a>.</p>
    </header>
""",
        current="",
    )
    (ROOT / "404.html").write_text(html, encoding="utf-8")
    print("wrote 404.html")


def sitemap(paths: list[str]) -> None:
    urls = []
    for path in paths:
        loc = canonical(path if path != "/404.html" else "/")
        if path == "/404.html":
            continue
        urls.append(f"  <url>\n    <loc>{canonical(path)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>")
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print("wrote sitemap.xml")


def main() -> None:
    home()
    city_page(
        "Palmdale",
        "/palmdale/",
        """
      <h2>Palmdale housing and decks</h2>
      <p>Palmdale has a large share of single-family tract homes, many with a wood or composite deck off the rear slider. South- and west-facing decks take the afternoon sun. HOA design rules are common in newer tracts, so a railing or stain change can need association approval even when the city permit question is separate. Structural work is typically reviewed by the City of Palmdale.</p>
      <p>Owners often first notice gray, splintered boards or a rail that moves when someone leans on it. Those symptoms can be surface wear, or they can be the first sign that a post base, stair stringer, or ledger has taken water from irrigation or a failed flashing. Pulling one board near the house is often more useful than another coat of stain.</p>
        """,
    )
    city_page(
        "Lancaster",
        "/lancaster/",
        """
      <h2>Lancaster housing and decks</h2>
      <p>Lancaster shares the same high-desert climate as Palmdale, with long dry summers and strong sun on exposed lumber. The housing mix includes older neighborhoods with aging wood stairs and rails, plus newer tracts with HOA finish rules. City of Lancaster building review is the usual path when a repair changes structure, stairs, or guards.</p>
      <p>On older Lancaster decks, look closely at stair stringers cut at the bottom, posts sitting in soil or against concrete, and ledger boards behind old caulk. Dry wood can look sound from the yard and still be soft at a cut end. A contractor should probe those spots before quoting a board-only repair.</p>
        """,
    )
    services_index()
    service_page(
        "/services/board-replacement/",
        "Deck Board Replacement in Palmdale & Lancaster",
        "Deck board replacement",
        "Replace cracked, cupped, or spongy deck boards on Antelope Valley homes after UV drying, fastener movement, and local water damage.",
        """
      <p>Board replacement is the most common deck repair on Palmdale and Lancaster homes. High-desert UV dries the top face of the board. The board cups, checks, and holds water in the cracks after irrigation or a winter storm. Fasteners pop as the wood moves. Walking boards can look merely weathered and still be soft at the ends.</p>
      <h2>When boards can be swapped</h2>
      <p>If joists, beams, and the ledger are sound, a contractor can replace failed boards, upgrade to coated screws, and restore even gaps. Matching weathered lumber is hard; many owners replace a whole run so the surface looks even. Pressure-treated boards still need a finish in this climate. Bare wood grays and checks quickly.</p>
      <h2>When boards are not the real problem</h2>
      <p>Spongy boards near the house, rusted hangers, or a ledger with failed flashing point to structural or waterproofing work. Replacing only the walking surface can hide the next failure. Ask the contractor to show the framing before you accept a board-only price.</p>
      <h2>Planning range</h2>
      <p>Published Palmdale cost pages commonly list board replacement around <strong>$1,000–$2,500</strong>. Larger decks, composite boards, or hidden joist damage can land outside that band. See the <a href="/av-deck-balcony-repair/cost-guide/">cost guide</a>.</p>
        """,
        [
            (
                "Can I replace a few deck boards myself?",
                "A handy owner can sometimes swap an isolated walking board if the framing is sound. Soft joists, ledger leaks, and any work at height or on stairs are a different job. If the board is spongy, assume water reached the framing until someone checks.",
            ),
            (
                "Should I switch to composite when replacing boards?",
                "Composite can reduce refinishing, but the existing frame, fastener system, and joist spacing have to match the product. Heat movement is real in Palmdale and Lancaster summers. A contractor should confirm the frame before quoting a conversion.",
            ),
        ],
    )
    service_page(
        "/services/railings-stairs/",
        "Deck Railing and Stair Repair in Palmdale & Lancaster",
        "Railing and stair repair",
        "Repair loose deck railings, failed posts, worn treads, and unsafe stairs on Palmdale and Lancaster homes.",
        """
      <p>Rails and stairs take hands, feet, and weather. In the Antelope Valley, sun dries post tops and rail caps. Irrigation hits stair stringers at grade. A guard that wobbles is a safety problem, even if the walking boards still look acceptable.</p>
      <h2>What fails first</h2>
      <ul>
        <li>Guard posts that were notched or lagged poorly and now move at the rim</li>
        <li>Dried, split rail caps and loose balusters</li>
        <li>Stair treads that cup, and stringers that wick water at the bottom cut</li>
        <li>Missing graspable handrails on longer stair runs</li>
      </ul>
      <h2>Code and HOA notes</h2>
      <p>Guard height, opening size, and stair geometry are code items, not just appearance. A repair that replaces a rail or stair often has to meet current City of Palmdale or City of Lancaster rules, which may differ from the original 1990s or 2000s build. HOAs may also limit color and style. The contractor who bids the work should confirm both.</p>
      <h2>Planning note</h2>
      <p>A short rail repair can sit near a board-replacement budget. Rebuilding stairs or replacing several posts can move toward the structural range of <strong>$2,500–$5,000</strong> or higher if footings or landings are involved. Use the <a href="/av-deck-balcony-repair/cost-guide/">estimate calculator</a> only as a planning tool.</p>
        """,
        [
            (
                "Is a wobbly deck rail urgent?",
                "Yes. A guard is there to stop a fall. Keep people off that edge until a contractor inspects the posts and connections. Do not just add a longer screw and assume the post is sound.",
            ),
            (
                "Do stair repairs need a permit?",
                "Often yes, especially if stringers, landings, or the rise and run change. Ask the city and the contractor. This site cannot issue or waive a permit.",
            ),
        ],
    )
    service_page(
        "/services/structural-repair/",
        "Structural Deck Repair in Palmdale & Lancaster",
        "Structural deck repair",
        "Repair ledgers, joists, beams, posts, and connections on Palmdale and Lancaster decks when the frame, not just the boards, has failed.",
        """
      <p>Structural repair starts when the deck cannot safely carry people: a sagging corner, a ledger pulling from the house, cracked joists, rusted hangers, or posts with rot at the base. In a dry climate these failures still happen because water sits at connections. A fresh stain will not fix them.</p>
      <h2>Typical structural findings</h2>
      <ul>
        <li>Ledger flashing that was omitted, reversed, or buried in stucco</li>
        <li>Joists with rot at the ledger or at stair connections</li>
        <li>Beams with checks that have opened into fastener lines</li>
        <li>Posts in soil, cracked concrete, or rusted bases</li>
        <li>Missing hurricane ties or other connectors after years of wind and movement</li>
      </ul>
      <h2>Permits and inspection</h2>
      <p>Structural deck work in Palmdale or Lancaster commonly needs a permit and inspection. Height, attachment to the house, and footing work change the scope. If the deck is on a multi-unit building, SB 721 or SB 326 inspection notes may also apply. See the <a href="/av-deck-balcony-repair/services/balcony-sb721-sb326/">balcony inspection page</a>.</p>
      <h2>Planning range</h2>
      <p>Published Palmdale pages commonly list structural deck repairs around <strong>$2,500–$5,000</strong>. Widespread framing replacement, difficult access, or a full rebuild can exceed that. Get the framing opened and photographed before you compare bids.</p>
        """,
        [
            (
                "How do I know if the problem is structural?",
                "Warning signs include bounce, a visible sag, a gap at the house, rust bleeding from hangers, and wood that a screwdriver sinks into. Any of those is a reason to stop using the deck until it is inspected.",
            ),
            (
                "Can new boards hide structural damage?",
                "Yes. New walking boards can make a weak deck look finished. Ask for photos of joists, the ledger, and post bases before the surface goes back on.",
            ),
        ],
    )
    service_page(
        "/services/composite-decks/",
        "Composite Deck Repair in Palmdale & Lancaster",
        "Composite deck repair",
        "Repair loose, stained, or heat-moved composite deck boards in Palmdale and Lancaster, including the wood frame underneath.",
        """
      <p>Composite decks are common on newer Antelope Valley homes because owners want less staining. The boards still move with heat. Palmdale and Lancaster summer surface temperatures can loosen clips, open gaps, and make cheap boards expand against a wall or rail. The wood frame underneath can still rot at the ledger even when the walking surface looks clean.</p>
      <h2>Common composite repairs</h2>
      <ul>
        <li>Resetting hidden fasteners and replacing broken clips</li>
        <li>Swapping cracked, stained, or faded boards when a match is still available</li>
        <li>Correcting picture-frame borders that have opened at miters</li>
        <li>Opening the surface to repair joists, flashing, or ventilation</li>
      </ul>
      <h2>What composite does not solve</h2>
      <p>Composite does not waterproof a ledger, straighten a sagging beam, or make a wobbly rail safe. If a composite deck feels soft, the problem is usually below the boards. Matching discontinued colors is another practical limit: a small repair can turn into a larger replacement if the original line is gone.</p>
      <h2>Planning note</h2>
      <p>Composite board repairs often cost more than a similar wood board swap because of material price and fastener systems. Use the published wood board band of $1,000–$2,500 only as a starting comparison, then get a contractor price for the actual product and frame.</p>
        """,
        [
            (
                "Do composite decks need maintenance in the desert?",
                "Yes. Dust, irrigation minerals, and BBQ grease still stain the surface. Gaps need to stay clear so the frame can dry. Heat movement should be checked at walls and rails.",
            ),
            (
                "Can I put composite boards on an old wood frame?",
                "Sometimes, if joist spacing, flashing, and ventilation meet the manufacturer rules and the frame is sound. An old frame with ledger rot is not a candidate until that structure is repaired.",
            ),
        ],
    )
    service_page(
        "/services/balcony-sb721-sb326/",
        "Balcony Repair and SB 721 / SB 326 in Palmdale & Lancaster",
        "Balcony repair and SB 721 / SB 326",
        "Balcony dry rot, waterproofing, and railing repairs in the Antelope Valley, including California SB 721 and SB 326 inspection follow-up for many apartments and HOAs.",
        """
      <p>Balconies are less common than backyard decks on Antelope Valley single-family homes, but apartments, condos, and some two-story houses still have them. The repair issues are familiar: failed waterproofing, dry rot in wood framing, and railings that no longer feel solid. On many multi-unit buildings, California inspection laws now sit on top of ordinary maintenance.</p>
      <h2>SB 721: many apartment buildings</h2>
      <p>Health and Safety Code section 17973, added by SB 721, requires inspection of certain exterior elevated elements on buildings with three or more multifamily dwelling units. Covered elements are generally wood-supported balconies, decks, porches, stairs, and walkways more than six feet above grade, plus their waterproofing. Common-interest developments are excluded from SB 721 and fall under SB 326 instead. The first SB 721 inspection deadline was extended to January 1, 2026, with later inspections every six years. This site does not perform those inspections.</p>
      <h2>SB 326: many condominium HOAs</h2>
      <p>Civil Code section 5551, added by SB 326, requires the board of a qualifying condominium association to have a licensed architect or engineer visually inspect a statistically significant sample of exterior elevated elements the association must maintain. The first inspection deadline was January 1, 2025, with later inspections at least every nine years. If a report calls for repairs, the association still needs a qualified contractor to do the work and pull required permits.</p>
      <h2>What repair work usually follows</h2>
      <ul>
        <li>Opening finishes to replace decayed joists, ledgers, or rim material</li>
        <li>Repairing membranes, coatings, flashings, and sealants</li>
        <li>Rebuilding railings and connections that no longer meet the inspection notes</li>
        <li>Keeping occupants off an element the inspector marked as an immediate threat</li>
      </ul>
      <p>Deadlines, sampling rules, and local filing practices change. Owners and HOAs should read the current code, the inspection report, and City of Palmdale or City of Lancaster requirements. A referral from this site is not an inspection and not legal advice.</p>
      <p>Official code: <a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=HSC&amp;sectionNum=17973.">HSC 17973</a> and <a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&amp;sectionNum=5551.">Civil Code 5551</a>.</p>
        """,
        [
            (
                "Does SB 721 apply to my single-family Palmdale deck?",
                "Usually no. SB 721 is aimed at buildings with three or more multifamily units, and it excludes common-interest developments. A backyard deck can still be unsafe. The inspection statute is a separate question from ordinary repair.",
            ),
            (
                "Who can inspect under these laws?",
                "SB 721 lists licensed architects, civil or structural engineers, certain experienced A, B, or C-5 contractors, and some certified inspectors. SB 326 inspections are by a licensed architect or civil/structural engineer. Repair work after the report is a contractor job and usually needs permits.",
            ),
            (
                "Can this website complete an SB 721 or SB 326 report?",
                "No. This site is a referral guide. It can pass a repair request to an independent local contractor. It does not issue inspection reports.",
            ),
        ],
    )
    cost_guide()
    quote_page()
    about()
    privacy()
    contact()
    not_found()
    sitemap(
        [
            "/",
            "/palmdale/",
            "/lancaster/",
            "/services/",
            "/services/board-replacement/",
            "/services/railings-stairs/",
            "/services/structural-repair/",
            "/services/composite-decks/",
            "/services/balcony-sb721-sb326/",
            "/cost-guide/",
            "/quote/",
            "/about/",
            "/privacy/",
            "/contact/",
        ]
    )


if __name__ == "__main__":
    main()
