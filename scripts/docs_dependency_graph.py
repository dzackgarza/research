#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["networkx>=3.4", "panflute>=2.3", "pydot>=3.0", "pyyaml>=6.0"]
# ///
"""Logical dependency graph of the docs book's numbered blocks.

The graph is a `networkx.DiGraph`. Its nodes are the numbered blocks (theorem,
lemma, definition, ... -- the classes `custom-numbered-blocks` lists in
`_quarto.yml`), keyed by their ids. An edge `a -> b` says that `a` uses `b`: the
statement of `a`, or a proof linked to `a`, cites `b` as `@b`, `[@b]` or
`[-@b]`. The references are the whole dependency record, so a block that uses a
result without citing it is an authoring defect and the graph cannot see it.

A cited result of another work is a node too, of kind `reference`: a block that cites
`[@AEGS25, Lem. 3.9]` has an edge to the node `AEGS25 Lem. 3.9`, whose `work` is
`AEGS25`. Spellings of one result are one node ("Theorem 2" and "Thm. 2"); see
`cited_results`. A citation of a whole work, or of a chapter, section or page of one,
names no result: it says where something comes from or summarizes the work, so it makes
no node and no edge. Results of other works have no outgoing edges, so every chain of
uses ends at a definition, an uncited block or the literature.

A `::: {.proof proves="lem:example"}` div names its statement by ID anywhere
in the book. Edge attributes `statement` and `proof` record
which part of `a` cites `b`. `relation` is `uses` when both blocks belong to the
logical development (LOGICAL below) and `mentions` when either is commentary.

The chapters are parsed by pandoc (through panflute), in `book.chapters` order;
each node's `position` is its index in that order, and an edge's `forward` says
the cited block comes later. In the graph export a forward edge is information; the source linter rejects forward
mathematical prerequisites.

Findings, each one a defect in the book:
  - a reference to a theorem-family id that no block defines;
  - a cycle of `uses` edges (circular definitions or proofs);
  - a proof without a unique theorem-like target;
  - an id that two blocks define;
  - a numbered block with no id (it is a node, keyed `<chapter>#<position>`, but
    nothing can cite it);
  - a pandoc warning while reading a chapter, such as an unclosed div;
  - a defining block (definition, construction, notation, convention) with no
    `defines` attribute. The attribute lists what the block defines, separated by
    semicolons: `defines="even lattice; $L^\\#$"`. It is metadata and is not rendered;
  - a raw use of a defined term, even when an ordinary block reference occurs
    nearby; a semantic term citation supplies both its display and dependency;
  - a semantic term reference that is malformed, ambiguous or names no declared
    form;
  - an unlocated citation: the proof of a logical block cites a whole work, or a chapter,
    section or page of one. If the proof rests on one result of that work, the citation
    must name it; if the proof only says where the argument comes from, the citation is
    attribution and belongs in the statement or in the prose around the block.

Outputs, written to --out: `dependency-graph.graphml`, `dependency-graph.dot`,
`dependency-graph.json` (networkx node-link data, which the book's graph page
reads) and `dependency-findings.json`. With --registry, each node also gets the
`label` the render printed, such as "Theorem 3.2".

The book's post-render step (`writing/.assets/dependency-graph.sh`) runs this into
`_site/dependency-graph/`. `just docs-deps` runs it alone, with `--check`, which
exits nonzero when there are findings.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import re
import shlex
import sys
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import networkx as nx
import panflute as pf
import yaml

from pandoc_authoring import BLOCK_PREFIX, LANGUAGE, PREFIX_CLASS, book_key_kind, resolve
from docs_terms import DEFINING, TERM_PREFIX, Registry, chapter_list, defined_terms, forms, parse


LOGICAL = frozenset({
    "theorem", "lemma", "corollary", "proposition", "observation", "claim", "conjecture",
    "definition", "construction", "notation", "convention", "assumption",
})

COMMENTARY = frozenset({
    "example", "remark", "note", "warning", "exercise", "problem", "question",
})

PROVABLE = frozenset({"theorem", "lemma", "corollary", "proposition", "observation", "claim"})
REFERENCE = "reference"
RESULT_LABELS = {
    "Thm.": ("theorems", "theorem", "thms", "thm", "th"),
    "Prop.": ("propositions", "proposition", "props", "prop"),
    "Lem.": ("lemmas", "lemmata", "lemma", "lems", "lem"),
    "Cor.": ("corollaries", "corollary", "cors", "cor"),
    "Def.": ("definitions", "definition", "defs", "defn", "def"),
    "Rem.": ("remarks", "remark", "rems", "rem", "rmk"),
    "Ex.": ("examples", "example", "exercises", "exercise", "exs", "exa", "ex"),
    "Constr.": ("constructions", "construction", "constr"),
    "Alg.": ("algorithms", "algorithm", "alg"),
    "Conj.": ("conjectures", "conjecture", "conj"),
    "Table": ("tables", "table", "tab"),
    "Fig.": ("figures", "figure", "figs", "fig"),
    "Obs.": ("observations", "observation", "obs"),
    "Fact": ("facts", "fact"),
    "Claim": ("claims", "claim"),
    "Not.": ("notations", "notation", "not"),
    "eq.": ("equations", "equation", "eqs", "eq"),
    "§": ("sections", "section", "secs", "sec", "§§", "§", "subsection"),
}
_LABEL = {alias: label for label, aliases in RESULT_LABELS.items() for alias in aliases}
_NUMBER = (r"\(?(?:[IVXLC]+\.)?[A-Z]?\d+(?:\.\d+)*[A-Za-z]?\)?(?:\([ivxlc\d]+\))?(?:\s+bis\b)?"
           r"|(?-i:[IVXLC]+|[A-Z])(?![A-Za-z])")
_RESULT = re.compile(
    r"(?<![\w.])(" + "|".join(sorted(map(re.escape, _LABEL), key=len, reverse=True))
    + r")\.?\s*((?:" + _NUMBER + r")(?:\s*(?:,|and|&)\s*(?:" + _NUMBER + r"))*)",
    re.IGNORECASE)
_TAGS = re.compile(r"\bTags?\s+([0-9A-Z]{4}(?:\s*(?:,|and)\s*[0-9A-Z]{4})*)")
_BOURBAKI = re.compile(r"(?:(?:Ch\.|Chapter)\s*([IVXLC\d]+),?\s*)?§\s*(\d+)\s*no\.\s*(\d+)")
_INTRO_ITEM = re.compile(r"\b(?:Introduction|Intro\.)\s*,?\s*(?:no\.\s*)?(\d+)(?![\d.])")
_BARE_NUMBER = re.compile(r"(?<![\w.§])\(?(?:[IVXLC]+\.\d+(?:\.\d+)*|\d+(?:\.\d+)+)\)?(?![\w.])")


def cited_results(key: str, locator: str) -> list[str]:
    """The node ids of the results that `[@key, locator]` names; empty for a whole work."""
    if key.startswith("nlab:") or resolve(key).url is not None:
        return [key]
    out: list[str] = []

    def add(node: str) -> None:
        if node not in out:
            out.append(node)

    rest = locator
    for match in _TAGS.finditer(rest):
        for tag in re.split(r"\s*(?:,|and)\s*", match.group(1)):
            add(f"{key} Tag {tag}")
    rest = _TAGS.sub(" ", rest)
    for match in re.finditer(r"(?<![\w.:])\d+:\d+(?![\w:])", rest):
        add(f"{key} {match.group(0)}")
    rest = re.sub(r"(?<![\w.:])\d+:\d+(?![\w:])", " ", rest)
    for match in _BOURBAKI.finditer(rest):
        chapter = f"Ch. {match.group(1)} " if match.group(1) else ""
        add(f"{key} {chapter}§{match.group(2)} no. {match.group(3)}")
    rest = _BOURBAKI.sub(" ", rest)
    for match in _INTRO_ITEM.finditer(rest):
        add(f"{key} Intro. no. {match.group(1)}")
    rest = _INTRO_ITEM.sub(" ", rest)
    for match in _RESULT.finditer(rest):
        label = _LABEL[match.group(1).lower()]
        for number in re.split(r"\s*(?:,|and|&)\s*", match.group(2)):
            if number.startswith("(") and label != "eq.":
                add(f"{key} {number}")
                continue
            if not number or (label == "§" and "." not in number
                                and not (number[0].isdigit() and number[-1].isalpha())):
                continue
            add(f"{key} {label}{'' if label == '§' else ' '}{number}")
    rest = re.sub(r"\bpp?\.\s*\S+", " ", _RESULT.sub(" ", rest))
    for match in _BARE_NUMBER.finditer(rest):
        add(f"{key} {match.group(0)}")
    return out



class Kind(StrEnum):
    DANGLING = "dangling"
    CYCLE = "cycle"
    ORPHAN_PROOF = "orphan-proof"
    PROOF_TARGET_KIND = "proof-target-kind"
    DUPLICATE_ID = "duplicate-id"
    MISSING_ID = "missing-id"
    MISSING_DEFINES = "missing-defines"
    UNCITED_TERM = "uncited-term"
    INVALID_TERM_REFERENCE = "invalid-term-reference"
    PARSE_WARNING = "parse-warning"
    UNLOCATED_CITATION = "unlocated-citation"
    BLOCK_SYNTAX = "block-syntax"
    MISSING_TITLE = "missing-title"
    EMPTY_BLOCK = "empty-block"
    NESTED_UNIT = "nested-unit"
    MANUAL_DEFINIENDUM = "manual-definiendum"
    MISSING_TERM_INTRODUCTION = "missing-term-introduction"
    UNADDRESSABLE_FORM = "unaddressable-form"
    UNDUE_EMPHASIS = "undue-emphasis"
    MISSING_PROOF = "missing-proof"
    FORWARD_DEPENDENCY = "forward-dependency"
    INLINE_UNIT = "inline-unit"
    AUDIT_METADATA = "audit-metadata"
    POSITIONAL_REFERENCE = "positional-reference"
    MANUAL_DELIMITER = "manual-delimiter"
    DIAGRAM_SYNTAX = "diagram-syntax"
    HEADING_STRUCTURE = "heading-structure"
    RETIRED_TERM = "retired-term"
    NOMINALIZED_PREDICATE = "nominalized-predicate"
    LOCAL_MACRO = "local-macro"
    PLACEHOLDER = "placeholder"


POLICY_CODE = {
    Kind.DANGLING: "XREF-1", Kind.CYCLE: "SEC-6", Kind.ORPHAN_PROOF: "SEC-6",
    Kind.PROOF_TARGET_KIND: "SEC-2", Kind.DUPLICATE_ID: "DEF-4", Kind.MISSING_ID: "DEF-4",
    Kind.MISSING_DEFINES: "DEF-26", Kind.UNCITED_TERM: "XREF-5",
    Kind.INVALID_TERM_REFERENCE: "XREF-5", Kind.PARSE_WARNING: "DEF-4",
    Kind.UNLOCATED_CITATION: "CITE-4", Kind.BLOCK_SYNTAX: "DEF-4",
    Kind.MISSING_TITLE: "SEC-6", Kind.EMPTY_BLOCK: "SEC-6",
    Kind.NESTED_UNIT: "DEF-15", Kind.MANUAL_DEFINIENDUM: "DEF-26",
    Kind.MISSING_TERM_INTRODUCTION: "DEF-26", Kind.UNADDRESSABLE_FORM: "XREF-5",
    Kind.UNDUE_EMPHASIS: "PR-10", Kind.MISSING_PROOF: "SEC-6",
    Kind.FORWARD_DEPENDENCY: "SEC-6", Kind.INLINE_UNIT: "SEC-2",
    Kind.AUDIT_METADATA: "SEC-17", Kind.POSITIONAL_REFERENCE: "XREF-1",
    Kind.MANUAL_DELIMITER: "NOT-9", Kind.DIAGRAM_SYNTAX: "DIA-8",
    Kind.HEADING_STRUCTURE: "SEC-6", Kind.RETIRED_TERM: "TERM-1",
    Kind.NOMINALIZED_PREDICATE: "PR-50", Kind.LOCAL_MACRO: "NOT-6",
    Kind.PLACEHOLDER: "PR-72",
}


# These corrections are disclosed only for a finding, not preloaded in AGENTS
# or CONTRIBUTING. Keep each correction usable without reading a policy manual.
REMEDIATION = {
    Kind.DANGLING: "Find the actual prerequisite in the book and cite its registered @family:key; if it does not exist, establish the required result or cite the exact result in the literature. Do not invent an ID.",
    Kind.CYCLE: "Break the displayed circular dependency by establishing the prerequisites independently. Reorder the resulting acyclic development; merely deleting a necessary reference does not prove anything.",
    Kind.ORPHAN_PROOF: 'Give the proof a unique target, e.g. ::: {.proof proves="lem:descriptive-key"}.',
    Kind.PROOF_TARGET_KIND: "State the claim in a theorem-like div with its own ID and link the proof to that ID.",
    Kind.DUPLICATE_ID: "Give genuinely distinct blocks distinct stable IDs and update their references; consolidate duplicate definitions or results at their single owner.",
    Kind.MISSING_ID: 'Give the numbered block its typed ID, e.g. ::: {.lemma #lem:descriptive-key title="Mathematical subject"}; use the prefix for its actual class.',
    Kind.MISSING_DEFINES: 'Declare the actual vocabulary on the defining block with defines="term; plural|terms"; use @term:<block-id> in the defining occurrence and @term:<block-id>/plural for the plural.',
    Kind.UNCITED_TERM: "Use the semantic citation for the actual meaning, not a manually typed word plus a numbered reference. Declare a missing grammatical form as name|display in the owning block's defines= attribute and select it with /name. Use [word]{.other-sense} only for a genuine homonym, never for an unconverted mathematical use.",
    Kind.INVALID_TERM_REFERENCE: 'Use a single bare @term:<definition-id> or @{term:<definition-id>/form}. Check the actual owning block and its defines="term; plural|terms"; labels are unstyled inline text/math and the renderer supplies styling and the link. Correct the specific registry error above.',
    Kind.PARSE_WARNING: "Correct the reported Markdown syntax at the parser's location; for a fenced div, close it with a matching ::: on its own line.",
    Kind.UNLOCATED_CITATION: "Read the cited source and identify the precise result used, e.g. [@Key, Theorem 2.3]. If it merely attributes the argument, move the attribution to the statement or connecting prose.",
    Kind.BLOCK_SYNTAX: 'Use one registered lowercase logical class and its typed identifier, e.g. ::: {.lemma #lem:descriptive-key title="Mathematical subject"} ... ::: on separate lines. Preserve mathematical identity when fixing IDs and update all citations.',
    Kind.MISSING_TITLE: 'Give the block title="Mathematical subject", or a leading subject heading; name the mathematics, not its format.',
    Kind.EMPTY_BLOCK: "Supply the actual statement with its hypotheses or the proof with its argument. If a block asserts an unproved claim, establish it before accepting the manuscript.",
    Kind.NESTED_UNIT: "Close the enclosing logical block before introducing a distinct claim, definition, or remark. Use independent numbered blocks and cite their IDs; attach each proof to its own statement.",
    Kind.MANUAL_DEFINIENDUM: "If this is a defining occurrence, declare its exact unstyled wording in the appropriate owning block's defines= attribute and use the semantic term citation. If it is a distinct notion, give it its own defining block. Otherwise remove the emphasis or cite its actual definition.",
    Kind.MISSING_TERM_INTRODUCTION: 'Use the actual semantic term reference in the defining sentence. The defining block declares defines="term; plural|terms"; select the first form with @term:<block-id> or a named form with /plural.',
    Kind.UNADDRESSABLE_FORM: "Declare the display with a distinct selector, e.g. name|display, in the existing defines= attribute and cite @term:<block-id>/name; do not change the mathematical wording merely to make a selector.",
    Kind.UNDUE_EMPHASIS: "Remove manual bold emphasis; for a defined term use its semantic citation. A run-in case label has the form **Case 1.** at the beginning of a paragraph or list item.",
    Kind.MISSING_PROOF: 'Link the argument to this statement with ::: {.proof proves="<statement-id>"}.',
    Kind.FORWARD_DEPENDENCY: "Establish the cited prerequisite before this consumer in book.chapters order (and before it within a chapter). If the reference is not a mathematical dependency, correct its placement or the argument; do not remove a necessary dependency.",
    Kind.INLINE_UNIT: 'Put the claim or example in its own numbered div. Give a claim needing proof a theorem-like class and ID.',
    Kind.AUDIT_METADATA: "Move contributor audit status, internal workflow notes, or provenance bookkeeping to the repository's non-manuscript metadata; express mathematical dependencies with stable citations.",
    Kind.POSITIONAL_REFERENCE: "Replace the positional description with the actual object's or result's name and its stable @family:key or @sec-key reference; use @term:<definition-id> for defined terminology.",
    Kind.MANUAL_DELIMITER: r"Use the corresponding semantic delimiter macro from pandoc-config, e.g. \qty{x} for parentheses or \abs{x} for magnitude, instead of manual \left/\right or \bigl/\bigr sizing. Preserve the intended mathematical delimiters.",
    Kind.DIAGRAM_SYNTAX: r"Use a raw \begin{tikzcd} ... \end{tikzcd} or \begin{tikzpicture} ... \end{tikzpicture} block, separated by blank lines, or \input{shared.tikzcd}. No code fence, math delimiters, or per-diagram preamble; extend the shared pandoc-config TikZ template for missing packages, libraries or macros.",
    Kind.HEADING_STRUCTURE: "Give a chapter one H1 naming its mathematical subject, and use H2 or deeper headings for subdivisions. Replace a format-only heading with its actual mathematical subject.",
    Kind.RETIRED_TERM: "Replace the retired locution with the standard mathematical category, functor, predicate, or construction actually meant; identify its source and cite its definition rather than coining a synonym.",
    Kind.NOMINALIZED_PREDICATE: "State the mathematical predicate directly: is even, injective, or exact; or the diagram commutes. Keep the precise hypothesis and reference its actual definition.",
    Kind.LOCAL_MACRO: "Use the existing shared semantic macro; if it is missing, add it at its owner in pandoc-config/styles/macros and regenerate the MathJax corpus with just docs-assets.",
    Kind.PLACEHOLDER: "Complete the mathematical argument. A genuinely unresolved research question belongs outside the manuscript in the research issue tree (needs-research), not as a TODO/TBD/FIXME in reader-facing mathematics.",
}
assert REMEDIATION.keys() == POLICY_CODE.keys() == set(Kind)


@dataclass(frozen=True)
class Finding:
    """One defect: its kind, the chapter it is in, the block ids it concerns, a detail.

    kind is one of "dangling" (blocks = [citing block, missing id]), "cycle" (the
    blocks of the cycle, in order), "orphan-proof" (the requested ID, if any), "duplicate-id"
    ([id]), "missing-id" ([the node key `<chapter>#<position>`]), "uncited-term"
    ([using block, defining blocks ...]; detail = the term), "parse-warning" (no
    blocks; detail = pandoc's warning, such as an unclosed div, after which the
    chapter's blocks are nested wrongly) and "unlocated-citation" ([citing block];
    detail = the citation, as "@Nik80" or "@Hum90, Ch. 5").
    """

    kind: Kind
    chapter: str
    blocks: tuple[str, ...] = ()
    detail: str = ""

    def __str__(self) -> str:
        detail = f' "{self.detail}"' if self.detail else ""
        return f"{self.chapter}: {self.kind}{detail} {' '.join(self.blocks)}".rstrip()

    def remediation(self, graph: nx.DiGraph) -> str:
        instruction = REMEDIATION[self.kind]
        if self.kind == Kind.MISSING_PROOF:
            ident, = self.blocks
            if "#" in ident:
                return "Give the statement a semantic ID before linking its proof."
            return instruction.replace("<statement-id>", ident)
        if self.kind == Kind.UNCITED_TERM:
            choices = []
            for owner in self.blocks[1:]:
                labels = graph.nodes[owner].get("term_forms", {})
                matching = [(key, display) for key, display in labels.items()
                            if display.lower() in {self.detail, self.detail + "s", self.detail + "es"}]
                if matching:
                    # Deduplicate aliases with identical display, prefer the canonical key.
                    unique = {}
                    for key, display in sorted(matching, key=lambda pair: (len(pair[0]), pair[0])):
                        unique.setdefault(display, key)
                    choices.extend(f"@{key} ({display})" for display, key in unique.items())
                else:
                    choices.append(f"@term:{owner}/<declared-form>")
            if choices:
                instruction = "Candidate declared forms: " + "; ".join(choices) + ". " + instruction
        elif self.kind in {Kind.MANUAL_DEFINIENDUM, Kind.MISSING_DEFINES,
                           Kind.MISSING_TERM_INTRODUCTION, Kind.UNADDRESSABLE_FORM} and self.blocks:
            owner = self.blocks[0]
            if owner in graph and graph.nodes[owner]["kind"] in DEFINING:
                key = "@term:" + owner
                instruction = instruction.replace("@term:<block-id>", key)
                if self.kind == Kind.MANUAL_DEFINIENDUM:
                    instruction += f" For the notion owned by {owner}, use {key} for the default form or {key}/name for a named form."
        elif self.kind == Kind.FORWARD_DEPENDENCY and len(self.blocks) == 2:
            source, target = self.blocks
            instruction = f"Establish {target} ({graph.nodes[target]['chapter']}) before {source}. " + instruction
        return instruction


def theorem_prefixes(project: Path) -> set[str]:
    return set(PREFIX_CLASS)


def proof_target(attributes: str) -> str:
    """Read the Pandoc proves attribute in the line-oriented source tools."""
    return next((item.removeprefix("proves=") for item in shlex.split(attributes)
                 if item.startswith("proves=")), "")


@dataclass(frozen=True)
class TermUse(Finding):
    part: str = ""
    paragraph: int = 0
    excerpt: str = ""


@dataclass
class Contents:
    """What one statement or proof holds, not counting nested numbered blocks or proofs."""

    cited: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    leading_text: list[str] = dataclasses.field(default_factory=list)
    paragraphs: list[tuple[str, set[str], str]] = dataclasses.field(default_factory=list)
    marked_terms: list[set[str]] = dataclasses.field(default_factory=list)


def contents(elem: pf.Element, block_classes: set[str]) -> Contents:
    found = Contents()
    words: list[str] = []
    marked: list[str] = []

    def walk(e: pf.Element) -> None:
        if isinstance(e, pf.Div) and e is not elem and (
            set(e.classes) & (block_classes | {"proof"})
        ):
            return
        if isinstance(e, pf.Cite):
            if any(c.id.startswith(TERM_PREFIX) for c in e.citations):
                words.append(" ¤ ")
            found.leading_text.extend(["".join(words[-32:])] * len(e.citations))
            found.cited.extend((c.id, pf.stringify(pf.Span(*c.suffix)).strip(" ,"))
                               for c in e.citations)
            return
        if isinstance(e, pf.Str):
            words.append(e.text)
        elif isinstance(e, pf.Math):
            words.append(" \u00a4 ")
        elif isinstance(e, (pf.Space, pf.SoftBreak, pf.LineBreak)):
            words.append(" ")
        start, first_citation, first_mark = len(words), len(found.cited), len(marked)
        for child in children(e):
            walk(child)
        if isinstance(e, pf.Span) and "other-sense" in e.classes:
            words[start:] = [" ¤ "]
            del marked[first_mark:]
        if isinstance(e, (pf.Strong, pf.Emph)):
            marked.append(" ".join("".join(words[start:]).lower().split()))
        if isinstance(e, (pf.Para, pf.Plain)):
            text = " ".join("".join(words[start:]).lower().split())
            keys = {key for key, _ in found.cited[first_citation:]}
            found.paragraphs.append((text, keys, pf.stringify(e).strip()))
            found.marked_terms.append(set(marked[first_mark:]))

    walk(elem)
    return found


def _descendants(e: pf.Element) -> list[pf.Element]:
    out: list[pf.Element] = []
    for child in children(e):
        out.append(child)
        out.extend(_descendants(child))
    return out


def children(e: pf.Element) -> list[pf.Element]:
    if isinstance(e, pf.Image) and isinstance(getattr(e.parent, "parent", None), pf.Figure):
        return []  # A figure repeats its caption in the image's alt text.
    out: list[pf.Element] = []
    content = getattr(e, "content", None)
    if isinstance(e, pf.Table):
        out.extend([e.head, *e.content, e.foot])
    elif content is not None and not isinstance(e, pf.Cite):
        out.extend(content)
    for attr in ("caption", "term"):
        sub = getattr(e, attr, None)
        if isinstance(sub, pf.Element):
            out.append(sub)
        elif isinstance(sub, pf.ListContainer):
            out.extend(sub)
    if isinstance(e, pf.DefinitionItem):
        out.extend(e.definitions)
    return [c for c in out if isinstance(c, pf.Element)]


def block_lists(e: pf.Element) -> list[list[pf.Element]]:
    """The block sequences directly below `e`: a div's body, each list item, each cell."""
    content = list(getattr(e, "content", []) or [])
    if content and all(isinstance(c, pf.Block) for c in content) and not isinstance(e, pf.Table):
        return [content]
    out: list[list[pf.Element]] = []
    for child in children(e):
        if isinstance(child, (pf.Block, pf.ListItem, pf.TableRow, pf.TableCell, pf.Definition,
                              pf.DefinitionItem, pf.TableHead, pf.TableBody, pf.TableFoot)):
            out.extend(block_lists(child))
    return out



_POSITIONAL_REFERENCE = re.compile(
    r"\b(?:the\s+(?:above|below|preceding|previous|following|next)\s+"
    r"(?:definition|theorem|lemma|proposition|corollary|remark|section|chapter|example)"
    r"|as\s+(?:discussed|shown|proved|defined|noted|stated)\s+(?:above|below))\b", re.I)
_INLINE_UNIT = re.compile(
    r"^(?:Definition|Theorem|Lemma|Proposition|Corollary|Remark|Example|Proof|Conjecture|"
    r"Observation|Claim)\s*(?:\d+(?:\.\d+)*\s*)?[.:]", re.I)
_DELIMITER = re.compile(r"\\(?:left|right|(?:big|Big|bigg|Bigg)[lmr]?)\b")
_DIAGRAM = re.compile(r"\\begin\{(?:tikzcd|tikzpicture)\}")
_LOCAL_MACRO = re.compile(
    r"\\(?:newcommand|renewcommand|providecommand|DeclareMathOperator|def|gdef|edef|xdef|"
    r"newenvironment|renewenvironment)\b")
_DIAGRAM_PREAMBLE = re.compile(r"\\(?:usepackage|RequirePackage|usetikzlibrary|tikzset)\b")
_RETIRED_TERMS = re.compile(r"\b(?:multi-sorted signature|semantic interpretation|executable interpretation)\b", re.I)
_NOMINALIZED = re.compile(
    r"\bsatisf(?:y|ies|ying)\s+(?:the\s+)?(?:evenness|injectivity|exactness|commutativity)"
    r"\s+condition\b", re.I)
_PLACEHOLDER = re.compile(r"(?:^|\s)(?:TODO|TBD|FIXME)(?:\s*[:.]|\s*$)", re.I)
_AUDIT_CLASSES = frozenset({"meta", "corpus-references", "depends-on", "audited"})


def lint_chapter(doc: pf.Doc, chapter: str, block_classes: set[str],
                 prefixes: set[str]) -> list[Finding]:
    """Check explicit source syntax independently of rendering or proof validity."""
    findings: list[Finding] = []
    headings = []

    def visit(e: pf.Element, _: pf.Doc) -> None:
        ancestors = []
        parent = e.parent
        while parent is not None:
            ancestors.append(parent)
            parent = parent.parent
        if any(isinstance(a, pf.BlockQuote) for a in ancestors):
            return
        units = [a for a in ancestors if isinstance(a, pf.Div)
                 and set(a.classes) & (block_classes | {"proof"})]
        nearest = next((a.identifier for a in units if a.identifier), "")
        context = (nearest,) if nearest else ()

        def report(kind: Kind, detail: str, ident: str = "") -> None:
            findings.append(Finding(kind, chapter, (ident,) if ident else context, detail))

        if isinstance(e, pf.Header):
            if e.level == 1 and not units:
                headings.append(pf.stringify(e))
            if e.level >= 2 and not units:
                title = pf.stringify(e).strip()
                if re.fullmatch(r"summary|notes|overview|details", title, re.I):
                    report(Kind.HEADING_STRUCTURE, f"heading names its format, not its subject: {title}")
            return

        if isinstance(e, pf.Div):
            classes = set(e.classes)
            kinds = classes & block_classes
            wrong_case = {c for c in classes if c.lower() in block_classes and c not in block_classes}
            if wrong_case:
                report(Kind.BLOCK_SYNTAX, "numbered block classes must be lowercase: "
                       + ", ".join(sorted(wrong_case)), e.identifier)
            metadata = classes & _AUDIT_CLASSES
            if metadata:
                report(Kind.AUDIT_METADATA, "reader-facing audit block: " + ", ".join(sorted(metadata)),
                       e.identifier)
            if kinds:
                if len(kinds) != 1 or "proof" in classes:
                    report(Kind.BLOCK_SYNTAX, "block has multiple logical types: " + ", ".join(sorted(kinds)),
                           e.identifier)
                else:
                    kind = next(iter(kinds))
                    prefix = BLOCK_PREFIX.get(kind)
                    family, _, suffix = e.identifier.partition(":")
                    if prefix and (family not in prefixes or PREFIX_CLASS[family] != kind
                                   or not re.fullmatch(r"[\w.-]+", suffix)):
                        report(Kind.BLOCK_SYNTAX,
                               f"{e.identifier or '(no ID)'} does not have the registered {kind} ID prefix "
                               f"{prefix or '(none)'}:", e.identifier)
                    if not e.attributes.get("title", "").strip() and not (
                            e.content and isinstance(e.content[0], pf.Header)):
                        report(Kind.MISSING_TITLE, f"{kind} has no title", e.identifier)
                    if units:
                        report(Kind.NESTED_UNIT, f"{kind} nested in {nearest or 'proof'}; separate logical units",
                               e.identifier)
                    if kind in DEFINING:
                        content = contents(e, block_classes)
                        own = TERM_PREFIX + e.identifier
                        if not any(key == own or key.startswith(own + "/") for key, _ in content.cited):
                            report(Kind.MISSING_TERM_INTRODUCTION,
                                   f"defining block has no own @{own} occurrence", e.identifier)
                        for form in forms(e.attributes.get("defines", ""))[1:]:
                            if form.selector is None:
                                report(Kind.UNADDRESSABLE_FORM,
                                       f"declared form {form.display!r} needs a named selector", e.identifier)
                body = [b for b in e.content if not isinstance(b, pf.Header)]
                if not body:
                    report(Kind.EMPTY_BLOCK, "numbered block contains no statement", e.identifier)
            elif "proof" in classes and not e.content:
                report(Kind.EMPTY_BLOCK, "proof contains no argument")
            elif e.identifier.partition(":")[0] in prefixes and ":" in e.identifier:
                report(Kind.BLOCK_SYNTAX, f"registered block ID {e.identifier} has no declared logical class",
                       e.identifier)
            return

        if isinstance(e, pf.CodeBlock):
            if set(e.classes) & {"tikz", "tikzcd", "tikzpicture", "{.tikz}"}:
                report(Kind.DIAGRAM_SYNTAX, "diagram in code fence; use a raw tikzcd/tikzpicture block")
            return
        if isinstance(e, (pf.Math, pf.RawInline, pf.RawBlock)):
            raw = e.text
            if isinstance(e, pf.Math):
                for m in _DELIMITER.finditer(raw):
                    report(Kind.MANUAL_DELIMITER, f"manual delimiter sizing {m.group()}; use house macro")
                if _DIAGRAM.search(raw):
                    report(Kind.DIAGRAM_SYNTAX, "diagram inside math delimiters")
            if _LOCAL_MACRO.search(raw):
                report(Kind.LOCAL_MACRO, "local macro declaration; use the shared macro corpus")
            if _DIAGRAM.search(raw) and _DIAGRAM_PREAMBLE.search(raw):
                report(Kind.DIAGRAM_SYNTAX, "diagram contains local preamble; use the shared template")
            return

        if isinstance(e, (pf.Emph, pf.Strong)):
            label = pf.stringify(e).strip()
            run_in = (isinstance(e, pf.Strong) and isinstance(e.parent, (pf.Para, pf.Plain))
                      and len(e.parent.content) > 0 and e.parent.content[0] is e
                      and label.endswith(".") and not _INLINE_UNIT.match(label))
            if not run_in:
                if units and set(units[0].classes) & DEFINING:
                    report(Kind.MANUAL_DEFINIENDUM,
                           f"manual emphasis {label!r} in a defining block; use its semantic ID")
                elif isinstance(e, pf.Strong) and not _INLINE_UNIT.match(label):
                    report(Kind.UNDUE_EMPHASIS,
                           f"manual bold {label!r}; bold is reserved for run-in case labels")
            return

        if isinstance(e, (pf.Para, pf.Plain)):
            # Do not match TeX, literal examples or citation keys as prose.
            text = " ".join(contents(e, block_classes).paragraphs[0][0].split())
            actual = pf.stringify(e).strip()
            if _INLINE_UNIT.match(actual):
                report(Kind.INLINE_UNIT, f"unfenced logical label: {actual[:100]}")
            for regex, kind in (
                    (_POSITIONAL_REFERENCE, Kind.POSITIONAL_REFERENCE),
                    (_RETIRED_TERMS, Kind.RETIRED_TERM),
                    (_NOMINALIZED, Kind.NOMINALIZED_PREDICATE),
                    (_PLACEHOLDER, Kind.PLACEHOLDER)):
                for match in regex.finditer(text):
                    report(kind, match.group().strip())
    doc.walk(visit)
    if len(headings) != 1:
        findings.append(Finding(Kind.HEADING_STRUCTURE, chapter, (),
                                f"expected one chapter H1, found {len(headings)}"))
    return findings


@dataclass(frozen=True)
class WorkCitation:
    chapter: str
    source: str
    work: str
    locator: str
    part: str
    leading_text: str
    targets: tuple[str, ...]


def build(project: Path, *, lint: bool = False, literature: list[WorkCitation] | None = None,
          registry: Registry | None = None) -> tuple[nx.DiGraph, list[Finding]]:
    config = yaml.safe_load((project / "_quarto.yml").read_text())
    block_classes = set(BLOCK_PREFIX) | set(LANGUAGE["numberedOnly"])
    unclassified = block_classes - LOGICAL - COMMENTARY
    if unclassified:
        sys.exit(f"docs-deps: block kinds {sorted(unclassified)} are neither LOGICAL nor "
                 "COMMENTARY; classify them in scripts/docs_dependency_graph.py")
    prefixes = theorem_prefixes(project)
    graph = nx.DiGraph()
    findings: list[Finding] = []
    citations: list[tuple[str, str, str, str, str, str]] = []
    prose: dict[tuple[str, str, str], Contents] = {}
    proofs: list[tuple[str, str, Contents]] = []
    duplicates: set[str] = set()
    definers: dict[str, set[str]] = {}
    if registry is None:
        registry = Registry()

    position = 0
    for chapter in chapter_list(config["book"]):
        doc, warnings = parse(project / chapter)
        registry.collect(doc, chapter)
        if lint:
            findings.extend(lint_chapter(doc, chapter, block_classes, prefixes))
        for warning in warnings:
            findings.append(Finding(Kind.PARSE_WARNING, chapter, (), warning))

        def visit_list(blocks: list[pf.Element], in_environment: bool = False) -> None:
            nonlocal position
            for block in blocks:
                kinds = set(block.classes) & block_classes if isinstance(block, pf.Div) else set()
                if isinstance(block, pf.Div) and kinds:
                    ident = block.identifier
                    if not ident and kinds.intersection(LANGUAGE["numberedOnly"]):
                        ident = f"{chapter}#{position}"
                    elif not ident:
                        ident = f"{chapter}#{position}"
                        findings.append(Finding(Kind.MISSING_ID, chapter, (ident,)))
                    if ident in graph:
                        duplicates.add(ident)
                        findings.append(Finding(Kind.DUPLICATE_ID, chapter, (ident,)))
                    graph.add_node(
                        ident,
                        kind=sorted(kinds)[0],
                        chapter=chapter,
                        position=position,
                        title=block.attributes.get("title", ""),
                        proved=False,
                    )
                    position += 1
                    found = contents(block, block_classes)
                    for (cited, locator), lead in zip(found.cited, found.leading_text, strict=True):
                        citations.append((chapter, ident, cited, locator, "statement", lead))
                    prose[chapter, ident, "statement"] = found
                    if graph.nodes[ident]["kind"] in DEFINING:
                        terms = defined_terms(block.attributes.get("defines", ""))
                        graph.nodes[ident]["defines"] = "; ".join(terms)
                        declared = {term.lower() for term in terms}
                        introductions = [", ".join(sorted(terms_here)) for marks in found.marked_terms
                                         if (terms_here := marks & declared)]
                        if len(set(introductions)) > 1:
                            graph.nodes[ident]["defining_passages"] = "\n".join(introductions)
                        if not terms:
                            findings.append(Finding(Kind.MISSING_DEFINES, chapter, (ident,)))
                        for term in terms:
                            if "$" not in term and re.search(r"[a-z]{3}", term):
                                definers.setdefault(term.lower(), set()).add(ident)
                elif isinstance(block, pf.Div) and "proof" in block.classes:
                    target = block.attributes.get("proves")
                    if not target:
                        excerpt = " ".join(pf.stringify(block).split())[:100]
                        findings.append(Finding(Kind.ORPHAN_PROOF, chapter, (),
                                                f"missing proves attribute ({excerpt})"))
                    elif block.content:
                        proofs.append((chapter, target, contents(block, block_classes)))
                elif not in_environment and isinstance(block, (pf.Para, pf.Plain)):
                    passage = contents(block, block_classes)
                    prose.setdefault((chapter, chapter, "prose"), Contents()).paragraphs.extend(passage.paragraphs)
                for sub in block_lists(block):
                    visit_list(sub, in_environment or bool(kinds)
                               or (isinstance(block, pf.Div) and "proof" in block.classes))

        visit_list(list(doc.content))

    for chapter, target, argument in proofs:
        if target not in graph or target in duplicates or "#" in target:
            detail = "ambiguous proof target" if target in duplicates else "unknown proof target"
            findings.append(Finding(Kind.ORPHAN_PROOF, chapter, (target,), detail))
            continue
        node = graph.nodes[target]
        if node["kind"] not in PROVABLE:
            findings.append(Finding(Kind.PROOF_TARGET_KIND, chapter, (target,),
                                    f"proof targets a {node['kind']}"))
            continue
        node["proved"] = True
        for (cited, locator), lead in zip(argument.cited, argument.leading_text, strict=True):
            citations.append((chapter, target, cited, locator, "proof", lead))
        prose.setdefault((chapter, target, "proof"), Contents()).paragraphs.extend(argument.paragraphs)

    def add_edge(source: str, target: str, part: str) -> None:
        if target == source:
            return
        if not graph.has_edge(source, target):
            graph.add_edge(source, target, statement=False, proof=False)
        graph.edges[source, target][part] = True

    for error in registry.validate(all_forms=lint):
        findings.append(Finding(Kind.INVALID_TERM_REFERENCE, error.chapter, (),
                                f"@{error.key}: {error.reason}"))

    for chapter, source, cited, locator, part, lead in citations:
        kind = book_key_kind(cited)
        if kind == "term":
            try:
                target = registry.resolve(cited).owner
            except ValueError:
                continue
            add_edge(source, target, part)
            continue
        if cited in graph and graph.nodes[cited]["kind"] in BLOCK_PREFIX:
            add_edge(source, cited, part)
            continue
        if kind == "theorem":
            findings.append(Finding(Kind.DANGLING, chapter, (source, cited)))
            continue
        if kind == "crossref":
            continue
        results = cited_results(cited, locator)
        if literature is not None:
            literature.append(WorkCitation(chapter, source, cited, locator, part, lead, tuple(results)))
        for result in results:
            if result not in graph:
                graph.add_node(result, kind=REFERENCE, work=cited, chapter=chapter,
                               position=-1, title=result, proved=False)
            add_edge(source, result, part)
        if not results and part == "proof" and graph.nodes[source]["kind"] in LOGICAL:
            findings.append(Finding(Kind.UNLOCATED_CITATION, chapter, (source,),
                                    f"@{cited}" + (f", {locator}" if locator else "")))

    for source, target, data in graph.edges(data=True):
        data["forward"] = graph.nodes[target]["position"] > graph.nodes[source]["position"]
        data["relation"] = ("uses" if graph.nodes[source]["kind"] in LOGICAL
                            and graph.nodes[target]["kind"] in LOGICAL | {REFERENCE}
                            else "mentions")
    uses = graph.edge_subgraph(
        (u, v) for u, v, r in graph.edges(data="relation") if r == "uses")
    for component in nx.strongly_connected_components(uses):
        if len(component) > 1:
            cycle = [u for u, _ in nx.find_cycle(uses.subgraph(component))]
            findings.append(Finding(Kind.CYCLE, graph.nodes[cycle[0]]["chapter"], tuple(cycle)))
    findings.extend(uncited_terms(prose, definers))
    if lint:
        for key, entry in registry.export().items():
            owner = entry["owner"]
            if owner in graph:
                graph.nodes[owner].setdefault("term_forms", {})[key] = entry["display"]
        for ident, data in graph.nodes(data=True):
            if data["kind"] in PROVABLE and not data["proved"]:
                findings.append(Finding(Kind.MISSING_PROOF, data["chapter"], (ident,),
                                        "statement has no linked proof"))
        for source, target, data in graph.edges(data=True):
            if (data["relation"] == "uses" and data["forward"]
                    and (data["proof"] or graph.nodes[target]["kind"] in DEFINING)):
                part = "proof" if data["proof"] else "statement"
                findings.append(Finding(Kind.FORWARD_DEPENDENCY, graph.nodes[source]["chapter"],
                                        (source, target), f"{part} cites a later prerequisite"))
    return graph, findings


def uncited_terms(prose: dict[tuple[str, str, str], Contents],
                  definers: dict[str, set[str]]) -> list[Finding]:
    """Locate raw lexical occurrences, including ones beside an ordinary block reference.

    Replace a use in its defined sense with a semantic term citation; use other-sense
    only for a genuine homonym.
    """
    if not definers:
        return []
    for term in sorted(definers):
        for suffix in ("es", "s"):
            if term.endswith(suffix) and term[:-len(suffix)] in definers:
                definers[term[:-len(suffix)]] |= definers.pop(term)
                break
    terms = sorted(definers, key=len, reverse=True)
    pattern = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, terms)) + r")(?:s|es)?(?![\w-])")
    out: list[Finding] = []
    for (chapter, ident, part), found in prose.items():
        for number, (text, cited, excerpt) in enumerate(found.paragraphs, 1):
            for term in sorted({m.group(1) for m in pattern.finditer(text)}):
                owners = definers[term]
                out.append(TermUse(Kind.UNCITED_TERM, chapter, (ident, *sorted(owners)),
                                   term, part, number, excerpt))
    return out


def add_numbers(graph: nx.DiGraph, registry: Path) -> None:
    """Give each node the label and number the render printed ("Theorem 3.2").

    The registry is the one custom-numbered-blocks writes during a book render; the
    post-render step reads it after the render that wrote it.
    """
    entries = json.loads(registry.read_text())
    for ident, data in graph.nodes(data=True):
        entry = entries.get(ident)
        if isinstance(entry, dict):
            data["label"] = f"{entry.get('reflabel', '')} {entry.get('refnumber', '')}".strip()


def write(graph: nx.DiGraph, findings: list[Finding], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "dependency-findings.json").write_text(json.dumps(
        [dataclasses.asdict(f) for f in findings], indent=1))
    nx.write_graphml(graph, out / "dependency-graph.graphml")
    nx.nx_pydot.write_dot(graph, out / "dependency-graph.dot")
    data = nx.node_link_data(graph, edges="edges")
    (out / "dependency-graph.json").write_text(json.dumps(data, indent=1))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", type=Path, default=Path("."),
                        help="Quarto project root (the directory holding _quarto.yml)")
    parser.add_argument("--out", type=Path, help="directory for the graph files or lint findings")
    parser.add_argument("--lint-only", action="store_true",
                        help="enforce source writing policy; no graph export or render required")
    parser.add_argument("--chapter", help="only report findings affecting this configured chapter (lint only)")
    parser.add_argument("--registry", type=Path,
                        help="custom-numbered-blocks registry (._htmlbook_xref.json) "
                             "to take printed block numbers from")
    parser.add_argument("--check", action="store_true", help="exit 1 when there are findings")
    parser.add_argument("--literature", action="store_true",
                        help="export Literature Links and link citations in the rendered site")
    args = parser.parse_args()
    if not args.lint_only and args.out is None:
        parser.error("--out is required unless --lint-only is selected")
    if args.lint_only and args.registry is not None:
        parser.error("--lint-only does not read a render registry")
    if args.chapter and not args.lint_only:
        parser.error("--chapter requires --lint-only")
    selected = None
    if args.chapter:
        config = yaml.safe_load((args.project / "_quarto.yml").read_text())
        matches = [c for c in chapter_list(config["book"])
                   if c == args.chapter or (args.project / c).resolve() == Path(args.chapter).resolve()]
        if len(matches) != 1:
            parser.error(f"{args.chapter!r} is not one configured book chapter")
        selected = matches[0]
    if args.literature and (args.lint_only or args.registry is None):
        parser.error("--literature requires --registry and a publication output")
    literature = [] if args.literature else None
    graph, findings = build(args.project, lint=args.lint_only, literature=literature)
    if selected:
        findings = [f for f in findings if f.chapter == selected
                    or (f.kind in {Kind.CYCLE, Kind.DUPLICATE_ID} and
                        any(b in graph and graph.nodes[b]["chapter"] == selected for b in f.blocks))]
    if args.registry is not None:
        add_numbers(graph, args.registry)
    if args.lint_only:
        if args.out is not None:
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / "dependency-findings.json").write_text(json.dumps(
                [dict(dataclasses.asdict(f), policy=POLICY_CODE[f.kind], remediation=f.remediation(graph)) for f in findings],
                indent=1))
    else:
        write(graph, findings, args.out)
        if literature is not None:
            from docs_literature_links import publish
            publish(graph, literature, args.project, args.registry, args.out, cited_results, LOGICAL)
    for finding in findings:
        code = f"[{POLICY_CODE[finding.kind]}] " if args.lint_only else ""
        if args.lint_only:
            location = (f" ({finding.part}, paragraph {finding.paragraph})"
                        if isinstance(finding, TermUse) else "")
            print(f"docs-deps: {code}{finding}{location} — Fix: {finding.remediation(graph)}",
                  file=sys.stderr)
        else:
            print(f"docs-deps: {finding}", file=sys.stderr)
    works = sum(1 for _, kind in graph.nodes(data="kind") if kind == REFERENCE)
    scope = f" in {selected}" if selected else ""
    output = f" -> {args.out}" if args.out else ""
    print(f"docs-deps: {graph.number_of_nodes() - works} blocks, {works} cited results, "
          f"{graph.number_of_edges()} edges, "
          f"{len(findings)} findings{scope}{output}", file=sys.stderr)
    if (args.check or args.lint_only) and findings:
        sys.exit(1)


if __name__ == "__main__":
    main()
