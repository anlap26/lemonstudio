#!/usr/bin/env python3
"""Write a guide page in any set of languages (en/ru/el), without the fundraiser card.

Same chrome and JSON-LD graph as guide_page.py; page["langs"] lists the live versions
for hreflang. Optional per-language "extra_ld" items are appended to the @graph.
"""
from __future__ import annotations

import json
from pathlib import Path

from guide_page import ROOT, SITE, chrome, esc, graph

LOCALE = {"en": "en_US", "ru": "ru_RU", "el": "el_GR", "de": "de_DE", "fr": "fr_FR", "es": "es_ES", "pt": "pt_PT"}
RELATED_H = {"en": "Related guides", "ru": "Читайте также", "el": "Διαβάστε επίσης", "de": "Lesen Sie auch", "fr": "À lire aussi", "es": "También le puede interesar", "pt": "Leia também"}
SOURCES_H = {"en": "Sources", "ru": "Источники", "el": "Πηγές", "de": "Quellen", "fr": "Sources", "es": "Fuentes", "pt": "Fontes"}


def byline(lang: str, date: str) -> str:
    if lang == "ru":
        return f'Автор — <a href="/about/">Анна</a>, она держит павлинов и кур на Кипре. Обновлено {date}.'
    if lang == "el":
        return f'Από την <a href="/about/">Άννα</a>, που μεγαλώνει παγώνια στην Κύπρο. Ενημέρωση {date}.'
    if lang == "de":
        return f'Von <a href="/about/">Anna</a>, die auf Zypern Pfauen und Hühner hält. Aktualisiert {date}.'
    if lang == "fr":
        return f'Par <a href="/about/">Anna</a>, qui élève des paons et des poules à Chypre. Mis à jour le {date}.'
    if lang == "es":
        return f'Por <a href="/about/">Anna</a>, que cría pavos reales y gallinas en Chipre. Actualizado {date}.'
    if lang == "pt":
        return f'Por <a href="/about/">Anna</a>, que cria pavões e galinhas em Chipre. Atualizado {date}.'
    return f'By <a href="/about/">Anna</a>, who raises peafowl and chickens in Cyprus. Updated {date}.'


def related_block(lang, items):
    lis = "".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for h, t in items)
    return (f'<!-- related:start --><section class="related-pages" data-related="manual" aria-labelledby="related-h">'
            f'<h2 id="related-h">{esc(RELATED_H[lang])}</h2><ul>{lis}</ul></section><!-- related:end -->\n')


def sources_block(lang, sources):
    lis = "".join(f'<li><a href="{esc(u)}" rel="noopener noreferrer">{esc(n)}</a></li>' for n, u in sources)
    return f"<h2>{esc(SOURCES_H[lang])}</h2>\n<ul>\n{lis}</ul>\n"


HUBS = {
    "en": ("Bird care hubs", "Tools and guide lists from our yard in Cyprus.", [
        ("/what-can-peacocks-and-chickens-eat/", "What chickens and peafowl can eat"),
        ("/feeding/", "Food checker"),
        ("/feed-calculator/", "Feed calculator"),
        ("/incubation/", "Incubation calculator"),
        ("/guides/", "All bird care guides"),
        ("/sanctuary/", "Our rescue birds' story"),
    ]),
    "ru": ("Разделы сайта", "Инструменты и гайды из нашего двора на Кипре.", [
        ("/ru/guides/", "Все гайды на русском"),
        ("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы"),
        ("/ru/ovoskopirovanie-yaic-po-dnyam/", "Овоскопирование по дням"),
        ("/ru/inkubaciya/temperatura-i-vlazhnost/", "Температура в инкубаторе"),
        ("/guides/", "Bird care guides (English)"),
        ("/sanctuary/", "История наших птиц"),
    ]),
}


HUBS.update({
    "de": ("Ratgeber-Bereiche", "Werkzeuge und Ratgeberlisten aus unserem Hof auf Zypern.", [
        ("/de/was-duerfen-pfauen-und-huehner-fressen/", "Was dürfen Pfauen und Hühner fressen?"),
        ("/feeding/", "Futter-Check (auf Englisch)"), ("/feed-calculator/", "Futterrechner (auf Englisch)"),
        ("/incubation/", "Brutrechner (auf Englisch)"), ("/guides/", "Alle Ratgeber (auf Englisch)"),
        ("/sanctuary/", "Die Geschichte unserer Rettungstiere")]),
    "fr": ("Rubriques du site", "Outils et listes de guides depuis notre cour à Chypre.", [
        ("/fr/que-peuvent-manger-paons-et-poules/", "Que peuvent manger paons et poules ?"),
        ("/feeding/", "Vérificateur d’aliments (en anglais)"), ("/feed-calculator/", "Calculateur d’aliment (en anglais)"),
        ("/incubation/", "Calculateur d’incubation (en anglais)"), ("/guides/", "Tous les guides (en anglais)"),
        ("/sanctuary/", "L’histoire de nos oiseaux sauvés")]),
    "es": ("Secciones del sitio", "Herramientas y listas de guías desde nuestro patio en Chipre.", [
        ("/es/que-pueden-comer-pavos-reales-y-gallinas/", "¿Qué pueden comer pavos reales y gallinas?"),
        ("/feeding/", "Comprobador de alimentos (en inglés)"), ("/feed-calculator/", "Calculadora de pienso (en inglés)"),
        ("/incubation/", "Calculadora de incubación (en inglés)"), ("/guides/", "Todas las guías (en inglés)"),
        ("/sanctuary/", "La historia de nuestras aves rescatadas")]),
    "pt": ("Seções do site", "Ferramentas e listas de guias do nosso quintal em Chipre.", [
        ("/pt/o-que-pavoes-e-galinhas-podem-comer/", "O que pavões e galinhas podem comer?"),
        ("/feeding/", "Verificador de alimentos (em inglês)"), ("/feed-calculator/", "Calculadora de ração (em inglês)"),
        ("/incubation/", "Calculadora de incubação (em inglês)"), ("/guides/", "Todos os guias (em inglês)"),
        ("/sanctuary/", "A história das nossas aves resgatadas")]),
})


def hub_aside(lang):
    eyebrow, text, links = HUBS.get(lang, HUBS["en"])
    lis = "".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for h, t in links)
    return (f'<aside class="flock-card" aria-label="{esc(eyebrow)}"><p class="eyebrow">{esc(eyebrow)}</p>'
            f'<p>{esc(text)}</p><ul class="hub-links">{lis}</ul>'
            f'<p class="flock-link"><a href="https://www.instagram.com/pavahen/" rel="noopener noreferrer" target="_blank">Instagram @pavahen</a></p>'
            f'<div class="ad-slot" data-ad-slot="sidebar"></div></aside>')


def faq_html(lang, faq):
    h = {"en": "Questions people ask", "ru": "Частые вопросы", "el": "Συχνές ερωτήσεις", "de": "Häufige Fragen",
         "fr": "Questions fréquentes", "es": "Preguntas frecuentes", "pt": "Perguntas frequentes"}[lang]
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'<section class="faq"><h2>{esc(h)}</h2>{items}</section>\n'


def write_page(page: dict, lang: str, head_extra: str = "", body_end: str = "") -> Path:
    loc = page[lang]
    langs = page["langs"]
    path, title, desc, h1 = loc["path"], loc["title"], loc["desc"], loc["h1"]
    kw = loc.get("kw", "")
    date = page["date"]
    url = SITE + path
    og = f"{SITE}/assets/og/{page['og_slug']}.jpg"
    crumbs = loc["crumbs"]
    crumb_html = " · ".join(f'<a href="{esc(u)}">{esc(n)}</a>' if u else f"<span>{esc(n)}</span>" for n, u in crumbs)
    ld_crumbs = []
    for i, (n, u) in enumerate(crumbs, 1):
        it = {"@type": "ListItem", "position": i, "name": n}
        if u:
            it["item"] = SITE + u
        ld_crumbs.append(it)
    g = graph(lang if lang != "el" else "el", path, title, desc, h1, og, date, loc["faq"], loc.get("howto"), kw)
    if lang != "en":
        # graph() only emits WebSite/Organization/Person on English pages; keep the same convention.
        pass
    g["@graph"].append({"@type": "BreadcrumbList", "itemListElement": ld_crumbs})
    for extra in loc.get("extra_ld", []):
        g["@graph"].append(extra)
    alts = "".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}{page[l]["path"]}">\n' for l in langs)
    xdef = "en" if "en" in langs else langs[0]
    alts += f'  <link rel="alternate" hreflang="x-default" href="{SITE}{page[xdef]["path"]}">\n'
    kw_tag = f'  <meta name="keywords" content="{esc(kw)}">\n' if kw else ""
    ch = chrome()
    html_out = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
{kw_tag}  <link rel="canonical" href="{url}">
{alts}  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Pava, Hen &amp; Rooster">
  <meta property="og:locale" content="{LOCALE[lang]}">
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
{head_extra}</head>
<body class="">
  <a class="skip" href="#content">Skip to content</a>
{ch['header']}
  <div class="page-shell"><main id="content" class="prose">
<nav class="breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
<article>
  <header>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(loc['lede'])}</p>
    <p class="fine">{byline(lang, date)}</p>
  </header>
{loc['body']}
{faq_html(lang, loc['faq'])}{sources_block(lang, loc['sources'])}
{related_block(lang, loc['related'])}
</article>
</main>{hub_aside(lang)}</div>
  {ch['footer']}
  <script type="module" src="/js/site.js"></script>
{body_end}</body>
</html>
"""
    assert len(title) <= 70, (lang, len(title), title)
    assert 50 <= len(desc) <= 170, (lang, len(desc), desc)
    assert 4 <= len(loc["related"]) <= 6, (path, len(loc["related"]))
    out_dir = ROOT / path.strip("/")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "index.html"
    dest.write_text(html_out, encoding="utf-8")
    return dest
