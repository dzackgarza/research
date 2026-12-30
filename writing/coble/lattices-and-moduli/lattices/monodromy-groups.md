# Universal and presentation monodromy groups {#sec-coble-monodromy-groups}

::: {.theorem #thm:gamma-co-is-full title="G1: actual universal VHS and tautological arithmetic VHS"}
Put $D_0=D(T_\Co)^+\setminus Z_T$, with $Z_T$ the anti-invariant root arrangement. On the @{term:def:hsd-arithmetic-subgroup/arithmetic} stack $[D_0/\Orth^+(T_\Co)]$, the tautological integral local system has monodromy $\Orth^+(T_\Co)$. Its @{term:def:pullback-of-local-system/pullback} along the actual @{term:def:period-map/period} @{term:def:cells/morphism} of the universal cover-retaining Coble stack is the universal anti-invariant @{term:def:lattice/lattice} system. The induced map on fundamental @{term:def:group/groups} is surjective after applying the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:transport-and-monodromy/monodromy-representation}, so
$$
\Gamma_\Co=\Orth^+(T_\Co).
$$
The analogous assertions for the numerical degree-two stack hold with its actual @{term:def:hsd-period-domain/period} locus and @{term:def:group/group} $H=R_{\gent}\cap\Orth^+(T_\Co)$. The actual stack @{term:def:cells/morphisms} are not @{term:def:equivalence-of-objects/equivalences} of stacks.
:::

::: {.proof}
The complement of the locally finite root arrangement is @{term:def:path-connectedness/unhyphenated} by the real-codimension-two @{term:not:paths-of-a-groupoid-quotient/path} argument of @thm:gamma-co-is-the-stack-monodromy. The quotient marking torsor of the @{term:def:hsd-arithmetic-subgroup/arithmetic} stack has connected total space, so the endpoint @{term:def:group/group} elements of its @{term:def:based-loop/loops} range over the entire @{term:def:arithmetic-group}; its defining @{term:def:permutation-representation/representation} on $T_\Co$ is @{term:def:permutation-representation/faithful}. This is @lem:orbifold-monodromy-of-a-nonfree-quotient and @thm:quotient-local-system-descent. For the classical polarized locus, @{term:def:path-connectedness} connectedness follows by joining its actual marked objects to @{term:def:picard-general-coble} ones in the local charts and joining their @{term:def:period-map/periods} by @{term:def:path-connectedness/paths} in the @{term:def:picard-general-coble} locus, as in @thm:gamma-co-is-the-stack-monodromy. For the actual universal systems the marked-family descent [comparison]{.other-sense} is @thm:coble-vhs-marking-cover, and the marked @{term:not:paths-of-a-groupoid-quotient/paths} of @thm:gamma-co-is-the-stack-monodromy prove surjectivity of the composed @{term:def:permutation-representation/representations}, independently of the [arithmetic]{.other-sense} computation. The inertia obstructions in @thm:coble-chamber-stack-presentations rule out the asserted stack @{term:def:equivalence-of-objects/equivalences}, while the same local system can pull back across such a @{term:def:cells/morphism}.
:::

::: {.lemma #lem:gamma-co-labelled-index title="The principal $S_{10}$-bundle $B\to\bar B$ and the index $10!$"}

Let $B=V/\PGL_3$ and $\bar B=[V/(\PGL_3\times S_{10})]$ be the labelled and @{term:not:d2-plane-sextic-base/unlabelled-bases} of @not:d2-plane-sextic-base, with the local system $\bT$ of @lem:d2-local-system and the @{term:def:transport-and-monodromy/monodromy-groups}
$$\Gamma_\Co(B)=\rho\qty{\pi_1(B,s)},\qquad \Gamma_\Co(\bar B)=\rho\qty{\pi_1(\bar B,s)}$$
of @lem:d2-labelled-base-monodromy and @lem:d2-local-system(4), the @{term:def:based-loop/base-point} of $B$ lying over that of $\bar B$. Then
1. $\Gamma_\Co(B)=\Gamma_\Co(\bar B)\cap\ker\bar\rho$.
2. $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=\abs{\bar\rho\qty{\Gamma_\Co(\bar B)}}$, and $\bar\rho(\Gamma_\Co(\bar B))=\Theta$; so this @{term:def:index} is $\abs{\Theta}=10!=3\,628\,800$ (@prop:gamma-co-geometric-bound(2), @lem:relabelling-discriminant-action(3)).
:::

::: {.proof}

The map $B\to\bar B$ is a principal $S_{10}$-bundle of stacks (@lem:d2-labelling-cover), so $\pi_1(B,s)$ is the @{term:def:kernel-cokernel} of the surjection $\pi_1(\bar B,s)\to S_{10}$; the classes $\varepsilon_i$ are permuted by the elements of $S_{10}$ and fixed by no other generator (@lem:d2-local-system(4)).

*First inclusion.* A @{term:def:based-loop} of $\pi_1(B,s)$ acts trivially on the labels; hence it fixes each of the classes $\varepsilon_1,\dots,\varepsilon_{10}$ of @lem:d2-local-system(2), and it fixes $\varepsilon_0$ on every [base]{.other-sense}. Its monodromy therefore acts trivially on $M$ and on $A_M$, hence, by @lem:coble-discriminant-actions-conjugate, trivially on $A_{T_\Co}$. So $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)\cap\ker\bar\rho$.

*Second inclusion.* Let $\gamma\in\pi_1(\bar B,s)$ with $\rho(\gamma)\in\ker\bar\rho$. Its monodromy acts trivially on $A_{T_\Co}$, hence, by @lem:coble-discriminant-actions-conjugate, trivially on $A_M$. The action of the label permutations on $A_M$ is @{term:def:permutation-representation/faithful}: $[h/2],[e_1/2],\dots,[e_{10}/2]$ is a $\ZZ/2$-basis of $A_M$, and a permutation $\sigma$ carries $[e_i/2]$ to $[e_{\sigma(i)}/2]$ and fixes $[h/2]$, so distinct permutations give distinct matrices (the same statement is [@YZZ25, Lemma 6.7 and its proof]). Hence $\gamma$ acts trivially on the labels, that is $\gamma\in\pi_1(B,s)$. Hence $\Gamma_\Co(\bar B)\cap\ker\bar\rho\subseteq\Gamma_\Co(B)$.

The @{term:def:index}. The map $\bar\rho$ carries $\Gamma_\Co(\bar B)$ onto its @{term:def:codomain-of-a-map/image}, with @{term:def:kernel-cokernel} $\Gamma_\Co(\bar B)\cap\ker\bar\rho=\Gamma_\Co(B)$ by the two inclusions, so
$$[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=\abs{\bar\rho\qty{\Gamma_\Co(\bar B)}}.$$
That @{term:def:codomain-of-a-map/image} is a subgroup of $\Theta$ (@prop:gamma-co-geometric-bound(2)) and it is $\Theta$: the relabelling arrows act on $T_\Co$ by the @{term:def:lattice-discriminant-class/discriminant-classes} $\gamma\bar\rho_M(\sigma)\gamma^{-1}$ over all $\sigma\in\mathfrak S_{10}$, and that is $\Theta$ (@lem:relabelling-discriminant-action(3)); equivalently the label permutations are all realized by the monodromy of the unlabelled family. So the @{term:def:index} is $\abs{\Theta}=10!$.
:::

::: {.lemma #lem:d2-monodromy-in-discriminant-kernel title="The labelled family has trivial discriminant action"}

For the actual family on $B$ of @lem:d2-unpolarised-family, the monodromy is contained in $K^+=\widetilde\Orth^+(T_\Co)$. Its @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} is $K^+/\{\pm\id\}$.

:::

::: {.proof}
The eleven classes in @lem:d2-local-system(2) are global @{term:def:transport-and-monodromy/flat-sections}, span the @{term:def:saturation/primitive} @{term:def:invariant_coinvariant_lattices/invariant-lattice}, and are fixed by transport. The discriminant actions on the two @{term:def:saturation/primitive} @{term:def:orthogonal-complement/orthogonal} @{term:def:lattice/lattices} in the unimodular K3 @{term:def:lattice/lattice} agree through their anti-isometry, so the action on $A_{T_\Co}$ is trivial. The Hodge two-plane @{term:def:orientation-classes/orientation} gives the positive condition. The @{term:def:projective-variety/projective} equality is @thm:gamma-co-is-stable, which applies the effective nodal-sextic orbifold theorem.
:::

::: {.lemma #lem:d2-arrangement-classes title="The projected roots cutting the nodal-sextic arrangement"}

Use the @{term:def:saturation/primitive} @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M=\ZZ H\perp L$, $L=A_1^{\oplus10}$ and $Q=T_\Co$ inside the unimodular K3 @{term:def:lattice/lattice}, with $H^2=2$. The arrangement $\mathcal H_{10A_1}$ of [Yu--Zheng--Zhong, *Moduli spaces of sextic curves with simple singularities and their compactifications*, arXiv:2505.16727, Theorem 3.4 and preceding definition, p. 8](https://arxiv.org/pdf/2505.16727) is the union of the restrictions of the @{term:not:hyperbolic-polytope-setting/mirrors} of roots $r\perp H$, $r\notin L$. Write $r=(\lambda+\gamma)/2$ by projection to $L_\QQ\oplus Q_\QQ$. Then $\lambda\in L$, $\gamma\in Q$, and the gluing condition is that the divided classes agree via the anti-isometry from $A_M$ to $A_Q$. In particular
$$
\gamma^2=-8+2\sum_{i=1}^{10} n_i^2,\qquad \lambda=\sum_i n_i\ell_i.
$$
A nonempty intersection with the type IV @{term:def:hsd-period-domain/domain} requires $\gamma^2<0$. Thus only the projected @{term:not:lattice-basic-invariants/norms} $-8,-6,-4,-2$ can give hyperplanes there. The arrangement contains, but is strictly larger than, the short-root arrangement of $Q$.

:::

::: {.proof}
The two projections have denominator dividing two because the @{term:def:metric-dual/discriminant-groups} of the @{term:def:saturation/primitive} invariant and anti-invariant @{term:def:lattice/lattices} have @{term:def:exponent-of-abelian-group/exponent} two. The $H$-coefficient is zero by orthogonality, and $\gamma\ne0$ by primitivity of $L$ (it is a direct summand of the @{term:def:saturation/primitive} $M$). The equation follows by taking squares. A nonzero vector in a real space of @{term:def:signature} $(2,n)$ can be perpendicular to a positive-definite two-plane if and only if its square is negative: the @{term:def:orthogonal-complement/orthogonal-complement} of such a plane is @{term:def:definiteness/negative-definite}, and conversely the complement of a negative vector has @{term:def:maximal-positive-definite-subspace/positive-index} two. An @{term:def:isotropic-subspace/isotropic} projected vector therefore has no perpendicular @{term:def:period-map/period} in the [domain]{.other-sense}.

Every @{term:def:2elementary-roots} $\delta\in Q$ itself is an allowed $r$, with $\lambda=0$, $\gamma=2\delta$. For an additional @{term:not:hyperbolic-polytope-setting/mirror} take $\lambda=\ell_1+\ell_2$, of square $-4$. The anti-isometric @{term:def:codomain-of-a-map/image} of $[\lambda/2]$ lies in the @{term:def:characteristic-of-field/characteristic} element's perpendicular of $A_Q$, is nonzero and has quadratic value $1$ modulo $2$. The hyperbolic-plane vector $u=e'-f'\in U(2)\subset Q$ is @{term:def:saturation/primitive} of square $-4$, and $[u/2]$ is another such [nonsingular]{.other-sense} class. The quadratic form on the @{term:def:two-elementary-isotropic-types/characteristic} perpendicular is @{term:def:polarization/nondegenerate} over $\mathbb F_2$ (@lem:coble-discriminant-blocks); Witt extension gives an isometry carrying one [nonsingular]{.other-sense} class to the other, and extend it by the identity on the @{term:def:two-elementary-isotropic-types/characteristic} line. By Nikulin's surjectivity theorem (@thm:two-elementary-surjectivity, Theorem 3.6.3 of [@Nik80], p. 144), this finite isometry lifts to $\Orth(Q)$. Thus there is a @{term:def:saturation/primitive} $\gamma$ of square $-4$ with the required glued class. The vector $r=(\lambda+\gamma)/2$ lies in the @{term:def:unimodular/unimodular-lattice}, is perpendicular to $H$, and has square $-2$. Its @{term:not:hyperbolic-polytope-setting/mirror} meets the [domain]{.other-sense} and is not a short-root @{term:not:hyperbolic-polytope-setting/mirror}: proportional rational vectors of squares $-4$ and $-2$ would have squared ratio $2$ or $1/2$, impossible for a rational ratio.
:::

::: {.lemma #lem:d2-vanishing-reflections title="Short-root mirrors and the sign of local monodromy"}

1. A vector $ah+v$ of $Q=\langle h\rangle\perp E_{10}(2)$ has square $-2$ precisely when $a$ is [odd]{.other-sense} and $v^2=-2(a^2+1)$.
2. Each such root defines a @{term:not:hyperbolic-polytope-setting/mirror} in $\mathcal H_{10A_1}$, and the additional @{term:not:hyperbolic-polytope-setting/mirrors} are as in @lem:d2-arrangement-classes.
3. The short-root @{term:def:reflection-in-a-vector/reflection} $s_\delta$ belongs to the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group}, and its @{term:def:projective-action} is realized by a @{term:def:based-loop} of the labelled presentation.
4. The full short-root @{term:def:group/group} $W(Q)$ is contained in the integral monodromy of the equation-marked cover family of @prop:sign-is-a-loop-of-the-labelled-base.

:::

::: {.proof}
Squares in $E_{10}(2)$ are multiples of four, which gives (1), and (2) is the preceding @{term:def:lattice/lattice} lemma. A @{term:def:reflection-in-a-vector/reflection} in a square-minus-two vector is integral and fixes every @{term:def:lattice-discriminant-class/discriminant-class}, because its difference on a @{term:def:lattice-discriminant-class} is an integral multiple of the root. It @{term:def:group-orbit/preserves} the @{term:def:hsd-period-domain/period} component by fixing a positive plane pointwise. Its @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} is realized by @thm:gamma-co-is-stable. For a double-cover family extending across the origin as a transverse smoothing of a single @{term:def:ordinary-double-point}, local monodromy is the Picard--Lefschetz @{term:def:reflection-in-a-vector/reflection} (see [@Huy16, Chapter 7, §5.4, proof of Proposition 5.5]). Part (4) follows from the full equation-marked @{term:def:codomain-of-a-map/image} in @prop:sign-is-a-loop-of-the-labelled-base.
:::

::: {.theorem #thm:gamma-co-is-stable title="The exact projective monodromy of the labelled sextic presentation"}

Let $B=V/\PGL_3$ and $\bar B=[B/S_{10}]$ with the genuine cover family of @lem:d2-unpolarised-family. Put $K^+=\widetilde\Orth^+(T_\Co)$ and $Z=\{\pm\id\}$. Then

1. $\Gamma_\Co(B)\leq K^+$ and $\Gamma_\Co(\bar B)\leq\Gamma_{10A_1}$.
2. Their [projective]{.other-sense} @{term:def:codomain-of-a-map/images} are exactly $K^+/Z$ and $\Gamma_{10A_1}/Z$, respectively. In particular the @{term:def:index} of $\Gamma_\Co(B)$ in $K^+$ is either one or two, with equality of the @{term:def:group/groups} if and only if $-\id\in\Gamma_\Co(B)$. The analogous conclusion holds on $\bar B$.
3. On the cover-retaining plane-presentation stacks (labelled and unlabelled) the integral monodromy @{term:def:codomain-of-a-map/images} are $K^+$ and $\Gamma_{10A_1}$, respectively. A different integral lift of the same @{term:def:projective-variety/projective} system on an effective presentation can change the central character; it is not determined by the @{term:def:period-map/period-map}. The particular resultant choice is specified by @lem:d2-unpolarised-family.

:::

::: {.proof}
The two upper bounds follow from the actual labelled @{term:def:lattice/lattice} classes and unimodular gluing: the labelled @{term:def:group/group} fixes them, and the unlabelled @{term:def:group/group} permutes the ten exceptional classes, hence has discriminant action in $\Theta$. @{term:def:orientation-classes/initial-orientation} of the @{term:def:period-map/period} plane is preserved. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:codomain-of-a-map/image} of the marked $H,\Delta$ @{term:def:group-orbit/stabilizer} is $\Gamma_{10A_1}=\Orth^+(Q)\cap\bar\rho^{-1}(\Theta)$ by discriminant gluing. Indeed, every such marked isometry permutes the exceptional classes and fixes $H$, so its action on the discriminant of $Q$ lies in $\Theta$ by @lem:relabelling-discriminant-action. Conversely an isometry of $Q$ with this action pairs with the corresponding permutation on the span of $H,\Delta$. The pair @{term:def:group-orbit/preserves} the graph of the gluing isometry and therefore extends to the K3 @{term:def:lattice/lattice} by @cor:lifting-unimodular. It fixes $H$ and permutes $\Delta$, as required.

The effective unlabelled nodal-sextic quotient is the orbifold of the [irreducible]{.other-sense} type $10A_1$ in [Yu--Zheng--Zhong, arXiv:2505.16727, Theorem 3.4, p. 8, Proposition 6.5(i), Proposition 6.6, p. 24, and Lemma 6.7, p. 25](https://arxiv.org/pdf/2505.16727). Its @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} hypothesis holds by the definition of $V$; the @{term:def:lattice/lattice} $P=\langle H\rangle\oplus A_1^{10}$ and the $S_{10}$ action on its discriminant are exactly those of @lem:d2-local-system. The cited statements prove an @{term:def:isomorphism-of-objects/isomorphism} of effective orbifolds
$$
\bar B\cong[(D^+\setminus\mathcal H_{10A_1})/(\Gamma_{10A_1}/Z)].
$$
The stack quotient on the right has a connected manifold as its covering atlas: a locally finite union of proper complex hyperplanes has @{term:def:path-connectedness/path-connected} complement in the [domain]{.other-sense}. For example one can join two points in coordinate balls by a two-segment @{term:def:path-connectedness} avoiding the measure-zero @{term:def:closed-cone/cones} over the real codimension-two strata, as in @thm:gamma-co-is-the-stack-monodromy. Given any @{term:def:group/group} element, choose such a @{term:def:path-connectedness} between a [base]{.other-sense} @{term:def:period-map/period} and its translate; using the corresponding endpoint @{term:def:group/group} arrow defines an orbifold @{term:not:paths-of-a-groupoid-quotient/loop}. Thus the map from the orbifold fundamental @{term:def:group/group} onto the effective @{term:def:arithmetic-group} is surjective.

To compute the @{term:def:projective-action/projective} transport of the family, locally mark its cohomology and lift its @{term:def:period-map/period} to the @{term:def:codomain-of-a-map/domain}. The actual @{term:def:period-map/period-maps} are the ones of Theorem 3.4 by the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the double plane; on overlaps the lifts differ by the change-of-marking isometries. Projectively these are exactly the transition elements in the effective orbifold @{term:def:period-map/period-map} of Proposition 6.5(i). At a special @{term:def:base-scheme/fibre} the [comparison]{.other-sense} of isotropy is the one in Proposition 6.1 and Proposition 6.5, where the cover's deck transformation is divided out on both sides. Equivalently, a @{term:def:based-loop} lifts in the @{term:def:projective-variety/projective} marking cover to its @{term:def:period-map/period} @{term:def:path-connectedness} with the same endpoints, so the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient's endpoint element is the @{term:def:projective-action/projective} class of actual transport. This proves @{term:def:projective-action/projective} surjectivity.

The $S_{10}$-cover $B\to\bar B$ has @{term:def:kernel-cokernel} on fundamental @{term:def:group/groups} precisely the @{term:def:based-loop/loops} preserving the labels. Under the @{term:def:projective-action/projective} @{term:def:permutation-representation/representation} that permutation is the discriminant action in $\Theta$, since the invariant classes are permuted faithfully on $A_M$ (Lemma 6.7), and the discriminant gluing agrees with the action on $Q$. The @{term:def:kernel-cokernel} of the map $\Gamma_{10A_1}/Z\to\Theta$ is $K^+/Z$, because $Z$ acts trivially on the exponent-two @{term:def:metric-dual/discriminant-group}. @{term:def:projective-variety/initial-projective} surjectivity on $\bar B$ therefore gives @{term:def:projective-variety/projective} surjectivity on $B$. If $L$ is either integral @{term:def:codomain-of-a-map/image} inside its asserted ambient @{term:def:group/group} $G$, the equality of [projective]{.other-sense} @{term:def:codomain-of-a-map/images} means $LZ=G$, so $[G:L]=[Z:L\cap Z]$, either one or two.

The cover-retaining plane-presentation stack is the $\mu_2$-gerbe of @lem:d2a-moduli-stack. Its actual cohomology transport includes the [projective]{.other-sense} @{term:def:codomain-of-a-map/image} just computed and the deck inertia acting by $-\id$ on $Q$. It also satisfies the same integral upper bound. Hence its @{term:def:codomain-of-a-map/image} is the entire specified ambient @{term:def:group/group}. This proves (3). In fact if a cover on the effective [base]{.other-sense} has @{term:def:permutation-representation/representation} $\rho$, [twist]{.other-sense} that cover by the $\mu_2$-torsor defined by the character $\det\circ\rho$; the new @{term:def:permutation-representation/representation} is $\gamma\mapsto(\det\rho(\gamma))\rho(\gamma)$. Since $\rank Q=11$ is [odd]{.other-sense}, this lift has determinant $+1$ and cannot contain $-\id$. It still has the same full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image}. The torsor is an [ordinary]{.other-sense} two-sheeted topological cover with its induced holomorphic structure on the analytic @{term:def:base-scheme/base} (or a finite étale cover by the Riemann existence theorem on the complex algebraic @{term:def:base-scheme/base}); descent of the double-cover algebra gives the twisted genuine family. In the unlabelled case perform the @{term:def:form-twist} on the effective stack. Thus a full integral @{term:def:codomain-of-a-map/image} is not a consequence of the [projective]{.other-sense} @{term:def:codomain-of-a-map/image}, [even]{.other-sense} when the cover has been constructed globally.
:::

The integral and effective presentation @{term:def:group/groups} are compared with the unmarked stack in @thm:gamma-co-sextic-group.

::: {.remark #rmk:gamma-co-is-stable-context title="The remaining integral question on the effective presentation"}

For the specified square-root family over the effective labelled [base]{.other-sense}, $\Gamma_\Co(B)$ has @{term:def:index} one or two in $\widetilde\Orth^+(T_\Co)$; equality is equivalent to realization of the central sign $-\id$ (@qst:gamma-co-sign-is-realised). The cover-retaining presentation stack and the equation-marked [base]{.other-sense} have full @{term:conv:stable-subgroup/stable} integral @{term:def:codomain-of-a-map/image} (@thm:gamma-co-is-stable).
:::

::: {.remark #rmk:d2-marked-moduli-and-the-sign title="Marked moduli, projective transport and deck inertia"}

The marked-family @{term:not:paths-of-a-groupoid-quotient/path} theorem @thm:gamma-co-is-the-stack-monodromy computes the monodromy of the actual unmarked Coble stack; @cor:coble-invariant-marking-monodromy computes the invariant-marked @{term:def:codomain-of-a-map/image}. The effective plane-presentation orbifold has the @{term:def:projective-variety/projective} holonomy of @thm:gamma-co-is-stable. The cover-retaining presentation has deck inertia acting as $-\id$; the effective quotient does not. The construction and descent of a genuine chosen cover on the effective [base]{.other-sense}, including its square-root line, are in @lem:d2-unpolarised-family.
:::

::: {.remark #rmk:d2-routes-for-the-equality title="Projected roots and the central sign"}

The projected-root arrangement strictly contains the short-root arrangement (@lem:d2-arrangement-classes). Its additional @{term:not:hyperbolic-polytope-setting/mirror} has negative @{term:not:lattice-basic-invariants}. The scalar @{term:def:based-loop} on the equation-marked [base]{.other-sense} realizes the deck sign (@prop:sign-is-a-loop-of-the-labelled-base); its projection to the effective [base]{.other-sense} is constant.
:::

::: {.remark #rmk:gamma-co-orbifold-obstruction title="The effective period orbifold"}

The nodal-sextic orbifold theorem of [@YZZ25, Propositions 6.5--6.6, p. 24] identifies the @{term:def:projective-action/projective-monodromy} of @thm:gamma-co-is-stable. Its effective quotient divides out $\{\pm\id\}$.
:::

::: {.question #qst:gamma-co-sign-is-realised title="The remaining sign for the particular resultant cover on the effective presentation"}


Research: [research#663](https://github.com/dzackgarza/research/issues/663).

Does the specified resultant-square-root family of @lem:d2-unpolarised-family realize $-\id$ on a @{term:def:based-loop} of $B$? By @thm:gamma-co-is-stable, its @{term:def:index} in $\widetilde\Orth^+(T_\Co)$ is one if so, two otherwise. Determine also whether each short-root @{term:def:reflection-in-a-vector/reflection} is realized with its integral sign by a @{term:def:based-loop} of this family, and identify the local monodromy signs at its @{term:not:hyperbolic-polytope-setting/mirrors}.
:::

::: {.proposition #prop:sign-is-a-loop-of-the-labelled-base title="The equation-marked family realizes the full stable positive group"}

Let $\widehat V\to V$ be the $\mathbb C^*$-torsor of nonzero sextic equations in the tautological line, retaining the node labels. Define its actual K3 family by the blow-up of the ten nodes and the double-cover multiplication given by the pulled-back tautological equation. Its integral monodromy on $Q$ is $\widetilde\Orth^+(Q)$, including $-\id$.

:::

::: {.proof}
The tautological section trivializes the [base]{.other-sense} line on $\widehat V$, so the half-line is the relative anticanonical line and the family is globally defined. The invariant labelled classes are fixed and transport @{term:def:group-orbit/preserves} @{term:def:orientation-classes/orientation}, giving the @{term:conv:stable-subgroup/stable} positive upper bound. The maps $\widehat V\to V\to B$ are locally trivial with connected @{term:def:base-scheme/fibres} $\mathbb C^*$ and $\PGL_3$. Thus their maps on fundamental @{term:def:group/groups} are onto: lift a [base]{.other-sense} @{term:def:based-loop} and close it by a @{term:def:path-connectedness} in the @{term:def:injective-map/fibre}. All genuine cover lifts of this plane family have identical @{term:def:projective-action/projective} transport, since they differ locally by the central deck sign, and their quotient and branch are the same. Therefore @thm:gamma-co-is-stable(2) gives the full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} on $\widehat V$.

For a fixed sextic equation $F$, the @{term:def:based-loop} of equations $tF$ with $|t|=1$ is a @{term:def:based-loop} of $\widehat V$ fixing the labelled nodes. Over the double cover $t=u^2$ it trivializes by scaling the covering coordinate by $u$; the @{term:def:path-connectedness} from $u=1$ to $u=-1$ therefore has monodromy the deck @{term:def:endomorphism-monoid/involution}, which acts as $-\id$ on $Q$. Together with @{term:def:projective-variety/projective} surjectivity this proves full integral @{term:def:codomain-of-a-map/image}. The @{term:def:based-loop} is constant after projecting to $V$ or $B$.
:::

::: {.remark #rmk:the-sign-is-a-loop-not-a-missing-sign title="The sign distinguishes a chosen lift from its effective period quotient"}

The sign on the cover-retaining stack and equation-marked [base]{.other-sense} is established by @thm:gamma-co-is-stable and @prop:sign-is-a-loop-of-the-labelled-base. On the effective labelled [base]{.other-sense} the @{term:def:index} is at most two because the @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} is the full @{term:conv:stable-subgroup/stable} @{term:def:projective-action/projective} @{term:def:group/group}. Its integral equality is equivalent to @qst:gamma-co-sign-is-realised. The @{term:def:hsd-arithmetic-subgroup/arithmetic} identity $-\id\in W(T_\Co)$ is @thm:coble-block-sign-in-w.
:::

::: {.remark #rmk:no-loop-carries-the-sign-is-another-base title="Different bases and the projective period map"}

The @{term:def:projective-action} of $-\id$ is trivial. The scalar @{term:def:based-loop} over the nonzero-equation [base]{.other-sense} realizes $-\id$ in integral transport, and the cover-retaining presentation has it as inertia (@prop:sign-is-a-loop-of-the-labelled-base; @thm:gamma-co-is-stable).
:::

::: {.proposition #prop:gamma-co-geometric-bound title="The discriminant image on each base"}

Let $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ be the @{term:def:transport-and-monodromy/monodromy-groups} of the labelled and @{term:not:d2-plane-sextic-base/unlabelled-bases} of @def:coble-family-unpolarized, and $\Gamma_\Co$ that of the moduli stack (@def:gamma-co-groups(1)).

1. On the labelled [base]{.other-sense} $B$, $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$, so $\bar\rho(\Gamma_\Co(B))=\theset{1}$ (@thm:gamma-co-is-stable(1)).
2. On the @{term:not:d2-plane-sextic-base/unlabelled-base} $\bar B$, $\bar\rho(\Gamma_\Co(\bar B))\subseteq\Theta\definedas\gamma\,\bar\rho_M(\mathfrak S_{10})\,\gamma^{-1}$, where $\gamma\colon A_M\to A_N(-1)$ is the gluing isometry of @lem:coble-discriminant-actions-conjugate and $\mathfrak S_{10}$ permutes $e_1,\dots,e_{10}$ and fixes $e_0$. The @{term:def:group/group} $\Theta$ is isomorphic to $\mathfrak S_{10}$, of order $10!$, and is a proper subgroup of $\Orth(q_{T_\Co})$ of @{term:def:index} $2^{13}\cdot3\cdot17\cdot31=12\,951\,552$.
:::

::: {.proof}

(1) is @thm:gamma-co-is-stable. For (2), a point of $\bar B$ is a sextic together with its ten nodes as a set (@not:d2-plane-sextic-base), so the class $e_0=f^*H$ of the @{term:def:pullback-of-divisor/pullback} of a line is the value of a global section of $\bV|_{\bar B}$, while the ten classes $e_1,\dots,e_{10}$ are permuted. A monodromy operator therefore fixes $e_0$ and acts on $M$ by an element of $\mathfrak S_{10}$, and @lem:coble-discriminant-actions-conjugate gives $\bar\rho(\Gamma_\Co(\bar B))\subseteq\gamma\bar\rho_M(\mathfrak S_{10})\gamma^{-1}$. That $\Theta\cong\mathfrak S_{10}$, and its @{term:def:index}, is the computation of the same paragraph: the classes $[e_i/2]$, $i\ge1$, are permuted among themselves and $[e_0/2]$ is fixed, so $\mathfrak S_{10}\to\Orth(q_M)$ is @{term:def:injective-map/injective}, $|\Theta|=10!$, and $[\Orth(q_{T_\Co}):\Theta]=\abs{\Orth(q_{T_\Co})}/10!=2^{13}\cdot3\cdot17\cdot31$ by @prop:coble-discriminant-group.
:::

::: {.remark #rmk:gamma-co-coarse-space title="The universal cover family does not descend to the coarse variety"}

The universal K3 cover family does not descend to the intrinsic @{term:def:hsd-period-domain/period} variety $M_\Co$, whereas the presentation space $B\cong B_{\mathrm{pts}}$ carries its specified family (@rmk:d2-what-is-open(1)); @thm:gamma-co-is-full computes the tautological monodromy on the @{term:def:hsd-arithmetic-subgroup/arithmetic} stack and its @{term:def:pullback-square} to the actual stack. Both @{term:def:codomain-of-a-map/images} equal $\Orth^+(T_\Co)$, and neither is $\Gamma_\Co(B)$.
:::

::: {.lemma #lem:d2a-family-is-yzz title="The D2a family is the family $X_F$ of Yu--Zheng--Zhong"}

Let $\bar B$ be the @{term:not:d2-plane-sextic-base/unlabelled-base} of @def:coble-family-unpolarized(2), let $\mcx\to\mcs\to\bar B$ be the family of @lem:d2-unpolarised-family(3), and let $\bT$ be the local system of @lem:d2-local-system. Let $T=10A_1$, let $\mcv_T$ be the space of sextics of type $T$ and $\mcm_T=\mcv_T/\PGL_3$ [@YZZ25, §2.1], and let $Q_F=P_F^{\perp\Lambda_F}$ be the local system of [@YZZ25, §3.1]. Then the family $\mcx\to\mcs\to\bar B$ and the family $X_F\to\mcv_T$ of [@YZZ25, §2.3] have the same [base]{.other-sense} up to labelling, the same @{term:def:base-scheme/fibres}, and stalkwise the same @{term:def:lattice/lattice} with the same generators; the local system $\bT$ has @{term:def:stalk/stalk} $Q_F$ and the generating classes $H_F,\ell_1,\dots,\ell_{10}$ of [@YZZ25, §3.1]. Their @{term:def:projective-variety/projective} equivariant [comparison]{.other-sense} is @thm:gamma-co-is-stable; an integral [comparison]{.other-sense} also requires equality of the central characters.
:::

::: {.proof}

*The [bases]{.other-sense}.* A point of $\bar B$ is an @{term:def:irreducible-closed-subset/irreducible} plane sextic with its ten nodes as a set (@not:d2-plane-sextic-base), that is a sextic of the [irreducible]{.other-sense} type $T=10A_1$; a sextic of type $T$ determines its singular set, so forgetting the labelling is a surjection $V\to\mcv_T$ whose @{term:def:base-scheme/fibres} are the $10!$ orderings of the nodes, and quotienting by $S_{10}$ and $\PGL_3$ identifies $\bar B$ with $\mcm_T$.

The @{term:def:base-scheme/fibres}. For a sextic $Z$ of type $T$, [@YZZ25, §2.3] defines $X_F$ as the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the double cover of $\PP^2$ branched along $Z$. The @{term:def:base-scheme/fibre} of @lem:d2-unpolarised-family(1) is the double cover of $\Bl_{p_1,\dots,p_{10}}\PP^2$ branched along the @{term:def:strict-transform/proper-transform} $C_b$ of $Z$. At a node of $Z$ the double cover has local equation $z^2=xy$, an $A_1$ singularity; blowing up the node replaces it by the exceptional curve, along which the @{term:def:strict-transform/proper-transform} of $Z$ is smooth of self-intersection $-4$, and the double cover branched along it is smooth there, the exceptional curve lifting to a $(-2)$-curve. That is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the $A_1$ point, and the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} is unique, so the two constructions give the same @{term:def:k3-surface/k3-surface} with the same covering @{term:def:endomorphism-monoid/involution} and the same @{term:def:strict-transform/proper-transform} of $Z$.

*The local systems.* [@YZZ25, §3.1] puts $P_F=\generators{H_F}\oplus L_F$, with $L_F=A_1^{\oplus10}$ generated by the classes of the ten exceptional curves of the resolution and $H_F$ the class of the @{term:def:pullback-of-divisor/pullback} of a line, and $Q_F=P_F^{\perp\Lambda_F}$. The span $\bM$ of @lem:d2-local-system(2) is generated by the class $\varepsilon_0$ of the @{term:def:pullback-of-divisor/pullback} of a line and the classes $\varepsilon_1,\dots,\varepsilon_{10}$ of the ten exceptional curves, and $\bT=\bM^{\perp}$. By the identification of the @{term:def:base-scheme/fibres} the two generating sets are the same classes of $H^2(X_F)$, so $P_F=\bM$ and $Q_F=\bT$.



The action of $\PGL_3$ on the labelled [base]{.other-sense} $V$ is @{term:def:free-group-action/free}, so $B=V/\PGL_3$ is a space and $\bT$ on $B$ is an [ordinary]{.other-sense} @{term:def:local-system-of-lattices} (@lem:d2-plane-sextic-freeness(2)--(3)).

On the @{term:not:d2-plane-sextic-base/unlabelled-base}, projectivities permuting the nodes give orbifold @{term:def:group-orbit/stabilizers}. An integral equivariant [comparison]{.other-sense} there must identify their actions on the cohomology @{term:def:stalk/stalks}, including the deck sign (@rmk:gamma-co-orbifold-obstruction).
:::

::: {.theorem #thm:gamma-co-sextic-group title="The sextic base: $\Gamma_{10A_1}=\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)$, and the two indices"}

Let $T=10A_1$, so that $P=\generators{H}\oplus L$ with $L=A_1^{\oplus10}$ and $Q=P^{\perp\Lkt}=T_\Co$ (@thm:occult-period-map-sextics, @lem:ten-a1-permutation-forces-strictness), and let $\Gamma_{10A_1}\le\Orth(T_\Co)$ be the @{term:def:group/group} of [@YZZ25, §3.1] for that type: the @{term:def:codomain-of-a-map/image} of $\Orth(\Lkt,\Delta,H)\to\Orth(Q)$, restricted to the subgroup preserving the component $\bD(Q)$. Let $\Theta\le\Orth(q_{T_\Co})$ be the @{term:def:codomain-of-a-map/image} of the permutations of $e_1,\dots,e_{10}$ fixing $e_0$ (@prop:gamma-co-geometric-bound(2)). Then:

0. The @{term:not:d2-plane-sextic-base/unlabelled-base} $\bar B$ of @def:coble-family-unpolarized is the moduli stack of sextics of [irreducible]{.other-sense} type $T=10A_1$, with coarse space $\mathcal M_T$, and the @{term:def:stalk/stalk} of the local system $\bT$ of @lem:d2-local-system is the @{term:def:lattice/lattice} $Q_F$ of [@YZZ25, §3.1] (@lem:d2a-family-is-yzz). The integral @{term:def:group/group} identity $\Gamma_\Co(\bar B)=\Gamma_{10A_1}$ on the effective presentation is not a consequence of the @{term:def:stalk/stalk} [comparison]{.other-sense}; its @{term:def:projective-action/projective} version is proved by @thm:gamma-co-is-stable, for the reason recorded in @rmk:gamma-co-orbifold-obstruction; what holds is $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$ (@prop:gamma-co-geometric-bound(2)), with the @{term:def:index} of $\Gamma_\Co(B)$ in $\Gamma_\Co(\bar B)$ equal to $\abs{\bar\rho(\Gamma_\Co(\bar B))}$ (@lem:gamma-co-labelled-index).
1. $\Theta\cong\mathfrak S_{10}$ and $|\Theta|=10!=3\,628\,800$.
2. $\Gamma_{10A_1}=\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)$.
3. $[\Gamma_{10A_1}:\widetilde\Orth^+(T_\Co)]=|\Theta|=10!$ and
$$[\Orth^+(T_\Co):\Gamma_{10A_1}]=\frac{\abs{\Orth(q_{T_\Co})}}{10!}=2^{13}\cdot3\cdot17\cdot31=12\,951\,552 .$$
4. $\widetilde\Orth^+(T_\Co)\subsetneq\Gamma_{10A_1}\subsetneq\Orth^+(T_\Co)$. The actual effective-family @{term:def:codomain-of-a-map/images} satisfy $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$ and $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ by @lem:gamma-co-labelled-index. Both [projective]{.other-sense} @{term:def:codomain-of-a-map/images} are the entire corresponding @{term:def:projective-action/projective} @{term:def:group/groups}, by @thm:gamma-co-is-stable. Both integral indices in the corresponding ambient @{term:def:group/group} are equal and at most two. The unmarked stack has the full positive @{term:def:group/group}, and is not the unlabelled presentation.
:::

::: {.proof}

(0). A point of $\bar B$ is an @{term:def:irreducible-closed-subset/irreducible} plane sextic with its ten nodes as a set (@not:d2-plane-sextic-base), which is the datum of a sextic of the [irreducible]{.other-sense} type $T=10A_1$ in the sense of [@YZZ25, §2.1]; reducible sextics with ten nodes form a different type and are not points of $\bar B$. By @lem:d2a-family-is-yzz the two families have the same [base]{.other-sense}, the same @{term:def:base-scheme/fibres} and stalkwise the same @{term:def:lattice/lattice}.

By [@YZZ25, Thm. 3.4] the @{term:def:period-map/period-map} induces an @{term:def:isomorphism-of-objects/isomorphism} $\mathcal M_T\cong\Gamma_T\backslash(\bD_T-\mathcal H_T)$ of *coarse spaces*, and by [@YZZ25, Prop. 6.6] with [@YZZ25, Prop. 6.5] the @{term:def:period-map/period-map} [preserves]{.other-sense} orbifold structures on the quotient $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$ of [@YZZ25, Thm. 1.1].

$P\Gamma_T=\Gamma_T/\{\pm\id\}$, and [@YZZ25, §6.1] states that $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$ is a *different orbifold* from $\Gamma_T\backslash(\bD_T-\mathcal H_T)$: $-\id$ acts trivially on $\bD_T$, so it lies in every point @{term:def:group-orbit/stabilizer} of the second and in none of the first. The @{term:def:lattice/lattice} local system cannot be carried across that [comparison]{.other-sense} either, because $-\id$ acts on the @{term:def:stalk/fibre} $Q_F=T_\Co$ as $-\id$ (@prop:coble-discriminant-group) and not as the identity; an orbifold local system with @{term:def:stalk/fibre} $Q_F$ therefore does not descend to $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$. So the cited orbifold statement is a statement about the @{term:def:period-map/period}, and it does not identify the @{term:def:transport-and-monodromy/monodromy-group} of $\bT$ with $\Gamma_T$. The integral sign is the question @qst:gamma-co-sign-is-realised.

(1) is @prop:gamma-co-geometric-bound(2).

(2), *the inclusion $\subseteq$.* By [@YZZ25, §3.1] an element of $\Orth(\Lkt,\Delta,H)$ @{term:def:group-orbit/preserves} $H$ and the set $\Delta=\theset{r_1,\dots,r_{10}}$ of the ten classes of the resolution. Hence its restriction to $P$ lies in $\Orth(P,H,\Delta)$, which is $\operatorname{Aut}(\Delta)\cong\mathfrak S_{10}$ and acts on $A_P\cong\ZZ/2\times(\ZZ/2)^{10}$ by permuting the ten generators $[r_i/2]$ and fixing $[H/2]$ [@YZZ25, Lemma 6.7]. By @lem:coble-discriminant-actions-conjugate the discriminant action on $Q=T_\Co$ is $\gamma\bar\rho_P(\psi)\gamma^{-1}$ for $\psi$ the restriction to $P$, so it lies in $\Theta$. That gives the inclusion into $\bar\rho^{-1}(\Theta)$; the inclusion into $\Orth^+(T_\Co)$ is the restriction to the component in the definition of $\Gamma_{10A_1}$ [@YZZ25, §3.1].

(2), *the inclusion $\supseteq$.* Let $\varphi\in\Orth^+(T_\Co)$ with $\bar\rho(\varphi)\in\Theta$. By [@YZZ25, Lemma 6.7] the map $\Orth(P,H,\Delta)\to\Orth(A_P)$ has @{term:def:codomain-of-a-map/image} $\gamma^{-1}\Theta\gamma$, so there is $\psi\in\Orth(P,H,\Delta)$ with $\bar\rho_P(\psi)=\gamma^{-1}\bar\rho(\varphi)\gamma$; equivalently $\bar\rho(\varphi)=\gamma\bar\rho_P(\psi)\gamma^{-1}$, which by @lem:coble-discriminant-actions-conjugate is the condition that the pair $(\psi,\varphi)$ preserve the gluing subgroup of $P\oplus Q$ in $\Lkt$. By Nikulin's criterion [@Nik80, Cor. 1.5.2], which is @thm:automorphism-lifting-criterion, the pair then extends to an isometry $g\in\Orth(\Lkt)$ with $g|_P=\psi$ and $g|_Q=\varphi$. Since $\psi$ @{term:def:group-orbit/preserves} $H$ and permutes $\Delta$, so does $g$; hence $\varphi$ is the restriction of an element of $\Orth(\Lkt,\Delta,H)$, and $\varphi\in\Gamma_{10A_1}$ because the restriction map $\Orth(\Lkt,H,\Delta)\to\Gamma_{10A_1}$ is an @{term:def:isomorphism-of-objects/isomorphism}: condition (ii) of [@YZZ25, Prop. 6.5], which holds for the @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} type $10A_1$ by [@YZZ25, Prop. 6.6].

(3). By @thm:two-elementary-surjectivity the map $\bar\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is onto, its hypotheses being that $T_\Co$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, which it is: $T_\Co=\generators{2}\oplus E_{10}(2)$ of @{term:def:signature} $(2,9)$ (@prop:coble-period-domain(2)). The @{term:def:kernel-cokernel} $\ker\bar\rho$ contains the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ in a @{term:def:saturation/primitive-vector} $\zeta$ of square $2$, and $s_\zeta\notin\Orth^+(T_\Co)$ (@prop:gamma-co-reflective-set(2)); so of the two cosets of $\ker\bar\rho$ over a class $g\in\Orth(q_{T_\Co})$ one lies in $\Orth^+$, and $\bar\rho$ maps $\Orth^+(T_\Co)$ onto $\Orth(q_{T_\Co})$. Hence $\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)\to\Theta$ is onto with @{term:def:kernel-cokernel} $\Orth^+(T_\Co)\intersect\ker\bar\rho=\widetilde\Orth^+(T_\Co)$, so the first @{term:def:index} is $|\Theta|=10!$, and the second is $|\Orth(q_{T_\Co})|/10!$ with $|\Orth(q_{T_\Co})|$ from @prop:coble-discriminant-group.

(4). The relative @{term:def:index} of the presentation @{term:def:group/groups} is $10!$ by @lem:gamma-co-labelled-index, which follows from the @{term:def:permutation-representation/faithful} permutation action on the invariant discriminant and the connected label cover. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:index} of $\Gamma_{10A_1}$ over the @{term:conv:stable-subgroup/stable} @{term:def:group/group} is also $10!$ by (3). Hence the two remaining indices are equal by multiplicativity of subgroup indices. Their bound and @{term:def:projective-variety/projective} equality are @thm:gamma-co-is-stable. The distinction from the unmarked stack is @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.corollary #cor:gamma-co-inclusions title="The actual and presentation monodromy groups"}

1. The effective labelled family has full @{term:conv:stable-subgroup/stable} [projective]{.other-sense} @{term:def:codomain-of-a-map/image}, integral @{term:def:index} at most two in $\widetilde\Orth^+(T_\Co)$; the cover-retaining labelled presentation and the nonzero-equation family have that entire integral @{term:def:group/group} (@thm:gamma-co-is-stable, @prop:sign-is-a-loop-of-the-labelled-base).
2. The effective unlabelled family has full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} in $\Gamma_{10A_1}/\{\pm\id\}$ and integral @{term:def:index} at most two; its actual cover-retaining presentation stack has integral @{term:def:codomain-of-a-map/image} $\Gamma_{10A_1}$. The two chosen effective-family @{term:def:codomain-of-a-map/images} have relative @{term:def:index} $10!$ by the discriminant action and the label cover.
3. The universal unmarked stack has $\Gamma_\Co=\Orth^+(T_\Co)$ and the actual degree-two stack has $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The @{term:conv:stable-subgroup/stable} quotient is associated instead to the invariant-marked stack (@cor:coble-invariant-marking-monodromy).
:::

::: {.proof}
By @thm:gamma-co-is-stable the @{term:def:projective-variety/projective} labelled @{term:def:codomain-of-a-map/image} is the whole projectivization of the @{term:conv:stable-subgroup/stable} @{term:def:group/group}.
The @{term:def:kernel-cokernel} of projectivization consists of the two signs, giving the @{term:def:index} bound.
The @{term:def:based-loop} of @prop:sign-is-a-loop-of-the-labelled-base supplies the missing possibility $-\id$ in the nonzero-equation family, and the deck transformation supplies it in the cover presentation.
For the unlabelled family apply the same argument to the [projective]{.other-sense} @{term:def:codomain-of-a-map/image} of @thm:gamma-co-sextic-group.
The discriminant action on the ten distinct exceptional classes is @{term:def:permutation-representation/faithful} on the permutations, with labelled @{term:def:kernel-cokernel} by @lem:gamma-co-labelled-index.
Its @{term:def:codomain-of-a-map/image} has order $10!$, giving the relative @{term:def:index} independently of scalar signs.
Finally @thm:gamma-co-is-the-stack-monodromy computes the two universal @{term:def:codomain-of-a-map/images}, and @cor:coble-invariant-marking-monodromy imposes the invariant marking.
:::

::: {.remark #rmk:gamma-co-stable-quotient-counts title="Which quotient the stable counts describe"}
The @{term:conv:stable-subgroup/stable} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient has $527$ line @{term:def:group-orbit/orbits} and $189\,720$ plane @{term:def:group-orbit/orbits} by the integral lifting results @thm:coble-zero-cusp-count(2) and @thm:plane-fibre(3). These describe the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of the invariant-marked stack @{term:def:codomain-of-a-map/image}; the unmarked universal @{term:def:codomain-of-a-map/image} is the full positive @{term:def:group/group}. Since the deck sign is trivial on @{term:def:isotropic-subspace/isotropic} sublattices, either integral lift of the full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} on the effective labelled [base]{.other-sense} gives the same @{term:def:hsd-arithmetic-subgroup/arithmetic} subspace-orbit counts.
:::

::: {.remark #rmk:gamma-co-d2a title="The presentation groups and the actual stack group"}
The labelled presentation @{term:def:group/group} lies in $\widetilde\Orth^+(T_\Co)$ and the unlabelled presentation @{term:def:group/group} lies in $\Gamma_{10A_1}$; their relative @{term:def:index} is $10!$ (@lem:gamma-co-labelled-index, @thm:gamma-co-sextic-group). The universal stack has monodromy $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, [even]{.other-sense} on the classical open substack. The @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient by the full @{term:def:lattice-isometries} identifies the two @{term:def:hsd-period-domain/period} components and gives the same @{term:def:hsd-arithmetic-subgroup/arithmetic} space as the quotient of one component by the positive @{term:def:group/group}.
:::

::: {.remark #rmk:gamma-co-status title="Universal groups and the presentation sign"}
The universal unmarked @{term:def:group/group} is $\Orth^+(T_\Co)$; the actual numerical degree-two @{term:def:group/group} is the positive restricted Enriques @{term:def:group-orbit/stabilizer} (@thm:gamma-co-is-the-stack-monodromy). The effective labelled and unlabelled presentation @{term:def:group/groups} have their full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/images} by @thm:gamma-co-is-stable, with integral @{term:def:index} at most two in the corresponding @{term:def:arithmetic-group}. Their cover-retaining presentation stacks, and the nonzero-equation labelled family for the first, have the full integral @{term:def:codomain-of-a-map/images}. The central sign for the specific resultant cover on the effective labelled [base]{.other-sense} is the question @qst:gamma-co-sign-is-realised.
:::

## The universal degree-two monodromy and the Enriques stabilizer

::: {.lemma #lem:coble-family-identification title="The universal Coble VHS is the boundary specialization of the Enriques-cover VHS"}

Use the actual one-node cover stack $\mathcal P$ and its boundary $\mathcal D$ of @def:enriques-one-node-cover-stack. Over $\CC$, put $U=\mathcal P^{\mathrm{an}}\setminus\mathcal D^{\mathrm{an}}$, and write $i:\mathcal D^{\mathrm{an}}\hookrightarrow\mathcal P^{\mathrm{an}}$ and $j:U\hookrightarrow\mathcal P^{\mathrm{an}}$. For the @{term:def:classifying-object/universal-family}, let $\bT_U$ be the anti-invariant integral local system on the free-involution locus. There is a [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} of integral @{term:def:lattice/lattice} local systems
$$
\bT_\Co\simeq i^{-1}j_*\bT_U.
$$
It respects the limiting Hodge filtrations, arrows and inertia. Its @{term:def:injective-map/fibre} is $\delta^{\perp T_\En}=T_\Co$, where $\delta$ is the vanishing root, defined up to sign. The same statement holds after the numerical degree-two refinement of @cor:coble-one-node-boundary-degree-two and restriction to its classical Coble boundary.

For a family classified by a @{term:def:cells/morphism} $B\to\mathcal D^{\mathrm{an}}$, its Coble local system is the @{term:def:pullback-of-local-system/pullback} of this universal boundary system. This statement concerns the fixed anti-invariant @{term:def:lattice/lattice}, which need not be the full @{term:not:k3-automorphism-data/transcendental-lattice} at a special Picard @{term:def:injective-map/fibre}.
:::

::: {.proof}
@thm:coble-equivariant-one-node-boundary identifies $\mathcal D$ with the actual cover-retaining Coble stack by contraction and blowup of the fixed section, compatibly with arbitrary @{term:def:base-scheme/base-change} and arrows. @thm:coble-boundary-integral-vhs proves the displayed integral [comparison]{.other-sense} using the universal transverse smoothing, Picard--Lefschetz invariants and integral specialization. The numerical refinement and its @{term:def:numerical-polarization/polarization} compatibility are @cor:coble-one-node-boundary-degree-two.

The operation $j_*$ here is performed on that universal unramified transverse smoothing before restriction and @{term:def:pullback-square}. It cannot be recomputed after an arbitrary ramified change of smoothing parameter: after $t=u^2$ the local @{term:def:reflection-in-a-vector/reflection} monodromy becomes trivial, but the specialization @{term:def:codomain-of-a-map/image} remains $\delta^\perp$, not the larger @{term:def:invariant_coinvariant_lattices/invariant-lattice}. This is the base-change distinction in @thm:coble-boundary-integral-vhs.
:::

::: {.remark #rmk:coble-family-identification-status title="Boundary and geometric comparisons"}
The one-node boundary [equivalence]{.other-sense} and universal integral VHS [comparison]{.other-sense} are established by @thm:coble-equivariant-one-node-boundary and @thm:coble-boundary-integral-vhs. They do not restrict a universal smooth Enriques family to a locus of smooth Coble covers: the connecting family has a singular K3 @{term:def:injective-map/fibre}, whose resolution gives the smooth Coble cover. No global marking by eleven plane-model classes is part of the unmarked functor.

The actual degree-two monodromy is independently computed in @thm:gamma-co-is-the-stack-monodromy. The auxiliary direct tuples $\mathfrak R_2,\mathfrak S_2$, the bare contracted @{term:def:codomain-of-a-map/target} $\mathcal V_2$, their resolution correspondence, and their KSBA closures require the separately stated [comparisons]{.other-sense} of @prob:cover-singular-equivalence and @qst:coble-resolved-contracted-ksba-comparison (research#666, #650 and #671). Neither the boundary VHS @{term:def:isomorphism-of-objects/isomorphism} nor equality of @{term:def:arithmetic-group/arithmetic-groups} identifies their objects or inertia. A [comparison]{.other-sense} of stacks is proved from their functors and arrows; it does not require either stack to be an @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of a @{term:def:hsd-period-domain/period-domain}. The actual marked-stack presentations and their period-inertia distinction are @thm:coble-chamber-stack-presentations.
:::

::: {.remark #rmk:coble-universal-family-level title="Universal stacks, a chosen base, and the coarse period space"}
The @{term:def:classifying-object/universal-family} used above lives on the actual cover stack $\mathcal P$ and its numerical refinement. The integral local system defining $\Gamma_{\Co,2}$ lives on the specified degree-two @{term:def:coble-moduli-functor} of @def:gamma-co-groups(5). Pulling it back to a particular @{term:def:scheme-as-lrs/scheme} or finite cover gives the monodromy @{term:def:codomain-of-a-map/image} of that @{term:def:base-scheme/base}, which need not equal the universal stack @{term:def:codomain-of-a-map/image}.

For the compactified Enriques [comparison]{.other-sense}, [@AEGS25, §2.4 and proof of Theorem 5.9, printed pp. 587--588, 611--612] uses the stable-pair stack and its coarse space. Passing to the normalization $B^\nu$ of a coarse @{term:def:nl-locus-enriques/noether-lefschetz-closure} is not passing to a stack atlas or to a finite cover equivalent to the stack. The induced coarse classifying map and descent of an actual family to $B^\nu$ are distinct statements, formulated in [qst:enriques-nl-classifying-descent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent). Neither normalization nor the existence of a coarse classifying @{term:def:cells/morphism} supplies a universal coarse-space family.
:::

::: {.lemma #lem:coble-monodromy-in-stabilizer title="The universal degree-two Coble monodromy lies in the positive restricted Enriques stabilizer"}
For the universal integral local system on the actual degree-two @{term:def:coble-moduli-functor} of @def:gamma-co-groups(5), in the compatible markings of @prop:gamma-co-images,
$$
\Gamma_{\Co,2}\subseteq R_{\gent}\cap\Orth^+(T_\Co).
$$
The @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\ZZ\delta)$ on $T_\Co=\delta^\perp$ equals the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$.
:::

::: {.proof}
A @{term:not:paths-of-a-groupoid-quotient/loop} of the degree-two cover stack @{term:def:group-orbit/preserves} the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M$, the global ramification class $\alpha=-\pi^*K_S$, and the specified relative-Picard class $\tilde h$. The two-label ambient-image calculation in the proof of @thm:gamma-co-is-the-stack-monodromy shows, by integral unimodular gluing, that the restriction to $T_\Co$ of this ambient @{term:def:group-orbit/stabilizer} is exactly $R_{\gent}$. @{term:def:transport-and-monodromy/initial-parallel-transport} @{term:def:group-orbit/preserves} the chosen connected component of the oriented Hodge two-plane, so its @{term:def:codomain-of-a-map/image} lies in the positive subgroup. That theorem proves the reverse inclusion by marked @{term:def:path-connectedness/paths}.

If an element of $\gent$ carries $\delta$ to $-\delta$, composing with $s_\delta$ fixes $\delta$ and does not change its restriction to $\delta^\perp$. The @{term:def:reflection-in-a-vector/reflection} $s_\delta$ acts trivially on the @{term:def:metric-dual/discriminant-group} and belongs to $\gent$, as in @prop:gamma-co-images. Thus the two @{term:def:group-orbit/stabilizers} have the same restriction @{term:def:codomain-of-a-map/image}.
:::

::: {.theorem #thm:coble-monodromy-versus-enriques title="The actual degree-two monodromy and the Enriques stabilizer"}
Put $R=R_{\gent}=\bar\rho^{-1}(P)$ as in @prop:gamma-co-images(3), and $H=R\cap\Orth^+(T_\Co)$. For the @{term:def:transport-and-monodromy/monodromy-group} of the actual cover-retaining stack of @def:coble-family-degree-two:
1. $\Gamma_{\Co,2}\subseteq\Orth^+(T_\Co)$.
2. A @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ in a vector of square two belongs to $\ker\bar\rho\subset R$ but exchanges the @{term:def:hsd-period-domain/period} components. Hence $R=H\sqcup s_\zeta H$, $[R:H]=2$ and $[\Orth(T_\Co):H]=134\,912$.
3. $\Gamma_{\Co,2}\ne R$.
4. $\Gamma_{\Co,2}=H=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co)=\Gamma^{\mathrm{Hdg}}_{\Co,2}$. The four-label @{term:def:hsd-arithmetic-subgroup/arithmetic} centralizer has this @{term:def:codomain-of-a-map/image}, but the memberwise chamber-preserving @{term:def:codomain-of-a-map/image} need not have it at a special direct-construction member, as @thm:reflected-pair-integral-gluing and @prop:direct-eq-heegner explain.
:::

::: {.proof}
The geometric monodromy equality, including the @{term:def:orientation-classes/orientation} inclusion and the reverse inclusion by actual @{term:not:paths-of-a-groupoid-quotient/paths}, is @thm:gamma-co-is-the-stack-monodromy. The @{term:def:reflection-in-a-vector/reflection} assertion is @prop:gamma-co-reflective-set(2). Its other coset proves the component @{term:def:index} two and, with the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:index} $67\,456$ from @prop:gamma-co-images(3), the asserted @{term:def:index} in the full @{term:def:group/group}. The definitions and @prop:direct-eq-heegner identify the @{term:def:arithmetic-group/arithmetic-groups}; the restriction on the memberwise special chamber is essential.
:::

::: {.remark #rmk:coble-monodromy-equality title="The actual degree-two monodromy is the positive restricted stabilizer"}
The universal degree-two monodromy is $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy), of @{term:def:index} two in $R_{\gent}$ (@thm:coble-monodromy-versus-enriques(2)--(3)).
:::

::: {.proposition #prop:coble-monodromy-equality-false title="Universal degree-two and sextic presentation groups"}
Let $H=R_{\gent}\cap\Orth^+(T_\Co)$ and $\Gamma_{10A_1}=\Orth^+(T_\Co)\cap\bar\rho^{-1}(\Theta)$ as before.
1. The containment $\Gamma_{\Co,2}\subseteq\Gamma_{10A_1}$ is false for the actual cover-retaining stack.
2. $H$ is not contained in $\Gamma_{10A_1}$; the indices of these @{term:def:arithmetic-group/arithmetic-groups} in $\Orth^+(T_\Co)$ are respectively $67\,456$ and $12\,951\,552$.
3. $\Gamma_{\Co,2}=H$.
4. $[H:\Gamma_{\Co,2}]=1$ and $[R_{\gent}:\Gamma_{\Co,2}]=2$.
:::

::: {.proof}
Assertion (3) is @thm:gamma-co-is-the-stack-monodromy. For (2), reduction on the positive @{term:def:group/group} is onto, since a @{term:def:reflection-in-a-vector/reflection} in the @{term:def:discriminant-rep/discriminant-kernel} changes the component, and the finite @{term:def:group-orbit/stabilizer} indices are @prop:gamma-co-images(3) and @thm:gamma-co-sextic-group(3). Containment of $H$ in $\Gamma_{10A_1}$ would force the @{term:def:index} of the latter to be no greater, contrary to the displayed numbers. Together with (3) this proves (1). $\bar B$ retains a plane presentation and does not classify all Coble covers (@prop:coble-plane-model-comparison). Finally (4) follows from (3) and the component @{term:def:index} in @thm:coble-monodromy-versus-enriques(2).
:::

::: {.remark #rmk:two-groups-named-gamma-co-2 title="Arithmetic images and moduli problems"}
The numerical degree-two Coble stack has monodromy $H$ by @thm:gamma-co-is-the-stack-monodromy. The direct one-node construction has its own @{term:def:hsd-arithmetic-subgroup/arithmetic} four-label @{term:def:group/group} with @{term:def:codomain-of-a-map/image} $H$ by @prop:direct-eq-heegner. Equality of these @{term:def:codomain-of-a-map/images} is not a proof that their moduli problems, special memberwise chamber @{term:def:group-orbit/stabilizers} or universal families are identical.
:::

::: {.lemma #lem:coble-monodromy-reverse-reduction title="The reverse inclusion splits into a discriminant surjectivity and the stable group"}

Let $\Gamma_{\Co,2}$ be the @{term:def:transport-and-monodromy/monodromy-group} of @def:gamma-co-groups(5), so that $\Gamma_{\Co,2}\subseteq\Orth^+(T_\Co)$ (@thm:coble-monodromy-versus-enriques(1)), and let $R_{\gent} = \bar\rho^{-1}(P)$ (@prop:gamma-co-images(3)). Then
$$\Gamma_{\Co,2} = R_{\gent}\intersect\Orth^+(T_\Co)$$
if and only if both

1. $\bar\rho(\Gamma_{\Co,2}) = P$, and
2. $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$.
:::

::: {.proof}
Since $R_{\gent} = \bar\rho^{-1}(P)$ and $\widetilde\Orth^+(T_\Co) = \ker\bar\rho\intersect\Orth^+(T_\Co)$, the @{term:def:group/group} $R_{\gent}\intersect\Orth^+(T_\Co)$ is the preimage in $\Orth^+(T_\Co)$ of $P$.

If (1) and (2) hold and $g\in R_{\gent}\intersect\Orth^+(T_\Co)$, choose $\gamma\in\Gamma_{\Co,2}$ with $\bar\rho(\gamma) = \bar\rho(g)$, which (1) permits; then $g\gamma^{-1}\in\Orth^+(T_\Co)$ and $\bar\rho(g\gamma^{-1}) = \id$, so $g\gamma^{-1}\in\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$ by (2), and $g\in\Gamma_{\Co,2}$.

Conversely, if $\Gamma_{\Co,2} = R_{\gent}\intersect\Orth^+(T_\Co)$, then (2) holds because $\widetilde\Orth^+(T_\Co)\subseteq R_{\gent}\intersect\Orth^+(T_\Co)$, and (1) holds because $\bar\rho$ carries $R_{\gent}\intersect\Orth^+(T_\Co)$ onto $P$: $\bar\rho$ is onto (@thm:two-elementary-surjectivity), and if $x\in\bar\rho^{-1}(g)$ lies outside $\Orth^+(T_\Co)$, use the integral @{term:def:reflection-in-a-vector/reflection} $s_h$ in the square-$2$ vector $h$ of the summand $\langle h\rangle$ in $T_\Co$. For $y\in T_\Co^*$, $s_h(y)-y=-b(y,h)h\in T_\Co$, so $\bar\rho(s_h)=\id$, while $\spinornorm_\bR(s_h)=[-h^2/2]=[-1]$. Thus $s_hx\in\Orth^+(T_\Co)$ has the same discriminant @{term:def:codomain-of-a-map/image} $g$, and lies in $R_{\gent}$ because $g\in P$ and $R_{\gent}=\bar\rho^{-1}(P)$ by @prop:gamma-co-images(3). The central isometry $-\id_{T_\Co}$ cannot correct this sign: its real spinor @{term:def:spinor-norm/norm} is $[(-1)^2]=[1]$ since $T_\Co$ has @{term:def:maximal-positive-definite-subspace/positive-index} two.
:::

::: {.remark #rmk:coble-monodromy-reverse-status title="The stable subgroup and the discriminant image"}
Both the discriminant-image equality $\bar\rho(\Gamma_{\Co,2})=P$ and containment of the positive @{term:conv:stable-subgroup/stable} @{term:def:group/group} follow from @thm:gamma-co-is-the-stack-monodromy and @lem:coble-monodromy-reverse-reduction. The independent reflection-group @{term:def:index} problem and the monodromy of a chosen parameter-space family remain distinct.
:::

::: {.remark #rmk:coble-monodromy-counts title="Indices and cusp counts"}
The @{term:def:index} of the @{term:def:hsd-arithmetic-subgroup/arithmetic} model of the @{term:def:transport-and-monodromy/monodromy-group} is $[\Orth(T_\Co):R_{\gent}\intersect\Orth^+(T_\Co)] = 134\,912$, twice the $67\,456$ of @prop:gamma-co-images(3), and the @{term:def:degree-of-finite-morphism/degree} of $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)\to\bD(T_\Co)/(R_{\gent}\intersect\Orth^+(T_\Co))$ is $\abs{W(E_8)} = 696\,729\,600$ (@thm:gamma-co-2-comparison(3), halved).

Since $\ker\bar\rho\subseteq R_{\gent}$, @thm:cusp-lifting(4) applies with $\Gamma = R_{\gent}$: parts 1--3 of that theorem hold with $\Gamma\intersect\Orth^+(T_\Co)$ in place of $\Gamma$, and the finite @{term:def:codomain-of-a-map/images} $H$ and $H^+$ agree because the hypothesis $\ker\rho\subseteq\Gamma$ of its last sentence is met. Hence $R_{\gent}$ and $R_{\gent}\intersect\Orth^+(T_\Co)$ have the same @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and on the flags. Two witnesses of the kind that proof uses lie in $\ker\bar\rho$ and outside $\Orth^+(T_\Co)$: the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ in the square-$2$ vector $\zeta$ fixes the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e'$ of the $U(2)$ summand, and $\tau\definedas\id_{\generators{h}}\oplus(-\id_{U(2)})\oplus\id_{E_8(2)}$ fixes the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $\generators{e',\,2h+y}$ for $y = \alpha+\beta$ with $\alpha,\beta$ @{term:def:orthogonal-complement/orthogonal} roots of $E_8(2)$; both are integral @{term:def:endomorphism-monoid/involutions} acting trivially on $A_{T_\Co}$, and $\spinornorm_\bR(\tau) = [(-1)^1] = [-1]$ by @lem:minus-identity-spinor-norm, $\tau$ being $-\id$ on the rank-two summand $U(2)$ of @{term:def:maximal-positive-definite-subspace/positive-index} one (@prop:gamma-co-reflective-set(2) for $s_\zeta$); `computations/reports/coble_779-monodromy-vs-enriques-run.txt` checks the two isometries, the plane and the triviality of both actions on $A_{T_\Co}$. Hence the four $0$-cusps of @prop:coble-cong-point-stabilizer(3) and the seven $1$-cusps of @thm:plane-fibre(3) are counts for $R_{\gent}\intersect\Orth^+(T_\Co)$ as well as for $R_{\gent}$, and they apply to the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient for the actual @{term:def:group/group} $\Gamma_{\Co,2}$ by @thm:coble-monodromy-versus-enriques(4).
:::

::: {.remark #rmk:gamma-co-counts title="Cusp counts for the three arithmetic quotients"}
The quotient $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth(T_\Co)$ has one $0$-cusp, $\Orth^+(T_\Co)$ being transitive on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} (@thm:unpolarized-cusps), and one $1$-cusp, by @thm:plane-transitivity-tco. The @{term:conv:stable-subgroup/stable} quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ has $527$ $0$-cusps (@thm:coble-zero-cusp-count(2)) and $189\,720$ $1$-cusps, one @{term:def:injective-map/fibre} of eight over each of the $23\,715$ liftable classes (@thm:plane-fibre(3)). The subgroup $R_{\gent} = \bar\rho^{-1}(P)$ has four @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} (@thm:four-r-orbits, one over each of Sterk's cusps $2,3,4,5$ by @thm:orbit-per-cusp), hence $D(T_\Co)/R_{\gent}$ has four $0$-cusps (@thm:cusp-fibres-four), and of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes it has $7$, none over the four $1$-cusp types containing $1$ and distributed over the five others as @thm:one-cusp-multiplicities gives: one over $\{2,4,5\}$, one over $\{4,5\}$, two over $\{3,5\}$, one over $\{3,4\}$ and two over $\{5,5\}$; the incidence is $0_k\rightsquigarrow T$ exactly when $k\in T$, with [degrees]{.other-sense} $1,3,3,6$ at $0_2,0_3,0_4,0_5$ and $13$ @{term:def:signature-two-tits-building/edges} (@thm:cusp-diagram-tco); these are counts for $R_{\gent}$ and for its component-preserving subgroup $\Gamma_{\Co,2}$ by @thm:coble-monodromy-versus-enriques(4). Each of these counts is a count of @{term:def:lattice/lattice} @{term:def:group-orbit/orbits} and not only of finite ones: every @{term:def:group/group} named in this paragraph contains $\widetilde\Orth^+(T_\Co)$, so by @thm:coble-integral-lifting-fibre(1), (2) the @{term:def:injective-map/fibre} over one finite datum is a single @{term:def:group-orbit/orbit} and contributes one.

The actual @{term:def:group/group} is $\Gamma_\Co=\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). Thus its @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient has one zero-cusp and one one-cusp by the cited integral @{term:def:group-orbit/orbit} theorems, rather than the counts of the @{term:conv:stable-subgroup}. The @{term:conv:stable-subgroup/stable} counts remain statements about the @{term:conv:stable-subgroup/stable} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient, not about the actual unpolarized stack. These conclusions use the integral @{term:def:group-orbit/orbit} results stated here; they do not substitute a finite-discriminant count for integral lifting.

[@DK13, Prop. 3.2] gives the moduli space as an open subset of the quotient by $\Orth(N)$, and the sentence after it states that the quotient of the $(-2)$-Heegner divisor by $\Orth(U\oplus E(2))$ is birational to that moduli space. By @thm:normalization for $\Gamma = \Gamma^K_\En$ the normalization of that second quotient is $\bD(T_\Co)/R_{\Gamma^K_\En}$, and $R_{\Gamma^K_\En} = \Orth(T_\Co)$ by @prop:gamma-co-images(2), in agreement with the first.
:::
