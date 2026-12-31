"""Exercise source lint, one-page rendering and publication on a small Quarto book."""

from __future__ import annotations

import json
import os
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]


@pytest.fixture
def book(tmp_path):
    writing = tmp_path / "writing"
    project = writing / ".book"
    project.mkdir(parents=True)
    for name in ("calculus-on-schemes", "category-theory", "coble", "data", "lattice-theory", ".assets"):
        (writing / name).mkdir()
        (project / name).symlink_to(Path("..") / name)
    (writing / "index.md").write_text("# Preface\n\nPreface text.\n")
    (project / "index.md").symlink_to("../index.md")
    (writing / "coble" / "index.md").write_text("# Chapter\n\nChapter text.\n")
    (writing / "category-theory" / "index.md").write_text("# Other chapter\n\nOther text.\n")

    config = (REPO / "writing/.book/_quarto.yml").read_text().split("\nbook:", 1)[0]
    (project / "_quarto.yml").write_text(config + """
book:
  title: Lint fixture
  site-url: https://example.test/book/
  chapters:
    - index.md
    - category-theory/index.md
    - coble/index.md
format: html
bibliography:
  - .assets/references.bib
custom-numbered-blocks:
  classes:
    theorem: {}
""")
    lua = project / "_extensions/local/amsthm-refs"
    lua.mkdir(parents=True)
    shutil.copyfile(REPO / "writing/.book/_extensions/local/amsthm-refs/amsthm-refs.lua",
                    lua / "amsthm-refs.lua")
    for name in ("term-registry.sh", "copy-resources.sh", "dependency-graph.sh"):
        shutil.copy2(REPO / "writing/.assets" / name, writing / ".assets" / name)
    for name in ("docs_check.py", "docs_render.py", "docs_figures.py", "docs_dependency_graph.py",
                 "docs_terms.py", "pandoc_authoring.py", "docs_book_targets.py",
                 "docs_literature_citations.py", "docs_literature_sources.py", "docs_literature_links.py"):
        (tmp_path / "scripts").mkdir(exist_ok=True)
        shutil.copyfile(REPO / "scripts" / name, tmp_path / "scripts" / name)
    (writing / ".assets/refs-web.bib").touch()
    (writing / ".assets/book-evidence").mkdir()
    (writing / ".assets/book-evidence/reviewed.jsonl").touch()
    (writing / ".assets/literature-sources").mkdir()
    for name in ("pdf.json", "web.json"):
        (writing / ".assets/literature-sources" / name).write_text("{}")
    diagram = writing / "category-theory/lean"
    diagram.mkdir()
    (diagram / "category-graph.html").write_text("<html>Diagram</html>")
    (diagram / "category-graph.dot").write_text("digraph {}")
    for name in ("reference", "papers"):
        (writing / "coble" / name).mkdir()

    home = tmp_path / "home"
    pandoc = home / ".pandoc"
    for name in ("bib", "templates/css", "figures/rendered", "filters"):
        (pandoc / name).mkdir(parents=True)
    for name in ("authoring.py", "authoring.json", "citation-forms.json", "authoring.lua", "citation-forms.lua"):
        shutil.copyfile(Path.home() / ".pandoc/filters" / name, pandoc / "filters" / name)
    (pandoc / "bib/references.bib").touch()
    (pandoc / "templates/css/mathjax-macros.html").touch()
    env = dict(os.environ, HOME=str(home), PANDOC_DIR=str(pandoc))
    env.setdefault("QUARTO", "quarto" if shutil.which("quarto") else "uvx --from quarto-cli quarto")
    env["UV_CACHE_DIR"] = subprocess.check_output(["uv", "cache", "dir"], text=True).strip()

    site = project / "_site"
    site.mkdir()
    (site / "index.html").write_text("Complete published index")
    (site / "retained.html").write_text("Complete published page")
    return project, env


def snapshot(site):
    return {p.relative_to(site): p.read_bytes() for p in site.rglob("*") if p.is_file()}


def run_book(project, env, recipe, *args):
    return subprocess.run(
        ["just", "--justfile", str(REPO / "justfile"), "--working-directory",
         str(project.parent.parent), recipe, *args],
        env=env, capture_output=True, text=True, timeout=180, check=False,
    )


def test_docs_lint_checks_the_sources_of_new_parts_and_standalone_chapters(book):
    project, env = book
    config = project / "_quarto.yml"
    part = "symmetric-spaces-and-period-domains"
    config.write_text(config.read_text().replace(
        "    - coble/index.md\n",
        f"    - coble/index.md\n    - part: {part}/index.md\n    - extra.md\n",
    ))
    (project.parent / part).mkdir()
    (project.parent / part / "index.md").write_text("# New part\n")
    (project.parent / "extra.md").write_text("# Extra chapter\n")
    (project / "extra.md").symlink_to("../index.md")
    shutil.copytree(project.parent / part, project / part)
    wrong = run_book(project, env, "docs-lint")
    assert wrong.returncode != 0 and "extra.md links to" in wrong.stderr
    (project / "extra.md").unlink()
    (project / "extra.md").symlink_to("../extra.md")
    copied = run_book(project, env, "docs-lint")
    assert copied.returncode != 0 and f"{part} is a copy" in copied.stderr
    (project / part).rename(project / "old-copy")
    (project / part).symlink_to(Path("..") / part)
    fixed = run_book(project, env, "docs-lint")
    assert fixed.returncode == 0, fixed.stdout + fixed.stderr


def test_docs_lint_reads_the_shared_bibliography_without_rendering(book):
    project, env = book
    before = snapshot(project / "_site")
    source = Path(env["HOME"]) / ".pandoc/bib/references.bib"
    (project / "index.md").write_text("# Preface\n\nSee [@TestBook].\n")
    missing = run_book(project, env, "docs-lint")
    assert missing.returncode != 0 and "TestBook" in missing.stdout, missing.stdout + missing.stderr
    link = project / ".assets/references.bib"
    assert link.is_symlink() and link.resolve() == source
    source.write_text("@book{TestBook, title={A Test Book}}\n")
    result = run_book(project, env, "docs-lint", "index.md")
    assert result.returncode == 0, result.stdout + result.stderr
    assert snapshot(project / "_site") == before
    assert not (project / "._term_registry.json").exists()


def test_one_page_render_does_not_touch_site_or_require_other_pages(book):
    project, env = book
    site = project / "_site"
    before = snapshot(site)
    result = run_book(project, env, "docs-render-page", "coble/index.md")
    assert result.returncode == 0, result.stdout + result.stderr
    assert snapshot(site) == before
    assert not list((project / ".tmp").glob("docs-lint.*"))


def test_one_page_render_failure_keeps_site_and_cleans_scratch(book):
    project, env = book
    site = project / "_site"
    before = snapshot(site)
    result = run_book(project, env, "docs-render-page", "coble/missing.md")
    assert result.returncode != 0
    assert snapshot(site) == before
    assert not list((project / ".tmp").glob("docs-lint.*"))


def test_full_render_still_runs_publication_hooks(book):
    project, env = book
    (project / "category-theory/index.md").write_text(
        '# Chapter\n\n::: {.theorem #thm:sample title="Sample"}\nStatement.\n:::\n'
    )
    (project / "coble/index.md").write_text(
        '# Other chapter\n\n::: {.proof proves="thm:sample"}\nSee [@TestBook, Theorem 1].\n:::\n'
    )
    (Path(env["HOME"]) / ".pandoc/bib/references.bib").write_text(
        "@book{TestBook, title={A Test Book}, author={Smith, Jane}, year={2020}}\n"
    )
    (project / "._htmlbook_xref.json").write_text(json.dumps({
        "thm:sample": {"file": "category-theory/index", "src": "category-theory/index.md",
                       "reflabel": "Theorem", "refnumber": "1"}
    }))
    # Publication identifies the source revision of the miniature book itself.
    git = ["git", "-C", str(project.parent.parent), "-c", "user.name=Test", "-c", "user.email=test@example.test"]
    subprocess.run([*git, "init", "--quiet"], env=env, check=True)
    subprocess.run([*git, "add", "writing"], env=env, check=True)
    subprocess.run([*git, "commit", "--quiet", "--message", "Sample book"], env=env, check=True)
    revision = subprocess.check_output([*git, "rev-parse", "HEAD"], env=env, text=True).strip()
    subprocess.run(
        ["just", "--justfile", str(REPO / "justfile"), "--working-directory",
         str(project.parent.parent), "docs-assets"],
        env=env, check=True, timeout=60,
    )
    result = subprocess.run(
        [*shlex.split(env["QUARTO"]), "render", "--to", "html"],
        cwd=project, env=env, capture_output=True, text=True, timeout=180, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    site = project / "_site"
    assert (site / "category-theory/category-graph.dot").read_text() == "digraph {}"
    assert (site / "dependency-graph/dependency-graph.json").is_file()
    assert 'data-proves="thm:sample"' in (site / "coble/index.html").read_text()
    records = (site / "dependency-graph/book.lit.jsonl").read_text().splitlines()
    annotation, = [json.loads(line) for line in records]
    assert annotation["id"] == "thm:sample"
    assert annotation["subject"][0]["version"] == revision
    assert annotation["subject"][0]["uri"].endswith("/category-theory/index.html")
    evidence, = annotation["extensions"].values()
    assert evidence["proof"] and not evidence["statement"]
    assert evidence["occurrences"][0]["work"] == "TestBook"
    findings = json.loads((site / "dependency-graph/source-findings.json").read_text())
    assert not any("missing rendered citation" in str(row) for row in findings)


def test_full_gate_checks_balanced_parens_in_url(book, monkeypatch, capsys):
    import runpy
    import sys
    import types
    import urllib.error
    import urllib.request

    project, _ = book
    (project / ".assets/references.bib").touch()
    (project / ".assets/mathjax-macros.html").touch()
    valid = "https://example.test/paper/(a(b))/full"
    missing = "https://example.test/missing/(2026)/full"
    simple = "https://example.test/simple"
    (project / "index.md").write_text(f"[Paper]({valid}) [Other]({simple}) [Missing]({missing})")
    seen = set()

    def head(request, *, timeout):
        seen.add(request.full_url)
        if request.full_url not in {valid, simple}:
            raise urllib.error.HTTPError(request.full_url, 404, "Not Found", {}, None)

    root = project.parent.parent
    monkeypatch.chdir(root)
    monkeypatch.syspath_prepend(str(root / "scripts"))
    monkeypatch.setattr(sys, "argv", ["docs_check.py"])
    render = types.ModuleType("docs_render")
    render.render_book = lambda: ""  # the pages of `project` are the finished render
    monkeypatch.setitem(sys.modules, "docs_render", render)
    monkeypatch.setattr(
        subprocess, "run",
        lambda cmd, **kwargs: subprocess.CompletedProcess(cmd, int(cmd[0] == "pgrep"), "", ""),
    )
    monkeypatch.setattr(urllib.request, "urlopen", head)
    with pytest.raises(SystemExit) as failure:
        runpy.run_path(str(root / "scripts/docs_check.py"), run_name="__main__")
    assert failure.value.code == 1
    assert seen == {valid, simple, missing}
    assert "external link 404 (does not exist): " + missing in capsys.readouterr().out
