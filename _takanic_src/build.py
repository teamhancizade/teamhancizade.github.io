#!/usr/bin/env python3
"""Builds takanic/index.html, takanic/privacy/index.html and takanic/support/index.html
from the texts in this folder. Every page holds all 16 languages; takanic/lang.js
shows the one that matches the visitor's phone (or the #xx in the address).

Run:  python3 _takanic_src/build.py   (from the repository root)

game_labels.json holds the in-game button names the texts quote; it was copied
from the game's locale/strings.json, so copy it again if those change.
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
import texts_rewarded

# Takanic 1.1 has one optional rewarded ad (texts_rewarded.py). False builds the
# pages of the ad-free 1.0 (texts_noads.py).
ADS = True

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "takanic")
ORDER = ["en", "tr", "de", "fr", "es", "pt", "it", "ru", "ja", "ko",
         "zh-Hans", "zh-Hant", "ar", "id", "vi", "th"]
GAME_CODE = {"zh-Hans": "zh_CN", "zh-Hant": "zh_TW"}
MAIL = "team.hancizade@gmail.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
# A few of the game's own fish drawings for the home page (takanic/fish/).
FISH = ["clown", "mandarin", "lionfish", "bluetang", "anglerdeep"]

T = {}
for mod in (texts_tr_en, texts_eu, texts_asia, texts_rest):
    T.update(mod.TEXTS)
assert sorted(T) == sorted(ORDER), sorted(set(ORDER) ^ set(T))
(texts_rewarded if ADS else texts_noads).apply(T)
GAME = json.load(open(os.path.join(HERE, "game_labels.json"), encoding="utf-8"))

WAVE = ('<svg class="wave" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M0 22 C150 4 300 4 450 20 S750 38 900 20 S1100 6 1200 18 V40 H0 Z"/></svg>')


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

    def label(key):
        return "<b>%s</b>" % html.escape(g[key])

    rep = {
        "{GP}": '<a href="https://policies.google.com/privacy?hl=%s">policies.google.com/privacy</a>' % hl,
        "{PS}": '<a href="https://policies.google.com/technologies/partner-sites?hl=%s">policies.google.com/technologies/partner-sites</a>' % hl,
        "{MAC}": '<a href="https://myadcenter.google.com/?hl=%s">myadcenter.google.com</a>' % hl,
        "{PATH}": '<span class="path">%s</span>' % t["path"],
        "{PBTN}": label("AD_CHOICES"),
        "{SETBTN}": label("SETTINGS"),
        "{LANGBTN}": label("LANGUAGE"),
        "{SON}": label("SOUND_ON"),
        "{SOFF}": label("SOUND_OFF"),
        "{DOUBLE}": label("DOUBLE"),
        "{UPLINE}": label("UP_LINE"),
        "{UPHOOK}": label("UP_HOOK"),
        "{UPLAMP}": label("UP_LAMP"),
        "{UPSHIELD}": label("UP_SHIELD"),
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
             '<p><a class="mail" href="mailto:%s?subject=Takanic">%s</a></p>' % (MAIL, MAIL),
             "<p>%s</p>" % s["note"],
             "<h2>%s</h2>" % s["faq_title"]]
    for q, a in s["faq"]:
        parts.append("<details><summary>%s</summary>%s</details>" % (q, blocks(a)))
    return article(lang, fill("\n".join(parts), lang, "support"))


def index_article(lang):
    t = T[lang]
    i = t["index"]
    inner = ("<h1>%s</h1>\n<p>%s</p>\n<div class=\"cards\">"
             "<a href=\"privacy/\" data-keep-lang><b>%s</b><br>%s</a>"
             "<a href=\"support/\" data-keep-lang><b>%s</b><br>%s</a></div>"
             % (html.escape(i["tagline"]), i["desc"], t["privacy"]["title"], i["privacy_sub"],
                t["support"]["title"], i["support_sub"]))
    return article(lang, fill(inner, lang, "index"))


def fish_strip():
    imgs = "".join('<img src="fish/%s.png" alt="" loading="lazy">' % f for f in FISH)
    return '<div class="school" aria-hidden="true">%s</div>' % imgs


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
    genre = "".join('<small data-lang="%s" lang="%s">%s</small>' % (l, l, html.escape(T[l]["index"]["genre"]))
                    for l in ORDER)
    if name == "index":
        brand = '<img class="icon" src="icon.png" alt=""><div class="brand">Takanic%s</div>' % genre
    else:
        brand = ('<a href="../" data-keep-lang><img class="icon" src="../icon.png" alt=""></a>'
                 '<a href="../" data-keep-lang class="brand">Takanic%s</a>' % genre)
    school = fish_strip() if name == "index" else ""
    return """<!doctype html>
<html lang="en" class="nojs" data-langs="%(langs)s" %(titles)s>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="%(back)sicon.png">
<link rel="apple-touch-icon" href="%(back)sicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap">
<link rel="stylesheet" href="%(back)sstyle.css">
<script src="%(back)slang.js"></script>
</head>
<body>
<header class="top">
  <div class="wrap">%(brand)s</div>
  %(school)s
  %(wave)s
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
           back=back, brand=brand, school=school, wave=WAVE, options=options, footer=footer(name),
           articles="\n\n".join(make_article(l) for l in ORDER))


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", os.path.normpath(path), len(text.encode("utf-8")), "bytes")


write("privacy/index.html", page("privacy", lambda l: "Takanic – " + T[l]["privacy"]["title"], privacy_article,
                                 "Privacy policy of Takanic, a fishing game for iPhone, in 16 languages."))
write("support/index.html", page("support", lambda l: "Takanic – " + T[l]["support"]["title"], support_article,
                                 "Help and contact for Takanic, a fishing game for iPhone, in 16 languages."))
write("index.html", page("index", lambda l: "Takanic", index_article,
                         "Takanic, a fishing game for iPhone. Dive deep. Reel them all in!"))
