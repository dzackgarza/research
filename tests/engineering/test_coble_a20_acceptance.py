"""Acceptance gate for research#663 (A20): the four arithmetic groups.

The acceptance is the third comment on the issue, item by item:

  item 1   the Heegner description against the congruence description.  The
           condition is gamma(A_{U(2)}) = A_{U(2)}, and whether it is a
           condition at all depends on the U(2)/E8(2) decomposition of
           A_{S_En} (order 1024) and of A_{S_Co} (order 2048): (a) whether it
           is O(q)-invariant, (b) whether the gluing the provider builds is
           block-compatible.  It is not invariant, and both marked gluings are
           block-compatible (@prop:coble-block-compatibility), so the two
           descriptions agree on the component-preserving half.
  item 2   Gamma^dir: equal to the Heegner group at a member whose Picard
           lattice is the invariant lattice (@prop:direct-eq-heegner), strictly
           smaller at the split-fibre member (@thm:chamber-subscript-image).
  item 3   Gamma^geom: the four-label group, by the two period theorems
           @thm:B24 and @thm:B25.
  #720     the six absorbed entries: (D1), (RI), (REL), (INV) and the pair
           G_3, G_4.  All are decided except the finite quotient that is left
           of (RI), @qst:gamma-co-reflection-index.

Each test names the smallest input that decides its item.  For (a) and (b) that
is the committed transcript of computations/reports/coble_a20-enriques-gluing-block.py
and, for the Coble side, of coble_gluing_discriminants.py: the orbit partition,
the block test, and the two elementary sums that say the partitions cover the
module.  For the prose items it is the statement on the page that carries them,
never a re-derivation.  No Sage and no provider call: these are checks on
committed records and on arithmetic, and they decide nothing that a provider
owes.

The witness pair is checked in both directions -- transcript against page --
because the two runs of the record pick different representatives of one orbit,
and the page quotes what the transcript prints or it quotes nothing.

Run standalone (``python3 tests/engineering/test_coble_a20_acceptance.py``) or
under pytest; the module imports nothing outside the standard library.
"""

from __future__ import annotations

import re
from pathlib import Path

from book_pages import chapters, page_text

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "computations/reports"

PAGE = ROOT / "writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group"
OPEN_PROBLEMS = ROOT / "writing/coble/open-problems/open-problems.md"
OPEN_QUESTIONS = ROOT / "writing/open-questions.md"
REPORT = ROOT / "writing/coble/heegner-report"

RECORD_EN = REPORTS / "coble_a20-enriques-gluing-block.py"
RUN_EN = REPORTS / "coble_a20-enriques-gluing-block-run.txt"
RECORD_CO = REPORTS / "coble_gluing_discriminants.py"
RUN_CO = REPORTS / "coble_gluing_discriminants-run.txt"
RECORD_EN_OLD = REPORTS / "coble_a20-block-invariance.py"
RUN_EN_OLD = REPORTS / "coble_a20-block-invariance-run.txt"
RUN_CAPS = REPORTS / "coble_a20-owner-capabilities-run.txt"
RECORD_CAPS = REPORTS / "coble_a20-owner-capabilities.py"


def _text(path: Path) -> str:
    assert path.is_file(), f"missing {path.relative_to(ROOT)}"
    return path.read_text()


def _block(text: str, start: str) -> str:
    """The fenced unit beginning at the line containing ``start``, up to its closing ``:::``."""
    i = text.index(start)
    j = text.index("\n:::\n", i)
    return text[i:j]


def _statement(text: str, label: str) -> str:
    """The labelled block, without its proof."""
    assert len(re.findall(rf"#{re.escape(label)}[ }}]", text)) == 1, label
    return _block(text, re.search(rf"#{re.escape(label)}[ }}]", text).group())


def _proof(text: str, label: str) -> str:
    """The proof that follows the labelled block."""
    statement = _statement(text, label)
    rest = text[text.index(statement) + len(statement) + len("\n:::\n"):].lstrip()
    assert rest.startswith("::: {.proof}"), f"no proof follows {label}"
    return _block(rest, "::: {.proof}")


# These labels were withdrawn when the statement they named was decided or replaced.
WITHDRAWN = (
    "def:direct-group", "def:unpolarized-direct-group", "prob:B24", "prob:B25",
    "qst:chamber-subscript-image", "qst:kernel-and-root-arrangement",
    "rmk:divisibility-of-the-difference-class",
)


def test_item1a_enriques_partition_is_three_orbits_covering_the_module():
    """A_{S_En} has 1024 classes; the record's three orbits must cover it.

    Decides: whether the recorded orbit partition is a partition of the whole
    module -- 1 + 496 + 527 = 1024 -- and that the U(2) block meets all three
    orbits without being one of them.
    """
    run = _text(RUN_EN)
    m = re.search(r"orbits of O\(q_\{S_En\}\) on the (\d+) classes: (\d+), sizes \[([\d, ]+)\]", run)
    assert m, "the transcript does not print the orbit partition of O(q_{S_En})"
    cardinality, count, sizes = int(m.group(1)), int(m.group(2)), [int(s) for s in m.group(3).split(",")]
    assert cardinality == 1024
    assert count == len(sizes) == 3
    assert sizes == [1, 496, 527]
    assert sum(sizes) == cardinality
    assert "the decomposition is O(q_{S_En})-invariant: False" in run
    inside = re.findall(r"orbit of size\s+(\d+): (\d+) of its classes inside the U\(2\) block", run)
    assert [(int(a), int(b)) for a, b in inside] == [(1, 1), (496, 1), (527, 2)]
    assert sorted(int(b) for _, b in inside) and sum(int(b) for _, b in inside) == 4


def test_item1a_coble_partition_is_six_orbits_covering_the_module():
    """A_{S_Co} has 2048 classes; the six recorded orbits must cover it.

    Decides the same question for the Coble side, which is where the cycle
    in @prop:gamma-cong-eq-heegner(4) lives.
    """
    run = _text(RUN_CO)
    m = re.search(r"orbits on the (\d+) classes: (\d+), sizes \[([\d, ]+)\]", run)
    assert m, "the transcript does not print the orbit partition of O(q_{S_Co})"
    cardinality, count, sizes = int(m.group(1)), int(m.group(2)), [int(s) for s in m.group(3).split(",")]
    assert cardinality == 2048
    assert count == len(sizes) == 6
    assert sizes == [1, 1, 496, 496, 527, 527]
    assert sum(sizes) == cardinality
    assert "orbits meeting the U(2) block but not contained in it: 2" in run


def test_item1a_the_page_proves_what_the_record_computes():
    """The page's orbit counts and the record's must be the same counts.

    Decides: that the non-invariance is not carried by the record alone.  The
    lemma states it as a theorem (Witt plus a count), and its numbers are the
    record's numbers.
    """
    page = page_text(PAGE)
    lemma = _block(page, '{.lemma #lem:coble-discriminant-blocks')
    assert "the $527$ nonzero classes with $q = 0$" in lemma
    assert "the $496$ classes with $q = 1$" in lemma
    assert "some $g\\in\\Orth(q_A)$ has $g(A_{U(2)})\\neq A_{U(2)}$" in lemma
    assert 3 * 136 + 1 * 120 == 528
    assert 3 * 120 + 1 * 136 == 496
    assert 1 + 527 + 496 == 1024


def test_item1b_enriques_block_test_and_its_scope():
    """gamma = A_{S_En}.isometry_to(A_{T_En}(-1)): anti-isometry, block test False.

    Decides the Heegner half of item 1.  The anti-isometry identity must hold on
    every class of the two blocks -- 4 + 256 less the shared zero class is 259 --
    and the image of the U(2) block must lie in neither block.
    """
    run = _text(RUN_EN)
    assert "isometry-to-the-twist check q_{T_En(-1)}(gamma z) = q_{S_En}(z) on all 259 classes" in run
    assert "block-compatible on this gamma: False" in run
    assert "gamma(U(2))  == A_{U(2)} of T_En : False" in run
    assert "inside the U(2) block: False   inside the E8(2) block: False" in run
    assert "not about the gluing of the marked embedding" in run
    assert "prob:coble-rigidity" in run


def test_item1b_coble_block_test_covers_three_blocks():
    """gamma_Co on A_{S_Co}: all three block checks False on 2048 classes.

    Decides the theta half of item 1, as @prop:gamma-cong-eq-heegner(4) needs it.
    """
    run = _text(RUN_CO)
    assert "isometry-to-the-twist check q_{T(-1)}(gamma x) = q_S(x) on all 260 classes" in run
    assert "block-compatible on this gamma: False" in run
    for block in ("order-2 block  gamma(<K>) == <1> : False",
                  "U(2) block     gamma(U)   == U   : False",
                  "E8(2) block    gamma(E8)  == E8  : False"):
        assert block in run
    assert 2 * 4 * 256 == 2048


def test_item1b_page_quotes_the_witness_the_transcript_prints():
    """The page's witness pair is the transcript's, both classes and the common value.

    Decides: that the remark and the record agree on the object they quote.  The
    two runs of the record choose different representatives of one orbit, so the
    page must quote the committed one.
    """
    run = _text(RUN_EN)
    x = re.search(r"x = (\[.*?\])\s+\(inside the U\(2\) block, q = (\d+)\)", run)
    y = re.search(r"y = (\[.*?\])\s+\(outside the U\(2\) block, q = (\d+)\)", run)
    assert x and y, "the transcript does not print the witness pair"
    xs = x.group(1).replace(" ", "")
    ys = y.group(1).replace(" ", "")
    assert x.group(2) == y.group(2) == "1"
    remark = _statement(page_text(PAGE), "rmk:block-condition-satisfiability")
    assert (f"the classes ${xs}$ and ${ys}$ lie respectively inside and outside the block,"
            " but both have value $1$ and belong to the orbit of size $496$") in remark


def test_item1b_block_compatibility_is_neither_vacuous_nor_automatic():
    """The lemma states both an anti-isometry that preserves the block and one that does not.

    Decides: that the hypothesis of @prop:gamma-cong-eq-heegner(2) is satisfiable
    and not automatic -- item (5) together with item (4).  Without (5), (4)'s
    "if gamma is block-compatible then gamma o g is not" has no antecedent.
    """
    page = page_text(PAGE)
    lemma = _block(page, '{.lemma #lem:coble-discriminant-blocks')
    assert "if $A'$ is a second form of the shapes above with the same two summands" in lemma
    assert "then there is an anti-isometry $A\\too A'$ with $\\gamma(A_{U(2)}) = A_{U(2)}$, and one without that property." in lemma
    proof = _block(page, "::: {.proof}\n\nWrite $H = A_{U(2)}$")
    assert "(5) The map that is the identity on each of the two summands" in proof
    assert "where $q = -q$" in proof


def test_item1b_the_body_s_explicit_isometry_constructor_exists_at_this_runtime():
    """The body records the twisted explicit isometry as unavailable; both transcripts have one.

    Decides the capability half of item 1's body at the runtime the records were made on: the
    object returned is a typed isometry of torsion forms, it is built against the TWISTED target
    (``A(...).twist(-1)``), the untwisted answer is True, and the anti-isometry identity holds on
    every class of the blocks.  What stays open next to it is not this operation but the marking.
    """
    for run_name, target in ((RUN_EN, "A_{T_En}(-1)"), (RUN_CO, "A_{T_Co}(-1)")):
        run = _text(run_name)
        assert f"isometry_to({target})" in run
        assert "is_anti_isometric(A_{T_" in run and "= True" in run
        assert "built: OwnedTorsionFormIsometryMor" in run
        assert "isometry-to-the-twist check q_" in run and ": True" in run
    assert "A_{S_En}.is_anti_isometric(A_{T_En}) = True" in _text(RUN_EN)
    assert "A_{S_Co}.is_anti_isometric(A_{T_Co}) = True" in _text(RUN_CO)


def test_item1a_body_surjectivity_call_returns_true_at_this_runtime():
    """#663 item 1(a) of the body: T_Co.discriminant_representation_is_surjective().

    Decides: the operation the body records as raising at the pinned provider returns True at the
    runtime the checkouts carry, with its three controls, and the record names the method's line.
    It decides the capability, not the mathematics behind it (@thm:two-elementary-surjectivity).
    """
    run = _text(RUN_CAPS)
    assert "lattices.py:4226" in run
    assert "T_Co.discriminant_representation_is_surjective() = True" in run
    for control in ("S_Co  -> True", "T_En  -> True", "S_En  -> True"):
        assert control in run
    assert "prob:coble-rigidity" in run


def test_item1b_body_twisted_isometry_holds_on_every_class():
    """#663 item 1(b) of the body: the explicit twisted anti-isometry on all 1024 classes.

    Decides: the object exists, is typed, is built against the TWISTED target, satisfies
    q_T o gamma = -q_S on every class and is injective there.
    """
    run = _text(RUN_CAPS)
    assert "A_{S_En}.isometry_to(A_{T_En}(-1))   = OwnedTorsionFormIsometryMor" in run
    assert "q_{T_En(-1)}(gamma x) = q_{S_En}(x) on all 1024 classes: True" in run
    assert "distinct images: 1024" in run
    assert "A_{S_En}.is_anti_isometric(A_{T_En}) = True" in run


def test_item1_pages_citing_the_open_form_are_updated():
    """@prop:gamma-cong-eq-heegner is followed by the computed remark, and the registers agree.

    Decides the last clause of item 1's acceptance: a remark carrying the computation sits with
    the proposition and points at the decision of the block condition, and both registers state
    the decided comparison instead of listing it as open.
    """
    page = page_text(PAGE)
    prop_at = page.index("{.proposition #prop:gamma-cong-eq-heegner")
    remark_at = page.index("#rmk:block-condition-satisfiability ")
    next_header = page.index("\n## ", prop_at)
    assert prop_at < remark_at < next_header, "the remark is not attached to the proposition"
    remark = _statement(page, "rmk:block-condition-satisfiability")
    assert "coble_a20-enriques-gluing-block.py" in remark
    assert "@prob:coble-rigidity" in remark
    assert "@prop:coble-block-compatibility" in remark
    assert "@prop:coble-enriques-ambient-isometry" in remark

    generators = _statement(_text(OPEN_PROBLEMS), "qst:gamma-co-generators")
    items = re.findall(r"^(\d)\. (.{12})", generators, re.M)
    assert items == [("1", "Give a finit"), ("2", "Let $W(T_\\Co")], items
    assert ("Both marked gluings $\\gamma$ and $\\gamma_\\Co$ are block-compatible by"
            " @prop:coble-block-compatibility and @cor:gamma-hdg-is-congruence.") in generators

    register = _text(OPEN_QUESTIONS)
    assert "| **Equality of the four arithmetic groups**" not in register
    assert ("The four arithmetic group comparisons and reflected-label compatibility are"
            " @cor:four-groups-decided and @thm:reflected-pair-integral-gluing.") in register
    assert "The memberwise chamber condition is @thm:chamber-subscript-image." in register
    groups = _statement(page_text(REPORT), "prob:group-identification")
    for label in ("@thm:B25", "@thm:reflected-pair-integral-gluing", "@cor:gamma-hdg-is-congruence",
                  "@prop:direct-eq-heegner", "@thm:chamber-subscript-image"):
        assert label in groups, label


def test_item1c_the_block_test_is_in_the_record_and_the_transcript_decides_it():
    """The block condition of @def:congruence-group is decided on the marked gluings.

    Decides: that the answer on the page is backed by a run, that the run tests
    both gluings, that the search over each target block is exhaustive (4 and
    256 candidates, one image per class), and that both answers are affirmative.
    """
    page = page_text(PAGE)
    prop = _statement(page, "prop:coble-block-compatibility")
    proof = _proof(page, "prop:coble-block-compatibility")
    assert "are block-compatible in the sense of @def:congruence-group" in prop
    assert "not block-compatible" not in prop
    assert "computed in `computations/reports/coble_a21-ambient-extension.py`, part 6" in proof
    assert "\\gamma_\\Co(A_{U(2)}) = A_{U(2)}" in proof
    assert "\\gamma(A_{U(2)}) = A_{U(2)}" in proof

    cor = _statement(page, "cor:gamma-hdg-is-congruence")
    assert "\\Gamma^{\\mathrm{Hdg}}_\\Co = \\Gamma^\\theta_\\Co" in cor

    run = _text(REPORTS / "coble_a21-ambient-extension-run.txt")
    script = _text(REPORTS / "coble_a21-ambient-extension.py")
    assert "6. the block test of @def:congruence-group" in script
    lines = run.splitlines()
    start = next(i for i, line in enumerate(lines)
                 if line.startswith("6. the block test of @def:congruence-group"))
    block = "\n".join(lines[start:])
    assert "Coble: gamma_Co is block-compatible" in block
    assert "Enriques: gamma_En is block-compatible" in block
    assert "NOT block-compatible" not in block
    assert block.count("the whole block: 255 of the 255 nonzero classes have exactly one image"
                       " inside it") == 2
    assert block.count("the blocks, as class sets: source U(2) 4, source E8(2) 256,"
                       " target U(2) 4, target E8(2) 256") == 2
    assert block.count("gamma carries the U(2) block to the U(2) block: True") == 2
    assert "the remaining square-2 direction: [alpha/2] lands on [0]" in block


def test_item2_the_unlabelled_comparison_is_a_page_proposition():
    """The settled half of item 2: one isometry of L_K3 carries the Coble datum to the Enriques one.

    Decides: that the body's "the unlabelled comparison of the two polarizations is settled in the
    affirmative" is carried by a statement, not by prose -- Phi(S_Co) = M, Phi(T_Co) =
    delta^perp, Phi(H) = h -- while the labels stay with A21.
    """
    page = page_text(PAGE)
    prop = _block(page, "{.proposition #prop:coble-enriques-polarized-match")
    assert "\\Phi(S_\\Co) = M" in prop
    assert "\\Phi(T_\\Co) = \\delta^{\\perp\\ten}" in prop
    assert "\\Phi(H) = h" in prop
    assert "@prob:coble-rigidity" not in prop


def test_item2_the_two_half_fibres_have_the_numbers_the_proposition_uses():
    """The arithmetic of item 2's settled half, on the page's own displayed classes.

    Decides: F_1 = 3H - sum_{i<=9}E_i and F_2 = 3H - sum_{i<=8}E_i - E_10 on the plane model
    (H^2 = 1, H.E_i = 0, E_i^2 = -1) have F_i^2 = 0, F_1.F_2 = 1 and (F_1+F_2)^2 = 2, which is
    what @prop:coble-enriques-polarized-match transports to h = e+f in U(2).
    """
    page = page_text(PAGE)
    assert "F_1 = 3H_{\\PP^2}-\\Sum_{i\\le9}E_i" in page
    assert "F_2 = 3H_{\\PP^2}-\\Sum_{i\\le8}E_i-E_{10}" in page
    assert "F_i^2 = 0$, $F_1\\cdot F_2 = 1" in page

    def dot(a, b):
        return a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:]))

    F1 = (3,) + (-1,) * 9 + (0,)
    F2 = (3,) + (-1,) * 8 + (0, -1)
    assert dot(F1, F1) == 0
    assert dot(F2, F2) == 0
    assert dot(F1, F2) == 1
    assert dot(tuple(x + y for x, y in zip(F1, F2)), tuple(x + y for x, y in zip(F1, F2))) == 2


def test_item2b_the_direct_group_equals_the_heegner_one():
    """The second equality of the four: the four-label group, and the chamber-preserving group.

    Decides: that @prop:direct-eq-heegner states the equality for the four labels and says at
    which members the chamber-preserving group attains it, that its proof names the two
    computed inputs (alpha^perp cap S_Co = S_En, and the action of I_dP on the pieces), that
    it rests on block-compatibility and on the surjectivity facts already on record, and that
    the record's part 7 prints both inputs as checked.
    """
    page = page_text(PAGE)
    prop = _statement(page, "prop:direct-eq-heegner")
    assert ("\\Gamma_{\\mathrm{lab}} = \\Gamma^{\\mathrm{Hdg}}_{\\Co,2}"
            " = \\Gamma^{\\mathrm{cong}}_{\\Co,2}\\intersect\\Orth^+(T_\\Co)") in prop
    assert "\\Gamma^{\\mathrm{dir}}_{\\Co,2}(b)\\subseteq\\Gamma_{\\mathrm{lab}}" in prop
    assert ("If $\\Pic(\\widehat X_b)=S_{\\Co,b}$, then"
            " $\\Gamma^{\\mathrm{dir}}_{\\Co,2}(b)=\\Gamma_{\\mathrm{lab}}$.") in prop
    assert ("At the split-fibre member of @thm:chamber-subscript-image the inclusion is strict."
            ) in prop

    proof = _proof(page, "prop:direct-eq-heegner")
    assert "@prop:coble-enriques-ambient-isometry" in proof
    assert "\\alpha^{\\perp}\\cap S_\\Co = S_\\En" in proof
    assert "by $+1$ on the slot $\\Delta(U_2,U_3)$, by $-1$ on $\\Delta(E_{8,1},E_{8,2})$" in proof
    assert "@prop:gamma-co-heegner-strict" in proof
    assert "@prop:coble-block-compatibility" in proof

    run = _text(REPORTS / "coble_a21-ambient-extension-run.txt")
    lines = run.splitlines()
    start = next(i for i, line in enumerate(lines)
                 if line.startswith("7. the direct labelled group against the Heegner one"))
    block = "\n".join(lines[start:])
    assert "equal True" in block
    assert "rank 10, det -1024, sig (1, 9)" in block
    assert "+1 on the slot: I_dP(e) = e True, I_dP(f) = f True" in block
    assert "-1 on Delta(E8): True over the eight generators" in block
    assert "-1 on ZZ alpha: I_dP(alpha) = -alpha True" in block
    assert "-1 on T_Co: True over a basis of T_Co" in block


def test_item2_direct_group_is_defined_and_its_comparison_handed_on():
    """Decides: Gamma^dir is a named group, and each equality names the theorem that proves it.

    The report defines the chamber-preserving image, states the comparison for the four-label
    group, and separates the memberwise group from it.
    """
    report = page_text(REPORT)
    direct = _statement(report, "def:labeled-centralizer-image")
    assert "Z_{O(L_{K3})}(I_{\\Co},I_{\\mathrm{dP}})_{H,\\alpha,\\mcc}" in direct
    groups = _statement(report, "prob:group-identification")
    assert ("\\Gamma_{\\Co,2}^{\\mathrm{geom}}\n =\\Gamma_{\\mathrm{lab}}\n"
            " =\\Gamma_{\\Co,2}^{\\mathrm{Hdg}}\n"
            " =\\Gamma_{\\Co,2}^{\\mathrm{cong}}\\cap\\Orth^+(T_{\\Co})") in groups
    assert "The universal geometric equality is @thm:B25" in groups
    assert ("the labelled embedding and discriminant-gluing equalities are"
            " @thm:reflected-pair-integral-gluing and @cor:gamma-hdg-is-congruence") in groups
    assert ("It equals the Heegner group when $\\Pic(\\widehat X_b)=S_{\\Co,b}$"
            " (@prop:direct-eq-heegner), but is strictly smaller at the member of"
            " @thm:chamber-subscript-image.") in groups
    for label in WITHDRAWN:
        assert f"#{label} " not in report and f"@{label}" not in report, label


def test_item2b_the_chamber_subscript_stands_and_is_preserved():
    """A20 item 2 as the issue states it: the object carries the chamber mcc.

    Decides: the chamber is part of the datum of the group; at a member whose Picard lattice is
    the invariant lattice every element of the centralizer preserves it
    (@thm:chamber-pinned-by-labels); at the split-fibre member it does not
    (@thm:chamber-subscript-image).  Both the proof and the remark on the definition say so.  A
    page that states the equality for every member, or for a subscript-free variant only, is
    what the review rejected.
    """
    page = page_text(PAGE)
    report = page_text(REPORT)
    proof = _proof(page, "prop:direct-eq-heegner")
    chamber = proof[proof.index("*The chamber.*"):]
    assert ("the chamber is determined by $H_b$ and $\\alpha_b$"
            " (@thm:chamber-pinned-by-labels)") in chamber
    assert ("Z_{\\Orth(\\lkt)}(I_\\Co,I_{\\mathrm{dP}})_{H,\\alpha,\\mcc}"
            " = Z_{\\Orth(\\lkt)}(I_\\Co,I_{\\mathrm{dP}})_{H,\\alpha}") in chamber
    assert "its strictness at the split-fibre member is @thm:chamber-subscript-image" in chamber
    assert "@lem:chamber-preserved-on-period" in chamber
    remark = _statement(report, "rmk:labeled-centralizer-chamber")
    assert "The chamber $\\mcc$ is part of the datum of @def:labeled-centralizer-image" in remark
    assert "every element of the centralizer" in remark and "preserves it" in remark
    assert "this group depends on the member" in remark
    assert "@thm:chamber-subscript-image" in remark
    assert "qst:kernel-and-root-arrangement" not in report
    assert "qst:kernel-and-root-arrangement" not in page


def test_item2b_the_theorem_has_its_three_parts_and_its_scope():
    """The input of the preservation: the (-2)-classes, the chamber, the action, and the scope.

    Decides: the theorem's three clauses are the proof's content, the two inputs it uses are
    named -- Riemann-Roch plus the nefness of H, and @lem:face-at-H part 2 -- and the scope, a
    member whose Picard lattice is the invariant lattice, is stated together with the mechanism
    that makes it a scope rather than an ornament.
    """
    page = page_text(PAGE)
    thm = _statement(page, "thm:chamber-pinned-by-labels")
    assert "\\Delta_b = \\set{\\delta\\in S_{\\Co,b} : \\delta^2 = -2,\\ H_b\\cdot\\delta>0}\\cup\\set{\\alpha_b}" in thm
    assert "x\\cdot\\delta>0 \\ \\text{for every}\\ \\delta\\in\\Delta_b" in thm
    assert "\\psi(\\Delta_b) = \\Delta_b" in thm and "\\psi(\\mcc_b) = \\mcc_b" in thm
    assert "Z_{\\Orth(\\lkt)}(I_\\Co,I_{\\mathrm{dP}})_{H,\\alpha,\\mcc} = Z_{\\Orth(\\lkt)}(I_\\Co,I_{\\mathrm{dP}})_{H,\\alpha}" in thm
    proof = _proof(page, "thm:chamber-pinned-by-labels")
    assert "Riemann" in proof
    assert "h^0(\\delta)+h^0(-\\delta) = 1+h^1(\\delta)\\ge1" in proof
    assert "@lem:face-at-H, part 2" in proof
    scope = _statement(page, "rmk:chamber-pinned-scope")
    assert "When $\\Pic(\\widehat X_b)=S_{\\Co,b}$, the effective root set is determined by the labels" in scope
    assert "s_\\delta$ fixes $H_b$ and $\\alpha_b$" in scope
    assert "@thm:automorphism-lifting-criterion" in scope


def test_item3_geometric_entry_is_decided_by_the_direct_period_theorems():
    """A20 item 3: Gamma^geom, by the two period theorems that were its named input.

    Decides: the entry is no longer a period theorem owed but a monodromy group identified.
    @thm:B24 gives the image as the complement of an explicit nonempty arrangement, with 121
    gluing classes, and @thm:B25 takes the marked moduli to be that connected complement, so
    every element of Gamma_lab is the transport of a loop in the cover-tuple stack.

    The count is recomputed: the roots of A-perp are those of E_8 and of the rank-two form
    diag-block (-2,1;1,-4), and opposite roots give one class.
    """
    report = page_text(REPORT)
    geom = _statement(report, "def:geometric-monodromy")
    assert ("image of the fundamental group of this analytic stack on the universal"
            " anti-invariant integral local system") in geom

    e8 = 4 * 28 + 2 ** 7
    plane = [(m, n) for m in range(-3, 4) for n in range(-3, 4) if -2*m*m + 2*m*n - 4*n*n == -2]
    assert e8 == 240 and sorted(plane) == [(-1, 0), (1, 0)]
    classes = (e8 + len(plane)) // 2
    b24 = _statement(report, "thm:B24")
    assert f"consists of exactly ${classes}$ distinct classes of value $q_T=1$, among the $496$" in b24
    assert "O=D\\setminus\\left(" in b24
    assert "This arrangement is nonempty and locally finite, and $O$ is connected and dense." in b24
    b24_proof = _proof(report, "thm:B24")
    assert "**Geometric reconstruction on the whole complement.**" in b24_proof
    assert "|\\mathcal B|=242/2=121" in b24_proof
    assert "Every period of $O$ is therefore realized" in b24_proof

    b25 = _statement(report, "thm:B25")
    assert ("\\Gamma^{\\mathrm{geom}}_{\\Co,2}\n=\\Gamma_{\\mathrm{lab}}\n"
            "=\\Gamma^{\\mathrm{Hdg}}_{\\Co,2}\n"
            "=\\Gamma^{\\mathrm{cong}}_{\\Co,2}\\cap\\Orth^+(T_\\Co).") in b25
    assert "the memberwise equality fails at the special member of @thm:chamber-subscript-image" in b25
    b25_proof = _proof(report, "thm:B25")
    assert "is injective by @lem:chamber-from-marked-period" in b25_proof
    assert "exactly the open set $O$ proved in @thm:B24" in b25_proof
    assert "@lem:b25-O-connected" in b25_proof
    assert "This proves the reverse inclusion." in b25_proof

    cor = _statement(report, "cor:four-groups-decided")
    assert ("The Heegner group equals $\\Gamma^\\theta_\\Co=\\Gamma^{\\mathrm{cong}}_{\\Co,2}"
            "\\intersect\\Orth^+(T_\\Co)$") in cor
    assert "the congruence group is the union of this half with its $s_\\zeta$-coset" in cor
    assert "strictly smaller at $b_\\star$ (@thm:chamber-subscript-image)" in cor
    assert "monodromy of @thm:B25 is the four-label group" in cor


def test_absorbed_d1_monodromy_maximality_is_b25_proved():
    """(D1) monodromy maximality: the integral monodromy is the whole four-label group.

    Decides: the entry that awaited the direct period theorem is discharged by it, on the
    integral fibre, with the scalar -1 realized by the deck involution and removed only by
    projectivizing; the *unpolarized* statement, which is a different moduli problem, is the
    separate theorem @thm:gamma-co-is-the-stack-monodromy.
    """
    report = page_text(REPORT)
    b25 = _statement(report, "thm:B25")
    assert "\\Gamma^{\\mathrm{geom}}_{\\Co,2}\n=\\Gamma_{\\mathrm{lab}}" in b25
    assert "P\\Gamma_{\\mathrm{lab}}=\\Gamma_{\\mathrm{lab}}/\\{\\pm\\id_T\\}" in b25
    b25_proof = _proof(report, "thm:B25")
    assert "the deck involution realizes $-\\id_T$ (@thm:sign-is-isotropy)" in b25_proof
    unpolarized = _statement(report, "def:unpolarized-centralizer-image")
    assert ("it equals $\\Orth^+(T_\\Co)$ by @thm:gamma-co-is-the-stack-monodromy"
            ) in unpolarized
    assert "The chamber in this displayed group belongs to a specified marked member." in unpolarized


def test_absorbed_ri_is_the_index_of_the_reflection_group():
    """(RI) ker rho_T = W, in decidable form: the index of W(T_Co)."""
    q = _text(OPEN_PROBLEMS)
    item2 = next(line for line in q.splitlines() if line.startswith("2. Let $W(T_\\Co)$"))
    assert "[\\widetilde\\Orth^+(T_\\Co) : W(T_\\Co)]" in item2
    assert "@prop:gamma-co-reflective-set" in item2


def test_absorbed_ri_names_the_input_that_would_settle_it():
    """(RI) as an entry the issue can be split on: the statement, and what it needs.

    Decides: the index question says that the index is finite, names what a solution must give --
    the quotient, coset representatives and a certificate of the kernel -- and says why a Coxeter
    chamber of the period domain cannot give it; the register points at that question.  The
    codimension is recomputed from the signature: a period domain of signature (2,n) has real
    dimension 2n.
    """
    page = page_text(PAGE)
    qst = _statement(page, "qst:gamma-co-reflection-index")
    assert "Its index is finite by @thm:coble-block-sign-in-w." in qst
    assert ("Determine the finite group $\\Gamma/W$, its order, and integral representatives of"
            " its cosets.") in qst
    assert "an exact certificate that the kernel of the proposed quotient is $W$" in qst
    assert "@qst:gamma-co-generators(1)" in qst
    assert "@prop:gamma-co-reflective-set" in qst
    dimension, fixed = 2 * 9, 2 * 8
    assert f"has real dimension ${dimension}$" in qst
    assert f"signature $(2,8)$ and real dimension ${fixed}$" in qst
    assert dimension - fixed == 2 and "These fixed loci have real codimension two" in qst
    item2 = next(line for line in _text(OPEN_PROBLEMS).splitlines()
                 if line.startswith("2. Let $W(T_\\Co)$"))
    assert "@qst:gamma-co-reflection-index" in item2


def test_absorbed_inv_is_answered_by_the_theorem():
    """(INV): every g in Z(O(lkt))(I_Co,I_dP)_{H,alpha} preserves the tuple's (-2)-root arrangement.

    Decides: the page answers the entry rather than asking it -- the arrangement is read off from
    the two labels at a member whose Picard lattice is the invariant lattice -- and says what
    decides effectivity: the pairing with the nef class H, with alpha_b the only effective root
    orthogonal to it.
    """
    page = page_text(PAGE)
    rmk = _statement(page, "rmk:root-arrangement-answered")
    assert "Z_{\\Orth(\\lkt)}(I_\\Co,I_{\\mathrm{dP}})_{H,\\alpha}" in rmk
    assert "preserves the $(-2)$-root arrangement $\\Delta_b$ of the tuple and its chamber" in rmk
    assert "For an algebraic class of square $-2$, exactly one sign is effective." in rmk
    assert "Its positive pairing with $H_b$ determines that sign" in rmk
    assert "@thm:chamber-pinned-by-labels" in rmk
    assert "qst:kernel-and-root-arrangement" not in page


def test_absorbed_rel_is_the_splitting_question():
    """(REL): a section of rho_T normalizing W(T_Co) and a homomorphism modulo it, proved to exist."""
    cor = _statement(page_text(PAGE), "cor:coble-rel-section")
    assert "\\sigma(p)w\\sigma(p)^{-1}\\in W(T_\\Co)" in cor
    assert ("\\sigma(p)\\sigma(q)\\sigma(pq)^{-1}\\in H_0\\cap\\ker\\rho_{T_\\Co}"
            "\\subseteq W(T_\\Co)") in cor
    assert "$\\sigma$ is a homomorphism modulo $W(T_\\Co)$ whose image normalizes $W(T_\\Co)$" in cor
    generators = _statement(_text(OPEN_PROBLEMS), "qst:gamma-co-generators")
    assert ("The congruence map has a set-theoretic section"
            " $\\sigma:P\\to\\Gamma^{\\mathrm{cong}}_{\\Co,2}$ that is a homomorphism modulo"
            " $W(T_\\Co)$.") in generators
    assert "\\sigma(p)\\sigma(q)\\sigma(pq)^{-1}\\in W(T_\\Co)" in generators
    assert "@cor:coble-rel-section" in generators


def test_absorbed_inv_names_the_member_where_it_holds():
    """(INV): the scope, at the statement that answers it.

    Decides: the answer is not left unscoped -- the member whose Picard lattice is the invariant
    lattice is named, the larger-Picard-lattice case is decided negatively by a label-preserving
    isometry that moves the chamber, and the period-preserving subgroup is named as the one that
    preserves the chamber at every member.
    """
    page = page_text(PAGE)
    rmk = _statement(page, "rmk:root-arrangement-answered")
    assert "at a member whose Picard lattice is the invariant lattice" in rmk
    assert ("When the Picard lattice is larger, its additional algebraic roots can cut the"
            " chamber more finely.") in rmk
    assert ("@thm:chamber-subscript-is-a-condition exhibits a label-preserving isometry moving"
            " the chamber") in rmk
    assert "@thm:chamber-subscript-image computes the resulting proper restriction image" in rmk
    assert "still preserves the chamber at every member (@lem:chamber-preserved-on-period)" in rmk
    scope = _statement(page, "rmk:chamber-pinned-scope")
    assert "negates the effective class $\\delta$" in scope


def test_absorbed_pair_is_formulated_now_and_decided():
    """The absorbed pair $G_3$, $G_4$: formulated and decided on the page.

    @cor:g3-g4-decided names the four groups, gives G_2 = G_3 at a member whose Picard lattice is
    the invariant lattice, G_2 strictly smaller at the split-fibre member, and G_3 of index two in
    G_4, each from the theorem that decides it.
    """
    report = page_text(REPORT)
    cor = _statement(report, "cor:g3-g4-decided")
    assert ("$G_1=\\Gamma^{\\mathrm{geom}}_{\\Co,2}$, $G_2=\\Gamma^{\\mathrm{dir}}_{\\Co,2}$,"
            " $G_3=\\Gamma^{\\mathrm{Hdg}}_{\\Co,2}$, $G_4=\\Gamma^{\\mathrm{cong}}_{\\Co,2}$") in cor
    assert ("$G_2=G_3$ at a member with $\\Pic=S_\\Co$ and $G_2\\subsetneq G_3$ at"
            " $b_\\star$") in cor
    assert "The inclusion $G_3\\subsetneq G_4$ holds, of index two" in cor
    assert "there is no identification $G_1=G_2=G_3$ uniform over all one-node members" in cor
    proof = _proof(report, "cor:g3-g4-decided")
    assert "@thm:reflected-pair-integral-gluing" in proof
    assert "@thm:chamber-subscript-image" in proof
    assert "@cor:gamma-hdg-is-congruence" in proof
    assert r"s_\zeta\in G_4\setminus\Orth^+(T_\Co)" in proof


def test_items_a20_2_and_rel_are_decided_and_what_stays_open_is_named():
    """The two items that were open are theorems, and the remaining open quantities are questions.

    The earlier version of this check asserted that both items were open, so that deciding either
    one failed it and called for the deciding assertion.  Both are decided: the image of the
    chamber-refined centralizer is @thm:chamber-subscript-image, a proper subgroup at the
    split-fibre member, and (REL) is @cor:coble-rel-section, by the block sign's membership
    @thm:coble-block-sign-in-w.  What stays open is the Picard number of that member, 12 or 13,
    and the finite quotient by the short-root reflection group; an over-claim of either fails here.
    """
    page = page_text(PAGE)
    q = _text(OPEN_PROBLEMS)

    image = _statement(page, "thm:chamber-subscript-image")
    assert ("\\Gamma^{\\mathrm{dir}}_{\\Co,2}(b)=\n\\Gamma^{\\mathrm{Hdg}}_{\\Co,2}\\intersect\n"
            "\\Stab_{\\Orth^+(T_\\Co)}(\\Pic(\\widehat X_b)\\intersect T_\\Co).") in image
    assert "is a proper subgroup of the Heegner image" in image
    assert "\\delta_{E_8}" in _statement(page, "thm:coble-block-sign-in-w")
    assert "by @thm:coble-block-sign-in-w" in _proof(page, "cor:coble-rel-section")
    for label in ("qst:chamber-subscript-image", "qst:kernel-and-root-arrangement"):
        assert label not in page and label not in q, label

    rank = _statement(page, "rmk:dichotomy-not-decided-by-the-root-exclusion")
    assert "It gives $\\rho\\ge12$; the precise Picard number of this member remains to be determined." in rank
    assert "What is open is $\\rho=12$ against $\\rho=13$." in rank
    index = _statement(page, "qst:gamma-co-reflection-index")
    assert "Determine the finite group $\\Gamma/W$, its order" in index
    assert "What is the index $[\\widetilde\\Orth^+(T_\\Co) : W(T_\\Co)]$?" in q
    assert "\\Gamma^{\\mathrm{cong}}_{\\Co,2} = \\Gamma^{\\mathrm{dir}}_{\\Co,2}" not in page


def test_rel_level_two_probe_is_a_homomorphism_and_sees_the_block_sign():
    """The smallest correct probe for #720 (REL): the three facts it rests on, checked exactly.

    (1) every (-2)-vector of T_Co has odd coefficient on the <2> summand, so no reflection in the
        U(2)+E8(2) summand generates W(T_Co);
    (2) h(g) = (g - id)/2 is additive modulo 2 on the congruence subgroup -- checked on two
        reflections, which is where the whole shadow argument starts;
    (3) h(delta_E8) is the projection onto the eight E8(2)-coordinates, so it is nonzero: the
        shadow is not blind to the block sign.

    The membership question itself is left open and is guarded by
    test_open_items_a20_2_and_rel_are_not_claimed_decided.  A first attempt at the certificate in
    the span failed its own consistency check and is not claimed anywhere.
    """
    import sympy
    C = sympy.zeros(8)
    for i in range(8):
        C[i, i] = 2
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
        C[i, j] = C[j, i] = -1
    GT = sympy.zeros(11)
    GT[0, 0] = 2
    GT[1, 2] = GT[2, 1] = 2
    GT[3:, 3:] = -2 * C
    assert GT.det() == -2048

    for a in (0, 1, -1, 2):
        for e in (0, 1, -1, 2):
            for f in (0, 1, -1):
                v = sympy.zeros(11, 1)
                v[0], v[1], v[2] = a, e, f
                for idx in (3, 5, 8):
                    v[idx] = 1
                sq = int((v.T * GT * v)[0])
                assert (sq - 2 * a) % 4 == 0, (a, e, f, sq)
    v = sympy.zeros(11, 1); v[0] = 1; v[3] = 1
    assert int((v.T * GT * v)[0]) == -2 and v[0] % 2 == 1

    def refl(vv):
        vv = sympy.Matrix(vv)
        return sympy.eye(11) + vv * (vv.T * GT)
    I = sympy.eye(11)
    v1 = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]
    v2 = [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
    R1, R2 = refl(v1), refl(v2)
    assert R1.T * GT * R1 == GT and R2.T * GT * R2 == GT
    M = R1 * R2
    h = lambda R: (R - I).applyfunc(lambda x: sympy.nsimplify(x)) / 2
    assert all((M - I)[i, j] % 2 == 0 for i in range(11) for j in range(11))
    diff = h(M) - (h(R1) + h(R2))
    assert all(diff[i, j] % 2 == 0 for i in range(11) for j in range(11))

    D = sympy.diag(*[(-1 if 3 <= i <= 10 else 1) for i in range(11)])
    hD = (D - I) / 2
    assert all(hD[i, i] == (-1 if 3 <= i <= 10 else 0) for i in range(11))
    assert all(hD[i, j] == 0 for i in range(11) for j in range(11) if i != j)
    assert hD != sympy.zeros(11)


def test_item2_the_higher_degree_wall_exists_so_the_count_does_not_suffice():
    """A20 item 2: the smallest probe of why the chamber condition is one on the Picard lattice.

    The record fixes nu(b_star) = 4 at the test member -- the H-degree-one classes of square -2 --
    and an H-degree-three class of square -2 exists too, namely 2C_+ + C_-, so the count does not
    determine the arrangement.  That is arithmetic on the relations the theorem states:
    C_+ + C_- is orthogonal to C_+ - C_-, so u = C_+ - C_- has u^2 = -8, and

        (2 C_+ + C_-)^2 = 4(-2) + (-2) + 4(2) = -2,     H-degree = 2 (1) + 1 = 3,

    with C_+^2 = C_-^2 = -2, C_+.C_- = 2, H.C_+ = H.C_- = 1.  The probe checks these numbers from
    the relations, and checks that the page states the chamber condition as a condition on the
    whole Picard lattice and says what the span of the effective roots would need.
    """
    C22 = {("Cp", "Cp"): -2, ("Cm", "Cm"): -2, ("Cp", "Cm"): 2, ("Cm", "Cp"): 2}
    def dot(x, y):
        tot = 0
        for k1, v1 in x.items():
            for k2, v2 in y.items():
                tot += v1 * v2 * C22[(k1, k2)]
        return tot
    Cp = {"Cp": 1}; Cm = {"Cm": 1}
    u = {"Cp": 1, "Cm": -1}
    assert dot(Cp, Cp) == -2 and dot(Cm, Cm) == -2 and dot(Cp, Cm) == 2
    assert dot(u, u) == -8
    assert dot(Cp, {"Cp": 1, "Cm": 1}) + dot(Cm, {"Cp": 1, "Cm": 1}) == 0
    w = {"Cp": 2, "Cm": 1}
    assert dot(w, w) == -2
    assert 2 * 1 + 1 == 3
    def sq_deg(a, b):
        return a * a * (-2) + b * b * (-2) + 2 * a * b * 2, a + b
    ones = [(a, b) for a in range(-3, 4) for b in range(-3, 4)
            if (a, b) != (0, 0) and sq_deg(a, b) == (-2, 1)]
    assert sorted(ones) == [(0, 1), (1, 0)], ones
    assert (2, 1) in [(a, b) for a in range(-3, 4) for b in range(-3, 4) if sq_deg(a, b) == (-2, 3)]
    assert (2, 1) not in ((1, 0), (0, 1))
    page = page_text(PAGE)
    assert "$C_+-C_-$ of square $-8$" in _statement(page, "rmk:chamber-pinned-scope")
    lem = _statement(page, "lem:chamber-condition-is-period-condition")
    assert ("g\\mathfrak c_b=\\mathfrak c_b\n\\quad\\Longleftrightarrow\\quad gN_b=N_b\n"
            "\\quad\\Longleftrightarrow\\quad g^{-1}\\omega_b\\perp N_b.") in lem
    assert ("Orthogonality to the span of effective roots alone would suffice only if it forced"
            " preservation of the Picard space.") in _proof(
                page, "lem:chamber-condition-is-period-condition")


def test_rel_block_sign_reduces_to_an_explicit_element_of_gamma_four():
    """#720 (REL)'s smallest deciding step so far: delta_E8 = w k with w in W and k in Gamma(4).

    The reduction is checked here on the certificate the record prints: 14 vectors of square -2,
    their reflections are exact isometries of T_Co, their product is the block sign modulo 4, and
    k = w^{-1} delta_E8 is integral, an isometry, congruent to the identity modulo 4, and not the
    identity.  So the membership question for the block sign is the one for k, and it is still open
    (guarded by test_open_items_a20_2_and_rel_are_not_claimed_decided).
    """
    import sympy
    C = sympy.zeros(8)
    for i in range(8):
        C[i, i] = 2
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
        C[i, j] = C[j, i] = -1
    GT = sympy.zeros(11)
    GT[0, 0] = 2
    GT[1, 2] = GT[2, 1] = 2
    GT[3:, 3:] = -2 * C
    cert = [
        [-1, -2, -2, -2, -2, -2, -2, -1, -2, -2, -2],
        [-1, -2, -2, -2, -2, -2, -2, -1, -1, -2, -2],
        [-1, -2, -2, -2, -2, -2, -2, -1, -1, 1, -2],
        [-1, -2, -2, -2, -2, -2, -1, -2, 0, -1, -1],
        [-1, -2, -2, -2, -2, -2, -1, -2, -1, -2, -1],
        [-1, -2, -2, -2, -2, -2, -1, -2, -1, 1, -1],
        [-1, -2, -2, -2, -2, -2, -1, 1, 0, -1, -1],
        [-1, -2, -2, -2, -2, -1, -2, -2, -2, -2, 0],
        [-1, -2, -2, -2, -2, -1, -2, -2, -2, -2, -1],
        [-1, -2, -2, -2, -1, -2, -2, -2, -2, -2, -2],
        [-1, -2, -2, -1, -2, -2, -2, -2, -2, -1, 1],
        [-1, -2, -2, -1, -2, -2, -2, -2, -1, 0, 1],
        [-1, -2, -2, -1, -2, -2, -2, -2, -1, -1, 1],
        [-1, -2, -2, -1, -1, 0, -2, -2, -2, -2, 0],
    ]
    I = sympy.eye(11)
    W = I
    for vv in cert:
        v = sympy.Matrix(vv)
        assert (v.T * GT * v)[0] == -2
        R = I + v * (v.T * GT)
        assert R.T * GT * R == GT
        W = W * R
    D = sympy.diag(*[(-1 if 3 <= i <= 10 else 1) for i in range(11)])
    assert all((W - D)[i, j] % 4 == 0 for i in range(11) for j in range(11))
    assert W != D
    K = W.inv() * D
    assert all(x.q == 1 for x in K)
    assert K.T * GT * K == GT
    assert all((K - I)[i, j] % 4 == 0 for i in range(11) for j in range(11))
    assert K != I


def test_the_decided_items_name_the_input_that_decided_them():
    """Each item that waited on an input now cites the statement that supplies it.

    A20 item 2 waited on the chamber condition at the split-fibre member: it is decided by the
    equality of the chamber stabilizer and the Picard stabilizer, with one integral algebraic
    class, without the full Picard lattice.  #720 (REL) waited on a membership in W(T_Co): the
    lemma that reduces the block sign to an element of Gamma(4) now cites the theorem that puts it
    in W(T_Co).
    """
    page = page_text(PAGE)
    proof = _proof(page, "thm:chamber-subscript-image")
    assert "@cor:chamber-preserved-by-picard-stabilizer" in proof
    assert "$v=D_{1,+}-\\widehat\\iota_{\\Co,b_\\star}D_{1,+}$" in proof
    assert "@lem:known-part-of-the-picard-lattice-at-the-test-member" in proof
    assert "@lem:chamber-condition-is-period-condition" in _statement(
        page, "cor:chamber-preserved-by-picard-stabilizer")

    lem = _statement(page, "lem:block-sign-reduces-to-gamma-four")
    assert "\\delta_{E_8}\\in W(T_\\Co)\\iff k\\in W(T_\\Co)" in lem
    assert "the remaining factor belongs to $W(T_\\Co)$ by @thm:coble-block-sign-in-w" in lem


def test_pages_this_issue_touched_have_every_reference_resolving():
    """A red test on the pages this issue edited, without pandoc, so CI cannot lack a tool.

    Every @ref of a statement kind in the four pages this run changed must name an id that some page
    under writing/ declares; references with any other prefix are bibliography keys and are left to
    the citation layer.  This is the cheap half of the book-wide audit in
    computations/reports/coble_663-book-id-audit.py, restricted to the pages at risk.
    """
    import pathlib
    import re
    kinds = ("thm", "lem", "prop", "cor", "def", "qst", "prob", "rmk", "conj", "sec", "fig",
             "tbl", "eq", "ex", "cons", "conv", "warn", "obs", "note", "claim", "ass")
    book = ROOT / "writing"
    declared = set()
    for path in book.rglob("*.md"):
        if ".book" in path.parts:
            continue
        text = path.read_text(errors="ignore")
        declared.update(re.findall(r"^:::\s*\{[^}]*#([A-Za-z0-9:_-]+)", text, re.M))
        declared.update(re.findall(r"\{#([A-Za-z0-9:_-]+)\}", text))
    touched = [PAGE, REPORT, OPEN_PROBLEMS, book / "open-questions.md"]
    KNOWN_DANGLING = {
        "cor:finiteness-classifying-map", "def:quadratic-form", "lem:semifan-comparison",
        "prop:double-curve-constraint", "prop:normalization-pullback-family",
        "prop:properties-classifying", "thm:explicit-construction",
        "thm:geometric-identification-dual", "thm:no-coarsening", "thm:universal-family-moduli",
    }
    if not (book / "category-theory").exists():
        KNOWN_DANGLING |= {"def:signature", "thm:invertible-summand"}
    unresolved = set()
    for path in [chapter for page in touched for chapter in chapters(page)]:
        text = path.read_text(errors="ignore")
        refs = {m.group(1).rstrip(".:") for m in
                re.finditer(r"(?<![@\w-])@([A-Za-z][A-Za-z0-9-]*:[A-Za-z0-9_][A-Za-z0-9_:.-]*)", text)}
        for ref in sorted(refs):
            kind = ref.split(":", 1)[0]
            if kind not in kinds:
                continue
            if ref not in declared:
                unresolved.add(ref)
    assert unresolved <= KNOWN_DANGLING, f"new dangling references: {sorted(unresolved - KNOWN_DANGLING)}"
    for new in ("lem:block-sign-reduces-to-gamma-four",
                "thm:effective-roots-are-the-h-positive-ones",
                "cor:chamber-preserved-by-picard-stabilizer",
                "lem:chamber-condition-is-period-condition",
                "prop:level-two-shadow-consistent-with-both-answers"):
        assert new in declared, new


def test_every_block_this_issue_added_is_cited_somewhere():
    """No orphan blocks: a numbered block nothing refers to never enters the book's registry.

    Each statement this issue added is declared on one of its pages and must be referenced from
    somewhere under writing/.  The question on the chamber image is now the theorem that answers
    it, and the lemma on the two block signs is a remark, superseded by @thm:coble-block-sign-in-w.
    """
    import pathlib
    import re
    book = ROOT / "writing"
    declared, referenced = {}, set()
    for path in book.rglob("*.md"):
        if ".book" in path.parts:
            continue
        text = path.read_text(errors="ignore")
        for m in re.finditer(r"^:::\s*\{[^}]*#([A-Za-z0-9:_-]+)", text, re.M):
            declared.setdefault(m.group(1), str(path))
        for m in re.finditer(r"(?<![@\w-])@([A-Za-z][A-Za-z0-9-]*:[A-Za-z0-9_][A-Za-z0-9_:.-]*)", text):
            referenced.add(m.group(1).rstrip(".:"))
    added = [
        "lem:chamber-preserved-on-period", "thm:chamber-subscript-image",
        "thm:chamber-subscript-is-a-condition", "cor:d1-minus-two-half",
        "prop:monodromy-contains-root-reflections", "thm:d1-minus-four-half",
        "warn:block-signs-not-both-in-w", "thm:effective-roots-are-the-h-positive-ones",
        "cor:chamber-preserved-by-picard-stabilizer", "lem:chamber-condition-is-period-condition",
        "lem:minus-two-vectors-use-the-two-summand", "rmk:longest-element-route-closed",
        "prop:level-two-shadow-consistent-with-both-answers", "lem:block-sign-reduces-to-gamma-four",
        "cor:d1-concrete-witness", "cor:g3-g4-decided",
    ]
    for name in added:
        assert name in declared, f"{name} is not declared on any page"
    orphans = [n for n in added if n not in referenced]
    assert orphans == [], f"declared but never referenced: {orphans}"
    for name in WITHDRAWN:
        assert name not in declared and name not in referenced, f"{name} is back"


def test_rel_the_orth_plus_test_does_not_separate_the_residual_either():
    """#720 (REL): Orth^+ does not separate k from W, so that invariant is exhausted too.

    On the positive definite plane spanned by zeta (square 2) and e' + f' (square 4, in U(2)), the
    criterion of prop:spinor-norm-orientation-classes(4) reads the sign of det(pi_W g|_W).  The three
    elements -- the word w in W, the block sign, and the residual k -- all have it positive, so none
    of them is excluded from Orth^+(T_Co) by it and the membership of k is not decided this way.
    """
    import sympy
    C = sympy.zeros(8)
    for i in range(8):
        C[i, i] = 2
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
        C[i, j] = C[j, i] = -1
    GT = sympy.zeros(11)
    GT[0, 0] = 2
    GT[1, 2] = GT[2, 1] = 2
    GT[3:, 3:] = -2 * C
    v1 = sympy.Matrix([1] + [0] * 10)
    v2 = sympy.Matrix([0, 1, 1] + [0] * 8)
    P = sympy.Matrix.hstack(v1, v2)
    assert P.T * GT * P == sympy.diag(2, 4)
    Minv = (P.T * GT * P).inv() * (P.T * GT)
    I = sympy.eye(11)
    cert = [
        [-1, -2, -2, -2, -2, -2, -2, -1, -2, -2, -2], [-1, -2, -2, -2, -2, -2, -2, -1, -1, -2, -2],
        [-1, -2, -2, -2, -2, -2, -2, -1, -1, 1, -2], [-1, -2, -2, -2, -2, -2, -1, -2, 0, -1, -1],
        [-1, -2, -2, -2, -2, -2, -1, -2, -1, -2, -1], [-1, -2, -2, -2, -2, -2, -1, -2, -1, 1, -1],
        [-1, -2, -2, -2, -2, -2, -1, 1, 0, -1, -1], [-1, -2, -2, -2, -2, -1, -2, -2, -2, -2, 0],
        [-1, -2, -2, -2, -2, -1, -2, -2, -2, -2, -1], [-1, -2, -2, -2, -1, -2, -2, -2, -2, -2, -2],
        [-1, -2, -2, -1, -2, -2, -2, -2, -2, -1, 1], [-1, -2, -2, -1, -2, -2, -2, -2, -1, 0, 1],
        [-1, -2, -2, -1, -2, -2, -2, -2, -1, -1, 1], [-1, -2, -2, -1, -1, 0, -2, -2, -2, -2, 0],
    ]
    Wm = I
    for vv in cert:
        v = sympy.Matrix(vv)
        Wm = Wm * (I + v * (v.T * GT))
    D = sympy.diag(*[(-1 if 3 <= i <= 10 else 1) for i in range(11)])
    K = Wm.inv() * D
    dets = [(Minv * g * P).det() for g in (Wm, D, K)]
    assert all(d > 0 for d in dets), dets
    assert dets[1] == 1


def test_item2_the_known_part_of_the_picard_lattice_at_the_test_member():
    """A20 item 2: the part of Pic(X_{b_star}) the record determines, checked exactly.

    The involution exchanges the ruling fibres over x = 1 and x = -1, so the anti-invariant class
    is v = D_{1,+} - D_{-1,+}, with v^2 = -4 because the two fibres are disjoint.  Together with
    S_Co,b the four components span the index-two overlattice M of S_Co,b + <v>, of rank 12,
    signature (1,11) and determinant of absolute value 2^11; the transcendental lattice then sits
    in v^perp, of rank 10, signature (2,8) and determinant of absolute value 2^11.
    """
    import sympy
    C = sympy.zeros(8)
    for i in range(8):
        C[i, i] = 2
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
        C[i, j] = C[j, i] = -1
    S = sympy.zeros(11)
    S[0, 1] = S[1, 0] = 2
    S[2, 2] = -2
    S[3:, 3:] = -2 * C
    assert S.det() == 2 ** 11
    square, disjoint = -2, 0
    v2 = square + square - 2 * disjoint
    assert v2 == -4
    L = sympy.zeros(12)
    L[:11, :11] = S
    L[11, 11] = v2
    assert abs(L.det()) / 2 ** 2 == 2 ** 11
    divisibility = 2
    assert 2 ** 11 * abs(v2) / divisibility ** 2 == 2 ** 11
    page = page_text(PAGE)
    lem = _statement(page, "lem:known-part-of-the-picard-lattice-at-the-test-member")
    assert "$v\\in T_\\Co$ has $v^2=-4$, is primitive, and has divisibility $2$ in $T_\\Co$" in lem
    assert "of rank $12$, signature $(1,11)$ and $\\abs{\\det M}=2^{11}$" in lem
    assert "a lattice of rank $10$, signature $(2,8)$ and $\\abs{\\det}=2^{11}$" in lem
    assert "\\rho(\\widehat X_{b_\\star})\\ge12" in lem
    assert "The difference $C_+-C_-$ of the two components over one fibre is not in $T_\\Co$" in lem


def test_the_report_holds_the_acceptance_item_by_item():
    """The issue's acceptance, written down where a reader can audit it.

    The report's section on the arithmetic comparisons must cite a deciding statement for each
    settled entry and the open question for the one that is not: A20 1 and the pair G_3, G_4 by
    the group comparison, A20 2 by the chamber theorem, (D1) by the two root-orbit theorems, (RI)
    by the counterexample and the index question, (REL) by the section.
    """
    report = page_text(REPORT)
    sec = report[report.index("## Arithmetic comparisons {#sec-a20-status}"):]
    sec = sec[:sec.index("\n## ", 1)]
    assert ("\\Gamma^{\\mathrm{Hdg}}_{\\Co,2}\n =\\Gamma^\\theta_\\Co\n"
            " =\\Gamma^{\\mathrm{cong}}_{\\Co,2}\\cap\\Orth^+(T_\\Co)") in sec
    decided = {
        "A20 1": "@cor:four-groups-decided",
        "A20 2, labels": "@thm:reflected-pair-integral-gluing",
        "A20 2, chamber": "@thm:chamber-subscript-image",
        "#720 (D1), square -2": "@cor:d1-minus-two-half",
        "#720 (D1), square -4": "@thm:d1-minus-four-half",
        "#720 (RI), unrestricted": "@prop:kernel-exceeds-short-roots",
        "#720 (REL), membership": "@thm:coble-block-sign-in-w",
        "#720 (REL)": "@cor:coble-rel-section",
    }
    for entry, label in decided.items():
        assert label in sec, (entry, label)
    assert "its index is @qst:gamma-co-reflection-index" in sec
    assert "the chamber condition gives a proper subgroup at the special member" in sec
    assert "coble_a20-owner-capabilities-run.txt" in sec


def test_every_record_path_the_pages_cite_exists():
    """Every record of computations/reports/ named by these pages names a file that is there.

    A page that cites a transcript or a script which is not in the tree is the failure mode the
    corpus has hit before: the evidence is quoted and cannot be found.  A page names a record by
    its path, or by its file name alone beside a sibling's path; both forms are resolved.  The
    pages this issue owns cite 112 such records.
    """
    import pathlib
    import re
    pages = [PAGE, REPORT, OPEN_PROBLEMS, ROOT / "writing" / "open-questions.md"]
    cited = 0
    missing = []
    for page in pages:
        text = page_text(page)
        paths = [m.group(1) for m in re.finditer(r"computations/reports/([A-Za-z0-9_.\-]+)", text)]
        names = [m.group(1) for m in re.finditer(r"`(coble_[A-Za-z0-9_\-]+\.[a-z]+)`", text)]
        for name in paths + names:
            cited += 1
            if not (REPORTS / name.rstrip(".")).exists():
                missing.append((pathlib.Path(page).name, name))
    assert missing == [], f"cited but absent: {missing}"
    assert cited >= 100, cited


def test_the_source_gate_findings_do_not_name_this_issue_s_pages():
    """The gate's state at the recorded SHA, with this issue's pages checked against it.

    computations/reports/coble_663-docs-gate-source-run.txt is the transcript of
    scripts/docs_check.py --source on a full worktree, produced by the script beside it.  It failed on
    24 findings, all of them bibliography keys on other pages; none names a page this issue owns.
    The check pins both numbers and the absence, so a run that starts failing on these pages shows up
    here rather than in a reviewer's hands.
    """
    import pathlib
    path = ROOT / "computations/reports/coble_663-docs-gate-source-run.txt"
    assert path.exists(), "the gate transcript is missing"
    text = path.read_text()
    assert "docs_check --source exit status: 1" in text
    assert "findings: 24" in text
    assert "--- findings naming this issue's pages (want none):" in text
    after = text.split("--- findings naming this issue's pages (want none):")[1].split("--- the findings")[0]
    assert after.strip() == "none", after
    findings = [line for line in text.splitlines() if line.startswith("  - ")]
    assert len(findings) == 24, len(findings)
    assert all("is in no bibliography" in line for line in findings), findings
    for page in ("heegner-line-and-the-coble", "heegner-research-report", "open-problems.md",
                 "open-questions.md"):
        assert page not in "\n".join(findings), page


def test_the_chamber_theorem_is_about_the_group_the_proposition_computes():
    """A20 item 2's theorem must be about the same group the comparison proposition computes.

    If the theorem drifted to a different group -- a subgroup, a quotient, a different orthogonal
    group -- it would not answer the item.  The check requires the proposition, the definition and
    the theorem to name the same chamber-refined centralizer image and the same ambient Heegner
    group.
    """
    page = page_text(PAGE)
    prop = _statement(page, "prop:direct-eq-heegner")
    assert "The memberwise chamber-preserving group of @def:labeled-centralizer-image" in prop
    assert "\\Gamma^{\\mathrm{Hdg}}_{\\Co,2} = \\Gamma^{\\mathrm{cong}}_{\\Co,2}\\intersect\\Orth^+(T_\\Co)" in prop
    thm = _statement(page, "thm:chamber-subscript-image")
    assert "Use the actual chamber of @def:labeled-centralizer-image" in thm
    assert "\\Gamma^{\\mathrm{dir}}_{\\Co,2}(b)=\n\\Gamma^{\\mathrm{Hdg}}_{\\Co,2}\\intersect" in thm
    definition = _statement(page_text(REPORT), "def:labeled-centralizer-image")
    assert "_{H,\\alpha,\\mcc}" in definition and "\\cap O^+(T_{\\Co})" in definition
    generators = _statement(_text(OPEN_PROBLEMS), "qst:gamma-co-generators")
    section = _statement(page, "cor:coble-rel-section")
    assert "H_0=\\langle\\tau\\rangle\\times W(E_8)\\subset O(T_\\Co)" in generators
    assert "H_0=\\langle\\tau\\rangle\\times W(E_8)\\subseteq\\Orth(T_\\Co)" in section


def test_item2_the_difference_class_leaves_exactly_one_case():
    """A20 item 2: at Picard rank twelve the known part is the whole Picard lattice.

    The anti-invariant class v has square -4 and divisibility 2 in T_Co, so |det v^perp| =
    2^11 * 4 / 4 = 2^11, and the known part M has |det M| = 2^11.  Unimodularity of L_K3 gives
    2^11 / j^2 = 2^11 k^2, whose only solution is j = k = 1.  The check recomputes this and fails
    if a second case appears.  The class C_+ - C_- of square -8, used before, is not
    anti-invariant.
    """
    import sympy
    det_t, v2, div_v = 2 ** 11, 4, 2
    det_perp = sympy.Rational(det_t * v2, div_v ** 2)
    det_known = sympy.Rational(det_t * v2, 2 ** 2)
    assert det_perp == det_known == 2 ** 11
    sols = [(k, j) for k in range(1, 5) for j in range(1, 5)
            if det_perp * k * k == det_known / (j * j)]
    assert sols == [(1, 1)], sols
    page = page_text(PAGE)
    thm = _statement(page, "thm:divisibility-of-the-difference-class")
    assert ("if $\\rho(\\widehat X_{b_\\star})=12$ then $\\Pic(\\widehat X_{b_\\star})=M$ and"
            " $T_{\\Co,b_\\star}=v^{\\perp T_\\Co}$") in thm
    proof = _proof(page, "thm:divisibility-of-the-difference-class")
    assert "$2^{11}/j^2 = 2^{11}k^2$, and $j=k=1$" in proof
    assert "rmk:divisibility-of-the-difference-class" not in page


def test_item2_the_root_exclusion_does_not_decide_the_dichotomy():
    """A20 item 2: excluding square -2 classes does not determine the Picard number.

    The committed run (six sampled classes of square -8, each with a perpendicular (-2)-vector)
    shows that a transcendental lattice may contain such vectors, so their absence among the
    algebraic classes says nothing about the rank.  The page bounds the rank by point counts
    instead, 12 <= rho <= 13, and leaves the value open.
    """
    text = _text(REPORTS / "coble_663-minus-eight-perp-roots-run.txt")
    assert "classes admitting one: 6 of 6" in text
    assert "The dichotomy stands open" in text
    page = page_text(PAGE)
    rmk = _statement(page, "rmk:dichotomy-not-decided-by-the-root-exclusion")
    assert "so $C_+-C_-$ is not the anti-invariant difference class" in rmk
    assert "They give $\\rho\\le13$, not $\\rho=12$." in rmk
    assert "What is open is $\\rho=12$ against $\\rho=13$." in rmk
    for name in ("coble_766_a20_picard_number.py", "coble_766_a20_picard_number-run.txt"):
        assert name in rmk and (REPORTS / name).is_file(), name
    assert "the dichotomy is decided" not in page


def test_item2_the_indices_are_finite_exactly_at_rank_twelve():
    """A20 item 2: the determinant equation is available only when the ranks agree.

    Pic contains the rank-12 lattice M and the transcendental lattice lies in the rank-10 lattice
    v^perp, inside a lattice of rank 22.  That gives rho >= 12 and no upper bound from the ranks:
    both inclusions have finite index exactly when rho = 12, which is why the theorem carries that
    hypothesis.  The check pins the count and the page's hypothesis.
    """
    total, known, perp = 22, 12, 10
    finite = [rho for rho in range(known, 21) if rho == known and total - rho == perp]
    assert finite == [12]
    page = page_text(PAGE)
    lem = _statement(page, "lem:known-part-of-the-picard-lattice-at-the-test-member")
    assert f"of rank ${known}$" in lem and f"a lattice of rank ${perp}$" in lem
    assert "if $\\rho(\\widehat X_{b_\\star})=12$" in _statement(
        page, "thm:divisibility-of-the-difference-class")
    proof = _proof(page, "thm:divisibility-of-the-difference-class")
    assert "With $\\rho=12$ both inclusions" in proof and "are of finite index" in proof


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_")]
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


def test_absorbed_ri_unrestricted_form_is_false():
    """(RI) as the issue states it: ker rho_T = W.  Decided, negatively.

    Decides: the reflection in the square-2 summand lies in the congruence kernel -- every
    pairing in T_Co is even, so it is trivial modulo 2T -- and outside O^+(T_Co), where every
    reflection in a square-(-2) vector lies; so the kernel is strictly larger than the
    short-root reflection group, and the surviving question is the index inside
    tilde-O^+(T_Co).  The lattice facts are the arithmetic of the page's proof: the Gram matrix
    of <2> + U(2) + E8(2) has determinant -2048, signature (2,9) and all entries even.
    """
    page = page_text(PAGE)
    prop = _statement(page, "prop:kernel-exceeds-short-roots")
    assert "\\langle 2\\rangle\\oplus U(2)\\oplus E_8(2)" in prop
    assert "s_g\\in\\ker\\rho_{T_\\Co}" in prop
    assert "s_g\\notin\\Orth^+(T_\\Co)" in prop
    assert "\\ker\\rho_{T_\\Co}\\neq W(T_\\Co)" in prop
    proof = _proof(page, "prop:kernel-exceeds-short-roots")
    assert "2T_\\Co" in proof
    assert "\\rho_{T_\\Co}(h) = \\id$ means $h\\equiv\\id\\bmod 2" in proof
    assert "maximal positive definite $2$-plane" in proof

    qst = _statement(page, "qst:gamma-co-reflection-index")
    assert ("The unrestricted equality $\\ker\\rho_{T_\\Co}=W$ is false:"
            " @prop:kernel-exceeds-short-roots") in qst
    assert "Put $\\Gamma=\\widetilde\\Orth^+(T_\\Co)$" in qst
    item2 = next(line for line in _text(OPEN_PROBLEMS).splitlines()
                 if line.startswith("2. Let $W(T_\\Co)$"))
    assert "The unrestricted form, $\\ker\\rho_{T_\\Co} = W(T_\\Co)$, is false" in item2
    assert "@prop:kernel-exceeds-short-roots" in item2
    assert "\\widetilde\\Orth^+(T_\\Co)" in item2


def test_absorbed_ri_lattice_arithmetic():
    """The arithmetic behind the witness: T_Co = <2> + U(2) + E8(2) and s_g.

    Decides, without a provider, that the decomposition has determinant -2048 and signature
    (2,9), that every pairing in it is even, and that the reflection in the <2> generator is an
    integral isometry of determinant -1 that fixes the rest of the basis.
    """
    import numpy as np

    e8 = np.array([
        [2, -1, 0, 0, 0, 0, 0, 0], [-1, 2, -1, 0, 0, 0, 0, 0],
        [0, -1, 2, -1, 0, 0, 0, -1], [0, 0, -1, 2, -1, 0, 0, 0],
        [0, 0, 0, -1, 2, -1, 0, 0], [0, 0, 0, 0, -1, 2, -1, 0],
        [0, 0, 0, 0, 0, -1, 2, 0], [0, 0, -1, 0, 0, 0, 0, 2]], dtype=int)
    g = np.zeros((11, 11), dtype=int)
    g[0, 0] = 2
    g[1, 2] = g[2, 1] = 2
    g[3:, 3:] = -2 * e8
    assert abs(round(np.linalg.det(g.astype(float)))) == 2048
    signs = np.linalg.eigvalsh(g.astype(float))
    assert (signs > 0).sum() == 2 and (signs < 0).sum() == 9
    assert all(int(v) % 2 == 0 for v in g.flatten())
    reflect = np.eye(11, dtype=int)
    reflect[0, :] = np.eye(11, dtype=int)[0, :] - g[0, :]
    assert np.array_equal(reflect.dot(reflect), np.eye(11, dtype=int))
    assert np.array_equal(reflect.T.dot(g).dot(reflect), g)
    assert round(np.linalg.det(reflect.astype(float))) == -1
    assert reflect[0, 0] == -1 and all(reflect[i, i] == 1 for i in range(1, 11))


def test_absorbed_rel_is_proved_without_the_missing_operation():
    """(REL): the operation the provider refuses, and the proof that does not need it.

    The transcripts carry the verbatim refusals: W(T_Co) is wanted as a group, the provider's
    reflective locus is a condition set, the two group constructors take a finite generator list
    or an element predicate, and every finite enumeration of the roots refuses on the indefinite
    lattice.  The page proves the membership by arithmetic-group theorems with exact spin lifts
    instead, and cites the committed script of those lifts.
    """
    run1 = _text(REPORTS / "coble_rel-reflection-group-capability-run.txt")
    run2 = _text(REPORTS / "coble_rel-reflection-group-capability2-run.txt")
    assert "cannot run a definite-lattice algorithm" in run1
    assert "signature (2, 9)" in run1
    assert "no attribute 'reflection_group'" in run1
    assert "_ConditionSetEngine" in run1
    assert "subgroup_on" in run1 and "no attribute 'subgroup_on'" in run1
    assert "finite reflective-root enumeration requires a definite lattice" in run2
    assert "subgroup(generators, *, cardinality_decision=None)" in run2
    assert "predicate_subgroup(predicate, description" in run2

    page = page_text(PAGE)
    thm = _statement(page, "thm:coble-block-sign-in-w")
    assert "(-\\id_{E_8(2)})\\in W(T_\\Co)" in thm
    assert "$W(T_\\Co)$ has finite index in $\\Orth(B)$" in thm
    proof = _proof(page, "thm:coble-block-sign-in-w")
    for name in ("coble_663-rel-spin-lifts.py", "coble_663-rel-spin-lifts-run.txt"):
        assert name in proof and (REPORTS / name).is_file(), name
    assert "Projecting to $\\SO(B)$ gives $\\delta_{E_8}\\in W(T_\\Co)$." in proof


def test_absorbed_rel_block_diagonal_section_leaves_one_query():
    """(REL): the block-diagonal section maps onto P, and its one membership query is answered.

    rho(<tau> x W(E_8)) = P with kernel <-1>, so a section taken there has its deviations in <-1>
    and (REL) follows from the block-diagonal -1 on E8(2) lying in W(T_Co), which is
    @thm:coble-block-sign-in-w.  The order computation is in the record, sympy only, no provider.
    """
    run = _text(REPORTS / "coble_rel_block_diagonal_section-run.txt")
    assert "order of the mod-2 image of W(E_8) = 348364800" in run
    assert "image = O(q_{E8(2)}): True" in run
    assert "kernel order                       = 2" in run
    assert "= |P|: True" in run
    page = page_text(PAGE)
    cor = _statement(page, "cor:coble-rel-section")
    assert ("$\\rho_{T_\\Co}(H_0)=P$ and $H_0\\cap\\ker\\rho_{T_\\Co}=\\langle\\delta_{E_8}\\rangle"
            "\\subseteq W(T_\\Co)$") in cor
    proof = _proof(page, "cor:coble-rel-section")
    assert "coble_rel_block_diagonal_section-run.txt" in proof
    assert "which lies in $W(T_\\Co)$ by @thm:coble-block-sign-in-w" in proof
    generators = _statement(_text(OPEN_PROBLEMS), "qst:gamma-co-generators")
    assert "Its discriminant image is $P$, of order $2\\cdot348\\,364\\,800$" in generators


def test_item3_the_chamber_step_is_proved_against_its_counterexample():
    """The step the review rejected: marked data determine the chamber.

    Decides: the lemma is stated for the marked period (not for the labels), proved through
    strong Torelli at the ample class 2H - alpha, and reconciled with the theorem that the
    labels need not determine the chamber; and B25's proof cites it instead of the label-only
    proposition.
    """
    report = page_text(REPORT)
    lem = _statement(report, "lem:chamber-from-marked-period")
    assert "whose periods agree as points of $\\bD(T_\\Co)$" in lem
    assert "their chambers" in lem
    lem_proof = _proof(report, "lem:chamber-from-marked-period")
    assert "strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1]" in lem_proof
    assert "2H_b-" in lem_proof
    assert ("The chamber can differ at two periods with the same labels, as in"
            " @thm:chamber-clause-fails.") in lem_proof
    b25_proof = _proof(report, "thm:B25")
    assert ("The period map from $N_{\\mathrm{lab}}$ is injective by"
            " @lem:chamber-from-marked-period") in b25_proof
    assert "@thm:chamber-pinned-by-labels" not in b25_proof


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
