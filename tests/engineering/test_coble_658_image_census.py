"""Exact discriminant census and its application to research#658.

The historical bounded enumeration is reproduced without modification. The
current proof identifies every nonzero isotropic class with a primitive Coble
image, which is orthogonal to the fixed root, rather than relying on the
bounded search or assuming root transitivity.
"""

from __future__ import annotations

import contextlib
import io
import pathlib



ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-image-census-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-image-census-probe-run.txt"



def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_counts_are_the_lattices_counts():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "classes of A_{T_En}: 1024 (want 1024, the determinant 2^10)" in out
    assert "nonzero isotropic classes: 527" in out
    assert "(-2)-vectors enumerated (bounded box): 3870" in out


def test_the_census_is_total_and_the_bound_is_stated():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "with a representative orthogonal to one of them: 527 of 527" in out
    assert "The remaining 0 are not excluded" in out
    assert "tests orthogonality to a (-2)-vector inside a bounded box, and nothing beyond it" in out


def test_the_census_is_recorded_on_a_page():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    assert "#prop:cusp-map-surjective-on-classes" in text
    assert "computations/reports/coble_658-image-census-probe-run.txt" in text
    assert r"every one of the $527$ nonzero isotropic classes of $A_{\ten}$" in text
    assert r"representative $\eta(v)$ orthogonal to the fixed $(-2)$-root $k$" in text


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
