#!/usr/bin/env python3
"""Build the static landing pages: python3 tools/build.py
Writes index.html (fr), en/index.html, de/index.html, ru/index.html from
src/template.html + src/content.py. No dependencies besides the stdlib."""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from content import C, STORE  # noqa: E402

E = html.escape
LANGS = ["fr", "en", "de", "ru"]
LABEL = {"fr": "FR", "en": "EN", "de": "DE", "ru": "RU"}
HOME = {"fr": "/", "en": "/en/", "de": "/de/", "ru": "/ru/"}

APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31-1.03-1.5-2.62-1.7-3.18-1.73-1.35-.14-2.64.8-3.33.8-.69 0-1.74-.78-2.86-.76-1.47.02-2.83.86-3.59 2.17-1.53 2.65-.39 6.58 1.1 8.73.73 1.05 1.6 2.23 2.73 2.19 1.1-.04 1.51-.71 2.84-.71 1.32 0 1.7.71 2.86.69 1.18-.02 1.93-1.07 2.65-2.13.84-1.22 1.18-2.4 1.2-2.46-.03-.01-2.3-.88-2.3-3.48zM14.2 6.13c.6-.73 1.01-1.75.9-2.76-.87.04-1.92.58-2.54 1.31-.56.65-1.05 1.68-.92 2.68.97.07 1.96-.49 2.56-1.23z"/></svg>')

FONTS = [("Playfair Display", "playfair-display", (600, 700)), ("Source Sans 3", "source-sans-3", (400, 600, 700))]
RANGES = {
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
    "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF",
    "cyrillic": "U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116",
}


def fontfaces():
    out = []
    for fam, slug, weights in FONTS:
        for w in weights:
            for sub, rng in RANGES.items():
                out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;"
                           f"src:url(/fonts/{slug}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}")
    return "\n".join(out)


def render(lang):
    c = dict(C[lang])
    v = {k: E(x) for k, x in c.items() if isinstance(x, str)}
    v["story_body"] = c["story_body"]  # trusted markup
    v["fontfaces"] = fontfaces()
    v["apple"] = APPLE
    v["store"] = STORE
    v["langlinks"] = "".join(
        f'<a href="{HOME[l]}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "") + f">{LABEL[l]}</a>"
        for l in LANGS)
    v["hero_facts"] = "".join(f"<li>{E(f)}</li>" for f in c["hero_facts"])
    v["steps"] = "".join(
        f'<div class="card rv"><div class="step-n">0{i}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for i, (t, d) in enumerate(c["steps"], 1))
    v["places"] = "".join(
        f'<article class="place rv"><p class="tag"><em>{E(cat)}</em><span>{E(dep)}</span></p><h3>{E(n)}</h3><p>{E(d)}</p></article>'
        for cat, dep, n, d in c["places"])
    v["nums"] = "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in c["nums"])
    v["cats"] = "".join(
        f'<div class="cat rv"><div class="ico" aria-hidden="true">{ico}</div><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>'
        for ico, t, d in c["cats"])
    v["drive_feats"] = "".join(
        f'<li class="rv"><span class="ico" aria-hidden="true">{ico}</span><div><b>{E(t)}</b><span>{E(d)}</span></div></li>'
        for ico, t, d in c["drive_feats"])
    v["priv_cards"] = "".join(f'<div class="card rv"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in c["priv_cards"])
    v["faq_items"] = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in c["faq"])
    app = {
        "@context": "https://schema.org", "@type": "MobileApplication", "name": "Guide du Détour",
        "operatingSystem": "iOS 17.0+", "applicationCategory": "TravelApplication",
        "description": c["meta_desc"], "inLanguage": c["lang"], "url": c["url"],
        "installUrl": STORE, "downloadUrl": STORE,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "image": f"https://guide-du-detour.fr/img/og-{lang}.jpg",
        "author": {"@type": "Person", "name": "Andrey Smirnov"},
    }
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
    v["jsonld_app"] = json.dumps(app, ensure_ascii=False).replace("</", "<\\/")
    v["jsonld_faq"] = json.dumps(faq, ensure_ascii=False).replace("</", "<\\/")

    tpl = open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8").read()
    missing = set()

    def sub(m):
        k = m.group(1)
        if k not in v:
            missing.add(k)
            return ""
        return v[k]
    out = re.sub(r"\{\{(\w+)\}\}", sub, tpl)
    if missing:
        raise SystemExit(f"{lang}: missing keys {sorted(missing)}")
    return out


LEGAL = [("mentions-legales.html", "Mentions légales"),
         ("confidentialite.html", "Politique de confidentialité"),
         ("cgu.html", "Conditions générales d'utilisation")]


def build_legal():
    shell = open(os.path.join(ROOT, "src", "legal", "_shell.html"), encoding="utf-8").read()
    for f, title in LEGAL:
        body = open(os.path.join(ROOT, "src", "legal", f), encoding="utf-8").read()
        out = (shell.replace("{{fontfaces}}", fontfaces()).replace("{{title}}", E(title))
               .replace("{{file}}", f).replace("{{body}}", body))
        open(os.path.join(ROOT, f), "w", encoding="utf-8").write(out)
        print("wrote", f)


def main():
    build_legal()
    for lang in LANGS:
        path = os.path.join(ROOT, "index.html" if lang == "fr" else f"{lang}/index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(render(lang))
        print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
