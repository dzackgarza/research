"""Item 1f's transitivity shortcut is not available: T_En is 2-elementary, not unimodular.

A draft route to item 1f was to prove Gamma_En transitive on the primitive isotropic vectors of
T_En and then read surjectivity of Phi off it.  That route transplants the proof of
lem:I29-plus-line-transitivity, which splits the lattice at a primitive isotropic vector by
cor:hyperbolic-splitting -- a corollary that requires the lattice to be unimodular.

T_En is not unimodular: it is U + U(2) + E8(2), rank 12, signature (2,10), determinant 2^10,
2-elementary with A_{T_En} = (Z/2)^10 [@AEGS25, Def. 2.3, printed p. 586].  The unimodular lattice
of the same shape is the Enriques lattice U + E8(-1), rank 10, signature (1,9) -- a different
object.  This module holds that computation, which refutes the shortcut, and checks the probe's
transcript against a fresh run.

Run standalone (``python3 tests/engineering/test_coble_658_ten_transitivity.py``) or under pytest.
"""

from __future__ import annotations

import contextlib
import io
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-ten-transitivity-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-ten-transitivity-probe-run.txt"


def test_the_invariants_are_computed_as_stated():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    out = buf.getvalue()
    assert out == TRANSCRIPT.read_text(encoding="utf-8")
    assert "T_En = U+U(2)+E8(2) rank 12   even True   det +1024   signature (2,10)" in out
    assert "U + E8(-1) (Enriques) rank 10   even True   det -1   signature (1,9)" in out
    assert "verdict: the transitivity shortcut for item 1f is REFUTED." in out


def test_the_shortcut_needs_unimodularity():
    """Both splitting results the transitivity proofs use require unimodularity of the lattice."""
    page = (ROOT / "writing/lattice-theory/unimodular-splittings-and-isotropic-orbits.md").read_text(encoding="utf-8")
    cor = page[page.index("#cor:hyperbolic-splitting"):]
    cor = cor[:cor.index("\n:::")]
    assert "unimodular" in cor
    odd = page[page.index("#lem:odd-unimodular-isotropic-splitting"):]
    odd = odd[:odd.index("\n:::")]
    assert "odd unimodular" in odd
    tail = page[page.index("#lem:I29-plus-line-transitivity"):]
    assert "odd-unimodular-isotropic-splitting" in tail[:tail.index("#thm:plane-transitivity-tco")]


def test_the_page_states_one_f_at_the_strength_of_its_proof():
    """The class bijection has the precise stable source and discriminant target."""
    page = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(
        encoding="utf-8")
    start = page.index("#prop:cusp-map-surjective-on-classes")
    block = page[start:page.index("\n:::", page.index("\n", start))]
    assert "The divisibility-$2$ classes are exactly the classes of the image" in block
    assert "exactly the $527$ nonzero isotropic classes" in block
    assert r"$v\mapsto[\eta(v)/2]$ is a bijection" in block
    assert r"$\widetilde\Orth^+(T_\Co)$-orbits" in block


def test_one_f_is_reduced_to_an_orbit_count_per_class():
    """The class-level bijection and the Enriques fibre theorem give the orbit-level bijection."""
    page = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(
        encoding="utf-8")
    start = page.index("#prop:cusp-map-onto-criterion")
    block = page[start:page.index("\n:::", page.index("\n", start))]
    assert r"bijection onto the divisibility-$2$ cusps of $\bD(\ten)/\Gamma_\En$" in block
    assert "full Enriques quotient has a single image point" in block
    proof = page[page.index("#prop:cusp-map-onto-criterion"):]
    proof = proof[:proof.index("#prop:cusp-map-surjective-on-classes")]
    assert "@thm:sterk-line-fibres" in proof
    assert "@thm:enriques-spinor-orbit-agreement" in proof
    assert "@prop:cusp-map-surjective-on-classes" in proof


def test_the_eichler_criterion_is_unavailable_for_t_en():
    """The Gram matrix has mod-two rank two, not the rank at least four of a U-perp-U summand."""
    page = (ROOT / "writing/coble/lattices-and-moduli/discriminant-orbits-of-the-coble-lattice.md").read_text(
        encoding="utf-8")
    start = page.index("#prop:ten-no-second-plane")
    block = page[start:page.index("\n:::", page.index("\n", start))]
    assert "no orthogonal splitting" in block
    assert "@thm:eichler-criterion does not apply" in block
    proof = page[start:]
    proof = proof[:proof.index("## The two $0$-cusp lattices")]
    assert "U^{\\perp\\ten} = B_0(2)" in proof
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    rows_mod_two = {tuple(x % 2 for x in row) for row in ns["TEN"]}
    rows_mod_two.discard((0,) * len(ns["TEN"]))
    assert len(rows_mod_two) == 2


def test_the_register_states_the_resolved_orbit_bijection():
    row = [line for line in (ROOT / "writing/open-questions.md").read_text(encoding="utf-8").splitlines()
           if "research#658" in line]
    assert len(row) == 1
    assert "bijection onto the divisibility-two Enriques cusps" in row[0]
    assert "$527$" in row[0]
    assert "@prop:cusp-map-onto-criterion" in row[0]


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
    raise SystemExit(1 if _run_all() else 0)
