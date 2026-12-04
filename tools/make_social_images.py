#!/usr/bin/env python3
"""Build the Open Graph (1200x630) and Pinterest (1000x1500) images.

Every picture comes from a real frame or photo of the yard, stored in
tools/social-src/. The script adds a brand-colored text panel. Nothing in the
images is generated or invented.

Usage (needs Pillow):  python3 tools/make_social_images.py
Output: assets/og/<slug>.jpg and assets/pin/<slug>.jpg
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "social-src"
FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
SERIF = FONT_DIR / "Cormorant Garamond" / "CormorantGaramond-VariableFont_wght.ttf"
SANS = FONT_DIR / "Manrope" / "Manrope-VariableFont_wght.ttf"

GREEN = (20, 53, 47)
GOLD = (240, 212, 138)
WHITE = (255, 255, 255)

# slug, eyebrow, title, subtitle, photos (file, focus_y 0..1 or (focus_x, focus_y))
PAGES = [
    ("home", "BIRD CARE FROM CYPRUS", "Pava, Hen & Rooster", "Feeding, incubation and chick answers from a peafowl yard", [("pava-closeup", 0.5)]),
    ("sanctuary", "OUR RESCUE STORY", "A Safe Sanctuary in Cyprus", "For homeless, sick and abandoned animals", [("pava-closeup", 0.5), ("rooster-swing", 0.45)]),
    ("incubation", "FREE CALCULATOR", "Bird Incubation Calculator", "Hatch date, candling and lockdown by species", [("incubator-chick", 0.55)]),
    ("feeding", "FOOD CHECKER", "Can My Bird Eat This?", "OK to feed, only a little, or do not feed", [("peachick-bowl", 0.5)]),
    ("guides", "BIRD CARE GUIDES", "Eight Practical Bird Guides", "Eggs, toxins, chicks and molt", [("peafowl-train", 0.55)]),
    ("about", "ABOUT THE PROJECT", "About Pava, Hen & Rooster", "A knowledge base and a sanctuary project", [("first-flight", 0.35)]),
    ("foods-toxic-to-birds", "BIRD CARE GUIDE", "Foods Toxic to Birds", "What not to feed backyard birds", [("peachick-bowl-2", 0.5)]),
    ("incubation-period-by-bird-species", "BIRD CARE GUIDE", "Incubation Period by Bird Species", "How many days each bird takes to hatch", [("incubator-dome", 0.55)]),
    ("found-a-baby-bird", "BIRD CARE GUIDE", "Found a Baby Bird?", "What to do first", [("peachick-frame", 0.6)]),
    ("how-to-sex-chicks", "BIRD CARE GUIDE", "How to Sex Chicks", "Why the first week is usually a guess", [("young-bird-floor", 0.65)]),
    ("can-birds-eat-eggshells", "BIRD CARE GUIDE", "Can Birds Eat Eggshells?", "Boiled, crushed shell is calcium", [("incubator-egg", 0.6)]),
    ("do-hens-need-a-rooster-to-lay-eggs", "BIRD CARE GUIDE", "Do Hens Need a Rooster to Lay Eggs?", "A male is only for fertile eggs", [("hens-blanket", 0.55)]),
    ("why-is-my-bird-screaming", "BIRD CARE GUIDE", "Why Is My Bird Screaming or Hiding?", "A dawn peacock call can be normal", [("pava-peahen", 0.5)]),
    ("bird-molting", "BIRD CARE GUIDE", "Helping a Molting Bird", "Protein, rest and a dust bath", [("peafowl-train-2", 0.55)]),
]


def font(path, size, weight):
    f = ImageFont.truetype(str(path), size)
    f.set_variation_by_name(weight)
    return f


def cover(img, w, h, fy=0.5, fx=0.5):
    """Scale and crop so the image covers w x h around the focus point."""
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left = round((img.width - w) * fx)
    top = round((img.height - h) * fy)
    return img.crop((left, top, left + w, top + h))


def wrap(draw, text, fnt, max_w):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            line = trial
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def fit_title(draw, text, max_w, max_lines, start, stop, step=4, max_h=10_000):
    for size in range(start, stop, -step):
        fnt = font(SERIF, size, "Bold")
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines and len(lines) * size * 1.08 <= max_h:
            return fnt, lines
    fnt = font(SERIF, stop, "Bold")
    return fnt, wrap(draw, text, fnt, max_w)


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.width, img.height), radius, fill=255)
    out = img.copy().convert("RGBA")
    out.putalpha(mask)
    return out


def og_image(slug, eyebrow, title, sub, photos):
    W, H = 1200, 630
    base = Image.open(SRC / f"{photos[0][0]}.jpg").convert("RGB")
    bg = cover(base, W, H, 0.5).filter(ImageFilter.GaussianBlur(26))
    canvas = Image.new("RGB", (W, H), GREEN)
    canvas.paste(Image.blend(bg, Image.new("RGB", (W, H), GREEN), 0.72))
    # photo column on the right
    col_w = 440
    gap = 10
    x0 = W - col_w - 40
    n = len(photos)
    each = (col_w - gap * (n - 1)) // n
    for i, (name, fy) in enumerate(photos):
        im = Image.open(SRC / f"{name}.jpg").convert("RGB")
        tile = cover(im, each, H - 80, fy)
        canvas.paste(rounded(tile, 22), (x0 + i * (each + gap), 40), rounded(tile, 22))
    d = ImageDraw.Draw(canvas)
    pad, tw = 64, 640
    d.text((pad, 62), eyebrow, font=font(SANS, 24, "Bold"), fill=GOLD)
    ft, lines = fit_title(d, title, tw, 3, 84, 52)
    y = 118
    for ln in lines:
        d.text((pad, y), ln, font=ft, fill=WHITE)
        y += int(ft.size * 1.02)
    sub_font = font(SANS, 28, "Medium")
    for k, ln in enumerate(wrap(d, sub, sub_font, tw)[:2]):
        d.text((pad, y + 14 + k * 36), ln, font=sub_font, fill=(226, 236, 232))
    d.text((pad, H - 78), "Pava, Hen & Rooster", font=font(SERIF, 38, "Bold"), fill=GOLD)
    d.text((pad, H - 40), "lemonstudiocy.com", font=font(SANS, 22, "SemiBold"), fill=(226, 236, 232))
    canvas.save(ROOT / "assets" / "og" / f"{slug}.jpg", "JPEG", quality=86, optimize=True, progressive=True)


def pin_image(slug, eyebrow, title, sub, photos):
    W, H = 1000, 1500
    PH = 900  # photo area height
    canvas = Image.new("RGB", (W, H), GREEN)
    n = len(photos)
    each = W // n
    for i, (name, fy) in enumerate(photos):
        im = Image.open(SRC / f"{name}.jpg").convert("RGB")
        tile = cover(im, each if i < n - 1 else W - each * (n - 1), PH, fy)
        tile = tile.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
        canvas.paste(tile, (i * each, 0))
    # smooth fade from photo into the green text panel
    fade = Image.new("L", (W, 260), 0)
    fd = ImageDraw.Draw(fade)
    for yy in range(260):
        fd.line((0, yy, W, yy), fill=int(255 * (yy / 259) ** 1.4))
    canvas.paste(Image.new("RGB", (W, 260), GREEN), (0, PH - 230), fade)
    d = ImageDraw.Draw(canvas)
    pad = 70
    d.text((pad, PH + 36), eyebrow, font=font(SANS, 30, "Bold"), fill=GOLD)
    ft, lines = fit_title(d, title, W - pad * 2, 3, 112, 56, max_h=290)
    y = PH + 84
    for ln in lines:
        d.text((pad, y), ln, font=ft, fill=WHITE)
        y += int(ft.size * 1.08)
    d.text((pad, y + 12), sub, font=font(SANS, 36, "Medium"), fill=(226, 236, 232))
    d.line((pad, H - 128, pad + 90, H - 128), fill=GOLD, width=4)
    d.text((pad, H - 108), "Pava, Hen & Rooster", font=font(SERIF, 52, "Bold"), fill=GOLD)
    d.text((pad, H - 48), "lemonstudiocy.com", font=font(SANS, 28, "SemiBold"), fill=(226, 236, 232))
    canvas.save(ROOT / "assets" / "pin" / f"{slug}.jpg", "JPEG", quality=86, optimize=True, progressive=True)


if __name__ == "__main__":
    (ROOT / "assets" / "pin").mkdir(exist_ok=True)
    for spec in PAGES:
        og_image(*spec)
        pin_image(*spec)
        print("built", spec[0])
