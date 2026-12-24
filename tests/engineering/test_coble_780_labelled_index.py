"""The labelled and unlabelled sextic bases: the cover index 10! and what it gives.

For the family of def:coble-family-unpolarized, with B the labelled base and Bbar the
unlabelled one, B -> Bbar is a principal S_10-bundle and the monodromy of a deck
transformation is the permutation of the ten classes, so [Gamma_Co(Bbar) : Gamma_Co(B)]
= 10!  (lem:gamma-co-labelled-index).

The index does not give Gamma_Co(B) = Otilde^+(T_Co).  The page proves equality of the
projective images and an integral index of one or two, decided by whether -id lies in
Gamma_Co(B) (thm:gamma-co-is-stable), and equality on the equation-marked family, where
the sign is a loop (prop:sign-is-a-loop-of-the-labelled-base).
"""

from __future__ import annotations

import pathlib
import re

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LATTICES = ROOT / "writing/coble/lattices-and-moduli/lattices"


def test_ten_factorial():
    assert 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1 == 3628800


def _block(text: str, label: str) -> str:
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def _proof_after(text: str, label: str) -> str:
    end = text.index("\n:::", text.index("#" + label)) + 4
    rest = text[end:]
    start = rest.index("::: {.proof}")
    return rest[start:rest.index("\n:::", start)]


def test_the_cover_index_is_a_lemma():
    text = page_text(LATTICES)
    assert "#lem:gamma-co-labelled-index" in text
    body = _block(text, "lem:gamma-co-labelled-index")
    assert "\\Gamma_\\Co(\\bar B)" in body and "\\Gamma_\\Co(B)" in body
    assert "10!" in body
    proof = _proof_after(text, "lem:gamma-co-labelled-index")
    assert "@lem:d2-labelling-cover" in proof
    assert "@lem:d2-local-system(4)" in proof
    assert "YZZ25, Lemma 6.7" in proof


def test_the_labeled_identification_is_projective_with_index_at_most_two():
    """The integral equality was claimed twice and withdrawn twice.  The theorem states the
    inclusion, the projective equality and the exact integral ambiguity."""
    text = page_text(LATTICES)
    body = _block(text, "thm:gamma-co-is-stable")
    assert "$\\Gamma_\\Co(B)\\leq K^+$ and $\\Gamma_\\Co(\\bar B)\\leq\\Gamma_{10A_1}$" in body
    assert "projective images are exactly $K^+/Z$ and $\\Gamma_{10A_1}/Z$" in body
    assert "the index of $\\Gamma_\\Co(B)$ in $K^+$ is either one or two" in body
    assert "if and only if $-\\id\\in\\Gamma_\\Co(B)$" in body
    proof = _proof_after(text, "thm:gamma-co-is-stable")
    assert "means $LZ=G$, so $[G:L]=[Z:L\\cap Z]$, either one or two" in proof


def test_the_withdrawn_enriques_route_cannot_return():
    """Guard: the Enriques-stabilizer lemma was withdrawn; it must not reappear.  The
    central sign is settled by the scalar loop of the equation-marked family instead."""
    text = page_text(LATTICES)
    assert "lem:d2-monodromy-is-enriques-stabilizer" not in text
    routes = _block(text, "rmk:d2-routes-for-the-equality")
    assert "@prop:sign-is-a-loop-of-the-labelled-base" in routes
    assert "its projection to the effective base is constant" in routes
    sign = _block(text, "prop:sign-is-a-loop-of-the-labelled-base")
    assert "is $\\widetilde\\Orth^+(Q)$, including $-\\id$" in sign


def test_the_refuted_orbifold_identification_cannot_come_back():
    """Guard: the page once called the PGamma_T orbifold 'the same' as the Gamma_T one.

    YZZ25 Section 6.1 states they are different, and -id acts on the fibre, so the
    Q-local system does not descend.  This guard bites on an injected bad line, which
    is checked here rather than asserted.
    """
    text = page_text(LATTICES)
    for bad in ("is the same orbifold as",
                "which is the same orbifold"):
        assert bad not in text, bad
    injected = text + "\nThis is the same orbifold as the other one.\n"
    assert any(b in injected for b in ("is the same orbifold as",)), "guard does not bite"


def test_the_sextic_theorem_uses_the_cover_index_not_the_labelled_theorem():
    text = page_text(LATTICES)
    body = _block(text, "thm:gamma-co-sextic-group")
    relative = "$[\\Gamma_\\Co(\\bar B):\\Gamma_\\Co(B)]=10!$ by "
    assert relative + "@lem:gamma-co-labelled-index" in body
    assert "Both projective images are the entire corresponding projective groups, by @thm:gamma-co-is-stable" in body


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass")
    return failures


if __name__ == "__main__":
    raise SystemExit(_run_all())
