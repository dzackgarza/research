"""Session hooks: keep the served SVG viewer in sync with the DOT."""

from __future__ import annotations

import pytest
from sage_category_tree_stubs.viz import rebuild_viewer


@pytest.fixture(scope="session", autouse=True)
def _rebuild_category_parent_graph_viewer() -> None:
    """Any pytest run regenerates category_parent_graph.svg from the DOT."""
    rebuild_viewer()
