#!/usr/bin/env python3
"""Builds the Pava winter-holidays greeting pages (en, ru, es, pt, de, fr, el).

    python3 tools/build_holidays.py

Videos live in assets/video/christmas/ (pava_christmas_dance_<lang>.mp4 and
pava_newyear_skating_<lang>.mp4, with .jpg posters of the same name).
"""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from adsense_head import with_adsense  # noqa: E402
SITE = "https://lemonstudiocy.com"
PUB = "2026-12-06"
EN_ORDER = "/pava-christmas-greetings/"
RU_ORDER = "/ru/rozhdestvenskie-videopozdravleniya-ot-pavy/"
PATHS = {
    "en": "/pava-christmas-holidays/",
    "ru": "/ru/rozhdestvo-i-novyj-god-s-pavoj/",
    "es": "/es/navidad-y-reyes-con-pava/",
    "pt": "/pt/feliz-natal-com-a-pava/",
    "de": "/de/frohe-weihnachten-mit-pava/",
    "fr": "/fr/joyeux-noel-avec-pava/",
    "el": "/el/kala-christougenna-me-tin-pava/",
}
LOCALE = {"en": "en_US", "ru": "ru_RU", "es": "es_ES", "pt": "pt_PT", "de": "de_DE", "fr": "fr_FR", "el": "el_GR"}
LANG_NAME = {"en": "English", "ru": "Русский", "es": "Español", "pt": "Português", "de": "Deutsch", "fr": "Français", "el": "Ελληνικά"}

C = {}
C["en"] = dict(
    title="Merry Christmas from Pava the Peahen: Holiday Greeting Videos & Dates 2026–2027",
    desc="Two free Christmas and New Year greeting videos from Pava the peahen to share, plus all winter holiday dates 2026–2027: Christmas Eve, Christmas, Boxing Day, New Year, Orthodox Christmas and Epiphany.",
    keywords="christmas greeting video, merry christmas video, peacock christmas, peahen christmas video, happy new year 2027 video, funny christmas video to share, christmas greeting from a peacock, orthodox christmas date, when is epiphany 2027, holiday dates 2026 2027, Pava the peahen",
    skip="Skip to content", home="Home", crumb="Christmas with Pava",
    eyebrow="Christmas 2026 · New Year 2027 · Cyprus",
    h1="Merry Christmas and Happy New Year from Pava!",
    lede="Pava is a real peahen who lives with us in Cyprus, together with her best friend, a rooster who can't walk well. This year she has two festive greetings for you: a Christmas dance and a New Year spin on the ice. Watch them, share them, send them to someone who needs a smile.",
    note="The clips are animated holiday fantasies made from Pava's real photos. The real Pava does not own skates (yet).",
    videos_h="Pava's holiday greetings",
    v1_name="Pava's Christmas dance", v1_desc="Pava dances in a red Santa hat and a fluffy fur scarf among twinkling lights and gift boxes, to jingling sleigh bells. Subtitles: “Merry Christmas!”",
    v2_name="Pava skates into the New Year", v2_desc="Pava twirls on ice skates in a Santa hat and a little red cape, surrounded by decorated Christmas trees. Subtitles: “Happy New Year 2027!”",
    share="Free to share with friends and family. Please keep the lemonstudiocy.com mark on the video.",
    hol_h="Winter holidays 2026–2027: the dates",
    hol_sub="Who celebrates what, and when. Handy if your friends and family are spread across different countries and churches.",
    holidays=[
        ("Thu 24 Dec 2026", "Christmas Eve", "Family dinners, carols and midnight services in most Western countries."),
        ("Fri 25 Dec 2026", "Christmas Day", "Western (Catholic and Protestant) Christmas. Greece and Cyprus celebrate Orthodox Christmas on this day too."),
        ("Sat 26 Dec 2026", "Boxing Day / St Stephen's Day", "Public holiday in the UK, Ireland, Germany and many other countries."),
        ("Thu 31 Dec 2026", "New Year's Eve", "Fireworks at midnight, and in Spain twelve grapes, one for each chime."),
        ("Fri 1 Jan 2027", "New Year's Day", "In Greece and Cyprus also St Basil's Day, when the Vasilopita cake with a hidden coin is cut."),
        ("Wed 6 Jan 2027", "Epiphany / Three Kings' Day", "Día de Reyes in Spain and Latin America, Theophany in Greece and Cyprus with the blessing of the waters."),
        ("Wed 6 – Thu 7 Jan 2027", "Orthodox Christmas Eve and Christmas", "For churches on the Julian calendar: Russia, Serbia, Georgia, Jerusalem and others."),
        ("13–14 Jan 2027", "“Old New Year”", "New Year by the old calendar, still a cosy family evening in Russian-speaking homes."),
    ],
    faq_h="Questions about the holidays",
    faq=[
        ("When is Orthodox Christmas?", "Most Orthodox churches that use the old Julian calendar, such as the Russian, Serbian and Georgian churches, celebrate Christmas on 7 January, with Christmas Eve on 6 January. The Greek and Cypriot Orthodox churches use the Revised Julian calendar and celebrate on 25 December."),
        ("Why do Cyprus and Greece have Christmas on 25 December?", "The Churches of Greece and Cyprus moved to the Revised Julian calendar in the 1920s, so their fixed feasts, Christmas included, fall on the same dates as in Western Europe. Easter is still calculated the Orthodox way."),
        ("When is Epiphany 2027?", "On Wednesday 6 January 2027. In Spain it is Día de Reyes, and the Three Kings bring the presents. In Greece and Cyprus it is Theophany, when a priest throws a cross into the sea."),
        ("Can I get a personal greeting from Pava?", "Yes. Pava records personal Christmas video greetings with your name and message. You can order one on our greetings page."),
    ],
    cta_h="Want Pava to greet someone by name?",
    cta_p="Order a personal video greeting from Pava: your words, your recipient's name, delivered as an MP4 by email. Perfect for family, friends and the whole office.",
    cta_btn="Order a personal greeting", order=EN_ORDER,
    rel_h="Related",
    related=[(EN_ORDER, "Personal Christmas video greeting from Pava"), ("/what-can-peacocks-and-chickens-eat/", "What can peacocks and chickens eat?"), ("/can-chickens-and-peacocks-eat-grapes/", "Can chickens and peacocks eat grapes?"), ("/can-chickens-and-peacocks-eat-bread/", "Can chickens and peacocks eat bread?"), ("/guides/", "Bird care guides"), ("/about/", "About Pava and the flock")],
    langs_label="This page in other languages", fine="Holiday pages are available in several languages; most of the site is in English.",
)
C["ru"] = dict(
    title="С Рождеством и Новым годом от павы Павы: видеопоздравления и даты праздников 2026–2027",
    desc="Два бесплатных видеопоздравления с Рождеством и Новым годом от павы Павы, которыми можно поделиться, и даты зимних праздников: Новый год, Рождество 7 января, Старый Новый год, Крещение.",
    keywords="поздравление с Рождеством видео, видео поздравление с Новым годом 2027, поздравление с наступающим Новым годом, павлин поздравление, смешное новогоднее видео, когда православное Рождество, Рождество 7 января, Старый Новый год 2027, Крещение 2027, видеооткрытка с Новым годом",
    skip="Перейти к содержанию", home="Главная", crumb="Рождество с Павой",
    eyebrow="Новый год 2027 · Рождество · Кипр",
    h1="С наступающим Новым годом и Рождеством от Павы!",
    lede="Пава — настоящая пава (самка павлина), она живёт у нас на Кипре вместе со своим лучшим другом, петушком, которому тяжело ходить. В этом году у неё для вас два праздничных поздравления: рождественский танец и новогодний вальс на коньках. Смотрите, делитесь и отправляйте тем, кому сейчас нужна улыбка.",
    note="Ролики — праздничная анимация по настоящим фотографиям Павы. Коньков у настоящей Павы (пока) нет.",
    videos_h="Праздничные поздравления от Павы",
    v1_name="Рождественский танец Павы", v1_desc="Пава танцует в красной новогодней шапочке и пушистом меховом шарфике среди огоньков и подарков под звон бубенцов. Субтитры: «С Рождеством!»",
    v2_name="Пава на коньках встречает Новый год", v2_desc="Пава кружится на коньках в новогодней шапочке и красной пелеринке среди наряженных ёлок. Субтитры: «С наступающим Новым годом!»",
    share="Делитесь бесплатно с родными и друзьями, только не убирайте с видео подпись lemonstudiocy.com.",
    hol_h="Зимние праздники 2026–2027: даты",
    hol_sub="Кто что празднует и когда. Удобно, если родные живут в разных странах: в России, на Кипре, в Европе.",
    holidays=[
        ("Пт 25 дек 2026", "Католическое Рождество", "А на Кипре и в Греции в этот день отмечают и православное Рождество: местная церковь живёт по новоюлианскому календарю."),
        ("Чт 31 дек 2026", "Новогодняя ночь", "Главный праздник года: ёлка, оливье, бой курантов и желание под шампанское."),
        ("Пт 1 янв 2027", "Новый год", "В России начинаются новогодние каникулы, на Кипре это ещё и день святого Василия с пирогом василопитой."),
        ("Ср 6 янв 2027", "Рождественский сочельник", "Ужин после первой звезды, кутья и вечерняя служба."),
        ("Чт 7 янв 2027", "Рождество Христово", "Православное Рождество по юлианскому календарю, выходной в России."),
        ("13–14 янв 2027", "Старый Новый год", "Новый год по старому стилю, ещё один повод собраться за столом."),
        ("Вт 19 янв 2027", "Крещение", "Освящение воды и купание в проруби. На Кипре Богоявление (Θεοφάνεια) отмечают 6 января: священник бросает крест в море."),
    ],
    faq_h="Вопросы о праздниках",
    faq=[
        ("Когда православное Рождество?", "Русская, Сербская, Грузинская и некоторые другие церкви живут по юлианскому календарю и празднуют Рождество 7 января, сочельник — 6 января. Церкви Кипра и Греции перешли на новоюлианский календарь и празднуют Рождество 25 декабря."),
        ("Почему на Кипре Рождество 25 декабря?", "Кипрская православная церковь использует новоюлианский календарь, поэтому неподвижные праздники совпадают с западными датами. Пасху при этом считают по-православному."),
        ("Что такое Старый Новый год?", "Это Новый год по старому, юлианскому стилю: он наступает в ночь с 13 на 14 января. Выходным днём не является, но многие отмечают его дома."),
        ("Можно ли заказать личное поздравление от Павы?", "Да. Пава записывает персональные видеопоздравления с именем получателя и вашими словами. Заказать можно на странице поздравлений."),
    ],
    cta_h="Хотите, чтобы Пава поздравила кого-то по имени?",
    cta_p="Закажите личное видеопоздравление от Павы: ваши слова, имя получателя, готовый MP4 на почту. Для родных, друзей и всего офиса.",
    cta_btn="Заказать поздравление", order=RU_ORDER,
    rel_h="Читайте также",
    related=[(RU_ORDER, "Рождественские видеопоздравления от Павы на заказ"), ("/ru/guides/", "Гайды по уходу за птицами"), ("/ru/guides/mozhno-li-est-pavlinie-yaytsa/", "Можно ли есть павлиньи яйца"), ("/ru/kury/ukhod-za-tsyplyatami-po-nedelyam/", "Уход за цыплятами по неделям"), ("/ru/pticy-kipra/", "Птицы Кипра: эндемики и обычные виды"), ("/ru/kalkulyator-korma-dlya-pticy/", "Калькулятор корма для птицы")],
    langs_label="Эта страница на других языках", fine="Праздничные страницы есть на нескольких языках; основная часть сайта на английском.",
)
C["es"] = dict(
    title="¡Feliz Navidad de Pava la pava real! Vídeos de felicitación y fechas 2026–2027",
    desc="Dos vídeos gratis de Feliz Navidad y Feliz Año Nuevo de Pava, una pava real de Chipre, para compartir, y las fechas de Nochebuena, Navidad, Nochevieja con las 12 uvas y el Día de Reyes.",
    keywords="feliz navidad video, video felicitación navidad, felicitación navideña para compartir, feliz año nuevo 2027 video, pavo real navidad, video gracioso navidad, día de reyes 2027, nochebuena 2026, 12 uvas nochevieja, navidad ortodoxa fecha",
    skip="Saltar al contenido", home="Inicio", crumb="Navidad con Pava",
    eyebrow="Navidad 2026 · Año Nuevo 2027 · Chipre",
    h1="¡Feliz Navidad y próspero Año Nuevo de parte de Pava!",
    lede="Pava es una pava real de verdad que vive con nosotros en Chipre, junto a su mejor amigo, un gallo al que le cuesta caminar. Este año tiene dos felicitaciones para ti: un baile navideño y unas piruetas de Año Nuevo sobre el hielo. Míralas, compártelas y envíalas a quien necesite una sonrisa.",
    note="Los vídeos son fantasías navideñas animadas a partir de fotos reales de Pava. La Pava de verdad no tiene patines (todavía).",
    videos_h="Las felicitaciones de Pava",
    v1_name="El baile navideño de Pava", v1_desc="Pava baila con gorro de Papá Noel y bufanda de pelo rojo y blanco entre luces y regalos, al son de cascabeles de trineo. Subtítulos: «¡Feliz Navidad!»",
    v2_name="Pava patina hacia el Año Nuevo", v2_desc="Pava gira sobre patines de hielo con gorro de Papá Noel y una capita roja, rodeada de árboles de Navidad. Subtítulos: «¡Feliz Año Nuevo 2027!»",
    share="Puedes compartirlos gratis con familia y amigos. Por favor, mantén la marca lemonstudiocy.com en el vídeo.",
    hol_h="Fiestas de invierno 2026–2027: las fechas",
    hol_sub="Qué se celebra y cuándo, de Nochebuena a los Reyes Magos.",
    holidays=[
        ("Jue 24 dic 2026", "Nochebuena", "La gran cena familiar y la Misa del Gallo a medianoche."),
        ("Vie 25 dic 2026", "Navidad", "Día de familia y sobremesa larga. En Chipre y Grecia también es la Navidad ortodoxa."),
        ("Lun 28 dic 2026", "Día de los Santos Inocentes", "El día de las bromas en España y Latinoamérica."),
        ("Jue 31 dic 2026", "Nochevieja", "Las 12 uvas de la suerte, una con cada campanada, y a brindar por el año nuevo."),
        ("Vie 1 ene 2027", "Año Nuevo", "En Grecia y Chipre se corta la vasilopita, el pastel con una moneda escondida."),
        ("Mar 5 ene 2027", "Cabalgata de Reyes", "Desfiles por la tarde; los niños dejan los zapatos preparados."),
        ("Mié 6 ene 2027", "Día de Reyes", "Los Reyes Magos traen los regalos y se come el roscón. En Grecia y Chipre es la Teofanía."),
        ("Mié 6 – Jue 7 ene 2027", "Navidad ortodoxa", "Para las iglesias del calendario juliano, como la rusa o la serbia."),
    ],
    faq_h="Preguntas sobre las fiestas",
    faq=[
        ("¿Cuándo es la Navidad ortodoxa?", "Las iglesias ortodoxas que siguen el calendario juliano, como la rusa o la serbia, celebran la Navidad el 7 de enero. Las de Grecia y Chipre usan el calendario juliano revisado y la celebran el 25 de diciembre."),
        ("¿Cuándo es el Día de Reyes 2027?", "El miércoles 6 de enero de 2027, con la Cabalgata la tarde del martes 5 de enero."),
        ("¿Por qué se comen 12 uvas en Nochevieja?", "Es una tradición española: se come una uva con cada una de las doce campanadas de medianoche, y cada una trae suerte para un mes del año."),
        ("¿Puedo pedir una felicitación personal de Pava?", "Sí. Pava graba felicitaciones navideñas personalizadas con el nombre y el mensaje que tú elijas. Se piden en nuestra página de felicitaciones (en inglés)."),
    ],
    cta_h="¿Quieres que Pava felicite a alguien por su nombre?",
    cta_p="Pide una felicitación en vídeo personalizada de Pava: tus palabras, el nombre de quien la recibe, un MP4 por correo. Ideal para familia, amigos y toda la oficina. La página de pedido está en inglés; escríbenos en español si lo prefieres.",
    cta_btn="Pedir una felicitación", order=EN_ORDER,
    rel_h="También le puede interesar",
    related=[(EN_ORDER, "Felicitación navideña personalizada de Pava (en inglés)"), ("/es/que-pueden-comer-pavos-reales-y-gallinas/", "¿Qué pueden comer los pavos reales y las gallinas?"), ("/es/pueden-gallinas-y-pavos-reales-comer-uvas/", "¿Pueden las gallinas y los pavos reales comer uvas?"), ("/es/pueden-gallinas-y-pavos-reales-comer-pan/", "¿Pueden las gallinas y los pavos reales comer pan?"), ("/es/pueden-gallinas-y-pavos-reales-comer-naranjas/", "¿Pueden las gallinas y los pavos reales comer naranjas?")],
    langs_label="Esta página en otros idiomas", fine="Las páginas festivas están en varios idiomas; el resto del sitio está en inglés.",
)
C["pt"] = dict(
    title="Feliz Natal da Pava, a pavoa! Vídeos de felicitações e datas 2026–2027",
    desc="Dois vídeos grátis de Feliz Natal e Feliz Ano Novo da Pava, uma pavoa do Chipre, para partilhar, e as datas da Consoada, Natal, Réveillon e Dia de Reis.",
    keywords="feliz natal vídeo, vídeo de natal para partilhar, mensagem de natal vídeo, feliz ano novo 2027 vídeo, pavão natal, vídeo engraçado de natal, dia de reis 2027, réveillon 2026, natal ortodoxo data, bolo-rei",
    skip="Saltar para o conteúdo", home="Início", crumb="Natal com a Pava",
    eyebrow="Natal 2026 · Ano Novo 2027 · Chipre",
    h1="Feliz Natal e um próspero Ano Novo da Pava!",
    lede="A Pava é uma pavoa de verdade que vive connosco no Chipre, com o seu melhor amigo, um galo que tem dificuldade em andar. Este ano ela tem duas felicitações para ti: uma dança de Natal e uma pirueta de Ano Novo no gelo. Vê, partilha e envia a quem precisa de um sorriso.",
    note="Os vídeos são fantasias natalícias animadas a partir de fotos reais da Pava. A Pava verdadeira ainda não tem patins.",
    videos_h="As felicitações da Pava",
    v1_name="A dança de Natal da Pava", v1_desc="A Pava dança com gorro de Pai Natal e cachecol de pelo vermelho e branco entre luzes e presentes, ao som de guizos de trenó. Legendas: «Feliz Natal!»",
    v2_name="A Pava patina para o Ano Novo", v2_desc="A Pava rodopia de patins no gelo com gorro de Pai Natal e uma pequena capa vermelha, rodeada de árvores de Natal. Legendas: «Feliz Ano Novo 2027!»",
    share="Podes partilhar à vontade com família e amigos. Mantém só a marca lemonstudiocy.com no vídeo.",
    hol_h="Festas de inverno 2026–2027: as datas",
    hol_sub="O que se celebra e quando, da Consoada ao Dia de Reis.",
    holidays=[
        ("Qui 24 dez 2026", "Consoada / Véspera de Natal", "Bacalhau, Missa do Galo e presentes à meia-noite."),
        ("Sex 25 dez 2026", "Natal", "Dia de família. No Chipre e na Grécia é também o Natal ortodoxo."),
        ("Qui 31 dez 2026", "Réveillon / Passagem de Ano", "Fogo de artifício, passas ou uvas à meia-noite e roupa branca no Brasil."),
        ("Sex 1 jan 2027", "Ano Novo", "No Chipre e na Grécia corta-se a vasilopita, o bolo com uma moeda escondida."),
        ("Qua 6 jan 2027", "Dia de Reis", "Bolo-rei e Janeiras em Portugal, Folia de Reis no Brasil. Na Grécia e no Chipre é a Teofania."),
        ("Qua 6 – Qui 7 jan 2027", "Natal ortodoxo", "Para as igrejas do calendário juliano, como a russa ou a sérvia."),
    ],
    faq_h="Perguntas sobre as festas",
    faq=[
        ("Quando é o Natal ortodoxo?", "As igrejas ortodoxas que seguem o calendário juliano, como a russa ou a sérvia, celebram o Natal a 7 de janeiro. As igrejas da Grécia e do Chipre usam o calendário juliano revisto e celebram a 25 de dezembro."),
        ("Quando é o Dia de Reis 2027?", "Na quarta-feira, 6 de janeiro de 2027."),
        ("Posso encomendar uma felicitação pessoal da Pava?", "Sim. A Pava grava felicitações de Natal personalizadas com o nome e a mensagem que escolheres. Encomenda-se na nossa página de felicitações (em inglês)."),
    ],
    cta_h="Queres que a Pava felicite alguém pelo nome?",
    cta_p="Encomenda uma felicitação em vídeo personalizada da Pava: as tuas palavras, o nome de quem a recebe, um MP4 por e-mail. A página de encomenda está em inglês; podes escrever-nos em português.",
    cta_btn="Encomendar uma felicitação", order=EN_ORDER,
    rel_h="Leia também",
    related=[(EN_ORDER, "Felicitação de Natal personalizada da Pava (em inglês)"), ("/pt/o-que-pavoes-e-galinhas-podem-comer/", "O que pavões e galinhas podem comer?"), ("/pt/galinhas-e-pavoes-podem-comer-uvas/", "Galinhas e pavões podem comer uvas?"), ("/pt/galinhas-e-pavoes-podem-comer-pao/", "Galinhas e pavões podem comer pão?"), ("/pt/galinhas-e-pavoes-podem-comer-laranjas/", "Galinhas e pavões podem comer laranja?")],
    langs_label="Esta página noutras línguas", fine="As páginas festivas existem em várias línguas; o resto do site está em inglês.",
)
C["de"] = dict(
    title="Frohe Weihnachten von Pava, der Pfauenhenne! Grußvideos und Feiertage 2026–2027",
    desc="Zwei kostenlose Weihnachts- und Neujahrsgrußvideos von Pava, einer Pfauenhenne aus Zypern, zum Teilen, plus alle Termine: Advent, Heiligabend, Weihnachten, Silvester und Heilige Drei Könige.",
    keywords="weihnachtsgruß video, frohe weihnachten video, weihnachtsvideo zum teilen, lustiges weihnachtsvideo, frohes neues jahr 2027 video, pfau weihnachten, heilige drei könige 2027, heiligabend 2026, orthodoxe weihnachten datum, weihnachtsgrüße whatsapp",
    skip="Zum Inhalt springen", home="Start", crumb="Weihnachten mit Pava",
    eyebrow="Weihnachten 2026 · Neujahr 2027 · Zypern",
    h1="Frohe Weihnachten und ein gutes neues Jahr von Pava!",
    lede="Pava ist eine echte Pfauenhenne und lebt bei uns auf Zypern, zusammen mit ihrem besten Freund, einem Hahn, der nicht gut laufen kann. Dieses Jahr hat sie zwei Festtagsgrüße für dich: einen Weihnachtstanz und eine Neujahrs-Pirouette auf dem Eis. Anschauen, teilen und jemandem schicken, der ein Lächeln braucht.",
    note="Die Clips sind animierte Weihnachtsfantasien nach echten Fotos von Pava. Schlittschuhe hat die echte Pava (noch) nicht.",
    videos_h="Pavas Festtagsgrüße",
    v1_name="Pavas Weihnachtstanz", v1_desc="Pava tanzt mit Weihnachtsmütze und flauschigem rot-weißem Fellschal zwischen Lichterketten und Geschenken, dazu Schlittenglöckchen. Untertitel: „Frohe Weihnachten!“",
    v2_name="Pava läuft ins neue Jahr", v2_desc="Pava dreht Pirouetten auf Schlittschuhen, mit Weihnachtsmütze und kleinem roten Cape, rundherum geschmückte Tannen. Untertitel: „Frohes neues Jahr 2027!“",
    share="Kostenlos mit Familie und Freunden teilen. Bitte das Zeichen lemonstudiocy.com im Video lassen.",
    hol_h="Winterfeiertage 2026–2027: die Termine",
    hol_sub="Was wann gefeiert wird, vom Advent bis Heilige Drei Könige.",
    holidays=[
        ("So 20 Dez 2026", "4. Advent", "Die vierte Kerze am Adventskranz brennt."),
        ("Do 24 Dez 2026", "Heiligabend", "Bescherung, Christmette und Familienessen."),
        ("Fr 25 Dez 2026", "1. Weihnachtstag", "Gesetzlicher Feiertag. Auch in Zypern und Griechenland ist heute (orthodoxes) Weihnachten."),
        ("Sa 26 Dez 2026", "2. Weihnachtstag", "Stephanstag, ebenfalls Feiertag."),
        ("Do 31 Dez 2026", "Silvester", "Feuerwerk, Raclette und „Dinner for One“."),
        ("Fr 1 Jan 2027", "Neujahr", "In Zypern und Griechenland wird die Vasilopita mit versteckter Münze angeschnitten."),
        ("Mi 6 Jan 2027", "Heilige Drei Könige", "Feiertag in Bayern, Baden-Württemberg und Sachsen-Anhalt; Sternsinger ziehen von Haus zu Haus."),
        ("Mi 6 – Do 7 Jan 2027", "Orthodoxes Weihnachten", "Für Kirchen nach dem julianischen Kalender, etwa die russische oder serbische."),
    ],
    faq_h="Fragen zu den Feiertagen",
    faq=[
        ("Wann ist orthodoxes Weihnachten?", "Orthodoxe Kirchen mit julianischem Kalender, zum Beispiel die russische oder serbische, feiern Weihnachten am 7. Januar. Die Kirchen Griechenlands und Zyperns nutzen den neujulianischen Kalender und feiern am 25. Dezember."),
        ("Ist Heilige Drei Könige 2027 ein Feiertag?", "Ja, aber nur in Bayern, Baden-Württemberg und Sachsen-Anhalt, am Mittwoch, 6. Januar 2027. In Österreich ist der Tag bundesweit frei."),
        ("Kann ich einen persönlichen Gruß von Pava bestellen?", "Ja. Pava nimmt persönliche Weihnachtsgrüße mit dem Namen und der Nachricht deiner Wahl auf. Bestellt wird auf unserer Grußseite (auf Englisch)."),
    ],
    cta_h="Soll Pava jemanden mit Namen grüßen?",
    cta_p="Bestell einen persönlichen Videogruß von Pava: deine Worte, der Name des Empfängers, als MP4 per E-Mail. Die Bestellseite ist auf Englisch; du kannst uns gern auf Deutsch schreiben.",
    cta_btn="Gruß bestellen", order=EN_ORDER,
    rel_h="Das könnte dich auch interessieren",
    related=[(EN_ORDER, "Persönlicher Weihnachtsgruß von Pava (Englisch)"), ("/de/was-duerfen-pfauen-und-huehner-fressen/", "Was dürfen Pfauen und Hühner fressen?"), ("/de/duerfen-huehner-und-pfauen-trauben-essen/", "Dürfen Hühner und Pfauen Trauben essen?"), ("/de/duerfen-huehner-und-pfauen-brot-essen/", "Dürfen Hühner und Pfauen Brot essen?"), ("/de/duerfen-huehner-und-pfauen-orangen-essen/", "Dürfen Hühner und Pfauen Orangen essen?")],
    langs_label="Diese Seite in anderen Sprachen", fine="Die Festtagsseiten gibt es in mehreren Sprachen; der Rest der Website ist auf Englisch.",
)
C["fr"] = dict(
    title="Joyeux Noël de Pava la paonne ! Vidéos de vœux et dates des fêtes 2026–2027",
    desc="Deux vidéos gratuites de Joyeux Noël et Bonne année de Pava, une paonne de Chypre, à partager, et les dates du réveillon, de Noël, de la Saint-Sylvestre et de l'Épiphanie.",
    keywords="vidéo joyeux noël, vidéo de vœux noël, carte de vœux vidéo, bonne année 2027 vidéo, paon noël, vidéo drôle noël à partager, épiphanie 2027, galette des rois 2027, noël orthodoxe date, réveillon 2026",
    skip="Aller au contenu", home="Accueil", crumb="Noël avec Pava",
    eyebrow="Noël 2026 · Nouvel An 2027 · Chypre",
    h1="Joyeux Noël et bonne année de la part de Pava !",
    lede="Pava est une vraie paonne qui vit avec nous à Chypre, avec son meilleur ami, un coq qui a du mal à marcher. Cette année, elle a deux vœux pour vous : une danse de Noël et une pirouette du Nouvel An sur la glace. Regardez, partagez, envoyez-les à quelqu'un qui a besoin d'un sourire.",
    note="Les clips sont des fantaisies de Noël animées à partir de vraies photos de Pava. La vraie Pava n'a pas (encore) de patins.",
    videos_h="Les vœux de Pava",
    v1_name="La danse de Noël de Pava", v1_desc="Pava danse avec un bonnet de père Noël et une écharpe en fourrure rouge et blanche, entre guirlandes lumineuses et cadeaux, au son des grelots. Sous-titres : « Joyeux Noël ! »",
    v2_name="Pava patine vers la nouvelle année", v2_desc="Pava tourbillonne sur des patins à glace avec un bonnet de père Noël et une petite cape rouge, entourée de sapins décorés. Sous-titres : « Bonne année 2027 ! »",
    share="À partager librement avec la famille et les amis. Merci de garder la mention lemonstudiocy.com sur la vidéo.",
    hol_h="Fêtes d'hiver 2026–2027 : les dates",
    hol_sub="Qui fête quoi, et quand, du réveillon à la galette des rois.",
    holidays=[
        ("Jeu 24 déc 2026", "Réveillon de Noël", "Grand repas en famille et messe de minuit."),
        ("Ven 25 déc 2026", "Noël", "Jour férié. À Chypre et en Grèce, c'est aussi le Noël orthodoxe."),
        ("Jeu 31 déc 2026", "Saint-Sylvestre", "Réveillon du Nouvel An, bisous sous le gui à minuit."),
        ("Ven 1 jan 2027", "Jour de l'An", "À Chypre et en Grèce, on coupe la vasilopita, le gâteau à la pièce cachée."),
        ("Dim 3 jan 2027", "Épiphanie (en France)", "Galette des rois et fève ; la fête officielle tombe le mercredi 6 janvier."),
        ("Mer 6 – Jeu 7 jan 2027", "Noël orthodoxe", "Pour les Églises du calendrier julien, comme l'Église russe ou serbe."),
    ],
    faq_h="Questions sur les fêtes",
    faq=[
        ("Quand est le Noël orthodoxe ?", "Les Églises orthodoxes qui suivent le calendrier julien, comme l'Église russe ou serbe, fêtent Noël le 7 janvier. Les Églises de Grèce et de Chypre suivent le calendrier julien révisé et le fêtent le 25 décembre."),
        ("Quand tire-t-on les rois en 2027 ?", "L'Épiphanie est le 6 janvier, mais en France elle est célébrée le premier dimanche de janvier, soit le dimanche 3 janvier 2027."),
        ("Puis-je commander des vœux personnalisés de Pava ?", "Oui. Pava enregistre des vœux de Noël personnalisés avec le prénom et le message de votre choix. La commande se fait sur notre page de vœux (en anglais)."),
    ],
    cta_h="Vous voulez que Pava souhaite Noël à quelqu'un par son prénom ?",
    cta_p="Commandez une vidéo de vœux personnalisée de Pava : vos mots, le prénom du destinataire, un MP4 par e-mail. La page de commande est en anglais ; vous pouvez nous écrire en français.",
    cta_btn="Commander des vœux", order=EN_ORDER,
    rel_h="À lire aussi",
    related=[(EN_ORDER, "Vœux de Noël personnalisés de Pava (en anglais)"), ("/fr/que-peuvent-manger-paons-et-poules/", "Que peuvent manger les paons et les poules ?"), ("/fr/poules-et-paons-peuvent-ils-manger-raisin/", "Les poules et les paons peuvent-ils manger du raisin ?"), ("/fr/poules-et-paons-peuvent-ils-manger-pain/", "Les poules et les paons peuvent-ils manger du pain ?"), ("/fr/poules-et-paons-peuvent-ils-manger-oranges/", "Les poules et les paons peuvent-ils manger des oranges ?")],
    langs_label="Cette page dans d'autres langues", fine="Les pages de fêtes existent en plusieurs langues ; le reste du site est en anglais.",
)
C["el"] = dict(
    title="Καλά Χριστούγεννα από την Πάβα, το παγώνι! Βίντεο ευχών και γιορτές 2026–2027",
    desc="Δύο δωρεάν βίντεο ευχών για τα Χριστούγεννα και την Πρωτοχρονιά από την Πάβα, μια θηλυκή παγώνα από την Κύπρο, και οι ημερομηνίες: Χριστούγεννα, Πρωτοχρονιά με βασιλόπιτα, Θεοφάνεια.",
    keywords="καλά χριστούγεννα βίντεο, βίντεο ευχές χριστουγέννων, ευχές για την πρωτοχρονιά 2027, καλή χρονιά βίντεο, παγώνι χριστούγεννα, αστείο χριστουγεννιάτικο βίντεο, θεοφάνεια 2027, βασιλόπιτα, κάλαντα, χριστούγεννα κύπρος",
    skip="Μετάβαση στο περιεχόμενο", home="Αρχική", crumb="Χριστούγεννα με την Πάβα",
    eyebrow="Χριστούγεννα 2026 · Πρωτοχρονιά 2027 · Κύπρος",
    h1="Καλά Χριστούγεννα και Καλή Χρονιά από την Πάβα!",
    lede="Η Πάβα είναι μια αληθινή παγώνα που ζει μαζί μας στην Κύπρο, με τον καλύτερό της φίλο, έναν κόκορα που δυσκολεύεται να περπατήσει. Φέτος έχει δύο γιορτινές ευχές για εσάς: έναν χριστουγεννιάτικο χορό και μια πρωτοχρονιάτικη πιρουέτα στον πάγο. Δείτε τις, μοιραστείτε τις και στείλτε τις σε όποιον χρειάζεται ένα χαμόγελο.",
    note="Τα βίντεο είναι γιορτινά κινούμενα σχέδια από πραγματικές φωτογραφίες της Πάβας. Η αληθινή Πάβα δεν έχει (ακόμα) πατίνια.",
    videos_h="Οι ευχές της Πάβας",
    v1_name="Ο χριστουγεννιάτικος χορός της Πάβας", v1_desc="Η Πάβα χορεύει με σκουφάκι Άι-Βασίλη και χνουδωτό κόκκινο-λευκό γούνινο κασκόλ, ανάμεσα σε λαμπάκια και δώρα, με κουδουνάκια έλκηθρου. Υπότιτλοι: «Καλά Χριστούγεννα!»",
    v2_name="Η Πάβα κάνει πατινάζ στη νέα χρονιά", v2_desc="Η Πάβα στροβιλίζεται με πατίνια, σκουφάκι Άι-Βασίλη και μικρή κόκκινη κάπα, ανάμεσα σε στολισμένα έλατα. Υπότιτλοι: «Καλή Χρονιά 2027!»",
    share="Μοιραστείτε τα ελεύθερα με φίλους και οικογένεια. Παρακαλούμε κρατήστε την ένδειξη lemonstudiocy.com στο βίντεο.",
    hol_h="Χειμερινές γιορτές 2026–2027: οι ημερομηνίες",
    hol_sub="Τι γιορτάζουμε και πότε, από την παραμονή των Χριστουγέννων μέχρι τα Θεοφάνεια.",
    holidays=[
        ("Πέμ 24 Δεκ 2026", "Παραμονή Χριστουγέννων", "Τα παιδιά λένε τα κάλαντα από πόρτα σε πόρτα."),
        ("Παρ 25 Δεκ 2026", "Χριστούγεννα", "Η Εκκλησία της Κύπρου και της Ελλάδας γιορτάζει με το αναθεωρημένο Ιουλιανό ημερολόγιο, την ίδια μέρα με τη Δύση."),
        ("Σάβ 26 Δεκ 2026", "Σύναξη της Θεοτόκου", "Δεύτερη μέρα των Χριστουγέννων, αργία στην Κύπρο."),
        ("Πέμ 31 Δεκ 2026", "Παραμονή Πρωτοχρονιάς", "Κάλαντα της Πρωτοχρονιάς, χαρτιά και ρεβεγιόν."),
        ("Παρ 1 Ιαν 2027", "Πρωτοχρονιά – Αγίου Βασιλείου", "Κόβουμε τη βασιλόπιτα· όποιος βρει το φλουρί είναι ο τυχερός της χρονιάς."),
        ("Τετ 6 Ιαν 2027", "Θεοφάνεια (Φώτα)", "Αγιασμός των υδάτων· ο ιερέας ρίχνει τον σταυρό στη θάλασσα."),
        ("Τετ 6 – Πέμ 7 Ιαν 2027", "Χριστούγεννα με το παλιό ημερολόγιο", "Για τη Ρωσική, τη Σερβική και άλλες Εκκλησίες του Ιουλιανού ημερολογίου."),
    ],
    faq_h="Ερωτήσεις για τις γιορτές",
    faq=[
        ("Πότε είναι τα ορθόδοξα Χριστούγεννα;", "Στην Κύπρο και την Ελλάδα στις 25 Δεκεμβρίου, γιατί οι Εκκλησίες τους ακολουθούν το αναθεωρημένο Ιουλιανό ημερολόγιο. Η Ρωσική και η Σερβική Εκκλησία, που ακολουθούν το παλιό Ιουλιανό, γιορτάζουν στις 7 Ιανουαρίου."),
        ("Πότε είναι τα Θεοφάνεια 2027;", "Την Τετάρτη 6 Ιανουαρίου 2027. Είναι δημόσια αργία στην Κύπρο και την Ελλάδα."),
        ("Μπορώ να παραγγείλω προσωπική ευχή από την Πάβα;", "Ναι. Η Πάβα γράφει προσωπικές χριστουγεννιάτικες ευχές με το όνομα και το μήνυμα που θέλετε. Η παραγγελία γίνεται στη σελίδα ευχών (στα αγγλικά)."),
    ],
    cta_h="Θέλετε η Πάβα να ευχηθεί σε κάποιον με το όνομά του;",
    cta_p="Παραγγείλτε μια προσωπική βιντεο-ευχή από την Πάβα: τα δικά σας λόγια, το όνομα του παραλήπτη, ένα MP4 στο email σας. Η σελίδα παραγγελίας είναι στα αγγλικά· μπορείτε να μας γράψετε και στα ελληνικά.",
    cta_btn="Παραγγελία ευχής", order=EN_ORDER,
    rel_h="Διαβάστε επίσης",
    related=[(EN_ORDER, "Προσωπική χριστουγεννιάτικη ευχή από την Πάβα (στα αγγλικά)"), ("/what-can-peacocks-and-chickens-eat/", "Τι τρώνε τα παγώνια και οι κότες; (στα αγγλικά)"), ("/guides/", "Οδηγοί φροντίδας πουλιών (στα αγγλικά)"), ("/about/", "Η Πάβα και το κοτέτσι μας (στα αγγλικά)")],
    langs_label="Αυτή η σελίδα σε άλλες γλώσσες", fine="Οι γιορτινές σελίδες υπάρχουν σε διάφορες γλώσσες· το υπόλοιπο site είναι στα αγγλικά.",
)

e = lambda s: html.escape(s, quote=True)


def xmas_header(header, code):
    """Point the shared Christmas nav item at this language's holiday page."""
    href = PATHS[code]
    if 'class="nav-xmas"' not in header:
        return header
    return re.sub(r'(<a class="nav-xmas" href=")[^"]+(")', rf"\1{href}\2", header, count=1)

order_page = (ROOT / "pava-christmas-greetings/index.html").read_text(encoding="utf-8")
ru_order_page = (ROOT / RU_ORDER.strip("/") / "index.html").read_text(encoding="utf-8")
HEAD_TRACK = with_adsense("\n".join(l for l in order_page.splitlines() if "gtag('consent','default'" in l or 'src="/js/ga.js"' in l))
HEADER_EN = re.search(r"<header class=\"site-header\">.*?</header>", order_page, re.S).group(0)
HEADER_RU = re.search(r"<header class=\"site-header\">.*?</header>", ru_order_page, re.S).group(0)

STYLE = """<style>
.hol-videos{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1.5rem;max-width:760px;margin:1.5rem auto 0}
.hol-video{margin:0;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 10px 30px rgba(20,53,47,.12)}
.hol-video video{display:block;width:100%;height:auto;aspect-ratio:9/16;background:#14352f}
.hol-video figcaption{padding:.9rem 1rem 1.1rem;font-size:.95rem;line-height:1.5}
.hol-list{list-style:none;padding:0;margin:1.5rem 0 0;display:grid;gap:.8rem}
.hol-list li{display:grid;grid-template-columns:minmax(120px,170px) 1fr;gap:.4rem 1rem;padding:.9rem 1rem;background:#fff;border-radius:14px;border-left:4px solid #b3261e}
.hol-list time{font-weight:700;color:#b3261e}
.hol-list strong{display:block}
.hol-list span{grid-column:2;color:#4a5a57}
@media(max-width:560px){.hol-list li{grid-template-columns:1fr}.hol-list span{grid-column:1}}
.hol-cta{text-align:center;max-width:640px;margin:0 auto}
.gr-hero .hol-langs a{color:#f0d48a}
.hol-langs{display:flex;flex-wrap:wrap;gap:.4rem .9rem;justify-content:center;font-size:.9rem;margin-top:.6rem}
</style>"""


def vid(code, kind):
    base = f"/assets/video/christmas/pava_{kind}_{code}"
    return base + ".mp4", base + ".jpg"


def build(code):
    c = C[code]; path = PATHS[code]; url = SITE + path
    v1, p1 = vid(code, "christmas_dance"); v2, p2 = vid(code, "newyear_skating")
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in PATHS.items())
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{PATHS["en"]}">'
    videos_ld = []
    for vu, pu, n, d in [(v1, p1, c["v1_name"], c["v1_desc"]), (v2, p2, c["v2_name"], c["v2_desc"])]:
        videos_ld.append({"@type": "VideoObject", "name": n, "description": d, "thumbnailUrl": SITE + pu,
                          "contentUrl": SITE + vu, "uploadDate": PUB + "T15:00:00+02:00", "duration": "PT10S",
                          "inLanguage": code, "isFamilyFriendly": True, "embedUrl": url,
                          "publisher": {"@id": SITE + "/#organization"}})
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": ["WebPage", "Article"], "@id": url + "#webpage", "url": url, "name": c["title"], "headline": c["h1"],
         "description": c["desc"], "inLanguage": code, "keywords": c["keywords"], "datePublished": PUB, "dateModified": PUB,
         "isPartOf": {"@id": SITE + "/#website"}, "image": SITE + p1,
         "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"},
         "video": [{"@id": url + "#video1"}, {"@id": url + "#video2"}]},
        dict(videos_ld[0], **{"@id": url + "#video1"}), dict(videos_ld[1], **{"@id": url + "#video2"}),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c["home"], "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": url}]},
        {"@type": "Organization", "@id": SITE + "/#organization", "name": "Pava, Hen & Rooster", "url": SITE + "/"},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
    ]}
    hol = "\n".join(f'<li><time>{e(d)}</time><strong>{e(n)}</strong><span>{e(t)}</span></li>' for d, n, t in c["holidays"])
    faq = "\n".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c["faq"])
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in c["related"])
    langs = " ".join(f'<a href="{p}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a>' for l, p in PATHS.items() if l != code)
    header = xmas_header(HEADER_RU if code == "ru" else HEADER_EN, code)
    page = f"""<!doctype html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['desc'])}">
  <meta name="keywords" content="{e(c['keywords'])}">
  <link rel="canonical" href="{url}">
{alts}
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Pava, Hen &amp; Rooster">
  <meta property="og:locale" content="{LOCALE[code]}">
  <meta property="og:title" content="{e(c['title'])}">
  <meta property="og:description" content="{e(c['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}{p1}">
  <meta property="og:image:width" content="540">
  <meta property="og:image:height" content="960">
  <meta property="og:video" content="{SITE}{v1}">
  <meta property="og:video:type" content="video/mp4">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(c['title'])}">
  <meta name="twitter:description" content="{e(c['desc'])}">
  <meta name="twitter:image" content="{SITE}{p1}">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <link rel="stylesheet" href="/css/greetings.css">
  {STYLE}
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{HEAD_TRACK}
</head>
<body class="gr-page">
  <a class="skip" href="#content">{e(c['skip'])}</a>
{header}
<main id="content" class="gr-main">
<section class="gr-hero">
  <div class="gr-wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">{e(c['home'])}</a> · <span>{e(c['crumb'])}</span></nav>
    <p class="eyebrow">{e(c['eyebrow'])}</p>
    <h1>{e(c['h1'])}</h1>
    <p class="lede">{e(c['lede'])}</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="#videos">🎄 {e(c['videos_h'])}</a>
      <a class="btn btn-ghost" href="{c['order']}">{e(c['cta_btn'])}</a>
    </div>
    <nav class="hol-langs" aria-label="{e(c['langs_label'])}">{langs}</nav>
  </div>
</section>

<section class="gr-section" id="videos"><div class="gr-wrap">
  <h2>{e(c['videos_h'])}</h2>
  <div class="hol-videos">
    <figure class="hol-video"><video controls playsinline preload="none" poster="{p1}" width="540" height="960"><source src="{v1}" type="video/mp4"></video><figcaption><strong>{e(c['v1_name'])}</strong><br>{e(c['v1_desc'])}</figcaption></figure>
    <figure class="hol-video"><video controls playsinline preload="none" poster="{p2}" width="540" height="960"><source src="{v2}" type="video/mp4"></video><figcaption><strong>{e(c['v2_name'])}</strong><br>{e(c['v2_desc'])}</figcaption></figure>
  </div>
  <p class="gr-note">{e(c['share'])}</p>
  <p class="gr-note">{e(c['note'])}</p>
</div></section>

<section class="gr-section gr-alt" id="dates"><div class="gr-wrap">
  <h2>{e(c['hol_h'])}</h2>
  <p class="gr-sub">{e(c['hol_sub'])}</p>
  <ul class="hol-list">
{hol}
  </ul>
</div></section>

<section class="gr-section" id="order"><div class="gr-wrap hol-cta">
  <h2>{e(c['cta_h'])}</h2>
  <p>{e(c['cta_p'])}</p>
  <p><a class="btn btn-gold" href="{c['order']}">{e(c['cta_btn'])}</a></p>
</div></section>

<section class="gr-section gr-alt faq" id="faq"><div class="gr-wrap gr-faq">
  <h2>{e(c['faq_h'])}</h2>
{faq}
</div></section>

<section class="gr-section"><div class="gr-wrap">
  <!-- related:start --><section class="related-pages" aria-labelledby="related-h"><h2 id="related-h">{e(c['rel_h'])}</h2><ul>{related}</ul></section><!-- related:end -->
</div></section>
</main>
<footer class="site-footer">
  <div class="footer-inner footer-grid">
    <div>
      <p class="logo-text">Pava, Hen &amp; Rooster</p>
      <p>Anna's bird yard in Cyprus: peafowl, peachicks, and practical answers on feed, eggs, and chicks.</p>
    </div>
    <nav class="footer-nav" aria-label="Footer">
      <a href="/feeding/">Feeding</a>
      <a href="/guides/">Bird care guides</a>
      <a href="/pava-christmas-greetings/">Pava video greetings</a>
      <a href="/about/">About</a>
      <a href="/privacy/">Privacy</a>
      <a href="/contact/">Contact</a>
      <a href="/terms/">Terms</a>
      <a href="/editorial-policy/">Editorial policy</a>
    </nav>
    <nav class="lang-switch" aria-label="{e(c['langs_label'])}">{langs}</nav>
  </div>
  <div class="footer-inner"><p class="fine">{e(c['fine'])}</p></div>
</footer>
<script type="module" src="/js/site.js"></script>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    for code in PATHS:
        build(code)
    # re-apply the Christmas content cluster links that the rebuild above overwrites
    import build_xmas_cluster
    build_xmas_cluster.link_from_existing()
    build_xmas_cluster.link_from_order_pages()
