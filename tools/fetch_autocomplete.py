#!/usr/bin/env python3
"""Fetch Google autocomplete suggestions per language/food -> tools/autocomplete_all.json.
Predictions only show that a phrase is searched, not how often."""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_pages as bp  # noqa

CFG = {
    "es": (["pueden las gallinas comer {o}", "pueden los pavos reales comer {o}"], ["qué pueden comer los pavos reales", "qué pueden comer las gallinas", "pueden los pavos reales comer pienso de gallinas"], "es"),
    "pt": (["galinhas podem comer {o}", "pavões podem comer {o}"], ["o que pavões podem comer", "o que galinhas podem comer", "pavão pode comer ração de galinha"], "br"),
    "de": (["dürfen hühner {o} essen", "dürfen pfauen {o} essen"], ["was dürfen pfauen fressen", "was dürfen hühner fressen", "dürfen pfauen hühnerfutter"], "de"),
    "fr": (["les poules peuvent manger {o}", "les paons peuvent manger {o}"], ["que peuvent manger les paons", "que peuvent manger les poules", "les paons peuvent-ils manger de la nourriture pour poules"], "fr"),
}
HL = {"es": "es", "pt": "pt-BR", "de": "de", "fr": "fr"}


def core(obj):
    o = obj.lower()
    o = re.sub(r"^(de la |de l’|de l'|du |des |d’|d')", "", o)
    return o


def fetch(q, lang, gl):
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "hl": HL[lang], "gl": gl, "q": q})
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
                return json.loads(r.read().decode("utf-8", "replace"))[1]
        except Exception:
            time.sleep(1.5)
    return []


def main():
    out = {}
    en = {}
    for f in ("suggest.json", "suggest2.json"):
        p = ROOT.parent / f
        if p.exists():
            en.update(json.loads(p.read_text()))
    out["en"] = {}
    for slug, d in en.items():
        o = bp.view("en", slug)["obj"] if slug in bp.FOOD else slug
        c = [s for s in d.get("chickens", []) if o.split()[0][:5] in s][:6]
        p = [s for s in d.get("peacocks", []) if o.split()[0][:5] in s and ("peacock" in s or "peafowl" in s)][:2]
        out["en"][slug] = c + p
    for lang, (pats, hubq, gl) in CFG.items():
        out[lang] = {}
        for f in bp.FOODS:
            v = bp.view(lang, f["slug"])
            c = core(v["obj"])
            res = []
            for pat in pats:
                res += fetch(pat.format(o=c), lang, gl)
                time.sleep(0.25)
            key = c.split()[0][:5].lower()
            res = [s for s in dict.fromkeys(res) if key in s.lower() and len(s) < 70][:8]
            out[lang][f["slug"]] = res
        hub = []
        for q in hubq:
            hub += fetch(q, lang, gl)
            time.sleep(0.25)
        out[lang]["_hub"] = list(dict.fromkeys(hub))[:12]
        print(lang, sum(1 for v in out[lang].values() if v), "of", len(out[lang]), flush=True)
    (ROOT / "tools" / "autocomplete_all.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
