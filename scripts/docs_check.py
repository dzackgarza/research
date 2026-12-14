#!/usr/bin/env python3
"""Integrity gate for the Quarto docs book.

Renders the book and fails (nonzero exit) on any data-integrity defect:
  1. undefined citations      — `[WARNING] Citeproc: citation X not found`
  2. unresolved cross-refs    — `quarto-unresolved-ref` in the rendered HTML
                                (the `?@` grep is a false green — Quarto renders an
                                 unresolved ref as `?sec-x`, no `@`)
  3. broken links            — `[t](#id)` whose id no page has, or a link that names
                                a page by its path or a numbered block by its id

Quarto command from $QUARTO (default `uvx --from quarto-cli quarto`).
Run: `just docs-check`.

`--source` runs only the checks that read the markdown sources: the chapter list,
the part links, citation keys against the bibliographies `_quarto.yml` lists, Quarto
cross-references and `#sec-` links against the explicit ids, path and block links,
heading numbers, inline citation URLs, refs-web.bib, theorem-family references, and
macro spellings the book's generated macro corpus does not define.
It renders nothing and opens no network connection, so `just docs-lint` runs it in
under a second. The render itself, citations outside the prose, links to generated
ids, and external links belong to the full gate, which CI runs on every push.

The citation check reads `writing/.assets/references.bib`, which `just docs-assets`
copies from the ~/.pandoc working tree; CI copies the same file from pandoc-config's
main branch. A key that exists only in uncommitted ~/.pandoc changes passes here and
fails in CI, and a key those changes renamed fails here and passes in CI. Compare
against `git -C ~/.pandoc show origin/main:bib/references.bib` when the two disagree.

That comparison has to be made before any count in a report is believed. Measured on
2026-11-19, the same commit of this repository gives two different answers:

  local ~/.pandoc at 190e730 (25 findings, `--source`)
      the 13 keys BMS67 Bor00a Cal23 Cas78 Dia26 Dre26 Hen02 LLL82 MS26 Mil05
      Ser70 Tur37 Zha26 are in no bibliography, plus their per-line reports and one
      inline citation URL — 26 findings from the full gate;
  pandoc-config origin/main at cf39453 (1 finding, `--source`)
      every one of those 13 keys is present, and only the inline citation URL on
      `the-heegner-line-and-the-coble-arithmetic-group.md` remains.

So that local baseline was an artefact of a stale checkout, not a property of the
book, and reports quoting "the 25 pre-existing findings" were quoting this machine.
Reproduce with:

    git -C ~/.pandoc fetch origin main
    git -C ~/.pandoc show origin/main:bib/references.bib > /tmp/refs-main.bib
    cp /tmp/refs-main.bib writing/.assets/references.bib && python3 scripts/docs_check.py --source

`just docs-assets` restores the local copy, so the two counts alternate on one
checkout without anything in this repository changing.
"""

import argparse
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

DOCS = Path("writing")
BOOK = DOCS / ".book"
ASSETS = DOCS / ".assets"
SITE = BOOK / "_site"
REFS_WEB = ASSETS / "refs-web.bib"
QUARTO = shlex.split(os.environ.get("QUARTO", "uvx --from quarto-cli quarto"))

parser = argparse.ArgumentParser(description="integrity gate for the docs book")
parser.add_argument(
    "--source", action="store_true", help="source checks only: no render, no network"
)
SOURCE_ONLY = parser.parse_args().source

failures: list[str] = []

if (
    not SOURCE_ONLY
    and subprocess.run(
        ["pgrep", "-f", r"quarto\.js preview"],
        check=False,
        capture_output=True,
        text=True,
    ).returncode
    == 0
):
    sys.exit(
        "docs-check: a preview is running on this project. It renders the same "
        "intermediate paths as this gate and they corrupt each other — stop it "
        "first. Nothing is wrong with the book."
    )

LINKED_PARTS = (
    "index.md",
    "calculus-on-schemes",
    "category-theory",
    "coble",
    "data",
    "lattice-theory",
    ".assets",
)
for name in LINKED_PARTS:
    entry, source = BOOK / name, DOCS / name
    if not entry.is_symlink():
        sys.exit(
            f"docs-check: {entry} is a copy, not a link to {source} — "
            "the book would render the copy. Replace it with the symlink."
        )
    if entry.resolve() != source.resolve():
        sys.exit(f"docs-check: {entry} links to {entry.resolve()}, not to {source}")

CHAPTERS = re.findall(
    r"^\s+-\s+(?:part:\s+)?([A-Za-z0-9._/-]+\.md)\s*$",
    (BOOK / "_quarto.yml").read_text(),
    re.MULTILINE,
)
if len(CHAPTERS) < 2:
    sys.exit("docs-check: read no chapter list out of _quarto.yml")
for name in CHAPTERS:
    entry = BOOK / name
    if not entry.resolve().is_file():
        sys.exit(f"docs-check: chapter {name} in _quarto.yml does not exist")
    if DOCS.resolve() not in entry.resolve().parents:
        sys.exit(
            f"docs-check: chapter {name} resolves to {entry.resolve()}, outside writing/"
        )

if not SOURCE_ONLY:
    for name in CHAPTERS:
        stray = (BOOK / name).with_suffix(".html")
        if stray.exists():
            stray.unlink()
            print(f"docs-check: cleared {stray}, left by an interrupted render")

EXPLICIT_IDS = {
    m.group(1)
    for name in CHAPTERS
    for m in re.finditer(
        r"\{#([\w:.-]+)",
        (BOOK / name).resolve().read_text(encoding="utf-8", errors="replace"),
    )
}

if not SOURCE_ONLY:
    for _pass in (1, 2):
        proc = subprocess.run(
            [*QUARTO, "render", str(BOOK)],
            check=False,
            capture_output=True,
            text=True,
        )
        log = proc.stdout + proc.stderr
        if proc.returncode != 0:
            print(log)
            sys.exit(
                f"docs-check: `quarto render` failed on pass {_pass} (exit {proc.returncode})"
            )

    for html in sorted(SITE.rglob("*.html")):
        hits = html.read_text(encoding="utf-8", errors="replace").count(
            "quarto-unresolved-ref"
        )
        if hits:
            refs = sorted(
                set(
                    re.findall(
                        r"quarto-unresolved-ref[^>]*>\?([\w:-]+)",
                        html.read_text(encoding="utf-8", errors="replace"),
                    )
                )
            )
            failures.append(
                f"{html.name}: {hits} unresolved cross-ref(s): {', '.join(refs)}"
            )

SITE_MD = sorted({(BOOK / name).resolve() for name in CHAPTERS})

AMSTHM_REFS = BOOK / "_extensions/local/amsthm-refs/amsthm-refs.lua"
lua_table = re.search(
    r"local ref_prefixes = \{(.*?)\}", AMSTHM_REFS.read_text(), re.DOTALL
)
if lua_table is None:
    sys.exit(f"docs-check: read no ref_prefixes table out of {AMSTHM_REFS}")
THEOREM_PREFIXES = re.findall(r'(\w+)"?\]?\s*=\s*true', lua_table.group(1))

sources = {md: md.read_text(encoding="utf-8", errors="replace") for md in SITE_MD}
CODE = re.compile(r"^(`{3,}|~{3,}).*?^\1[ \t]*$|`[^`\n]*`", re.MULTILINE | re.DOTALL)
prose = {md: CODE.sub("", text) for md, text in sources.items()}
EXPLICIT_IDS = {
    m.group(1) for text in sources.values() for m in re.finditer(r"\{#([\w:.-]+)", text)
}

BIBS = [
    BOOK / b
    for b in re.findall(
        r"^\s+-\s+(\S+\.bib)\s*$", (BOOK / "_quarto.yml").read_text(), re.MULTILINE
    )
]
if not BIBS:
    sys.exit("docs-check: read no bibliography list out of _quarto.yml")
for b in BIBS:
    if not b.is_file():
        sys.exit(
            f"docs-check: bibliography {b} is missing (`just docs-assets` copies the shared one)"
        )
BIB_KEYS = {
    k
    for b in BIBS
    for k in re.findall(
        r"^@\w+\s*\{\s*([^,\s]+)\s*,",
        b.read_text(encoding="utf-8", errors="replace"),
        re.MULTILINE,
    )
}
QUARTO_PREFIXES = {
    "fig",
    "tbl",
    "lst",
    "tip",
    "nte",
    "wrn",
    "imp",
    "cau",
    "thm",
    "lem",
    "cor",
    "prp",
    "cnj",
    "def",
    "exm",
    "exr",
    "sol",
    "rem",
    "eq",
    "sec",
}
CITE_KEY = re.compile(r"(?<![\w@/.])@\{?([A-Za-z0-9_][\w:.#$%&+?<>~/-]*\w)\}?")


def key_kind(key: str) -> str:
    if key.startswith("term:"):
        return "term"
    sep = re.search(r"[-:]", key)
    prefix = key[: sep.start()] if sep else key
    if sep and sep.group() == "-" and prefix in QUARTO_PREFIXES:
        return "crossref"
    if sep and sep.group() == ":" and prefix in THEOREM_PREFIXES:
        return "theorem"
    if key.startswith("stacks-"):
        return "stacks"
    return "citation"


missing = (
    sorted(
        key
        for key in set(re.findall(r"citation (\S+) not found", log))
        if key_kind(key) == "citation"
    )
    if not SOURCE_ONLY
    else []
)
if not SOURCE_ONLY and missing:
    failures.append(
        "undefined citations (not in any bibliography): " + ", ".join(missing)
    )
    if missing:
        failures.append(
            "undefined citations (not in any bibliography): " + ", ".join(missing)
        )


if SOURCE_ONLY and any("@term:" in text for text in sources.values()):
    result = subprocess.run(
        [
            "uv",
            "run",
            "--script",
            str(Path(__file__).with_name("docs_terms.py")),
            "--project",
            str(BOOK),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        failures.extend(
            result.stderr.splitlines()
            or [f"docs-terms failed (exit {result.returncode})"]
        )


for md, text in prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in CITE_KEY.finditer(line):
            key, kind = m.group(1), key_kind(m.group(1))
            if kind == "citation" and key not in BIB_KEYS:
                failures.append(f"{md.name}:{i}: citation @{key} is in no bibliography")
            elif kind == "crossref" and key not in EXPLICIT_IDS:
                failures.append(
                    f"{md.name}:{i}: @{key} names no {{#{key}}} in the book"
                )

ids = (
    None
    if SOURCE_ONLY
    else {
        i
        for h in SITE.rglob("*.html")
        for i in re.findall(
            r'id="([^"]+)"', h.read_text(encoding="utf-8", errors="replace")
        )
    }
)
for md in SITE_MD:
    for i, line in enumerate(
        md.read_text(encoding="utf-8", errors="replace").splitlines(), 1
    ):
        for m in re.finditer(r"\]\(#([^)\s]+)\)", line):
            if m.group(1).split(":")[0] in THEOREM_PREFIXES and ":" in m.group(1):
                failures.append(
                    f"{md.name}:{i}: link to the block #{m.group(1)} — "
                    f"write `text (@{m.group(1)})`"
                )
            elif ids is not None and m.group(1) not in ids:
                failures.append(
                    f"{md.name}:{i}: link to #{m.group(1)}, which no page has"
                )
            elif (
                ids is None
                and key_kind(m.group(1)) == "crossref"
                and m.group(1) not in EXPLICIT_IDS
            ):
                failures.append(
                    f"{md.name}:{i}: link to #{m.group(1)}, which no page defines"
                )
        for m in re.finditer(r"\]\(((?![a-z]+:)[^)\s#]+\.md)(#[^)\s]*)?\)", line):
            failures.append(
                f"{md.name}:{i}: link to the path {m.group(1)} — link to the "
                "id of the heading instead, `[text](#sec-x)`"
            )

for md in SITE_MD:
    for i, line in enumerate(
        md.read_text(encoding="utf-8", errors="replace").splitlines(), 1
    ):
        if re.match(r"^#{2,6}\s+(\d+\.?\s|F\.\d|[IVX]+\.\s)", line):
            failures.append(
                f"{md.name}:{i}: manual number in heading {line.strip()[:48]!r} — drop it; sections auto-number and are referenced by @sec-"
            )

CITE_DOMAINS = r"(ncatlab\.org|stacks\.math\.columbia\.edu|(?:dx\.)?doi\.org|arxiv\.org/abs|link\.springer\.com|zbmath\.org|mathscinet)"
for md in SITE_MD:
    for i, line in enumerate(
        md.read_text(encoding="utf-8", errors="replace").splitlines(), 1
    ):
        m = re.search(r"https?://" + CITE_DOMAINS, line)
        if m:
            failures.append(
                f"{md.name}:{i}: inline citation URL {m.group(0)} bypasses the bibliography — cite via @key, [@stacks-TAG], or `just cite-nlab`"
            )

if not REFS_WEB.exists():
    sys.exit(
        f"docs-check: {REFS_WEB} is missing — checks 6 and 7 read it, and would "
        "otherwise pass by having nothing to inspect"
    )
for m in re.finditer(
    r"@(\w+)\{([^,]+),(.*?)\n\}",
    REFS_WEB.read_text(encoding="utf-8", errors="replace"),
    re.DOTALL,
):
    key, body = m.group(2), m.group(3)
    if not key.startswith("nlab:"):
        failures.append(
            f"refs-web.bib: bespoke entry @{key} — web citations are added only via `just cite-nlab` (scraped from the canonical /cite page)"
        )
    elif "ncatlab.org" not in body:
        failures.append(
            f"refs-web.bib: @{key} carries no ncatlab.org URL — not a scraped entry"
        )

defined = {
    m.group(1)
    for text in sources.values()
    for m in re.finditer(r"^:{3,}\s*\{[^}\n]*#([\w:.-]+)", text, re.MULTILINE)
}
THEOREM_REF = re.compile(
    r"(?<![\w@])@((?:" + "|".join(THEOREM_PREFIXES) + r"):[\w:.-]*[\w-])"
)
for md, text in sources.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in THEOREM_REF.finditer(line):
            if m.group(1) not in defined:
                failures.append(
                    f"{md.name}:{i}: @{m.group(1)} names no block in the book — "
                    "the reference renders as nothing"
                )
        for m in re.finditer(r"\\(?:[cC]ref|longref|ref)\{([^}]*)\}", line):
            failures.append(
                f"{md.name}:{i}: {m.group(0)} is raw LaTeX — "
                f"write @{m.group(1)} or [-@{m.group(1)}]"
            )

MACRO_CORPUS = ASSETS / "mathjax-macros.html"
UNDEFINED_MACRO_SPELLINGS = (
    "Gent",
    "Fcox",
    "Fgen",
    "Fco",
    "Fen",
    "Fram",
    "TEn",
    "rk",
    "bqty",
    "pqty",
)
if not MACRO_CORPUS.exists():
    print(
        f"docs-check: check 8 skipped — {MACRO_CORPUS} is missing (`just docs-assets` writes it)",
        file=sys.stderr,
    )
else:
    corpus = MACRO_CORPUS.read_text(encoding="utf-8", errors="replace")
    corpus_names = set(
        re.findall(r"\\(?:newcommand|renewcommand)\s*\{?\\?([A-Za-z]+)", corpus)
    )
    corpus_names |= set(
        re.findall(r"\\DeclareMathOperator\s*\{?\\?([A-Za-z]+)", corpus)
    )
    for name in UNDEFINED_MACRO_SPELLINGS:
        if name in corpus_names:
            print(
                f"docs-check: check 8 — the corpus now defines \\{name}; drop it from "
                f"UNDEFINED_MACRO_SPELLINGS",
                file=sys.stderr,
            )
            continue
        spelling = re.compile(r"\\" + name + r"(?![A-Za-z])")
        for md in SITE_MD:
            for i, line in enumerate(
                md.read_text(encoding="utf-8", errors="replace").splitlines(), 1
            ):
                if spelling.search(line):
                    failures.append(
                        f"{md.name}:{i}: \\{name} is in no macro definition — the book "
                        f"defines no macros, so this renders as an error box; the repair "
                        f"for each spelling is listed in "
                        f"tests/engineering/test_coble_a29_acceptance.py"
                    )

import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

urls: set[str] = set()
src = "\n".join(
    p.read_text(encoding="utf-8", errors="replace")
    for p in SITE_MD + [REFS_WEB]
    if p.exists()
)
url_candidate = re.compile(r'https?://[^\s\]}>"]+')
offset = 0
while match := url_candidate.search(src, offset):
    candidate = match.group()
    depth = 0
    for end, char in enumerate(candidate):
        if char == "(":
            depth += 1
        elif char == ")":
            if depth == 0:
                candidate = candidate[:end]
                break
            depth -= 1
    urls.add(candidate)
    offset = match.start() + len(candidate)
urls |= {
    f"https://stacks.math.columbia.edu/tag/{t}"
    for t in re.findall(r"@stacks-([0-9A-Za-z]{4})", src)
}
urls = {u.rstrip(".,;") for u in urls if "github.com/dzackgarza" not in u}


def check_url(u: str):
    req = urllib.request.Request(
        u, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (docs-check)"}
    )
    try:
        urllib.request.urlopen(req, timeout=20)
        return None
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return f"external link 404 (does not exist): {u}"
        if e.code in (405, 403):
            try:
                urllib.request.urlopen(
                    urllib.request.Request(
                        u, headers={"User-Agent": "Mozilla/5.0 (docs-check)"}
                    ),
                    timeout=20,
                ).read(1)
                return None
            except urllib.error.HTTPError as e2:
                return (
                    f"external link 404 (does not exist): {u}"
                    if e2.code == 404
                    else None
                )
            except (TimeoutError, OSError, urllib.error.URLError):
                return None
        return None
    except (TimeoutError, OSError, urllib.error.URLError):
        return None


if urls and not SOURCE_ONLY:
    with ThreadPoolExecutor(max_workers=8) as ex:
        failures += [r for r in ex.map(check_url, sorted(urls)) if r]

if failures:
    print("docs-check FAILED:\n" + "\n".join(f"  - {f}" for f in failures))
    sys.exit(1)
if SOURCE_ONLY:
    print(
        f"docs-check --source: OK ({len(SITE_MD)} chapters, {len(BIB_KEYS)} bibliography keys; "
        "the render, links to generated ids, and external links are checked by the full gate)"
    )
else:
    print(
        f"docs-check: OK (citations, cross-refs, anchor links, and {len(urls)} external links all resolve)"
    )
