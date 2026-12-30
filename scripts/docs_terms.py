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

from pandoc_authoring import CLASS_NAMES, DEFINING, TERM_PREFIX, Form, forms, term_uses


def parse(path: Path) -> tuple[pf.Doc, list[str]]:
    done = subprocess.run(["pandoc", "-f", "markdown", "-t", "json", str(path)],
                          capture_output=True, text=True, check=True)
    doc = pf.load(io.StringIO(done.stdout))

    def normalize(element: pf.Element, _: pf.Doc) -> None:
        if isinstance(element, pf.Div):
            element.classes = [CLASS_NAMES.get(name, name) for name in element.classes]

    doc.walk(normalize)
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
            if isinstance(element, pf.Div) and DEFINING.intersection(element.classes):
                self.register(element.identifier, chapter, element.attributes.get("defines", ""))

        doc.walk(visit)
        for node, key, reason in term_uses(doc.to_json()):
            if reason:
                self.errors.append(TermError(chapter, key, reason))
            if node["t"] == "Cite":
                self.uses.append((chapter, key))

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
    parser.add_argument("--lint-context", type=Path,
                        help="write Flowmark term selectors from the book sources")
    parser.add_argument("--buffer", type=Path,
                        help="exclude the active file so Flowmark supplies its current declarations")
    args = parser.parse_args()
    if args.buffer and not args.lint_context:
        parser.error("--buffer requires --lint-context")
    if args.registry:
        args.registry.unlink(missing_ok=True)
    registry = build_registry(args.project)
    if args.lint_context:
        terms: dict[str, list[str]] = {}
        for key, entries in registry.entries.items():
            for entry in entries:
                if args.buffer and (args.project / entry.chapter).resolve() == args.buffer.resolve():
                    continue
                selector = key.removeprefix(TERM_PREFIX + entry.owner).removeprefix("/")
                terms.setdefault(entry.owner, []).append(selector)
        args.lint_context.write_text(json.dumps({"references": {"terms": terms}}) + "\n")
        if not args.registry:
            return
    errors = registry.validate(all_forms=True)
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
