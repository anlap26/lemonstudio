#!/usr/bin/env python3
"""Builds the Pava Christmas greetings order page (en + ru).

    python3 tools/build_greetings.py

PRICES and SETTINGS below are the single place to edit prices, the order
deadline, the order e-mail and the payment wording. Re-run the script and
commit /pava-christmas-greetings/ and /ru/rozhdestvenskie-videopozdravleniya-ot-pavy/.

Real clips: drop MP4 files named sample-1.mp4, sample-2.mp4, sample-3.mp4 into
assets/video/greetings/ and re-run. The SAMPLE photo is then replaced by a
playable video (the clean photo is used as its poster).
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://lemonstudiocy.com"
EN_PATH = "/pava-christmas-greetings/"
RU_PATH = "/ru/rozhdestvenskie-videopozdravleniya-ot-pavy/"

# ---------------------------------------------------------------- edit here
SETTINGS = {
    "email": "lemonstudiocy@gmail.com",
    "currency": "EUR",
    "symbol": "€",
    "max_message_chars": 300,
    "order_by": "2026-12-19",       # recommended last order date for Christmas
    "order_by_label": {"en": "19 December", "ru": "19 декабря"},
    "valid_until": "2026-12-24",    # schema.org priceValidUntil
}
PRICES = {
    "single": 15,    # one greeting
    "pack5": 65,     # 5 greetings (13 each)
    "pack10": 120,   # 10 greetings (12 each)
    # add-ons, per greeting
    "cake": 4,
    "card": 3,
    "gift": 4,
    "confetti": 3,
    "text": 5,       # your own words on screen
    # express is flat, once per order
    "express": 7,
}
# -------------------------------------------------------------------------

ADDON_ORDER = ["cake", "card", "gift", "confetti", "text", "express"]
S = SETTINGS["symbol"]


def eur(n):
    return f"{S}{n}"


def each(n):
    v = PRICES["pack%d" % n] / n
    return eur(f"{v:.2f}".rstrip("0").rstrip("."))


COPY = {
    "en": {
        "lang": "en", "locale": "en_US", "path": EN_PATH, "other": RU_PATH, "other_lang": "ru",
        "other_label": "Русская версия",
        "title": "Christmas Video Greeting from Pava the Peahen, 2026",
        "desc": f"A personal Christmas video greeting from Pava the peahen, with an English voiceover. From {eur(PRICES['single'])}, with office packs of 5 and 10. Pay in advance by Revolut.",
        "keywords": "christmas video greeting, personalised christmas video, christmas greeting from a peacock, peahen christmas video, personalized video message, corporate christmas greetings, office christmas video, funny christmas gift 2026, unique christmas greeting Cyprus, Pava the peahen",
        "og_alt": "Pava the peahen looking at the camera",
        "hero_alt": "Close-up of Pava the peahen with her crest of feathers, looking straight at the camera",
        "nav": [("/feeding/", "Feeding"), ("/incubation/", "Incubation"), ("/guides/", "Guides"), ("/sanctuary/", "Sanctuary"), ("/about/", "About"), ("/pava-christmas-holidays/", "Christmas")],
        "crumbs": [("/", "Home"), (None, "Christmas video greetings")],
        "eyebrow": "Christmas 2026 · Cyprus",
        "h1": "A Christmas video greeting from Pava the peahen",
        "lede": f"A short, personal video for someone you love, or for your whole team. Pava turns up in her festive best, an English voiceover says your words, and you get an MP4 you can send on straight away.",
        "price_from": f"From {eur(PRICES['single'])} per greeting",
        "cta_order": "Order a greeting",
        "cta_how": "How it works",
        "hero_note": f"Order by {SETTINGS['order_by_label']['en']} to be safe for Christmas. Delivery by email.",
        "how_h": "How it works",
        "steps": [
            ("Tell us who it is for", "Fill in the short form: who the greeting is for, what you want said, and any extras. It opens an email to us, nothing is sent until you press send."),
            ("We confirm and you pay", "We reply to check the details and the delivery date, then send you a Revolut payment link. Payment is in advance, and we start once it arrives."),
            ("Pava does her thing", "We record the greeting with an English voiceover and festive props, and email you a download link. Vertical and horizontal MP4, ready to forward."),
        ],
        "pack_h": "Packages and add-ons",
        "pack_lede": "Prices are in euros and include the voiceover, Pava, festive props and a nice background.",
        "pkgs": [
            ("single", "Single greeting", "1 personal greeting", "For one person or one family.", None),
            ("pack5", "Team pack", "5 greetings", f"{each(5)} each. Good for a small team or a family round.", "Save " + eur(5 * PRICES["single"] - PRICES["pack5"])),
            ("pack10", "Office pack", "10 greetings", f"{each(10)} each. One greeting per colleague, client or friend.", "Save " + eur(10 * PRICES["single"] - PRICES["pack10"])),
        ],
        "pkg_each": "per greeting",
        "addons_h": "Add-ons",
        "addons_note": "Add-ons are priced per greeting, except express, which is once per order.",
        "addons": {
            "cake": ("Cake", "A little Christmas cake appears in the scene."),
            "card": ("Card", "A greeting card with your recipient's name on it."),
            "gift": ("Gift", "A wrapped present next to Pava."),
            "confetti": ("Confetti", "A burst of confetti at the big moment."),
            "text": ("Custom text on screen", "Your own words as a caption or banner."),
            "express": ("24h express", "Delivered within 24 hours of payment confirmation. Once per order."),
        },
        "samples_h": "Samples",
        "samples_lede": "The first clips are being filmed this week. Until they are ready, these are placeholder photos of Pava, clearly marked SAMPLE. Your greeting will be a real video.",
        "samples": [
            ("Standard greeting", "Pava with a short message for one person. Placeholder photo."),
            ("With confetti and a cake", "The party version. Placeholder photo."),
            ("Office greeting", "One clip per colleague, same style. Placeholder photo."),
        ],
        "sample_badge": "Sample photo, not the final video",
        "corp_h": "Office and corporate Christmas packages",
        "corp_p1": "Send something your clients and colleagues will actually watch to the end. Pick a pack, send us the list of names and any wording you want, and each person gets their own greeting.",
        "corp_list": [
            f"Team pack: 5 greetings for {eur(PRICES['pack5'])}",
            f"Office pack: 10 greetings for {eur(PRICES['pack10'])}",
            "More than 10? Tell us how many in the form and we will quote you.",
            "Add-ons work the same way, so you can give every greeting a cake or confetti.",
            "Same Pava, your company name or message on screen if you add the custom text option.",
        ],
        "corp_cta": "Order a pack",
        "order_h": "Order your greeting",
        "order_lede": "Fill this in and press the button. It opens an email to us with your order already written. Nothing is charged yet.",
        "f_pkg": "Package", "f_pkg_opts": {"single": "Single greeting", "pack5": "Team pack, 5 greetings", "pack10": "Office pack, 10 greetings"},
        "f_name": "Your name", "f_email": "Your email",
        "f_rec": "Recipient name (or names, one per line for a pack)",
        "f_msg": "What should the greeting say?", "f_msg_hint": "Up to {n} characters. Names, a joke, a memory, anything. Leave it blank and we will write something warm.",
        "f_chars": "characters left",
        "f_addons": "Add-ons",
        "f_date": "Desired delivery date", "f_date_hint": "Express orders are delivered within 24 hours of payment confirmation.",
        "f_total": "Estimated total", "f_total_note": "We confirm the final total before you pay.",
        "f_submit": "Open email with my order",
        "f_err": "Please fill in your name, email and the recipient's name.",
        "mail_subject": "Pava Christmas greeting order",
        "mail_labels": {"pkg": "Package", "name": "Name", "email": "Email", "rec": "Recipient(s)", "msg": "Message", "addons": "Add-ons", "date": "Desired delivery date", "total": "Estimated total"},
        "mail_none": "none",
        "mail_blank": "(please write something warm)",
        "mail_intro": "Hello! I would like to order a Christmas video greeting from Pava.",
        "pay_h": "Payment, step by step",
        "pay_done": "Your email is ready. Press send in your mail app to place the order.",
        "pay_steps": [
            "Send the email. If your mail app did not open, use the copy button below and send it to {email}.",
            "We reply to confirm the details, the price and the delivery date.",
            "We send you a Revolut payment link. We confirm first, so please do not pay before you hear from us.",
            "Once your payment arrives, Pava gets to work and your greeting is emailed to you.",
        ],
        "pay_fallback": "Email app did not open? Copy your order and send it to",
        "copy": "Copy order", "copied": "Copied",
        "pay_note": "Payment is in advance by Revolut. We will send you a Revolut payment link after confirming your order.",
        "faq_h": "Questions",
        "faq": [
            ("How long does it take?", "Standard delivery is within 3 days of payment. If you pick 24h express, it is delivered within 24 hours of payment confirmation. For Christmas, order by " + SETTINGS["order_by_label"]["en"] + " to be safe. Big office orders may need a little longer, and we will tell you before you pay."),
            ("What format is the video?", "MP4. We send a vertical version for phones, stories and messaging apps, and a horizontal one for email, laptops and office screens. You get a download link by email."),
            ("What language is the greeting in?", "English. Another language is possible on request, so put it in the message box and we will tell you if we can do it."),
            ("How do I pay?", "In advance by Revolut. After you send the order we confirm the details and email you a Revolut payment link. We start once the payment arrives."),
            ("What if Pava does not cooperate?", "She is a peahen, not an actress, and sometimes she has other plans. We keep filming until there is a good take. If we cannot deliver a greeting we are happy with, you get a full refund. If something is wrong with your video, tell us within 7 days and we will redo it or refund you."),
            ("Can the rooster be in it too?", "Sometimes he wanders into the shot. We cannot promise him, but we will use him if he does."),
            ("Can I choose the props?", "The add-ons cover the usual ones: cake, card, gift and confetti. If you have another idea, write it in the message box and we will see what Pava will put up with."),
        ],
        "related_h": "Related guides",
        "related": [("/about/", "About Pava and the flock"), ("/guides/", "Bird care guides"), ("/guides/why-is-my-bird-screaming/", "Why is my bird screaming?"), ("/guides/are-peacock-eggs-edible/", "Are peacock eggs edible?"), ("/feeding/", "What can peafowl and chickens eat?")],
        "footer_text": "Pava, Hen & Rooster: Anna's bird yard in Cyprus.",
        "footer_fine": "Personal Christmas video greetings, 2026.",
        "rec_ph": "Maria", "msg_ph": "Merry Christmas, Maria! Thank you for a great year...",
        "product_name": "Personal Christmas video greeting from Pava the peahen",
        "product_desc": "A short personal Christmas video greeting starring Pava the peahen, with an English voiceover, festive props and a nice background. Delivered as MP4, vertical and horizontal, by email. Add-ons: cake, card, gift, confetti, custom text and 24h express.",
        "offer_names": {"single": "1 greeting", "pack5": "Team pack, 5 greetings", "pack10": "Office pack, 10 greetings"},
    },
    "ru": {
        "lang": "ru", "locale": "ru_RU", "path": RU_PATH, "other": EN_PATH, "other_lang": "en",
        "other_label": "English version",
        "title": "Рождественское видеопоздравление от павы Павы, 2026",
        "desc": f"Персональное рождественское видеопоздравление от павы Павы, озвучка на английском. От {eur(PRICES['single'])}, пакеты для офиса на 5 и 10. Оплата заранее через Revolut.",
        "keywords": "рождественское видеопоздравление, персональное видеопоздравление, видеопоздравление от павлина, поздравление с Рождеством видео, корпоративное поздравление с Рождеством, видеопоздравление для коллег, необычный подарок на Рождество 2026, Пава пава, видеопоздравление Кипр",
        "og_alt": "Пава смотрит в камеру",
        "hero_alt": "Крупный план павы Павы с хохолком из перьев, она смотрит прямо в камеру",
        "nav": [("/feeding/", "Кормление"), ("/incubation/", "Инкубация"), ("/guides/", "Гайды"), ("/sanctuary/", "О приюте"), ("/about/", "О проекте"), ("/ru/rozhdestvo-i-novyj-god-s-pavoj/", "Christmas")],
        "crumbs": [("/", "Главная"), (None, "Рождественские видеопоздравления")],
        "eyebrow": "Рождество 2026 · Кипр",
        "h1": "Рождественское видеопоздравление от павы Павы",
        "lede": "Короткое личное видео для близкого человека или для всей команды. Пава появляется в праздничном образе, голос за кадром произносит ваши слова, а вы получаете MP4, который можно сразу отправить.",
        "price_from": f"От {eur(PRICES['single'])} за поздравление",
        "cta_order": "Заказать поздравление",
        "cta_how": "Как это работает",
        "hero_note": f"Чтобы точно успеть к Рождеству, заказывайте до {SETTINGS['order_by_label']['ru']}. Доставка по электронной почте.",
        "how_h": "Как это работает",
        "steps": [
            ("Расскажите, для кого", "Заполните короткую форму: кому поздравление, что в нём сказать и какие допы нужны. Откроется письмо к нам, и пока вы не нажмёте «отправить», ничего не уйдёт."),
            ("Мы подтверждаем, вы платите", "Мы отвечаем, уточняем детали и дату, и присылаем ссылку на оплату в Revolut. Оплата заранее, мы начинаем, когда она пришла."),
            ("Пава делает своё дело", "Мы снимаем поздравление с озвучкой на английском и праздничным реквизитом и присылаем ссылку на скачивание. MP4 вертикальный и горизонтальный, можно пересылать."),
        ],
        "pack_h": "Пакеты и дополнения",
        "pack_lede": "Цены в евро. В них входят озвучка, Пава, праздничный реквизит и красивый фон.",
        "pkgs": [
            ("single", "Одно поздравление", "1 персональное поздравление", "Для одного человека или одной семьи.", None),
            ("pack5", "Пакет для команды", "5 поздравлений", f"{each(5)} за штуку. Для небольшой команды или круга друзей.", "Экономия " + eur(5 * PRICES["single"] - PRICES["pack5"])),
            ("pack10", "Пакет для офиса", "10 поздравлений", f"{each(10)} за штуку. По поздравлению на коллегу, клиента или друга.", "Экономия " + eur(10 * PRICES["single"] - PRICES["pack10"])),
        ],
        "pkg_each": "за поздравление",
        "addons_h": "Дополнения",
        "addons_note": "Дополнения считаются за каждое поздравление, кроме срочной доставки: она оплачивается один раз за заказ.",
        "addons": {
            "cake": ("Торт", "В кадре появляется маленький праздничный торт."),
            "card": ("Открытка", "Открытка с именем получателя."),
            "gift": ("Подарок", "Упакованный подарок рядом с Павой."),
            "confetti": ("Конфетти", "Салют из конфетти в главный момент."),
            "text": ("Свой текст на экране", "Ваши слова в виде подписи или баннера."),
            "express": ("Срочно за 24 часа", "Доставка в течение 24 часов после подтверждения оплаты. Один раз за заказ."),
        },
        "samples_h": "Примеры",
        "samples_lede": "Первые ролики снимаются на этой неделе. Пока их нет, вы видите фото-заглушки с Павой, на них честно написано SAMPLE. Ваше поздравление будет настоящим видео.",
        "samples": [
            ("Обычное поздравление", "Пава с коротким посланием для одного человека. Фото-заглушка."),
            ("С конфетти и тортом", "Праздничная версия. Фото-заглушка."),
            ("Поздравление для офиса", "По ролику на каждого коллегу, в одном стиле. Фото-заглушка."),
        ],
        "sample_badge": "Фото-пример, а не готовое видео",
        "corp_h": "Рождественские пакеты для офиса и компаний",
        "corp_p1": "Отправьте клиентам и коллегам то, что они досмотрят до конца. Выберите пакет, пришлите список имён и пожелания к тексту, и каждый получит своё поздравление.",
        "corp_list": [
            f"Пакет для команды: 5 поздравлений за {eur(PRICES['pack5'])}",
            f"Пакет для офиса: 10 поздравлений за {eur(PRICES['pack10'])}",
            "Больше 10? Укажите количество в форме, и мы назовём цену.",
            "Дополнения работают так же: можно добавить каждому торт или конфетти.",
            "Та же Пава, а название компании или ваше сообщение на экране появится, если взять опцию «свой текст».",
        ],
        "corp_cta": "Заказать пакет",
        "order_h": "Заказать поздравление",
        "order_lede": "Заполните форму и нажмите кнопку. Откроется письмо к нам с уже готовым заказом. Деньги пока не списываются.",
        "f_pkg": "Пакет", "f_pkg_opts": {"single": "Одно поздравление", "pack5": "Пакет для команды, 5 поздравлений", "pack10": "Пакет для офиса, 10 поздравлений"},
        "f_name": "Ваше имя", "f_email": "Ваша почта",
        "f_rec": "Имя получателя (для пакета по одному имени в строке)",
        "f_msg": "Что сказать в поздравлении?", "f_msg_hint": "До {n} символов. Имена, шутка, воспоминание, что угодно. Если оставите пустым, мы напишем что-нибудь тёплое.",
        "f_chars": "символов осталось",
        "f_addons": "Дополнения",
        "f_date": "Желаемая дата получения", "f_date_hint": "Срочные заказы доставляются в течение 24 часов после подтверждения оплаты.",
        "f_total": "Ориентировочная сумма", "f_total_note": "Точную сумму мы подтвердим до оплаты.",
        "f_submit": "Открыть письмо с заказом",
        "f_err": "Укажите ваше имя, почту и имя получателя.",
        "mail_subject": "Заказ рождественского видеопоздравления от Павы",
        "mail_labels": {"pkg": "Пакет", "name": "Имя", "email": "Почта", "rec": "Получатель(и)", "msg": "Текст", "addons": "Дополнения", "date": "Желаемая дата получения", "total": "Ориентировочная сумма"},
        "mail_none": "нет",
        "mail_blank": "(напишите что-нибудь тёплое)",
        "mail_intro": "Здравствуйте! Хочу заказать рождественское видеопоздравление от Павы.",
        "pay_h": "Оплата по шагам",
        "pay_done": "Письмо готово. Нажмите «отправить» в почтовом приложении, чтобы оформить заказ.",
        "pay_steps": [
            "Отправьте письмо. Если почтовое приложение не открылось, нажмите кнопку «Скопировать заказ» ниже и отправьте текст на {email}.",
            "Мы ответим и подтвердим детали, цену и дату получения.",
            "Мы пришлём вам ссылку на оплату в Revolut. Сначала мы подтверждаем заказ, поэтому не платите, пока не получите наш ответ.",
            "Когда оплата придёт, Пава приступит к работе, и готовое поздравление придёт вам на почту.",
        ],
        "pay_fallback": "Почтовое приложение не открылось? Скопируйте заказ и отправьте на",
        "copy": "Скопировать заказ", "copied": "Скопировано",
        "pay_note": "Оплата заранее через Revolut. Ссылку на оплату в Revolut мы пришлём после подтверждения заказа.",
        "faq_h": "Вопросы и ответы",
        "faq": [
            ("Сколько это занимает по времени?", "Обычная доставка в течение 3 дней после оплаты. С опцией «Срочно за 24 часа» поздравление придёт в течение суток после подтверждения оплаты. К Рождеству лучше заказывать до " + SETTINGS["order_by_label"]["ru"] + ". Большие заказы для офиса могут занять чуть больше, об этом мы скажем до оплаты."),
            ("В каком формате видео?", "MP4. Мы присылаем вертикальную версию для телефона, сторис и мессенджеров и горизонтальную для почты, ноутбука и офисных экранов. Ссылка на скачивание приходит на почту."),
            ("На каком языке поздравление?", "Озвучка на английском. Другой язык возможен по запросу: напишите об этом в поле с текстом, и мы скажем, получится ли."),
            ("Как оплатить?", "Заранее через Revolut. После отправки заказа мы подтверждаем детали и присылаем на почту ссылку на оплату в Revolut. Мы начинаем, когда оплата пришла."),
            ("А если Пава не захочет сниматься?", "Она пава, а не актриса, и иногда у неё свои планы. Мы снимаем, пока не получится хороший дубль. Если нас самих результат не устроит, вернём деньги полностью. Если в вашем видео что-то не так, напишите нам в течение 7 дней, и мы переснимем или вернём деньги."),
            ("Петушок тоже может появиться?", "Иногда он забредает в кадр. Обещать не можем, но если зайдёт, оставим."),
            ("Можно выбрать реквизит?", "Дополнения закрывают обычные пожелания: торт, открытка, подарок и конфетти. Если есть другая идея, напишите в поле с текстом, и мы посмотрим, что Пава согласится терпеть."),
        ],
        "related_h": "Читайте также",
        "related": [("/ru/guides/mozhno-li-est-pavlinie-yaytsa/", "Можно ли есть павлиньи яйца: вкус и безопасность"), ("/ru/ovoskopirovanie-yaic-po-dnyam/", "Овоскопирование яиц по дням: таблица"), ("/incubation/", "Калькулятор инкубации (сроки вывода по видам птиц)")],
        "footer_text": "Pava, Hen & Rooster: птичий двор Анны на Кипре.",
        "footer_fine": "Персональные рождественские видеопоздравления, 2026.",
        "rec_ph": "Мария", "msg_ph": "С Рождеством, Мария! Спасибо за отличный год...",
        "product_name": "Персональное рождественское видеопоздравление от павы Павы",
        "product_desc": "Короткое персональное рождественское видеопоздравление с павой Павой: озвучка на английском, праздничный реквизит и красивый фон. Доставка по почте в формате MP4, вертикальном и горизонтальном. Дополнения: торт, открытка, подарок, конфетти, свой текст и срочная доставка за 24 часа.",
        "offer_names": {"single": "1 поздравление", "pack5": "Пакет для команды, 5 поздравлений", "pack10": "Пакет для офиса, 10 поздравлений"},
    },
}


def e(s):
    return html.escape(s, quote=True)


def sample_media(n, c, title, caption):
    clean = f"/assets/img/greetings/sample-{n}-clean.jpg"
    mp4 = f"/assets/video/greetings/sample-{n}.mp4"
    if (ROOT / mp4.lstrip("/")).exists():
        media = (f'<video controls playsinline preload="none" poster="{clean}" width="540" height="960" '
                 f'aria-label="{e(title)}"><source src="{mp4}" type="video/mp4"></video>')
        badge = ""
    else:
        media = (f'<img src="/assets/img/greetings/sample-{n}.jpg" width="540" height="960" loading="lazy" decoding="async" '
                 f'alt="{e(title)}: placeholder photo of Pava with a SAMPLE watermark">')
        badge = f'<span class="gr-badge">{e(c["sample_badge"])}</span>'
    return (f'<figure class="gr-sample"><div class="gr-sample-media">{media}{badge}</div>'
            f'<figcaption><strong>{e(title)}</strong><br>{e(caption)}</figcaption></figure>')


def build(code):
    c = COPY[code]
    url = SITE + c["path"]
    other_url = SITE + c["other"]
    en_url = SITE + EN_PATH
    ru_url = SITE + RU_PATH
    title, desc = c["title"], c["desc"]
    img = SITE + "/assets/img/greetings/og-pava-christmas-greetings.jpg"

    offers = []
    for key, qty in (("single", 1), ("pack5", 5), ("pack10", 10)):
        o = {"@type": "Offer", "name": c["offer_names"][key], "price": f"{PRICES[key]:.2f}",
             "priceCurrency": SETTINGS["currency"], "availability": "https://schema.org/InStock",
             "priceValidUntil": SETTINGS["valid_until"], "url": url + "#order",
             "seller": {"@id": SITE + "/#organization"}}
        if qty > 1:
            o["eligibleQuantity"] = {"@type": "QuantitativeValue", "value": qty}
        offers.append(o)
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": code, "isPartOf": {"@id": SITE + "/#website"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": img}, "datePublished": "2026-12-06", "dateModified": "2026-12-06"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c["crumbs"][0][1], "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": c["crumbs"][1][1], "item": url}]},
        {"@type": "Organization", "@id": SITE + "/#organization", "name": "Pava, Hen & Rooster", "url": SITE + "/",
         "email": SETTINGS["email"], "areaServed": "Worldwide"},
        {"@type": "Product", "@id": url + "#product", "name": c["product_name"], "description": c["product_desc"],
         "image": [img, SITE + "/assets/img/greetings/pava-hero.jpg"], "brand": {"@type": "Brand", "name": "Pava, Hen & Rooster"},
         "category": "Digital video greeting", "keywords": c["keywords"], "inLanguage": code,
         "offers": offers},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

    def nav_item(h, t):
        if t == "Christmas":
            return f'      <a class="nav-xmas" href="{h}"><span class="nav-xmas-mark" aria-hidden="true">✦</span>{e(t)}</a>'
        return f'      <a href="{h}">{e(t)}</a>'
    nav = "\n".join(nav_item(h, t) for h, t in c["nav"])
    steps = "\n".join(
        f'<li><span class="gr-num" aria-hidden="true">{i}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>'
        for i, (t, p) in enumerate(c["steps"], 1))
    pkgs = []
    for key, name, qty, note, save in c["pkgs"]:
        pkgs.append(
            f'<article class="gr-card{" gr-card-hot" if key == "pack10" else ""}"><h3>{e(name)}</h3>'
            f'<p class="gr-price"><span data-price="{key}">{eur(PRICES[key])}</span></p>'
            f'<p class="gr-qty">{e(qty)}</p><p>{e(note)}</p>'
            + (f'<p class="gr-save">{e(save)}</p>' if save else "") + '</article>')
    addons = "\n".join(
        f'<li><div><strong>{e(c["addons"][k][0])}</strong><span>{e(c["addons"][k][1])}</span></div>'
        f'<b data-price="{k}">+{eur(PRICES[k])}</b></li>' for k in ADDON_ORDER)
    samples = "\n".join(sample_media(i, c, t, cap) for i, (t, cap) in enumerate(c["samples"], 1))
    corp = "\n".join(f"<li>{e(x)}</li>" for x in c["corp_list"])
    opts = "\n".join(f'<option value="{k}">{e(v)}</option>' for k, v in c["f_pkg_opts"].items())
    checks = "\n".join(
        f'<label class="gr-check"><input type="checkbox" name="addon" value="{k}"> '
        f'<span>{e(c["addons"][k][0])} <small>+{eur(PRICES[k])}</small></span></label>' for k in ADDON_ORDER)
    pay_steps = "\n".join(f"<li>{e(s.format(email=SETTINGS['email']))}</li>" for s in c["pay_steps"])
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in c["faq"])
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in c["related"])
    crumbs = f'<a href="{c["crumbs"][0][0]}">{e(c["crumbs"][0][1])}</a> · <span>{e(c["crumbs"][1][1])}</span>'

    cfg = {
        "email": SETTINGS["email"], "symbol": S, "maxChars": SETTINGS["max_message_chars"],
        "prices": PRICES, "addons": ADDON_ORDER,
        "labels": c["mail_labels"], "subject": c["mail_subject"], "none": c["mail_none"], "blank": c["mail_blank"],
        "intro": c["mail_intro"], "pkgNames": c["f_pkg_opts"],
        "addonNames": {k: c["addons"][k][0] for k in ADDON_ORDER},
        "err": c["f_err"], "copied": c["copied"], "copy": c["copy"], "charsLeft": c["f_chars"],
    }
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")

    page = f"""<!doctype html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="keywords" content="{e(c['keywords'])}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="ru" href="{ru_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pava, Hen &amp; Rooster">
  <meta property="og:locale" content="{c['locale']}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(c['og_alt'])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{img}">
  <meta name="twitter:image:alt" content="{e(c['og_alt'])}">
  <meta name="theme-color" content="#14352f">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css">
  <link rel="stylesheet" href="/css/greetings.css">
  <link rel="preload" as="image" href="/assets/img/greetings/pava-hero.jpg">
  <script type="application/ld+json">{ld}</script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}window.gtag=window.gtag||gtag;gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);(function(){{try{{if(localStorage.getItem('lemonstudiocy-consent')==='accepted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}}}catch(e){{}}}})();</script>
  <script src="/js/ga.js" defer></script>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>
</head>
<body class="gr-page">
  <a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="/">
      <svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true">
        <rect width="32" height="32" rx="8" fill="#14352f"/>
        <circle cx="16" cy="16" r="10" fill="#1f8f78"/>
        <circle cx="16" cy="16" r="6" fill="#f0d48a"/>
        <circle cx="16" cy="16" r="2.6" fill="#1a2744"/>
      </svg>
      <span>Pava, Hen<br class="logo-break"> &amp; Rooster</span>
    </a>
    <div class="header-end">
    <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav}
    </nav>
    <a class="ig-link header-ig" href="https://www.instagram.com/pavahen/" target="_blank" rel="noopener noreferrer">
      <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">
        <rect x="3.4" y="3.4" width="17.2" height="17.2" rx="5"></rect>
        <circle cx="12" cy="12" r="3.7"></circle>
        <circle cx="17.15" cy="6.85" r="1.05" fill="currentColor" stroke="none"></circle>
      </svg>
      <span>Instagram</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="nav-toggle-lines" aria-hidden="true"></span>
      <span class="visually-hidden">Menu</span>
    </button>
    </div>
  </div>
</header>
<main id="content" class="gr-main">
<section class="gr-hero">
  <div class="gr-wrap gr-hero-grid">
    <div class="gr-hero-copy">
      <nav class="breadcrumb" aria-label="Breadcrumb">{crumbs}</nav>
      <nav class="lang-switch" aria-label="Language"><a href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{e(c['other_label'])}</a></nav>
      <p class="eyebrow">{e(c['eyebrow'])}</p>
      <h1>{e(c['h1'])}</h1>
      <p class="lede">{e(c['lede'])}</p>
      <p class="gr-from">{e(c['price_from'])}</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="#order">{e(c['cta_order'])}</a>
        <a class="btn btn-ghost" href="#how">{e(c['cta_how'])}</a>
      </div>
      <p class="gr-note">{e(c['hero_note'])}</p>
    </div>
    <div class="gr-hero-photo"><img src="/assets/img/greetings/pava-hero.jpg" width="540" height="960" alt="{e(c['hero_alt'])}" fetchpriority="high"></div>
  </div>
</section>

<section class="gr-section" id="how"><div class="gr-wrap">
  <h2>{e(c['how_h'])}</h2>
  <ol class="gr-steps">
{steps}
  </ol>
</div></section>

<section class="gr-section gr-alt" id="packages"><div class="gr-wrap">
  <h2>{e(c['pack_h'])}</h2>
  <p class="gr-sub">{e(c['pack_lede'])}</p>
  <div class="gr-cards">
{chr(10).join(pkgs)}
  </div>
  <h3 class="gr-h3">{e(c['addons_h'])}</h3>
  <p class="gr-sub">{e(c['addons_note'])}</p>
  <ul class="gr-addons">
{addons}
  </ul>
</div></section>

<section class="gr-section" id="samples"><div class="gr-wrap">
  <h2>{e(c['samples_h'])}</h2>
  <p class="gr-sub">{e(c['samples_lede'])}</p>
  <div class="gr-samples">
{samples}
  </div>
</div></section>

<section class="gr-section gr-alt" id="corporate"><div class="gr-wrap gr-corp">
  <div>
    <h2>{e(c['corp_h'])}</h2>
    <p>{e(c['corp_p1'])}</p>
    <ul class="gr-list">
{corp}
    </ul>
    <a class="btn" href="#order" data-pick="pack5">{e(c['corp_cta'])}</a>
  </div>
</div></section>

<section class="gr-section" id="order"><div class="gr-wrap gr-order">
  <h2>{e(c['order_h'])}</h2>
  <p class="gr-sub">{e(c['order_lede'])}</p>
  <form id="gr-form" class="gr-form" novalidate>
    <label>{e(c['f_pkg'])}<select name="pkg" id="gr-pkg">
{opts}
    </select></label>
    <div class="gr-row">
      <label>{e(c['f_name'])}<input type="text" name="name" id="gr-name" autocomplete="name" required></label>
      <label>{e(c['f_email'])}<input type="email" name="email" id="gr-email" autocomplete="email" required></label>
    </div>
    <label>{e(c['f_rec'])}<textarea name="rec" id="gr-rec" rows="2" placeholder="{e(c['rec_ph'])}" required></textarea></label>
    <label>{e(c['f_msg'])}<textarea name="msg" id="gr-msg" rows="4" maxlength="{SETTINGS['max_message_chars']}" placeholder="{e(c['msg_ph'])}"></textarea>
      <small>{e(c['f_msg_hint'].format(n=SETTINGS['max_message_chars']))} <span id="gr-left" aria-live="polite"></span></small></label>
    <fieldset><legend>{e(c['f_addons'])}</legend>
{checks}
    </fieldset>
    <label>{e(c['f_date'])}<input type="date" name="date" id="gr-date"><small>{e(c['f_date_hint'])}</small></label>
    <p class="gr-total"><span>{e(c['f_total'])}</span> <strong id="gr-total"></strong> <small>{e(c['f_total_note'])}</small></p>
    <p class="gr-error" id="gr-error" role="alert" hidden>{e(c['f_err'])}</p>
    <button class="btn btn-gold btn-block" type="submit">{e(c['f_submit'])}</button>
  </form>
  <aside class="gr-pay" id="gr-pay" tabindex="-1" hidden>
    <h3>{e(c['pay_h'])}</h3>
    <p class="gr-ok">{e(c['pay_done'])}</p>
    <ol>
{pay_steps}
    </ol>
    <p class="gr-paynote"><strong>{e(c['pay_note'])}</strong></p>
    <p>{e(c['pay_fallback'])} <a href="mailto:{SETTINGS['email']}">{SETTINGS['email']}</a></p>
    <textarea id="gr-copybox" rows="8" readonly aria-label="Order text"></textarea>
    <button class="btn btn-ink" type="button" id="gr-copy">{e(c['copy'])}</button>
  </aside>
  <p class="gr-paynote gr-paynote-static">{e(c['pay_note'])}</p>
</div></section>

<section class="gr-section gr-alt faq" id="faq"><div class="gr-wrap gr-faq">
  <h2>{e(c['faq_h'])}</h2>
{faq}
</div></section>

<section class="gr-section"><div class="gr-wrap">
  <!-- related:start --><section class="related-pages" aria-labelledby="related-h"><h2 id="related-h">{e(c['related_h'])}</h2><ul>{related}</ul></section><!-- related:end -->
</div></section>
</main>
<footer class="site-footer">
  <div class="footer-inner footer-grid">
    <div>
      <p class="logo-text">Pava, Hen &amp; Rooster</p>
      <p>{e(c['footer_text'])}</p>
    </div>
    <nav class="footer-nav" aria-label="Footer">
      <a href="/feeding/">{'Feeding' if code == 'en' else 'Кормление'}</a>
      <a href="/guides/">{'Bird care guides' if code == 'en' else 'Гайды'}</a>
      <a href="/about/">{'About' if code == 'en' else 'О проекте'}</a>
      <a href="/privacy/">{'Privacy' if code == 'en' else 'Конфиденциальность'}</a>
      <a href="/contact/">{'Contact' if code == 'en' else 'Контакты'}</a>
      <a href="/terms/">{'Terms' if code == 'en' else 'Условия'}</a>
      <a href="/editorial-policy/">{'Editorial policy' if code == 'en' else 'Редакционная политика'}</a>
    </nav>
    <nav class="lang-switch" aria-label="Language"><a href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{e(c['other_label'])}</a></nav>
  </div>
  <div class="footer-inner"><p class="fine">{e(c['footer_fine'])}</p></div>
</footer>
<script id="gr-config" type="application/json">{cfg_json}</script>
<script src="/js/greetings.js" defer></script>
<script type="module" src="/js/site.js"></script>
</body>
</html>
"""
    out = ROOT / c["path"].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build("en")
    build("ru")
