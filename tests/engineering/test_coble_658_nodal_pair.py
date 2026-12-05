"""Check the arithmetic reflection witness and the precise geometric hypotheses of its interpretation."""

from __future__ import annotations

import contextlib
import io
import pathlib

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-nodal-pair-refutation-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-nodal-pair-refutation-probe-run.txt"


def test_the_record_is_as_quoted():
    text = (ROOT / "computations/reports/smwo_direct-period.md").read_text(encoding="utf-8")
    assert "nodal-pair transformations" in text
    assert "`G1` contains `W_node" in text
    assert "nodal-pair products, which act on `T_Co` as the reflection in a class `e` of square `-4`" in text


def test_the_block_identity_is_computed():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")
    out = buf.getvalue()
    assert "w_delta w_delta' acts on T_Co exactly as the reflection w_e in the (-4)-class e: True" in out
    assert "the reflection w_e is integral on T_Co: True" in out
    assert "w_e acts trivially on A_{T_Co}: False" in out
    assert "verdict: item 1e is FALSE." in out


def test_the_nodal_pair_monodromy_is_on_a_page():
    lattices = page_text(ROOT / "writing/coble/lattices-and-moduli/lattices")
    start = lattices.index("#rmk:gamma-co-nodal-pair-proposal")
    body = lattices[start:lattices.index("\n:::", start)]
    assert "If a two-node degeneration has commuting Picard--Lefschetz reflections" in body
    assert "square $-4$" in body
    assert "integral component-preserving reflection with nontrivial discriminant action" in body
    assert "Every integral negative-norm reflection" in body
    assert "@thm:gamma-co-is-the-stack-monodromy" in body


def test_the_argument_is_a_proposal_that_names_its_missing_inputs():
    lattices = page_text(ROOT / "writing/coble/lattices-and-moduli/lattices")
    start = lattices.index("#rmk:gamma-co-nodal-pair-proposal")
    body = lattices[start:lattices.index("\n:::", start)]
    assert "requires a family of Coble covers, the two smoothing parameters" in body
    assert "comparison of its integral transport with the product of reflections" in body
    assert "[@DK13, Proposition 3.2] alone supplies neither the family nor its local transport" in body
    assert "its monodromy is contained in the universal monodromy by functoriality" in body
    assert "specified loop" in body or "specified such loop" in body


def test_the_classical_model_cannot_host_the_witness():
    lattices = page_text(ROOT / "writing/coble/lattices-and-moduli/lattices")
    start = lattices.index("#rmk:gamma-co-nodal-pair-proposal")
    body = lattices[start:lattices.index("\n:::", start)]
    assert r"classes $e_0,\dots,e_{10}$ span the invariant lattice $M_X$" in body
    assert r"their reflections restrict to the identity on $T_\Co=M_X^\perp$" in body
    assert r"perpendicular to $M_X$ and lie in $T_\Co$" in body
    assert "they are not the persistent classes" in body


def test_the_gap_ledger_states_what_the_conditionality_reduces_to():
    """GAPS.md is where the book records what is missing; it must carry the criterion and the inputs."""
    gaps = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "What the conditionality reduces to" in gaps
    assert "a printed statement of the Picard--Lefschetz" in gaps
    assert "which Heegner divisors of" in gaps
    assert "prop:tco-no-hyperbolic-plane, @prop:ten-no-second-plane" in gaps
    assert "vanish on none" in gaps


def test_the_cusp_correspondence_from_f_co_descends_under_the_lifting():
    page = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    start = page.index("#prop:cusp-correspondence-descends")
    block = page[start:page.index("\n:::", start)]
    assert r"$G\le R_\Gamma$" in block
    assert r"G\backslash I(T_\Co)\longrightarrow\Gamma\backslash I(\ten)" in block
    assert "invariant-marked stack and the labelled presentation" in block
    assert "respective unmarked and degree-two Coble monodromy groups" in block
    assert "@cor:coble-lifting-under-conjecture" in page[start:start+2000]


def test_the_upstairs_theorem_and_its_consequences():
    lattices = page_text(ROOT / "writing/coble/lattices-and-moduli/lattices")
    start = lattices.index("#thm:gamma-co-is-full")
    theorem = lattices[start:lattices.index("\n:::", start)]
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in theorem
    assert r"H=R_{\gent}\cap\Orth^+(T_\Co)" in theorem
    assert "actual stack morphisms are not equivalences" in theorem
    start = lattices.index("#cor:gamma-co-inclusions")
    cor = lattices[start:lattices.index("\n:::", start)]
    assert r"\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)" in cor
    assert "@cor:coble-invariant-marking-monodromy" in cor
    assert "@thm:gamma-co-is-the-stack-monodromy" in cor


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
