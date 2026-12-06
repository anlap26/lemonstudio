"""Day 2 guides, part B: budgies (food, puffed up, care), kombikorm (ru), feed amount calculator."""
from day2_common import (DATE, SRC_VCA_BUDGIE, SRC_VCA_ILL, SRC_FEED, SRC_GOST, SRC_DUCKFEED, VET_EN, VET_RU,
                         photo, yard)

SRC_AAV = ("Basic care for pet birds: budgerigars (Association of Avian Veterinarians)", "https://www.aav.org/page/budgerigars")


def budgie_food():
    safe = [("Pellets for small birds", "Base of the diet", "VCA: about 60–80% of the daily diet"),
            ("Seed mix and millet", "Small part", "Seeds alone are high in fat and short of vitamins; millet spray once or twice a month"),
            ("Broccoli, carrot, pepper, kale, chard", "Yes", "Washed, chopped small, daily"),
            ("Parsley, coriander, dill", "Yes", "Fresh herbs in small sprigs"),
            ("Apple (no seeds), pear, berries, melon", "Treat", "Fruit is sweet; a few small pieces"),
            ("Cooked egg", "Occasional", "A crumb of hard-boiled egg for protein"),
            ("Iceberg lettuce, celery", "OK, low value", "Mostly water"),
            ("Avocado", "Never", "Potentially toxic to birds; no part of it"),
            ("Chocolate, coffee, tea, alcohol", "Never", "Toxic"),
            ("Onion, garlic", "No", "Can harm red blood cells"),
            ("Fruit stones and apple seeds", "No", "Remove them"),
            ("Salty, fried or sugary food, honey sticks", "No", "Most avian vets advise against honey sticks")]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in safe)
    return {
        "date": DATE, "langs": ["en"],
        "og_slug": "what-can-budgies-eat", "og_photo": "budgie-millet",
        "og_title": "What Can Budgies Eat?", "og_sub": "Safe foods, unsafe foods, and why seed alone is not enough",
        "en": {
            "path": "/pet-birds/what-can-budgies-eat/",
            "title": "What Can Budgies Eat? Safe and Unsafe Foods | Pava, Hen & Rooster",
            "h1": "What can budgies eat?",
            "lede": "Pellets made for small birds as the base, vegetables every day, a little seed and fruit. Avocado, chocolate and caffeine never.",
            "desc": "What budgies can eat: a safe and unsafe food list, how much seed versus pellets, vegetables and fruit, and the foods that are toxic to budgerigars.",
            "kw": "what can budgies eat, what do budgies eat, budgie safe foods, can budgies eat apples, can budgies eat bananas, budgie diet, parakeet food list, foods toxic to budgies, budgie vegetables, budgie pellets vs seeds",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("What can budgies eat?", "")],
            "faq": [
                ("Can budgies live on seed only?",
                 "Not well. VCA's avian vets describe seed mixes as high in fat and carbohydrate and short of protein, vitamins and minerals; a seed-only diet can cause malnutrition and shorten a bird's life. Some seed each day is still normal for budgies."),
                ("What fruit can budgies eat?",
                 "Apple without the seeds, pear, berries, melon, grapes and banana in small pieces are common choices. Fruit is sweet, so it stays a small part of the diet."),
                ("Can budgies eat bananas?",
                 "Yes, a small piece of ripe banana is fine as an occasional treat."),
                ("What is toxic to budgies?",
                 "Avocado, chocolate, caffeine and alcohol are the big ones. Also avoid onion and garlic, fruit stones and apple seeds, mouldy food, and salty or fried food."),
            ],
            "sources": [SRC_VCA_BUDGIE, SRC_VCA_ILL],
            "related": [("/pet-birds/budgie-care-guide/", "Budgie care guide"),
                        ("/pet-birds/health/budgie-puffed-up-fluffed/", "Why is my budgie puffed up?"),
                        ("/guides/foods-toxic-to-birds/", "Foods toxic to birds"),
                        ("/guides/why-is-my-bird-screaming/", "Why is my bird screaming?"),
                        ("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?")],
            "extra_ld": [{"@type": "ItemList", "name": "Budgie foods",
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{a}: {b}"} for i, (a, b, _) in enumerate(safe)]}],
            "body": "\n".join([
                "<p>Our yard is peafowl and chickens, but we get the budgie question more than you would think. A budgie weighs about 30–40 grams, so a little of the wrong food goes a long way. The list below follows VCA's avian vets.</p>",
                "<h2>Safe and unsafe foods</h2>",
                f"<table><thead><tr><th>Food</th><th>OK?</th><th>Notes</th></tr></thead><tbody>{rows}</tbody></table>",
                photo("budgie-millet", "Green budgie perched near a spray of millet in a home"),
                "<h2>Seeds, pellets and the balance</h2>",
                "<p>Most budgies arrive eating a seed mix, and they pick out their favourite one or two seeds, usually millet. VCA's handout puts pellets for small birds at roughly 60–80% of the diet, fruit and vegetables at no more than 20–25%, and seed as a small part. Switch slowly, over weeks, and check that the bird is actually eating; a budgie can go hungry in front of a full bowl of food it does not recognise. Weigh it on a kitchen scale if you are unsure, and ask an avian vet how to convert.</p>",
                "<h2>Vegetables every day</h2>",
                "<p>Wash, chop small and offer in a separate dish. Dark greens and orange or red vegetables carry more vitamins than pale watery ones. Take uneaten fresh food out after a couple of hours, sooner in summer. A new vegetable can take many tries before a budgie touches it; keep offering.</p>",
                photo("budgies-group", "Three budgies, two green and one blue, sitting together on a branch"),
                "<h2>Water and grit</h2>",
                "<p>Fresh water every day, in a bowl or bottle you can clean. Budgies hull their seeds, so they do not need grit the way chickens do; ask your vet before adding it. A mineral or cuttlebone block gives calcium.</p>",
                "<p>How the rest of the day should look, cage, light, company and the vet, is on our <a href=\"/pet-birds/budgie-care-guide/\">budgie care guide</a>. Foods that are dangerous to all birds are on <a href=\"/guides/foods-toxic-to-birds/\">this list</a>.</p>",
            ]),
        },
    }


def budgie_puffed():
    return {
        "date": DATE, "langs": ["en", "ru"],
        "og_slug": "budgie-puffed-up", "og_photo": "budgie-wild",
        "og_title": "Why Is My Budgie Puffed Up?", "og_sub": "Normal fluffing, and when it means a vet visit",
        "en": {
            "path": "/pet-birds/health/budgie-puffed-up-fluffed/",
            "title": "Why Is My Budgie Puffed Up or Fluffed Up? | Pava, Hen & Rooster",
            "h1": "Why is my budgie puffed up?",
            "lede": "A short fluff before sleep or after a bath is normal. A budgie that stays puffed for hours, sleeps a lot in the day, or stops eating may be ill and should see an avian vet.",
            "desc": "Why a budgie puffs up its feathers: sleep, cold, preening, or illness. The warning signs that mean an avian vet the same day, and what to do while you wait.",
            "kw": "why is my budgie puffed up, budgie fluffed up, budgie puffed up and sleeping, budgie fluffed up not eating, sick budgie signs, budgie sitting fluffed on floor, parakeet puffed up, budgie cold",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("Why is my budgie puffed up?", "")],
            "faq": [
                ("Is it normal for a budgie to puff up?",
                 "Yes, for short periods: before sleeping, while resting on one foot, after a bath, during preening or as a quick shake. It is a warning sign when the bird stays fluffed for long periods, especially with other changes."),
                ("Why is my budgie fluffed up and sleeping a lot?",
                 "Sleeping in the daytime with feathers fluffed is a common sign of illness in small birds. Birds hide weakness, so by the time you see it they may have been unwell for days. Call an avian vet."),
                ("Can a budgie puff up because it is cold?",
                 "Yes. Fluffed feathers trap warm air. Move the cage away from draughts and air conditioning. If the bird is still fluffed when the room is warm, think illness, not cold."),
                ("What should I do while waiting for the vet?",
                 "Keep the bird warm, quiet and in a cage where it can reach food and water easily, with a low perch. Do not give medicines or home remedies unless the vet tells you to."),
            ],
            "sources": [SRC_VCA_ILL, SRC_VCA_BUDGIE],
            "related": [("/pet-birds/budgie-care-guide/", "Budgie care guide"),
                        ("/pet-birds/what-can-budgies-eat/", "What can budgies eat?"),
                        ("/chickens/why-is-my-chicken-sneezing/", "Why is my chicken sneezing?"),
                        ("/guides/bird-molting/", "Helping a molting bird"),
                        ("/guides/why-is-my-bird-screaming/", "Why is my bird screaming?")],
            "body": "\n".join([
                VET_EN,
                "<p>Birds hide illness. In the wild a weak bird is the one a predator picks, so a budgie keeps looking normal for as long as it can. VCA's vets put it plainly: by the time a pet bird shows symptoms, it has often been sick for days to weeks. That is why a puffed-up budgie is worth a second look.</p>",
                "<h2>Normal fluffing</h2>",
                "<ul><li><strong>Going to sleep:</strong> fluffed, one foot tucked up, head turned back. Normal at night and in short naps.</li>"
                "<li><strong>Preening and shaking:</strong> feathers puff for a few seconds, then settle sleek.</li>"
                "<li><strong>After a bath</strong> while the feathers dry.</li>"
                "<li><strong>Cold:</strong> a bird in a draught or under the air conditioner fluffs to trap warm air.</li>"
                "<li><strong>Display:</strong> a male puffing his head feathers while chatting to a mirror or a mate.</li></ul>",
                photo("budgie-wild", "Green wild-type budgie with sleek feathers clinging to a tree trunk"),
                "<h2>Warning signs</h2>",
                "<p>Fluffing becomes a worry when it lasts and comes with any of these:</p>",
                "<ul><li>sleeping a lot in the daytime, on both feet, eyes half closed;</li>"
                "<li>sitting on the cage floor or in a corner;</li>"
                "<li>eating less, or cracking seed without swallowing; weight loss you can feel at the keel;</li>"
                "<li>tail bobbing with each breath, breathing with an open beak, clicking sounds;</li>"
                "<li>droppings that change colour or turn watery for more than a day;</li>"
                "<li>discharge from the nostrils or eyes, a dirty vent.</li></ul>",
                "<p>Any one of these with fluffed feathers means a call to a vet who treats birds, the same day if possible. A small bird does not have reserves for a wait-and-see weekend.</p>",
                photo("budgies-cage-pair", "Two budgies, one blue and white, sitting on a perch inside a cage"),
                "<h2>While you wait for the vet</h2>",
                "<p>Keep the bird warm (a room around 25–28 °C, or a cover over part of the cage), quiet and close to food and water. Lower the perches so a weak bird does not fall. Put familiar food in a dish on the floor. Write down what you noticed and when, and take a photo of the droppings. Do not put medicines, oils or alcohol in the water unless a vet tells you to.</p>",
                "<p>Prevention starts with diet and daily routine: see <a href=\"/pet-birds/what-can-budgies-eat/\">what budgies can eat</a> and our <a href=\"/pet-birds/budgie-care-guide/\">budgie care guide</a>.</p>",
            ]),
        },
        "ru": {
            "path": "/ru/popugai/volnistyy-popugay-nakhokhlilsya/",
            "title": "Почему волнистый попугай нахохлился | Pava, Hen & Rooster",
            "h1": "Почему волнистый попугай нахохлился",
            "lede": "Ненадолго распушиться перед сном или после купания нормально. Если попугай сидит нахохлившись часами, много спит днём или не ест, это повод сразу ехать к ветеринару-орнитологу.",
            "desc": "Почему волнистый попугай нахохлился: сон, холод, чистка перьев или болезнь. Тревожные признаки, когда нужен ветеринар, и что делать до визита.",
            "kw": "волнистый попугай нахохлился, попугай сидит нахохлившись, попугай распушился и спит, попугай нахохлился и не ест, признаки болезни волнистого попугая, попугай сидит на дне клетки, попугаю холодно",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Почему волнистый попугай нахохлился", "")],
            "faq": [
                ("Это нормально, что попугай распушается?",
                 "Да, ненадолго: перед сном, на одной ноге, после купания, при чистке перьев. Тревожно, когда птица сидит нахохлившись подолгу и есть другие изменения."),
                ("Попугай нахохлился и много спит. Что это?",
                 "Сон днём с распушёнными перьями — частый признак болезни у мелких птиц. Птицы скрывают слабость, и к моменту, когда это видно, они могут болеть уже несколько дней. Звоните ветеринару-орнитологу."),
                ("Попугай может нахохлиться от холода?",
                 "Да. Распушённые перья удерживают тёплый воздух. Уберите клетку от сквозняка и кондиционера. Если в тёплой комнате птица всё равно сидит нахохлившись, думайте о болезни."),
                ("Что делать до визита к ветеринару?",
                 "Держать птицу в тепле и тишине, еду и воду поставить рядом, жёрдочки опустить пониже. Лекарства и народные средства — только по назначению врача."),
            ],
            "sources": [SRC_VCA_ILL, SRC_VCA_BUDGIE],
            "related": [("/ru/popugai/ukhod-za-volnistym-popugaem/", "Уход за волнистым попугаем"),
                        ("/ru/kury/pochemu-kurica-chikhaet/", "Почему курица чихает"),
                        ("/ru/kury/bolezni-kur-i-simptomy/", "Болезни кур и симптомы"),
                        ("/ru/pavliny/pochemu-pavlin-teryaet-perya/", "Почему павлин теряет перья"),
                        ("/ru/guides/", "Все гайды на русском")],
            "body": "\n".join([
                VET_RU,
                "<p>Птицы скрывают болезнь. В природе слабую птицу первой ловит хищник, поэтому попугай до последнего выглядит здоровым. Ветеринары сети VCA пишут прямо: когда у домашней птицы появляются симптомы, она часто болеет уже дни или недели. Поэтому нахохлившийся попугай заслуживает внимательного взгляда.</p>",
                "<h2>Когда это нормально</h2>",
                "<ul><li><strong>Перед сном:</strong> распушился, одна лапа поджата, голова повёрнута назад. Нормально ночью и в коротком дневном отдыхе.</li>"
                "<li><strong>Чистка и встряхивание:</strong> перья распушаются на несколько секунд, потом снова гладкие.</li>"
                "<li><strong>После купания</strong>, пока перья сохнут.</li>"
                "<li><strong>Холод:</strong> на сквозняке или под кондиционером птица распушается, чтобы согреться.</li>"
                "<li><strong>Ухаживание:</strong> самец распушает перья на голове, разговаривая с зеркалом или самкой.</li></ul>",
                photo("budgie-wild", "Зелёный волнистый попугай с гладкими перьями на стволе дерева", "ru"),
                "<h2>Тревожные признаки</h2>",
                "<ul><li>много спит днём, на двух лапах, глаза полузакрыты;</li>"
                "<li>сидит на дне клетки или в углу;</li>"
                "<li>ест меньше или лущит зерно, не глотая; похудел, киль прощупывается;</li>"
                "<li>хвост качается при каждом вдохе, дышит с открытым клювом, щёлкает;</li>"
                "<li>помёт изменил цвет или стал жидким дольше суток;</li>"
                "<li>выделения из ноздрей или глаз, грязные перья у клоаки.</li></ul>",
                "<p>Любой из этих признаков вместе с распушёнными перьями — повод звонить ветеринару, который лечит птиц, лучше в тот же день. У маленькой птицы нет запаса сил, чтобы «подождать до понедельника».</p>",
                photo("budgies-cage-pair", "Два волнистых попугая, голубой и белый, на жёрдочке в клетке", "ru"),
                "<h2>Что сделать до визита</h2>",
                "<p>Тепло (комната около 25–28 °C или накрытая часть клетки), тишина, еда и вода рядом. Опустите жёрдочки, чтобы ослабевшая птица не упала. Поставьте привычный корм в миске на дне. Запишите, что и когда заметили, сфотографируйте помёт. Не добавляйте в воду лекарства, масла и спиртовые настойки без назначения врача.</p>",
                "<p>Профилактика начинается с корма и распорядка: всё это в нашем <a href=\"/ru/popugai/ukhod-za-volnistym-popugaem/\">гайде по уходу за волнистым попугаем</a>.</p>",
            ]),
        },
    }


def budgie_care():
    return {
        "date": DATE, "langs": ["en", "ru"],
        "og_slug": "budgie-care-guide", "og_photo": "budgies-group",
        "og_title": "Budgie Care Guide", "og_sub": "Cage, diet, company, the vet and a daily routine",
        "en": {
            "path": "/pet-birds/budgie-care-guide/",
            "title": "Budgie Care Guide: Cage, Diet, Vet, Routine | Pava, Hen & Rooster",
            "h1": "Budgie care guide: cage, diet, vet and daily routine",
            "lede": "Budgies are flock birds that need company, a cage wide enough to fly across, a diet that is not only seed, daily time out, and an avian vet who knows them before they get sick.",
            "desc": "Budgie care for beginners: cage size and setup, a balanced diet, company, sleep and light, a daily and weekly routine, and the signs that need an avian vet.",
            "kw": "budgie care, how to take care of a budgie, budgie care guide for beginners, budgie cage size, budgie daily routine, do budgies need a friend, how long do budgies live, budgie sleep hours, parakeet care",
            "crumbs": [("Home", "/"), ("Guides", "/guides/"), ("Budgie care guide", "")],
            "faq": [
                ("Should budgies be kept in pairs?",
                 "Budgies are flock birds. A single budgie needs a lot of daily attention from you; many keepers and vets suggest a pair so the birds have company when you are out."),
                ("How big should a budgie cage be?",
                 "Wider rather than taller, so the bird can fly from side to side. Choose the largest cage you can fit, with bar spacing small enough that a head cannot pass through, and give time outside the cage every day."),
                ("How much sleep does a budgie need?",
                 "Around 10 to 12 hours of darkness and quiet a night is the usual advice. A cover over the cage or a quiet room helps."),
                ("How often should a budgie see a vet?",
                 "A check-up with an avian vet soon after you bring the bird home, then once a year, and at once if it sits fluffed, stops eating or breathes with its tail bobbing."),
            ],
            "sources": [SRC_VCA_BUDGIE, SRC_VCA_ILL],
            "related": [("/pet-birds/what-can-budgies-eat/", "What can budgies eat?"),
                        ("/pet-birds/health/budgie-puffed-up-fluffed/", "Why is my budgie puffed up?"),
                        ("/guides/why-is-my-bird-screaming/", "Why is my bird screaming?"),
                        ("/guides/bird-molting/", "Helping a molting bird"),
                        ("/guides/foods-toxic-to-birds/", "Foods toxic to birds")],
            "howto": {"@type": "HowTo", "name": "Daily budgie care routine", "step": [
                {"@type": "HowToStep", "position": 1, "name": "Morning", "text": "Uncover the cage, change the water, top up pellets and seed, add a dish of chopped vegetables."},
                {"@type": "HowToStep", "position": 2, "name": "Midday", "text": "Remove fresh food after a couple of hours, check droppings and that the bird is eating."},
                {"@type": "HowToStep", "position": 3, "name": "Time out", "text": "Let the bird fly in a safe room: windows and doors shut, no fans, no other pets."},
                {"@type": "HowToStep", "position": 4, "name": "Evening", "text": "Quiet down, cover the cage for 10–12 hours of dark."},
                {"@type": "HowToStep", "position": 5, "name": "Weekly", "text": "Wash dishes and perches, change the cage floor lining, rotate toys."}]},
            "body": "\n".join([
                "<p>A budgie looks like an easy first pet because it is small. It is not a low-effort one. These are bright, noisy flock birds that live many years with good care. The checklist below is what we would want a friend to know before bringing one home.</p>",
                "<h2>The cage</h2>",
                "<ul><li><strong>Wide, not tall.</strong> Budgies fly sideways. Buy the widest cage you can fit.</li>"
                "<li><strong>Bars</strong> close enough that a head cannot pass through.</li>"
                "<li><strong>Perches</strong> of different thicknesses, natural wood if possible, not only smooth dowels.</li>"
                "<li><strong>Place</strong> against a wall, at chest height, away from the kitchen (non-stick pan fumes are dangerous to birds), draughts and direct sun.</li></ul>",
                photo("budgies-cage-pair", "Pair of budgies, blue and white, sitting together on a perch in a cage"),
                "<h2>Food and water</h2>",
                "<p>VCA's avian vets recommend pellets for small birds as most of the diet, vegetables daily, and seed as a small part; seed alone leads to malnutrition. Fresh water daily. The full list of safe and unsafe foods is on <a href=\"/pet-birds/what-can-budgies-eat/\">what budgies can eat</a>.</p>",
                photo("budgie-millet", "Budgie perched beside millet spray in a living room"),
                "<h2>Company and taming</h2>",
                "<p>In the wild budgies live in flocks. A lone bird needs you to be its flock every day; a pair keeps each other company. Taming is slow: sit by the cage and talk, then offer millet from your hand, then a finger as a perch. Never grab a budgie from above; that is how a hawk attacks.</p>",
                "<h2>Light, sleep and noise</h2>",
                "<p>About 10–12 hours of dark and quiet a night. Natural daylight through a window, but not hot direct sun. Budgies chatter, and a bored budgie screams; our guide to <a href=\"/guides/why-is-my-bird-screaming/\">why birds scream</a> covers what helps.</p>",
                photo("budgies-group", "Three budgies in green and blue on a branch together"),
                "<h2>The vet</h2>",
                "<p>Find an avian vet before you need one: they are fewer than dog and cat vets. Go for a check-up after you bring the bird home and once a year. Birds hide illness, so learn the warning signs in <a href=\"/pet-birds/health/budgie-puffed-up-fluffed/\">why a budgie puffs up</a>.</p>",
                "<h2>Daily and weekly routine</h2>",
                "<p>Morning: fresh water, food, vegetables. Midday: remove leftovers, glance at droppings. Afternoon: time out of the cage in a bird-safe room. Evening: cover the cage. Weekly: wash dishes and perches, change the floor lining, swap toys around.</p>",
            ]),
        },
        "ru": {
            "path": "/ru/popugai/ukhod-za-volnistym-popugaem/",
            "title": "Уход за волнистым попугаем: клетка, корм, режим | Pava, Hen & Rooster",
            "h1": "Уход за волнистым попугаем: клетка, корм, ветеринар и режим дня",
            "lede": "Волнистые попугаи — стайные птицы. Им нужна компания, клетка, в которой можно перелететь, корм не только из зерна, ежедневный выгул и ветеринар-орнитолог, которого вы нашли заранее.",
            "desc": "Уход за волнистым попугаем для начинающих: размер и обустройство клетки, кормление, компания, сон и свет, режим дня и признаки, при которых нужен ветеринар.",
            "kw": "волнистый попугай уход, уход за волнистым попугаем, как ухаживать за волнистым попугаем, клетка для волнистого попугая размер, чем кормить волнистого попугая, сколько спит волнистый попугай, волнистый попугай один или пара",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Уход за волнистым попугаем", "")],
            "faq": [
                ("Волнистого попугая лучше держать в паре?",
                 "Это стайные птицы. Одному попугаю нужно много вашего внимания каждый день; многие владельцы и ветеринары советуют пару, чтобы птицам не было скучно, пока вас нет дома."),
                ("Какого размера нужна клетка?",
                 "Скорее широкая, чем высокая, чтобы попугай мог перелетать из стороны в сторону. Берите самую большую, какая помещается, с прутьями такой частоты, чтобы голова не пролезала, и выпускайте птицу каждый день."),
                ("Сколько спит волнистый попугай?",
                 "Обычно советуют 10–12 часов темноты и тишины ночью. Помогает накидка на клетку или тихая комната."),
                ("Чем кормить волнистого попугая?",
                 "Ветеринары VCA советуют основу из гранулированного корма для мелких птиц, овощи каждый день и немного зерна. Только зерновая смесь ведёт к нехватке витаминов. Авокадо, шоколад, кофе и алкоголь нельзя."),
            ],
            "sources": [SRC_VCA_BUDGIE, SRC_VCA_ILL],
            "related": [("/ru/popugai/volnistyy-popugay-nakhokhlilsya/", "Почему волнистый попугай нахохлился"),
                        ("/ru/pticy-kipra/", "Птицы Кипра"),
                        ("/ru/pavliny/pochemu-pavlin-teryaet-perya/", "Почему павлин теряет перья"),
                        ("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы"),
                        ("/ru/guides/", "Все гайды на русском")],
            "howto": {"@type": "HowTo", "name": "Режим дня волнистого попугая", "step": [
                {"@type": "HowToStep", "position": 1, "name": "Утро", "text": "Снять накидку, сменить воду, досыпать корм, дать мелко нарезанные овощи."},
                {"@type": "HowToStep", "position": 2, "name": "День", "text": "Через пару часов убрать остатки свежей еды, посмотреть на помёт."},
                {"@type": "HowToStep", "position": 3, "name": "Выгул", "text": "Выпустить полетать в безопасной комнате: окна и двери закрыты, вентилятор выключен, других животных нет."},
                {"@type": "HowToStep", "position": 4, "name": "Вечер", "text": "Тишина и накидка на клетку на 10–12 часов."},
                {"@type": "HowToStep", "position": 5, "name": "Раз в неделю", "text": "Помыть миски и жёрдочки, сменить подстилку на поддоне, поменять игрушки."}]},
            "body": "\n".join([
                "<p>Волнистый попугай кажется простым первым питомцем, потому что он маленький. Но это умная, шумная стайная птица, которая при хорошем уходе живёт много лет. Ниже — то, что мы рассказали бы другу, прежде чем он принесёт попугая домой.</p>",
                "<h2>Клетка</h2>",
                "<ul><li><strong>Широкая, а не высокая.</strong> Попугаи летают в стороны, а не вверх.</li>"
                "<li><strong>Прутья</strong> настолько частые, чтобы голова не пролезала.</li>"
                "<li><strong>Жёрдочки</strong> разной толщины, лучше из натуральных веток.</li>"
                "<li><strong>Место</strong> у стены, на уровне груди, подальше от кухни (пары антипригарных сковородок опасны для птиц), сквозняков и прямого солнца.</li></ul>",
                photo("budgies-cage-pair", "Пара волнистых попугаев, голубой и белый, на жёрдочке в клетке", "ru"),
                "<h2>Корм и вода</h2>",
                "<p>Ветеринары VCA советуют, чтобы основу рациона составлял гранулированный корм для мелких птиц (примерно 60–80%), овощи и фрукты — не больше 20–25%, а зерно — небольшая часть. Только зерно приводит к нехватке белка, витаминов и минералов. Свежая вода каждый день. Овощи мойте и режьте мелко, убирайте остатки через пару часов. Авокадо, шоколад, кофе, чай и алкоголь — никогда.</p>",
                photo("budgie-millet", "Волнистый попугай сидит рядом с веточкой проса в комнате", "ru"),
                "<h2>Компания и приручение</h2>",
                "<p>В природе волнистые попугаи живут стаями. Одинокому попугаю стаей становитесь вы, каждый день; пара птиц занимает друг друга сама. Приручение идёт медленно: сидеть рядом и разговаривать, потом просо с ладони, потом палец вместо жёрдочки. Никогда не хватайте попугая сверху — так нападает хищник.</p>",
                "<h2>Свет, сон и шум</h2>",
                "<p>Около 10–12 часов темноты и тишины ночью. Дневной свет через окно, но не жаркое прямое солнце. Попугаи щебечут постоянно; скучающий попугай кричит, и тогда ему нужны игрушки, общение и выгул.</p>",
                photo("budgies-group", "Три волнистых попугая, зелёные и голубой, на ветке", "ru"),
                "<h2>Ветеринар</h2>",
                "<p>Найдите ветеринара-орнитолога заранее: их меньше, чем врачей для кошек и собак. Покажите птицу после покупки и дальше раз в год. Птицы скрывают болезнь; тревожные признаки — в статье <a href=\"/ru/popugai/volnistyy-popugay-nakhokhlilsya/\">почему попугай нахохлился</a>.</p>",
                "<h2>Режим дня</h2>",
                "<p>Утро: вода, корм, овощи. День: убрать остатки, взглянуть на помёт. После обеда: полёт по безопасной комнате. Вечер: накидка на клетку. Раз в неделю: помыть миски и жёрдочки, сменить подстилку, переставить игрушки.</p>",
            ]),
        },
    }


def kombikorm():
    return {
        "date": DATE, "langs": ["ru"],
        "og_slug": "kombikorm-dlya-kur", "og_photo": "chicken-feeds",
        "og_title": "Kombikorm for hens", "og_sub": "Composition, daily norm, how to choose",
        "ru": {
            "path": "/ru/kombikorm-dlya-kur-sostav-i-norma/",
            "title": "Комбикорм для кур: состав, норма, как выбрать | Pava, Hen & Rooster",
            "h1": "Комбикорм для кур: состав, норма и как выбрать",
            "lede": "Несушке нужно около 110–120 г полнорационного комбикорма в день, с белком около 16% и кальцием для скорлупы. Всё остальное — зерно, зелень, остатки со стола — не больше десятой части.",
            "desc": "Комбикорм для кур-несушек: что в составе, маркировка ПК по ГОСТ, сколько давать в день, чем отличается корм для цыплят и петухов, как читать этикетку.",
            "kw": "комбикорм для кур, комбикорм для кур несушек, состав комбикорма для кур, норма комбикорма на курицу в день, сколько комбикорма съедает курица, пк-1 для несушек, комбикорм для цыплят, полнорационный комбикорм",
            "crumbs": [("Главная", "/"), ("Гайды", "/ru/guides/"), ("Комбикорм для кур", "")],
            "faq": [
                ("Сколько комбикорма давать курице в день?",
                 "Ориентир для несушки — около 110–120 г полнорационного комбикорма в сутки (в американских справочниках — четверть фунта, 113 г). Зимой, в линьку и у крупных пород больше, при хорошем выгуле меньше. Корм должен заканчиваться к вечеру, но не за час."),
                ("Что значит ПК-1 на мешке?",
                 "В России полнорационные комбикорма для птицы выпускаются по ГОСТ 18221-2018. ПК-1 — корм для кур-несушек; производители делят его на ПК 1-1 (примерно с 21 до 45 недель) и ПК 1-2 (старше). Точные возрастные рамки смотрите на этикетке."),
                ("Можно давать несушечный комбикорм петуху и цыплятам?",
                 "Цыплятам — нет: им нужен стартовый корм с большим количеством белка и мало кальция. Петуху несушечный корм дают во многих смешанных стаях, но в нём больше кальция, чем ему нужно; если есть выбор, подходит универсальный корм, а ракушку для несушек ставят отдельно."),
                ("Нужна ли ракушка, если есть комбикорм?",
                 "Да, отдельная миска ракушки или известняка не помешает: каждая несушка доберёт столько кальция, сколько ей нужно для скорлупы."),
            ],
            "sources": [SRC_GOST, SRC_FEED,
                        ("Management guide for the backyard flock (University of Georgia Extension)",
                         "https://fieldreport.caes.uga.edu/publications/C969/management-guide-for-the-backyard-flock/")],
            "related": [("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы"),
                        ("/ru/yaytsa/pochemu-kury-ne-nesutsya/", "Почему куры не несутся"),
                        ("/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/", "Уход за цыплятами по неделям"),
                        ("/ru/kury/skolko-mesta-nuzhno-kuram/", "Сколько места нужно курам"),
                        ("/ru/kury/bolezni-kur-i-simptomy/", "Болезни кур и симптомы")],
            "body": "\n".join([
                "<p>Мы на Кипре покупаем корм в мешках с английскими этикетками, но вопрос одинаковый в любой стране: чем кормить, чтобы куры неслись и не болели. Короткий ответ — полнорационным комбикормом для своего возраста, а не смесью зерна «как у бабушки».</p>",
                "<h2>Что значит «полнорационный»</h2>",
                "<p>Полнорационный комбикорм — это весь рацион в одной миске: зерно (обычно пшеница и кукуруза), белковые компоненты (шрот или жмых подсолнечника и сои, иногда рыбная мука), мел или известняк для кальция, соль и премикс витаминов и минералов. Зерно само по себе даёт энергию, но в нём мало белка и кальция, поэтому несушка на одном зерне быстро начинает нестись хуже и терять перо.</p>",
                photo("chicken-feeds", "Женщина кормит кур во дворе фермы, куры собрались у её ног", "ru"),
                "<h2>Маркировка ПК по ГОСТ</h2>",
                "<p>В России полнорационные комбикорма для птицы выпускаются по <strong>ГОСТ 18221-2018</strong>. На мешке пишут код: ПК-1 — для кур-несушек, остальные номера — для молодняка и других видов птицы. Производители часто делят ПК-1 на <strong>ПК 1-1</strong> (несушки примерно с 21 до 45 недель) и <strong>ПК 1-2</strong> (старше 45 недель). Возрастные рамки и состав у разных заводов отличаются, поэтому верьте этикетке конкретного мешка, а не таблице из интернета.</p>",
                "<h2>На что смотреть на этикетке</h2>",
                "<table><thead><tr><th>Показатель</th><th>Для несушки</th><th>Зачем</th></tr></thead><tbody>"
                "<tr><td>Сырой протеин</td><td>около 16%</td><td>белок на яйцо и перо; у кормов «эконом» бывает меньше 15%</td></tr>"
                "<tr><td>Кальций</td><td>заметно выше, чем у корма для молодняка</td><td>скорлупа; без кальция яйца тонкие или без скорлупы</td></tr>"
                "<tr><td>Клетчатка</td><td>умеренно, около 5%</td><td>много клетчатки — меньше питательности</td></tr>"
                "<tr><td>Для кого и возраст</td><td>несушки, с начала кладки</td><td>стартовый и несушечный корм не взаимозаменяемы</td></tr>"
                "<tr><td>Дата выработки</td><td>свежий, не старше нескольких месяцев</td><td>витамины в премиксе со временем разрушаются</td></tr>"
                "</tbody></table>",
                "<p class=\"fine\">Цифра 16% белка — ориентир из американских справочников для несушек (University of Kentucky, Poultry Extension); российские ГОСТ-нормы по отдельным маркам указаны в самом стандарте и на этикетке.</p>",
                "<h2>Норма в день</h2>",
                "<p>Взрослая несушка съедает около <strong>110–120 г</strong> комбикорма в сутки. Шесть кур — примерно 700 г в день, около 20 кг в месяц. Крупным породам, птицам в линьку и зимой на улице нужно больше; курам на хорошем выгуле с травой — меньше. Удобно посчитать на своей стае в нашем <a href=\"/ru/kalkulyator-korma-dlya-pticy/\">калькуляторе корма</a>. Лакомства, зелень и остатки со стола — не больше 10% рациона, иначе куры наедаются «вкусным» и не добирают белка.</p>",
                yard("peachick-bowl", "Молодая птица клюёт корм из миски на полу в квартире", "ru"),
                "<h2>Цыплята, молодки, петухи</h2>",
                "<ul><li><strong>Цыплята</strong> — стартовый корм (в нём больше белка, мало кальция) с первого дня; подробно по неделям в гайде <a href=\"/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/\">уход за цыплятами</a>.</li>"
                "<li><strong>Молодки</strong> — ростовой корм до начала кладки; несушечный корм с кальцием раньше времени не нужен.</li>"
                "<li><strong>Петухи</strong> в смешанной стае обычно едят тот же корм. Кальция в нём для петуха больше, чем нужно, поэтому, если есть выбор, берут универсальный корм, а ракушку ставят несушкам отдельно.</li></ul>",
                "<h2>Как хранить</h2>",
                "<p>Сухо, в закрытой ёмкости, без доступа мышей. Влажный или заплесневелый корм выбрасывайте целиком: плесень может давать токсины. Покупайте столько, сколько стая съест за один-два месяца.</p>",
            ]),
        },
    }
