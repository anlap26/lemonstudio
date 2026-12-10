#!/usr/bin/env python3
"""Build the food reference pages in English, Spanish, Portuguese, German and French.

Template pieces (site header, share bar, footer) come from
guides/can-birds-eat-eggshells/index.html so the pages match the site.
English content: tools/food_data.py, tools/food_data_new.py, strings in tools/i18n/ui_en.py.
Other languages: tools/i18n/ui_<lang>.py (UI strings) and tools/i18n/foods_<lang>.txt (food texts).
Usage: python3 tools/build_pages.py [--no-images]
"""
import html
import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "i18n"))
from food_data import FOODS as FOODS_A, SOURCES, COMMON_PEAFOWL_NOTE  # noqa: E402
from food_data_new import NEW_FOODS  # noqa: E402
from food_data_batch3 import NEW_FOODS3  # noqa: E402
from food_data_batch4 import NEW_FOODS4  # noqa: E402
from food_data_batch5 import NEW_FOODS5, NEW_SOURCES5, EXTRA_REL5  # noqa: E402
from food_data_batch6 import NEW_FOODS6, NEW_SOURCES6, EXTRA_REL6, SEO6  # noqa: E402

SOURCES.update(NEW_SOURCES5)
SOURCES.update(NEW_SOURCES6)
for _k, _v in EXTRA_REL6.items():
    EXTRA_REL5.setdefault(_k, [])
    EXTRA_REL5[_k] = EXTRA_REL5[_k] + [x for x in _v if x not in EXTRA_REL5[_k]]

SITE = "https://lemonstudiocy.com"
DATE = "2026-12-04"
BRAND = "Pava, Hen & Rooster"
LANGS = ["en", "es", "pt", "de", "fr"]
# Russian has single food pages only for the foods that appear in tools/i18n/foods_ru*.txt (no Russian food hub; the
# breadcrumb points to /ru/guides/). Every other food page keeps the five LANGS.
LANGS_ALL = LANGS + ["ru"]
DATE_DEFAULT = "2026-12-04"
# Pages whose text changed after first publication: (lang, food slug) -> modified date.
# dateModified and the visible "updated" date use it; datePublished keeps the food date.
UPDATED = {
    ("de", s): "2026-12-06"
    for s in ("pomegranate", "mango", "pineapple", "spinach", "celery", "oranges")
}
MODIFIED = None

# SEO title/description overrides for food pages, keyed by (lang, food slug).
# 2026-12-10: rewritten titles for DE/FR pages that ranked at positions 3-10 with almost no clicks (GB-114).
SEO_OVERRIDES = {
    ('de', 'pineapple'): {
        "title": "Dürfen Hühner Ananas essen? Ja, in kleinen Mengen – Tipps",
        "desc": "Dürfen Hühner Ananas essen? Ja, in kleinen Mengen: reifes Fruchtfleisch in kleinen Stücken, Schale und Strunk weglassen. Menge, Zubereitung und Risiken.",
    },
    ('de', 'pomegranate'): {
        "title": "Dürfen Hühner Granatapfel essen? Ja – Kerne sind beliebt",
        "desc": "Dürfen Hühner Granatapfel essen? Ja. Die roten Kerne sind ein sicheres Leckerli: ein Löffel pro Tier oder ein halber Granatapfel für eine kleine Gruppe.",
    },
    ('de', 'cauliflower'): {
        "title": "Dürfen Hühner Blumenkohl fressen? Ja, roh oder gekocht",
        "desc": "Dürfen Hühner Blumenkohl fressen? Ja, roh oder gekocht: Röschen, Strunk und Blätter in kleinen Mengen. Wie viel, wie oft und worauf Sie achten sollten.",
    },
    ('de', 'mandarins'): {
        "title": "Dürfen Hühner Mandarinen essen? Ja, 1–2 Spalten pro Tier",
        "desc": "Dürfen Hühner Mandarinen und Clementinen essen? Ja, ein bis zwei Spalten Fruchtfleisch pro Tier, höchstens ein paar Mal pro Woche. Die Schale weglassen.",
    },
    ('de', 'kiwi'): {
        "title": "Dürfen Hühner Kiwi fressen? Ja, ein paar kleine Stücke",
        "desc": "Dürfen Hühner Kiwi fressen? Ja, ein wenig: ein paar kleine Stücke reifes Fruchtfleisch pro Tier, zwei- bis dreimal pro Woche. Die pelzige Schale weglassen.",
    },
    ('de', 'peanuts'): {
        "title": "Dürfen Hühner Erdnüsse fressen? Ja, ungesalzen, ohne Schimmel",
        "desc": "Dürfen Hühner Erdnüsse fressen? Ja, 1–2 geschälte, ungesalzene Erdnüsse pro Tier, 1–2 Mal pro Woche. Nur frische, denn Schimmel kann Aflatoxin enthalten.",
    },
    ('de', 'broccoli'): {
        "title": "Brokkoli für Hühner: Ja, sicher – roh oder gekocht",
        "desc": "Brokkoli für Hühner: Ja, Brokkoli ist ein sicheres Gemüse, roh oder gekocht. Röschen, Blätter oder Strunk, ein paar Röschen pro Tier als Leckerli.",
    },
    ('de', 'spinach'): {
        "title": "Dürfen Hühner Spinat fressen? Ja, in Maßen, mit anderem Grün",
        "desc": "Dürfen Hühner Spinat fressen? Ja, in Maßen: ein paar Blätter pro Tier, gemischt mit anderem Grünzeug. Warum zu viel Spinat die Legeleistung senken kann.",
    },
    ('de', 'celery'): {
        "title": "Sellerie für Hühner: Ja, sicher – aber kurz hacken",
        "desc": "Sellerie für Hühner: Ja, Stangensellerie ist sicher, aber wasserreich. Stangen und Blätter kurz hacken und nur ein paar Stücke pro Tier geben.",
    },
    ('de', 'mushrooms'): {
        "title": "Dürfen Hühner Champignons essen? Wildpilze: niemals",
        "desc": "Dürfen Hühner Champignons oder Pilze essen? Keine Wildpilze: Manche sind giftig. Zuchtchampignons aus dem Laden sind kein bekanntes Gift, aber unnötig.",
    },
    ('de', 'mango'): {
        "title": "Dürfen Hühner Mango essen? Ja, in kleinen Mengen – ohne Kern",
        "desc": "Dürfen Hühner Mango essen? Ja, in kleinen Mengen: reifes Fruchtfleisch in kleinen Stücken, den großen Kern entfernen. Getrocknete Mango lieber weglassen.",
    },
    ('fr', 'pineapple'): {
        "title": "Ananas pour les poules : oui, en petite quantité – conseils",
        "desc": "Ananas pour les poules : oui, en petite quantité. Proposez de petits morceaux de chair mûre et laissez de côté la peau piquante et le cœur ligneux.",
    },
    ('fr', 'oatmeal'): {
        "title": "Flocons d’avoine pour les poules : oui, nature, crus ou cuits",
        "desc": "Flocons d’avoine pour les poules : oui, des flocons nature, crus ou cuits à l’eau. Une ou deux cuillerées par poule, sans sucre, lait ni sel ajoutés.",
    },
    ('fr', 'broccoli'): {
        "title": "Brocoli pour les poules : oui, cru ou cuit, en petite quantité",
        "desc": "Brocoli pour les poules : oui, le brocoli est un légume sans danger, cru ou cuit. Fleurettes, feuilles ou tige hachée, quelques fleurettes par poule.",
    },
    ('fr', 'celery'): {
        "title": "Céleri pour les poules : oui, coupé court et en petite quantité",
        "desc": "Céleri pour les poules : oui, c’est un légume sans danger, fait presque uniquement d’eau. Coupez-le court. Quantité, préparation, risques et sources.",
    },
    ('fr', 'sweet-potatoes'): {
        "title": "Patate douce pour les poules : oui, cuite et nature",
        "desc": "Patate douce pour les poules : oui, cuite et nature. Écartez la peau et les parties vertes ou germées. Quantité, préparation, risques et sources.",
    },
    ('de', 'lentils'): {
        "title": 'Dürfen Hühner Linsen fressen? Ja, gekocht – keine rohen oder trockenen',
        "desc": 'Dürfen Hühner Linsen fressen? Ja, gekocht und ungewürzt: ein bis zwei Esslöffel pro Tier. Rohe oder trockene Linsen nicht geben, sie enthalten Lektine.',
    },
    ('de', 'oranges'): {
        "title": 'Dürfen Hühner Orangen essen? Ja, ein paar geschälte Spalten',
        "desc": 'Dürfen Hühner Orangen essen? Ja, ein paar geschälte Spalten als seltenes Leckerli. Zitrus ist sauer, manche Vögel lehnen es ab. Menge und Tipps.',
    },
    ('es', 'cabbage'): {
        "title": '¿Pueden las gallinas comer repollo? Sí, crudo y en hojas',
        "desc": '¿Pueden las gallinas comer repollo? Sí, el repollo crudo es una verdura segura. Ofrezca hojas frescas o cuelgue una cabeza, con raciones moderadas.',
    },
    ('fr', 'spinach'): {
        "title": 'Épinards pour les poules : oui, avec modération',
        "desc": 'Épinards pour les poules : oui, avec modération. Quelques feuilles mélangées à d’autres verdures, pas seulement des épinards. Quantité et risques.',
    },
    ('fr', 'mango'): {
        "title": 'Mangue pour les poules : oui, chair mûre en petite quantité',
        "desc": 'Mangue pour les poules : oui, en petite quantité. Chair mûre en petits morceaux, retirez le gros noyau. Quantité, préparation et risques.',
    },
    ('pt', 'onions'): {
        "title": 'Galinha pode comer cebola? Não, é melhor evitar',
        "desc": 'Galinha pode comer cebola? Não. A cebola e o alho podem danificar os glóbulos vermelhos. Crua ou cozida, não ofereça. O que fazer se ela comeu.',
    },
    ('ru', 'lentils'): {
        "title": 'Можно ли птицам чечевицу? Да, курам и павлинам – только варёную',
        "desc": 'Можно ли птицам чечевицу? Да, курам и павлинам можно давать варёную чечевицу без добавок, маленькими ложками. Сухую и сырую не давайте: в ней есть лектины.',
    },
}

for (_l, _s), (_t, _d) in SEO6.items():
    SEO_OVERRIDES[(_l, _s)] = {"title": _t, "desc": _d}

RELATED_H = {
    "en": "Related guides",
    "ru": "Читайте также",
    "el": "Διαβάστε επίσης",
    "de": "Lesen Sie auch",
    "es": "También le puede interesar",
    "fr": "À lire aussi",
    "pt": "Leia também",
}

def pick_food_related(f, n=6):
    preferred = [s for s in (f.get("rel") or []) if s != f["slug"]]
    preferred += [s for s in EXTRA_REL5.get(f["slug"], []) if s not in preferred and s != f["slug"]]
    seen = set(preferred) | {f["slug"]}
    others = [x for x in FOODS if x["slug"] not in seen]
    def score(other):
        s = 0
        if other["c"][0] == f["c"][0]:
            s += 20
        if other["p"][0] == f["p"][0]:
            s += 10
        return s
    others.sort(key=score, reverse=True)
    return (preferred + [x["slug"] for x in others])[:n]

FOODS = FOODS_A + NEW_FOODS + NEW_FOODS3 + NEW_FOODS4 + NEW_FOODS5 + NEW_FOODS6
TEMPLATE = ROOT / "guides" / "can-birds-eat-eggshells" / "index.html"
PHOTOS = ["peachick-bowl", "peachick-bowl-2", "hens-blanket", "pava-peahen", "pava-closeup",
          "rooster-swing", "young-bird-floor", "peafowl-train", "first-flight", "peafowl-train-2"]
ALWAYS_SOURCES = ["ucd_cvet", "ncsu_duck"]
HUB_SRC = ["purina_treats", "ext_feed", "kstate", "neb", "ucd", "uga", "merck_myco", "merck_pois", "ucd_cvet", "ncsu_duck", "ext_geese"]

UIS = {l: importlib.import_module(f"ui_{l}").UI for l in LANGS_ALL}


def esc(s):
    return html.escape(s, quote=True)


CYR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
               ["a","b","v","g","d","e","e","zh","z","i","y","k","l","m","n","o","p","r","s","t","u","f","kh","ts","ch","sh","shch","","y","","e","yu","ya"]))


def slugify(s):
    s = "".join(CYR.get(c, c) for c in s.lower())
    s = s.replace("ß", "ss").replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\(.*?\)", " ", s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ------------------------------------------------------------ food texts
def parse_foods(path):
    data, cur = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#!"):
            continue
        if line.startswith("## "):
            cur = data.setdefault(line[3:].strip(), dict(amount=[], prep=[], faq=[]))
            continue
        k, _, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if k in ("amount", "prep"):
            cur[k].append(v)
        elif k == "q":
            cur["faq"].append([v, ""])
        elif k == "a":
            cur["faq"][-1][1] = v
        else:
            cur[k] = v
    return data


def parse_lang_files(lang):
    """Merge tools/i18n/foods_<lang>.txt with the per-batch files foods_<lang>_b*.txt."""
    data = {}
    base = ROOT / "tools" / "i18n"
    files = sorted(base.glob(f"foods_{lang}.txt")) + sorted(base.glob(f"foods_{lang}_b*.txt"))
    for fp in files:
        data.update(parse_foods(fp))
    return data


def langs_for(slug):
    """Languages that have a page for this food."""
    return LANGS + (["ru"] if slug in RU_SLUGS else [])


def food_views(lang):
    """slug -> view dict for the language."""
    if lang == "en":
        out = {}
        for f in FOODS:
            out[f["slug"]] = dict(name=f["name"], obj=f["name"].split(" (")[0].lower(), lab=f["c"][1], summary=f["summary"],
                                  answer=f["answer"], amount=f["amount"], prep=f["prep"], risks=f["risks"],
                                  more=f.get("more"), faq=f["faq"])
        return out
    data = parse_lang_files(lang)
    missing = [f["slug"] for f in FOODS if f["slug"] not in data]
    if missing and lang != "ru":
        raise SystemExit(f"{lang}: missing foods {missing}")
    out = {}
    for f in FOODS:
        if f["slug"] not in data:
            continue
        d = data[f["slug"]]
        for k in ("name", "obj", "lab", "summary", "answer", "risks"):
            assert d.get(k), (lang, f["slug"], k)
        assert len(d["amount"]) >= 3 and len(d["prep"]) >= 2 and len(d["faq"]) >= 3, (lang, f["slug"])
        d["more"] = None
        d["faq"] = [tuple(x) for x in d["faq"]]
        out[f["slug"]] = d
    return out


VIEWS = {}
FOOD = {f["slug"]: f for f in FOODS}
RU_SLUGS = set(parse_lang_files("ru"))


def view(lang, slug):
    if lang not in VIEWS:
        VIEWS[lang] = food_views(lang)
    return VIEWS[lang][slug]


# ------------------------------------------------------------ paths
def food_slug(lang, slug):
    ui = UIS[lang]
    v = view(lang, slug)
    sw = slugify(v["name"]) if lang != "en" else slug
    return ui["slug_pat"].format(sw=sw)


def food_path(lang, slug):
    p = UIS[lang]["prefix"]
    return f"{p}/{food_slug(lang, slug)}/"


def hub_path(lang):
    return f"{UIS[lang]['prefix']}/{UIS[lang]['hub']['slug']}/"


def q_text(lang, slug):
    v = view(lang, slug)
    return UIS[lang]["q"].format(obj=v["obj"])


def title_name(lang, slug):
    return view(lang, slug)["name"].split(" (")[0]


# ------------------------------------------------------------ template
tpl = TEMPLATE.read_text(encoding="utf-8")
ld_nodes = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', tpl, re.S).group(1))["@graph"][:3]
body_top_en = tpl[tpl.index('<body class="">'):tpl.index('<div class="page-shell"><main id="content" class="prose">') + len('<div class="page-shell"><main id="content" class="prose">')]
share_tpl = tpl[tpl.index('<section class="share-bar"'):tpl.index('<section class="support-card"')]
tail_en = tpl[tpl.index('<section class="support-card"'):]
t_title = "Can Birds Eat Eggshells? | Pava, Hen &amp; Rooster"
t_desc = ("Can birds eat eggshells and boiled eggs? Yes, if the shell is boiled and crushed and the egg is cooked. "
          "Why chickens and peafowl eat their eggs, and how to stop it.")
t_h1 = "Can birds eat eggshells?"
t_slug = "can-birds-eat-eggshells"
t_path = "guides/can-birds-eat-eggshells"


def share_bar(lang, path, img_slug, title_html, desc, h1):
    ui = UIS[lang]
    s = share_tpl
    pin_desc = desc + f" {BRAND}, Cyprus."
    t_pin = t_desc + " Pava, Hen & Rooster, Cyprus."
    assert quote(t_pin, safe="") in s
    s = s.replace(quote(t_pin, safe=""), quote(pin_desc, safe=""))
    s = s.replace(esc(t_pin), esc(pin_desc))
    s = s.replace(t_desc, esc(desc))
    s = s.replace(f"assets/pin/{t_slug}", f"assets/pin/{img_slug}").replace(f"assets%2Fpin%2F{t_slug}", f"assets%2Fpin%2F{img_slug}")
    s = s.replace(t_path, path.strip("/")).replace(t_path.replace("/", "%2F"), path.strip("/").replace("/", "%2F"))
    s = s.replace(quote(t_h1, safe=""), quote(h1, safe=""))
    s = s.replace(t_title, title_html)
    s = s.replace(t_h1, esc(h1))
    s = s.replace("Share This Guide or Save for Later", esc(ui["share_title"]))
    s = s.replace("Pin it, send it to a friend, or copy the link.", esc(ui["share_hint"]))
    return s


def body_top(lang):
    ui = UIS[lang]
    s = re.sub(r'\s*<p>More food questions:.*?</p>', "", body_top_en, flags=re.S)
    if lang != "en":
        s = s.replace("Skip to content", esc(ui["skip"]))
    return s


def tail(lang):
    ui = UIS[lang]
    if lang == "en":
        return tail_en
    s = tail_en
    sp, fl = ui["support"], ui["flock"]
    i = s.index('<section class="support-card"')
    j = s.index('<ul class="social">')
    new = f'''<section class="support-card" aria-labelledby="support-title">
  <p class="eyebrow">{esc(sp["eyebrow"])}</p>
  <h2 id="support-title">{esc(sp["h"])}</h2>
  <p>{esc(sp["p1"])}</p>
  <p>{sp["p2"]}</p>
  <p><a class="btn btn-gold" href="https://whydonate.com/fundraising/safe-garden-for-peacock-pava-hen-on-cyprus" rel="noopener noreferrer">{esc(sp["btn"])}</a></p>
</section>
</main><aside class="flock-card" aria-label="{esc(fl["eyebrow"])}">
  <p class="eyebrow">{esc(fl["eyebrow"])}</p>
  <h2>{esc(fl["h"])}</h2>
  <p>{esc(fl["p1"])}</p>
  <p>{esc(fl["p2"])}</p>
  <p class="flock-link"><a href="/sanctuary/">{esc(fl["link"])}</a></p>
  <a class="btn btn-gold btn-block" href="https://whydonate.com/fundraising/safe-garden-for-peacock-pava-hen-on-cyprus" rel="noopener noreferrer">{esc(fl["btn"])}</a>
  <button class="btn btn-ghost btn-block" type="button" data-share>{esc(fl["share"])}</button>
  <p class="share-status" data-share-status role="status"></p>
  '''
    s = new + s[j:]
    s = s.replace("English only. Older addresses on this domain redirect here.", esc(ui["footer_note"]))
    return s


# ------------------------------------------------------------ head, json-ld
def alternates(paths):
    """paths: lang -> path"""
    out = ""
    for l in paths:
        out += f'  <link rel="alternate" hreflang="{l}" href="{SITE}{paths[l]}">\n'
    out += f'  <link rel="alternate" hreflang="x-default" href="{SITE}{paths["en"]}">\n'
    return out


def head(lang, path, paths, slug_img, title_html, desc, h1, keywords, img_alt, graph):
    ui = UIS[lang]
    u = SITE + path
    img = f"{SITE}/assets/og/{slug_img}.jpg"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{title_html}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="keywords" content="{esc(", ".join(keywords))}">
  <link rel="canonical" href="{u}">
{alternates(paths)}  <meta property="og:type" content="article">
  <meta property="og:site_name" content="{esc(BRAND)}">
  <meta property="og:locale" content="{ui["locale"]}">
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
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}window.gtag=window.gtag||gtag;gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);(function(){{try{{if(localStorage.getItem('lemonstudiocy-consent')==='accepted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}}}catch(e){{}}}})();</script>
  <script src="/js/ga.js" defer></script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>
</head>
'''


def graph_for(lang, path, slug_img, title_plain, desc, h1, faq, crumbs, keywords, cite_keys, extra=None):
    u = SITE + path
    img = f"{SITE}/assets/og/{slug_img}.jpg"
    g = []
    for n in ld_nodes:
        n = dict(n)
        if n["@type"] == "WebSite":
            n["inLanguage"] = LANGS + (["ru"] if lang == "ru" else [])
        g.append(n)
    g.append({"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": title_plain, "description": desc,
              "inLanguage": lang, "isPartOf": {"@id": SITE + "/#website"},
              "primaryImageOfPage": {"@type": "ImageObject", "url": img}})
    g.append({"@type": "Article", "headline": h1, "description": desc, "inLanguage": lang,
              "datePublished": DATE, "dateModified": MODIFIED or DATE, "keywords": ", ".join(keywords),
              "author": {"@id": SITE + "/#anna"}, "publisher": {"@id": SITE + "/#organization"},
              "image": img, "mainEntityOfPage": u,
              "citation": [{"@type": "CreativeWork", "name": SOURCES[k][0], "url": SOURCES[k][1], "inLanguage": "en"} for k in cite_keys]})
    g.append({"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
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


def faq_html(ui, faq):
    d = "\n".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'  <section class="faq"><h2>{esc(ui["h_faq"])}</h2>{d}</section>\n'


def sources_html(ui, keys):
    li = "\n".join(f'<li><a href="{esc(SOURCES[k][1])}" rel="noopener noreferrer" target="_blank">{esc(SOURCES[k][0])}</a></li>' for k in keys)
    note = f'<p class="fine">{esc(ui["src_note"])}</p>\n' if ui["src_note"] else ""
    return (f'<h2>{esc(ui["h_sources"])}</h2>\n{note}<ol class="sources">\n{li}\n</ol>\n'
            f'<p class="fine">{esc(ui["disclaimer"])}</p>\n')


def lang_switch(lang, paths):
    items = []
    for l in paths:
        u = UIS[l]
        if l == lang:
            items.append(f'<span aria-current="page" lang="{l}">{esc(u["name"])}</span>')
        else:
            items.append(f'<a href="{paths[l]}" hreflang="{l}" lang="{l}">{esc(u["name"])}</a>')
    return '<nav class="lang-switch" aria-label="Language">' + " · ".join(items) + "</nav>"


def species_boxes(ui, f, v):
    def box(who, cls):
        return (f'<div class="verdict verdict-{cls}"><p class="verdict-label">{esc(who)}</p>'
                f'<h3>{esc(v["lab"])}</h3></div>')
    return ('<div class="species-verdicts">' + box(ui["chickens"], f["c"][0]) + box(ui["peafowl"], f["p"][0]) + '</div>')


def food_keywords(lang, slug):
    ui = UIS[lang]
    v = view(lang, slug)
    kws = [k.format(obj=v["obj"]) for k in ui["kw"]]
    sug = SUGGEST.get(lang, {}).get(slug, [])
    if lang == "en":
        sug = sug + BATCH5_EN.get(slug, [])
    return list(dict.fromkeys(kws + sug))


try:
    SUGGEST = json.loads((ROOT / "tools" / "autocomplete_all.json").read_text())
except OSError:
    SUGGEST = {}
try:
    BATCH5_EN = json.loads((ROOT / "tools" / "autocomplete_batch5_en.json").read_text())
except OSError:
    BATCH5_EN = {}


def all_paths(kind, slug=None):
    if kind == "hub":
        return {l: hub_path(l) for l in LANGS}
    return {l: food_path(l, slug) for l in langs_for(slug)}


def fit_desc(h1, summary, limit=168):
    full = f"{h1} {summary}"
    if len(full) <= limit:
        return full
    sents = re.split(r"(?<=[.!?])\s+", summary)
    out = h1
    for sn in sents:
        if len(out) + 1 + len(sn) <= limit:
            out += " " + sn
        else:
            break
    if out != h1 and len(out) >= 60:
        return out
    room = limit - len(h1) - 2
    cut = summary[:room].rsplit(" ", 1)[0].rstrip(",;:- ")
    return f"{h1} {cut}\u2026"


def with_suffix(t, ui):
    full = f"{t} | {ui['title_suffix']}"
    return full if len(full) <= 70 else t


def build_food(lang, f, idx):
    global DATE, MODIFIED
    DATE = f.get("date", DATE_DEFAULT)
    ui = UIS[lang]
    slug = f["slug"]
    MODIFIED = UPDATED.get((lang, slug))
    v = view(lang, slug)
    paths = all_paths("food", slug)
    path = paths[lang]
    img_slug = food_slug("en", slug)
    h1 = q_text(lang, slug)
    title_plain = with_suffix(h1, ui)
    desc = fit_desc(h1, v["summary"])
    seo = SEO_OVERRIDES.get((lang, slug))
    if seo:
        title_plain = seo["title"]
        desc = seo["desc"]
    kws = food_keywords(lang, slug)
    hub_u = SITE + hub_path(lang)
    crumbs = [(ui["home"], SITE + "/"), (ui["hub"]["name"], hub_u), (title_name(lang, slug), None)]
    cite = f["src"] + [k for k in ALWAYS_SOURCES if k not in f["src"]]
    graph = graph_for(lang, path, img_slug, title_plain, desc, h1, v["faq"], crumbs, kws, cite)
    if seo:
        for n in graph:
            if n.get("@type") == "Article":
                n["headline"] = title_plain
    rel_slugs = pick_food_related(f, n=len(FOODS))
    if lang == "ru":
        rel_slugs = [r for r in rel_slugs if r in RU_SLUGS][:6]
    else:
        rel_slugs = rel_slugs[:6]
    related = "\n".join(
        f'<li><a href="{food_path(lang, r)}">{esc(q_text(lang, r))}</a> ({esc(view(lang, r)["lab"])})</li>' for r in rel_slugs)
    if lang == "ru":
        related += ("\n<li><a href=\"/ru/kombikorm-dlya-kur-sostav-i-norma/\">Комбикорм для кур: состав, норма, как выбрать</a></li>"
                    "\n<li><a href=\"/ru/kalkulyator-korma-dlya-pticy/\">Калькулятор корма для птицы</a></li>"
                    "\n<li><a href=\"/ru/guides/\">Все гайды на русском</a></li>")
    full_u = "/" + UIS["en"]["hub"]["slug"] + "/" if lang == "ru" else hub_path(lang)
    amount = "\n".join(f"<li>{esc(x)}</li>" for x in v["amount"])
    prep = "\n".join(f"<li>{esc(x)}</li>" for x in v["prep"])
    first = v["obj"]
    more = ""
    if v.get("more"):
        more = f"<h2>{esc(v['more'][0])}</h2>\n<p>{esc(v['more'][1])}</p>\n"
    ducks = ui["ducks_no"] if f["c"][0] == "dangerous" else ui["ducks_ok"]
    peaf_note = (COMMON_PEAFOWL_NOTE if lang == "en" else ui["peafowl_note"])
    if f["c"][0] == "dangerous":
        prep_h = ui["h_prep_danger"]
    else:
        prep_h = ui["h_prep"] if lang != "en" else "How to prepare " + first
    article = f'''
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">{esc(ui["home"])}</a> · <a href="{hub_path(lang)}">{esc(ui["hub"]["name"])}</a> · <span>{esc(title_name(lang, slug))}</span></nav>
{lang_switch(lang, paths)}
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(v["summary"])}</p>
    <p class="fine">{ui["by"].format(date=MODIFIED or DATE)}</p>
  </header>
  {species_boxes(ui, f, v)}
<p class="answer"><strong>{esc(ui["short"])}</strong> {esc(v["answer"])}</p>
<h2>{esc(ui["h_amount"])}</h2>
<ul>
{amount}
</ul>
<p class="fine">{esc(peaf_note)} {esc(ui["ration_note"])}</p>
<h2>{esc(prep_h)}</h2>
<ol>
{prep}
</ol>
<h2>{esc(ui["h_risks"])}</h2>
<p>{esc(v["risks"])}</p>
{more}<h2>{esc(ui["h_ducks"])}</h2>
<p>{esc(ducks)}</p>
{faq_html(ui, v["faq"])}<!-- related:start --><section class="related-pages" aria-labelledby="related-h">
<h2 id="related-h">{esc(RELATED_H.get(lang, RELATED_H["en"]))}</h2>
<ul>
{related}
</ul>
<p><a href="{full_u}">{esc(ui["lnk_full"])}</a> · <a href="/feeding/?q={quote(first)}">{esc(ui["lnk_checker"])}</a> · <a href="/guides/foods-toxic-to-birds/">{esc(ui["lnk_toxic"])}</a></p>
</section><!-- related:end -->
{sources_html(ui, cite)}</article>
'''
    title_html = esc(title_plain)
    out = (head(lang, path, paths, img_slug, title_html, desc, h1, kws, ui["img_alt"].format(h1=h1), graph)
           + body_top(lang) + article + share_bar(lang, path, img_slug, title_html, desc, h1) + tail(lang))
    d = ROOT / path.strip("/")
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")
    return path


def build_hub(lang):
    global DATE, MODIFIED
    DATE = "2026-12-06"
    MODIFIED = None
    ui = UIS[lang]
    H = ui["hub"]
    paths = all_paths("hub")
    path = paths[lang]
    img_slug = UIS["en"]["hub"]["slug"]
    n = len(FOODS)
    h1 = H["name"]
    title_plain = with_suffix(H["title"], ui)
    desc = H["desc"].format(n=n)
    kws = list(H["kw"])
    if lang == "en":
        kws += [f"can chickens eat {view('en', f['slug'])['obj']}" for f in FOODS[:6]]
    kws += SUGGEST.get(lang, {}).get("_hub", [])
    kws = list(dict.fromkeys(kws))
    crumbs = [(ui["home"], SITE + "/"), (h1, None)]
    item_list = {"@type": "ItemList", "name": h1, "numberOfItems": n, "inLanguage": lang,
                 "itemListElement": [{"@type": "ListItem", "position": i, "name": q_text(lang, f["slug"]),
                                      "url": SITE + food_path(lang, f["slug"])} for i, f in enumerate(FOODS, 1)]}
    graph = graph_for(lang, path, img_slug, title_plain, desc, h1, H["faq"], crumbs, kws, HUB_SRC, extra=item_list)
    rows = []
    order = sorted(FOODS, key=lambda f: view(lang, f["slug"])["name"].casefold())
    for f in order:
        v = view(lang, f["slug"])
        rows.append(
            f'<tr data-verdict-row="{f["c"][0]}" data-search="{esc((v["name"] + " " + v["obj"] + " " + v["summary"]).lower())}">'
            f'<th scope="row"><a href="{food_path(lang, f["slug"])}">{esc(v["name"])}</a></th>'
            f'<td><span class="pill pill-{f["c"][0]}">{esc(v["lab"])}</span></td>'
            f'<td><span class="pill pill-{f["p"][0]}">{esc(v["lab"])}</span></td>'
            f'<td>{esc(v["summary"])}</td></tr>')
    beans = food_path(lang, "beans")
    for name, vd, note in H["extra"]:
        target = beans if vd == "dangerous" and name == H["extra"][0][0] else "/guides/foods-toxic-to-birds/"
        rows.append(
            f'<tr data-verdict-row="{vd}" data-search="{esc((name + " " + note).lower())}">'
            f'<th scope="row"><a href="{target}">{esc(name)}</a></th>'
            f'<td><span class="pill pill-{vd}">{esc(ui["verdict"][vd])}</span></td>'
            f'<td><span class="pill pill-{vd}">{esc(ui["verdict"][vd])}</span></td>'
            f'<td>{esc(note)}</td></tr>')
    cards = "\n".join(f'<li><a href="{food_path(lang, f["slug"])}">{esc(title_name(lang, f["slug"]))}</a></li>' for f in order)
    never = H["p_never"].format(avocado=food_path(lang, "avocado"), chocolate=food_path(lang, "chocolate"),
                                onions=food_path(lang, "onions"), coffee=food_path(lang, "coffee-grounds"))
    more_items = "\n".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in H["more"])
    th = "".join(f'<th scope="col">{esc(t)}</th>' for t in H["th"])
    article = f'''
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">{esc(ui["home"])}</a> · <span>{esc(h1)}</span></nav>
{lang_switch(lang, paths)}
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(H["lede"].format(n=n))}</p>
    <p class="fine">{ui["by"].format(date=DATE)}</p>
  </header>
<p class="answer"><strong>{esc(ui["short"])}</strong> {esc(H["short"])}</p>
<h2>{esc(H["h_table"])}</h2>
<div class="food-filter" data-food-filter data-count-text="{esc(H["count"])}">
  <label class="visually-hidden" for="food-filter-input">{esc(H["search_label"])}</label>
  <input id="food-filter-input" type="search" placeholder="{esc(H["search_ph"])}" autocomplete="off" data-food-search>
  <div class="food-filter-buttons" role="group" aria-label="{esc(H["search_label"])}">
    <button type="button" class="chip is-active" data-food-verdict="all">{esc(H["f_all"])}</button>
    <button type="button" class="chip" data-food-verdict="safe">{esc(ui["verdict"]["safe"])}</button>
    <button type="button" class="chip" data-food-verdict="limit">{esc(ui["verdict"]["limit"])}</button>
    <button type="button" class="chip" data-food-verdict="dangerous">{esc(ui["verdict"]["dangerous"])}</button>
  </div>
  <p class="fine" data-food-count role="status" aria-live="polite"></p>
</div>
<div class="table-wrap"><table class="food-table" data-food-table>
<thead><tr>{th}</tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></div>
<p class="fine" data-food-empty hidden>{H["empty"]}</p>
<p class="fine">{esc(COMMON_PEAFOWL_NOTE if lang == "en" else ui["peafowl_note"])}</p>
<h2>{esc(H["h_9010"])}</h2>
<p>{esc(H["p_9010"])}</p>
<h2>{esc(H["h_peafowl"])}</h2>
<p>{esc(H["p_peafowl"])}</p>
<h2>{esc(H["h_never"])}</h2>
<p>{never}</p>
<h2>{esc(H["h_together"])}</h2>
<p>{esc(H["p_together"])}</p>
<h2>{esc(H["h_ducks"])}</h2>
<p>{esc(H["p_ducks"])}</p>
<h2>{esc(H["h_all"])}</h2>
<ul class="food-links">
{cards}
</ul>
{faq_html(ui, H["faq"])}<h2>{esc(H["h_more"])}</h2>
<ul>
{more_items}
</ul>
{sources_html(ui, HUB_SRC)}</article>
'''
    title_html = esc(title_plain)
    out = (head(lang, path, paths, img_slug, title_html, desc, h1, kws, ui["img_alt"].format(h1=h1), graph)
           + body_top(lang) + article + share_bar(lang, path, img_slug, title_html, desc, h1) + tail(lang))
    out = out.replace('<script type="module" src="/js/site.js"></script>',
                      '<script type="module" src="/js/site.js"></script>\n  <script type="module" src="/js/food-table.js"></script>')
    d = ROOT / path.strip("/")
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")
    return path


def make_images(specs):
    import make_social_images as m
    (ROOT / "assets" / "pin").mkdir(exist_ok=True)
    for slug, eyebrow, title, sub, photo in specs:
        if (ROOT / "assets" / "og" / f"{slug}.jpg").exists() and (ROOT / "assets" / "pin" / f"{slug}.jpg").exists():
            continue
        m.og_image(slug, eyebrow, title, sub, [(photo, 0.5)])
        m.pin_image(slug, eyebrow, title, sub, [(photo, 0.5)])


def update_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"<urlset[^>]*>", '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">', s, count=1)
    s = re.sub(r"\s*<!-- food-pages:start -->.*?<!-- food-pages:end -->", "", s, flags=re.S)
    generated = [hub_path(l) for l in LANGS] + [food_path(l, f["slug"]) for f in FOODS for l in langs_for(f["slug"])]
    for path in generated:  # remove entries from the earlier English-only build
        s = re.sub(r"\s*<url>\s*<loc>" + re.escape(SITE + path) + r"</loc>.*?</url>", "", s, flags=re.S)
    blocks = []

    def block(paths, priority, lastmod):
        out = ""
        for l in paths:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{a}" href="{SITE}{paths[a]}"/>' for a in paths)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{paths["en"]}"/>'
            out += (f"  <url>\n    <loc>{SITE}{paths[l]}</loc>\n    <lastmod>{lastmod}</lastmod>\n"
                    f"    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>{alts}\n  </url>\n")
        return out

    blocks.append(block(all_paths("hub"), "0.9", "2026-12-06"))
    for f in FOODS:
        lm = f.get("date") or ("2026-12-06" if f["slug"] in EXTRA_REL5 else DATE_DEFAULT)
        blocks.append(block(all_paths("food", f["slug"]), "0.7", lm))
    add = "  <!-- food-pages:start -->\n" + "".join(blocks) + "  <!-- food-pages:end -->\n"
    s = s.replace("</urlset>", add + "</urlset>")
    p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    langs = only or LANGS_ALL
    count = 0
    for lang in langs:
        if lang in LANGS:
            build_hub(lang)
            count += 1
        for i, f in enumerate(FOODS):
            if lang in langs_for(f["slug"]):
                build_food(lang, f, i)
                count += 1
    specs = [(UIS["en"]["hub"]["slug"], "FOOD GUIDE", UIS["en"]["hub"]["name"], "Safe and unsafe foods, with sources", "peachick-bowl")]
    for i, f in enumerate(FOODS):
        v = view("en", f["slug"])
        specs.append((food_slug("en", f["slug"]), "FOOD GUIDE", "Can Chickens and Peacocks Eat " + title_name("en", f["slug"]) + "?",
                      f"Chickens: {f['c'][1]}. Peafowl: {f['p'][1]}.", PHOTOS[i % len(PHOTOS)]))
    if "--no-images" not in sys.argv:
        make_images(specs)
    if not only:
        update_sitemap()
    from inject_related import inject as inject_related
    n = inject_related(ROOT)
    print("built", count, "pages; related blocks on", n, "static guides")
