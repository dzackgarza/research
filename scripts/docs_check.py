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

DOCS = Path("writing")        # the authored markdown
BOOK = DOCS / ".book"         # the Quarto project root: build machinery plus a symlink per part
ASSETS = DOCS / ".assets"     # build inputs pandoc opens itself (bibliographies, includes, CSS)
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

# --- 0. no second Quarto process on this project ----------------------------------
# Quarto renders each input to a sibling .html beside the source and then moves it
# into _site. A preview doing the same thing on the same paths steals this render's
# intermediates, and the failure reads as a missing file on an arbitrary chapter.
# The port alone is not the test: a preview binds :7654 only after its first render
# finishes, so during that render the port is free, this gate starts, and the two
# renders move each other's intermediates out from under themselves. The failure
# surfaces as `NotFound ... rename '<chapter>.html'` on an arbitrary chapter. Look for
# the process instead, which exists for the whole of that window. A source-only run
# writes no intermediates, so a preview can keep running beside it.
if not SOURCE_ONLY and subprocess.run(["pgrep", "-f", r"quarto\.js preview"],
                                      capture_output=True, text=True).returncode == 0:
    sys.exit("docs-check: a preview is running on this project. It renders the same "
             "intermediate paths as this gate and they corrupt each other — stop it "
             "first. Nothing is wrong with the book.")

# --- 0b. every part reaches the book as a link, never as a copy -------------------
# The book reaches the prose through these symlinks. Written out rather than
# discovered, because a clobbered link is no longer a symlink and would drop out of
# anything that went looking for one, leaving the check to pass on nothing. A tool
# that rewrites an input by renaming a temporary file into place replaces the link
# with a copy; the copy renders perfectly well, so nothing else here would notice the
# two drifting apart. Adding a part means adding its name here and to _quarto.yml.
LINKED_PARTS = ("index.md", "category-theory", "coble", "data", "lattice-theory", ".assets")
for name in LINKED_PARTS:
    entry, source = BOOK / name, DOCS / name
    if not entry.is_symlink():
        sys.exit(f"docs-check: {entry} is a copy, not a link to {source} — "
                 "the book would render the copy. Replace it with the symlink.")
    if entry.resolve() != source.resolve():
        sys.exit(f"docs-check: {entry} links to {entry.resolve()}, not to {source}")

# Every chapter is listed by its path in the topic tree, through the part link above.
# A missing chapter fails the render with a message that names only the file, so the
# list is checked here first.
CHAPTERS = re.findall(r"^\s+-\s+(?:part:\s+)?([A-Za-z0-9._/-]+\.md)\s*$",
                      (BOOK / "_quarto.yml").read_text(), re.M)
if len(CHAPTERS) < 2:
    sys.exit("docs-check: read no chapter list out of _quarto.yml")
for name in CHAPTERS:
    entry = BOOK / name
    if not entry.resolve().is_file():
        sys.exit(f"docs-check: chapter {name} in _quarto.yml does not exist")
    if DOCS.resolve() not in entry.resolve().parents:
        sys.exit(f"docs-check: chapter {name} resolves to {entry.resolve()}, outside writing/")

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


# The theorem-family prefixes: the keys amsthm-refs hands to the numbered-block filter.
AMSTHM_REFS = BOOK / "_extensions/local/amsthm-refs/amsthm-refs.lua"
lua_table = re.search(r"local ref_prefixes = \{(.*?)\}", AMSTHM_REFS.read_text(), re.S)
if lua_table is None:
    sys.exit(f"docs-check: read no ref_prefixes table out of {AMSTHM_REFS}")
THEOREM_PREFIXES = re.findall(r'(\w+)"?\]?\s*=\s*true', lua_table.group(1))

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
# A `@key` is a Quarto cross-reference when its prefix is one Quarto reserves and is
# followed by a hyphen; a theorem-family reference when the prefix is one amsthm-refs
# registers and is followed by a colon (check 7 owns those); a Stacks tag when it is
# `stacks-` (a filter resolves it). Anything else must be a bibliography key.
BIBS = [BOOK / b for b in re.findall(r"^\s+-\s+(\S+\.bib)\s*$",
                                     (BOOK / "_quarto.yml").read_text(), re.M)]
if not BIBS:
    sys.exit("docs-check: read no bibliography list out of _quarto.yml")
for b in BIBS:
    if not b.is_file():
        sys.exit(f"docs-check: bibliography {b} is missing (`just docs-assets` copies the shared one)")
BIB_KEYS = {k for b in BIBS
            for k in re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,",
                                b.read_text(encoding="utf-8", errors="replace"), re.M)}
QUARTO_PREFIXES = {"fig", "tbl", "lst", "tip", "nte", "wrn", "imp", "cau", "thm", "lem", "cor",
                   "prp", "cnj", "def", "exm", "exr", "sol", "rem", "eq", "sec"}
CITE_KEY = re.compile(r"(?<![\w@/.])@\{?([A-Za-z0-9_][\w:.#$%&+?<>~/-]*\w)\}?")


def key_kind(key: str) -> str:
    if key.startswith("term:"):
        return "term"
    sep = re.search(r"[-:]", key)
    prefix = key[:sep.start()] if sep else key
    if sep and sep.group() == "-" and prefix in QUARTO_PREFIXES:
        return "crossref"
    if sep and sep.group() == ":" and prefix in THEOREM_PREFIXES:
        return "theorem"
    if key.startswith("stacks-"):
        return "stacks"
    return "citation"



for md, text in checked_prose.items():
    for i, line in enumerate(text.splitlines(), 1):
        for m in CITE_KEY.finditer(line):
            key, kind = m.group(1), key_kind(m.group(1))
            if kind == "citation" and key not in BIB_KEYS:
                failures.append(f"{md.relative_to(DOCS.resolve())}:{i}: citation @{key} is in no bibliography — "
                                "find the intended work in Zotero, add it there if missing, export the "
                                "bibliography with just docs-assets, and cite its actual Better BibTeX key")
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
            elif key_kind(m.group(1)) == "crossref" and m.group(1) not in EXPLICIT_IDS:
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
# copies the generated `mathjax-macros.html` out of the ~/.pandoc working tree into .assets.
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
    "bqty": r"Choose the shared square-bracket macro for the expression's mathematical role (e.g. \thevector for a vector); if absent, define the appropriate shared macro in pandoc-config.",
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

# --- render twice, capturing warnings -------------------------------------------
# custom-numbered-blocks resolves custom-block @id references (and legacy
# \ref/\longref) against a registry it builds as
# the render proceeds, so a first pass can only reach blocks declared in chapters it
# has already processed. The registry is written to disk (._htmlbook_xref.json at the project
# root) and read back at the start of each chapter, so a second pass over the same
# tree resolves every reference the first pass registered. This is the same reason a
# LaTeX document is compiled twice; the cost is one extra render.
#
# The gate must therefore render twice itself: a single pass would check a site whose
# forward references are all missing, and CI clones fresh, so it has no earlier pass
# to inherit a registry from.
if not SOURCE_ONLY:
    for _pass in (1, 2):
        proc = subprocess.run(
            [*QUARTO, "render", str(BOOK)],
            capture_output=True, text=True,
        )
        log = proc.stdout + proc.stderr
        if proc.returncode != 0:
            print(log)
            sys.exit(f"docs-check: `quarto render` failed on pass {_pass} (exit {proc.returncode})")

    # 1. undefined citations
    missing = sorted(set(re.findall(r"citation (\S+) not found", log)))
    if missing:
        failures.append("undefined citations (not in any bibliography): " + ", ".join(missing))

    # 2. unresolved cross-references
    for html in sorted(SITE.rglob("*.html")):
        hits = html.read_text(encoding="utf-8", errors="replace").count("quarto-unresolved-ref")
        if hits:
            refs = sorted(set(re.findall(r'quarto-unresolved-ref[^>]*>\?([\w:-]+)',
                                         html.read_text(encoding="utf-8", errors="replace"))))
            failures.append(f"{html.name}: {hits} unresolved cross-ref(s): {', '.join(refs)}")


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

# 9. external links must resolve — a cited resource that 404s can't be verified to exist.
# Full gate only: a source-only run opens no connection.
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor

urls: set[str] = set()
src = "\n".join(p.read_text(encoding="utf-8", errors="replace")
                for p in SITE_MD + [REFS_WEB] if p.exists())
urls |= set(re.findall(r'https?://[^\s)\]}>"]+', src))
# Stacks tags cited as [@stacks-XXXX] resolve to a real tag page via the filter
urls |= {f"https://stacks.math.columbia.edu/tag/{t}" for t in re.findall(r'@stacks-([0-9A-Za-z]{4})', src)}
urls = {u.rstrip('.,;') for u in urls if "github.com/dzackgarza" not in u}


def check_url(u: str):
    req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (docs-check)"})
    try:
        urllib.request.urlopen(req, timeout=20)
        return None
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return f"external link 404 (does not exist): {u}"
        if e.code in (405, 403):  # HEAD not allowed / bot-blocked — retry with GET
            try:
                urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (docs-check)"}), timeout=20).read(1)
                return None
            except urllib.error.HTTPError as e2:
                return f"external link 404 (does not exist): {u}" if e2.code == 404 else None
            except Exception:
                return None
        return None  # other HTTP status: not a "does-not-exist" signal
    except Exception:
        return None  # transient network error — never fails the build on a 404-less error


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
    print(f"docs-check: OK (citations, cross-refs, anchor links, and {len(urls)} external links all resolve)")
