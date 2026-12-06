#!/usr/bin/env python3
"""Idempotent related-pages block for static bird-care guides.

Run after a food-page batch, or on its own:

    python3 tools/inject_related.py

Picks 4–6 same-language pages from /guides/ (and food guides when useful).
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER_START = "<!-- related:start -->"
MARKER_END = "<!-- related:end -->"
HEADING = {
    "en": "Related guides",
    "ru": "Читайте также",
    "el": "Διαβάστε επίσης",
    "de": "Lesen Sie auch",
    "es": "También le puede interesar",
    "fr": "À lire aussi",
    "pt": "Leia também",
}
STOP = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "with", "from",
    "by", "at", "is", "are", "was", "were", "be", "this", "that", "it", "how",
    "what", "why", "when", "where", "who", "can", "bird", "birds", "chicken",
    "chickens", "peacock", "peacocks", "peafowl", "guide", "guides",
    "почему", "как", "сколько", "что", "можно", "для", "или", "это", "pava", "hen", "rooster",
}

SKIP_DIRS = {
    "demos", "assets", "css", "js", "data", "docs", "tools", "admin", "friends",
    "thanks", "privacy", "cookies", "about", "affiliates", "partneram",
    "contact", "terms", "editorial-policy",
    "konfidencialnost", "o-proekte", "sanctuary", "feed-calculator",
}


SILO_GLOBS = [
    "chickens/**/index.html", "eggs/**/index.html", "incubation/*/index.html", "peafowl/**/index.html",
    "pet-birds/**/index.html", "ducks-geese/**/index.html", "cyprus-birds/**/index.html", "wild-birds/**/index.html",
    "feed-amount-calculator-by-species/index.html",
    "ru/kury/**/index.html", "ru/yaytsa/**/index.html", "ru/inkubaciya/**/index.html", "ru/pavliny/**/index.html",
    "ru/popugai/**/index.html", "ru/pticy-kipra/index.html", "ru/kombikorm-dlya-kur-sostav-i-norma/index.html",
    "ru/kalkulyator-korma-dlya-pticy/index.html", "ru/ovoskopirovanie-yaic-po-dnyam/index.html",
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def tokens(*parts: str) -> set[str]:
    text = re.sub(r"[-_/]+", " ", " ".join(parts).lower())
    return {w for w in re.findall(r"[a-zа-яёά-ω]{3,}", text, re.I) if w.casefold() not in STOP}


def lang_of(path: Path, root: Path) -> str:
    rel = path.relative_to(root).parts
    if rel and rel[0] in HEADING:
        return rel[0]
    return "en"


def page_url(path: Path, root: Path) -> str:
    rel = path.relative_to(root).parent.as_posix()
    return "/" if rel == "." else f"/{rel}/"


def parse_page(path: Path, root: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    title = ""
    m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)
    if m:
        title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    if not title:
        m = re.search(r"<title>(.*?)</title>", text, re.S)
        title = re.sub(r"<[^>]+>", "", m.group(1)).split("|")[0].strip() if m else ""
    desc = ""
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    if m:
        desc = html.unescape(m.group(1))
    if not title:
        return None
    lang = lang_of(path, root)
    return {
        "path": path,
        "url": page_url(path, root),
        "lang": lang,
        "title": title,
        "desc": desc,
        "tokens": tokens(title, desc, path.parent.name),
        "html": text,
        "is_food": "eat" in path.parent.name or "essen" in path.parent.name or "comer" in path.parent.name
        or "fressen" in path.parent.name or "peuvent" in path.parent.name or "podem" in path.parent.name,
        "is_topic": path.parent.parent.name == "guides" or (len(path.relative_to(root).parts) >= 3 and path.relative_to(root).parts[1] == "guides"),
    }


def catalog(root: Path) -> list[dict]:
    pages = []
    # English topic guides
    for p in (root / "guides").glob("*/index.html"):
        item = parse_page(p, root)
        if item:
            pages.append(item)
    # Translated topic guides, if any
    for lang in HEADING:
        if lang == "en":
            continue
        gdir = root / lang / "guides"
        if gdir.is_dir():
            for p in gdir.glob("*/index.html"):
                item = parse_page(p, root)
                if item:
                    pages.append(item)
    # Guide silos outside /guides/ (Day 1+ queue pages), so older guides link to new ones too
    seen = {p["path"] for p in pages}
    for pattern in SILO_GLOBS:
        for p in sorted(root.glob(pattern)):
            if p in seen or p.parent == root:
                continue
            item = parse_page(p, root)
            if item:
                pages.append(item)
                seen.add(p)
    return pages


def pick(cur: dict, pages: list[dict], n: int = 6) -> list[dict]:
    cands = [p for p in pages if p["url"] != cur["url"] and p["lang"] == cur["lang"]]
    def score(other: dict) -> int:
        s = 10 * len(cur["tokens"] & other["tokens"])
        if cur["is_topic"] and other["is_topic"]:
            s += 40
        return s
    cands.sort(key=score, reverse=True)
    return cands[:n]


def block_html(cur: dict, items: list[dict]) -> str:
    heading = HEADING.get(cur["lang"], HEADING["en"])
    lis = []
    for it in items:
        desc = esc(it["desc"][:160]) if it["desc"] else ""
        desc_html = f" — {desc}" if desc else ""
        lis.append(f'<li><a href="{esc(it["url"])}">{esc(it["title"])}</a>{desc_html}</li>')
    inner = (
        f'<section class="related-pages" aria-labelledby="related-h">'
        f'<h2 id="related-h">{esc(heading)}</h2><ul>{"".join(lis)}</ul></section>'
    )
    return f"{MARKER_START}{inner}{MARKER_END}"


def insert(text: str, block: str) -> str:
    if MARKER_START in text and MARKER_END in text:
        return re.sub(
            re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END),
            block,
            text,
            count=1,
            flags=re.S,
        )
    # Replace a bare "Related guides" (or translated) list already on the page.
    heading_re = r"(?:Related guides|Читайте также|Διαβάστε επίσης|Lesen Sie auch|También le puede interesar|À lire aussi|Leia também)"
    m = re.search(rf"<h2[^>]*>\s*{heading_re}\s*</h2>\s*<ul>.*?</ul>", text, re.S | re.I)
    if m:
        return text[: m.start()] + block + text[m.end() :]
    # Before share bar, support card, or closing article/main
    for pat in (
        r'<section class="share-bar"',
        r'<section class="support-card"',
        r"</article>",
        r"</main>",
    ):
        m = re.search(pat, text)
        if m:
            return text[: m.start()] + block + "\n" + text[m.start() :]
    return text.replace("</body>", block + "\n</body>", 1)


def inject(root: Path | None = None) -> int:
    root = root or ROOT
    pages = catalog(root)
    updated = 0
    for cur in pages:
        if 'data-related="manual"' in cur["html"]:
            continue  # hand-picked block, keep it
        items = pick(cur, pages)
        if len(items) < 2:
            continue
        block = block_html(cur, items)
        new = insert(cur["html"], block)
        if new != cur["html"]:
            cur["path"].write_text(new, encoding="utf-8")
            updated += 1
    return updated


if __name__ == "__main__":
    n = inject()
    print(f"updated {n} guide pages")
    sys.exit(0)
