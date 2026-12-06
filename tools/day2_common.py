"""Shared bits for the Day 2 bird guides (2026-12-06 batch)."""
import json
from pathlib import Path

from guide_page import SITE, figure

_CRED = json.loads((Path(__file__).with_name("day2_photo_credits.json")).read_text(encoding="utf-8"))
DATE = "2026-12-06"
YARD_EN = "Photo: Anna, Pava, Hen & Rooster yard, Cyprus."
YARD_RU = "Фото: Анна, двор Pava, Hen & Rooster, Кипр."


def credit(name: str, lang: str = "en") -> str:
    c = _CRED[name]
    if lang == "ru":
        return f"Фото: {c['artist']} ({c['lic']}), Wikimedia Commons."
    return f"Photo: {c['artist']} ({c['lic']}), via Wikimedia Commons."


def photo(name: str, alt: str, lang: str = "en") -> str:
    return figure(f"/assets/img/guides/{name}.jpg", alt, credit(name, lang))


def yard(name: str, alt: str, lang: str = "en") -> str:
    return figure(f"/assets/img/guides/{name}.jpg", alt, YARD_RU if lang == "ru" else YARD_EN)


VET_EN = ('<p class="note"><strong>This is not a diagnosis.</strong> A small bird that sits fluffed, '
          "stops eating, breathes with its tail bobbing, or sits on the cage floor needs a veterinarian who treats birds, "
          "the same day if you can. Do not give medicines from a list on the internet.</p>\n")
VET_RU = ('<p class="note"><strong>Это не диагноз.</strong> Если маленькая птица сидит нахохлившись, '
          "не ест, дышит с покачиванием хвоста или сидит на дне клетки, её нужно показать ветеринару, который лечит птиц, "
          "лучше в тот же день. Не давайте лекарства по спискам из интернета.</p>\n")

SRC_PSU = ("Small-scale poultry housing, Table 1 (Penn State Extension)", "https://extension.psu.edu/small-scale-poultry-housing")
SRC_UGA = ("Management guide for the backyard flock (University of Georgia Extension)",
           "https://fieldreport.caes.uga.edu/publications/C969/management-guide-for-the-backyard-flock/")
SRC_UMN = ("Raising layer chicks and pullets (University of Minnesota Extension)",
           "https://extension.umn.edu/small-scale-poultry/raising-layer-chicks-and-pullets")
SRC_FEED = ("Feeding chickens for egg production (University of Kentucky, Poultry Extension)",
            "https://poultry.extension.org/articles/feeds-and-feeding-of-poultry/feeding-chickens-for-egg-production/")
SRC_DUCKFEED = ("Feeding ducks for egg production kept in small flocks (University of Kentucky, Poultry Extension)",
                "https://poultry.extension.org/articles/feeds-and-feeding-of-poultry/feeding-ducks-for-egg-production-kept-in-small-flocks/")
SRC_MERCK_DUCK = ("Nutrient requirements of Pekin ducks (Merck Veterinary Manual)",
                  "https://www.merckvetmanual.com/multimedia/table/nutrient-requirements-of-pekin-ducks")
SRC_PETMD_DUCK = ("What to feed ducks instead of bread (PetMD)", "https://www.petmd.com/wildlife/what-to-feed-ducks")
SRC_VCA_BUDGIE = ("Budgies: feeding (VCA Animal Hospitals)", "https://vcahospitals.com/know-your-pet/budgies-feeding")
SRC_VCA_ILL = ("Recognizing the signs of illness in pet birds (VCA Animal Hospitals)",
               "https://vcahospitals.com/know-your-pet/recognizing-the-signs-of-illness-in-pet-birds")
SRC_BLC = ("Cyprus & birds: endemic species and subspecies (BirdLife Cyprus)", "https://birdlifecyprus.org/cyprus-birds/")
SRC_OSME = ("Country profile: Cyprus (OSME)", "https://osme.org/country-profiles/cyprus/")
SRC_RSPB = ("Feeding garden birds: feed seasonally, feed safely (RSPB, 2026)", "https://www.rspb.org.uk/whats-happening/news/bird-feeding")
SRC_LC = ("Orpington chicken (The Livestock Conservancy)", "https://livestockconservancy.org/about-us/conservation-successes/orpington-chicken/")
SRC_GOST = ("ГОСТ 18221-2018 «Комбикорма полнорационные для сельскохозяйственной птицы» (Гарант)", "https://base.garant.ru/72210546/")
