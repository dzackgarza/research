"""The book's dependency graph, built by scripts/docs_dependency_graph.py on a small book.

The script is run as the post-render step runs it, through `uv run --script`, on a
two-chapter fixture project; the assertions read the node-link JSON and the findings
it writes.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "docs_dependency_graph.py"

CONFIG = """\
book:
  chapters:
    - one.md
    - part: two.md
      chapters: [three.md]
custom-numbered-blocks:
  classes:
    theorem: {}
    lemma: {}
    definition: {}
    remark: {}
"""

LUA = 'local ref_prefixes = { thm = true, lem = true, def = true }\n'

ONE = """\
::: {.definition #def:a title="A" defines="round apple"}
An $a$ is a **round apple**; an **apple** is a fruit; $b$ are **round apples**.
:::

::: {.lemma #lem:b}
Every $a$ (@def:a) is a $b$, so round apples are $b$.
:::

::: {.proof proves="lem:b"}
By [@def:a] and [-@thm:c], by [@Smith20, Theorem 2 and Lem. 4.1] and [@Smith20, Thm. 2].
:::

::: {.proof}
Orphan.
:::
"""

TWO = "# Part\n"

THREE = """\
::: {.theorem #thm:c}
By @lem:b, and @thm:missing, every round apple is $c$. Also @sec-elsewhere; compare @rmk:d.
:::

::: {.lemma}
Uses @def:a.
:::

::: {.remark #rmk:d}
A pointer back to @thm:c, about a round apple [@Jones19, Thm. 1], [@Dol13, §8, p. 37], [@Ray20, Figs. 7 and 8], [@Kul77, Thm. II], [@Vin75, Thm. 2.6 bis] and [@Vin85, Introduction, no. 1, printed pp. 31–32].
:::

::: {.lemma #lem:e}
A round apple is an apple [@Brown18].
:::

::: {.lemma #lem:g}
Every $c$ is $d$.
:::

::: {.proof proves="lem:g"}
By [@Green21], [@Green21, Ch. 3], [@stacks-02LS], [@Lang02, Tag 01DQ, §III.2 and (2.9)] and [@OM00, §42E, 42:16].
:::

::: {.lemma #lem:f}
A [round apple]{.other-sense} of a tree is a crown.
A round $x$ apple is a crown.
:::

::: {.remark #rmk:open}
Its closing fence is on the text line.:::
"""


def run(tmp_path: Path, *, one: str = ONE, three: str = THREE) -> tuple[dict, list[dict], int]:
    lua = tmp_path / "_extensions" / "local" / "amsthm-refs"
    lua.mkdir(parents=True)
    (lua / "amsthm-refs.lua").write_text(LUA)
    (tmp_path / "_quarto.yml").write_text(CONFIG)
    for name, text in {"one.md": one, "two.md": TWO, "three.md": three}.items():
        (tmp_path / name).write_text(text)
    out = tmp_path / "out"
    done = subprocess.run(
        ["uv", "run", "--script", str(SCRIPT), "--project", str(tmp_path), "--out", str(out),
         "--check"],
        capture_output=True, text=True, timeout=300, check=False)
    graph = json.loads((out / "dependency-graph.json").read_text())
    findings = json.loads((out / "dependency-findings.json").read_text())
    return graph, findings, done.returncode


def test_proofs_follow_ids_across_chapters_and_never_guess_from_position(tmp_path):
    graph, findings, _ = run(tmp_path, one="""\
::: {.lemma #lem:seed title="Seed"}
An apple bears seeds.
:::

::: {.proof}
Unassigned argument.
:::

::: {.proof proves="thm:orchard"}
Apply @lem:seed.
:::
""", three="""\
::: {.theorem #thm:orchard title="Orchard"}
An orchard bears seeds.
:::

::: {.remark #rmk:tree title="Trees"}
Some trees bear apples.
:::

::: {.proof proves="rmk:tree"}
An argument presented without a theorem-like statement.
:::

::: {.proof proves="lem:unknown"}
No such lemma.
:::
""")
    assert {n["id"]: n["proved"] for n in graph["nodes"]} == {
        "lem:seed": False, "thm:orchard": True, "rmk:tree": False,
    }
    assert [(e["source"], e["target"], e["proof"]) for e in graph["edges"]] == [
        ("thm:orchard", "lem:seed", True)]
    assert [(f["kind"], f["chapter"], f["blocks"]) for f in findings] == [
        ("orphan-proof", "one.md", []),
        ("proof-target-kind", "three.md", ["rmk:tree"]),
        ("orphan-proof", "three.md", ["lem:unknown"]),
    ]


def test_edges_come_from_statement_and_proof_references(tmp_path):
    graph, findings, code = run(tmp_path)
    edges = {(e["source"], e["target"]): e for e in graph["edges"]}
    assert edges[("lem:b", "def:a")]["statement"] and edges[("lem:b", "def:a")]["proof"]
    assert edges[("lem:b", "thm:c")] == {"source": "lem:b", "target": "thm:c", "forward": True,
                                         "relation": "uses",
                                         "statement": False, "proof": True}
    assert ("thm:c", "lem:b") in edges
    assert edges[("thm:c", "rmk:d")]["relation"] == edges[("rmk:d", "thm:c")]["relation"] == "mentions"
    nodes = {n["id"]: n for n in graph["nodes"]}
    assert nodes["lem:b"]["proved"] and not nodes["thm:c"]["proved"]
    assert [nodes[i]["position"] for i in ("def:a", "lem:b", "thm:c")] == [0, 1, 2]
    assert ("three.md#3", "def:a") in edges
    assert code == 1



def test_findings_name_each_defect(tmp_path):
    _, findings, _ = run(tmp_path)
    by_kind = {f["kind"]: f for f in findings}
    assert sorted(f["kind"] for f in findings) == [
        "cycle", "dangling", "missing-id", "orphan-proof", "parse-warning", "uncited-term", "uncited-term", "uncited-term", "uncited-term", "uncited-term",
        "unlocated-citation", "unlocated-citation"]
    uses = [f for f in findings if f["kind"] == "uncited-term"]
    assert {tuple(f["blocks"]) for f in uses} == {("lem:e", "def:a"), ("thm:c", "def:a"), ("rmk:d", "def:a"), ("def:a", "def:a"), ("lem:b", "def:a")}
    assert all(f["detail"] == "round apple" and f["part"] == "statement" for f in uses)
    assert by_kind["dangling"] == {"kind": "dangling", "chapter": "three.md",
                                   "blocks": ["thm:c", "thm:missing"], "detail": ""}
    assert by_kind["missing-id"]["blocks"] == ["three.md#3"]
    assert by_kind["orphan-proof"]["chapter"] == "one.md"
    assert by_kind["parse-warning"]["chapter"] == "three.md"
    assert "unclosed" in by_kind["parse-warning"]["detail"]
    assert [f for f in findings if f["blocks"][:1] == ["lem:f"]] == []
    assert sorted(by_kind["cycle"]["blocks"]) == ["lem:b", "thm:c"]

def test_cited_results_are_nodes(tmp_path):
    graph, findings, _ = run(tmp_path)
    nodes = {n["id"]: n for n in graph["nodes"]}
    edges = {(e["source"], e["target"]): e for e in graph["edges"]}
    assert nodes["Smith20 Thm. 2"]["kind"] == "reference"
    assert nodes["Smith20 Thm. 2"]["work"] == "Smith20"
    assert edges[("lem:b", "Smith20 Thm. 2")]["relation"] == "uses"
    assert edges[("lem:b", "Smith20 Lem. 4.1")]["proof"]
    assert edges[("rmk:d", "Jones19 Thm. 1")]["relation"] == "mentions"
    assert edges[("lem:g", "stacks-02LS")]["relation"] == "uses"
    works = {n["work"] for n in graph["nodes"] if n["kind"] == "reference"}
    assert "Brown18" not in works and "Green21" not in works
    assert not any(t.startswith(("Green21", "Brown18")) for _, t in edges)
    unlocated = sorted((f["blocks"], f["detail"]) for f in findings
                       if f["kind"] == "unlocated-citation")
    assert unlocated == [(["lem:g"], "@Green21"), (["lem:g"], "@Green21, Ch. 3")]


def test_locators_name_tags_subsections_and_numbered_items(tmp_path):
    graph, _, _ = run(tmp_path)
    targets = {t for s, t in ((e["source"], e["target"]) for e in graph["edges"]) if s == "lem:g"}
    assert {"Lang02 Tag 01DQ", "Lang02 §III.2", "Lang02 (2.9)", "OM00 42:16"} <= targets


def test_a_page_is_not_a_lettered_section(tmp_path):
    graph, _, _ = run(tmp_path)
    assert not any(n["id"].startswith("Dol13") for n in graph["nodes"])


def test_plural_labels_name_each_result(tmp_path):
    graph, _, _ = run(tmp_path)
    targets = {e["target"] for e in graph["edges"] if e["source"] == "rmk:d"}
    assert {"Ray20 Fig. 7", "Ray20 Fig. 8", "Kul77 Thm. II", "Vin75 Thm. 2.6 bis", "Vin85 Intro. no. 1"} <= targets


def test_source_policy_gate(tmp_path):
    lua = tmp_path / "_extensions/local/amsthm-refs"
    lua.mkdir(parents=True)
    (lua / "amsthm-refs.lua").write_text(LUA)
    (tmp_path / "_quarto.yml").write_text(CONFIG)
    (tmp_path / "one.md").write_text("# Terms\n\n" + ONE)
    (tmp_path / "two.md").write_text("# Part\n")
    (tmp_path / "three.md").write_text("# More terms\n\n" + THREE)
    done = subprocess.run(
        ["uv", "run", "--script", str(SCRIPT), "--project", str(tmp_path), "--lint-only"],
        capture_output=True, text=True, timeout=120, check=False)
    assert done.returncode == 1, done.stderr
    assert "DEF-26" in done.stderr and "round apple" in done.stderr
    assert "SEC-6" in done.stderr and "thm:c" in done.stderr
    assert "Candidate declared forms: @term:def:a (round apple)" in done.stderr
    assert not (tmp_path / "_site").exists()


def test_source_policy_gate_accepts_well_formed_source(tmp_path):
    lua = tmp_path / "_extensions/local/amsthm-refs"
    lua.mkdir(parents=True)
    (lua / "amsthm-refs.lua").write_text(LUA)
    (tmp_path / "_quarto.yml").write_text(CONFIG)
    (tmp_path / "one.md").write_text(r"""# Terms

::: {.definition #def:a title="Round apple" defines="round apple"}
An @term:def:a is a fruit.
:::

::: {.lemma #lem:b title="Fruit"}
Every @term:def:a is a fruit.
:::

::: {.proof proves="lem:b"}
By @def:a.
:::

**Case 1.** The tuple is $\qty{x,y}$.

> A quotation with **emphasis**, a reference to the previous theorem,
> and $\left(x\right)$.

~~~markdown
**Remark.** A literal example.
~~~
""")
    (tmp_path / "two.md").write_text("# Part\n")
    (tmp_path / "three.md").write_text("# Further results\n")
    done = subprocess.run(
        ["uv", "run", "--script", str(SCRIPT), "--project", str(tmp_path), "--lint-only"],
        capture_output=True, text=True, timeout=120, check=False)
    assert done.returncode == 0, done.stderr


def test_source_policy_gate_raises_independent_defects(tmp_path):
    lua = tmp_path / "_extensions/local/amsthm-refs"
    lua.mkdir(parents=True)
    (lua / "amsthm-refs.lua").write_text(LUA)
    (tmp_path / "_quarto.yml").write_text(CONFIG)
    (tmp_path / "one.md").write_text(r"""# Terms

::: {.definition #def:a title="Round apple" defines="round apple; $x$"}
An @term:def:a is a *fruit*.
:::

::: {.definition #def:b title="Pear" defines="pear"}
A fruit of a particular species.
:::

::: {.lemma #thm:wrong}
An @term:def:a is a fruit.
:::

::: {.theorem #thm:later title="Fruit"}
An @term:def:a is a fruit.
:::

::: {.proof proves="thm:later"}
By @thm:after.
:::

::: {.theorem #thm:after title="Trees"}
An @term:def:a grows on a tree.
:::

::: {.proof proves="thm:after"}
By inspection of the tree.
:::

::: {.meta}
Audit completed.
:::

**Remark.** The previous theorem uses $\left(x\right)$.

This is **important**.

The map satisfies the injectivity condition.

The semantic interpretation is unspecified.

TODO: finish the argument.

$\newcommand{\foo}{x}$

~~~tikzcd
x \arrow[r] & y
~~~
""")
    (tmp_path / "two.md").write_text("# Part\n")
    (tmp_path / "three.md").write_text("# Further results\n")
    out = tmp_path / "lint"
    done = subprocess.run(
        ["uv", "run", "--script", str(SCRIPT), "--project", str(tmp_path), "--lint-only",
         "--out", str(out)], capture_output=True, text=True, timeout=120, check=False)
    assert done.returncode == 1, done.stderr
    findings = json.loads((out / "dependency-findings.json").read_text())
    expected = {
        "block-syntax": "DEF-4", "missing-title": "SEC-6",
        "manual-definiendum": "DEF-26", "missing-term-introduction": "DEF-26",
        "unaddressable-form": "XREF-5", "undue-emphasis": "PR-10",
        "missing-proof": "SEC-6", "forward-dependency": "SEC-6",
        "inline-unit": "SEC-2", "audit-metadata": "SEC-17",
        "positional-reference": "XREF-1", "manual-delimiter": "NOT-9",
        "diagram-syntax": "DIA-8", "retired-term": "TERM-1",
        "nominalized-predicate": "PR-50", "local-macro": "NOT-6", "placeholder": "PR-72",
    }
    actual = {f["kind"]: f["policy"] for f in findings}
    assert all(f["remediation"].strip() for f in findings)
    assert all(f["remediation"] in done.stderr for f in findings)
    assert any(f["kind"] == "manual-definiendum" and
               "@term:def:a" in f["remediation"] and "defines=" in f["remediation"]
               for f in findings)
    assert any(f["kind"] == "missing-proof" and
               '::: {.proof proves="' in f["remediation"] for f in findings)

    assert expected.items() <= actual.items(), findings
    assert any(f["kind"] == "forward-dependency" and
               f["blocks"] == ["thm:later", "thm:after"] for f in findings)
    assert any(f["kind"] == "manual-definiendum" and
               "fruit" in f["detail"] for f in findings)
    assert not (tmp_path / "_site").exists()


def test_publication_gate_rejects_source_defects_before_render(tmp_path):
    import os

    writing = tmp_path / "writing"
    project = writing / ".book"
    project.mkdir(parents=True)
    for part in ("calculus-on-schemes", "category-theory", "coble", "data", "lattice-theory", ".assets"):
        (writing / part).mkdir()
        (project / part).symlink_to(writing / part, target_is_directory=True)
    (writing / "index.md").write_text("# Terms\n")
    (project / "index.md").symlink_to(writing / "index.md")
    chapter = writing / "category-theory/terms.md"
    chapter.write_text("""# Mathematics

::: {.definition #def:fruit title="Fruit" defines="round fruit"}
A *round fruit* is an object of the specified type.
:::
""")
    (project / "_quarto.yml").write_text("""book:
  chapters: [index.md, category-theory/terms.md]
custom-numbered-blocks:
  classes:
    definition: {}
bibliography:
  - .assets/references.bib
""".replace("chapters: [index.md, category-theory/terms.md]",
            "chapters:\n    - index.md\n    - category-theory/terms.md"))
    extension = project / "_extensions/local/amsthm-refs"
    extension.mkdir(parents=True)
    (extension / "amsthm-refs.lua").write_text(LUA)
    for name in ("references.bib", "refs-web.bib", "mathjax-macros.html"):
        (writing / ".assets" / name).write_text("")
    sentinel = tmp_path / "render-was-called"
    probe = tmp_path / "quarto-probe.py"
    probe.write_text(f"from pathlib import Path\nPath({str(sentinel)!r}).touch()\n")
    env = dict(os.environ, QUARTO=f"python3 {probe}")
    gate = SCRIPT.with_name("docs_check.py")

    bad = subprocess.run(["python3", str(gate)], cwd=tmp_path, env=env,
                         capture_output=True, text=True, timeout=120)
    assert bad.returncode == 1, bad.stdout + bad.stderr
    assert "FAILED (source)" in bad.stdout and "manual-definiendum" in bad.stdout
    assert not sentinel.exists()

    chapter.write_text(chapter.read_text().replace("*round fruit*", "@term:def:fruit"))
    good = subprocess.run(["python3", str(gate), "--source"], cwd=tmp_path, env=env,
                          capture_output=True, text=True, timeout=120)
    assert good.returncode == 0, good.stdout + good.stderr
    assert not sentinel.exists()

    # Chapter lint uses the book-wide catalogue but does not emit unrelated
    # findings. Full lint still rejects those findings.
    (writing / "index.md").write_text("""# Introduction

::: {.definition #def:earlier title="Earlier notion" defines="earlier notion"}
A @term:def:earlier is specified here.
:::

**Undue emphasis.** This is an introduction.
""".replace("**Undue emphasis.**", "There is **undue emphasis**."))
    chapter.write_text(chapter.read_text().replace("specified type.",
                                                  "type of @term:def:earlier."))
    focused = subprocess.run(
        ["python3", str(gate), "--source", "--chapter", str(chapter)],
        cwd=tmp_path, env=env, capture_output=True, text=True, timeout=120)
    assert focused.returncode == 0, focused.stdout + focused.stderr
    assert "category-theory/terms.md" in focused.stdout
    whole = subprocess.run(["python3", str(gate), "--source"], cwd=tmp_path, env=env,
                           capture_output=True, text=True, timeout=120)
    assert whole.returncode == 1, whole.stdout + whole.stderr
    assert "undue-emphasis" in whole.stdout and "Fix:" in whole.stdout
    assert not sentinel.exists()

    # The source gate must check the catalog's work against this book's
    # actual bibliography. Change only the mapping in an isolated home.
    installed = Path.home() / ".pandoc/filters"
    filters = tmp_path / ".pandoc/filters"
    filters.mkdir(parents=True)
    for name in ("authoring.py", "authoring.json"):
        (filters / name).write_bytes((installed / name).read_bytes())
    forms = json.loads((installed / "citation-forms.json").read_text())
    stacks = next(form for form in forms if form["name"] == "stacks")
    stacks["key"] = "Alternate"
    (filters / "citation-forms.json").write_text(json.dumps(forms))
    env.update(HOME=str(tmp_path), UV_CACHE_DIR=os.environ.get("UV_CACHE_DIR", str(Path.home() / ".cache/uv")))
    (writing / "index.md").write_text("# Introduction\n\nSee [@stacks-04WM; @stacks-02LS].\n")
    chapter.write_text(chapter.read_text().replace("type of @term:def:earlier.", "specified type."))
    bibliography = writing / ".assets/references.bib"
    bibliography.write_text("@book{The25, title={Old}}\n")
    missing = subprocess.run(["python3", str(gate), "--source"], cwd=tmp_path, env=env,
                             capture_output=True, text=True, timeout=120)
    assert missing.returncode == 1, missing.stdout + missing.stderr
    for key in ("stacks-04WM", "stacks-02LS"):
        assert f"@{key} resolves to missing bibliography key @Alternate" in missing.stdout
    bibliography.write_text("@book{Alternate, title={New}}\n")
    current = subprocess.run(["python3", str(gate), "--source"], cwd=tmp_path, env=env,
                             capture_output=True, text=True, timeout=120)
    assert current.returncode == 0, current.stdout + current.stderr
