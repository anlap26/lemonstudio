#!/usr/bin/env python3
"""Real <lastmod> values for sitemap.xml, plus hreflang and trust-page entries.

Search engines stop trusting lastmod when a batch script stamps today's date on
hundreds of URLs. This script sets each URL's lastmod to the day its main text
last changed, read from git history: it hashes the text inside <main> (header,
footer, nav, aside, scripts and <time> removed, see tools/lastmod_state.py) for
the working copy and for each earlier commit of the file, and takes the date of
the oldest commit in the newest run of identical hashes. An uncommitted change
gets today's date. Footer, head or ad-script edits do not move the date.

It also adds hreflang en + x-default to single-language entries and makes sure
the trust pages (/contact/, /terms/, /editorial-policy/) are listed.

Run after any generator that touches sitemap.xml:

    python3 tools/sitemap_lastmod.py
"""
import datetime
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from lastmod_state import content_hash  # noqa: E402

SITE = "https://lemonstudiocy.com"
TODAY = datetime.date.today().isoformat()
TRUST = [("/contact/", "0.3"), ("/terms/", "0.3"), ("/editorial-policy/", "0.3")]


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout


def real_date(rel):
    path = ROOT / rel
    if not path.exists():
        return None
    current = content_hash(path.read_text(encoding="utf-8"))
    log = git("log", "--format=%H %cs", "--", rel).split("\n")
    log = [line.split() for line in log if line.strip()]
    if not log:
        return TODAY
    found = None
    for sha, day in log:
        blob = git("show", f"{sha}:{rel}")
        if not blob or content_hash(blob) != current:
            break
        found = day
    return found or TODAY


def entry(loc, lastmod, priority):
    return (f"  <url>\n    <loc>{SITE}{loc}</loc>\n    <lastmod>{lastmod}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>\n"
            f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{loc}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{loc}"/>\n  </url>\n')


def main():
    sm = ROOT / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    for loc, prio in TRUST:
        if f"<loc>{SITE}{loc}</loc>" not in s and (ROOT / loc.strip("/") / "index.html").exists():
            s = s.replace("</urlset>", entry(loc, TODAY, prio) + "</urlset>")
    changed = 0

    def fix(m):
        nonlocal changed
        block = m.group(0)
        loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
        rel = loc[len(SITE):].lstrip("/")
        rel = (rel + "index.html") if (rel == "" or rel.endswith("/")) else rel
        d = real_date(rel)
        if d:
            new = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{d}</lastmod>", block)
            if new != block:
                changed += 1
            block = new
        if "hreflang" not in block:
            ind = re.search(r"\n([ \t]*)<loc>", block).group(1)
            alts = (f'{ind}<xhtml:link rel="alternate" hreflang="en" href="{loc}"/>\n'
                    f'{ind}<xhtml:link rel="alternate" hreflang="x-default" href="{loc}"/>\n')
            block = re.sub(r"\n([ \t]*)</url>$", "\n" + alts + r"\1</url>", block)
        return block

    s = re.sub(r"[ \t]*<url>.*?</url>", fix, s, flags=re.S)
    sm.write_text(s, encoding="utf-8")
    print("lastmod changed on", changed, "URLs")


if __name__ == "__main__":
    main()
