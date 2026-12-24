#!/usr/bin/env python3
"""Amazon.de affiliate blocks for the chicken breed guides (DE, FR, EN).

Inserts one marked block (<!-- amazon-block:start --> ... <!-- amazon-block:end -->)
before the FAQ section of each breed page, adds a short stylesheet link in <head>,
and adds the Amazon section to /affiliates/ plus a line to /privacy/.
Idempotent: running it again replaces the existing block instead of adding a second one.

Usage: python3 tools/amazon_breed_blocks.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAG = "cynews24-21"
START = "<!-- amazon-block:start -->"
END = "<!-- amazon-block:end -->"
CSS_LINK = '<link rel="stylesheet" href="/css/amazon-blocks.css">'

PRODUCTS = {
    "net": {
        "asin": "B012L9ZIFE",
        "image": "/assets/img/amazon/net.webp",
        "alt": {"de": "Schwarzes geknotetes Volierennetz, zusammengerollt", "fr": "Filet de volière noir noué, enroulé", "en": "Black knotted aviary netting, rolled up"},
        "de": ("Volierennetz für die Abdeckung des Auslaufs",
               "Geknotetes Netz mit 5,1 cm Maschenweite, schwarz, zum Abdecken oder Abspannen eines Auslaufs."),
        "fr": ("Filet de volière pour couvrir le parcours",
               "Filet noué à mailles de 5,1 cm, noir, pour couvrir ou fermer un parcours."),
        "en": ("Aviary netting to cover the run",
               "Knotted black netting with a 5.1 cm mesh, for covering or enclosing a run."),
    },
    "incubator": {
        "asin": "B0G8VJD534",
        "image": "/assets/img/amazon/incubator.webp",
        "alt": {"de": "Brutautomat mit durchsichtiger Kuppel, Eiern und digitaler Anzeige", "fr": "Couveuse à dôme transparent avec des œufs et un affichage numérique", "en": "Egg incubator with a clear dome, eggs and a digital display"},
        "de": ("Brutautomat mit automatischer Wendung",
               "Wendet die Eier automatisch und regelt die Luftfeuchtigkeit per Vernebler; mit digitaler Anzeige."),
        "fr": ("Couveuse automatique avec retournement des œufs",
               "Retourne les œufs automatiquement et régule l’humidité par brumisation ; avec affichage numérique."),
        "en": ("Egg incubator with automatic turning",
               "Turns the eggs automatically and regulates humidity with a mister; digital display."),
    },
    "grit": {
        "asin": "B0DJK5HNWC",
        "image": "/assets/img/amazon/grit.webp",
        "alt": {"de": "Weißer Eimer mit Muschelgrit und ein Häufchen zerkleinerter Muschelschalen", "fr": "Seau blanc de grit de coquilles d’huîtres et un tas de coquilles broyées", "en": "White bucket of oyster shell grit with a pile of crushed shell"},
        "de": ("Muschelgrit, 5 kg",
               "Calciumreicher Muschelkalk als Mineralfutter, laut Anbieter ohne künstliche Zusätze."),
        "fr": ("Grit de coquilles d’huîtres, 5 kg",
               "Minéral riche en calcium à base de coquilles, sans additifs artificiels selon le vendeur."),
        "en": ("Oyster shell grit, 5 kg",
               "Calcium-rich mineral feed from crushed shell, with no artificial additives according to the seller."),
    },
    "perch": {
        "asin": "B0DNQ9TGRB",
        "image": "/assets/img/amazon/perch.webp",
        "alt": {"de": "Freistehende Sitzstange aus hellem Holz mit dreieckigen Seitenteilen", "fr": "Perchoir autoportant en bois clair avec des côtés triangulaires", "en": "Free-standing light wooden perch with triangular side panels"},
        "de": ("Sitzstange aus Holz zum Aufstellen",
               "Freistehende Sitzstange aus Holz, 96 × 50 × 35 cm, mit abgerundeten Stangen."),
        "fr": ("Perchoir en bois à poser",
               "Perchoir autoportant en bois de 96 × 50 × 35 cm, avec des barres arrondies."),
        "en": ("Free-standing wooden chicken perch",
               "Free-standing wooden perch, 96 × 50 × 35 cm, with rounded bars."),
    },
    "feeder": {
        "asin": "B0CFVZ92NP",
        "image": "/assets/img/amazon/feeder.webp",
        "alt": {"de": "Langer Futterautomat aus verzinktem Stahl mit rotem Deckel und Trittfläche", "fr": "Longue mangeoire en acier galvanisé avec couvercle rouge et pédale", "en": "Long galvanised steel treadle feeder with a red lid and a treadle platform"},
        "de": ("Futterautomat aus verzinktem Stahl, 5 kg",
               "Mit Deckel gegen Nässe und Trittpedal, das sich laut Anbieter ab etwa 500 g Körpergewicht öffnet."),
        "fr": ("Mangeoire automatique en acier galvanisé, 5 kg",
               "Avec couvercle contre l’humidité et pédale qui, selon le vendeur, s’ouvre à partir d’environ 500 g de poids."),
        "en": ("Galvanised treadle feeder, 5 kg",
               "Has a lid against rain and a treadle that, according to the seller, opens for birds from about 500 g."),
    },
    "drinker": {
        "asin": "B0C5JGSVTK",
        "image": "/assets/img/amazon/drinker.webp",
        "alt": {"de": "Geflügeltränke: durchsichtiger Behälter mit grünem Deckel, Trinknippeln und Wandhalterung", "fr": "Abreuvoir pour volailles : réservoir transparent à bouchon vert, pipettes et support mural", "en": "Poultry drinker: clear container with a green cap, drinking nipples and a wall bracket"},
        "de": ("Geflügeltränke mit Trinknippeln, 10 Liter",
               "Geschlossener Behälter mit Trinknippeln und Tropfschale, mit Wandhalterung."),
        "fr": ("Abreuvoir à pipettes pour volailles, 10 litres",
               "Réservoir fermé avec pipettes et bac récepteur, avec support mural."),
        "en": ("Poultry drinker with drinking nipples, 10 litres",
               "Closed container with drinking nipples and a drip tray, with a wall bracket."),
    },
    "nipplecups": {
        "asin": "B07FT1Z7L5",
        "image": "/assets/img/amazon/nipplecups.webp",
        "alt": {"de": "Zehn Nippeltränken mit gelbem Auffangbecher", "fr": "Dix pipettes d’abreuvement avec coupelle jaune", "en": "Ten nipple drinkers with yellow drip cups"},
        "de": ("Nippeltränken mit Auffangbecher, 10 Stück",
               "Einzelne Tränknippel mit kleinem Becher, zum Anschluss an einen Wasserbehälter oder eine Leitung."),
        "fr": ("Pipettes d’abreuvement avec coupelle, lot de 10",
               "Pipettes individuelles avec petite coupelle, à raccorder à un réservoir ou à une conduite d’eau."),
        "en": ("Nipple drinkers with drip cups, pack of 10",
               "Single drinking nipples with a small cup, to connect to a water container or a water line."),
    },
    "heat": {
        "asin": "B0CJTFZXSN",
        "image": "/assets/img/amazon/heat.webp",
        "alt": {"de": "Dunkle Küken-Wärmeplatte auf grünen höhenverstellbaren Beinen", "fr": "Plaque chauffante sombre pour poussins sur pieds verts réglables", "en": "Dark chick heat plate on green height-adjustable legs"},
        "de": ("Küken-Wärmeplatte, 25 × 30 cm",
               "Wärmeplatte mit höhenverstellbaren Beinen und Thermostat, laut Anbieter für 1–15 Küken."),
        "fr": ("Plaque chauffante pour poussins, 25 × 30 cm",
               "Plaque chauffante sur pieds réglables avec thermostat, pour 1 à 15 poussins selon le vendeur."),
        "en": ("Chick heat plate, 25 × 30 cm",
               "Heat plate on height-adjustable legs with a thermostat, for 1–15 chicks according to the seller."),
    },
    "bantamfeed": {
        "asin": "B09YVJ8C5Q",
        "image": "/assets/img/amazon/bantamfeed.webp",
        "alt": {"de": "Unbedruckter Futtersack neben einer Schale mit Körnerfutter", "fr": "Sac d’aliment sans inscription à côté d’un bol de grains", "en": "Plain feed sack beside a bowl of grain feed"},
        "de": ("Alleinfutter für Zwerghühner, 10 kg",
               "Alleinfutter aus Körnern und Pellets, laut Hersteller für kleine Hühnerrassen."),
        "fr": ("Aliment complet pour poules naines, 10 kg",
               "Aliment complet à base de grains et de granulés, pour les petites races selon le fabricant."),
        "en": ("Complete feed for bantams, 10 kg",
               "Complete feed of grains and pellets, made for small breeds according to the maker."),
    },
}

# Breed key -> products. Chosen from what each guide actually discusses.
BREEDS = {
    "araucana": ["net", "incubator", "grit"],
    "ayam-cemani": ["net", "incubator", "grit"],
    "brahma": ["perch", "feeder", "drinker"],
    "cochin": ["drinker", "perch", "feeder"],
    "faverolles": ["nipplecups", "drinker", "feeder"],
    "polish": ["nipplecups", "drinker", "net"],
    "marans": ["drinker", "grit", "feeder"],
    "orpington": ["feeder", "drinker", "grit", "incubator"],
    "sebright": ["net", "heat", "bantamfeed"],
    "silkie": ["net", "bantamfeed", "perch"],
    "sussex": ["feeder", "grit", "drinker"],
    "wyandotte": ["drinker", "grit", "feeder"],
}

PAGES = {
    "de": ("de/huehnerrassen", {
        "araucana": "araucana", "ayam-cemani": "ayam-cemani", "brahma": "brahma", "cochin": "cochin",
        "faverolles": "lachshuehner-faverolles", "polish": "hollaendische-haubenhuehner", "marans": "marans",
        "orpington": "orpington", "sebright": "sebright", "silkie": "seidenhuehner", "sussex": "sussex",
        "wyandotte": "wyandotten"}),
    "fr": ("fr/races-de-poules", {
        "araucana": "araucana", "ayam-cemani": "ayam-cemani", "brahma": "brahma", "cochin": "cochin",
        "faverolles": "faverolles", "polish": "poule-hollandaise-huppee", "marans": "marans",
        "orpington": "orpington", "sebright": "sebright", "silkie": "poule-soie", "sussex": "sussex",
        "wyandotte": "wyandotte"}),
    "en": ("chickens/breeds", {
        "araucana": "araucana", "ayam-cemani": "ayam-cemani", "brahma": "brahma", "cochin": "cochin",
        "faverolles": "faverolles", "polish": "polish", "marans": "marans", "orpington": "orpington",
        "sebright": "sebright", "silkie": "silkie", "sussex": "sussex", "wyandotte": "wyandotte"}),
}

UI = {
    "de": {
        "label": "Werbung",
        "heading": "Passendes Zubehör bei Amazon.de",
        "shop": "Amazon.de · Anzeige",
        "cta": "Bei Amazon.de ansehen",
        "note": ('Werbelinks zu Amazon.de. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. '
                 'Wir haben diese Produkte nicht selbst getestet; maßgeblich sind die Angaben des Anbieters. '
                 '<a href="/affiliates/#amazon">Mehr zum Affiliate-Hinweis</a>.'),
        "illus": "Symbolbilder: Die Abbildungen zeigen beispielhaft, um welche Art von Produkt es geht; das genaue Produkt sehen Sie auf Amazon.de.",
    },
    "fr": {
        "label": "Publicité",
        "heading": "Accessoires adaptés sur Amazon.de",
        "shop": "Amazon.de · Publicité",
        "cta": "Voir sur Amazon.de",
        "note": ('Liens publicitaires vers Amazon.de, le site Amazon allemand. En tant que Partenaire Amazon, '
                 'je réalise un bénéfice sur les achats remplissant les conditions requises. '
                 'Nous n’avons pas testé ces produits nous-mêmes ; les informations viennent du vendeur. '
                 '<a href="/affiliates/#amazon">En savoir plus sur les liens d’affiliation</a>.'),
        "illus": "Images d’illustration : les visuels montrent le type de produit ; le produit exact est présenté sur Amazon.de.",
    },
    "en": {
        "label": "Advertisement",
        "heading": "Equipment that fits this breed, on Amazon.de",
        "shop": "Amazon.de · Ad",
        "cta": "View on Amazon.de",
        "note": ('Advertising links to Amazon.de, the German Amazon store. As an Amazon Associate I earn from '
                 'qualifying purchases. We have not tested these products ourselves; details are the seller’s. '
                 '<a href="/affiliates/#amazon">More in the affiliate disclosure</a>.'),
        "illus": "Illustrative images: the pictures show the type of product; the exact product is shown on Amazon.de.",
    },
}


def esc(s):
    return html.escape(s, quote=True)


def block(lang, breed):
    ui = UI[lang]
    cards = []
    for key in BREEDS[breed]:
        p = PRODUCTS[key]
        name, desc = p[lang]
        url = f"https://www.amazon.de/dp/{p['asin']}?tag={TAG}"
        cards.append(
            f'    <a class="partner-card amazon-card" href="{url}" rel="sponsored nofollow noopener" target="_blank">\n'
            f'      <img class="amazon-img" src="{p["image"]}" width="480" height="480" loading="lazy" decoding="async" alt="{esc(p["alt"][lang])}">\n'
            f'      <span class="amazon-body">\n'
            f'        <span class="shop">{esc(ui["shop"])}</span>\n'
            f'        <span class="amazon-name">{esc(name)}</span>\n'
            f'        <span class="amazon-desc">{esc(desc)}</span>\n'
            f'        <span class="amazon-cta">{esc(ui["cta"])} <span aria-hidden="true">›</span></span>\n'
            f'      </span>\n'
            f'    </a>')
    return (f'{START}<aside class="amazon-block" aria-labelledby="amazon-h">\n'
            f'  <p class="amazon-label">{esc(ui["label"])}</p>\n'
            f'  <h2 id="amazon-h">{esc(ui["heading"])}</h2>\n'
            f'  <p class="amazon-note">{ui["note"]}</p>\n'
            f'  <p class="amazon-illus">{esc(ui["illus"])}</p>\n'
            f'  <div class="partner-grid amazon-grid">\n' + "\n".join(cards) + '\n  </div>\n'
            f'</aside>{END}\n')


def upsert_page(path, lang, breed):
    s = path.read_text(encoding="utf-8")
    b = block(lang, breed)
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", lambda m: b, s, flags=re.S)
    else:
        i = s.find('<section class="faq"')
        if i < 0:
            raise SystemExit(f"no FAQ section in {path}")
        s = s[:i] + b + s[i:]
    if CSS_LINK not in s:
        s = s.replace('<link rel="stylesheet" href="/css/style.css">',
                      '<link rel="stylesheet" href="/css/style.css">\n  ' + CSS_LINK, 1)
    path.write_text(s, encoding="utf-8")


AFF_START = "<!-- amazon-disclosure:start -->"
AFF_END = "<!-- amazon-disclosure:end -->"
AFFILIATE_SECTION = f"""{AFF_START}<h2 id="amazon">Amazon.de partner links</h2>
<p>Some breed guides link to products on Amazon.de, the German Amazon store. These links carry the partner tag <code>{TAG}</code> and are marked as advertising on the page. If you buy through one of them, the project may earn a commission from Amazon at no extra cost to you. The price is the same as when you open Amazon.de directly.</p>
<p>The links appear on German, French and English breed pages and point to equipment that the guide itself talks about, such as drinkers, feeders, netting, perches, shell grit, an incubator or a chick heat plate. We have not tested these products ourselves. Product details, prices and availability are set by Amazon and the sellers and can change.</p>
<p lang="de"><strong>Deutsch:</strong> Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Die Links führen zu Amazon.de. Wir haben die Produkte nicht selbst getestet.</p>
<p lang="fr"><strong>Français :</strong> En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises. Les liens mènent vers Amazon.de, le site Amazon allemand. Nous n’avons pas testé ces produits nous-mêmes.</p>
{AFF_END}
"""

PRIV_OLD = '<p>A click to Temu or another shop from a <code>PARTNER_LINK_SLOT</code> leaves this site. The shop sets its own cookies. Details are on the <a href="/affiliates/">affiliate disclosure</a>.</p>'
PRIV_NEW = ('<p>A click to Temu or another shop from a <code>PARTNER_LINK_SLOT</code> leaves this site. The shop sets its own cookies. Details are on the <a href="/affiliates/">affiliate disclosure</a>.</p>\n'
            '<p>Links to Amazon.de on the breed guides also leave this site. Amazon may set its own cookies and record the visit under its own privacy notice, including to credit a purchase to the partner tag in the link. Details are in the <a href="/affiliates/#amazon">Amazon section of the affiliate disclosure</a>.</p>')


def update_affiliates():
    p = ROOT / "affiliates" / "index.html"
    s = p.read_text(encoding="utf-8")
    if AFF_START in s:
        s = re.sub(re.escape(AFF_START) + r".*?" + re.escape(AFF_END) + r"\n?", lambda m: AFFILIATE_SECTION, s, flags=re.S)
    else:
        s = s.replace("<h2>What this site does not do</h2>", AFFILIATE_SECTION + "<h2>What this site does not do</h2>", 1)
    p.write_text(s, encoding="utf-8")


def update_privacy():
    p = ROOT / "privacy" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "Amazon section of the affiliate disclosure" in s:
        return
    if PRIV_OLD not in s:
        raise SystemExit("privacy affiliate paragraph not found")
    p.write_text(s.replace(PRIV_OLD, PRIV_NEW, 1), encoding="utf-8")


def main():
    n = 0
    for lang, (base, slugs) in PAGES.items():
        for breed, slug in slugs.items():
            upsert_page(ROOT / base / slug / "index.html", lang, breed)
            n += 1
    update_affiliates()
    update_privacy()
    print("amazon blocks on", n, "breed pages")


if __name__ == "__main__":
    main()
