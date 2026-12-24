"""The square-(-2) vectors, the discriminant arrangement, and the sign of local monodromy.

The first version of lem:d2-vanishing-reflections said the square-(-2) vectors of T_Co
are the +-h + v with v^2 = -4, and concluded Gamma_Co = W(T_Co).  Both were wrong: with
x = ah + v one has x^2 = 2a^2 + v^2 and v^2 in 4Z, so x^2 = -2 forces only that a be odd,
and a = 3 with v^2 = -20 also gives -2 (3h + e - 5f).  And the arrangement has mirrors
that are not short-root mirrors, so no equality with W(T_Co) follows.

The second version found the additional mirrors from an isotropic class e.  Its
hyperplane e-perp has no period on it, because a vector orthogonal to a positive definite
two-plane in signature (2,n) has negative square.  The additional mirror now on the page
has square -4: r = (l_1 + l_2 + gamma)/2.

These checks pin the corrected statements and guard that the withdrawn ones do not return.
"""

from __future__ import annotations

import pathlib

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LA = ROOT / "writing/coble/lattices-and-moduli/lattices"

LEMMA = "lem:d2-vanishing-reflections"


def _block(text: str, label: str) -> str:
    assert "#" + label in text, f"#{label} is not on the page"
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def test_the_square_minus_two_vectors_are_described_correctly():
    body = _block(page_text(LA), LEMMA)
    assert "odd" in body
    assert "a^2+1" in body
    assert "E_{10}(2)" in body
    assert "of square $-4$" not in body


def test_the_arrangement_is_computed_not_asserted():
    text = page_text(LA)
    body = _block(text, LEMMA)
    assert "defines a mirror in $\\mathcal H_{10A_1}$, and the additional mirrors are as in @lem:d2-arrangement-classes" in body
    assert "The full short-root group $W(Q)$ is contained in the integral monodromy of the equation-marked cover family" in body
    assert "arXiv:2505.16727, Theorem 3.4" in _block(text, "lem:d2-arrangement-classes")


def test_the_withdrawn_equality_cannot_return():
    text = page_text(LA)
    assert "\\Gamma_\\Co=W(T_\\Co)" not in text, "the withdrawn equality is back"
    body = _block(text, LEMMA)
    assert "is contained in the integral monodromy" in body
    assert "its projective action is realized by a loop of the labelled presentation" in body


def test_the_meridian_step_is_not_overstated():
    """Picard--Lefschetz is used only for a family that extends across the node as a
    transverse smoothing, and the general case is projective."""
    text = page_text(LA)
    proof = _proof(text, LEMMA)
    assert "Its projective image is realized by @thm:gamma-co-is-stable" in proof
    assert "For a double-cover family extending across the origin as a transverse smoothing of a single ordinary double point" in proof
    assert "@Huy16, Chapter 7, §5.4, proof of Proposition 5.5" in proof


def _proof(text: str, label: str) -> str:
    rest = text[text.index("#" + label):]
    rest = rest[rest.index("::: {.proof}"):]
    return rest[:rest.index("\n:::")]


def test_the_arrangement_is_strictly_larger_with_an_explicit_root():
    """r = (l_1 + l_2 + gamma)/2 with gamma primitive of square -4 has square -2, and its
    mirror is not a short-root mirror.  The isotropic class used before gives no mirror."""
    assert (-2 - 2 - 4) / 4 == -2
    text = page_text(LA)
    body = _block(text, "lem:d2-arrangement-classes")
    assert "contains, but is strictly larger than, the short-root arrangement of $Q$" in body
    proof = _proof(text, "lem:d2-arrangement-classes")
    assert "take $\\lambda=\\ell_1+\\ell_2$, of square $-4$" in proof
    assert "An isotropic projected vector therefore has no perpendicular period in the domain" in proof
    assert "Its mirror meets the domain and is not a short-root mirror" in proof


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
