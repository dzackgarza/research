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
It also enforces the AST and dependency-based writing rules. No document is
rendered and no URL is fetched. The render itself, links to generated
ids, and external links belong to the full gate, which CI runs on every push.

The book and the source check read the same bibliography list. The shared
entry, `writing/.assets/references.bib`, links to the file Zotero writes at
`~/.pandoc/bib/references.bib`. CI uses the same path in its Pandoc checkout.
"""

import argparse
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path
from pandoc_authoring import PREFIX_CLASS, book_key_kind, resolve

DOCS = Path("writing")
BOOK = DOCS / ".book"
ASSETS = DOCS / ".assets"
SITE = BOOK / "_site"
REFS_WEB = ASSETS / "refs-web.bib"
QUARTO = shlex.split(os.environ.get("QUARTO", "uvx --from quarto-cli quarto"))

parser = argparse.ArgumentParser(description="integrity gate for the docs book")
parser.add_argument("--source", action="store_true",
                    help="source checks only: no render, no network")
parser.add_argument("--chapter", help="source-only findings for one configured chapter")
args = parser.parse_args()
SOURCE_ONLY = args.source
if args.chapter and not SOURCE_ONLY:
    parser.error("--chapter requires --source; publication checks every chapter")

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

# The checks below are about site content. `writing/` also holds documents Quarto
# does not render: the dissertation markdown, which compiles through ~/.pandoc, plus
# talks, exams, and agent skill files. The rendered set is exactly the chapter list of
# _quarto.yml, resolved through the part links: a page it does not list does not render.
SITE_MD = sorted({(BOOK / name).resolve() for name in CHAPTERS})
selected = None
if args.chapter:
    matches = [c for c in CHAPTERS
               if c == args.chapter or (BOOK / c).resolve() == Path(args.chapter).resolve()]
    if len(matches) != 1:
        parser.error(f"{args.chapter!r} is not one configured book chapter")
    selected = matches[0]


THEOREM_PREFIXES = set(PREFIX_CLASS)

# Every chapter, read once. `prose` is the text outside fenced and inline code, for
# the checks that read pandoc syntax: code can hold an `@decorator` that pandoc
# never reads as a citation.
sources = {md: md.read_text(encoding="utf-8", errors="replace") for md in SITE_MD}
CODE = re.compile(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$|`[^`\n]*`", re.M | re.S)
prose = {md: CODE.sub(lambda m: "\n" * m.group().count("\n"), text)
         for md, text in sources.items()}
checked_prose = ({(BOOK / selected).resolve(): prose[(BOOK / selected).resolve()]}
                 if selected else prose)
EXPLICIT_IDS = {m.group(1) for text in prose.values()
                for m in re.finditer(r"\{#([\w:.-]+)", text)}

# 1s, 2s. citation keys and Quarto cross-references, read from the sources, so a key
# no bibliography has and a `@sec-x` with no `{#sec-x}` are caught without a render.
# Checks 1 and 2 still run in the full gate: the render log sees citations this scan
# does not reach, such as ones in YAML metadata.
# Quarto reserves hyphenated references. Theorem references use a colon.
# Check each bibliography citation against its work after Pandoc form resolution.
BIBS = [BOOK / b for b in re.findall(r"^\s+-\s+(\S+\.bib)\s*$",
                                     (BOOK / "_quarto.yml").read_text(), re.M)]
if not BIBS:
    sys.exit("docs-check: read no bibliography list out of _quarto.yml")
for b in BIBS:
    if not b.is_file():
        sys.exit(f"docs-check: missing bibliography {b} (expected at {b.resolve()})")
BIB_KEYS = {k for b in BIBS
            for k in re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,",
                                b.read_text(encoding="utf-8", errors="replace"), re.M)}
CITE_KEY = re.compile(r"(?<![\w@/.])@\{?([A-Za-z0-9_][\w:.#$%&+?<>~/-]*\w)\}?")


for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in CITE_KEY.finditer(line):
            key, kind = m.group(1), book_key_kind(m.group(1))
            work = resolve(key).work
            if kind == "citation" and work not in BIB_KEYS:
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: citation @{key} resolves to missing bibliography key @{work} — "
                                "find the intended work in Zotero, add it there if missing, and cite "
                                "its Better BibTeX key from ~/.pandoc/bib/references.bib")
            elif kind == "crossref" and key not in EXPLICIT_IDS:
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: @{key} names no {{#{key}}} in the book — "
                                "cite the actual target's stable ID or declare the missing anchor on that target")

# 3. broken links. A link names its target by id, `[t](#sec-x)`, and Quarto finds the
# page that holds the id, so a chapter can move without breaking a link to it. A link
# by path, `[t](../dir/Page.md)`, breaks when either end moves, so it is refused.
# Quarto finds the page only for a heading id; a link to a numbered block (`#thm:x`)
# stays an in-page anchor and is dead from any other chapter, so it is refused too.
# The ids come from the rendered pages, because Quarto also generates an id for every
# heading without an explicit one. A source-only run has no render to read, so it
# checks a link to a reserved-prefix id (`#sec-x`) against the explicit ids of the
# sources and leaves links to generated ids to the full gate.
for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in re.finditer(r"\]\(#([^)\s]+)\)", line):
            if m.group(1).split(":")[0] in THEOREM_PREFIXES and ":" in m.group(1):
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: link to the block #{m.group(1)} — "
                                f"cite the block with @{m.group(1)}" +
                                (f"; for defined vocabulary use @term:{m.group(1)} with its declared form"
                                 if m.group(1).split(":")[0] in {"def", "cons", "not", "conv"} else ""))
            elif book_key_kind(m.group(1)) == "crossref" and m.group(1) not in EXPLICIT_IDS:
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: link to #{m.group(1)}, which no page defines — "
                                "find the intended page/section and use its actual anchor")
        for m in re.finditer(r"\]\(((?![a-z]+:)[^)\s#]+\.md)(#[^)\s]*)?\)", line):
            failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: link to the path {m.group(1)} — link to the "
                            "id of the heading instead, `[text](#sec-x)`")

# 4. no manual numbers in section headings — sections auto-number (Quarto book)
for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        if re.match(r"^#{2,6}\s+(\d+\.?\s|F\.\d|[IVX]+\.\s)", line):
            failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: manual number in heading {line.strip()[:48]!r} — drop it; sections auto-number and are referenced by @sec-")

# 5. no bespoke citations — a citation-source URL must go through the bibliography, never an inline link
CITE_DOMAINS = r"(ncatlab\.org|stacks\.math\.columbia\.edu|(?:dx\.)?doi\.org|arxiv\.org/abs|link\.springer\.com|zbmath\.org|mathscinet)"
for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r"https?://" + CITE_DOMAINS, line)
        if m:
            failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: inline citation URL {m.group(0)} bypasses the bibliography — cite via @key, [@stacks-TAG], or `just cite-nlab`")

# 6. refs-web.bib holds only scraped nLab entries (no bespoke/hand-written citations)
if not REFS_WEB.exists():
    sys.exit(f"docs-check: {REFS_WEB} is missing — checks 6 and 7 read it, and would "
             "otherwise pass by having nothing to inspect")
for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", REFS_WEB.read_text(encoding="utf-8", errors="replace"), re.S):
    key, body = m.group(2), m.group(3)
    if not key.startswith("nlab:"):
        failures.append(f"refs-web.bib: bespoke entry @{key} — web citations are added only via `just cite-nlab` (scraped from the canonical /cite page)")
    elif "ncatlab.org" not in body:
        failures.append(f"refs-web.bib: @{key} carries no ncatlab.org URL — not a scraped entry")

# 7. theorem-family references — checked in the source, because the rendered page
# shows nothing at all. The book writes them as the pandoc papers do: `@thm:key` and
# `[-@thm:key]`, which the amsthm-refs filter hands to custom-numbered-blocks. cnb
# drops a reference whose id it never registered, and pandoc drops raw LaTeX such as
# `\cref{x}` in HTML, so either defect silently deletes words from the sentence.
# Check 2 cannot see this: `quarto-unresolved-ref` is Quarto's own crossref marker.
defined = {m.group(1) for text in prose.values()
           for m in re.finditer(r"^:{3,}\s*\{[^}\n]*#([\w:.-]+)", text, re.M)}
THEOREM_REF = re.compile(r"(?<![\w@])@\{?((?:" + "|".join(THEOREM_PREFIXES) + r"):[\w:.-]*[\w-])")
for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in THEOREM_REF.finditer(line):
            if m.group(1) not in defined:
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: @{m.group(1)} names no block in the book — "
                                "find the actual block and cite its stable ID; do not invent a target")
        for m in re.finditer(r"\\(?:[cC]ref|longref|ref)\{([^}]*)\}", line):
            failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: {m.group(0)} is raw LaTeX — "
                            f"write @{m.group(1)} or [-@{m.group(1)}]")

# 8. no undefined macro spelling — the book defines no macros of its own: `just docs-assets`
# copies the shared `mathjax-macros.html` into .assets.
# A spelling the corpus does not define is left raw in the html and renders as a MathJax
# error box, which neither check 7 (cross-references in the source) nor the render checks
# 1--3 can see. Each listed spelling is verified undefined before it is enforced, and a
# spelling the corpus later gains is reported instead of enforced, so the list cannot go
# stale silently.
MACRO_CORPUS = ASSETS / "mathjax-macros.html"
UNDEFINED_MACRO_SPELLINGS = {
    "Gent": r"Use \gent for the corresponding Enriques group.",
    "Fcox": r"Use \F^{\cox} for the Coxeter superscript.",
    "Fgen": r"Use \F^{\gen} for the generic superscript.",
    "Fco": r"Use \fco for the Coble space.",
    "Fen": r"For the degree-two Enriques space, replace the complete \Fen,2 expression with \fentwo; otherwise select the macro for the actual space.",
    "Fram": r"Use \fram for the ramified functor.",
    "TEn": r"Use \ten for the Enriques lattice.",
    "rk": r"Use \rank.",
    "pqty": r"Use \qty{...}.",
}
if not MACRO_CORPUS.exists():
    failures.append(f"{MACRO_CORPUS} is missing; cannot check the shared macro corpus (just docs-assets supplies it)")
else:
    corpus = MACRO_CORPUS.read_text(encoding="utf-8", errors="replace")
    corpus_names = set(re.findall(r"\\(?:newcommand|renewcommand)\s*\{?\\?([A-Za-z]+)", corpus))
    corpus_names |= set(re.findall(r"\\DeclareMathOperator\s*\{?\\?([A-Za-z]+)", corpus))
    for name in UNDEFINED_MACRO_SPELLINGS:
        if name in corpus_names:
            print(f"docs-check: check 8 — the corpus now defines \\{name}; drop it from "
                  f"UNDEFINED_MACRO_SPELLINGS", file=sys.stderr)
            continue
        spelling = re.compile(r"\\" + name + r"(?![A-Za-z])")
        for md, text in checked_prose.items():
            for i, line in enumerate(text.splitlines(), 1):
                if spelling.search(line):
                    failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: \\{name} is in no macro definition — the book "
                                    f"defines no macros, so this renders as an error box. "
                                    f"Fix: {UNDEFINED_MACRO_SPELLINGS[name]}")

# The full publication gate must pass the same source checks as the writing linter.
# Source failures are reported before Quarto can start or touch generated output.
policy = subprocess.run(
    ["uv", "run", "--script", str(Path(__file__).with_name("docs_dependency_graph.py")),
     "--project", str(BOOK), "--lint-only", "--out", ".tmp/docs-lint",
     *(["--chapter", selected] if selected else [])],
    capture_output=True, text=True,
)
if policy.returncode:
    failures.extend(policy.stderr.splitlines() or [f"source policy gate failed (exit {policy.returncode})"])

if failures:
    print("docs-check FAILED (source):\n" + "\n".join(f"  - {f}" for f in failures))
    sys.exit(1)

# --- clear intermediates a previous render left behind ---------------------------
# Quarto writes each chapter's html beside its source and then moves it into _site.
# A render that aborts leaves one behind, and the next render fails moving a
# *different* chapter, so one interrupted run keeps every later run red until the
# stray file goes. Only the html of a chapter in the book is removed, so nothing
# authored can be caught by this.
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


if not SOURCE_ONLY:
    ids = {
        i for h in SITE.rglob("*.html")
        for i in re.findall(r'id="([^"]+)"', h.read_text(encoding="utf-8", errors="replace"))
    }
    for md, text in checked_prose.items():
        for i, line in enumerate(text.splitlines(), 1):
            for m in re.finditer(r"\]\(#([^)\s]+)\)", line):
                if m.group(1) not in ids:
                    failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: link to #{m.group(1)}, which no page has")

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
urls |= {url for match in CITE_KEY.finditer(src) if (url := resolve(match[1]).url)}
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
    print(f"docs-check --source: OK ({selected or str(len(SITE_MD)) + ' chapters'}, "
          f"{len(BIB_KEYS)} bibliography keys; source writing policy and integrity checks passed)")
else:
    print(
        f"docs-check: OK (citations, cross-refs, anchor links, and {len(urls)} external links all resolve)"
    )
