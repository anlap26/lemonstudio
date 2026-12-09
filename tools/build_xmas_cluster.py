#!/usr/bin/env python3
"""Builds the Christmas / New Year content cluster (8 pages in ru, en, de, fr, es, pt).

    python3 tools/build_xmas_cluster.py

Content lives in tools/xmas/content_*.py. The script also updates sitemap.xml
(idempotent) and the related blocks of the Pava Christmas pages. It does not
rewrite the order pages. Text with braces is never passed through str.format
or f-string templates; link placeholders like {boss} are replaced explicitly.
"""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmas import content_ru, content_en, content_de, content_fr, content_es, content_pt  # noqa: E402
from adsense_head import with_adsense

SITE = "https://lemonstudiocy.com"
PUB = "2026-12-06"
OG = SITE + "/assets/img/greetings/og-pava-christmas-greetings.jpg"
KEYS = ["hub", "gifts", "boss", "colleague", "mom", "daughter", "abroad", "corporate"]
CLUSTER_LANGS = ["en", "ru", "de", "fr", "es", "pt"]
LANG_NAME = {"en": "English", "ru": "Русский", "de": "Deutsch", "fr": "Français", "es": "Español", "pt": "Português"}
MODS = {"ru": content_ru, "en": content_en, "de": content_de, "fr": content_fr, "es": content_es, "pt": content_pt}
e = lambda s: html.escape(s, quote=True)


HOLIDAY_HREF = {
    "en": "/pava-christmas-holidays/",
    "ru": "/ru/rozhdestvo-i-novyj-god-s-pavoj/",
    "es": "/es/navidad-y-reyes-con-pava/",
    "pt": "/pt/feliz-natal-com-a-pava/",
    "de": "/de/frohe-weihnachten-mit-pava/",
    "fr": "/fr/joyeux-noel-avec-pava/",
    "el": "/el/kala-christougenna-me-tin-pava/",
}


def xmas_header(header, lang):
    """Point the shared Christmas nav item at this language's holiday page."""
    href = HOLIDAY_HREF[lang]
    if 'class="nav-xmas"' not in header:
        return header
    return re.sub(r'(<a class="nav-xmas" href=")[^"]+(")', rf"\1{href}\2", header, count=1)


def path(lang, key):
    slug = MODS[lang].SLUG[key]
    return f"/{slug}/" if lang == "en" else f"/{lang}/{slug}/"


def sub(text, lang):
    for k in KEYS:
        text = text.replace("{" + k + "}", path(lang, k))
    return text


order_en = (ROOT / "pava-christmas-greetings/index.html").read_text(encoding="utf-8")
order_ru = (ROOT / "ru/rozhdestvenskie-videopozdravleniya-ot-pavy/index.html").read_text(encoding="utf-8")
HEAD_TRACK = with_adsense("\n".join(l for l in order_en.splitlines() if "gtag('consent','default'" in l or 'src="/js/ga.js"' in l))
HEADER = {
    "en": re.search(r'<header class="site-header">.*?</header>', order_en, re.S).group(0),
    "ru": re.search(r'<header class="site-header">.*?</header>', order_ru, re.S).group(0),
}


def cta_html(lang):
    m = MODS[lang]; u = m.UI
    poster = f"/assets/video/christmas/pava_christmas_dance_{lang}.jpg"
    facts = "".join(f"<li>{e(f)}</li>" for f in u["cta_facts"])
    return (f'<aside class="xm-cta" aria-label="{e(u["cta_h"])}">'
            f'<h3>{e(u["cta_h"])}</h3><p>{e(u["cta_p"])}</p><ul>{facts}</ul>'
            f'<div class="xm-cta-btns"><a class="btn btn-gold" href="{m.ORDER}#order">{e(u["cta_btn"])}</a>'
            f'<a class="btn btn-ghost" href="{m.ORDER}#packages">{e(u["cta_btn2"])}</a>'
            f'<a class="btn btn-ghost" href="{m.HOLIDAY}">{e(u["free_btn"])}</a></div>'
            f'<a class="xm-cta-img" href="{m.ORDER}#order" tabindex="-1" aria-hidden="true"><img src="{poster}" width="150" height="267" loading="lazy" alt=""></a>'
            f'</aside>')


def vid_paths(lang, kind):
    base = f"/assets/video/christmas/pava_{kind}_{lang}"
    return base + ".mp4", base + ".jpg"


def videos_html(lang):
    m = MODS[lang]; u = m.UI
    v1, p1 = vid_paths(lang, "christmas_dance")
    v2, p2 = vid_paths(lang, "newyear_skating")
    figs = []
    for vu, pu, n, d in ((v1, p1, u["v1_name"], u["v1_desc"]), (v2, p2, u["v2_name"], u["v2_desc"])):
        figs.append(
            f'<figure class="hol-video"><video controls playsinline preload="none" poster="{pu}" width="540" height="960">'
            f'<source src="{vu}" type="video/mp4"></video>'
            f'<figcaption><strong>{e(n)}</strong><br>{e(d)}</figcaption></figure>'
        )
    return (
        f'<section class="gr-section xm-videos" id="videos"><div class="gr-wrap">'
        f'<h2>{e(u["videos_h"])}</h2>'
        f'<div class="hol-videos">{"".join(figs)}</div>'
        f'<p class="xm-vid-note">{e(u["videos_share"])}</p>'
        f'<p class="xm-vid-note">{e(u["videos_note"])}</p>'
        f'<div class="hero-actions"><a class="btn btn-gold" href="{m.ORDER}#order">{e(u["videos_cta"])}</a></div>'
        f'</div></section>'
    )


def video_ld(lang, page_url):
    u = MODS[lang].UI
    items = []
    for i, kind, name, desc in (
        (1, "christmas_dance", u["v1_name"], u["v1_desc"]),
        (2, "newyear_skating", u["v2_name"], u["v2_desc"]),
    ):
        vu, pu = vid_paths(lang, kind)
        items.append({
            "@type": "VideoObject",
            "@id": page_url + f"#video{i}",
            "name": name,
            "description": desc,
            "thumbnailUrl": SITE + pu,
            "contentUrl": SITE + vu,
            "uploadDate": PUB + "T15:00:00+02:00",
            "duration": "PT10S",
            "inLanguage": lang,
            "isFamilyFriendly": True,
            "embedUrl": page_url,
            "publisher": {"@id": SITE + "/#organization"},
        })
    return items


def render_blocks(lang, blocks):
    u = MODS[lang].UI
    out = []
    for b in blocks:
        t = b[0]
        if t == "h2":
            out.append(f"<h2>{e(b[1])}</h2>")
        elif t == "p":
            out.append(f"<p>{sub(b[1], lang)}</p>")
        elif t in ("ul", "ol"):
            out.append(f"<{t}>" + "".join(f"<li>{sub(i, lang)}</li>" for i in b[1]) + f"</{t}>")
        elif t == "texts":
            items = "".join(
                f'<blockquote class="xm-text"><p>{e(x)}</p>'
                f'<button class="xm-copy" type="button" data-label="{e(u["copy"])}" data-done="{e(u["copied"])}">{e(u["copy"])}</button></blockquote>'
                for x in b[1])
            out.append(f'<div class="xm-texts">{items}</div>')
        elif t == "cta":
            out.append(cta_html(lang))
        elif t == "note":
            out.append(f'<p class="xm-note">{sub(b[1], lang)}</p>')
        else:
            raise ValueError(t)
    return "\n".join(out)


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def build(lang, key):
    m = MODS[lang]; u = m.UI; pg = m.PAGES[key]
    url = SITE + path(lang, key)
    header = xmas_header(HEADER.get(lang, HEADER["en"]), lang)
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}{path(l, key)}">' for l in CLUSTER_LANGS)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{path("en", key)}">'
    langs_nav = " ".join(
        f'<a href="{path(l, key)}" hreflang="{l}" lang="{l}">{e(LANG_NAME[l])}</a>'
        for l in CLUSTER_LANGS if l != lang
    )
    hub_url = SITE + path(lang, "hub")
    crumbs = [{"@type": "ListItem", "position": 1, "name": u["home"], "item": SITE + "/"}]
    if key != "hub":
        crumbs.append({"@type": "ListItem", "position": 2, "name": u["crumb_hub"], "item": hub_url})
        crumbs.append({"@type": "ListItem", "position": 3, "name": pg["crumb"], "item": url})
        crumb_html = f'<a href="/">{e(u["home"])}</a> · <a href="{path(lang, "hub")}">{e(u["crumb_hub"])}</a> · <span>{e(pg["crumb"])}</span>'
    else:
        crumbs.append({"@type": "ListItem", "position": 2, "name": pg["crumb"], "item": url})
        crumb_html = f'<a href="/">{e(u["home"])}</a> · <span>{e(pg["crumb"])}</span>'
    faq = [(q, a) for q, a in pg["faq"]]
    vids = video_ld(lang, url)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": ["Article", "WebPage"], "@id": url + "#article", "url": url, "mainEntityOfPage": url,
         "headline": pg["h1"][:110], "name": pg["title"], "description": pg["desc"], "inLanguage": lang,
         "keywords": pg["keywords"], "datePublished": PUB, "dateModified": PUB, "image": OG,
         "isPartOf": {"@id": SITE + "/#website"},
         "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"},
         "video": [{"@id": url + "#video1"}, {"@id": url + "#video2"}]},
        vids[0], vids[1],
        {"@type": "BreadcrumbList", "itemListElement": crumbs},
        {"@type": "Organization", "@id": SITE + "/#organization", "name": "Pava, Hen & Rooster", "url": SITE + "/"},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]}
    ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    faq_html = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    rel = [(path(lang, k), m.PAGES[k]["title"]) for k in pg["related"]]
    rel += [(m.HOLIDAY, m.HOLIDAY_T), (m.ORDER, m.ORDER_T)]
    rel_html = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in rel)
    body = render_blocks(lang, pg["blocks"])
    videos = videos_html(lang)
    page = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{e(pg['title'])}</title>
  <meta name="description" content="{e(pg['desc'])}">
  <meta name="keywords" content="{e(pg['keywords'])}">
  <link rel="canonical" href="{url}">
{alts}
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Pava, Hen &amp; Rooster">
  <meta property="og:locale" content="{u['locale']}">
  <meta property="og:title" content="{e(pg['title'])}">
  <meta property="og:description" content="{e(pg['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{OG}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="article:published_time" content="{PUB}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(pg['title'])}">
  <meta name="twitter:description" content="{e(pg['desc'])}">
  <meta name="twitter:image" content="{OG}">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <link rel="stylesheet" href="/css/greetings.css">
  <link rel="stylesheet" href="/css/xmas.css">
  <script type="application/ld+json">{ld_json}</script>
{HEAD_TRACK}
</head>
<body class="gr-page xm-page">
  <a class="skip" href="#content">{e(u['skip'])}</a>
{header}
<main id="content" class="gr-main">
<section class="gr-hero">
  <div class="gr-wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
    <h1>{e(pg['h1'])}</h1>
    <p class="lede">{e(pg['lede'])}</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="{m.ORDER}#order">{e(u['cta_btn'])}</a>
    </div>
    <p class="xm-meta">{e(u['updated'])}</p>
    <nav class="lang-switch" aria-label="{e(u['langs_label'])}">{langs_nav}</nav>
  </div>
</section>
{videos}

<section class="gr-section"><div class="gr-wrap">
<article class="xm-article">
{body}
</article>
</div></section>

<section class="gr-section gr-alt faq" id="faq"><div class="gr-wrap gr-faq">
  <h2>{e(u['faq_h'])}</h2>
{faq_html}
</div></section>

<section class="gr-section"><div class="gr-wrap xm-article">
  <!-- related:start --><section class="related-pages" data-related="manual" aria-labelledby="related-h"><h2 id="related-h">{e(u['rel_h'])}</h2><ul>{rel_html}</ul></section><!-- related:end -->
</div></section>
</main>
<footer class="site-footer">
  <div class="footer-inner footer-grid">
    <div>
      <p class="logo-text">Pava, Hen &amp; Rooster</p>
      <p>Anna's bird yard in Cyprus: peafowl, peachicks, and practical answers on feed, eggs, and chicks.</p>
    </div>
    <nav class="footer-nav" aria-label="Footer">
      <a href="/feeding/">Feeding</a>
      <a href="/guides/">Bird care guides</a>
      <a href="{m.ORDER}">{e(m.ORDER_T)}</a>
      <a href="/about/">About</a>
      <a href="/privacy/">Privacy</a>
      <a href="/contact/">Contact</a>
      <a href="/terms/">Terms</a>
      <a href="/editorial-policy/">Editorial policy</a>
    </nav>
  </div>
  <div class="footer-inner"><p class="fine">{e(u['fine'])}</p></div>
</footer>
<script src="/js/xmas-copy.js" defer></script>
<script type="module" src="/js/site.js"></script>
</body>
</html>
"""
    out = ROOT / path(lang, key).strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


def hreflang_xml(key):
    lines = [f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{path(l, key)}"/>' for l in CLUSTER_LANGS]
    lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{path("en", key)}"/>')
    return "\n".join(lines)


def url_block(lang, key):
    url = SITE + path(lang, key)
    pri = "0.8" if key in ("hub", "gifts", "abroad") else "0.7"
    return (
        f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{PUB}</lastmod>\n"
        f"    <changefreq>weekly</changefreq>\n    <priority>{pri}</priority>\n"
        f"{hreflang_xml(key)}\n  </url>\n"
    )


def update_sitemap():
    """Replace every cluster URL block, then append any that were missing."""
    sm_path = ROOT / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    cluster_urls = {SITE + path(lang, key) for key in KEYS for lang in CLUSTER_LANGS}

    def drop(m):
        loc = re.search(r"<loc>(.*?)</loc>", m.group(0))
        return "" if loc and loc.group(1) in cluster_urls else m.group(0)

    sm = re.sub(r"[ \t]*<url>\s*<loc>.*?</url>\s*", drop, sm, flags=re.S)
    blocks = "".join(url_block(lang, key) for key in KEYS for lang in CLUSTER_LANGS)
    if "</urlset>" not in sm:
        raise SystemExit("sitemap.xml is missing </urlset>")
    sm = sm.replace("</urlset>", blocks + "</urlset>")
    sm_path.write_text(sm, encoding="utf-8")
    return len(cluster_urls)


def link_from_existing():
    """Add the cluster links to the Pava Christmas pages. Idempotent."""
    targets = {
        "en": ROOT / "pava-christmas-holidays/index.html",
        "ru": ROOT / "ru/rozhdestvo-i-novyj-god-s-pavoj/index.html",
        "es": ROOT / "es/navidad-y-reyes-con-pava/index.html",
        "pt": ROOT / "pt/feliz-natal-com-a-pava/index.html",
        "de": ROOT / "de/frohe-weihnachten-mit-pava/index.html",
        "fr": ROOT / "fr/joyeux-noel-avec-pava/index.html",
    }
    heads = {
        "en": "Christmas gifts and messages",
        "ru": "Подарки и поздравления на Рождество и Новый год",
        "es": "Regalos y felicitaciones de Navidad y Año Nuevo",
        "pt": "Prendas e mensagens de Natal e Ano Novo",
        "de": "Weihnachtsgeschenke und Festtagsgrüße",
        "fr": "Cadeaux et messages de Noël et du Nouvel An",
    }
    for lang, f in targets.items():
        t = f.read_text(encoding="utf-8")
        marker = "<!-- xmas-cluster:start -->"
        if marker in t:
            t = re.sub(r"<!-- xmas-cluster:start -->.*?<!-- xmas-cluster:end -->\n?", "", t, flags=re.S)
        links = "".join(f'<li><a href="{path(lang, k)}">{e(MODS[lang].PAGES[k]["title"])}</a></li>' for k in KEYS)
        block = (f'{marker}<section class="gr-section"><div class="gr-wrap"><h2>{e(heads[lang])}</h2><ul class="gr-list">{links}</ul></div></section><!-- xmas-cluster:end -->\n')
        anchor = '<section class="gr-section gr-alt faq" id="faq">'
        assert anchor in t, f
        t = t.replace(anchor, block + anchor, 1)
        # also add the hub to the related block
        hub = path(lang, "hub")
        if hub not in t.split("<!-- related:start -->")[1]:
            t = t.replace("<!-- related:end -->", "", 1) if False else t
            t = re.sub(r"(<!-- related:start -->.*?<ul>)", lambda mo: mo.group(1) + f'<li><a href="{hub}">{e(MODS[lang].PAGES["hub"]["title"])}</a></li>', t, count=1, flags=re.S)
        f.write_text(t, encoding="utf-8")


def link_from_order_pages():
    """Add a short 'ideas and texts' link to the Related block of the two order pages. Idempotent."""
    for lang, f in (("en", ROOT / "pava-christmas-greetings/index.html"),
                    ("ru", ROOT / "ru/rozhdestvenskie-videopozdravleniya-ot-pavy/index.html")):
        t = f.read_text(encoding="utf-8")
        for key in ("gifts", "hub"):
            href = path(lang, key)
            rel_part = t.split("<!-- related:start -->")[1].split("<!-- related:end -->")[0]
            if href in rel_part:
                continue
            title = e(MODS[lang].PAGES[key]["title"])
            t = re.sub(r"(<!-- related:start -->.*?<ul>)", lambda mo: mo.group(1) + f'<li><a href="{href}">{title}</a></li>', t, count=1, flags=re.S)
        f.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    for key in KEYS:
        for lang in CLUSTER_LANGS:
            print("wrote", build(lang, key).relative_to(ROOT))
    print("sitemap entries added:", update_sitemap())
    link_from_existing()
    # Do not rewrite the order pages from here.
