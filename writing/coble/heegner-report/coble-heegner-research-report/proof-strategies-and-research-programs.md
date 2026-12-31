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

::: {.proof proves="thm:A5"}
The @{term:def:codomain-of-a-map/image} of $\Stab_{\Gamma_{\En,2}}(\bZ\alpha)$ on $T_\Co$ is $\Gamma_{\mathrm{lab}}$ by the restriction-image calculation and @thm:B25, with the component convention fixed. The @{term:def:kernel-cokernel} is $\langle s_\alpha\rangle$ by @lem:full-stabilizer. The @{term:def:reflection-in-a-vector/reflection} belongs to $\Gamma_{\En,2}$: for $\alpha^2=-2$, $s_\alpha(z)-z=(z,\alpha)\alpha$ is integral and acts trivially on the @{term:def:metric-dual/discriminant-group}, and a negative-root @{term:def:reflection-in-a-vector/reflection} @{term:def:group-orbit/preserves} the type-IV component.

Every lift of an element fixing $F$ setwise fixes the same sublattices in $T_\En$, since its restriction to $T_\Co$ is that element. Thus restriction of the global surjection to the pair @{term:def:group-orbit/stabilizer} is still onto, with the same @{term:def:kernel-cokernel}. Multiplying a lift by $s_\alpha$ changes its action on $\alpha$ and changes nothing on $T_\Co$, giving the unique vector-fixing lift. Restriction is an actual @{term:def:lattice/lattice} homomorphism, so it @{term:def:commutative-diagram/commutes} with the flag inclusions and orthogonal-quotient maps. Finally, conjugating a pair $(\alpha,F)$ by an element of $\Gamma_{\En,2}$ transports these @{term:def:exact-pair/exact-sequences}. The single @{term:def:group-orbit/orbit} of the Coble roots (@thm:coble-root-orbit-uniqueness-published) gives the usual @{term:def:group-orbit/orbit} correspondence with pairs over the Enriques cusps.

Primitivity of an @{term:def:isotropic-subspace/isotropic} sublattice is preserved in this [comparison]{.other-sense} because $T_\Co$ is @{term:def:saturation/primitive} in $T_\En$; @{term:def:saturation} of a sublattice of $T_\Co$ in $T_\En$ lies in the same rational subspace and hence in $T_\Co$. The [complete]{.other-sense} integral @{term:def:group-orbit/orbit} and @{term:def:group-orbit/stabilizer} data are @thm:o2-orbit-fibres and @thm:o2-positive-parabolic-families.
:::

::: {.corollary #cor:A6 title="A6. The normalized arithmetic toroidal closure"}
For the specified Coble Heegner subdomain and its actual @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}, the normalization of the closure in an induced toroidal chart is the toroidal chart for the Coble unipotent-center @{term:def:lattice/lattice} and the intersected @{term:def:closed-cone/cones}, with its induced @{term:def:hsd-arithmetic-subgroup/arithmetic} action. The character @{term:def:semigroup-monoid/monoids} are @{term:def:monoid-saturation/saturated} in the actual @{term:def:codomain-of-a-map/source} character @{term:def:toric-lattice}. This is the local toroidal input of @thm:coble-semitoroidal-normalized-closure, whose proof checks the congruence levels, finite maps, @{term:def:group/group} descent and rank-two cusp data using [@Lan22, Proposition 3.4(1)--(5)].
:::

::: {.proof proves="cor:A6"}
At a neat level the @{term:def:split-torus/torus} map and induced @{term:def:closed-cone/cones} are those of the cited proposition. For an affine @{term:def:codomain-of-a-map/source} @{term:def:split-torus/torus} chart, the normalization of a @{term:def:semigroup-monoid/monoid} algebra replaces its @{term:def:codomain-of-a-map/image} @{term:def:semigroup-monoid/monoid} by its @{term:def:monoid-saturation} in the @{term:def:group/group} of @{term:def:codomain-of-a-map/source} characters; the latter is the toric chart of the intersected @{term:def:closed-cone/cone}. The @{term:def:codomain-of-a-map/source} @{term:def:group/group} is the actual induced cusp @{term:def:lattice/lattice}, including any finite @{term:def:lattice/lattice} @{term:def:index}. The finite level quotient descends this chart with the @{term:def:hsd-arithmetic-subgroup/arithmetic} action, as in the proof of @thm:coble-semitoroidal-normalized-closure.
:::

::: {.corollary #cor:A7 title="A7. Arithmetic semitoroidal compatibility"}
For the normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} Coble Heegner closure, the local toroidal closures of @cor:A6 glue with the rank-two (Type II) boundary data and the AEGS semitoroidal contractions. Their resulting @{term:def:semitoroidal-compactification/semifan} has the full-dimensional intersections of the ambient @{term:def:semitoroidal-compactification/semifan} with the Coble cusp subspaces as its @{term:def:maximal-cone-of-fan/maximal-cones}. This is @thm:coble-semitoroidal-normalized-closure and its application @cor:coble-polarized-semitoroidal-closures, using [@AE23, Theorem 5.14] and [@AEGS25, Theorem 5.9]. The separate [comparison]{.other-sense} with the independently defined direct Coble @{term:def:ksba-compactification/stable} families remains @qst:ksba_semitoroidal_comparison_residual and research#650.
:::

::: {.proof proves="cor:A7"}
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

The @{term:def:period-map/period} and marked-family arguments are @thm:B24 and @thm:B25.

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

::: {.proof proves="thm:no-loop-carries-the-sign"}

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

::: {.remark #rmk:sign-plane-answered title="Positive-plane signs and family monodromy"}

The elements $\epsilon$ and $\iota$ are words in the @{term:def:lattice/lattice} @{term:def:reflection-in-a-vector/reflections} (@thm:coble-block-sign-in-w). The scalar-twist family realizes $\iota$ as integral monodromy on the cover-tuple stack (@thm:no-loop-carries-the-sign).
:::

::: {.corollary #cor:four-groups-decided title="The four arithmetic groups and the memberwise chamber obstruction"}

The Heegner @{term:def:group/group} equals $\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the @{term:def:congruence-group/congruence-group} is the union of this half with its $s_\zeta$-coset. The actual chamber-preserving $\Gamma^{\mathrm{dir}}_{\Co,2}$ equals the Heegner @{term:def:group/group} at a member with $\Pic=S_\Co$, but is strictly smaller at $b_\star$ (@thm:chamber-subscript-image). The universal cover-tuple monodromy of @thm:B25 is the four-label @{term:def:group/group} (the generic chamber @{term:def:group/group}).
:::

::: {.proof proves="cor:four-groups-decided"}

The @{term:def:congruence-group/block-compatible} identification and the equality of the four-label and generic chamber-preserving @{term:def:group/group} with the Heegner @{term:def:group/group} are @prop:direct-eq-heegner and @thm:reflected-pair-integral-gluing. The real spinor character is a homomorphism to $\{\pm1\}$; the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ lies in the @{term:def:congruence-group/congruence-group} and has negative real spinor character. Its @{term:def:kernel-cokernel} is the Heegner @{term:def:group/group}, so the @{term:def:congruence-group/congruence-group} is the disjoint union of that subgroup and its $s_\zeta$-coset. The [strict]{.other-sense} inclusion at $b_\star$ is @thm:chamber-subscript-image.
:::

::: {.corollary #cor:g3-g4-decided title="The Heegner and congruence entries versus the member's direct entry"}

With the notation $G_1=\Gamma^{\mathrm{geom}}_{\Co,2}$, $G_2=\Gamma^{\mathrm{dir}}_{\Co,2}$, $G_3=\Gamma^{\mathrm{Hdg}}_{\Co,2}$, $G_4=\Gamma^{\mathrm{cong}}_{\Co,2}$, we have $G_2=G_3$ at a member with $\Pic=S_\Co$ and $G_2\subsetneq G_3$ at $b_\star$. The inclusion $G_3\subsetneq G_4$ holds, of @{term:def:index} two, independently of the chamber. In particular there is no identification $G_1=G_2=G_3$ uniform over all one-node members, [even]{.other-sense} though the @{term:def:transport-and-monodromy/monodromy-group} of a connected family is independent of the chosen basepoint up to @{term:def:transport-and-monodromy/parallel-transport}.
:::

::: {.proof proves="cor:g3-g4-decided"}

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
