#!/usr/bin/env python3
"""Idempotent site-wide pass for lemonstudiocy.com (safe to run after any generator):

1. Footer: adds Contact, Terms and Editorial policy links right after the Privacy
   link in <nav class="footer-nav">, if the footer does not have /contact/ yet.
2. Head: adds <meta name="robots" content="index, follow, max-image-preview:large">
   after the viewport meta on pages that have no robots meta. Pages that already
   carry a robots meta (the noindex redirects) are left alone.

    python3 tools/site_trust.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "assets", "css", "js", "data", "docs", "tools", "node_modules"}
ROBOTS = '<meta name="robots" content="index, follow, max-image-preview:large">'
LABELS = {
    "Privacy": ("Contact", "Terms", "Editorial policy"),
    "Конфиденциальность": ("Контакты", "Условия", "Редакционная политика"),
    "Datenschutzerklärung": ("Kontakt", "Nutzungsbedingungen", "Redaktionelle Richtlinien"),
}
PRIV = re.compile(r'(?P<indent>[ \t]*)<a href="/privacy/">(?P<label>[^<]+)</a>\n?')


def fix_footer(s):
    m = re.search(r'<nav class="footer-nav"[^>]*>.*?</nav>', s, re.S)
    if not m or 'href="/contact/"' in m.group(0):
        return s
    nav = m.group(0)
    pm = PRIV.search(nav)
    if not pm:
        return s
    c, t, ed = LABELS.get(pm.group("label").strip(), LABELS["Privacy"])
    ind = pm.group("indent")
    nl = "\n" if pm.group(0).endswith("\n") else ""
    add = (f'{ind}<a href="/contact/">{c}</a>{nl}{ind}<a href="/terms/">{t}</a>{nl}'
           f'{ind}<a href="/editorial-policy/">{ed}</a>{nl}')
    new_nav = nav[:pm.end()] + add + nav[pm.end():]
    return s[:m.start()] + new_nav + s[m.end():]


def fix_robots(s):
    head = s[: s.find("</head>")] if "</head>" in s else s
    if re.search(r'<meta\s+name="robots"', head, re.I):
        return s
    m = re.search(r'([ \t]*)<meta name="viewport"[^>]*>\n', s)
    if not m:
        return s
    return s[: m.end()] + f"{m.group(1)}{ROBOTS}\n" + s[m.end():]


def main():
    changed = 0
    for p in ROOT.rglob("*.html"):
        if any(part in SKIP for part in p.relative_to(ROOT).parts):
            continue
        s = p.read_text(encoding="utf-8")
        n = fix_robots(fix_footer(s))
        if n != s:
            p.write_text(n, encoding="utf-8")
            changed += 1
    print("pages changed:", changed)


if __name__ == "__main__":
    main()
