"""Check the arithmetic convention and replay the historical source-reading report."""

from __future__ import annotations

import pathlib

from book_pages import replay_historical_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_enriques_monodromy_gap_is_on_a_page():
    page = ROOT / "writing/coble/lattices-and-moduli/lattices/period-domain-embeddings.md"
    text = page.read_text(encoding="utf-8")
    assert r"\Gamma_\En=\widetilde\Orth^+(T_\En)" in text
    assert r"\Gamma^K_\En=\Orth(T_\En)" in text
    assert "The first notation is the book's stable-group convention" in text
    assert r"The second is the group denoted $\Gamma_\En$ in [@AEGS25, Definition 2.6, printed p. 587]" in text
    assert "induces this family and its local system" not in text


def test_the_gap_is_verified_by_the_probe():
    transcript = replay_historical_coble_probe("enriques-monodromy-gap", "b2d931bde1323c8eed4d2153f87e11520d0a9e57")
    assert "carries a citation: False" in transcript
    assert "the stable group: True" in transcript
    assert "verdict: REFUTED." in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
