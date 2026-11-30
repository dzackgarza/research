"""Semantic term references must carry their own label and dependency."""

from __future__ import annotations

import json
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

::: {.proof}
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
