#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Menulis halaman privasi/syarat (HTML) dan JSON untuk aplikasi dari
tools/content.py. Jalankan dari akar repo: `python3 tools/build.py`.
Hanya pustaka standar Python.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as c  # noqa: E402

_URL = re.compile(r"(https://[^\s]+?|myaccount\.google\.com/permissions)(?=[.,;:)]?(?:\s|$))")


def inline(text, lang="id"):
    """Escape HTML lalu jadikan URL tautan."""
    out = []
    pos = 0
    for m in _URL.finditer(text):
        out.append(html.escape(text[pos:m.start()]))
        url = m.group(1)
        href = url if url.startswith("https://") else "https://" + url
        out.append('<a href="%s" rel="noopener">%s</a>' % (html.escape(href), html.escape(url)))
        pos = m.end()
    out.append(html.escape(text[pos:]))
    s = "".join(out)
    if c.GOOGLE_STATEMENT_EN in text:
        name = "Google API Services User Data Policy"
        linked = html.escape(c.GOOGLE_STATEMENT_EN).replace(
            name, '<a href="%s" rel="noopener">%s</a>' % (html.escape(c.GOOGLE_POLICY_URL), name))
        attr = ' lang="en"' if lang != "en" else ""
        s = s.replace(html.escape(c.GOOGLE_STATEMENT_EN),
                      '<strong class="google-statement"%s>%s</strong>' % (attr, linked))
    return s


def body_html(body, lang):
    parts = []
    for para in body.split("\n\n"):
        lines = para.split("\n")
        intro = [l for l in lines if not l.startswith("• ")]
        items = [l[2:] for l in lines if l.startswith("• ")]
        if intro:
            parts.append("<p>%s</p>" % "<br>".join(inline(l, lang) for l in intro))
        if items:
            parts.append("<ul>\n%s\n</ul>" % "\n".join("  <li>%s</li>" % inline(i, lang) for i in items))
    return "\n".join(parts)


def slug(title):
    s = title.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


STRINGS = {
    "id": {
        "home": "Beranda",
        "privacy": "Kebijakan Privasi",
        "terms": "Syarat Penggunaan",
        "privacy_href": "privasi.html",
        "terms_href": "syarat.html",
        "switch_label": "English",
        "contents": "Isi halaman",
        "effective": "Berlaku sejak " + c.EFFECTIVE_ID,
        "terms_effective": "Berlaku sejak " + c.TERMS_EFFECTIVE_ID,
        "footer_note": "Gratis, tanpa iklan, tanpa akun.",
    },
    "en": {
        "home": "Home",
        "privacy": "Privacy Policy",
        "terms": "Terms of Use",
        "privacy_href": "privacy.html",
        "terms_href": "terms.html",
        "switch_label": "Bahasa Indonesia",
        "contents": "On this page",
        "effective": "Effective " + c.EFFECTIVE_EN,
        "terms_effective": "Effective " + c.TERMS_EFFECTIVE_EN,
        "footer_note": "Free, ad-free, no account.",
    },
}


def page(lang, title, description, switch_href, main, home_href="index.html"):
    t = STRINGS[lang]
    return """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · MuslimaDaily</title>
<meta name="description" content="{description}">
<meta name="color-scheme" content="light">
<link rel="icon" type="image/png" sizes="32x32" href="img/icon-32.png">
<link rel="apple-touch-icon" href="img/icon-180.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="{home_href}"><img src="img/icon-32.png" width="32" height="32" alt=""> MuslimaDaily</a>
    <a class="lang-switch" href="{switch_href}" hreflang="{other}" lang="{other}">{switch_label}</a>
  </div>
</header>
<main class="wrap doc">
{main}
</main>
{footer}
</body>
</html>
""".format(
        lang=lang,
        other="en" if lang == "id" else "id",
        title=html.escape(title),
        description=html.escape(description),
        switch_href=switch_href,
        switch_label=t["switch_label"],
        home_href=home_href,
        main=main,
        footer=footer(),
    )


def footer():
    return """<footer class="site-footer">
  <div class="wrap">
    <nav class="footer-links" aria-label="Dokumen / Documents">
      <a href="privasi.html" lang="id">Kebijakan Privasi</a>
      <a href="syarat.html" lang="id">Syarat Penggunaan</a>
      <a href="privacy.html" lang="en">Privacy Policy</a>
      <a href="terms.html" lang="en">Terms of Use</a>
    </nav>
    <p>&copy; 2026 PT Hensa Teknologi Berkah · MuslimaDaily</p>
  </div>
</footer>"""


def doc_main(lang, heading, sections, terms=False):
    t = STRINGS[lang]
    effective = t["terms_effective" if terms else "effective"]
    toc = "\n".join(
        '    <li><a href="#%s">%s</a></li>' % (slug(s["title"]), html.escape(s["title"]))
        for s in sections
    )
    secs = "\n".join(
        '<section id="%s">\n<h2>%s</h2>\n%s\n</section>'
        % (slug(s["title"]), html.escape(s["title"]), body_html(s["body"], lang))
        for s in sections
    )
    return """<h1>{heading}</h1>
<p class="meta">MuslimaDaily · PT Hensa Teknologi Berkah · {effective}</p>
<nav class="toc" aria-label="{contents}">
  <p class="toc-title">{contents}</p>
  <ol>
{toc}
  </ol>
</nav>
{secs}""".format(heading=html.escape(heading), effective=effective,
                 contents=t["contents"], toc=toc, secs=secs)


def write(name, text):
    path = os.path.join(ROOT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", name)


def main():
    write("privasi.html", page(
        "id", "Kebijakan Privasi",
        "Kebijakan privasi MuslimaDaily: data disimpan di HP kamu, tanpa akun, tanpa iklan.",
        "privacy.html", doc_main("id", "Kebijakan Privasi", c.PRIVACY_ID)))
    write("privacy.html", page(
        "en", "Privacy Policy",
        "MuslimaDaily privacy policy: your data stays on your phone, no account, no ads.",
        "privasi.html", doc_main("en", "Privacy Policy", c.PRIVACY_EN), home_href="en.html"))
    write("syarat.html", page(
        "id", "Syarat Penggunaan",
        "Syarat penggunaan aplikasi MuslimaDaily.",
        "terms.html", doc_main("id", "Syarat Penggunaan", c.TERMS_ID, terms=True)))
    write("terms.html", page(
        "en", "Terms of Use",
        "Terms of use for the MuslimaDaily app.",
        "syarat.html", doc_main("en", "Terms of Use", c.TERMS_EN, terms=True), home_href="en.html"))
    for lang, data in (("id", c.PRIVACY_ID), ("en", c.PRIVACY_EN)):
        write("app-content/privacy_%s.json" % lang,
              json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
