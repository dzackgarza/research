"""Generate Literature Links from the rendered book and its dependency graph."""
from __future__ import annotations

from collections import defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, urljoin

import yaml

from docs_book_targets import book_target_annotations
from docs_literature_citations import link_citations
from docs_literature_sources import SourceResolver

GRAPH = "org.dzackgarza.research.dependency"
LEADING_RESULT = re.compile(
    r"\b((?:Theorem|Lemma|Proposition|Corollary|Definition|Remark|Example)"
    r"\s+[A-Z\d]+(?:\.[\w]+)*(?:\([\w]+\))?)\s+(?:of|in|from)\s*$", re.I
)
NUMBER_RANGE = re.compile(
    r"\b((?:lem(?:ma)?s?|theorems?|thms?|prop(?:osition)?s?|corollaries|"
    r"cors?|def(?:inition)?s?)\.?)\s+(\d+(?:\.\d+)*)\s*[-–—]\s*(\d+(?:\.\d+)*)\b", re.I
)


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class ChapterAnchors(HTMLParser):
    def __init__(self, registered):
        super().__init__()
        self.registered = registered
        self.anchors = []

    def handle_starttag(self, tag, attrs):
        ident = dict(attrs).get("id")
        if ident in self.registered:
            self.anchors.append(ident)


def book_endpoints(graph, registry, site, config, revision):
    """Match source positions, including unnamed blocks, with actual rendered IDs."""
    chapters = defaultdict(list)
    for ident, node in graph.nodes(data=True):
        if node["kind"] != "reference":
            chapters[node["chapter"]].append(ident)
    endpoints = {}
    paths = {}
    by_chapter = defaultdict(dict)
    for anchor, entry in registry.items():
        by_chapter[entry["src"]][anchor] = entry
    for chapter, ids in chapters.items():
        registered = by_chapter[chapter]
        rendered = {entry["file"] + ".html" for entry in registered.values()}
        if len(rendered) != 1:
            raise ValueError(f"{chapter}: expected one rendered chapter, found {rendered}")
        page, = rendered
        parser = ChapterAnchors(registered)
        parser.feed((site / page).read_text(encoding="utf-8"))
        parser.close()
        if len(set(parser.anchors)) != len(ids) or set(parser.anchors) != set(registered):
            raise ValueError(f"{chapter}: rendered anchors disagree with source or registry")
        ids.sort(key=lambda i: graph.nodes[i]["position"])
        for ident, anchor in zip(ids, parser.anchors, strict=True):
            if ident != anchor and not ident.startswith(chapter + "#"):
                raise ValueError(f"{chapter}: graph block {ident} rendered as {anchor}")
            entry = registered[anchor]
            title = " ".join(str(entry.get(k, "")) for k in ("reflabel", "refnumber")).strip()
            endpoints[ident] = {
                "type": "html", "uri": urljoin(config["book"]["site-url"].rstrip("/") + "/",
                                               quote(page, safe="/")),
                "location": {"fragment": anchor}, "version": revision,
                **({"title": title} if title else {}),
            }
            paths[ident] = page
    if set(registry) != {end["location"]["fragment"] for end in endpoints.values()}:
        raise ValueError("The Quarto registry contains blocks absent from the dependency graph")
    return endpoints, paths


def targets_for(citation, cited_results):
    """Preserve original graph keys alongside more precise occurrence-specific locators."""
    overrides = {}
    for match in NUMBER_RANGE.finditer(citation.locator):
        kind, _, last = match.groups()
        precise = cited_results(citation.work, f"{kind} {last}")
        if len(precise) == 1:
            overrides[f"{citation.work} {last}"] = precise[0]
    if citation.targets:
        return [(target, overrides.get(target, target)) for target in citation.targets]
    if not citation.locator and (match := LEADING_RESULT.search(citation.leading_text)):
        return [(None, target) for target in cited_results(citation.work, match.group(1))]
    return []


def publish(graph, citations, project, registry_file, out, cited_results, logical):
    config = yaml.safe_load((project / "_quarto.yml").read_text())
    revision = subprocess.check_output(
        ["git", "-C", str(project), "rev-parse", "HEAD"], text=True
    ).strip()
    registry = json.loads(registry_file.read_text(encoding="utf-8"))
    subjects, paths = book_endpoints(graph, registry, out.parent, config, revision)
    # A proof can be in a different chapter from the statement it proves.
    pages = {graph.nodes[key]["chapter"]: path for key, path in paths.items()}
    resolver = SourceResolver(project, config)
    annotations = {}
    covered = set()
    findings = []
    by_chapter = defaultdict(list)
    ordinal = defaultdict(int)

    def record(source, target, relation, obj, parts, occurrence=None):
        key = source, relation, encode(obj)
        if key not in annotations:
            annotations[key] = {
                "id": subjects[source]["location"]["fragment"],
                "subject": [subjects[source]], "object": [obj],
                "kind": graph.nodes[source]["kind"], "relation": relation,
                "extensions": {GRAPH: {"statement": False, "proof": False, "graphTargets": []}},
            }
        evidence = annotations[key]["extensions"][GRAPH]
        for part in parts:
            evidence[part] = True
        if target is not None:
            covered.add((source, target))
            if target not in evidence["graphTargets"]:
                evidence["graphTargets"].append(target)
        if occurrence is not None:
            evidence.setdefault("occurrences", []).append(occurrence)

    for source, target, edge in graph.edges(data=True):
        if target in subjects:
            record(source, target, edge["relation"], subjects[target],
                   [part for part in ("statement", "proof") if edge[part]])

    for citation in citations:
        source = citation.source
        anchor = subjects[source]["location"]["fragment"]
        part = citation.part
        ordinal[source, part] += 1
        occurrence = {"work": citation.work, "locator": citation.locator,
                      "part": part, "occurrence": ordinal[source, part]}
        location = {"chapter": citation.chapter, "block": anchor, **occurrence}
        links = []
        page = pages.get(citation.chapter, str(Path(citation.chapter).with_suffix(".html")))
        by_chapter[page].append({**location, "links": links})
        targets = targets_for(citation, cited_results)
        if not targets:
            findings.append({**location, "reason": "Citation supplies no identifiable result"})
        for original, precise in targets:
            obj, href, reason = resolver.resolve(citation.work, precise, citation.locator)
            if reason:
                findings.append({**location, "target": precise, "reason": reason})
            if href:
                link = {"label": precise.removeprefix(citation.work + " "), "href": href}
                if link not in links:
                    links.append(link)
            relation = (graph.edges[source, original]["relation"] if original is not None
                        else "uses" if graph.nodes[source]["kind"] in logical else "mentions")
            record(source, original, relation, obj, [part], occurrence)

    if covered != set(graph.edges):
        raise ValueError(f"Graph reconciliation failed: {sorted(set(graph.edges) ^ covered)[:10]}")
    sources = {key[0] for key in annotations}
    for source, subject in subjects.items():
        if source not in sources:
            annotations[source, "", ""] = {
                "id": subject["location"]["fragment"], "kind": graph.nodes[source]["kind"],
                "subject": [subject], "object": [],
            }
    findings.extend(link_citations(out.parent, dict(by_chapter)))
    with (out / "book.lit.jsonl").open("w", encoding="utf-8", newline="\n") as output:
        for key in sorted(annotations):
            output.write(encode(annotations[key]) + "\n")
        # Reviewed links from book blocks to Lean declarations and computations.
        for annotation in book_target_annotations(subjects, paths):
            output.write(encode(annotation) + "\n")
    (out / "source-findings.json").write_text(encode(findings) + "\n", encoding="utf-8")
