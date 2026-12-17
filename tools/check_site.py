#!/usr/bin/env python3
"""Static checks for the site. Standard library only, so it runs in CI without installs.

Run from the repository root:  python3 tools/check_site.py
Exit code 0 means every check passed.
"""
import json
import re
import struct
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://lemonstudiocy.com"
errors = []


def fail(msg):
    errors.append(msg)


def image_size(path):
    """Return (width, height) for a PNG or JPEG file using only the header bytes."""
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return None


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.links, self.refs, self.ld = {}, {}, [], []
        self.imgs, self.title, self._in_title, self._in_ld, self._buf = [], "", False, False, ""
        self.attr_ids, self.share_bar = set(), False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.attr_ids.add(a["id"])
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = a.get("property") or a.get("name") or a.get("http-equiv")
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link" and a.get("rel"):
            self.links[a["rel"]] = a.get("href", "")
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, ""
        elif tag == "img":
            self.imgs.append(a)
        if tag in ("a", "link") and a.get("href"):
            self.refs.append(a["href"])
        if tag in ("img", "script", "source", "video") and a.get("src"):
            self.refs.append(a["src"])
        if tag == "video" and a.get("poster"):
            self.refs.append(a["poster"])
        if "data-share-bar" in a:
            self.share_bar = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append(self._buf)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._buf += data


def url_to_file(url):
    path = unquote(urlparse(url).path)
    p = ROOT / path.lstrip("/")
    if path.endswith("/"):
        p = p / "index.html"
    return p


pages = {}
for f in sorted(ROOT.rglob("*.html")):
    if ".git" in f.parts:
        continue
    p = Page()
    p.feed(f.read_text(encoding="utf-8"))
    pages[f.relative_to(ROOT).as_posix()] = p

SHARE_PAGES = {
    "incubation/index.html", "feeding/index.html", "sanctuary/index.html",
    "guides/bird-molting/index.html", "guides/can-birds-eat-eggshells/index.html",
    "guides/do-hens-need-a-rooster-to-lay-eggs/index.html", "guides/foods-toxic-to-birds/index.html",
    "guides/found-a-baby-bird/index.html", "guides/how-to-sex-chicks/index.html",
    "guides/incubation-period-by-bird-species/index.html", "guides/why-is-my-bird-screaming/index.html",
    "egg-candling-chart/index.html", "ru/ovoskopirovanie-yaic-po-dnyam/index.html",
}
indexable = []
for rel, p in pages.items():
    stub = p.meta.get("refresh") is not None
    # 17 Dec 2026 cleanup: pages deliberately marked noindex stay out of the sitemap.
    noidx = "noindex" in (p.meta.get("robots") or "").lower()
    if not stub and not noidx and rel != "404.html":
        indexable.append(rel)
    # Open Graph + Twitter on every page, stubs and 404 included
    for key in ("og:title", "og:description", "og:image", "og:type", "og:site_name",
                "twitter:card", "twitter:title", "twitter:description", "twitter:image"):
        if not p.meta.get(key):
            fail(f"{rel}: missing {key}")
    if p.meta.get("twitter:card") != "summary_large_image":
        fail(f"{rel}: twitter:card must be summary_large_image")
    if rel != "404.html" and not p.meta.get("og:url"):
        fail(f"{rel}: missing og:url")
    img = p.meta.get("og:image", "")
    if img.startswith(SITE):
        f = url_to_file(img)
        if not f.exists():
            fail(f"{rel}: og:image file not found {img}")
        elif image_size(f) != (1200, 630):
            fail(f"{rel}: og:image is {image_size(f)}, expected (1200, 630)")
    if p.meta.get("twitter:image") != img:
        fail(f"{rel}: twitter:image differs from og:image")
    if rel in indexable:
        if not (p.title and len(p.title) <= 70):
            fail(f"{rel}: title missing or longer than 70 characters")
        if not (50 <= len(p.meta.get("description", "")) <= 170):
            fail(f"{rel}: description should be 50-170 characters")
        for blob in p.ld:
            try:
                json.loads(blob)
            except ValueError as e:
                fail(f"{rel}: JSON-LD does not parse ({e})")
        if "sanctuary" in rel or rel.startswith("guides/") or rel in ("incubation/index.html", "feeding/index.html"):
            pass
    # share bar
    if rel in SHARE_PAGES:
        if not p.share_bar:
            fail(f"{rel}: share bar missing")
        slug = rel.split("/")[-2]
        pin = ROOT / "assets" / "pin" / f"{slug}.jpg"
        if not pin.exists() or image_size(pin) != (1000, 1500):
            fail(f"{rel}: Pinterest image assets/pin/{slug}.jpg missing or not 1000x1500")
        if not any(i.get("data-pin-description") for i in p.imgs):
            fail(f"{rel}: no image with data-pin-description")
    # nav + footer links to the sanctuary page on every full page
    # the greetings order pages are deliberately free of fundraiser blocks
    # Christmas cluster and greeting pages have no fundraiser/sanctuary CTAs
    raw = (ROOT / rel).read_text(encoding="utf-8")
    skip_sanctuary = (
        rel == "sanctuary/index.html"
        or "xm-page" in raw
        or "christmas" in rel or "rozhdestv" in rel or "novyj-god" in rel or "novym-godom" in rel
        or "new-year" in rel or "podarok-za-granitsu" in rel or "what-to-give" in rel or "-gift-" in rel
    )
    if rel in indexable and not skip_sanctuary and p.refs.count("/sanctuary/") < 3:
        fail(f"{rel}: expected nav, sidebar and footer links to /sanctuary/")
    # internal links
    for ref in p.refs:
        if ref.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
            continue
        f = url_to_file(ref if ref.startswith("/") else "/" + ref)
        if not f.exists():
            fail(f"{rel}: broken internal reference {ref}")

# sanctuary page structure
s = pages.get("sanctuary/index.html")
if not s:
    fail("sanctuary/index.html is missing")
else:
    graph = json.loads(s.ld[0])["@graph"]
    types = {g["@type"] for g in graph}
    for t in ("BreadcrumbList", "FAQPage", "WebPage"):
        if t not in types:
            fail(f"sanctuary: JSON-LD {t} missing")
    for need in ("/incubation/", "/feeding/", "/guides/foods-toxic-to-birds/", "/guides/"):
        if need not in s.refs:
            fail(f"sanctuary: missing internal link {need}")
    if not any("whydonate.com/fundraising/safe-garden-for-peacock-pava-hen-on-cyprus" in r for r in s.refs):
        fail("sanctuary: WhyDonate link missing")

# existing structured data must survive on the guides
for rel in pages:
    if rel.startswith("guides/") and rel != "guides/index.html":
        blob = " ".join(pages[rel].ld)
        for t in ("FAQPage", "BreadcrumbList"):
            if t not in blob:
                fail(f"{rel}: JSON-LD {t} missing")

# sitemap
sm = (ROOT / "sitemap.xml").read_text()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
for loc in locs:
    if not url_to_file(loc).exists():
        fail(f"sitemap.xml: {loc} does not exist")
for rel in indexable:
    url = f"{SITE}/" + rel.replace("index.html", "")
    if url not in locs:
        fail(f"sitemap.xml: missing {url}")

# ad slots keep their reserved space
css = (ROOT / "css/style.css").read_text()
if not re.search(r"\.ad-slot \.adsbygoogle\s*\{[^}]*min-height", css):
    fail("css: .ad-slot .adsbygoogle must reserve min-height")

# text rules: English only, and words the brief rules out
banned = re.compile(r"duckling|buy[ -]?out|slaughter|\bfarms?\b", re.I)
cyrillic = re.compile(r"[\u0400-\u04FF\u0370-\u03FF]")
for f in ROOT.rglob("*"):
    if ".git" in f.parts or not f.is_file() or f.suffix not in {".html", ".md", ".js", ".css", ".json", ".py", ".xml", ".yml"}:
        continue
    if f.name == "check_site.py":
        continue
    text = f.read_text(encoding="utf-8", errors="ignore")
    rel = f.relative_to(ROOT).as_posix()
    if banned.search(text):
        fail(f"{rel}: contains a banned word")
    # Russian is allowed where it is the page language or planning text: /ru/ pages, docs, build scripts, and the cookie banner strings
    ru_ok = rel.startswith(("ru/", "docs/", "tools/")) or rel == "js/ga.js"
    text_no_switch = re.sub(r'<nav class="lang-switch".*?</nav>', "", text, flags=re.S)  # language names are written in their own script
    if cyrillic.search(text_no_switch) and not ru_ok:
        fail(f"{rel}: contains non-English letters")

if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(pages)} HTML pages, {len(locs)} sitemap URLs, all checks passed")
