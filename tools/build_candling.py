#!/usr/bin/env python3
"""Build the egg candling chart tool page in English and Russian.

Outputs: egg-candling-chart/index.html, ru/ovoskopirovanie-yaic-po-dnyam/index.html,
assets/og + assets/pin images, assets/img photo, sitemap entries.
The seven stages and the per-species days come from data/incubation.json, the same model the
incubation calculator uses. The chicken day-by-day events come from the Mississippi State
University Extension publication "The Avian Embryo". Candling timing for chicken eggs follows
University of Illinois Extension.
Usage: python3 tools/build_candling.py
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "i18n"))
import build_pages as bp  # noqa: E402

SITE = bp.SITE
DATE = "2026-12-05"
BRAND = bp.BRAND
EN_PATH = "/egg-candling-chart/"
RU_PATH = "/ru/ovoskopirovanie-yaic-po-dnyam/"
EN_SLUG, RU_SLUG = "egg-candling-chart", "ovoskopirovanie-yaic-po-dnyam"
PHOTO_SRC = ROOT / "tools" / "social-src" / "incubator-chick.jpg"
PHOTO_OUT = "assets/img/candling-chick-in-incubator.jpg"
INC = json.loads((ROOT / "data" / "incubation.json").read_text(encoding="utf-8"))
IDS = ["chicken", "duck", "muscovy", "goose", "quail", "turkey", "peafowl", "guinea", "pheasant"]
SP = {s["id"]: s for s in INC["species"]}
STAGES = INC["stages"]

SRC_MSU = ("The Avian Embryo (Mississippi State University Extension)", "https://www.poultryhelp.com/avianembryo.html")
SRC_IL = ("Candling Eggs, Incubation and Embryology (University of Illinois Extension, archived page)",
          "https://web.archive.org/web/20150503172110/http:/urbanext.illinois.edu/eggs/res26-candling.html")
SRC_IL2 = ("Incubation-Embryology Checklist (Illinois Extension)", "https://extension.illinois.edu/incubation-embryology-checklist")

# ------------------------------------------------------------------ chicken day by day
# (event from MSU list, what candling shows, what to do)
CH_EN = [
    ("The embryo takes shape: gut, spine, nervous system, head and eye begin.", "Nothing to see yet.", "Keep the lid shut and the temperature steady."),
    ("The heart forms and starts to beat; the ear begins.", "Nothing useful to see yet.", "Turn the eggs as your incubator needs."),
    ("Nose, legs and wings begin.", "White shells: a small reddish area with vessels, like a tiny spider.", "A first look is possible in white eggs. Brown shells are still hard to read."),
    ("The tongue begins.", "Fine vessels spread from a dark point in white eggs.", "Wait if you are unsure."),
    ("Reproductive organs form.", "Brown shells: the same web of vessels starts to show.", "Brown eggs can be checked from about now."),
    ("The beak begins.", "Vessels and a dark spot are clearer, even in brown shells.", "A good day for a first fertility check in brown eggs."),
    ("Growth continues; the vessel network spreads.", "A dark spot with firm, distinct vessels around it.", "Main fertility check. Remove clear eggs and eggs with a blood ring or streak."),
    ("Feathers begin.", "The dark mass is larger; vessels look firm.", "Dark or speckled shells: look again if an egg was unclear."),
    ("Growth continues.", "More of the egg is dark; the air cell is easy to see at the blunt end.", "Nothing to do."),
    ("The beak begins to harden.", "A large dark shape with a clear air cell.", "Nothing to do."),
    ("Growth continues.", "Most of the egg looks dark.", "Nothing to do."),
    ("Growth continues.", "Dark mass, air cell slowly larger.", "Nothing to do."),
    ("Scales and claws appear.", "Dark; fine detail is gone, and that is normal.", "Nothing to do."),
    ("The embryo moves into the position for breaking the shell.", "A dark mass filling most of the egg, a clear air cell, sometimes movement.", "Second check around days 14 to 16. Remove any egg that has stopped developing."),
    ("Growth continues.", "Mostly dark.", "Do not candle without a reason."),
    ("Scales, claws and beak become firm and horny.", "Mostly dark.", "Do not candle without a reason."),
    ("The beak turns toward the air cell.", "Dark mass and a defined air cell.", "Get ready for lockdown."),
    ("Final growth; the chick fills the egg.", "Only a dark mass and the air cell.", "Lockdown day: last quick look, stop turning, raise humidity, close the lid."),
    ("The yolk sac begins to enter the body cavity.", "Too dark to read.", "Lid stays shut."),
    ("The yolk sac is fully drawn in. The chick fills the egg except for the air cell.", "Too dark to read. Around now the beak breaks into the air cell.", "Lid stays shut."),
    ("Hatching.", "Pip and hatch.", "Wait. Help is rare; see the lockdown stage on the calculator."),
]
CH_RU = [
    ("Закладывается зародыш: кишечник, позвоночник, нервная система, голова и глаз.", "Пока ничего не видно.", "Крышку не открывайте, температуру держите ровной."),
    ("Формируется сердце и начинает биться; закладывается ухо.", "Пока ничего полезного не видно.", "Переворачивайте яйца так, как требует инкубатор."),
    ("Закладываются нос, ноги и крылья.", "Белая скорлупа: небольшое красноватое пятно с сосудами, похожее на паучка.", "В белых яйцах уже можно взглянуть. Коричневую скорлупу пока трудно читать."),
    ("Закладывается язык.", "В белых яйцах от тёмной точки расходятся тонкие сосуды.", "Если не уверены, подождите."),
    ("Формируются органы размножения.", "Коричневая скорлупа: начинает проступать та же сеть сосудов.", "Коричневые яйца можно проверять примерно с этого дня."),
    ("Закладывается клюв.", "Сосуды и тёмное пятно виднее, даже через коричневую скорлупу.", "Хороший день для первой проверки на оплодотворённость у коричневых яиц."),
    ("Рост продолжается, сеть сосудов разрастается.", "Тёмное пятно, вокруг чёткие плотные сосуды.", "Основная проверка. Уберите чистые яйца и яйца с кровяным кольцом или полоской."),
    ("Закладываются перья.", "Тёмная масса больше, сосуды плотные.", "Тёмная или крапчатая скорлупа: посмотрите ещё раз, если яйцо было неясным."),
    ("Рост продолжается.", "Тёмного в яйце всё больше, воздушная камера хорошо видна на тупом конце.", "Делать ничего не нужно."),
    ("Клюв начинает твердеть.", "Крупная тёмная масса и чёткая воздушная камера.", "Делать ничего не нужно."),
    ("Рост продолжается.", "Большая часть яйца тёмная.", "Делать ничего не нужно."),
    ("Рост продолжается.", "Тёмная масса, воздушная камера понемногу увеличивается.", "Делать ничего не нужно."),
    ("Появляются чешуя и когти.", "Тёмное яйцо, мелких деталей уже нет, и это нормально.", "Делать ничего не нужно."),
    ("Зародыш занимает положение, из которого будет пробивать скорлупу.", "Тёмная масса занимает почти всё яйцо, воздушная камера чёткая, иногда видно движение.", "Вторая проверка в районе 14-16 дня. Уберите яйцо, если развитие остановилось."),
    ("Рост продолжается.", "В основном тёмное.", "Не овоскопируйте без причины."),
    ("Чешуя, когти и клюв становятся твёрдыми, роговыми.", "В основном тёмное.", "Не овоскопируйте без причины."),
    ("Клюв поворачивается к воздушной камере.", "Тёмная масса и чёткая воздушная камера.", "Готовьтесь к закладке на вывод."),
    ("Финальный рост, цыплёнок заполняет яйцо.", "Видны только тёмная масса и воздушная камера.", "День закладки на вывод: последний быстрый взгляд, прекратите переворот, повысьте влажность, закройте крышку."),
    ("Желточный мешок начинает втягиваться в брюшную полость.", "Слишком темно, чтобы что-то разглядеть.", "Крышка остаётся закрытой."),
    ("Желточный мешок полностью втянут. Цыплёнок занимает всё яйцо, кроме воздушной камеры.", "Слишком темно. Примерно сейчас клюв пробивает воздушную камеру.", "Крышка остаётся закрытой."),
    ("Вывод.", "Наклёв и вылупление.", "Ждите. Помощь нужна редко; см. этап «Закладка на вывод» в калькуляторе."),
]

# ------------------------------------------------------------------ ru strings
RU_STAGES = {
    "start": ("Начало", "Зародышевый диск делится, закладывается ось тела. Важны ровное тепло и переворот яиц. Овоскопия пока ничего не покажет."),
    "heart": ("Сердце и сосуды", "Появляются кровеносные сосуды, начинает биться сердце. Не держите крышку открытой: яйцо остывает."),
    "body": ("Формируется тело", "Закладываются глаза, клюв и конечности. Зародыш ещё мал. Если овоскопировать слишком рано, живое яйцо может показаться пустым."),
    "bird": ("Уже похож на птицу", "Контур птичий: большой глаз, шея, зачатки перьев. Живое яйцо темнеет от центра, сосуды расходятся сеткой."),
    "grow": ("Быстрый рост", "Тело быстро растёт и занимает почти всё яйцо. Воздушная камера на тупом конце должна быть видна, но не занимать половину яйца."),
    "turn": ("Поворот к воздушной камере", "Голова поворачивается к воздушной камере, желток начинает втягиваться. Переворачивайте яйца до начала периода покоя перед выводом."),
    "lock": ("Закладка на вывод и наклёв", "В последние дни яйца не переворачивают, влажность выше, крышка закрыта. Птенец наклёвывается сам. Помощь нужна редко, и только когда сосуды в скорлупе высохли."),
}
RU_NAMES = {"chicken": "Курица", "duck": "Утка", "muscovy": "Мускусная утка", "goose": "Гусь", "quail": "Перепел",
            "turkey": "Индейка", "peafowl": "Павлин", "guinea": "Цесарка", "pheasant": "Фазан"}
EN_NAMES = {i: SP[i]["name"] for i in IDS}
EN_NAMES["guinea"] = "Guinea fowl"

UI = {
    "en": dict(
        need="Enter the day the eggs were set, or type today's incubation day.",
        notStarted="Incubation has not started yet", firstCandle="First candling is around day {day}.",
        pastHatch="Past the typical hatch day for {name} (day {days})", window="Hatch window: day {a} to day {b}.",
        dayOf="Day {day} of {total}", afterLock="Lockdown has started. Do not open the lid and do not candle. Wait for the pip.",
        lockToday="Lockdown day. Last quick look if you need it, then stop turning, raise humidity and close the lid.",
        candleToday="Candling day. Work in a dark room, keep it short, and put the eggs straight back.",
        nextCandle="Next candling: day {day}, in {left} day(s).", noMoreCandle="No more candling before lockdown on day {lock}.",
        today="Today", candleDays="Candling days: {days}.", lockDay="Lockdown from day {day}", hatch="Typical hatch: day {days}"),
    "ru": dict(
        need="Укажите дату закладки яиц или введите сегодняшний день инкубации.",
        notStarted="Инкубация ещё не началась", firstCandle="Первая овоскопия примерно на {day}-й день.",
        pastHatch="Типичный день вывода ({name}, день {days}) уже прошёл", window="Окно вывода: с {a}-го по {b}-й день.",
        dayOf="День {day} из {total}", afterLock="Закладка на вывод началась. Не открывайте крышку и не овоскопируйте. Ждите наклёва.",
        lockToday="День закладки на вывод. Если нужно, последний быстрый взгляд, затем прекратите переворот, повысьте влажность и закройте крышку.",
        candleToday="День овоскопии. Работайте в тёмной комнате, недолго, и сразу возвращайте яйца в инкубатор.",
        nextCandle="Следующая овоскопия: {day}-й день, через {left} дн.", noMoreCandle="До закладки на вывод ({lock}-й день) овоскопия больше не нужна.",
        today="Сегодня", candleDays="Дни овоскопии: {days}.", lockDay="Закладка на вывод с {day}-го дня", hatch="Типичный вывод: {days}-й день"),
}

# ru UI chrome for build_pages.tail / share bar
bp.UIS["ru"] = dict(
    code="ru", name="Русский", locale="ru_RU", prefix="/ru", skip="Перейти к содержимому",
    share_title="Поделиться или сохранить на потом", share_hint="Сохраните в Pinterest, отправьте друзьям или скопируйте ссылку.",
    support=dict(eyebrow="Поддержать приют", h="Помогите кошкам, собакам и птицам, которым нужна помощь",
        p1="Пожертвования идут на корм, ежедневный уход, ветеринарную помощь, удобные полы и безопасные вольеры на Кипре. Они помогают кошкам и собакам, от которых отказались владельцы, охотничьим собакам, брошенным на дорогах, а также больным и ослабленным животным и птицам, которые не могут поправиться в тесных клетках и плохих условиях.",
        p2='Если вы поможете, мы поблагодарим так, как действительно сможем: имя на странице <a href="/friends/">друзей проекта</a>, короткое фото- или видеопривет от обитателей и, когда появится новый спасённый питомец, возможность предложить ему имя. Оставьте пожелание в сообщении на WhyDonate или напишите Анне в <a href="https://www.instagram.com/pavahen/" rel="noopener noreferrer" target="_blank">Instagram</a>.',
        btn="Поддержать уход, корм, ветеринара и безопасное место"),
    flock=dict(eyebrow="Приют на Кипре", h="Безопасный приют на Кипре для бездомных, больных и брошенных животных",
        p1="Мы строим на Кипре безопасное место с вольерами для животных и птиц, которым нужна помощь: кошек и собак, от которых отказались владельцы, бездомных и брошенных животных на улицах и дорогах, включая охотничьих собак, а также больных и ослабленных животных и птиц, страдающих в тесных клетках.",
        p2="Наши первые жильцы: Pava, молодая павлиха, и больной спасённый петух, за которым мы ухаживаем каждый день. Больше места поможет принять новых. Пожертвование идёт на корм, уход, ветеринарную помощь и строительство безопасного места. Актуальная сумма указана на WhyDonate; эта страница цифр не выдумывает.",
        link="Читать историю спасения и приюта →", btn="Поддержать уход, корм, ветеринара и безопасное место", share="Поделиться"),
    footer_note="Остальные разделы сайта пока только на английском. Эта страница есть на русском и английском.",
)

L = {
    "en": dict(
        lang="en", path=EN_PATH, slug=EN_SLUG, locale="en_US", names=EN_NAMES,
        title="Egg Candling Chart by Day: Chicken & Peafowl",
        h1="Egg candling chart: what to see on each day",
        desc="Egg candling chart and day-by-day tool for chicken, peafowl, duck, quail, goose and turkey eggs: what to see, when to candle, when lockdown starts.",
        kw=["egg candling chart", "egg candling chart by day", "egg candling day by day", "candling eggs day by day", "egg candling chart with pictures",
            "candling chicken eggs", "candling peafowl eggs", "peafowl egg candling", "duck egg candling chart", "quail egg candling chart",
            "egg candling chart bad eggs", "when to candle eggs", "how to candle eggs", "chicken egg development day by day",
            "blood ring egg", "clear egg candling", "egg lockdown day", "egg incubation calendar", "hatch day calculator"],
        eyebrow="Free tool",
        lede="What a candled egg should look like on each day, and what to do about it. Pick the bird and the day the eggs were set. The tool tells you if today is a candling day, what the embryo is doing, and when lockdown starts.",
        by='By <a href="/about/">Anna</a>, who raises peafowl and peachicks in Cyprus. Updated 2026-12-05.',
        crumbs=("Home", "Incubation calculator", "Egg candling chart"),
        tool_h="Candling day checker",
        f_species="Bird", f_start="Day the eggs were set (day 0)", f_day="Or type today's incubation day", f_btn="Show what to expect",
        note="The set date counts as day zero, as on the incubation calculator. Candling is a guide: shell colour, thickness and your light change what you see.",
        when_h="When to candle",
        when_p=("<p>For chicken eggs, University of Illinois Extension times the first fertility check on day 3 for white shells and day 5 or 6 for brown ones. "
                "Most keepers do one clear look around day 7, a second around days 14 to 16, and a last quick look before lockdown on day 18. "
                "Opening the incubator drops temperature and humidity, so candle on a schedule rather than out of curiosity, and not at all during lockdown.</p>"
                "<p>Peafowl run on a longer clock: 28 days, with a hatch window of day 27 to day 30. Candle about day 10 and day 21, and begin lockdown on day 25. "
                "The peafowl shell is thicker than a chicken's, so veins are harder to see, and a clear look on day 7 can be misleading.</p>"),
        photo_alt="A newly hatched chick next to its shell and an unhatched egg inside a small dome incubator at home in Cyprus",
        photo_cap="A chick hatching in our dome incubator. This is what the last day of the chart looks like from the outside.",
        ch_h="Chicken egg day by day (21 days)",
        ch_p="Column two follows the Mississippi State University Extension list of embryo events. Columns three and four are what candling can show and what to do.",
        ch_th=("Day", "Inside the egg", "What candling shows", "What to do"),
        sp_h="Candling days and stages for nine birds",
        sp_p="The same seven stages the incubation calculator uses, mapped onto each species' days. Candling and lockdown days come from the calculator data.",
        sp_th=("Species", "Days", "Candling days", "Lockdown from", "Hatch window"),
        st_h="Stages by day for each bird",
        st_th0="Stage",
        how_h="How to candle an egg",
        how_steps=[
            "Wash your hands. Dirt and oil on your fingers can carry germs through the shell.",
            "Have the room and the candler ready before you open the incubator. Use a bright, cool LED candler in a dark room. A hot bulb can overheat an egg.",
            "Hold the blunt end of the egg against the light, tilted slightly. Turn it gently to see the whole shape.",
            "Look for three things: a dark spot with a web of red vessels, the size of the air cell at the blunt end, and any movement.",
            "Return the egg the same way up and close the lid. Mark doubtful eggs in pencil and look again in two or three days before you remove them.",
        ],
        see_h="What you see, and what it means",
        see_th=("What you see", "What it means", "What to do"),
        see_rows=[
            ("Dark spot with red vessels spreading like a spider", "A live, developing embryo.", "Put it back."),
            ("Even glow, maybe a faint yolk shadow, no vessels", "Infertile, or died before it showed.", "Clear eggs can be removed at a confident check."),
            ("A ring or streak of blood", "The embryo has died; the blood draws away and forms a ring.", "Remove it."),
            ("Dark spot stuck to the shell, no vessels", "The embryo stopped developing.", "Recheck once if unsure, then remove."),
            ("Cracked or weeping shell", "Spoiling risk for the whole set.", "Remove it."),
        ],
        see_p="University of Illinois Extension advises removing clear eggs and eggs with blood rings or streaks, because embryos that die early decay and can look like rotten eggs. A spoiling egg left in a warm incubator can leak and soil the others.",
        dark_h="Dark, speckled and blue-green shells",
        dark_p="Dark brown, speckled, green and blue shells let less light through. Wait until day 8 or later for the first check, use a brighter light in a fully dark room, and look a second time before you decide an egg is clear.",
        rel_h="Related",
        faq=[
            ("When should you candle chicken eggs?", "Most keepers candle on day 7, again around day 14 to 16, and take a last quick look on day 18 before lockdown. University of Illinois Extension times the first check on day 3 for white shells and day 5 or 6 for brown ones."),
            ("When should you candle peafowl eggs?", "Peafowl take about 28 days, with a hatch window of day 27 to day 30. Candle about day 10 and day 21, and start lockdown on day 25. The thick shell hides detail early on, so a clear look on day 7 is not reliable."),
            ("What does a blood ring mean when candling?", "The embryo has died. The blood vessels pull away from it and form a ring or streak inside the shell. Remove the egg."),
            ("Does candling hurt the eggs?", "Not if you are quick and the light is cool. The risk is cooling the egg for too long, or a hot bulb heating it. Do not candle during lockdown."),
            ("Can I candle eggs during lockdown?", "No. After lockdown starts, the lid stays shut. The egg is too dark to read, and the cooling and humidity drop cost more than a look is worth."),
            ("What if I cannot see anything on day 7?", "Check the shell colour first. Dark shells need a stronger light and a few more days. If the egg is still clear at the second check, it was probably infertile or stopped very early."),
        ],
        sources_h="Sources", src_note="",
        disclaimer="This page is general incubation information. If you have a sick bird, see an avian vet.",
        fine_tool="Not a substitute for your own eyes: always compare with the egg in your hand.",
        keywords_label="Keywords",
        ld_app="Pava, Hen & Rooster egg candling chart",
        ld_app_desc="Day-by-day egg candling chart for chicken, peafowl, duck, quail, goose, turkey, Muscovy, guinea fowl and pheasant eggs.",
        ld_howto="How to candle an egg",
        img_alt="A newly hatched chick next to its shell and an unhatched egg in a dome incubator, with the title Egg candling chart",
        eyebrow_img="FREE TOOL", sub_img="What to see on every day of incubation",
        img_title="Egg Candling Chart",
    ),
    "ru": dict(
        lang="ru", path=RU_PATH, slug=RU_SLUG, locale="ru_RU", names=RU_NAMES,
        title="Овоскопирование яиц по дням: таблица",
        h1="Овоскопирование яиц по дням: что видно в каждый день",
        desc="Овоскопирование яиц по дням: таблица и калькулятор для кур, павлинов, уток, перепелов, гусей и индеек. Когда овоскопировать и когда закладка на вывод.",
        kw=["овоскопирование яиц по дням", "овоскопирование яиц по дням фото", "овоскопирование куриных яиц по дням", "овоскопирование куриных яиц по дням фото",
            "овоскопирование индюшиных яиц по дням", "овоскопирование гусиных яиц по дням", "овоскопирование павлиньих яиц", "овоскопирование утиных яиц",
            "овоскопирование перепелиных яиц", "таблица овоскопирования", "когда овоскопировать яйца", "как делать овоскопирование",
            "кровяное кольцо в яйце", "закладка на вывод", "инкубация куриных яиц по дням", "календарь инкубации", "калькулятор инкубации яиц"],
        eyebrow="Бесплатный инструмент",
        lede="Как должно выглядеть яйцо на просвет в каждый день инкубации и что с ним делать. Выберите птицу и дату закладки яиц: инструмент подскажет, нужна ли сегодня овоскопия, что происходит с зародышем и когда начинается закладка на вывод.",
        by='Автор: <a href="/about/">Анна</a>, она выращивает павлинов и павлинят на Кипре. Обновлено 5 декабря 2026 (2026-12-05).',
        crumbs=("Главная", "Калькулятор инкубации (на английском)", "Овоскопирование по дням"),
        tool_h="Что делать сегодня",
        f_species="Птица", f_start="Дата закладки яиц (день 0)", f_day="Или введите сегодняшний день инкубации", f_btn="Показать, что ожидать",
        note="Дата закладки считается нулевым днём, как в калькуляторе инкубации. Овоскопия — ориентир: цвет и толщина скорлупы и ваш овоскоп меняют картину.",
        when_h="Когда овоскопировать",
        when_p=("<p>Для куриных яиц Университет Иллинойса (Illinois Extension) рекомендует первую проверку на оплодотворённость на 3-й день для белой скорлупы и на 5-й или 6-й для коричневой. "
                "Большинство владельцев смотрят яйца один раз около 7-го дня, второй раз в районе 14-16 дня и в последний раз быстро перед закладкой на вывод на 18-й день. "
                "Каждое открытие инкубатора снижает температуру и влажность, поэтому овоскопируйте по расписанию, а не из любопытства, и совсем не овоскопируйте в период закладки на вывод.</p>"
                "<p>У павлинов срок дольше: 28 дней, окно вывода с 27-го по 30-й день. Овоскопируйте примерно на 10-й и 21-й день, закладка на вывод с 25-го дня. "
                "Скорлупа у павлина толще, чем у курицы, поэтому сосуды видны хуже, и «чистый» вид на 7-й день может обмануть.</p>"),
        photo_alt="Только что вылупившийся цыплёнок рядом со скорлупой и невылупившимся яйцом в небольшом купольном инкубаторе дома на Кипре",
        photo_cap="Цыплёнок вылупляется в нашем купольном инкубаторе. Так выглядит последний день таблицы снаружи.",
        ch_h="Куриное яйцо по дням (21 день)",
        ch_p="Во втором столбце события развития зародыша по списку Extension Университета штата Миссисипи. В третьем и четвёртом столбцах: что покажет овоскопия и что делать.",
        ch_th=("День", "Что внутри яйца", "Что видно на просвет", "Что делать"),
        sp_h="Дни овоскопии и закладки на вывод для девяти птиц",
        sp_p="Те же семь этапов, что в калькуляторе инкубации, разложенные по дням каждого вида. Дни овоскопии и закладки взяты из данных калькулятора.",
        sp_th=("Вид", "Дней", "Дни овоскопии", "Закладка с", "Окно вывода"),
        st_h="Этапы по дням для каждой птицы",
        st_th0="Этап",
        how_h="Как овоскопировать яйцо",
        how_steps=[
            "Вымойте руки. Грязь и жир с пальцев могут попасть через скорлупу внутрь.",
            "Подготовьте комнату и овоскоп до того, как откроете инкубатор. Используйте яркий холодный светодиодный овоскоп в тёмной комнате. Горячая лампа может перегреть яйцо.",
            "Приложите тупой конец яйца к свету, слегка наклонив. Осторожно поворачивайте, чтобы рассмотреть всю форму.",
            "Ищите три вещи: тёмное пятно с сетью красных сосудов, размер воздушной камеры на тупом конце и любое движение.",
            "Верните яйцо той же стороной вверх и закройте крышку. Сомнительные яйца пометьте карандашом и посмотрите ещё раз через два-три дня, прежде чем убирать.",
        ],
        see_h="Что вы видите и что это значит",
        see_th=("Что видно", "Что это значит", "Что делать"),
        see_rows=[
            ("Тёмное пятно, от него красные сосуды расходятся «паучком»", "Живой развивающийся зародыш.", "Вернуть в инкубатор."),
            ("Ровное свечение, возможно слабая тень желтка, сосудов нет", "Неоплодотворённое яйцо или зародыш погиб до того, как стал виден.", "«Чистые» яйца можно убрать при уверенной проверке."),
            ("Кольцо или полоска крови", "Зародыш погиб: кровь отходит от него и образует кольцо.", "Убрать."),
            ("Тёмное пятно, прилипшее к скорлупе, сосудов нет", "Развитие зародыша остановилось.", "Если не уверены, посмотреть ещё раз, затем убрать."),
            ("Треснувшая или «плачущая» скорлупа", "Риск порчи для всей закладки.", "Убрать."),
        ],
        see_p="Университет Иллинойса (Illinois Extension) советует убирать чистые яйца и яйца с кровяными кольцами или полосками: погибшие на раннем этапе зародыши разлагаются и становятся похожи на тухлые яйца. Портящееся яйцо в тёплом инкубаторе может протечь и испачкать остальные.",
        dark_h="Тёмная, крапчатая и голубовато-зелёная скорлупа",
        dark_p="Тёмно-коричневая, крапчатая, зелёная и голубая скорлупа пропускает меньше света. Первую проверку делайте не раньше 8-го дня, используйте более яркий свет в полностью тёмной комнате и посмотрите ещё раз, прежде чем решить, что яйцо чистое.",
        rel_h="Читайте также",
        faq=[
            ("Когда овоскопировать куриные яйца?", "Большинство владельцев овоскопируют на 7-й день, ещё раз около 14-16 дня и быстро смотрят в последний раз на 18-й день перед закладкой на вывод. Illinois Extension назначает первую проверку на 3-й день для белой скорлупы и на 5-й или 6-й для коричневой."),
            ("Когда овоскопировать павлиньи яйца?", "Павлины высиживаются около 28 дней, окно вывода с 27-го по 30-й день. Овоскопируйте примерно на 10-й и 21-й день, закладка на вывод с 25-го дня. Толстая скорлупа скрывает детали в начале, поэтому «чистый» вид на 7-й день ненадёжен."),
            ("Что означает кровяное кольцо при овоскопировании?", "Зародыш погиб. Кровеносные сосуды отходят от него и образуют кольцо или полоску внутри скорлупы. Яйцо нужно убрать."),
            ("Вредит ли овоскопирование яйцам?", "Нет, если вы работаете быстро и свет холодный. Риск в том, что яйцо слишком долго остывает или нагревается горячей лампой. В период закладки на вывод овоскопию не проводят."),
            ("Можно ли овоскопировать в период закладки на вывод?", "Нет. После начала закладки крышка остаётся закрытой. Яйцо слишком тёмное, чтобы что-то разглядеть, а падение температуры и влажности вредит больше, чем польза от взгляда."),
            ("Что делать, если на 7-й день ничего не видно?", "Сначала посмотрите на цвет скорлупы. Тёмной скорлупе нужен более яркий свет и ещё несколько дней. Если яйцо остаётся чистым и при второй проверке, оно, скорее всего, неоплодотворённое или развитие остановилось очень рано."),
        ],
        sources_h="Источники", src_note="Источники на английском языке.",
        disclaimer="Эта страница даёт общую информацию об инкубации. Если у вас больная птица, обратитесь к ветеринару, который работает с птицами.",
        fine_tool="Не заменяет ваши глаза: всегда сравнивайте с яйцом у вас в руках.",
        keywords_label="Ключевые слова",
        ld_app="Овоскопирование яиц по дням: таблица и калькулятор Pava, Hen & Rooster",
        ld_app_desc="Таблица овоскопирования по дням для яиц курицы, павлина, утки, перепела, гуся, индейки, мускусной утки, цесарки и фазана.",
        ld_howto="Как овоскопировать яйцо",
        img_alt="Только что вылупившийся цыплёнок рядом со скорлупой и невылупившимся яйцом в купольном инкубаторе и заголовок «Овоскопирование яиц по дням»",
        eyebrow_img="БЕСПЛАТНЫЙ ИНСТРУМЕНТ", sub_img="Что видно в каждый день инкубации",
        img_title="Овоскопирование яиц по дням",
    ),
}

# ------------------------------------------------------------------ helpers
def esc(s):
    return html.escape(s, quote=True)


def stage_for_day(day, total):
    f = (day - 0.5) / total
    for st in STAGES:
        if st["from"] <= f < st["to"]:
            return st
    return STAGES[-1]


def stage_ranges(species):
    """stage id -> (first_day, last_day) for the species, or None"""
    out = {}
    for d in range(1, species["days"] + 1):
        sid = stage_for_day(d, species["days"])["id"]
        a, b = out.get(sid, (d, d))
        out[sid] = (min(a, d), max(b, d))
    return out


def stage_text(lang, st):
    if lang == "ru":
        return RU_STAGES[st["id"]]
    return st["title"], st["text"]


def rng(a, b, lang):
    return f"{a}" if a == b else f"{a}–{b}"


def url(lang):
    return SITE + L[lang]["path"]


def head(lang, title_html, desc, kw, graph):
    c = L[lang]
    u = url(lang)
    img = f"{SITE}/assets/og/{c['slug']}.jpg"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    alt = (f'  <link rel="alternate" hreflang="en" href="{SITE}{EN_PATH}">\n'
           f'  <link rel="alternate" hreflang="ru" href="{SITE}{RU_PATH}">\n'
           f'  <link rel="alternate" hreflang="x-default" href="{SITE}{EN_PATH}">\n')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{title_html}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="keywords" content="{esc(", ".join(kw))}">
  <link rel="canonical" href="{u}">
{alt}  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{esc(BRAND)}">
  <meta property="og:locale" content="{c["locale"]}">
  <meta property="og:title" content="{title_html}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{u}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(c["img_alt"])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title_html}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{img}">
  <meta name="twitter:image:alt" content="{esc(c["img_alt"])}">
  <meta name="pinterest-rich-pin" content="true">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <script type="application/ld+json">{ld}</script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}window.gtag=window.gtag||gtag;gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);(function(){{try{{if(localStorage.getItem('lemonstudiocy-consent')==='accepted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}}}catch(e){{}}}})();</script>
  <script src="/js/ga.js" defer></script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>
</head>
'''


def build(lang):
    c = L[lang]
    ui = UI[lang]
    names = c["names"]
    u = url(lang)
    title_html = esc(c["title"]) + " | " + esc(BRAND)
    assert len(c["title"] + " | " + BRAND) <= 70, len(c["title"] + " | " + BRAND)
    assert 50 <= len(c["desc"]) <= 170, len(c["desc"])
    # data for the tool
    stages = [dict(id=s["id"], **dict(zip(("title", "text"), stage_text(lang, s))), **{"from": s["from"], "to": s["to"]}) for s in STAGES]
    species = [dict(id=i, name=names[i], days=SP[i]["days"], range=SP[i]["range"], candling=SP[i]["candling"], lockdown=SP[i]["lockdown"]) for i in IDS]
    tool_data = json.dumps(dict(stages=stages, species=species, ui=ui), ensure_ascii=False).replace("</", "<\\/")
    opts = "\n".join(f'<option value="{i}">{esc(names[i])}</option>' for i in IDS)
    # chicken table
    rows = CH_RU if lang == "ru" else CH_EN
    ch_rows = "\n".join(f"<tr><td>{n}</td><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(d)}</td></tr>" for n, (a, b, d) in enumerate(rows, 1))
    ch_head = "".join(f"<th>{esc(t)}</th>" for t in c["ch_th"])
    # species table
    sp_rows = ""
    for i in IDS:
        s = SP[i]
        win = f"{s['range'][0]}–{s['range'][1]}" if s["range"][0] != s["range"][1] else f"{s['days']}"
        sp_rows += f"<tr><th scope=\"row\">{esc(names[i])}</th><td>{s['days']}</td><td>{esc(', '.join(map(str, s['candling'])))}</td><td>{s['lockdown']}</td><td>{win}</td></tr>\n"
    sp_head = "".join(f"<th>{esc(t)}</th>" for t in c["sp_th"])
    # stages by day table
    st_head = f"<th>{esc(c['st_th0'])}</th>" + "".join(f"<th>{esc(names[i])}</th>" for i in IDS)
    st_rows = ""
    ranges = {i: stage_ranges(SP[i]) for i in IDS}
    for s in STAGES:
        title = stage_text(lang, s)[0]
        cells = "".join(f"<td>{rng(*ranges[i][s['id']], lang)}</td>" if s["id"] in ranges[i] else "<td>–</td>" for i in IDS)
        st_rows += f"<tr><th scope=\"row\">{esc(title)}</th>{cells}</tr>\n"
    how = "".join(f"<li>{esc(t)}</li>" for t in c["how_steps"])
    see_head = "".join(f"<th>{esc(t)}</th>" for t in c["see_th"])
    see_rows = "".join("<tr>" + "".join(f"<td>{esc(x)}</td>" for x in r) + "</tr>" for r in c["see_rows"])
    faq_html = bp.faq_html({"h_faq": "FAQ" if lang == "en" else "Частые вопросы"}, c["faq"])
    srcs = [SRC_MSU, SRC_IL, SRC_IL2]
    src_html = "\n".join(f'<li><a href="{esc(h)}" rel="noopener noreferrer" target="_blank">{esc(t)}</a></li>' for t, h in srcs)
    src_note = f'<p class="fine">{esc(c["src_note"])}</p>' if c["src_note"] else ""
    other = "ru" if lang == "en" else "en"
    switch = ('<nav class="lang-switch" aria-label="Language">' +
              (f'<span aria-current="page" lang="en">English</span> · <a href="{RU_PATH}" hreflang="ru" lang="ru">Русский</a>' if lang == "en"
               else f'<a href="{EN_PATH}" hreflang="en" lang="en">English</a> · <span aria-current="page" lang="ru">Русский</span>') + '</nav>')
    crumbs = c["crumbs"]
    rel_links = (f'<ul><li><a href="/incubation/">{"Bird incubation calculator" if lang == "en" else "Калькулятор инкубации (на английском)"}</a></li>'
                 f'<li><a href="/guides/incubation-period-by-bird-species/">{"Incubation period by bird species" if lang == "en" else "Сроки инкубации по видам птиц (на английском)"}</a></li>'
                 f'<li><a href="/guides/found-a-baby-bird/">{"Found a baby bird: what to do" if lang == "en" else "Нашли птенца: что делать (на английском)"}</a></li></ul>')
    article = f'''<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">{esc(crumbs[0])}</a> · <a href="/incubation/">{esc(crumbs[1])}</a> · <span>{esc(crumbs[2])}</span></nav>
{switch}
<article>
  <header>
    <p class="eyebrow">{esc(c["eyebrow"])}</p>
    <h1>{esc(c["h1"])}</h1>
    <p class="lede">{esc(c["lede"])}</p>
    <p class="fine">{c["by"]}</p>
  </header>
  <section class="checker-card" id="candling-tool" aria-labelledby="tool-h">
    <h2 id="tool-h">{esc(c["tool_h"])}</h2>
    <form id="candle-form" action="{c["path"]}" method="get">
      <label>{esc(c["f_species"])}
        <select name="species" required>
{opts}
        </select>
      </label>
      <label>{esc(c["f_start"])}
        <input name="start" type="date">
      </label>
      <label>{esc(c["f_day"])}
        <input name="day" type="number" min="0" max="40" inputmode="numeric">
      </label>
      <button class="btn btn-gold" type="submit">{esc(c["f_btn"])}</button>
    </form>
    <div id="candle-result" aria-live="polite"></div>
    <p class="note">{esc(c["note"])}</p>
    <script type="application/json" id="candling-data">{tool_data}</script>
  </section>
  <section>
    <h2>{esc(c["when_h"])}</h2>
    {c["when_p"]}
    <figure>
      <img src="/{PHOTO_OUT}" width="540" height="960" alt="{esc(c["photo_alt"])}" loading="lazy" decoding="async">
      <figcaption class="fine">{esc(c["photo_cap"])}</figcaption>
    </figure>
  </section>
  <section>
    <h2>{esc(c["ch_h"])}</h2>
    <p>{esc(c["ch_p"])}</p>
    <div class="table-wrap"><table><thead><tr>{ch_head}</tr></thead><tbody>
{ch_rows}
</tbody></table></div>
  </section>
  <section>
    <h2>{esc(c["sp_h"])}</h2>
    <p>{esc(c["sp_p"])}</p>
    <div class="table-wrap"><table><thead><tr>{sp_head}</tr></thead><tbody>
{sp_rows}</tbody></table></div>
    <h3>{esc(c["st_h"])}</h3>
    <div class="table-wrap"><table><thead><tr>{st_head}</tr></thead><tbody>
{st_rows}</tbody></table></div>
  </section>
  <section>
    <h2>{esc(c["how_h"])}</h2>
    <ol id="candling-steps">{how}</ol>
  </section>
  <section>
    <h2>{esc(c["see_h"])}</h2>
    <div class="table-wrap"><table><thead><tr>{see_head}</tr></thead><tbody>{see_rows}</tbody></table></div>
    <p>{esc(c["see_p"])}</p>
    <h3>{esc(c["dark_h"])}</h3>
    <p>{esc(c["dark_p"])}</p>
  </section>
{faq_html}  <section>
    <h2>{esc(c["rel_h"])}</h2>
    {rel_links}
  </section>
  <section>
    <h2>{esc(c["sources_h"])}</h2>
    {src_note}
    <ol class="sources">
{src_html}
    </ol>
    <p class="fine">{esc(c["disclaimer"])}</p>
  </section>
</article>
'''
    # json-ld
    steps = [{"@type": "HowToStep", "position": n, "text": t, "url": u + "#candling-steps"} for n, t in enumerate(c["how_steps"], 1)]
    graph = [dict(n, inLanguage=["en", "ru"]) if n["@type"] == "WebSite" else n for n in bp.ld_nodes]
    graph += [
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": c["title"] + " | " + BRAND, "description": c["desc"], "inLanguage": lang,
         "isPartOf": {"@id": SITE + "/#website"}, "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/assets/og/{c['slug']}.jpg"},
         "datePublished": DATE, "dateModified": DATE, "keywords": ", ".join(c["kw"]), "author": {"@id": SITE + "/#anna"}, "publisher": {"@id": SITE + "/#organization"}},
        {"@type": "WebApplication", "name": c["ld_app"], "applicationCategory": "ReferenceApplication", "operatingSystem": "Any", "url": u,
         "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": c["ld_app_desc"], "keywords": ", ".join(c["kw"])},
        {"@type": "HowTo", "name": c["ld_howto"], "inLanguage": lang, "image": f"{SITE}/{PHOTO_OUT}", "step": steps},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
        {"@type": "ImageObject", "contentUrl": f"{SITE}/{PHOTO_OUT}", "caption": c["photo_cap"], "description": c["photo_alt"], "width": 540, "height": 960},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": crumbs[0], "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumbs[1], "item": SITE + "/incubation/"},
            {"@type": "ListItem", "position": 3, "name": crumbs[2]}]},
    ]
    desc = c["desc"]
    out = head(lang, title_html, desc, c["kw"], graph)
    top = bp.body_top(lang)
    out += top
    out += article
    out += bp.share_bar(lang, c["path"], c["slug"], title_html, desc, c["h1"])
    out += bp.tail(lang)
    out = out.replace('<script type="module" src="/js/site.js"></script>',
                      '<script type="module" src="/js/site.js"></script>\n  <script type="module" src="/js/candling.js"></script>')
    d = ROOT / c["path"].strip("/")
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")


def images():
    import make_social_images as m
    from PIL import Image
    im = Image.open(PHOTO_SRC).convert("RGB")
    im = im.resize((540, 960), Image.LANCZOS)
    (ROOT / PHOTO_OUT).parent.mkdir(parents=True, exist_ok=True)
    im.save(ROOT / PHOTO_OUT, quality=82, optimize=True, progressive=True)
    for lang in ("en", "ru"):
        c = L[lang]
        m.og_image(c["slug"], c["eyebrow_img"], c["img_title"], c["sub_img"], [("incubator-chick", 0.55)])
        m.pin_image(c["slug"], c["eyebrow_img"], c["img_title"], c["sub_img"], [("incubator-chick", 0.55)])


def sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"\s*<!-- candling:start -->.*?<!-- candling:end -->", "", s, flags=re.S)
    block = "  <!-- candling:start -->\n"
    for lang in ("en", "ru"):
        block += (f"  <url>\n    <loc>{url(lang)}</loc>\n    <lastmod>{DATE}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n"
                  f'    <xhtml:link rel="alternate" hreflang="en" href="{url("en")}"/>\n'
                  f'    <xhtml:link rel="alternate" hreflang="ru" href="{url("ru")}"/>\n'
                  f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en")}"/>\n  </url>\n')
    block += "  <!-- candling:end -->\n"
    s = s.replace("</urlset>", block + "</urlset>")
    p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    images()
    for lg in ("en", "ru"):
        build(lg)
    sitemap()
    print("built candling chart: en + ru")
