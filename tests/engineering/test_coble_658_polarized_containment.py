"""Historical arithmetic control and its application to the actual stack images (research#658)."""

from __future__ import annotations

import pathlib
import sys

from book_pages import replay_coble_probe, run_standalone_checks

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_consequence_is_on_a_page():
    page = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
    proof = page.read_text(encoding="utf-8").split("#cor:coble-lifting-under-conjecture", 1)[1].split("#prop:cusp-correspondence-descends", 1)[0]
    assert r"\Gamma_{\Co,2}\leq\Gamma_\Co" in proof
    assert "Neither group lies in the discriminant kernel" in proof


def test_the_swap_facts_are_computed():
    probe = ROOT / "computations/reports/coble_658-polarized-containment-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-polarized-containment-probe-run.txt").read_text(encoding="utf-8")
    output = replay_coble_probe(probe)
    assert output == transcript
    assert "the swap s of e', f': isometry True, acts trivially on A_{T_Co} False" in transcript
    assert "preserves the E8(2) part, so rho(s) lies in P: True" in transcript
    assert "verdict: the lemma holds." in transcript


def _run_all() -> int:
    return run_standalone_checks(sys.modules[__name__])


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
