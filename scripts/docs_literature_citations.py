"""Place passage links beside the corresponding citeproc citations in a Quarto book."""

from collections import defaultdict, deque
from dataclasses import dataclass
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote


VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
FOOTNOTE = re.compile(r'<li id="(fn\d+)">(.*?)(?=<li id="fn\d+">|</section>)', re.DOTALL)
CITES = re.compile(r'<span class="citation" data-cites="([^"]*)"')
PASSAGES = re.compile(r'<span class="literature-passage-links">.*?</span>', re.DOTALL)


@dataclass
class Element:
    tag: str
    scope: tuple[str, str] | None
    previous_block: str | None = None
    works: list[str] | None = None
    biblioref: str | None = None
    enclosing_links: list[str] | None = None
    title: bool = False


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
        self.title_scope = None
        # A footnote prints at the chapter's end, but the source cites it where it is marked.
        self.footnotes = {
            note: sum(len(works.split()) for works in CITES.findall(text))
            for note, text in FOOTNOTE.findall(html)
        }
        self.unmatched = {}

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
        elif "footnote-ref" in classes and scope in self.pending:
            note = attrs["href"].partition("#")[2]
            queue = self.pending[scope]
            taken = min(self.footnotes.pop(note, 0), len(queue))
            if taken:
                self.pending[note, scope].extend(queue.popleft() for _ in range(taken))
        elif (note := next((key for key in self.pending if key[0] == block), None)) is not None:
            scope = note
        parent.previous_block = block if block in self.blocks else None
        if tag in VOID:
            return
        # A numbered block opens with its printed number and title in <strong>.
        opens_block = self.title_scope is not None and tag == "strong"
        if block in self.blocks:
            self.title_scope = scope
        elif tag != "p":
            self.title_scope = None
        element = Element(tag, scope, title=opens_block or parent.title)
        if scope in self.pending and not element.title:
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
                    self.insert(element.scope, end, element.enclosing_links)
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
            rendered_work = "The25" if source_work and source_work.startswith("stacks-") else source_work
            if rendered_work != work:
                expected = (queue[0]["work"], queue[0]["locator"]) if queue else None
                self.unmatched.setdefault(element.scope, f"rendered @{work}, expected {expected}")
                return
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
                self.insert(element.scope, end if len(element.works) == 1 else offset, links)

    def insert(self, scope, offset, links):
        markup = '<span class="literature-passage-links"> [' + ", ".join(links) + "]</span>" if links else ""
        previous = PASSAGES.match(self.html, offset)
        self.edits.append((scope, offset, previous.end() if previous else offset, markup))

    def render(self):
        self.feed(self.html)
        self.close()
        for scope, queue in self.pending.items():
            if queue:
                row = queue[0]
                self.unmatched.setdefault(
                    scope, f"missing rendered citation @{row['work']}, {row['locator']}")
        pieces = []
        start = 0
        for offset, end, markup in sorted(
            edit for scope, *edit in self.edits if scope not in self.unmatched
        ):
            pieces.extend((self.html[start:offset], markup))
            start = end
        pieces.append(self.html[start:])
        return "".join(pieces)


def link_citations(site: Path, by_chapter: dict) -> list[dict]:
    unlinked = []
    for chapter, occurrences in by_chapter.items():
        path = site / chapter
        original = path.read_bytes().decode("utf-8")
        rendered = Chapter(original, occurrences)
        updated = rendered.render()
        # A block whose citations cannot be paired in order keeps them unlinked.
        for (block, part), reason in rendered.unmatched.items():
            unlinked.append({"chapter": occurrences[0]["chapter"], "block": block, "part": part,
                             "reason": f"Citations not linked in place: {reason}"})
        if updated != original:
            path.write_bytes(updated.encode("utf-8"))
    return unlinked
