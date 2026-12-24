"""The quotient presentation, the monodromy sequence and the period statements of research#797.

The first version of these cases quoted the page while its period argument was still
conditional.  The argument was replaced: the actual covers are classified by the fine
marked space of a K3 involution type, the period map is a bijection on isomorphism
classes and not an equivalence of stacks, and the monodromy groups are theorems.  Each
case requires the statement that now carries its obligation, in the block that owns it,
and the withdrawn statements must stay absent.

One guard covers a failure mode that bit this page: a doubled control sequence inside
math, which pandoc keeps verbatim and TeX then fails to convert.
"""

from __future__ import annotations

import pathlib
import re

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
MC = ROOT / "writing/coble/lattices-and-moduli/moduli-construction"

QUOTIENT = "prop:coble-quotient-presentation"
MONODROMY = "thm:monodromy-exact-sequence"


def _block(text: str, label: str) -> str:
    assert "#" + label in text, f"#{label} is not on the page"
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def _proof(text: str, label: str) -> str:
    """The proof that follows the labelled block."""
    end = text.index("\n:::", text.index("#" + label))
    start = text.index("{.proof}", end)
    assert "::: {" not in text[end:start], f"#{label} has no proof of its own"
    return text[start:text.index("\n:::", start)]


def test_the_quotient_presentation_is_stated_with_its_hypotheses():
    text = page_text(MC)
    body = _block(text, QUOTIENT)
    assert "[@Dol96, Prop. 5.1]: $t=10$, $l(A(M))=11$" in body
    assert "its $2$-primary discriminant form contains $q_{U(2)}$" in body
    assert "$[(D^+\\setminus Z_T)/\\widetilde\\Orth^+(T)]$, where $Z_T$ is the $(-2)$-arrangement" in body
    assert "very irrational vector convention" in body
    assert "is the unmarked Coble stack or the degree-two numerical polarization stack" in body
    proof = _proof(text, QUOTIENT)
    assert "the component-reversing reflection in the square-two generator" in proof
    assert "strong torelli realizes it uniquely" in proof.lower()


def test_the_discriminant_form_of_the_invariant_lattice_contains_that_of_u2():
    """Item 1, computed: (e0+e1)/2 and (e0+e2)/2 span q_{U(2)} for diag(2,-2,...,-2)."""
    from fractions import Fraction

    gram = [2] + [-2] * 10

    def pair(v, w):
        return sum(g * a * b for g, a, b in zip(gram, v, w))

    half = Fraction(1, 2)
    x = [half, half] + [0] * 9
    y = [half, 0, half] + [0] * 8
    assert pair(x, x) % 2 == 0 and pair(y, y) % 2 == 0
    assert pair(x, y) % 1 == half


def test_the_monodromy_sequence_is_stated_with_its_cover():
    body = _block(page_text(MC), MONODROMY)
    assert "K_\\bL" in body and "\\operatorname{Mon}(\\bL)" in body
    assert "1\\too K_\\bL\\too\\pi_1(X,x)\\too\\operatorname{Mon}(\\bL)\\too1" in body
    assert "Theorem 18.19" in body and "Corollary 18.20" in body
    assert "Definition 18.10" in body
    assert "deck transformations" in body


def test_no_doubled_control_sequence_in_either_block():
    text = page_text(MC)
    for label in (QUOTIENT, MONODROMY):
        body = _block(text, label)
        assert not re.search(r"\\\\+[A-Za-z]+", body), label


TORELLI = "prop:torelli-for-the-coble-lattice"
DEFORMATIONS = "lem:coble-deformations-are-not-all-of-Def-S"


def test_item5_states_the_route_that_supplies_torelli():
    body = _block(page_text(MC), TORELLI)
    assert "[@DK13, Proposition 3.2, printed p. 513] identifies the intrinsic classical Coble moduli space" in body
    assert "[@DK13, §5 and Theorem 5.2, printed p. 516] treats the different lattice $U\\oplus D_9$" in body
    assert "@thm:coble-torelli-for-pairs proves the needed transfer" in body
    assert "a Torelli statement for smooth Enriques surfaces does not itself restrict to the Coble locus" in body
    assert "The full marked smooth-cover image is exactly $D^+\\setminus Z_T$ by @thm:coble-period-surjectivity" in body
    assert "surjectivity onto the whole $D^+$ is false" in body


def test_item5_deformations_are_9_into_12_and_not_onto():
    text = page_text(MC)
    body = _block(text, DEFORMATIONS)
    assert "h^1(S,\\Theta_S)=12" in body
    assert "its $\\iota$-invariant part has complex dimension $9$" in body
    assert "0\\to H^1(X,\\Theta_X)^{\\iota}\\to H^1(S,\\Theta_S)" in body
    assert "\\xrightarrow{\\partial}H^1(C,N_{C/S})\\to0" in body
    assert "exactly the three-dimensional normal obstruction space $H^1(C,N_{C/S})$" in body
    assert "dimension nine and codimension three" in body
    # h^1(P^1, O(-4)) = 3 is the cokernel, and h^1(Theta_S) = 10*2 - dim PGL_3
    degree = -4
    assert "N_{C/S}\\cong\\OO_{\\PP^1}(%d)" % degree in _proof(text, DEFORMATIONS)
    assert 9 + (-degree - 1) == 10 * 2 - 8 == 12


PERIOD_STACK = "thm:coble-period-map-of-the-stack"
FROM_UNIVERSAL = "prop:gamma-co-from-the-universal-family"


def test_the_period_map_is_a_bijection_on_classes_and_not_an_equivalence():
    text = page_text(MC)
    body = _block(text, PERIOD_STACK)
    assert "the arithmetic quotient stack using its anti-invariant marking torsor" in body
    assert "do not give a full marking or a map to an unquotiented period domain" in body
    assert "precisely when it preserves the Kähler cones" in body
    assert ("The arithmetic period map gives a bijection on isomorphism classes in those two "
            "problems, not an equivalence of groupoids.") in body
    assert "@thm:coble-chamber-stack-presentations" in body
    assert "the period map is locally an isomorphism, by [@AEH24, Lemmas 2.7--2.8]" in body
    proof = _proof(text, PERIOD_STACK)
    assert "Strong Torelli, with the Kähler cone retained, is [@AEH24, Theorem 2.1]" in proof
    assert "fully faithful" not in body


def test_item6_says_which_group_a_restriction_gives():
    text = page_text(MC)
    body = _block(text, FROM_UNIVERSAL)
    assert "@lem:coble-family-base-change" in _proof(text, FROM_UNIVERSAL)
    assert "Surjectivity on fundamental groups suffices for equality of images but is not necessary." in body
    assert ("the image of $\\Stab_{\\Gamma_\\En}(\\delta)$, which is $\\widetilde\\Orth^+(T_\\Co)$ "
            "(@prop:gamma-co-images(1)--(3)); it is *not* thereby $\\Gamma_\\Co$") in body
    assert ("$\\Gamma_\\Co=\\Orth^+(T_\\Co)$ and "
            "$\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T_\\Co)$") in body


MAPS = "prop:coble-enriques-maps-and-the-vhs"


def test_item6_the_two_maps_and_what_each_does_to_the_local_system():
    body = _block(page_text(MC), MAPS)
    assert "the finite normalization of the Heegner divisor" in body and "@thm:normalization" in body
    assert "is not an open immersion of the smooth surface moduli stacks" in body
    assert "an anti-invariant lattice subsystem with fibre $\\delta^\\perp$" in body
    assert "The full-divisor assertion for actual smooth D2b is refuted by @lem:d2-degree-two-base(4)." in body
    assert "the Coble local system is the integral kernel of $\\iota^*+\\id$ in that pullback" in body
    assert "can have both a free-involution fibre and a nonfree-involution fibre" in body


MONODROMY_IS_G = "prop:coble-monodromy-is-the-marking-group"


EVERY_AMPLE = "lem:every-ample-m-polarized-k3-is-a-coble-cover"


def test_reconstruction_of_the_coble_cover_from_the_period():
    text = page_text(MC)
    body = _block(text, EVERY_AMPLE)
    assert "assume that $M_\\RR$ contains an ample class of $X$" in body
    assert "invariant lattice of type $(11,11,1)$ and fixed locus a smooth rational curve" in body
    assert "Its quotient is a Coble surface" in body
    assert "is an additional condition, not a consequence of this reconstruction" in body
    proof = _proof(text, EVERY_AMPLE)
    assert "2-elementary discriminant gluing" in proof
    assert "the type classification in @thm:coble-period-surjectivity, not the Euler characteristic alone" in proof


def test_the_monodromy_of_the_labelled_stack_is_the_marking_group():
    text = page_text(MC)
    body = _block(text, MONODROMY_IS_G)
    assert "has the marking torsor $U\\to[U/G]$" in body
    assert "has image $G$ in its monodromy" in body
    assert "the locus is $D^+\\setminus Z_T$ and the group is $\\widetilde\\Orth^+(T)$" in body
    assert ("unmarked universal VHS has image $\\Orth^+(T)$ and the numerical degree-two "
            "universal VHS has image $H$ by @thm:gamma-co-is-the-stack-monodromy") in body
    assert "the exact sequence is @thm:monodromy-exact-sequence" in _proof(text, MONODROMY_IS_G)


FINAL = "conj:gamma-co-orbifold-equality"
IOTA = "rmk:is-iota-a-loop"


def test_the_equality_that_was_conjectured_is_replaced_by_the_two_theorems():
    """Otilde^+ is the group of the plane-model presentation, not of the unmarked stack."""
    text = page_text(MC)
    for label in (FINAL, "conj:gamma-co-stable"):
        assert label not in text, label
    assert ("ssertion $\\Gamma_\\Co=\\widetilde\\Orth^+(T_\\Co)$ for the actual universal stack is false, "
            "by @thm:gamma-co-is-the-stack-monodromy") in text
    assert text.count("\\Gamma_\\Co=\\widetilde\\Orth^+(T_\\Co)") == 1
    body = _block(text, "thm:gamma-co-is-the-stack-monodromy")
    assert "\\Gamma_\\Co=\\Orth^+(T_\\Co)" in body
    assert ("The chosen plane-model presentation has its smaller monodromy group described in "
            "@thm:gamma-co-is-stable.") in body


def test_iota_is_a_stack_loop_that_a_parameter_space_need_not_see():
    body = _block(page_text(MC), IOTA)
    assert "An automorphism of a stack object defines a based stack loop" in body
    assert "the covering involution has transport $-\\id_T$" in body
    assert "Passing to an effective coarse parameter space loses this arrow." in body
    assert "this does not imply the sign occurs for a chosen lift on $B$" in body
    assert "@prop:sign-is-a-loop-of-the-labelled-base" in body


PSEUDO_AMPLE = "prop:d2a-family-is-pseudo-ample"
SIGN_LOOP = "rmk:where-the-sign-is-a-loop"


def test_the_family_has_an_invariant_ample_class_and_the_line_class_is_not_one():
    text = page_text(MC)
    body = _block(text, PSEUDO_AMPLE)
    assert "the plane line class $e_0$ is nef and big, not ample" in body
    assert "$j(M)$ contains an ample integral class on every fibre" in body
    assert "The marked period alone does not determine the full Kähler chamber." in body
    proof = _proof(text, PSEUDO_AMPLE)
    assert "it pairs to zero with each of the ten exceptional pullback curves" in proof
    assert "[@Dol96, Theorem 3.1]" in proof
    assert "is not available under the old chamber hypothesis" in proof


def test_the_sign_reconciliation_names_both_moduli_problems():
    body = _block(page_text(MC), SIGN_LOOP)
    assert "an automorphism in the actual cover-retaining stack and acts as $-\\id_T$" in body
    assert "@prop:sign-is-a-loop-of-the-labelled-base" in body
    assert "@lem:d2-vanishing-reflections distinguishes projective reflection transport from its integral lift" in body
    assert "The index on $B$ is one or two, as in @qst:gamma-co-sign-is-realised." in body
    assert "is a lattice statement and cannot be used to settle that index" in body


COBLE_LOCUS = "prop:the-coble-locus-in-the-period-domain"


def test_the_bad_locus_is_closed_and_the_coble_locus_is_its_complement():
    text = page_text(MC)
    body = _block(text, COBLE_LOCUS)
    assert "$Z$ is a closed analytic subset of $\\bD$, locally finite" in body
    assert "For $\\pi\\in\\bD\\sm Z$" in body and "is a labelled Coble cover" in body
    assert "is *not* a Coble cover" in body
    assert "exactly $\\bD\\sm Z$, an open connected subset" in body
    proof = _proof(text, COBLE_LOCUS)
    assert "only finitely many hyperplanes meet $K$, and $Z$ is closed and analytic" in proof


TWO_ARR = "rmk:two-arrangements-two-bases"


def test_the_two_arrangements_are_distinguished():
    body = _block(page_text(MC), TWO_ARR)
    assert "$Z$ is the union of the hyperplanes of the $(-2)$-vectors of $T_\\Co$" in body
    assert "The D2a arrangement $\\calH_T$ is strictly larger." in body
    assert "proper open locus among smooth Coble covers" in body
    assert "proving local finiteness of $Z$" in body
    norms = re.search(r"\$\\gamma\^2\\in\\set\{([-\d,]+)\}\$ in @lem:d2-arrangement-classes", body)
    assert sorted(map(int, norms.group(1).split(","))) == [-8 + 2 * n for n in range(4)]


TWO_STEPS = "rmk:the-two-steps-and-where-they-fail"


SURJECTIVITY = "thm:coble-period-surjectivity"


def test_step_one_is_the_surjectivity_theorem_and_the_period_is_no_equivalence():
    body = _block(page_text(MC), TWO_STEPS)
    assert "The surjectivity step is @thm:coble-period-surjectivity" in body
    assert ("The classical ten-distinct-node locus is a further open condition "
            "(@thm:coble-classical-substack-is-open-dense-and-proper)") in body
    assert "A period map that is bijective on isomorphism classes need not be an equivalence of stacks." in body
    assert "is the sheaf of full cohomology markings of the actual families, not the period domain" in body
    assert "@qst:gamma-co-sign-is-realised" in body


def test_the_surjectivity_theorem_states_the_quotient():
    body = _block(page_text(MC), SURJECTIVITY)
    assert "\\Omega\\sm Z_\\Omega" in body
    assert "\\sigma\\definedas\\id_M\\oplus(-\\id_{T_\\Co})" in body
    assert "one smooth rational curve" in body
    assert "\\abs{-K_S}=\\emptyset" in body
    assert "\\abs{-2K_S}=\\theset{C}" in body
    assert "Necessity" in body


PLANE_MODEL = "rmk:which-coble-surfaces-have-a-plane-model"


def test_the_subclass_with_a_plane_model_is_named():
    body = _block(page_text(MC), PLANE_MODEL)
    assert ("is a blow-up of $\\PP^2$ at ten double points of an irreducible rational sextic "
            "(@thm:coble-smooth-antibicanonical-is-a-plane-blowup)") in body
    assert "a plane presentation with ten distinct ordinary nodes" in body
    assert "Both restrictions are strict." in body
    assert "[@DZ99, Theorem 4.7] proves that they admit no birational morphism to $\\PP^2$" in body
    assert "@thm:coble-log-enriques-resolution, with [@DZ99, Proposition 6.4]" in body
    assert "This identifies a contraction, not a plane presentation." in body
    assert "need not be distinct nodes (@ex:coble-sextics-with-an-a15-point)" in body


LABELLABLE = "lem:every-object-of-the-functor-is-labellable"
LABELLED_EQ = "thm:gamma-co-labelled-equality"


def test_every_object_is_labellable():
    body = _block(page_text(MC), LABELLABLE)
    assert "invariant lattice" in body
    assert "marking" in body
    assert "connected" in body
    assert "10+n" in body or "10 + n" in body
    text = page_text(MC)
    proof = text[text.index("#" + LABELLABLE):]
    assert "rank $11$" in proof[:2500] and ("Nikulin" in proof[:2500] or "@Nik80" in proof[:2500])


def test_the_labelled_equality_and_its_hypothesis():
    text = page_text(MC)
    body = _block(text, LABELLED_EQ)
    assert "Take the component of the invariant-marked stack" in body
    assert "The same stable positive group $\\widetilde\\Orth^+(T_\\Co)$ is realized by loops through Picard-general objects" in body
    assert "has inertia $\\{\\pm\\id_T\\}$" in body
    proof = _proof(text, LABELLED_EQ)
    assert "The upper inclusion follows from unimodular gluing and period orientation." in proof
    assert "shows why invariant chamber data alone do not suffice" in proof


SURJ = "prop:the-generic-locus-sees-the-whole-group"
SPEC = "lem:the-special-isotropy-locus-is-proper"


def test_the_generic_group_is_the_global_group():
    text = page_text(MC)
    body = _block(text, SURJ)
    assert "a proper closed analytic subset of positive codimension on each component" in body
    assert "$\\pi_1(\\mathcal V)\\to\\pi_1(\\mathcal X)$ is surjective" in body
    proof = _proof(text, SURJ)
    assert "@lem:g-paths-exhaust-the-fundamental-groupoid" in proof
    assert "These complements are path connected by the real-codimension-two argument" in proof
    assert "has the same monodromy image as the original" in proof


def test_the_special_locus_is_proper_and_closed():
    text = page_text(MC)
    tail = text[text.index("#" + SPEC):]
    assert "properly discontinuously" in tail[:3000]
    assert "positive codimension" in tail[:3000]


ASSEMBLED = "thm:gamma-co-is-the-stack-monodromy"


def test_the_assembled_theorem_is_proved_with_each_input_cited():
    text = page_text(MC)
    body = _block(text, ASSEMBLED)
    assert "\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T_\\Co)" in body
    assert "The first equality also holds on the classical open substack." in body
    proof = _proof(text, ASSEMBLED)
    for source in ("[@AEH24, Definition 2.2 and Lemmas 2.7--2.8", "[@AE25, Theorem 3.11]",
                   "@thm:two-elementary-surjectivity", "[@AE25, Theorem 3.4 and Corollary 3.13]",
                   "@thm:coble-classical-substack-is-open-dense-and-proper(1)"):
        assert source in proof, source
    assert "**Realizing the unpolarized group.** Let $g\\in\\Orth^+(T)$." in proof
    assert "The opposite inclusion follows from continuity of the oriented real Hodge two-plane along any loop." in proof
    assert not re.search(r"\bowed\b", proof)


CHAMBER_INJ = "lem:pseudo-ample-injectivity-from-the-chamber"


def test_injectivity_comes_from_the_chamber_not_from_an_ample_class():
    text = page_text(MC)
    body = _block(text, CHAMBER_INJ)
    assert "with the same period $\\pi$ and the same full Kähler chamber $\\Delta^+_\\pi$" in body
    assert "and it is unique" in body
    proof = _proof(text, CHAMBER_INJ)
    assert "Strong Torelli [@BHPV04, Chapter VIII, Theorem 11.1]" in proof
    assert "The specified pseudo-ample class can remain nef without being ample" in proof


MOVED = "prop:coble-moved-minus-two-class"
FIVE_CLAUSES = "rmk:coble-moduli-functor-five-clauses"


def test_the_picard_general_locus_is_the_complement_of_all_the_heegner_divisors():
    text = page_text(MC)
    body = _block(text, MOVED)
    assert "\\bigcup_{d\\ge1}\\mch_{-2d}" in body
    assert "@def:heegner-divisor" in body
    proof = _proof(text, MOVED)
    for need in ["positive index $2$", "$U(2)$ summand", "primitive in $\\lkt$",
                 "This proves local finiteness of the fixed-square hyperplanes",
                 "The total union is countable and has dense complement."]:
        assert need in proof, need


def test_a_minus_two_class_is_moved_off_the_minus_two_divisor():
    text = page_text(MC)
    body = _block(text, MOVED)
    assert "\\delta^2=-4" in body
    assert "e_0+\\delta" in body and "e_0-\\delta" in body
    tail = text[text.index("#" + MOVED):]
    assert "Baire" in tail[:9000]
    assert "@cons:coble-involution" in tail[:9000]


TOR_QUOTED = re.compile(r"every reflection in a \$\(-2\)\$-class of \$\\Pic\(X'\)\$ commutes")
PAIRS = "thm:coble-torelli-for-pairs"


def test_the_refuted_sentence_is_gone_and_the_torelli_step_uses_the_pair_theorem():
    text = page_text(MC)
    assert not TOR_QUOTED.search(text), TOR_QUOTED.search(text).group(0)
    body = _block(text, FIVE_CLAUSES)
    assert "is bijective on complex isomorphism classes by @thm:coble-torelli-for-pairs" in body
    assert "case split" not in text
    clauses = re.findall(r"^(\d)\. \*\*", body, re.M)
    assert clauses == list("12345")


def test_torelli_for_pairs_is_stated_on_the_whole_coble_locus():
    text = page_text(MC)
    body = _block(text, PAIRS)
    assert "\\varphi\\iota=\\iota'\\varphi" in body
    assert "u\\varphi" in body
    assert "on the image of $\\bD(T_\\Co)\\sm Z$" in body
    assert "Picard" not in body, [w for w in body.split(".") if "Picard" in w][:2]
    assert "@thm:coble-torelli-for-pairs" in _block(text, FIVE_CLAUSES)


def test_torelli_for_pairs_quotes_its_numbered_inputs():
    text = page_text(MC)
    tail = text[text.index("#" + PAIRS):]
    proof = tail[:14000]
    assert "@PS24, Proposition 19.1.3(2)" in proof
    assert "@PS24, Proposition 17.2.5(3)" in proof
    assert "acts simply transitively on root bases and on Weyl chambers" in proof
    assert "@PS24, Theorem 19.2.2" in proof
    assert "-\\id\\in\\Gamma_\\rho" in proof
    assert "(\\iota' u\\iota')\\varphi(\\mathcal A_X)" in proof


HOLOMORPHY = re.compile(r"what is missing is that this map is holomorphic")


def test_the_withdrawn_diagnosis_of_the_universal_property_is_gone():
    text = page_text(MC)
    assert not HOLOMORPHY.search(text), HOLOMORPHY.search(text).group(0)
    assert "What fails is the descent for *families*" not in text
    body = _block(text, FIVE_CLAUSES)
    assert "the overlaps are reduced manifolds, so the holomorphic maps agree" in body
    assert "They glue to a holomorphic map on $D_0$" in body


def test_the_universal_property_is_proved_by_descent_to_a_manifold_chart():
    body = _block(page_text(MC), FIVE_CLAUSES)
    assert "It is initial among morphisms to complex spaces" in body
    assert "On two local inverse period charts the restricted morphisms agree at every common period by Torelli for pairs" in body
    assert "For families over arbitrary (also nonreduced) complex spaces" in body
    assert "without assuming that the period map is an equivalence of stacks" in body
    assert "The same proof applies to the classical locus" in body


def test_algebraicity_and_smoothness_come_from_the_algebraic_model_and_not_from_period_charts():
    """The analytic chart does not supply the scheme atlas required by 026O; the page now
    proves algebraicity, smoothness and finite type for the algebraic stackification, and
    keeps the coarse algebraic space over Z[1/2] open."""
    body = _block(page_text(MC), FIVE_CLAUSES)
    assert "@prop:coble-cover-stackification-algebraic proves that $\\mathcal C^{\\#}$ is algebraic over $S_0$" in body
    assert "@prop:coble-cover-stackification-dm proves that $\\mathcal C^{\\#}$ has unramified diagonal over $S_0$" in body
    assert "@thm:coble-stackification-smooth-finite-type proves that it is smooth of relative dimension nine and of finite type" in body
    assert "these stacks are neither quasi-separated nor separated" in body
    assert "Existence of a coarse algebraic space over $\\ZZ[1/2]$ remains open." in body


ISOM = "thm:coble-isom-sheaf-representable"
ATLAS = "thm:coble-atlas"


def test_the_isomorphism_sheaf_is_representable_and_glued_on_the_whole_locus():
    text = page_text(MC)
    body = _block(text, ISOM)
    assert "is representable by a complex space over $T$" in body
    assert "not representability of an algebraic-space diagonal" in body
    proof = _proof(text, ISOM)
    assert "Sections over an arbitrary open $U\\subseteq T_a$." in proof
    assert "countable disjoint union" in proof
    assert "**locally closed**, not closed in general" in proof
    assert "clopen" in proof and "**locally constant**" in proof
    assert "U_\\psi" in proof
    assert "Yoneda" in proof and "cocycle" in proof
    assert "*No restriction of the locus.*" in proof


def test_the_atlas_is_analytic_and_does_not_assert_an_algebraic_stack():
    text = page_text(MC)
    body = _block(text, ATLAS)
    assert "smooth and essentially surjective" in body
    assert "The analytic atlas in (2) is not a scheme atlas for that algebraic statement." in body
    proof = _proof(text, ATLAS)
    assert "For every open $U\\subseteq T$" in proof
    assert "torsor" in proof and "Gamma_\\rho" in proof
    assert "**constant sheaf**" in proof and "disconnected" in proof
    assert ("required by [@stacks-026O] are constructed in "
            "@prop:coble-cover-stackification-algebraic") in proof
    assert "@stacks-06FS" not in proof


def test_fppf_effectivity_is_not_inferred_from_base_change_stability():
    text = page_text(MC)
    label = "lem:coble-moduli-functor-fppf"
    body = _block(text, label)
    assert "Thus $\\mathcal K^{\\mathrm{pre}}$ is not an fppf stack." in body
    assert "@prop:coble-fppf-original-cover-descent-fails refutes effective object descent" in body
    assert "@stacks-0D1G" in body and "@stacks-0ADV" in body
    assert "remains open independently (@qst:coble-projective-return)" in body
    assert "Stacks 08J0 and 08KE show why the first two shortcuts fail" in body
    proof = _proof(text, label)
    assert "@stacks-08J0" in proof and "@stacks-08KE" in proof


POLARIZED_RETURN = "lem:coble-fppf-invariant-polarization"
ANTI_POLARIZATION = "prop:anti-bicanonical-is-not-a-polarization"
PROJECTIVE_RETURN = "qst:coble-projective-return"


def test_the_polarized_return_checks_each_descent_hypothesis():
    text = page_text(MC)
    body = _block(text, POLARIZED_RETURN)
    assert "relatively ample" in body and "line-bundle descent datum" in body
    assert "does not imply effective descent in the original groupoid" in body
    proof = _proof(text, POLARIZED_RETURN)
    for tag in ["@stacks-0ADV", "@stacks-0D1G", "@stacks-0DFQ", "@stacks-04W8",
                "@stacks-0D3C", "@stacks-0D36", "@stacks-01VW", "@stacks-0BCL"]:
        assert tag in proof, tag
    assert "@stacks-023T" not in proof
    assert "Neither statement asserts that $S$ is a scheme or that $S\\to Y$ is projective." in proof
    assert "finite presentation implies finite type" in proof
    assert "fpqc covering of algebraic spaces" in proof


def test_anti_bicanonical_is_not_a_polarization():
    text = page_text(MC)
    body = _block(text, ANTI_POLARIZATION)
    assert "(-K_S)^2=K_S^2=-1<0" in body
    assert "(-2K_S)^2=C^2=-4<0" in body
    proof = text[text.index("#" + ANTI_POLARIZATION):text.index("#" + PROJECTIVE_RETURN)]
    assert "Nakai" in proof


def test_the_projective_return_is_one_statement_for_the_original_functor():
    text = page_text(MC)
    body = _block(text, PROJECTIVE_RETURN)
    assert "**original flat projective Coble-cover functor**" in body
    assert "Is the descended proper flat algebraic space $S$ a scheme projective over $Y$?" in body
    assert "No polarization is part of the object or descent datum." in body
    assert "@prop:anti-bicanonical-is-not-a-polarization" in body


def test_the_deformation_claim_keeps_the_cover():
    text = page_text(MC)
    body = _block(text, "prop:coble-stack-smooth-connected")
    assert "The obstruction sheaf is the logarithmic tangent sheaf of the branch pair" in body
    assert "@thm:coble-stackification-smooth-finite-type" in body
    assert "Deformations of $S_b$ are therefore unobstructed, and $\\mcM_\\Co$ is a smooth stack" not in text
    assert "H^0(S_b,\\Omega^1_{S_b})^*$" not in body


def test_infinitely_near_centres_have_the_same_gram_matrix_but_not_disjoint_curves():
    body = _block(page_text(MC), "prop:coble-stack-smooth-connected")
    assert "Total transforms have the standard diagonal Gram matrix also for infinitely near centres" in body
    assert "need not be irreducible or disjoint curves" in body
