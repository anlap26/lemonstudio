#!/usr/bin/env python3
"""Trust pages for lemonstudiocy.com: /contact/, /terms/, /editorial-policy/.

The header, the sanctuary aside and the footer are copied from about/index.html,
so the pages match the rest of the site. Head scripts (consent defaults, ga.js)
are copied too and the AdSense loader goes through tools/adsense_head.py.
Run again after editing the texts below; it overwrites only these three pages.

    python3 tools/build_trust_pages.py
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from adsense_head import with_adsense  # noqa: E402

SITE = "https://lemonstudiocy.com"
BRAND = "Pava, Hen & Rooster"
EMAIL = "lemonstudiocy@gmail.com"
UPDATED = "2026-12-06"
e = html.escape

PAGES = {
    "contact": {
        "title": "Contact the Editorial Team",
        "h1": "Contact Pava, Hen &amp; Rooster",
        "eyebrow": "Contact",
        "crumb": "Contact",
        "desc": "How to contact the Pava, Hen & Rooster editorial team in Cyprus: corrections to a bird-care guide, questions about the sanctuary, partnerships and advertising.",
        "kw": "contact Pava Hen Rooster, lemonstudiocy contact, bird care guide corrections, Cyprus bird sanctuary contact",
        "type": "ContactPage",
        "body": f"""<p class="lede">The editorial team of Pava, Hen &amp; Rooster reads every message. Write by email and say which page you mean, so the answer can point to the right guide.</p>
<h2>Email</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Replies usually come within a few days. The team is in Cyprus (Eastern European Time).</p>
<h2>What to write about</h2>
<ul>
  <li><strong>Corrections.</strong> If a food, a temperature or an incubation day on a page looks wrong, send the page address and the source you rely on. Confirmed errors are fixed on the page itself; see the <a href="/editorial-policy/">editorial policy</a>.</li>
  <li><strong>The sanctuary.</strong> Questions about Pava, the rescued rooster and the safe space in Cyprus. The story is on the <a href="/sanctuary/">sanctuary page</a>.</li>
  <li><strong>Partnerships and advertising.</strong> Proposals from feed, incubator and pet-care brands. Paid content is always labelled; the <a href="/affiliates/">affiliate disclosure</a> explains how links work.</li>
  <li><strong>Privacy requests.</strong> Ask what the site keeps about you or ask to delete it. The <a href="/privacy/">privacy page</a> lists what is collected.</li>
</ul>
<h2>Sick or injured bird?</h2>
<p>The team cannot examine a bird by email. If a bird is fluffed, off food, breathing hard or bleeding, contact a veterinarian who treats birds today. The guides on <a href="/guides/">bird care</a> explain what to watch for while you wait.</p>
<h2>Social media</h2>
<p>Daily videos from the yard are on <a href="https://www.instagram.com/pavahen/" rel="noopener noreferrer">Instagram @pavahen</a> and <a href="https://www.youtube.com/@ThePeachickclub" rel="noopener noreferrer">YouTube</a>.</p>""",
    },
    "terms": {
        "title": "Terms of Use",
        "h1": "Terms of use",
        "eyebrow": "Legal",
        "crumb": "Terms",
        "desc": "Terms of use for lemonstudiocy.com: bird-care guides are general information, not veterinary advice; calculators, links, advertising and copying of content.",
        "kw": "terms of use lemonstudiocy, Pava Hen Rooster terms, bird care disclaimer, not veterinary advice",
        "type": "WebPage",
        "body": f"""<p class="lede">By using lemonstudiocy.com you accept these terms. They are short on purpose. Last updated: 6 December 2026.</p>
<h2>General information, not veterinary advice</h2>
<p>The guides, the food checker and the calculators describe ordinary husbandry and what works in a yard in Cyprus. They are general information. They are not a diagnosis or a treatment plan for your bird. If a bird is ill or injured, see a veterinarian who treats birds.</p>
<h2>Calculators</h2>
<p>The incubation and feed calculators apply typical figures to the numbers you enter. Species, breed, weather, feed brand and the health of each bird change the real result. Check important decisions against your feed label or your vet.</p>
<h2>Links, advertising and affiliates</h2>
<p>Some pages show Google AdSense ads, and some links are affiliate links that may pay the site a small commission at no extra cost to you. This is explained on the <a href="/affiliates/">affiliate disclosure</a> and the <a href="/privacy/">privacy page</a>. The site is not responsible for the content or offers of other websites.</p>
<h2>Donations</h2>
<p>The sanctuary fundraiser runs on WhyDonate under WhyDonate's own terms. A gift is voluntary and does not buy goods or services from this site.</p>
<h2>Copying content</h2>
<p>You are welcome to link to any page. Text, photos and videos belong to {BRAND}; do not republish them in full without written permission. Short quotes with a link back are fine.</p>
<h2>Liability</h2>
<p>To the extent the law allows, {BRAND} is not liable for losses that follow from a decision based on a page or a calculator result. The pages are checked and corrected, but mistakes can happen; please report them through the <a href="/contact/">contact page</a>.</p>
<h2>Changes</h2>
<p>These terms may be updated. The date at the top shows the current version. The law of the Republic of Cyprus applies.</p>""",
    },
    "editorial-policy": {
        "title": "Editorial Policy",
        "h1": "Editorial policy",
        "eyebrow": "How we work",
        "crumb": "Editorial policy",
        "desc": "How the Pava, Hen & Rooster editorial team writes and checks bird-care guides: sources, first-hand yard experience, corrections, AI use, advertising and independence.",
        "kw": "editorial policy, Pava Hen Rooster editorial team, how bird care guides are checked, sources, corrections",
        "type": "WebPage",
        "body": f"""<p class="lede">Pava, Hen &amp; Rooster is written by a small editorial team in Cyprus that keeps peafowl and chickens. This page explains how the guides are made and checked.</p>
<h2>First-hand experience</h2>
<p>The guides come from daily work with the birds in our yard: Pava the peahen, a rescued rooster and the chicks hatched here. Photos and videos on the site are our own unless a caption names another source.</p>
<h2>Sources</h2>
<p>Feeding, incubation and health facts are checked against standard poultry and peafowl husbandry references, university extension services, avian veterinarians' published guidance and feed manufacturers' labels. Where sources disagree, the page says so and gives the safer option.</p>
<h2>Safety first</h2>
<p>Foods are marked as OK, only a little, or do not feed. When the evidence is weak, a food goes into the more cautious group. Pages about sick birds always point to a veterinarian; the site does not invent dosages or treatments.</p>
<h2>Updates and corrections</h2>
<p>Pages are reviewed when we learn something new or a reader reports a problem. Confirmed mistakes are corrected on the page itself and the modification date changes. To report an error, use the <a href="/contact/">contact page</a>.</p>
<h2>Use of AI tools</h2>
<p>Drafts, translations and image cropping may be prepared with AI tools. Every fact, number and safety rating is checked by the editorial team before publication, and AI images are never presented as photos of our birds.</p>
<h2>Advertising and independence</h2>
<p>The site may show Google AdSense ads and contains some affiliate links, listed on the <a href="/affiliates/">affiliate disclosure</a>. Advertisers and partners do not choose topics or change safety ratings. Sponsored content, if any appears, is labelled.</p>
<h2>Who we are</h2>
<p>More about the project, the yard and the sanctuary is on the <a href="/about/">about page</a> and the <a href="/sanctuary/">sanctuary page</a>.</p>""",
    },
}

RELATED = """<section class="related" aria-labelledby="related-title">
<h2 id="related-title">Read also</h2>
<ul>
  <li><a href="/about/">About Pava, Hen &amp; Rooster</a></li>
  <li><a href="/guides/">Bird care guides</a></li>
  <li><a href="/what-can-peacocks-and-chickens-eat/">What peacocks and chickens can eat</a></li>
  <li><a href="/privacy/">Privacy</a></li>
</ul>
</section>"""


def build(slug, p, model):
    url = f"{SITE}/{slug}/"
    head_end = model.index("</head>")
    head = model[:head_end]
    # Keep everything from the theme-color meta down (icons, fonts, css, scripts),
    # but rebuild the page-specific block and the JSON-LD.
    tail = head[head.index('  <meta name="theme-color"'):]
    tail = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", tail, flags=re.S)
    title = f"{p['title']} | {BRAND}"
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": p["type"], "@id": url + "#webpage", "url": url, "name": title,
             "description": p["desc"], "inLanguage": "en", "keywords": p["kw"],
             "dateModified": UPDATED,
             "isPartOf": {"@id": f"{SITE}/#website"},
             "publisher": {"@id": f"{SITE}/#organization"}},
            {"@type": "Organization", "@id": f"{SITE}/#organization", "name": BRAND,
             "url": f"{SITE}/", "email": EMAIL,
             "contactPoint": {"@type": "ContactPoint", "contactType": "editorial",
                              "email": EMAIL, "availableLanguage": ["English", "Russian"]},
             "sameAs": ["https://www.instagram.com/pavahen/",
                        "https://www.youtube.com/@ThePeachickclub"]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]},
        ],
    }
    ld = '  <script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + "</script>\n"
    scripts_start = tail.index("  <script")
    tail = tail[:scripts_start] + ld + with_adsense(tail[scripts_start:]) + "\n"
    og = "https://lemonstudiocy.com/assets/og/about.jpg"
    top = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{e(title)}</title>
  <meta name="description" content="{e(p['desc'])}">
  <meta name="keywords" content="{e(p['kw'])}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{url}">
  <link rel="alternate" hreflang="x-default" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{e(BRAND)}">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(p['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(p['desc'])}">
  <meta name="twitter:image" content="{og}">
"""
    body_open = model[head_end: model.index('<main id="content"')]
    main = f"""<main id="content" class="prose">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> · <span>{e(p['crumb'])}</span></nav>
<p class="eyebrow">{e(p['eyebrow'])}</p>
<h1>{p['h1']}</h1>
{p['body']}
<p class="fine">Editorial team, {BRAND}. Updated <time datetime="{UPDATED}">6 December 2026</time>.</p>
{RELATED}
</main>"""
    rest = model[model.index("</main>") + len("</main>"):]
    return top + tail + body_open + main + rest


def main():
    model = (ROOT / "about" / "index.html").read_text(encoding="utf-8")
    for slug, p in PAGES.items():
        out = ROOT / slug / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(slug, p, model), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
