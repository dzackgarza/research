"""The two stable generator forms cannot generate either actual universal group.

The arithmetic swap is checked by the original probe. Its membership in both
actual positive groups follows from thm:gamma-co-is-the-stack-monodromy, not
from the historical probe's identification of an arithmetic group with monodromy.
"""

from __future__ import annotations

import pathlib
import sys

from book_pages import replay_coble_probe, run_standalone_checks

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_refutation_is_on_a_page():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    block = text.split("#lem:meridian-kernel", 1)[1].split("::: {.proof}", 1)[0]
    assert r"\Gamma\subseteq\ker\rho" in block
    assert "these two kinds alone cannot generate its monodromy" in block
    assert r"actual degree-two group $\Gamma_{\Co,2}$" in block
    assert "meridians of these two forms alone cannot generate that group either" in block
    assert "not a claim that every geometric cusp monodromy has either form" in block
    assert "@cor:coble-lifting-under-conjecture" in block


def test_the_refutation_is_computed():
    """The refutation's two halves: meridians in the kernel, the swap in Gamma_{Co,2} outside it."""
    probe = ROOT / "computations/reports/coble_658-meridians-do-not-generate-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-meridians-do-not-generate-probe-run.txt").read_text(encoding="utf-8")
    output = replay_coble_probe(probe)
    assert output == transcript
    assert "wall meridian s_d (d = h + a_1):      isometry True, acts trivially on A True" in transcript
    assert "cusp meridian tau_{e', 2h+a_1+a_3}:   isometry True, acts trivially on A True" in transcript
    assert "the swap s of e', f':                 isometry True, acts trivially on A False" in transcript
    assert "preserves the E8(2) part of A_{T_Co}: True   (so rho(s) lies in P)" in transcript
    assert "verdict: REFUTED." in transcript


def _run_all() -> int:
    return run_standalone_checks(sys.modules[__name__])


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
