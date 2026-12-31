"""Historical bounded reflection search, not an exhaustive distance exclusion.

The original transcript is preserved. The first layer has 306 images, but the
script expands only 150 at the next depth, over a finite root family. It gives
no unrestricted exclusion at distance two. The stable cusp image is proved by
prop:cusp-map-onto-criterion independently of the search.
"""

from __future__ import annotations

import pathlib
import sys
import types

import pytest
from book_pages import replay_coble_probe, run_standalone_checks

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-two-step-transporter-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-two-step-transporter-probe-run.txt"


def test_the_first_reflection_layer_has_306_images():
    probe = types.ModuleType("two_step_transporter_probe")
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), probe.__dict__)
    k = [1, -1] + [0] * (probe.N - 2)
    w = [2, 0, 1] + [0] * (probe.N - 3)
    roots = probe.short_roots()
    images = {tuple(probe.mv(probe.reflection(list(root)), k)) for root in roots}
    assert len(roots) == 614
    assert len(images) == 306
    assert all(probe.dot(list(image), list(image)) == -2 for image in images)
    assert all(probe.dot(list(image), w) != 0 for image in images)


@pytest.mark.hard_computation(push_case="test_the_first_reflection_layer_has_306_images")
def test_the_transcript_is_the_script_output():
    output = replay_coble_probe(PROBE)
    assert output == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_layers_and_the_bound_are_recorded():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "(-2)-vectors enumerated: 614" in out
    assert "search: words in reflections of length <= 3, orbit capped at 150" in out
    assert "depth 1: orbit size 306" in out
    assert "depth 2: orbit size 45604" in out


def test_the_verdict_claims_nothing_beyond_the_bound():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "verdict: undecided -- no certificate within depth 3 and width 150." in out
    assert "A (-2)-orbit is infinite, so this bound proves nothing about what lies beyond it" in out


def test_the_bounded_search_and_its_limits_are_recorded():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    block = text.split("The earlier bounded reflection search", 1)[1].split("\n\n", 1)[0]
    assert "614 roots" in block
    assert "306 first-layer images only the first 150 are expanded at depth two" in block
    assert "no exclusion for all reflection words of length two" in block
    assert "stable orbit membership above is independent of this search" in block
    assert "#prop:cusp-map-onto-criterion" in text
    assert "capped at 150" in TRANSCRIPT.read_text(encoding="utf-8")


def _run_all() -> int:
    return run_standalone_checks(sys.modules[__name__])


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
