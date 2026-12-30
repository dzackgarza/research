# Proof strategies and research programs {#sec-strategies}

## Strategy A: normalize the Heegner closure inside the AEGS compactification {#sec-strategy-heegner}

### Outline {#sec-strategy-heegner-outline}

Fix a root $\alpha\in T_{\mathrm{En}}$ and let $\discriminant_\alpha$ be the corresponding degree-$2$ Heegner component.
Let

$$
\nu_{\mathrm{En}}:
\mcf_{\mathrm{En},2}^{\torfan_{\mathrm{En}}}
\too
\overline{\mcf}_{\mathrm{En},2}\uksba
$$

be the AEGS normalization map.
Take the normalization $H_\alpha$ of the closure of $\discriminant_\alpha$ in the [source]{.other-sense}.
The strategy is to identify $H_\alpha$ with the normalization of the Coble KSBA closure and compute its local semitoroidal structure.

### The Heegner comparison {#sec-strategy-heegner-chain}

::: {.remark #rmk:A1 title="A1. The root orbit and embedded component"}
The relevant $(-2)$ roots of $T_\En$ form one $\gent$-orbit by @thm:coble-root-orbit-uniqueness-published (Sterk's statements 2.10 and 3.6, with the [exact]{.other-sense} degree-two @{term:def:group/group} checked). The restriction @{term:def:codomain-of-a-map/image} is $R_{\gent}=\bar\rho^{-1}(P)$ by @prop:gamma-co-images(3). On a connected @{term:def:hsd-period-domain/period-domain} its positive-component subgroup is the actual universal classical degree-two cover monodromy by @thm:gamma-co-is-the-stack-monodromy. The root-stabilizer @{term:def:kernel-cokernel} and compatibility at all cusp flags are @thm:A5.
:::

::: {.problem #prob:A2 title="A2. Root-marked universal-family lemma"}

Research: [research#666](https://github.com/dzackgarza/research/issues/666).

Over the stack-theoretic normalization of the Heegner component, there is a @{term:def:classifying-object/universal-family} in which the fixed $A_1$ point, its simultaneous resolution after the required Weyl cover, the exceptional root, and the ramification divisor of the del Pezzo @{term:def:endomorphism-monoid/involution} are compatible with @{term:def:base-scheme/base-change}.
:::

::: {.problem #prob:A3 title="A3. Coble-pair identification lemma"}

Research: [research#666](https://github.com/dzackgarza/research/issues/666), [research#650](https://github.com/dzackgarza/research/issues/650).

The restriction of the AEGS @{term:def:ksba-compactification/stable-pair} to the generic Heegner point is precisely $(V^\sharp,\epsilon R^\sharp)$ of @sec-canonical-contraction, with the same universal divisor.
:::

::: {.problem #prob:A4 title="A4. Generic reconstruction and its family-level extension"}

Research: [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666).

On the common dense locus of contracted degree-two pairs $(Z,\eps\bar W)$, the pair recovers its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $S$, exceptional curve $C$, @{term:def:strict-transform} $W$, and numerical class $h$ from $2h=W-K_S$; this is @cor:coble-degree-two-ksba-normalization. The canonical-cover root gerbe must be retained when comparing groupoids, rather than declaring a unique cover object over an arbitrary @{term:def:base-scheme/base}.

On the one-node $(4,4)$ locus, @thm:direct-projective-essential-image identifies the @{term:def:codomain-of-a-map/image} on complex geometric points, and @prop:second-involution-fibre recovers the auxiliary @{term:def:endomorphism-monoid/involution} and contraction from the polarized cover, with its full @{term:def:endomorphism-monoid/automorphism-group}. The presented family and its @{term:def:isomorphism-of-objects/isomorphism} sheaves are given by @thm:presented-universal-family and @thm:presented-tuple-automorphism-sheaf; @thm:unmarked-essential-image-and-two-fibres gives the intrinsic descent [comparison]{.other-sense} under its marking-cover hypotheses. Prove the relative [comparison]{.other-sense} with the independently specified functors of @prob:cover-singular-equivalence, including the contracted pair and its divisor. The reflected three-label [comparison]{.other-sense} supplies the geometric auxiliary @{term:def:endomorphism-monoid/involution} on its stated [domain]{.other-sense}. The unreflected cohomological representative of @cor:no-del-pezzo-involution-coble-cover is a different choice.
:::

::: {.theorem #thm:A5 title="A5. Equivariant integral restriction at every cusp flag"}
Fix the embedded root $\alpha\in T_\En$, $T_\Co=\alpha^\perp$, the positive-component @{term:def:group/group} $\Gamma_{\En,2}$, and the fixed @{term:def:group/group} $\Gamma_{\mathrm{lab}}$ of @thm:B25. For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line, plane or flag $F$ in $T_\Co$, restriction gives
$$
1\longrightarrow\langle s_\alpha\rangle
\longrightarrow\Stab_{\Gamma_{\En,2}}(\bZ\alpha,F)
\longrightarrow\Stab_{\Gamma_{\mathrm{lab}}}(F)
\longrightarrow1.
$$
Here the first @{term:def:group-orbit/stabilizer} fixes the root line and every sublattice of the flag setwise. Requiring the vector $\alpha$ itself to be fixed removes the order-two @{term:def:kernel-cokernel} and gives an @{term:def:isomorphism-of-objects/isomorphism}. The restriction maps commute with inclusions and forgetful maps of flags and with the induced actions on their @{term:def:lattice-isometries/orthogonal} quotients. The map of cusp @{term:def:group-orbit/orbits} is consequently equivariant for these actual integral @{term:def:group-orbit/stabilizers}.

The Enriques @{term:def:group/group} in the middle is the @{term:def:group-orbit/stabilizer} of the pair $(\bZ\alpha,F)$, not the entire @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:group-orbit/stabilizer} of $F$. Its @{term:def:kernel-cokernel} here is the root @{term:def:reflection-in-a-vector/reflection}; the additional unipotent @{term:def:kernel-cokernel/kernels} arising on passage to a cusp quotient are those of @lem:cusp-image-is-finite.
:::

::: {.proof}
The @{term:def:codomain-of-a-map/image} of $\Stab_{\Gamma_{\En,2}}(\bZ\alpha)$ on $T_\Co$ is $\Gamma_{\mathrm{lab}}$ by the restriction-image calculation and @thm:B25, with the component convention fixed. The @{term:def:kernel-cokernel} is $\langle s_\alpha\rangle$ by @lem:full-stabilizer. The @{term:def:reflection-in-a-vector/reflection} belongs to $\Gamma_{\En,2}$: for $\alpha^2=-2$, $s_\alpha(z)-z=(z,\alpha)\alpha$ is integral and acts trivially on the @{term:def:metric-dual/discriminant-group}, and a negative-root @{term:def:reflection-in-a-vector/reflection} @{term:def:group-orbit/preserves} the type-IV component.

Every lift of an element fixing $F$ setwise fixes the same sublattices in $T_\En$, since its restriction to $T_\Co$ is that element. Thus restriction of the global surjection to the pair @{term:def:group-orbit/stabilizer} is still onto, with the same @{term:def:kernel-cokernel}. Multiplying a lift by $s_\alpha$ changes its action on $\alpha$ and changes nothing on $T_\Co$, giving the unique vector-fixing lift. Restriction is an actual @{term:def:lattice/lattice} homomorphism, so it @{term:def:commutative-diagram/commutes} with the flag inclusions and orthogonal-quotient maps. Finally, conjugating a pair $(\alpha,F)$ by an element of $\Gamma_{\En,2}$ transports these @{term:def:exact-pair/exact-sequences}. The single @{term:def:group-orbit/orbit} of the Coble roots (@thm:coble-root-orbit-uniqueness-published) gives the usual @{term:def:group-orbit/orbit} correspondence with pairs over the Enriques cusps.

Primitivity of an @{term:def:isotropic-subspace/isotropic} sublattice is preserved in this [comparison]{.other-sense} because $T_\Co$ is @{term:def:saturation/primitive} in $T_\En$; @{term:def:saturation} of a sublattice of $T_\Co$ in $T_\En$ lies in the same rational subspace and hence in $T_\Co$. The [complete]{.other-sense} integral @{term:def:group-orbit/orbit} and @{term:def:group-orbit/stabilizer} data are @thm:o2-orbit-fibres and @thm:o2-positive-parabolic-families.
:::

::: {.corollary #cor:A6 title="A6. The normalized arithmetic toroidal closure"}
For the specified Coble Heegner subdomain and its actual @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}, the normalization of the closure in an induced toroidal chart is the toroidal chart for the Coble unipotent-center @{term:def:lattice/lattice} and the intersected @{term:def:closed-cone/cones}, with its induced @{term:def:hsd-arithmetic-subgroup/arithmetic} action. The character @{term:def:semigroup-monoid/monoids} are @{term:def:monoid-saturation/saturated} in the actual @{term:def:codomain-of-a-map/source} character @{term:def:toric-lattice}. This is the local toroidal input of @thm:coble-semitoroidal-normalized-closure, whose proof checks the congruence levels, finite maps, @{term:def:group/group} descent and rank-two cusp data using [@Lan22, Proposition 3.4(1)--(5)].
:::

::: {.proof}
At a neat level the @{term:def:split-torus/torus} map and induced @{term:def:closed-cone/cones} are those of the cited proposition. For an affine @{term:def:codomain-of-a-map/source} @{term:def:split-torus/torus} chart, the normalization of a @{term:def:semigroup-monoid/monoid} algebra replaces its @{term:def:codomain-of-a-map/image} @{term:def:semigroup-monoid/monoid} by its @{term:def:monoid-saturation} in the @{term:def:group/group} of @{term:def:codomain-of-a-map/source} characters; the latter is the toric chart of the intersected @{term:def:closed-cone/cone}. The @{term:def:codomain-of-a-map/source} @{term:def:group/group} is the actual induced cusp @{term:def:lattice/lattice}, including any finite @{term:def:lattice/lattice} @{term:def:index}. The finite level quotient descends this chart with the @{term:def:hsd-arithmetic-subgroup/arithmetic} action, as in the proof of @thm:coble-semitoroidal-normalized-closure.
:::

::: {.corollary #cor:A7 title="A7. Arithmetic semitoroidal compatibility"}
For the normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} Coble Heegner closure, the local toroidal closures of @cor:A6 glue with the rank-two (Type II) boundary data and the AEGS semitoroidal contractions. Their resulting @{term:def:semitoroidal-compactification/semifan} has the full-dimensional intersections of the ambient @{term:def:semitoroidal-compactification/semifan} with the Coble cusp subspaces as its @{term:def:maximal-cone-of-fan/maximal-cones}. This is @thm:coble-semitoroidal-normalized-closure and its application @cor:coble-polarized-semitoroidal-closures, using [@AE23, Theorem 5.14] and [@AEGS25, Theorem 5.9]. The separate [comparison]{.other-sense} with the independently defined direct Coble @{term:def:ksba-compactification/stable} families remains @qst:ksba_semitoroidal_comparison_residual and research#650.
:::

::: {.proof}
Apply @thm:coble-semitoroidal-normalized-closure with the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} checked in @cor:coble-polarized-semitoroidal-closures.
By @cor:A6 the normalized toroidal charts have the induced action on the @{term:def:monoid-saturation/saturated} @{term:def:semigroup-monoid/monoids}.
Restriction to a common face localizes those @{term:def:semigroup-monoid/monoids}, so the charts agree there.
The rank-two compatibility and the contraction in the cited theorem give the same gluing along Type II strata.
The full-dimensional intersections therefore give the @{term:def:maximal-cone-of-fan/maximal-cones} of the induced @{term:def:semitoroidal-compactification/semifan}.
This establishes the @{term:def:hsd-arithmetic-subgroup/arithmetic} closure statement.
:::

::: {.problem #prob:A8 title="A8. No-further-coarsening theorem"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#768](https://github.com/dzackgarza/research/issues/768).

Prove that every @{term:not:coxeter-polytope-faces} retained by the induced Coble @{term:def:semitoroidal-compactification/semifan} changes the Coble @{term:def:ksba-compactification/stable-pair}, and that the resulting classifying map from the normalized Heegner closure to the Coble KSBA closure is finite.
:::

With A1--A8, the conclusion follows by normality and finite birationality.

### Rational polyhedral charts {#sec-strategy-heegner-worked}

A rational polyhedral @{term:def:closed-cone/cone} remains rational polyhedral after intersection with a rational subspace: restrict its finite set of rational inequalities. Thus the restricted toroidal charts over fan loci are rational polyhedral, with normalization as in @cor:A6.

### Family comparison {#sec-strategy-heegner-failed}

The root-marked @{term:def:classifying-object/universal-family} of @prob:A2 and the reconstruction in @prob:A4 provide the geometric [comparison]{.other-sense} with the normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} closure. Their data include the canonical-cover gerbe, simultaneous resolution and del Pezzo ramification divisor.

## Strategy B: autonomous Coble theory in the style of AEGS {#sec-strategy-autonomous}

### Autonomous outline {#sec-strategy-autonomous-outline}

Start with the K3-cover functor of @def:resolved-coble-cover-tuple. Its @{term:def:period-map/period} theory, @{term:def:coble-divisor-model/divisor-models} and @{term:def:ksba-compactification/stable} contractions define the direct compactification; @prob:comparison-theorem asks for its relation to the Heegner closure.

### Open moduli and periods {#sec-strategy-B-section2}

::: {.problem #prob:B21 title="B2.1. Direct projective-model theorem"}

Research: [research#665](https://github.com/dzackgarza/research/issues/665).

Determine the @{term:def:codomain-of-a-map/image} of the invariant $(4,4)$ presentation in the intrinsic degree-two family functors and compare its @{term:def:isomorphism-of-objects/isomorphism} sheaves with those of the moduli of all double covers of $Y\times B$ carrying a $\tau$-lift.

On complex geometric points, the @{term:def:codomain-of-a-map/image} is the @{term:def:hsd-period-domain/period} locus $O$ of @thm:direct-projective-essential-image. The auxiliary one-node data are unique by @prop:second-involution-fibre. The presented quotient and its @{term:def:classifying-object/universal-family} are algebraic; the Coble quotient is @{term:def:projective-variety/projective}, its relative degree-two class descends, and its covering arrows give all @{term:def:isomorphism-of-objects/isomorphisms} between presented tuples (@thm:presented-family-representability; @prop:quotient-family-projectivity; @prop:relative-class-descends; @thm:presented-tuple-automorphism-sheaf). The intrinsic enhancement descends under the finite-type and finite étale marking-cover hypotheses of @thm:unmarked-essential-image-and-two-fibres; without those hypotheses, @thm:larger-fppf-comparison gives the algebraic presentation, full finite-unramified enhancement @{term:def:scheme-as-lrs/scheme} and [exact]{.other-sense} general-base 2-fibres on the actual one-node locus.

For the broader groupoid of @def:resolved-coble-cover-tuple, essential surjectivity is decided in the negative on complex points by @thm:presentation-fails-on-complex-points: the retained @{term:def:endomorphism-monoid/involution} $k$ there has quotient @{term:def:canonical-bundle/canonical} square $0$, against $8$ for every presented del Pezzo quotient. Hence the presented quotient cannot be an atlas for the entire @{term:def:codomain-of-a-map/target}; its restriction to the actual one-node locus is the [canonical]{.other-sense} clopen component of @thm:larger-fppf-comparison, and the presentation criterion is @thm:atlas-inputs-for-the-presented-locus(4). That larger [comparison]{.other-sense} also determines the automorphism sheaves and the full @{term:def:base-scheme/bases} and descent data on this locus, preserving the cover, auxiliary @{term:def:endomorphism-monoid/involution}, @{term:def:numerical-polarization/polarization}, relative divisors and contraction. Construct @{term:def:projective-variety/projective} models for the @{term:def:period-map/periods} on the excluded square-$(-4)$ @{term:not:coxeter-polytope-faces/walls} and determine the off-locus enhancement theory and any different atlas for the entire @{term:def:codomain-of-a-map/target}.
:::

::: {.problem #prob:B22 title="B2.2. Intrinsic reconstruction theorem"}

Research: [research#666](https://github.com/dzackgarza/research/issues/666).

The singular Coble pair recovers the quartic del Pezzo quotient, the two double-cover algebras, the @{term:def:nodal-k3-surface/nodal} K3 cover, both @{term:def:endomorphism-monoid/involutions}, and the degree-$4$ class.
:::

::: {.remark #rmk:B23 title="B2.3. Labelled lattices and chamber stabilizers"}
The simultaneous eigenspaces, @{term:def:saturation/primitive} closures and marked integral gluing of the one-node construction are computed in @prop:tuple-of-the-construction, @prop:det-saturation-del-pezzo and @thm:reflected-pair-integral-gluing. The one-node chamber-free labels are conjugate by @thm:a21-labels. The chamber varies among members with the same labels (@thm:chamber-clause-fails), and the number of nodes is invariant under labelled isometry (@prop:node-count-invariant). The [exact]{.other-sense} higher-node del Pezzo @{term:def:saturation} is @prop:del-pezzo-saturation-higher-k.
:::

::: {.theorem #thm:B24 title="B2.4. The exact period image of the one-node cover tuples"}
Fix the actual chamber-free one-node labels $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ in $L=\lkt$ and a connected component $D\subset\bD(T_\Co)$. Write $S=S_\Co$, $T=S^\perp$ and $A=2H-\alpha$. In the marking of @prop:coble-cover-marking,
$$
S=I_{1,10}(2),\quad
H=6e_0-2\sum_{i=1}^8e_i-e_9-e_{10},\quad
\alpha=3e_0-\sum_{i=1}^{10}e_i,\quad
A=9e_0-3\sum_{i=1}^8e_i-e_9-e_{10},\quad A^2=14.
$$
Let $L_0=I_{1,10}$ denote the same underlying @{term:def:group/group} with half the pairing, and put $K=A^{\perp L_0}$. Let $\gamma:A_S\to A_T$ be the anti-isometry defining the @{term:def:saturation/primitive} unimodular gluing in $L$, and set
$$
\mathcal B=\{\gamma([a/2]):a\in K,\ a^2_{L_0}=-2\}\subset A_T.
$$
The two unions below describe the excluded hyperplanes.

1. No marked one-node @{term:def:period-map/period} lies on $t^\perp$ for $t\in T$ with $t^2=-2$.
2. The additional excluded hyperplanes are exactly $v^\perp$ for $v\in T$ with $v^2=-4$ and $[v/2]\in\mathcal B$. The set $\mathcal B$ consists of exactly $121$ distinct classes of value $q_T=1$, among the $496$ classes at that value.

The fine analytic space of fully marked one-node cover tuples is exactly
$$
O=D\setminus\qty{
\bigcup_{\substack{t\in T\\t^2=-2}}t^\perp
\ \cup\!
\bigcup_{\substack{v\in T\\v^2=-4\\[v/2]\in\mathcal B}}v^\perp
}.
$$
Every class in $\mathcal B$ has a vector $v$ occurring in the second union. This arrangement is nonempty and locally finite, and $O$ is connected and dense. The unmarked @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} is $O/\Gamma_{\mathrm{lab}}$, where $\Gamma_{\mathrm{lab}}$ is the restriction to $T$ of the isometries of $L$ preserving the four labels and $D$. A quotient presentation of the unmarked stack must retain the @{term:def:kernel-cokernel} of the ambient label action, rather than replacing that ambient @{term:def:group/group} by its @{term:def:codomain-of-a-map/image} on $T$ without checking inertia.
:::

::: {.proof}
The @{term:def:ample-line-bundle/ample-class} and its [exact]{.other-sense} root obstruction. On an actual one-node member, the quotient by $I_{\mathrm{dP}}$ is $Y=\operatorname{Bl}_p(\PP^1\times\PP^1)$ and $A=\pi^*(-K_Y)$, hence $A$ is @{term:def:ample-line-bundle} (@prop:one-node-period-image). In particular no root of $L$ perpendicular to $A$ is algebraic on such a member. Conversely the @{term:def:period-map/period} theorem for a primitively polarized @{term:def:k3-surface/k3-surface} identifies the marked $A$-ample locus with the complement of the hyperplanes of all $d\in L$ satisfying $d^2=-2$ and $(d,A)=0$. See [@Huy16, Chapter 6, Theorem 3.4 and Remark 3.7]. The argument is surjectivity of the K3 @{term:def:period-map/period-map}, followed by root @{term:def:reflection-in-a-vector/reflections} to place $A$ in the @{term:def:ample-line-bundle} chamber; a perpendicular root is precisely the obstruction. Restrict this locus to $D$, where every vector of $S$ is of type $(1,1)$.

The @{term:def:lattice/lattice} calculation. In $L_0$ put $k=3e_0-\sum_{i=1}^8e_i$, so $k^2=1$. The rank-nine summand spanned by $e_0,\ldots,e_8$ @{term:def:lattice-split/splits} integrally as $\ZZ k\perp E_8$: $k$ is @{term:def:characteristic-of-field/characteristic} of @{term:not:lattice-basic-invariants} one, so its perpendicular is @{term:def:even-lattice/even} @{term:def:definiteness/negative-definite} unimodular of @{term:def:rank-of-free-module/rank} eight. Equivalently, its standard roots $e_i-e_{i+1}$ and $e_0-e_1-e_2-e_3$ give the $E_8$ Gram matrix of determinant one. Thus
$$
L_0=E_8\perp\langle k,e_9,e_{10}\rangle,
\qquad A=3k-e_9-e_{10}.
$$
The perpendicular of $A$ in the last summand has @{term:def:based-module}
$$
u=e_9-e_{10},\qquad w=k-2e_9-e_{10},
$$
with Gram matrix $\qty{\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}}$. These generate the full perpendicular: its integral coordinates satisfy $3x+y+z=0$, and every solution is $xw+(y+2x)u$. Consequently
$$
K=E_8\perp Q,
\qquad Q=\qty{\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}}.
$$
The only roots of $Q$ are $\pm u$, because a vector $mu+nw$ has square $-2(m^2-mn+2n^2)$ and $m^2-mn+2n^2=1$ forces $n=0$, $m=\pm1$. The $E_8$ factor has $240$ roots: in its @{term:def:euclidean-structure/euclidean} model they are the $112$ vectors with two entries $\pm1$ and the $128$ vectors with all entries $\pm\frac12$ and [even]{.other-sense} sign parity. Since both factors are @{term:def:definiteness/negative-definite}, $K$ has $242$ roots in total.

Now decompose an obstructing K3 root $d=s+t$ in $S^\vee\oplus T^\vee$. Since $S=L_0(2)$, write $s=a/2$ with $a\in L_0$. Orthogonality to $A$ gives $a\in K$. The case $t=0$ cannot occur: then $d\in S\cap A^\perp=K(2)$, whose @{term:not:lattice-basic-invariants/norms} are divisible by four. For nonzero $t$, its hyperplane meets $D$ only if $t^2<0$, since a positive two-plane has @{term:def:definiteness/negative-definite} perpendicular in $T_\RR$; in particular a nonzero @{term:def:isotropic-subspace/isotropic} $t$ contributes no such hyperplane. As $d^2=-2$, this gives $s^2>-2$. The @{term:def:even-lattice/even} @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} $K$ therefore allows exactly two cases:

- $a=0$, so $s=0$ and $t\in T$ with $t^2=-2$;
- $a^2_{L_0}=-2$, so $s^2=-1$, $t^2=-1$ and $[t]=\gamma([a/2])$.

In the second case $v=2t\in T$ has square $-4$; it is @{term:def:saturation/primitive} because a nontrivial multiple would contradict the evenness of $T$. Conversely, each displayed $t$ or $v/2$ together with its indicated $s$ belongs to $L$ by the gluing condition, and is a root perpendicular to $A$. Thus these are exactly the restrictions of the polarized K3 root obstruction.

Opposite roots of $K$ give the same class $[a/2]\in A_S$, and no others do. Indeed if $a-b=2x\in2L_0$ for roots $a,b\in K$, then $x\in K$. The @{term:def:lattice/lattice} $K$ is @{term:def:even-lattice/even}, so $(a-b)^2=4x^2$ is divisible by eight. For two roots in a @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} it lies between $-8$ and $0$, with endpoints exactly $b=-a$ and $b=a$. This proves $|\mathcal B|=242/2=121$; anti-isometry gives $q_T=1$ on these classes.

For [comparison]{.other-sense}, write $T=I_{2,9}(2)$. A @{term:def:lattice-discriminant-class/discriminant-class} is a parity vector with $p$ positive and $q$ negative [odd]{.other-sense} coordinates, and its quadratic value is $(p-q)/2\bmod2$. There are
$$
\binom92+\binom96
+2\qty{\binom93+\binom97}
+\binom90+\binom94+\binom98
=120+240+136=496
$$
classes of value one. Each has a representative $v\in I_{2,9}$ of @{term:not:lattice-basic-invariants} $-2$, hence of @{term:not:lattice-basic-invariants} $-4$ in $T$. Start with its zero-one parity representative, whose @{term:not:lattice-basic-invariants} is $2,-2$ or $-6$. @{term:not:lattice-basic-invariants/initial-norm} $-2$ already works. At @{term:not:lattice-basic-invariants} $2$ add $2$ in an [even]{.other-sense} negative coordinate. At @{term:not:lattice-basic-invariants} $-6$ add $2$ in an [even]{.other-sense} positive coordinate if one exists. Otherwise both positive coordinates are [odd]{.other-sense} and eight negative coordinates are [odd]{.other-sense}; changing one positive entry from $1$ to $3$ and the remaining [even]{.other-sense} negative entry from $0$ to $2$ changes the @{term:not:lattice-basic-invariants} by $8-4=4$. These operations preserve the class and give @{term:not:lattice-basic-invariants} $-2$. This proves the asserted existence for all $121$ chosen classes.

The finite set of $s$ above bounds $t^2$ to $-1$ or $-2$. The corresponding hyperplanes are locally finite: at a @{term:def:period-map/period} in a compact subset, an @{term:def:orthogonal-complement/orthogonal} vector of either fixed negative @{term:not:lattice-basic-invariants} lies in a uniformly bounded subset for any auxiliary @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}, and $T^\vee$ is discrete. The complement of a locally finite union of complex hypersurfaces in the connected complex manifold $D$ is connected and dense; a @{term:def:path-connectedness} can be perturbed locally to avoid real-codimension-two hypersurfaces. Thus $O$ is connected.

**Geometric reconstruction on the whole complement.** On each marked $A$-ample @{term:def:k3-surface/k3-surface} over $O$, both fixed integral @{term:def:endomorphism-monoid/involutions} are Hodge isometries preserving $A$. Strong Torelli realizes them by unique automorphisms. They commute because their cohomological actions commute and the action of K3 automorphisms on $H^2$ is @{term:def:permutation-representation/faithful}. They act in the fine local families by the finite-group marked-moduli theorem [@AEH24, Theorem 5.5(1)].

The fixed loci of each @{term:def:endomorphism-monoid/involution} in these smooth local families are smooth and proper over the @{term:def:base-scheme/base}: in @{term:def:characteristic-of-field/characteristic} zero a finite-order action is locally linearizable, and the fixed tangent space is the invariant direct summand. Hence their curve classes are locally constant in the full marking. The fixed-locus formula @prop:nikulin-fixed-locus says that $I_\Co$ has one rational fixed curve and $I_{\mathrm{dP}}$ has one genus-eight fixed curve. Since $O$ is connected and contains an actual one-node member, their classes everywhere are respectively $\alpha$ and $A$, as on that member.

The quotient $\pi:X\to Y=X/I_{\mathrm{dP}}$ is smooth: near its fixed curve the local action is $(z_1,z_2)\mapsto(-z_1,z_2)$ and elsewhere it is @{term:def:free-module/free}. The double-cover @{term:def:canonical-bundle/canonical} formula gives $\pi^*(-K_Y)=A$, so $Y$ is a smooth @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $A^2/2=7$. Its classification is the blowup of the plane at two distinct points; see [@Dol12, §§8.1.3 and 8.4.1]. The rational fixed curve of $I_\Co$ is preserved by $I_{\mathrm{dP}}$, which acts on it nontrivially: otherwise it would be a component of the latter's @{term:def:irreducible-closed-subset/irreducible} genus-eight fixed curve. Its @{term:def:codomain-of-a-map/image} $e\subset Y$ is a smooth rational curve with $\pi^*e=\alpha$, hence $e^2=-1$.

Moreover $\pi^*\Pic(Y)=S_{\mathrm{dP}}$. Both have @{term:def:rank-of-free-module/rank} three and determinant eight: $\Pic(Y)$ is unimodular and the @{term:def:pullback-of-divisor/pullback} doubles its pairing, while $S_{\mathrm{dP}}=U(2)\perp\ZZ\alpha$ is the actual @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the labels. Equality follows by the @{term:def:index} formula. Therefore $e^\perp\subset\Pic(Y)$ is $U$, and contracting $e$ gives the degree-eight @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} with @{term:def:even-lattice/even} Picard @{term:def:lattice/lattice}, namely $Q=\PP^1\times\PP^1$, rather than the odd-lattice Hirzebruch surface $\mathbb F_1$.

The branch curve on $Y$ is smooth. It meets $e$ in two distinct transverse points: the @{term:def:endomorphism-monoid/involution} on the rational curve of class $\alpha$ has exactly two fixed points, with tangent eigenvalue $-1$, whereas the fixed genus-eight curve has tangent eigenvalue $+1$. Thus these curves intersect transversely upstairs, and the induced degree-two branch divisor on $e$ is reduced. Blowing down $e$ consequently gives a $(4,4)$ curve on $Q$ with exactly one @{term:def:nodal-curve} and no other singularity.

Finally $I_\Co$ induces an @{term:def:endomorphism-monoid/involution} $\tau$ of $Q$ with no fixed curve. Before contraction its only fixed curve on $Y$ is $e$: a fixed curve lifts either to a fixed curve of $I_\Co$ or to one of the product $I_\Co I_{\mathrm{dP}}$, and the latter is a nonidentity symplectic @{term:def:endomorphism-monoid/involution} and has no fixed curve. Indeed along such a curve its tangent eigenvalue is one, preservation of the holomorphic two-form forces the other eigenvalue to be one, and finite-order linearization would make it the identity. An @{term:def:endomorphism-monoid/involution} of $\PP^1\times\PP^1$ with no fixed curve @{term:def:group-orbit/preserves} the two rulings and acts nontrivially on both; an @{term:def:endomorphism-monoid/involution} exchanging the rulings has a graph as fixed curve. Thus $\tau$ is conjugate to $(x,y)\mapsto(-x,-y)$. Its node is a fixed corner. The other corners are off the branch curve, since any branch point there would lift to an additional fixed point of $I_\Co$, outside its sole fixed curve. This reconstructs exactly an actual one-node member, with the prescribed two @{term:def:endomorphism-monoid/involutions}, root and @{term:def:numerical-polarization/polarization}.

Every @{term:def:period-map/period} of $O$ is therefore realized, and every member has $A$ @{term:def:ample-line-bundle} and hence belongs to $O$. Marked Torelli makes the reconstruction unique as a fully marked tuple, and the local @{term:def:hsd-period-domain/period} charts identify the fine marked space with $O$. Forgetting markings gives the asserted @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and retains, on the stack, the actual label-action inertia.
:::

The marked-family argument for monodromy is given in @thm:B25. The [comparison]{.other-sense} with the intrinsic degree-two Coble functor identifies its @{term:def:codomain-of-a-map/image} on complex geometric points (@thm:direct-projective-essential-image) and recovers the one-node auxiliary data and automorphisms (@prop:second-involution-fibre). The family [comparison]{.other-sense} is @thm:unmarked-essential-image-and-two-fibres under its marking-cover hypotheses. The contracted-pair and broader ADE [comparisons]{.other-sense} are @prob:cover-singular-equivalence and @prob:B21.

::: {.lemma #lem:chamber-from-marked-period title="The chamber is a function of the marked period"}

In the situation of @prop:one-node-family, let $(X_b,\psi_b)$ and $(X_{b'},\psi_{b'})$ be marked tuples of the construction whose @{term:def:period-map/periods} agree as points of $\bD(T_\Co)$ after transport by the markings. Then the two marked tuples are isomorphic, and their chambers — the @{term:def:nef-cone/nef-cones} of the two surfaces, transported by the markings — coincide.
:::

::: {.proof}

The transition isometry $g = \psi_{b'}^{-1}\psi_b\colon H^2(X_b,\ZZ)\iso H^2(X_{b'},\ZZ)$ is a @{term:not:k3-automorphism-data/hodge-isometry}, the @{term:def:period-map/periods} agreeing. The class $A = 2H-\alpha\in\lkt$ is @{term:def:ample-line-bundle} on every member of the construction: $H$ is @{term:def:nef-cone/nef} and big and $\alpha$ is effective by @prop:tuple-of-the-construction, part 3, and in the model $2H_b-\alpha_b = \widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ @{term:def:ample-line-bundle} and $\widehat\pi_b$ finite, as in the proof of @prop:one-node-period-image. So $g$ carries the @{term:def:ample-line-bundle/ample-class} $\psi_b^{-1}A$ to the @{term:def:ample-line-bundle/ample-class} $\psi_{b'}^{-1}A$, and the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] makes $g$ the @{term:def:pullback-of-divisor/pullback} of an @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon X_{b'}\to X_b$, that is $g = \varphi^*$. Hence $\psi_{b'}^{-1}\psi_b = \varphi^*$ and $\psi_{b'} = \psi_b(\varphi^*)^{-1}$, so the two marked tuples agree and their chambers correspond.

The chamber can differ at two @{term:def:period-map/periods} with the same labels, as in @thm:chamber-clause-fails.
:::

::: {.lemma #lem:minus-id-in-labeled-centralizer title="Deck sign and the component-preserving labelled centralizer"}

Let $b$ be a one-node member with $\Pic(\widehat X_b)=S_{\Co,b}$, and put
$$
Z=Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc},
\qquad
Z^+=\{g\in Z:g|_{T_\Co}\in O^+(T_\Co)\}.
$$
Then $\id_{S_\Co}\oplus(-\id_{T_\Co})$ belongs to $Z^+$, and
$$
\operatorname{im}(Z^+\to O(T_\Co))
 =\Gamma^{\mathrm{dir}}_{\Co,2}
 =\rho_{T_\Co}^{-1}(P)\cap O^+(T_\Co).
$$
The unrestricted @{term:def:group/group} $Z$ also contains component-reversing elements.
:::

::: {.proof}
The @{term:def:metric-dual/discriminant-groups} of $S_\Co$ and $T_\Co$ are both $2$-torsion. Thus $\id_{S_\Co}\oplus(-\id_{T_\Co})$ acts trivially on their @{term:def:metric-dual/discriminant-groups} and @{term:def:group-orbit/preserves} the gluing subgroup defining $\lkt$ (@thm:nikulin-gluing). It @{term:def:commutative-diagram/commutes} with both labels, fixes $H,\alpha$, and fixes the chamber because $\Pic(\widehat X_b)=S_{\Co,b}$. On a positive two-plane, $-\id$ has determinant $1$ and @{term:def:group-orbit/preserves} @{term:def:orientation-classes/orientation}, so this element lies in $Z^+$. The @{term:def:codomain-of-a-map/image} equality is @prop:direct-eq-heegner.

For the last assertion, choose a vector $\zeta\in T_\Co$ of square $2$ as in @prop:kernel-exceeds-short-roots. Its @{term:def:reflection-in-a-vector/reflection}
$$
s_\zeta(x)=x-(x,\zeta)\zeta
$$
is integral and discriminant-trivial: for $x\in T_\Co^\vee$ the difference belongs to $T_\Co$. Hence $\id_{S_\Co}\oplus s_\zeta$ extends through the gluing. Both @{term:def:endomorphism-monoid/involutions} act as $-\id$ on $T_\Co$, so this extension @{term:def:commutative-diagram/commutes} with them; it fixes $H,\alpha$ and the generic Picard chamber pointwise. It therefore belongs to $Z$. On a positive two-plane containing $\zeta$, the @{term:def:reflection-in-a-vector/reflection} has determinant $-1$, so it reverses the @{term:def:hsd-period-domain/period} component.
:::

::: {.remark #rmk:labeled-centralizer-orth-plus title="The period-component condition"}

For @{term:def:signature} $(2,9)$, $O^+(T_\Co)$ @{term:def:group-orbit/preserves} a component of the space of oriented positive two-planes. The deck sign $-\id_T$ @{term:def:group-orbit/preserves} it, while $s_\zeta$ reverses it. Thus the positive @{term:def:codomain-of-a-map/image} in @def:labeled-centralizer-image requires the explicit component restriction; preservation of the labelled Picard chamber alone does not imply it.
:::

::: {.lemma #lem:b25-O-connected title="The actual marked one-node period image is connected"}
The [exact]{.other-sense} open set $O$ of @thm:B24 is connected, dense in the chosen component of $\bD(T_\Co)$, and $\Gamma_{\mathrm{lab}}$-invariant.
:::

::: {.proof}
Theorem @thm:B24 proves that the excluded hyperplanes are exactly the restrictions of K3 roots @{term:def:orthogonal-complement/orthogonal} to the invariant @{term:def:ample-line-bundle/ample-class} $A=2H-\alpha$, and proves their local finiteness and the connectedness of their complement. A component-preserving label isometry fixes $A$ and permutes those roots, so its restriction [preserves]{.other-sense} $O$.
:::

::: {.theorem #thm:sign-is-isotropy title="Deck inertia and the integral monodromy image"}

Every one-node cover tuple has the automorphisms
$$
\{\id,I_\Co,I_{\mathrm{dP}},I_\Co I_{\mathrm{dP}}\}\cong(\ZZ/2)^2.
$$
Its deck element $I_\Co$ acts by $-\id_T$ on the universal anti-invariant integral local system. The @{term:def:transport-and-monodromy/monodromy-representation} therefore contains that sign.
:::

::: {.proof}

The two @{term:def:endomorphism-monoid/involutions} are the commuting automorphisms of @prop:tuple-of-the-construction. They preserve the class, the exceptional curve, the prescribed contraction, and each other's labels. Their distinct cohomological actions make the four displayed automorphisms distinct. By the definition of the anti-invariant @{term:def:lattice/lattice}, $I_\Co$ restricts to $-\id_T$. A local system on the analytic stack assigns an automorphism of its @{term:def:base-scheme/fibre} to each isotropy arrow, so this action is in its fundamental-group monodromy.
:::

::: {.theorem #thm:B25 title="B2.5. Universal monodromy of the one-node cover-tuple stack"}

Let $\mathfrak R_2^{\mathrm{node}}$ be the analytic stack in @def:geometric-monodromy, and let $\Gamma_{\mathrm{lab}}\subset\Orth^+(T_\Co)$ be the restriction @{term:def:codomain-of-a-map/image} of the ambient isometries preserving $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ and the chosen @{term:def:hsd-period-domain/period} component. Then its universal anti-invariant integral local system has monodromy
$$
\Gamma^{\mathrm{geom}}_{\Co,2}
=\Gamma_{\mathrm{lab}}
=\Gamma^{\mathrm{Hdg}}_{\Co,2}
=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co).
$$
At a member with $\Pic=S_\Co$, this @{term:def:group/group} also equals $\Gamma^{\mathrm{dir}}_{\Co,2}$; the memberwise equality fails at the special member of @thm:chamber-subscript-image. The integral local system belongs to the cover-tuple stack. Projectivizing it gives the @{term:def:codomain-of-a-map/image} $P\Gamma_{\mathrm{lab}}=\Gamma_{\mathrm{lab}}/\{\pm\id_T\}$.
:::

::: {.proof}

Let $N_{\mathrm{lab}}$ be the fine analytic space of the tuples in $\mathfrak R_2^{\mathrm{node}}$ with a full integral K3 marking carrying their labels to the fixed ones. Full markings remove automorphisms because the action of K3 automorphisms on $H^2$ is @{term:def:permutation-representation/faithful}. The required local families with both @{term:def:endomorphism-monoid/involutions} are supplied by the finite-group version of the marked moduli theorem [@AEH24, arXiv:2110.13834v2, Theorem 5.5(1), manuscript pp. 16--17], together with marked local Torelli [@AE25, Theorems 3.9 and 3.11]. Here the @{term:def:group/group} is $\langle I_\Co,I_{\mathrm{dP}}\rangle\cong(\ZZ/2)^2$, and its Hodge character sends each indicated generator to $-1$. The simultaneous eigenspace is $T_\Co\otimes\CC$, since $T_\Co\subset T_{\mathrm{dP}}$ in the labelled construction. The class $A=2H-\alpha$ is invariant under both @{term:def:endomorphism-monoid/involutions} and @{term:def:ample-line-bundle} on every one-node member, so the actual chamber meets the @{term:def:invariant_coinvariant_lattices/invariant-lattice}. Restrict the resulting fine local families to the open locus where $A$ remains @{term:def:ample-line-bundle} and the one-node Horikawa model is defined. The prescribed relative contraction and quotient there are those of @prop:tuple-of-the-construction; the labels and the action are retained in the family.

The @{term:def:period-map/period-map} from $N_{\mathrm{lab}}$ is @{term:def:injective-map/injective} by @lem:chamber-from-marked-period: $A$ is @{term:def:ample-line-bundle} on every member, so a period-preserving label isometry @{term:def:group-orbit/preserves} an @{term:def:ample-line-bundle/ample-class} and is induced by a unique @{term:def:isomorphism-of-objects/isomorphism} of tuples. Its @{term:def:codomain-of-a-map/image} is exactly the open set $O$ proved in @thm:B24 by the invariant ample-class @{term:def:period-map/period} theorem, the full $121$-class gluing calculation and geometric reconstruction of the one-node quotient. The local @{term:def:hsd-period-domain/period} charts therefore identify $N_{\mathrm{lab}}$ with $O$ as a fine marked analytic space. In particular genuine local families cover @{term:def:path-connectedness/paths} in $O$.

Every @{term:def:based-loop} in the cover-tuple stack @{term:def:group-orbit/preserves} the four labels and the @{term:def:hsd-period-domain/period} component, so its anti-invariant transport lies in $\Gamma_{\mathrm{lab}}$. Conversely choose $g\in\Gamma_{\mathrm{lab}}$ and an ambient label-preserving lift $\gamma$. Starting from a marked tuple with @{term:def:period-map/period} $x\in O$, re-marking by $\gamma$ gives another marked tuple with @{term:def:period-map/period} $gx\in O$. Since $O$ is connected and open in a complex manifold (@lem:b25-O-connected), choose a @{term:def:path-connectedness} from $x$ to $gx$. Lift it through the marked local families. Its endpoint is the re-marked starting tuple by the injectivity just proved. Forgetting the marking and using that endpoint identification closes the @{term:def:path-connectedness} in the actual stack. Its anti-invariant transport is $g$ or $g^{-1}$, according to the endpoint convention. This proves the reverse inclusion. In particular the argument also applies to an element acting trivially on [projective]{.other-sense} @{term:def:period-map/periods}: the endpoint @{term:def:isomorphism-of-objects/isomorphism}, not a nontrivial @{term:def:path-connectedness} in the @{term:def:hsd-period-domain/period-domain}, records its action on the integral @{term:def:base-scheme/fibre}.

The equality of $\Gamma_{\mathrm{lab}}$ with the Heegner @{term:def:group/group} is the four-label calculation @thm:reflected-pair-integral-gluing; its identification with the positive half of the @{term:def:congruence-group/congruence-group} is @cor:gamma-hdg-is-congruence. The [comparison]{.other-sense} with the generic and special chamber-preserving @{term:def:codomain-of-a-map/images} is @prop:direct-eq-heegner and @thm:chamber-subscript-image. Projectivization composes the integral @{term:def:permutation-representation/representation} with $\Orth(T)\to P\Orth(T)$. Its scalar @{term:def:kernel-cokernel} is $\{\pm\id_T\}$, and the deck @{term:def:endomorphism-monoid/involution} realizes $-\id_T$ (@thm:sign-is-isotropy), which gives the stated [projective]{.other-sense} @{term:def:codomain-of-a-map/image}.
:::

::: {.question #qst:b25-sign-holonomy title="Sign holonomy for the cover stack and for a chosen presentation"}

For the actual one-node cover-tuple stack, the sign $\iota=\id_{S_\Co}\oplus(-\id_{T_\Co})$ is both deck inertia and transport around an actual family over $\CC^*$ (@thm:sign-is-isotropy; @thm:no-loop-carries-the-sign).

For the particular effective labelled @{term:def:coble-family-unpolarized/plane-presentation-family} $B$ with its specified integral lift, determine whether its @{term:def:codomain-of-a-map/image} contains $-\id_T$ (@qst:gamma-co-sign-is-realised).

The Picard--Lefschetz @{term:def:reflection-in-a-vector/reflections} of the @{term:not:coxeter-polytope-faces/walls} actually met by a chosen family belong to its monodromy. The nodal-pair transformations of square $-4$ can act nontrivially on the @{term:def:metric-dual/discriminant-group}, whereas $\iota$ acts trivially. Any expression for $\iota$ using them must therefore have trivial total discriminant action. The lattice-word problem is answered by @thm:coble-block-sign-in-w and @cor:coble-rel-section; to use such a word for the presentation family, realize every factor in that family's specified integral @{term:def:permutation-representation/representation}.

The deck @{term:def:endomorphism-monoid/involution} has no square root in the ambient @{term:def:lattice-isometries}. If $u^2=\iota$ in $\Orth(\lkt)$, then $u$ @{term:def:commutative-diagram/commutes} with $\iota$ and @{term:def:group-orbit/preserves} its anti-invariant @{term:def:lattice/lattice} $T_\Co$. Since $\rank T_\Co=11$,
$$
\det(u|_{T_\Co})^2=\det(-\id_{T_\Co})=-1,
$$
which is impossible over $\RR$. Thus $\iota$ is not the square of an ambient real isometry; it can nevertheless occur directly as order-two inertia and as family monodromy.

For an actual Enriques K3 cover, the analogous deck @{term:def:endomorphism-monoid/involution} acts by $-\id$ on its anti-invariant @{term:def:lattice/lattice} $T_\En$, by definition of that eigensublattice.

:::

::: {.theorem #thm:no-loop-carries-the-sign title="The deck sign in integral and projective monodromy"}

On $\mathfrak R_2^{\mathrm{node}}$, the universal anti-invariant integral local system has a @{term:def:based-loop} with transport $-\id_T$, [represented]{.other-sense} by an actual family over $\CC^*$ whose underlying @{term:def:coble-surface} family is constant. This integral local system does not descend to the stack obtained by forgetting the cover's deck subgroup, or to the coarse moduli space. Its @{term:def:projective-action/projective} frame system does descend through deck rigidification. Descent of that @{term:def:projective-variety/projective} system to a coarse space requires the remaining inertia to act trivially.
:::

::: {.proof}

Fix a tuple $(X\to S,h_S,j,c)$ in $\mathfrak R_2^{\mathrm{node}}$. Pull it back to the double cover $\CC^*\to\CC^*$ given by $z\mapsto t=z^2$, and descend by the action
$$
(x,z)\longmapsto(\iota_\Co x,-z).
$$
All tuple data descend: $j$ @{term:def:commutative-diagram/commutes} with $\iota_\Co$, the @{term:def:numerical-polarization/polarization} is invariant, and the contraction is equivariant. This is finite étale descent in the defined stack. On the quotient surface $S$ the deck @{term:def:endomorphism-monoid/involution} is the identity, so its descended family is $S\times\CC^*$. Lifting a @{term:def:based-loop} of winding number one in the $t$-line interchanges $z$ and $-z$; the descent @{term:def:isomorphism-of-objects/isomorphism} is $\iota_\Co$, whose action on $T$ is $-\id_T$. This is also the scalar-branch @{term:def:form-twist} of @rmk:d2b-sign-is-a-loop-of-a-family.

A local system pulled back along a @{term:def:cells/morphism} of stacks has trivial action by an automorphism mapped to the identity. Here the deck @{term:def:endomorphism-monoid/involution} maps to the identity after forgetting its subgroup and on the coarse space, but acts by $-\id_T\ne\id_T$. Thus the integral system cannot descend. Projectivizing kills this scalar action, and the descent argument of @prop:coble-cover-vhs-rigidification applies with the retained auxiliary labels.
:::

The marked-family argument of @thm:B25 determines the full @{term:def:codomain-of-a-map/image} $\Gamma_{\mathrm{lab}}$.

::: {.remark #rmk:the-dichotomy-of-prob-b25-is-the-coarse-versus-stacky-distinction-and-both-branches-are-compute title="Integral and projective monodromy have different coefficient objects"}

For the one-node cover-tuple stack, the integral @{term:def:codomain-of-a-map/image} is $\Gamma_{\mathrm{lab}}$ and the [projective]{.other-sense} @{term:def:codomain-of-a-map/image} is $P\Gamma_{\mathrm{lab}}$. The latter kills deck inertia. It is not the monodromy of a descended integral @{term:def:lattice/lattice} local system on the coarse moduli space, and the quotient map from a @{term:def:hsd-period-domain/period-domain} to its coarse @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient need not be an [ordinary]{.other-sense} covering when @{term:def:group-orbit/stabilizers} remain.

For the intrinsic cover stacks, the universal @{term:def:codomain-of-a-map/images} are given by @thm:gamma-co-is-the-stack-monodromy. The functorial [comparison]{.other-sense} of $\mathfrak R_2$ with those intrinsic stacks and with the contracted-pair functor is @prob:cover-singular-equivalence.
:::

::: {.remark #rmk:no-word-for-the-sign title="The deck sign in the reflection group"}

The deck sign $-\id_{T_\Co}$ belongs to $W(T_\Co)$ by @thm:coble-block-sign-in-w. Its realization in the cover-stack monodromy is the scalar-twist family of @thm:no-loop-carries-the-sign. Realization in the specified @{term:def:coble-family-unpolarized/plane-presentation-family} is @qst:gamma-co-sign-is-realised.
:::

::: {.remark #rmk:block-signs-not-both-in-w title="The two complementary block signs"}

The isometries
$$
\delta_{E_8}=\id_{\langle2\rangle\perp U(2)}\oplus(-\id_{E_8(2)}),
\qquad
\epsilon'=(-\id_{\langle2\rangle\perp U(2)})\oplus\id_{E_8(2)}
$$
act trivially on $A_{T_\Co}$ and satisfy $\delta_{E_8}\epsilon'=-\id_{T_\Co}$. Both belong to $W(T_\Co)$ by @thm:coble-block-sign-in-w.
:::

::: {.lemma #lem:sign-reduces-to-positive-plane title="The sign element is nine sign changes composed with $-1$ on a positive plane"}

Let $B\cong\latI_{2,9}$ be the @{term:def:unimodular/unimodular-lattice} with $T_\Co = B(2)$ (@prop:tco-as-twist), and write
$$B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle,\qquad u_i^2 = 1,\quad c_j^2 = -1,$$
the @{term:def:orthogonal-complement/orthogonal} normal form of $\latI_{2,9}$. Then $c_1,\dots,c_9$ are pairwise @{term:def:orthogonal-complement/orthogonal} vectors of square $-2$ in $T_\Co$, the nine @{term:def:reflection-in-a-vector/reflections} $s_{c_j}$ lie in $W(T_\Co)$, and
$$\iota = -\id_{T_\Co} = \epsilon\cdot s_{c_1}\cdots s_{c_9},\qquad
\epsilon\definedas -\id_{\langle u_1,u_2\rangle}\oplus\id_{\langle c_1,\dots,c_9\rangle}.$$
So $\iota\in W(T_\Co)$ if and only if $\epsilon\in W(T_\Co)$.


:::

::: {.proof}

$T_\Co = B(2)$ means $\beta_{T_\Co} = 2b_B$, so a $B$-basis vector of square $-1$ has $T_\Co$-square $-2$, and the displayed @{term:def:orthogonal-sum/orthogonal} decomposition is a $\ZZ$-basis of pairwise @{term:def:orthogonal-complement/orthogonal} vectors. The @{term:def:reflection-in-a-vector/reflection} of $T_\Co$ in $c_j$ is $x\mapsto x + \beta(x,c_j)c_j = x + 2b_B(x,c_j)c_j$, integral because $\beta(c_j,T_\Co)\subseteq 2\ZZ$, so $s_{c_j}\in W(T_\Co)$ by @prop:gamma-co-reflective-set, part 1.
Their product is $-1$ on $\langle c_1,\dots,c_9\rangle$ and $+1$ on its @{term:def:orthogonal-complement/orthogonal-complement}, and composing with $\epsilon$ gives $-\id_{T_\Co}$ on both pieces.
Multiplication by an element of $W(T_\Co)$ is a bijection of $\Orth(T_\Co)$, so $\iota\in W(T_\Co)$ exactly when $\epsilon\in W(T_\Co)$.
:::

::: {.remark #rmk:sign-plane-answered title="Positive-plane signs and family monodromy"}

The elements $\epsilon$ and $\iota$ are words in the @{term:def:lattice/lattice} @{term:def:reflection-in-a-vector/reflections} (@thm:coble-block-sign-in-w). The scalar-twist family realizes $\iota$ as integral monodromy on the cover-tuple stack (@thm:no-loop-carries-the-sign).
:::

::: {.corollary #cor:four-groups-decided title="The four arithmetic groups and the memberwise chamber obstruction"}

The Heegner @{term:def:group/group} equals $\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the @{term:def:congruence-group/congruence-group} is the union of this half with its $s_\zeta$-coset. The actual chamber-preserving $\Gamma^{\mathrm{dir}}_{\Co,2}$ equals the Heegner @{term:def:group/group} at a member with $\Pic=S_\Co$, but is strictly smaller at $b_\star$ (@thm:chamber-subscript-image). The universal cover-tuple monodromy of @thm:B25 is the four-label @{term:def:group/group} (the generic chamber @{term:def:group/group}).
:::

::: {.proof}

The @{term:def:congruence-group/block-compatible} identification and the equality of the four-label and generic chamber-preserving @{term:def:group/group} with the Heegner @{term:def:group/group} are @prop:direct-eq-heegner and @thm:reflected-pair-integral-gluing. The real spinor character is a homomorphism to $\{\pm1\}$; the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ lies in the @{term:def:congruence-group/congruence-group} and has negative real spinor character. Its @{term:def:kernel-cokernel} is the Heegner @{term:def:group/group}, so the @{term:def:congruence-group/congruence-group} is the disjoint union of that subgroup and its $s_\zeta$-coset. The [strict]{.other-sense} inclusion at $b_\star$ is @thm:chamber-subscript-image.
:::

::: {.corollary #cor:g3-g4-decided title="The Heegner and congruence entries versus the member's direct entry"}

With the notation $G_1=\Gamma^{\mathrm{geom}}_{\Co,2}$, $G_2=\Gamma^{\mathrm{dir}}_{\Co,2}$, $G_3=\Gamma^{\mathrm{Hdg}}_{\Co,2}$, $G_4=\Gamma^{\mathrm{cong}}_{\Co,2}$, we have $G_2=G_3$ at a member with $\Pic=S_\Co$ and $G_2\subsetneq G_3$ at $b_\star$. The inclusion $G_3\subsetneq G_4$ holds, of @{term:def:index} two, independently of the chamber. In particular there is no identification $G_1=G_2=G_3$ uniform over all one-node members, [even]{.other-sense} though the @{term:def:transport-and-monodromy/monodromy-group} of a connected family is independent of the chosen basepoint up to @{term:def:transport-and-monodromy/parallel-transport}.
:::

::: {.proof}

The first assertions are @thm:reflected-pair-integral-gluing and @thm:chamber-subscript-image. The index-two assertion follows from @cor:gamma-hdg-is-congruence and the positive-root @{term:def:reflection-in-a-vector/reflection} $s_\zeta\in G_4\setminus\Orth^+(T_\Co)$.
:::

::: {.problem #prob:B26 title="B2.6. Direct stable-pair theorem"}

Research: [research#666](https://github.com/dzackgarza/research/issues/666), [research#669](https://github.com/dzackgarza/research/issues/669).

The universal divisor $R^\sharp$ is @{term:def:flat-morphism/flat}, uniformly $\bQ$-Cartier and @{term:def:ample-line-bundle}, and the pairs $(V^\sharp,\epsilon R^\sharp)$ define a separated bounded KSBA moduli problem for $0<\epsilon\ll1$.
:::

### Cusps and reflection chambers {#sec-strategy-B-section3}

::: {.problem #prob:B31 title="B3.1. Fixed-group integral boundary classification and geometric comparison"}


Research: [research#789](https://github.com/dzackgarza/research/issues/789), [research#669](https://github.com/dzackgarza/research/issues/669).

Let $\Gamma_{\mathrm{lab}}$ be the positive-component @{term:def:group/group} of @thm:B25. The integral line, plane and flag classification and [complete]{.other-sense} @{term:def:group-orbit/stabilizer} families are @thm:o2-orbit-fibres and @thm:o2-positive-parabolic-families; the degree-two row has four lines, seven planes and thirteen incident-flag @{term:def:group-orbit/orbits}. Their @{term:def:hsd-arithmetic-subgroup/arithmetic} correspondence with Enriques cusp pairs is @thm:A5, and their actual zero-cusp @{term:def:codomain-of-a-map/images} and chambers are @thm:coble-four-arithmetic-cusp-groups.

[Complete]{.other-sense} the geometric interpretation for the specified functor: determine the realized boundary objects and relate the invariant-lattice genus-one pencils to degenerations in the anti-invariant @{term:def:period-map/period} @{term:def:lattice/lattice} as asked in @qst:distinguished-elliptic-fibration. The two @{term:def:isotropic-subspace/isotropic} @{term:def:base-scheme/fibre} types on one smooth cover do not by themselves select one @{term:def:period-map/period} cusp. The stable-marked counts belong to a different @{term:def:arithmetic-group}.
:::

::: {.problem #prob:B32 title="B3.2. Actual cusp reflection chambers and geometric wall comparison"}

Research: [research#768](https://github.com/dzackgarza/research/issues/768).

At each zero-cusp, distinguish the full integral @{term:def:hsd-parabolic-subgroup/parabolic}, its @{term:def:codomain-of-a-map/image} $G_v^+$ on $K_v$, its subgroup $W_v$ generated by all integral hyperplane @{term:def:reflection-in-a-vector/reflections} in that @{term:def:codomain-of-a-map/image}, and its chamber @{term:def:group-orbit/stabilizer}. The @{term:def:hsd-arithmetic-subgroup/arithmetic} determination, [complete]{.other-sense} @{term:not:coxeter-polytope-faces/walls} and finite chamber symmetries are @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers. The root-orbit inference is @prop:coble-cusp-root-orbits, not the set of individual @{term:not:coxeter-polytope-faces} @{term:def:group-orbit/orbits} under the chamber @{term:def:group-orbit/stabilizer}.

The remaining direct [comparison]{.other-sense} identifies these @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:not:coxeter-polytope-faces/walls} with the actual marked curves and @{term:def:ksba-compactification/stable} contractions, and proves which @{term:not:coxeter-polytope-faces/walls} preserve or change the @{term:def:ksba-compactification/stable-pair} (@prob:B52 and @prob:B53). The normalized restricted Enriques @{term:def:semitoroidal-compactification/semifan} is a proved [arithmetic]{.other-sense} input; equality with an intrinsic Coble stable-pair decomposition requires the realization and reconstruction theorems.
:::

::: {.problem #prob:B33 title="B3.3. Full-lattice lift theorem"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

Lift every cusp-lattice @{term:def:endomorphism-monoid/involution} or description as a composite with a root @{term:def:reflection-in-a-vector/reflection} through the discriminant gluing to the [labeled]{.other-sense} K3 @{term:def:lattice/lattice} datum.
:::

::: {.problem #prob:B34 title="B3.4. Parabolic and elliptic exhaustion theorem"}

Research: [research#768](https://github.com/dzackgarza/research/issues/768).

Enumerate all [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} and relevant @{term:def:elliptic-subdiagram/elliptic-subdiagrams} modulo the @{term:def:hsd-arithmetic-subgroup/arithmetic} chamber @{term:def:endomorphism-monoid/automorphism-group} and verify agreement with the independently computed isotropic-plane @{term:def:group-orbit/orbits}.
:::

### Integral-affine and dlt models {#sec-strategy-B-section4}

::: {.problem #prob:B41 title="B4.1. Mirror and polygon theorem"}

Research: [research#785](https://github.com/dzackgarza/research/issues/785).

Construct, for every direct Coble cusp, the @{term:not:hyperbolic-polytope-setting/mirror} @{term:def:anticanonical-pair}, moment polygons, Symington surgeries, and root-coordinate formulas.
:::

::: {.problem #prob:B42 title="B4.2. Integral-affine realization theorem"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Realize every sufficiently divisible chamber point by a @{term:def:coble-divisor-model} carrying the entire tuple of integral-affine data.
:::

::: {.problem #prob:B43 title="B4.3. Affine-symmetry characterization theorem"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Characterize the direct Coble @{term:def:hsd-period-domain/period} locus exactly by the presence of the prescribed affine @{term:def:endomorphism-monoid/involutions} and exceptional-root data.
:::

::: {.problem #prob:B44 title="B4.4. Algebraic involution theorem"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Promote the affine symmetries to commuting [regular]{.other-sense} @{term:def:endomorphism-monoid/involutions} on general @{term:def:coble-divisor-model/divisor-models} and control the birational-to-regular modification for special models.
:::

::: {.problem #prob:B45 title="B4.5. dlt quotient and relative-Proj theorem"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Prove the dlt and slc properties, @{term:def:canonical-bundle} formula, positivity, and [exact]{.other-sense} @{term:def:ksba-compactification/stable} contractions.
:::

### Sections 5--7 analogues: semifans and boundary classification {#sec-strategy-B-section5}

::: {.problem #prob:B51 title="B5.1. Coble recognizability theorem"}

Research: [research#679](https://github.com/dzackgarza/research/issues/679).

Prove that the divisor data of a direct Coble @{term:def:ksba-compactification/stable-pair} are @{term:def:recognizable-divisor/recognizable} from limiting Hodge and combinatorial data in the sense required by the Alexeev--Engel compactification theory.
:::

::: {.problem #prob:B52 title="B5.2. Geometric relevance theorem"}

Research: [research#768](https://github.com/dzackgarza/research/issues/768).

Determine exactly which direct Coxeter @{term:not:coxeter-polytope-faces/walls} change the @{term:def:ksba-compactification/stable-pair} and hence which roots are relevant.
:::

::: {.problem #prob:B53 title="B5.3. Generalized Coxeter semifan theorem"}

Research: [research#768](https://github.com/dzackgarza/research/issues/768).

Prove that the direct regions of combinatorial constancy are the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} of the direct chambers of @prob:B32.
:::

::: {.problem #prob:B54 title="B5.4. Direct KSBA normalization theorem"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650).

Construct the classifying map, prove properness, finiteness, generic injectivity, and absence of further @{term:def:refinement-coarsening-of-fan/coarsening}.
:::

::: {.problem #prob:B61 title="B6.1. Coble component classification"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Classify all finite and affine component pairs, including equations, quotient @{term:def:endomorphism-monoid/involutions}, branch curves, ramification divisors, and contractions.
:::

::: {.problem #prob:B71 title="B7.1. Complete boundary theorem"}

Research: [research#671](https://github.com/dzackgarza/research/issues/671).

List every Type II and Type III @{term:def:ksba-compactification/stable} @{term:def:coble-surface} and prove compatibility with the Baily--Borel and semitoroidal incidence diagrams.
:::

### Direct geometric inputs {#sec-strategy-B-assessment}

The direct construction requires a @{term:def:recognizable-divisor} (@prob:B51), algebraic realization of the @{term:def:coble-marked-root/marked-root} and @{term:def:endomorphism-monoid/involutions} (@prob:B42, @prob:B43, @prob:B44), and the @{term:def:ksba-compactification/stable} contractions of @prob:B45. These determine the intrinsic relevance marking in @prob:B52.

## Strategy C: direct K3-to-Coble folding or composition with a root reflection {#sec-strategy-folding}

### Candidate mechanism {#sec-strategy-C-mechanism}

The identity $I_{\Co}=w_\alpha I_{\mathrm{En}}$ suggests that the Coble theory can be obtained from the K3 @{term:def:endomorphism-monoid/involution} space $\mcf_{(2,2,0)}$ by direct composition with a root @{term:def:reflection-in-a-vector/reflection}, rather than by first @{term:def:folding-bc} to Enriques and then slicing by $\alpha^\perp$.

At a cusp, the candidate operation is $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$.

### Required chain {#sec-strategy-C-chain}

::: {.problem #prob:C1 title="C1. Classification of admissible involutions of the K3 cusp lattices"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

Classify the admissible @{term:def:endomorphism-monoid/involutions} of the two @{term:def:reflective-lattice/reflective} K3 cusp @{term:def:lattice/lattices}, together with their integral embeddings and lifts preserving the fixed labelled Coble datum. Identify the resulting fixed @{term:def:lattice/lattice}, the @{term:def:codomain-of-a-map/image} of the centralizer and its @{term:def:kernel-cokernel}, and the independently defined @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp @{term:def:group/group} $G_v^+$ of @thm:coble-four-arithmetic-cusp-groups.
:::

::: {.problem #prob:C2 title="C2. Direct root-folding theorem"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

For the admissible direct Coble @{term:def:endomorphism-monoid/involutions} of @prob:C1, classify the root @{term:def:group-orbit/orbits} and determine the @{term:def:saturation/primitive} integral representatives of the nonzero restricted normals. Establish the forward root/@{term:def:reflection-in-a-vector/reflection} membership and the full converse for the roots whose @{term:def:reflection-in-a-vector/reflections} belong to the specified @{term:def:codomain-of-a-map/target} @{term:def:group/group} $W_v$; compare separately with all roots of $K_v$. Retain the full general transfer theorem of @qst:fixed-lattice-chamber-comparison, including its @{term:def:lattice/lattice}, integrality, @{term:def:lattice-divisibility/divisibility}, group-membership and chamber hypotheses. Arbitrary root-set symmetries need not preserve a @{term:def:weyl-chamber/simple-system}, and an @{term:def:group-orbit/orbit} sum need not be @{term:def:saturation/primitive} or a root.
:::

::: {.problem #prob:C3 title="C3. Chamber-intersection theorem"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

Prove that the appropriately chosen Coxeter chamber intersects the direct Coble fixed subspace in a fundamental chamber for the independently specified @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:reflection/reflection-group} $W_v$. Identify the centralizer restriction @{term:def:codomain-of-a-map/image} and @{term:def:kernel-cokernel}, prove equality of all relevant @{term:not:hyperbolic-polytope-setting/mirrors} and the group-generation statement, and compare the actual embedding with the chambers in @prop:coble-recorded-facets-are-arithmetic-chambers. Include the non-diagram actions and the extra @{term:def:hsd-arithmetic-subgroup/arithmetic} hypotheses of @qst:fixed-lattice-chamber-comparison.
:::

::: {.problem #prob:C4 title="C4. Full-lattice and geometric realization theorem"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

Lift the cusp action to $L_{K3}$ and identify it with the geometric pair of @{term:def:endomorphism-monoid/involutions} on @{term:def:coble-divisor-model/divisor-models}.
:::

::: {.problem #prob:C5 title="C5. Comparison with the wall-link construction"}

Research: [research#784](https://github.com/dzackgarza/research/issues/784).

Prove that the direct folded chamber agrees with the @{term:def:orthogonal-complement/orthogonal} link of the corresponding Enriques root @{term:not:coxeter-polytope-faces} after the [comparison]{.other-sense} of [labeled]{.other-sense} embeddings.
:::

## Strategy D: computation-first arithmetic and Vinberg analysis {#sec-strategy-computational}

### Integral orbit and chamber calculations {#sec-strategy-D-legitimate}

The integral orbit-fibre theorem @thm:o2-orbit-fibres reduces cusp enumeration to finite discriminant-form @{term:def:group-orbit/orbits} once the @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:codomain-of-a-map/images} are fixed. The resulting cusp @{term:def:lattice/lattices} and @{term:def:reflection/reflection-groups} are the inputs to Vinberg's algorithm. For a [complete]{.other-sense} Coxeter chamber, @prop:maximal-parabolic-complexity gives finite procedures for [elliptic]{.other-sense} and [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} enumeration.

### Geometric realization {#sec-strategy-D-invalid}

The @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp and chamber calculations provide the @{term:def:lattice/lattice} data for @prob:B41. Realization by @{term:def:integral-affine-divisor} models and recovery of the @{term:def:ksba-compactification/stable-pair} are the assertions of @prob:B42, @prob:B43, @prob:B44 and @prob:B45.

## Strategy E: hybrid direct-open and inherited-boundary approach {#sec-strategy-hybrid}

One can combine the direct open-period theorem with boundary models obtained from the AEGS @{term:def:ksba-compactification/stable} family.
The [comparison]{.other-sense} with the Heegner divisor is made at the open level before the boundary is analyzed.

1. direct @{term:def:projective-variety/projective} coverage and [labeled]{.other-sense} rigidity;

2. equality of direct monodromy with the Heegner @{term:def:group-orbit/stabilizer} @{term:def:group/group};

3. open-period factorization through $\mcf_{\mathrm{En},2}$;

4. restriction of the AEGS family to the direct @{term:def:hsd-period-domain/period} space identified in steps 1--3;

5. integral cusp and Vinberg calculations for the @{term:def:codomain-of-a-map/image} of the [labeled]{.other-sense} centralizer;

6. normalized toroidal restriction and semitoroidal compatibility;

7. generic reconstruction/no-further-coarsening.
