---
unit: research-program
status: conjectural
tags:
  - nodal-enriques
  - non-2-elementary
  - moduli
---

# The nodal Enriques moduli program {#sec-nodal-enriques-moduli-program}

## Setting

::: {#def:nodal-enriques-surface .definition title="Nodal and unnodal" defines="nodal Enriques surface; unnodal Enriques surface; nodal-enriques-surfaces|nodal Enriques surfaces; nodal|nodal; unnodal|unnodal; initial-nodal|Nodal; initial-nodal-enriques-surfaces|Nodal Enriques surfaces"}

An @{term:def:enriques-surface} $Y$ is @{term:def:nodal-enriques-surface/nodal} if it contains a smooth rational $(-2)$-curve, and @{term:def:nodal-enriques-surface/unnodal} otherwise [@CDL25, §5.6].
:::

::: {.definition #def:nodal-enriques-family title="Families of nodal Enriques surfaces" defines="nodal Enriques family; mc-m-nod|$\mcM_{\Nod}$"}

Over a @{term:def:calculus-integrable/complex-scheme} $B$, a @term:def:nodal-enriques-family is a smooth proper family of algebraic spaces $Y\to B$ with every @{term:def:base-scheme/geometric-fibre} a @{term:def:nodal-enriques-surface}. These families, with cartesian @{term:def:isomorphism-of-objects/isomorphisms}, define $\mcM_{\Nod}$ on the fppf site. A chosen @{term:def:nodal-curve/nodal-curve}, @{term:def:numerical-polarization/polarization}, and K3 cover are separate extra data.
:::

::: {.definition #def:nodal-enriques-curve-family title="A chosen nodal curve in a family" defines="nodal Enriques family with a chosen curve; mc-m-nod-curve|$\mcM_{\Nod}^{\mathrm{curve}}$"}

A @term:def:nodal-enriques-curve-family is $(Y\to B,C\subset Y)$, where $Y\to B$ is a @term:def:nodal-enriques-family and $C$ is a relative effective Cartier divisor, smooth and proper over $B$, whose @{term:def:base-scheme/geometric-fibres} are rational $(-2)$-curves. Denote its stack by $\mcM_{\Nod}^{\mathrm{curve}}$; @{term:def:isomorphism-of-objects/isomorphisms} preserve $C$. Forgetting $C$ gives
$$
\mcM_{\Nod}^{\mathrm{curve}}\longrightarrow\mcM_{\Nod}.
$$
:::

::: {.definition #def:nodal-enriques-numerical-family title="A relative numerical polarization" defines="numerically polarized nodal Enriques family; mc-m-nod-h-num|$\mcM_{\Nod,h}^{\mathrm{num}}$"}

Fix an $\Orth(E_{10})$-orbit of a @{term:def:saturation/primitive} positive class $h\in E_{10}$. For a family $Y\to B$, put $\operatorname{Num}_{Y/B}=\operatorname{Pic}_{Y/B}/\operatorname{Pic}^{\tau}_{Y/B}$, the fppf quotient by fibrewise numerically trivial classes. A @term:def:nodal-enriques-numerical-family of type $h$ is $(Y\to B,\eta)$ with $Y\to B$ a @term:def:nodal-enriques-family and $\eta\in\operatorname{Num}_{Y/B}(B)$ @{term:def:ample-line-bundle} of type $h$ on every @{term:def:base-scheme/geometric-fibre}. Its stack is $\mcM_{\Nod,h}^{\mathrm{num}}$; @{term:def:isomorphism-of-objects/isomorphisms} preserve $\eta$. Requiring $\eta$ to be big and @{term:def:nef-cone/nef} instead defines the corresponding numerically quasipolarized problem. The distinction between @{term:def:ample-line-bundle} and big and @{term:def:nef-cone/nef} is the one in @def:numerical-polarization and [@GH15, §3, Lemma 3.1].
:::

::: {.definition #def:nodal-enriques-line-bundle-family title="A line-bundle polarization" defines="line-bundle polarized nodal Enriques family; mc-m-nod-h-lb|$\mcM_{\Nod,h}^{\mathrm{lb}}$"}

A @term:def:nodal-enriques-line-bundle-family of type $h$ is $(Y\to B,L)$ with $Y\to B$ a @term:def:nodal-enriques-family and $L$ a @{term:def:ample-line-bundle/relatively-ample} line bundle whose numerical class has type $h$. Its stack is $\mcM_{\Nod,h}^{\mathrm{lb}}$; an @{term:def:isomorphism-of-objects/isomorphism} includes an @{term:def:isomorphism-of-objects/isomorphism} of the line bundles. Sending $L$ to its relative Picard class, and then to its numerical class, gives forgetful @{term:def:cells/morphisms} to the relative-Picard-class problem and to $\mcM_{\Nod,h}^{\mathrm{num}}$. Scalar automorphisms of $L$ are retained in the first stack. A section of the relative Picard sheaf is not the choice of a representing line bundle on $Y$.
:::

The fibrewise polarized and numerically polarized objects are those of [@GH15, §§1 and 3]. @{term:def:isomorphism-of-objects/initial-isomorphisms} of polarized objects preserve the chosen class.

::: {.proposition #prop:nodal-enriques-period-locus title="The nodal period locus"}

Let $\mch_{-4,\mathrm{ev}}$ be the union of hyperplanes in the Enriques @{term:def:hsd-period-domain/period-domain} @{term:def:orthogonal-complement/orthogonal} to @{term:def:saturation/primitive-vectors} $v\in\ten$ with $v^2=-4$ and $\divisibility_{\ten}(v)=2$. The @{term:def:hsd-period-domain/period} locus parametrizing @{term:def:nodal-enriques-surface/nodal-enriques-surfaces} is
$$
F_{\Nod}=\qty{\mch_{-4,\mathrm{ev}}\setminus\mch_{-2}}/\Orth(\ten),
$$
with the two-component period-domain convention. It is @{term:def:irreducible-closed-subset/irreducible} and quasiprojective of dimension nine [@CDL25, Theorem 5.6.2; @GH15, §3]. For a very general @{term:def:nodal-enriques-surface}, the Picard @{term:def:lattice/lattice} of its K3 cover and its @{term:def:orthogonal-complement/orthogonal-complement} are
$$
S_{\Nod} = \generators{-4}\oplus U \oplus E_8(2),
\qquad
T_{\Nod} \definedas S_{\Nod}^\perp \cong \generators{4}\oplus U \oplus E_8(2),
$$
where the @{term:def:primitive-embedding} is the Cayley-lattice embedding of [@CDL25, Definition 5.6.3 and the following paragraph].
:::

::: {.proof}
The difference of the two disjoint lifts of a @{term:def:nodal-curve/nodal-curve} has square $-4$.
Its pairing with an anti-invariant vector is twice the pairing with either chosen lift, up to sign.
It is @{term:def:saturation/primitive} by evenness, so its @{term:def:lattice-divisibility/divisibility} is two since the @{term:def:metric-dual/discriminant-group} has @{term:def:exponent-of-abelian-group/exponent} two.
Conversely [@Nam85, Proposition 6.2] gives a @{term:def:nodal-enriques-surface} on these @{term:not:hyperbolic-polytope-setting/mirrors} away from the root arrangement.
The single @{term:def:group-orbit/orbit} in [@Nam85, Theorem 2.15] and the @{term:def:period-map/period} theorem [@CDL25, Theorem 5.6.2] give irreducibility and quasi-projectivity.
Each @{term:not:hyperbolic-polytope-setting/mirror} cuts the ten-dimensional [domain]{.other-sense} by one dimension.

In the Cayley embedding of [@CDL25, Definition 5.6.3] the copy of $U(2)$ is generated in $U\oplus\generators{-4}$ by $2f+g+e$ and $g$, with $f\cdot g=1$ and $e^2=-4$.
Their @{term:def:orthogonal-complement/orthogonal} vector $2g+e$ has square $-4$.
The embedding supplies the stated @{term:def:saturation} together with $E_8(2)$.
A very general @{term:def:period-map/period} has no additional integral classes.
On the anti-invariant side the perpendicular to $e'-f'$ in $U(2)$ is generated by $e'+f'$ of square four, giving $T_{\Nod}$.
:::

::: {.proposition #prop:nodal-embedding-forms title="Two forms of the embedding $\sen\injects S_{\Nod}$"}

Let $U(2) = \generators{e,f}$, $U = \generators{\tilde e,\tilde f}$ and $\generators{-4} = \generators{h}$.
The map
$$
j_1\colon ((e,f), x) \mapsto \qty{(2\tilde f + \tilde e + h,\ \tilde e),\ x},
$$
the identity on the $E_8(2)$ factor, is a @{term:def:primitive-embedding/primitive-embedding} $\sen\injects S_{\Nod}$ [@CDL25, Def. 5.6.3, p. 561].
The map
$$
j_2\colon ((e,f), x) \mapsto \qty{(\tilde f,\ 2\tilde e + \tilde f + h),\ x},
$$
the identity on the $E_8(2)$ factor, is the composite $\tau\circ j_1\circ\sigma$, where $\sigma$ is the isometry $e\leftrightarrow f$ of $\sen$ and $\tau$ is the isometry $\tilde e\leftrightarrow\tilde f$ of $S_{\Nod}$, both the identity on the other summands.
Hence $j_2$ is also a @{term:def:primitive-embedding}.
:::

::: {.proof}

The map $j_1\circ\sigma$ sends $e\mapsto\tilde e$ and $f\mapsto 2\tilde f+\tilde e+h$.
Then $\tau$ sends these to $\tilde f$ and $2\tilde e+\tilde f+h$, which is $j_2$.
A composite of a @{term:def:primitive-embedding} with isometries of the @{term:def:codomain-of-a-map/source} and of the @{term:def:codomain-of-a-map/target} is a @{term:def:primitive-embedding}.
:::

## The program

::: {#qst:nodal-enriques-baily-borel-boundary .question title="The complete nodal boundary and compactification programme"}

Determine the Baily--Borel boundary, all cusp incidences, @{term:def:dlt-model/dlt-models}, polarized integral-affine structures, and KSBA @{term:def:ksba-compactification/stable} limits for the @{term:def:nodal-enriques-surface/nodal} Enriques moduli problem and its specified polarized enhancements. The degree-two construction must be compared with the stable-pair compactification of [@AEGS25]; the @{term:def:lattice/lattice} embedding @prop:nodal-embedding-forms supplies a period-lattice input, while the family, @{term:def:group/group}, and stable-model [comparisons]{.other-sense} are the questions below.
:::

::: {.question #qst:nodal-family-period-comparison title="The nodal stack and its period presentation"}


Research: [research#873](https://github.com/dzackgarza/research/issues/873), [research#871](https://github.com/dzackgarza/research/issues/871).

Compare the family stacks above with families of K3 covers with @{term:def:enriques-surface/enriques-involution} and with Cayley-lattice-polarized K3 families. Determine the @{term:def:base-scheme/fibres} and inertia of the forgetful @{term:def:cells/morphisms}, the descent of the cover and its cohomology, and the role of choosing a curve or only its class. Relate these stacks to the @{term:def:hsd-period-domain/period} locus of @prop:nodal-enriques-period-locus and its normalization, including points with several @{term:def:nodal-curve/nodal-curves}. A @{term:def:nodal-enriques-surface} here is smooth and contains a $(-2)$-curve; a surface with an @{term:def:ordinary-double-point} is a different object.

For a chosen hyperplane $v^\perp$, compare the actual universal monodromy with the restriction @{term:def:codomain-of-a-map/image}
$$
\operatorname{im}\!\qty{\operatorname{Stab}_{\Orth^+(\ten)}(\ZZ v)
\longrightarrow\Orth^+(T_{\Nod})},
\qquad T_{\Nod}=v^{\perp\ten},
$$
and, for numerical type $h$, with the corresponding @{term:def:codomain-of-a-map/image} from $\operatorname{Stab}_{\Gamma_h^+}(\ZZ v)$, where $\Gamma_h^+$ is the polarized Enriques @{term:def:group/group} of [@GH15, §3, equation (5)]. Distinguish preservation of $v$, of its line, and of a chosen curve; identify the @{term:def:period-map/period} open set and any central or Weyl quotient. Determine whether these @{term:def:group/groups} equal $\Orth^+(T_{\Nod})$ or its @{term:def:discriminant-rep/discriminant-kernel}.
:::

::: {.question #qst:nodal-cusp-incidence title="Integral cusp classification for the correct nodal groups"}


Research: [research#873](https://github.com/dzackgarza/research/issues/873), [research#871](https://github.com/dzackgarza/research/issues/871).

For the @{term:def:group/groups} obtained in @qst:nodal-family-period-comparison, classify @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, and incident flags in $T_{\Nod}$, with integral representatives and @{term:def:group-orbit/stabilizers}. Compute every $I^{\perp T_{\Nod}}/I$ and the induced maps to the Enriques boundary. Account for the order-four discriminant summand in @prop:nodal-transcendental-not-two-elementary; the two-elementary Coble calculations do not automatically apply. Distinguish the normalized hyperplane quotient from the @{term:def:codomain-of-a-map/image} of its boundary in the ambient compactification.
:::

::: {.question #qst:nodal-ksba-comparison title="Stable pairs, integral-affine limits, and the nodal closure"}


Research: [research#873](https://github.com/dzackgarza/research/issues/873), [research#871](https://github.com/dzackgarza/research/issues/871).

For the degree-two numerical problem, specify the actual @{term:def:nodal-enriques-surface/nodal} locus inside the AEGS family of Enriques @{term:def:ksba-compactification/stable-pairs} and construct its reduced closure and normalization. Determine how smooth quasipolarized @{term:def:nodal-enriques-surface/nodal} surfaces, their ADE contractions, and the @{term:def:ample-line-bundle} models in [@AEGS25, §2] compare on families. State which data the @{term:def:ksba-compactification/stable-pair} remembers and whether its normalization is the compactification of the same moduli problem identified above.

For every cusp and admissible monodromy invariant $\lambda$, use the polarized integral-affine construction and the equivariant Kulikov/@{term:def:dlt-model/dlt-models} of [@AEGS25, §4] to determine the @{term:def:ksba-compactification/stable-pair}, its [gluing data]{.other-sense}, and its stratum. Identify the relevant and irrelevant @{term:not:coxeter-polytope-faces/walls} by constancy of the @{term:def:ksba-compactification/stable} combinatorial type; prove compatibility at one-dimensional cusps and determine the @{term:def:semitoroidal-compactification/semifan} of the normalized closure. Compare the resulting compactification with $\mcM_{\Nod}$ under the forgetful @{term:def:cells/morphism}.
:::

::: {.proposition #prop:nodal-transcendental-not-two-elementary title="$T_{\Nod}$ is not $2$-elementary"}

The discriminant @{term:def:group/group} of $T_{\Nod} = \generators{4}\oplus U\oplus E_8(2)$ is
$$
A^\sharp_{T_{\Nod}} \cong \ZZ/4\ZZ\oplus(\ZZ/2\ZZ)^{8},
$$
so $T_{\Nod}$ is not $2$-elementary (@def:p-elementary).
:::

::: {.proof}

The @{term:def:metric-dual/dual-lattice} of an @{term:def:orthogonal-sum/orthogonal} direct sum is the direct sum of the @{term:def:metric-dual/dual-lattices}, so $A^\sharp_{T_{\Nod}} = A^\sharp_{\generators4}\oplus A^\sharp_U\oplus A^\sharp_{E_8(2)}$.
For $\generators{4} = \ZZ h$ with $h^2 = 4$, the @{term:def:metric-dual/dual-lattice} is $\ZZ\,h/4$, so $A^\sharp_{\generators4} = \ZZ/4\ZZ$.
The @{term:def:lattice/lattice} $U$ is unimodular, so $A^\sharp_U = 0$.
The @{term:def:lattice/lattice} $E_8$ is unimodular, so the @{term:def:metric-dual/dual-lattice} of $E_8(2)$ is $\tfrac12 E_8$ and $A^\sharp_{E_8(2)} = \tfrac12E_8/E_8\cong(\ZZ/2\ZZ)^8$.
The class of $h/4$ has order $4$, so $A^\sharp_{T_{\Nod}}$ is not isomorphic to $(\ZZ/2\ZZ)^a$ for any $a$.
:::

::: {.proposition #prop:nodal-two-elementary-arithmetic-model title="A two-elementary model of the full nodal arithmetic quotient"}

Put
$$
N=\langle4\rangle\perp U\perp E_8(2),\qquad
N'=\langle2\rangle\perp U(2)\perp E_8.
$$
After the rational identification and positive rescaling in [@DK13, Theorem 6.2], their full @{term:def:lattice-isometries/orthogonal-groups} have the same action on the @{term:def:hsd-period-domain/period-domain}. Consequently their full @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, and the @{term:def:group-orbit/orbits} of rational @{term:def:isotropic-subspace/isotropic} lines, planes and incidence flags, are identified. Here $A_N\cong\ZZ/4\oplus(\ZZ/2)^8$, whereas $A_{N'}\cong(\ZZ/2)^3$; the @{term:def:lattice/lattices} are not integrally isometric.
:::

::: {.proof}
In the common rational space write
$$
K=N'(1/2)=\langle1\rangle\perp U\perp E_8(1/2).
$$
Then $K^\vee=\langle1\rangle\perp U\perp E_8(2)$ and its even-norm sublattice is $N$. Thus every isometry of $K$ @{term:def:group-orbit/preserves} $N$. Conversely $N^\vee=\langle1/4\rangle\perp U\perp E_8(1/2)$, and $K/N$ consists exactly of the classes of integral discriminant @{term:not:lattice-basic-invariants}: the $\ZZ/4$ generator has @{term:not:lattice-basic-invariants} $1/4$, while the $E_8(2)$ discriminant @{term:not:lattice-basic-invariants/norms} are integral. This characterizes $K$ intrinsically inside $N^\vee$, so every isometry of $N$ @{term:def:group-orbit/preserves} $K$. Therefore $\Orth(N)=\Orth(K)$ in the common rational space. Scaling $K$ by two gives $N'$ and changes neither its isometries nor its @{term:def:isotropic-subspace/isotropic-subspaces} or @{term:def:hsd-period-domain/period-domain}. The same @{term:def:group/group} therefore has the same @{term:def:group-orbit/orbits} and incidence on the common rational @{term:def:isotropic-subspace/isotropic-subspaces}. @{term:def:saturation/initial-primitive} integral representatives are recovered separately by intersecting those subspaces with $N$ and $N'$.
:::

This supplies an [arithmetic]{.other-sense} method for the full-group @{term:def:nodal-enriques-surface/nodal} quotient. For a smaller monodromy or marking subgroup, transport that specified subgroup and its @{term:def:group-orbit/stabilizers} through the rational identification; full-group @{term:def:group-orbit/orbit} counts cannot replace them. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:isomorphism-of-objects/isomorphism} is not a [comparison]{.other-sense} of @{term:def:nodal-k3-surface/nodal} family stacks, @{term:def:numerical-polarization/polarization} chambers, hyperplane arrangements or @{term:def:ksba-compactification/ksba-compactifications}. Those are the remaining questions @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence and @qst:nodal-ksba-comparison.


## Known results on nodal Enriques surfaces

::: {.proposition #prop:nodal-enriques-known-results title="Automorphisms, Reye congruences, derived categories and rationality"}

1. Let $Q$ be the quadratic form of @{term:def:coxeter-subdiagram/rank} $10$ of the Dynkin diagram $T_{2,4,6}$, let $W$ be its @{term:def:weyl-group}, and let $\overline W(2)$ be the unique normal subgroup of $W$ that contains the $2$-congruence subgroup $W(2)$ and has $W/\overline W(2)\cong\mathrm{Sp}(8,\mathbb F_2)$.
   Over an @{term:def:algebraically-closed-field} of @{term:def:characteristic-of-field/characteristic} $p\notin\theset{2,3,5,7,17}$, the @{term:def:endomorphism-monoid/automorphism-group} of a generic @{term:def:nodal-enriques-surface/nodal} @{term:def:enriques-surface} is isomorphic to $\overline W(2)$, and any two [nonsingular]{.other-sense} rational curves on a generic @{term:def:nodal-enriques-surface} differ by an automorphism of the surface [@CD85, Thms. 1 and 3].

2. Every classical @{term:def:nodal-enriques-surface} $X$ is a Reye congruence: $X$ has a Fano @{term:def:numerical-polarization/polarization} $H$ whose @{term:def:cells/morphism} $\varphi_H\colon X\to\PP^5$ maps $X$ onto a @{term:def:polarization/nondegenerate} surface (@def:nondegenerate-projective-variety) of [degree]{.other-sense} $10$ and factors through a smooth quadric hypersurface [@MMV24, Def. 3.1 and Thm. 1.1].

3. Let $S$ be the @{term:def:nodal-enriques-surface} of a quartic symmetroid $D\subset\PP^3$, let $X$ be the @{term:def:nodal-enriques-surface/nodal} quartic double solid ramified in $D$, and let $X^+$ be a small resolution of $X$.
   Let $\mathcal A_S\subset D^b(S)$ be the @{term:def:orthogonal-complement/orthogonal} subcategory of the completely @{term:def:orthogonal-complement/orthogonal} exceptional collection $\theset{\mathcal O_S(-F_i^+)}_{i=1}^{10}$, where $F_i^+$ is the half-fibre of the $i$-th [elliptic]{.other-sense} pencil on $S$ corresponding to $X^+$ as in [@IK15, Remark 4.4].
   There is a semiorthogonal decomposition $D^b(X^+) = \generators{\mathcal A_{X^+},\ \mathcal O_{X^+}(-h),\ \mathcal O_{X^+}}$, with $\mathcal O_{X^+}(h)=p^*\mathcal O_{\PP^3}(1)$ for the natural @{term:def:cells/morphism} $p:X^+\to\PP^3$ and $\mathcal A_{X^+} = \generators{\mathcal O_{X^+}(-h),\mathcal O_{X^+}}^\perp$, and $\mathcal A_{X^+}\cong\mathcal A_S$ [@IK15, §1, Prop. 3.8 and Thm. 4.3].

4. Over $\CC$ the coarse moduli space of @{term:def:nodal-enriques-surface/nodal-enriques-surfaces} is rational [@DK13, Thm. 6.4].
:::

::: {.proof}
For the generic @{term:def:nodal-enriques-surface/nodal} case the @{term:def:characteristic-of-field/characteristic} exclusions are those of [@CD85, Theorems 1 and 3].
The first @{term:def:group/group} identification uses the @{term:def:codomain-of-a-map/inverse-image} of the indicated congruence quotient, and the @{term:def:group-orbit/orbit} assertion is transitivity on the [nonsingular]{.other-sense} rational curves.
For a classical @{term:def:nodal-k3-surface/nodal} surface [@MMV24, Theorem 1.1] gives a Reye congruence.
Its Fano system and the quadric factorization are the description in [@MMV24, Definition 3.1].

For the symmetroid construction take the ten choices of half-fibres corresponding to the chosen small resolution as in [@IK15, Remark 4.4].
The exceptional pair on $X^+$ has the displayed @{term:def:orthogonal-sum/orthogonal} decomposition by [@IK15, Proposition 3.8].
With those compatible choices [@IK15, Theorem 4.3] identifies the remaining category with the @{term:def:orthogonal-complement/orthogonal} to the ten line bundles on $S$.
Finally the @{term:def:nodal-enriques-surface/nodal} case of [@DK13, Theorem 6.3] is birational to the second cuspidal-quintic locus of [@DK13, Theorem 4.1].
This gives rationality over $\CC$.
:::

Related: @{term:def:nodal-enriques-surface/initial-nodal} @{term:def:enriques-lattice/enriques-lattices} (@sec-nodal-enriques-lattices), [Coble families research program](#sec-coble-families-research-program), [Halphen index-2 moduli program](#sec-halphen-index-2-moduli-program).
