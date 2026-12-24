"""The labelled family's monodromy lies in the discriminant kernel (research#780, item 16).

The forward half was first asked for as a consequence of [@Dol96, Prop. 3.3 and Cor. 3.2].
The page proves it directly: the eleven classes of lem:d2-local-system(2) are flat
sections that span the primitive invariant lattice, and unimodular gluing carries the
trivial action on its discriminant to T_Co.  Because -id acts trivially on the period
domain, the period map determines the monodromy only modulo {+-id}; the page therefore
states equality for the projective images and an index of one or two for the integral
ones.
"""

from __future__ import annotations

import pathlib

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LA = ROOT / "writing/coble/lattices-and-moduli/lattices"

LEMMA = "lem:d2-monodromy-in-discriminant-kernel"


def _block(text: str, label: str) -> str:
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def test_the_lemma_proves_the_containment_by_gluing():
    text = page_text(LA)
    assert "#" + LEMMA in text, "the forward inclusion is not on the page"
    body = _block(text, LEMMA)
    assert "the monodromy is contained in $K^+=\\widetilde\\Orth^+(T_\\Co)$" in body
    proof = _proof(text, LEMMA)
    assert "The eleven classes in @lem:d2-local-system(2) are global flat sections" in proof
    assert "span the primitive invariant lattice" in proof
    assert "agree through their anti-isometry, so the action on $A_{T_\\Co}$ is trivial" in proof


def _proof(text: str, label: str) -> str:
    rest = text[text.index("#" + label):]
    rest = rest[rest.index("::: {.proof}"):]
    return rest[:rest.index("\n:::")]


def test_the_lemma_states_equality_only_modulo_the_sign():
    text = page_text(LA)
    assert "Its projective image is $K^+/\\{\\pm\\id\\}$" in _block(text, LEMMA)
    theorem = _block(text, "thm:gamma-co-is-stable")
    assert "either one or two, with equality of the groups if and only if $-\\id\\in\\Gamma_\\Co(B)$" in theorem
    assert "it is not determined by the period map" in theorem


def test_the_forward_inclusion_and_the_lemma_agree():
    text = page_text(LA)
    theorem = _block(text, "thm:gamma-co-is-stable")
    assert "1. $\\Gamma_\\Co(B)\\leq K^+$" in theorem
    proof = _proof(text, "thm:gamma-co-is-stable")
    assert "follow from the actual labelled lattice classes and unimodular gluing" in proof
    assert "@thm:gamma-co-is-stable" in _proof(text, LEMMA)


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
