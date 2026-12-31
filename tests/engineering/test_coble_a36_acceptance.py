"""Acceptance gate for research#679 (A36), the semifan of a recognizable divisor.

The item, as the issue states it: "Describe the semifan $\\semifan{F}_R$ for a recognizable
divisor $R$ ... and it is open even for the rational-curve divisor $R_\\rcop$", accepted "when
the question is settled in `writing/` with a proof, a disproof, or a computation record, and
every page that cites the open form is updated."

What is settled, and lives on
writing/coble/compactifications/toroidal-and-semitoroidal.md and
writing/coble/compactifications/recognizable-divisors.md:

    thm:semifan-stratum            maximal cones as maximal convex constancy regions
    thm:semifan-recognizable-divisor  the closed form, under (W) and an equivariant wall rule
    prop:semifan-coarsening-extension (W) <=> extension of the classifying map
    prop:semifan-coarsening-fails  (W) fails for ABE22's elliptic divisor
    rmk:recognizable-gap           that divisor is recognizable, by a rescaling at d = 24m - 1
    thm:cone-inventory-printed     the cones at the F_2 cusp, from AET23 p. 22
    rmk:missing-stable-limit       the stable-limit computation the remaining cases need
    lem:rcop-refinement-criterion  proved: (W) fails for R_rcop at the F_2 cusp

What is not settled is the full rational-curve semifan: at the F_2 cusp off the unigonal
hyperplane, and at the $0$-cusps of $F_{2d}$ for $d\\ge2$ (qst:recognizable-semifan).

Run it with

    python3 -m pytest tests/engineering/test_coble_a36_acceptance.py -q -o addopts="" \\
        --confcutdir=tests/engineering

The two overrides drop the project's addopts (pytest-timeout, pytest-reportlog) and keep
tests/conftest.py, which imports dzack_research, out of a test that needs neither.
"""

import pathlib
import re
import subprocess
import sys

import pytest

from book_pages import proof_text

REPO = pathlib.Path(__file__).resolve().parents[2]
PAGE = REPO / "writing/coble/compactifications/toroidal-and-semitoroidal.md"
DIVISORS = REPO / "writing/coble/compactifications/recognizable-divisors.md"
REGISTER = REPO / "writing/open-questions.md"
DISSERTATION = REPO / "writing/dissertation/sections/2-part-moduli/4-chapter-cpt/300-semitoroidal.md"
REPORTS = REPO / "computations/reports"


def page_text():
    return PAGE.read_text(encoding="utf-8") + "\n" + DIVISORS.read_text(encoding="utf-8")


def writing_texts():
    """The authored pages, once each: `.book/` holds symlinks to them, not second copies."""
    return {
        path: path.read_text(encoding="utf-8", errors="replace")
        for path in (REPO / "writing").rglob("*.md")
        if ".book" not in path.parts and not path.is_symlink()
    }


def test_the_old_open_form_is_gone_from_the_whole_book():
    """Acceptance item 2: no page still carries the form the issue quotes."""
    stale = ("widely open", "coarsest subdivision", "characterized only")
    offenders = [
        "%s: %s" % (path.relative_to(REPO), phrase)
        for path, text in writing_texts().items()
        for phrase in stale
        if phrase in text
    ]
    assert offenders == []


def test_the_question_is_cited_only_by_the_page_and_the_register():
    citing = sorted(
        str(path.relative_to(REPO))
        for path, text in writing_texts().items()
        if "@qst:recognizable-semifan" in text
    )
    assert citing == [
        "writing/coble/compactifications/recognizable-divisors.md",
        "writing/open-questions.md",
    ]


def test_the_general_theorem_is_on_the_page():
    text = page_text()
    for label in ("#thm:semifan-stratum", "#thm:semifan-recognizable-divisor",
                  "#prop:semifan-coarsening-extension", "#prop:semifan-coarsening-fails",
                  "#thm:cone-inventory-printed", "#rmk:missing-stable-limit"):
        assert label in text, label


def labelled_block(label):
    """The labelled block and any proof linked to it on these pages."""
    text = page_text()
    assert text.count("#" + label) == 1, label
    start = text.index("#" + label)
    block = text[start:text.index("\n:::", start)]
    return block + "\n" + proof_text(text, label, required=False)


def register_row():
    rows = [
        line
        for line in REGISTER.read_text(encoding="utf-8").splitlines()
        if "qst:recognizable-semifan" in line
    ]
    assert len(rows) == 1
    return rows[0]


def test_the_withdrawn_counterexample_is_not_back():
    """The withdrawn theorem stays withdrawn; the gap is closed by named sources, not by it.

    The referee's finding stands: proportionality of divisor classes does not identify the two
    compactifications.  What replaces the withdrawn argument is an equality of divisors at
    d = 24m - 1, and, for the degree-two coefficient, AE23's comparison of the stratum
    functions.
    """
    text = page_text()
    assert "#thm:recognizable-fails-W" not in text
    gap = labelled_block("rmk:recognizable-gap")
    assert "numerical proportionality alone is not a proof that two pair compactifications coincide" in gap
    assert "Set $d=24m-1$" in gap
    assert "=n_d\\left(s+\\frac{d+1}{24}\\sum_i f_i\\right)=n_dD_m" in gap
    assert "This divisor is recognizable" in gap
    assert "at the degree-two unigonal locus the coefficient is $1/12$, not an arbitrary integer $m$" in gap
    assert "[@AE23, Theorem 10.16 and its proof, pp. 37--38], which compares the stratum functions" in gap
    row = register_row()
    assert "Recognizability alone does not imply the extra coarsening property (W)" in row
    assert "@lem:rcop-refinement-criterion is the $F_2$ counterexample" in row
    dissertation = DISSERTATION.read_text(encoding="utf-8")
    assert "the recognizable divisor $R_{\\mathrm{rc}}$ on $F_2$ fails the coarsening property" in dissertation
    assert "@lem:rcop-refinement-criterion" in dissertation


def test_the_proportionality_probe_reproduces_its_record():
    """Re-run the exact (s, f) lattice probe and independently check its decision."""
    script = REPORTS / "coble_679-proportionality.py"
    record = REPORTS / "coble_679-proportionality-run.txt"
    assert script.exists() and record.exists()
    produced = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout
    assert produced == record.read_text(encoding="utf-8"), "the transcript no longer matches the script"
    page = labelled_block("prop:semifan-coarsening-fails")
    assert "$n_1=324$, it is $324s+648f$" in page and "not proportional" in page, "the page no longer carries the probe's numbers"
    assert "a multiple of $R$ exactly when $m=(d+1)/24$" in page
    assert "coble_679-proportionality-run.txt" in page
    # (s + 2 f) against s + 24 m f: the determinant 24 m - 2 vanishes only at m = 1/12.
    assert all(24 * m - 2 != 0 for m in range(1, 100))
    assert "(324) s + (648) f   degree against L: 648" in produced
    assert "which is the polarization L" in produced
    assert "the degrees agree at m = 27" in produced
    assert "there the classes are proportional: False" in produced
    assert "that is m = (d+1)/24 = 1/12" in produced


def test_the_locus_probe_reproduces_its_record():
    """The second probe: in which family ABE22's divisor exists, and that it is polarizing there.

    The probe adjoins a (-2)-class to U; the family of elliptic K3 surfaces with section needs
    only the rank-two lattice U spanned by s and f, which is what the page states.  Either way
    the rank exceeds one, so the divisor lives on a proper locus of F_2.
    """
    script = REPORTS / "coble_679-locus-probe.py"
    record = REPORTS / "coble_679-locus-probe-run.txt"
    assert script.exists() and record.exists()
    produced = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout
    assert produced == record.read_text(encoding="utf-8"), "the transcript no longer matches the script"
    assert "proper locus F in F_2: rank 3 > 1" in produced
    assert "D.s = 22 > 0" in produced
    gap = labelled_block("rmk:recognizable-gap")
    assert "Let $F_U$ be the moduli of elliptic K3 surfaces with section" in gap
    assert "span $U$ of rank two; no extra rank-one summand is required" in gap
    assert "it is ample after the usual ADE contraction" in gap


def test_the_fan_on_the_unigonal_hyperplane_is_the_same_for_every_d():
    """The semifan on the unigonal hyperplane, from lem:unigonal-restriction.

    The hyperplane is t^perp = U + E8(-1)^2 at every d, and AE23 Thm. 10.16 identifies
    the restricted fan with ABE22's, which cuts the chamber by four hyperplanes into nine
    cones.  So the restriction does not depend on d.
    """
    page = page_text()
    assert "#lem:unigonal-hyperplane-fan" in page
    assert "does not depend on $d$" in page
    assert "nine cones" in page


def test_what_the_unigonal_restriction_gives():
    """At the p_* = 1 cusp, AE23 Thm. 10.16 (printed p. 38) gives four things.

    The restriction to t^perp is a fan, t^perp cap C^+ is a union of cones of F_rc, that
    fan is ABE22's (Section 4C, printed p. 14), and each of its maximal cones is itself a
    cone of F_rc and not a slice.  This is the theorem the F_2 case uses and the
    k = 1 cusps with p_* > 1 lack.
    """
    page = labelled_block("lem:unigonal-restriction")
    assert "to $t^\\perp$ is a **fan**" in page
    assert "$t^\\perp\\cap C^+$ is a union of cones" in page
    assert "that fan is the fan of [@ABE22, §4C, printed p. 14]" in page
    assert "not only a slice of a $19$-dimensional one" in page
    assert "Thm. 10.16, printed p. 38" in page


def test_the_f2_argument_does_not_transfer_to_the_k_one_cusps():
    """The next cusp: same boundary lattice, but no unigonal restriction there.

    At the k = 1 cusps of F_{2N^2}, N >= 2, the boundary lattice is the F_2 one and its
    Coxeter fan is the printed 24-root fan; but the unigonal locus meets only the
    p_* = 1 cusp (lem:unigonal-locus-cusp-support), so AE23 Thm. 10.16 gives nothing
    there and the nine-cone argument of lem:f2-cusp-is-the-refinement-case does not
    transfer.  That is the statement, not a computation.
    """
    page = labelled_block("lem:f2-argument-does-not-transfer")
    assert "does not transfer" in page
    assert "$F_{2N^2}$ with $N\\ge2$" in page
    assert "The closure of the unigonal locus is disjoint from $\\eta$ (@lem:unigonal-locus-cusp-support)" in page
    assert "is obtained from that locus at the cusp with $p_*=1$" in page
    assert "among those to be determined in @qst:recognizable-semifan" in page


def test_the_f2_cusp_is_the_refinement_case():
    """The smallest case, decided without (W): the unigonal trace strictly refines.

    AE23 Thm. 10.16 (printed p. 38) identifies the restriction of F_rc to the unigonal
    hyperplane with ABE22's fan, which subdivides the chamber into nine cones.  The proof is
    on the hyperplane only, so the page must not claim the whole F_2 semifan.
    """
    page = labelled_block("lem:f2-cusp-is-the-refinement-case")
    assert "strictly refines its Coxeter chamber" in page
    assert "subdividing its Coxeter chamber into nine cones" in page
    assert "are actual cones of the ambient rational-curve semifan" in page
    assert "This proves a strict refinement **on the unigonal hyperplane**" in page
    assert "It does not classify the whole $F_2$ semifan off that hyperplane" in page
    assert "no additional ambient $(-2)$ mirrors cutting the interior of an $M$-chamber" in page
    failure = labelled_block("prop:semifan-coarsening-fails")
    assert "none of the four is the mirror (@not:hyperbolic-polytope-setting) of a root" in failure


def test_the_semifan_is_determined_on_one_chamber_whatever_the_half():
    """W_2-invariance reduces the semifan to the whole cones that meet one chamber.

    lem:minus-two-reflections-lift gives that every (-2)-reflection of the boundary
    lattice lies in the monodromy, so the semifan is W_2-invariant and its whole cones
    meeting the closed chamber are orbit representatives.  Their intersections with the
    chamber do not suffice, and a finite number of W-orbits needs a finite-index hypothesis.
    Nothing here uses coarsening or refinement.
    """
    page = labelled_block("lem:semifan-determined-on-one-chamber")
    assert "Let $\\Sigma$ be a semifan invariant under a reflection group $W$" in page
    assert "**whole cones** whose relative interiors meet the closed chamber give orbit representatives" in page
    assert "alone need not determine how cones continue across its walls" in page
    assert "$W=W_2(K)$, by @lem:minus-two-reflections-lift" in page
    assert "Finitely many arithmetic orbits do not imply finitely many $W$-orbits" in page
    assert "(W)" not in page


def test_the_page_says_w_is_the_coarsening_half_of_the_dichotomy():
    """The owner's wording is "refinements or coarsenings"; (W) is the second half only.

    The research statement states the dichotomy.  The closed form of the semifan assumes the
    coarsening half and an equivariant wall-merging rule, the page exhibits a semifan for
    which the coarsening half fails, and it gives a coarsening for which the rule fails.
    """
    remark = labelled_block("rmk:coarsening-is-one-half")
    assert "does not coarsen its Coxeter fan by @lem:rcop-refinement-criterion" in remark
    assert "determines neither the full ambient refinement relation" in remark
    assert "requires the group action and wall-merging hypotheses of @thm:semifan-recognizable-divisor" in remark
    assert "Coarsening alone, without that equivariance, is insufficient" in remark
    theorem = labelled_block("thm:semifan-recognizable-divisor")
    assert "- **(W)** $\\Sigma$ coarsens that Coxeter semifan;" in theorem
    question = labelled_block("qst:recognizable-semifan")
    assert "prove refinement, coarsening or the precise regions of incomparability" in question
    statement = (REPO / "writing/research-statement/sections/future-work.md").read_text(encoding="utf-8")
    assert "either refinements or coarsenings of the canonical Coxeter fans" in statement


def test_the_pages_that_discuss_the_semifan_state_the_hypothesis_as_one():
    """Item 2's substance, not only its wording: nothing implies coarsening is automatic.

    The research statement conjectures that the Coble semifan coarsens or refines the Coxeter
    fan.  That is hypothesis (W) of @thm:semifan-recognizable-divisor for the Coble divisor, and
    the page must say it is a hypothesis: the general theory does not supply it.  The statement
    itself was restored to the owner's own text (4aa693b1b0), which states the conjecture and
    does not name (W); the page carries the naming, so only the page is asserted here.
    """
    statement = (REPO / "writing/research-statement/sections/future-work.md").read_text(encoding="utf-8")
    assert "either refinements or coarsenings of the canonical Coxeter fans" in statement
    page = page_text()
    assert "#thm:semifan-stratum" in page and "hypothesis" in page


def test_the_recognizability_inventory_reproduces_and_names_the_gap():
    """Which deposits assert recognizability, and for which divisor: the input of question 1.

    The record finds no deposited statement for the section-and-fibre divisor.  The page fills
    that gap with a proof, and cites AE23 for the rational-curve divisor and AE23a for the
    linear system it lies in.
    """
    script = REPORTS / "coble_679-recognizability-inventory.py"
    record = REPORTS / "coble_679-recognizability-inventory-run.txt"
    assert script.exists() and record.exists()
    produced = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout
    assert produced == record.read_text(encoding="utf-8"), "the transcript no longer matches the script"
    assert "lines speaking of recognizability: 9" in produced
    assert "[flex divisor]" in produced
    assert "whose paper does not use the word" in produced
    assert "has a deposited witness; AE23 itself is not deposited" in produced
    examples = labelled_block("ex:recognizable-divisors")
    assert "recognizable for all $d$ [@AE23]" in examples and "@AE23a]" in examples
    gap = labelled_block("rmk:recognizable-gap")
    assert "By Theorem 10.11 and Proposition 9.4 of the same paper, the left-hand divisor is recognizable" in gap
    assert "The recognizability condition therefore holds for $D_m$" in gap


def test_the_four_records_of_the_unit_are_committed():
    for name in (
        "coble_679-rcop-split.py",
        "coble_679-rcop-split-run.txt",
        "coble_679-rcop-split-run-1800.txt",
        "coble_679-rcop-chamber.py",
        "coble_679-rcop-chamber-run.txt",
        "coble_679-rcop-chamber-controlling-vector-run.txt",
        "coble_679-elliptic-cone-inventory.py",
        "coble_679-elliptic-cone-inventory-run.txt",
        "coble_679-proportionality.py",
        "coble_679-proportionality-run.txt",
        "coble_679-locus-probe.py",
        "coble_679-locus-probe-run.txt",
        "coble_679-chamber-bound-probe.py",
        "coble_679-chamber-bound-probe-run.txt",
        "coble_679-recognizability-inventory.py",
        "coble_679-recognizability-inventory-run.txt",
    ):
        assert (REPORTS / name).exists(), name


def test_the_lemma_is_proved_from_the_published_sources():
    """lem:rcop-refinement-criterion is decided, and the proof names its sources by page.

    AE23 Thm. 10.16 identifies the restriction of the semifan to the unigonal hyperplane with
    the ABE22 fan and makes each of its maximal cones a cone of the semifan; ABE22 Sec. 4C
    supplies the nine cones; AET23 Def. 4.1 supplies the ambient mirrors.  The proof shows
    that the interior of an M-chamber is one stratum of the ambient Coxeter fan.
    """
    block = labelled_block("lem:rcop-refinement-criterion")
    assert "is not a union of cones of" in block
    assert '.proof proves="lem:rcop-refinement-criterion"' in block
    assert "recognizable by [@AE23, Thm. 10.11]" in block
    assert "By [@AE23, Thm. 10.16 and proof]" in block
    assert "its eighteen-dimensional maximal cones are actual cones of the ambient semifan" in block
    assert "This statement applies at $d=1$" in block
    assert "By [@ABE22, §4C, Fig. 2 and (4.2)]" in block
    assert "By [@AET23, Def. 4.1]" in block
    assert "no other ambient root mirror cuts the positive cone in $t^\\perp$" in block
    assert "is a single relative-interior stratum of the ambient fan" in block
    assert "@prop:semifan-coarsening-extension" in block


def test_the_two_questions_are_reduced_to_one_inventory():
    """The inventory of recognizable divisors, and what the lemma leaves of the question.

    Recognizability is established for the fixed components under their genus hypotheses, for
    R_rc in every degree, and for the elliptic restriction and its rescaling.  The lemma decides
    the comparison at the F_2 cusp on the unigonal hyperplane, so the full semifan remains to be
    determined there and in higher degree.
    """
    block = labelled_block("rmk:two-questions-are-one")
    assert "establish the fixed-component cases under their genus hypotheses" in block
    assert "the canonical rational-curve divisor in every positive degree" in block
    assert "the elliptic restriction and rescaling proved in @rmk:recognizable-gap" in block
    assert "the genus-at-least-two theorem does not apply" in block
    assert "@lem:rcop-refinement-criterion disproves global coarsening, but determines only the specified unigonal trace" in block
    assert "is still a target even in degree two, as are the other cusp systems in higher degree" in block
    question = labelled_block("qst:recognizable-semifan")
    assert "the part of the $F_2$ semifan off its unigonal hyperplanes, not only the higher-degree cusps" in question
    row = register_row()
    assert "Determine the full $F_2$ semifan, including its regions off the unigonal hyperplanes, and the higher-degree cases" in row


def test_no_bound_on_the_search_delivers_the_chamber():
    """The chamber blocker, decided at the parameter: max_roots does not bring rank 19 into range.

    The probe bounds Vinberg's search at 1, 4, 12 and 24 roots and runs the rank-18 lattice as a
    control.  Rank 19 times out at every bound; the control returns all eighteen roots in 63-66
    seconds.  So the cost is the rank, not the number of roots searched.  The page therefore
    takes the rank-19 chamber from the printed twenty-four-root diagram and not from a search.
    """
    record = (REPORTS / "coble_679-chamber-bound-probe-run.txt").read_text(encoding="utf-8")
    assert "max_roots= 1 -> timeout at 120 s" in record
    assert "max_roots=24 -> timeout at 120 s" in record
    assert "rank 18 (control)  max_roots= 1 -> 18 roots" in record
    assert "bounding the search cannot deliver the chamber" in record or "a bound on the" in record
    script = REPORTS / "coble_679-chamber-bound-probe.py"
    assert script.exists()
    chamber = labelled_block("thm:cone-inventory-printed")
    assert "with vertex set the $24$ roots $r_0,\\dots,r_{23}$" in chamber
    assert "This is [@AET23, Definition 4.2, Theorem 4.3, Lemma 4.4 and Lemma 4.5, printed p. 22]" in chamber


def test_the_two_blockers_of_the_open_rows_are_what_the_records_say():
    """The recorded limits of the computation, and what the page asks for in their place.

    The records show (i) that the library had no operation for the stable limit of a pair over a
    cone, by the two AttributeErrors of coble_679-rcop-split-run.txt, and (ii) that the Vinberg
    walk at the F_2 cusp does not finish, by the timeout lines of the bounded attempts, each with
    its bound.  The chamber of (ii) is printed; the page states (i) as the stable-limit
    computation to be constructed, and says that a chamber alone does not supply it.
    """
    split_record = (REPORTS / "coble_679-rcop-split-run.txt").read_text(encoding="utf-8")
    assert "stand_in.stable_pairs() -> AttributeError" in split_record
    assert "stand_in.wall_roots()[0].stable_pairs() -> AttributeError" in split_record
    assert "the missing operation is the KSBA stable limit of the pair over a cone" in split_record

    bounds = {
        "coble_679-rcop-split-run.txt": "the Vinberg walk on N did not finish in 900 s",
        "coble_679-rcop-split-run-1800.txt": "the Vinberg walk on N did not finish in 1800 s",
        "coble_679-rcop-chamber-run.txt": "the Vinberg walk on N did not finish in 2400 s",
        "coble_679-rcop-chamber-controlling-vector-run.txt": "the walk with the controlling vector did not finish in 1500 s",
    }
    for name, line in bounds.items():
        assert line in (REPORTS / name).read_text(encoding="utf-8"), name
    split = labelled_block("rmk:rcop-split-computation")
    assert "At the $F_2$ cusp the Coxeter chamber is given in @thm:cone-inventory-printed" in split
    assert "requires the geometric constancy or wall-crossing theorem for the chosen rational-curve divisor" in split
    limit = labelled_block("rmk:missing-stable-limit")
    assert "determine the stable combinatorial type" in limit
    assert "A whole Coxeter cone determines the type only if geometric constancy on that cone has been proved" in limit
    assert "requires its own realization and stable-limit theorem" in limit
    assert "Construct the rational-curve stable limits described in @rmk:missing-stable-limit" in labelled_block(
        "qst:recognizable-semifan"
    )


def test_a_recognizable_divisor_failing_the_coarsening_is_exhibited():
    """A recognizable divisor whose semifan does not coarsen, decided from published sources.

    The issue accepts a proof, a disproof or a computation record.  The proof is
    lem:rcop-refinement-criterion: R_rcop is recognizable (AE23 Thm. 10.11) and (W) fails for it
    at the unique F_2 cusp, so the classifying map of the stable pairs does not extend over the
    Coxeter toroidal compactification.  No computation record is claimed, and the test therefore
    asserts the proof rather than a transcript.
    """
    lemma = labelled_block("lem:rcop-refinement-criterion")
    assert "The rational-curve divisor does not coarsen the Coxeter semifan at the $F_2$ cusp" in lemma
    assert "recognizable by [@AE23, Thm. 10.11]" in lemma
    assert "does not extend over the Coxeter toroidal compactification" in lemma
    assert "neither does a family of stable pairs inducing that map" in lemma
    inventory = labelled_block("thm:cone-inventory-printed")
    assert "By @lem:rcop-refinement-criterion, the semifan of $R_{\\rcop}$ does not coarsen this Coxeter semifan" in inventory


def test_the_citations_and_the_open_status_carry_their_printed_pages():
    """The referee's citation repair, and the statement of what remains.

    The Coxeter-fan counts 19/82 and 10/46 are Corollary 4.3 in Section 4A of ABE22, printed
    p. 13, not Section 4C on p. 14; the two squares -8 and -4 are Section 4C, printed p. 14,
    and stay there.  The full semifan is stated as a question, with the published part of its
    answer cited, and the register and the dissertation do not claim more.
    """
    counts = labelled_block("rmk:cone-inventory")
    assert "$19$ facets and $82$ rays" in counts and "$10$ facets and $46$ rays" in counts
    assert "[@ABE22, Corollary 4.3, §4A, p. 13]" in counts
    failure = labelled_block("prop:semifan-coarsening-fails")
    assert "\\gamma_L^2=-4" in failure and "\\beta_L^2=-12" in failure and "=-8" in failure
    assert "as [@ABE22, §4C, printed p. 14] prints them" in failure
    criterion = labelled_block("lem:wall-criterion")
    assert "[@AE22, §3A, printed p. 10]" in criterion, "the long-root convention is not recorded"
    question = labelled_block("qst:recognizable-semifan")
    assert "established by [@AE23, Theorems 9.1 and 10.11]" in question
    assert "determine the complete semifan of the recognizable rational-curve divisor" in question
    assert "Determine the full $F_2$ semifan" in register_row()
    dissertation = DISSERTATION.read_text(encoding="utf-8")
    assert "neither a determination of the entire ambient rational-curve semifan nor a counterexample at a Coble cusp" in dissertation


def test_the_wall_criterion_is_on_the_page():
    """The p_* > 1 item's next step: what (W) forces on an 18-dimensional cone.

    A cone of the Coxeter semifan of dimension 18 is a facet of a chamber, hence lies in the
    mirror of a simple root (AET23, Lemma 4.4, printed p. 22); so an 18-dimensional cone of
    F_rc spanning a hyperplane that is no root mirror refutes (W).  At the cusps with
    d = p^2 the boundary lattice is the F_2 one and the root mirrors are the 24 printed ones.
    The printed root list has (-2)-vectors everywhere, (-4)-vectors of divisibility 2
    only where the boundary lattice is 2-elementary (AE22, 3A, p. 10). Gamma is the
    group of changes of marking, not a discriminant kernel (AE23, Cor. 2.9, printed p. 5).
    """
    page = labelled_block("lem:wall-criterion")
    assert re.search(
        r"If \$H\$ is not the mirror (\(@[\w:-]+\) )?of a vector of \$\\bar T\$ of square \$-2\$ or \$-4\$", page
    )
    assert "spans one of those $24$ root mirrors" in page
    assert "the $(-2)$-vectors in every diagram read here" in page
    assert "Cor. 2.9, printed p. 5" in labelled_block("lem:minus-two-reflections-lift")


def test_every_minus_two_reflection_of_the_boundary_lattice_lifts():
    """The root list's (-2) part is universal: those reflections are in the monodromy.

    For x in N = delta^perp/delta of square -2, every lift xt in delta^perp has xt^2 = -2
    (the lift is defined up to delta and the form on N is induced), s_xt is integral on L,
    fixes delta, induces s_x, and acts trivially on A_L.  So F_rc at a cusp is invariant
    under the group generated by all (-2)-reflections of the boundary lattice, which is
    what makes the (-2) part of the wall criterion's list available at every cusp
    (AE23, Cor. 2.9, printed p. 5, for Gamma; Def. 5.9 and 5.11, printed pp. 13-14,
    for the invariance).
    """
    page = page_text()
    assert "#lem:minus-two-reflections-lift" in page
    assert "every lift" in page and "$\\tilde x^2=-2$" in page
    assert "acts trivially on $A_L=L^*/L$" in page
    assert "invariant under $W_2(\\bar T)$" in page


def test_the_generalized_unigonal_class_is_az_at_every_cusp():
    """m7's h_p generalized to every p_* > 1 cusp, with no hypothesis on a = q/h.

    The page's proof of lem:cusp-lattice-p-greater-one constructs u = e_1 - d_0 q^2 f_1,
    v = g + 2pka f_1, delta = av + pu, and z = rv + su with as - pr = 1.  Then
    az - r delta = (as - pr)u = u, so the class of u in T-bar is a z, z^2 = -2k, and
    u^perp = z^perp = U + E8(-1)^2 is unimodular of rank 18 at every cusp.  A vector
    with that mirror is cz, of square -2kc^2, so the hyperplane is a (-2)-mirror exactly
    at k = 1 and a (-2)- or (-4)-mirror exactly at k in {1,2}.
    """
    page = page_text()
    assert "#lem:generalized-unigonal-hyperplane" in page
    assert "\\bar u=az" in page
    assert "unimodular of rank $18$" in page
    assert "exactly when $k\\in\\{1,2\\}$" in page


def test_what_W_forces_on_the_generalized_unigonal_hyperplane():
    """The constraint: at k not in {1,2}, (W) forbids z^perp cap C^+ from being a union.

    The hypothesis is the p > 1 analogue of the last sentence of AE23 Thm. 10.16 (printed
    p. 38), which is printed at p_* = 1 only: that z^perp cap C^+ is a union of cones of
    F_rc.  Then z^2 = -2k < 0 makes z^perp of signature (1,17), the union argument gives an
    18-dimensional cone spanning z^perp, and by the generalized-unigonal lemma the only
    vectors with that mirror are the multiples cz with cz^2 = -2kc^2, so the wall criterion
    fires unless k is in {1,2}.
    """
    page = page_text()
    assert "#lem:generalized-unigonal-constraint" in page
    assert "(\\mathrm H_p)" in page
    assert "not a union of cones" in page
    assert "Thm. 10.16, printed p. 38" in page


def test_the_cusp_census_says_where_the_constraint_bites():
    """Which cusps can have k in {1,2}: only d = N^2 and d = 2N^2, with q a unit.

    With d = N^2 d_0, d_0 squarefree, and the cusp of class {+-q} in Z/N, AE23 Section 10C
    (printed p. 37) gives h = gcd(q,N), p = N/h and k = d/p^2 = d_0 h^2.  So p = 1 exactly
    at q = 0 and k in {1,2} exactly for (d_0,h) = (1,1) or (2,1).  Hence for every d that is
    neither a square nor twice a square, every p_* > 1 cusp has k not in {1,2}, and the
    generalized-unigonal constraint forces (H_p) to fail wherever (W) holds.
    """
    page = page_text()
    assert "#lem:cusp-census" in page
    assert "exactly for the classes with $q\\equiv0\\pmod N$" in page
    assert "$d_0h^2\\in\\{1,2\\}$" in page
    assert "neither a square nor twice a square" in page


def test_the_k_one_two_cusps_are_the_survivors_and_nothing_printed_decides_them():
    """Where the constraint is silent, and what is printed there.

    By the census the p_* > 1 cusps with k in {1,2} are those with d = N^2 and d = 2N^2,
    N >= 2, with the class {+-q} a unit modulo N.  There z has square -2 or -4, so z^perp
    IS a root mirror and neither the wall criterion nor the generalized-unigonal constraint
    fires.  At k = 1 the boundary lattice is the F_2 cusp lattice, whose Coxeter fan is the
    printed 24-root one (AET23, Def. 4.1 and Fig. 1, printed pp. 21-22); the comparison there
    is part of the open question.
    """
    page = labelled_block("lem:k-one-two-sharp")
    assert "so that $d=N^2$ or $d=2N^2$ with $N\\ge2$" in page
    assert "$z^2=-2$ at $k=1$ and $z^2=-4$ at $k=2$" in page
    assert "satisfies the square condition in @lem:wall-criterion" in page
    assert "the hypothesis of @lem:wall-criterion fails" in page
    assert "its conclusion needs $k\\notin\\{1,2\\}$" in page
    assert "the twenty-four-root fan of the $F_2$ cusp" in page
    assert "is the $k=1$, $p>1$ case of @qst:recognizable-semifan" in page


def test_the_coble_pair_semifan_table_merges_no_walls():
    """research#768: the wall counts at the Sterk cusps are the roots' counts.

    The table merged walls by a test research#672 refuted; the record
    coble_672-zero-cusp-sterk-two-run.txt prints the projected walls and an empty
    proportional-pair set at all four cusps, so no two walls coincide and the counts
    are 9, 11, 10, 13.  Cusp 5 owed the Gram matrix of its five irrelevant walls;
    coble_796_actual_restriction-run.txt computes it, and its signature is checked here.
    """
    page = (REPO / "writing/coble/cusp-correspondence/cusp-diagram-calculations.md").read_text(
        encoding="utf-8"
    )
    assert "| distinct restricted walls | $9$ | $11$ | $10$ | $13$ |" in page
    assert "respectively $9,11,10,13$ actual, distinct reflective facets" in page
    assert "| effective irrelevant walls | $4$ | $10,12$ | $10,11$ | $9,10,12,13,14$ |" in page
    assert "It has rank five and signature $(1,4)$, not negative semidefinite" in page
    assert "$x+y$ is isotropic there while" not in page
    assert "$4\\equiv 11$" not in page and "$3\\equiv 13\\equiv 10$" not in page
    text = (REPORTS / "coble_672-zero-cusp-sterk-two-run.txt").read_text(encoding="utf-8")
    assert text.count("proportional pairs []") == 4
    assert "projected 11" in text and "projected 13" in text
    restriction = (REPORTS / "coble_796_actual_restriction-run.txt").read_text(encoding="utf-8")
    printed = restriction[restriction.index("cusp 5 "):].split("irrelevant Gram ", 1)[1].split(" rank ")[0]
    gram = [[int(entry) for entry in re.findall(r"-?\d+", row)] for row in re.findall(r"\[([^\[\]]+)\]", printed)]
    displayed = "\\begin{pmatrix}\n" + "\\\\\n".join("&".join(map(str, row)) for row in gram) + "\n\\end{pmatrix}"
    assert displayed in page
    # Signs of the leading principal minors: one change from the negative definite pattern.
    minors = [determinant([row[:size] for row in gram[:size]]) for size in range(1, 6)]
    assert minors[4] > 0 and determinant([row[3:] for row in gram[3:]]) == -8
    assert [minor > 0 for minor in minors[:3]] == [False, True, False]


def determinant(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** column * entry * determinant([row[:column] + row[column + 1:] for row in matrix[1:]])
        for column, entry in enumerate(matrix[0])
    )


def test_the_cusp_census_record_reproduces_its_table():
    """The census, exactly: every d <= 60, every class {+-q}, the triple (p,a,k).

    lem:cusp-census is proved in prose from the printed parametrisation (AE23, Section 10C,
    printed p. 37).  This record is what makes its numbers nameable: p = 1 exactly at the
    class {0}, k = d_0 h^2, k in {1,2} exactly for h = 1 and d_0 in {1,2}, and
    floor((N+2)/2) classes for every d. The survivors are named individually, not just counted.
    """
    script = REPORTS / "coble_679-cusp-census.py"
    record = REPORTS / "coble_679-cusp-census-run.txt"
    assert script.exists() and record.exists()
    produced = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout
    assert produced == record.read_text(encoding="utf-8"), "the transcript no longer matches the script"
    assert "PASS: p = 1 exactly for q = 0 mod N" in produced
    assert "PASS: k = d_0 h^2" in produced
    assert "PASS: k in {1,2} exactly for h = 1 and d_0 in {1,2}" in produced
    assert "PASS: floor((N+2)/2) classes" in produced
    assert "the survivors -- cusps with p_* > 1 and k in {1,2}" in produced
    assert "d =  4, N = 2, class {+-1} of Z/2, k = 1" in produced
    assert "d = 50, N = 5, class {+-2} of Z/5, k = 2" in produced
    assert sum(1 for ln in produced.splitlines() if ln.startswith("  d = ")) == 14
    page = page_text()
    assert "#lem:cusp-census" in page
    assert "$d_0h^2\\in\\{1,2\\}$" in page


def test_the_register_row_records_where_the_question_now_stands():
    """Item 2 of the issue, kept true after the constraint and the census landed.

    The register row is the standing statement of this open question: it names the F_2
    counterexample, the constraint at the higher-degree cusps with the classes it does not
    reach, and the stable-limit computation.  The census gives those classes.
    """
    row = register_row()
    assert "@lem:generalized-unigonal-constraint retains the exceptional higher-degree cusp classes" in row
    assert "@rmk:missing-stable-limit" in row
    census = labelled_block("lem:cusp-census")
    assert "exactly those of $F_{2N^2}$ and of $F_{4N^2}$ whose class $\\{\\pm q\\}$ has $\\gcd(q,N)=1$" in census
    assert "Treat the non-unigonal cusp cases with the constraints of @lem:generalized-unigonal-constraint and @lem:wall-criterion" in labelled_block(
        "qst:recognizable-semifan"
    )


def test_the_dissertation_states_what_is_known_beyond_d_one():
    """The dissertation's semitoroidal section states the published comparisons and the failure.

    Its table gives the coarsening cases with their divisors, its closing paragraph the two
    cases in which the semifan refines instead, and it limits the F_2 statement to the
    unigonal hyperplane.
    """
    dissertation = DISSERTATION.read_text(encoding="utf-8")
    assert "The Coxeter fan refines the ramification semifan" in dissertation
    assert "K3 surfaces with a nonsymplectic involution and a fixed component $C_g$, $g\\ge2$" in dissertation
    assert "gives a nine-cone subdivision of each Coxeter chamber" in dissertation
    assert "its unigonal restriction is that elliptic fan [@AE23, Theorem 10.16, pp. 37--38; @lem:rcop-refinement-criterion]" in dissertation
    assert "The comparison is on that hyperplane" in dissertation


def test_the_p_greater_one_cusp_lattice_record_reproduces_and_the_page_states_it():
    """The p_* > 1 item's first datum: the boundary lattice, for general (p, k).

    AE23 Section 10C prints delta^perp/delta = <-2d/p_*> + H + E8^2 (p. 38).  For
    delta = g + p(e1 + k f1) in L_{2d} with d = p^2 k, the vector is primitive isotropic
    with p_*(delta) = p, and delta^perp/delta is <-2k> + U + E8(-1)^2 = <-2d/p_*^2> + ...
    so the printed formula would give <-2pk>, a lattice of the wrong discriminant.  At
    k = 1 (d = p^2) the lattice is the F_2 cusp lattice; for k >= 2 it is the unigonal
    cusp lattice of F_{2k}.  The record proves the cases and the page's lemma states them.
    """
    script = REPORTS / "coble_679-cusp-lattice.py"
    record = REPORTS / "coble_679-cusp-lattice-run.txt"
    assert script.exists() and record.exists()
    produced = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=True).stdout
    assert produced == record.read_text(encoding="utf-8"), "the transcript no longer matches the script"
    assert "d = 4, p = 2, k = 1" in produced
    assert "d = 8, p = 2, k = 2" in produced
    assert "d = 16, p = 2, k = 4" in produced
    assert "d = 18, p = 3, k = 2" in produced
    assert "first summand -2k = -4" in produced
    assert "printed first summand -2d/p_* = -8" in produced
    assert "J^perp/J: rank 17 = 1 + 16, first summand -2k = -2" in produced
    assert "1-cusp lattice E8(-1)^2 + A1(-1)" in produced
    assert "general cusp: d = 144, N = 12, d_0 = 1, q = 5, h = 1, p = 12, k = 1, a = 5" in produced
    assert "z = 2 v + 5 u, z^2 = -2" in produced
    assert "general cusp: d = 16, N = 4, d_0 = 1, q = 2, h = 2, p = 2, k = 4, a = 1" in produced
    page = labelled_block("lem:cusp-lattice-p-greater-one")
    assert "$\\langle-2k\\rangle\\oplus U\\oplus E_8(-1)^{\\oplus2}$" in page
    assert "boundary lattice of the unigonal cusp of $F_{2k}$" in page
    assert "must be squared: the quotient has discriminant $2d/p_*^2=2k$" in page


def test_the_unigonal_locus_meets_only_the_p_one_cusp():
    """Why the restriction theorem cannot reach the p_* > 1 cusps.

    AE23's proof of Thm. 10.16 takes a primitive isotropic delta in H^perp and
    records that its invariant delta^* is 0, i.e. p_*(delta) = 1; all such delta
    are Gamma-equivalent.  So the closure of the unigonal locus meets only the
    unigonal cusp, and at a p_* > 1 cusp the identification of R_rc with ABE22's
    divisor is unavailable.
    """
    page = labelled_block("lem:unigonal-locus-cusp-support")
    assert "meets only the $0$-cusps with $p_*(\\delta)=1$" in page
    assert "cannot be applied there" in page


def test_the_k_greater_one_comparison_group_is_not_a_lattice():
    """At k >= 2 the comparison group is not two-reflective, so the semifan is not a fan.

    N_k = <-2k> + U + E8(-1)^2 = U + K with K = <-2k> + E8(-1)^2 of rank 17 and
    discriminant Z/(2k).  For k >= 2, K is not 2-elementary and is not the rank-17 entry
    E8(-1)^2 + A1(-1) of Nikulin's list, so N_k is in neither branch of his Theorem 0.2.4;
    hence W_2(N_k) has infinite index in Orth(N_k), and by AET23 Def. 3.5 the Coxeter
    semifan is not a fan.
    """
    page = labelled_block("lem:k-not-two-reflective")
    assert "[@Nik79b, Thm. 0.2.2, printed p. 1403]" in page
    assert "[@Nik79b, Prop. 0.2.1, printed p. 1402, and the equivalence on p. 1404;" in page
    assert re.search(r"against a semifan (\(@[\w:-]+\) )?and not a fan", page)
    assert "if and only if $k=1$" in page
    assert "$p_*(\\delta)=\\sqrt d$" in page
    assert "has a two-reflective boundary lattice only for $d=1$" in page


def test_the_k_greater_one_comparison_fan_is_not_a_prism():
    """What "unprinted" means at the k >= 2 cusps: the fan is not the printed one times a line.

    In N_k = <-2k> + U + E8(-1)^2 the vector r = g + (k-1)e + f has square -2, and its
    mirror meets the interior of Rg x C, where C is the chamber of U + E8(-1)^2; so the
    Coxeter chamber of N_k is strictly smaller than the prism, and for k >= 2 the fan at
    the cusp with d/p^2 = k cannot be read off the printed 24-root diagram.
    """
    page = labelled_block("lem:k-greater-one-fan-not-prism")
    assert "is not the product of the printed $F_2$ fan with a line" in page
    assert "$r=g+(k-1)e+f$" in page


def test_the_p_greater_one_cusp_shares_a_one_cusp_with_the_unigonal_one():
    """The link between the decided cusps and the open ones: a common 1-cusp.

    For delta = g + p(e1 + k f1) the vector e2 is a primitive isotropic vector with
    p_*(e2) = 1 (the unigonal cusp), orthogonal to delta, so J = Z delta + Z e2 is a
    primitive isotropic plane and the 1-cusp F_J carries both 0-cusps.  AE23 Def. 5.11,
    printed p. 14, requires the direction sublattice H_{J,delta} to be independent of
    delta in J, so the two 0-cusp semifans are tied at that 1-cusp.
    """
    page = page_text()
    assert "#lem:p-cusp-meets-unigonal" in page
    assert "#lem:shared-one-cusp-lattice" in page
    assert "\\langle-2k\\rangle\\oplus E_8(-1)^{\\oplus2}" in page
    assert "$J=\\ZZ\\delta\\oplus\\ZZ e_2$ is a primitive isotropic rank-two sublattice" in page
    assert "$H_{J,\\delta}=H_{J,e_2}$" in page
    assert "with $p_*(\\delta_\\eta)=p>1$" in page
    assert "k=d/p^2=d_0h^2" in page


def test_the_mirror_trace_step_does_not_claim_the_lattice_has_no_minus_four_vector():
    """gamma_L itself is a vector of N of square -4, so the square -4 case is not empty.

    What makes the interior of an M-chamber one stratum of the ambient fan is that the Coxeter
    fan is cut by the (-2)-roots alone (AET23 Def. 4.1, printed p. 21), and that a (-2)-vector
    at + w of <t> + M with a and w nonzero has no mirror inside the positive cone of M.  An
    earlier version said the square (-4) case was empty, by a count of N* that ignores gamma_L
    in U + E8(-1)^2; that sentence must not return.
    """
    block = labelled_block("lem:rcop-refinement-criterion")
    assert "$2s$ with $s\\in N^*$" not in block
    assert "and here that case is empty" not in block
    assert "cut out by the mirrors of all $r\\in N$ with $r^2=-2$" in block
    assert "w^2=2a^2-2" in block
    assert "If $a\\ne0$ and $w\\ne0$, then $w^2\\ge0$" in block
    assert "\\gamma_L^2=-4" in labelled_block("prop:semifan-coarsening-fails")


@pytest.mark.xfail(
    strict=True,
    reason="research#679: no record decides the split at the cusps of F_2d for d >= 2: the explicit description "
    "of the rational-curve semifan is open in the literature (AE23, Intro., printed p. 3), the "
    "KSBA stable limit of (X, eps R_rc) over a cone is not an operation of sage-extensions "
    "(rmk:missing-stable-limit), and the Coxeter fan at those cusps is not printed",
)
def test_the_split_for_the_rational_curve_divisor_is_decided():
    """Acceptance item 1's remaining clause: the split I | J and the cones for R_rc on F_2d."""
    record = REPORTS / "coble_679-rcop-split-decided-run.txt"
    assert record.exists(), "no decision record: the split is not computed"
    text = record.read_text(encoding="utf-8")
    assert re.search(r"^I = ", text, re.M), "the record does not state the relevant set I"
    assert re.search(r"^J = ", text, re.M), "the record does not state the irrelevant set J"
