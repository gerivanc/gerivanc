#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerivan.me — static site generator (zero dependencies, Python 3.8+)

    python3 build_site.py            -> docs/        (regular site)
    python3 build_site.py --natal    -> docs-natal/  (Christmas edition: lights,
                                                      countdown, 12 security gifts, Matrix)

  Options
    --offline     do not call the GitHub API; reuse content/gh-snapshot.json (CI, reproducible builds)
    --out DIR     write the pages into DIR (which must already hold the assets) instead of
                  docs/ or docs-natal/ — used by check_build.py to compare against docs/

Reads  content/en.json  and  content/pt.json  and writes
docs/index.html (English) and docs/index-pt.html (Portuguese).

Edit the texts in content/*.json, never the generated HTML.
CSS lives in docs/assets/css/site.css, JavaScript in docs/assets/js/site.js.
The pages carry a strict Content-Security-Policy: no inline script,
no inline style, fonts self-hosted, only a few image hosts allowed.
"""
import argparse
import json
import os
import re
import shutil
import sys

import sitekit
from langs import LANGS, alternates, foot_list, menu
from sitekit import E

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
SITE = "https://gerivan.me/"
OUTDIR = OUT          # where the current build writes (set in main)
OFFLINE = False
KOMAREV_W = sitekit.remote_badge_size("https://komarev.com/ghpvc/?username=gerivanc&style=for-the-badge")[0]
SECURITY_TXT_EXPIRES = "2027-12-04T23:59:59Z"   # RFC 9116: renew before this date (tests warn 30 days ahead)

CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; "
       "img-src 'self' data: https://img.shields.io https://komarev.com https://github-readme-activity-graph.vercel.app "
       "https://streak-stats.demolab.com https://github-profile-summary-cards.vercel.app; "
       "connect-src 'self' https://api.github.com; manifest-src 'self'; base-uri 'none'; form-action 'none'; "
       "object-src 'none'; upgrade-insecure-requests")

EXT = ' target="_blank" rel="noopener noreferrer"'


def A(rel):
    """Asset URL with a content-hash version: '/assets/css/site.css' -> '/assets/css/site.css?v=1a2b3c4d5e'."""
    return sitekit.asset(OUTDIR, rel)


def badge_img(b):
    """Static shields.io badges are rendered locally (no third-party request); live ones stay remote."""
    if sitekit.is_static_shield(b["src"]):
        src, w, h = sitekit.local_badge(b["src"], OUTDIR)
        return f'<img src="{E(src)}" alt="{E(b["alt"])}" loading="lazy" decoding="async" width="{w}" height="{h}">'
    size = sitekit.remote_badge_size(b["src"])
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ' height="28"'
    return f'<img src="{E(b["src"])}" alt="{E(b["alt"])}" loading="lazy" decoding="async"{dims}>'


def ext(href):
    return EXT if href.startswith("http") else ""


def split_emoji(text):
    """'🛰️ Open the satellite' -> ('🛰️', 'Open the satellite')"""
    m = re.match(r"^(\S+)\s+(.*)$", text)
    if m and not re.match(r"[A-Za-zÀ-ÿ0-9]", m.group(1)):
        return m.group(1), m.group(2)
    return "", text


def tag(label, cls=""):
    return f'<p class="tag {cls}"><span>{E(label)}</span></p>'


def echo(word):
    return f'<div class="echo" aria-hidden="true"><span>{E(word)}</span><span>{E(word)}</span><span>{E(word)}</span></div>'


def section_head(u, key, h_html, extra=""):
    return (f'<header class="sec-head">{echo(u[key + "_echo"])}{tag(u[key + "_tag"])}'
            f'<h2 class="sec-title" id="{key}-title">{h_html}</h2>{extra}</header>')


# --------------------------------------------------------------------------- HUD visuals (one per project)
def hud(pid, u):
    if pid == "salveai":
        return f'''<div class="hud-cal" data-hud="cal" data-months="{E(','.join(u['cal_months']))}" data-days="{E(','.join(u['cal_days']))}">
  <div class="cal-rings" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
  <div class="cal-sheet"><div class="cal-month">{E(u['cal_months'][11])} · 2026</div><div class="cal-day">14</div><div class="cal-wd">{E(u['cal_days'][1])}</div>
  <div class="cal-ev"><span class="cal-dot"></span>{E(u['cal_event'])}</div></div>
  <div class="cal-sheet cal-tear" aria-hidden="true"><div class="cal-month">&nbsp;</div><div class="cal-day">13</div></div>
  <div class="cal-ok">{E(u['cal_sent'])}</div></div>'''
    if pid == "calcdirect":
        calc_keys = ["C", "( )", "%", "÷", "7", "8", "9", "×", "4", "5", "6", "−", "1", "2", "3", "+", "0", "00", ",", "="]
        keys = "".join('<span class="cl-eq">=</span>' if k == "=" else f"<span>{k}</span>" for k in calc_keys)
        return f'''<div class="hud-calc" data-hud="calc"><div class="cl-screen"><span class="cl-exp">200 + 10%</span><span class="cl-res">220</span></div>
  <div class="cl-keys" aria-hidden="true">{keys}</div><div class="cl-cap">{E(u['calc_cap'])}</div></div>'''
    if pid == "zapdirect":
        return f'''<div class="hud-zap" data-hud="zap"><div class="zp-in"><b>☎</b><span>(66) 99987-77-99</span></div>
  <div class="zp-arrow" aria-hidden="true">↓</div>
  <div class="zp-out"><span class="zp-dot"></span><span>wa.me/5566999877799</span></div>
  <div class="zp-ok">{E(u['zap_ok'])}</div><div class="zp-cap">{E(u['zap_cap'])}</div></div>'''
    if pid == "txt-mag":
        first, rest = (u["mag_line"].split(" ", 1) + [""])[:2]
        return f'''<div class="hud-mag" data-hud="mag"><div class="mg-row"><b>A</b><span>{E(u['mag_line'])}</span></div>
  <div class="mg-row mg-b"><b>B</b><span>{E(first)} <i class="mg-zw">▪</i>{E(rest)}<i class="mg-zw mg-tag">▪×74</i></span></div>
  <div class="mg-cap">{E(u['mag_lbl'])}</div><pre class="mg-out">👁 tags → "{E(u['mag_hidden'])}"</pre></div>'''
    if pid == "domain-xray":
        labels = ["DNS", "RDAP", "BGP", "GeoIP", "CT", "WebCrypto"]
        lab = "".join(f'<span class="rx-l rx-l{i}">{l}</span>' for i, l in enumerate(labels))
        return f'''<div class="hud-radar" data-hud="radar"><div class="rx-disc"><div class="rx-sweep"></div>
  <i class="rx-blip b1"></i><i class="rx-blip b2"></i><i class="rx-blip b3"></i><i class="rx-blip b4"></i>
  <div class="rx-core"><b>A+</b><small>99/100</small></div></div>{lab}<div class="rx-cap">{E(u['xray_grade'])}</div></div>'''
    if pid == "mta-sts":
        rings = "".join(f'<i class="tn-r r{i}"></i>' for i in range(8))
        return f'''<div class="hud-tunnel" data-hud="tunnel"><div class="tn-stage">{rings}<span class="tn-mail">✉</span><span class="tn-lock">🔐</span></div>
  <div class="tn-cap">{E(u['tunnel_lbl'])}</div><pre class="tn-pol">version: STSv1
mode: enforce
mx: mail.protonmail.ch
mx: mailsec.protonmail.ch</pre></div>'''
    if pid == "xphrase":
        return '''<div class="hud-xp" data-hud="xphrase"><div class="xp-row"><b>PT</b><span data-xp="Toda grande descoberta começa com uma pergunta."></span></div>
  <div class="xp-row"><b>EN</b><span data-xp="Every great discovery begins with a question."></span></div>
  <div class="xp-row"><b>DE</b><span data-xp="Jede große Entdeckung beginnt mit einer Frage."></span></div>
  <div class="xp-meter"><span>16.75</span> bits / sentence · <span>80+</span> bits XPhrase style</div></div>'''
    if pid == "dnapass":
        return f'''<div class="hud-dna" data-hud="dna"><canvas class="dna-cv" width="520" height="300" aria-hidden="true"></canvas>
  <div class="dna-out" aria-hidden="true"><span class="dna-pw">ACGT-</span></div><div class="dna-cap">{E(u['helix_lbl'])}</div></div>'''
    if pid == "entropy-web":
        return f'''<div class="hud-gen" data-hud="gen" data-bits="{E(u['gen_bits'])}" data-symbols="{E(u['gen_symbols'])}">
  <div class="gen-out" aria-live="polite"><code class="gen-pw">—</code></div>
  <div class="gen-meter"><i class="gen-bar"></i></div>
  <div class="gen-read"><b class="gen-bits">0.00</b> {E(u['gen_bits'])} · <span class="gen-n">91</span> {E(u['gen_symbols'])}</div>
  <div class="gen-ctl"><label>{E(u['gen_len'])} <output class="gen-lv">24</output>
  <input class="gen-len" type="range" min="15" max="128" value="24" aria-label="{E(u['gen_len'])}"></label>
  <button type="button" class="btn btn-sm gen-go">⚡ {E(u['gen_btn'])}</button><button type="button" class="btn btn-sm btn-ghost gen-cp">📋 {E(u['gen_copy'])}</button></div>
  <p class="gen-note">{E(u['gen_note'])}</p></div>'''
    if pid == "entropy-cli":
        return '''<div class="hud-term" data-hud="cli"><div class="term-bar"><i></i><i></i><i></i><span>bash — entropy</span></div>
  <pre class="cli-out" aria-hidden="true"></pre></div>'''
    if pid == "neural-network":
        return '''<div class="hud-nn" data-hud="nn"><canvas class="nn-cv" width="560" height="320" aria-hidden="true"></canvas>
  <div class="nn-read"><span>epoch <b class="nn-ep">0</b></span><span>loss <b class="nn-loss">1.000</b></span><span>acc <b class="nn-acc">0%</b></span></div>
  <div class="nn-ctl"><button type="button" class="btn btn-sm nn-go"></button><button type="button" class="btn btn-sm btn-ghost nn-reset"></button></div></div>'''
    return ""


def project(p, idx, total, u, flip):
    num = f"{idx:02d}"
    chips = "".join(f'<li>{E(c)}</li>' for c in p["chips"])
    flow = "".join(f'<li><span>{E(s)}</span></li>' for s in p["flow"])
    hls = "".join(f"<li>{h}</li>" for h in p["hl"])
    desc = "".join(f"<p>{d}</p>" for d in p["desc"])
    badges = "".join(
        f'<a href="{E(b["href"])}"{EXT}>{badge_img(b)}</a>' for b in p["badges"])
    btns = ""
    for b in p["btns"]:
        ico, txt = split_emoji(b["text"])
        cls = "btn btn-ghost" if b["sec"] else "btn"
        btns += f'<a class="{cls}" href="{E(b["href"])}"{ext(b["href"])}><span aria-hidden="true">{E(ico)}</span>{E(txt)}</a>'
    is_new = "🆕" in p["date"]
    date = p["date"].replace("🆕", "").strip()
    sample = ""
    if p.get("sample"):
        sample = f'<figure class="glance"><figcaption>{E(p["sample_label"])}</figcaption><pre><code>{E(p["sample"])}</code></pre></figure>'
    h4a, h4b = (p["h4"] + ["", ""])[:2]
    extra_btns = ""
    if p["id"] == "neural-network" and p.get("extra"):
        extra_btns = f' data-go="{E(p["extra"][0])}" data-reset="{E(p["extra"][1])}"'
    return f'''
<article class="pj reveal{' flip' if flip else ''}" id="{E(p['id'])}" aria-labelledby="{E(p['id'])}-h"{extra_btns}>
  <div class="pj-num" aria-hidden="true"><b>{num}</b><span>/ {total:02d}</span></div>
  <div class="pj-body">
    <div class="pj-top"><span class="pj-ico" aria-hidden="true">{E(p['icon'])}</span>
      <p class="pj-date">{'<span class="new">' + E(u['new']) + '</span>' if is_new else ''}{E(date)}</p></div>
    <h3 id="{E(p['id'])}-h">{E(p['title'])}</h3>
    <p class="pj-lede">{E(p['tagline'])}</p>
    <ul class="chips" aria-label="Stack">{chips}</ul>
    {desc}
    <h4>{E(h4a)}</h4><ol class="flow">{flow}</ol>
    <h4>{E(h4b)}</h4><ul class="hl">{hls}</ul>
    {sample}
    <div class="pj-btns">{btns}</div>
    <div class="badges" aria-label="{E(u['telemetry'])}"><span class="badges-lbl">{E(u['telemetry'])}</span>{badges}</div>
    <blockquote class="pj-quote"><p>{E(p['quote'])}</p></blockquote>
  </div>
  <div class="pj-hud"><div class="frame hud-frame"><span class="hud-lbl" aria-hidden="true">{E(u['hud_label'])} · {num}</span>{hud(p['id'], u)}</div>
    <p class="vlabel" aria-hidden="true">{E(p['title'])}</p></div>
</article>'''


# --------------------------------------------------------------------------- ASUS-inspired blocks
def asus_blocks(lang, d):
    """Spec band (#spec), Before × After comparison (#compare) and numbered references (#refs)."""
    u = d["ui"]
    order = [r["id"] for r in d["refs"]]
    num = {rid: i + 1 for i, rid in enumerate(order)}
    first = {}

    def cite(ids):
        out = ""
        for rid in ids:
            n = num[rid]
            anchor = "" if rid in first else f' id="cite-{rid}"'
            first.setdefault(rid, True)
            out += f'<sup class="fn"><a href="#ref-{rid}"{anchor} aria-label="{E(u["refs_tag"])} {n}">[{n}]</a></sup>'
        return out

    loc = LANGS[lang]["num"]
    def fmt(n):
        return f"{n:,}".replace(",", LANGS[lang]["sep"])

    tiles = ""
    for s in d["spec"]:
        tiles += (f'<li><a class="frame spec-i" href="#{E(s["pid"])}"><span class="spec-h">{E(s["tag"])}</span>'
                  f'<span class="spec-n"><b class="count" data-to="{s["n"]}" data-loc="{loc}">{fmt(s["n"])}</b><small>{E(s["unit"])}</small></span>'
                  f'<span class="spec-t">{E(s["cap"])}</span><span class="spec-go">{E(s["plabel"])} →</span></a>{cite(s["refs"])}</li>')
    spec = (f'<section class="sec reveal" id="spec" aria-labelledby="spec-title"><div class="wrap">'
            f'{section_head(u, "spec", E(u["spec_h"]), chr(60) + "p class=" + chr(34) + "sec-intro" + chr(34) + ">" + E(u["spec_intro"]) + "</p>")}'
            f'<ul class="spec">{tiles}</ul></div></section>')

    tabs, panels = "", ""
    for i, c in enumerate(d["compare"]):
        sel = "true" if i == 0 else "false"
        tabs += (f'<button type="button" role="tab" class="cmp-tab" id="cmpt-{c["key"]}" aria-controls="cmpp-{c["key"]}" '
                 f'aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{E(c["tab"])}</button>')
        def side(cls, tag_, lbl, sub, score, col):
            rows = "".join(f'<li><span class="cmp-k">{E(r[0])}</span><span class="cmp-v">{E(r[col])}</span></li>' for r in c["rows"])
            return (f'<div class="cmp-side {cls}"><div class="cmp-in"><p class="cmp-badge">{E(tag_)}</p><p class="cmp-lbl">{E(lbl)}</p>'
                    f'<p class="cmp-sub">{E(sub)}</p><ul class="cmp-rows">{rows}</ul><p class="cmp-score">{E(score)}</p></div></div>')
        hidden = "" if i == 0 else " hidden"
        gid, glabel = c["go"]
        panels += (f'<div class="cmp-panel" role="tabpanel" id="cmpp-{c["key"]}" aria-labelledby="cmpt-{c["key"]}"{hidden}>'
                   f'<div class="cmp-stage frame">'
                   f'{side("cmp-a", u["cmp_before"], c["a_lbl"], c["a_sub"], c["a_score"], 1)}'
                   f'{side("cmp-b", u["cmp_after"], c["b_lbl"], c["b_sub"], c["b_score"], 2)}'
                   f'<div class="cmp-handle" aria-hidden="true"><span>⟷</span></div></div>'
                   f'<input class="cmp-range" type="range" min="0" max="100" value="50" step="1" aria-label="{E(u["cmp_range"])}">'
                   f'<p class="cmp-foot">{cite(c["refs"])} <a class="cmp-go" href="#{E(gid)}">{E(glabel)} →</a></p></div>')
    compare = (f'<section class="sec reveal" id="compare" aria-labelledby="cmp-title"><div class="wrap">'
               f'{section_head(u, "cmp", E(u["cmp_h"]), chr(60) + "p class=" + chr(34) + "sec-intro" + chr(34) + ">" + E(u["cmp_intro"]) + "</p>")}'
               f'<div class="cmp" data-cmp><div class="cmp-tabs" role="tablist" aria-label="{E(u["cmp_tabs_label"])}">{tabs}</div>{panels}</div>'
               f'</div></section>')

    items = ""
    for r in d["refs"]:
        rid = r["id"]
        back = f' <a class="fn-back" href="#cite-{rid}" aria-label="{E(u["refs_back"])}">↩</a>' if rid in first else ""
        items += (f'<li id="ref-{rid}">{r["text"]} {E(u["refs_link"])}{LANGS[lang]["colon"]} '
                  f'<a href="{E(r["url"])}"{EXT}>{E(r["url"])}</a>.{back}</li>')
    refs = (f'<section class="sec reveal" id="refs" aria-labelledby="refs-title"><div class="wrap">'
            f'{section_head(u, "refs", E(u["refs_h"]), chr(60) + "p class=" + chr(34) + "sec-intro" + chr(34) + ">" + E(u["refs_intro"]) + "</p>")}'
            f'<details class="refs frame" open><summary>{E(u["refs_open"])} ({len(d["refs"])})</summary><ol class="refs-list">{items}</ol></details>'
            f'</div></section>')
    return spec, compare, refs


# --------------------------------------------------------------------------- cipher lab (DE: Enigma I · FR: Vigenère)
def cipher_lab(u, x):
    """Optional section (content/<lang>.json -> "lab"): a working historic cipher with its key strength
    measured against the 75-bit minimum used across the site. Runs only in the visitor's browser."""
    sel = lambda name, label, opts, cur: (
        f'<label class="ci-f"><span>{E(label)}</span><select data-ci="{name}">'
        + "".join(f'<option{" selected" if o == cur else ""}>{o}</option>' for o in opts) + "</select></label>")
    AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    btns = "".join(f'<button type="button" class="btn btn-sm{" btn-ghost" if i else ""}" data-act="{a}">{E(t)}</button>' for i, (a, t) in enumerate(x["btns"]))
    if x["kind"] == "enigma":
        rot = "".join(sel(f"r{i}", l, ("I", "II", "III", "IV", "V"), ("I", "II", "III")[i]) for i, l in enumerate(x["rotors"]))
        pos = "".join(sel(f"p{i}", l, AZ, "A") for i, l in enumerate(x["starts"]))
        rows = ("QWERTZUIO", "ASDFGHJK", "PYXCVBNML")
        lamps = "".join("<p>" + "".join(f'<i data-l="{c}">{c}</i>' for c in r_) + "</p>" for r_ in rows)
        keys = "".join("<p>" + "".join(f'<button type="button" data-k="{c}">{c}</button>' for c in r_) + "</p>" for r_ in rows)
        rig = (f'<div class="ci-set">{rot}{pos}<label class="ci-f ci-w"><span>{E(x["plug"])}</span><input data-ci="plug" value="AQ EP" maxlength="40" spellcheck="false" autocomplete="off" autocapitalize="characters"></label></div>'
               f'<p class="ci-win" aria-hidden="true"><b data-w="0">A</b><b data-w="1">A</b><b data-w="2">A</b></p>'
               f'<div class="ci-lamps" aria-hidden="true">{lamps}</div><div class="ci-keys" role="group" aria-label="{E(x["keys_label"])}">{keys}</div>')
    else:
        rig = (f'<div class="ci-set"><label class="ci-f ci-w"><span>{E(x["key"])}</span><input data-ci="key" value="{E(x["key_value"])}" maxlength="64" spellcheck="false" autocomplete="off" autocapitalize="characters"></label></div>'
               f'<div class="ci-rows frame" aria-hidden="true">' + "".join(f'<p><span>{E(t)}</span><b data-row="{i}"></b></p>' for i, t in enumerate(x["rows"])) + "</div>")
    bars = "".join(f'<li><span>{E(t)}</span><div><i data-bar="{i}"></i></div><b data-val="{i}">{E(v)}</b></li>' for i, (t, v) in enumerate(x["bars"]))
    facts = "".join(f"<li>{t}</li>" for t in x["facts"])
    head = section_head(dict(x), "cipher", E(x["h"]), f'<p class="sec-intro">{x["intro"]}</p>')
    html_ = f'''
<section class="sec reveal" id="cipher" aria-labelledby="cipher-title">
  <div class="wrap">
    {head}
    <div class="cipher" data-cipher="{x["kind"]}" data-t=\'{E(json.dumps(x["js"], ensure_ascii=False))}\'>
      <div class="frame ci-rig">{rig}</div>
      <div class="ci-side">
        <label class="ci-f"><span>{E(x["in"])}</span><textarea data-ci="in" rows="3" maxlength="400" spellcheck="false" autocomplete="off">{E(x["sample"])}</textarea></label>
        <div class="ci-f"><span>{E(x["out"])}</span><output class="ci-out" data-ci="out" aria-live="polite">{E(x["sample_out"])}</output></div>
        <div class="ci-btns">{btns}</div>
        <p class="note ci-msg" role="status"></p>
        <h3 class="h3c">{E(x["bars_h"])}</h3>
        <ul class="ci-bars">{bars}</ul>
      </div>
    </div>
    <ul class="hl ci-facts">{facts}</ul>
    <p class="note dim">{E(x["note"])}</p>
  </div>
</section>
'''
    head_ = f'''
<link rel="stylesheet" href="{A('/assets/css/cipher.css')}">
<script src="{A('/assets/js/cipher.js')}" defer></script>'''
    return html_, head_


# --------------------------------------------------------------------------- GitHub numbers snapshot
SNAP_FILE = os.path.join(ROOT, "content", "gh-snapshot.json")


def gh_snapshot():
    """Numbers baked into the page so the stats always show, even when the visitor's
    GitHub API quota (60 requests/hour per IP) is used up. Refreshed on every build;
    if the API cannot be reached, the last stored snapshot is used."""
    import datetime
    import urllib.request
    with open(SNAP_FILE, encoding="utf-8") as f:
        snap = json.load(f)
    if OFFLINE:
        print(f"• GitHub snapshot kept from {snap['date']} (--offline)")
        return snap
    try:
        def get(url):
            req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "gerivan.me-build"})
            with urllib.request.urlopen(req, timeout=8) as r:
                return json.load(r)
        u = get("https://api.github.com/users/gerivanc")
        repos = get("https://api.github.com/users/gerivanc/repos?per_page=100&type=owner")
        snap = {"public_repos": u["public_repos"], "stars": sum(r["stargazers_count"] for r in repos if not r["fork"]),
                "followers": u["followers"], "since": int(u["created_at"][:4]), "date": datetime.date.today().isoformat()}
        with open(SNAP_FILE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(snap, f, indent=2)
            f.write("\n")
        print(f"✓ GitHub snapshot refreshed ({snap['date']})")
    except Exception as e:  # offline build: keep the last snapshot
        print(f"• GitHub snapshot kept from {snap['date']} ({type(e).__name__})")
    return snap


SNAP = None
PWA = None


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    if lang in ("pt", "fr"):
        return f"{d:02d}/{m:02d}/{y}"
    if lang == "de":
        return f"{d:02d}.{m:02d}.{y}"
    return ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][m - 1] + f" {d}, {y}"


def pwa_card(lang):
    """Top install card (PWA). Texts for every language; the visitor picks one on the card."""
    p = PWA[lang]
    langs = "".join(f'<button type="button" data-pl="{l}" data-url="/{x["path"]}" data-hl="{x["tag"]}" title="{x["name"]}" aria-pressed="{"true" if l == lang else "false"}">{l.upper()}</button>' for l, x in LANGS.items())
    return f"""<div class="pwa frame" id="pwa" role="dialog" aria-modal="false" aria-labelledby="pwaT" aria-describedby="pwaP" hidden data-page-lang="{lang}" data-pwa='{E(json.dumps(PWA, ensure_ascii=False))}'>
  <div class="pwa-top">
    <span class="pwa-logo" aria-hidden="true"><svg viewBox="0 0 512 512"><path class="b-f" d="M60 14H404L498 108V452L452 498H108L14 404V60Z"/><path class="b-g" d="M352 172L324 144H188L144 188V324L188 368H324L368 324V262H262"/></svg></span>
    <div class="pwa-langs" role="group" aria-label="{E(p["lang_label"])}">{langs}</div>
    <button type="button" class="pwa-x" id="pwaX" aria-label="{E(p["close"])}">✕</button>
  </div>
  <p class="pwa-t" id="pwaT">{E(p["title"])}</p>
  <p class="pwa-p" id="pwaP">{E(p["text"])}</p>
  <ul class="pwa-perks">{"".join(f"<li>{E(x)}</li>" for x in p["perks"])}</ul>
  <p class="pwa-q">{E(p["question"])}</p>
  <p class="pwa-ios" hidden>{E(p["ios"])}</p>
  <div class="pwa-btns"><button type="button" class="btn" id="pwaYes">{E(p["yes"])}</button><button type="button" class="btn btn-ghost" id="pwaNo">{E(p["no"])}</button></div>
</div>"""



def json_ld_graph(lang, d, order, P):
    """schema.org graph: the person, the website and one SoftwareSourceCode node per project."""
    person_id, site_id = SITE + "#person", SITE + "#website"
    graph = [
        {"@type": "Person", "@id": person_id, "name": "Gerivan Costa dos Santos", "alternateName": "Gerivan Costa",
         "url": SITE, "email": "mailto:ask@gerivan.me", "image": SITE + "web-app-manifest-512x512.png",
         "jobTitle": "Developer · Cybersecurity", "address": {"@type": "PostalAddress", "addressCountry": "BR"},
         "sameAs": ["https://github.com/gerivanc", "https://isni.org/isni/0000000530651370"],
         "knowsAbout": ["Cybersecurity", "Password security", "Entropy", "Email authentication", "SPF", "DKIM", "DMARC",
                        "MTA-STS", "FIDO2", "Python", "C++", "JavaScript"]},
        {"@type": "WebSite", "@id": site_id, "url": SITE, "name": "gerivan.me", "inLanguage": [l["tag"] for l in LANGS.values()],
         "author": {"@id": person_id}},
    ]
    for pid in order:
        p = P[pid]
        hrefs = [b["href"] for b in p["btns"]]
        repo = next((h for h in hrefs if re.fullmatch(r"https://github\.com/gerivanc/[^/#?]+", h)), None)
        node = {"@type": "SoftwareSourceCode", "@id": SITE + LANGS[lang]["path"] + "#" + pid,
                "name": p["title"], "description": re.sub(r"<[^>]+>", "", p["tagline"]), "url": hrefs[0],
                "author": {"@id": person_id}, "inLanguage": d["ui"]["html_lang"],
                "keywords": ", ".join(p["chips"])}
        if repo:
            node["codeRepository"] = repo
        graph.append(node)
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")


def render(lang, d):
    u = d["ui"]
    spec_html, cmp_html, refs_html = asus_blocks(lang, d)
    P = {p["id"]: p for p in d["projects"]}
    order = [pid for o in d["orbits"] for pid in o["ids"]]
    total = len(order)

    # ---- orbit quick index (welcome)
    oidx = ""
    for o in d["orbits"]:
        items = ""
        for pid in o["ids"]:
            p = P[pid]
            b, techs = u["blurbs"][pid]
            new = f'<span class="new">{E(u["new"])}</span>' if "🆕" in p["date"] else ""
            items += (f'<li><a href="#{pid}"><span class="oi-ico" aria-hidden="true">{E(p["icon"])}</span>'
                      f'<span class="oi-t">{new}{E(p["title"])}</span><span class="oi-b">{E(b)}</span>'
                      f'<span class="oi-s">{E(techs)}</span></a></li>')
        oidx += (f'<div class="orbit-col"><h3 class="orbit-h"><span aria-hidden="true">{o["icon"]}</span> '
                 f'{E(u["orbit_word"])} · {E(u["orbits"][o["key"]])}</h3><ul>{items}</ul></div>')

    # ---- projects grouped by orbit
    projs, n = "", 0
    tabs = ""
    for o in d["orbits"]:
        first = o["ids"][0]
        tabs += f'<li><a href="#orbit-{o["key"]}" data-orbit="{o["key"]}"><span aria-hidden="true">{o["icon"]}</span>{E(u["orbits"][o["key"]])}</a></li>'
        projs += (f'<div class="orbit" id="orbit-{o["key"]}"><p class="orbit-tag tag"><span>{o["icon"]} {E(u["orbit_word"])} · '
                  f'{E(u["orbits"][o["key"]])}</span></p>')
        for pid in o["ids"]:
            n += 1
            projs += project(P[pid], n, total, u, flip=(n % 2 == 0))
        projs += "</div>"

    # ---- skills
    skills = "".join(
        f'<li><div class="sk-row"><span>{E(s)}</span><b>{v}%</b></div><div class="cells" data-v="{v}" role="img" aria-label="{E(s)}: {v}%">'
        + "<i></i>" * 25 + "</div></li>" for s, v in u["skills"])
    stack = "".join(f'<li data-c="{c}"><i aria-hidden="true"></i>{E(n_)}</li>' for n_, c in d["stack"])

    # ---- timeline
    tl = ""
    for i, t in enumerate(d["timeline"]):
        tl += (f'<li class="tl-item"><a class="frame tl-card" href="{E(t["link"])}"{EXT}>'
               f'<span class="tl-n" aria-hidden="true">{i + 1:02d}</span><span class="tl-ico" aria-hidden="true">{E(t["icon"])}</span>'
               f'<span class="tl-date">{E(t["date"])}</span><span class="tl-title">{E(t["title"])}</span>'
               f'<span class="tl-desc">{E(t["description"])}</span><span class="tl-go">{E(u["tl_open"])} ↗</span></a></li>')

    # ---- terminal
    T = d["terminal"]

    def lsrow(r):
        perm, ln, size, date, name, isdir = r
        return (f'<span class="t-perm">{E(perm)}</span> {E(ln):>2} user user {E(size):>6} {E(date)} '
                f'<span class="{"t-dir" if isdir else "t-file"}">{E(name)}</span>')
    term = (f'<span class="t-p">┌──(gerivan㉿building)-[~]</span>\n<span class="t-p">└─$</span> ls -la\ntotal 26648\n'
            + "\n".join(lsrow(r) for r in T["listing1"])
            + f'\n<span class="t-p">┌──(gerivan㉿building)-[~]</span>\n<span class="t-p">└─$</span> cd entropy-password-generator\n'
            + f'<span class="t-p">┌──(gerivan㉿building)-[~/entropy-password-generator]</span>\n<span class="t-p">└─$</span> ls -la\ntotal 136\n'
            + "\n".join(lsrow(r) for r in T["listing2"])
            + f'\n<span class="t-p">┌──(gerivan㉿building)-[~/entropy-password-generator]</span>\n<span class="t-p">└─$</span> <span class="t-type" id="termType"></span><span class="caret"></span>')
    tstatus = "".join(f'<li><span>{E(a)}</span><b>{E(b)}</b></li>' for a, b in u["term_status"])

    # ---- hero
    words = "".join(f'<span class="hw hw{i}">{E(w)}</span>' for i, w in enumerate(u["hero_words"]))
    stats = "".join(f'<li><b class="count" data-to="{E(a)}">{E(a)}</b><span>{E(b)}</span></li>' for a, b in u["stats"])
    nav = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in u["nav"])
    aware_li = "".join(f"<li>{E(x)}</li>" for x in u["aware_li"])
    focus = "".join(f"<li>{E(x)}</li>" for x in u["focus"])
    citems = "".join(f'<li><span class="ci-ico" aria-hidden="true">{a}</span><span class="ci-k">{E(b)}</span><span class="ci-v">{c}</span></li>' for a, b, c in u["contact_items"])
    cbtns = "".join(f'<a class="btn{" btn-ghost" if i else ""}" href="{E(h)}"{ext(h)}>{E(t)}</a>' for i, (h, t) in enumerate(u["contact_btns"]))
    legal = "".join(f'<li><a href="{E(h)}">{E(t)}</a></li>' for h, t in u["legal"])
    axw = "".join(f'<span class="ax-w" data-w="{E(w)}">{E(w)}</span>' for w in u["axon_words"])
    axb = "".join(f'<button type="button" class="btn btn-sm{" btn-ghost" if i else ""}" data-ax="{i}">{E(b)}</button>' for i, b in enumerate(u["axon_btns"]))
    axm = "".join(f'<li><span>{E(m)}</span><div class="ax-bar"><i data-axm="{i}"></i></div><b data-axv="{i}">0%</b></li>' for i, m in enumerate(u["axon_meters"]))

    sections_rail = [("top", "Gerivan"), ("welcome", u["welcome_tag"]), ("spec", u["spec_tag"]), ("awareness", u["aware_tag"]), ("projects", u["proj_tag"]), ("compare", u["cmp_tag"]),
                     *([("cipher", d["lab"]["cipher_tag"])] if "lab" in d else []),
                     ("skills", u["skills_tag"]), ("axon", u["axon_tag"]), ("timeline", u["tl_tag"]), ("terminal", u["term_tag"]),
                     ("stats", u["stats_tag"]), ("contact", u["contact_tag"]), ("refs", u["refs_tag"])]
    rail = "".join(f'<li><a href="#{k}" data-sec="{k}"><span class="rl">{E(l)}</span></a></li>' for k, l in sections_rail)

    json_ld = json_ld_graph(lang, d, order, P)

    L = LANGS[lang]
    canon = SITE + L["path"]
    og_img = SITE + L["og"]
    lab_html, lab_head = cipher_lab(u, d["lab"]) if "lab" in d else ("", "")

    return f'''<!DOCTYPE html>
<html lang="{u['html_lang']}" data-theme="dark" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!-- Strict CSP: external files only (no inline script/style), self-hosted fonts, read-only GitHub API -->
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#000000">
<title>{E(u['title'])}</title>
<meta name="description" content="{E(u['description'])}">
<meta name="author" content="Gerivan Costa dos Santos">
<link rel="canonical" href="{canon}">
{alternates(SITE)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="gerivan.me">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{E(u['title'])}">
<meta property="og:description" content="{E(u['description'])}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(u['title'])}">
<meta property="og:locale" content="{u['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(u['title'])}">
<meta name="twitter:description" content="{E(u['description'])}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta name="apple-mobile-web-app-title" content="gerivan.me">
<link rel="manifest" href="/{L["manifest"]}">
<link rel="preload" href="/fonts/orbitron-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{A('/assets/css/site.css')}">
<script src="{A('/assets/js/prefs.js')}"></script>
<script src="{A('/assets/js/site.js')}" defer></script>{lab_head}
<script type="application/ld+json">{json_ld}</script>
</head>
<body>
<a class="skip" href="#main">{E(u['skip'])}</a>
<canvas id="fx" aria-hidden="true"></canvas>
<div class="scan" aria-hidden="true"></div>

<div id="boot" aria-hidden="true" data-lines='{E(json.dumps(u["boot_lines"], ensure_ascii=False))}'>
  <div class="door l"></div><div class="door r"></div><div class="seam"></div>
  <div class="boot-in"><svg class="boot-g" viewBox="0 0 512 512"><path class="bg-frame" d="M60 14H404L498 108V452L452 498H108L14 404V60Z"/><path class="bg-g" d="M352 172L324 144H188L144 188V324L188 368H324L368 324V262H262"/></svg>
  <pre id="bootLog"></pre></div>
  <p class="boot-skip">{E(u['boot_skip'])}</p>
</div>

<header class="topbar">
  <div class="wrap tb-in">
    <a class="brand" href="#top" aria-label="gerivan.me"><svg viewBox="0 0 512 512" aria-hidden="true"><path class="b-f" d="M60 14H404L498 108V452L452 498H108L14 404V60Z"/><path class="b-g" d="M352 172L324 144H188L144 188V324L188 368H324L368 324V262H262"/></svg><span>GERIVAN<em>.ME</em></span></a>
    <a class="tb-views" href="https://github.com/gerivanc"{EXT} title="{E(u['summary_alt'][3])}"><img src="https://komarev.com/ghpvc/?username=gerivanc&amp;style=for-the-badge&amp;color=3ee6ff&amp;labelColor=000000" alt="{E(u['summary_alt'][3])}" decoding="async" width="{KOMAREV_W}" height="28"></a>
    <nav class="tb-nav" aria-label="{E(u['rail_label'])}"><ul>{nav}</ul></nav>
    <div class="tb-act">
      {menu(lang, E(PWA[lang]["lang_label"]))}
      <button class="ibtn" id="a11yBtn" type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="a11y" title="{E(u['a11y_btn'])}"><span aria-hidden="true">Aa</span><span class="sr">{E(u['a11y_btn'])}</span></button>
      <button class="ibtn" id="themeBtn" type="button" title="{E(u['theme_btn'])}"><span aria-hidden="true" class="th-i"></span><span class="sr">{E(u['theme_btn'])}</span></button>
      <button class="ibtn" id="installBtn" type="button" hidden title="{E(u['install_btn'])}"><span aria-hidden="true">⤓</span><span class="sr">{E(u['install_btn'])}</span></button>
    </div>
  </div>
  <div class="prog" id="prog"></div>
</header>

{pwa_card(lang)}

<div class="a11y frame" id="a11y" role="dialog" aria-modal="false" aria-labelledby="a11yT" hidden>
  <p class="a11y-t" id="a11yT">{E(u['a11y_title'])}</p>
  <div class="a11y-row"><span>{E(u['a11y_text'])}</span><div class="seg" data-pref="fs"><button type="button" data-v="1">A</button><button type="button" data-v="2">A+</button><button type="button" data-v="3">A++</button></div></div>
  <div class="a11y-row"><span>{E(u['a11y_motion'])}</span><div class="seg" data-pref="motion"><button type="button" data-v="on">{E(u['a11y_on'])}</button><button type="button" data-v="off">{E(u['a11y_off'])}</button></div></div>
  <div class="a11y-row"><span>{E(u['a11y_theme'])}</span><div class="seg" data-pref="theme"><button type="button" data-v="dark">{E(u['a11y_dark'])}</button><button type="button" data-v="light">{E(u['a11y_light'])}</button></div></div>
  <div class="a11y-row"><span>{E(u['a11y_contrast'])}</span><div class="seg" data-pref="contrast"><button type="button" data-v="normal">{E(u['a11y_normal'])}</button><button type="button" data-v="high">{E(u['a11y_high'])}</button></div></div>
  <button type="button" class="btn btn-sm btn-ghost a11y-x" id="a11yX">{E(u['a11y_close'])}</button>
</div>

<nav class="rail" aria-label="{E(u['rail_label'])}"><a class="rail-up" href="#top" aria-label="{E(u['top'])}">︿</a><ol>{rail}</ol></nav>

<main id="main">

<section class="hero" id="top" aria-labelledby="hero-h">
  <canvas id="tunnel" aria-hidden="true"></canvas>
  <div class="hero-words" aria-hidden="true">{words}</div>
  <div class="hero-in wrap">
    <p class="eyebrow">{E(u['hero_eyebrow'])}</p>
    <h1 id="hero-h" class="hero-name"><span class="gl" data-t="{E(u['hero_name1'])}">{E(u['hero_name1'])}</span> <span class="gl n2" data-t="{E(u['hero_name2'])}">{E(u['hero_name2'])}</span></h1>
    <p class="hero-sub">{E(u['hero_sub'])}</p>
    <p class="hero-role">{u['hero_role']}</p>
    <p class="typer" aria-hidden="true" data-phrases='{E(json.dumps(u["typer"], ensure_ascii=False))}'><span class="tp-p">{u['typer_prefix']}</span> <span id="typer">{E(u['typer'][0])}</span><span class="caret"></span></p>
    <div class="hero-cta"><a class="btn btn-lg" href="#projects">{E(u['hero_cta1'])} <span aria-hidden="true">→</span></a><a class="btn btn-lg btn-ghost" href="https://github.com/gerivanc"{EXT}>{E(u['hero_cta2'])}</a></div>
    <ul class="hero-stats">{stats}</ul>
  </div>
  <a class="cue" href="#welcome" aria-hidden="true" tabindex="-1"><span>{E(u['scroll_cue'])}</span><i></i></a>
</section>

<section class="sec reveal" id="welcome" aria-labelledby="welcome-title">
  <div class="wrap">
    {section_head(u, 'welcome', E(u['welcome_h']))}
    <div class="welcome-grid">
      <blockquote class="big-quote frame"><p>{L['q'][0]}{E(u['welcome_quote'])}{L['q'][1]}</p></blockquote>
      <div class="prose"><p>{u['welcome_p1']}</p><p>{u['welcome_p2']}</p></div>
    </div>
    <div class="orbit-idx">{oidx}</div>
    <p class="star-note">{E(u['star_note'])}</p>
  </div>
</section>

{spec_html}

<section class="sec reveal" id="awareness" aria-labelledby="awareness-title">
  <div class="wrap">
    {section_head(u, 'aware', u['aware_q'])}
    <div class="aware-grid">
      <div class="frame aware-term" data-phrases='{E(json.dumps(u["aware_phrases"], ensure_ascii=False))}'>
        <div class="term-bar"><i></i><i></i><i></i><span>typing-animation.html</span></div>
        <p class="aw-line" aria-hidden="true"><span class="t-p">$</span> <span id="awType"></span><span class="caret"></span></p>
        <p class="aw-count"><b class="count" data-to="204">204</b> {E(u['aware_count'])} · EN · PT</p>
      </div>
      <div class="prose">
        <h3 class="h3c">🔒 {E(u['aware_h'])}</h3>
        <p>{u['aware_p1']}</p><p>{u['aware_p2']}</p>
        <ul class="hl">{aware_li}</ul>
        <div class="pj-btns"><a class="btn" href="https://gerivan.me/typing-animation.html">{E(u['aware_btn1'])}</a><a class="btn btn-ghost" href="https://github.com/gerivanc/gerivanc/blob/main/docs/typing-animation.html"{EXT}>{E(u['aware_btn2'])}</a></div>
        <p class="note">{u['aware_note']}</p>
        <p class="note dim">{E(u['aware_foot'])}</p>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="projects" aria-labelledby="proj-title">
  <div class="wrap">
    {section_head(u, 'proj', E(u['proj_h']), '<p class="sec-intro">' + u['proj_intro'] + '</p>')}
    <nav class="orbit-tabs" aria-label="{E(u['orbit_tabs_label'])}"><ul>{tabs}</ul></nav>
    {projs}
    <p class="star-note">{E(u['star_note'])}</p>
  </div>
</section>

{cmp_html}
{lab_html}
<section class="sec reveal" id="skills" aria-labelledby="skills-title">
  <div class="wrap">
    {section_head(u, 'skills', E(u['skills_h']))}
    <div class="skills-grid">
      <ul class="skills frame">{skills}</ul>
      <div class="frame stack-box"><p class="tag sm"><span>{E(u['skills_stack'])}</span></p><ul class="stack">{stack}</ul></div>
    </div>
  </div>
</section>

<section class="sec reveal" id="axon" aria-labelledby="axon-title">
  <div class="wrap">
    {section_head(u, 'axon', E(u['axon_h']), '<p class="sec-intro">' + E(u['axon_p']) + ' <a href="#neural-network">' + E(u['axon_cta']) + ' <span aria-hidden="true">→</span></a></p>')}
    <div class="axon frame" data-holo='{E(json.dumps(u["axon_holo"], ensure_ascii=False))}' data-idle="{E(u['axon_idle'])}" data-scr="{E(u['axon_scrambled'])}" data-rst="{E(u['axon_reset'])}">
      <div class="ax-screen"><canvas id="axCv" width="900" height="260" aria-hidden="true"></canvas>
        <p class="ax-init">{E(u['axon_init'])}</p><div class="ax-words">{axw}</div><p class="ax-holo" id="axHolo" role="status">{E(u['axon_idle'])}</p></div>
      <div class="ax-side"><p class="tag sm"><span>{E(u['axon_ctrl'])}</span></p><div class="ax-btns">{axb}</div><ul class="ax-meters">{axm}</ul></div>
    </div>
  </div>
</section>

<section class="sec reveal" id="timeline" aria-labelledby="tl-title">
  <div class="wrap">
    {section_head(u, 'tl', E(u['tl_h']))}
    <div class="tl-ctl"><button type="button" class="ibtn" id="tlPrev" aria-label="{E(u['tl_prev'])}">←</button><div class="tl-prog"><i id="tlBar"></i></div><button type="button" class="ibtn" id="tlNext" aria-label="{E(u['tl_next'])}">→</button></div>
    <ol class="tl" id="tlTrack" tabindex="0">{tl}</ol>
  </div>
</section>

<section class="sec reveal" id="terminal" aria-labelledby="term-title">
  <div class="wrap">
    {section_head(u, 'term', E(u['term_h']))}
    <div class="term-grid">
      <div class="frame term"><div class="term-bar"><i></i><i></i><i></i><span>gerivan@digital-universe:~</span></div><pre class="term-out" data-cmds='{E(json.dumps(T["commands"], ensure_ascii=False))}'>{term}</pre></div>
      <ul class="term-status frame">{tstatus}</ul>
    </div>
  </div>
</section>

<section class="sec reveal" id="stats" aria-labelledby="stats-title">
  <div class="wrap">
    {section_head(u, 'stats', E(u['stats_h']), '<p class="sec-intro">' + E(u['stats_p']) + '</p>')}
    <ul class="gh-live" id="ghLive" data-off="{E(u['stats_offline'])}" data-live="{E(u['stats_live_note'])}" data-snap="{E(u['stats_snap'].replace('{date}', fmt_date(SNAP['date'], lang)))}">
      <li class="frame"><b data-gh="public_repos">{SNAP['public_repos']}</b><span>{E(u['stats_live'][0])}</span></li>
      <li class="frame"><b data-gh="stars">{SNAP['stars']}</b><span>{E(u['stats_live'][1])}</span></li>
      <li class="frame"><b data-gh="followers">{SNAP['followers']}</b><span>{E(u['stats_live'][2])}</span></li>
      <li class="frame"><b data-gh="since">{SNAP['since']}</b><span>{E(u['stats_live'][3])}</span></li>
    </ul>
    <p class="note dim gh-note" id="ghNote">{E(u['stats_live_note'])}</p>
    <p class="note dim">{E(u['stats_repos_note'])}</p>
    <div class="graphs">
      <figure class="frame g-wide"><img src="https://github-readme-activity-graph.vercel.app/graph?username=gerivanc&amp;theme=react-dark&amp;bg_color=00000000&amp;color=5ce1ff&amp;line=3ee6ff&amp;point=ff2bd6&amp;area=true&amp;area_color=3ee6ff&amp;hide_border=true" alt="{E(u['graph_alt'][0])}" loading="lazy" decoding="async" width="1100" height="300"></figure>
      <figure class="frame"><img src="https://streak-stats.demolab.com/?user=gerivanc&amp;theme=dark&amp;hide_border=true&amp;background=00000000&amp;ring=3EE6FF&amp;fire=FF2BD6&amp;currStreakLabel=3EE6FF" alt="{E(u['graph_alt'][1])}" loading="lazy" decoding="async" width="495" height="195"></figure>
      <figure class="frame"><img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=gerivanc&amp;theme=github_dark" alt="{E(u['summary_alt'][1])}" loading="lazy" decoding="async" width="495" height="195"></figure>
    </div>
    <h3 class="h3c">🎯 {E(u['summary_h'])}</h3>
    <p class="sec-intro">{E(u['summary_p'])}</p>
    <div class="graphs">
      <figure class="frame g-wide"><img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gerivanc&amp;theme=github_dark" alt="{E(u['summary_alt'][0])}" loading="lazy" decoding="async" width="700" height="200"></figure>
      <figure class="frame"><img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=gerivanc&amp;utcOffset=-4&amp;theme=github_dark" alt="{E(u['summary_alt'][2])}" loading="lazy" decoding="async" width="495" height="195"></figure>
      <figure class="frame"><img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=gerivanc&amp;theme=github_dark" alt="{E(u['summary_alt'][4])}" loading="lazy" decoding="async" width="495" height="195"></figure>
    </div>
  </div>
</section>

<section class="sec reveal" id="contact" aria-labelledby="contact-title">
  <div class="wrap">
    {section_head(u, 'contact', E(u['contact_h']))}
    <div class="contact-grid">
      <div class="frame c-card"><h3>{E(u['contact_h1'])}</h3><ul class="c-list">{citems}</ul>
        <button type="button" class="btn btn-sm btn-ghost" id="copyMail" data-mail="ask@gerivan.me" data-ok="{E(u['copied'])}">📋 {E(u['copy_email'])}</button></div>
      <div class="frame c-card"><h3>{E(u['contact_h2'])}</h3><ul class="hl">{focus}</ul></div>
    </div>
    <div class="pj-btns center">{cbtns}</div>
  </div>
</section>

{refs_html}

</main>

<footer class="foot">
  <div class="wrap">
    <p class="foot-quote">{L['q'][0]}{E(u['foot_quote'])}{L['q'][1]}</p>
    <div class="foot-grid">
      <div><h2 class="foot-h">{E(u['lang_h'])}</h2><ul class="foot-lang">{foot_list(lang, E(u['lang_cur']))}</ul></div>
      <div><h2 class="foot-h">{E(u['license_h'])}</h2><p>{u['license_p']}</p><h2 class="foot-h">{E(u['ecosystem_h'])}</h2><p>{u['ecosystem_p']}</p></div>
      <nav aria-label="Legal"><ul class="foot-legal">{legal}</ul></nav>
    </div>
    <p class="foot-motto">{E(u['foot_motto'])}</p>
    <p class="foot-orbit">🛰️ {u['foot_orbit']}</p>
    <p class="foot-copy">© {E(u['copyright'])}</p>
    <p class="foot-keys">{u['keys']}</p>
  </div>
  <a class="totop" href="#top" aria-label="{E(u['top'])}">︿</a>
  <p class="toast" id="toast" role="status" aria-live="polite"></p>
</footer>
</body>
</html>
'''


# --------------------------------------------------------------------------- 🎄 Christmas edition (--natal)
def merge_xmas(lang, d):
    """Overlay content/xmas-<lang>.json on the regular content."""
    with open(os.path.join(ROOT, "content", f"xmas-{lang}.json"), encoding="utf-8") as f:
        x = json.load(f)
    u = d["ui"]
    for k, v in x["ui"].items():
        if k == "boot_extra":
            u["boot_lines"] = list(u["boot_lines"]) + [v]
        else:
            u[k] = v
    d["xmas"] = x["xmas"]
    return d


def xmas_section(u, x):
    def timer(tid, label):
        return (f'<div class="xm-timer" id="{tid}"><p class="xm-tl">{E(label)} <span class="xm-date"></span></p>'
                f'<div class="xm-clock" role="timer" aria-live="off"></div></div>')
    hints = "".join(f"<li>{E(h)}</li>" for h in x["matrix_hints"])
    data = E(json.dumps({k: x[k] for k in ("units", "unit1", "xmas_now", "ny_now", "locale", "tips", "gift", "next", "day", "gifts_title")}, ensure_ascii=False))
    return f"""<section class="sec reveal xm" id="xmas" aria-labelledby="xmas-title" data-xmas='{data}'>
<div class="wrap">
  <header class="sec-head">{echo(x["echo"])}{tag(x["tag"])}<h2 class="sec-title" id="xmas-title">{E(x["h"])}</h2><p class="sec-intro">{E(x["intro"])}</p></header>
  <div class="xm-grid">
    <div class="frame xm-card xm-count">
      <p class="xm-h">{E(x["cd_title"])}</p>
      {timer("xmTimerXmas", x["xmas"])}
      {timer("xmTimerNY", x["ny"])}
      <p class="xm-note">{E(x["local_time"])}</p>
    </div>
    <div class="frame xm-card xm-gifts">
      <p class="xm-h">{E(x["gifts_title"])}</p>
      <p class="xm-gi">{E(x["gifts_intro"])}</p>
      <div class="xm-box" aria-hidden="true"><span class="xm-lid"></span><span class="xm-body"></span><span class="xm-ribbon"></span></div>
      <button type="button" class="btn xm-gift-btn" id="xmGiftBtn" aria-controls="xmTip" aria-expanded="false">{E(x["gift"])}</button>
      <div class="xm-tip" id="xmTip" hidden aria-live="polite"></div>
      <ol class="xm-days" aria-hidden="true">{"".join("<li></li>" for _ in x["tips"])}</ol>
    </div>
  </div>
  <div class="frame xm-card xm-matrix">
    <p class="xm-h">{E(x["matrix_title"])}</p>
    <p class="xm-mt">{E(x["matrix_text"])}</p>
    <div class="xm-frame"><iframe src="/matrix.html" title="{E(x["matrix_frame"])}" loading="lazy" sandbox="allow-scripts" referrerpolicy="no-referrer"></iframe></div>
    <div class="xm-mfoot"><ul>{hints}</ul><a class="btn btn-ghost" href="/matrix.html"{EXT}>{E(x["matrix_open"])}</a></div>
  </div>
</div>
</section>"""


# Santa's sleigh: crosses the dark screen once, before the usual boot intro (site.js waits for it; see SLEIGH there).
# Only in the Christmas pages. Presentation attributes and CSS classes only (strict CSP, no inline style).
def _deer(x, y, cls, lead=False):
    nose = '<circle class="sl-nose" cx="101" cy="31" r="5"/>' if lead else '<circle cx="100" cy="31" r="2.6" fill="#3a2115"/>'
    return f"""<g transform="translate({x} {y})"><g class="sl-deer {cls}">
      <g class="sl-leg a"><path d="M30 66L20 84L8 92"/></g><g class="sl-leg b"><path d="M36 66L36 86L26 98"/></g>
      <g class="sl-leg b"><path d="M66 64L80 78L94 78"/></g><g class="sl-leg a"><path d="M62 66L70 86L84 92"/></g>
      <path class="sl-fur" d="M22 50C24 42 40 42 54 43C64 43 68 36 74 25C77 19 84 18 89 21L101 28C105 31 102 36 97 36L87 36C84 48 78 62 68 67C54 71 36 72 27 66C21 62 20 56 22 50Z"/>
      <path class="sl-tail" d="M23 50L12 43L20 57Z"/><path class="sl-fur" d="M77 22L67 16L74 27Z"/>
      <path class="sl-horn" d="M81 20C80 10 74 6 66 3M79 11L85 2M73 6L74 -3M84 20C88 12 94 9 99 3M89 12L87 3"/>
      <path class="sl-belt" d="M71 34L83 44M50 43L52 69"/><circle cx="87" cy="26" r="2" fill="#1a0f0a"/>{nose}</g></g>"""


SLEIGH = f"""<div class="sleigh"><svg viewBox="-10 -14 640 214">
    <path class="sl-rein" d="M158 92C230 62 260 98 300 88S390 70 430 72S520 52 566 54"/>
    {_deer(230, 48, "d1")}{_deer(360, 32, "d2")}{_deer(490, 14, "d3", True)}
    <path class="sl-sack" d="M34 96C14 70 26 44 50 40L46 30L66 30L62 40C88 46 96 74 82 100Z"/>
    <path class="sl-gift" d="M70 52H92V76H70ZM81 52V76M70 63H92"/>
    <path class="sl-coat" d="M96 116C94 84 104 66 122 66C142 66 150 86 148 116Z"/><path class="sl-coat arm" d="M124 80L160 90"/><circle cx="162" cy="91" r="6" fill="#fff"/>
    <path d="M96 106H149V113H96Z" fill="#1a1a1a"/><path d="M119 105H130V114H119Z" fill="#ffcf3a"/>
    <circle cx="125" cy="52" r="14" fill="#ffd9bd"/><path d="M112 54C110 76 122 82 130 80C142 77 143 64 139 56C132 62 120 60 112 54Z" fill="#fff"/>
    <circle cx="131" cy="49" r="1.9" fill="#1a0f0a"/><circle cx="139" cy="53" r="3" fill="#ff9d86"/>
    <path class="sl-coat" d="M110 43C108 24 120 18 132 24L139 42Z"/><path d="M126 21C114 14 102 20 98 32" fill="none" stroke="#e0213f" stroke-width="8" stroke-linecap="round"/>
    <circle cx="97" cy="35" r="6" fill="#fff"/><path d="M109 43L140 42" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
    <path class="sl-body" d="M10 74C0 72 -2 86 8 90C16 94 14 110 22 126C28 140 40 146 58 146H150C176 146 186 126 184 100C183 88 170 88 170 98C168 112 156 112 142 110H60C40 110 32 92 26 82C22 76 16 74 10 74Z"/>
    <path class="sl-trim" d="M30 118C48 130 140 132 172 118"/>
    <path class="sl-run" d="M52 146L46 168M140 146L146 168M12 168H176C200 168 208 150 196 142"/>
  </svg><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>"""


def apply_xmas(out, lang, d):
    u, x = d["ui"], d["xmas"]
    def sub(old, new, count=1):
        nonlocal out
        assert old in out, "xmas anchor not found: " + old[:60]
        out = out.replace(old, new, count)
    sub('data-theme="dark" class="no-js">', 'data-theme="dark" data-season="xmas" class="no-js">')
    sub("object-src 'none';", "object-src 'none'; frame-src 'self';")
    css, js = A('/assets/css/site.css'), A('/assets/js/site.js')
    sub(f'<link rel="stylesheet" href="{css}">', f'<link rel="stylesheet" href="{css}">\n<link rel="stylesheet" href="{A("/assets/css/xmas.css")}">')
    sub(f'<script src="{js}" defer></script>', f'<script src="{js}" defer></script>\n<script src="{A("/assets/js/xmas.js")}" defer></script>')
    sub('<div id="boot" aria-hidden="true"', '<div id="boot" class="fly" aria-hidden="true"')
    sub('\n  <p class="boot-skip">', '\n  ' + SLEIGH + '\n  <p class="boot-skip">')
    sub('<div class="prog" id="prog"></div>', '<div class="prog" id="prog"></div>\n  <div class="garland" aria-hidden="true"><ul id="garland"></ul></div>')
    sub('<nav class="tb-nav"', '<nav class="tb-nav"')
    nav0 = f'<li><a href="{u["nav"][0][0]}">'
    sub(nav0, f'<li><a href="#xmas">🎄 {E(u["nav_xmas"])}</a></li>' + nav0)
    sub('<li><a href="#welcome" data-sec="welcome">', f'<li><a href="#xmas" data-sec="xmas"><span class="rl">{E(x["tag"])}</span></a></li><li><a href="#welcome" data-sec="welcome">')
    sub('<a class="cue" href="#welcome"', '<a class="cue" href="#xmas"')
    i = out.index('<section class="hero"'); j = out.index("</section>", i) + len("</section>")
    out = out[:j] + "\n\n" + xmas_section(u, x) + out[j:]
    return out


# --------------------------------------------------------------------------- extra files (404 · robots · sitemap · security.txt)
def page_404():
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#000000">
<title>404 · Access denied — gerivan.me</title>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="stylesheet" href="{A('/assets/css/site.css')}">
<script src="{A('/assets/js/prefs.js')}"></script>
</head>
<body>
<div class="scan" aria-hidden="true"></div>
<main class="e404">
  <p class="code" aria-hidden="true">404</p>
  <h1>ACCESS DENIED · ROUTE NOT FOUND</h1>
  <p>This path doesn't exist on gerivan.me — maybe it was never there, maybe it moved. Either way, nothing was leaked. 🔐</p>
  <p lang="pt-BR">Este caminho não existe em gerivan.me — talvez nunca tenha existido, talvez tenha mudado de lugar. De todo modo, nada vazou. 🔐</p>
  <p lang="de">Diesen Pfad gibt es auf gerivan.me nicht. Vielleicht gab es ihn nie, vielleicht ist er umgezogen. So oder so: Es ist nichts durchgesickert. 🔐</p>
  <p lang="fr">Ce chemin n’existe pas sur gerivan.me. Peut-être n’a-t-il jamais existé, peut-être a-t-il changé de place. Dans tous les cas, rien n’a fuité. 🔐</p>
  <div class="pj-btns"><a class="btn" href="/">⟵ Return to base</a><a class="btn btn-ghost" href="/index-pt.html" lang="pt-BR">Voltar ao início</a><a class="btn btn-ghost" href="/index-de.html" lang="de">Zur Startseite</a><a class="btn btn-ghost" href="/index-fr.html" lang="fr">Retour à l’accueil</a></div>
</main>
</body>
</html>
'''


def robots_txt():
    return ("# gerivan.me — every public page may be indexed\n"
            "User-agent: *\nAllow: /\nDisallow: /status.html\n\n"
            f"Sitemap: {SITE}sitemap.xml\n")


def sitemap_xml():
    legal = ["privacy.html", "terms.html", "code-of-conduct.html", "typing-animation.html"]
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l["tag"]}" href="{SITE}{l["path"]}"/>' for l in LANGS.values())
    alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}"/>'
    rows = [f'  <url><loc>{SITE}{l["path"]}</loc>{alts}</url>' for l in LANGS.values()]
    rows += [f"  <url><loc>{SITE}{p}</loc></url>" for p in legal]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def security_txt():
    return ("# Security contact for gerivan.me — RFC 9116\n"
            "Contact: mailto:ask@gerivan.me\n"
            "Contact: https://github.com/gerivanc/gerivanc/security/advisories/new\n"
            f"Expires: {SECURITY_TXT_EXPIRES}\n"
            "Preferred-Languages: pt-BR, en\n"
            f"Canonical: {SITE}.well-known/security.txt\n"
            "Policy: https://github.com/gerivanc/gerivanc/blob/main/SECURITY.md\n")


def write(rel, text, check=True):
    path = os.path.join(OUTDIR, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if check and rel.endswith(".html"):
        sitekit.check_csp_clean(text, rel)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return len(text)


def main(argv=None):
    global SNAP, PWA, OUTDIR, OFFLINE
    ap = argparse.ArgumentParser(description="gerivan.me static site generator")
    ap.add_argument("--natal", action="store_true", help="Christmas edition (docs-natal/)")
    ap.add_argument("--offline", action="store_true", help="do not call the GitHub API")
    ap.add_argument("--out", help="write pages into this folder (assets must already be there)")
    a = ap.parse_args(argv)
    natal, OFFLINE = a.natal, a.offline
    if a.out:
        OUTDIR = os.path.abspath(a.out)
    elif natal:
        # the Christmas edition is the regular site + seasonal/natal/ + new index pages
        OUTDIR = os.path.join(ROOT, "docs-natal")
        shutil.copytree(OUT, OUTDIR, dirs_exist_ok=True)
    else:
        OUTDIR = OUT
    os.makedirs(OUTDIR, exist_ok=True)
    if natal:   # xmas.css/js and the Matrix page live outside docs/ so the regular site never publishes them
        shutil.copytree(os.path.join(ROOT, "seasonal", "natal"), OUTDIR, dirs_exist_ok=True)
    label = os.path.relpath(OUTDIR, ROOT).replace(os.sep, "/") + "/"
    SNAP = gh_snapshot()
    with open(os.path.join(ROOT, "content", "pwa.json"), encoding="utf-8") as f:
        PWA = json.load(f)
    for lang in ("en", "pt") if natal else LANGS:   # the Christmas texts only exist in EN and PT
        with open(os.path.join(ROOT, "content", lang + ".json"), encoding="utf-8") as f:
            d = json.load(f)
        if natal:
            d = merge_xmas(lang, d)
        out = render(lang, d)
        if natal:
            out = apply_xmas(out, lang, d)
        n = write(d["ui"]["file"], out)
        print(f"✓ {label}{d['ui']['file']:<14} {n:>7,} bytes")
    for rel, text in (("404.html", page_404()), ("robots.txt", robots_txt()), ("sitemap.xml", sitemap_xml()),
                      (".well-known/security.txt", security_txt())):
        write(rel, text)
    print(f"✓ {label}404.html · robots.txt · sitemap.xml · .well-known/security.txt")


if __name__ == "__main__":
    sys.exit(main())
