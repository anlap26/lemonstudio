"""Day 2 tool page: feed amount calculator by species (en + ru)."""
from day2_common import DATE, SRC_FEED, SRC_DUCKFEED, photo, yard

SRC_NEB = ("Peafowl (University of Nebraska-Lincoln Extension, G88-879)", "https://digitalcommons.unl.edu/extensionhist/1293/")

FORM = {
 "en": """<div class="checker-card">
<p class="eyebrow">Daily ration</p>
<form id="fa-form" class="fa-form">
<div id="fa-rows"></div>
<label>Bag size (kg) <input id="fa-bag" type="number" min="1" step="0.5" value="25" inputmode="decimal"></label>
<label>Price per bag (€, optional) <input id="fa-price" type="number" min="0" step="0.01" inputmode="decimal"></label>
<button class="btn btn-gold" type="submit">Calculate</button>
</form>
<div id="fa-result" class="result" aria-live="polite"></div>
<noscript><p>The calculator needs JavaScript. The table below has the same figures.</p></noscript>
</div>
""",
 "ru": """<div class="checker-card">
<p class="eyebrow">Суточная норма</p>
<form id="fa-form" class="fa-form">
<div id="fa-rows"></div>
<label>Мешок (кг) <input id="fa-bag" type="number" min="1" step="0.5" value="25" inputmode="decimal"></label>
<label>Цена мешка (€, необязательно) <input id="fa-price" type="number" min="0" step="0.01" inputmode="decimal"></label>
<button class="btn btn-gold" type="submit">Посчитать</button>
</form>
<div id="fa-result" class="result" aria-live="polite"></div>
<script type="application/json" id="fa-i18n">{"t": {"day": "В день", "week": "В неделю", "month": "За 30 дней", "bag": "Мешка хватит на", "days": "дн.", "cost": "Расход на корм в месяц", "empty": "Укажите хотя бы одну птицу.", "treats": "Лакомства, не больше (10%)", "water": "Воды в день, примерно"}, "species": {"hen": "Курица-несушка", "rooster": "Петух или не несущаяся курица", "peafowl": "Взрослый павлин (110–225 г)", "duck": "Утка-несушка", "bigduck": "Крупная утка, напр. пекинская (оценка)", "quail": "Взрослый перепел (оценка)"}, "units": {"kg": "кг", "g": "г", "l": "л", "ml": "мл"}, "gday": "г/день"}</script>
<noscript><p>Калькулятору нужен JavaScript. Те же цифры есть в таблице ниже.</p></noscript>
</div>
""",
}

STYLE = "<style>.fa-row{display:grid;grid-template-columns:1fr 7rem;gap:.6rem;align-items:end}.fa-form label{display:block;margin:.35rem 0}.fa-form input{width:100%}.fa-g{font-size:.85rem}</style>\n"


def tool():
    app = lambda lang, url, name: {"@type": "WebApplication", "name": name, "url": url, "applicationCategory": "UtilitiesApplication",
                                   "operatingSystem": "Any (web browser)", "inLanguage": lang,
                                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    return {
        "date": DATE, "langs": ["en", "ru"],
        "og_slug": "feed-amount-calculator-by-species", "og_photo": "young-bird-floor",
        "og_title": "Feed Amount Calculator by Species", "og_sub": "Chickens, peafowl, ducks and quail",
        "en": {
            "path": "/feed-amount-calculator-by-species/",
            "title": "Feed Amount Calculator: Chickens, Ducks, Quail | Pava, Hen & Rooster",
            "h1": "Feed amount calculator by species",
            "lede": "Enter how many chickens, peafowl, ducks and quail you keep. The calculator adds up feed per day, week and month, how long a bag lasts, and the most treats to give.",
            "desc": "Free poultry feed calculator: how much feed chickens, peafowl, ducks and quail eat per day, week and month, how long a bag lasts and the monthly cost.",
            "kw": "chicken feed calculator, how much feed does a chicken eat per day, poultry feed calculator, duck feed per day, quail feed per day, how long does a 25 kg bag of chicken feed last, peacock feed per day, feed cost calculator chickens",
            "crumbs": [("Home", "/"), ("Feed calculator", "/feed-calculator/"), ("Feed amount by species", "")],
            "faq": [
                ("How much does a chicken eat per day?",
                 "A laying hen eats about 113 g (a quarter pound) of complete feed a day, the figure used by US extension guides. Six hens need about 680 g a day, roughly 20 kg a month."),
                ("How much does a duck eat per day?",
                 "University of Kentucky's extension figure for laying ducks is about 120 g a day. Large breeds such as Pekin eat more; hatchery charts put them near 200 g, which we mark as an estimate."),
                ("How much does a quail eat per day?",
                 "Keeper guides put an adult Coturnix quail at roughly 25–30 g a day. We could not find a university figure, so treat it as an estimate and adjust to what your birds finish."),
                ("How long does a 25 kg bag last?",
                 "For 6 laying hens, about 36 days (25,000 g ÷ 678 g a day). The calculator works it out for any mix of birds."),
            ],
            "sources": [SRC_FEED, SRC_DUCKFEED, SRC_NEB],
            "related": [("/feed-calculator/", "Chicken and peafowl feed calculator"),
                        ("/ducks-geese/what-can-ducks-and-geese-eat/", "What can ducks and geese eat?"),
                        ("/chickens/how-much-space-do-chickens-need/", "How much space do chickens need?"),
                        ("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?"),
                        ("/chickens/baby-chick-care-week-by-week/", "Baby chick care week by week")],
            "extra_ld": [app("en", "https://lemonstudiocy.com/feed-amount-calculator-by-species/", "Feed amount calculator by species")],
            "body": FORM["en"] + "\n".join([
                "<h2>The figures behind it</h2>",
                "<table><thead><tr><th>Bird</th><th>Feed per bird per day</th><th>Basis</th></tr></thead><tbody>"
                "<tr><td>Laying hen</td><td>113 g</td><td>US extension figure (1/4 lb)</td></tr>"
                "<tr><td>Rooster, non-laying chicken</td><td>113 g</td><td>Same estimate; adjust for size</td></tr>"
                "<tr><td>Adult peafowl</td><td>110–225 g, default 170 g</td><td>Published range; depends on size, season, foraging</td></tr>"
                "<tr><td>Laying duck</td><td>120 g</td><td>University of Kentucky, Poultry Extension</td></tr>"
                "<tr><td>Large duck (Pekin)</td><td>about 200 g</td><td><strong>Estimate</strong> from hatchery charts</td></tr>"
                "<tr><td>Adult quail</td><td>about 28 g</td><td><strong>Estimate</strong> from keeper guides (25–30 g)</td></tr>"
                "</tbody></table>",
                "<p>Every grams-per-day box can be changed, so if your birds finish a different amount, put your own number in. Water is shown as two to three times the feed weight, the rough rule our <a href=\"/feed-calculator/\">original feed calculator</a> uses; in a Cyprus summer they drink more.</p>",
                yard("young-bird-floor", "Young peafowl walking past a water feeder on a tiled floor"),
                "<h2>Growing birds</h2>",
                "<p>Chicks, young ducks and young peachicks eat little at first and much more every week, and they need starter feed, not adult feed. Let them eat freely and look at our <a href=\"/chickens/baby-chick-care-week-by-week/\">week-by-week chick care</a> rather than a fixed gram figure. Young ducks also need more niacin than chicks; see <a href=\"/ducks-geese/what-can-ducks-and-geese-eat/\">what ducks can eat</a>.</p>",
                photo("japanese-quail", "Brown speckled quail standing on dry grass and straw"),
                "<p class=\"disclaimer\">Planning figures, not a ration for a sick bird. Follow the chart on your feed bag, and see an avian vet if a bird stops eating.</p>",
            ]),
        },
        "ru": {
            "path": "/ru/kalkulyator-korma-dlya-pticy/",
            "title": "Калькулятор корма для кур, уток, перепелов | Pava, Hen & Rooster",
            "h1": "Калькулятор корма для птицы",
            "lede": "Укажите, сколько у вас кур, павлинов, уток и перепелов. Калькулятор посчитает корм на день, неделю и месяц, на сколько хватит мешка и сколько можно лакомств.",
            "desc": "Калькулятор корма для птицы: сколько корма съедают куры, павлины, утки и перепела в день, неделю и месяц, на сколько дней хватит мешка и сколько это стоит.",
            "kw": "калькулятор корма для кур, сколько корма съедает курица в день, сколько корма нужно курам, сколько ест утка в день, сколько корма съедает перепел, на сколько хватит мешка корма, норма корма для несушек",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Калькулятор корма для птицы", "")],
            "faq": [
                ("Сколько корма съедает курица в день?",
                 "Несушка съедает около 113 г полнорационного комбикорма в сутки (четверть фунта по американским справочникам). Шести курам нужно около 680 г в день, примерно 20 кг в месяц."),
                ("Сколько корма нужно утке?",
                 "По данным University of Kentucky, утка-несушка съедает около 120 г в день. Крупные породы, например пекинская, больше; таблицы инкубаторных хозяйств дают около 200 г, это оценка."),
                ("Сколько корма съедает перепел?",
                 "Владельцы перепелов называют 25–30 г в день на взрослую птицу. Университетской цифры мы не нашли, поэтому это оценка: подстройте под то, что съедают ваши птицы."),
                ("На сколько хватит мешка 25 кг?",
                 "Шести несушкам примерно на 36 дней (25 000 г ÷ 678 г в день). Калькулятор посчитает для любой стаи."),
            ],
            "sources": [SRC_FEED, SRC_DUCKFEED, SRC_NEB],
            "related": [("/ru/kombikorm-dlya-kur-sostav-i-norma/", "Комбикорм для кур: состав и норма"),
                        ("/ru/kury/skolko-mesta-nuzhno-kuram/", "Сколько места нужно курам"),
                        ("/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/", "Уход за цыплятами по неделям"),
                        ("/ru/yaytsa/pochemu-kury-ne-nesutsya/", "Почему куры не несутся"),
                        ("/ru/guides/", "Все гайды на русском")],
            "extra_ld": [app("ru", "https://lemonstudiocy.com/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы")],
            "body": FORM["ru"] + "\n".join([
                "<h2>Откуда цифры</h2>",
                "<table><thead><tr><th>Птица</th><th>Корма в день на голову</th><th>Основание</th></tr></thead><tbody>"
                "<tr><td>Курица-несушка</td><td>113 г</td><td>Цифра американских университетских справочников (1/4 фунта)</td></tr>"
                "<tr><td>Петух, не несущаяся курица</td><td>113 г</td><td>Та же оценка; поправьте на размер</td></tr>"
                "<tr><td>Взрослый павлин</td><td>110–225 г, по умолчанию 170 г</td><td>Опубликованный диапазон; зависит от размера, сезона и выгула</td></tr>"
                "<tr><td>Утка-несушка</td><td>120 г</td><td>University of Kentucky, Poultry Extension</td></tr>"
                "<tr><td>Крупная утка (пекинская)</td><td>около 200 г</td><td><strong>Оценка</strong> по таблицам хозяйств</td></tr>"
                "<tr><td>Взрослый перепел</td><td>около 28 г</td><td><strong>Оценка</strong> владельцев (25–30 г)</td></tr>"
                "</tbody></table>",
                "<p>Норму в граммах для каждой птицы можно поменять. Воду калькулятор показывает как 2–3 веса корма; летом на Кипре птицы пьют больше. Что за корм покупать и как читать маркировку ПК — в статье <a href=\"/ru/kombikorm-dlya-kur-sostav-i-norma/\">комбикорм для кур</a>.</p>",
                yard("young-bird-floor", "Молодой павлин идёт мимо поилки по плиточному полу", "ru"),
                "<h2>Молодняк</h2>",
                "<p>Цыплята, утята и павлинята сначала едят мало и каждую неделю больше, им нужен стартовый корм, а не взрослый. Кормите вволю и смотрите гайд <a href=\"/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/\">уход за цыплятами по неделям</a>. Утятам нужно больше ниацина (витамина B3), чем цыплятам.</p>",
                photo("japanese-quail", "Пёстрый коричневый перепел на сухой траве и соломе", "ru"),
                "<p class=\"disclaimer\">Это ориентиры для планирования, а не рацион для больной птицы. Следуйте таблице на мешке корма; если птица перестала есть, покажите её ветеринару.</p>",
            ]),
        },
    }
