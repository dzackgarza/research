---
title: "Degree-2 Coble Surfaces and the Coble Heegner Divisor"
subtitle: "Moduli, period quotients, and stable compactifications"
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
The final problem is to identify the normalization of the KSBA closure of that locus as an explicit @{term:def:semitoroidal-compactification}, including the arithmetic group, all Baily--Borel cusps, the cusp reflection chambers, the integral-affine and @{term:def:dlt-model/dlt-models}, the relevant semifans, and the toroidal versus strictly semitoroidal locus.

### Heegner restriction and direct Coble moduli {#sec-two-strategies}

1. **Heegner-restriction strategy.** Begin with the AEGS Enriques moduli problem and regard the Coble locus as the normalization of a fixed $(-2)$-Heegner component.
   The principal new work is to justify passage to arithmetic quotients, normalize the boundary restriction, solve the cusp lifting problem, identify the restricted semifans, and prove that the resulting KSBA family loses no moduli.

2. **Autonomous Coble strategy.** Define a direct moduli problem of K3 covers with a Coble involution, a commuting del Pezzo involution, a degree-$4$ class, and a distinguished exceptional root.
   Reproduce direct analogues of the AEGS period, cusp, Vinberg, integral-affine, dlt, recognizable-divisor, and semitoroidal theorems.
   Only after this independent theory is complete does one prove that it agrees with the Enriques Heegner construction.

The del Pezzo involution of the second strategy is an involution of the surface.
On the covers of the direct projective construction it exists and commutes with the Coble involution (@prop:tuple-of-the-construction).
On the covers of [@DK13, section 3], the isometry of $H^2(X,\ZZ)$ defined by the two isotropic summands of the polarization is not the action of an automorphism in the marking of the construction (@cor:no-del-pezzo-involution-coble-cover).

## Dependency graph for further work {#sec-dependency-graph}

The surface, cover, polarization and contracted-pair functors are the inputs to the [compactification problems](#sec-coble-goals-and-dependencies). Their stable-model construction requires geometric and arithmetic comparisons:

- Geometric comparison supplies the relative divisor, involutions, contractions and the relation to the intended Coble objects (@thm:direct-projective-essential-image, @cor:direct-classical-coverage-fails, @prob:cover-singular-equivalence, @prob:period-diagram).
- Integral cusp classification supplies the acting group, cusp stabilizer images and complete chambers; those supply the affine data, surgeries and compatible triangulations (@prob:coxeter-completeness, @prob:affine-realization).

The branches meet at equivariant Kulikov and divisor models, the dlt quotient and the stable contraction (@prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj). Their component classification and geometric constancy statements then supply the direct semifan and KSBA comparison (@prob:component-classification, @prob:direct-semifan, @prob:autonomous-theorem, @prob:comparison-theorem).

## Results and comparison questions {#sec-status-ledger}

| Mathematical statement | Reference |
| :--- | :--- |
| Invariant $(4,4)$ curves with one node give a local $\frac14(1,1)$ quotient and an equivariant smoothing to Enriques surfaces. | @sec-invariant-system; @prop:local-quarter; @prop:explicit-smoothing |
| The direct period image is $O/\Gamma_{\mathrm{lab}}$ and omits classical Coble periods. The forgetful map is injective on complex isomorphism classes. | @thm:direct-projective-essential-image; @cor:direct-classical-coverage-fails |
| On a fixed polarized cover in that image, the one-node $(4,4)$ auxiliary involution and contraction are unique, and every automorphism preserves them. | @prop:second-involution-fibre |
| The presented family has relative branch, ramification and exceptional divisors; its Coble quotient is smooth and projective, with the descended degree-two class. | @thm:presented-universal-family; @prop:presented-quotient-family; @prop:quotient-family-projectivity; @prop:relative-class-descends |
| The presented quotient is algebraic, and its covering arrows give all isomorphisms of presented tuples. The broader tuple groupoid satisfies fppf descent and has representable diagonal. | @thm:presented-family-representability; @thm:presented-tuple-automorphism-sheaf; @thm:all-isomorphism-target; @thm:atlas-inputs-for-the-presented-locus |
| Essential surjectivity is false on complex points: a retained involution $k$ has quotient canonical square $0$, against $8$ for all presented del Pezzo quotients, so $\mathcal P$ can only present its proper subcategory, not atlas the whole target. | @thm:presentation-fails-on-complex-points |
| Complex families over a finite-type base with a finite étale marking cover and period in $O$ admit the one-node enhancement; the enriched forgetful fibres are described by its descent data. | @prop:marked-tuple-algebraizes; @thm:unmarked-essential-image-and-two-fibres |
| The direct period image avoids the $(-2)$ mirrors of $T_\Co$ and meets a primitive $(-4)$ mirror. | @thm:direct-period-misses-root-walls; @thm:direct-period-meets-minus-four |
| The degree-two cover stack has the universal monodromy and smooth period loci specified in the cited theorems. Its comparison with the auxiliary direct functor is a separate question. | @thm:gamma-co-is-the-stack-monodromy; @lem:d2-degree-two-base; @prob:cover-singular-equivalence; @prob:period-diagram |
| The period lattice is $T_\Co\cong\langle2\rangle\oplus U(2)\oplus E_8(2)$. | @sec-orthogonal-complement |
| The discriminant-form level counts of $S_\Co$ are $528,496,496,528$; those of $T_\Co$ are $528,528,496,496$, over $2048$ classes. | @rmk:coble-discriminant-levels |
| The four degree-two $0$-cusps all have lattice $I_{1,8}(2)$, of rank $9$, determinant $512$, signature $(1,8)$ and invariants $a=9$, $\delta=1$. There are seven $1$-cusps. | @thm:one-cusp-lattice; @prop:coble-cong-point-stabilizer(3); @cor:coble-heegner-integral-plane-descent |
| The four arithmetic cusp groups have chambers of AN types $10a,10i,10f,10c$, with $9,11,10,13$ walls. The nine-wall unpolarized chamber is the degree-two cusp-$2$ case. | @thm:coble-four-arithmetic-cusp-groups; @prop:coble-recorded-facets-are-arithmetic-chambers; @prop:coble-cusp-root-orbits |
| The stable orthogonal group has $527$ $0$-cusps and $189\,720$ $1$-cusps. | @sec-finite-orbits |
| The degree-two class on $\wV$ is nef and big, and $|-2K_{\wV}|=\{C\}$ on the one-node locus. | @prop:quasipolarization; @prop:antibicanonical-system |
| The ramification divisor satisfies $R_{\wV}\sim2L+K_{\wV}$; its contraction gives the open stable pair $(V^\sharp,\epsilon R^\sharp)$. | @prop:ramification-numerics; @sec-canonical-contraction |
| The four-label chosen-component image is the Heegner group and the positive half of the @{term:def:congruence-group/congruence-group}. A member's chamber subgroup equals it generically and is smaller at the specified special member. | @cor:four-groups-decided; @cor:g3-g4-decided |
| The scalar-twist family realizes $-\id_T$ on the cover stack. Deck inertia obstructs integral descent to the surface or coarse space; projective data descend through deck rigidification. | @thm:no-loop-carries-the-sign; @qst:gamma-co-sign-is-realised |
| The normalized arithmetic Heegner closure has the four restricted semifans, with their effective relevance markings. | @thm:coble-semitoroidal-normalized-closure; @cor:coble-polarized-semitoroidal-closures; @thm:coble-pair-semifan |
| Intrinsic root-to-curve relevance, direct dlt models, complete Type II/III realization and comparison of the stable families remain the geometric compactification problems. | @warn:coble-marking; @sec-coble-dlt; @prob:comparison-theorem |

: Results and the corresponding mathematical statements. {#tbl-status-ledger}

## Residual open points {#sec-residual-open-points}

The contraction of @thm:coble-relative-degree-two-contraction has a descended Cartier line bundle of degree two and commutes with arbitrary base change. Over the bare contracted target, the remaining question is the existence and ambiguity of a simultaneous minimal resolution (@qst:coble-relative-degree-two-polarization).

The canonical cover, auxiliary involution and fixed divisor must be compared in families in @prob:cover-singular-equivalence. The root-marked universal-family question is @prob:A2.

## Source map {#sec-source-map}

| Topic | Sources |
| :--- | :--- |
| Projective diagrams, uniqueness of embedding chains, cusp folding, integral-affine quotient models, @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans}, and finiteness and absence of further coarsening | [@AEGS25] |
| Even $2$-elementary lattices, discriminant forms and primitive embeddings | [@Nik80] |
| Enriques periods and cusps | [@Nam85; @Ste91] |
| Orthogonal modular descriptions of classical @{term:def:coble-surface/coble-surfaces} | [@DK13] |
| Reflection-group algorithms and Coxeter theory | [@Vin72; @Vin75] |
| Recognizable divisors, integral-affine models and semitoroidal normalizations of K3 moduli | [@AE22; @AE23; @AEH21; @AET23; @ABE22] |
| The MMP and KSBA framework | [@KM98; @Kol23a; @KX20; @Bir23] |
| Degenerations and integral-affine geometry | [@Kul77; @PP81; @FS86; @GHK15a; @GHK15b; @Eng18; @EF21] |
| Relative spectra, finite morphisms, normalization, descent and families | [@Stacks] |

## Arithmetic comparisons {#sec-a20-status}

The period lattice has determinant $-2048$ and signature $(2,9)$. Its discriminant representation is surjective, and the associated twisted discriminant isometry is verified on all $1024$ classes in `computations/reports/coble_a20-owner-capabilities-run.txt`. The group comparison is
$$
\Gamma^{\mathrm{Hdg}}_{\Co,2}
 =\Gamma^\theta_\Co
 =\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co)
$$
(@cor:four-groups-decided). The reflected labels are integrally conjugate (@thm:reflected-pair-integral-gluing), but the chamber condition gives a proper subgroup at the special member of @thm:chamber-subscript-image.

The $(-2)$ and $(-4)$ root-orbit comparisons are @cor:d1-minus-two-half and @thm:d1-minus-four-half. The level-two kernel exceeds the subgroup generated by the specified short roots (@prop:kernel-exceeds-short-roots); its index is @qst:gamma-co-reflection-index. The block sign and $-\id_{T_\Co}$ belong to $W(T_\Co)$ by @thm:coble-block-sign-in-w, yielding the block-diagonal section of @cor:coble-rel-section.

## Stable-pair comparison {#sec-conclusion}

On the one-node resolution, the log-crepant boundary is
$$
\frac{1+\epsilon}{2}C+\epsilon R_{\wV}.
$$
The comparison problem is to identify its direct stable degenerations, intrinsic wall relevance and KSBA families with those of the normalized Enriques Heegner closure (@prob:comparison-theorem). The auxiliary-to-intrinsic comparison is @prob:cover-singular-equivalence.

## References {.unnumbered}

::: {#refs}
:::
