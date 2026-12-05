"""Pointwise invariant-lattice fixing forces trivial discriminant action.

The general restriction theorem for a primitive summand of a unimodular
lattice supplies the criterion. Its geometric application is the actual
invariant-marked Coble cover stack, not the unmarked or merely polarized stack.
"""

from __future__ import annotations

import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_ingredients_are_on_the_pages():
    lifting = (ROOT / "writing/lattice-theory/automorphism-lifting-through-a-gluing.md").read_text(
        encoding="utf-8")
    assert "bar{\\varphi}_N\\circ\\gamma=\\gamma\\circ\\bar{\\varphi}_M" in lifting
    cusp = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(
        encoding="utf-8")
    assert "\\bar\\varphi = \\gamma\\,\\bar\\psi\\,\\gamma^{-1}" in cusp


def test_the_pointwise_criterion_is_on_a_page():
    theorem = (ROOT / "writing/coble/lattices-and-moduli/local-systems-of-lattices-and-monodromy.md").read_text(encoding="utf-8")
    block = theorem.split("#thm:pointwise-stabilizer-is-discriminant-kernel", 1)[1].split("\n:::\n\n::: {.", 2)
    assert r"\Fix_{\Orth(\Lambda)}(S)\iso\widetilde\Orth(T)" in block[0]
    assert r"g(x)-x\in\Lambda\cap T_\QQ=T" in block[1]
    assert r"\rho_T\qty{\operatorname{res}_T(g)}=\id_{A_T}" in block[1]
    stacks = (ROOT / "writing/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.md").read_text(encoding="utf-8")
    marked = stacks.split("#cor:coble-invariant-marking-monodromy", 1)[1].split("#thm:coble-chamber-stack-presentations", 1)[0]
    assert "acts identically on $M_0$" in marked
    assert "its discriminant action on $T_\\Co$ is trivial by the unimodular gluing criterion" in marked
    assert r"precisely $\widetilde\Orth^+(T_\Co)$" in marked
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in stacks


def test_the_substitution_is_printed():
    probe = ROOT / "computations/reports/coble_658-pointwise-criterion-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-pointwise-criterion-probe-run.txt").read_text(
        encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "cor:lifting-unimodular: bar-phi o gamma = gamma o bar-psi     True" in transcript
    assert "substituting bar-psi = 1 (S_Co fixed pointwise): bar-phi = gamma o gamma^{-1} = 1." in transcript
    assert "verdict: the lemma holds." in transcript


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
