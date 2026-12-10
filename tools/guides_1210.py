#!/usr/bin/env python3
"""Bird guides published 10 Dec 2026, chosen from Search Console and Google autocomplete:
  1. What do baby peacocks eat? (peachick feeding), en/de/fr/es/pt
  2. Orpington chicken colors, en
Run: python3 tools/guides_1210.py   (writes pages, og/pin images, sitemap block, guides hub cards, related links)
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
MS, ME = "  <!-- guides-1210:start -->", "  <!-- guides-1210:end -->"

YARD = {
    "en": "Photo: Anna, Pava, Hen & Rooster yard, Cyprus.",
    "de": "Foto: Anna, Hof von Pava, Hen & Rooster, Zypern.",
    "fr": "Photo : Anna, cour de Pava, Hen & Rooster, Chypre.",
    "es": "Foto: Anna, patio de Pava, Hen & Rooster, Chipre.",
    "pt": "Foto: Anna, quintal de Pava, Hen & Rooster, Chipre.",
}

SRC_KSTATE = ("Pigeons, peafowl, guineas FAQ (Kansas State University Extension)",
              "https://www.asi.k-state.edu/extension/poultry/frequently-asked-questions/pigeons-peafowl-guineas.html")
SRC_NEB = ("G88-879 Peafowl (University of Nebraska-Lincoln Extension)", "https://digitalcommons.unl.edu/extensionhist/1293/")
SRC_UCD = ("Raising game birds, ANR Publication 8155 (UC Cooperative Extension, UC Davis)", "https://ucanr.edu/sites/default/files/2018-07/286690.pdf")
SRC_PURINA = ("What can chickens eat? Treats to feed and avoid (Purina Animal Nutrition)",
              "https://www.purinamills.com/chicken-feed/education/detail/what-to-feed-chickens-chicken-treats-to-feed-and-avoid")

# ---------------------------------------------------------------- 1. peachick feeding
PEACH = {
    "en": dict(
        path="/peafowl/what-do-baby-peacocks-eat/",
        title="What Do Baby Peacocks Eat? Peachick Feeding From Day 1",
        h1="What do baby peacocks eat? Peachick feeding from day one",
        desc="What do baby peacocks eat? Water first, then a game-bird or turkey starter with 24–28% protein. Feeding by age, grit, treats, and what adults eat.",
        kw="what do baby peacocks eat, what do baby peafowl eat, peachick feed, peachick starter feed, what to feed peachicks, baby peacock food, what do peacocks eat, peafowl diet, peafowl feed protein, can peachicks eat chicken starter",
        lede="Baby peacocks, called peachicks, need clean water first and then a game-bird or turkey starter feed. Here is what to give from the first day to adulthood, and what to leave out.",
        crumbs=[("Home", "/"), ("Guides", "/guides/"), ("What do baby peacocks eat?", "")],
        alt="Pava, a young peachick a few weeks old, in the Cyprus yard",
        h=["Short answer", "The first three days: water, then feed on paper", "Weeks 1 to 6: starter feed only", "Feeding by age", "Grit and oyster shell",
           "What adult peafowl eat", "Peafowl and chickens together: blackhead", "Foods to keep away", "About these sources"],
        short=("A newly hatched peachick needs water first and then a game-bird or turkey starter feed with about 28% protein. Kansas State University Extension recommends turkey or game-bird feed for peafowl, "
               "and the University of Nebraska peafowl guide describes a 28% protein turkey starter for young peafowl and a grower of about 14% protein for adults. Grains, greens and insects come later, as extras."),
        p1=("The UC Davis game-bird guide says most early losses happen because chicks fail to find feed or water, and that most healthy chicks that die in the first week do so because they never learn to drink. "
            "Dip each chick's beak into the water when you place it in the brooder. Use a small drinker the chick cannot fall into, or put clean pebbles in the dish so that it cannot drown or soak its down and chill. "
            "For the first three to five days, put some starter on paper or in an egg flat so the chicks find it."),
        p2=("Use a game-bird or turkey starter with about 24–28% protein. The UC Davis guide gives this range for the first six weeks (its tables are for pheasants, chukar and quail), and the Nebraska peafowl guide uses 28%. "
            "Do not give a laying ration to chicks: it is high in calcium, which the UC Davis guide says can harm growing chicks. "
            "If you can only get chick starter made for chickens, Kansas State says it will not harm peafowl but gives poorer results because it has less protein. "
            "Read the label: some starters contain a coccidiostat to prevent coccidiosis, so do not add a second medicine without asking a vet."),
        table_h=["Age", "Main feed", "Extras"],
        table=[("Day 1–3", "Clean water first. Starter on paper or an egg flat.", "None. No whole grain on the first days."),
               ("Weeks 1–6", "Game-bird or turkey starter, 24–28% protein.", "None needed. Keep the water clean."),
               ("From about 4 weeks", "The same starter.", "A little whole grain, only with grit offered separately."),
               ("Weeks 7–14", "Game-bird or turkey grower, about 20% protein (UC Davis figure for game birds).", "A few chopped greens and insects as treats."),
               ("Adults", "Turkey or game-bird grower, about 14% protein (Nebraska).", "Grains, chopped greens, vegetables, insects. Grain alone is not enough.")],
        p3=("Once the birds eat whole grain or anything beyond a complete crumble, offer insoluble grit in a separate container from the feed. The UC Davis guide says to keep grit and mash apart, and the Nebraska guide says grit, "
            "oyster shell and clean water should always be available."),
        p4=("Adult peafowl do well on a turkey or game-bird grower with about 14% protein, plus whole grains, chopped greens and vegetables, and insects. The Nebraska guide notes that grains alone are not enough. "
            "Keep treats to about 10% of the diet, the same 90/10 rule feed companies give for chickens. Our <a href=\"/what-can-peacocks-and-chickens-eat/\">food list</a> gives a yes or no for more than 70 foods."),
        p5=("The Nebraska guide warns that peafowl are very susceptible to blackhead disease, especially where chickens share the same place, and recommends a preventive in the water when turkey feed is used. "
            "Talk to a vet before you mix flocks or add any medicine."),
        p6=("Avocado, chocolate, onion and garlic, raw or dried beans, moldy food and very salty food are the main ones. See <a href=\"/guides/foods-toxic-to-birds/\">foods toxic to birds</a>. "
            "Bread and other table scraps fill chicks up with little protein, so we skip them."),
        p7=("Peafowl are rarely named in extension tables. Where a number comes from a game-bird table (pheasant, chukar, quail), we say so, and where it comes from the peafowl guide we say that too. Ask your vet or feed supplier before you change a feeding plan."),
        faq=[("What do baby peacocks eat first?", "Clean water first, with the beak dipped in it, and then a game-bird or turkey starter feed with about 24–28% protein."),
             ("Can peachicks eat chicken starter?", "Kansas State University Extension says chicken feed will not harm peafowl but gives poorer results than turkey or game-bird feed because it has less protein."),
             ("When can peachicks eat whole grain?", "The UC Davis game-bird guide says whole grain can be part of the diet from about 4 weeks of age, if grit is available. Not on the first days."),
             ("Do peachicks need grit?", "Yes, once they eat whole grain or anything other than a complete crumble. Offer insoluble grit in a separate container."),
             ("What do adult peacocks eat?", "A turkey or game-bird grower with about 14% protein, plus whole grains, chopped greens and vegetables, and insects, with grit, oyster shell and water always available.")],
        sources=[SRC_KSTATE, SRC_NEB, SRC_UCD, SRC_PURINA],
        related=[("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?"),
                 ("/chickens/baby-chick-care-week-by-week/", "Baby chick care week by week"),
                 ("/guides/foods-toxic-to-birds/", "Foods toxic to birds"),
                 ("/feed-amount-calculator-by-species/", "Feed amount calculator by species"),
                 ("/peafowl/how-long-do-peacocks-live/", "How long do peacocks live?")],
    ),
    "de": dict(
        path="/de/pfauen/was-fressen-pfauenkueken/",
        title="Was fressen Pfauenküken? Futter von Tag 1 bis zum Pfau",
        h1="Was fressen Pfauenküken? Das richtige Futter von Tag eins an",
        desc="Was fressen Pfauenküken? Zuerst Wasser, dann Wildgeflügel- oder Putenstarter mit 24–28 % Eiweiß. Fütterung nach Alter, Grit, Leckerlis und Futter für erwachsene Pfauen.",
        kw="was fressen pfauenküken, was fressen pfauen, pfauenküken füttern, pfauen futter, pfauenküken starterfutter, pfauen fütterung, was dürfen pfauen fressen",
        lede="Pfauenküken brauchen zuerst sauberes Wasser und dann ein Starterfutter für Wildgeflügel oder Puten. Hier steht, was sie vom ersten Tag bis zum erwachsenen Pfau bekommen und was weggelassen wird.",
        crumbs=[("Startseite", "/"), ("Was dürfen Pfauen und Hühner fressen?", "/de/was-duerfen-pfauen-und-huehner-fressen/"), ("Was fressen Pfauenküken?", "")],
        alt="Pava, ein junges Pfauenküken im Alter von wenigen Wochen, auf dem Hof in Zypern",
        h=["Kurz gesagt", "Die ersten drei Tage: Wasser, dann Futter auf Papier", "Woche 1 bis 6: nur Starterfutter", "Fütterung nach Alter", "Grit und Austernschalen",
           "Was erwachsene Pfauen fressen", "Pfauen und Hühner zusammen: Schwarzkopfkrankheit", "Was nicht ins Futter gehört", "Zu den Quellen"],
        short=("Ein frisch geschlüpftes Pfauenküken braucht zuerst Wasser und dann ein Starterfutter für Wildgeflügel oder Puten mit etwa 28 % Eiweiß. Die Kansas State University Extension empfiehlt für Pfauen Puten- oder Wildgeflügelfutter, "
               "und der Pfauenratgeber der University of Nebraska nennt einen Putenstarter mit 28 % Eiweiß für junge Pfauen und ein Aufzuchtfutter mit etwa 14 % Eiweiß für erwachsene. Körner, Grünzeug und Insekten kommen später als Extras."),
        p1=("Der Ratgeber der UC Davis zu Wildgeflügel sagt, dass die meisten frühen Verluste entstehen, weil die Küken kein Futter oder Wasser finden, und dass die meisten gesunden Küken, die in der ersten Woche sterben, nie lernen zu trinken. "
            "Tauchen Sie den Schnabel jedes Kükens ins Wasser, wenn Sie es in den Aufzuchtbereich setzen. Nehmen Sie eine kleine Tränke, in die das Küken nicht fallen kann, oder legen Sie saubere Kieselsteine in die Schale, damit es nicht ertrinkt oder sein Daunenkleid nass wird und es auskühlt. "
            "Streuen Sie in den ersten drei bis fünf Tagen etwas Starterfutter auf Papier oder in einen Eierkarton, damit die Küken es finden."),
        p2=("Nehmen Sie ein Starterfutter für Wildgeflügel oder Puten mit etwa 24–28 % Eiweiß. Der UC-Davis-Ratgeber nennt diese Spanne für die ersten sechs Wochen (seine Tabellen gelten für Fasane, Chukar-Hühner und Wachteln), und der Nebraska-Ratgeber zu Pfauen nennt 28 %. "
            "Geben Sie Küken kein Legehennenfutter: Es enthält viel Kalzium, das nach dem UC-Davis-Ratgeber wachsenden Küken schaden kann. "
            "Wenn Sie nur Kükenstarter für Hühner bekommen, schadet er Pfauen laut Kansas State nicht, liefert aber schlechtere Ergebnisse, weil er weniger Eiweiß enthält. "
            "Lesen Sie das Etikett: Manche Starterfutter enthalten ein Kokzidiostatikum gegen Kokzidiose, geben Sie daher nicht ohne Rücksprache mit dem Tierarzt ein zweites Medikament dazu."),
        table_h=["Alter", "Hauptfutter", "Extras"],
        table=[("Tag 1–3", "Zuerst sauberes Wasser. Starterfutter auf Papier oder im Eierkarton.", "Keine. Am Anfang keine ganzen Körner."),
               ("Woche 1–6", "Starterfutter für Wildgeflügel oder Puten, 24–28 % Eiweiß.", "Nicht nötig. Wasser sauber halten."),
               ("Ab etwa 4 Wochen", "Dasselbe Starterfutter.", "Etwas ganze Körner, nur wenn Grit getrennt angeboten wird."),
               ("Woche 7–14", "Aufzuchtfutter für Wildgeflügel oder Puten, etwa 20 % Eiweiß (Wert der UC Davis für Wildgeflügel).", "Etwas gehacktes Grün und Insekten als Leckerli."),
               ("Erwachsene", "Puten- oder Wildgeflügel-Aufzuchtfutter, etwa 14 % Eiweiß (Nebraska).", "Körner, gehacktes Grün, Gemüse, Insekten. Körner allein genügen nicht.")],
        p3=("Sobald die Vögel ganze Körner oder mehr als ein Alleinfutter-Krümelfutter fressen, bieten Sie säureunlöslichen Grit in einem eigenen Behälter getrennt vom Futter an. Der UC-Davis-Ratgeber rät, Grit und Futter getrennt zu halten, "
            "und der Nebraska-Ratgeber sagt, dass Grit, Austernschalen und sauberes Wasser immer zur Verfügung stehen sollen."),
        p4=("Erwachsene Pfauen kommen mit einem Puten- oder Wildgeflügel-Aufzuchtfutter mit etwa 14 % Eiweiß gut zurecht, dazu ganze Körner, gehacktes Grün und Gemüse sowie Insekten. Der Nebraska-Ratgeber weist darauf hin, dass Körner allein nicht genügen. "
            "Halten Sie Leckerlis bei etwa 10 % der Ration, der 90/10-Regel, die Futterhersteller auch für Hühner nennen. Unsere <a href=\"/de/was-duerfen-pfauen-und-huehner-fressen/\">Futterliste</a> nennt für mehr als 70 Lebensmittel ein Ja oder Nein."),
        p5=("Der Nebraska-Ratgeber warnt, dass Pfauen sehr anfällig für die Schwarzkopfkrankheit sind, besonders dort, wo Hühner denselben Platz teilen, und empfiehlt bei Putenfutter ein Vorbeugemittel im Wasser. "
            "Sprechen Sie mit einem Tierarzt, bevor Sie Herden mischen oder ein Medikament geben."),
        p6=("Avocado, Schokolade, Zwiebeln und Knoblauch, rohe oder getrocknete Bohnen, verschimmeltes und stark gesalzenes Futter sind die wichtigsten. Siehe <a href=\"/guides/foods-toxic-to-birds/\">für Vögel giftige Lebensmittel</a> (auf Englisch). "
            "Brot und andere Tischreste machen Küken satt, liefern aber kaum Eiweiß, deshalb lassen wir sie weg."),
        p7=("Pfauen werden in Tabellen der Beratungsdienste (Extension) selten namentlich genannt. Wo eine Zahl aus einer Wildgeflügel-Tabelle (Fasan, Chukar, Wachtel) stammt, sagen wir das, und wo sie aus dem Pfauenratgeber stammt, ebenfalls. Fragen Sie Ihren Tierarzt oder Futterhändler, bevor Sie einen Fütterungsplan ändern."),
        faq=[("Was fressen Pfauenküken zuerst?", "Zuerst sauberes Wasser, in das der Schnabel getaucht wird, und dann ein Starterfutter für Wildgeflügel oder Puten mit etwa 24–28 % Eiweiß."),
             ("Dürfen Pfauenküken Hühnerstarter fressen?", "Die Kansas State University Extension sagt, dass Hühnerfutter Pfauen nicht schadet, aber schlechtere Ergebnisse liefert als Puten- oder Wildgeflügelfutter, weil es weniger Eiweiß enthält."),
             ("Ab wann dürfen Pfauenküken ganze Körner fressen?", "Nach dem UC-Davis-Ratgeber zu Wildgeflügel können ganze Körner ab etwa 4 Wochen Teil der Ration sein, wenn Grit zur Verfügung steht. Nicht in den ersten Tagen."),
             ("Brauchen Pfauenküken Grit?", "Ja, sobald sie ganze Körner oder mehr als ein Krümelfutter fressen. Bieten Sie säureunlöslichen Grit in einem eigenen Behälter an."),
             ("Was fressen erwachsene Pfauen?", "Ein Puten- oder Wildgeflügel-Aufzuchtfutter mit etwa 14 % Eiweiß, dazu ganze Körner, gehacktes Grün und Gemüse sowie Insekten, mit jederzeit verfügbarem Grit, Austernschalen und Wasser.")],
        sources=[SRC_KSTATE, SRC_NEB, SRC_UCD, SRC_PURINA],
        related=[("/de/was-duerfen-pfauen-und-huehner-fressen/", "Was dürfen Pfauen und Hühner fressen?"),
                 ("/de/duerfen-huehner-und-pfauen-petersilie-essen/", "Dürfen Hühner und Pfauen Petersilie essen?"),
                 ("/de/duerfen-huehner-und-pfauen-brot-essen/", "Dürfen Hühner und Pfauen Brot essen?"),
                 ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat? (English)"),
                 ("/guides/foods-toxic-to-birds/", "Für Vögel giftige Lebensmittel (auf Englisch)")],
    ),
    "fr": dict(
        path="/fr/paons/alimentation-des-paonneaux/",
        title="Alimentation des paonneaux : que donner dès le premier jour",
        h1="Alimentation des paonneaux : que donner dès le premier jour",
        desc="Que mange un paonneau ? D’abord de l’eau, puis un aliment démarrage gibier ou dinde à 24–28 % de protéines. Alimentation par âge, grit, friandises et adultes.",
        kw="alimentation paonneaux, que mange un paonneau, que mange un paon, alimentation bébé paon, nourriture paon, alimentation du paon, nourriture pour paon, aliment démarrage paonneau",
        lede="Les paonneaux ont besoin d’abord d’eau propre, puis d’un aliment démarrage pour gibier ou dindes. Voici ce qu’il faut leur donner du premier jour à l’âge adulte, et ce qu’il faut éviter.",
        crumbs=[("Accueil", "/"), ("Que peuvent manger paons et poules ?", "/fr/que-peuvent-manger-paons-et-poules/"), ("Alimentation des paonneaux", "")],
        alt="Pava, un jeune paonneau de quelques semaines, dans la cour à Chypre",
        h=["En bref", "Les trois premiers jours : de l’eau, puis de l’aliment sur du papier", "Semaines 1 à 6 : aliment démarrage uniquement", "Alimentation par âge", "Grit et coquilles d’huîtres",
           "Ce que mangent les paons adultes", "Paons et poules ensemble : la tête noire", "Aliments à éviter", "À propos des sources"],
        short=("Un paonneau qui vient d’éclore a besoin d’eau d’abord, puis d’un aliment démarrage pour gibier ou dindes à environ 28 % de protéines. La Kansas State University Extension recommande un aliment pour dindes ou gibier à plumes pour les paons, "
               "et le guide de l’Université du Nebraska sur les paons décrit un aliment démarrage dinde à 28 % de protéines pour les jeunes et un aliment croissance à environ 14 % pour les adultes. Les grains, verdures et insectes viennent plus tard, en complément."),
        p1=("Le guide de l’UC Davis sur le gibier à plumes explique que la plupart des pertes précoces viennent de poussins qui ne trouvent ni aliment ni eau, et que la plupart des poussins sains qui meurent la première semaine n’ont pas appris à boire. "
            "Trempez le bec de chaque poussin dans l’eau au moment de le placer dans l’éleveuse. Utilisez un petit abreuvoir dans lequel il ne peut pas tomber, ou mettez des galets propres dans la coupelle pour qu’il ne se noie pas et ne mouille pas son duvet, ce qui le refroidirait. "
            "Pendant les trois à cinq premiers jours, déposez un peu d’aliment démarrage sur du papier ou dans une boîte à œufs pour que les poussins le trouvent."),
        p2=("Utilisez un aliment démarrage pour gibier ou dindes à environ 24–28 % de protéines. Le guide de l’UC Davis donne cette fourchette pour les six premières semaines (ses tableaux concernent faisans, perdrix choukar et cailles), et le guide du Nebraska sur les paons retient 28 %. "
            "Ne donnez pas d’aliment pondeuse aux poussins : il est riche en calcium, ce qui, selon le guide de l’UC Davis, peut nuire aux poussins en croissance. "
            "Si vous ne trouvez que du démarrage poussins pour poules, Kansas State indique qu’il ne nuit pas aux paons mais donne de moins bons résultats car il contient moins de protéines. "
            "Lisez l’étiquette : certains aliments démarrage contiennent un coccidiostatique contre la coccidiose, n’ajoutez donc pas un second médicament sans l’avis d’un vétérinaire."),
        table_h=["Âge", "Aliment principal", "Compléments"],
        table=[("Jours 1–3", "D’abord de l’eau propre. Aliment démarrage sur du papier ou une boîte à œufs.", "Aucun. Pas de grains entiers les premiers jours."),
               ("Semaines 1–6", "Aliment démarrage gibier ou dinde, 24–28 % de protéines.", "Inutiles. Gardez l’eau propre."),
               ("À partir de 4 semaines environ", "Le même aliment démarrage.", "Un peu de grains entiers, seulement avec du grit proposé à part."),
               ("Semaines 7–14", "Aliment croissance gibier ou dinde, environ 20 % de protéines (chiffre de l’UC Davis pour le gibier).", "Quelques verdures hachées et des insectes en friandise."),
               ("Adultes", "Aliment croissance dinde ou gibier, environ 14 % de protéines (Nebraska).", "Grains, verdures hachées, légumes, insectes. Les grains seuls ne suffisent pas.")],
        p3=("Dès que les oiseaux mangent des grains entiers ou autre chose qu’un aliment complet en miettes, proposez du grit insoluble dans un récipient séparé de l’aliment. Le guide de l’UC Davis conseille de séparer le grit et l’aliment, "
            "et le guide du Nebraska indique que le grit, les coquilles d’huîtres et l’eau propre doivent toujours être disponibles."),
        p4=("Les paons adultes se portent bien avec un aliment croissance dinde ou gibier à environ 14 % de protéines, avec des grains entiers, des verdures et légumes hachés, et des insectes. Le guide du Nebraska précise que les grains seuls ne suffisent pas. "
            "Gardez les friandises à environ 10 % de la ration, la règle 90/10 que les fabricants donnent aussi pour les poules. Notre <a href=\"/fr/que-peuvent-manger-paons-et-poules/\">liste d’aliments</a> donne un oui ou un non pour plus de 70 aliments."),
        p5=("Le guide du Nebraska prévient que les paons sont très sensibles à la histomonose (tête noire), surtout là où des poules partagent le même endroit, et recommande un produit préventif dans l’eau quand on utilise de l’aliment dinde. "
            "Parlez-en à un vétérinaire avant de mélanger des troupeaux ou de donner un médicament."),
        p6=("Avocat, chocolat, oignon et ail, haricots crus ou secs, aliments moisis et très salés sont les principaux. Voir <a href=\"/guides/foods-toxic-to-birds/\">aliments toxiques pour les oiseaux</a> (en anglais). "
            "Le pain et les autres restes de table rassasient les poussins avec très peu de protéines, nous les évitons donc."),
        p7=("Les paons sont rarement cités par leur nom dans les tableaux des services de vulgarisation (extension). Quand un chiffre vient d’un tableau pour gibier (faisan, choukar, caille), nous le disons, et quand il vient du guide sur les paons, aussi. Demandez conseil à votre vétérinaire ou fournisseur avant de modifier un plan d’alimentation."),
        faq=[("Que mange un paonneau en premier ?", "De l’eau propre d’abord, en y trempant le bec, puis un aliment démarrage pour gibier ou dindes à environ 24–28 % de protéines."),
             ("Les paonneaux peuvent-ils manger du démarrage pour poussins de poule ?", "La Kansas State University Extension indique que l’aliment pour poules ne nuit pas aux paons mais donne de moins bons résultats que l’aliment dinde ou gibier, car il contient moins de protéines."),
             ("À partir de quand les paonneaux peuvent-ils manger des grains entiers ?", "Selon le guide de l’UC Davis sur le gibier, les grains entiers peuvent faire partie de la ration à partir de 4 semaines environ, si du grit est disponible. Pas les premiers jours."),
             ("Les paonneaux ont-ils besoin de grit ?", "Oui, dès qu’ils mangent des grains entiers ou autre chose qu’un aliment en miettes. Proposez du grit insoluble dans un récipient séparé."),
             ("Que mangent les paons adultes ?", "Un aliment croissance dinde ou gibier à environ 14 % de protéines, avec des grains entiers, des verdures et légumes hachés, et des insectes, et du grit, des coquilles d’huîtres et de l’eau toujours disponibles.")],
        sources=[SRC_KSTATE, SRC_NEB, SRC_UCD, SRC_PURINA],
        related=[("/fr/que-peuvent-manger-paons-et-poules/", "Que peuvent manger paons et poules ?"),
                 ("/fr/poules-et-paons-peuvent-ils-manger-persil/", "Les poules et les paons peuvent-ils manger du persil ?"),
                 ("/fr/poules-et-paons-peuvent-ils-manger-pain/", "Les poules et les paons peuvent-ils manger du pain ?"),
                 ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat? (English)"),
                 ("/guides/foods-toxic-to-birds/", "Aliments toxiques pour les oiseaux (en anglais)")],
    ),
    "es": dict(
        path="/es/pavos-reales/que-comen-los-pavos-reales-bebes/",
        title="¿Qué comen los pavos reales bebés? Alimentación desde el día 1",
        h1="¿Qué comen los pavos reales bebés? Alimentación desde el primer día",
        desc="¿Qué comen los pavos reales bebés? Primero agua y luego pienso iniciador para aves de caza o pavos con 24–28 % de proteína. Alimentación por edad, grit y adultos.",
        kw="que comen los pavos reales bebes, que comen los pavos reales, alimentacion de pavos reales, que comen las crias de pavo real, pienso para pavos reales, que come un pavo real recién nacido",
        lede="Las crías de pavo real necesitan primero agua limpia y luego un pienso iniciador para aves de caza o pavos. Aquí está lo que darles desde el primer día hasta la edad adulta y lo que evitar.",
        crumbs=[("Inicio", "/"), ("¿Qué pueden comer pavos reales y gallinas?", "/es/que-pueden-comer-pavos-reales-y-gallinas/"), ("¿Qué comen los pavos reales bebés?", "")],
        alt="Pava, una cría de pavo real de pocas semanas, en el patio de Chipre",
        h=["Respuesta corta", "Los tres primeros días: agua y pienso sobre papel", "Semanas 1 a 6: solo pienso iniciador", "Alimentación por edad", "Grit y concha de ostra",
           "Qué comen los pavos reales adultos", "Pavos reales y gallinas juntos: cabeza negra", "Alimentos que hay que evitar", "Sobre las fuentes"],
        short=("Una cría de pavo real recién nacida necesita primero agua y luego un pienso iniciador para aves de caza o pavos con cerca de un 28 % de proteína. La Kansas State University Extension recomienda pienso de pavo o de aves de caza para los pavos reales, "
               "y la guía de la Universidad de Nebraska sobre pavos reales describe un iniciador de pavo con 28 % de proteína para los jóvenes y un pienso de crecimiento de cerca de 14 % para los adultos. Los granos, las verduras y los insectos llegan después, como extras."),
        p1=("La guía de la UC Davis sobre aves de caza dice que la mayoría de las pérdidas tempranas ocurren porque los polluelos no encuentran comida o agua, y que la mayoría de los polluelos sanos que mueren en la primera semana es porque no aprenden a beber. "
            "Moje el pico de cada polluelo en el agua al colocarlo en la criadora. Use un bebedero pequeño en el que no pueda caerse, o ponga guijarros limpios en el plato para que no se ahogue ni moje su plumón y se enfríe. "
            "Durante los tres a cinco primeros días, ponga un poco de pienso iniciador sobre papel o en una hucha de huevos para que los polluelos lo encuentren."),
        p2=("Use un pienso iniciador para aves de caza o pavos con cerca de 24–28 % de proteína. La guía de la UC Davis da este rango para las seis primeras semanas (sus tablas son de faisanes, perdices chukar y codornices), y la guía de Nebraska sobre pavos reales usa 28 %. "
            "No dé pienso de puesta a las crías: es rico en calcio, que según la guía de la UC Davis puede dañar a los polluelos en crecimiento. "
            "Si solo consigue iniciador para pollitos de gallina, Kansas State indica que no daña a los pavos reales pero da peores resultados porque tiene menos proteína. "
            "Lea la etiqueta: algunos iniciadores llevan un coccidiostato contra la coccidiosis, así que no añada otro medicamento sin consultar a un veterinario."),
        table_h=["Edad", "Alimento principal", "Extras"],
        table=[("Días 1–3", "Primero agua limpia. Pienso iniciador sobre papel o en una hucha de huevos.", "Ninguno. Sin granos enteros los primeros días."),
               ("Semanas 1–6", "Iniciador para aves de caza o pavos, 24–28 % de proteína.", "No hacen falta. Mantenga el agua limpia."),
               ("A partir de las 4 semanas", "El mismo iniciador.", "Un poco de grano entero, solo si se ofrece grit aparte."),
               ("Semanas 7–14", "Pienso de crecimiento para aves de caza o pavos, cerca de 20 % de proteína (cifra de la UC Davis para aves de caza).", "Unas verduras picadas e insectos como premio."),
               ("Adultos", "Pienso de crecimiento de pavo o de aves de caza, cerca de 14 % de proteína (Nebraska).", "Granos, verduras picadas, hortalizas, insectos. Los granos solos no bastan.")],
        p3=("En cuanto las aves coman grano entero o algo más que un pienso completo en migas, ofrezca grit insoluble en un recipiente aparte del pienso. La guía de la UC Davis aconseja mantener el grit y el pienso separados, "
            "y la guía de Nebraska dice que el grit, la concha de ostra y el agua limpia deben estar siempre disponibles."),
        p4=("Los pavos reales adultos se desenvuelven bien con un pienso de crecimiento de pavo o de aves de caza con cerca de 14 % de proteína, más granos enteros, verduras y hortalizas picadas, e insectos. La guía de Nebraska señala que los granos solos no bastan. "
            "Mantenga los premios en torno al 10 % de la ración, la regla 90/10 que dan los fabricantes también para gallinas. Nuestra <a href=\"/es/que-pueden-comer-pavos-reales-y-gallinas/\">lista de alimentos</a> da un sí o un no para más de 70 alimentos."),
        p5=("La guía de Nebraska advierte de que los pavos reales son muy sensibles a la histomonosis (cabeza negra), sobre todo donde comparten espacio con gallinas, y recomienda un preventivo en el agua cuando se usa pienso de pavo. "
            "Hable con un veterinario antes de mezclar bandadas o dar cualquier medicamento."),
        p6=("Aguacate, chocolate, cebolla y ajo, legumbres crudas o secas, comida con moho y comida muy salada son los principales. Vea <a href=\"/guides/foods-toxic-to-birds/\">alimentos tóxicos para las aves</a> (en inglés). "
            "El pan y otras sobras de mesa llenan a las crías con muy poca proteína, así que los evitamos."),
        p7=("Los pavos reales rara vez se nombran en las tablas de los servicios de extensión. Cuando una cifra viene de una tabla de aves de caza (faisán, chukar, codorniz) lo decimos, y cuando viene de la guía de pavos reales también. Consulte a su veterinario o proveedor antes de cambiar un plan de alimentación."),
        faq=[("¿Qué comen primero los pavos reales bebés?", "Agua limpia primero, mojando el pico, y luego un pienso iniciador para aves de caza o pavos con cerca de 24–28 % de proteína."),
             ("¿Pueden las crías de pavo real comer iniciador de pollitos?", "La Kansas State University Extension indica que el pienso de gallina no daña a los pavos reales pero da peores resultados que el de pavo o aves de caza porque tiene menos proteína."),
             ("¿Cuándo pueden las crías comer grano entero?", "Según la guía de la UC Davis sobre aves de caza, el grano entero puede formar parte de la dieta desde las 4 semanas, si hay grit disponible. No en los primeros días."),
             ("¿Necesitan grit las crías de pavo real?", "Sí, en cuanto coman grano entero o algo más que un pienso en migas. Ofrezca grit insoluble en un recipiente aparte."),
             ("¿Qué comen los pavos reales adultos?", "Un pienso de crecimiento de pavo o de aves de caza con cerca de 14 % de proteína, más granos enteros, verduras y hortalizas picadas e insectos, con grit, concha de ostra y agua siempre disponibles.")],
        sources=[SRC_KSTATE, SRC_NEB, SRC_UCD, SRC_PURINA],
        related=[("/es/que-pueden-comer-pavos-reales-y-gallinas/", "¿Qué pueden comer pavos reales y gallinas?"),
                 ("/es/pueden-gallinas-y-pavos-reales-comer-perejil/", "¿Pueden las gallinas y los pavos reales comer perejil?"),
                 ("/es/pueden-gallinas-y-pavos-reales-comer-pan/", "¿Pueden las gallinas y los pavos reales comer pan?"),
                 ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat? (English)"),
                 ("/guides/foods-toxic-to-birds/", "Alimentos tóxicos para las aves (en inglés)")],
    ),
    "pt": dict(
        path="/pt/pavoes/o-que-o-filhote-de-pavao-come/",
        title="O que o filhote de pavão come? Alimentação desde o primeiro dia",
        h1="O que o filhote de pavão come? Alimentação desde o primeiro dia",
        desc="O que o filhote de pavão come? Primeiro água, depois ração inicial para aves de caça ou perus com 24–28 % de proteína. Alimentação por idade, grit e adultos.",
        kw="o que o filhote de pavão come, o que o pavão come, alimentação de pavão, ração para filhote de pavão, o que dar ao pavão, o que pavão come na natureza",
        lede="Os filhotes de pavão precisam primeiro de água limpa e depois de uma ração inicial para aves de caça ou perus. Aqui está o que dar do primeiro dia à idade adulta e o que evitar.",
        crumbs=[("Início", "/"), ("O que pavões e galinhas podem comer?", "/pt/o-que-pavoes-e-galinhas-podem-comer/"), ("O que o filhote de pavão come?", "")],
        alt="Pava, um filhote de pavão com poucas semanas, no quintal em Chipre",
        h=["Resposta curta", "Os três primeiros dias: água e ração sobre papel", "Semanas 1 a 6: só ração inicial", "Alimentação por idade", "Grit e casca de ostra",
           "O que os pavões adultos comem", "Pavões e galinhas juntos: cabeça preta", "Alimentos a evitar", "Sobre as fontes"],
        short=("Um filhote de pavão recém-nascido precisa primeiro de água e depois de uma ração inicial para aves de caça ou perus com cerca de 28 % de proteína. A Kansas State University Extension recomenda ração de peru ou de aves de caça para pavões, "
               "e o guia da Universidade de Nebraska sobre pavões descreve uma inicial de peru com 28 % de proteína para os jovens e uma ração de crescimento com cerca de 14 % para os adultos. Grãos, verduras e insetos vêm depois, como extras."),
        p1=("O guia da UC Davis sobre aves de caça diz que a maior parte das perdas precoces acontece porque os pintainhos não encontram comida ou água, e que a maioria dos pintainhos saudáveis que morrem na primeira semana é porque não aprenderam a beber. "
            "Molhe o bico de cada pintainho na água ao colocá-lo na criadeira. Use um bebedouro pequeno onde ele não possa cair, ou ponha seixos limpos no prato para que não se afogue nem molhe a penugem e arrefeça. "
            "Nos três a cinco primeiros dias, deixe um pouco de ração inicial sobre papel ou numa caixa de ovos para os pintainhos a encontrarem."),
        p2=("Use uma ração inicial para aves de caça ou perus com cerca de 24–28 % de proteína. O guia da UC Davis dá esta faixa para as seis primeiras semanas (as tabelas são de faisões, perdizes chukar e codornas), e o guia de Nebraska sobre pavões usa 28 %. "
            "Não dê ração de postura aos filhotes: é rica em cálcio, que segundo o guia da UC Davis pode prejudicar pintainhos em crescimento. "
            "Se só encontrar ração inicial de pintos de galinha, a Kansas State diz que não prejudica os pavões mas dá piores resultados porque tem menos proteína. "
            "Leia o rótulo: algumas rações iniciais têm um coccidiostático contra a coccidiose, por isso não junte outro medicamento sem falar com um veterinário."),
        table_h=["Idade", "Alimento principal", "Extras"],
        table=[("Dias 1–3", "Primeiro água limpa. Ração inicial sobre papel ou numa caixa de ovos.", "Nenhum. Sem grãos inteiros nos primeiros dias."),
               ("Semanas 1–6", "Ração inicial para aves de caça ou perus, 24–28 % de proteína.", "Desnecessários. Mantenha a água limpa."),
               ("A partir das 4 semanas", "A mesma ração inicial.", "Um pouco de grão inteiro, só com grit oferecido à parte."),
               ("Semanas 7–14", "Ração de crescimento para aves de caça ou perus, cerca de 20 % de proteína (valor da UC Davis para aves de caça).", "Algumas verduras picadas e insetos como petisco."),
               ("Adultos", "Ração de crescimento de peru ou de aves de caça, cerca de 14 % de proteína (Nebraska).", "Grãos, verduras picadas, legumes, insetos. Só grãos não chegam.")],
        p3=("Assim que as aves comam grão inteiro ou algo mais do que uma ração completa em migalhas, ofereça grit insolúvel num recipiente separado da ração. O guia da UC Davis aconselha manter o grit e a ração separados, "
            "e o guia de Nebraska diz que grit, casca de ostra e água limpa devem estar sempre disponíveis."),
        p4=("Os pavões adultos dão-se bem com uma ração de crescimento de peru ou de aves de caça com cerca de 14 % de proteína, mais grãos inteiros, verduras e legumes picados, e insetos. O guia de Nebraska observa que só grãos não chegam. "
            "Mantenha os petiscos em cerca de 10 % da ração, a regra 90/10 que os fabricantes também dão para galinhas. A nossa <a href=\"/pt/o-que-pavoes-e-galinhas-podem-comer/\">lista de alimentos</a> dá um sim ou um não para mais de 70 alimentos."),
        p5=("O guia de Nebraska avisa que os pavões são muito suscetíveis à histomoníase (cabeça preta), sobretudo onde partilham o espaço com galinhas, e recomenda um preventivo na água quando se usa ração de peru. "
            "Fale com um veterinário antes de misturar bandos ou dar qualquer medicamento."),
        p6=("Abacate, chocolate, cebola e alho, feijão cru ou seco, comida com bolor e comida muito salgada são os principais. Veja <a href=\"/guides/foods-toxic-to-birds/\">alimentos tóxicos para aves</a> (em inglês). "
            "Pão e outras sobras de mesa enchem os filhotes com pouca proteína, por isso dispensamos."),
        p7=("Os pavões raramente aparecem pelo nome nas tabelas dos serviços de extensão. Quando um número vem de uma tabela de aves de caça (faisão, chukar, codorna) dizemos, e quando vem do guia sobre pavões também. Consulte o seu veterinário ou fornecedor antes de mudar um plano de alimentação."),
        faq=[("O que o filhote de pavão come primeiro?", "Água limpa primeiro, molhando o bico, e depois uma ração inicial para aves de caça ou perus com cerca de 24–28 % de proteína."),
             ("Os filhotes de pavão podem comer ração inicial de pintos?", "A Kansas State University Extension diz que a ração de galinha não prejudica os pavões mas dá piores resultados do que a de peru ou aves de caça porque tem menos proteína."),
             ("Quando os filhotes podem comer grão inteiro?", "Segundo o guia da UC Davis sobre aves de caça, o grão inteiro pode fazer parte da dieta a partir das 4 semanas, se houver grit disponível. Não nos primeiros dias."),
             ("Os filhotes de pavão precisam de grit?", "Sim, assim que comam grão inteiro ou algo mais do que uma ração em migalhas. Ofereça grit insolúvel num recipiente separado."),
             ("O que os pavões adultos comem?", "Uma ração de crescimento de peru ou de aves de caça com cerca de 14 % de proteína, mais grãos inteiros, verduras e legumes picados e insetos, com grit, casca de ostra e água sempre disponíveis.")],
        sources=[SRC_KSTATE, SRC_NEB, SRC_UCD, SRC_PURINA],
        related=[("/pt/o-que-pavoes-e-galinhas-podem-comer/", "O que pavões e galinhas podem comer?"),
                 ("/pt/galinhas-e-pavoes-podem-comer-salsa/", "Galinhas e pavões podem comer salsa?"),
                 ("/pt/galinhas-e-pavoes-podem-comer-pao/", "Galinhas e pavões podem comer pão?"),
                 ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat? (English)"),
                 ("/guides/foods-toxic-to-birds/", "Alimentos tóxicos para aves (em inglês)")],
    ),
}


def peach_body(lang):
    d = PEACH[lang]
    h = d["h"]
    th = "".join(f"<th>{esc(x)}</th>" for x in d["table_h"])
    rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in d["table"])
    fig = figure("/assets/img/guides/peachick-weeks-old.jpg", d["alt"], YARD[lang])
    return "\n".join([
        f"<h2>{esc(h[0])}</h2>", f'<p class="answer">{esc(d["short"])}</p>', fig,
        f"<h2>{esc(h[1])}</h2>", f"<p>{esc(d['p1'])}</p>",
        f"<h2>{esc(h[2])}</h2>", f"<p>{esc(d['p2'])}</p>",
        f"<h2>{esc(h[3])}</h2>", f"<table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>",
        f"<h2>{esc(h[4])}</h2>", f"<p>{esc(d['p3'])}</p>",
        f"<h2>{esc(h[5])}</h2>", f"<p>{d['p4']}</p>",
        f"<h2>{esc(h[6])}</h2>", f"<p>{esc(d['p5'])}</p>",
        f"<h2>{esc(h[7])}</h2>", f"<p>{d['p6']}</p>",
        f"<h2>{esc(h[8])}</h2>", f'<p class="fine">{esc(d["p7"])}</p>',
    ])


def peach_page():
    page = {"date": DATE, "langs": ["en", "de", "fr", "es", "pt"], "og_slug": "what-do-baby-peacocks-eat", "og_photo": "peachick-bowl",
            "og_title": "What Do Baby Peacocks Eat?", "og_sub": "Peachick feeding from day one"}
    for lang, d in PEACH.items():
        page[lang] = dict(path=d["path"], title=d["title"], h1=d["h1"], lede=d["lede"], desc=d["desc"], kw=d["kw"], crumbs=d["crumbs"],
                          faq=d["faq"], sources=d["sources"], related=d["related"], body=peach_body(lang))
    return page


# ---------------------------------------------------------------- 2. Orpington colors (en)
SRC_LC = ("Orpington chicken (The Livestock Conservancy)", "https://livestockconservancy.org/heritage-breeds/heritage-breeds-list/orpington-chicken/")
SRC_UOC = ("Orpingtons in America, APA and UK breed standards (United Orpington Club)", "https://unitedorpington.com/breed-standard")
SRC_OC = ("Orpington breed standard, colours and weights (The Orpington Club, UK; archived)", "https://web.archive.org/web/20130320054306/http:/www.theorpingtonclub.co.uk/standards")


def orp_page():
    body = "\n".join([
        "<h2>Short answer</h2>",
        '<p class="answer"><strong>Short answer:</strong> The American Poultry Association recognises four Orpington colors: buff, black, blue and white. '
        "The British standard lists seven: blue, black, white, jubilee, buff, spangled and cuckoo. We found no standard for other shades such as lavender or chocolate.</p>",
        figure("/assets/img/guides/buff-orpington-hen.jpg", "Buff Orpington hen with golden fluffy feathers standing in sunlight",
               "Photo: Champdug (CC BY-SA 4.0), via Wikimedia Commons."),
        "<h2>Orpington colors at a glance</h2>",
        "<table><thead><tr><th>Color</th><th>Where it is recognised</th><th>Notes</th></tr></thead><tbody>"
        "<tr><td>Buff</td><td>APA (1902) and UK</td><td>Became the more popular variety in the United States.</td></tr>"
        "<tr><td>Black</td><td>APA (1905) and UK</td><td>The first variety. Black with a green sheen.</td></tr>"
        "<tr><td>White</td><td>APA (1905) and UK</td><td>Pure white, with white beak, legs, feet and skin in the UK standard.</td></tr>"
        "<tr><td>Blue</td><td>APA (1923) and UK</td><td>Slate blue, each feather laced with a darker shade. Legs black or blue.</td></tr>"
        "<tr><td>Jubilee, spangled, cuckoo</td><td>UK standard</td><td>No bantam versions standardised.</td></tr>"
        "</tbody></table>",
        "<h2>Where the colors came from</h2>",
        "<p>The Livestock Conservancy says William Cook, a coachman in the Kentish town of Orpington, England, developed the breed in the 1880s by crossing Minorca, Black Plymouth Rock and Langshan chickens. "
        "He first introduced the Black Orpington and then the White, Buff, Jubilee (speckled) and Spangled (mottled). His son-in-law A.C. Gilbert created the Blue and the Cuckoo. "
        "The American Poultry Association recognised the Buff in 1902, the Black and White in 1905 and the Blue in 1923.</p>",
        "<h2>Black Orpington</h2>",
        "<p>The Black was the first variety. The UK standard describes black plumage with a green sheen and gives weights of 10 lb (4.55 kg) for a male and 8 lb (3.6 kg) for a female. "
        "It also says the comb of the black variety may be single or rose, while every other variety has a single comb.</p>",
        "<h2>Buff Orpington</h2>",
        "<p>The United Orpington Club says Black was the first variety created, but Buff quickly became the more popular one in the United States. The Livestock Conservancy adds that farmers in the mid-western states favoured it for its table qualities. "
        'It has its own page: <a href="/chickens/breeds/orpington/">Buff Orpington chicken: eggs, size and temperament</a>.</p>',
        figure("/assets/img/guides/orpington-rooster.jpg", "Buff Orpington rooster with a red single comb standing on grass",
               "Photo: Orpingtonmania (CC BY-SA 3.0), via Wikimedia Commons."),
        "<h2>Blue Orpington</h2>",
        "<p>The UK standard describes the blue male as dark slate blue on hackles, saddle, wing bow, back and tail and medium slate blue elsewhere, with each feather laced in a darker shade. "
        "The beak is black, the legs and feet are black or blue, and mature males weigh 10–14 lb (4.55–6.35 kg) and females 7.5–10.5 lb (3.4–4.8 kg).</p>",
        "<h2>White Orpington</h2>",
        "<p>The UK standard asks for pure snow-white plumage with a white beak, legs, feet and skin, and no yellow or sappiness in the white. It lists lower weights than the black: 8–10 lb for males and 6–8 lb for females.</p>",
        "<h2>Lavender, chocolate and other colors</h2>",
        "<p>You will see lavender, chocolate and other shades advertised. We found them in neither the APA list of four varieties nor the seven-colour UK list, so treat them as non-standard colors. "
        "Check with your national breed club or the show standard if you plan to exhibit.</p>",
        "<h2>Do the colors differ in eggs and temperament?</h2>",
        "<p>The breed standard treats the Orpington as one breed: white skin, and egg shells from light to dark brown. The varieties share the breed type, so color is mainly a choice of looks. "
        "The weight ranges above are the only differences the standards give.</p>",
        "<h2>Which Orpington color should you choose?</h2>",
        "<p>For a pet or backyard flock, any of the recognised colors will do. If you plan to show birds, pick a color that your national standard lists. "
        'For care, see our <a href="/chickens/breeds/orpington/">Orpington page</a> and the <a href="/chickens/how-much-space-do-chickens-need/">space guide</a> for large breeds.</p>',
    ])
    return {
        "date": DATE, "langs": ["en"], "og_slug": "orpington-chicken-colors", "og_photo": "buff-orpington-hen",
        "og_title": "Orpington Chicken Colors", "og_sub": "Buff, black, blue, white and more",
        "en": dict(
            path="/chickens/breeds/orpington-colors/",
            title="Orpington Chicken Colors: Buff, Black, Blue, White and More",
            h1="Orpington chicken colors: buff, black, blue, white and more",
            desc="Orpington chicken colors explained: the four varieties the APA recognises (buff, black, blue, white), the seven UK colors, and which shades are non-standard.",
            kw="orpington chicken colors, orpington colors, types of orpington chickens, black orpington, black orpington rooster, blue orpington, buff orpington, white orpington, orpington varieties, orpington colors chart",
            lede="Four Orpington colors are recognised in the United States and seven in Britain. Here is what each looks like, where it came from and how the extra colors fit in.",
            crumbs=[("Home", "/"), ("Guides", "/guides/"), ("Orpington chicken colors", "")],
            faq=[("What colors do Orpington chickens come in?", "The American Poultry Association recognises buff, black, blue and white. The UK standard lists blue, black, white, jubilee, buff, spangled and cuckoo."),
                 ("What is the most common Orpington color?", "Buff. The United Orpington Club says it quickly became the more popular variety in the United States, although black was created first."),
                 ("Is a Black Orpington the same breed as a Buff Orpington?", "Yes. The colors are varieties of one breed. The Livestock Conservancy says William Cook introduced the Black first, then the White, Buff, Jubilee and Spangled."),
                 ("Can a Black Orpington have a rose comb?", "Yes. The UK standard says the comb of the black variety may be single or rose, but other varieties have a single comb."),
                 ("Are lavender Orpingtons a standard color?", "We found lavender in neither the APA list (black, buff, blue, white) nor the UK list of seven colors, so it is a non-standard color.")],
            sources=[SRC_LC, SRC_UOC, SRC_OC],
            related=[("/chickens/breeds/orpington/", "Buff Orpington chicken: eggs, size and temperament"),
                     ("/chickens/how-much-space-do-chickens-need/", "How much space do chickens need?"),
                     ("/eggs/why-chickens-stop-laying-eggs/", "Why chickens stop laying eggs"),
                     ("/guides/how-to-sex-chicks/", "How to sex chicks"),
                     ("/feed-amount-calculator-by-species/", "Feed amount calculator by species")],
            body=body),
    }


def all_pages():
    return [peach_page(), orp_page()]


def make_og(page):
    og = ROOT / "assets" / "og" / f"{page['og_slug']}.jpg"
    pin = ROOT / "assets" / "pin" / f"{page['og_slug']}.jpg"
    if og.exists() and pin.exists():
        return
    social.og_image(page["og_slug"], "BIRD CARE GUIDE", page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])
    social.pin_image(page["og_slug"], "BIRD CARE GUIDE", page["og_title"], page["og_sub"], [(page["og_photo"], 0.5)])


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
    ("28", "/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat?", "Water first, then a game-bird or turkey starter. Feeding by age, grit and adults."),
    ("29", "/chickens/breeds/orpington-colors/", "Orpington chicken colors", "Buff, black, blue, white: what each looks like and what is standard."),
]


def update_hub():
    p = ROOT / "guides" / "index.html"
    t = p.read_text(encoding="utf-8")
    if "what-do-baby-peacocks-eat" in t:
        return
    cards = "".join(f'<a class="q-item" href="{h}"><span class="q-num">{n}</span><span><h3>{ti}</h3><p>{b}</p></span></a>' for n, h, ti, b in CARDS)
    t2 = t.replace("</div>\n<section class=\"faq\">", cards + "</div>\n<section class=\"faq\">", 1)
    if t2 == t:
        raise SystemExit("hub insert point not found")
    p.write_text(t2, encoding="utf-8")


# links from existing pages to the new guides: (page path, (href, title))
BACKLINKS = [
    ("chickens/breeds/orpington/index.html", ("/chickens/breeds/orpington-colors/", "Orpington chicken colors")),
    ("peafowl/how-long-do-peacocks-live/index.html", ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat?")),
    ("chickens/baby-chick-care-week-by-week/index.html", ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat?")),
    ("peafowl/peafowl-colors-and-varieties/index.html", ("/peafowl/what-do-baby-peacocks-eat/", "What do baby peacocks eat?")),
]


def add_backlinks():
    for rel, (href, title) in BACKLINKS:
        p = ROOT / rel
        t = p.read_text(encoding="utf-8")
        if href in t:
            continue
        m = re.search(r"(<!-- related:start -->.*?<ul>)(.*?)(</ul>)", t, flags=re.S)
        if not m:
            print("no related block in", rel)
            continue
        t = t[:m.end(2)] + f'<li><a href="{href}">{esc(title)}</a></li>' + t[m.end(2):]
        p.write_text(t, encoding="utf-8")
        print("backlink", rel)


def main():
    pages = all_pages()
    for page in pages:
        make_og(page)
        for lang in page["langs"]:
            dest = write_page(page, lang)
            print("wrote", dest.relative_to(ROOT))
    update_sitemap(pages)
    update_hub()
    add_backlinks()


if __name__ == "__main__":
    main()
