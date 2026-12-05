"""Historical bounded reflection search, not an exhaustive distance exclusion.

The original transcript is preserved. The first layer has 306 images, but the
script expands only 150 at the next depth, over a finite root family. It gives
no unrestricted exclusion at distance two. The stable cusp image is proved by
prop:cusp-map-onto-criterion independently of the search.
"""

from __future__ import annotations

import contextlib
import io
import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-two-step-transporter-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-two-step-transporter-probe-run.txt"


def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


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
    source = PROBE.read_text(encoding="utf-8")
    assert "WIDTH = 150" in source
    assert "frontier = dict(list(nxt.items())[:WIDTH])" in source
    assert "capped at 150" in TRANSCRIPT.read_text(encoding="utf-8")


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass")
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
