"""Check the resolution of the former family-map ambiguity and replay the historical report."""

from __future__ import annotations

import pathlib

from book_pages import page_text, replay_historical_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]
LATTICES = ROOT / "writing/coble/lattices-and-moduli/lattices"


def test_both_sentences_are_on_the_page():
    text = page_text(LATTICES)
    assert "induces this family and its local system" not in text
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in text
    assert r"R_{\Gamma_\En} = \widetilde\Orth^+(T_\Co)" in text


def test_the_tension_is_on_a_page():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "historical “induces” clause" in text
    assert "no period-compatible map to smooth Enriques moduli" in text
    assert "@thm:coble-boundary-integral-vhs" in text


def test_the_three_sentences_are_read_from_the_page():
    transcript = replay_historical_coble_probe("induces-tension", "1690178fa07094194b9e6c91a36aecf712d6a4f3")
    assert "def:gamma-co-groups(1) carries the 'induces' clause:        True" in transcript
    assert "rmk:gamma-co-status says neither inclusion is proved:      True" in transcript
    assert "verdict: REFUTED as stated." in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
