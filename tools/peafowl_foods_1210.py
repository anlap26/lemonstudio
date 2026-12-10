#!/usr/bin/env python3
"""Peacock-specific food guides: can peacocks eat bread / grapes / cheese / apples, in en/de/fr/es/pt (20 pages).
Run: python3 tools/peafowl_foods_1210.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from guide_page import SITE, esc, figure
from guide_page_multi import write_page
import make_social_images as social

DATE = "2026-12-10"
LANGS = ["en", "de", "fr", "es", "pt"]
MS, ME = "  <!-- peafowl-foods-1210:start -->", "  <!-- peafowl-foods-1210:end -->"

CREDIT = {
    "en": "Photo: Anna, Pava, Hen & Rooster yard, Cyprus.",
    "de": "Foto: Anna, Hof von Pava, Hen & Rooster, Zypern.",
    "fr": "Photo : Anna, cour de Pava, Hen & Rooster, Chypre.",
    "es": "Foto: Anna, patio de Pava, Hen & Rooster, Chipre.",
    "pt": "Foto: Anna, quintal de Pava, Hen & Rooster, Chipre.",
}
HUB = {
    "en": ("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?"),
    "de": ("/de/was-duerfen-pfauen-und-huehner-fressen/", "Was dürfen Pfauen und Hühner fressen?"),
    "fr": ("/fr/que-peuvent-manger-paons-et-poules/", "Que peuvent manger paons et poules ?"),
    "es": ("/es/que-pueden-comer-pavos-reales-y-gallinas/", "¿Qué pueden comer pavos reales y gallinas?"),
    "pt": ("/pt/o-que-pavoes-e-galinhas-podem-comer/", "O que pavões e galinhas podem comer?"),
}
FOODPAGE = {
    "bread": {"en": "/can-chickens-and-peacocks-eat-bread/", "de": "/de/duerfen-huehner-und-pfauen-brot-essen/", "fr": "/fr/poules-et-paons-peuvent-ils-manger-pain/",
              "es": "/es/pueden-gallinas-y-pavos-reales-comer-pan/", "pt": "/pt/galinhas-e-pavoes-podem-comer-pao/"},
    "grapes": {"en": "/can-chickens-and-peacocks-eat-grapes/", "de": "/de/duerfen-huehner-und-pfauen-trauben-essen/", "fr": "/fr/poules-et-paons-peuvent-ils-manger-raisin/",
               "es": "/es/pueden-gallinas-y-pavos-reales-comer-uvas/", "pt": "/pt/galinhas-e-pavoes-podem-comer-uvas/"},
    "cheese": {"en": "/can-chickens-and-peacocks-eat-cheese/", "de": "/de/duerfen-huehner-und-pfauen-kaese-essen/", "fr": "/fr/poules-et-paons-peuvent-ils-manger-fromage/",
               "es": "/es/pueden-gallinas-y-pavos-reales-comer-queso/", "pt": "/pt/galinhas-e-pavoes-podem-comer-queijo/"},
    "apples": {"en": "/can-chickens-and-peacocks-eat-apples/", "de": "/de/duerfen-huehner-und-pfauen-aepfel-essen/", "fr": "/fr/poules-et-paons-peuvent-ils-manger-pommes/",
               "es": "/es/pueden-gallinas-y-pavos-reales-comer-manzanas/", "pt": "/pt/galinhas-e-pavoes-podem-comer-macas/"},
}
BOTH_LABEL = {
    "en": "Can chickens and peacocks eat {f}? (both species)",
    "de": "Dürfen Hühner und Pfauen {f} essen? (beide Arten)",
    "fr": "Les poules et les paons peuvent-ils manger {f} ? (les deux espèces)",
    "es": "¿Pueden las gallinas y los pavos reales comer {f}? (ambas especies)",
    "pt": "Galinhas e pavões podem comer {f}? (as duas espécies)",
}
PEACHICK = {
    "en": ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat?"),
    "de": ("/de/pfauen/was-fressen-pfauenkueken/", "Was fressen Pfauenküken?"),
    "fr": ("/fr/paons/alimentation-des-paonneaux/", "Alimentation des paonneaux"),
    "es": ("/es/pavos-reales/que-comen-los-pavos-reales-bebes/", "¿Qué comen los pavos reales bebés?"),
    "pt": ("/pt/pavoes/o-que-o-filhote-de-pavao-come/", "O que o filhote de pavão come?"),
}
HOME = {"en": "Home", "de": "Startseite", "fr": "Accueil", "es": "Inicio", "pt": "Início"}
DIR = {"en": "/peafowl/", "de": "/de/pfauen/", "fr": "/fr/paons/", "es": "/es/pavos-reales/", "pt": "/pt/pavoes/"}
PHOTO = {
    "bread": ("pava-peahen", {"en": "Pava, a peahen, in the Cyprus yard", "de": "Pava, eine Pfauhenne, auf dem Hof in Zypern", "fr": "Pava, une paonne, dans la cour à Chypre",
                              "es": "Pava, una pava real, en el patio de Chipre", "pt": "Pava, uma pavoa, no quintal em Chipre"}),
    "grapes": ("pava-tail", {"en": "Pava, a peahen, showing her tail in the Cyprus yard", "de": "Pava, eine Pfauhenne, zeigt ihren Schwanz auf dem Hof in Zypern",
                             "fr": "Pava, une paonne, montre sa queue dans la cour à Chypre", "es": "Pava, una pava real, muestra su cola en el patio de Chipre",
                             "pt": "Pava, uma pavoa, mostra a cauda no quintal em Chipre"}),
    "cheese": ("pava-closeup", {"en": "Pava, a peahen, close up in the Cyprus yard", "de": "Pava, eine Pfauhenne, aus der Nähe auf dem Hof in Zypern",
                                "fr": "Pava, une paonne, en gros plan dans la cour à Chypre", "es": "Pava, una pava real, de cerca en el patio de Chipre",
                                "pt": "Pava, uma pavoa, de perto no quintal em Chipre"}),
    "apples": ("pava-rooster", {"en": "Pava, a peahen, and the rooster in the Cyprus yard", "de": "Pava, eine Pfauhenne, und der Hahn auf dem Hof in Zypern",
                                "fr": "Pava, une paonne, et le coq dans la cour à Chypre", "es": "Pava, una pava real, y el gallo en el patio de Chipre",
                                "pt": "Pava, uma pavoa, e o galo no quintal em Chipre"}),
}
OG = {
    "bread": ("PEAFOWL GUIDE", {"en": "Can Peacocks Eat Bread?", "de": "Dürfen Pfauen Brot essen?", "fr": "Les paons peuvent-ils manger du pain ?",
                                "es": "¿Los pavos reales pueden comer pan?", "pt": "Pavão pode comer pão?"}),
    "grapes": ("PEAFOWL GUIDE", {"en": "Can Peacocks Eat Grapes?", "de": "Dürfen Pfauen Weintrauben essen?", "fr": "Les paons peuvent-ils manger du raisin ?",
                                 "es": "¿Los pavos reales pueden comer uvas?", "pt": "Pavão pode comer uva?"}),
    "cheese": ("PEAFOWL GUIDE", {"en": "Can Peacocks Eat Cheese?", "de": "Dürfen Pfauen Käse essen?", "fr": "Les paons peuvent-ils manger du fromage ?",
                                 "es": "¿Los pavos reales pueden comer queso?", "pt": "Pavão pode comer queijo?"}),
    "apples": ("PEAFOWL GUIDE", {"en": "Can Peacocks Eat Apples?", "de": "Dürfen Pfauen Äpfel essen?", "fr": "Les paons peuvent-ils manger des pommes ?",
                                 "es": "¿Los pavos reales pueden comer manzana?", "pt": "Pavão pode comer maçã?"}),
}

SOURCES = {
    "kstate": ("Pigeons, peafowl, guineas FAQ (Kansas State University Extension)",
               "https://www.asi.k-state.edu/extension/poultry/frequently-asked-questions/pigeons-peafowl-guineas.html"),
    "neb": ("G88-879 Peafowl (University of Nebraska-Lincoln Extension)", "https://digitalcommons.unl.edu/extensionhist/1293/"),
    "purina": ("What can chickens eat? Treats to feed and avoid (Purina Animal Nutrition)",
               "https://www.purinamills.com/chicken-feed/education/detail/what-to-feed-chickens-chicken-treats-to-feed-and-avoid"),
    "salt": ("Poisonings in poultry, including sodium (salt) poisoning (Merck Veterinary Manual)",
             "https://www.merckvetmanual.com/poultry/poisonings/poisonings-in-poultry"),
    "myco": ("Mycotoxicoses in poultry (Merck Veterinary Manual)", "https://www.merckvetmanual.com/poultry/mycotoxicoses-in-poultry/mycotoxicoses-in-poultry"),
}

L = {}

# ------------------------------------------------------------------ ENGLISH
L["en"] = {
    "h": ["Short answer", "Why peafowl are a special case", "How much and how often", "How to prepare it", "Risks to watch for",
          "Peachicks and young peafowl", "About peafowl research"],
    "diet": ("Peafowl are kept on a turkey or game-bird ration, and Kansas State University Extension recommends turkey or game-bird feed for them. "
             "The University of Nebraska peafowl guide adds that adults can have whole grains, chopped greens and vegetables, and insects, but that grains alone are not enough. "
             "A treat like this one sits on top of that complete feed. Purina’s rule for chickens is that complete feed should make up at least 90% of the diet, and we use the same limit for peafowl: all treats together, about 10%."),
    "research": ("Peafowl have been studied far less than chickens. Where this page says something about peafowl, it follows extension guidance that treats peafowl like turkeys and game birds on a complete ration, not a food-by-food trial. "
                 "This page is general feeding information, not veterinary advice. A bird that is weak, fluffed up, not eating or breathing hard needs a veterinarian who sees birds."),
    "foods": {
        "bread": dict(
            slug="can-peacocks-eat-bread", both="bread",
            title="Can Peacocks Eat Bread? Only a Little – Plain, Dry and Mold-Free",
            h1="Can peacocks eat bread? Only a little: plain, dry and mold-free",
            desc="Can peacocks eat bread? Only a little. Plain, dry, mold-free bread is a filler, not food. How much, what to avoid, and what peafowl should eat instead.",
            kw="can peacocks eat bread, do peacocks eat bread, can peafowl eat bread, can peacocks eat bread crumbs, peacocks bread, is bread bad for peacocks, what do peacocks eat, can peacocks eat toast",
            lede="Bread is a common question for peafowl keepers. The short version: a little plain, dry bread will not harm an adult peacock, but it adds almost nothing to the diet.",
            short=("Only a little. Plain, dry, mold-free bread will not poison a peacock, but it has little protein, vitamins or minerals, so it is a filler. "
                   "Never feed moldy or salty bread. Keep bread, and all other treats together, to about 10% of what the bird eats."),
            how=("For an adult peacock, a small piece or two of torn bread, now and then, is plenty. Offer it after the bird has eaten its complete feed, and take away what is left so it does not go moldy or attract rodents. "
                 "If bread is the treat every day, the bird is filling up on empty calories."),
            prep=["Use plain bread only: no garlic bread, no butter, no seasoning, no sweet buns.",
                  "Let it go stale and dry, then tear it into pieces the bird can swallow.",
                  "Skip any piece with green or white fuzz, even on one corner."],
            risks=("The first risk is that bread fills a bird without giving it what it needs. The second is salt: the Merck Veterinary Manual describes sodium poisoning in poultry, and bread, toast and crackers are often salted. "
                   "The third is mold: extension guidance says never to feed spoiled feed, and mold toxins in feed make birds ill."),
            young="Peachicks should not have bread. Young peafowl need a complete starter ration with plenty of protein, and treats can wait.",
            faq=[("Can peacocks eat bread?", "Only a little. Plain, dry, mold-free bread will not poison a peacock, but it is a filler with little nutrition. Keep all treats to about 10% of the diet."),
                 ("Can peacocks eat moldy bread?", "No. Mold can carry toxins that make birds ill. Throw moldy bread away, do not put it in the run."),
                 ("Is bread bad for peacocks?", "A small piece now and then is not bad. A lot of bread is, because it replaces the complete feed the bird needs."),
                 ("What should peacocks eat instead of bread?", "A turkey or game-bird ration as the base, with whole grains, chopped greens and vegetables, and insects as extras.")]),
        "grapes": dict(
            slug="can-peacocks-eat-grapes", both="grapes",
            title="Can Peacocks Eat Grapes? Yes, a Few as a Treat",
            h1="Can peacocks eat grapes? Yes, a few as a treat",
            desc="Can peacocks eat grapes? Yes, a few. Grapes are not on the poultry danger list, but they are sugar and water. How many, how to cut them, and why the dog warning differs.",
            kw="can peacocks eat grapes, can peafowl eat grapes, do peacocks eat grapes, are grapes safe for peacocks, peacocks grapes, can peacocks eat raisins, can peacocks eat red grapes",
            lede="People who know the grape warning for dogs often ask the same question about peafowl. Here is what the poultry sources say, and how to serve grapes to a peacock.",
            short=("Yes, a few. Grapes are not on the lists of foods to avoid for poultry that we checked, and the grape warning is about dogs. "
                   "Grapes are mostly sugar and water, so give a few after the complete feed, and cut them in half for young peachicks."),
            how=("A small handful of grapes for a group of adult peafowl is plenty. Offer them as an occasional treat after the complete ration, and remove what is left. "
                 "Count grapes toward the roughly 10% treat limit, together with scratch grain and kitchen scraps."),
            prep=["Rinse the grapes to remove surface residue.",
                  "Cut them in half for peachicks and young birds, so nothing is a choking plug.",
                  "Throw out wrinkled, split or moldy grapes."],
            risks=("Grapes are sugary, so a big bowl means watery droppings and less appetite for feed. Spoiled fruit is the real hazard: moldy produce can carry mycotoxins, which the Merck Veterinary Manual lists as a cause of poultry disease. "
                   "Raisins are the same fruit with the water removed, so the sugar is more concentrated. Offer fewer of them."),
            dog=("Grapes and raisins can injure the kidneys of dogs, and that warning spreads to every pet. The poultry feeding sources we checked do not list grapes as a danger for peafowl. "
                 "The ordinary treat rules apply: small amounts, fresh, and after the complete feed."),
            young="For peachicks, grapes are not a starter food. Keep young birds on a complete game-bird or turkey starter, and offer a halved grape only as an occasional treat once they eat well.",
            faq=[("Can peacocks eat grapes?", "Yes, a few. Grapes are not on the poultry danger lists we checked. They are mostly sugar and water, so give them as an occasional treat after the complete feed."),
                 ("Are grapes toxic to peacocks?", "The poultry sources we checked do not list grapes as toxic to peafowl. The kidney warning about grapes concerns dogs."),
                 ("Can peacocks eat raisins?", "A few, but raisins are more concentrated in sugar than grapes, so give fewer."),
                 ("Can peacocks eat grape seeds?", "We would not worry about a seed or two, but cut the grapes in half for young birds to avoid choking.")]),
        "cheese": dict(
            slug="can-peacocks-eat-cheese", both="cheese",
            title="Can Peacocks Eat Cheese? Only a Little – Salt and Fat",
            h1="Can peacocks eat cheese? Only a little: salt and fat are the problem",
            desc="Can peacocks eat cheese? Only a little. A crumb of plain cheese is not poison, but cheese is salty and fatty. How much, and which cheese to avoid.",
            kw="can peacocks eat cheese, can peafowl eat cheese, do peacocks eat cheese, is cheese bad for peacocks, peacocks cheese, can peacocks eat dairy, can peacocks eat cottage cheese",
            lede="Cheese turns up in kitchen scraps, and keepers ask whether a peacock can have a bit. The answer is careful: a crumb now and then, and no more.",
            short=("Only a little. A small piece of plain cheese is not poisonous to a peacock, but it is salty and fatty, and birds digest dairy poorly. "
                   "Offer a crumb or two now and then, and never processed, smoked or flavored cheese."),
            how=("For a group of adult peafowl, a small crumble of plain cheese, now and then, is the limit. It is better left out most weeks. "
                 "Cheese counts toward the roughly 10% treat limit."),
            prep=["Choose plain, mild cheese. Avoid blue cheese, smoked, flavored or processed slices.",
                  "Crumble it small.",
                  "Serve on a clean dish and remove what is left."],
            risks=("Salt is the main risk: the Merck Veterinary Manual describes sodium poisoning in poultry, and many cheeses are salty. Fat makes droppings loose. Moldy cheese is mold, whatever the rind says. "
                   "Pizza, cheese puffs and cheesecake add salt, fat and sugar, so they are not bird food."),
            young="Peachicks should not have cheese. They need a complete starter ration, and salty, fatty scraps work against that.",
            faq=[("Can peacocks eat cheese?", "Only a little. A crumb of plain cheese now and then is not poisonous, but cheese is salty and fatty, so it is a rare treat at most."),
                 ("Is cheese bad for peacocks?", "Not in a crumb or two. It becomes a problem if it is given often or in large pieces, because of the salt and fat."),
                 ("Can peacocks eat cottage cheese?", "Plain, low-salt cottage cheese in a tiny amount is closer to plain cheese. Skip flavored or sweetened kinds."),
                 ("What treats are better for peacocks?", "Chopped greens and vegetables, whole grains and insects fit the peafowl diet described by extension guides better than dairy.")]),
        "apples": dict(
            slug="can-peacocks-eat-apples", both="apples",
            title="Can Peacocks Eat Apples? Yes, Without the Seeds and Core",
            h1="Can peacocks eat apples? Yes, without the seeds and core",
            desc="Can peacocks eat apples? Yes. The flesh and peel are fine as a treat, but remove the core and seeds. How much, how to prepare it, and windfalls in orchards.",
            kw="can peacocks eat apples, can peafowl eat apples, do peacocks eat apples, can peacocks eat apple seeds, peacocks apples, can peacocks eat apple cores, are apples safe for peacocks",
            lede="Apples are an easy treat, and peafowl often find windfalls on their own. Here is how to give apples to a peacock safely.",
            short=("Yes. Apple flesh and peel are fine for peafowl as a treat. Remove the core and seeds, since apple seeds contain a cyanide-releasing compound. "
                   "Cut the fruit into pieces and give only a little."),
            how=("A few slices or small chunks for each adult peacock are plenty, as an occasional treat after the complete ration. "
                 "Fruit counts toward the roughly 10% treat limit, and apples are sweet, so keep the portions small."),
            prep=["Wash the apple.",
                  "Cut it up and remove the core and seeds.",
                  "Leave the peel on.",
                  "Take away fallen windfall apples that are brown, wasp-ridden or moldy."],
            risks=("Apple seeds contain amygdalin, which releases cyanide when crushed. A few seeds are not an emergency for a large bird, but taking out the core is easy insurance. "
                   "Spoiled and fermenting windfalls are a bigger practical problem: mold toxins make poultry ill. Sweetened applesauce and apple pie are not bird foods."),
            young="For peachicks, offer a small piece of soft apple flesh without seeds only as an occasional treat, once they are eating their starter well.",
            faq=[("Can peacocks eat apples?", "Yes. The flesh and peel are fine as a treat. Remove the core and seeds and give only a little."),
                 ("Can peacocks eat apple seeds?", "Better not. Apple seeds contain a cyanide-releasing compound, so remove the core."),
                 ("Can peacocks eat apple cores?", "The core holds the seeds, so remove it. The flesh and peel are fine."),
                 ("Can peacocks eat windfall apples?", "Fresh windfalls in moderation are fine. Rake up rotten, fermenting or wasp-covered fruit.")]),
    },
}

# ------------------------------------------------------------------ GERMAN
L["de"] = {
    "h": ["Kurz gesagt", "Warum Pfauen ein Sonderfall sind", "Wie viel und wie oft", "Zubereitung", "Risiken, auf die Sie achten sollten",
          "Pfauenküken und junge Pfauen", "Zum Forschungsstand bei Pfauen"],
    "diet": ("Pfauen werden mit einem Puten- oder Wildgeflügelfutter gehalten, und die Kansas State University Extension empfiehlt für Pfauen Puten- oder Wildgeflügelfutter. "
             "Der Pfauenratgeber der University of Nebraska ergänzt, dass erwachsene Pfauen ganze Körner, gehacktes Grün und Gemüse sowie Insekten bekommen können, Körner allein aber nicht genügen. "
             "Ein Leckerli wie dieses kommt zu diesem Alleinfutter dazu. Die Regel von Purina für Hühner lautet, dass Alleinfutter mindestens 90 % der Ration ausmachen soll; wir verwenden dieselbe Grenze für Pfauen: alle Leckerlis zusammen etwa 10 %."),
    "research": ("Pfauen sind viel weniger erforscht als Hühner. Wo diese Seite etwas über Pfauen sagt, folgt sie den Empfehlungen der Beratungsdienste, die Pfauen wie Puten und Wildgeflügel mit Alleinfutter behandeln, und keinem Versuch mit einzelnen Lebensmitteln. "
                 "Diese Seite ist allgemeine Fütterungsinformation und kein tierärztlicher Rat. Ein Vogel, der schwach ist, aufgeplustert dasitzt, nicht frisst oder schwer atmet, braucht einen Tierarzt, der Vögel behandelt."),
    "foods": {
        "bread": dict(
            slug="duerfen-pfauen-brot-essen", both="bread",
            title="Dürfen Pfauen Brot essen? Nur wenig – trocken und ohne Schimmel",
            h1="Dürfen Pfauen Brot essen? Nur wenig: trocken und ohne Schimmel",
            desc="Dürfen Pfauen Brot essen? Nur wenig. Trockenes Brot ohne Schimmel ist ein Füllstoff, kein Futter. Wie viel, was Sie vermeiden sollten und was Pfauen stattdessen fressen.",
            kw="dürfen pfauen brot essen, pfauen brot, können pfauen brot fressen, pfauen brot füttern, ist brot schlecht für pfauen, was dürfen pfauen essen, dürfen pfauen toast essen",
            lede="Brot ist eine häufige Frage von Pfauenhaltern. Kurz gesagt: Etwas trockenes Brot ohne Schimmel schadet einem erwachsenen Pfau nicht, bringt der Ration aber fast nichts.",
            short=("Nur wenig. Trockenes Brot ohne Schimmel vergiftet keinen Pfau, enthält aber wenig Eiweiß, Vitamine und Mineralstoffe und ist deshalb ein Füllstoff. "
                   "Geben Sie nie verschimmeltes oder salziges Brot. Halten Sie Brot und alle anderen Leckerlis zusammen bei etwa 10 % dessen, was der Vogel frisst."),
            how=("Für einen erwachsenen Pfau reichen ein oder zwei kleine Stücke zerrupftes Brot, ab und zu. Bieten Sie es an, nachdem der Vogel sein Alleinfutter gefressen hat, und entfernen Sie Reste, damit sie nicht schimmeln oder Nager anlocken. "
                 "Wenn Brot jeden Tag das Leckerli ist, füllt sich der Vogel mit leeren Kalorien."),
            prep=["Nur einfaches Brot: kein Knoblauchbrot, keine Butter, keine Gewürze, keine süßen Brötchen.",
                  "Altbacken und trocken werden lassen und in Stücke reißen, die der Vogel schlucken kann.",
                  "Jedes Stück mit grünem oder weißem Flaum weglassen, auch an einer Ecke."],
            risks=("Das erste Risiko: Brot macht satt, ohne zu liefern, was der Vogel braucht. Das zweite ist Salz: Das Merck Veterinary Manual beschreibt eine Natriumvergiftung bei Geflügel, und Brot, Toast und Cracker sind oft gesalzen. "
                   "Das dritte ist Schimmel: Die Empfehlungen der Beratungsdienste raten, nie verdorbenes Futter zu geben, und Schimmelgifte im Futter machen Vögel krank."),
            young="Pfauenküken sollten kein Brot bekommen. Junge Pfauen brauchen ein Starterfutter mit viel Eiweiß, Leckerlis können warten.",
            faq=[("Dürfen Pfauen Brot essen?", "Nur wenig. Trockenes Brot ohne Schimmel vergiftet keinen Pfau, ist aber ein Füllstoff mit wenig Nährwert. Alle Leckerlis zusammen sollten bei etwa 10 % der Ration bleiben."),
                 ("Dürfen Pfauen verschimmeltes Brot essen?", "Nein. Schimmel kann Giftstoffe enthalten, die Vögel krank machen. Werfen Sie verschimmeltes Brot weg, nicht in den Auslauf."),
                 ("Ist Brot schlecht für Pfauen?", "Ein kleines Stück ab und zu ist nicht schlecht. Viel Brot schon, weil es das Alleinfutter ersetzt, das der Vogel braucht."),
                 ("Was sollen Pfauen statt Brot fressen?", "Ein Puten- oder Wildgeflügelfutter als Basis, dazu ganze Körner, gehacktes Grün und Gemüse sowie Insekten.")]),
        "grapes": dict(
            slug="duerfen-pfauen-weintrauben-essen", both="grapes",
            title="Dürfen Pfauen Weintrauben essen? Ja, ein paar als Leckerli",
            h1="Dürfen Pfauen Weintrauben essen? Ja, ein paar als Leckerli",
            desc="Dürfen Pfauen Weintrauben essen? Ja, ein paar. Weintrauben sind nicht als Gefahr für Geflügel gelistet, aber Zucker und Wasser. Menge und Zubereitung.",
            kw="dürfen pfauen weintrauben essen, pfauen weintrauben, dürfen pfauen trauben essen, pfauen trauben, sind weintrauben giftig für pfauen, dürfen pfauen rosinen essen",
            lede="Wer die Weintrauben-Warnung für Hunde kennt, fragt oft dasselbe für Pfauen. Hier steht, was die Quellen zum Geflügel sagen und wie man einem Pfau Weintrauben gibt.",
            short=("Ja, ein paar. Weintrauben stehen nicht auf den Listen der für Geflügel zu meidenden Lebensmittel, die wir geprüft haben; die Weintrauben-Warnung betrifft Hunde. "
                   "Weintrauben bestehen vor allem aus Zucker und Wasser, geben Sie also ein paar nach dem Alleinfutter und halbieren Sie sie für junge Pfauenküken."),
            how=("Eine kleine Handvoll Weintrauben für eine Gruppe erwachsener Pfauen reicht. Bieten Sie sie als gelegentliches Leckerli nach dem Alleinfutter an und entfernen Sie Reste. "
                 "Zählen Sie Weintrauben zur Leckerli-Grenze von etwa 10 %, zusammen mit Körnerfutter und Küchenresten."),
            prep=["Die Weintrauben abspülen, um Rückstände zu entfernen.",
                  "Für Pfauenküken und junge Vögel halbieren, damit nichts im Hals stecken bleibt.",
                  "Schrumpelige, aufgeplatzte oder schimmelige Trauben wegwerfen."],
            risks=("Weintrauben sind zuckerreich, eine große Schüssel bedeutet also wässrigen Kot und weniger Appetit auf Futter. Die eigentliche Gefahr ist verdorbenes Obst: Schimmeliges Obst kann Mykotoxine enthalten, die das Merck Veterinary Manual als Ursache von Geflügelkrankheiten nennt. "
                   "Rosinen sind dieselbe Frucht ohne Wasser, der Zucker ist also konzentrierter. Geben Sie davon weniger."),
            dog=("Weintrauben und Rosinen können die Nieren von Hunden schädigen, und diese Warnung wird auf jedes Haustier übertragen. Die Quellen zur Geflügelfütterung, die wir geprüft haben, nennen Weintrauben nicht als Gefahr für Pfauen. "
                 "Es gelten die üblichen Leckerli-Regeln: kleine Mengen, frisch und nach dem Alleinfutter."),
            young="Für Pfauenküken sind Weintrauben kein Starterfutter. Halten Sie junge Vögel bei einem Starterfutter für Wildgeflügel oder Puten und geben Sie eine halbierte Traube nur gelegentlich, wenn sie gut fressen.",
            faq=[("Dürfen Pfauen Weintrauben essen?", "Ja, ein paar. Weintrauben stehen nicht auf den Gefahrenlisten für Geflügel, die wir geprüft haben. Sie bestehen vor allem aus Zucker und Wasser, geben Sie sie also gelegentlich nach dem Alleinfutter."),
                 ("Sind Weintrauben giftig für Pfauen?", "Die Quellen zur Geflügelfütterung, die wir geprüft haben, nennen Weintrauben nicht als giftig für Pfauen. Die Nierenwarnung zu Weintrauben betrifft Hunde."),
                 ("Dürfen Pfauen Rosinen essen?", "Ein paar, aber Rosinen enthalten konzentrierteren Zucker als Trauben, geben Sie also weniger."),
                 ("Dürfen Pfauen Traubenkerne essen?", "Über einen oder zwei Kerne würden wir uns keine Sorgen machen, aber halbieren Sie die Trauben für junge Vögel, damit sie sich nicht verschlucken.")]),
        "cheese": dict(
            slug="duerfen-pfauen-kaese-essen", both="cheese",
            title="Dürfen Pfauen Käse essen? Nur wenig – Salz und Fett",
            h1="Dürfen Pfauen Käse essen? Nur wenig: Salz und Fett sind das Problem",
            desc="Dürfen Pfauen Käse essen? Nur wenig. Ein Krümel einfacher Käse ist kein Gift, aber Käse ist salzig und fett. Wie viel, welcher Käse zu meiden ist und bessere Leckerlis.",
            kw="dürfen pfauen käse essen, pfauen käse, dürfen pfauen käse fressen, ist käse schlecht für pfauen, dürfen pfauen milchprodukte essen, dürfen pfauen hüttenkäse essen",
            lede="Käse landet in Küchenresten, und Halter fragen, ob ein Pfau ein Stückchen bekommen darf. Die Antwort ist vorsichtig: ab und zu ein Krümel, nicht mehr.",
            short=("Nur wenig. Ein kleines Stück einfacher Käse ist für einen Pfau nicht giftig, aber salzig und fett, und Vögel verdauen Milchprodukte schlecht. "
                   "Geben Sie ab und zu ein, zwei Krümel und nie Schmelzkäse, geräucherten oder gewürzten Käse."),
            how=("Für eine Gruppe erwachsener Pfauen ist ein kleiner Krümel einfacher Käse, ab und zu, die Grenze. In den meisten Wochen lässt man ihn besser weg. "
                 "Käse zählt zur Leckerli-Grenze von etwa 10 %."),
            prep=["Einfachen, milden Käse wählen. Blauschimmelkäse, geräucherten, gewürzten oder Schmelzkäse meiden.",
                  "Klein zerkrümeln.",
                  "Auf einem sauberen Teller anbieten und Reste entfernen."],
            risks=("Salz ist das Hauptrisiko: Das Merck Veterinary Manual beschreibt eine Natriumvergiftung bei Geflügel, und viele Käsesorten sind salzig. Fett macht den Kot weich. Schimmeliger Käse ist Schimmel, was auch immer auf der Rinde steht. "
                   "Pizza, Käseflips und Käsekuchen bringen Salz, Fett und Zucker mit und sind kein Vogelfutter."),
            young="Pfauenküken sollten keinen Käse bekommen. Sie brauchen ein Starterfutter, und salzige, fette Reste wirken dem entgegen.",
            faq=[("Dürfen Pfauen Käse essen?", "Nur wenig. Ein Krümel einfacher Käse ab und zu ist nicht giftig, aber Käse ist salzig und fett und deshalb höchstens ein seltenes Leckerli."),
                 ("Ist Käse schlecht für Pfauen?", "Nicht bei ein, zwei Krümeln. Er wird zum Problem, wenn er oft oder in großen Stücken gegeben wird, wegen Salz und Fett."),
                 ("Dürfen Pfauen Hüttenkäse essen?", "Einfacher, salzarmer Hüttenkäse in winziger Menge ist dem einfachen Käse ähnlich. Gewürzte oder gesüßte Sorten weglassen."),
                 ("Welche Leckerlis sind für Pfauen besser?", "Gehacktes Grün und Gemüse, ganze Körner und Insekten passen besser zu der Pfauenration, die die Beratungsdienste beschreiben, als Milchprodukte.")]),
        "apples": dict(
            slug="duerfen-pfauen-aepfel-essen", both="apples",
            title="Dürfen Pfauen Äpfel essen? Ja, ohne Kerne und Kerngehäuse",
            h1="Dürfen Pfauen Äpfel essen? Ja, ohne Kerne und Kerngehäuse",
            desc="Dürfen Pfauen Äpfel essen? Ja. Fruchtfleisch und Schale sind als Leckerli in Ordnung, aber Kerngehäuse und Kerne entfernen. Menge, Zubereitung und Fallobst.",
            kw="dürfen pfauen äpfel essen, pfauen äpfel, dürfen pfauen apfel essen, dürfen pfauen apfelkerne essen, pfauen apfel, sind äpfel gut für pfauen",
            lede="Äpfel sind ein einfaches Leckerli, und Pfauen finden Fallobst oft selbst. Hier steht, wie man einem Pfau Äpfel sicher gibt.",
            short=("Ja. Fruchtfleisch und Schale von Äpfeln sind für Pfauen als Leckerli in Ordnung. Entfernen Sie Kerngehäuse und Kerne, denn Apfelkerne enthalten eine Verbindung, die Blausäure freisetzt. "
                   "Schneiden Sie den Apfel in Stücke und geben Sie nur wenig."),
            how=("Ein paar Scheiben oder kleine Stücke für jeden erwachsenen Pfau reichen, als gelegentliches Leckerli nach dem Alleinfutter. "
                 "Obst zählt zur Leckerli-Grenze von etwa 10 %, und Äpfel sind süß, halten Sie die Portionen also klein."),
            prep=["Den Apfel waschen.",
                  "Zerschneiden und Kerngehäuse und Kerne entfernen.",
                  "Die Schale dranlassen.",
                  "Fallobst entfernen, das braun, von Wespen befallen oder schimmelig ist."],
            risks=("Apfelkerne enthalten Amygdalin, das beim Zerkleinern Blausäure freisetzt. Ein paar Kerne sind für einen großen Vogel kein Notfall, aber das Kerngehäuse zu entfernen ist eine einfache Absicherung. "
                   "Verdorbenes und gärendes Fallobst ist das größere praktische Problem: Schimmelgifte machen Geflügel krank. Gesüßtes Apfelmus und Apfelkuchen sind kein Vogelfutter."),
            young="Für Pfauenküken geben Sie ein kleines Stück weiches Fruchtfleisch ohne Kerne nur gelegentlich, wenn sie ihr Starterfutter gut fressen.",
            faq=[("Dürfen Pfauen Äpfel essen?", "Ja. Fruchtfleisch und Schale sind als Leckerli in Ordnung. Entfernen Sie Kerngehäuse und Kerne und geben Sie nur wenig."),
                 ("Dürfen Pfauen Apfelkerne essen?", "Besser nicht. Apfelkerne enthalten eine Verbindung, die Blausäure freisetzt, entfernen Sie deshalb das Kerngehäuse."),
                 ("Dürfen Pfauen das Kerngehäuse essen?", "Im Kerngehäuse sitzen die Kerne, entfernen Sie es. Fruchtfleisch und Schale sind in Ordnung."),
                 ("Dürfen Pfauen Fallobst essen?", "Frisches Fallobst in Maßen ist in Ordnung. Faules, gärendes oder von Wespen befallenes Obst harken Sie weg.")]),
    },
}

# ------------------------------------------------------------------ FRENCH
L["fr"] = {
    "h": ["En bref", "Pourquoi les paons sont un cas particulier", "Quelle quantité et à quelle fréquence", "Préparation", "Risques à surveiller",
          "Paonneaux et jeunes paons", "À propos des recherches sur les paons"],
    "diet": ("Les paons sont nourris avec un aliment pour dindes ou gibier à plumes, et la Kansas State University Extension recommande un aliment pour dindes ou gibier pour les paons. "
             "Le guide de l’Université du Nebraska sur les paons ajoute que les adultes peuvent recevoir des grains entiers, des verdures et légumes hachés, et des insectes, mais que les grains seuls ne suffisent pas. "
             "Une friandise comme celle-ci s’ajoute à cet aliment complet. La règle de Purina pour les poules est que l’aliment complet doit représenter au moins 90 % de la ration ; nous appliquons la même limite aux paons : toutes les friandises réunies, environ 10 %."),
    "research": ("Les paons ont été bien moins étudiés que les poules. Quand cette page dit quelque chose sur les paons, elle suit les recommandations des services de vulgarisation qui traitent les paons comme les dindes et le gibier à plumes avec un aliment complet, et non un essai aliment par aliment. "
                 "Cette page est une information générale sur l’alimentation, pas un avis vétérinaire. Un oiseau faible, ébouriffé, qui ne mange pas ou respire difficilement a besoin d’un vétérinaire qui soigne les oiseaux."),
    "foods": {
        "bread": dict(
            slug="les-paons-peuvent-ils-manger-du-pain", both="bread",
            title="Les paons peuvent-ils manger du pain ? Seulement un peu, sec",
            h1="Les paons peuvent-ils manger du pain ? Seulement un peu, sec et sans moisissure",
            desc="Les paons peuvent-ils manger du pain ? Seulement un peu. Le pain sec sans moisissure est un aliment de remplissage, pas une nourriture. Quantité, risques et alternatives.",
            kw="les paons peuvent-ils manger du pain, paon pain, le paon mange-t-il du pain, pain pour les paons, le pain est-il mauvais pour les paons, que mange un paon",
            lede="Le pain est une question fréquente chez les éleveurs de paons. En bref : un peu de pain sec sans moisissure ne nuit pas à un paon adulte, mais n’apporte presque rien à la ration.",
            short=("Seulement un peu. Le pain sec sans moisissure n’empoisonne pas un paon, mais il contient peu de protéines, de vitamines et de minéraux : c’est un aliment de remplissage. "
                   "Ne donnez jamais de pain moisi ou salé. Gardez le pain, et toutes les autres friandises réunies, à environ 10 % de ce que l’oiseau mange."),
            how=("Pour un paon adulte, un ou deux petits morceaux de pain déchiré, de temps en temps, suffisent. Proposez-le après que l’oiseau a mangé son aliment complet, et retirez les restes pour qu’ils ne moisissent pas ou n’attirent pas les rongeurs. "
                 "Si le pain est la friandise de tous les jours, l’oiseau se remplit de calories vides."),
            prep=["Utilisez seulement du pain nature : pas de pain à l’ail, pas de beurre, pas d’assaisonnement, pas de brioche.",
                  "Laissez-le rassir et sécher, puis déchirez-le en morceaux que l’oiseau peut avaler.",
                  "Écartez tout morceau avec un duvet vert ou blanc, même sur un coin."],
            risks=("Premier risque : le pain rassasie sans apporter ce dont l’oiseau a besoin. Deuxième : le sel ; le Merck Veterinary Manual décrit une intoxication au sodium chez les volailles, et le pain, le pain grillé et les biscuits salés sont souvent salés. "
                   "Troisième : la moisissure ; les recommandations des services de vulgarisation disent de ne jamais donner d’aliment avarié, et les toxines de moisissure rendent les oiseaux malades."),
            young="Les paonneaux ne doivent pas recevoir de pain. Les jeunes paons ont besoin d’un aliment démarrage complet riche en protéines, et les friandises peuvent attendre.",
            faq=[("Les paons peuvent-ils manger du pain ?", "Seulement un peu. Le pain sec sans moisissure n’empoisonne pas un paon, mais c’est un aliment de remplissage peu nutritif. Toutes les friandises réunies doivent rester à environ 10 % de la ration."),
                 ("Les paons peuvent-ils manger du pain moisi ?", "Non. La moisissure peut contenir des toxines qui rendent les oiseaux malades. Jetez le pain moisi, ne le mettez pas dans le parcours."),
                 ("Le pain est-il mauvais pour les paons ?", "Un petit morceau de temps en temps n’est pas mauvais. Beaucoup de pain l’est, car il remplace l’aliment complet dont l’oiseau a besoin."),
                 ("Que doivent manger les paons à la place du pain ?", "Un aliment pour dindes ou gibier comme base, avec des grains entiers, des verdures et légumes hachés, et des insectes.")]),
        "grapes": dict(
            slug="les-paons-peuvent-ils-manger-du-raisin", both="grapes",
            title="Les paons peuvent-ils manger du raisin ? Oui, quelques grains",
            h1="Les paons peuvent-ils manger du raisin ? Oui, quelques grains en friandise",
            desc="Les paons peuvent-ils manger du raisin ? Oui, quelques grains. Le raisin n’est pas listé comme danger pour les volailles, mais c’est du sucre et de l’eau.",
            kw="les paons peuvent-ils manger du raisin, paon raisin, le paon mange-t-il du raisin, raisin pour les paons, le raisin est-il toxique pour les paons, les paons peuvent-ils manger des raisins secs",
            lede="Ceux qui connaissent la mise en garde sur le raisin pour les chiens posent souvent la même question pour les paons. Voici ce que disent les sources sur les volailles et comment servir du raisin à un paon.",
            short=("Oui, quelques grains. Le raisin ne figure pas sur les listes d’aliments à éviter pour les volailles que nous avons vérifiées ; la mise en garde sur le raisin concerne les chiens. "
                   "Le raisin est surtout du sucre et de l’eau : donnez-en quelques grains après l’aliment complet, et coupez-les en deux pour les jeunes paonneaux."),
            how=("Une petite poignée de raisin pour un groupe de paons adultes suffit. Proposez-le comme friandise occasionnelle après l’aliment complet et retirez les restes. "
                 "Comptez le raisin dans le plafond de friandises d’environ 10 %, avec les grains et les restes de cuisine."),
            prep=["Rincez le raisin pour enlever les résidus de surface.",
                  "Coupez-le en deux pour les paonneaux et les jeunes oiseaux, pour éviter qu’un grain ne bloque la gorge.",
                  "Jetez les grains ridés, fendus ou moisis."],
            risks=("Le raisin est sucré : un grand bol donne des fientes liquides et moins d’appétit pour l’aliment. Le vrai danger est le fruit avarié : les fruits moisis peuvent contenir des mycotoxines, que le Merck Veterinary Manual cite comme cause de maladie chez les volailles. "
                   "Les raisins secs sont le même fruit sans eau, donc le sucre est plus concentré. Donnez-en moins."),
            dog=("Le raisin et les raisins secs peuvent abîmer les reins des chiens, et cette mise en garde se répand à tous les animaux. Les sources sur l’alimentation des volailles que nous avons vérifiées ne citent pas le raisin comme un danger pour les paons. "
                 "Les règles habituelles des friandises s’appliquent : petites quantités, frais, et après l’aliment complet."),
            young="Pour les paonneaux, le raisin n’est pas un aliment de démarrage. Gardez les jeunes oiseaux sur un aliment démarrage pour gibier ou dindes, et donnez un grain coupé en deux seulement de temps en temps quand ils mangent bien.",
            faq=[("Les paons peuvent-ils manger du raisin ?", "Oui, quelques grains. Le raisin ne figure pas sur les listes de danger pour les volailles que nous avons vérifiées. Il est surtout fait de sucre et d’eau : donnez-le de temps en temps après l’aliment complet."),
                 ("Le raisin est-il toxique pour les paons ?", "Les sources sur l’alimentation des volailles que nous avons vérifiées ne citent pas le raisin comme toxique pour les paons. La mise en garde sur les reins concerne les chiens."),
                 ("Les paons peuvent-ils manger des raisins secs ?", "Quelques-uns, mais les raisins secs sont plus concentrés en sucre que le raisin frais : donnez-en moins."),
                 ("Les paons peuvent-ils manger les pépins de raisin ?", "Un ou deux pépins ne nous inquiéteraient pas, mais coupez les grains en deux pour les jeunes oiseaux pour éviter l’étouffement.")]),
        "cheese": dict(
            slug="les-paons-peuvent-ils-manger-du-fromage", both="cheese",
            title="Les paons peuvent-ils manger du fromage ? Seulement un peu",
            h1="Les paons peuvent-ils manger du fromage ? Seulement un peu : le sel et le gras sont le problème",
            desc="Les paons peuvent-ils manger du fromage ? Seulement un peu. Une miette de fromage nature n’est pas un poison, mais le fromage est salé et gras. Quantité.",
            kw="les paons peuvent-ils manger du fromage, paon fromage, le paon mange-t-il du fromage, fromage pour les paons, le fromage est-il mauvais pour les paons, les paons peuvent-ils manger des produits laitiers",
            lede="Le fromage se retrouve dans les restes de cuisine, et les éleveurs demandent si un paon peut en avoir un peu. La réponse est prudente : une miette de temps en temps, pas plus.",
            short=("Seulement un peu. Un petit morceau de fromage nature n’est pas toxique pour un paon, mais il est salé et gras, et les oiseaux digèrent mal les produits laitiers. "
                   "Donnez une ou deux miettes de temps en temps, et jamais de fromage fondu, fumé ou aromatisé."),
            how=("Pour un groupe de paons adultes, une petite miette de fromage nature, de temps en temps, est la limite. Il vaut mieux s’en passer la plupart des semaines. "
                 "Le fromage compte dans le plafond de friandises d’environ 10 %."),
            prep=["Choisissez un fromage nature et doux. Évitez le bleu, le fromage fumé, aromatisé ou fondu.",
                  "Émiettez-le finement.",
                  "Servez sur une assiette propre et retirez les restes."],
            risks=("Le sel est le principal risque : le Merck Veterinary Manual décrit une intoxication au sodium chez les volailles, et beaucoup de fromages sont salés. Le gras ramollit les fientes. Le fromage moisi reste de la moisissure, quelle que soit la croûte. "
                   "Pizza, chips de fromage et cheesecake ajoutent sel, gras et sucre : ce ne sont pas des aliments pour oiseaux."),
            young="Les paonneaux ne doivent pas recevoir de fromage. Ils ont besoin d’un aliment démarrage complet, et les restes salés et gras vont à l’encontre de cela.",
            faq=[("Les paons peuvent-ils manger du fromage ?", "Seulement un peu. Une miette de fromage nature de temps en temps n’est pas toxique, mais le fromage est salé et gras : c’est au mieux une friandise rare."),
                 ("Le fromage est-il mauvais pour les paons ?", "Pas en une ou deux miettes. Il devient un problème s’il est donné souvent ou en gros morceaux, à cause du sel et du gras."),
                 ("Les paons peuvent-ils manger du fromage blanc ?", "Un peu de fromage blanc nature et peu salé ressemble au fromage nature. Évitez les versions aromatisées ou sucrées."),
                 ("Quelles friandises sont meilleures pour les paons ?", "Les verdures et légumes hachés, les grains entiers et les insectes correspondent mieux à la ration des paons décrite par les services de vulgarisation que les produits laitiers.")]),
        "apples": dict(
            slug="les-paons-peuvent-ils-manger-des-pommes", both="apples",
            title="Les paons peuvent-ils manger des pommes ? Oui, sans pépins ni trognon",
            h1="Les paons peuvent-ils manger des pommes ? Oui, sans pépins ni trognon",
            desc="Les paons peuvent-ils manger des pommes ? Oui. La chair et la peau conviennent en friandise, mais retirez le trognon et les pépins. Quantité et préparation.",
            kw="les paons peuvent-ils manger des pommes, paon pomme, le paon mange-t-il des pommes, pommes pour les paons, les paons peuvent-ils manger des pépins de pomme",
            lede="Les pommes sont une friandise facile, et les paons trouvent souvent eux-mêmes les pommes tombées. Voici comment donner des pommes à un paon en toute sécurité.",
            short=("Oui. La chair et la peau de la pomme conviennent aux paons en friandise. Retirez le trognon et les pépins, car les pépins de pomme contiennent un composé qui libère du cyanure. "
                   "Coupez le fruit en morceaux et n’en donnez qu’un peu."),
            how=("Quelques tranches ou petits morceaux par paon adulte suffisent, comme friandise occasionnelle après l’aliment complet. "
                 "Les fruits comptent dans le plafond de friandises d’environ 10 %, et les pommes sont sucrées : gardez de petites portions."),
            prep=["Lavez la pomme.",
                  "Coupez-la et retirez le trognon et les pépins.",
                  "Laissez la peau.",
                  "Ramassez les pommes tombées brunes, attaquées par les guêpes ou moisies."],
            risks=("Les pépins de pomme contiennent de l’amygdaline, qui libère du cyanure quand on les écrase. Quelques pépins ne sont pas une urgence pour un grand oiseau, mais retirer le trognon est une précaution simple. "
                   "Les fruits tombés avariés et fermentés sont un problème pratique plus important : les toxines de moisissure rendent les volailles malades. La compote sucrée et la tarte aux pommes ne sont pas des aliments pour oiseaux."),
            young="Pour les paonneaux, donnez un petit morceau de chair tendre sans pépins seulement de temps en temps, quand ils mangent bien leur aliment démarrage.",
            faq=[("Les paons peuvent-ils manger des pommes ?", "Oui. La chair et la peau conviennent en friandise. Retirez le trognon et les pépins et n’en donnez qu’un peu."),
                 ("Les paons peuvent-ils manger des pépins de pomme ?", "Mieux vaut éviter. Les pépins de pomme contiennent un composé qui libère du cyanure : retirez le trognon."),
                 ("Les paons peuvent-ils manger le trognon ?", "Le trognon contient les pépins, retirez-le. La chair et la peau conviennent."),
                 ("Les paons peuvent-ils manger des pommes tombées ?", "Les pommes tombées fraîches, avec modération, conviennent. Ramassez les fruits pourris, fermentés ou couverts de guêpes.")]),
    },
}

# ------------------------------------------------------------------ SPANISH
L["es"] = {
    "h": ["Respuesta corta", "Por qué los pavos reales son un caso especial", "Cuánto y con qué frecuencia", "Preparación", "Riesgos a tener en cuenta",
          "Crías de pavo real y pavos reales jóvenes", "Sobre la investigación en pavos reales"],
    "diet": ("Los pavos reales se mantienen con un pienso de pavo o de aves de caza, y la Kansas State University Extension recomienda pienso de pavo o de aves de caza para ellos. "
             "La guía de la Universidad de Nebraska sobre pavos reales añade que los adultos pueden recibir granos enteros, verduras y hortalizas picadas, e insectos, pero que los granos solos no bastan. "
             "Un premio como este se suma a ese pienso completo. La regla de Purina para gallinas es que el pienso completo sea al menos el 90 % de la dieta; usamos el mismo límite para pavos reales: todos los premios juntos, cerca del 10 %."),
    "research": ("Los pavos reales se han estudiado mucho menos que las gallinas. Cuando esta página dice algo sobre pavos reales, sigue las recomendaciones de los servicios de extensión que tratan a los pavos reales como pavos y aves de caza con un pienso completo, no un ensayo alimento por alimento. "
                 "Esta página es información general de alimentación, no un consejo veterinario. Un ave débil, con las plumas erizadas, que no come o respira con dificultad necesita un veterinario que atienda aves."),
    "foods": {
        "bread": dict(
            slug="pueden-los-pavos-reales-comer-pan", both="bread",
            title="¿Pueden los pavos reales comer pan? Solo un poco, seco y sin moho",
            h1="¿Pueden los pavos reales comer pan? Solo un poco, seco y sin moho",
            desc="¿Pueden los pavos reales comer pan? Solo un poco. El pan seco sin moho es un relleno, no un alimento. Cuánto, qué evitar y qué deben comer los pavos reales en su lugar.",
            kw="los pavos reales pueden comer pan, pueden los pavos reales comer pan, pavo real pan, el pavo real come pan, pan para pavos reales, el pan es malo para los pavos reales",
            lede="El pan es una pregunta frecuente entre quienes crían pavos reales. En resumen: un poco de pan seco sin moho no daña a un pavo real adulto, pero casi no aporta nada a la dieta.",
            short=("Solo un poco. El pan seco sin moho no envenena a un pavo real, pero tiene poca proteína, vitaminas y minerales, así que es un relleno. "
                   "Nunca dé pan con moho ni salado. Mantenga el pan, y todos los demás premios juntos, en torno al 10 % de lo que come el ave."),
            how=("Para un pavo real adulto bastan uno o dos trocitos de pan desmenuzado, de vez en cuando. Ofrézcalo después de que el ave haya comido su pienso completo y retire lo que sobre para que no se enmohezca ni atraiga roedores. "
                 "Si el pan es el premio de todos los días, el ave se llena de calorías vacías."),
            prep=["Use solo pan sencillo: sin pan de ajo, sin mantequilla, sin condimentos, sin bollos dulces.",
                  "Déjelo endurecer y secar, y pártalo en trozos que el ave pueda tragar.",
                  "Descarte cualquier trozo con pelusa verde o blanca, aunque sea en una esquina."],
            risks=("El primer riesgo es que el pan llena al ave sin darle lo que necesita. El segundo es la sal: el Merck Veterinary Manual describe la intoxicación por sodio en aves de corral, y el pan, las tostadas y las galletas saladas suelen llevar sal. "
                   "El tercero es el moho: las guías de extensión dicen que nunca se dé pienso estropeado, y las toxinas del moho en el pienso enferman a las aves."),
            young="Las crías de pavo real no deben recibir pan. Los pavos reales jóvenes necesitan un pienso iniciador completo con mucha proteína, y los premios pueden esperar.",
            faq=[("¿Pueden los pavos reales comer pan?", "Solo un poco. El pan seco sin moho no envenena a un pavo real, pero es un relleno poco nutritivo. Todos los premios juntos deben quedarse en torno al 10 % de la dieta."),
                 ("¿Pueden los pavos reales comer pan con moho?", "No. El moho puede contener toxinas que enferman a las aves. Tire el pan con moho, no lo ponga en el corral."),
                 ("¿El pan es malo para los pavos reales?", "Un trocito de vez en cuando no es malo. Mucho pan sí, porque sustituye el pienso completo que el ave necesita."),
                 ("¿Qué deben comer los pavos reales en lugar de pan?", "Un pienso de pavo o de aves de caza como base, con granos enteros, verduras y hortalizas picadas, e insectos.")]),
        "grapes": dict(
            slug="pueden-los-pavos-reales-comer-uvas", both="grapes",
            title="¿Pueden los pavos reales comer uvas? Sí, unas pocas como premio",
            h1="¿Pueden los pavos reales comer uvas? Sí, unas pocas como premio",
            desc="¿Pueden los pavos reales comer uvas? Sí, unas pocas. Las uvas no figuran como peligro para aves de corral, pero son azúcar y agua. Cantidad.",
            kw="los pavos reales pueden comer uvas, pueden los pavos reales comer uvas, pavo real uvas, el pavo real come uvas, uvas para pavos reales, las uvas son tóxicas para los pavos reales",
            lede="Quienes conocen la advertencia de las uvas para los perros suelen preguntar lo mismo sobre los pavos reales. Aquí está lo que dicen las fuentes sobre aves de corral y cómo servir uvas a un pavo real.",
            short=("Sí, unas pocas. Las uvas no están en las listas de alimentos a evitar para aves de corral que revisamos; la advertencia de las uvas es sobre perros. "
                   "Las uvas son sobre todo azúcar y agua, así que dé unas pocas después del pienso completo y córtelas por la mitad para las crías."),
            how=("Un puñadito de uvas para un grupo de pavos reales adultos es suficiente. Ofrézcalas como premio ocasional después del pienso completo y retire lo que sobre. "
                 "Cuente las uvas dentro del límite de premios de cerca del 10 %, junto con el grano y las sobras de cocina."),
            prep=["Enjuague las uvas para quitar residuos de la superficie.",
                  "Córtelas por la mitad para crías y aves jóvenes, para que nada se atasque en la garganta.",
                  "Tire las uvas arrugadas, partidas o con moho."],
            risks=("Las uvas son azucaradas, así que un bol grande significa heces acuosas y menos apetito por el pienso. El verdadero peligro es la fruta estropeada: la fruta con moho puede contener micotoxinas, que el Merck Veterinary Manual cita como causa de enfermedad en aves de corral. "
                   "Las pasas son la misma fruta sin agua, así que el azúcar está más concentrado. Ofrezca menos."),
            dog=("Las uvas y las pasas pueden dañar los riñones de los perros, y esa advertencia se extiende a todas las mascotas. Las fuentes sobre alimentación de aves de corral que revisamos no mencionan las uvas como peligro para los pavos reales. "
                 "Se aplican las reglas habituales de los premios: poca cantidad, fresco y después del pienso completo."),
            young="Para las crías de pavo real, las uvas no son un alimento iniciador. Mantenga a las aves jóvenes con un iniciador para aves de caza o pavos, y ofrezca una uva partida por la mitad solo de vez en cuando cuando coman bien.",
            faq=[("¿Pueden los pavos reales comer uvas?", "Sí, unas pocas. Las uvas no están en las listas de peligro para aves de corral que revisamos. Son sobre todo azúcar y agua, así que délas de vez en cuando después del pienso completo."),
                 ("¿Las uvas son tóxicas para los pavos reales?", "Las fuentes sobre alimentación de aves de corral que revisamos no mencionan las uvas como tóxicas para los pavos reales. La advertencia sobre los riñones se refiere a los perros."),
                 ("¿Pueden los pavos reales comer pasas?", "Unas pocas, pero las pasas tienen el azúcar más concentrado que las uvas, así que dé menos."),
                 ("¿Pueden los pavos reales comer las pepitas de la uva?", "Una o dos pepitas no nos preocuparían, pero corte las uvas por la mitad para las aves jóvenes para evitar atragantamientos.")]),
        "cheese": dict(
            slug="pueden-los-pavos-reales-comer-queso", both="cheese",
            title="¿Pueden los pavos reales comer queso? Solo un poco: sal y grasa",
            h1="¿Pueden los pavos reales comer queso? Solo un poco: la sal y la grasa son el problema",
            desc="¿Pueden los pavos reales comer queso? Solo un poco. Una miga de queso sencillo no es veneno, pero el queso es salado y graso. Cantidad.",
            kw="los pavos reales pueden comer queso, pueden los pavos reales comer queso, pavo real queso, el pavo real come queso, queso para pavos reales, el queso es malo para los pavos reales",
            lede="El queso aparece en las sobras de cocina, y quienes crían aves preguntan si un pavo real puede probar un poco. La respuesta es prudente: una miga de vez en cuando, no más.",
            short=("Solo un poco. Un trocito de queso sencillo no es venenoso para un pavo real, pero es salado y graso, y las aves digieren mal los lácteos. "
                   "Ofrezca una o dos migas de vez en cuando, y nunca queso procesado, ahumado o con sabores."),
            how=("Para un grupo de pavos reales adultos, una pequeña miga de queso sencillo, de vez en cuando, es el límite. Es mejor dejarlo fuera la mayoría de las semanas. "
                 "El queso cuenta dentro del límite de premios de cerca del 10 %."),
            prep=["Elija queso sencillo y suave. Evite el queso azul, ahumado, con sabores o en lonchas procesadas.",
                  "Desmenúcelo en trozos pequeños.",
                  "Sírvalo en un plato limpio y retire lo que sobre."],
            risks=("La sal es el riesgo principal: el Merck Veterinary Manual describe la intoxicación por sodio en aves de corral, y muchos quesos son salados. La grasa ablanda las heces. El queso con moho es moho, diga lo que diga la corteza. "
                   "La pizza, los aperitivos de queso y la tarta de queso añaden sal, grasa y azúcar, así que no son comida para aves."),
            young="Las crías de pavo real no deben recibir queso. Necesitan un pienso iniciador completo, y las sobras saladas y grasas van en contra de eso.",
            faq=[("¿Pueden los pavos reales comer queso?", "Solo un poco. Una miga de queso sencillo de vez en cuando no es venenosa, pero el queso es salado y graso, así que como mucho es un premio raro."),
                 ("¿El queso es malo para los pavos reales?", "No en una o dos migas. Se vuelve un problema si se da a menudo o en trozos grandes, por la sal y la grasa."),
                 ("¿Pueden los pavos reales comer requesón?", "Un poco de requesón sencillo y bajo en sal se parece al queso sencillo. Evite las versiones con sabores o azucaradas."),
                 ("¿Qué premios son mejores para los pavos reales?", "Verduras y hortalizas picadas, granos enteros e insectos encajan mejor en la dieta de los pavos reales que describen las guías de extensión que los lácteos.")]),
        "apples": dict(
            slug="pueden-los-pavos-reales-comer-manzana", both="apples",
            title="¿Pueden los pavos reales comer manzana? Sí, sin semillas ni corazón",
            h1="¿Pueden los pavos reales comer manzana? Sí, sin semillas ni corazón",
            desc="¿Pueden los pavos reales comer manzana? Sí. La pulpa y la piel valen como premio, pero quite el corazón y las semillas. Cantidad, preparación y manzanas caídas.",
            kw="los pavos reales pueden comer manzana, pueden los pavos reales comer manzana, pavo real manzana, el pavo real come manzana, manzana para pavos reales, pueden los pavos reales comer semillas de manzana",
            lede="Las manzanas son un premio fácil, y los pavos reales suelen encontrar por sí solos las manzanas caídas. Aquí está cómo dar manzana a un pavo real con seguridad.",
            short=("Sí. La pulpa y la piel de la manzana valen para los pavos reales como premio. Quite el corazón y las semillas, porque las semillas de manzana contienen un compuesto que libera cianuro. "
                   "Corte la fruta en trozos y dé solo un poco."),
            how=("Unas rodajas o trozos pequeños para cada pavo real adulto bastan, como premio ocasional después del pienso completo. "
                 "La fruta cuenta dentro del límite de premios de cerca del 10 %, y las manzanas son dulces, así que mantenga porciones pequeñas."),
            prep=["Lave la manzana.",
                  "Córtela y quite el corazón y las semillas.",
                  "Deje la piel.",
                  "Retire las manzanas caídas que estén marrones, con avispas o con moho."],
            risks=("Las semillas de manzana contienen amigdalina, que libera cianuro al triturarlas. Unas pocas semillas no son una emergencia para un ave grande, pero quitar el corazón es un seguro sencillo. "
                   "Las manzanas caídas estropeadas y fermentadas son un problema práctico mayor: las toxinas del moho enferman a las aves de corral. El puré de manzana azucarado y la tarta de manzana no son comida para aves."),
            young="Para las crías de pavo real, ofrezca un trocito de pulpa blanda sin semillas solo de vez en cuando, cuando coman bien su pienso iniciador.",
            faq=[("¿Pueden los pavos reales comer manzana?", "Sí. La pulpa y la piel valen como premio. Quite el corazón y las semillas y dé solo un poco."),
                 ("¿Pueden los pavos reales comer semillas de manzana?", "Mejor no. Las semillas de manzana contienen un compuesto que libera cianuro, así que quite el corazón."),
                 ("¿Pueden los pavos reales comer el corazón de la manzana?", "El corazón contiene las semillas, así que quítelo. La pulpa y la piel valen."),
                 ("¿Pueden los pavos reales comer manzanas caídas?", "Las manzanas caídas frescas, con moderación, valen. Recoja la fruta podrida, fermentada o cubierta de avispas.")]),
    },
}

# ------------------------------------------------------------------ PORTUGUESE
L["pt"] = {
    "h": ["Resposta curta", "Porque os pavões são um caso especial", "Quanto e com que frequência", "Preparação", "Riscos a ter em conta",
          "Filhotes de pavão e pavões jovens", "Sobre a investigação em pavões"],
    "diet": ("Os pavões são mantidos com uma ração de peru ou de aves de caça, e a Kansas State University Extension recomenda ração de peru ou de aves de caça para eles. "
             "O guia da Universidade de Nebraska sobre pavões acrescenta que os adultos podem receber grãos inteiros, verduras e legumes picados, e insetos, mas que só grãos não chegam. "
             "Um petisco como este junta-se a essa ração completa. A regra da Purina para galinhas é que a ração completa seja pelo menos 90 % da dieta; usamos o mesmo limite para pavões: todos os petiscos juntos, cerca de 10 %."),
    "research": ("Os pavões foram muito menos estudados do que as galinhas. Quando esta página diz algo sobre pavões, segue as recomendações dos serviços de extensão que tratam os pavões como perus e aves de caça com uma ração completa, e não um ensaio alimento a alimento. "
                 "Esta página é informação geral de alimentação, não um conselho veterinário. Uma ave fraca, com as penas eriçadas, que não come ou respira com dificuldade precisa de um veterinário que trate aves."),
    "foods": {
        "bread": dict(
            slug="pavao-pode-comer-pao", both="bread",
            title="Pavão pode comer pão? Só um pouco, seco e sem bolor",
            h1="Pavão pode comer pão? Só um pouco, seco e sem bolor",
            desc="Pavão pode comer pão? Só um pouco. O pão seco sem bolor é um enchimento, não um alimento. Quanto, o que evitar e o que os pavões devem comer em vez disso.",
            kw="pavão pode comer pão, pavao pode comer pao, pavão come pão, pão para pavão, pão faz mal ao pavão, o que o pavão come",
            lede="O pão é uma pergunta frequente de quem cria pavões. Em resumo: um pouco de pão seco sem bolor não prejudica um pavão adulto, mas quase não acrescenta nada à dieta.",
            short=("Só um pouco. O pão seco sem bolor não envenena um pavão, mas tem pouca proteína, vitaminas e minerais, por isso é um enchimento. "
                   "Nunca dê pão com bolor ou salgado. Mantenha o pão, e todos os outros petiscos juntos, em cerca de 10 % do que a ave come."),
            how=("Para um pavão adulto bastam um ou dois pedacinhos de pão partido, de vez em quando. Ofereça depois de a ave ter comido a sua ração completa e retire o que sobrar para não ganhar bolor nem atrair roedores. "
                 "Se o pão for o petisco de todos os dias, a ave enche-se de calorias vazias."),
            prep=["Use só pão simples: sem pão de alho, sem manteiga, sem temperos, sem pães doces.",
                  "Deixe endurecer e secar, e parta em pedaços que a ave consiga engolir.",
                  "Descarte qualquer pedaço com penugem verde ou branca, mesmo num canto."],
            risks=("O primeiro risco é que o pão enche a ave sem lhe dar o que precisa. O segundo é o sal: o Merck Veterinary Manual descreve a intoxicação por sódio em aves, e o pão, as torradas e as bolachas salgadas são muitas vezes salgados. "
                   "O terceiro é o bolor: as orientações de extensão dizem para nunca dar ração estragada, e as toxinas do bolor na ração adoecem as aves."),
            young="Os filhotes de pavão não devem receber pão. Os pavões jovens precisam de uma ração inicial completa com muita proteína, e os petiscos podem esperar.",
            faq=[("Pavão pode comer pão?", "Só um pouco. O pão seco sem bolor não envenena um pavão, mas é um enchimento pouco nutritivo. Todos os petiscos juntos devem ficar em cerca de 10 % da dieta."),
                 ("Pavão pode comer pão com bolor?", "Não. O bolor pode conter toxinas que adoecem as aves. Deite fora o pão com bolor, não o ponha no cercado."),
                 ("Pão faz mal ao pavão?", "Um pedacinho de vez em quando não faz mal. Muito pão faz, porque substitui a ração completa de que a ave precisa."),
                 ("O que os pavões devem comer em vez de pão?", "Uma ração de peru ou de aves de caça como base, com grãos inteiros, verduras e legumes picados, e insetos.")]),
        "grapes": dict(
            slug="pavao-pode-comer-uva", both="grapes",
            title="Pavão pode comer uva? Sim, algumas como petisco",
            h1="Pavão pode comer uva? Sim, algumas como petisco",
            desc="Pavão pode comer uva? Sim, algumas. As uvas não estão na lista de alimentos a evitar para aves, mas são açúcar e água. Quantidade, preparação e o aviso sobre cães.",
            kw="pavão pode comer uva, pavao pode comer uva, pavão come uva, uva para pavão, uva faz mal ao pavão, pavão pode comer uvas passas",
            lede="Quem conhece o aviso sobre uvas para cães costuma perguntar o mesmo sobre pavões. Aqui está o que dizem as fontes sobre aves e como servir uvas a um pavão.",
            short=("Sim, algumas. As uvas não estão nas listas de alimentos a evitar para aves que verificámos; o aviso sobre uvas é sobre cães. "
                   "As uvas são sobretudo açúcar e água, por isso dê algumas depois da ração completa e corte-as ao meio para os filhotes."),
            how=("Um punhado pequeno de uvas para um grupo de pavões adultos chega. Ofereça-as como petisco ocasional depois da ração completa e retire o que sobrar. "
                 "Conte as uvas dentro do limite de petiscos de cerca de 10 %, juntamente com o grão e as sobras de cozinha."),
            prep=["Lave as uvas para tirar resíduos da superfície.",
                  "Corte-as ao meio para filhotes e aves jovens, para que nada fique preso na garganta.",
                  "Deite fora as uvas enrugadas, rachadas ou com bolor."],
            risks=("As uvas são açucaradas, por isso uma taça grande significa fezes aquosas e menos apetite pela ração. O verdadeiro perigo é a fruta estragada: a fruta com bolor pode conter micotoxinas, que o Merck Veterinary Manual cita como causa de doença em aves. "
                   "As uvas passas são a mesma fruta sem água, por isso o açúcar está mais concentrado. Ofereça menos."),
            dog=("As uvas e as uvas passas podem lesar os rins dos cães, e esse aviso espalha-se a todos os animais. As fontes sobre alimentação de aves que verificámos não citam as uvas como perigo para pavões. "
                 "Aplicam-se as regras habituais dos petiscos: pouca quantidade, fresco e depois da ração completa."),
            young="Para os filhotes de pavão, as uvas não são um alimento inicial. Mantenha as aves jovens numa ração inicial para aves de caça ou perus, e ofereça uma uva cortada ao meio só de vez em quando quando comam bem.",
            faq=[("Pavão pode comer uva?", "Sim, algumas. As uvas não estão nas listas de perigo para aves que verificámos. São sobretudo açúcar e água, por isso dê-as de vez em quando depois da ração completa."),
                 ("Uva faz mal ao pavão?", "As fontes sobre alimentação de aves que verificámos não citam as uvas como tóxicas para pavões. O aviso sobre os rins diz respeito aos cães."),
                 ("Pavão pode comer uvas passas?", "Algumas, mas as passas têm o açúcar mais concentrado do que as uvas, por isso dê menos."),
                 ("Pavão pode comer as sementes da uva?", "Uma ou duas sementes não nos preocupariam, mas corte as uvas ao meio para as aves jovens para evitar engasgamentos.")]),
        "cheese": dict(
            slug="pavao-pode-comer-queijo", both="cheese",
            title="Pavão pode comer queijo? Só um pouco: sal e gordura",
            h1="Pavão pode comer queijo? Só um pouco: o sal e a gordura são o problema",
            desc="Pavão pode comer queijo? Só um pouco. Uma migalha de queijo simples não é veneno, mas o queijo é salgado e gorduroso. Quantidade, queijos a evitar e melhores petiscos.",
            kw="pavão pode comer queijo, pavao pode comer queijo, pavão come queijo, queijo para pavão, queijo faz mal ao pavão, pavão pode comer laticínios",
            lede="O queijo aparece nas sobras de cozinha, e quem cria aves pergunta se um pavão pode provar um pouco. A resposta é cautelosa: uma migalha de vez em quando, não mais.",
            short=("Só um pouco. Um pedacinho de queijo simples não é venenoso para um pavão, mas é salgado e gorduroso, e as aves digerem mal os laticínios. "
                   "Ofereça uma ou duas migalhas de vez em quando, e nunca queijo processado, fumado ou com sabores."),
            how=("Para um grupo de pavões adultos, uma pequena migalha de queijo simples, de vez em quando, é o limite. É melhor deixá-lo de fora na maioria das semanas. "
                 "O queijo conta dentro do limite de petiscos de cerca de 10 %."),
            prep=["Escolha queijo simples e suave. Evite queijo azul, fumado, com sabores ou em fatias processadas.",
                  "Esfarele em pedaços pequenos.",
                  "Sirva num prato limpo e retire o que sobrar."],
            risks=("O sal é o risco principal: o Merck Veterinary Manual descreve a intoxicação por sódio em aves, e muitos queijos são salgados. A gordura amolece as fezes. O queijo com bolor é bolor, diga o que disser a casca. "
                   "Pizza, salgadinhos de queijo e cheesecake juntam sal, gordura e açúcar, por isso não são comida para aves."),
            young="Os filhotes de pavão não devem receber queijo. Precisam de uma ração inicial completa, e as sobras salgadas e gordurosas vão contra isso.",
            faq=[("Pavão pode comer queijo?", "Só um pouco. Uma migalha de queijo simples de vez em quando não é venenosa, mas o queijo é salgado e gorduroso, por isso é no máximo um petisco raro."),
                 ("Queijo faz mal ao pavão?", "Não em uma ou duas migalhas. Torna-se um problema se for dado muitas vezes ou em pedaços grandes, por causa do sal e da gordura."),
                 ("Pavão pode comer requeijão?", "Um pouco de requeijão simples e com pouco sal é parecido com o queijo simples. Evite as versões com sabores ou açucaradas."),
                 ("Que petiscos são melhores para pavões?", "Verduras e legumes picados, grãos inteiros e insetos encaixam melhor na dieta dos pavões descrita pelos guias de extensão do que os laticínios.")]),
        "apples": dict(
            slug="pavao-pode-comer-maca", both="apples",
            title="Pavão pode comer maçã? Sim, sem sementes nem caroço",
            h1="Pavão pode comer maçã? Sim, sem sementes nem caroço",
            desc="Pavão pode comer maçã? Sim. A polpa e a casca servem como petisco, mas tire o caroço e as sementes. Quantidade, preparação e maçãs caídas.",
            kw="pavão pode comer maçã, pavao pode comer maca, pavão come maçã, maçã para pavão, pavão pode comer sementes de maçã",
            lede="As maçãs são um petisco fácil, e os pavões muitas vezes encontram sozinhos as maçãs caídas. Aqui está como dar maçã a um pavão em segurança.",
            short=("Sim. A polpa e a casca da maçã servem para pavões como petisco. Tire o caroço e as sementes, porque as sementes de maçã contêm um composto que liberta cianeto. "
                   "Corte a fruta em pedaços e dê só um pouco."),
            how=("Algumas fatias ou pedaços pequenos para cada pavão adulto chegam, como petisco ocasional depois da ração completa. "
                 "A fruta conta dentro do limite de petiscos de cerca de 10 %, e as maçãs são doces, por isso mantenha porções pequenas."),
            prep=["Lave a maçã.",
                  "Corte-a e tire o caroço e as sementes.",
                  "Deixe a casca.",
                  "Retire as maçãs caídas que estejam castanhas, com vespas ou com bolor."],
            risks=("As sementes de maçã contêm amigdalina, que liberta cianeto quando são esmagadas. Algumas sementes não são uma emergência para uma ave grande, mas tirar o caroço é um seguro simples. "
                   "As maçãs caídas estragadas e fermentadas são um problema prático maior: as toxinas do bolor adoecem as aves. O puré de maçã açucarado e a tarte de maçã não são comida para aves."),
            young="Para os filhotes de pavão, ofereça um pedacinho de polpa macia sem sementes só de vez em quando, quando comam bem a sua ração inicial.",
            faq=[("Pavão pode comer maçã?", "Sim. A polpa e a casca servem como petisco. Tire o caroço e as sementes e dê só um pouco."),
                 ("Pavão pode comer sementes de maçã?", "Melhor não. As sementes de maçã contêm um composto que liberta cianeto, por isso tire o caroço."),
                 ("Pavão pode comer o caroço da maçã?", "O caroço contém as sementes, por isso tire-o. A polpa e a casca servem."),
                 ("Pavão pode comer maçãs caídas?", "As maçãs caídas frescas, com moderação, servem. Recolha a fruta podre, fermentada ou coberta de vespas.")]),
    },
}

FOODS = ["bread", "grapes", "cheese", "apples"]


def path_of(lang, food):
    return DIR[lang] + L[lang]["foods"][food]["slug"] + "/"


def og_slug(food):
    return "can-peacocks-eat-" + food


def body(lang, food):
    d = L[lang]
    f = d["foods"][food]
    h = d["h"]
    photo, alts = PHOTO[food]
    parts = [f"<h2>{esc(h[0])}</h2>", f'<p class="answer">{esc(f["short"])}</p>',
             figure(f"/assets/img/guides/{photo}.jpg", alts[lang], CREDIT[lang]),
             f"<h2>{esc(h[1])}</h2>", f"<p>{esc(d['diet'])}</p>",
             f"<h2>{esc(h[2])}</h2>", f"<p>{esc(f['how'])}</p>",
             f"<h2>{esc(h[3])}</h2>", "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in f["prep"]) + "</ul>",
             f"<h2>{esc(h[4])}</h2>", f"<p>{esc(f['risks'])}</p>"]
    if f.get("dog"):
        parts.append(f"<p>{esc(f['dog'])}</p>")
    parts += [f"<h2>{esc(h[5])}</h2>", f'<p>{esc(f["young"])} <a href="{PEACHICK[lang][0]}">{esc(PEACHICK[lang][1])}</a></p>',
              f"<h2>{esc(h[6])}</h2>", f'<p class="fine">{esc(d["research"])}</p>']
    return "\n".join(parts)


def related(lang, food):
    items = []
    for other in FOODS:
        if other != food:
            items.append((path_of(lang, other), L[lang]["foods"][other]["h1"].split("?")[0] + "?" if "?" in L[lang]["foods"][other]["h1"] else L[lang]["foods"][other]["h1"]))
    fname = {"bread": {"en": "bread", "de": "Brot", "fr": "du pain", "es": "pan", "pt": "pão"},
             "grapes": {"en": "grapes", "de": "Trauben", "fr": "du raisin", "es": "uvas", "pt": "uvas"},
             "cheese": {"en": "cheese", "de": "Käse", "fr": "du fromage", "es": "queso", "pt": "queijo"},
             "apples": {"en": "apples", "de": "Äpfel", "fr": "des pommes", "es": "manzanas", "pt": "maçãs"}}[food][lang]
    items.append((FOODPAGE[food][lang], BOTH_LABEL[lang].format(f=fname)))
    items.append(HUB[lang])
    items.append(PEACHICK[lang])
    return items


def page_for(food):
    page = {"date": DATE, "langs": LANGS, "og_slug": og_slug(food)}
    srcs = [SOURCES["kstate"], SOURCES["neb"], SOURCES["purina"], SOURCES["salt" if food in ("bread", "cheese") else "myco"]]
    for lang in LANGS:
        f = L[lang]["foods"][food]
        p = path_of(lang, food)
        page[lang] = dict(path=p, title=f["title"], h1=f["h1"], lede=f["lede"], desc=f["desc"], kw=f["kw"],
                          crumbs=[(HOME[lang], "/"), (HUB[lang][1], HUB[lang][0]), (f["h1"].split("?")[0] + "?", "")],
                          faq=f["faq"], sources=srcs, related=related(lang, food), body=body(lang, food))
    return page


def make_og(food):
    og = ROOT / "assets" / "og" / f"{og_slug(food)}.jpg"
    pin = ROOT / "assets" / "pin" / f"{og_slug(food)}.jpg"
    if og.exists() and pin.exists():
        return
    eyebrow, titles = OG[food]
    social.og_image(og_slug(food), eyebrow, titles["en"], "Peafowl feeding guide", [("pava-peahen", 0.5)])
    social.pin_image(og_slug(food), eyebrow, titles["en"], "Peafowl feeding guide", [("pava-peahen", 0.5)])


def sitemap_block(pages):
    out = [MS + "\n"]
    for page in pages:
        for lang in LANGS:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{page[l]["path"]}"/>' for l in LANGS)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{page["en"]["path"]}"/>'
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


def insert_li(path_file, items, anchor_href=None):
    p = ROOT / path_file
    t = p.read_text(encoding="utf-8")
    add = ""
    for href, title in items:
        if href in t:
            continue
        add += f'\n<li><a href="{href}">{esc(title)}</a></li>'
    if not add:
        return
    m = re.search(r"(<!-- related:start -->.*?<ul>)(.*?)(</ul>)", t, flags=re.S)
    if m:
        t = t[:m.end(2)] + add + t[m.end(2):]
    else:
        # hub "more" list
        i = t.find(f'<li><a href="{anchor_href}">') if anchor_href else -1
        if i < 0:
            print("no insert point", path_file)
            return
        t = t[:i] + add.lstrip("\n") + "\n" + t[i:]
    p.write_text(t, encoding="utf-8")
    print("linked from", path_file)


def link_existing(pages):
    for food in FOODS:
        for lang in LANGS:
            # the combined chicken+peacock food page
            fp = FOODPAGE[food][lang].strip("/") + "/index.html"
            insert_li(fp, [(path_of(lang, food), L[lang]["foods"][food]["h1"].split(":")[0])])
    for lang in LANGS:
        items = [(path_of(lang, f), L[lang]["foods"][f]["h1"].split(":")[0]) for f in FOODS]
        insert_li(PEACHICK[lang][0].strip("/") + "/index.html", items)
        insert_li(HUB[lang][0].strip("/") + "/index.html", items, anchor_href="/feeding/")


CARDS = [("30", "bread"), ("31", "grapes"), ("32", "cheese"), ("33", "apples")]


def update_hub():
    p = ROOT / "guides" / "index.html"
    t = p.read_text(encoding="utf-8")
    if "can-peacocks-eat-bread/" in t:
        return
    blurb = {"bread": "Only a little, plain and dry. Why it is filler, and what peafowl should eat instead.",
             "grapes": "A few as a treat. Why the dog warning is different, and how to serve them.",
             "cheese": "Only a little: salt and fat are the problem.",
             "apples": "Yes, without the seeds and core."}
    cards = "".join(f'<a class="q-item" href="{path_of("en", f)}"><span class="q-num">{n}</span><span><h3>{esc(OG[f][1]["en"])}</h3><p>{esc(blurb[f])}</p></span></a>' for n, f in CARDS)
    t2 = t.replace("</div>\n<section class=\"faq\">", cards + "</div>\n<section class=\"faq\">", 1)
    if t2 == t:
        raise SystemExit("hub insert point not found")
    p.write_text(t2, encoding="utf-8")


def main():
    pages = [page_for(f) for f in FOODS]
    for food, page in zip(FOODS, pages):
        make_og(food)
        for lang in LANGS:
            dest = write_page(page, lang)
            print("wrote", dest.relative_to(ROOT))
    update_sitemap(pages)
    update_hub()
    link_existing(pages)


if __name__ == "__main__":
    main()
