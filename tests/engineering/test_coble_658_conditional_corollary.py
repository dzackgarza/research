"""Check the current lifting theorem and replay the historical conditional corollary."""

from __future__ import annotations

import pathlib

from book_pages import proof_text, replay_historical_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_conditional_corollary_is_on_a_page():
    """The page carries cor:coble-lifting-under-conjecture, with its current scope."""
    page = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
    text = page.read_text(encoding="utf-8")
    assert "#cor:coble-lifting-under-conjecture" in text
    start = text.index("#cor:coble-lifting-under-conjecture")
    block = text[start : text.index("\n:::", start)] + "\n" + proof_text(text, "cor:coble-lifting-under-conjecture")
    assert "entire anti-invariant monodromy lifts" in block
    assert "the subgroup admitting this lift is the proper subgroup" in block
    assert "@cor:coble-invariant-marking-monodromy" in block
    assert "@prop:gamma-co-strong-lifting" in block


def test_the_chain_is_read_from_the_pages():
    transcript = replay_historical_coble_probe("conditional-corollary", "8c308e59ebad8958c329f865c608dc2c193afc77")
    assert "the page states conj:gamma-co-stable (Gamma_Co = O~+(T_Co)):      True" in transcript
    assert "prop:gamma-co-strong-lifting says (1) and (2) are equivalent:     True" in transcript
    assert "verdict: the corollary holds." in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
