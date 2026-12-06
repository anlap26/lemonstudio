#!/usr/bin/env python3
"""Publish Day 1 bird-care guides (en + ru) and refresh the hub + sitemap."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from guide_page import SITE, write_page
from day1_guides_candle import candle
from day1_more import chicks, colors, diseases, feathers, laying, lifespan, sneezing, temp
import make_social_images as social

DATE = "2026-12-06"
MARKER_START = "  <!-- day1-guides:start -->"
MARKER_END = "  <!-- day1-guides:end -->"


def all_pages():
    return [
        candle(),
        feathers(),
        colors(),
        lifespan(),
        sneezing(),
        laying(),
        temp(),
        chicks(),
        diseases(),
    ]


def make_og(page: dict):
    og = ROOT / "assets" / "og" / f"{page['og_slug']}.jpg"
    pin = ROOT / "assets" / "pin" / f"{page['og_slug']}.jpg"
    if og.exists() and pin.exists():
        return
    social.og_image(page["og_slug"], "BIRD CARE GUIDE", page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])
    social.pin_image(page["og_slug"], "BIRD CARE GUIDE", page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])


def sitemap_block(pages: list[dict]) -> str:
    out = [MARKER_START + "\n"]
    for page in pages:
        paths = {"en": page["en"]["path"], "ru": page["ru"]["path"]}
        for lang in ("en", "ru"):
            path = paths[lang]
            alts = (
                f'\n    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{paths["en"]}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="ru" href="{SITE}{paths["ru"]}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{paths["en"]}"/>'
            )
            out.append(
                "  <url>\n"
                f"    <loc>{SITE}{path}</loc>\n"
                f"    <lastmod>{DATE}</lastmod>\n"
                "    <changefreq>monthly</changefreq>\n"
                "    <priority>0.8</priority>"
                f"{alts}\n"
                "  </url>\n"
            )
    out.append(MARKER_END + "\n")
    return "".join(out)


def update_sitemap(pages: list[dict]):
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END) + r"\n?", "", s, flags=re.S)
    if "</urlset>" not in s:
        raise SystemExit("sitemap.xml: missing </urlset>")
    s = s.replace("</urlset>", sitemap_block(pages) + "</urlset>")
    p.write_text(s, encoding="utf-8")


NEW_CARDS = [
    ("10", "/incubation/how-to-candle-eggs/", "How to candle eggs", "A bright light and a short look. Chicken days 7 and 14, peafowl 10 and 21."),
    ("11", "/peafowl/health/peacock-losing-feathers/", "Why is my peacock losing feathers?", "A train molt is often normal. Bare skin or a fading bird is not."),
    ("12", "/peafowl/peafowl-colors-and-varieties/", "Peafowl colors and varieties", "Indian blue first. White birds are usually leucistic. Green peafowl are another species."),
    ("13", "/peafowl/how-long-do-peacocks-live/", "How long do peacocks live?", "Long-lived in care, often more than a decade. No single official number."),
    ("14", "/chickens/why-is-my-chicken-sneezing/", "Why is my chicken sneezing?", "Dust first. Open-beak breathing or a bird off food needs a vet."),
    ("15", "/eggs/why-chickens-stop-laying-eggs/", "Why chickens stop laying eggs", "Short days, a molt, age, or a nest you have not found."),
    ("16", "/incubation/incubator-temperature-and-humidity-by-species/", "Incubator temperature by species", "The same figures the calculator uses, read at egg height."),
    ("17", "/chickens/baby-chick-care-week-by-week/", "Baby chick care week by week", "Warmth, starter feed, dry bedding. Layer mash is the wrong bag."),
    ("18", "/chickens/health/chicken-diseases-and-symptoms/", "Chicken diseases and symptoms", "Warning signs, not a name you should give the illness yourself."),
]


def update_hub():
    p = ROOT / "guides" / "index.html"
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "Eight practical guides from a peafowl yard in Cyprus.",
        "Practical guides from a peafowl yard in Cyprus.",
    )
    # Avoid a stale count in the lede if it was already replaced
    if "Practical guides from a peafowl yard in Cyprus." not in t:
        raise SystemExit("guides hub lede not found")
    cards = "".join(
        f'<a class="q-item" href="{href}"><span class="q-num">{num}</span><span><h3>{title}</h3><p>{blurb}</p></span></a>'
        for num, href, title, blurb in NEW_CARDS
    )
    if "how-to-candle-eggs" not in t:
        t = t.replace("</div>\n<section class=\"faq\">", cards + "</div>\n<section class=\"faq\">")
        if "how-to-candle-eggs" not in t:
            raise SystemExit("failed to insert hub cards")
    p.write_text(t, encoding="utf-8")


def main():
    pages = all_pages()
    written = []
    for page in pages:
        make_og(page)
        for lang in ("en", "ru"):
            dest = write_page(page, lang)
            written.append(dest)
            print("wrote", dest.relative_to(ROOT), "title", len(page[lang]["title"]), "desc", len(page[lang]["desc"]))
    update_sitemap(pages)
    update_hub()
    print("done", len(written), "pages")


if __name__ == "__main__":
    main()
