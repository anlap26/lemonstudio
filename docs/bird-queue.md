# Bird content build queue

Ordered build queue for lemonstudiocy.com bird pages, produced from `docs/bird-keywords.md` (read that first: it explains clusters C01-C25, the language plan, URL architecture, and the fact rules). Generated 2026-12-05.

**598 page ideas** in 25 clusters, scheduled **10 per day over 60 days** starting Sunday 2026-12-06 (day 1). One idea = one topic; the *Langs* column says which language versions to build. Languages in brackets are second-wave translations: build them after the first language shows impressions in Search Console, or when a batch has spare capacity.

Priority mix: High 218, Med 215, Low 165. Priority is a judgement from the reasoning in the keywords doc (fit with what already ranks, question-style intent, our first-hand expertise, low competition), **not** from search volumes. No volume numbers appear anywhere: the sources used (Google autocomplete, Search Console at 20 impressions total) do not give them.

## How the daily routine should use this file

1. Take the next unchecked day. Build the 10 pages in the listed order. If a **Day 00** / **Day 00b** priority insert sits after Day 2, do that before Day 3. If a page needs facts that are not already on the site, cite a primary source (extension service, veterinary manual, WOAH, BirdLife) in the page's Sources section, as the existing food pages do. Never invent numbers, prices, vets, shops, or photos.
2. Build type codes:
   - **T-FOOD**: add the food to `tools/food_data_batch4.py` (same fields as `food_data_batch3.py`) plus the four/five translation blocks in `tools/i18n/foods_<lang>.txt`; run `python3 tools/build_pages.py`. The pipeline already makes hreflang, sitemap, OG and Pinterest images.
   - **T-SPECIES-FOOD (new)**: needs a one-time template: copy `build_food` into `tools/build_species_pages.py` with a species column set and a different URL silo. Build the template on its first day in the queue, then reuse it.
   - **T-GUIDE**: handwritten page from `guides/can-birds-eat-eggshells/index.html` (head, JSON-LD graph, breadcrumb, FAQ, sources, share bar, support card). Put it where the *Slug* column says.
   - **T-TOOL**: static page plus a small ES module in `js/`, `WebApplication` JSON-LD, HowTo and FAQ blocks. See `/egg-candling-chart/` (built) as the model.
   - **T-LOCAL (research real data)**: research first, publish only verified facts with a source link and a "last checked" date. Max one per day.
   - **T-HUB**: build when 5 or more child pages exist; list them as `ItemList`.
   - **T-GUIDE (ru-original)**: write in Russian first (natural wording, not a translation), slug transliterated in Latin, then English twin only if the topic has one.
3. Every page: schema.org (`Article` or `HowTo`/`WebApplication` per the Schema column, plus `FAQPage` and `BreadcrumbList`), a `keywords` meta tag from the primary query plus 8-15 variants, `hreflang` between all live versions, canonical, sitemap entry, a visible photo with descriptive alt text, a vertical Pinterest image (`assets/pin/<slug>.jpg`), OG image, internal links to the cluster hub and 3 sibling pages.
4. Commit with `[skip-social]` unless the page is meant to be announced. Tick the box below, with the commit hash.
5. After 14 days, re-run the Search Console query (page and query, 28 days) and move pages that already show impressions in the left-over languages up the queue.

**Hard rules.** Veterinary topics (C05 to C08) are general care information, never diagnosis or dosing; every one gets a "see an avian vet" box. 'Peacock' queries are polluted by the Peacock TV app, so titles say peafowl or peacock bird. Photos are real photos from the yard (see `tools/social-src/` and `/workspace/birds_20` set) or properly licensed; no generated images. Cyprus-local pages state only verified facts.

## Queue

Columns: ID, build slug (relative to `https://lemonstudiocy.com/`), page idea, primary query (en / ru; autocomplete-derived wording), langs, schema, build type, priority, notes.


### Day 1 (2026-12-06)

Published 6 December 2026: en+ru guides, kiwi in en/de/es/pt/fr. Commit c91c4c8.

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [x] | 01.01 | C10 | How to candle eggs step by step | `/incubation/how-to-candle-eggs/` | how to candle eggs | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High | HowTo; link tool |
| [x] | 01.02 | C07 | Peacock losing feathers: molt or problem? | `/peafowl/health/peacock-losing-feathers/` | peacock feathers fall / линька павлина | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High | When tail drops, how long regrowth takes; own-yard photos |
| [x] | 01.03 | C13 | Peafowl colors and varieties: Indian blue, white, black-shouldered, pied, cameo (photo guide) | `/peafowl/peafowl-colors-and-varieties/` | peacock colors / павлины виды | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High | Image search: use own photos of Pava; alt text with species/color/age |
| [x] | 01.04 | C17 | How long do peacocks live? Wild vs captivity | `/peafowl/how-long-do-peacocks-live/` | how long do peacocks live / сколько живут павлины | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High | Warning: 'peacock' queries are polluted by the Peacock TV app; use 'peafowl'/'peacock bird' in titles and add 'bird' context |
| [x] | 01.05 | C01 | Can chickens and peafowl eat kiwi? | `/can-chickens-and-peacocks-eat-kiwi/` | can chickens eat kiwi | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Kiwi skin and kiwi fruit both in autocomplete for 12 species |
| [x] | 01.06 | C05 | Why is my chicken sneezing? | `/chickens/why-is-my-chicken-sneezing/` | why is my chicken sneezing / чихает курица | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Autocomplete in en and ru; respiratory causes, when to see a vet |
| [x] | 01.07 | C09 | Why chickens stop laying eggs: 12 causes | `/eggs/why-chickens-stop-laying-eggs/` | hens stopped laying / куры не несутся | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Seasonal, molt, age, stress, mites |
| [x] | 01.08 | C11 | Incubator temperature and humidity by species (table) | `/incubation/incubator-temperature-and-humidity-by-species/` | incubator temperature chicken eggs / температура в инкубаторе | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Complements the by-species period guide |
| [x] | 01.09 | C15 | Baby chick care week by week (with photos) | `/chickens/baby-chick-care-week-by-week/` | baby chick care week by week / цыплята до месяца | en ru (+de es fr pt) | Article+HowTo+FAQPage | T-GUIDE | High |  |
| [x] | 01.10 | C06 | Chicken diseases and symptoms: illustrated checklist | `/chickens/health/chicken-diseases-and-symptoms/` | chicken diseases and symptoms / болезни кур | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Hub for the health silo |

### Day 2 (2026-12-07)

Published 6 December 2026 (commit 87ae220): 02.01 ru; 02.02, 02.03, 02.06, 02.08, 02.10 en+ru; 02.04, 02.05, 02.07, 02.09 en. Not built yet (second wave): 02.02 el, 02.04/02.05 de es fr, 02.06/02.10 de es fr, 02.09 de fr es el, 02.01 en. Also new: /ru/guides/ hub. 02.04 and 02.05 were built as handwritten guides with an ItemList, not the T-SPECIES-FOOD template; the template is still to do.

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [x] | 02.01 | C25 | Комбикорм для кур: состав, норма, как выбрать | `/ru/kombikorm-dlya-kur-sostav-i-norma/` | комбикорм для кур | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru; links to /feed-calculator/ |
| [x] | 02.02 | C20 | Birds of Cyprus: guide to common and endemic species (photo) | `/cyprus-birds/birds-of-cyprus-complete-list/` | birds of cyprus / птицы кипра / πουλιά κύπρου | en ru el | Article+ItemList+FAQPage | T-GUIDE | High | Endemics: Cyprus wheatear, Cyprus warbler, Cyprus scops owl: verify against BirdLife Cyprus before publishing |
| [x] | 02.03 | C16 | How much space do chickens need? Coop and run | `/chickens/how-much-space-do-chickens-need/` | how much space do chickens need | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [x] | 02.04 | C02 | Can ducks and geese eat...? Hub: waterfowl food list | `/ducks-geese/what-can-ducks-and-geese-eat/` | can ducks eat | en de es fr (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High | Autocomplete for ducks shows the longest food lists of any poultry species |
| [x] | 02.05 | C03 | What can budgies eat? Safe and unsafe food list | `/pet-birds/what-can-budgies-eat/` | what do budgies eat | en de es fr (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High | Pet-bird food queries are the biggest food family in the autocomplete |
| [x] | 02.06 | C08 | Why is my budgie puffed up or fluffed up? | `/pet-birds/health/budgie-puffed-up-fluffed/` | why is my budgie puffed up / почему волнистый попугай надувается | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [x] | 02.07 | C12 | Buff Orpington chicken: profile, eggs, temperament | `/chickens/breeds/orpington/` | buff orpington chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | High |  |
| [x] | 02.08 | C22 | Feed amount calculator by species and age (extends /feed-calculator/) | `/feed-amount-calculator-by-species/` | chicken feed calculator / сколько корма нужно курам | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Existing /feed-calculator/ covers chicken and peafowl; add ducks/quail/turkeys + ru |
| [x] | 02.09 | C19 | How to feed wild birds: what, when, where | `/wild-birds/how-to-feed-wild-birds/` | how to feed wild birds | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | High | Greek version only where garden-bird query exists locally |
| [x] | 02.10 | C18 | Budgie care guide: cage, diet, vet, daily routine | `/pet-birds/budgie-care-guide/` | budgie care / волнистый попугай уход | en ru de es fr | Article+FAQPage+HowTo | T-GUIDE | High |  |


### Day 00 (do next, before Day 3) — 2026-12-07

Priority insert from the 6 Dec 2026 Search Console and autocomplete gap pass (commit b29d45a). Do this before Day 3. Items already queued or already live with no ranking gap were skipped: onion, garlic, avocado and potato (live pages); pumpkin and pumpkin seeds (live); rice and pasta (live); cheese and yogurt (live); cherries (live); corn on the cob and popcorn (live, cob is already on the corn page); watermelon rind (33.02); peachick starter (19.03, 19.08); turkey, quail and pigeon food lists (54.08, 29.06, 31.01); chicken cat and dog food (live); duck and goose bread (04.08, 12.03).

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 00.01 | C01 | Refresh: can chickens and peafowl eat chocolate? (add "is chocolate bad for chickens") | `/can-chickens-and-peacocks-eat-chocolate/` | is chocolate bad for chickens | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place, do not create a new slug. GSC: query pos. 58, page pos. 26.8; add the "bad for" wording to title, FAQ and keywords. |
| [ ] | 00.02 | C01 | Refresh: are mealworms safe for chickens? (live vs dried) | `/can-chickens-and-peacocks-eat-mealworms/` | are mealworms safe for chickens | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place. GSC pos. 45.5; the page already covers live vs dried, but keywords use "is mealworms safe"; tighten for this query. |
| [ ] | 00.03 | C01 | Can chickens and peafowl eat honeydew melon? | `/can-chickens-and-peacocks-eat-honeydew/` | can chickens eat honeydew | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | New page. Distinct from honey and from cantaloupe or watermelon. Move honeydew keywords off the honey page. |
| [ ] | 00.04 | C01 | Refresh honey page: honeycomb and raw honey | `/can-chickens-and-peacocks-eat-honey/` | can chickens eat honeycomb | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place. Cover honeycomb raw; remove honeydew-melon keywords (see 00.03). |
| [ ] | 00.05 | C02 | Can geese eat cat and dog food? | `/ducks-geese/can-geese-eat-cat-and-dog-food/` | can geese eat cat food | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | GSC query. Chicken cat- and dog-food pages already exist; the ducks version is 54.09. |
| [ ] | 00.06 | C01 | Refresh: foods toxic to birds / what can birds not eat | `/guides/foods-toxic-to-birds/` | what can birds not eat | en (+de es fr pt ru) | Article+FAQPage | T-GUIDE | High | EXISTING PAGE — refresh in place, do not create a new slug. GSC pos. 80; add keywords and a clear "what can birds not eat" heading. The page currently has no keywords meta. |
| [ ] | 00.07 | C01 | Refresh cauliflower (and de/fr greens) for cauliflower leaves | `/can-chickens-and-peacocks-eat-cauliflower/` | peut on donner des feuilles de chou fleur aux poules | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place, especially the fr and de versions. GSC fr pos. 39.5. Broccoli, celery and spinach pages already exist and rank better (de pos. 6–10); give those a keyword pass only. |
| [ ] | 00.08 | C01 | Refresh peppers page for German "Paprika" queries | `/can-chickens-and-peacocks-eat-peppers/` | dürfen hühner paprika essen | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place (de slug is already `/de/duerfen-huehner-und-pfauen-paprika-essen/`). GSC de pos. 17; strengthen title, FAQ and body for sweet pepper and paprika. |
| [ ] | 00.09 | C01 | Refresh: can chickens and peafowl eat bread? | `/can-chickens-and-peacocks-eat-bread/` | can peacocks eat bread | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | EXISTING PAGE — refresh in place. GSC: query pos. 11.6, page pos. 13.4. Duck and goose bread pages are already queued (04.08, 12.03). |
| [ ] | 00.10 | C02 | Can swans eat bread? | `/ducks-geese/can-swans-eat-bread/` | can swans eat bread | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Not queued. Pair with the duck and goose bread pages. |

### Day 00b (do after Day 00, before Day 3) — 2026-12-08

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 00.11 | C02 | What can guinea fowl eat? Food list | `/guinea-fowl/what-can-guinea-fowl-eat/` | what can guinea fowl eat | en de fr es (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High | Turkey, quail and pigeon food-list pages are already queued (54.08, 29.06, 31.01). |
| [ ] | 00.12 | C16 | Winter feeding for chickens and peafowl | `/feeding/winter-feeding-chickens-and-peafowl/` | what to feed chickens in winter | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Distinct from 28.01 (keeping chickens warm) and 27.05 (peafowl cold tolerance). Warm mash, calories, grit, water, oatmeal. |
| [ ] | 00.13 | C14 | What to feed a laying peahen (layer feed) | `/peafowl/what-to-feed-a-laying-peahen/` | what to feed a laying peahen | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High | Layer ration vs grower; calcium. Not the same as 19.03/19.08 (peachick starter, already queued). |
| [ ] | 00.14 | C01 | Can chickens and peafowl eat coconut? | `/can-chickens-and-peacocks-eat-coconut/` | can chickens eat coconut | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Not on the general nuts page. Cover flesh, water, oil, flour and desiccated coconut. |
| [ ] | 00.15 | C01 | Can chickens and peafowl eat almonds? | `/can-chickens-and-peacocks-eat-almonds/` | can chickens eat almonds | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Mentioned on the nuts page but has no dedicated article. Bitter vs sweet; cyanide in bitter almonds. |
| [ ] | 00.16 | C01 | Can chickens and peafowl eat cashews? | `/can-chickens-and-peacocks-eat-cashews/` | can chickens eat cashews | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Mentioned once on the nuts page; no dedicated article. Raw vs roasted; salt and oil. |
| [ ] | 00.17 | C01 | Russian versions of the 58 older chicken and peafowl food pages | `/ru/mozhno-li-kuram-i-pavlinam-est-*/` | можно ли курам есть | ru | Article+FAQPage | T-FOOD | High | Batch of 58, may span several days. The 10 batch-5 foods (b29d45a) already have ru. Reuse tools/i18n and the ru slugify in build_pages.py; add the set to the /ru/guides/ hub. |

### Day 3 (2026-12-08)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 03.01 | C23 | Meet Pava: a peahen hatched in an apartment in Cyprus (photo story) | `/flock/meet-pava-the-peahen/` | pava peahen | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | High | Brand hook; own photos |
| [ ] | 03.02 | C21 | Avian and exotic vets in Cyprus (by city) | `/cyprus/avian-vets-in-cyprus/` | avian vet cyprus / ветеринар для птиц кипр / κτηνίατρος πουλιών κύπρος | en ru el | Article+ItemList+FAQPage | T-LOCAL (research real data) | High | DATA TASK: only vets whose pages/phones are verified; LocalBusiness items; no invented ratings |
| [ ] | 03.03 | C04 | What can wild birds eat? Feeding guide and food list | `/wild-birds/what-can-wild-birds-eat/` | what do wild birds eat | en de fr es el (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High | Hub for garden-bird feeding |
| [x] | 03.04 | C01 | Can chickens and peafowl eat quinoa? | `/can-chickens-and-peacocks-eat-quinoa/` | can chickens eat quinoa | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Raw vs cooked; saponins; in autocomplete for 12 species | <!-- b29d45a -->
| [ ] | 03.05 | C10 | Bad eggs when candling: blood ring, quitters, clears | `/incubation/what-do-bad-eggs-look-like-candling/` | egg candling chart bad eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Image page |
| [ ] | 03.06 | C07 | Peacock molting calendar: when and how long | `/peafowl/health/peacock-molting-calendar/` | peacock molting season | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High | Cyprus climate notes from own flock |
| [ ] | 03.07 | C13 | Indian blue peafowl: size, voice, care | `/peafowl/indian-blue-peafowl/` | indian blue peafowl | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 03.08 | C17 | Why do peacocks scream (and at night)? | `/peafowl/why-do-peacocks-scream/` | why do peacocks scream / почему павлин кричит | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [x] | 03.09 | C01 | Can chickens and peafowl eat honey? | `/can-chickens-and-peacocks-eat-honey/` | can chickens eat honey | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Already in the food checker but has no article page | <!-- b29d45a -->
| [ ] | 03.10 | C05 | Chicken wheezing, gurgling or gasping: causes | `/chickens/chicken-wheezing-gasping/` | chicken sneezing and gasping for air / хрипит курица | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |

### Day 4 (2026-12-09)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 04.01 | C09 | When do chickens start laying eggs? | `/eggs/when-do-chickens-start-laying/` | when do chickens start laying eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 04.02 | C11 | Chicken egg incubation day by day: what to do each day | `/incubation/chicken-egg-incubation-day-by-day/` | incubation chicken eggs day by day / инкубация куриных яиц | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 04.03 | C15 | Chick growth chart by week (pictures) | `/chickens/chick-growth-chart-by-week/` | chick growth chart by week pictures | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 04.04 | C06 | Chicken mites vs lice: how to tell and treat | `/chickens/health/chicken-mites-vs-lice/` | chicken mites vs lice / клещи у кур | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 04.05 | C25 | Чем кормить кур зимой: рацион и добавки | `/ru/chem-kormit-kur-zimoj/` | чем кормить кур зимой | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High |  |
| [ ] | 04.06 | C20 | Flamingos in Cyprus: where and when to see them | `/cyprus-birds/flamingos-in-cyprus/` | flamingos cyprus / фламинго кипр / φλαμίνγκο κύπρος | en ru el | Article+FAQPage | T-GUIDE | High | Autocomplete in en, ru, el; Larnaca and Akrotiri salt lakes; verify seasons with BirdLife Cyprus |
| [ ] | 04.07 | C16 | Chicken coop size calculator (TOOL) | `/chicken-coop-size-calculator/` | chicken coop size calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | High |  |
| [ ] | 04.08 | C02 | Can ducks eat bread? | `/ducks-geese/can-ducks-eat-bread/` | can ducks eat bread | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Top duck food myth; link wild-bird-feeding guide |
| [ ] | 04.09 | C03 | What can parrots eat? Safe and unsafe food list | `/pet-birds/what-can-parrots-eat/` | what do parrots eat | en de es fr (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High |  |
| [ ] | 04.10 | C08 | Why is my budgie shaking? | `/pet-birds/health/budgie-shaking-or-trembling/` | why is my budgie shaking / почему попугай дрожит | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |

### Day 5 (2026-12-10)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 05.01 | C12 | Rhode Island Red chicken: profile, eggs, temperament | `/chickens/breeds/rhode-island-red/` | rhode island red chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 05.02 | C22 | Egg production calculator: flock size, age, season | `/egg-production-calculator/` | chicken egg production calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Link magnet; show assumptions |
| [ ] | 05.03 | C19 | What not to feed wild birds | `/wild-birds/what-not-to-feed-wild-birds/` | what not to feed birds | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | High | Greek version only where garden-bird query exists locally |
| [ ] | 05.04 | C18 | Budgie cage size and setup | `/pet-birds/budgie-cage-size/` | budgie cage | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 05.05 | C23 | From our flock: Pava and Hen week by week (photo timeline) | `/flock/from-our-flock-photo-timeline/` | peahen growth stages | en ru (+de fr es) | Article+ImageGallery+FAQPage | T-GUIDE (own photos) | High | Image-search magnet; alt text per photo |
| [ ] | 05.06 | C21 | Where to buy chickens, chicks and hatching eggs in Cyprus | `/cyprus/where-to-buy-chickens-in-cyprus/` | buy chickens cyprus / купить кур кипр | en ru el | Article+ItemList+FAQPage | T-LOCAL (research real data) | High | DATA TASK; check legal rules first; no listing of private sellers without consent |
| [ ] | 05.07 | C04 | Can wild birds eat bread? | `/wild-birds/can-wild-birds-eat-bread/` | can wild birds eat bread | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [x] | 05.08 | C01 | Can chickens and peafowl eat mushrooms? | `/can-chickens-and-peacocks-eat-mushrooms/` | can chickens eat mushrooms | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Wild vs store-bought; checker has 'mushroom' as danger entry | <!-- b29d45a -->
| [ ] | 05.09 | C10 | Chicken embryo development day by day (21 days) | `/incubation/chicken-egg-development-day-by-day/` | chicken egg development day by day | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Photos only if own/licensed |
| [ ] | 05.10 | C07 | Peafowl diseases: complete list with symptoms | `/peafowl/health/peafowl-diseases-list/` | peafowl diseases / болезни павлинов | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High |  |

### Day 6 (2026-12-11)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 06.01 | C13 | White peacock: albino or leucistic? | `/peafowl/white-peacock/` | white peacock / белый павлин | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 06.02 | C17 | Why do peacocks spread their feathers? | `/peafowl/why-do-peacocks-spread-their-feathers/` | why do peacocks spread their feathers / почему павлины распускают хвост | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 06.03 | C01 | Can chickens and peafowl eat eggplant? | `/can-chickens-and-peacocks-eat-eggplant/` | can chickens eat eggplant | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Nightshade question; raw eggplant autocomplete |
| [ ] | 06.04 | C05 | Chicken limping: causes and what to do | `/chickens/chicken-limping/` | my chicken is limping | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Bumblefoot, Marek's, injury |
| [ ] | 06.05 | C09 | How many eggs does a chicken lay: per day, week, year | `/eggs/how-many-eggs-does-a-chicken-lay/` | how many eggs does a chicken lay / сколько яиц несет курица | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Breed table |
| [ ] | 06.06 | C11 | Duck egg incubation: 28 days, humidity, candling | `/incubation/duck-egg-incubation-guide/` | duck egg incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 06.07 | C15 | Brooder temperature by week (°C and °F) | `/chickens/brooder-temperature-by-week/` | chick brooder temperature by week | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 06.08 | C06 | Red mites in the coop: find, treat, prevent | `/chickens/health/red-mites-in-chicken-coop/` | red mites chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Cyprus heat = mite season; own-yard angle |
| [ ] | 06.09 | C25 | Чем кормить цыплят в первые дни и по неделям | `/ru/chem-kormit-cyplyat-v-pervye-dni/` | чем кормить цыплят в первые дни | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru |
| [ ] | 06.10 | C20 | Larnaca Salt Lake: flamingo season and visiting tips | `/cyprus-birds/larnaca-salt-lake-flamingos/` | larnaca salt lake flamingos / фламинго ларнака / φλαμίνγκο λάρνακα | en ru el | Article+FAQPage | T-GUIDE | High | Hub for local intent |

### Day 7 (2026-12-12)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 07.01 | C16 | How to predator-proof a coop or run | `/chickens/how-to-predator-proof-a-coop/` | how to protect chickens | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 07.02 | C02 | Can ducks eat grapes? | `/ducks-geese/can-ducks-eat-grapes/` | can ducks eat grapes | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 07.03 | C03 | What can cockatiels eat? Safe and unsafe food list | `/pet-birds/what-can-cockatiels-eat/` | what do cockatiels eat | en de es fr (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | High |  |
| [ ] | 07.04 | C08 | Budgie standing on one leg: normal or not? | `/pet-birds/health/budgie-standing-on-one-leg/` | why do budgies stand on one leg / сидит на одной лапке | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 07.05 | C12 | Australorp chicken: profile, eggs, temperament | `/chickens/breeds/australorp/` | australorp chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 07.06 | C22 | Chicken age calculator: hatch date → age, laying stage, human-years | `/chicken-age-calculator/` | chicken age calculator / калькулятор возраста курицы | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Autocomplete en + ru |
| [ ] | 07.07 | C19 | Helping wild birds in hot weather | `/wild-birds/feeding-wild-birds-in-hot-weather/` | birds in hot weather | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | High | Greek version only where garden-bird query exists locally |
| [ ] | 07.08 | C18 | Budgie sounds and body language | `/pet-birds/budgie-sounds-and-body-language/` | budgie sounds | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 07.09 | C23 | Peachick photo gallery by age (day 1 to 12 weeks) | `/flock/peachick-photo-gallery/` | peachick pictures | en ru (+de fr es) | Article+ImageGallery+FAQPage | T-GUIDE (own photos) | High | Image search; Pinterest vertical pins |
| [ ] | 07.10 | C21 | Buying peafowl in Cyprus: rules, breeders, prices to expect | `/cyprus/where-to-buy-peafowl-in-cyprus/` | buy peacock cyprus / павлин купить кипр | en ru el | Article+ItemList+FAQPage | T-LOCAL (research real data) | High | No local volume known; use cautiously; link price guide |

### Day 8 (2026-12-13)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 08.01 | C24 | Chickens hub: care, health, eggs, breeds | `/chickens/` | backyard chickens | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 08.02 | C04 | Can wild birds eat rice? | `/wild-birds/can-wild-birds-eat-rice/` | can wild birds eat rice | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 08.03 | C01 | Can chickens and peafowl eat lemons and citrus peel? | `/can-chickens-and-peacocks-eat-lemons/` | can chickens eat lemons | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Checker has 'citrus' but no page; also oranges page exists, link to it |
| [ ] | 08.04 | C10 | Peafowl egg development day by day (28 days) | `/incubation/peafowl-egg-development-day-by-day/` | peafowl incubation / инкубация павлиньих яиц | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Own-yard incubator photos |
| [ ] | 08.05 | C07 | Blackhead (histomoniasis) in peafowl | `/peafowl/health/blackhead-in-peafowl/` | blackhead peafowl | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High | Chickens carry it: main reason not to mix; cite vet sources |
| [ ] | 08.06 | C13 | Peahen vs peacock: how to tell the difference (photos) | `/peafowl/peahen-vs-peacock/` | peahen vs peacock / павлин и павиха | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 08.07 | C17 | Can peacocks fly? How high and how far | `/peafowl/do-peacocks-fly/` | can peacocks fly / павлин летает | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [x] | 08.08 | C01 | Can chickens and peafowl eat jalapenos and hot peppers? | `/can-chickens-and-peacocks-eat-jalapenos/` | can chickens eat jalapenos | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Capsaicin myth; jalapeno seeds / plants variants | <!-- b29d45a -->
| [ ] | 08.09 | C05 | Lethargic, fluffed-up or sitting chicken | `/chickens/chicken-lethargic-puffed-up/` | my chicken is lethargic | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 08.10 | C09 | How many eggs does a peahen lay? | `/eggs/how-many-eggs-does-a-peahen-lay/` | how many eggs does a peahen lay / сколько яиц несет павлин | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Own-yard data; the autocomplete shows 5 variants |

### Day 9 (2026-12-14)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 09.01 | C24 | Peafowl hub: care, health, breeds, facts | `/peafowl/` | peafowl care | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 09.02 | C11 | Quail egg incubation: 17-18 days | `/incubation/quail-egg-incubation-guide/` | quail egg incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 09.03 | C15 | How to set up a brooder at home | `/chickens/how-to-set-up-a-brooder/` | how to raise chicks | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 09.04 | C06 | Coccidiosis in chickens: signs and prevention | `/chickens/health/coccidiosis-in-chickens/` | chicken symptoms coccidiosis / кокцидиоз | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 09.05 | C25 | Чем кормить павлинов в домашних условиях и птенцов | `/ru/chem-kormit-pavlinov-v-domashnih-usloviyah/` | чем кормить павлинов в домашних условиях | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Own-yard credibility; autocomplete ru |
| [ ] | 09.06 | C20 | Akrotiri Salt Lake near Limassol: birdwatching | `/cyprus-birds/akrotiri-salt-lake-birdwatching/` | akrotiri salt lake birds | en ru el | Article+FAQPage | T-GUIDE | High | Close to Kelli's home: first-hand photos possible |
| [ ] | 09.07 | C16 | Keeping chickens and peafowl cool in summer | `/chickens/keeping-chickens-cool-in-summer/` | chickens in hot weather | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 09.08 | C02 | Can ducks eat duck feed niacin? | `/ducks-geese/can-ducks-eat-duck-feed-niacin/` | can ducks eat chicken feed | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Niacin: chicken feed vs duck feed |
| [ ] | 09.09 | C03 | Can budgies eat bananas? | `/pet-birds/can-budgies-eat-bananas/` | can budgies eat bananas | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Budgie/parakeet wording: also target 'parakeets' |
| [ ] | 09.10 | C08 | Budgie panting or breathing fast | `/pet-birds/health/budgie-panting-breathing-fast/` | why is my budgie panting | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |

### Day 10 (2026-12-15)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 10.01 | C24 | Pet birds hub: budgies, parrots, cockatiels | `/pet-birds/` | pet bird care | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 10.02 | C12 | Silkie chicken: profile, eggs, temperament | `/chickens/breeds/silkie/` | silkie chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | High | Competitor sitemap (thehappychickencoop) has many single-breed profiles: breed pages are a crowded but evergreen format. Our edge: own photos where we have the breed; otherwise rank on comparison tables |
| [ ] | 10.03 | C22 | Pet bird food safety checker (budgie, parrot, cockatiel) | `/pet-bird-food-safety-checker/` | can budgies eat | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Reuse the existing /feeding/ checker data model; high cross-link value with C03 |
| [ ] | 10.04 | C19 | Injured wild bird: first aid and who to call | `/wild-birds/injured-wild-bird-first-aid/` | injured bird | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | High | Greek version only where garden-bird query exists locally |
| [ ] | 10.05 | C18 | How to teach a budgie to talk | `/pet-birds/how-to-teach-a-budgie-to-talk/` | budgies talking | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 10.06 | C21 | Keeping chickens in Cyprus: rules, neighbours, registration | `/cyprus/keeping-chickens-in-cyprus-rules/` | keeping chickens cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | High | Must cite official Cyprus Veterinary Services / municipality sources; do not guess |
| [ ] | 10.07 | C04 | Can wild birds eat peanuts? | `/wild-birds/can-wild-birds-eat-peanuts/` | can wild birds eat peanuts | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 10.08 | C01 | Can chickens and peafowl eat french fries and fried potatoes? | `/can-chickens-and-peacocks-eat-french-fries/` | can chickens eat french fries | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Fried foods + salt |
| [ ] | 10.09 | C10 | Chicken eggs not hatching on day 21: what to do | `/incubation/eggs-not-hatching-day-21/` | eggs not hatching day 21 / не вылупляются цыплята | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 10.10 | C07 | Peafowl in heat: shade, water, signs of stress | `/peafowl/health/peafowl-in-hot-climate/` | peacock heat | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High | Own Cyprus experience |

### Day 11 (2026-12-16)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 11.01 | C24 | Birds in Cyprus hub | `/cyprus-birds/` | birds in cyprus | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 11.02 | C13 | How to tell if a peachick is male or female | `/peafowl/how-to-sex-peachicks/` | how to tell if a baby peacock is male or female / как определить пол павлина | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 11.03 | C17 | Do peacock feathers fall out and grow back? | `/peafowl/do-peacock-feathers-grow-back/` | do peacock feathers fall out | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 11.04 | C01 | Can chickens and peafowl eat olives? | `/can-chickens-and-peacocks-eat-olives/` | can chickens eat olives | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Cyprus local hook: olives grow everywhere; salt in brined olives |
| [ ] | 11.05 | C05 | Why is my chicken losing feathers? | `/chickens/chicken-losing-feathers/` | why is my chicken losing feathers / почему у курицы выпадают перья | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Molt vs mites vs pecking; links to molting guide |
| [ ] | 11.06 | C09 | Do peacocks lay eggs? (peahens do) | `/eggs/do-peacocks-lay-eggs/` | do peacocks lay eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Short-answer query; high snippet potential |
| [ ] | 11.07 | C11 | Chicken hatch date calculator (landing view of /incubation/) | `/chicken-hatch-date-calculator/` | chicken hatch date calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Existing /incubation/ is pos 53 for 'incubation calculator': add dedicated species landing views + retitle |
| [ ] | 11.08 | C15 | Pullet or cockerel? How to tell at 2, 4, 8 weeks | `/chickens/how-to-tell-pullet-from-cockerel/` | how to tell if a chicken is male or female / как определить пол цыпленка | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 11.09 | C06 | Egg bound chicken: signs, warm bath, when to call a vet | `/chickens/health/egg-bound-chicken/` | egg bound chicken treatment | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High | HowTo; high urgency intent |
| [ ] | 11.10 | C25 | Куры клюют друг друга до крови: причины и что делать | `/ru/kury-klyuyut-drug-druga/` | куры клюют друг друга что делать | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru |

### Day 12 (2026-12-17)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 12.01 | C20 | Bird watching in Cyprus: best places by season | `/cyprus-birds/bird-watching-in-cyprus-best-places/` | bird watching cyprus | en ru el | Article+FAQPage | T-GUIDE | High | Autocomplete: map, sites, Paphos |
| [ ] | 12.02 | C16 | Peafowl enclosure: size, height, roost, roof | `/peafowl/peafowl-enclosure-size-and-design/` | peacock enclosure / вольер для павлинов | en ru (+de es fr pt) | Article+HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 12.03 | C02 | Can geese eat bread? | `/ducks-geese/can-geese-eat-bread/` | can geese eat bread | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 12.04 | C03 | Can budgies eat grapes? | `/pet-birds/can-budgies-eat-grapes/` | can budgies eat grapes | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 12.05 | C08 | Budgie sneezing: when to worry | `/pet-birds/health/budgie-sneezing/` | why is my budgie sneezing / попугай чихает | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 12.06 | C12 | Easter Egger and Ameraucana chicken: profile, eggs, temperament | `/chickens/breeds/easter-egger/` | easter egger and ameraucana chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 12.07 | C19 | Fledgling or nestling? Should you pick it up? | `/wild-birds/fledgling-vs-nestling/` | что делать если нашел птенца | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | High | Greek version only where garden-bird query exists locally |
| [ ] | 12.08 | C18 | How to tame a budgie or parrot | `/pet-birds/how-to-tame-a-budgie/` | how to tame a parrot / как приручить попугая | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 12.09 | C21 | Found an injured bird in Cyprus: who to call | `/cyprus/injured-or-found-bird-in-cyprus/` | found bird cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | High | Real organisations and numbers only; verify |
| [ ] | 12.10 | C24 | Incubation hub: calculators, charts, troubleshooting | `/incubation/guides/` | incubation | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |

### Day 13 (2026-12-18)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 13.01 | C01 | Can chickens and peafowl eat meat, ham and chicken meat? | `/can-chickens-and-peacocks-eat-meat/` | can chickens eat chicken meat | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Strong curiosity query: 'can chickens eat chicken' |
| [ ] | 13.02 | C10 | Pipped but not hatching: should you help? | `/incubation/how-to-help-a-chick-hatch/` | pipped egg not hatching | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Careful: rule 'do not help' with exceptions |
| [ ] | 13.03 | C07 | Peachick health problems: first 8 weeks | `/peafowl/health/peachick-health-problems/` | sick peachick | en ru (+de fr es) | Article+FAQPage | T-GUIDE | High | Own-yard credibility; HowTo checklist |
| [ ] | 13.04 | C17 | Can you keep a peacock as a pet? | `/peafowl/can-you-keep-a-peacock-as-a-pet/` | pet peacock | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 13.05 | C01 | Can chickens and peafowl eat apple seeds and cores? | `/can-chickens-and-peacocks-eat-apple-seeds/` | can chickens eat apple seeds | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Cyanide-in-seeds worry, high-intent safety question |
| [ ] | 13.06 | C05 | Why is my hen crowing like a rooster? | `/chickens/hen-crowing-like-a-rooster/` | why is my hen crowing like a rooster | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Very high-intent odd-behavior query |
| [x] | 13.07 | C09 | Are peacock eggs edible? Taste and safety (a76d441; built en+ru at /guides/are-peacock-eggs-edible/ and /ru/guides/mozhno-li-est-pavlinie-yaytsa/) | `/eggs/peacock-eggs-edible/` | can you eat peacock eggs / можно ли есть павлинье яйцо | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Autocomplete en+ru |
| [ ] | 13.08 | C11 | Peafowl hatch date calculator | `/peafowl-hatch-date-calculator/` | peafowl incubation calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | High | Own niche |
| [ ] | 13.09 | C15 | Peachick care week by week (own photos) | `/peafowl/peachick-care-week-by-week/` | peachick care / павлинята уход | en ru (+de es fr pt) | Article+HowTo+FAQPage | T-GUIDE | High | Brand hook: own Hen and Pava photos by week |
| [ ] | 13.10 | C06 | Bird flu in backyard flocks: signs and what to do | `/chickens/health/avian-influenza-bird-flu-backyard-flock/` | bird flu chickens / птичий грипп | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Must cite official sources (WOAH, EU/Cyprus Veterinary Services); no medical claims |

### Day 14 (2026-12-19)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 14.01 | C25 | Таблица инкубации яиц разных птиц (куры, утки, гуси, перепела, индюки, павлины) | `/ru/tablica-inkubacii-raznyh-ptic/` | таблица инкубации яиц | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru: separate tables per species |
| [ ] | 14.02 | C20 | Bird migration in Cyprus: spring and autumn calendar | `/cyprus-birds/cyprus-bird-migration-calendar/` | cyprus bird migration / перелетные птицы кипр / μεταναστευτικά πουλιά κύπρος | en ru el | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 14.03 | C16 | Peafowl fencing: height, netting, wing clipping | `/peafowl/peafowl-fence-and-wing-clipping/` | can peacocks fly / павлин летает | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 14.04 | C02 | Can quail eat chicken feed? | `/quail/can-quail-eat-chicken-feed/` | can quail eat chicken feed | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 14.05 | C03 | Can budgies eat apples? | `/pet-birds/can-budgies-eat-apples/` | can budgies eat apples | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 14.06 | C08 | Why is my parrot screaming so much? | `/pet-birds/health/parrot-screaming-too-much/` | why is my parrot screaming so much | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 14.07 | C12 | Best chicken breeds for beginners | `/chickens/breeds/best-chicken-breeds-for-beginners/` | chicken breeds for beginners / лучшие породы кур | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | High |  |
| [ ] | 14.08 | C18 | How long do parrots live? Lifespan by species (table) | `/pet-birds/how-long-do-parrots-live/` | how long do parrots live / сколько живут попугаи | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 14.09 | C24 | All bird tools: calculators and checkers | `/tools/` | bird calculators | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | High | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 14.10 | C01 | Can chickens and peafowl eat cracked corn and scratch grains? | `/can-chickens-and-peacocks-eat-cracked-corn/` | can chickens eat cracked corn | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Scratch grain is a core product search |

### Day 15 (2026-12-20)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 15.01 | C10 | Hatching problems troubleshooting chart | `/incubation/hatching-problems-troubleshooting/` | egg hatching problems | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 15.02 | C17 | How much does a peacock cost? (ownership cost) | `/peafowl/peacock-price-how-much-does-a-peacock-cost/` | how much does a peacock cost / павлин цена | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 15.03 | C01 | Can chickens and peafowl eat apple cider vinegar? | `/can-chickens-and-peacocks-eat-apple-cider-vinegar/` | apple cider vinegar for chickens | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | High | Very common backyard question; evidence summary |
| [ ] | 15.04 | C05 | Pale, purple or black comb on a chicken | `/chickens/pale-comb-chicken/` | why is my hens comb pale | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 15.05 | C09 | Egg colors by chicken breed (chart) | `/eggs/egg-colors-by-chicken-breed/` | chicken egg colors / цвет яиц кур | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Image-heavy; Pinterest |
| [ ] | 15.06 | C11 | How to set up an incubator: first-time checklist | `/incubation/how-to-set-up-an-incubator/` | how to hatch eggs | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 15.07 | C15 | Peachick growth stages: from hatch to first train (photos) | `/peafowl/peachick-growth-stages-photos/` | peachick growth chart / stages of peacock growth | en ru (+de es fr pt) | Article+ImageGallery | T-GUIDE | High | Brand hook: own Hen and Pava photos by week |
| [ ] | 15.08 | C06 | Heat stress in chickens and peafowl | `/chickens/health/heat-stress-in-chickens/` | chickens in hot weather | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Cyprus summer; own-yard credibility |
| [ ] | 15.09 | C25 | Режим инкубации куриных яиц: температура, влажность, переворот | `/ru/rezhim-inkubacii-kurinyh-yaic/` | режим инкубации куриных яиц | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High |  |
| [ ] | 15.10 | C20 | Common garden birds in Cyprus (Limassol, Paphos, Larnaca) | `/cyprus-birds/common-garden-birds-in-cyprus/` | common birds in cyprus / птицы лимассол | en ru el | Article+FAQPage | T-GUIDE | High | ID guide, image alt text |

### Day 16 (2026-12-21)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 16.01 | C16 | Can peacocks live with chickens? (blackhead, space, aggression) | `/peafowl/can-peacocks-live-with-chickens/` | can peacocks live with chickens / павлины и куры вместе | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 16.02 | C02 | Can turkeys eat chicken feed? | `/turkeys/can-turkeys-eat-chicken-feed/` | can turkeys eat chicken feed | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 16.03 | C03 | Can budgies eat cucumbers? | `/pet-birds/can-budgies-eat-cucumbers/` | can budgies eat cucumbers | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 16.04 | C08 | How to tell if a pet bird is sick: 10 signs | `/pet-birds/health/how-to-tell-if-a-bird-is-sick/` | how to tell if a bird is sick | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 16.05 | C12 | Best egg-laying chicken breeds (table) | `/chickens/breeds/best-egg-laying-chickens/` | best egg laying chickens / яйценоскость пород кур | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | High |  |
| [ ] | 16.06 | C18 | Best pet birds for beginners | `/pet-birds/best-pet-birds-for-beginners/` | best pet birds / best pet bird for beginners | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 16.07 | C10 | Incubator humidity: too high, too low, how to fix | `/incubation/incubator-humidity-troubleshooting/` | incubator humidity | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 16.08 | C17 | Why do chickens eat their eggs? | `/chickens/why-do-chickens-eat-their-eggs/` | why do chickens eat their eggs | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 16.09 | C05 | Chicken poop colors and what they mean | `/chickens/chicken-poop-colors/` | chicken poop chart | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Image-friendly; chart |
| [ ] | 16.10 | C09 | Chicken breeds that lay blue and green eggs | `/eggs/chickens-that-lay-blue-eggs/` | blue egg chickens / породы кур с голубыми яйцами | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |

### Day 17 (2026-12-22)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 17.01 | C15 | Peachick brooder temperature and heat lamp | `/peafowl/peachick-brooder-temperature/` | peachick brooder temperature | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Brand hook: own Hen and Pava photos by week |
| [ ] | 17.02 | C06 | Chicken and peafowl first aid kit | `/chickens/health/chicken-first-aid-kit/` | chicken first aid kit | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High | Product-list; affiliate-friendly |
| [ ] | 17.03 | C25 | Понос у кур: цвет помёта и лечение | `/ru/kury-bolezni-chto-delat-pri-ponose/` | болезни кур несушек в домашних условиях | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High |  |
| [ ] | 17.04 | C02 | Can pigeons eat rice? | `/pigeons/can-pigeons-eat-rice/` | can pigeons eat rice | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 17.05 | C03 | Can budgies eat strawberries? | `/pet-birds/can-budgies-eat-strawberries/` | can budgies eat strawberries | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 17.06 | C08 | What to do if a bird ate chocolate, avocado or onion | `/pet-birds/health/what-to-do-if-bird-ate-chocolate/` | what do if bird ate chocolate / попугай съел шоколад | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 17.07 | C12 | Best chicken breeds for hot climates | `/chickens/breeds/best-chickens-for-hot-climates/` | best chickens for hot weather | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | High |  |
| [ ] | 17.08 | C18 | Cockatiel care guide | `/pet-birds/cockatiel-care-guide/` | cockatiel care / корелла уход | en ru de es fr | Article+FAQPage+HowTo | T-GUIDE | High |  |
| [ ] | 17.09 | C10 | Turning eggs: how often, how many days, when to stop | `/incubation/how-to-turn-eggs-in-incubator/` | how often to turn eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 17.10 | C17 | Why do roosters crow (at night too)? | `/chickens/why-do-roosters-crow/` | why do roosters crow / почему петух кукарекает ночью | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |

### Day 18 (2026-12-23)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 18.01 | C05 | How to stop chickens eating eggs | `/chickens/chicken-eating-eggs/` | why do chickens eat their eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Existing eggshell guide covers part; dedicated page for the 'why do chickens eat eggs' family |
| [ ] | 18.02 | C09 | Soft-shelled or shell-less eggs: causes | `/eggs/soft-shelled-eggs/` | soft shell eggs / яйцо без скорлупы | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Calcium, stress, age |
| [ ] | 18.03 | C15 | How to raise peafowl: a beginner's guide | `/peafowl/how-to-raise-peafowl-beginners/` | how to raise peafowl / как разводить павлинов | en ru (+de es fr pt) | Article+HowTo+FAQPage | T-GUIDE | High |  |
| [ ] | 18.04 | C25 | Птицы Кипра: список с фото на русском | `/ru/ptitsy-kipra-spisok-s-foto/` | птицы кипра фото | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru; Russian-speaking diaspora in Cyprus is a natural audience |
| [ ] | 18.05 | C02 | What can baby chicks eat? | `/chicks/what-can-baby-chicks-eat/` | what can baby chicks eat | en de fr es (+ru) | Article+FAQPage | T-GUIDE | High | Week-by-week feeding; treats, grit, water |
| [ ] | 18.06 | C03 | Can budgies eat watermelon? | `/pet-birds/can-budgies-eat-watermelon/` | can budgies eat watermelon | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 18.07 | C08 | Budgie lifespan: how long do budgies live? | `/pet-birds/health/budgie-lifespan-and-aging-signs/` | how long do budgies live / сколько живут волнистые попугаи | en ru de es fr | Article+FAQPage | T-GUIDE | High | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 18.08 | C18 | Bird-proofing your home: Teflon, candles, windows, plants | `/pet-birds/bird-proofing-your-home/` | toxic household items for birds | en ru de es fr | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 18.09 | C10 | Is my egg fertile? Day-7 candling photos | `/incubation/how-to-tell-if-egg-is-fertile-day-7/` | how to tell if egg is fertile | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 18.10 | C17 | How long do chickens live? | `/chickens/how-long-do-chickens-live/` | how long do chickens live / сколько живут куры | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |

### Day 19 (2026-12-24)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 19.01 | C09 | Blood spots in eggs: safe to eat? | `/eggs/blood-spots-in-eggs/` | blood spot egg / кровь в яйце | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 19.02 | C25 | Фламинго на Кипре: когда и где смотреть (Ларнака, Акротири) | `/ru/flamingo-na-kipre-kogda-i-gde/` | фламинго кипр когда | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru |
| [ ] | 19.03 | C02 | What do peachicks eat? | `/peafowl/what-do-peachicks-eat/` | what do peachicks eat | en de fr es (+ru) | Article+FAQPage | T-GUIDE | High | Own-yard expertise: game bird starter, protein %, treats |
| [ ] | 19.04 | C03 | Can budgies eat carrots? | `/pet-birds/can-budgies-eat-carrots/` | can budgies eat carrots | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 19.05 | C17 | When do peacocks lose their tails? Monthly timeline | `/peafowl/why-do-peacocks-lose-tail-feathers-date/` | when do peacocks lose their feathers | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | High |  |
| [ ] | 19.06 | C09 | Egg float test: is my egg fresh? | `/eggs/egg-float-test/` | egg float test / яйцо в воде | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High | HowTo; visuals |
| [ ] | 19.07 | C25 | Ветеринар для птиц на Кипре (русскоговорящие клиники) | `/ru/veterinar-dlya-ptic-na-kipre/` | ветеринар для птиц кипр | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | DATA TASK; verified contacts only |
| [ ] | 19.08 | C02 | Can peachicks eat chicken starter? | `/peafowl/can-peachicks-eat-chicken-starter/` | can peachicks eat chicken starter | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High | Medicated vs unmedicated, protein level |
| [ ] | 19.09 | C03 | Foods and household items toxic to pet birds | `/pet-birds/toxic-foods-for-pet-birds/` | foods toxic to parrots | en de es fr (+ru) | Article+FAQPage | T-GUIDE | High | Teflon/PTFE fumes, avocado, chocolate, candles, plants; use vet-source citations |
| [ ] | 19.10 | C09 | Fertile vs infertile eggs: how to tell | `/eggs/fertile-vs-infertile-eggs/` | fertile vs infertile eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | High | Candling link |

### Day 20 (2026-12-25)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 20.01 | C25 | Нашёл птенца: что делать (ru version of the guide, adds Cyprus contacts) | `/ru/chto-delat-esli-nashel-ptenca/` | нашел птенца что делать | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High | Autocomplete ru, strong seasonal spike |
| [ ] | 20.02 | C03 | Can budgies eat tomatoes? | `/pet-birds/can-budgies-eat-tomatoes/` | can budgies eat tomatoes | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 20.03 | C09 | How to collect and store hatching eggs | `/eggs/how-to-collect-and-store-hatching-eggs/` | how to store hatching eggs | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | High | Incubation funnel |
| [ ] | 20.04 | C25 | Волнистый попугай: уход для начинающих | `/ru/volnistyj-popugaj-uhod-dlya-nachinayushchih/` | волнистый попугай уход | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | High |  |
| [ ] | 20.05 | C03 | Can budgies eat avocado? | `/pet-birds/can-budgies-eat-avocado/` | can budgies eat avocado | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 20.06 | C14 | Duck breeds for beginners: Pekin, Khaki Campbell, Runner, Muscovy | `/ducks-geese/duck-breeds-for-beginners/` | duck breeds / породы уток | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 20.07 | C14 | Keeping ducks in a backyard: space, water, housing | `/ducks-geese/how-to-keep-ducks-backyard/` | duck housing | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 20.08 | C14 | Duck diseases and symptoms (limping, coughing, shaking) | `/ducks-geese/duck-diseases-and-symptoms/` | why is my duck limping | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 20.09 | C23 | Meet Hen: the first chick and the disabled rooster's friend | `/flock/meet-hen/` | hen chick story | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | Med | Brand hook |
| [ ] | 20.10 | C22 | Monthly flock cost calculator (feed, bedding, vet) | `/flock-cost-calculator/` | how much does it cost to keep chickens | en ru (+de es fr pt) | WebApplication | T-TOOL | Med | Parameterised; no invented prices |

### Day 21 (2026-12-26)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 21.01 | C03 | Can parrots eat grapes? | `/pet-birds/can-parrots-eat-grapes/` | can parrots eat grapes | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 21.02 | C03 | Can parrots eat bananas? | `/pet-birds/can-parrots-eat-bananas/` | can parrots eat bananas | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 21.03 | C14 | Keeping quail: cage size, feed, eggs | `/quail/how-to-keep-quail/` | quail breeds / как разводить перепелов | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 21.04 | C14 | Why quail stop laying eggs | `/quail/quail-not-laying-eggs/` | why is my quail not laying eggs / почему перепела не несутся | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 21.05 | C23 | Our flock FAQ: what we feed, how we incubate, how we house them | `/flock/our-flock-and-sanctuary-faq/` | pava hen | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | Med | E-E-A-T: first-hand experience page |
| [ ] | 21.06 | C13 | Green peafowl: facts and conservation status | `/peafowl/green-peafowl/` | green peafowl / зеленый павлин | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 21.07 | C22 | Brooder temperature calculator by day | `/brooder-temperature-calculator/` | chick brooder temperature | en ru (+de es fr pt) | WebApplication | T-TOOL | Med | Tool version of the week-by-week page |
| [ ] | 21.08 | C19 | Best seed for garden birds (by species) | `/wild-birds/best-bird-seed-mix/` | best bird seed | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 21.09 | C23 | Peahen and peacock photo gallery (own photos) | `/flock/peahen-photo-gallery/` | peahen pictures | en ru (+de fr es) | Article+ImageGallery+FAQPage | T-GUIDE (own photos) | Med |  |
| [ ] | 21.10 | C21 | Poultry and bird feed shops in Cyprus (Limassol, Larnaca, Paphos, Nicosia) | `/cyprus/bird-feed-shops-in-cyprus/` | chicken feed cyprus | en ru el | Article+ItemList+FAQPage | T-LOCAL (research real data) | Med | DATA TASK; LocalBusiness |

### Day 22 (2026-12-27)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 22.01 | C03 | Can parrots eat avocado? | `/pet-birds/can-parrots-eat-avocado/` | can parrots eat avocado | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 22.02 | C03 | Can parrots eat chocolate? | `/pet-birds/can-parrots-eat-chocolate/` | can parrots eat chocolate | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 22.03 | C07 | Peafowl worms and deworming schedule | `/peafowl/health/peafowl-worms-and-deworming/` | peafowl worms | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 22.04 | C13 | Black-shouldered (blackwing) peafowl | `/peafowl/black-shouldered-peafowl/` | black shoulder peacock | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 22.05 | C22 | Bird lifespan lookup (species → years, with sources) | `/bird-lifespan-lookup/` | how long do birds live | en ru (+de es fr pt) | WebApplication | T-TOOL | Med | Dataset with citations |
| [ ] | 22.06 | C19 | Types of bird feeders and which birds use them | `/wild-birds/types-of-bird-feeders/` | bird feeder / кормушка для птиц | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 22.07 | C23 | Chick photo gallery by age (day 1 to 8 weeks) | `/flock/chick-photo-gallery/` | baby chicks pictures | en ru (+de fr es) | Article+ImageGallery+FAQPage | T-GUIDE (own photos) | Med |  |
| [ ] | 22.08 | C21 | Bird flu rules in Cyprus: movement bans and reporting | `/cyprus/bird-flu-rules-in-cyprus/` | bird flu cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Med | Official sources only |
| [ ] | 22.09 | C24 | Ducks and geese hub | `/ducks-geese/` | backyard ducks | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | Med | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 22.10 | C01 | Can chickens and peafowl eat ice cream? | `/can-chickens-and-peacocks-eat-ice-cream/` | can chickens eat ice cream | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Lactose; summer treat angle for Cyprus heat |

### Day 23 (2026-12-28)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 23.01 | C03 | Can cockatiels eat grapes? | `/pet-birds/can-cockatiels-eat-grapes/` | can cockatiels eat grapes | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | High |  |
| [ ] | 23.02 | C04 | Can wild birds eat raisins? | `/wild-birds/can-wild-birds-eat-raisins/` | can wild birds eat raisins | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 23.03 | C07 | Peacock or peachick limping, splayed legs, curled toes | `/peafowl/health/peacock-limping-or-curled-toes/` | peachick curled toes | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med | Pava and the disabled rooster story fits here |
| [ ] | 23.04 | C13 | Peacock train: when it grows and how long it gets | `/peafowl/peacock-train-feathers-length-and-growth/` | peacock tail feathers | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 23.05 | C01 | Can chickens and peafowl eat radishes? | `/can-chickens-and-peacocks-eat-radishes/` | can chickens eat radishes | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  |
| [ ] | 23.06 | C11 | Goose egg incubation: 28-32 days | `/incubation/goose-egg-incubation-guide/` | goose egg incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 23.07 | C20 | Cyprus endemic birds: wheatear, warbler, scops owl | `/cyprus-birds/cyprus-endemic-birds/` | what birds are native to cyprus | en ru el | Article+FAQPage | T-GUIDE | Med | Verify taxonomy |
| [ ] | 23.08 | C16 | Coop ventilation and humidity | `/chickens/chicken-coop-ventilation/` | chicken coop ventilation | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 23.09 | C19 | How to make a bird feeder (5 easy DIY) | `/wild-birds/how-to-make-a-bird-feeder/` | DIY bird feeder | en de fr es el (+ru) | HowTo+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 23.10 | C23 | How the sanctuary began: a disabled rooster chick and an incubator | `/flock/how-the-sanctuary-began/` | rescue rooster story | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | Med | Link WhyDonate; no invented numbers |

### Day 24 (2026-12-29)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 24.01 | C04 | Can wild birds eat popcorn? | `/wild-birds/can-wild-birds-eat-popcorn/` | can wild birds eat popcorn | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 24.02 | C04 | Can wild birds eat apples? | `/wild-birds/can-wild-birds-eat-apples/` | can wild birds eat apples | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 24.03 | C21 | Cyprus weather month by month and what it means for your flock | `/cyprus/cyprus-weather-and-your-flock/` | chickens hot weather cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Med | Own-yard notes + Meteorological Service data |
| [ ] | 24.04 | C24 | Wild and garden birds hub | `/wild-birds/` | feeding wild birds | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | Med | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 24.05 | C01 | Can chickens and peafowl eat tuna and fish? | `/can-chickens-and-peacocks-eat-tuna/` | can chickens eat fish | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Fish, tuna, shrimp variants in one page |
| [ ] | 24.06 | C07 | Peacock not eating or hiding | `/peafowl/health/peacock-not-eating/` | peacock not eating | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 24.07 | C13 | What is a baby peacock called? (peachick) | `/peafowl/what-is-a-baby-peacock-called/` | what is a peachick | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 24.08 | C01 | Can chickens and peafowl eat grass clippings and hay? | `/can-chickens-and-peacocks-eat-grass/` | can chickens eat grass | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  |
| [ ] | 24.09 | C11 | Turkey egg incubation: 28 days | `/incubation/turkey-egg-incubation-guide/` | turkey egg incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 24.10 | C06 | Scaly leg mites in chickens | `/chickens/health/scaly-leg-mites/` | scaly leg mites | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |

### Day 25 (2026-12-30)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 25.01 | C04 | Can wild birds eat oats? | `/wild-birds/can-wild-birds-eat-oats/` | can wild birds eat oats | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 25.02 | C16 | How many nesting boxes and perches per hen? | `/chickens/how-many-nesting-boxes/` | chicken nesting box | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 25.03 | C12 | Leghorn chicken: profile, eggs, temperament | `/chickens/breeds/leghorn/` | leghorn chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 25.04 | C19 | Bird bath: placement, cleaning, hot-weather water | `/wild-birds/bird-bath-guide/` | bird bath | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 25.05 | C23 | Bird care glossary: A to Z (broody, lockdown, pip, molt, pullet…) | `/guides/bird-care-glossary/` | chicken terms | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | Med | Internal-link hub |
| [ ] | 25.06 | C21 | Peafowl in Cyprus: our flock's year (Limassol) | `/cyprus/peafowl-in-cyprus-our-flock/` | peacock cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Med | Brand story; own photos |
| [ ] | 25.07 | C04 | Can wild birds eat mealworms? | `/wild-birds/can-wild-birds-eat-mealworms/` | can wild birds eat mealworms | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 25.08 | C24 | Eggs hub: laying problems, colors, facts | `/eggs/` | chicken eggs | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | Med | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |
| [ ] | 25.09 | C01 | Can chickens and peafowl eat blackberries? | `/can-chickens-and-peacocks-eat-blackberries/` | can chickens eat blackberries | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  |
| [ ] | 25.10 | C07 | Peafowl sneezing and respiratory problems | `/peafowl/health/peafowl-respiratory-problems/` | peafowl sneezing | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |

### Day 26 (2026-12-31)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 26.01 | C01 | Can chickens and peafowl eat cranberries? | `/can-chickens-and-peacocks-eat-cranberries/` | can chickens eat cranberries | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Fresh vs dried |
| [ ] | 26.02 | C05 | Chicken with a swollen or watery eye | `/chickens/chicken-watery-swollen-eye/` | chicken swollen eye | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.03 | C11 | Muscovy duck incubation: 35 days | `/incubation/muscovy-duck-incubation/` | muscovy incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.04 | C15 | When can chicks go outside or into the coop? | `/chickens/when-can-chicks-go-outside/` | when can chicks go outside | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.05 | C06 | Prolapsed vent in a hen | `/chickens/health/prolapsed-vent-chicken/` | prolapsed vent chicken | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.06 | C16 | Best bedding for a chicken coop | `/chickens/best-chicken-coop-bedding/` | chicken bedding | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.07 | C08 | Feather plucking in budgies and parrots | `/pet-birds/health/budgie-feather-plucking/` | parrot losing feathers / попугай выщипывает перья | en ru de es fr | Article+FAQPage | T-GUIDE | Med | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 26.08 | C12 | Sussex chicken: profile, eggs, temperament | `/chickens/breeds/sussex/` | sussex chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 26.09 | C19 | Nest box sizes by species | `/wild-birds/nest-box-sizes-by-species/` | bird nest box | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 26.10 | C18 | Male vs female budgie: how to tell | `/pet-birds/male-vs-female-budgie/` | male or female budgie | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |

### Day 27 (2027-01-01)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 27.01 | C21 | Bird and animal rescue in Cyprus: who to call | `/cyprus/animal-sanctuaries-and-rescue-in-cyprus/` | bird rescue cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Med | Fits sanctuary mission; real contacts only |
| [ ] | 27.02 | C04 | Can wild birds eat fat balls suet? | `/wild-birds/can-wild-birds-eat-fat-balls-suet/` | can wild birds eat fat balls suet | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 27.03 | C01 | Can chickens and peafowl eat dates? | `/can-chickens-and-peacocks-eat-dates/` | can chickens eat dates | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Cyprus/Mediterranean relevant |
| [ ] | 27.04 | C10 | Chicks dead in shell: causes by day | `/incubation/dead-in-shell/` | chicks dead in shell | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 27.05 | C07 | Can peafowl live in cold weather? Winter care | `/peafowl/health/peafowl-cold-tolerance/` | peafowl winter care | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med | Cyprus winter is mild; give real temps from own yard |
| [x] | 27.06 | C01 | Can chickens and peafowl eat asparagus? | `/can-chickens-and-peacocks-eat-asparagus/` | can chickens eat asparagus | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  | <!-- b29d45a -->
| [ ] | 27.07 | C05 | Chicken not eating or drinking | `/chickens/chicken-not-eating/` | chicken not eating | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 27.08 | C11 | How long do budgie and parrot eggs take to hatch? | `/incubation/budgie-and-parrot-egg-incubation/` | how long do budgie eggs take to hatch | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 27.09 | C15 | Pasty butt in chicks | `/chickens/pasty-butt-in-chicks/` | pasty butt chicks | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 27.10 | C06 | Sour crop and impacted crop | `/chickens/health/sour-crop-and-impacted-crop/` | sour crop chicken | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |

### Day 28 (2027-01-02)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 28.01 | C16 | Keeping chickens warm in winter (mild climates too) | `/chickens/keeping-chickens-warm-in-winter/` | how to keep chickens warm | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 28.02 | C08 | Egg-bound budgie or cockatiel | `/pet-birds/health/budgie-egg-binding/` | egg bound budgie | en ru de es fr | Article+FAQPage | T-GUIDE | Med | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 28.03 | C12 | Plymouth Rock (Barred Rock) chicken: profile, eggs, temperament | `/chickens/breeds/plymouth-rock/` | plymouth rock chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 28.04 | C19 | How to attract birds to your garden | `/wild-birds/how-to-attract-birds-to-your-garden/` | how to attract birds | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 28.05 | C18 | Budgie colors and mutations | `/pet-birds/budgie-colors-and-mutations/` | budgie colors | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 28.06 | C01 | Can chickens and peafowl eat beets and beet greens? | `/can-chickens-and-peacocks-eat-beets/` | can chickens eat beets | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Checker has 'beet' but no page |
| [ ] | 28.07 | C10 | Splayed legs (spraddle leg) in chicks and peachicks | `/incubation/splayed-legs-in-chicks-and-peachicks/` | spraddle leg chick | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med | Own-yard |
| [ ] | 28.08 | C07 | Peahen not laying or egg bound | `/peafowl/health/peahen-egg-bound-or-not-laying/` | why is my peahen not laying eggs | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med | Autocomplete en |
| [ ] | 28.09 | C17 | How do peacocks mate and breed? | `/peafowl/how-do-peacocks-mate/` | how do peacocks mate | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 28.10 | C01 | Can chickens and peafowl eat wheat? | `/can-chickens-and-peacocks-eat-wheat/` | can chickens eat wheat | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Checker has 'wheat', no page; link to feed calculator |

### Day 29 (2027-01-03)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 29.01 | C05 | Chicken that cannot walk or stand | `/chickens/chicken-wont-walk/` | chicken cant walk | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Link rooster-mobility story carefully, not veterinary advice |
| [ ] | 29.02 | C11 | Duck hatch date calculator | `/duck-hatch-date-calculator/` | duck egg hatch calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | Med |  |
| [ ] | 29.03 | C15 | Chick not eating or drinking | `/chickens/chick-not-eating-or-drinking/` | baby chick not eating | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 29.04 | C06 | Bumblefoot in chickens and peafowl | `/chickens/health/bumblefoot-in-chickens/` | bumblefoot chicken | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med | HowTo, vet-caution |
| [ ] | 29.05 | C16 | How to build a simple chicken coop (plans) | `/chickens/how-to-build-a-chicken-coop-basic/` | chicken coop plans / курятник своими руками | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 29.06 | C02 | What can quail eat? Food list | `/quail/what-can-quail-eat/` | what do quail eat | en de fr (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 29.07 | C08 | Cockatiel night frights | `/pet-birds/health/cockatiel-night-frights/` | cockatiel night frights | en ru de es fr | Article+FAQPage | T-GUIDE | Med | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 29.08 | C12 | Wyandotte chicken: profile, eggs, temperament | `/chickens/breeds/wyandotte/` | wyandotte chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 29.09 | C19 | Bird flu and wild birds: should you stop feeding? | `/wild-birds/bird-flu-and-wild-birds/` | bird flu wild birds | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Med | Greek version only where garden-bird query exists locally |
| [ ] | 29.10 | C18 | Lovebird care guide | `/pet-birds/lovebird-care-guide/` | lovebird care / неразлучники | en ru de es fr | Article+FAQPage+HowTo | T-GUIDE | Med |  |

### Day 30 (2027-01-04)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 30.01 | C01 | Can chickens and peafowl eat buckwheat? | `/can-chickens-and-peacocks-eat-buckwheat/` | can chickens eat buckwheat | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Strong in ru autocomplete (гречка); checker entry exists |
| [ ] | 30.02 | C10 | Calibrate incubator thermometer and hygrometer (salt test) | `/incubation/calibrate-incubator-thermometer-hygrometer/` | calibrate hygrometer salt test | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 30.03 | C07 | Peafowl first aid and when to see a vet | `/peafowl/health/peafowl-first-aid/` | peafowl first aid | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 30.04 | C17 | Are peacocks aggressive or dangerous? | `/peafowl/are-peacocks-aggressive/` | are peacocks aggressive / павлины агрессивные | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [x] | 30.05 | C01 | Can chickens and peafowl eat peanuts? | `/can-chickens-and-peacocks-eat-peanuts/` | can chickens eat peanuts | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Aflatoxin note; checker entry exists | <!-- b29d45a -->
| [ ] | 30.06 | C05 | Bald patches on a chicken's back or neck | `/chickens/chicken-bald-patches-neck/` | chicken bald patches | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 30.07 | C11 | Quail hatch date calculator | `/quail-hatch-date-calculator/` | quail hatch date calculator | en ru (+de es fr pt) | WebApplication | T-TOOL | Med |  |
| [ ] | 30.08 | C15 | Introducing chicks to adult chickens | `/chickens/introducing-chicks-to-the-flock/` | introducing chicks to flock | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 30.09 | C06 | Worms in chickens: signs and deworming | `/chickens/health/worms-in-chickens/` | worms in chickens / глисты у кур | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 30.10 | C16 | Where do peafowl sleep? Roosts and shelter | `/peafowl/peafowl-roosting-and-shelter/` | how do peacocks sleep | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |

### Day 31 (2027-01-05)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 31.01 | C02 | What can pigeons eat? Food list | `/pigeons/what-can-pigeons-eat/` | what do pigeons eat | en de fr es (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | Med | Pigeon feeding questions are mostly wild/feral birds |
| [ ] | 31.02 | C08 | Cockatiel sneezing or grinding beak | `/pet-birds/health/cockatiel-sneezing-and-grinding-beak/` | why is my cockatiel sneezing | en ru de es fr | Article+FAQPage | T-GUIDE | Med | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 31.03 | C12 | Brahma chicken: profile, eggs, temperament | `/chickens/breeds/brahma/` | brahma chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 31.04 | C18 | Canary care guide | `/pet-birds/canary-care-guide/` | canary care / канарейка | en ru de es fr | Article+FAQPage+HowTo | T-GUIDE | Med |  |
| [ ] | 31.05 | C01 | Can chickens and peafowl eat milk? | `/can-chickens-and-peacocks-eat-milk/` | can chickens eat milk | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Checker entry exists; cottage cheese/yogurt pages already link |
| [ ] | 31.06 | C10 | Lockdown day checklist | `/incubation/lockdown-day-checklist/` | what is lockdown incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 31.07 | C17 | Peacock sounds and what they mean (audio) | `/peafowl/peacock-sounds-and-meanings/` | peacock sounds | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 31.08 | C01 | Can chickens and peafowl eat parsley and herbs? | `/can-chickens-and-peacocks-eat-parsley/` | can chickens eat parsley | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Herb hub: parsley, basil, oregano, mint, dill |
| [ ] | 31.09 | C05 | Chicken diarrhea: causes and treatment | `/chickens/chicken-diarrhea/` | chicken diarrhea | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 31.10 | C09 | Hens not laying in summer heat | `/eggs/hens-not-laying-in-summer-heat/` | chicken not laying eggs in summer | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Cyprus-specific |

### Day 32 (2027-01-06)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 32.01 | C11 | Broody hen vs incubator: pros and cons | `/incubation/broody-hen-vs-incubator/` | broody hen vs incubator | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 32.02 | C15 | When can peachicks go outside? | `/peafowl/when-can-peachicks-go-outside/` | when can peachicks go outside | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Brand hook: own Hen and Pava photos by week |
| [ ] | 32.03 | C06 | Marek's disease in chickens | `/chickens/health/marek-disease/` | marek's disease chickens / болезнь марека | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 32.04 | C25 | Витамины для кур-несушек: когда и какие | `/ru/vitaminy-dlya-kur-nesushek/` | витамины для кур несушек | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | No dosing; cite vet/extension |
| [ ] | 32.05 | C16 | Peafowl noise and neighbours | `/peafowl/peafowl-and-neighbours-noise/` | are peacocks noisy | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 32.06 | C02 | Can ducks eat lettuce? | `/ducks-geese/can-ducks-eat-lettuce/` | can ducks eat lettuce | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 32.07 | C08 | Pet bird first aid at home | `/pet-birds/health/bird-first-aid-at-home/` | bird first aid | en ru de es fr | Article+FAQPage | T-GUIDE | Med | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 32.08 | C12 | Cochin chicken: profile, eggs, temperament | `/chickens/breeds/cochin/` | cochin chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 32.09 | C18 | Why do parrots talk and mimic? | `/pet-birds/why-do-parrots-talk-and-mimic/` | why do parrots mimic | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 32.10 | C01 | Can chickens and peafowl eat squash and butternut squash? | `/can-chickens-and-peacocks-eat-squash/` | can chickens eat squash | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  |

### Day 33 (2027-01-07)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 33.01 | C17 | Peafowl legality: what to check before you buy | `/peafowl/are-peafowl-legal-to-keep/` | can i keep peacocks | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.02 | C01 | Can chickens and peafowl eat watermelon rind and seeds? | `/can-chickens-and-peacocks-eat-watermelon-rind/` | can chickens eat watermelon rind | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Summer; link to watermelon page |
| [ ] | 33.03 | C05 | Chicken sitting in nest all day: broody or sick? | `/chickens/chicken-sitting-in-nest-all-day/` | chicken sitting in nest all day | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.04 | C09 | How long do hens lay eggs? Laying lifespan | `/eggs/how-long-do-hens-lay-eggs/` | how long do hens lay eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.05 | C11 | How to hatch eggs under a broody hen | `/incubation/how-to-hatch-eggs-under-a-broody-hen/` | hatch eggs under broody hen | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.06 | C15 | Raising a chick with a leg or mobility problem (our rooster story) | `/chickens/raising-a-disabled-chick/` | disabled chick | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.07 | C06 | Respiratory disease in chickens: bronchitis and mycoplasma | `/chickens/health/infectious-bronchitis-and-mycoplasma/` | chicken respiratory disease | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.08 | C25 | Зерно для кур: пшеница, ячмень, кукуруза, гречка | `/ru/zerno-dlya-kur-chto-mozhno/` | зерно для кур несушек | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med |  |
| [ ] | 33.09 | C16 | Predators of backyard birds in Cyprus (foxes, cats, rats, snakes, raptors) | `/chickens/predators-in-cyprus-for-backyard-birds/` | fox chickens / rat chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 33.10 | C02 | Can ducks eat peas and corn? | `/ducks-geese/can-ducks-eat-peas-and-corn/` | can ducks eat peas and corn | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |

### Day 34 (2027-01-08)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 34.01 | C12 | Marans chicken: profile, eggs, temperament | `/chickens/breeds/marans/` | marans chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 34.02 | C18 | How to choose a bird cage (size chart) | `/pet-birds/how-to-choose-a-bird-cage/` | bird cage size | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 34.03 | C01 | Can chickens and peafowl eat orange and banana peels? | `/can-chickens-and-peacocks-eat-orange-peels/` | can chickens eat orange peels | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Peels: pesticide/wax angle |
| [ ] | 34.04 | C17 | How do chickens mate and lay eggs? | `/chickens/how-do-chickens-mate-and-lay-eggs/` | how do chickens mate | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [x] | 34.05 | C01 | Can chickens and peafowl eat oatmeal? | `/can-chickens-and-peacocks-eat-oatmeal/` | can chickens eat oatmeal | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Oats page exists; oatmeal/quick oats as separate query family | <!-- b29d45a -->
| [ ] | 34.06 | C05 | Chickens eating feathers or pecking each other | `/chickens/chicken-eating-feathers/` | chickens pecking each other | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 34.07 | C09 | Peafowl eggs: size, color, when laid, how to tell fertile | `/eggs/peafowl-egg-guide-size-color/` | peacock egg | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Own photos, image search |
| [ ] | 34.08 | C11 | Best egg incubator: how to choose (buying guide) | `/incubation/best-egg-incubator-guide/` | best egg incubator | en ru (+de es fr pt) | Article+ItemList+FAQPage | T-GUIDE | Med | Affiliate; honest criteria, no invented reviews |
| [ ] | 34.09 | C15 | Baby duck care week by week | `/ducks-geese/baby-duck-care-week-by-week/` | baby duck care | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 34.10 | C06 | How to treat a wound on a chicken | `/chickens/health/how-to-treat-a-wound-on-a-chicken/` | chicken wound | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |

### Day 35 (2027-01-09)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 35.01 | C25 | Курица квохчет, но не садится: что это значит | `/ru/kurica-kvohchet-ne-saditsya/` | курица квохчет что делать | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | Autocomplete ru |
| [ ] | 35.02 | C02 | Can ducks eat oats? | `/ducks-geese/can-ducks-eat-oats/` | can ducks eat oats | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Oatmeal query family |
| [ ] | 35.03 | C12 | Barnevelder chicken: profile, eggs, temperament | `/chickens/breeds/barnevelder/` | barnevelder chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 35.04 | C18 | Plants toxic to pet birds | `/pet-birds/plants-toxic-to-birds/` | plants toxic to birds | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 35.05 | C01 | Can chickens and peafowl eat flax, chia and hemp seeds? | `/can-chickens-and-peacocks-eat-flax-seeds/` | can chickens eat flax seeds | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med |  |
| [ ] | 35.06 | C17 | Pecking order in chickens | `/chickens/pecking-order-explained/` | pecking order chickens | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 35.07 | C01 | Can chickens and peafowl eat black soldier fly larvae? | `/can-chickens-and-peacocks-eat-black-soldier-fly/` | can chickens eat black soldier fly larvae | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Affiliate-friendly; mealworm page exists |
| [ ] | 35.08 | C09 | Why are eggs brown, white or blue? How color is made | `/eggs/why-eggs-are-different-colors/` | why are eggs different colors | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 35.09 | C11 | How to break a broody hen | `/incubation/how-to-broody-break/` | how to break a broody hen / как отучить курицу наседку | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Med |  |
| [ ] | 35.10 | C06 | How to quarantine new birds | `/chickens/health/how-to-quarantine-new-birds/` | quarantine new chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |

### Day 36 (2027-01-10)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 36.01 | C25 | Овоскопирование утиных, гусиных, индюшиных и перепелиных яиц по дням | `/ru/ovoskopirovanie-utinyh-gusinyh-indyushinyh-yaic/` | овоскопирование индюшиных яиц по дням | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | Extends the built candling page |
| [ ] | 36.02 | C02 | Can ducks eat rice? | `/ducks-geese/can-ducks-eat-rice/` | can ducks eat rice | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 36.03 | C12 | Faverolles chicken: profile, eggs, temperament | `/chickens/breeds/faverolles/` | faverolles chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 36.04 | C18 | How much does a pet bird cost (budgie, cockatiel, parrot)? | `/pet-birds/how-much-does-a-pet-bird-cost/` | how much does a budgie cost | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 36.05 | C01 | Can chickens and peafowl eat moldy and expired food? | `/can-chickens-and-peacocks-eat-moldy-food/` | can chickens eat moldy bread | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Checker 'mold' entry exists; safety intent |
| [ ] | 36.06 | C17 | Why do chickens dust bathe? | `/chickens/why-do-chickens-dust-bathe/` | chicken dust bath | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 36.07 | C01 | Can chickens and peafowl eat loquats and Cyprus fruit (loquat, carob, prickly pear)? | `/can-chickens-and-peacocks-eat-loquat/` | can chickens eat loquat | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Med | Local hook; verify safety sources before publishing |
| [ ] | 36.08 | C09 | Thin or weak eggshells: calcium, oyster shell, age | `/eggs/thin-weak-eggshells/` | egg shell thin | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 36.09 | C06 | When to call an avian vet: red-flag checklist | `/chickens/health/when-to-call-an-avian-vet/` | when to take chicken to vet | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Internal-link magnet for Cyprus vet page |
| [ ] | 36.10 | C25 | Болезни уток и гусей: падают на ноги, кашель, понос | `/ru/bolezni-utok-i-gusej/` | болезни уток падают на ноги | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | Autocomplete ru |

### Day 37 (2027-01-11)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 37.01 | C02 | Can ducks eat watermelon? | `/ducks-geese/can-ducks-eat-watermelon/` | can ducks eat watermelon | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 37.02 | C12 | Orloff (Russian) chicken: profile, eggs, temperament | `/chickens/breeds/orloff/` | orloff chicken | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.03 | C18 | One budgie or two? Pros and cons | `/pet-birds/one-or-two-budgies/` | should i get two budgies | en ru de es fr | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.04 | C17 | Aggressive rooster: why and what to do | `/chickens/rooster-aggression/` | rooster aggression | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.05 | C09 | Double yolk eggs: why they happen | `/eggs/double-yolk-eggs/` | double yolk | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.06 | C25 | Как купить павлина и не ошибиться (возраст, пол, документы) | `/ru/pavlin-kupit-kak-vybrat-i-ne-oshibitsya/` | купить павлина цена | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | Ru market buys via classifieds; give checklist, no listings |
| [ ] | 37.07 | C02 | Can ducks eat tomatoes? | `/ducks-geese/can-ducks-eat-tomatoes/` | can ducks eat tomatoes | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 37.08 | C03 | Best food for budgies: seed vs pellets vs fresh | `/pet-birds/best-food-for-budgies/` | best food for budgies | en de es fr (+ru) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.09 | C12 | Pavlovskaya (Russian) chicken: profile, eggs, temperament | `/chickens/breeds/pavlovskaya/` | pavlovskaya chicken | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 37.10 | C09 | How long do fresh eggs last (washed vs unwashed)? | `/eggs/how-long-do-fresh-eggs-last/` | how long do fresh eggs last | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |

### Day 38 (2027-01-12)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 38.01 | C25 | Павлины на Кипре: жизнь, уход, зимовка | `/ru/pavliny-v-kipre-zhizn-i-uhod/` | павлин кипр | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | Own flock |
| [ ] | 38.02 | C02 | Can ducks eat bananas? | `/ducks-geese/can-ducks-eat-bananas/` | can ducks eat bananas | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 38.03 | C03 | Can budgies eat celery? | `/pet-birds/can-budgies-eat-celery/` | can budgies eat celery | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 38.04 | C12 | ISA Brown and hybrid layers chicken: profile, eggs, temperament | `/chickens/breeds/ISA-brown/` | isa brown and hybrid layers chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 38.05 | C09 | Should you wash fresh eggs? Bloom explained | `/eggs/should-you-wash-fresh-eggs/` | should you wash eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 38.06 | C25 | Кормушка для птиц своими руками: 6 вариантов | `/ru/kormushka-dlya-ptic-svoimi-rukami/` | кормушка для птиц своими руками | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med | HowTo; very competitive in ru |
| [ ] | 38.07 | C12 | Bantam chickens: breeds and care chicken: profile, eggs, temperament | `/chickens/breeds/bantam-chickens/` | bantam chickens: breeds and care chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Med |  |
| [ ] | 38.08 | C09 | Egg size chart: chicken, duck, quail, goose, peafowl | `/eggs/egg-size-chart-chicken-duck-quail-peafowl/` | egg size chart | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Med | Table; image |
| [ ] | 38.09 | C25 | Чем кормить диких птиц зимой и чем нельзя | `/ru/chem-kormit-dikih-ptic-zimoj/` | чем нельзя кормить диких птиц | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med |  |
| [ ] | 38.10 | C12 | Friendliest chicken breeds for kids and pets | `/chickens/breeds/friendliest-chicken-breeds/` | friendliest chicken breeds | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Med |  |

### Day 39 (2027-01-13)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 39.01 | C02 | Can geese eat grapes? | `/ducks-geese/can-geese-eat-grapes/` | can geese eat grapes | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 39.02 | C03 | Can budgies eat blueberries? | `/pet-birds/can-budgies-eat-blueberries/` | can budgies eat blueberries | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 39.03 | C25 | Как научить попугая говорить | `/ru/kak-nauchit-popugaya-govorit/` | как научить попугая говорить | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Med |  |
| [ ] | 39.04 | C12 | Quietest chicken breeds for neighbours | `/chickens/breeds/quiet-chicken-breeds/` | quiet chicken breeds | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Med |  |
| [ ] | 39.05 | C12 | Chicken breed identifier by color and comb | `/chickens/breeds/chicken-breed-identifier/` | chicken breed identifier | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Med |  |
| [ ] | 39.06 | C12 | Russian chicken breeds (ru-first) | `/chickens/breeds/russian-chicken-breeds/` | породы кур | ru (+en) | Article+FAQPage+ItemList | T-GUIDE | Med |  |
| [ ] | 39.07 | C14 | Do ducks need a pond? | `/ducks-geese/do-ducks-need-a-pond/` | do ducks need water to swim | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 39.08 | C14 | Duck behaviour: tail wagging, head bobbing, standing on one leg | `/ducks-geese/why-do-ducks-wag-tails-and-bob-heads/` | why do ducks wag their tails | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 39.09 | C22 | Egg weight-loss calculator for incubation (13% rule) | `/egg-weight-loss-calculator/` | egg weight loss incubation | en ru (+de es fr pt) | WebApplication | T-TOOL | Low | Advanced users; links |
| [ ] | 39.10 | C14 | Geese: breeds and keeping basics | `/ducks-geese/goose-breeds-and-keeping/` | goose breeds / породы гусей | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |

### Day 40 (2027-01-14)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 40.01 | C02 | Can geese eat corn? | `/ducks-geese/can-geese-eat-corn/` | can geese eat corn | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 40.02 | C03 | Can budgies eat broccoli? | `/pet-birds/can-budgies-eat-broccoli/` | can budgies eat broccoli | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 40.03 | C20 | Birds of prey in Cyprus | `/cyprus-birds/birds-of-prey-in-cyprus/` | birds of prey cyprus | en ru el | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 40.04 | C22 | Peafowl age timeline: when colour, train and laying start | `/peafowl-age-and-sex-timeline-tool/` | how old is my peacock | en ru (+de es fr pt) | WebApplication | T-TOOL | Low |  |
| [ ] | 40.05 | C14 | Coturnix vs bobwhite vs button quail | `/quail/coturnix-vs-bobwhite-vs-button-quail/` | coturnix quail | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 40.06 | C13 | Congo peafowl | `/peafowl/congo-peafowl/` | congo peafowl | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 40.07 | C20 | Owls of Cyprus (Cyprus scops owl) | `/cyprus-birds/owls-of-cyprus/` | cyprus scops owl | en ru el | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 40.08 | C14 | Keeping turkeys: breeds, space, feed | `/turkeys/how-to-keep-turkeys/` | turkey breeds / породы индюков | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 40.09 | C23 | A day in our flock: feeding, cleaning, play | `/flock/a-day-with-our-flock/` | backyard peafowl daily routine | en ru (+de fr es) | Article+FAQPage | T-GUIDE (own photos) | Low | Video-friendly |
| [ ] | 40.10 | C24 | Quail hub | `/quail/` | quail keeping | en ru (+de es fr pt) | Article+CollectionPage+ItemList | T-HUB | Low | Hub pages carry the internal-link structure for the cluster; build the hub when 5+ children exist |

### Day 41 (2027-01-15)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 41.01 | C02 | Can quail eat pumpkin? | `/quail/can-quail-eat-pumpkin/` | can quail eat pumpkin | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 41.02 | C03 | Can budgies eat bread? | `/pet-birds/can-budgies-eat-bread/` | can budgies eat bread | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 41.03 | C22 | Incubator temperature and humidity chart generator | `/humidity-and-temperature-chart-tool/` | incubator humidity chart | en ru (+de es fr pt) | WebApplication | T-TOOL | Low |  |
| [ ] | 41.04 | C13 | Pied peafowl | `/peafowl/pied-peafowl/` | pied peacock | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 41.05 | C20 | Bee-eaters, hoopoes and colourful spring visitors in Cyprus | `/cyprus-birds/bee-eaters-hoopoes-cyprus/` | hoopoe cyprus | en ru el | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 41.06 | C14 | Guinea fowl: noise, tick control, keeping | `/chickens/guinea-fowl-keeping/` | guinea fowl / цесарка | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 41.07 | C21 | Pet shops selling birds in Cyprus | `/cyprus/pet-bird-shops-in-cyprus/` | budgie for sale cyprus | en ru el | Article+ItemList+FAQPage | T-LOCAL (research real data) | Low | DATA TASK |
| [ ] | 41.08 | C13 | Cameo, purple, opal and other color mutations | `/peafowl/cameo-purple-opal-peafowl/` | peacock color mutations | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 41.09 | C20 | Bird trapping in Cyprus: the issue and how to report it | `/cyprus-birds/cyprus-birdlife-and-bird-trapping/` | ambelopoulia | en ru el | Article+FAQPage | T-GUIDE | Low | Sensitive; cite BirdLife Cyprus / official sources only |
| [ ] | 41.10 | C14 | Pheasants: keeping basics | `/chickens/pheasant-keeping-basics/` | pheasant bird | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |

### Day 42 (2027-01-16)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 42.01 | C02 | Can quail eat tomatoes? | `/quail/can-quail-eat-tomatoes/` | can quail eat tomatoes | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 42.02 | C03 | Can budgies eat almonds? | `/pet-birds/can-budgies-eat-almonds/` | can budgies eat almonds | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 42.03 | C21 | Bringing birds or hatching eggs into Cyprus | `/cyprus/importing-birds-to-cyprus/` | import birds cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Low | Official sources only |
| [ ] | 42.04 | C13 | Peacock feathers: are they legal to collect? Meaning | `/peafowl/peacock-feather-meaning-and-legality/` | peacock feather meaning | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 42.05 | C20 | Peafowl, parrots and feral birds in Cyprus (ring-necked parakeets) | `/cyprus-birds/wild-peafowl-and-feral-birds-in-cyprus/` | parrots in cyprus | en ru el | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 42.06 | C19 | Bird feeder hygiene and disease | `/wild-birds/bird-feeder-hygiene-and-disease/` | bird feeder cleaning | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Low | Greek version only where garden-bird query exists locally |
| [ ] | 42.07 | C14 | Can peafowl live with ducks, geese and guinea fowl? | `/peafowl/peafowl-with-ducks-and-geese/` | can peacocks live with ducks | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 42.08 | C07 | Bald patches on a peacock or peahen | `/peafowl/health/peafowl-bald-patches/` | peacock bald patches | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 42.09 | C20 | Feeding garden birds in Cyprus: what works in hot summers | `/cyprus-birds/feeding-birds-in-cyprus-garden/` | feeding birds cyprus | en ru el | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 42.10 | C19 | Birds hitting windows: how to stop it | `/wild-birds/birds-hitting-windows/` | birds hitting window | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Low | Greek version only where garden-bird query exists locally |

### Day 43 (2027-01-17)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 43.01 | C02 | Can quail eat mealworms? | `/quail/can-quail-eat-mealworms/` | can quail eat mealworms | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 43.02 | C03 | Can budgies eat boiled eggs? | `/pet-birds/can-budgies-eat-boiled-eggs/` | can budgies eat boiled eggs | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 43.03 | C21 | Chicken feed, egg and poultry prices in Cyprus (updated) | `/cyprus/egg-and-poultry-prices-in-cyprus/` | egg price cyprus | en ru el | Article+FAQPage | T-LOCAL (research real data) | Low | Needs dated, sourced prices; no invented numbers |
| [ ] | 43.04 | C10 | Sticky or shrink-wrapped chicks | `/incubation/sticky-chick-and-shrink-wrapped-chick/` | shrink wrapped chick | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 43.05 | C07 | Peafowl mites and lice | `/peafowl/health/peafowl-parasites-mites-lice/` | peafowl mites | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 43.06 | C20 | Bird photography spots in Cyprus | `/cyprus-birds/cyprus-bird-photography-spots/` | bird photography cyprus | en ru el | Article+FAQPage | T-GUIDE | Low | Own photos |
| [ ] | 43.07 | C08 | Overgrown beak in budgies | `/pet-birds/health/budgie-overgrown-beak/` | budgie overgrown beak | en ru de es fr | Article+FAQPage | T-GUIDE | Low | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 43.08 | C19 | How to identify garden birds (size, colour, behaviour) | `/wild-birds/how-to-identify-garden-birds/` | garden birds identification | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Low | Greek version only where garden-bird query exists locally |
| [ ] | 43.09 | C10 | Early or late hatch: why eggs hatch a day or two off | `/incubation/early-vs-late-hatch-why/` | eggs hatching early | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 43.10 | C07 | Do peafowl need vaccines? Vet care basics | `/peafowl/health/peafowl-vaccination-and-vet-care/` | do peafowl need vaccines | en ru (+de fr es) | Article+FAQPage | T-GUIDE | Low | Verify with vet; avoid claims |

### Day 44 (2027-01-18)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 44.01 | C02 | Can turkeys eat cranberries? | `/turkeys/can-turkeys-eat-cranberries/` | can turkeys eat cranberries | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 44.02 | C03 | Can budgies eat kale? | `/pet-birds/can-budgies-eat-kale/` | can budgies eat kale | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 44.03 | C16 | Deep litter method for chickens | `/chickens/deep-litter-method/` | deep litter method | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Low |  |
| [ ] | 44.04 | C08 | Psittacosis (parrot fever) in pet birds | `/pet-birds/health/bird-flu-psittacosis-in-pet-birds/` | psittacosis symptoms | en ru de es fr | Article+FAQPage | T-GUIDE | Low | Add 'see an avian vet' triage box; no dosing advice |
| [ ] | 44.05 | C19 | Feral pigeons: feeding and humane control | `/wild-birds/pigeon-proofing-and-feral-pigeons/` | pigeons | en de fr es el (+ru) | Article+FAQPage | T-GUIDE | Low | Greek version only where garden-bird query exists locally |
| [ ] | 44.06 | C10 | Hatching shipped eggs: rest, setting, expectations | `/incubation/shipped-eggs-hatching-tips/` | hatching shipped eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 44.07 | C05 | Chicken twisted neck or head shaking | `/chickens/chicken-head-shaking-twisted-neck/` | chicken twisted neck | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 44.08 | C15 | Chick feathering stages with photos | `/chickens/chick-feathering-stages/` | chick feather development | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 44.09 | C16 | Automatic coop door: worth it? | `/chickens/automatic-coop-door/` | automatic chicken coop door | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 44.10 | C05 | Chicken tail down or wry tail | `/chickens/chicken-tail-down-wry-tail/` | chicken tail down | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |

### Day 45 (2027-01-19)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 45.01 | C02 | Can turkeys eat pumpkin? | `/turkeys/can-turkeys-eat-pumpkin/` | can turkeys eat pumpkin | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 45.02 | C03 | Can budgies eat spinach? | `/pet-birds/can-budgies-eat-spinach/` | can budgies eat spinach | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 45.03 | C11 | Guinea fowl incubation | `/incubation/guinea-fowl-incubation/` | guinea fowl eggs hatch | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Low |  |
| [ ] | 45.04 | C15 | How to tame chicks | `/chickens/how-to-handle-and-tame-chicks/` | how to tame chicks | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Low |  |
| [ ] | 45.05 | C16 | Coop cleaning schedule | `/chickens/chicken-coop-cleaning-schedule/` | cleaning chicken coop | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Low |  |
| [ ] | 45.06 | C01 | Can chickens and peafowl eat barley? | `/can-chickens-and-peacocks-eat-barley/` | can chickens eat barley | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 45.07 | C01 | Can chickens and peafowl eat okra? | `/can-chickens-and-peacocks-eat-okra/` | can chickens eat okra | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 45.08 | C11 | Pheasant and partridge incubation | `/incubation/pheasant-and-partridge-incubation/` | pheasant egg incubation | en ru (+de es fr pt) | HowTo+FAQPage | T-GUIDE | Low |  |
| [ ] | 45.09 | C15 | Raising peachicks with chicks | `/peafowl/peachicks-and-chicks-together/` | peachicks with chicks | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low | Brand hook: own Hen and Pava photos by week |
| [ ] | 45.10 | C06 | Fowl pox in chickens and peafowl | `/chickens/health/fowl-pox/` | fowl pox | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |

### Day 46 (2027-01-20)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 46.01 | C02 | Can pigeons eat bread? | `/pigeons/can-pigeons-eat-bread/` | can pigeons eat bread | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 46.02 | C03 | Can budgies eat pineapple? | `/pet-birds/can-budgies-eat-pineapple/` | can budgies eat pineapple | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 46.03 | C16 | Best chicken waterers and feeders | `/chickens/chicken-waterers-and-feeders/` | chicken waterer | en ru (+de es fr pt) | Article+ItemList | T-GUIDE | Low |  |
| [ ] | 46.04 | C18 | Budgie molting | `/pet-birds/budgie-molting/` | budgie molting | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 46.05 | C01 | Can chickens and peafowl eat brussels sprouts? | `/can-chickens-and-peacocks-eat-brussels-sprouts/` | can chickens eat brussels sprouts | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 46.06 | C17 | Why do peacocks have eyes on their feathers? | `/peafowl/why-do-peacocks-have-eyes-on-feathers/` | why do peacocks have eyes on their feathers | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 46.07 | C01 | Can chickens and peafowl eat crackers, chips and tortillas? | `/can-chickens-and-peacocks-eat-crackers/` | can chickens eat crackers | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Salty snacks |
| [ ] | 46.08 | C15 | Quail chick care | `/quail/quail-chick-care/` | quail chick care | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 46.09 | C06 | Newcastle disease in birds | `/chickens/health/newcastle-disease/` | newcastle disease | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 46.10 | C16 | Free range vs run: pros and cons | `/chickens/free-range-vs-run/` | free range chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |

### Day 47 (2027-01-21)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 47.01 | C02 | Can pigeons eat peanuts? | `/pigeons/can-pigeons-eat-peanuts/` | can pigeons eat peanuts | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 47.02 | C03 | Can parrots eat tomatoes? | `/pet-birds/can-parrots-eat-tomatoes/` | can parrots eat tomatoes | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 47.03 | C18 | Budgie sleep: covering the cage, light, noise | `/pet-birds/budgie-sleep-and-night-routine/` | do budgies sleep | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 47.04 | C01 | Can chickens and peafowl eat hot dogs and bacon? | `/can-chickens-and-peacocks-eat-hot-dogs/` | can chickens eat bacon | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Processed meat |
| [ ] | 47.05 | C17 | Where do peacocks sleep at night? | `/peafowl/peacocks-at-night-where-do-they-sleep/` | peacocks at night | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 47.06 | C01 | Can chickens and peafowl eat breakfast cereal? | `/can-chickens-and-peacocks-eat-cereal/` | can chickens eat cheerios | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Sugar content |
| [ ] | 47.07 | C06 | Frostbite in chickens and peafowl | `/chickens/health/frostbite-in-chickens/` | frostbite chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 47.08 | C16 | Rats in the coop: rat-proof feed and housing | `/chickens/rat-proofing-the-coop/` | rat chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 47.09 | C18 | Best budgie toys and enrichment | `/pet-birds/budgie-toys-and-enrichment/` | budgie toys | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 47.10 | C01 | Can chickens and peafowl eat jam and jelly? | `/can-chickens-and-peacocks-eat-jam/` | can chickens eat jam | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |

### Day 48 (2027-01-22)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 48.01 | C02 | Can baby chicks eat eggs? | `/chicks/can-baby-chicks-eat-eggs/` | can baby chicks eat scrambled eggs | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 48.02 | C03 | Can parrots eat cucumbers? | `/pet-birds/can-parrots-eat-cucumbers/` | can parrots eat cucumbers | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 48.03 | C17 | How smart are peafowl? | `/peafowl/how-smart-are-peafowl/` | peafowl intelligence | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 48.04 | C01 | Can chickens and peafowl eat marshmallows and candy? | `/can-chickens-and-peacocks-eat-marshmallows/` | can chickens eat marshmallows | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 48.05 | C06 | Chicken broken leg: splint and recovery | `/chickens/health/chicken-broken-leg/` | chicken broken leg | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 48.06 | C16 | Run flooring, shade nets and mud control | `/chickens/chicken-run-flooring-and-shade/` | chicken run | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 48.07 | C18 | How to bathe a pet bird | `/pet-birds/how-to-bathe-a-pet-bird/` | bird bath for budgie | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 48.08 | C01 | Can chickens and peafowl eat crickets and grasshoppers? | `/can-chickens-and-peacocks-eat-crickets/` | can chickens eat crickets | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 48.09 | C17 | Do peacocks eat snakes? Pest control myths | `/peafowl/do-peacocks-eat-snakes/` | do peacocks eat snakes | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 48.10 | C01 | Can chickens and peafowl eat earthworms and snails? | `/can-chickens-and-peacocks-eat-earthworms/` | can chickens eat earthworms | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Parasite note |

### Day 49 (2027-01-23)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 49.01 | C02 | Can baby chicks eat oats? | `/chicks/can-baby-chicks-eat-oats/` | can baby chicks eat oatmeal | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 49.02 | C03 | Can parrots eat strawberries? | `/pet-birds/can-parrots-eat-strawberries/` | can parrots eat strawberries | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 49.03 | C09 | Fairy egg or egg with no yolk | `/eggs/fairy-egg-no-yolk/` | egg with no yolk | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 49.04 | C06 | Electrolytes and vitamins for chickens | `/chickens/health/electrolytes-for-chickens/` | electrolytes for chickens | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 49.05 | C18 | First vet visit for a pet bird | `/pet-birds/first-vet-visit-for-a-pet-bird/` | avian vet | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 49.06 | C01 | Can chickens and peafowl eat mice, frogs and snakes? | `/can-chickens-and-peacocks-eat-mice/` | can chickens eat mice | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Curiosity query; sensitive but searched |
| [ ] | 49.07 | C17 | How do chickens sleep? Roosting explained | `/chickens/do-chickens-sleep-and-where/` | do chickens sleep | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 49.08 | C01 | Can chickens and peafowl eat nettles, dandelion and clover? | `/can-chickens-and-peacocks-eat-nettles/` | can chickens eat nettles | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Checker has dandelion/clover without pages |
| [ ] | 49.09 | C09 | Green yolk, wrinkled shell and other odd eggs | `/eggs/green-yolk-or-black-spots/` | green egg yolk | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 49.10 | C06 | How to give a chicken medicine or a pill | `/chickens/health/how-to-give-a-chicken-medicine/` | how to give chicken medicine | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |

### Day 50 (2027-01-24)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 50.01 | C02 | Can baby chicks eat mealworms? | `/chicks/can-baby-chicks-eat-mealworms/` | can baby chicks eat mealworms | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 50.02 | C03 | Can parrots eat watermelon? | `/pet-birds/can-parrots-eat-watermelon/` | can parrots eat watermelon | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 50.03 | C25 | Как определить пол и возраст волнистого попугая | `/ru/kak-vybrat-pol-popugaya-i-vozrast/` | как определить пол волнистого попугая | ru (+en) | Article+FAQPage | T-GUIDE (ru-original) | Low |  |
| [ ] | 50.04 | C18 | Can budgies and cockatiels live together? | `/pet-birds/can-budgies-and-cockatiels-live-together/` | can budgies live with cockatiels | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 50.05 | C01 | Can chickens and peafowl eat sprouted grain fodder? | `/can-chickens-and-peacocks-eat-fodder-sprouts/` | sprouted fodder for chickens | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 50.06 | C17 | Are chickens intelligent? Research summary | `/chickens/how-intelligent-are-chickens/` | how intelligent are chickens | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 50.07 | C01 | Can chickens and peafowl eat edible flowers (marigold, nasturtium, lavender)? | `/can-chickens-and-peacocks-eat-flowers/` | can chickens eat marigolds | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 50.08 | C09 | Quail eggs vs chicken eggs | `/eggs/quail-eggs-vs-chicken-eggs/` | quail egg vs chicken egg | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 50.09 | C18 | African grey and large parrots: what to know before buying | `/pet-birds/african-grey-and-large-parrot-basics/` | african grey care | en ru de es fr | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 50.10 | C01 | Can chickens and peafowl eat pizza, pasta sauce and table scraps? | `/can-chickens-and-peacocks-eat-pizza-leftovers/` | can chickens eat pizza | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |

### Day 51 (2027-01-25)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 51.01 | C02 | Can peachicks eat mealworms? | `/peafowl/can-peachicks-eat-mealworms/` | can peachicks eat mealworms | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 51.02 | C03 | Can parrots eat pineapple? | `/pet-birds/can-parrots-eat-pineapple/` | can parrots eat pineapple | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 51.03 | C17 | Can chickens fly? | `/chickens/can-chickens-fly/` | can chickens fly | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 51.04 | C01 | Can chickens and peafowl eat limes, grapefruit and pomelo? | `/can-chickens-and-peacocks-eat-pomelo-citrus/` | can chickens eat grapefruit | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Cyprus citrus groves |
| [ ] | 51.05 | C09 | Duck eggs vs chicken eggs | `/eggs/duck-eggs-vs-chicken-eggs/` | duck eggs vs chicken eggs | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 51.06 | C12 | Welsummer chicken: profile, eggs, temperament | `/chickens/breeds/welsummer/` | welsummer chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 51.07 | C01 | Can chickens and peafowl eat carob? | `/can-chickens-and-peacocks-eat-carob/` | can chickens eat carob | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Local hook |
| [ ] | 51.08 | C17 | Peacock facts for kids (printable) | `/peafowl/peacock-facts-for-kids/` | peacock facts for kids | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 51.09 | C01 | Can chickens and peafowl eat prickly pear? | `/can-chickens-and-peacocks-eat-prickly-pear/` | can chickens eat prickly pear | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Local hook |
| [ ] | 51.10 | C09 | Egg anatomy explained with diagram | `/eggs/egg-anatomy-explained/` | egg anatomy | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low | Illustration needed; no invented photos |

### Day 52 (2027-01-26)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 52.01 | C02 | Can peachicks eat eggs? | `/peafowl/can-peachicks-eat-eggs/` | can peachicks eat scrambled egg | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 52.02 | C03 | Can parrots eat almonds? | `/pet-birds/can-parrots-eat-almonds/` | can parrots eat almonds | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 52.03 | C12 | Polish (Crested) chicken: profile, eggs, temperament | `/chickens/breeds/polish/` | polish chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 52.04 | C01 | Can chickens and peafowl eat artichoke and fennel? | `/can-chickens-and-peacocks-eat-artichoke/` | can chickens eat artichokes | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low |  |
| [ ] | 52.05 | C17 | Chicken facts: 50 surprising facts | `/chickens/chicken-facts/` | chicken facts | en ru (+de fr es pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 52.06 | C01 | Can chickens and peafowl eat cooked vs raw rice myth? | `/can-chickens-and-peacocks-eat-cooked-rice-leftover/` | can chickens eat uncooked rice | en de es pt fr (+ru) | Article+FAQPage | T-FOOD | Low | Rice page exists; myth-busting angle; merge if thin |
| [ ] | 52.07 | C09 | Lights for laying hens in winter | `/eggs/winter-lighting-for-laying-hens/` | lighting for chickens winter | en ru (+de es fr pt) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 52.08 | C12 | Sebright chicken: profile, eggs, temperament | `/chickens/breeds/sebright/` | sebright chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 52.09 | C12 | Lohmann Brown chicken: profile, eggs, temperament | `/chickens/breeds/lohmann-brown/` | lohmann brown chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 52.10 | C03 | Best food for parrots | `/pet-birds/best-food-for-parrots/` | best food for parrots | en de es fr (+ru) | Article+FAQPage | T-GUIDE | Low |  |

### Day 53 (2027-01-27)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 53.01 | C03 | Can parrots eat apples? | `/pet-birds/can-parrots-eat-apples/` | can parrots eat apples | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 53.02 | C03 | Can cockatiels eat bananas? | `/pet-birds/can-cockatiels-eat-bananas/` | can cockatiels eat bananas | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 53.03 | C12 | Hamburg chicken: profile, eggs, temperament | `/chickens/breeds/hamburg/` | hamburg chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 53.04 | C12 | Ancona chicken: profile, eggs, temperament | `/chickens/breeds/ancona/` | ancona chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 53.05 | C12 | Dorking chicken: profile, eggs, temperament | `/chickens/breeds/dorking/` | dorking chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 53.06 | C03 | How to sprout seeds for birds | `/pet-birds/sprouting-seeds-for-birds/` | how to sprout seeds for budgies | en de es fr (+ru) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 53.07 | C03 | Can cockatiels eat watermelon? | `/pet-birds/can-cockatiels-eat-watermelon/` | can cockatiels eat watermelon | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Med |  |
| [ ] | 53.08 | C04 | Can wild birds eat chia seeds? | `/wild-birds/can-wild-birds-eat-chia-seeds/` | can wild birds eat chia seeds | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 53.09 | C04 | Can wild birds eat walnuts? | `/wild-birds/can-wild-birds-eat-walnuts/` | can wild birds eat walnuts | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 53.10 | C04 | Can wild birds eat cheese? | `/wild-birds/can-wild-birds-eat-cheese/` | can wild birds eat cheese | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |

### Day 54 (2027-01-28)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 54.01 | C04 | Can wild birds eat chocolate? | `/wild-birds/can-wild-birds-eat-chocolate/` | can wild birds eat chocolate | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 54.02 | C04 | Can wild birds eat cooked pasta? | `/wild-birds/can-wild-birds-eat-cooked-pasta/` | can wild birds eat cooked pasta | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 54.03 | C12 | Cream Legbar chicken: profile, eggs, temperament | `/chickens/breeds/cream-legbar/` | cream legbar chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 54.04 | C12 | Araucana chicken: profile, eggs, temperament | `/chickens/breeds/araucana/` | araucana chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 54.05 | C12 | Old English Game chicken: profile, eggs, temperament | `/chickens/breeds/old-english-game/` | old english game chicken | en (+ru de fr es) | Article+FAQPage | T-GUIDE | Low |  |
| [ ] | 54.06 | C04 | Can wild birds eat eggshells? | `/wild-birds/can-wild-birds-eat-eggshells/` | can wild birds eat eggshells | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 54.07 | C04 | Can wild birds eat grapes? | `/wild-birds/can-wild-birds-eat-grapes/` | can wild birds eat grapes | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Wild-bird page: mention regional species; Cyprus garden angle where genuine |
| [ ] | 54.08 | C02 | What can turkeys eat? Food list | `/turkeys/what-can-turkeys-eat/` | what do turkeys eat | en de (+ru) | Article+FAQPage+ItemList | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 54.09 | C02 | Can ducks eat cat and dog food? | `/ducks-geese/can-ducks-eat-cat-and-dog-food/` | can ducks eat cat food | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 54.10 | C12 | Chicken breeds for small gardens | `/chickens/breeds/chicken-breeds-for-small-gardens/` | best chicken breeds for gardens | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Low |  |

### Day 55 (2027-01-29)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 55.01 | C02 | Can ducks eat mealworms? | `/ducks-geese/can-ducks-eat-mealworms/` | can ducks eat mealworms | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.02 | C12 | Dual-purpose chicken breeds | `/chickens/breeds/dual-purpose-chicken-breeds/` | dual purpose chickens | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Low |  |
| [ ] | 55.03 | C02 | Can ducks eat cheerios cereal? | `/ducks-geese/can-ducks-eat-cheerios-cereal/` | can ducks eat cheerios | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.04 | C12 | Chicken comb types explained | `/chickens/breeds/chicken-comb-types/` | chicken comb types | en ru (+de fr es) | Article+FAQPage+ItemList | T-GUIDE | Low |  |
| [ ] | 55.05 | C02 | Can ducks eat popcorn? | `/ducks-geese/can-ducks-eat-popcorn/` | can ducks eat popcorn | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.06 | C02 | Can geese eat apples? | `/ducks-geese/can-geese-eat-apples/` | can geese eat apples | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.07 | C03 | Can budgies eat cheese? | `/pet-birds/can-budgies-eat-cheese/` | can budgies eat cheese | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.08 | C02 | Can geese eat lettuce and greens? | `/ducks-geese/can-geese-eat-lettuce-and-greens/` | can geese eat lettuce | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.09 | C03 | Can budgies eat mango? | `/pet-birds/can-budgies-eat-mango/` | can budgies eat mango | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 55.10 | C03 | Can budgies eat dragon fruit? | `/pet-birds/can-budgies-eat-dragon-fruit/` | can budgies eat dragon fruit | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |

### Day 56 (2027-01-30)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 56.01 | C02 | Can geese eat oats? | `/ducks-geese/can-geese-eat-oats/` | can geese eat oats | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.02 | C02 | Can quail eat grapes? | `/quail/can-quail-eat-grapes/` | can quail eat grapes | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.03 | C03 | Can budgies eat cauliflower? | `/pet-birds/can-budgies-eat-cauliflower/` | can budgies eat cauliflower | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.04 | C02 | Can quail eat strawberries? | `/quail/can-quail-eat-strawberries/` | can quail eat strawberries | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.05 | C03 | Can budgies eat asparagus? | `/pet-birds/can-budgies-eat-asparagus/` | can budgies eat asparagus | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.06 | C02 | Can quail eat cracked corn? | `/quail/can-quail-eat-cracked-corn/` | can quail eat cracked corn | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.07 | C03 | Can budgies eat sweet potato? | `/pet-birds/can-budgies-eat-sweet-potato/` | can budgies eat sweet potato | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.08 | C02 | Can quail eat quail eggs? | `/quail/can-quail-eat-quail-eggs/` | can quail eat their own eggs | en de fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.09 | C03 | Can budgies eat corn? | `/pet-birds/can-budgies-eat-corn/` | can budgies eat corn | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 56.10 | C03 | Can parrots eat celery? | `/pet-birds/can-parrots-eat-celery/` | can parrots eat celery | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |

### Day 57 (2027-01-31)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 57.01 | C02 | Can turkeys eat bread? | `/turkeys/can-turkeys-eat-bread/` | can turkeys eat bread | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.02 | C02 | Can turkeys eat grapes? | `/turkeys/can-turkeys-eat-grapes/` | can turkeys eat grapes | en de (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.03 | C03 | Can parrots eat cheese? | `/pet-birds/can-parrots-eat-cheese/` | can parrots eat cheese | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.04 | C02 | Can pigeons eat sunflower seeds? | `/pigeons/can-pigeons-eat-sunflower-seeds/` | can pigeons eat sunflower seeds | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 57.05 | C03 | Can parrots eat bread? | `/pet-birds/can-parrots-eat-bread/` | can parrots eat bread | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.06 | C02 | Can pigeons eat popcorn? | `/pigeons/can-pigeons-eat-popcorn/` | can pigeons eat popcorn | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 57.07 | C03 | Can parrots eat eggs? | `/pet-birds/can-parrots-eat-eggs/` | can parrots eat eggs | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.08 | C02 | Can pigeons eat oats? | `/pigeons/can-pigeons-eat-oats/` | can pigeons eat oats | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low | Rice-and-pigeons is a perennial myth; cite a vet/ornithology source |
| [ ] | 57.09 | C03 | Can parrots eat cinnamon? | `/pet-birds/can-parrots-eat-cinnamon/` | can parrots eat cinnamon | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 57.10 | C03 | Can cockatiels eat cucumbers? | `/pet-birds/can-cockatiels-eat-cucumbers/` | can cockatiels eat cucumbers | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |

### Day 58 (2027-02-01)

| ✓ | # | Cluster | Page idea | Slug | Primary query | Langs | Schema | Build | Prio | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 58.01 | C02 | Can baby chicks eat rice? | `/chicks/can-baby-chicks-eat-rice/` | can baby chicks eat rice | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.02 | C02 | Can baby chicks eat bananas? | `/chicks/can-baby-chicks-eat-bananas/` | can baby chicks eat bananas | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.03 | C03 | Can cockatiels eat strawberries? | `/pet-birds/can-cockatiels-eat-strawberries/` | can cockatiels eat strawberries | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.04 | C02 | Can baby chicks eat grapes? | `/chicks/can-baby-chicks-eat-grapes/` | can baby chicks eat grapes | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.05 | C03 | Can cockatiels eat apples? | `/pet-birds/can-cockatiels-eat-apples/` | can cockatiels eat apples | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.06 | C02 | Can baby chicks eat strawberries? | `/chicks/can-baby-chicks-eat-strawberries/` | can baby chicks eat strawberries | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.07 | C03 | Can cockatiels eat broccoli? | `/pet-birds/can-cockatiels-eat-broccoli/` | can cockatiels eat broccoli | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.08 | C02 | Can peachicks eat greens? | `/peafowl/can-peachicks-eat-greens/` | can peachicks eat lettuce and greens | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.09 | C03 | Can cockatiels eat peanuts? | `/pet-birds/can-cockatiels-eat-peanuts/` | can cockatiels eat peanuts | en de es fr (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |
| [ ] | 58.10 | C02 | When can peachicks eat treats? | `/peafowl/when-can-peachicks-eat-treats/` | when can peachicks eat treats | en de fr es (+ru) | Article+FAQPage | T-SPECIES-FOOD (new) | Low |  |

## Already built (not in the schedule)

- [x] C10: Egg candling chart (tool, en + ru): `/egg-candling-chart/` and `/ru/ovoskopirovanie-yaic-po-dnyam/`. Built 2026-12-05.
- Existing and not repeated: food pages for 57 foods x 5 languages, `/incubation/` hatch-date calculator, `/feed-calculator/`, `/feeding/` checker, 8 guides under `/guides/`.

