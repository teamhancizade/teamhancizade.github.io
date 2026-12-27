#!/usr/bin/env python3
"""Builds gravo/index.html, gravo/privacy/index.html and gravo/support/index.html
from the texts in this folder. Every page holds all 16 languages; gravo/lang.js
shows the one that matches the visitor's phone (or the #xx in the address).

Run:  python3 _gravo_src/build.py   (from the repository root)

Folders starting with "_" are not published by GitHub Pages, so this source
stays out of the site.
"""
import html
import json
import os
import re

import texts_tr_en
import texts_eu
import texts_asia
import texts_rest
import texts_noads

# Gravo 1.0 has no ads, so the pages describe an ad-free game
# (texts_noads.py). Set True for the version that brings ads back.
ADS = False

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "gravo")
ORDER = ["en", "tr", "de", "fr", "es", "pt", "it", "ru", "ja", "ko",
         "zh-Hans", "zh-Hant", "ar", "id", "vi", "th"]
GAME_CODE = {"zh-Hans": "zh_CN", "zh-Hant": "zh_TW"}
MAIL = "team.hancizade@gmail.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

T = {}
for mod in (texts_tr_en, texts_eu, texts_asia, texts_rest):
    T.update(mod.TEXTS)
assert sorted(T) == sorted(ORDER), sorted(set(ORDER) ^ set(T))
if not ADS:
    texts_noads.apply(T)
GAME = json.load(open(os.path.join(HERE, "game_labels.json"), encoding="utf-8"))


def blocks(body):
    """Paragraphs are separated by blank lines; lines starting with "- " form a list."""
    out = []
    if not body.strip():
        return ""
    for chunk in body.strip().split("\n\n"):
        lines = [l.strip() for l in chunk.strip().split("\n")]
        if all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join("<li>%s</li>" % l[2:] for l in lines) + "</ul>")
        else:
            out.append("<p>%s</p>" % " ".join(lines))
    return "\n".join(out)


def fill(text, lang, page):
    t = T[lang]
    g = GAME[GAME_CODE.get(lang, lang)]
    hl = t["hl"]
    back = "../" if page != "index" else ""
    rep = {
        "{GP}": '<a href="https://policies.google.com/privacy?hl=%s">policies.google.com/privacy</a>' % hl,
        "{PS}": '<a href="https://policies.google.com/technologies/partner-sites?hl=%s">policies.google.com/technologies/partner-sites</a>' % hl,
        "{MAC}": '<a href="https://myadcenter.google.com/?hl=%s">myadcenter.google.com</a>' % hl,
        "{PATH}": '<span class="path">%s</span>' % t["path"],
        "{PBTN}": "<b>%s</b>" % html.escape(g["PRIVACY"]),
        "{LANGBTN}": "<b>%s</b>" % html.escape(g["LANGUAGE"]),
        "{SON}": "<b>%s</b>" % html.escape(g["SOUND_ON"]),
        "{SOFF}": "<b>%s</b>" % html.escape(g["SOUND_OFF"]),
        "{TR}": '<a href="#tr">',
        "{/TR}": "</a>",
        "{PRIV}": '<a href="%sprivacy/" data-keep-lang>' % back,
        "{/PRIV}": "</a>",
        "{DATE}": t["date"],
    }
    for k, v in rep.items():
        text = text.replace(k, v)
    left = re.findall(r"\{[A-Z/]+\}", text)
    assert not left, (lang, page, left)
    return text


def article(lang, inner):
    t = T[lang]
    d = ' dir="rtl"' if t["dir"] == "rtl" else ""
    return '<article class="doc" data-lang="%s" lang="%s"%s>\n%s\n</article>' % (lang, lang, d, inner)


def privacy_article(lang):
    p = T[lang]["privacy"]
    parts = ["<h1>%s</h1>" % p["title"],
             '<p class="date">%s</p>' % p["updated"],
             "<p>%s</p>" % p["intro"],
             '<div class="summary"><strong>%s</strong><ul>%s</ul></div>'
             % (p["summary_title"], "".join("<li>%s</li>" % s for s in p["summary"]))]
    for head, body in p["sections"]:
        parts.append("<h2>%s</h2>" % head)
        parts.append(blocks(body))
    parts.append('<p>Emre Hancızade<br><a class="mail" href="mailto:%s">%s</a></p>' % (MAIL, MAIL))
    return article(lang, fill("\n".join(parts), lang, "privacy"))


def support_article(lang):
    s = T[lang]["support"]
    parts = ["<h1>%s</h1>" % s["title"],
             "<p>%s</p>" % s["intro"],
             '<p><a class="mail" href="mailto:%s?subject=Gravo">%s</a></p>' % (MAIL, MAIL),
             "<p>%s</p>" % s["note"],
             "<h2>%s</h2>" % s["faq_title"]]
    for q, a in s["faq"]:
        parts.append("<details><summary>%s</summary>%s</details>" % (q, blocks(a)))
    return article(lang, fill("\n".join(parts), lang, "support"))


def index_article(lang):
    t = T[lang]
    i = t["index"]
    g = GAME[GAME_CODE.get(lang, lang)]
    inner = ("<h1>%s</h1>\n<p>%s</p>\n<div class=\"cards\">"
             "<a href=\"privacy/\" data-keep-lang><b>%s</b><br>%s</a>"
             "<a href=\"support/\" data-keep-lang><b>%s</b><br>%s</a></div>"
             % (html.escape(g["TAGLINE"]), i["desc"], t["privacy"]["title"], i["privacy_sub"],
                t["support"]["title"], i["support_sub"]))
    return article(lang, fill(inner, lang, "index"))


def footer(page):
    back = "" if page == "index" else "../"
    rows = []
    for lang in ORDER:
        t = T[lang]
        links = []
        if page != "privacy":
            links.append('<a href="%sprivacy/" data-keep-lang>%s</a>' % (back, t["privacy"]["title"]))
        if page != "support":
            links.append('<a href="%ssupport/" data-keep-lang>%s</a>' % (back, t["support"]["title"]))
        links.append('<a href="%s">%s</a>' % (EULA, t["terms"]))
        d = ' dir="rtl"' if t["dir"] == "rtl" else ""
        rows.append('<p data-lang="%s" lang="%s"%s>%s · © 2026 Emre Hancızade</p>'
                    % (lang, lang, d, " · ".join(links)))
    return '<footer class="wrap">\n%s\n</footer>' % "\n".join(rows)


def page(name, title_key, make_article, desc):
    back = "" if name == "index" else "../"
    titles = " ".join('data-title-%s="%s"' % (l, html.escape(title_key(l), quote=True)) for l in ORDER)
    options = "\n".join('<option value="%s">%s</option>' % (l, T[l]["name"]) for l in ORDER)
    brand = ('<img src="%sicon.png" alt=""><div class="brand">Gravo<small>Block Puzzle</small></div>' % back
             if name == "index" else
             '<a href="../" data-keep-lang><img src="../icon.png" alt=""></a>'
             '<a href="../" data-keep-lang class="brand">Gravo<small>Block Puzzle</small></a>')
    return """<!doctype html>
<html lang="en" class="nojs" data-langs="%(langs)s" %(titles)s>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="%(back)sicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap">
<link rel="stylesheet" href="%(back)sstyle.css">
<script src="%(back)slang.js"></script>
</head>
<body>
<header class="top">
  <div class="wrap">%(brand)s</div>
  <div class="wrap"><div class="blocks" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
</header>

<main class="wrap">
<nav class="langbar"><label><span aria-hidden="true">🌐</span>
<select id="lang" aria-label="Language">
%(options)s
</select></label></nav>

%(articles)s
</main>

%(footer)s
</body>
</html>
""" % dict(langs=" ".join(ORDER), titles=titles, title=html.escape(title_key("en")), desc=desc,
           back=back, brand=brand, options=options, footer=footer(name),
           articles="\n\n".join(make_article(l) for l in ORDER))


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", os.path.normpath(path), len(text.encode("utf-8")), "bytes")


write("privacy/index.html", page("privacy", lambda l: "Gravo – " + T[l]["privacy"]["title"], privacy_article,
                                 "Privacy policy of Gravo: Block Puzzle for iPhone, in 16 languages."))
write("support/index.html", page("support", lambda l: "Gravo – " + T[l]["support"]["title"], support_article,
                                 "Help and contact for Gravo: Block Puzzle for iPhone, in 16 languages."))
write("index.html", page("index", lambda l: "Gravo: Block Puzzle", index_article,
                         "Gravo: Block Puzzle for iPhone. Stuck? Shake it!"))
