---
unit: reference
status: open
tags:
  - open-problems
  - conjectures
  - register
---

# Open questions and conjectures {#sec-open-questions}

## Category theory

| Unknown | Stated in |
|:---|:---|
| **Inverting the hyperbolic stabilization** | @sec-open-statements: the literal functor-existence assertion is trivial, and full faithfulness before stabilization is impossible for a stable target. The strengthened question is @qst:stable-realization-of-hyperbolic-localization. |
| **Monoidal structures with an invertible object of nonzero Witt class** | @sec-open-statements; sharpened by @thm:invertible-summand |
| **The discriminant construction as a functor on Poincaré complexes** | @sec-open-statements |
| **A canonical universe for the equality predicate** | @qst:canonical-equality-universe |
| **Computing stable stems from $QS^n$, including $Q_0S^0$** | @qst:stable-stem-from-qs, with the first stem computed in @ex:qs-zero-first-stem |
| **Scalar multiplication inside an integral kernel and its algebra-valued generalization** | @ex:scalar-kernel-multiplication, @qst:gram-operator-kernel |

: {tbl-colwidths="[35,65]"}

## Lattice theory and hyperbolic reflection groups

| Unknown | Stated in |
|:---|:---|
| **Exact-order finite discriminant lifts and geometric finite actions** | @qst:coble-exact-order-discriminant-lifts, @qst:coble-finite-automorphism-realization; independent of integral cusp-orbit lifting. |
| **Isotropic lines and flags for modules with free and torsion parts** | @qst:mixed-isotropic-lines |
| **Scissors relations for integral lattices with finite glue** | @qst:lattice-scissors-squares |
| **The orbit count or stabilizer weight in an indefinite theta coefficient** | @qst:regularized-theta |
| **Global embedding classes with prescribed local orbits** | @qst:relative-embedding-class-number for the full local isometry groups and @qst:embedding-orbits-arithmetic-subgroup for a specified arithmetic subgroup and its local closures |
| **Computing a total mass before enumerating primitive vectors** | @qst:primitive-orbit-mass, with a fixed-lattice calculation in @ex:ternary-primitive-orbit-mass |
| **Lifting discriminant data to orbits of integral isotropic lines, planes and flags** | @qst:isotropic-reduction-fibres |
| **Jordan constituents in higher Grothendieck–Witt theory** | @qst:jordan-higher-gw |
| **Adelic descent for non-unimodular forms** | @qst:adelic-descent-nonunimodular-forms, with the class set and stabilizers in @cons:adelic-gluing-genus |
| **The geometric meaning of cusp covolume** | @qst:cusp-volume-moduli-invariant |
| **The cusp-stabilizer containment** | @qst:cusp-stabilizer-containment |
| **Global questions on hyperbolic Coxeter diagrams** | @qst:maximal-parabolic-complexity, @conj:galois-invariance-parabolics, @qst:parabolic-count-growth, @qst:exact-covolume, @qst:regularized-theta |

: {tbl-colwidths="[35,65]"}

## Coble definitions and comparison maps

The [main goal table](#sec-coble-goals-and-dependencies) gives the mathematical order. The following questions refer to the fixed functors $\mathcal C$, $\mathcal C^{\mathrm{br}}$, $\mathcal K$, $\mathcal C_2$ and $\mathcal K_2$ of @def:coble-surface-family, @def:coble-branch-pair, @def:coble-moduli-functor and @def:coble-family-degree-two.

| Unknown | Precise question and owner |
|:---|:---|
| The relative Coble locus, including infinitesimal families | @qst:coble-relative-branch-locus compares the intrinsic relative branch condition with the same one-boundary condition imposed only on geometric fibres. The essential image and its deformation-theoretic description belong to research#797 and #820. The algebraic models of $\mathcal C$ and $\mathcal K$ are already supplied by @lem:coble-moduli-functor-stack and @thm:coble-stackification-smooth-finite-type. |
| Relative quasi-polarization and contraction | @qst:coble-relative-degree-two-polarization asks when a relative Picard class has a global line-bundle representative and descends to the required contraction, and compares the resulting stacks; research#797, #666. |
| The direct projective presentation | @prob:projective-coverage asks which specified degree-two objects admit the presentation; research#665. |
| Resolved covers and singular pairs in families | @prob:cover-singular-equivalence asks for the actual maps, their essential images, gerbes and simultaneous-resolution data; research#666, with the singular-surface conditions in #841. |
| The period diagram and geometric group comparison | @prob:period-diagram and research#663, #693, #842 compare fixed moduli functors and their period maps. Equality of arithmetic stabilizers alone does not identify these functors. |
| Forgetting a plane presentation | @qst:gamma-co-sign-is-realised concerns the chosen labelled family. Determine its map and degree over the surface or cover moduli problem before using its monodromy as a universal one. |
| Recovering a plane sextic from its abstract nodal curve or pointed normalization | @qst:sextic-moduli-maps. |
| Singular branch curves and exceptional curves of a plane model | @qst:fixed-incidence-branch-singularities, @qst:quadric-sextic-exceptional-curves. |
| The distinguished elliptic fibration of the K3 cover | @qst:distinguished-elliptic-fibration. |
| The natural lattice for the geometric action | @qst:coble-mukai-naturality. |

: {tbl-colwidths="[35,65]"}

## Coble groups, cusps and chambers

| Unknown | Precise question and owner |
|:---|:---|
| Explicit generators of the Enriques cusp level-two kernel | @qst:enriques-level-two-generators; research#782. This is a constructive group problem, not an additional premise of the proved integral cusp classification. |
| Generators and reflection index for the stable positive Coble group | @qst:gamma-co-generators, @qst:gamma-co-reflection-index. |
| The integral cusp correspondence over Sterk's cusps | @prob:coxeter-completeness and research#789, #658: fix the arithmetic group, integral cusp representatives and joint stabilizers before choosing chambers. |
| Complete cusp chambers and the relevant walls | research#781, #768: determine the actual stabilizer images and distinguish a full reflection chamber, its subgroup chamber, and the geometric wall marking. |
| Realization of stable limits at arithmetic cusps | @qst:coble-stable-limit-cusps. The stable quotient is a specified marked arithmetic cover; its cusp count is not itself a count for unpolarized surfaces. |

: {tbl-colwidths="[35,65]"}

The established foundations must remain distinct from those unknowns:

- The intrinsic surface and branch-pair functors are equivalent (@prop:coble-relative-branch-equivalence). The cover stack is a $\mu_2$-gerbe over them (@prop:coble-cover-root-gerbe). The complex algebraic models are Deligne--Mumford, smooth of dimension nine and of finite type, with non-quasi-compact diagonals (@lem:coble-moduli-functor-stack; @prop:coble-cover-stackification-dm; @thm:coble-stackification-smooth-finite-type; @rmk:coble-moduli-functor-five-clauses). The cover's integral anti-invariant VHS does not descend across deck rigidification (@prop:coble-cover-vhs-rigidification).
- @thm:gamma-co-is-the-stack-monodromy determines the integral universal monodromy for the specified cover stacks. @cor:coble-invariant-marking-monodromy gives the stable positive group for the stack retaining the indicated invariant marking. Neither identifies an arbitrary chosen parameter space with that stack.
- The four-label arithmetic comparison is @cor:four-groups-decided, with integral reflected-label compatibility in @thm:reflected-pair-integral-gluing. The actual memberwise chamber condition is different at the special member of @thm:chamber-subscript-image. The remaining geometric comparisons therefore retain their fixed functors.
- @lem:d2-degree-two-base gives the classical and wider smooth period images, and @thm:coble-degree-two-torelli proves the stated isomorphism-class Torelli theorem there. The full arithmetic Heegner divisor contains periods outside those smooth images. A coarse period description does not assert an equivalence with an arithmetic quotient stack.
- The effective labelled plane family is constructed in @lem:d2-unpolarised-family. @thm:gamma-co-is-stable determines its monodromy up to the stated central-sign question. The cover stack retaining a plane presentation and the nonzero-equation parameter space have their separately stated integral images.

## Stable limits and the compactification of $\fco$

| Unknown | Precise question and owner |
|:---|:---|
| The unpolarized compactification with a geometric moduli interpretation | @qst:coble-unpolarized-compactification; research#671. Preserve this objective alongside the chosen degree-two and plane-presentation problems. |
| Integral-affine realization, surgery and the involution | @prob:affine-realization, @qst:equivariant_triangulation; research#785, #655. Specify the singularity data, divisor, collision moves and compatible triangulation. |
| Equivariant Kulikov models and dlt quotients | @prob:algebraic-extension, @prob:dlt-quotient; research#669. Apply the relevant AEGS, Alexeev–Engel and realization theorems to the actual Coble involution and branch data. |
| The ADE double-quotient theorem with boundary ramification | @qst:abcde-two-covers; research#875. Prove the full intended classification with correct fixed-locus, logarithmic Hurwitz, branch-divisor and descent hypotheses. The explicit quadric calculation disproves the literal reduced-boundary pullback formula. |
| Stable contraction and complete component classification | @prob:stable-proj, @prob:component-classification; research#669, #740. Determine curves, components, conductor and branch data, gluing, and realizability of every listed limit. |
| The geometric regions of the proposed semifan | @prob:direct-semifan, @prob:restricted-semifan, @qst:semifan-poset-position; research#768, #740. An arithmetic restriction does not supply constancy and separation of the direct stable pairs. |
| Autonomous compactification and comparison with AEGS | @prob:autonomous-theorem, @prob:comparison-theorem, @prob:ksba_semitoroidal_comparison_residual; research#650, #671. The normalized arithmetic restriction is proved by @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures. The direct family interpretation, boundary classification, and any unnormalized comparison are separate assertions. |
| Resolved and contracted degree-two KSBA closures | @qst:coble-resolved-contracted-ksba-comparison; research#650, #671. Determine extension of the birational correspondence, isomorphism or exceptional loci and graph normalization, common stable reductions with horizontal branch coefficient $(1+\eps)/2$, normalization components and conductor, and independence from extension or modification. Their different log volumes are @prop:coble-two-pair-log-volumes. |
| Realization and separation of decorated root orbits at cusp five | @qst:cusp-five-stable-pairs, @conj:no_moduli_loss; research#760, #759. @prop:coble-root-orbits-cusp-five determines the decorated arithmetic orbits, whereas @thm:face-irrelevant-marking shows that the three roots cut the same restricted cone. The conditional transport in @lem:coble-root-separation-transport requires actual decorated stable limits. Preserve #760's unrestricted common-cusp equivalence, #759's distinct comparison with the other data fixed, and the explicitly constrained variant separately. |
| What monodromy determines about a Kulikov dual complex | @qst:monodromy-recovery-dual-complex. |
| Attaching maps and affine structures in cellular diagrams | @qst:cellular-attaching-diagrams. |
| A period interpretation of the genus-two specialization poset | @qst:genus-two-boundary-chamber. |
| Rational-curve-divisor semifans for $F_{2d}$, $d\ge2$ | @qst:recognizable-semifan, @rmk:missing-stable-limit. Retain the distinction between recognizability and the extra coarsening property (W). The known $F_2$ counterexample to that implication is @lem:rcop-refinement-criterion. For higher degree, @lem:generalized-unigonal-constraint states the conditional constraint, including the exceptional $p_*>1$ cusp classes with $d/p_*^2\in\{1,2\}$; it does not replace the missing geometric stable-limit calculation. |

: {tbl-colwidths="[35,65]"}

## The degree-$2$ Enriques comparison

| Unknown | Stated in |
|:---|:---|
| Local normality and conductor of the Enriques NL closure before normalization | [qst:enriques-nl-closure-normality](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-closure-normality), with the [finite quotient criterion](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#prop:500-descent-semitor-2); research#869. |
| Classifying-family descent on the Enriques NL closure | [qst:enriques-nl-classifying-descent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent); distinguish a coarse classifying morphism from a universal family. |
| Descent of semitoroidal and geometric family data | @conj:descent_semitoroidal_data_En2, @prob:restricted-semifan. The normalized arithmetic restriction is an established input; the residual stable-pair constancy and family descent require their own proofs. |

: {tbl-colwidths="[35,65]"}

## The other families

| Unknown | Stated in |
|:---|:---|
| **Multiple-boundary Coble families, their periods and integral cusps** | @qst:coble-n-moduli-comparison, @qst:coble-n-boundary-classification; research#675, grouped under #870. |
| **Polarizing divisors and stable compactifications for the $g=0$ rows** | @qst:coble-n-polarizing-divisor, @qst:coble-n-semifan-identification; research#675. The fixed-divisor obstruction does not settle the full programme. |
| **Nodal Enriques surfaces** | @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence, @qst:nodal-ksba-comparison; the complete goal is research#873, grouped under #871. |
| **Halphen surfaces of index $2$** | @qst:halphen-family-period-comparison, @qst:halphen-cusps-and-stable-models, @qst:halphen-multiple-fiber-divisor; the complete goal is research#874, grouped under #872. |
| **The Dolgachev--Zhang classification** | beside @qst:coble-mukai-naturality |

: {tbl-colwidths="[35,65]"}

## Questions with worked answers

For Scattone's odd-prime case, @qst:scattone-prime-boundary-curves asks for the multiplicities of $Y_1(1)$ and $Y_1(q)$ in the boundary. @prop:scattone-prime-boundary-count expresses each as a sum over plane orbits for the specified degree.

For a genus-one degeneration, @ex:genus-one-monodromy-powers answers @qst:genus-one-monodromy-types by expressing the integral monodromy in the generators $S$ and $T$ and computing the nilpotency index after base change.

How does the equation of a family determine its local monodromy (@qst:monodromy-from-family-equation)? For $y^2=x^3-t$, @qst:symbolic-family-monodromy asks what the periods of $dx/y$ determine. Their common differential equation has order one. The period lattice gives the action on integral cycles (@ex:elliptic-monodromy-from-equation). In the Legendre family the periods satisfy an equation of order two, and a logarithmic solution detects nontrivial unipotent monodromy (@ex:legendre-monodromy).

For a fixed projection of a curve, @qst:braid-monodromy-on-homology asks how the braid of the branch values acts on integral homology. The lift uses the permutation of the sheets (@cons:branch-braid-lift). A plane quartic has nontrivial monodromy even though all branch values stay fixed (@ex:fixed-branch-values-moving-sheets).

The change of ambient lattice for a polarized Enriques surface preserves the integral image on the anti-invariant lattice (@qst:enriques-polarization-ambient-lattice). The distinction between the augmentation image, module coinvariants, and orthogonal coinvariants can be seen in a single sign action (@ex:coinvariant-sign-action).

Functoriality of a chosen colimit follows from its universal cocone (@qst:colimit-functor-model). The endpoint fibre of an arrow category restricts the squares as well as their endpoints (@qst:arrow-fibre-fullness). Looping an object and looping the core at that object give different constructions (@qst:loops-derived-endomorphisms). The walking arrow and a one-object monoid distinguish tests for contractibility (@qst:detecting-contractibility). The square-zero extension in @qst:tangent-slice-first-order recovers the tangent vector at a specified point.

## Questions decidable by a finite computation

| Unknown | Stated in |
|:---|:---|
| **Two forms of the embedding $S_\En\hookrightarrow S_\Nod$** | @sec-nodal-enriques-moduli-program |

: {tbl-colwidths="[35,65]"}
