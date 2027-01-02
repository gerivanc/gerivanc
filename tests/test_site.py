# -*- coding: utf-8 -*-
"""Content and safety tests for gerivan.me — standard library only:

    python3 -m unittest discover -s tests -v
"""
import datetime
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import build_site  # noqa: E402
import legal_content as L  # noqa: E402
import sitekit  # noqa: E402
from langs import LANGS  # noqa: E402


def load(name):
    with open(os.path.join(ROOT, "content", name), encoding="utf-8") as f:
        return json.load(f)


class ContentParity(unittest.TestCase):
    """Every language must describe the same site as EN."""

    @classmethod
    def setUpClass(cls):
        cls.en = load("en.json")
        cls.others = {c: load(c + ".json") for c in LANGS if c != "en"}

    def shape(self, x, path=""):
        """Structure without the texts: keys, list lengths, ids and links."""
        if isinstance(x, dict):
            return {k: (v if k in ("id", "ids", "key", "pid", "refs", "src", "cats", "commands") and path else self.shape(v, path + "/" + k))
                    for k, v in x.items() if k != "lab"}   # "lab" is an optional section of some languages
        return [self.shape(v, path) for v in x] if isinstance(x, list) else type(x).__name__

    def test_same_ui_keys(self):
        for c, d in self.others.items():
            self.assertEqual(set(self.en["ui"]) ^ set(d["ui"]), set(), c)

    def test_same_projects_in_same_order(self):
        for c, d in self.others.items():
            self.assertEqual([p["id"] for p in self.en["projects"]], [p["id"] for p in d["projects"]], c)

    def test_same_orbits_spec_refs(self):
        for c, d in self.others.items():
            for key in ("orbits", "spec", "compare", "refs", "timeline"):
                self.assertEqual(len(self.en[key]), len(d[key]), (c, key))
            self.assertEqual([o["ids"] for o in self.en["orbits"]], [o["ids"] for o in d["orbits"]], c)
            self.assertEqual([r["id"] for r in self.en["refs"]], [r["id"] for r in d["refs"]], c)

    def test_de_fr_same_structure_as_en(self):
        for c in ("de", "fr"):
            self.assertEqual(self.shape(self.en), self.shape(self.others[c]), c)

    def test_language_registry(self):
        self.assertEqual(list(LANGS), sorted(LANGS), "languages in alphabetical order")
        for c, l in LANGS.items():
            ui = load(c + ".json")["ui"]
            self.assertEqual((ui["html_lang"], ui["file"]), (l["tag"], l["file"]))

    def test_xmas_overlay_parity(self):
        xe, xp = load("xmas-en.json"), load("xmas-pt.json")
        self.assertEqual(set(xe["ui"]), set(xp["ui"]))
        self.assertEqual(set(xe["xmas"]), set(xp["xmas"]))
        self.assertEqual(len(xe["xmas"]["tips"]), len(xp["xmas"]["tips"]))
        # xmas.js shows one gift per day from Dec 1 to Dec 25 (advent calendar)
        self.assertEqual(len(xe["xmas"]["tips"]), 25)

    def test_pwa_texts_parity(self):
        p = load("pwa.json")
        self.assertEqual(set(p), set(LANGS))
        for c in LANGS:
            self.assertEqual(set(p["en"]), set(p[c]), c)


class ContentIntegrity(unittest.TestCase):
    def test_references_resolve(self):
        for d in (load(c + ".json") for c in LANGS):
            pids = {p["id"] for p in d["projects"]}
            in_orbits = [pid for o in d["orbits"] for pid in o["ids"]]
            self.assertEqual(sorted(in_orbits), sorted(pids), "every project in exactly one orbit")
            refs = {r["id"] for r in d["refs"]}
            for s in d["spec"]:
                self.assertIn(s["pid"], pids)
                self.assertTrue(set(s["refs"]) <= refs, s["tag"])
            for c in d["compare"]:
                self.assertTrue(set(c["refs"]) <= refs, c["key"])
                self.assertIn(c["go"][0], pids)
            for pid in pids:
                self.assertIn(pid, d["ui"]["blurbs"])

    def test_external_links_are_https(self):
        for d in (load(c + ".json") for c in LANGS):
            for p in d["projects"]:
                for b in p["btns"] + p["badges"]:
                    self.assertTrue(b["href"].startswith(("https://", "/", "#", "mailto:")), b["href"])
                for b in p["badges"]:
                    self.assertTrue(b["src"].startswith("https://"), b["src"])

    def test_snapshot_shape(self):
        s = load("gh-snapshot.json")
        self.assertEqual(set(s), {"public_repos", "stars", "followers", "since", "date"})
        datetime.date.fromisoformat(s["date"])


class LegalContent(unittest.TestCase):
    def test_every_block_is_bilingual(self):
        def walk(x):
            if isinstance(x, dict):
                if set(x) == {"en", "pt"}:
                    self.assertTrue(x["en"] and x["pt"], x)
                    if isinstance(x["en"], list):
                        self.assertEqual(len(x["en"]), len(x["pt"]), x["en"][:1])
                for v in x.values():
                    walk(v)
            elif isinstance(x, (list, tuple)):
                for v in x:
                    walk(v)
        walk(L.PAGES)

    def test_no_permission_requirement_for_contributors(self):
        text = json.dumps(L.PAGES, ensure_ascii=False).lower()
        for banned in ("notify the repository owner and creator in advance", "avisar previamente o dono"):
            self.assertNotIn(banned, text)


class Security(unittest.TestCase):
    def test_csp_guard_catches_inline_code(self):
        bad = ['<script>alert(1)</script>', '<script defer>x()</script>', '<p style="color:red">',
               "<p style='x'>", '<button onclick="x()">', '<style>p{}</style>', '<a href="javascript:x()">']
        for b in bad:
            with self.assertRaises(AssertionError, msg=b):
                sitekit.check_csp_clean(f"<html><body>{b}</body></html>", "t")

    def test_csp_guard_allows_safe_markup(self):
        ok = ('<script src="/a.js" defer></script><script type="application/ld+json">{"a":1}</script>'
              '<p class="x" data-on="1">online</p>')
        sitekit.check_csp_clean(ok, "t")

    def test_security_txt_not_expiring(self):
        exp = datetime.datetime.strptime(build_site.SECURITY_TXT_EXPIRES, "%Y-%m-%dT%H:%M:%SZ").date()
        self.assertGreater((exp - datetime.date.today()).days, 30,
                           "security.txt expires in less than 30 days: update SECURITY_TXT_EXPIRES in build_site.py")


class Badges(unittest.TestCase):
    def test_static_badge_is_local_and_deterministic(self):
        src = "https://img.shields.io/badge/Protocol-MTA--STS%20(RFC%208461)-00ffff?style=for-the-badge&labelColor=0d001a"
        with tempfile.TemporaryDirectory() as t:
            a = sitekit.local_badge(src, t)
            b = sitekit.local_badge(src, t)
            self.assertEqual(a, b)
            svg = open(os.path.join(t, a[0].lstrip("/")), encoding="utf-8").read()
            self.assertIn("MTA-STS (RFC 8461)", svg)
            self.assertIn("<title>PROTOCOL: MTA-STS (RFC 8461)</title>", svg)

    def test_live_badges_stay_remote(self):
        self.assertFalse(sitekit.is_static_shield("https://img.shields.io/badge/dynamic/json?url=x"))
        self.assertFalse(sitekit.is_static_shield("https://img.shields.io/pypi/v/entropy-password-generator"))


if __name__ == "__main__":
    unittest.main()
