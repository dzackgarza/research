"""Check the current marked/unmarked lifting distinction and replay the former conjectural argument."""

from __future__ import annotations

import pathlib

from book_pages import replay_historical_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_forward_half_is_on_a_page():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    assert "On the component of the invariant-marked Coble stack" in text
    assert r"proper subgroup $\widetilde\Orth^+(T_\Co)$ of $\Gamma_\Co$" in text
    assert "Neither group lies in the discriminant kernel" in text
    assert "@thm:gamma-co-is-the-stack-monodromy" in text


def test_the_definitions_are_read_from_the_page():
    transcript = replay_historical_coble_probe("forward-half", "15e68c985a1a06392d1e7a0cfbba6b8b9b355827")
    assert "the page defines the stable group as O^+(T_Co) cap ker(rho): True" in transcript
    assert "the page states conj:gamma-co-stable as Gamma_Co = O~+(T_Co):   True" in transcript
    assert "verdict: the lemma holds." in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
