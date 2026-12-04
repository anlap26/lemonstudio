#!/usr/bin/env python3
"""Build the food reference pages: the hub and one page per food.

Template pieces (site header, share bar, support card, footer) are taken from
guides/can-birds-eat-eggshells/index.html so the new pages match the site.
Usage: python3 tools/build_food_pages.py   (needs Pillow for the share images)
Output: <slug>/index.html, assets/og/<slug>.jpg, assets/pin/<slug>.jpg,
        and appended entries in sitemap.xml (existing entries are kept).
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from food_data import FOODS, SOURCES, COMMON_PEAFOWL_NOTE  # noqa: E402

SITE = "https://lemonstudiocy.com"
DATE = "2026-12-04"
HUB_SLUG = "what-can-peacocks-and-chickens-eat"
HUB_H1 = "What can peacocks and chickens eat?"
BRAND = "Pava, Hen & Rooster"
TEMPLATE = ROOT / "guides" / "can-birds-eat-eggshells" / "index.html"
SUGGEST = Path(__file__).resolve().parent / "autocomplete.json"

VERDICT_LABEL = {"safe": "OK to feed", "limit": "Only a little", "dangerous": "Do not feed"}
PHOTOS = ["peachick-bowl", "peachick-bowl-2", "hens-blanket", "pava-peahen", "pava-closeup",
          "rooster-swing", "young-bird-floor", "peafowl-train", "first-flight", "peafowl-train-2"]

e = html.escape


def esc(s):
    return html.escape(s, quote=True)


def base_name(f):
    return f["name"].split(" (")[0]


def page_slug(f):
    return "can-chickens-and-peacocks-eat-" + f["slug"]


def url(slug):
    return f"{SITE}/{slug}/"


# ---------------------------------------------------------------- template
tpl = TEMPLATE.read_text(encoding="utf-8")
ld_nodes = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', tpl, re.S).group(1))["@graph"][:3]
body_top = tpl[tpl.index('<body class="">'):tpl.index('<div class="page-shell"><main id="content" class="prose">') + len('<div class="page-shell"><main id="content" class="prose">')]
share_tpl = tpl[tpl.index('<section class="share-bar"'):tpl.index('<section class="support-card"')]
tail = tpl[tpl.index('<section class="support-card"'):]
t_title = "Can Birds Eat Eggshells? | Pava, Hen &amp; Rooster"
t_desc = ("Can birds eat eggshells and boiled eggs? Yes, if the shell is boiled and crushed and the egg is cooked. "
          "Why chickens and peafowl eat their eggs, and how to stop it.")
t_h1 = "Can birds eat eggshells?"
t_slug = "can-birds-eat-eggshells"
t_path = "guides/can-birds-eat-eggshells"


def share_bar(path, img_slug, title_html, desc, h1):
    s = share_tpl
    pin_desc = desc + f" {BRAND}, Cyprus."
    t_pin = t_desc + " Pava, Hen & Rooster, Cyprus."
    assert quote(t_pin, safe="") in s
    s = s.replace(quote(t_pin, safe=""), quote(pin_desc, safe=""))
    s = s.replace(esc(t_pin).replace("&amp;", "&amp;"), esc(pin_desc))
    s = s.replace(t_desc, esc(desc))
    s = s.replace(f"assets/pin/{t_slug}", f"assets/pin/{img_slug}").replace(f"assets%2Fpin%2F{t_slug}", f"assets%2Fpin%2F{img_slug}")
    s = s.replace(t_path, path).replace(t_path.replace("/", "%2F"), path.replace("/", "%2F"))
    s = s.replace(quote(t_h1, safe=""), quote(h1, safe=""))
    s = s.replace(t_title, title_html)
    s = s.replace(t_h1, esc(h1))
    return s


# ---------------------------------------------------------------- helpers
def autocomplete_keywords(f):
    try:
        data = json.loads(SUGGEST.read_text())
    except OSError:
        return []
    keys = {"nuts": ["peanuts", "walnuts", "almonds"], "bananas": ["bananas"], "apples": ["apples"],
            "cottage-cheese": ["cottage-cheese"], "sunflower-seeds": ["sunflower-seeds"]}.get(f["slug"], [f["slug"]])
    out = []
    for k in keys:
        row = data.get(k)
        if not row:
            continue
        out += row["chickens"][:3]
        out += [q for q in row["peacocks"] if k.rstrip("s") in q and q.startswith("can peafowl") or k.rstrip("s") in q and q.startswith("can peacocks")][:2]
    return [q for q in dict.fromkeys(out) if "can " in q and "peacock fish" not in q]


def food_keywords(f):
    b = base_name(f).lower()
    kws = [f"can chickens and peacocks eat {b}", f"can chickens eat {b}", f"can peacocks eat {b}",
           f"can peafowl eat {b}", f"{'are' if b.endswith('s') else 'is'} {b} safe for chickens", f"{'are' if b.endswith('s') else 'is'} {b} safe for peafowl",
           f"{b} for chickens", f"{b} for peacocks", "what can peacocks eat", "what can chickens eat"]
    kws += autocomplete_keywords(f)
    return list(dict.fromkeys(kws))


def head(slug, title_html, desc, h1, keywords, img_alt, graph, og_type="article"):
    u = url(slug)
    img = f"{SITE}/assets/og/{slug}.jpg"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    ld = ld.replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_html}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="keywords" content="{esc(", ".join(keywords))}">
  <link rel="canonical" href="{u}">
  <link rel="alternate" hreflang="en" href="{u}">
  <link rel="alternate" hreflang="x-default" href="{u}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="{esc(BRAND)}">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{title_html}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{u}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(img_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title_html}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{img}">
  <meta name="twitter:image:alt" content="{esc(img_alt)}">
  <meta name="pinterest-rich-pin" content="true">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <script type="application/ld+json">{ld}</script>
</head>
'''


def graph_for(slug, title_plain, desc, h1, faq, crumbs, keywords, cite_keys, extra=None):
    u = url(slug)
    img = f"{SITE}/assets/og/{slug}.jpg"
    g = list(ld_nodes)
    g.append({"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": title_plain, "description": desc,
              "inLanguage": "en", "isPartOf": {"@id": SITE + "/#website"},
              "primaryImageOfPage": {"@type": "ImageObject", "url": img}})
    g.append({"@type": "Article", "headline": h1, "description": desc, "inLanguage": "en",
              "datePublished": DATE, "dateModified": DATE, "keywords": ", ".join(keywords),
              "author": {"@id": SITE + "/#anna"}, "publisher": {"@id": SITE + "/#organization"},
              "image": img, "mainEntityOfPage": u,
              "citation": [{"@type": "CreativeWork", "name": SOURCES[k][0], "url": SOURCES[k][1]} for k in cite_keys]})
    g.append({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    items = []
    for i, (name, link) in enumerate(crumbs, 1):
        it = {"@type": "ListItem", "position": i, "name": name}
        if link:
            it["item"] = link
        items.append(it)
    g.append({"@type": "BreadcrumbList", "itemListElement": items})
    if extra:
        g.append(extra)
    return g


def faq_html(faq):
    d = "\n".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'  <section class="faq"><h2>People also ask</h2>{d}</section>\n'


def sources_html(keys):
    li = "\n".join(f'<li><a href="{esc(SOURCES[k][1])}" rel="noopener noreferrer" target="_blank">{esc(SOURCES[k][0])}</a></li>' for k in keys)
    return (f'<h2>Sources</h2>\n<ol class="sources">\n{li}\n</ol>\n'
            '<p class="fine">This page is general feeding information, not veterinary advice. A bird that is weak, fluffed up, '
            'not eating or breathing hard needs a veterinarian who sees birds.</p>\n')


def species_boxes(f):
    def box(who, v):
        cls, label = v
        return (f'<div class="verdict verdict-{cls}"><p class="verdict-label">{who}</p>'
                f'<h3>{esc(label)}</h3></div>')
    return ('<div class="species-verdicts" aria-label="Verdict by bird">'
            + box("Chickens", f["c"]) + box("Peafowl", f["p"]) + '</div>')


def build_food(f, idx):
    slug = page_slug(f)
    b = base_name(f)
    h1 = f"Can chickens and peacocks eat {b.lower()}?"
    title_plain = f"Can Chickens and Peacocks Eat {b}? | {BRAND}"
    title_html = esc(title_plain)
    desc = f"Can chickens and peacocks eat {b.lower()}? {f['summary']}"
    assert len(desc) <= 170, (slug, len(desc))
    kws = food_keywords(f)
    img_alt = f"Photo from the yard in Cyprus with the title {h1}"
    crumbs = [("Home", SITE + "/"), (HUB_H1, url(HUB_SLUG)), (b, None)]
    graph = graph_for(slug, title_plain, desc, h1, f["faq"], crumbs, kws, f["src"])
    related = "\n".join(
        f'<li><a href="/{page_slug(r)}/">Can chickens and peacocks eat {esc(base_name(r).lower())}?</a> '
        f'({esc(r["c"][1])})</li>' for r in (next(x for x in FOODS if x["slug"] == s) for s in f["rel"]))
    amount = "\n".join(f"<li>{esc(x)}</li>" for x in f["amount"])
    prep = "\n".join(f"<li>{esc(x)}</li>" for x in f["prep"])
    first = f["name"].lower().split(" (")[0]
    article = f'''
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/{HUB_SLUG}/">{esc(HUB_H1)}</a> · <span>{esc(b)}</span></nav>
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(f["summary"])}</p>
    <p class="fine">By <a href="/about/">Anna</a>, who raises peafowl and peachicks in Cyprus. Updated December 2026 ({DATE}).</p>
  </header>
  {species_boxes(f)}
<p class="answer"><strong>Short answer:</strong> {esc(f["answer"])}</p>
<h2>How much and how often</h2>
<ul>
{amount}
</ul>
<p class="fine">{esc(COMMON_PEAFOWL_NOTE)} A complete ration should stay the base: chicken feed, or turkey or game-bird feed for peafowl. Treats stay at about 10% or less.</p>
<h2>How to prepare {esc(first)}</h2>
<ol>
{prep}
</ol>
<h2>Risks to watch for</h2>
<p>{esc(f["risks"])}</p>
<h2>{esc(f["more"][0])}</h2>
<p>{esc(f["more"][1])}</p>
{faq_html(f["faq"])}<h2>More foods</h2>
<ul>
<li><a href="/{HUB_SLUG}/">Full list: what can peacocks and chickens eat?</a></li>
{related}
<li><a href="/feeding/?q={quote(first)}">Check another food with the food checker</a></li>
<li><a href="/guides/foods-toxic-to-birds/">Foods toxic to birds</a></li>
</ul>
{sources_html(f["src"])}</article>
'''
    out = (head(slug, title_html, desc, h1, kws, img_alt, graph) + body_top + article
           + share_bar(slug, slug, title_html, desc, h1) + tail)
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")
    return slug, h1, desc


HUB_FAQ = [
    ("What can chickens and peacocks eat?",
     "Both do best on a complete feed (layer or grower feed for chickens, turkey or game-bird feed for peafowl), with grains, chopped greens, vegetables, fruit and insects as extras. Treats should stay at about 10% of the diet."),
    ("Can peacocks eat chicken feed?",
     "Chicken feed will not harm peafowl, but Kansas State University Extension says turkey or game-bird feed gives better results because it has more protein."),
    ("Can chickens and peacocks live together?",
     "They are often kept together, but the University of Nebraska extension guide warns that peafowl are very susceptible to blackhead disease, especially where chickens are on the same place. Ask a vet about prevention."),
    ("What foods are toxic to chickens and peacocks?",
     "Avoid avocado, chocolate and caffeine, raw or dried beans, green potatoes and tomato leaves, onion and garlic, rhubarb, moldy or rotten food, and very salty food."),
    ("How many treats can chickens and peacocks have?",
     "Keep treats, scratch grain and scraps to about 10% of the diet, or what the flock finishes in 15 to 20 minutes, after the complete feed."),
    ("Can baby chicks and peachicks eat treats?",
     "Keep them on a complete starter feed. Extension guidance says not to feed layer feed or whole grain to day-old game birds, and one feed company advises waiting until the first egg to add treats for chickens."),
]
HUB_SRC = ["purina_treats", "ext_feed", "kstate", "neb", "ucd", "uga", "merck_myco", "merck_pois"]

EXTRA_ROWS = [
    ("Onion and garlic", "dangerous", "Avoid. Strong flavors taint eggs; onions also appear on our toxic list."),
    ("Raw or dried beans", "dangerous", "Do not feed. They contain hemagglutinin, which interferes with digestion."),
    ("Rhubarb", "dangerous", "Do not feed. Anthraquinones act as a laxative, and cold-damaged rhubarb can carry dangerous oxalic acid."),
    ("Moldy or rotten food", "dangerous", "Do not feed. Mold toxins sicken poultry."),
    ("Very salty food", "dangerous", "Do not feed. Salt poisoning is documented in poultry."),
]


def build_hub():
    slug = HUB_SLUG
    h1 = HUB_H1
    title_plain = f"What Can Peacocks and Chickens Eat? Food List | {BRAND}"
    title_html = esc(title_plain)
    desc = ("What can peacocks and chickens eat? A searchable safe and unsafe food list for peafowl and chickens, "
            "with a yes or no, how much, and sources for 20 common foods.")
    kws = ["what can peacocks eat", "what can chickens eat", "what can peacocks and chickens eat",
           "can peacocks eat chicken feed", "what do peafowl eat", "safe foods for chickens", "foods toxic to chickens",
           "foods toxic to peacocks", "chicken treats list", "peafowl diet", "can chickens and peacocks eat the same food"]
    kws += [f"can chickens eat {base_name(f).lower()}" for f in FOODS[:6]]
    crumbs = [("Home", SITE + "/"), (h1, None)]
    item_list = {"@type": "ItemList", "name": "Foods checked for chickens and peafowl", "numberOfItems": len(FOODS),
                 "itemListElement": [{"@type": "ListItem", "position": i, "name": f"Can chickens and peacocks eat {base_name(f).lower()}?",
                                      "url": url(page_slug(f))} for i, f in enumerate(FOODS, 1)]}
    graph = graph_for(slug, title_plain, desc, h1, HUB_FAQ, crumbs, kws, HUB_SRC, extra=item_list)
    rows = []
    for f in FOODS:
        rows.append(
            f'<tr data-verdict-row="{f["c"][0]}" data-search="{esc(f["name"].lower() + " " + f["summary"].lower())}">'
            f'<th scope="row"><a href="/{page_slug(f)}/">{esc(f["name"])}</a></th>'
            f'<td><span class="pill pill-{f["c"][0]}">{esc(f["c"][1])}</span></td>'
            f'<td><span class="pill pill-{f["p"][0]}">{esc(f["p"][1])}</span></td>'
            f'<td>{esc(f["summary"])}</td></tr>')
    for name, v, note in EXTRA_ROWS:
        rows.append(
            f'<tr data-verdict-row="{v}" data-search="{esc(name.lower() + " " + note.lower())}">'
            f'<th scope="row"><a href="/guides/foods-toxic-to-birds/">{esc(name)}</a></th>'
            f'<td><span class="pill pill-{v}">{VERDICT_LABEL[v]}</span></td>'
            f'<td><span class="pill pill-{v}">{VERDICT_LABEL[v]}</span></td>'
            f'<td>{esc(note)}</td></tr>')
    cards = "\n".join(f'<li><a href="/{page_slug(f)}/">{esc(base_name(f))}</a></li>' for f in FOODS)
    article = f'''
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> · <span>{esc(h1)}</span></nav>
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">A yes or no for 20 common foods, for chickens and for peafowl, with the reason and the source.</p>
    <p class="fine">By <a href="/about/">Anna</a>, who raises peafowl and peachicks in Cyprus. Updated December 2026 ({DATE}).</p>
  </header>
<p class="answer"><strong>Short answer:</strong> Chickens and peafowl can both eat a wide range of vegetables, fruit, grains and greens as treats. A complete feed should still make up about 90% of the diet. Avoid avocado, chocolate, raw or dried beans, green potato and tomato greens, moldy or salty food.</p>
<h2>Safe and unsafe foods table</h2>
<div class="food-filter" data-food-filter>
  <label class="visually-hidden" for="food-filter-input">Search the list</label>
  <input id="food-filter-input" type="search" placeholder="Search a food, for example watermelon" autocomplete="off" data-food-search>
  <div class="food-filter-buttons" role="group" aria-label="Filter by answer">
    <button type="button" class="chip is-active" data-food-verdict="all">All</button>
    <button type="button" class="chip" data-food-verdict="safe">OK to feed</button>
    <button type="button" class="chip" data-food-verdict="limit">Only a little</button>
    <button type="button" class="chip" data-food-verdict="dangerous">Do not feed</button>
  </div>
  <p class="fine" data-food-count role="status" aria-live="polite"></p>
</div>
<div class="table-wrap"><table class="food-table" data-food-table>
<thead><tr><th scope="col">Food</th><th scope="col">Chickens</th><th scope="col">Peafowl</th><th scope="col">Short answer</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></div>
<p class="fine" data-food-empty hidden>Nothing in the list matches. Try the <a href="/feeding/">food checker</a>, and do not feed an unknown food until you have checked it against the <a href="/guides/foods-toxic-to-birds/">toxic food list</a>.</p>
<p class="fine">{esc(COMMON_PEAFOWL_NOTE)}</p>
<h2>The 90/10 rule for treats</h2>
<p>Feed companies and extension services give the same advice for chickens: a complete feed makes up at least 90% of the diet, and treats, scraps and scratch grain stay at about 10% or less. Extension guidance adds a simple practical limit: only as much as the flock finishes in 15 to 20 minutes, offered after the complete feed. Too many scraps can lower egg production, because birds fill up on food that is not balanced.</p>
<h2>What peafowl eat that chickens do not</h2>
<p>Chickens do well on a layer, grower or starter feed made for their age. Peafowl are different. Kansas State University Extension says peafowl should be fed turkey or game-bird feed, and that chicken feed will not harm them but gives poorer results because it has less protein. The University of Nebraska extension guide describes a 28% protein turkey starter for young peafowl and a grower of about 14% protein for adults. It says adults can also have whole grains, chopped greens and vegetables, and insects, but grains alone are not enough. Grit, oyster shell and clean water should always be available.</p>
<h2>Foods never to feed</h2>
<p>Avocado, chocolate and caffeine, raw or dried beans, green or sprouted potatoes, tomato leaves and stems, rhubarb, moldy or rotten food, and very salty food are the main ones. Onion and garlic are best avoided because they taint eggs. Our <a href="/guides/foods-toxic-to-birds/">foods toxic to birds</a> guide has the full list, and two pages here explain the most common questions: <a href="/{page_slug(FOODS[-2])}/">avocado</a> and <a href="/{page_slug(FOODS[-1])}/">chocolate</a>.</p>
<h2>Chickens and peafowl together</h2>
<p>Many keepers house them together. The Nebraska guide warns that peafowl are very susceptible to blackhead disease, especially where chickens share the same place, and recommends a preventive in the water when turkey feed is used. Talk to a vet about this before mixing flocks.</p>
<h2>All the food pages</h2>
<ul class="food-links">
{cards}
</ul>
{faq_html(HUB_FAQ)}<h2>More from the yard</h2>
<ul>
<li><a href="/feeding/">Food checker: type any food</a></li>
<li><a href="/guides/foods-toxic-to-birds/">Foods toxic to birds</a></li>
<li><a href="/guides/can-birds-eat-eggshells/">Can birds eat eggshells?</a></li>
<li><a href="/guides/bird-molting/">Helping a molting bird</a></li>
</ul>
{sources_html(HUB_SRC)}</article>
'''
    img_alt = f"Photo from the yard in Cyprus with the title {h1}"
    out = (head(slug, title_html, desc, h1, kws, img_alt, graph) + body_top + article
           + share_bar(slug, slug, title_html, desc, h1) + tail)
    out = out.replace('<script type="module" src="/js/site.js"></script>',
                      '<script type="module" src="/js/site.js"></script>\n  <script type="module" src="/js/food-table.js"></script>')
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")
    return slug, h1, desc


def make_images(specs):
    import make_social_images as m
    (ROOT / "assets" / "pin").mkdir(exist_ok=True)
    for slug, eyebrow, title, sub, photo in specs:
        m.og_image(slug, eyebrow, title, sub, [(photo, 0.5)])
        m.pin_image(slug, eyebrow, title, sub, [(photo, 0.5)])


def update_sitemap(slugs):
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    add = ""
    for i, slug in enumerate(slugs):
        if f"<loc>{url(slug)}</loc>" in s:
            continue
        pr = "0.9" if slug == HUB_SLUG else "0.7"
        add += (f"  <url>\n    <loc>{url(slug)}</loc>\n    <lastmod>{DATE}</lastmod>\n"
                f"    <changefreq>weekly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n")
    s = s.replace("</urlset>", add + "</urlset>")
    p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    built, specs = [], []
    hub = build_hub()
    built.append(hub[0])
    specs.append((HUB_SLUG, "FOOD GUIDE", HUB_H1, "Safe and unsafe foods, with sources", "peachick-bowl"))
    for i, f in enumerate(FOODS):
        slug, h1, _ = build_food(f, i)
        built.append(slug)
        specs.append((slug, "FOOD GUIDE", "Can Chickens and Peacocks Eat " + base_name(f) + "?",
                      f"Chickens: {f['c'][1]}. Peafowl: {f['p'][1]}.", PHOTOS[i % len(PHOTOS)]))
    if "--no-images" not in sys.argv:
        make_images(specs)
    update_sitemap(built)
    print("built", len(built), "pages")
