#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerivan.me — build verification (zero dependencies). Used by CI and before every publish:

    python3 check_build.py

1. copies docs/ to a temporary folder and regenerates every page there from the sources
   (build_legal.py + build_site.py --offline, with --natal when docs/ holds the Christmas edition);
2. fails if any generated file differs from the one in docs/  -> docs/ must be exactly what the
   sources produce (nobody edits the generated HTML by hand);
3. fails if any page in docs/ breaks the strict CSP (inline script/style, on*= handlers…);
4. fails if a page or manifest points to a local file that does not exist.
"""
import filecmp
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import sitekit
from langs import LANGS

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")


def html_files(base):
    for dp, _, fs in os.walk(base):
        for f in fs:
            if f.endswith(".html"):
                yield os.path.join(dp, f)


def main():
    problems = []
    natal = 'data-season="xmas"' in open(os.path.join(DOCS, "index.html"), encoding="utf-8").read()
    edition = "Christmas (--natal)" if natal else "regular"
    print(f"• docs/ holds the {edition} edition")

    # 1-2 · regenerate into a copy and compare
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "docs")
        shutil.copytree(DOCS, out)
        py = sys.executable
        run = lambda *a: subprocess.run([py, *a], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        run("build_legal.py", out)
        run("build_site.py", "--offline", "--out", out, *(["--natal"] if natal else []))
        for dp, _, fs in os.walk(out):
            for f in fs:
                gen = os.path.join(dp, f)
                rel = os.path.relpath(gen, out)
                pub = os.path.join(DOCS, rel)
                if not os.path.exists(pub):
                    problems.append(f"missing in docs/: {rel} (run the build and commit it)")
                elif not filecmp.cmp(gen, pub, shallow=False):
                    problems.append(f"out of date in docs/: {rel} (run the build and commit it)")

    # 3 · strict CSP on every published page
    for p in html_files(DOCS):
        try:
            sitekit.check_csp_clean(open(p, encoding="utf-8").read(), os.path.relpath(p, DOCS))
        except AssertionError as e:
            problems.append(str(e))

    # 4 · local references must exist
    ref = re.compile(r'''(?:href|src)="(/[^"#?]*)''')
    for p in html_files(DOCS):
        for target in set(ref.findall(open(p, encoding="utf-8").read())):
            path = target.rstrip("/") or "/"
            fs_path = os.path.join(DOCS, "index.html" if path == "/" else path.lstrip("/"))
            if not os.path.exists(fs_path):
                problems.append(f"{os.path.relpath(p, DOCS)}: broken local link {target}")
    for m in (l["manifest"] for l in LANGS.values()):
        for icon in json.load(open(os.path.join(DOCS, m), encoding="utf-8")).get("icons", []):
            if not os.path.exists(os.path.join(DOCS, icon["src"].lstrip("/"))):
                problems.append(f"{m}: icon not found {icon['src']}")

    if problems:
        print("✗ build check failed:")
        for x in problems:
            print("  -", x)
        return 1
    print("✓ docs/ matches the sources · strict CSP on every page · no broken local links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
