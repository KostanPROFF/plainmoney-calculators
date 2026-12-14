#!/usr/bin/env python3
"""Audits the built site in public/.

Checks the things that are easy to break and hard to notice:
  - every page Google may index carries an author byline, a review date and the
    "not financial advice" disclaimer;
  - every page in a language that must stay out of the index is noindex and is
    absent from the sitemap;
  - the sitemap lists only indexed pages;
  - the target queries of a guide survive in its title and heading.

Run `python3 build.py` first, then `python3 scripts/audit_seo.py`. Exits non-zero
if any check fails.
"""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent / "public"
INDEXED_LANGS = {"en", "es"}
NOINDEX_LANGS = {"ar", "ko", "pt", "ru", "tl", "uk", "vi", "zh"}
# The phrase each indexed language uses for the disclaimer.
DISCLAIMER = {"en": "not financial advice", "es": "asesoramiento financiero"}

failures = []


def fail(msg):
    failures.append(msg)


def pages_of(lang_dir):
    """The pages of one language. The English pages sit in the root of public/."""
    directory = ROOT / lang_dir if lang_dir else ROOT
    return sorted(p for p in directory.glob("*.html") if p.is_file())


def check_indexed_page(path, lang):
    """An indexed page needs a byline with a date and the disclaimer."""
    html = path.read_text()
    byline = re.search(r'<p class="byline">.*?</p>', html, re.S)
    if not byline:
        fail(f"{path.relative_to(ROOT)}: no author byline")
    elif not re.search(r'<time datetime="\d{4}-\d{2}(-\d{2})?">', byline.group(0)):
        fail(f"{path.relative_to(ROOT)}: byline without a review date")
    if 'rel="author"' not in html:
        fail(f"{path.relative_to(ROOT)}: byline without a rel=author link")
    if not re.search(r'<aside class="disclaimer">.*?</aside>', html, re.S):
        fail(f"{path.relative_to(ROOT)}: no disclaimer block")
    elif DISCLAIMER[lang] not in html:
        fail(f"{path.relative_to(ROOT)}: disclaimer does not say '{DISCLAIMER[lang]}'")
    if 'name="robots" content="noindex' in html:
        fail(f"{path.relative_to(ROOT)}: indexed page carries noindex")


def check_noindex_page(path):
    html = path.read_text()
    if 'name="robots" content="noindex, follow"' not in html:
        fail(f"{path.relative_to(ROOT)}: noindex page is missing 'noindex, follow'")


def main():
    indexed = []
    for lang in sorted(INDEXED_LANGS):
        prefix = "" if lang == "en" else f"{lang}/"
        files = pages_of(prefix)
        if not files:
            fail(f"no pages built for {lang}")
        for path in files:
            indexed.append(path)
            check_indexed_page(path, lang)

    for lang in sorted(NOINDEX_LANGS):
        files = pages_of(f"{lang}/")
        if not files:
            fail(f"no pages built for {lang}")
        for path in files:
            check_noindex_page(path)

    # The sitemap must list the indexed pages and nothing else.
    sitemap = ET.fromstring((ROOT / "sitemap.xml").read_text())
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    locs = [u.find(f"{ns}loc").text for u in sitemap.findall(f"{ns}url")]
    site = "https://plainmoneycalc.com/"
    listed = {loc[len(site):].strip("/") for loc in locs}
    for path in indexed:
        parts = path.relative_to(ROOT).with_suffix("").parts
        # The home page is served from the folder root, so it has no name of its own.
        if parts and parts[-1] == "index":
            parts = parts[:-1]
        key = "/".join(parts)
        if key not in listed:
            fail(f"sitemap is missing {key or '/'}")
    for key in listed:
        head = key.split("/")[0]
        if head in NOINDEX_LANGS:
            fail(f"sitemap lists a noindex page: {key}")

    # The queries a guide is written for must survive in its title and heading.
    target = "how-to-calculate-salary-into-hourly"
    guide = ROOT / f"{target}.html"
    if not guide.exists():
        fail(f"{target}.html was not built")
    else:
        html = guide.read_text()
        title = re.search(r"<title>(.*?)</title>", html, re.S).group(1)
        h1 = re.search(r"<h1>(.*?)</h1>", html, re.S).group(1)
        for query in ("how to calculate salary into hourly", "how to find hourly rate from salary"):
            if query not in title.lower():
                fail(f"{target}.html: title is missing the query '{query}'")
            if query not in h1.lower():
                fail(f"{target}.html: h1 is missing the query '{query}'")
        if "salary-to-hourly-calculator" not in html:
            fail(f"{target}.html: no link to the salary to hourly calculator")

    print(f"Checked {len(indexed)} indexed pages and {len(listed)} sitemap entries.")
    if failures:
        print(f"\n{len(failures)} problems:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
