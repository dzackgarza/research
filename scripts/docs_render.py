#!/usr/bin/env python3
"""Render the Quarto book in parallel parts.

`quarto render` renders the chapters of a book one after another. It also renders one
chapter, or one directory of chapters, of a book that has the same configuration, and
then changes only the pages of those chapters. This script divides the chapters into
such units, renders the units with several Quarto processes, and joins the results.

Two Quarto processes in one project directory corrupt each other (`writing/.book/TRAPS.md`),
so each process has its own copy of `writing/.book`. The copies reach the same chapters
through the same relative links, and no chapter belongs to two units.

The book is rendered in two passes, for the reason `TRAPS.md` gives: a reference to a
block of a later chapter needs the registry that the whole book writes. Pass 1 gives the
state: the numbered-block registry, Quarto's cross-reference index and the works that each
chapter cites, from which Quarto makes the one reference list of the book. Pass 2 starts
every process from the joined state of pass 1 and gives the pages. Pass 2 writes the
state again; if it is not the state that pass 1 gave, the numbers on the pages are not
settled and the script stops.

On one machine, `python3 scripts/docs_render.py` runs both passes and leaves the site in
`writing/.book/_site`. CI divides each pass over several jobs:

    docs_render.py --pass 1 --shard 2/4 --out part       # each job of pass 1
    docs_render.py --pass 2 --shard 2/4 --state 'state-*' --out part
    docs_check.py --parts 'part-*'                       # one job joins and checks

A figure needs TeX Live, and pass 1 needs no figure, so one job compiles the figures
beside pass 1 with `docs_render.py --figures`. The filter `~/.pandoc/filters/tikzcd.lua`
stores a figure under the hash of its source, and pass 2 takes it from there.

Quarto command from $QUARTO (default `uvx --from quarto-cli quarto`).
"""

import argparse
import glob
import html
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from queue import Empty, SimpleQueue

DOCS = Path("writing").resolve()
BOOK = DOCS / ".book"
REGISTRY = "._htmlbook_xref.json"
TERMS = "._term_registry.json"
XREF = Path(".quarto") / "xref"
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
QUARTO = shlex.split(os.environ.get("QUARTO", "uvx --from quarto-cli quarto"))


def chapter_list() -> list[str]:
    """The chapters of the book, in reading order."""
    return re.findall(
        r"^\s+-\s+(?:part:\s+)?([A-Za-z0-9._/-]+\.md)\s*$",
        (BOOK / "_quarto.yml").read_text(),
        re.MULTILINE,
    )


def weight(chapters: list[str]) -> int:
    """Render time in arbitrary units: a constant for each chapter plus its length."""
    return sum(40_000 + (BOOK / name).stat().st_size for name in chapters)


def units(chapters: list[str], limit: int) -> list[tuple[str, list[str]]]:
    """Divide the chapters into arguments of `quarto render`.

    Quarto renders the chapters whose path starts with the directory it is given. One
    process for a directory starts once, so a directory is one unit unless it is
    heavier than `limit`.
    """
    found = []

    def divide(prefix: str, inside: list[str]) -> None:
        for head in dict.fromkeys(
            prefix + name.removeprefix(prefix).split("/")[0] for name in inside
        ):
            below = [name for name in chapters if name.startswith(head)]
            exact = [
                name for name in inside if name == head or name.startswith(head + "/")
            ]
            if len(exact) == 1:
                found.append((exact[0], exact))
            elif below == exact and weight(exact) <= limit:
                found.append((head, exact))
            else:
                divide(head + "/", exact)

    divide("", chapters)
    return sorted(found, key=lambda unit: -weight(unit[1]))


def shard(parts: list[tuple[str, list[str]]], index: int, count: int):
    """The units of shard `index` of `count`; the heaviest unit goes to the lightest shard."""
    bins = [[] for _ in range(count)]
    load = [0] * count
    for unit in parts:
        lightest = load.index(min(load))
        bins[lightest].append(unit)
        load[lightest] += weight(unit[1])
    return bins[index - 1]


def owned_state(project: Path, chapters: list[str]) -> dict:
    """The registry entries and cross-reference index files that `chapters` wrote."""
    stems = {name.removesuffix(".md") for name in chapters}
    registry = json.loads((project / REGISTRY).read_text())
    index = json.loads((project / XREF / "INDEX").read_text())
    return {
        "registry": {k: v for k, v in registry.items() if v["file"] in stems},
        "index": {name: index[name] for name in chapters if name in index},
        "entries": {
            entry: json.loads((project / XREF / entry).read_text())
            for name in chapters
            for entry in index.get(name, {}).values()
        },
        "cites": {
            name: page_cites(project / "_site" / Path(name).with_suffix(".html"))
            for name in chapters
        },
    }


def page_cites(page: Path) -> list[str]:
    """The keys of the works that a page cites, as Quarto reads them from the page."""
    found = re.findall(r'data-cites="([^"]*)"', page.read_text())
    return sorted({key for keys in found for key in html.unescape(keys).split()})


def write_cites(site: Path, cites: dict[str, list[str]]) -> None:
    """Give Quarto the citations of the chapters that another process renders.

    The chapter with the `#refs` block lists the works of the whole book. Quarto reads
    them from the pages of the site that the current render did not write, so each page
    that is not there yet is a page with the citations alone. `collect` leaves it out.
    """
    for name, keys in cites.items():
        page = site / Path(name).with_suffix(".html")
        if not page.exists():
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(
                "<!DOCTYPE html><html><body>"
                f'<span class="citation" data-cites="{html.escape(" ".join(keys))}">'
                "</span></body></html>"
            )


def join_states(states: list[dict]) -> dict:
    return {
        kind: {key: value for state in states for key, value in state[kind].items()}
        for kind in ("registry", "index", "entries", "cites")
    }


def write_state(project: Path, state: dict) -> None:
    (project / XREF).mkdir(parents=True, exist_ok=True)
    (project / REGISTRY).write_text(json.dumps(state["registry"]))
    (project / XREF / "INDEX").write_text(json.dumps(state["index"]))
    for entry, value in state["entries"].items():
        (project / XREF / entry).write_text(json.dumps(value))


def take(todo: SimpleQueue):
    try:
        return todo.get_nowait()
    except Empty:
        return None


def render(parts, state: dict | None, site: Path, number: int) -> tuple[dict, str]:
    """Render the units; put their pages in `site`; return their state and the log."""
    todo: SimpleQueue = SimpleQueue()
    for unit in parts:
        todo.put(unit)
    environment = {**os.environ, "DOCS_PART": "1", "DOCS_PASS": str(number)}

    def worker(project: Path):
        shutil.copytree(
            BOOK,
            project,
            symlinks=True,
            ignore=shutil.ignore_patterns(
                "_site", ".quarto", REGISTRY, "list-of-*.qmd"
            ),
        )
        if state:
            write_state(project, state)
            write_cites(project / "_site", state["cites"])
        done, logs = [], []
        while (unit := take(todo)) is not None:
            target, chapters = unit
            proc = subprocess.run(
                [*QUARTO, "render", str(project / target), "--no-clean"],
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                env=environment,
            )
            logs.append(proc.stdout)
            if proc.returncode != 0:
                while take(todo) is not None:
                    pass
                sys.exit(
                    f"{proc.stdout}\ndocs-render: `quarto render {target}` failed "
                    f"on pass {number} (exit {proc.returncode})"
                )
            done += chapters
        if done:
            collect(project / "_site", done, site)
        return (owned_state(project, done) if done else None), "".join(logs)

    count = min(os.cpu_count() or 1, len(parts))
    with tempfile.TemporaryDirectory(prefix=".book-", dir=DOCS) as scratch:
        # Each copy is a child of `writing/`, because the links in `.book` are relative.
        projects = [Path(f"{scratch}-{i}") for i in range(count)]
        try:
            with ThreadPoolExecutor(count) as pool:
                results = list(pool.map(worker, projects))
        finally:
            for project in projects:
                shutil.rmtree(project, ignore_errors=True)
    return join_states([own for own, _ in results if own]), "".join(
        log for _, log in results
    )


def collect(source: Path, chapters: list[str], site: Path) -> None:
    """Copy the pages of `chapters` and every other file of a partial site into `site`."""
    pages = {Path(name).with_suffix(".html") for name in chapters}
    book_pages = {Path(name).with_suffix(".html") for name in chapter_list()} | {
        Path("index.html")
    }
    part = site / ".parts" / f"{source.parent.name}-{chapters[0].replace('/', '_')}"
    part.mkdir(parents=True)
    for path in source.rglob("*"):
        name = path.relative_to(source)
        if path.is_dir() or (name in book_pages and name not in pages):
            continue
        target = (
            part / name if str(name) in ("search.json", "sitemap.xml") else site / name
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def finish(site: Path) -> None:
    """Join the search index and the sitemap, then run the steps that need the whole site."""
    order = {
        str(Path(name).with_suffix(".html")): i for i, name in enumerate(chapter_list())
    }
    search, places = [], {}
    base = re.search(
        r"^\s+site-url:\s*(\S+)", (BOOK / "_quarto.yml").read_text(), re.MULTILINE
    )[1]
    for part in sorted((site / ".parts").iterdir()):
        search += json.loads((part / "search.json").read_text())
        for url in ET.parse(part / "sitemap.xml").getroot():
            page = url.findtext(f"{{{SITEMAP}}}loc").removeprefix(base)
            if page in order:
                places[page] = url
    search.sort(key=lambda doc: order[doc["href"].split("#")[0]])
    (site / "search.json").write_text(json.dumps(search, indent=2, ensure_ascii=False))
    ET.register_namespace("", SITEMAP)
    urlset = ET.Element(f"{{{SITEMAP}}}urlset")
    urlset.extend(places[page] for page in sorted(places, key=order.get))
    ET.ElementTree(urlset).write(
        site / "sitemap.xml", encoding="UTF-8", xml_declaration=True
    )
    shutil.rmtree(site / ".parts")

    missing = [page for page in order if not (site / page).is_file()]
    if missing:
        sys.exit("docs-render: these chapters have no page: " + ", ".join(missing))
    book_scripts("copy-resources.sh", "dependency-graph.sh")


def book_scripts(*names: str) -> None:
    """Run the project scripts of `_quarto.yml` that a partial render leaves out."""
    for name in names:
        subprocess.run(
            [f".assets/{name}"],
            check=True,
            cwd=BOOK,
            env={**os.environ, "QUARTO_PROJECT_OUTPUT_DIR": str(BOOK / "_site")},
        )


def numbers(value):
    """`value` with its lists sorted, because the filters write them in no fixed order.

    A list of integers is a section number, whose order counts. The caption of a figure is
    left out: a caption that refers to a later chapter has no number for it in pass 1, and
    no page reads the caption of another chapter's figure.
    """
    if isinstance(value, dict):
        return {key: numbers(item) for key, item in value.items() if key != "caption"}
    if isinstance(value, list) and not all(isinstance(item, int) for item in value):
        return sorted((numbers(item) for item in value), key=json.dumps)
    return value


def settled(before: dict, after: dict) -> None:
    """Stop unless pass 2 wrote for its chapters the state that pass 1 gave it.

    The index of definitions repeats the text of other chapters, with its citations, only in
    pass 2. The one reference list of the book needs the works that all chapters cite together,
    so a work that pass 2 finds in a chapter counts when pass 1 found it in any chapter.
    """
    changed = [
        f"{key}\n  pass 1: {json.dumps(first)}\n  pass 2: {json.dumps(second)}"
        for kind in ("registry", "index", "entries")
        for key in sorted(after[kind])
        if (first := numbers(before[kind].get(key)))
        != (second := numbers(after[kind][key]))
    ]
    cited = {work for works in before["cites"].values() for work in works}
    changed += [
        f"{key}\n  works that no chapter cites in pass 1: {json.dumps(new)}"
        for key, works in sorted(after["cites"].items())
        if (new := sorted(set(works) - cited))
    ]
    if changed:
        sys.exit(
            "docs-render: pass 2 gives other numbers than pass 1 for\n"
            + "\n".join(changed)
        )


def render_book() -> str:
    """Both passes on this machine; returns the log of the second."""
    chapters = chapter_list()
    parts = units(chapters, weight(chapters) // 24)
    book_scripts("term-registry.sh")
    with tempfile.TemporaryDirectory(prefix="docs-render-") as scratch:
        first, _ = render(parts, None, Path(scratch) / "first", 1)
        shutil.rmtree(BOOK / "_site", ignore_errors=True)
        second, log = render(parts, first, BOOK / "_site", 2)
    settled(first, second)
    write_state(BOOK, second)
    finish(BOOK / "_site")
    return log


def join_parts(pattern: str) -> str:
    """Join the output directories of the jobs of pass 2; returns their logs."""
    site = BOOK / "_site"
    shutil.rmtree(site, ignore_errors=True)
    folders = [Path(p) for p in sorted(glob.glob(pattern))]
    for folder in folders:
        shutil.copytree(folder / "site", site, dirs_exist_ok=True)
    states = [json.loads((folder / "state.json").read_text()) for folder in folders]
    write_state(BOOK, join_states(states))
    shutil.copyfile(folders[0] / TERMS, BOOK / TERMS)
    finish(site)
    return "".join((folder / "log.txt").read_text() for folder in folders)


def compile_figures() -> None:
    """Compile the TikZ figures of all chapters into the store of the TikZ filter."""

    def compile_chapter(name: str) -> str:
        proc = subprocess.run(
            [
                "pandoc",
                "--from=markdown",
                "--to=html",
                "--mathjax",
                "--output=/dev/null",
            ]
            + [
                f"--lua-filter={Path.home()}/.pandoc/filters/tikzcd.lua",
                str(BOOK / name),
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            sys.exit(
                f"docs-render: the figures of {name} do not compile\n{proc.stderr}"
            )
        return proc.stderr

    names = [
        n for n in chapter_list() if re.search("tikz|dynkin", (BOOK / n).read_text())
    ]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for name, messages in zip(names, pool.map(compile_chapter, names), strict=True):
            print(f"docs-render: figures of {name}\n{messages}".rstrip())


def main() -> None:
    parser = argparse.ArgumentParser(description="render the docs book in parallel")
    parser.add_argument("--pass", dest="number", type=int, choices=(1, 2))
    parser.add_argument(
        "--figures", action="store_true", help="compile the figures only"
    )
    parser.add_argument("--shard", default="1/1", help="K/N: part K of N")
    parser.add_argument("--state", help="pattern of the output directories of pass 1")
    parser.add_argument("--out", type=Path, help="output directory of this part")
    args = parser.parse_args()
    if args.figures:
        compile_figures()
        return
    if args.number is None:
        render_book()
        return
    chapters = chapter_list()
    index, count = map(int, args.shard.split("/"))
    mine = shard(units(chapters, weight(chapters) // 24), index, count)
    before = None
    if args.number == 2:
        firsts = [Path(p) for p in sorted(glob.glob(args.state))]
        before = join_states(
            [json.loads((first / "state.json").read_text()) for first in firsts]
        )
        shutil.copyfile(firsts[0] / TERMS, BOOK / TERMS)
    else:
        book_scripts("term-registry.sh")
    after, log = render(mine, before, args.out / "site", args.number)
    if before:
        settled(before, after)
    else:
        shutil.rmtree(args.out / "site")
    (args.out / "state.json").write_text(json.dumps(after))
    shutil.copyfile(BOOK / TERMS, args.out / TERMS)
    (args.out / "log.txt").write_text(log)


if __name__ == "__main__":
    main()
