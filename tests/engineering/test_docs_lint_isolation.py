"""Exercise the real lint recipe on a small, symlinked Quarto book."""

from __future__ import annotations

import os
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
                 "docs_terms.py"):
        (tmp_path / "scripts").mkdir(exist_ok=True)
        shutil.copyfile(REPO / "scripts" / name, tmp_path / "scripts" / name)
    (writing / ".assets/refs-web.bib").touch()
    diagram = writing / "category-theory/lean"
    diagram.mkdir()
    (diagram / "category-graph.html").write_text("<html>Diagram</html>")
    (diagram / "category-graph.dot").write_text("digraph {}")
    for name in ("reference", "papers"):
        (writing / "coble" / name).mkdir()

    home = tmp_path / "home"
    pandoc = home / ".pandoc"
    for name in ("bib", "templates/css", "figures/rendered"):
        (pandoc / name).mkdir(parents=True)
    (pandoc / "bib/references.bib").touch()
    (pandoc / "templates/css/mathjax-macros.html").touch()
    env = dict(os.environ, HOME=str(home), PANDOC_DIR=str(pandoc))
    env["UV_CACHE_DIR"] = subprocess.check_output(["uv", "cache", "dir"], text=True).strip()

    site = project / "_site"
    site.mkdir()
    (site / "index.html").write_text("Complete published index")
    (site / "retained.html").write_text("Complete published page")
    return project, env


def snapshot(site):
    return {p.relative_to(site): p.read_bytes() for p in site.rglob("*") if p.is_file()}


def lint(project, env, page):
    return subprocess.run(
        ["just", "--justfile", str(REPO / "justfile"), "--working-directory",
         str(project.parent.parent), "docs-lint", page],
        env=env, capture_output=True, text=True, timeout=180, check=False,
    )


def test_docs_lint_does_not_touch_site_or_require_other_pages(book):
    project, env = book
    site = project / "_site"
    before = snapshot(site)
    result = lint(project, env, "coble/index.md")
    assert result.returncode == 0, result.stdout + result.stderr
    assert snapshot(site) == before
    assert not list((project / ".tmp").glob("docs-lint.*"))


def test_docs_lint_failure_keeps_site_and_cleans_scratch(book):
    project, env = book
    site = project / "_site"
    before = snapshot(site)
    result = lint(project, env, "coble/missing.md")
    assert result.returncode != 0
    assert snapshot(site) == before
    assert not list((project / ".tmp").glob("docs-lint.*"))


def test_full_render_still_runs_publication_hooks(book):
    project, env = book
    (project / "._htmlbook_xref.json").write_text("{}")
    subprocess.run(
        ["just", "--justfile", str(REPO / "justfile"), "--working-directory",
         str(project.parent.parent), "docs-assets"],
        env=env, check=True, timeout=60,
    )
    result = subprocess.run(
        ["uvx", "--from", "quarto-cli", "quarto", "render", "--to", "html"],
        cwd=project, env=env, capture_output=True, text=True, timeout=180, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    site = project / "_site"
    assert (site / "category-theory/category-graph.dot").read_text() == "digraph {}"
    assert (site / "dependency-graph/dependency-graph.json").is_file()


def test_full_gate_checks_balanced_parens_in_url(book, monkeypatch, capsys):
    import runpy
    import sys
    import types
    import urllib.error
    import urllib.request

    project, _ = book
    (project / ".assets/references.bib").touch()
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
