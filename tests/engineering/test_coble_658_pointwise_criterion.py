"""Pointwise invariant-lattice fixing forces trivial discriminant action.

The general restriction theorem for a primitive summand of a unimodular
lattice supplies the criterion. Its geometric application is the actual
invariant-marked Coble cover stack, not the unmarked or merely polarized stack.
"""

from __future__ import annotations

import pathlib
import sys

from book_pages import proof_text, replay_coble_probe, run_standalone_checks, statement_text

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_ingredients_are_on_the_pages():
    lifting = statement_text("cor:lifting-unimodular")
    assert "bar{\\varphi}_N\\circ\\gamma=\\gamma\\circ\\bar{\\varphi}_M" in lifting
    cusp = statement_text("lem:coble-discriminant-actions-conjugate")
    assert "\\bar\\varphi = \\gamma\\,\\bar\\psi\\,\\gamma^{-1}" in cusp


def test_the_pointwise_criterion_is_on_a_page():
    theorem = "thm:pointwise-stabilizer-is-discriminant-kernel"
    block = statement_text(theorem), proof_text(theorem)
    assert r"\Fix_{\Orth(\Lambda)}(S)\iso\widetilde\Orth(T)" in block[0]
    assert r"g(x)-x\in\Lambda\cap T_\QQ=T" in block[1]
    assert r"\rho_T\qty{\operatorname{res}_T(g)}=\id_{A_T}" in block[1]
    stacks = statement_text("thm:gamma-co-is-full")
    corollary = "cor:coble-invariant-marking-monodromy"
    marked = statement_text(corollary) + "\n" + proof_text(corollary)
    assert "acts identically on $M_0$" in marked
    assert "its discriminant action on $T_\\Co$ is trivial by the unimodular gluing criterion" in marked
    assert r"precisely $\widetilde\Orth^+(T_\Co)$" in marked
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in stacks


def test_the_substitution_is_printed():
    probe = ROOT / "computations/reports/coble_658-pointwise-criterion-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-pointwise-criterion-probe-run.txt").read_text(encoding="utf-8")
    output = replay_coble_probe(probe)
    assert output == transcript
    assert "cor:lifting-unimodular: bar-phi o gamma = gamma o bar-psi     True" in transcript
    assert "substituting bar-psi = 1 (S_Co fixed pointwise): bar-phi = gamma o gamma^{-1} = 1." in transcript
    assert "verdict: the lemma holds." in transcript


def _run_all() -> int:
    return run_standalone_checks(sys.modules[__name__])


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
