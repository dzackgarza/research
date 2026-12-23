"""Check the boundary normalization, not a smooth-family restriction, and replay the historical report."""

from __future__ import annotations

import pathlib

from book_pages import page_text, replay_historical_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_two_ingredients_are_on_the_pages():
    lattices = page_text(ROOT / "writing/coble/lattices-and-moduli/lattices")
    assert r"Its image is the Heegner divisor $(\mch_{-2}\cap D_{T_\En}^+)/\Gamma^+$" in lattices
    assert "Hence $F_\\Co^\\Gamma$ is the normalization of that divisor" in lattices
    comparison = (ROOT / "writing/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.md").read_text(encoding="utf-8")
    assert "not a restriction of the universal smooth Enriques family" in comparison
    assert "@thm:coble-boundary-integral-vhs" in comparison


def test_the_resolution_is_on_a_page():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "no period-compatible map to smooth Enriques moduli" in text
    assert "Heegner divisor" in text
    assert "@thm:normalization" in text
    assert "@thm:coble-boundary-integral-vhs" in text


def test_the_argument_is_read_from_the_pages():
    transcript = replay_historical_coble_probe("strong-reading-false", "12e18409f11386b5bb61290190de9c30f89e8d6e")
    assert "thm:normalization: the image of f^Gamma is the Heegner divisor H_{-2}/Gamma: True" in transcript
    assert "the Enriques moduli is the COMPLEMENT of that divisor" in transcript
    assert "verdict: REFUTED." in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
