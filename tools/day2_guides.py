#!/usr/bin/env python3
"""Publish Day 2 bird guides (queue 02.01-02.10) plus the Russian guides hub; refresh hub, sitemap."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from guide_page import SITE, esc
from guide_page_multi import write_page
from day2_pages_a import cyprus_birds, space, orpington, ducks_geese, wild_birds
from day2_pages_b import budgie_food, budgie_puffed, budgie_care, kombikorm
from day2_tool import tool, STYLE
import make_social_images as social

DATE = "2026-12-06"
MS, ME = "  <!-- day2-guides:start -->", "  <!-- day2-guides:end -->"


def all_pages():
    # queue order 02.01 ... 02.10
    return [kombikorm(), cyprus_birds(), space(), ducks_geese(), budgie_food(), budgie_puffed(),
            orpington(), tool(), wild_birds(), budgie_care()]


def make_og(page):
    og = ROOT / "assets" / "og" / f"{page['og_slug']}.jpg"
    pin = ROOT / "assets" / "pin" / f"{page['og_slug']}.jpg"
    if og.exists() and pin.exists():
        return
    eyebrow = "BIRD CARE TOOL" if page["og_slug"].startswith("feed-amount") else "BIRD CARE GUIDE"
    social.og_image(page["og_slug"], eyebrow, page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])
    social.pin_image(page["og_slug"], eyebrow, page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])


RU_HUB_PATH = "/ru/guides/"
RU_EXISTING = [
    ("/ru/inkubaciya/kak-ovoskopirovat-yaytsa/", "Как овоскопировать яйца"),
    ("/ru/ovoskopirovanie-yaic-po-dnyam/", "Овоскопирование яиц по дням"),
    ("/ru/inkubaciya/temperatura-i-vlazhnost/", "Температура и влажность в инкубаторе"),
    ("/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/", "Уход за цыплятами по неделям"),
    ("/ru/kury/bolezni-kur-i-simptomy/", "Болезни кур и симптомы"),
    ("/ru/kury/pochemu-kurica-chikhaet/", "Почему курица чихает"),
    ("/ru/yaytsa/pochemu-kury-ne-nesutsya/", "Почему куры не несутся"),
    ("/ru/pavliny/okraska-i-porody/", "Окраска и породы павлинов"),
    ("/ru/pavliny/pochemu-pavlin-teryaet-perya/", "Почему павлин теряет перья"),
    ("/ru/pavliny/skolko-zhivut-pavliny/", "Сколько живут павлины"),
    ("/ru/guides/mozhno-li-est-pavlinie-yaytsa/", "Можно ли есть павлиньи яйца"),
]


RU_FOODS = [
    ("/ru/mozhno-li-kuram-i-pavlinam-est-arakhis/", "Можно ли курам и павлинам есть арахис?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-gretskie-orekhi/", "Можно ли курам и павлинам есть грецкие орехи?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-kinoa/", "Можно ли курам и павлинам есть киноа?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-chechevitsa/", "Можно ли курам и павлинам есть чечевицу?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-med/", "Можно ли курам и павлинам есть мёд?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-griby/", "Можно ли курам и павлинам есть грибы?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-ovsyanye-khlopya/", "Можно ли курам и павлинам есть овсяные хлопья?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-mandariny/", "Можно ли курам и павлинам есть мандарины?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-sparzha/", "Можно ли курам и павлинам есть спаржу?"),
    ("/ru/mozhno-li-kuram-i-pavlinam-est-khalapeno-i-ostryy-perets/", "Можно ли курам и павлинам есть халапеньо и острый перец?"),
]


def ru_hub(pages):
    new = [(p["ru"]["path"], p["ru"]["h1"]) for p in pages if "ru" in p["langs"]]
    groups = [
        ("Куры и корм", [x for x in new + RU_EXISTING if "/kury/" in x[0] or "kombikorm" in x[0] or "kalkulyator" in x[0] or "/yaytsa/" in x[0]]),
        ("Чем кормить кур и павлинов", RU_FOODS),
        ("Инкубация", [x for x in RU_EXISTING if "inkubaciya" in x[0] or "ovoskop" in x[0]]),
        ("Павлины", [x for x in RU_EXISTING if "pavlin" in x[0]]),
        ("Попугаи и дикие птицы", [x for x in new if "popugai" in x[0] or "pticy-kipra" in x[0]]),
    ]
    body = ["<p>Все наши гайды на русском: куры, павлины, инкубация, попугаи и птицы Кипра. Пишем по опыту своего двора на Кипре и по источникам — университетским справочникам, ветеринарным руководствам и BirdLife.</p>"]
    allitems = []
    for h, items in groups:
        body.append(f"<h2>{esc(h)}</h2><ul>" + "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for u, t in items) + "</ul>")
        allitems += items
    page = {
        "date": DATE, "langs": ["ru"], "og_slug": "home",
        "ru": {
            "path": RU_HUB_PATH,
            "title": "Гайды по уходу за птицами на русском | Pava, Hen & Rooster",
            "h1": "Гайды по уходу за птицами",
            "lede": "Куры, павлины, инкубация, волнистые попугаи и птицы Кипра — все статьи сайта на русском в одном списке.",
            "desc": "Гайды по уходу за курами, павлинами и волнистыми попугаями, инкубации яиц и птицам Кипра — все статьи Pava, Hen & Rooster на русском.",
            "kw": "уход за курами, уход за павлинами, инкубация яиц, волнистый попугай уход, птицы кипра, комбикорм для кур, гайды по птицам",
            "crumbs": [("Главная", "/"), ("Гайды", "")],
            "faq": [("Есть ли эти статьи на английском?", "Да. Почти у каждой статьи есть английская версия; полный список английских гайдов — на странице Bird care guides."),
                    ("Можно ли по этим статьям лечить птицу?", "Нет. Статьи о здоровье — общая информация. Больную птицу нужно показать ветеринару, который лечит птиц.")],
            "sources": [("Bird care guides (English)", f"{SITE}/guides/")],
            "related": [("/ru/kombikorm-dlya-kur-sostav-i-norma/", "Комбикорм для кур"),
                        ("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы"),
                        ("/ru/pticy-kipra/", "Птицы Кипра"),
                        ("/ru/popugai/ukhod-za-volnistym-popugaem/", "Уход за волнистым попугаем")],
            "extra_ld": [{"@type": "ItemList", "name": "Гайды на русском", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": SITE + u, "name": t} for i, (u, t) in enumerate(allitems)]}],
            "body": "\n".join(body),
        },
    }
    return page


def sitemap_block(pages):
    out = [MS + "\n"]
    for page in pages:
        langs = page["langs"]
        xdef = "en" if "en" in langs else langs[0]
        for lang in langs:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{page[l]["path"]}"/>' for l in langs)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{page[xdef]["path"]}"/>'
            out.append(f"  <url>\n    <loc>{SITE}{page[lang]['path']}</loc>\n    <lastmod>{DATE}</lastmod>\n"
                       f"    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>{alts}\n  </url>\n")
    out.append(ME + "\n")
    return "".join(out)


def update_sitemap(pages):
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(MS) + r".*?" + re.escape(ME) + r"\n?", "", s, flags=re.S)
    s = s.replace("</urlset>", sitemap_block(pages) + "</urlset>")
    p.write_text(s, encoding="utf-8")


CARDS = [
    ("19", "/chickens/how-much-space-do-chickens-need/", "How much space do chickens need?", "Coop floor and run per bird, from the Penn State table, in sq ft and m²."),
    ("20", "/chickens/breeds/orpington/", "Buff Orpington chicken", "Calm, broody, big. How it copes with a hot summer."),
    ("21", "/feed-amount-calculator-by-species/", "Feed amount calculator by species", "Chickens, peafowl, ducks and quail: per day, per month, per bag."),
    ("22", "/ducks-geese/what-can-ducks-and-geese-eat/", "What can ducks and geese eat?", "Peas and greens yes, bread no, and why young ducks need niacin."),
    ("23", "/pet-birds/what-can-budgies-eat/", "What can budgies eat?", "Pellets as the base, vegetables daily, seed as a small part."),
    ("24", "/pet-birds/health/budgie-puffed-up-fluffed/", "Why is my budgie puffed up?", "Normal fluffing, and the signs that mean an avian vet today."),
    ("25", "/pet-birds/budgie-care-guide/", "Budgie care guide", "Cage, diet, company, sleep, the vet and a daily routine."),
    ("26", "/wild-birds/how-to-feed-wild-birds/", "How to feed wild birds", "Feed seasonally, clean weekly, water all year."),
    ("27", "/cyprus-birds/birds-of-cyprus-complete-list/", "Birds of Cyprus", "Three endemic species, three forest subspecies, flamingos in winter."),
]


def update_hub():
    p = ROOT / "guides" / "index.html"
    t = p.read_text(encoding="utf-8")
    if "how-much-space-do-chickens-need" in t:
        return
    cards = "".join(f'<a class="q-item" href="{h}"><span class="q-num">{n}</span><span><h3>{ti}</h3><p>{b}</p></span></a>' for n, h, ti, b in CARDS)
    cards += '<a class="q-item" href="/ru/guides/" hreflang="ru"><span class="q-num">RU</span><span><h3>Guides in Russian</h3><p>All our Russian-language guides in one list.</p></span></a>'
    t2 = t.replace("</div>\n<section class=\"faq\">", cards + "</div>\n<section class=\"faq\">", 1)
    if t2 == t:
        raise SystemExit("hub insert point not found")
    p.write_text(t2, encoding="utf-8")


def main():
    pages = all_pages()
    n = 0
    for page in pages:
        make_og(page)
        for lang in page["langs"]:
            is_tool = page["og_slug"].startswith("feed-amount")
            dest = write_page(page, lang, head_extra=STYLE if is_tool else "",
                              body_end='  <script type="module" src="/js/feed-amount.js"></script>\n' if is_tool else "")
            n += 1
            print("wrote", dest.relative_to(ROOT))
    hub = ru_hub(pages)
    dest = write_page(hub, "ru")
    n += 1
    print("wrote", dest.relative_to(ROOT))
    update_sitemap(pages + [hub])
    update_hub()
    print("done", n, "pages")


if __name__ == "__main__":
    main()
