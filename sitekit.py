# -*- coding: utf-8 -*-
"""
gerivan.me — helpers shared by build_site.py and build_legal.py (zero dependencies, Python 3.8+)

  * asset_version()  -> cache-busting value = first 10 hex chars of the file's SHA-256,
                        so ?v= only changes when the file really changes (one rule for every page)
  * check_csp_clean() -> refuses any inline script, <style> block, style="" attribute or
                        on*="" handler (the CSP blocks them; the build stops before they ship)
  * local_badge()     -> renders static shields.io badges ("for-the-badge" look) as SVG files
                        served from gerivan.me itself: no third-party request for fixed labels
"""
import hashlib
import math
import html
import os
import re
import urllib.parse

E = lambda s: html.escape(str(s), quote=True)

# --------------------------------------------------------------------------- cache busting
_VCACHE = {}


def asset_version(out_dir, rel):
    """'assets/css/site.css' -> 'a1b2c3d4e5' (SHA-256 of the file inside out_dir)."""
    path = os.path.join(out_dir, rel.lstrip("/"))
    key = (path, os.path.getmtime(path), os.path.getsize(path))
    if key not in _VCACHE:
        with open(path, "rb") as f:
            _VCACHE[key] = hashlib.sha256(f.read()).hexdigest()[:10]
    return _VCACHE[key]


def asset(out_dir, rel):
    """'/assets/css/site.css' -> '/assets/css/site.css?v=<hash>'"""
    return f"{rel}?v={asset_version(out_dir, rel)}"


# --------------------------------------------------------------------------- CSP guard
INLINE_SCRIPT = re.compile(r"<script\b(?![^>]*\bsrc\s*=)(?![^>]*application/ld\+json)[^>]*>", re.I)
STYLE_BLOCK = re.compile(r"<style\b", re.I)
STYLE_ATTR = re.compile(r"<[a-z][^>]*\sstyle\s*=", re.I)
HANDLER_ATTR = re.compile(r"<[a-z][^>]*\son[a-z]+\s*=", re.I)
JS_URL = re.compile(r"""(?:href|src|action)\s*=\s*["']?\s*javascript:""", re.I)


def check_csp_clean(text, name):
    """Raise AssertionError if the page holds anything the strict CSP would block."""
    # JSON-LD is data, not code: drop it before scanning attributes/handlers
    scan = re.sub(r'<script type="application/ld\+json">.*?</script>', "", text, flags=re.S)
    for rx, what in ((INLINE_SCRIPT, "inline <script>"), (STYLE_BLOCK, "<style> block"),
                     (STYLE_ATTR, 'style="" attribute'), (HANDLER_ATTR, 'on*="" event handler'),
                     (JS_URL, "javascript: URL")):
        m = rx.search(scan)
        assert not m, f"{name}: {what} found (blocked by CSP) -> {m.group(0)[:90]}"


# --------------------------------------------------------------------------- local badges
# Glyph advance widths (px at font-size 10) of DejaVu Sans / DejaVu Sans Bold — the open font that
# shields.io lists right after Verdana. "for-the-badge" text is upper-case, so only these are needed.
_CH = " !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`{|}~·→"
_REG = [3.18, 4.01, 4.6, 8.38, 6.36, 9.5, 7.8, 2.75, 3.9, 3.9, 5.0, 8.38, 3.18, 3.61, 3.18, 3.37, 6.36, 6.36, 6.36,
        6.36, 6.36, 6.36, 6.36, 6.36, 6.36, 6.36, 3.37, 3.37, 8.38, 8.38, 8.38, 5.31, 10.0, 6.84, 6.86, 6.98, 7.7, 6.32,
        5.75, 7.75, 7.52, 2.95, 2.95, 6.56, 5.57, 8.63, 7.48, 7.87, 6.03, 7.87, 6.95, 6.35, 6.11, 7.32, 6.84, 9.89, 6.85,
        6.11, 6.85, 3.9, 3.37, 3.9, 8.38, 5.0, 5.0, 6.36, 3.37, 6.36, 8.38, 3.18, 8.38]
_BOLD = [3.48, 4.56, 5.21, 8.38, 6.96, 10.02, 8.72, 3.06, 4.57, 4.57, 5.23, 8.38, 3.8, 4.15, 3.8, 3.65, 6.96, 6.96, 6.96,
         6.96, 6.96, 6.96, 6.96, 6.96, 6.96, 6.96, 4.0, 4.0, 8.38, 8.38, 8.38, 5.8, 10.0, 7.74, 7.62, 7.34, 8.3, 6.83,
         6.83, 8.21, 8.37, 3.72, 3.72, 7.75, 6.37, 9.95, 8.37, 8.5, 7.33, 8.5, 7.7, 7.2, 6.82, 8.12, 7.74, 11.03, 7.71,
         7.24, 7.25, 4.57, 3.65, 4.57, 8.38, 5.0, 5.0, 7.12, 3.65, 7.12, 8.38, 3.8, 8.38]
W_REG, W_BOLD = dict(zip(_CH, _REG)), dict(zip(_CH, _BOLD))
SPACING = 1.25   # letter-spacing used by shields' "for-the-badge"
PAD = 12         # horizontal padding on each side of a text block
LOGOS = {  # monochrome 16×16 marks (GitHub Octicons "mark-github", MIT)
    "github": "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z",
}


def _text_w(s, table):
    return sum(table.get(c, 7.0) for c in s) + SPACING * len(s)


def _shield_part(p):
    """shields path syntax: '--' -> '-', '__' -> '_', '_' -> ' ', then URL-decode."""
    p = p.replace("--", "\x00").replace("__", "\x01").replace("_", " ")
    return urllib.parse.unquote(p.replace("\x00", "-").replace("\x01", "_"))


def is_static_shield(src):
    return src.startswith("https://img.shields.io/badge/") and not src.startswith("https://img.shields.io/badge/dynamic/")


def _ink(hexcol):
    """Text colour shields.io would use on this background (dark text on bright fills)."""
    h = hexcol.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    try:
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return "#fff"
    return "#333" if (0.299 * r + 0.587 * g + 0.114 * b) / 255 >= 0.69 else "#fff"


def badge_svg(label, message, color, label_color="555", logo=None):
    label, message = label.upper(), message.upper()
    lw = _text_w(label, W_REG) + 2 * PAD if label else 0
    logo_w = 14 + 6 if logo in LOGOS else 0
    lw += logo_w
    mw = _text_w(message, W_BOLD) + 2 * PAD
    lw, mw = math.ceil(lw), math.ceil(mw)
    w, h = lw + mw, 28
    col = lambda c: c if c.startswith("#") else "#" + c
    tlw, tmw = round(_text_w(label, W_REG) - SPACING, 1), round(_text_w(message, W_BOLD) - SPACING, 1)
    title = E(f"{label}: {message}" if label else message)
    logo_svg = ""
    if logo_w:
        logo_svg = f'<path transform="translate(9 7) scale(.875)" fill="#fff" d="{LOGOS[logo]}"/>'
    lab = (f'<text fill="{_ink(label_color)}" x="{round(logo_w + (lw - logo_w) / 2, 1)}" y="17.5" textLength="{tlw}" lengthAdjust="spacingAndGlyphs">{E(label)}</text>'
           if label else "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" role="img" aria-label="{title}" viewBox="0 0 {w} {h}">'
            f'<title>{title}</title><g shape-rendering="crispEdges"><rect width="{lw}" height="{h}" fill="{E(col(label_color))}"/>'
            f'<rect x="{lw}" width="{mw}" height="{h}" fill="{E(col(color))}"/></g>{logo_svg}'
            f'<g text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" text-rendering="geometricPrecision" font-size="10" letter-spacing="{SPACING}">'
            f'{lab}<text fill="{_ink(color)}" x="{round(lw + mw / 2, 1)}" y="17.5" font-weight="bold" textLength="{tmw}" lengthAdjust="spacingAndGlyphs">{E(message)}</text></g></svg>\n'), w, h


def remote_badge_size(src):
    """Best guess of the natural size of a live "for-the-badge" image (shields.io or komarev), used only
    for the width/height attributes, so the browser reserves the right space before the image arrives.
    Returns (width, height) or None when the style is unknown."""
    u = urllib.parse.urlparse(src)
    q = dict(urllib.parse.parse_qsl(u.query))
    if q.get("style") != "for-the-badge":
        return None
    if u.netloc == "komarev.com":
        label, message = q.get("label", "Profile views"), "88888"
    elif u.netloc == "img.shields.io":
        label = q.get("label", "")
        if "/actions/workflow/status/" in u.path:
            message = "passing"
        elif u.path.startswith("/pypi/v/"):
            message = "v0.0.0"
        elif "uptime" in q.get("query", ""):
            message = "99.99%"
        else:
            message = "operational"
    else:
        return None
    _, w, h = badge_svg(label, message, "000", "000", q.get("logo") if q.get("logo") in LOGOS else None)
    if q.get("logo") and q.get("logo") not in LOGOS:
        w += 20
    return w, h


def local_badge(src, out_dir):
    """Write the SVG for a static shields.io URL into out_dir/assets/img/badges/ and
    return (local_url, width, height). Same URL -> same file name (hash of the URL)."""
    u = urllib.parse.urlparse(src)
    q = dict(urllib.parse.parse_qsl(u.query))
    path = u.path[len("/badge/"):]
    parts = re.split(r"(?<!-)-(?!-)", path)       # split on single '-' (escaped '--' stays)
    if len(parts) == 2:
        label, (message, color) = "", parts
    else:
        label, message, color = "-".join(parts[:-2]), parts[-2], parts[-1]
    label, message = _shield_part(label), _shield_part(message)
    svg, w, h = badge_svg(label, message, q.get("color", color), q.get("labelColor", "555"), q.get("logo"))
    name = hashlib.sha256(src.encode("utf-8")).hexdigest()[:12] + ".svg"
    rel = "assets/img/badges/" + name
    full = os.path.join(out_dir, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    old = open(full, encoding="utf-8").read() if os.path.exists(full) else None
    if old != svg:
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    return "/" + rel, w, h
