"""Semantic term references must carry their own label and dependency."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
EXTENSIONS = ROOT / "writing/.book/_extensions/local"

CONFIG = """\
book:
  chapters: [index.md, concepts/definitions.md]
custom-numbered-blocks:
  classes:
    definition: {}
    proposition: {}
    notation: {}
"""

DECLARATIONS = """\
# Definitions

::: {.definition #def:odd-lattice defines="odd lattice; plural|odd lattices; initial|Odd lattice"}
An @term:def:odd-lattice is an integral lattice with an odd norm.
:::

::: {.definition #def:group defines="classical group; group"}
A @term:def:group/group is an object of a specified category.
:::

::: {.notation #not:example-symbol defines="symbol|$x$"}
Write @term:not:example-symbol for the chosen element.
:::
"""

USE = """\
# Terms

::: {.proposition #prop:consumer}
An @term:def:odd-lattice belongs to the indicated collection of @term:def:odd-lattice/plural.
:::

::: {.proof proves="prop:consumer"}
Apply @term:def:group/group to @term:not:example-symbol.
:::
"""


def book(tmp_path: Path, usage: str = USE, definitions: str = DECLARATIONS) -> Path:
    (tmp_path / "_quarto.yml").write_text(CONFIG)
    (tmp_path / "index.md").write_text(usage)
    (tmp_path / "concepts").mkdir()
    (tmp_path / "concepts/definitions.md").write_text(definitions)
    extension = tmp_path / "_extensions/local/amsthm-refs"
    extension.mkdir(parents=True)
    (extension / "amsthm-refs.lua").write_text(
        "local ref_prefixes = { def = true, prop = true, [\"not\"] = true }\n"
    )
    return tmp_path


def run_registry(project: Path) -> subprocess.CompletedProcess:
    assert (SCRIPTS / "docs_terms.py").is_file()
    return subprocess.run(
        ["uv", "run", "--script", str(SCRIPTS / "docs_terms.py"),
         "--project", str(project), "--registry", str(project / "._term_registry.json")],
        capture_output=True, text=True, timeout=120,
    )


def run_graph(project: Path) -> tuple[dict, list[dict]]:
    out = project / "graph"
    subprocess.run(
        ["uv", "run", "--script", str(SCRIPTS / "docs_dependency_graph.py"),
         "--project", str(project), "--out", str(out)],
        capture_output=True, text=True, timeout=120, check=True,
    )
    return tuple(json.loads((out / name).read_text()) for name in
                 ("dependency-graph.json", "dependency-findings.json"))


def test_catalogue_is_owned_by_live_definitions(tmp_path):
    project = book(tmp_path)
    result = run_registry(project)
    assert result.returncode == 0, result.stderr
    terms = json.loads((project / "._term_registry.json").read_text())
    assert terms["term:def:odd-lattice"] == {
        "owner": "def:odd-lattice", "chapter": "concepts/definitions.md",
        "display": "odd lattice",
    }
    assert terms["term:def:odd-lattice/plural"]["display"] == "odd lattices"
    assert terms["term:def:odd-lattice/initial"]["display"] == "Odd lattice"
    assert terms["term:def:group/group"]["display"] == "group"
    assert terms["term:not:example-symbol"]["display"] == "$x$"
    path = project / "concepts/definitions.md"
    path.write_text(path.read_text().replace('defines="odd lattice;', 'defines="odd integral lattice;'))
    result = run_registry(project)
    assert result.returncode == 0, result.stderr
    terms = json.loads((project / "._term_registry.json").read_text())
    assert terms["term:def:odd-lattice"]["display"] == "odd integral lattice"


def test_semantic_uses_supply_graph_edges_without_manual_refs(tmp_path):
    graph, findings = run_graph(book(tmp_path))
    edges = {(e["source"], e["target"]): e for e in graph["edges"]}
    assert edges["prop:consumer", "def:odd-lattice"]["statement"]
    assert edges["prop:consumer", "def:group"]["proof"]
    assert edges["prop:consumer", "not:example-symbol"]["proof"]
    assert not any(n.get("work", "").startswith("term:") for n in graph["nodes"])
    assert not findings, findings


@pytest.mark.parametrize("bad", [
    "@term:def:missing",
    "@term:def:odd-lattice/undeclared",
    "@term:prop:consumer",
    "[@term:def:odd-lattice]",
    "**@term:def:odd-lattice**",
    "$@term:def:odd-lattice$",
    "$@{term:def:odd-lattice/plural}$",
    "*phrase with @{term:def:odd-lattice}*",
    "[@term:def:odd-lattice](https://example.com)",
])
def test_invalid_tags_fail_preflight_and_graph(tmp_path, bad):
    project = book(tmp_path, USE.replace("@term:def:odd-lattice belongs", bad + " belongs"))
    result = run_registry(project)
    assert result.returncode != 0
    assert "term:" in result.stderr
    _, findings = run_graph(project)
    assert any(f["kind"] == "invalid-term-reference" for f in findings), findings


def test_adjacent_manual_reference_does_not_satisfy_semantic_use(tmp_path):
    usage = USE.replace("@term:def:odd-lattice belongs", "odd lattice (@def:odd-lattice) belongs")
    _, findings = run_graph(book(tmp_path, usage))
    assert any(f["kind"] == "uncited-term" and f["detail"] == "odd lattice"
               and f["blocks"][0] == "prop:consumer" for f in findings), findings


def test_real_quarto_renders_link_label_and_math_from_one_declaration(tmp_path):
    project = book(tmp_path)
    extension = project / "_extensions/local/amsthm-refs"
    shutil.copy(EXTENSIONS / "amsthm-refs/amsthm-refs.lua", extension)
    shutil.copy(EXTENSIONS / "amsthm-refs/_extension.yml", extension)
    shutil.copytree(EXTENSIONS / "amsthm-divs", project / "_extensions/local/amsthm-divs")
    shutil.copytree(EXTENSIONS.parent / "dzackgarza/custom-numbered-blocks",
                    project / "_extensions/dzackgarza/custom-numbered-blocks")
    (project / "_quarto.yml").write_text(
        "project:\n  type: book\n  output-dir: _site\n  pre-render: [./terms.sh]\n"
        "book:\n  title: Semantic terms\n  chapters: [index.md, concepts/definitions.md]\n"
        "format: html\nfilters: [amsthm-refs, amsthm-divs, custom-numbered-blocks]\n"
        "custom-numbered-blocks:\n  appearances:\n    thmlike:\n"
        "      container: quartothmlike\n  groups:\n    blocks:\n"
        "      appearance: thmlike\n  classes:\n"
        "    definition: {group: blocks, label: Definition}\n"
        "    proposition: {group: blocks, label: Proposition}\n"
        "    notation: {group: blocks, label: Notation}\n"
    )
    script = project / "terms.sh"
    script.write_text(
        f'#!/bin/sh\nuv run --script "{SCRIPTS / "docs_terms.py"}" '
        '--project . --registry ._term_registry.json\n'
    )
    script.chmod(0o755)
    proc = subprocess.run(["quarto", "render", str(project)], text=True,
                          capture_output=True, timeout=180)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    html = (project / "_site/index.html").read_text()
    assert 'href="concepts/definitions.html#def:odd-lattice"' in html
    assert '<em>odd lattice</em>' in html
    assert '<em>odd lattices</em>' in html
    assert 'data-definition="def:group"' in html
    assert '<em>group</em>' in html
    assert 'href="concepts/definitions.html#not:example-symbol"' in html
    assert r'\(x\)' in html
    assert '@term:' not in html
    definitions = (project / "_site/concepts/definitions.html").read_text()
    assert 'id="def:odd-lattice"' in definitions
    assert 'href="definitions.html#def:odd-lattice"' in definitions or 'href="#def:odd-lattice"' in definitions

    path = project / "concepts/definitions.md"
    path.write_text(path.read_text().replace('defines="odd lattice;', 'defines="odd integral lattice;'))
    proc = subprocess.run(["quarto", "render", str(project)], text=True,
                          capture_output=True, timeout=180)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    html = (project / "_site/index.html").read_text()
    assert '<em>odd integral lattice</em>' in html
    assert '<em>odd lattice</em>' not in html


def test_invalid_declaration_cannot_reuse_a_stale_catalogue(tmp_path):
    project = book(tmp_path)
    assert run_registry(project).returncode == 0
    path = project / "concepts/definitions.md"
    path.write_text(path.read_text().replace(
        "plural|odd lattices", "plural|odd lattices; plural|different lattices"
    ))
    result = run_registry(project)
    assert result.returncode != 0
    assert "ambiguous" in result.stderr
    assert not (project / "._term_registry.json").exists()


def test_declared_display_does_not_override_the_renderer(tmp_path):
    project = book(tmp_path, definitions=DECLARATIONS.replace(
        'defines="odd lattice;', 'defines="**odd lattice**;'
    ))
    result = run_registry(project)
    assert result.returncode != 0
    assert "unstyled inline text" in result.stderr
