"""Resolve a book citation against the configured CSL and checked source editions."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from pandoc_authoring import locator_url, resolve as resolve_form
from urllib.parse import quote, urlsplit


CSL_FIELDS = frozenset(
    "id type title author editor translator issued edition volume issue page publisher "
    "container-title collection-title DOI ISBN ISSN language".split()
)
PROFILE = "urn:org.dzackgarza.research:unresolved-locator"
CHAPTER = re.compile(r"\b(?:ch(?:apter)?\.?)\s*([IVXLCDM]+|\d+)\b", re.I)
BOURBAKI = re.compile(
    r"\b(?:ch(?:apter)?\.?)\s*([IVX]+),?\s*§\s*(\d+),?\s*no\.?\s*(\d+)\b", re.I
)


def public_url(value: str) -> bool:
    parsed = urlsplit(value)
    return (
        parsed.scheme in {"https", "http"} and bool(parsed.hostname)
        and "." in parsed.hostname and not parsed.username and not parsed.password
        and not parsed.hostname.endswith((".local", ".localhost", ".internal"))
        and not re.match(r"^[\d.:]+$", parsed.hostname)
        and not re.search(r"(?:/home/|/Users/|/Zotero/|zotero:|file:)", value, re.I)
    )


def bibliography(project: Path, config: dict) -> tuple[dict, dict]:
    paths = config["bibliography"]
    if isinstance(paths, str):
        paths = [paths]
    citations = {}
    revisions = {}
    for path in paths:
        items = json.loads(subprocess.check_output(
            ["pandoc", "--to=csljson", str(project / path)], encoding="utf-8"
        ))
        for item in items:
            key = item["id"]
            if key in citations:
                continue
            citation = {field: value for field, value in item.items()
                        if field in CSL_FIELDS and value and not re.search(
                            r"file:|zotero:|/home/|/Users/|/Zotero/|[A-Za-z]:\\\\",
                            json.dumps(value), re.I)}
            url = item.get("URL", "")
            if key.startswith("nlab:"):
                url = url or item.get("publisher", "")
                if url.startswith("https://ncatlab.org/nlab/show/"):
                    citation.pop("publisher", None)
                    revision = re.fullmatch(r"Revision (\d+)", item.get("note", ""))
                    if revision:
                        revisions[key] = url.replace("/show/", "/revision/") + "/" + revision[1]
            if public_url(url):
                citation["URL"] = url
            citation.setdefault("type", "webpage" if "URL" in citation else "document")
            citations[key] = citation
    return citations, revisions


def work_uri(citation: dict) -> str:
    if doi := citation.get("DOI"):
        return "https://doi.org/" + quote(doi, safe="/():")
    if url := citation.get("URL"):
        return url
    if isbn := re.search(r"(?<!\d)(?:97[89][ -]?)?(?:\d[ -]?){9}[\dX](?!\d)",
                         citation.get("ISBN", "")):
        return "urn:isbn:" + re.sub("[ -]", "", isbn[0])
    return "data:application/vnd.citationstyles.csl+json," + quote(
        json.dumps(citation, ensure_ascii=False, sort_keys=True, separators=(",", ":")), safe=""
    )


class SourceResolver:
    def __init__(self, project: Path, config: dict):
        self.citations, self.revisions = bibliography(project, config)
        assets = Path(__file__).resolve().parents[1] / "writing/.assets/literature-sources"
        self.pdf = json.loads((assets / "pdf.json").read_text(encoding="utf-8"))
        self.web = json.loads((assets / "web.json").read_text(encoding="utf-8"))
        printed = assets / "print.json"
        self.printed = json.loads(printed.read_text(encoding="utf-8")) if printed.exists() else {}

    def resolve(self, work: str, target: str, locator: str) -> tuple[dict, str | None, str | None]:
        """Return the Literature Links end, its checked browser link, and any finding."""
        label = target.removeprefix(work + " ")
        title = target
        citation = self.citations.get(work)
        url = locator_url(work, label)
        form = resolve_form(work)
        if target == work and form.url:
            url = form.url
            citation = self.citations.get(form.work)
        elif target == work and work in self.revisions:
            url = self.revisions[work]
        elif not url and re.fullmatch(r"Tag [0-9A-Z]{4}", label) and citation:
            site = urlsplit(citation.get("URL", "")).hostname
            if site == "kerodon.net":
                url = f"https://{site}/tag/{label[4:]}"
        if url and url in self.web and (target != work or not locator.strip()):
            evidence = self.web[url]
            fragment = evidence["fragment"]
            end = {"type": "html", "uri": url, "title": title,
                   "location": {"fragment": fragment},
                   **{k: v for k, v in evidence.items() if k != "fragment"}}
            if citation:
                end["citation"] = citation
            return end, url + "#" + quote(fragment, safe=":"), None

        scope = CHAPTER.findall(locator)
        key = label
        if scope:
            key = "Ch. " + scope[0].upper() + " " + label
        subdivision = list(BOURBAKI.finditer(locator)) if work == "Bou08" else []
        if len(subdivision) == 1:
            chapter, section, number = subdivision[0].groups()
            prefix = f"Ch. {chapter.upper()} §{section} no. {number}"
            key = prefix if label == prefix else prefix + " " + label
        if re.search(r"\bproofs?\s+of\b", locator, re.I):
            key = "proof of " + key
        edition = self.pdf.get(work, {})
        passage = edition.get("passages", {}).get(key)
        if passage and citation and len(scope) <= 1:
            end = {"type": "pdf", "title": work + " " + key, "citation": citation,
                   "location": passage["location"],
                   **{k: v for k, v in edition.items() if k != "passages"}}
            return end, end["uri"] + "#" + passage["fragment"], None

        location = {"profile": PROFILE, "work": work, "target": target, "locator": locator}
        printed = self.printed.get(work, {})
        if key in printed.get("passages", {}) and len(scope) <= 1:
            location["printEdition"] = printed["edition"]
            location["printedPage"] = printed["passages"][key]
        if citation:
            uri = work_uri(citation)
        elif url:
            uri = url
        else:
            uri = "data:text/plain;charset=utf-8," + quote(work, safe="")
        end = {"type": "generic", "uri": uri, "title": title, "location": location}
        if citation:
            end["citation"] = citation
        if "printedPage" in location:
            reason = "Printed passage identified; a matching public electronic selector is unverified"
        elif not citation:
            reason = "Work key has no item in the configured bibliographies"
        elif len(scope) > 1:
            reason = "Multiple chapter scopes require an occurrence-specific passage match"
        elif key.startswith("proof of "):
            reason = "No checked selector for the cited proof in this edition"
        else:
            reason = "No checked public selector for this work and locator"
        return end, None, reason
