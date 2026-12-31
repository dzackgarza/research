"""Single-page post-render copies create their missing output directories."""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "writing/.assets/copy-resources.sh"


def test_post_render_creates_the_category_output_directory(tmp_path):
    graph_html = tmp_path / "category-theory/lean/category-graph.html"
    graph_html.parent.mkdir(parents=True)
    graph_html.write_text("<html>category graph</html>\n")
    graph_dot = graph_html.with_suffix(".dot")
    graph_dot.write_text("digraph categories {}\n")
    for tree in ("data", "coble/reference", "coble/papers"):
        (tmp_path / tree).mkdir(parents=True)
    output = tmp_path / "site"
    output.mkdir()
    subprocess.run(
        ["bash", str(SCRIPT)],
        cwd=tmp_path,
        env={**os.environ, "QUARTO_PROJECT_OUTPUT_DIR": str(output)},
        capture_output=True,
        text=True,
        check=True,
    )
    assert (
        output / "category-theory/category-graph.html"
    ).read_text() == graph_html.read_text()
    assert (
        output / "category-theory/category-graph.dot"
    ).read_text() == graph_dot.read_text()


def test_dependency_graph_hook_is_spawnable(tmp_path):
    env = os.environ.copy()
    env.pop("QUARTO_PROJECT_OUTPUT_DIR", None)
    completed = subprocess.run(
        [str(ROOT / "writing/.assets/dependency-graph.sh")],
        cwd=tmp_path,
        check=False,
        env=env,
        capture_output=True,
        text=True,
    )
    assert completed.returncode != 0
    assert "post-render step run outside Quarto" in completed.stderr
