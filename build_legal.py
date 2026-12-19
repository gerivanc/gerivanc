#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerivan.me — legal pages generator (privacy · terms · code of conduct)

    python3 build_legal.py            -> writes docs/privacy.html, docs/terms.html, docs/code-of-conduct.html
    python3 build_legal.py DIR        -> writes the three pages into DIR (DIR must already hold the assets)

Each page carries BOTH languages (EN + PT-BR) and an EN/PT switch, so the reader
chooses on the spot. Texts live in legal_content.py. Same "Neon Chamfer" design
as the 2027 site (site.css + legal.css), same strict CSP: no inline script/style.
"""
import json
import math
import os
import re
import sys

import legal_content as L
import sitekit
from sitekit import E

ROOT = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(ROOT, "docs")
SITE = "https://gerivan.me/"
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; "
       "manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests")


def A(rel):
    """Asset URL with a content-hash version (same rule as build_site.py)."""
    return sitekit.asset(OUTDIR, rel)
LANGS = ("en", "pt")
BRAND_SVG = ('<svg viewBox="0 0 512 512" aria-hidden="true"><path class="b-f" d="M60 14H404L498 108V452L452 498H108L14 404V60Z"/>'
             '<path class="b-g" d="M352 172L324 144H188L144 188V324L188 368H324L368 324V262H262"/></svg>')


def site_ui(lang):
    """UI strings of the main site (content/<lang>.json), so shared footer text has one source."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", f"{lang}.json"), encoding="utf-8") as f:
        return json.load(f)["ui"]


def bi(d):
    """Inline bilingual label: shows the span of the active language."""
    return f'<span class="l-en">{d["en"]}</span><span class="l-pt" lang="pt-BR">{d["pt"]}</span>'


def words(t):
    return len(re.sub(r"<[^>]+>", " ", t).split())


def block(b, lang, ui):
    if "p" in b:
        return f'<p>{b["p"][lang]}</p>'
    if "ul" in b:
        return '<ul class="lg-list">' + "".join(f"<li>{x}</li>" for x in b["ul"][lang]) + "</ul>"
    if "h3" in b:
        return f'<h3 class="lg-h3">{b["h3"][lang]}</h3>'
    if "callout" in b:
        c = b["callout"]
        ico = "ℹ️" if c["kind"] == "info" else "⚠️"
        return (f'<div class="lg-callout {c["kind"]}"><p class="lg-callout-t"><span aria-hidden="true">{ico}</span> {c["t"][lang]}</p>'
                f'<p>{c["html"][lang]}</p></div>')
    if "steps" in b:
        out = '<ol class="lg-steps">'
        for i, s in enumerate(b["steps"], 1):
            out += f'<li><span class="lg-step-n" aria-hidden="true">{i:02d}</span><div class="lg-step-b"><h3>{s["t"][lang]}</h3>'
            if "p" in s:
                out += f'<p>{s["p"][lang]}</p>'
            if "ul" in s:
                out += '<ul class="lg-list">' + "".join(f"<li>{x}</li>" for x in s["ul"][lang]) + "</ul>"
            if "code" in s:
                out += f'<pre class="lg-code"><code><span class="lg-pp" aria-hidden="true">$ </span>{E(s["code"])}</code></pre>'
            out += "</div></li>"
        return out + "</ol>"
    if "values" in b:
        return ('<div class="lg-values">' + "".join(
            f'<div class="frame lg-value"><h3>{t[lang]}</h3><p>{d[lang]}</p></div>' for t, d in b["values"]) + "</div>")
    if "contact" in b:
        return ('<div class="lg-contact">'
                f'<a class="frame lg-ci" href="mailto:ask@gerivan.me"><span class="lg-ci-i" aria-hidden="true">📫</span>'
                f'<span class="lg-ci-k">{ui["contact_mail"]}</span><span class="lg-ci-v">ask@gerivan.me</span></a>'
                f'<a class="frame lg-ci" href="https://github.com/gerivanc/gerivanc/issues" target="_blank" rel="noopener noreferrer">'
                f'<span class="lg-ci-i" aria-hidden="true">💬</span><span class="lg-ci-k">{ui["contact_issues"]}</span>'
                f'<span class="lg-ci-v">GitHub Issues ↗</span></a></div>')
    raise ValueError(b)


def text_of(b, lang):
    return " ".join(str(v) for v in json.dumps(b, ensure_ascii=False).split())  # rough, only for reading time


def article(page, lang):
    ui = L.UI[lang]
    pre = "" if lang == "en" else "pt-"
    secs, toc, n_words = "", "", words(page["title"][lang] + " " + page["lede"][lang])
    for i, (sid, icon, h, blocks) in enumerate(page["sections"], 1):
        body = "".join(block(b, lang, ui) for b in blocks)
        n_words += words(body) + words(h[lang])
        secs += (f'<section class="lg-sec" id="{pre}{sid}" aria-labelledby="{pre}{sid}-h">'
                 f'<h2 id="{pre}{sid}-h"><span class="lg-n" aria-hidden="true">{i:02d}</span>'
                 f'<span class="lg-si" aria-hidden="true">{icon}</span>{E(h[lang])}</h2>{body}</section>')
        toc += f'<li><a href="#{pre}{sid}"><span class="lg-tn" aria-hidden="true">{i:02d}</span>{E(h[lang])}</a></li>'
    mins = max(1, math.ceil(n_words / 200))
    lang_attr = "en" if lang == "en" else "pt-BR"
    return f'''<article class="doc doc-{lang}" lang="{lang_attr}" aria-labelledby="{pre}doc-title">
  <header class="lg-hero">
    <p class="tag"><span>{E(ui["tag"])} · {page["num"]}</span></p>
    <h1 id="{pre}doc-title"><span class="lg-ico" aria-hidden="true">{page["icon"]}</span>{E(page["title"][lang])}</h1>
    <p class="lg-lede">{E(page["lede"][lang])}</p>
    <ul class="lg-meta">
      <li><span>{E(ui["updated"])}</span><b>{E(L.UPDATED[lang])}</b></li>
      <li><span>{E(ui["effective"])}</span><b>{E(L.EFFECTIVE[lang])}</b></li>
      <li><span>⏱</span><b>{mins} {E(ui["read"])}</b></li>
    </ul>
  </header>
  <div class="lg-grid">
    <nav class="lg-toc frame" aria-label="{E(ui["toc"])}"><p class="lg-toc-h">{E(ui["toc"])}</p><ol>{toc}</ol></nav>
    <div class="lg-body">{secs}</div>
  </div>
</article>'''


def lang_switch(cls):
    return (f'<div class="lg-switch {cls}" role="group" aria-label="{E(L.UI["en"]["lang_label"])} / {E(L.UI["pt"]["lang_label"])}">'
            f'<button type="button" data-set-lang="en" aria-pressed="true" lang="en" title="{E(L.UI["en"]["lang_en"])}">EN</button>'
            f'<button type="button" data-set-lang="pt" aria-pressed="false" lang="pt-BR" title="{E(L.UI["pt"]["lang_pt"])}">PT</button></div>')


def render(page):
    ui_en, ui_pt = L.UI["en"], L.UI["pt"]
    orbit = {lg: site_ui(lg)["foot_orbit"] for lg in LANGS}  # same STRUCTURA orbit line as the main footer
    t = {lg: f'{page["title"][lg]} · gerivan.me' for lg in LANGS}
    nav = "".join(
        f'<li><a class="lg-doclink" href="/{p["file"]}"{" aria-current=page" if p["id"] == page["id"] else ""}>'
        f'<span aria-hidden="true">{p["icon"]}</span> {bi(p["title"])}</a></li>' for p in L.PAGES)
    related = "".join(
        f'<li><a class="lg-doclink" href="/{p["file"]}"{" aria-current=page" if p["id"] == page["id"] else ""}>{p["icon"]} {bi(p["title"])}</a></li>'
        for p in L.PAGES)
    canon = SITE + page["file"]
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark" class="no-js" data-title-en="{E(t["en"])}" data-title-pt="{E(t["pt"])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!-- Strict CSP: external files only (no inline script/style), no third parties, no frames -->
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#000000">
<title>{E(t["en"])}</title>
<meta name="description" content="{E(page["lede"]["en"])} · {E(page["lede"]["pt"])}">
<meta name="author" content="Gerivan Costa dos Santos">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="gerivan.me">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{E(t["en"])}">
<meta property="og:description" content="{E(page["lede"]["en"])}">
<meta property="og:image" content="{SITE}og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/orbitron-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{A('/assets/css/site.css')}">
<link rel="stylesheet" href="{A('/assets/css/legal.css')}">
<script src="{A('/assets/js/prefs.js')}"></script>
<script src="{A('/assets/js/legal.js')}"></script>
</head>
<body class="legal">
<a class="skip" href="#main">{bi({"en": ui_en["skip"], "pt": ui_pt["skip"]})}</a>

<header class="topbar">
  <div class="wrap tb-in">
    <a class="brand" id="lgHome" href="/" data-href-en="/" data-href-pt="/index-pt.html" aria-label="gerivan.me">{BRAND_SVG}<span>GERIVAN<em>.ME</em></span></a>
    <nav class="tb-nav lg-nav" aria-label="Legal"><ul>{nav}</ul></nav>
    <div class="tb-act">
      {lang_switch("lg-switch-top")}
      <button class="ibtn" id="themeBtn" type="button" title="{E(ui_en["theme"])}"><span aria-hidden="true" class="th-i"></span><span class="sr">{bi({"en": ui_en["theme"], "pt": ui_pt["theme"]})}</span></button>
    </div>
  </div>
  <div class="prog" id="prog"></div>
</header>

<main id="main" class="wrap lg-main" tabindex="-1">
  <div class="lg-langbar frame">
    <p><span class="lg-globe" aria-hidden="true">🌐</span> {bi({"en": ui_en["lang_label"], "pt": ui_pt["lang_label"]})}</p>
    {lang_switch("lg-switch-big")}
  </div>
  <p class="lg-nojs">{E(ui_en["nojs"])} · <span lang="pt-BR">{E(ui_pt["nojs"])}</span></p>
{article(page, "en")}
{article(page, "pt")}
</main>

<footer class="foot lg-foot">
  <div class="wrap">
    <div class="lg-foot-in">
      <div><h2 class="foot-h">{bi({"en": ui_en["related"], "pt": ui_pt["related"]})}</h2><ul class="lg-related">{related}</ul></div>
      <div class="lg-foot-btns"><a class="btn" id="lgHome2" href="/" data-href-en="/" data-href-pt="/index-pt.html">← {bi({"en": ui_en["home"], "pt": ui_pt["home"]})}</a></div>
    </div>
    <p class="foot-orbit">🛰️ {bi(orbit)}</p>
    <p class="foot-copy">© 2022-2027 STRUCTURA · GERIVAN COSTA DOS SANTOS · {bi({"en": ui_en["rights"].upper(), "pt": ui_pt["rights"].upper()})}</p>
  </div>
  <a class="totop" href="#main" aria-label="{E(ui_en["top"])}">︿</a>
</footer>
</body>
</html>
'''


def main():
    global OUTDIR
    if len(sys.argv) > 1:
        OUTDIR = os.path.join(ROOT, sys.argv[1])
    for page in L.PAGES:
        out = render(page)
        sitekit.check_csp_clean(out, page["file"])
        with open(os.path.join(OUTDIR, page["file"]), "w", encoding="utf-8", newline="\n") as f:
            f.write(out)
        print(f"✓ {page['file']:<22} {len(out):>7,} bytes")


if __name__ == "__main__":
    sys.exit(main())
