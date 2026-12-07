"""The actual monodromy groups act nontrivially on the isotropic classes.

Retain the historical transcript as an arithmetic control, and check the current
proved result independently of the historical conjectural group identification.
"""

from __future__ import annotations

import pathlib

from book_pages import page_text


ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group"


def test_the_book_s_orbit_computation_is_as_quoted():
    text = page_text(PAGE)
    assert "[\\,1,\\ 2,\\ 120,\\ 135,\\ 270\\,]" in text
    assert "has order $\\abs{W(E_8)} = 696\\,729\\,600$" in text


def test_the_dichotomy_is_on_a_page():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    block = text.split("### Existing stable-cusp action and index statements", 1)[1].split("### Scope", 1)[0]
    assert "neither satisfies (1)--(4)" in block
    assert "@thm:gamma-co-is-the-stack-monodromy" in block
    assert "@lem:coble-full-finite-image-root-lifts" in block
    assert "four nonzero isotropic orbits of sizes $2,120,135,270$" in block
    assert r"$G_\Co=P$" in block
    assert "@thm:coble-integral-lifting-fibre(4)(b)" in block
    assert sum((2, 120, 135, 270)) == 527


def test_the_dichotomy_is_computed():
    probe = ROOT / "computations/reports/coble_658-dichotomy-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-dichotomy-probe-run.txt").read_text(
        encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "the page carries the orbit list [1, 2, 120, 135, 270]: True" in transcript
    assert "orbit lengths sum to |A_{T_Co}| - 1 = 527: True" in transcript
    assert "so G_Co and P have the same order" in transcript
    assert "verdict: the dichotomy holds." in transcript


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
