# Period domain embeddings and the groups of the Coble lattice {#sec-lattices}

::: {#not:lattices-of-chapter .notation title="The lattices of this chapter" defines="$\lkt$; e-10|$E_{10}$; s-en|$S_\En$; t-en|$T_\En$; s-co|$S_\Co$; t-co|$T_\Co$; sdp|$\sdp$; tdp|$\tdp$"}

Write @{term:not:lattices-of-chapter} for the K3 @{term:def:lattice/lattice} and @{term:not:lattices-of-chapter/e-10} for the @{term:def:enriques-lattice}. We use the following decompositions.
$$
\begin{aligned}
    \lkt &= (22, 0, 0)_3 = U^3 \oplus E_8^2 = \latII_{3, 19} &
    E_{10} &= (10, 0, 0)_1 = U \oplus E_8 = \latII_{1, 9} \\
    S_\En &= \EnriquesInvariants_1 = E_{10}(2) &
    T_\En &= (12, 10, 0)_2 = U \oplus E_{10}(2) \\
    S_\Co &= (11, 11, 1)_1 = \generators{-2} \oplus E_{10}(2) &
    T_\Co &= (11,11,1)_2 = \generators{2} \oplus E_{10}(2) \\
    \sdp &= (2,2,0)_1 = U(2) &
    \tdp &= (20, 2, 0)_2 = U \oplus U(2) \oplus E_8^2
\end{aligned}
$$

:::

The geometric @{term:def:lattice/lattice} $S_\Co$ and its complement $T_\Co$ occur on the explicit double plane of @ex:explicit-ten-nodal-sextic, with a @{term:def:based-module} of $S_\Co$ supplied by the eleven geometric @{term:def:pullback-square/pullbacks}.

::: {.lemma #lem:primitive_embedding_eta title="The primitive embedding into the Enriques period lattice"}

Writing

$$
\begin{aligned}
T_\Co = \generators{2} \oplus E_{10}(2) &= \generators{h, e', f',\alpha_1,\cdots, \alpha_8} \\
T_\En = U \oplus E_{10}(2) &= \generators{\tilde e,\tilde f,\tilde e',\tilde f',\tilde \alpha_1,\cdots,\tilde \alpha_8},
\end{aligned}
$$

there is an embedding of @{term:def:lattice/lattices} $T_\Co \injects T_\En$:

$$
\begin{aligned}
\eta: \generators{2} \oplus E_{10}(2) &\to U \oplus E_{10}(2) \\
(h, x) &\mapsto (\tilde e + \tilde f, x)
\end{aligned}
$$

which sends the @{term:def:based-module} vector $h$ of $\generators{2}$ to $\tilde e+\tilde f\in U$ and is the identity on the $E_{10}(2)$ summand.
Since $\coker \eta$ is torsionfree, $\eta$ is a @{term:def:primitive-embedding}.
:::

::: {.proof}

The map is well defined and isometric: $h$ has square $2$ and $\tilde e+\tilde f$ has square $2$, since $\tilde e,\tilde f$ are the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} of $U$ with $\tilde e\cdot\tilde f=1$; and $\eta$ is the identity on $E_{10}(2)$, which is an @{term:def:orthogonal-sum/orthogonal} summand of both sides.
So $\eta$ is a @{term:def:cells/morphism} of @{term:def:lattice/lattices} of $\mathbf{Lat}_{\bZ}$, and it is @{term:def:injective-map/injective} because it is @{term:def:injective-map/injective} on each summand.

For primitivity, $\eta(T_{\Co})=\bZ(\tilde e+\tilde f)\oplus E_{10}(2)$, so
$$
T_\En/\eta(T_\Co)\;\cong\;U/\bZ(\tilde e+\tilde f).
$$
The homomorphism $U\to\bZ$, $a\tilde e+b\tilde f\mapsto a-b$, is surjective with @{term:def:kernel-cokernel} $\bZ(\tilde e+\tilde f)$, so $\coker\eta\cong\bZ$ is @{term:def:torsion-free-module/torsion-free}, and $\eta$ is @{term:def:saturation/primitive} by @prop:primitive-characterization.
:::

::: {.lemma #lem:sequence_of_embeddings title="The chain of period lattice embeddings"}

There is a sequence of @{term:def:primitive-embedding/primitive-embeddings}

$$
T_{\Co} \injects \ten \injects \tdp \injects \lkt
$$

which is unique up to $\Orth(\lkt)$.
In particular, this yields an embedding

$$
\begin{aligned}
\generators{2} \oplus U(2) \oplus E_8(2) &\injects U \oplus U(2) \oplus E_8^2 \\
(h,x,y) & \mapsto (\tilde e + \tilde f, x, y, y)
\end{aligned}
$$

and thus an inclusion of @{term:def:hsd-period-domain/type-iv-period-domains} $\bD(T_\Co)\injects\bD(\tdp)$.
The three matrices, in the standard @{term:def:based-module} of the marking of @thm:theta-co-coordinates, are displayed later in the book.
:::

::: {.proof}

The displayed map is isometric on each summand: on $\generators{2}$ as in @lem:primitive_embedding_eta, on $U(2)$ as the identity, and on $E_8(2)$ because $(y,y)^2 = 2y^2$ in $E_8\oplus E_8$.
Its @{term:def:kernel-cokernel/cokernel} is $U/\bZ(\tilde e+\tilde f)\oplus(E_8\oplus E_8)/\theset{(y,y)}$.
The first summand is $\bZ$ by @lem:primitive_embedding_eta, and $(a,b)\mapsto a-b$ identifies the second with $E_8$.
The @{term:def:kernel-cokernel/cokernel} is @{term:def:torsion-free-module/torsion-free}, so the map is @{term:def:saturation/primitive} by @prop:primitive-characterization.

For uniqueness, by [@AEGS25 Lem. 2.4] it suffices to show uniqueness of $\sen \injects S_{\Co}$, i.e.

$$
E_{10}(2) \injects \generators{-2}\oplus E_{10}(2)
,
$$

or equivalently by untwisting,

$$
E_{10} \injects \generators{-1}\oplus E_{10}
.
$$

This embedding is unique because $E_{10} = U \oplus E_8$ is unimodular.
For a @{term:def:primitive-embedding} $\iota\colon E_{10}\injects L$, @prop:unimodular-splits gives $L\isoto E_{10}\perp E_{10}^{\perp L}$.
By @cons:embedding-gluing-data, its @{term:def:gluing-datum-of-a-pair} is the graph of an isometry between a subgroup of $A_{E_{10}}$ and a subgroup of $A_{E_{10}^{\perp L}}$; since $A_{E_{10}}=0$, the datum is trivial and the embedding is determined by the isometry class of the complement.
Similarly, by [@Nik80 Cor. 1.5.2, Thm. 3.6.3], the homomorphism $\Orth(\lkt)\to \Orth(T_\Co)$ is surjective.
:::

::: {.lemma #lem:locally_closed_embedding_BB title="Extension of an equivariant period-domain map"}

Let an isometric @{term:def:lattice/lattice} inclusion induce a @{term:def:calculus-holomorphic-map/holomorphic-map} of connected type IV @{term:def:hsd-period-domain/domains}. If the map is equivariant for the chosen @{term:def:arithmetic-group/arithmetic-groups}, the induced map of quotients extends uniquely to a @{term:def:cells/morphism} of their Baily--Borel compactifications.
:::

::: {.proof}

The map on quotients has a holomorphic lift, namely the given inclusion of [domains]{.other-sense}. Apply [@KK72, §5, Thm. 2] on the identity components of the transformation @{term:def:group/groups}. For a finite extension of the @{term:def:arithmetic-group/arithmetic-groups} preserving the chosen [domains]{.other-sense}, pass first to compatible normal subgroups in the identity components. Uniqueness on the dense interior makes the extension equivariant under the finite quotient, so it descends. The compactifications are @{term:def:projective-variety/projective}, hence the holomorphic extension is algebraic.
:::

## The groups of the Coble lattice

::: {.definition #def:gamma-co-groups title="Arithmetic and universal monodromy groups" defines="$\delta$; gamma-en|$\Gamma_\En$; gamma-k-en|$\Gamma^K_\En$; gent|$\gent$; gamma-co|$\Gamma_\Co$; fco|$\fco$; gamma-un-co|$\Gamma^{\mathrm{un}}_\Co$; f-un-co|$F^{\mathrm{un}}_\Co$; widetilde-orth-plus-t-co|$\widetilde\Orth^+(T_\Co)$; r-gamma|$R_\Gamma$; gamma-co-2|$\Gamma_{\Co,2}$; f-co-2|$F_{\Co,2}$"}

Use $T_\Co=\generators{h}\perp E_{10}(2)$ and $T_\En=U\perp E_{10}(2)$ from @lem:primitive_embedding_eta. Put $\delta=\tilde e-\tilde f$, so $\delta^{\perp T_\En}=\eta(T_\Co)$ and
$T_\En=(T_\Co\perp\ZZ\delta)_H$ with
$H=\generators{(h/2,\delta/2)}$.
For either @{term:def:lattice/lattice} $T$, let $\Omega_T$ be the full type-IV @{term:def:hsd-period-domain/domain} and $D_T^+=\bD(T)$ the chosen component. The @{term:def:group/group} $\Orth^+(T)$ is its @{term:def:group-orbit/stabilizer} in $\Orth(T)$; $\widetilde\Orth(T)=\ker(\Orth(T)\to\Orth(q_T))$, and
$\widetilde\Orth^+(T)=\widetilde\Orth(T)\cap\Orth^+(T)$.

The Enriques @{term:def:arithmetic-group/arithmetic-groups} used here are
$$
\Gamma_\En=\widetilde\Orth^+(T_\En),\qquad
\Gamma^K_\En=\Orth(T_\En),\qquad
\gent=\rho_{T_\En}^{-1}\qty{\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})},
$$
where the two factors preserve the displayed discriminant summands of $T_\En$. The first notation is the book's stable-group convention. The second is the @{term:def:group/group} denoted @{term:def:gamma-co-groups/gamma-en} in [@AEGS25, Definition 2.6]; the third is that [source]{.other-sense}'s degree-two @{term:def:group/group}, with its description in [@Ste91, Proposition 2.7]. On a single @{term:def:hsd-period-domain/period} component their acting @{term:def:group/groups} are $\Gamma_\En$, $\Orth^+(T_\En)$ and $\gent^+=\gent\cap\Orth^+(T_\En)$, respectively.

1. Let $p:\mathcal X\to\mathcal K^{\mathrm{an}}$ be the universal K3 family of @def:coble-moduli-functor, with its universal deck @{term:def:endomorphism-monoid/involution} $\iota$. Set
   $$
   \bT=\ker\qty{\iota^*+\id:R^2p_*\underline{\ZZ}\to R^2p_*\underline{\ZZ}}.
   $$
   Choose a [base]{.other-sense} object and an isometry of its @{term:def:stalk/stalk} with $T_\Co$ carrying its @{term:def:period-map/period} into $D_{T_\Co}^+$. The universal geometric @{term:def:group/group} is
   $$
   \Gamma_\Co=\operatorname{im}\qty{\pi_1(\mathcal K^{\mathrm{an}})
   \longrightarrow\Orth(T_\Co)}.
   $$
   A change of @{term:def:base-scheme/base} marking conjugates this subgroup. For a specified family $B\to\mathcal K^{\mathrm{an}}$, $\Gamma_\Co(B)$ is the @{term:def:codomain-of-a-map/image} of $\pi_1(B)$ under the induced @{term:def:permutation-representation/representation}. The symbols $B,\bar B$ in the plane-model computations refer to the presentations of @def:coble-family-unpolarized. Put $F_\Co=\fco=D_{T_\Co}^+/\Gamma_\Co$.
2. Put $\Gamma_\Co^{\mathrm{un}}=\Orth(T_\Co)$ and
   $$
   F_\Co^{\mathrm{un}}=\Omega_{T_\Co}/\Orth(T_\Co).
   $$

3. The @{term:conv:stable-subgroup/stable} positive Coble @{term:def:group/group} is
   $$
   \widetilde\Orth^+(T_\Co)=\Orth^+(T_\Co)\cap\ker\bar\rho,
   \qquad \bar\rho:\Orth(T_\Co)\to\Orth(q_{T_\Co}).
   $$
4. For a subgroup $\Gamma\leq\Orth(T_\En)$, restriction to $\delta^\perp$ defines the @{term:def:codomain-of-a-map/image}
   $$
   R_\Gamma=\operatorname{im}\qty{
   \operatorname{Stab}_\Gamma(\delta)
   \xrightarrow{\ \mathrm{res}_{\delta^\perp}\ }\Orth(T_\Co)}.
   $$

5. On the classical degree-two cover stack
   $\mathcal K_2^{\mathrm{an},\mathrm{cl}}=\mcM_{\Co,2}$
   of @def:coble-family-degree-two, pull back $\bT$ and define
   $$
   \Gamma_{\Co,2}=\operatorname{im}\qty{
   \pi_1(\mathcal K_2^{\mathrm{an},\mathrm{cl}})
   \longrightarrow\Orth(T_\Co)},\qquad
   F_{\Co,2}=D_{T_\Co}^+/\Gamma_{\Co,2}.
   $$

For any of these @{term:def:group/groups} acting on the chosen component, its @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} is
$\operatorname P\Gamma=\operatorname{im}(\Gamma\to\operatorname{PO}(T))$.
The @{term:def:codomain-of-a-map/image}, rather than the integral @{term:def:group/group}, acts effectively on @{term:def:hsd-period-domain/period} lines.
:::

::: {.definition #def:coble-marking-change-group title="Changes of a K3 involution marking" defines="Coble marking-change group; gamma-rho|$\Gamma_\rho$; gamma-rho-plus|$\Gamma_\rho^+$"}

Fix the @{term:def:saturation/primitive} eigensublattices $M=S_\Co$ and $T=T_\Co$ in the unimodular K3 @{term:def:lattice/lattice} $\Lambda$, and the @{term:def:endomorphism-monoid/involution} $\rho$ restricting to $\id_M$ and $-\id_T$. The @term:def:coble-marking-change-group is
$$
\Gamma_\rho=\operatorname{Cent}_{\Orth(\Lambda)}(\rho),\qquad
\Gamma_\rho^+=\{g\in\Gamma_\rho:g|_T(D_T^+)=D_T^+\}.
$$
For fixed ramification and quasi-polarization labels $\alpha,h_M\in M$ of @thm:gamma-co-is-the-stack-monodromy, the corresponding marking-change @{term:def:group/group} is
$\operatorname{Stab}_{\Gamma_\rho^+}(\alpha,h_M)$.
Fixing an invariant marking instead means requiring $g|_M=\id_M$. These are @{term:def:group/groups} of changes of markings on the fine marked family of @thm:coble-atlas; their restriction @{term:def:codomain-of-a-map/images} on $T$ and their actual monodromy @{term:def:codomain-of-a-map/images} are compared in @thm:gamma-co-is-the-stack-monodromy and @cor:coble-invariant-marking-monodromy.
:::

::: {.remark #rmk:gamma-co-groups-comparisons title="Arithmetic restrictions and universal VHS groups"}

The Enriques root embedding induces the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:not:hyperbolic-polytope-setting/mirror} restriction of @prop:coble-enriques-maps-and-the-vhs. It does not restrict the universal smooth Enriques family to a boundary of smooth Coble covers. The universal integral anti-invariant VHS is defined on the cover stack $\mathcal K^{\mathrm{an}}$, and its unmarked @{term:def:codomain-of-a-map/image} is $\Orth^+(T_\Co)$; the relative-Picard degree-two cover stack has @{term:def:codomain-of-a-map/image} $R_{\gent}\cap\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). Only the [projective]{.other-sense} @{term:def:period-map/period} data descend to the bare surface stacks, since the deck @{term:def:endomorphism-monoid/involution} acts as $-\id$ on this integral local system (@prop:coble-cover-vhs-rigidification). The @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} is the @{term:def:codomain-of-a-map/image} with an invariant-lattice marking in the stated component of @cor:coble-invariant-marking-monodromy. The [projective]{.other-sense} @{term:def:codomain-of-a-map/images} of the chosen plane-model families and their independent integral sign question are @thm:gamma-co-is-stable.

Full and component-preserving @{term:def:arithmetic-group/arithmetic-groups} are related by their [domain]{.other-sense} actions:
$$
\Omega_{T_\Co}/\Orth(T_\Co)\cong
D_{T_\Co}^+/\Orth^+(T_\Co)
$$
(@lem:period-quotient-full-domain). The @{term:def:group/group} $\Orth^+(T_\Co)$ is the index-two subgroup preserving the chosen component. A tilde imposes the condition of trivial discriminant action. The unmarked polarized denominators of [@GH15, §3, (5) and Theorem 3.2] are @{term:def:codomain-of-a-map/inverse-images} of the allowed action on the @{term:def:numerical-polarization/polarization} @{term:def:lattice/lattice} under discriminant gluing, followed by intersection with the positive @{term:def:group/group}. The stack presentations are given in @thm:coble-chamber-stack-presentations.
:::

::: {.remark #rmk:gamma-co-stable title="Universal and invariant-marked monodromy"}
The universal anti-invariant local system on the cover stack has monodromy $\Gamma_\Co=\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). The positive @{term:def:group/group} maps onto the @{term:def:metric-dual/discriminant-group} (@thm:two-elementary-surjectivity and @prop:gamma-co-reflective-set(2)), so its @{term:conv:stable-subgroup} has @{term:def:index} $46\,998\,591\,897\,600$ (@prop:coble-discriminant-group). The equality $\Gamma_\Co(B)=\widetilde\Orth^+(T_\Co)$ for the specified labelled plane-model family remains open (@qst:gamma-co-sign-is-realised).
:::

::: {.remark #rmk:gamma-co-nodal-pair-proposal title="Nodal-pair reflections and local meridians"}

If a two-node degeneration has commuting Picard--Lefschetz @{term:def:reflection-in-a-vector/reflections} $w_\delta,w_{\delta'}$ whose product restricts to $s_e$ for $e=\delta-\delta'$ of square $-4$, then its transport on $T_\Co$ is an integral component-preserving @{term:def:reflection-in-a-vector/reflection} with nontrivial discriminant action (@prop:gamma-co-reflective-set(3); `computations/reports/smwo_direct-period.md`, Theorem E). It therefore cannot be monodromy of the labelled plane family, whose @{term:def:codomain-of-a-map/image} acts trivially on the discriminant (@thm:gamma-co-is-stable).

The identification of this @{term:def:lattice/lattice} isometry with a local meridian requires a family of Coble covers, the two smoothing parameters, and a [comparison]{.other-sense} of its integral transport with the product of @{term:def:reflection-in-a-vector/reflections}. A singular one-node quotient and its resolved smooth @{term:def:coble-surface} are related by @thm:coble-equivariant-one-node-boundary; the classical ten-node coarse @{term:def:period-map/period} assignment of [@DK13, Proposition 3.2] alone supplies neither the family nor its local transport. Once a @{term:def:cells/morphism} from the family to the cover stack is given, its monodromy is contained in the universal monodromy by functoriality.

In the classical model the algebraic classes $e_0,\dots,e_{10}$ span the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M_X$, and their @{term:def:reflection-in-a-vector/reflections} restrict to the identity on $T_\Co=M_X^\perp$ (@prop:coble-transcendental). @{term:def:coble-marked-root/vanishing-classes} in a degeneration preserving these labels are perpendicular to $M_X$ and lie in $T_\Co$; they are not the persistent classes $e_i$.

Every integral negative-norm @{term:def:reflection-in-a-vector/reflection} of $T_\Co$ belongs to the universal @{term:def:group/group} $\Orth^+(T_\Co)$ and is realized by a stack @{term:not:paths-of-a-groupoid-quotient/loop} (@thm:gamma-co-is-the-stack-monodromy). Whether a specified such @{term:not:paths-of-a-groupoid-quotient/loop} is the local meridian of a specified degeneration, with its integral central sign, is the separate [comparison]{.other-sense} in @lem:d2-vanishing-reflections and @qst:gamma-co-sign-is-realised. For a specified ordinary-double-point smoothing, the transport is given by [@Voi07, Theorem 3.16].
:::
