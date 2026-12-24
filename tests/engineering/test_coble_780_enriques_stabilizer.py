"""The Enriques stabilizer is an arithmetic group, not the monodromy by itself.

The first version of this file asked for a lemma identifying Gamma_Co with the image of
the stabilizer of the Heegner divisor delta-perp in the Enriques period domain.  That
lemma was withdrawn: the restricted stabilizer R_{Gamma_En} equals Otilde^+(T_Co)
(prop:gamma-co-images(1)), while the monodromy of the Coble stack is O^+(T_Co)
(thm:gamma-co-is-the-stack-monodromy), which is strictly larger.  This file requires the
two groups to be stated separately, and the realization argument that replaced the
lemma: paths in the complement of countably many proper analytic hyperplanes.
"""

from __future__ import annotations

import pathlib

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LA = ROOT / "writing/coble/lattices-and-moduli/lattices"

MC = ROOT / "writing/coble/lattices-and-moduli/moduli-construction"
LEMMA = "lem:d2-monodromy-is-enriques-stabilizer"


def _block(text: str, label: str) -> str:
    assert "#" + label in text, f"#{label} is not on the page"
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def test_the_stabilizer_and_the_monodromy_are_separate_statements():
    lattices = page_text(LA)
    assert LEMMA not in lattices
    images = _block(lattices, "prop:gamma-co-images")
    assert "R_{\\Gamma_\\En} = \\widetilde\\Orth^+(T_\\Co)" in images
    universal = _block(page_text(MC), "thm:gamma-co-is-the-stack-monodromy")
    assert "\\Gamma_\\Co=\\Orth^+(T_\\Co)" in universal
    assert "\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T_\\Co)" in universal
    chain = _block(lattices, "thm:gamma-co-sextic-group")
    assert "\\widetilde\\Orth^+(T_\\Co)\\subsetneq\\Gamma_{10A_1}\\subsetneq\\Orth^+(T_\\Co)" in chain


def test_the_realization_uses_the_complement_of_the_hyperplanes():
    text = page_text(MC)
    proof = text[text.index("#thm:gamma-co-is-the-stack-monodromy"):]
    proof = proof[proof.index("::: {.proof}"):]
    proof = proof[:proof.index("\n:::")]
    assert "countable union of proper complex analytic hyperplanes" in proof
    assert "dense and path connected" in proof
    assert "Since $g$ was arbitrary, the image contains $\\Orth^+(T)$" in proof


def test_the_coble_locus_is_cited_by_number():
    body = _block(page_text(MC), "lem:d2a-coble-moduli-quotient")
    assert "@DK13, Proposition 3.2" in body
    assert "@def:gamma-co-groups" in _block(page_text(LA), "prop:gamma-co-images")


def _run_all() -> int:
    items = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    bad = 0
    for n, f in items:
        try:
            f()
        except AssertionError as exc:
            bad += 1
            print(f"FAIL {n}: {exc}")
        else:
            print(f"ok   {n}")
    print(f"\n{len(items) - bad}/{len(items)} checks pass")
    return bad


if __name__ == "__main__":
    raise SystemExit(_run_all())
