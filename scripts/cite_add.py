#!/usr/bin/env python3
"""Add a web citation to writing/.assets/refs-web.bib by scraping its canonical source.

Citations can't be hallucinated: the BibTeX comes from the publisher's own
/cite page, never from the model.

  cite_add.py nlab "category of elements"      # or a full ncatlab.org URL
  cite_add.py stacks 0A8C                       # validates the tag exists

nLab: scrapes <page>/cite, extracts the canonical `@misc{nlab:...}` entry, and
appends it to writing/.assets/refs-web.bib (deduped). Cite it as [@nlab:<slug>].
Stacks: one global entry in the shared citation catalog; this only verifies the tag resolves. Cite it
as [@stacks-<tag>] — the stacks-tags.lua filter links it to the tag page.
"""
import re
import sys
import urllib.request
from pathlib import Path
from pandoc_authoring import authored_key, resolve

BIB = Path("writing/.assets/refs-web.bib")
UA = {"User-Agent": "Mozilla/5.0 (docs cite_add)"}


def fetch(url: str) -> str:
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf-8", "replace")


def add_nlab(arg: str) -> None:
    if arg.startswith("http"):
        base = arg.rstrip("/").removesuffix("/cite")
    else:
        base = "https://ncatlab.org/nlab/show/" + arg.strip().replace(" ", "+")
    # fetch() follows redirects and raises on 404 — a page that cannot be verified
    # to exist is never cited. Resolve to the canonical page the redirect lands on.
    resp = urllib.request.urlopen(urllib.request.Request(base + "/cite", headers=UA), timeout=30)
    final = resp.geturl().removesuffix("/cite")
    html = resp.read().decode("utf-8", "replace")
    m = re.search(r"@misc\{nlab:[^@]*?\n\}", html.replace("&amp;", "&"), re.S)
    if not m:
        sys.exit(f"cite_add: could not find a BibTeX entry at {final}/cite")
    entry = m.group(0).strip()
    # keep nLab's own citekey (lowercase/underscore convention) but strip characters
    # illegal in a citekey (commas, spaces), which otherwise break the whole bib parse.
    first = entry.split("\n", 1)[0]              # "@misc{<rawkey>,"
    rawkey = first[len("@misc{"):].rstrip(",")   # "<rawkey>" (may contain commas)
    key = re.sub(r"[^A-Za-z0-9:_+.\-]", "", rawkey)
    entry = entry.replace(first, f"@misc{{{key},", 1)
    existing = BIB.read_text() if BIB.exists() else ""
    if f"{{{key}," in existing:
        print(f"already present: [@{key}]")
        return
    BIB.write_text(existing.rstrip() + "\n\n" + entry + "\n")
    print(f"added [@{key}] from {final}/cite")


def check_stacks(tag: str) -> None:
    tag = tag.strip().upper()
    try:
        key = authored_key("stacks", tag)
    except ValueError as error:
        sys.exit(f"cite_add: {error}")
    form = resolve(key)
    try:
        urllib.request.urlopen(urllib.request.Request(
            form.url, headers=UA), timeout=30).read(1)
    except Exception as e:
        sys.exit(f"cite_add: Stacks tag {tag} does not resolve ({e})")
    print(f"Stacks tag {tag} verified. Cite as [@{key}] (links via {form.work}).")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("nlab", "stacks"):
        sys.exit(__doc__)
    (add_nlab if sys.argv[1] == "nlab" else check_stacks)(sys.argv[2])
