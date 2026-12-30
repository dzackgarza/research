"""Place passage links beside the corresponding citeproc citations in a Quarto book."""

from collections import defaultdict, deque
from dataclasses import dataclass
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from pandoc_authoring import resolve as resolve_form
import re
from urllib.parse import unquote


VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
PASSAGES = re.compile(r'<span class="literature-passage-links">.*?</span>', re.DOTALL)


@dataclass
class Element:
    tag: str
    scope: tuple[str, str] | None
    previous_block: str | None = None
    works: list[str] | None = None
    biblioref: str | None = None
    enclosing_links: list[str] | None = None


class Chapter(HTMLParser):
    def __init__(self, html, occurrences):
        super().__init__()
        self.html = html
        self.lines = [0, *(m.end() for m in re.finditer("\n", html))]
        self.pending = defaultdict(deque)
        self.blocks = set()
        for occurrence in occurrences:
            block = occurrence["block"]
            self.blocks.add(block)
            self.pending[block, occurrence["part"]].append(occurrence)
        self.stack = [Element("", None)]
        self.anchors = []
        self.edits = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        parent = self.stack[-1]
        scope = parent.scope
        classes = (attrs.get("class") or "").split()
        block = attrs.get("id")
        if block in self.blocks:
            scope = block, "statement"
        elif tag == "div" and "proof" in classes:
            scope = (parent.previous_block, "proof") if parent.previous_block else None
        parent.previous_block = block if block in self.blocks else None
        if tag in VOID:
            return
        element = Element(tag, scope)
        if scope in self.pending:
            if tag == "span" and "citation" in classes:
                element.works = attrs["data-cites"].split()
                self.anchors = []
            elif tag == "a" and attrs.get("role") == "doc-biblioref":
                element.biblioref = unquote(attrs["href"].partition("#ref-")[2])
        self.stack.append(element)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            element = self.stack[index]
            if element.tag == tag:
                del self.stack[index:]
                if element.works is not None or element.biblioref is not None:
                    line, column = self.getpos()
                    end = self.html.index(">", self.lines[line - 1] + column) + 1
                    if element.biblioref is not None:
                        self.anchors.append((element.biblioref, end))
                    else:
                        self.citation(element, end)
                if element.enclosing_links:
                    line, column = self.getpos()
                    end = self.html.index(">", self.lines[line - 1] + column) + 1
                    self.insert(end, element.enclosing_links)
                break

    def citation(self, element, end):
        queue = self.pending[element.scope]
        positions = defaultdict(deque)
        for work, offset in self.anchors:
            positions[work].append(offset)
        works = element.works
        if len(works) == 1 and len(self.anchors) == 1:
            works = [self.anchors[0][0]]
        for work in works:
            source_work = queue[0]["work"] if queue else None
            rendered_work = resolve_form(source_work).work if source_work else source_work
            if rendered_work != work:
                expected = (queue[0]["work"], queue[0]["locator"]) if queue else None
                raise ValueError(f"{element.scope}: rendered @{work}, expected {expected}")
            row = queue.popleft()
            links = [
                f'<a href="{escape(link["href"], quote=True)}">{escape(link["label"])}</a>'
                for link in row["links"]
            ]
            outer = next((item for item in reversed(self.stack) if item.tag == "a"), None)
            if outer is not None:
                if outer.enclosing_links is None:
                    outer.enclosing_links = []
                outer.enclosing_links.extend(links)
            else:
                offset = positions[work].popleft() if positions[work] else end
                self.insert(end if len(element.works) == 1 else offset, links)

    def insert(self, offset, links):
        markup = '<span class="literature-passage-links"> [' + ", ".join(links) + "]</span>" if links else ""
        previous = PASSAGES.match(self.html, offset)
        self.edits.append((offset, previous.end() if previous else offset, markup))

    def render(self):
        self.feed(self.html)
        self.close()
        for scope, queue in self.pending.items():
            if queue:
                row = queue[0]
                raise ValueError(f"{scope}: missing rendered citation @{row['work']}, {row['locator']}")
        pieces = []
        start = 0
        for offset, end, markup in sorted(self.edits):
            pieces.extend((self.html[start:offset], markup))
            start = end
        pieces.append(self.html[start:])
        return "".join(pieces)


def link_citations(site: Path, by_chapter: dict) -> None:
    for chapter, occurrences in by_chapter.items():
        path = site / chapter
        original = path.read_bytes().decode("utf-8")
        try:
            updated = Chapter(original, occurrences).render()
        except ValueError as exc:
            raise ValueError(f"{chapter}: {exc}") from exc
        if updated != original:
            path.write_bytes(updated.encode("utf-8"))
