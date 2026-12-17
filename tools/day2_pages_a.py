"""Day 2 guides, part A: Cyprus birds, chicken space, Orpington, ducks and geese, wild birds."""
from day2_common import (DATE, SRC_BLC, SRC_OSME, SRC_PSU, SRC_UGA, SRC_LC, SRC_DUCKFEED, SRC_MERCK_DUCK,
                         SRC_PETMD_DUCK, SRC_RSPB, SRC_FEED, photo, yard)


def cyprus_birds():
    return {
        "date": DATE, "langs": ["en", "ru"],
        "og_slug": "birds-of-cyprus", "og_photo": "cyprus-wheatear",
        "og_title": "Birds of Cyprus", "og_sub": "Three endemic species, three endemic subspecies",
        "en": {
            "path": "/cyprus-birds/birds-of-cyprus-complete-list/",
            "title": "Birds of Cyprus: Endemic and Common Species | Pava, Hen & Rooster",
            "h1": "Birds of Cyprus: the endemics and the birds you will actually see",
            "lede": "Cyprus has three bird species that breed nowhere else and three endemic subspecies in the Troodos forests. Most of the island's 400-plus recorded species are migrants passing through.",
            "desc": "Birds of Cyprus: the three endemic species (wheatear, warbler, scops owl), three forest subspecies, flamingos at Larnaca and common garden birds.",
            "kw": "birds of cyprus, cyprus endemic birds, cyprus wheatear, cyprus warbler, cyprus scops owl, cyprus jay, cyprus coal tit, larnaca salt lake flamingos, birdwatching cyprus, cyprus bird list",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("Birds of Cyprus", "")],
            "faq": [
                ("How many endemic birds does Cyprus have?",
                 "BirdLife Cyprus lists three endemic species: the Cyprus wheatear, the Cyprus warbler and the Cyprus scops owl. It also lists three endemic subspecies in the Troodos forests: the Cyprus jay, the Cyprus coal tit and the short-toed treecreeper. Some checklists count the coal tit as a full species, so you may see 'four endemics' elsewhere."),
                ("When can you see flamingos in Cyprus?",
                 "Greater flamingos gather on the Larnaca Salt Lake and the Akrotiri salt lake in the wetter months, usually from late autumn to early spring, when the lakes hold water. In a dry summer the lakes empty and the birds leave."),
                ("Where is the best birdwatching in Cyprus?",
                 "The salt lakes at Larnaca and Akrotiri for wetland birds, the Troodos and Paphos forests for the endemic subspecies, and the Akamas and Cape Greco headlands for migration in spring and autumn."),
                ("Is the Cyprus wheatear there all year?",
                 "No. It is a summer visitor that arrives in late March and leaves around October to winter in Africa. The Cyprus warbler stays all year, although some leave in winter."),
            ],
            "sources": [SRC_BLC, SRC_OSME,
                        ("The Birds of Cyprus: an annotated checklist, review (British Birds)", "https://www.britishbirds.co.uk/journal/article/birds-cyprus-annotated-checklist")],
            "related": [("/wild-birds/how-to-feed-wild-birds/", "How to feed wild birds"),
                        ("/guides/found-a-baby-bird/", "Found a baby bird: what to do"),
                        ("/peafowl/peafowl-colors-and-varieties/", "Peafowl colors and varieties"),
                        ("/guides/bird-molting/", "Helping a molting bird"),
                        ("/guides/", "All bird care guides")],
            "extra_ld": [{"@type": "ItemList", "name": "Endemic birds of Cyprus", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Cyprus wheatear (Oenanthe cypriaca)"},
                {"@type": "ListItem", "position": 2, "name": "Cyprus warbler (Curruca melanothorax)"},
                {"@type": "ListItem", "position": 3, "name": "Cyprus scops owl (Otus cyprius)"},
                {"@type": "ListItem", "position": 4, "name": "Cyprus jay (Garrulus glandarius glaszneri)"},
                {"@type": "ListItem", "position": 5, "name": "Cyprus coal tit (Periparus ater cypriotes)"},
                {"@type": "ListItem", "position": 6, "name": "Short-toed treecreeper (Certhia brachydactyla dorotheae)"}]}],
            "body": "\n".join([
                "<p>We keep peafowl and chickens in Cyprus, so most of our pages are about birds in a yard. This one is about the birds over the fence. It sticks to what BirdLife Cyprus and the regional ornithological society OSME publish, and it says where checklists disagree.</p>",
                "<h2>The three endemic species</h2>",
                "<table><thead><tr><th>Bird</th><th>When to see it</th><th>Where</th></tr></thead><tbody>"
                "<tr><td>Cyprus wheatear, <em>Oenanthe cypriaca</em></td><td>Late March to October; it winters in Africa</td><td>All over the island, from Troodos to the coast. Males sing from posts for hours in April to June.</td></tr>"
                "<tr><td>Cyprus warbler, <em>Curruca melanothorax</em> (older name <em>Sylvia</em>)</td><td>All year; some leave in winter</td><td>Low scrub and hillsides. It was on the old Cyprus ten-pound note.</td></tr>"
                "<tr><td>Cyprus scops owl, <em>Otus cyprius</em></td><td>Heard most from March to June</td><td>Forests, olive groves, gardens and village edges. BirdLife Cyprus estimates 5,000 to 12,000 breeding pairs.</td></tr>"
                "</tbody></table>",
                photo("cyprus-wheatear", "Cyprus wheatear, a black and white endemic songbird, perched in a tree in Cyprus"),
                "<h2>The forest subspecies</h2>",
                "<p>Three more birds look like their mainland cousins but have their own Cyprus forms, mostly in the pine forests of Troodos, Paphos and Machairas: the <strong>Cyprus jay</strong> (<em>Garrulus glandarius glaszneri</em>), with a black-striped reddish forehead; the <strong>Cyprus coal tit</strong> (<em>Periparus ater cypriotes</em>), a tiny bird working the pine branches; and the <strong>short-toed treecreeper</strong> (<em>Certhia brachydactyla dorotheae</em>). OSME counts the coal tit as a full species, which is why some sites say Cyprus has four endemics. Both counts are in use; we follow BirdLife Cyprus.</p>",
                photo("cyprus-warbler", "Male Cyprus warbler with a black head, white moustache and red eye ring on a branch"),
                "<h2>Birds you will see without trying</h2>",
                "<p>In towns and gardens: house sparrows, hooded crows, collared doves, great tits, Sardinian warblers in hedges, and in summer swifts and swallows over the roofs. On the coast and salt lakes in winter: greater flamingos, gulls and waders. On the Larnaca Salt Lake the flamingos are the famous sight from about November to March, when there is water; in a dry year they come late or leave early.</p>",
                photo("larnaca-flamingos", "Greater flamingos wading in the Larnaca Salt Lake, Cyprus"),
                "<p>Cyprus sits on a migration route between Europe and Africa. That is why the island list is long (OSME gave 409 species in December 2022) while only around 57 are breeding residents. Spring and autumn bring bee-eaters, raptors, herons and many small songbirds through Akamas, Cape Greco and the salt lakes.</p>",
                photo("cyprus-scops-owl", "Cyprus scops owl with ear tufts perched on a branch at night"),
                "<h2>If you find a bird that needs help</h2>",
                "<p>A fledgling hopping on the ground is usually fine; its parents are near. Our page on <a href=\"/guides/found-a-baby-bird/\">what to do with a baby bird</a> explains when to step in. For an injured wild bird, call the Game and Fauna Service or a local rescue rather than keeping it, because wild birds are protected.</p>",
            ]),
        },
        "ru": {
            "path": "/ru/pticy-kipra/",
            "title": "Птицы Кипра: эндемики и обычные виды | Pava, Hen & Rooster",
            "h1": "Птицы Кипра: эндемики и те, кого вы увидите во дворе",
            "lede": "На Кипре гнездятся три вида птиц, которых нет больше нигде, и три местных подвида в лесах Троодоса. Большая часть из 400 с лишним видов в списке острова — пролётные.",
            "desc": "Птицы Кипра: три эндемика (каменка, славка, совка), три лесных подвида, фламинго на Ларнакском солёном озере и обычные птицы садов.",
            "kw": "птицы кипра, эндемики кипра, кипрская каменка, кипрская славка, кипрская совка, кипрская сойка, фламинго ларнака, солёное озеро ларнака, наблюдение за птицами кипр",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Птицы Кипра", "")],
            "faq": [
                ("Сколько эндемичных птиц на Кипре?",
                 "BirdLife Cyprus называет три эндемичных вида: кипрскую каменку, кипрскую славку и кипрскую совку. И три эндемичных подвида в лесах Троодоса: кипрскую сойку, кипрскую московку и короткопалую пищуху. В некоторых списках московку считают отдельным видом, поэтому иногда пишут о четырёх эндемиках."),
                ("Когда на Кипре фламинго?",
                 "Обычно с поздней осени до ранней весны, пока в солёных озёрах Ларнаки и Акротири есть вода. Летом озёра пересыхают, и птицы улетают."),
                ("Где на Кипре смотреть птиц?",
                 "Солёные озёра Ларнаки и Акротири — водоплавающие и кулики; леса Троодоса и Пафоса — лесные подвиды; мысы Акамас и Греко — пролёт весной и осенью."),
                ("Кипрская каменка живёт на острове круглый год?",
                 "Нет. Она прилетает в конце марта и улетает на зимовку в Африку примерно в октябре. Кипрская славка остаётся на зиму, хотя часть птиц улетает."),
            ],
            "sources": [SRC_BLC, SRC_OSME],
            "related": [("/ru/popugai/ukhod-za-volnistym-popugaem/", "Уход за волнистым попугаем"),
                        ("/ru/pavliny/okraska-i-porody/", "Окраска и породы павлинов"),
                        ("/ru/pavliny/skolko-zhivut-pavliny/", "Сколько живут павлины"),
                        ("/ru/kury/skolko-mesta-nuzhno-kuram/", "Сколько места нужно курам"),
                        ("/ru/guides/", "Все гайды на русском")],
            "extra_ld": [{"@type": "ItemList", "name": "Эндемичные птицы Кипра", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Кипрская каменка (Oenanthe cypriaca)"},
                {"@type": "ListItem", "position": 2, "name": "Кипрская славка (Curruca melanothorax)"},
                {"@type": "ListItem", "position": 3, "name": "Кипрская совка (Otus cyprius)"},
                {"@type": "ListItem", "position": 4, "name": "Кипрская сойка (Garrulus glandarius glaszneri)"},
                {"@type": "ListItem", "position": 5, "name": "Кипрская московка (Periparus ater cypriotes)"},
                {"@type": "ListItem", "position": 6, "name": "Короткопалая пищуха (Certhia brachydactyla dorotheae)"}]}],
            "body": "\n".join([
                "<p>Мы держим павлинов и кур на Кипре, поэтому почти все наши страницы — о птицах во дворе. Эта — о птицах за забором. Здесь только то, что публикуют BirdLife Cyprus и орнитологическое общество OSME; где списки расходятся, мы так и пишем.</p>",
                "<h2>Три эндемичных вида</h2>",
                "<table><thead><tr><th>Птица</th><th>Когда</th><th>Где</th></tr></thead><tbody>"
                "<tr><td>Кипрская каменка, <em>Oenanthe cypriaca</em></td><td>Конец марта — октябрь, зимует в Африке</td><td>По всему острову, от Троодоса до побережья. Самцы в апреле–июне часами поют с высоких точек.</td></tr>"
                "<tr><td>Кипрская славка, <em>Curruca melanothorax</em></td><td>Круглый год, часть улетает на зиму</td><td>Кустарники и склоны. Была изображена на старой купюре в 10 фунтов.</td></tr>"
                "<tr><td>Кипрская совка, <em>Otus cyprius</em></td><td>Лучше всего слышно в марте–июне</td><td>Леса, оливковые рощи, сады, окраины деревень. По оценке BirdLife Cyprus, 5–12 тысяч гнездящихся пар.</td></tr>"
                "</tbody></table>",
                photo("cyprus-wheatear", "Кипрская каменка, чёрно-белая певчая птица, эндемик Кипра, на дереве", "ru"),
                "<h2>Лесные подвиды</h2>",
                "<p>Ещё три птицы похожи на материковых родственников, но на Кипре у них свои формы, в основном в сосновых лесах Троодоса, Пафоса и Махераса: <strong>кипрская сойка</strong> с рыжеватым лбом в чёрных штрихах, крошечная <strong>кипрская московка</strong> и <strong>короткопалая пищуха</strong>. OSME считает московку отдельным видом, отсюда «четыре эндемика» на некоторых сайтах. Мы следуем BirdLife Cyprus.</p>",
                photo("cyprus-warbler", "Самец кипрской славки с чёрной головой и красным кольцом вокруг глаза", "ru"),
                "<h2>Кого вы увидите без бинокля</h2>",
                "<p>В городах и садах: домовые воробьи, серые вороны, кольчатые горлицы, большие синицы, черноголовые славки в изгородях, летом стрижи и ласточки. Зимой на побережье и солёных озёрах — фламинго, чайки и кулики. На Ларнакском солёном озере фламинго видно примерно с ноября по март, если в озере есть вода.</p>",
                photo("larnaca-flamingos", "Розовые фламинго на Ларнакском солёном озере, Кипр", "ru"),
                "<p>Кипр лежит на пути миграции между Европой и Африкой. Поэтому в списке острова больше 400 видов (OSME, декабрь 2022: 409), а гнездится постоянно около 57. Весной и осенью через Акамас, мыс Греко и солёные озёра идут щурки, хищные птицы, цапли и множество мелких певчих.</p>",
                photo("cyprus-scops-owl", "Кипрская совка с перьевыми ушками сидит на ветке", "ru"),
                "<h2>Если нашли птицу, которой нужна помощь</h2>",
                "<p>Слёток, который прыгает по земле, обычно не брошен: родители рядом. Раненую дикую птицу не оставляйте у себя: дикие птицы на Кипре охраняются, звоните в Службу охоты и фауны (Game and Fauna Service) или в местный центр помощи животным.</p>",
            ]),
        },
    }


def space():
    return {
        "date": DATE, "langs": ["en", "ru"],
        "og_slug": "how-much-space-do-chickens-need", "og_photo": "coop-with-run",
        "og_title": "How Much Space Do Chickens Need?", "og_sub": "Coop floor and run per bird, from extension tables",
        "en": {
            "path": "/chickens/how-much-space-do-chickens-need/",
            "title": "How Much Space Do Chickens Need? Coop and Run | Pava, Hen & Rooster",
            "h1": "How much space do chickens need?",
            "lede": "Penn State Extension's minimum is 1.5 sq ft of coop floor and 8 sq ft of run per laying hen (about 0.14 m² and 0.75 m²). Minimums are a floor, not a target.",
            "desc": "How much space chickens need per bird: coop floor and run by extension tables (hens, bantams, large breeds, ducks, geese), in sq ft and m², with examples.",
            "kw": "how much space do chickens need, chicken coop size per chicken, square feet per chicken, chicken run size, space per hen m2, coop size for 6 chickens, how big chicken coop, bantam space, duck space requirements",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("How much space do chickens need?", "")],
            "faq": [
                ("How much space does one chicken need?",
                 "Penn State Extension's minimum for a laying hen is 1.5 square feet (0.14 m²) inside and 8 square feet (0.75 m²) in an outside run. Large breeds need 2 and 10 square feet, bantams 1 and 4. If the birds are shut in all day with no run, give much more floor."),
                ("How big a coop do I need for 6 hens?",
                 "At the minimum, 9 square feet of floor (about 0.85 m²) and a 48 square foot run (about 4.5 m²). Most keepers go bigger, often 3 to 4 square feet per hen inside, because cramped hens peck each other."),
                ("How many nest boxes for 6 hens?",
                 "Hens share nests. A common rule in extension guides is one box for every four or five hens, so two boxes for six."),
                ("Do ducks need more space than chickens?",
                 "Yes. The same Penn State table gives ducks 3 square feet inside and 15 outside, and geese 6 and 18."),
            ],
            "sources": [SRC_PSU, SRC_UGA,
                        ("Raising layer chicks and pullets (University of Minnesota Extension)", "https://extension.umn.edu/small-scale-poultry/raising-layer-chicks-and-pullets")],
            "related": [("/chickens/breeds/orpington/", "Buff Orpington chicken"),
                        ("/feed-amount-calculator-by-species/", "Feed amount calculator by species"),
                        ("/eggs/why-chickens-stop-laying-eggs/", "Why chickens stop laying eggs"),
                        ("/chickens/baby-chick-care-week-by-week/", "Baby chick care week by week"),
                        ("/ducks-geese/what-can-ducks-and-geese-eat/", "What can ducks and geese eat?")],
            "body": "\n".join([
                "<p>Space is the thing new keepers underestimate most. Crowded birds peck, the floor gets wet, and the smell arrives. The numbers below are the minimum figures from university extension tables. We give them in square feet, as published, and in square metres.</p>",
                "<h2>Minimum space per bird</h2>",
                "<table><thead><tr><th>Bird</th><th>Inside (coop floor)</th><th>Outside run</th></tr></thead><tbody>"
                "<tr><td>Bantam chickens</td><td>1 sq ft (0.09 m²)</td><td>4 sq ft (0.37 m²)</td></tr>"
                "<tr><td>Laying hens</td><td>1.5 sq ft (0.14 m²)</td><td>8 sq ft (0.74 m²)</td></tr>"
                "<tr><td>Large chickens (Orpington, Brahma)</td><td>2 sq ft (0.19 m²)</td><td>10 sq ft (0.93 m²)</td></tr>"
                "<tr><td>Quail</td><td>1 sq ft (0.09 m²)</td><td>4 sq ft (0.37 m²)</td></tr>"
                "<tr><td>Ducks</td><td>3 sq ft (0.28 m²)</td><td>15 sq ft (1.39 m²)</td></tr>"
                "<tr><td>Geese</td><td>6 sq ft (0.56 m²)</td><td>18 sq ft (1.67 m²)</td></tr>"
                "</tbody></table>",
                "<p class=\"fine\">Source: Penn State Extension, Small-Scale Poultry Housing, Table 1. Metric figures are our conversion.</p>",
                photo("coop-with-run", "Small wooden chicken coop raised on legs with an enclosed wire run around it"),
                "<h2>Worked examples</h2>",
                "<ul><li><strong>3 hens:</strong> at least 4.5 sq ft inside (0.42 m²) and 24 sq ft of run (2.2 m²).</li>"
                "<li><strong>6 hens:</strong> at least 9 sq ft inside (0.84 m²) and 48 sq ft of run (4.5 m²), for example a 2 × 2.5 m run.</li>"
                "<li><strong>10 hens:</strong> at least 15 sq ft inside (1.4 m²) and 80 sq ft of run (7.4 m²).</li></ul>",
                "<p>These are minimums for birds that go out every day. If the run is covered and the hens are in it all day, give more. If they cannot go out at all, the coop itself has to be much larger. Large, slow breeds such as the <a href=\"/chickens/breeds/orpington/\">Buff Orpington</a> use the large-chicken row.</p>",
                "<h2>What else needs room</h2>",
                "<p><strong>Perches.</strong> Each bird needs its own length of perch, so the whole flock can sit at once at night. <strong>Nests.</strong> One box for every four or five hens is enough because they take turns. <strong>Feeders and water.</strong> Put two feeding points if one hen guards the bowl; the low-ranking hen otherwise eats last and least. <strong>Shade.</strong> In a Cyprus summer, shade over part of the run matters as much as square metres.</p>",
                yard("hens-blanket", "Two young chickens walking on a blanket on a tiled floor indoors"),
                "<p>Our own birds started indoors on a blanket, as many rescue birds do. A flat floor indoors is fine for a short time, but chickens need ground they can scratch and dust-bathe in. If they are on tiles, give them a deep tray of soil or sand.</p>",
            ]),
        },
        "ru": {
            "path": "/ru/kury/skolko-mesta-nuzhno-kuram/",
            "title": "Сколько места нужно курам: курятник и выгул | Pava, Hen & Rooster",
            "h1": "Сколько места нужно курам",
            "lede": "Минимум по таблице Penn State Extension: 0,14 м² пола в курятнике и 0,75 м² выгула на одну несушку. Это нижняя граница, а не цель.",
            "desc": "Сколько места нужно курам на одну голову: площадь курятника и выгула по таблицам университетов (несушки, бентамки, крупные породы, утки, гуси).",
            "kw": "сколько места нужно курам, площадь курятника на одну курицу, сколько кур на 1 м2, размер выгула для кур, курятник на 6 кур размер, сколько места нужно уткам, площадь на гуся",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Сколько места нужно курам", "")],
            "faq": [
                ("Сколько места нужно одной курице?",
                 "Минимум для несушки по Penn State Extension — около 0,14 м² пола в курятнике и 0,75 м² выгула. Крупным породам — 0,19 и 0,93 м², бентамкам — 0,09 и 0,37 м². Если куры не выходят на выгул, площадь курятника нужна намного больше."),
                ("Сколько кур можно держать на 1 м²?",
                 "По минимальной норме в курятнике на 1 м² приходится около 7 несушек, но только если у них есть выгул. Большинство птицеводов сажают свободнее, 3–4 курицы на 1 м², чтобы не было расклёва."),
                ("Какой нужен курятник для 6 кур?",
                 "Минимум около 0,85 м² пола и 4,5 м² выгула, например 2 × 2,5 м. Удобнее брать с запасом."),
                ("Уткам нужно больше места, чем курам?",
                 "Да. По той же таблице утке нужно около 0,28 м² в помещении и 1,4 м² снаружи, гусю — 0,56 и 1,7 м²."),
            ],
            "sources": [SRC_PSU, SRC_UGA],
            "related": [("/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/", "Уход за цыплятами по неделям"),
                        ("/ru/yaytsa/pochemu-kury-ne-nesutsya/", "Почему куры не несутся"),
                        ("/ru/kombikorm-dlya-kur-sostav-i-norma/", "Комбикорм для кур: состав и норма"),
                        ("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы"),
                        ("/ru/kury/bolezni-kur-i-simptomy/", "Болезни кур и симптомы")],
            "body": "\n".join([
                "<p>Место — то, что начинающие птицеводы недооценивают чаще всего. В тесноте куры клюют друг друга, подстилка мокнет, появляется запах. Ниже — минимальные нормы из таблиц университетских служб (extension). В оригинале они в квадратных футах; мы перевели в квадратные метры.</p>",
                "<h2>Минимальная площадь на одну птицу</h2>",
                "<table><thead><tr><th>Птица</th><th>В помещении</th><th>Выгул</th></tr></thead><tbody>"
                "<tr><td>Бентамки (карликовые куры)</td><td>0,09 м²</td><td>0,37 м²</td></tr>"
                "<tr><td>Куры-несушки</td><td>0,14 м²</td><td>0,74 м²</td></tr>"
                "<tr><td>Крупные породы (орпингтон, брама)</td><td>0,19 м²</td><td>0,93 м²</td></tr>"
                "<tr><td>Перепела</td><td>0,09 м²</td><td>0,37 м²</td></tr>"
                "<tr><td>Утки</td><td>0,28 м²</td><td>1,39 м²</td></tr>"
                "<tr><td>Гуси</td><td>0,56 м²</td><td>1,67 м²</td></tr>"
                "</tbody></table>",
                "<p class=\"fine\">Источник: Penn State Extension, Small-Scale Poultry Housing, таблица 1. Пересчёт в метры наш.</p>",
                photo("coop-with-run", "Небольшой деревянный курятник на ножках с закрытым сетчатым выгулом", "ru"),
                "<h2>Примеры расчёта</h2>",
                "<ul><li><strong>3 несушки:</strong> не меньше 0,42 м² в курятнике и 2,2 м² выгула.</li>"
                "<li><strong>6 несушек:</strong> не меньше 0,84 м² и 4,5 м², например выгул 2 × 2,5 м.</li>"
                "<li><strong>10 несушек:</strong> не меньше 1,4 м² и 7,4 м².</li></ul>",
                "<p>Это минимум для птиц, которые каждый день выходят на выгул. Если куры весь день в крытом вольере, места нужно больше. Если не выходят совсем, курятник должен быть в несколько раз просторнее.</p>",
                "<h2>Что ещё занимает место</h2>",
                "<p><strong>Насесты.</strong> Ночью вся стая должна сесть одновременно, у каждой птицы свой отрезок жерди. <strong>Гнёзда.</strong> Одного гнезда на 4–5 несушек хватает, они несутся по очереди. <strong>Кормушки и поилки.</strong> Если одна курица охраняет миску, поставьте вторую, иначе слабая птица ест последней. <strong>Тень.</strong> Летом на Кипре тень над частью выгула важна не меньше квадратных метров.</p>",
                yard("hens-blanket", "Две молодые курочки гуляют по пледу на плиточном полу в квартире", "ru"),
                "<p>Наши птицы начинали жизнь в квартире, на пледе, как многие спасённые птицы. Ровный пол в доме подходит ненадолго, но курам нужна земля, где можно рыться и принимать пылевые ванны. Если птица живёт на плитке, поставьте ей глубокий лоток с землёй или песком.</p>",
            ]),
        },
    }


def orpington():
    return {
        "date": DATE, "langs": ["en"],
        "og_slug": "buff-orpington-chicken", "og_photo": "buff-orpington-hen",
        "og_title": "Buff Orpington Chicken", "og_sub": "Eggs, size, temperament and heat",
        "en": {
            "path": "/chickens/breeds/orpington/",
            "title": "Buff Orpington Chicken: Eggs, Size, Temperament | Pava, Hen & Rooster",
            "h1": "Buff Orpington chicken: eggs, size and temperament",
            "lede": "A big, soft-feathered English breed from 1886: calm, often broody, a steady layer of light brown eggs. The fluff that makes it cold-hardy makes it suffer in heat.",
            "desc": "Buff Orpington chicken profile: history, standard weight, eggs per year, temperament, broodiness and how to keep this heavy breed cool in a hot summer.",
            "kw": "buff orpington chicken, orpington chicken, buff orpington eggs per year, buff orpington temperament, orpington hen weight, are buff orpingtons broody, orpington rooster, orpington heat tolerance, best chicken for beginners",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("Buff Orpington chicken", "")],
            "faq": [
                ("How many eggs does a Buff Orpington lay?",
                 "Keeper and breeder figures usually fall around 150 to 200 light brown eggs a year, with more from production lines and fewer from show lines and very broody hens. Treat any single figure as a guide, not a promise."),
                ("Are Buff Orpingtons friendly?",
                 "They are known as one of the calmest large breeds and are often recommended for families. Any rooster can turn pushy in the breeding season, so watch small children around one."),
                ("How big does a Buff Orpington get?",
                 "The American Poultry Association standard is about 10 lb (4.5 kg) for a cock and 8 lb (3.6 kg) for a hen. The loose feathering makes them look even bigger. Bantam Orpingtons are much smaller."),
                ("Can Orpingtons handle hot weather?",
                 "They cope, but poorly. Heavy, fluffy birds hold heat. Give deep shade, cool water in several places and a run with air flow, and watch for panting with wings held away from the body."),
            ],
            "sources": [SRC_LC, SRC_PSU,
                        ("Orpington breed spotlight (Murray McMurray Hatchery)", "https://blog.mcmurrayhatchery.com/2022/12/11/coffee-with-the-chicken-ladies-breed-spotlight-orpington/")],
            "related": [("/chickens/how-much-space-do-chickens-need/", "How much space do chickens need?"),
                        ("/eggs/why-chickens-stop-laying-eggs/", "Why chickens stop laying eggs"),
                        ("/guides/do-hens-need-a-rooster-to-lay-eggs/", "Do hens need a rooster to lay eggs?"),
                        ("/guides/how-to-sex-chicks/", "How to sex chicks"),
                        ("/feed-amount-calculator-by-species/", "Feed amount calculator by species")],
            "body": "\n".join([
                "<h2>Quick facts</h2>",
                "<table><tbody>"
                "<tr><th>Origin</th><td>Orpington, Kent, England. William Cook showed the first Black Orpington in 1886; the Buff followed in the 1890s.</td></tr>"
                "<tr><th>Standard weight</th><td>Cock about 10 lb (4.5 kg), hen about 8 lb (3.6 kg), by the American standard</td></tr>"
                "<tr><th>Eggs</th><td>Light brown, large. Typically around 150–200 a year in backyard flocks (keeper and breeder estimates)</td></tr>"
                "<tr><th>Temperament</th><td>Calm, slow, easy to handle</td></tr>"
                "<tr><th>Broodiness</th><td>Often goes broody and raises chicks well</td></tr>"
                "<tr><th>Climate</th><td>Very good in cold and wet; needs real shade and water in heat</td></tr>"
                "<tr><th>Colours recognised in the US</th><td>Buff, Black, White, Blue</td></tr>"
                "</tbody></table>",
                photo("buff-orpington-hen", "Buff Orpington hen with golden fluffy feathers standing in sunlight"),
                "<h2>A breed that came back</h2>",
                "<p>The Livestock Conservancy kept the Orpington on its conservation priority list for years and took it off in 2016, because backyard keepers had brought numbers back. Cook bred it as a practical utility bird: heavy, quick to grow, a good winter layer. Today most people keep it for the temperament.</p>",
                "<h2>Temperament and flock life</h2>",
                "<p>Orpingtons tend to walk up to people and put up with being picked up, which is why they are a common first chicken. The flip side: they are slow and not pushy, so quicker breeds can bully them at the feeder. Put out two feeding points in a mixed flock. They are poor fliers, so a low fence keeps them in, and they are not quick at escaping predators either.</p>",
                photo("buff-orpington-chicks", "Buff Orpington hen sitting in straw with small chicks tucked under her feathers"),
                "<h2>Broody hens</h2>",
                "<p>Many Orpington hens go broody: they sit on the nest, puff up and growl when you reach under them. If you want chicks, that is a gift; give her fertile eggs and the dates from our <a href=\"/incubation/\">incubation calculator</a>. If you do not, lift her off the nest several times a day and collect eggs promptly. A broody hen stops laying, which is one of the common reasons on our list of <a href=\"/eggs/why-chickens-stop-laying-eggs/\">why chickens stop laying</a>.</p>",
                photo("orpington-rooster", "Buff Orpington rooster with a red single comb standing on grass"),
                "<h2>Keeping an Orpington in a hot climate</h2>",
                "<p>We live in Cyprus, where summer afternoons pass 35 °C. A heavy, dense-feathered bird struggles more than a light Mediterranean breed. What helps: shade over most of the run, not just a corner; several water points; a coop with ventilation high up; frozen water bottles to lean against; no heavy scratch grain in the afternoon. Panting with wings held away from the body is the early warning sign.</p>",
                "<p>Size also changes how much room and feed you need. Use the large-chicken row on our <a href=\"/chickens/how-much-space-do-chickens-need/\">space guide</a>, and the <a href=\"/feed-amount-calculator-by-species/\">feed amount calculator</a> for daily rations.</p>",
            ]),
        },
    }


def ducks_geese():
    foods = [
        ("Peas (thawed frozen peas)", "Yes", "A favourite. Float them in a shallow tub."),
        ("Lettuce, cabbage, chard, kale", "Yes", "Chop leafy greens; darker leaves have more in them than iceberg."),
        ("Oats and cooked rice", "Yes", "Plain, small amounts."),
        ("Sweetcorn, cracked corn", "In moderation", "Energy food; not a meal."),
        ("Mealworms, earthworms, slugs", "Yes", "Natural protein; small amounts for adults."),
        ("Grass and weeds", "Yes", "Geese are grazers and eat mostly grass."),
        ("Watermelon, grapes (halved), berries", "Treat", "Cut grapes for small ducks; fruit stays a treat."),
        ("Bread, crackers, chips", "No", "Fills them up with almost no protein or vitamins."),
        ("Avocado", "No", "Persin is toxic to birds."),
        ("Chocolate, coffee, alcohol", "No", "Toxic."),
        ("Onion", "Avoid", "Large amounts can damage red blood cells in birds."),
        ("Mouldy food", "No", "Moulds can carry toxins; throw it out."),
    ]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in foods)
    return {
        "date": DATE, "langs": ["en"],
        "og_slug": "what-can-ducks-and-geese-eat", "og_photo": "pekin-duck",
        "og_title": "What Can Ducks and Geese Eat?", "og_sub": "Safe foods, what to avoid, and why not bread",
        "en": {
            "path": "/ducks-geese/what-can-ducks-and-geese-eat/",
            "title": "What Can Ducks and Geese Eat? What to Feed a Goose Safely | Pava, Hen & Rooster",
            "h1": "What can ducks and geese eat?",
            "lede": "A waterfowl feed with enough niacin, water right beside it, and greens. Treats such as peas and chopped lettuce stay small. Bread is the classic mistake.",
            "desc": "What to feed a goose and ducks: a safe food list (grass, peas, greens, oats, worms), foods to avoid (bread, avocado), niacin for young ducks and how much feed they eat. (peas, greens, oats, worms), foods to avoid (bread, avocado), niacin for young ducks and how much feed a duck eats.",
            "kw": "what can ducks eat, can ducks eat bread, what do ducks eat, what can geese eat, can ducks eat peas, can ducks eat lettuce, duck safe foods, young duck niacin, what to feed ducks at a pond, can geese eat bread",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("What can ducks and geese eat?", "")],
            "faq": [
                ("Can ducks eat bread?",
                 "It will not poison them, but it is the wrong food. Bread fills ducks up with little protein or vitamins, and heavy bread feeding is linked to malnutrition and wing and leg problems in young birds. Peas, chopped greens or oats are better."),
                ("Can ducks eat chicken feed?",
                 "Adults can eat a layer or all-flock feed, but young ducks need more niacin (vitamin B3) than chicks. The Merck Veterinary Manual gives about 55 mg per kg of feed for growing Pekin ducks. Use a waterfowl starter, or ask your feed store or vet how to add niacin to chick starter."),
                ("How much does a duck eat a day?",
                 "University of Kentucky's extension figure for laying ducks is about 120 g (a quarter pound) of feed a day, more for big breeds such as Pekin and less if they forage a lot."),
                ("What do geese eat?",
                 "Mostly grass. Geese graze for much of the day; in winter or on bare ground they need a waterfowl feed or grain as well."),
            ],
            "sources": [SRC_DUCKFEED, SRC_MERCK_DUCK, SRC_PETMD_DUCK, SRC_PSU],
            "related": [("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?"),
                        ("/feed-amount-calculator-by-species/", "Feed amount calculator by species"),
                        ("/guides/foods-toxic-to-birds/", "Foods toxic to birds"),
                        ("/wild-birds/how-to-feed-wild-birds/", "How to feed wild birds"),
                        ("/chickens/how-much-space-do-chickens-need/", "How much space do chickens need?")],
            "extra_ld": [{"@type": "ItemList", "name": "Foods for ducks and geese",
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{a}: {b}"} for i, (a, b, _) in enumerate(foods)]}],
            "body": "\n".join([
                "<p>Our food pages are built around chickens and peafowl, and ducks eat most of the same things. Three things are different, and they matter: ducks need more niacin, they must have water beside their food to swallow it, and the food people throw them most often, bread, is one of the worst choices.</p>",
                "<h2>Safe foods and what to avoid</h2>",
                f"<table><thead><tr><th>Food</th><th>OK?</th><th>Notes</th></tr></thead><tbody>{rows}</tbody></table>",
                photo("pekin-duck", "White Pekin duck with an orange bill swimming on a pond"),
                "<h2>The everyday feed</h2>",
                "<p>Domestic ducks and geese should get most of their food from a complete waterfowl feed for their age. Treats, scraps and fruit stay a small part of the day, the same 10% rule we use for chickens. Put a deep water dish right next to the feeder: ducks dip their bill to swallow and to clear their nostrils.</p>",
                "<h2>Young ducks and niacin</h2>",
                "<p>Young ducks need more niacin (vitamin B3) than chicks. The Merck Veterinary Manual's requirement table for Pekin ducks lists about 55 mg per kg of feed. A young duck short of niacin shows it in the legs: bowed legs, swollen hocks, a wobbly walk. A waterfowl starter is made for this. If chick starter is all you can buy, ask the feed store or a vet how much niacin to add; do not guess. Use unmedicated feed for young ducks.</p>",
                photo("domestic-duck-pond", "Brown domestic duck with an orange bill resting on a pond in evening light"),
                "<h2>Geese</h2>",
                "<p>Geese are grazers. On good grass, adult geese get much of their food themselves, and you add a waterfowl feed or grain, especially in winter and in the laying season. They need even more space than ducks: Penn State Extension's minimum is about 6 square feet inside and 18 outside per goose.</p>",
                photo("geese-grazing", "Two white domestic geese grazing on short grass in a field"),
                "<h2>Feeding ducks at a pond</h2>",
                "<p>If you want to feed wild or park ducks, bring a handful of thawed peas, oats or chopped lettuce and scatter it on the water's edge, not a bag of bread. Leftover food rots and draws rats. Our <a href=\"/wild-birds/how-to-feed-wild-birds/\">wild bird feeding guide</a> covers the rest.</p>",
            ]),
        },
    }


def wild_birds():
    return {
        "date": DATE, "langs": ["en"],
        "og_slug": "how-to-feed-wild-birds", "og_photo": "great-tit-feeder",
        "og_title": "How to Feed Wild Birds", "og_sub": "What, when and where, the 2026 way",
        "en": {
            "path": "/wild-birds/how-to-feed-wild-birds/",
            "title": "How to Feed Wild Birds: What, When, Where | Pava, Hen & Rooster",
            "h1": "How to feed wild birds: what, when and where",
            "lede": "In 2026 the RSPB changed its advice: feed seed and peanuts from November to April, pause them from May to October, and clean feeders every week. Water helps all year.",
            "desc": "How to feed wild birds safely: what to put out, the RSPB's 2026 seasonal advice, cleaning feeders, where to hang them, water in hot climates and what never to feed.",
            "kw": "how to feed wild birds, feeding garden birds, what to feed wild birds, when to feed birds, bird feeder cleaning, rspb feeding advice 2026, can you feed birds bread, bird water bath summer, feeding birds in cyprus",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("How to feed wild birds", "")],
            "faq": [
                ("When should you feed wild birds?",
                 "The RSPB's 2026 advice is to offer seed and peanuts from 1 November to 30 April and to pause them from 1 May to 31 October, to cut the spread of disease at crowded feeders. Clean water can go out all year."),
                ("How often should bird feeders be cleaned?",
                 "Every week, and move them to a new spot regularly so droppings do not build up under them. Wash with hot soapy water or a pet-safe disinfectant, rinse and dry."),
                ("Can you feed birds bread?",
                 "Avoid it. Bread fills birds up with little nutrition, and soggy or mouldy bread can make them ill. Seeds, unsalted peanuts in a mesh feeder, or soaked oats are better."),
                ("Should I put out water for birds in summer?",
                 "Yes, especially in a hot dry place like Cyprus. Use a shallow dish with a rough base, change it daily and clean it often."),
            ],
            "sources": [SRC_RSPB,
                        ("Ask an RSPB expert: all about bird feeding (RSPB)", "https://www.rspb.org.uk/birds-and-wildlife/ask-an-rspb-expert/all-about-bird-feeding"),
                        SRC_BLC],
            "related": [("/cyprus-birds/birds-of-cyprus-complete-list/", "Birds of Cyprus"),
                        ("/guides/found-a-baby-bird/", "Found a baby bird: what to do"),
                        ("/guides/foods-toxic-to-birds/", "Foods toxic to birds"),
                        ("/ducks-geese/what-can-ducks-and-geese-eat/", "What can ducks and geese eat?"),
                        ("/guides/can-birds-eat-eggshells/", "Can birds eat eggshells?")],
            "howto": {"@type": "HowTo", "name": "How to feed wild birds safely", "step": [
                {"@type": "HowToStep", "position": 1, "name": "Pick the season", "text": "Offer seed and peanuts from November to April; pause them from May to October."},
                {"@type": "HowToStep", "position": 2, "name": "Choose the food", "text": "Seed mixes without loose wheat, sunflower hearts, unsalted peanuts in a mesh feeder, fat balls without nets."},
                {"@type": "HowToStep", "position": 3, "name": "Place the feeder", "text": "Near cover but not where cats can ambush, away from windows or close enough to them that birds cannot build up speed."},
                {"@type": "HowToStep", "position": 4, "name": "Clean weekly", "text": "Wash and dry feeders every week and move them regularly."},
                {"@type": "HowToStep", "position": 5, "name": "Add water", "text": "Put out a shallow water dish and change it daily."}]},
            "body": "\n".join([
                "<p>We feed our own birds every day, so we get asked about the sparrows and tits that turn up at the edge of the yard. The rules for wild birds are different from those for a flock: the risk is not the wrong food so much as disease at a crowded, dirty feeder.</p>",
                "<h2>The 2026 change: feed seasonally</h2>",
                "<p>In April 2026 the RSPB updated its long-standing advice in the UK. Seed and peanuts go out from 1 November to 30 April and are paused from 1 May to 31 October. Feeders are cleaned and moved every week. The reason is disease: finches and other birds pass infections to each other where they crowd around feeders in warm weather. The advice was written for Britain, but the logic, fewer birds packed together in the warm months, fits a hot country too.</p>",
                photo("great-tit-feeder", "Great tit hanging on a mesh bird feeder filled with peanuts"),
                "<h2>What to put out</h2>",
                "<ul><li><strong>Seed mixes</strong> without loose wheat or split peas, which mostly get thrown on the ground.</li>"
                "<li><strong>Sunflower hearts</strong>: no husks, little waste.</li>"
                "<li><strong>Unsalted peanuts</strong> in a mesh feeder only, so birds cannot take whole nuts to chicks.</li>"
                "<li><strong>Fat balls</strong> out of their plastic nets, which can trap feet.</li>"
                "<li><strong>Fruit</strong> such as halved apples for blackbirds and thrushes.</li></ul>",
                "<p>Never: salted or roasted nuts, mouldy food, cooked fat from a roasting tin, desiccated coconut, and anything with chocolate. Bread is a poor filler. Our list of <a href=\"/guides/foods-toxic-to-birds/\">foods toxic to birds</a> applies to wild birds too.</p>",
                "<h2>Where to hang a feeder</h2>",
                "<p>Near a bush or tree, so birds can dive into cover, but not so near that a cat can wait under it. Either within about a metre of a window or well away from it, so birds cannot build up speed and hit the glass. Spread several feeders apart rather than one crowded point.</p>",
                photo("house-sparrow-protaras", "House sparrow perched on a post in Protaras, Cyprus"),
                "<h2>Water in a hot climate</h2>",
                "<p>In Cyprus, where summers are dry, a shallow dish of water does more good than any feeder from May to October. Use a dish with a rough base or a stone in it so small birds can stand, put it in partial shade, change it every day and scrub it weekly. That fits the seasonal advice: pause the seed, keep the water.</p>",
                "<h2>Do not tame wild birds</h2>",
                "<p>Feed from a distance and let birds stay wild. A fledgling on the ground is usually being fed by its parents; see <a href=\"/guides/found-a-baby-bird/\">what to do if you find a baby bird</a>. Which birds you might see in Cyprus is on our <a href=\"/cyprus-birds/birds-of-cyprus-complete-list/\">birds of Cyprus</a> page.</p>",
            ]),
        },
    }
