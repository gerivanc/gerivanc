# -*- coding: utf-8 -*-
"""The languages of the main page, in alphabetical order (by code and by native name). One place to add another language:
add it here, then content/<code>.json, content/pwa.json and docs/site-<code>.webmanifest."""

LANGS = {
    "de": {"q": ["„", "“"], "colon": ":", "tag": "de", "name": "Deutsch", "flag": "🇩🇪", "file": "index-de.html", "path": "index-de.html", "manifest": "site-de.webmanifest",
           "version": "Deutsche Version", "og": "og-image-de.jpg", "num": "de-DE", "sep": ".",
           "sug": "Diese Seite gibt es auch auf Deutsch.", "go": "Auf Deutsch lesen", "no": "Schließen"},
    "en": {"q": ["“", "”"], "colon": ":", "tag": "en", "name": "English", "flag": "🇺🇸", "file": "index.html", "path": "", "manifest": "site.webmanifest",
           "version": "English version", "og": "og-image.jpg", "num": "en-US", "sep": ",",
           "sug": "This page is also available in English.", "go": "Read in English", "no": "Close"},
    "fr": {"q": ["«\u00a0", "\u00a0»"], "colon": "\u00a0:", "tag": "fr", "name": "Français", "flag": "🇫🇷", "file": "index-fr.html", "path": "index-fr.html", "manifest": "site-fr.webmanifest",
           "version": "Version française", "og": "og-image-fr.jpg", "num": "fr-FR", "sep": "\u202f",
           "sug": "Cette page existe aussi en français.", "go": "Lire en français", "no": "Fermer"},
    "pt": {"q": ["“", "”"], "colon": ":", "tag": "pt-BR", "name": "Português", "flag": "🇧🇷", "file": "index-pt.html", "path": "index-pt.html", "manifest": "site-pt.webmanifest",
           "version": "Versão em Português", "og": "og-image-pt.jpg", "num": "pt-BR", "sep": ".",
           "sug": "Esta página também existe em português.", "go": "Ler em português", "no": "Fechar"},
}


def menu(cur, label):
    """Top-bar language button: a <details> menu, so it also works without JavaScript."""
    items = "".join(
        f'<li><a href="{l["file"]}" hreflang="{l["tag"]}" lang="{l["tag"]}" data-sug="{l["sug"]}" data-go="{l["go"]}" data-no="{l["no"]}"'
        f'{" aria-current=" + chr(34) + "true" + chr(34) if c == cur else ""}><b>{c.upper()}</b><span>{l["name"]}</span></a></li>'
        for c, l in LANGS.items())
    return (f'<details class="lang" id="langMenu"><summary title="{label}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
            f'<path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/></svg><span class="sr">{label}: {LANGS[cur]["name"]}</span>'
            f'<b aria-hidden="true">{cur.upper()}</b><i aria-hidden="true"></i></summary><ul>{items}</ul></details>')


def foot_list(cur, here):
    return "".join(
        f'<li><span aria-current="page">{l["flag"]} {here}</span></li>' if c == cur else
        f'<li><a href="{l["file"]}" hreflang="{l["tag"]}" lang="{l["tag"]}">{l["flag"]} {l["version"]}</a></li>'
        for c, l in LANGS.items())


def alternates(site):
    out = "\n".join(f'<link rel="alternate" hreflang="{l["tag"]}" href="{site}{l["path"]}">' for l in LANGS.values())
    return out + f'\n<link rel="alternate" hreflang="x-default" href="{site}">'
