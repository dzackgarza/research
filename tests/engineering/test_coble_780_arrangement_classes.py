"""Which projected roots cut the discriminant of the nodal-sextic family.

lem:d2-arrangement-classes writes a root r orthogonal to H and outside L as
r = (lambda + gamma)/2, with lambda = sum n_i l_i in L and gamma in Q = T_Co, so
gamma^2 = -8 + 2 sum n_i^2.  A gamma cuts the type IV domain exactly when gamma^2 < 0,
so only the norms -8, -6, -4 and -2 give hyperplanes there.

An earlier version excluded gamma^2 >= 0 with the Hodge index theorem for an ample H.
H is nef and not ample (H.l_i = 0 for the ten (-2)-curves l_i), so that argument is not
available.  The signature argument that replaced it uses no positivity of H, and this
file requires it.
"""

from __future__ import annotations

import pathlib

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LA = ROOT / "writing/coble/lattices-and-moduli/lattices"

LEMMA = "lem:d2-arrangement-classes"


def _block(text: str, label: str) -> str:
    assert "#" + label in text, f"#{label} is not on the page"
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def test_the_classes_are_classified():
    body = _block(page_text(LA), LEMMA)
    assert "\\gamma^2=-8+2\\sum_{i=1}^{10} n_i^2" in body
    assert "\\lambda=\\sum_i n_i\\ell_i" in body
    assert "only the projected norms $-8,-6,-4,-2$ can give hyperplanes" in body


def test_the_four_norms_are_the_negative_ones():
    norms = {-8 + 2 * n for n in range(20)}
    assert sorted(n for n in norms if n < 0) == [-8, -6, -4, -2]


def test_the_ample_hypothesis_is_not_misused():
    """The classes with gamma^2 >= 0 are excluded by the signature (2,n) of the period
    space, and not by the Hodge index theorem for H, which is nef and not ample."""
    text = page_text(LA)
    body = _block(text, LEMMA)
    assert "A nonempty intersection with the type IV domain requires $\\gamma^2<0$" in body
    assert "ample" not in body
    proof = _proof(text, LEMMA)
    assert "can be perpendicular to a positive-definite two-plane if and only if its square is negative" in proof
    assert "An isotropic projected vector therefore has no perpendicular period in the domain" in proof
    assert "Hodge index" not in proof and "ample" not in proof


def _proof(text: str, label: str) -> str:
    rest = text[text.index("#" + label):]
    rest = rest[rest.index("::: {.proof}"):]
    return rest[:rest.index("\n:::")]


def test_the_generated_subgroup_stays_in_the_stable_group():
    """The short-root reflections lie in the stable positive group; the arrangement has
    further mirrors, so the short roots alone do not describe it."""
    text = page_text(LA)
    assert "strictly larger than, the short-root arrangement of $Q$" in _block(text, LEMMA)
    roots = _block(text, "lem:d2-vanishing-reflections")
    assert "The short-root reflection $s_\\delta$ belongs to the stable positive group" in roots
    assert "The full short-root group $W(Q)$ is contained in the integral monodromy" in roots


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
