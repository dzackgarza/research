---
title: "Degree-2 Coble Surfaces and the Coble Heegner Divisor"
subtitle: "A mathematical research report on the established framework, precise constructions, open comparison problems, and proof strategies"
author: "Working research report"
date: "2026-07-23"
lang: en
toc: true
toc-depth: 4
number-sections: true
link-citations: true
citeproc: true
crossrefYaml: pandoc-crossref.yaml
header-includes:
  - |
    \usepackage{amsmath,amssymb,amsthm,mathtools}
    \usepackage{tikz-cd}
    \usepackage{booktabs,longtable}
    \newtheorem{theorem}{Theorem}[section]
    \newtheorem{proposition}[theorem]{Proposition}
    \newtheorem{lemma}[theorem]{Lemma}
    \newtheorem{corollary}[theorem]{Corollary}
    \theoremstyle{definition}
    \newtheorem{definition}[theorem]{Definition}
    \newtheorem{construction}[theorem]{Construction}
    \newtheorem{problem}[theorem]{Problem}
    \theoremstyle{remark}
    \newtheorem{remark}[theorem]{Remark}
    \newtheorem{warning}[theorem]{Warning}
---

# Degree-2 Coble surfaces and the Coble Heegner divisor {#sec-coble-heegner-report}

## Introduction {#sec-introduction}

### Central compactification problem {#sec-central-problem}

Let $T_{\mathrm{En}} \cong U\oplus U(2)\oplus E_8(2)$ be the Enriques anti-invariant lattice in the AEGS degree-$2$ construction, and let $\alpha\in T_{\mathrm{En}}$ be a primitive vector with $\alpha^2=-2$.
The hyperplane $\bD(T_{\mathrm{En}})\intersect\alpha^\perp$ is the period domain of the Coble Heegner locus.
The final problem is to identify the normalization of the KSBA closure of that locus as an explicit semitoroidal compactification, including the arithmetic group, all Baily--Borel cusps, the cusp reflection chambers, the integral-affine and dlt models, the relevant semifans, and the toroidal versus strictly semitoroidal locus.

### Principal distinction between the two strategies {#sec-two-strategies}

There are two conceptually different ways to organize the proof.

1. **Heegner-restriction strategy.** Begin with the AEGS Enriques moduli problem and regard the Coble locus as the normalization of a fixed $(-2)$-Heegner component.
   The principal new work is to justify passage to arithmetic quotients, normalize the boundary restriction, solve the cusp lifting problem, identify the restricted semifans, and prove that the resulting KSBA family loses no moduli.

2. **Autonomous Coble strategy.** Define a direct moduli problem of K3 covers with a Coble involution, a commuting del Pezzo involution, a degree-$4$ class, and a distinguished exceptional root.
   Reproduce direct analogues of the AEGS period, cusp, Vinberg, integral-affine, dlt, recognizable-divisor, and semitoroidal theorems.
   Only after this independent theory is complete does one prove that it agrees with the Enriques Heegner construction.

The second strategy avoids using the Enriques compactification as a black box, but it creates a separate comparison theorem at the end.

The del Pezzo involution of the second strategy is an involution of the surface.
On the covers of the direct projective construction it exists and commutes with the Coble involution (@prop:tuple-of-the-construction).
On the covers of [@DK13, section 3], the isometry of $H^2(X,\ZZ)$ defined by the two isotropic summands of the polarization is not the action of an automorphism in the marking of the construction (@cor:no-del-pezzo-involution-coble-cover).

The first strategy uses more existing geometry, but it requires careful normalization and monodromy arguments that cannot be replaced by the phrase “restrict the semifan.”

## Dependency graph for further work {#sec-dependency-graph}

The [goal and dependency table](#sec-coble-goals-and-dependencies) is the common order for this chapter and the GitHub tree. Its first input is the actual surface, cover, polarization and contracted-pair functors. Two branches then supply the stable-model construction:

- Geometric comparison supplies the relative divisor, involutions, contractions and the relation to the intended Coble objects (@thm:direct-projective-essential-image, @cor:direct-classical-coverage-fails, @prob:cover-singular-equivalence, @prob:period-diagram).
- Integral cusp classification supplies the acting group, cusp stabilizer images and complete chambers; those supply the affine data, surgeries and compatible triangulations (@prob:coxeter-completeness, @prob:affine-realization).

The branches meet at equivariant Kulikov and divisor models, the dlt quotient and the stable contraction (@prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj). Their component classification and geometric constancy statements then supply the direct semifan and KSBA comparison (@prob:component-classification, @prob:direct-semifan, @prob:autonomous-theorem, @prob:comparison-theorem). The final comparison cannot be a prerequisite of the degeneration construction that it uses.

The normalized arithmetic Heegner restriction is already proved. Decorated-root boundary Torelli and normality before normalization are additional geometric questions, with their own specified targets. Alternative strategies in @sec-strategies are alternatives: using one does not make every lemma of every other strategy necessary. Independent finite-order lifting computations require their own consumer and do not enter this chain merely because they involve the same lattice.

## Summary of results {#sec-status-ledger}

The table lists each statement, whether it is proved, and the section that proves or states it.

| Statement | Status | Section |
| :--- | :--- | :--- |
| Local invariant $(4,4)$ node construction | established | @sec-invariant-system |
| Local $\frac{1}{4}(1,1)$ quotient | established | @sec-cover-quotient |
| Explicit equivariant smoothing | established for the projective family | @sec-equivariant-smoothing |
| Coverage by the projective presentation | on complex geometric points: the essential image is the objects of period in $O$, with injectivity on isomorphism classes and the Klein-four inclusion (@thm:direct-projective-essential-image); the second-involution data on a fixed object is @prop:second-involution-fibre; it is a proper subset of the classical locus (@cor:direct-classical-coverage-fails). the universal family over the presented locus with its relative divisors is @thm:presented-universal-family — the descent of its polarization to the Coble quotient being @prop:relative-class-descends and its quotient family @prop:presented-quotient-family; its presented-stack Isom sheaves, the algebraicity of the presented quotient, the faithfulness of the covering arrows over an arbitrary base and the representability by algebraic spaces of the descended total families are @thm:presented-family-representability, which identifies the covering-arrow stack with that quotient. The automorphism sheaf of a presented tuple, and the comparison of all isomorphisms of tuples with the covering arrows on the presented locus, are @thm:presented-tuple-automorphism-sheaf. The 2-fibres of the enriched forgetful map at complex points are @prop:enriched-forgetful-two-fibres, and the essential image over a base is the section-and-descent criterion of @prop:enriched-essential-image-sections, decided there on point and constant bases; the 2-fibre where a section exists, the conditional statement of what the presented locus would need, and the finite locally free cover with its flat, smooth, proper, finitely presented quotient family --- projectivity being @prop:quotient-family-projectivity, with the relative class supplied by @prop:relative-class-descends and the Coble-family conditions, those on $A_f$ included, by @prop:af-cohomology --- are @prop:enriched-two-fibres-over-a-base and @prop:presented-quotient-family. Open: the comparison with all double covers carrying a $\tau$-lift (@prob:B21) and a model for the excluded walls; the descent of that family to the intrinsic stacks over a general base is @thm:unmarked-essential-image-and-two-fibres for the enriched essential image and its 2-fibres over a marking cover, and @thm:all-isomorphism-target for the fppf descent of the complete $\mathfrak F_{\mathrm{all}}$-objects, its representable $\mathrm{Isom}$ sheaves and diagonal, whose covering-arrow comparison is decided on the presented objects, leaving essential surjectivity as the only atlas input (@thm:atlas-inputs-for-the-presented-locus) | @sec-projective-coverage |
| The direct period image misses every $(-2)$-Heegner divisor of $T_\Co$ | proved | @thm:direct-period-misses-root-walls |
| Target theorem A, first clause | the cover-stack universal monodromy and smooth period loci are established in @thm:gamma-co-is-the-stack-monodromy and @lem:d2-degree-two-base; the auxiliary direct functor, its coarse image and stack comparison remain @prob:cover-singular-equivalence and @prob:period-diagram | @sec-autonomous-target |
| Target theorem A, clause three, the cusps | the cusp lattice is one lattice at every cusp (@thm:one-cusp-lattice), computed at the four public representatives: rank $9$, determinant $512$, signature $(1,8)$, $2$-elementary with $a=9$, $\delta=1$, that is $I_{1,8}(2)$ (`computations/reports/coble_671-four-cusps-run.txt`); the cusps themselves are four $0$-cusps and seven $1$-cusps (@prop:coble-cong-point-stabilizer(3), @cor:coble-heegner-integral-plane-descent), and the semifans at the four $0$-cusps are @thm:coble-pair-semifan | @sec-autonomous-target |
| Target theorem A, clause three, the diagrams | The four arithmetic stabilizer images and complete reflection chambers are proved in @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers: AN types $10a,10i,10f,10c$, with $9,11,10,13$ walls. The nine-wall unpolarized chamber is the degree-two cusp-$2$ case only. The exact root orbits are @prop:coble-cusp-root-orbits. The open geometric target is the actual marked-curve and stable-contraction comparison, including direct relevance and complete Type II/III realization; it is not another finite arithmetic census. | @sec-coxeter; @warn:coble-marking |
| Target theorem A, clause two | not established; it waits on @sec-coble-dlt and on the diagrams above | @sec-autonomous-target |
| Integral and projective sign holonomy | The scalar-twist family realizes $-\id_T$ on the cover stack; deck inertia prevents integral descent to the surface or coarse space. Projective data descend through deck rigidification. The specified effective plane-presentation lift retains its separate sign question. | @thm:no-loop-carries-the-sign; @qst:gamma-co-sign-is-realised |
| The level sets of the discriminant forms of $S_\Co$ and $T_\Co$ | computed exactly: $528$, $496$, $496$, $528$ and $528$, $528$, $496$, $496$ over the $2048$ classes | @rmk:coble-discriminant-levels |
| A primitive $(-4)$-class in $T_{\Co,b}\intersect\Pic$ at the member $b_\star$ | proved, with the class $D_{1,+}-\widehat\iota_{\Co,b_\star}(D_{1,+})$ of two components of split ruling fibres | @thm:direct-period-meets-minus-four |
| $T_{\Co}\cong\langle2\rangle\oplus U(2)\oplus E_8(2)$ | established | @sec-orthogonal-complement |
| $S_{\Co}$ and the composite involution | established as lattice calculations | @sec-coble-involution |
| Labeled embedding uniqueness | required theorem | @sec-labeled-lattice-data |
| Degree-$2$ class is quasipolarized on $\wV$ | established | @sec-resolved-diagram |
| $\lvert-2K_{\widetilde V}\rvert=\{C\}$ generically | established | @sec-anti-bicanonical |
| Stable divisor $R^\sharp$ and numerical formulas | established on the projective one-node locus | @sec-ramification-divisor |
| Open KSBA pair $(V^\sharp,\epsilon R^\sharp)$ | established fiberwise on the general locus | @sec-canonical-contraction |
| Direct moduli equivalence in families | required theorem | @sec-singular-moduli |
| Comparison of the four groups | the four-label image equals the Heegner group and the positive half of the congruence group; the latter inclusion has index two. The member's chamber group equals that positive half generically and is strictly smaller at the stated special member (@cor:four-groups-decided; @cor:g3-g4-decided); the memberwise chamber condition differs at @thm:chamber-subscript-image. No equivalence of geometric functors follows from this equality alone | @sec-four-groups |
| Full orthogonal stabilizer exact sequence | established lattice lemma | @sec-stabilizer-sequence |
| Unpolarized cusp count | established with standard lattice input | @sec-unpolarized-cusps |
| Stable cusp count: $527$ $0$-cusps and $189\,720$ $1$-cusps | established; the $0$-cusp count is @thm:coble-zero-cusp-count(2) | @sec-finite-orbits |
| Finite $O(A)$ orbit tables | established computation | @sec-finite-orbits |
| Unpolarized Coxeter chamber | established | @sec-unpolarized-coxeter |
| Polarized wall-slice arrangements | established computations | @sec-wall-slices |
| Polarized Coble Coxeter diagrams | the lattice is one, $I_{1,8}(2)$, at every cusp (@thm:one-cusp-lattice); the folded diagrams at the four stabilizer images are not established | @sec-coxeter |
| The tuple of integral-affine data | defined; realization open | @sec-coble-integral-affine-tuple |
| Direct dlt and stable-model theorem | open | @sec-coble-dlt |
| Exact Coble semifans | established at the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ by restriction, with the effective marking given by @thm:semifan-restriction (the actual group is determined by @thm:gamma-co-is-the-stack-monodromy, and @thm:o2-positive-parabolic-families proves that no line orbit splits); no marking at the one $0$-cusp of $F^{\mathrm{un}}_\Co$ | @sec-direct-semifans, @sec-coble-pair-semifan |
| Normalized arithmetic Heegner restriction | proved by @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures; direct stable-family identification and any comparison before normalization remain separate | @sec-heegner-target |
| Target theorem B | its arithmetic group and normalization inputs are stated above; the geometric family, divisor, stable-limit and boundary comparisons remain the precisely scoped assertions of @prob:comparison-theorem | @sec-heegner-target |

: Statements of the report and the sections that prove or state them. {#tbl-status-ledger}

## Residual open points {#sec-residual-open-points}

1. The descent category of the degree-$2$ class on the singular Coble model---Cartier line bundle, reflexive sheaf, or numerical class in special families---is open and must be fixed as part of the direct moduli theorem.
   The generic projective model supports the stated numerical and ampleness properties.

2. The family-theoretic construction of the canonical cover and simultaneous resolution is the cover--singular equivalence theorem (@prob:cover-singular-equivalence) together with the root-marked universal-family lemma of Strategy A (@prob:A2).

## Source map {#sec-source-map}

The following references indicate where the standard theories used in this report may be consulted.

- AEGS [@AEGS25] is the controlling model for the projective diagram, unique embedding chain, cusp folding, integral-affine quotient models, generalized Coxeter semifans, and the finite/no-further-coarsening step.

- Nikulin [@Nik80] is the primary source for even $2$-elementary lattices, discriminant forms, and primitive embeddings.

- Namikawa [@Nam85] and Sterk [@Ste91] control the Enriques period and cusp theory used in the Heegner strategy.

- Dolgachev--Kond\=o [@DK13] treat orthogonal modular descriptions of classical Coble surfaces.

- Vinberg [@Vin72; @Vin75] supplies the reflection-group algorithms and Coxeter theory.

- Alexeev--Engel and related work [@AE22; @AE23; @AEH21; @AET23; @ABE22] supplies recognizable divisors, integral-affine models, and semitoroidal normalizations of K3 moduli.

- Koll\'ar, Koll\'ar--Mori, Koll\'ar--Xu, and Birkar [@KM98; @Kol23a; @KX20; @Bir23] supply the MMP and KSBA framework.

- Kulikov, Persson--Pinkham, Friedman--Scattone, Gross--Hacking--Keel, Engel, and Engel--Friedman [@Kul77; @PP81; @FS86; @GHK15a; @GHK15b; @Eng18; @EF21] supply the degeneration and integral-affine background.

- The Stacks Project [@Stacks] is a general reference for relative spectra, finite morphisms, normalization, descent, and family-theoretic language.

## The acceptance items, item by item {#sec-a20-status}

The issue's acceptance is a list, and this section holds it in one place: each entry, whether it is settled, and the statement that settles it. A settled entry cites the block or the record that decides it; an open one names the input it waits on. Nothing here is new mathematics, and no entry is claimed settled without the statement beside it.

| entry | status | decided by, or waiting on |
|:---|:---|:---|
| A20 1(a) | met | `computations/reports/coble_a20-owner-capabilities-run.txt`, lines 7 and 23: $T_\Co$ of determinant $-2048$ and signature $(2,9)$, and `discriminant_representation_is_surjective()` returning `True` |
| A20 1(b) | met | the same transcript, lines 15 and 17--18: the typed isometry to $A_{T_\En}(-1)$, the twisted identity on all $1024$ classes, $1024$ distinct images |
| A20 1 | decided at the Heegner/congruence reading; direct memberwise equality refuted | $\Gamma^{\mathrm{Hdg}}_{\Co,2}=\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$; generic direct equality and special-member strictness are @cor:four-groups-decided |
| A20 2 | decided: reflected labels conjugate, chamber-inclusive equality refuted | @thm:reflected-pair-integral-gluing for the actual integral reflected pair and @thm:chamber-subscript-image for the missing restriction at $b_\star$; the exact Picard rank is irrelevant to this counterexample |
| A20 3 | met | @thm:no-loop-carries-the-sign and @thm:sign-is-isotropy, with @thm:coble-block-sign-in-w for the word; the reduction to the block sign is @lem:sign-reduces-to-positive-plane |
| #720 (D1) | met, decided false | @cor:d1-minus-two-half for the $(-2)$ half, @thm:d1-minus-four-half for the $(-4)$ half with @cor:d1-concrete-witness, and the record `computations/reports/coble_663-d1-level-orbits-run.txt` |
| #720 (RI) | met, decided false | @prop:kernel-exceeds-short-roots; the surviving index is @qst:gamma-co-reflection-index |
| #720 (REL) | met | the block sign and $-\id_{T_\Co}$ lie in $W(T_\Co)$ (@thm:coble-block-sign-in-w, with the $2$-adic computation @lem:coble-2adic-closure-short-roots the odd-local coinvariant record `computations/reports/coble_663-rel-odd-local-perfection-run.txt`, and the spin-lift record `computations/reports/coble_663-rel-spin-lifts-run.txt`), so the block-diagonal section exists (@cor:coble-rel-section); the reduction to the explicit $k\in\Gamma(4)$ (@lem:block-sign-reduces-to-gamma-four) is no longer needed |
| #720 (INV) | met, decided false | @thm:chamber-subscript-is-a-condition; the part that holds is @lem:chamber-preserved-on-period |
| #720 $G_3$ | generic direct equality; memberwise identification refuted | @cor:g3-g4-decided; the chamber obstruction is @thm:chamber-subscript-image |
| #720 $G_4$ | strictly larger than $G_3$ | @cor:g3-g4-decided |

The precise labelled extension question is decided by @thm:reflected-pair-integral-gluing and the full memberwise equality is refuted by @thm:chamber-subscript-image. Neither conclusion depends on the Picard rank of $b_\star$. (REL) holds by @thm:coble-block-sign-in-w and @cor:coble-rel-section.

## Conclusion {#sec-conclusion}

The open geometry of the Coble compactification problem is governed by invariant nodal $(4,4)$ curves, a nodal K3 cover with two commuting involutions, the lattice $T_{\mathrm{Co}} \cong \langle2\rangle\oplus U(2)\oplus E_8(2)$, and the singular stable pair $(V^\sharp,\epsilon R^\sharp)$.

On the resolution, the degree-$2$ class is a quasipolarization, $|-2K|$ consists generically of one rational $(-4)$-curve, and the crepant dlt boundary is

\[
\frac{1+\epsilon}{2}C+\epsilon R_{\wV}.
\]

The open problems are the labeled embedding rigidity, complete Vinberg chambers, algebraic realization of this tuple of integral-affine data, intrinsic relevance of walls, and the comparison between the autonomous compactification and the normalized Enriques Heegner closure; the universal integral monodromy of the specified one-node cover-tuple stack is the four-label group by the marked-family proof of @thm:B25. Its sign is realized by the scalar-twist family, and the integral system does not descend to the coarse space (@thm:no-loop-carries-the-sign). The auxiliary-to-intrinsic functor comparison remains @prob:cover-singular-equivalence.

The autonomous strategy organizes these issues into direct Coble analogues of the AEGS theorem chain.
The Heegner strategy organizes them into arithmetic normalization, universal-family, and no-further-coarsening statements.
A complete proof may combine the two, but it must eventually identify their lattices, groups, divisors, cusp structures, semifans, and KSBA families as the same mathematical objects.

## References {.unnumbered}

::: {#refs}
:::
