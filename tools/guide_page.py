#!/usr/bin/env python3
"""Write a bilingual static guide page in the site chrome."""
from __future__ import annotations

import html
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://lemonstudiocy.com"
MODEL = ROOT / "guides" / "can-birds-eat-eggshells" / "index.html"

_CHROME = None


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def chrome():
    global _CHROME
    if _CHROME:
        return _CHROME
    p = MODEL.read_text(encoding="utf-8")
    header = p[p.index('<header class="site-header">'): p.index("</header>") + len("</header>")]
    flock = p[p.index('<aside class="flock-card"'): p.index("</aside></div>") + len("</aside>")]
    footer = p[p.index('<footer class="site-footer">'): p.index("</footer>") + len("</footer>")]
    _CHROME = {"header": header, "flock": flock, "footer": footer}
    return _CHROME


def img_size(rel: str) -> tuple[int, int]:
    path = ROOT / rel.lstrip("/")
    im = Image.open(path)
    return im.size


def figure(src: str, alt: str, credit: str) -> str:
    w, h = img_size(src)
    return (
        f'<figure class="guide-photo">\n'
        f'  <img src="{esc(src)}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy">\n'
        f"  <figcaption>{esc(credit)}</figcaption>\n"
        f"</figure>\n"
    )


def related_block(lang: str, items: list[tuple[str, str]]) -> str:
    heading = "Related guides" if lang == "en" else "Читайте также"
    lis = "".join(f'<li><a href="{esc(href)}">{esc(title)}</a></li>' for href, title in items)
    inner = (
        f'<section class="related-pages" aria-labelledby="related-h">'
        f'<h2 id="related-h">{esc(heading)}</h2><ul>{lis}</ul></section>'
    )
    return f"<!-- related:start -->{inner}<!-- related:end -->\n"


def sources_block(lang: str, sources: list[tuple[str, str]]) -> str:
    h = "Sources" if lang == "en" else "Источники"
    lis = "".join(f'<li><a href="{esc(url)}" rel="noopener noreferrer">{esc(name)}</a></li>' for name, url in sources)
    return f"<h2>{esc(h)}</h2>\n<ul>\n{lis}</ul>\n"


def graph(lang: str, path: str, title: str, desc: str, h1: str, og: str, date: str, faq: list, howto=None, kw=""):
    url = SITE + path
    crumbs = []
    # filled by caller via extra crumbs in page dict — we rebuild in write_page
    article = {
        "@type": "Article",
        "headline": h1,
        "description": desc,
        "inLanguage": lang,
        "datePublished": date,
        "dateModified": date,
        "author": {"@id": f"{SITE}/#anna"},
        "publisher": {"@id": f"{SITE}/#organization"},
        "image": og,
        "mainEntityOfPage": url,
    }
    if kw:
        article["keywords"] = kw
    webpage = {
        "@type": "WebPage",
        "@id": url + "#webpage",
        "url": url,
        "name": title,
        "description": desc,
        "inLanguage": lang,
        "isPartOf": {"@id": f"{SITE}/#website"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": og},
    }
    org_bits = []
    if lang == "en":
        org_bits = [
            {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Pava, Hen & Rooster",
             "inLanguage": "en", "publisher": {"@id": f"{SITE}/#organization"},
             "description": "Peafowl and backyard bird care from a Cyprus yard: a food checker, an incubation calculator, and practical guides."},
            {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Pava, Hen & Rooster",
             "url": f"{SITE}/", "description": "Practical care notes from a peafowl yard in Cyprus: feeding, incubation, and what to do with a chick.",
             "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/og/home.png"},
             "founder": {"@id": f"{SITE}/#anna"},
             "sameAs": ["https://www.instagram.com/pavahen/", "https://www.tiktok.com/@manipura51", "https://www.youtube.com/@ThePeachickclub"]},
            {"@type": "Person", "@id": f"{SITE}/#anna", "name": "Anna", "alternateName": "Pavahen",
             "description": "Raises peafowl and peachicks in Cyprus and writes Pava, Hen & Rooster from that yard.",
             "homeLocation": {"@type": "Place", "name": "Cyprus"},
             "knowsAbout": ["Peafowl", "Peachicks", "Poultry incubation", "Backyard bird feeding"],
             "sameAs": ["https://www.instagram.com/pavahen/", "https://www.tiktok.com/@manipura51", "https://www.youtube.com/@ThePeachickclub"]},
        ]
    faq_ld = {
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    }
    items = org_bits + [webpage, article, faq_ld]
    if howto:
        items.append(howto)
    return {"@context": "https://schema.org", "@graph": items}


def write_page(page: dict, lang: str) -> Path:
    loc = page[lang]
    path = loc["path"]
    title = loc["title"]
    desc = loc["desc"]
    h1 = loc["h1"]
    lede = loc["lede"]
    kw = loc.get("kw", "")
    date = page["date"]
    other = "ru" if lang == "en" else "en"
    url = SITE + path
    other_url = SITE + page[other]["path"]
    og = f"{SITE}/assets/og/{page['og_slug']}.jpg"
    locale = "en_US" if lang == "en" else "ru_RU"
    byline = (
        f'By <a href="/about/">Anna</a>, who raises peafowl and peachicks in Cyprus. Updated {date}.'
        if lang == "en"
        else f'Автор — <a href="/about/">Анна</a>, она держит павлинов на Кипре. Обновлено {date}.'
    )
    crumbs = loc["crumbs"]  # list of (name, url or "")
    crumb_html = " · ".join(
        f'<a href="{esc(u)}">{esc(n)}</a>' if u else f"<span>{esc(n)}</span>"
        for n, u in crumbs
    )
    ld_crumbs = []
    for i, (n, u) in enumerate(crumbs, 1):
        item = {"@type": "ListItem", "position": i, "name": n}
        if u:
            item["item"] = SITE + u
        ld_crumbs.append(item)
    g = graph(lang, path, title, desc, h1, og, date, loc["faq"], loc.get("howto"), kw)
    # insert breadcrumb into graph
    g["@graph"].append({"@type": "BreadcrumbList", "itemListElement": ld_crumbs})
    ch = chrome()
    skip = "Skip to content"
    kw_tag = f'  <meta name="keywords" content="{esc(kw)}">\n' if kw else ""
    head = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
{kw_tag}  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{SITE}{page['en']['path']}">
  <link rel="alternate" hreflang="ru" href="{SITE}{page['ru']['path']}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{page['en']['path']}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Pava, Hen &amp; Rooster">
  <meta property="og:locale" content="{locale}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(h1)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og}">
  <meta name="twitter:image:alt" content="{esc(h1)}">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <script type="application/ld+json">{json.dumps(g, ensure_ascii=False, separators=(',', ':'))}</script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}window.gtag=window.gtag||gtag;gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);(function(){{try{{if(localStorage.getItem('lemonstudiocy-consent')==='accepted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}}}catch(e){{}}}})();</script>
  <script src="/js/ga.js" defer></script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>
</head>
<body class="">
  <a class="skip" href="#content">{skip}</a>
{ch['header']}
  <div class="page-shell"><main id="content" class="prose">
<nav class="breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(lede)}</p>
    <p class="fine">{byline}</p>
  </header>
{loc['body']}
{sources_block(lang, loc['sources'])}
{related_block(lang, loc['related'])}
</article>
</main>{ch['flock']}</div>
  {ch['footer']}
  <script type="module" src="/js/site.js"></script>
</body>
</html>
"""
    assert len(title) <= 70, (lang, len(title), title)
    assert 50 <= len(desc) <= 170, (lang, len(desc), desc)
    out_dir = ROOT / path.strip("/")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "index.html"
    dest.write_text(head, encoding="utf-8")
    return dest
