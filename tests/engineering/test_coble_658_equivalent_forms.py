"""Equivalence of trivial discriminant, isotropic-class and stable-cusp actions.

Retain the historical transcript as an arithmetic control, and check the current
proved result independently of the historical conjectural group identification.
"""

from __future__ import annotations

import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_four_forms_are_on_a_page():
    page = ROOT / "writing/dissertation/GAPS.md"
    text = page.read_text(encoding="utf-8")
    block = text.split("### Existing stable-cusp action and index statements", 1)[1].split("### Scope", 1)[0]
    assert r"\rho(H)=\{\id\}" in block
    assert "527$ nonzero isotropic classes" in block
    assert "527$ $0$-cusps" in block
    assert r"[H:H\cap\widetilde\Orth^+(T_\Co)]=1" in block
    assert "@lem:coble-full-finite-image-root-lifts" in block
    assert "@thm:coble-zero-cusp-count(2)" in block
    assert "@thm:coble-integral-line-lifting(1)" in block
    source = (ROOT / "writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/integral-cusp-lifting.md").read_text(encoding="utf-8")
    lifting = source.split("#thm:coble-integral-line-lifting", 1)[1].split("\n:::", 1)[0]
    assert r"\rho(g)[v/2]=[gv/2]" in lifting
    assert r"single $\widetilde\Orth^+(T_\Co)$-orbit" in lifting
    assert r"\abs{\mathcal C}=527$ line orbits" in lifting
    assert "first isomorphism theorem" in block


def test_the_numbers_the_equivalences_rest_on():
    probe = ROOT / "computations/reports/coble_658-equivalent-forms-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-equivalent-forms-probe-run.txt").read_text(
        encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "A_{T_Co}: |A| = 2048, nonzero isotropic classes = 527" in transcript
    assert "= 46998591897600 / 67456 = 696729600" in transcript
    assert "(d) [Gamma_Co : Gamma_Co cap O~+(T_Co)] = |rho(Gamma_Co)| = 1  (a divisor of 696729600)" in transcript
    assert "verdict: the lemma holds" in transcript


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
