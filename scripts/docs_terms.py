#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["panflute>=2.3", "pyyaml>=6.0"]
# ///
"""Build and validate the book's source-owned semantic term catalogue."""

from __future__ import annotations

import argparse
import dataclasses
import io
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import panflute as pf
import yaml

DEFINING = frozenset({"definition", "construction", "notation", "convention"})
TERM_PREFIX = "term:"
NAMED_FORM = re.compile(r"^([a-z][a-z0-9-]*)\s*\|\s*(.+)$")
PLAIN_FORM = re.compile(r"[A-Za-z0-9]+(?:[ -][A-Za-z0-9]+)*")


def parse(path: Path) -> tuple[pf.Doc, list[str]]:
    done = subprocess.run(["pandoc", "-f", "markdown", "-t", "json", str(path)],
                          capture_output=True, text=True, check=True)
    doc = pf.load(io.StringIO(done.stdout))
    warnings = [" ".join(line.split()) for line in done.stderr.splitlines() if line.strip()]
    return doc, warnings


def chapter_list(book: dict) -> list[str]:
    out: list[str] = []

    def walk(items: list) -> None:
        for item in items:
            if isinstance(item, str):
                out.append(item)
                continue
            part = item.get("part")
            if isinstance(part, str) and part.endswith(".md"):
                out.append(part)
            chapters = item.get("chapters")
            if isinstance(chapters, list):
                walk(chapters)

    walk(book["chapters"])
    return out


@dataclasses.dataclass(frozen=True)
class Form:
    display: str
    selector: str | None


def forms(defines: str) -> list[Form]:
    result = []
    for raw in defines.split(";"):
        display = " ".join(raw.split())
        if not display:
            continue
        named = NAMED_FORM.fullmatch(display)
        if named:
            result.append(Form(named[2], named[1]))
        else:
            selector = display.lower().replace(" ", "-") if PLAIN_FORM.fullmatch(display) else None
            result.append(Form(display, selector))
    return result


def defined_terms(defines: str) -> list[str]:
    return [form.display for form in forms(defines)]


@dataclasses.dataclass(frozen=True)
class Term:
    owner: str
    chapter: str
    display: str


@dataclasses.dataclass(frozen=True)
class TermError:
    chapter: str
    key: str
    reason: str


class Registry:
    def __init__(self) -> None:
        self.entries: dict[str, list[Term]] = defaultdict(list)
        self.uses: list[tuple[str, str]] = []
        self.errors: list[TermError] = []
        self.owners: dict[str, str] = {}

    def register(self, owner: str, chapter: str, defines: str) -> None:
        if not owner:
            return
        if owner in self.owners:
            self.errors.append(TermError(chapter, TERM_PREFIX + owner, "duplicate defining block"))
            return
        self.owners[owner] = chapter
        declared = forms(defines)
        if not declared:
            return
        base = TERM_PREFIX + owner
        self.entries[base].append(Term(owner, chapter, declared[0].display))
        for form in declared:
            if form.selector:
                key = f"{base}/{form.selector}"
                entry = Term(owner, chapter, form.display)
                if entry not in self.entries[key]:
                    self.entries[key].append(entry)

    def resolve(self, key: str) -> Term:
        candidates = self.entries.get(key, [])
        if not candidates:
            raise ValueError("unknown defining block or undeclared term form")
        if len(candidates) != 1:
            raise ValueError("ambiguous term form; declare distinct named forms")
        return candidates[0]

    def collect(self, doc: pf.Doc, chapter: str) -> None:
        def visit(element: pf.Element, _: pf.Doc) -> None:
            if isinstance(element, pf.Div):
                if DEFINING.intersection(element.classes):
                    self.register(element.identifier, chapter, element.attributes.get("defines", ""))
                if "@" + TERM_PREFIX in element.attributes.get("title", ""):
                    self.errors.append(TermError(chapter, element.attributes["title"], "term citations must be inline Markdown, not a raw title attribute"))
            elif isinstance(element, pf.Cite):
                keys = [c.id for c in element.citations if c.id.startswith(TERM_PREFIX)]
                if not keys:
                    return
                key = keys[0]
                citation = element.citations[0]
                if (len(element.citations) != 1 or citation.mode != "AuthorInText"
                        or citation.prefix or citation.suffix):
                    self.errors.append(TermError(chapter, key, "write one bare term citation, without a locator or citation cluster"))
                parent = element.parent
                while parent is not None:
                    if isinstance(parent, (pf.Emph, pf.Strong, pf.Link, pf.Image, pf.Span,
                                           pf.Strikeout, pf.SmallCaps, pf.Superscript, pf.Subscript)):
                        self.errors.append(TermError(chapter, key, "term styling and links belong to the renderer, not a wrapper"))
                        break
                    parent = parent.parent
                self.uses.extend((chapter, k) for k in keys)
            elif isinstance(element, (pf.Math, pf.RawInline)) and "@" + TERM_PREFIX in element.text:
                self.errors.append(TermError(chapter, element.text, "term citations must be outside raw TeX or HTML"))
            elif isinstance(element, pf.Str) and TERM_PREFIX in element.text and "@" + TERM_PREFIX in element.text:
                if not isinstance(element.parent, pf.Cite):
                    self.errors.append(TermError(chapter, element.text, "malformed term citation"))
        doc.walk(visit)

    def validate(self, *, all_forms: bool = False) -> list[TermError]:
        errors = list(self.errors)
        displays: dict[str, tuple[str, str]] = {}
        checked = list(self.uses)
        if all_forms:
            checked.extend((entries[0].chapter, key)
                           for key, entries in self.entries.items())
        for chapter, key in dict.fromkeys(checked):
            try:
                entry = self.resolve(key)
                displays.setdefault(entry.display, (chapter, key))
            except ValueError as exc:
                errors.append(TermError(chapter, key, str(exc)))
        if displays:
            text = "\n\n".join(f"::: {{#term-label-{i}}}\n{label}\n:::"
                               for i, label in enumerate(displays))
            result = subprocess.run(["pandoc", "-f", "markdown", "-t", "json"],
                                    input=text, capture_output=True, text=True, check=True)
            doc = pf.load(io.StringIO(result.stdout))
            parsed = {block.identifier: block for block in doc.content if isinstance(block, pf.Div)}
            for i, (chapter, key) in enumerate(displays.values()):
                block = parsed.get(f"term-label-{i}")
                if (block is None or len(block.content) != 1
                        or not isinstance(block.content[0], (pf.Para, pf.Plain))
                        or not all(isinstance(node, (pf.Str, pf.Space, pf.Math))
                                   and (not isinstance(node, pf.Math) or node.format == "InlineMath")
                                   for node in block.content[0].content)):
                    errors.append(TermError(chapter, key, "declared display must be unstyled inline text or mathematics"))
        return errors

    def export(self) -> dict[str, dict[str, str]]:
        return {key: dataclasses.asdict(entries[0])
                for key, entries in sorted(self.entries.items()) if len(entries) == 1}


def build_registry(project: Path) -> Registry:
    config = yaml.safe_load((project / "_quarto.yml").read_text())
    registry = Registry()
    for chapter in chapter_list(config["book"]):
        doc, _ = parse(project / chapter)
        registry.collect(doc, chapter)
    return registry


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path("."))
    parser.add_argument("--registry", type=Path)
    args = parser.parse_args()
    if args.registry:
        args.registry.unlink(missing_ok=True)
    registry = build_registry(args.project)
    errors = registry.validate()
    if errors:
        for error in errors:
            print(f"{error.chapter}: @{error.key}: {error.reason}", file=sys.stderr)
        raise SystemExit(1)
    if args.registry:
        temporary = args.registry.with_suffix(".tmp")
        temporary.write_text(json.dumps(registry.export(), ensure_ascii=False, indent=2) + "\n")
        temporary.replace(args.registry)
    print(f"docs-terms: {len(registry.export())} term forms; {len(registry.uses)} references verified")


if __name__ == "__main__":
    main()
