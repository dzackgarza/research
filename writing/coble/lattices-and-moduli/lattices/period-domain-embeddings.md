# Coble families, period domains and arithmetic groups {#sec-lattices}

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

The geometric @{term:def:lattice/lattice} $S_\Co$ and its complement $T_\Co$ occur on the explicit double plane of @prop:explicit-sextic-nodes-and-k3-cover, with a @{term:def:based-module} of $S_\Co$ supplied by the eleven geometric @{term:def:pullback-square/pullbacks}.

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

::: {.proof proves="lem:primitive_embedding_eta"}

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
:::

::: {.proof proves="lem:sequence_of_embeddings"}

The displayed map is isometric on each summand: on $\generators{2}$ as in @lem:primitive_embedding_eta, on $U(2)$ as the identity, and on $E_8(2)$ because $(y,y)^2 = 2y^2$ in $E_8\oplus E_8$.
Its @{term:def:kernel-cokernel/cokernel} is $U/\bZ(\tilde e+\tilde f)\oplus(E_8\oplus E_8)/\theset{(y,y)}$.
The first summand is $\bZ$ by @lem:primitive_embedding_eta, and $(a,b)\mapsto a-b$ identifies the second with $E_8$.
The @{term:def:kernel-cokernel/cokernel} is @{term:def:torsion-free-module/torsion-free}, so the map is @{term:def:saturation/primitive} by @prop:primitive-characterization.

For uniqueness, by [@AEGS25 Lem. 2.4, printed p. 586] it suffices to show uniqueness of $\sen \injects S_{\Co}$, i.e.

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
Similarly, by [@Nik80, Cor. 1.5.2, printed p. 111, and Thm. 3.6.3, printed p. 144], the homomorphism $\Orth(\lkt)\to \Orth(T_\Co)$ is surjective.
:::

In the standard @{term:def:based-module} of the marking of @thm:theta-co-coordinates, the three inclusions have the matrices of @thm:chain-matrices(2). The isometry in part (3) of that theorem relates the two sign conventions on the second $E_8$ summand.

::: {.lemma #lem:locally_closed_embedding_BB title="Extension of an equivariant period-domain map"}

Let an isometric @{term:def:lattice/lattice} inclusion induce a @{term:def:calculus-holomorphic-map/holomorphic-map} of connected type IV @{term:def:hsd-period-domain/domains}. If the map is equivariant for the chosen @{term:def:arithmetic-group/arithmetic-groups}, the induced map of quotients extends uniquely to a @{term:def:cells/morphism} of their Baily--Borel compactifications.
:::

::: {.proof proves="lem:locally_closed_embedding_BB"}

The map on quotients has a holomorphic lift, namely the given inclusion of [domains]{.other-sense}. Apply [@KK72, §5, Thm. 2] on the identity components of the transformation @{term:def:group/groups}. For a finite extension of the @{term:def:arithmetic-group/arithmetic-groups} preserving the chosen [domains]{.other-sense}, pass first to compatible normal subgroups in the identity components. Uniqueness on the dense interior makes the extension equivariant under the finite quotient, so it descends. The compactifications are @{term:def:projective-variety/projective}, hence the holomorphic extension is algebraic.
:::

## Smooth surfaces and their K3 covers

::: {.definition #def:coble-surface-family title="Families of smooth Coble surfaces with one boundary curve" defines="smooth one-boundary Coble family; c|$\mathcal C$"}

On locally Noetherian @{term:def:calculus-integrable/complex-schemes}, let $\mathcal C(B)$ be the groupoid of smooth proper @{term:def:finite-presentation-of-morphism/finitely-presented} families of algebraic spaces $f:S\to B$ with @{term:def:projective-variety/projective} rational @{term:def:base-scheme/geometric-fibres} $S_b$ satisfying
$\abs{-K_{S_b}}=\emptyset$ and $\abs{-2K_{S_b}}=\{C_b\}$ for a smooth connected curve $C_b$, subject to the following relative conditions:
$$
A_f=f_*\omega_{S/B}^{-2}
$$
is [invertible]{.other-sense}, its formation @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, and the @{term:def:relative-evaluation}
$$
f^*A_f\longrightarrow\omega_{S/B}^{-2}
$$
has a zero divisor smooth with geometrically connected @{term:def:base-scheme/fibres} over $B$. An object is called a @term:def:coble-surface-family. Its arrows are @{term:def:isomorphism-of-objects/isomorphisms} of families; @{term:def:pullback-square} is Cartesian @{term:def:base-scheme/base-change}. No cover, equation of the branch divisor, trivialization of $A_f$, or plane model is part of the object.

The complex analytic functor $\mathcal C^{\mathrm{an}}$ is defined by the same conditions for proper smooth maps of complex spaces and holomorphic line bundles. The general Coble-surface condition of [@DZ99, Introduction] does not require a unique smooth connected anti-bicanonical curve; the one-boundary condition here specifies the locus used for the @{term:def:lattice/lattice} of type $(11,11,1)$.
:::

::: {.definition #def:coble-branch-pair title="Families of smooth Coble branch pairs" defines="Coble branch pair; plural|Coble branch pairs; c-br|$\mathcal C^{\mathrm{br}}$"}

Over the same @{term:def:base-scheme/bases}, $\mathcal C^{\mathrm{br}}(B)$ is the groupoid of pairs $(f:S\to B,C)$ in which $f$ is smooth, proper and @{term:def:finite-presentation-of-morphism/finitely-presented} with @{term:def:projective-variety/projective} rational @{term:def:base-scheme/geometric-fibres}, and $C\subset S$ is a relative effective Cartier divisor smooth with geometrically connected @{term:def:base-scheme/fibres} over $B$, such that
$$
\abs{-K_{S_b}}=\emptyset,\qquad \abs{-2K_{S_b}}=\{C_b\}
$$
for every geometric point $b$. An arrow is an @{term:def:isomorphism-of-objects/isomorphism} of families carrying one divisor to the other; @{term:def:pullback-square} is Cartesian @{term:def:base-scheme/base-change}. These objects are @term:def:coble-branch-pair/plural. The analytic version uses complex spaces.
:::

::: {.definition #def:coble-moduli-functor title="The stack of K3 covers of smooth Coble surfaces" defines="Coble cover stack; k|$\mathcal K$"}

For a @{term:def:base-scheme/base} $B$ as in @def:coble-surface-family, the @term:def:coble-moduli-functor $\mathcal K(B)$ has objects
$$
(S\xrightarrow f B,\ X\xrightarrow\pi S,\ \iota),
$$
where $f\in\mathcal C(B)$, $\pi$ is a @{term:def:finite-locally-free-module/finite-locally-free} double cover branched along the divisor of @prop:coble-relative-branch-equivalence, and $\iota$ is its deck @{term:def:endomorphism-monoid/involution}. Equivalently the cover is specified by an @{term:def:finite-locally-free-module/invertible-sheaf} $L$ on $S$, an @{term:def:isomorphism-of-objects/isomorphism}
$L^{\otimes2}\cong\OO_S(C)$, and the algebra
$\pi_*\OO_X=\OO_S\oplus L^{-1}$ whose multiplication is the [canonical]{.other-sense} section of $\OO_S(C)$; $\iota$ acts by $1$ and $-1$ on the two summands. Arrows are pairs of @{term:def:isomorphism-of-objects/isomorphisms} of $S$ and $X$ over $B$ commuting with $\pi$ and $\iota$; @{term:def:pullback-square} is Cartesian @{term:def:base-scheme/base-change}.

Write $q:\mathcal K\to\mathcal C$ for forgetting the cover. The analytic version is $\mathcal K^{\mathrm{an}}$. In the complex-analytic cover calculations the notation $\mcM_\Co$ denotes $\mathcal K^{\mathrm{an}}$; it never denotes the surface stack $\mathcal C^{\mathrm{an}}$.
:::

## The classical locus and its presentations

::: {.notation #not:coble-classical-moduli-space title="The intrinsic classical Coble period space" defines="$M_\Co$; mcm-co|$\mcm_\Co$; d-cl-un|$D_{\mathrm{cl}}^{\mathrm{un}}$"}

Let $D_{\mathrm{cl}}^{\mathrm{un}}\subset D_{T_\Co}^+$ be the @{term:def:period-map/periods} of K3 covers whose quotient surface admits a plane model with ten distinct @{term:def:nodal-curve/ordinary-nodes}. Use @{term:not:coble-classical-moduli-space} and @{term:not:coble-classical-moduli-space/mcm-co} for the same classical quotient
$$
M_\Co=\mcm_\Co=D_{\mathrm{cl}}^{\mathrm{un}}/\Orth^+(T_\Co).
$$
This is the classical Coble moduli variety of [@DK13, Proposition 3.2, printed p. 513]. A plane presentation and a labelling of its exceptional curves are not retained.
:::

::: {.notation #not:d2-plane-sextic-base title="The plane-sextic base and its quotients" defines="$V$; b|$B$; bar-b|$\bar B$; unlabelled base; u|$U$; b-pts|$B_{\mathrm{pts}}$; unlabelled bases"}

Let $\abs{\OO_{\PP^2}(6)}$ be the @{term:def:linear-system-divisors/linear-system} of plane sextics and define its labelled incidence locus @{term:not:d2-plane-sextic-base} by
$$
V\definedas\theset{(Z;p_1,\dots,p_{10})\in\abs{\OO_{\PP^2}(6)}\times(\PP^2)^{10}\ \st\ p_1,\dots,p_{10}\ \text{are distinct},\ Z\ \text{is irreducible},\ \operatorname{Sing}Z=\{p_1,\dots,p_{10}\}\ \text{and each } p_i\ \text{is an ordinary double point}} .
$$
First impose the vanishing of the first jets of $Z$ at all ten labelled points. On this incidence space, distinctness, irreducibility and nonsingularity of the ten Hessians are open conditions. Near each marked point, the two first derivatives cut out its section by the implicit function theorem. The marked sections are therefore open as well as @{term:def:closed-subset/closed} in the relative singular locus. Its complement to these sections is proper over the incidence space, so excluding its @{term:def:codomain-of-a-map/image} leaves a @{term:def:locally-closed-subset/locally-closed} @{term:def:closed-analytic-subset/analytic-subset} $V$.
The effective @{term:def:group/group} is $\PGL_3=\SL_3/\mu_3$: the scalars $\mu_3$ are the @{term:def:kernel-cokernel} of $\SL_3\to\PGL_3$ and act trivially on both factors, so $\SL_3$ acts through $\PGL_3$ and $V/\SL_3=V/\PGL_3$; freeness is a statement about $\PGL_3$. The action of $\PGL_3$ on $V$ is @{term:def:free-group-action/free}, and the $\SL_3$-stabilizer of every point of $V$ is $\mu_3$: the fixed points of a non-identity projectivity lie in the union of a line and a point, a line carries at most three nodes of $Z$, and no non-identity projectivity fixes all ten nodes (proved below). Permuting the labels on the second factor extends this to an action of $\PGL_3\times S_{10}$.
Write
$$B\definedas V/\PGL_3,\qquad \bar B\definedas[V/(\PGL_3\times S_{10})]=[B/S_{10}]$$
so that $B$ is a complex analytic space and $V\to B$ is a principal $\PGL_3$-bundle (proved below), while $\bar B$ is the quotient stack of $B$ by the finite @{term:def:group/group} $S_{10}$, whose coarse space is $V/(\SL_3\times S_{10})$; $B\to\bar B$ is the quotient by $S_{10}$. The quotient $[V/(\SL_3\times S_{10})]$ is instead a $\mu_3$-gerbe over the effective quotient $\bar B$, not isomorphic to it: the @{term:def:kernel-cokernel} $\mu_3$ acts trivially on $V$. Likewise $[V/\SL_3]\to B$ is a $\mu_3$-gerbe. The family constructed below descends through the effective @{term:def:projective-action/projective} @{term:def:group/group}, and the pulled-back family on the non-effective presentation has trivial $\mu_3$-action on its cohomology. The two conventions for the presentation therefore yield the same monodromy @{term:def:codomain-of-a-map/image} when using that family.
Let $U\subset(\PP^2)^{10}$ be the locus of ordered node configurations, with the following @{term:def:locally-closed-subset/locally-closed} structure. On the locus where the ten first jets impose $27$ independent conditions, require the unique sextic up to scalar to be @{term:def:irreducible-closed-subset/irreducible} and to have exactly the ten prescribed @{term:def:ordinary-double-point/ordinary-double-points}. Put
$B_{\mathrm{pts}}=U/\PGL_3$.
:::

::: {.definition #def:coble-family-unpolarized title="D2a: plane-presentation families and their monodromy" defines="plane-presentation families; classical surface locus; plane-presentation-family|plane-presentation family"}

The @{term:def:coble-family-unpolarized/classical-surface-locus} consists of the blow-ups of @{term:def:irreducible-closed-subset/irreducible} plane sextics with ten distinct @{term:def:nodal-curve/ordinary-nodes}. This definition specifies the @{term:def:coble-family-unpolarized} used in D2a; the universal cover stack is $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor.

The objects in the presentation families. Over a complex space $Y$, the data are a smooth @{term:def:projective-morphism-of-schemes/projective} family $\mcs\to Y$ whose @{term:def:base-scheme/fibres} admit such a plane presentation, together with its relative double cover $\pi:\mcx\to\mcs$ and deck @{term:def:endomorphism-monoid/involution} $\iota$. This is an object of $\mathcal K^{\mathrm{an}}(Y)$; a @{term:def:cells/morphism} is a pair of family @{term:def:isomorphism-of-objects/isomorphisms} commuting with $\pi$ and $\iota$. A chosen plane presentation, including labelled nodes when required, is extra data on the @{term:def:base-scheme/bases} below. The cover line satisfies $L^2\cong\OO_{\mcs}(\mcC)$ and need only be locally isomorphic to $\omega_{\mcs/Y}^{-1}$ after a @{term:def:base-scheme/base} [twist]{.other-sense} (@lem:coble-moduli-functor-stack). The families over $B$ and $\bar B$ are the particular global choices constructed in @lem:d2-unpolarised-family.
A @{term:def:coble-surface} is rational, so $h^{2,0}=0$ on every @{term:def:base-scheme/fibre} and the degree-$2$ Hodge structure of $\mcs$ is of type $(1,1)$ throughout; the variation of Hodge structure on which the monodromy acts is that of the K3 covers, which is the local system of the next item.

The spaces and their maps. The construction gives the same cover family over the labelled space $B\cong B_{\mathrm{pts}}$ and the unlabelled stack $\bar B$. Their maps to $M_\Co$ forget the plane presentation. The universal cover family on $\mathcal K^{\mathrm{an}}$ does not descend to $M_\Co$, because its deck inertia acts nontrivially on the cover and its integral cohomology, acting as $-1$ on the anti-invariant summand.

1. The intrinsic classical @{term:def:hsd-period-domain/period} space. $M_\Co$ is the variety of @not:coble-classical-moduli-space and [@DK13, Proposition 3.2, printed p. 513]. It has no retained marking, plane model or cover. A monodromy calculation on a presentation family is a calculation on its specified @{term:def:base-scheme/base} and classifying map.
2. The @{term:not:d2-plane-sextic-base/unlabelled-base}. the quotient stack $\bar B=[B/S_{10}]=[V/(\PGL_3\times S_{10})]$ of @not:d2-plane-sextic-base, whose coarse space is the space $V/(\SL_3\times S_{10})$ and whose points are @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextics without names for the nodes, with @{term:def:transport-and-monodromy/monodromy-group} $\Gamma_\Co(\bar B)\supseteq\Gamma_\Co(B)$ (@lem:d2-local-system(4)).
3. The @{term:def:base-scheme/base} $B=V/\PGL_3$. the space $B=V/\PGL_3$ of @not:d2-plane-sextic-base, whose points are sextics with the ten nodes named, up to projectivity. This is the @{term:def:base-scheme/base} whose @{term:def:transport-and-monodromy/monodromy-group} is $\Gamma_\Co(B)=\rho(\pi_1(B,s))$.



The @{term:def:local-system-of-lattices} is the @{term:def:orthogonal-complement/orthogonal-complement} of the invariant local system $\bM=(R^2f_*\underline{\ZZ}_{\mcx})^{\iota^*}$ in the integral K3 cohomology local system (equivalently the anti-invariant local system); on a plane presentation $\bM$ is the span of the eleven classes of @lem:d2-local-system. No plane frame is required globally on the universal stack. Its @{term:def:base-scheme/fibre} is $T_\Co$, its @{term:def:rank-of-free-module/rank} is $11$, and its @{term:def:stalk/stalks} have @{term:def:signature} $(2,9)$.
:::

## Degree-two classes and labelled covers

::: {.definition #def:coble-family-degree-two title="Degree-two quasi-polarized surface and cover families" defines="degree-$2$ quasi-polarized Coble surface; c-2|$\mathcal C_2$; k-2|$\mathcal K_2$; delta-2|$\Delta_2$"}

For $f:S\to B$ in $\mathcal C(B)$, a relative degree-two class is a section
$$
h\in\operatorname{Pic}_{S/B}(B)
$$
of the relative Picard fppf sheaf [@stacks-0D24] such that every geometric-fibre class is as in @def:coble-polarization-classes, so
$$
h_b\text{ is nef},\qquad h_b^2=2,\qquad h_b\cdot K_{S_b}=0.
$$
The groupoid $\mathcal C_2(B)$ has objects $(f,h)$ and arrows @{term:def:isomorphism-of-objects/isomorphisms} of surface families pulling back the @{term:def:codomain-of-a-map/target} relative Picard section to the @{term:def:codomain-of-a-map/source} section. Its cover version $\mathcal K_2(B)$ has objects $(f,\pi,\iota,h)$ with $(f,\pi,\iota)\in\mathcal K(B)$ and the same condition on $h$; arrows also commute with $\pi,\iota$. @{term:def:pullback-square/initial-pullback} in both groupoids is Cartesian @{term:def:base-scheme/base-change} with @{term:def:pullback-square} of the relative Picard section. In the analytic versions use the holomorphic relative Picard sheaf.

The superscript $\mathrm{cl}$ restricts either groupoid to @{term:def:base-scheme/fibres} admitting a plane presentation by ten distinct nodes, without choosing such a presentation. The existing D2b stack is
$\mcM_{\Co,2}=\mathcal K_2^{\mathrm{an},\mathrm{cl}}$.
Its forgetful @{term:def:cells/morphism} is
$$
q_2:\mathcal K_2^{\mathrm{an},\mathrm{cl}}
\longrightarrow\mathcal C_2^{\mathrm{an},\mathrm{cl}},
\qquad (f,\pi,\iota,h)\longmapsto(f,h).
$$
The K3 relative Picard class used in the @{term:def:period-map/period} calculation is $\tilde h=\pi^*h$. Write @{term:def:coble-family-degree-two/delta-2} for the @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner divisor $\mch_{-2}/\gent\subseteq\fentwo$, including all its @{term:def:hsd-period-domain/period} points.
:::

::: {.definition #def:resolved-coble-cover-tuple title="Coble K3 covers with a second involution and a contraction" defines="$\mathfrak R_2$"}
Consider the groupoid over $B$ whose objects consist of an object $(q:X\to S,h_S)$ of $\mathcal K_2(B)$, a second @{term:def:endomorphism-monoid/involution} $j\in\operatorname{Aut}_B(X)$, and a @{term:def:projective-variety/projective} contraction $c:X\to X^\sharp$ over $B$ with the following properties. Write $\iota=\iota_{\Co}$ for the cover @{term:def:endomorphism-monoid/involution}, $E$ for its ramification divisor and $h=q^*h_S$.

1. $X\to B$ is a smooth proper K3 family. The @{term:def:endomorphism-monoid/involutions} $j$ and $\iota$ commute, $j^*$ is $-1$ on each @{term:def:base-scheme/fibre}'s holomorphic two-form, and $j^*h=h$. The divisorial fixed locus $R_X$ of $j$ is a relative effective Cartier divisor @{term:def:flat-morphism/flat} over $B$.
2. $X^\sharp\to B$ is @{term:def:flat-morphism/flat} and @{term:def:projective-variety/projective}. On every @{term:def:base-scheme/geometric-fibre}, $c$ is the contraction of $E$ to one $A_1$ point and is an @{term:def:isomorphism-of-objects/isomorphism} elsewhere.
3. The @{term:def:cells/morphism} $c$ is equivariant for both @{term:def:endomorphism-monoid/involutions}, and $h$ is the @{term:def:pullback-of-divisor/pullback} of a @{term:def:ample-line-bundle/relatively-ample} class in $\operatorname{Pic}_{X^\sharp/B}(B)$.
4. The induced @{term:def:endomorphism-monoid/involution} on $S=X/\langle\iota\rangle$ @{term:def:group-orbit/preserves} $h_S$ and its branch divisor.

Arrows are Cartesian @{term:def:isomorphism-of-objects/isomorphisms} of the families commuting with $q$, $c$, $\iota$ and $j$ and carrying $h_S$ and the indicated divisors to their counterparts. @{term:def:pullback-of-divisor/initial-pullback} gives the functor on @{term:def:base-scheme/bases}. A relative Picard class is the chosen @{term:def:numerical-polarization/polarization} datum; a representing line bundle is additional data. Let @{term:def:resolved-coble-cover-tuple} denote the fppf stackification of this groupoid.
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
where the two factors preserve the displayed discriminant summands of $T_\En$. The first notation is the book's stable-group convention. The second is the @{term:def:group/group} denoted @{term:def:gamma-co-groups/gamma-en} in [@AEGS25, Definition 2.6, printed p. 587]; the third is that [source]{.other-sense}'s degree-two @{term:def:group/group}, with its description in [@Ste91, Proposition 2.7, printed p. 6]. On a single @{term:def:hsd-period-domain/period} component their acting @{term:def:group/groups} are $\Gamma_\En$, $\Orth^+(T_\En)$ and $\gent^+=\gent\cap\Orth^+(T_\En)$, respectively.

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

::: {.proposition #prop:sterk-group-identification title="The discriminant image of $\gent$"}

Let $\rho\colon\Orth(\ten)\to\Orth(A_{\ten}, q_{\ten})$ be the @{term:def:discriminant-rep/discriminant-representation} and $K = \ker\rho$.
Identify $\ten = U\oplus U(2)\oplus E_8(2)$ with the @{term:def:lattice/lattice} $L_- = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)$ of [@Ste91, 1.3] summand by summand, and let $e', f'$ be the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} of $U(2)$, with $(e', f') = 2$.

1. $\gent$ is the @{term:def:group/group} $\Gamma$ of [@Ste91, §2, Prop. 2.7, printed p. 6], and $\gent = \theset{g\in\Orth(\ten) \st \rho(g)\text{ preserves the summands } A_{U(2)} \text{ and } A_{E_8(2)} \text{ of } A_{\ten}}$.
2. $\rho(\gent) = M\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$, and $\gent = \rho^{-1}(M)$; in particular $K\subseteq\gent$.
3. $\gent$ is a proper subgroup of $\Stab_{\Orth(\ten)}\qty{[(e'+f')/2]}$.
:::

::: {.proof proves="prop:sterk-group-identification"}

(1) The @{term:def:group/group} $\Gamma$ of [@Ste91, Prop. 2.7, printed p. 6] is the @{term:def:codomain-of-a-map/image} in $\Orth(L_-)$ of the isometries of the K3 @{term:def:lattice/lattice} that commute with the @{term:def:enriques-surface/enriques-involution} and fix the @{term:def:polarization-vector}, and $\gent$ is the @{term:def:codomain-of-a-map/image} in $\Orth(\ten)$ of the same @{term:def:group/group} (see [@AEGS25 Def. 2.6, printed p. 587]).
The description by the two summands is [@Ste91, Prop. 2.7, printed p. 6].

(2) Because $U$ is unimodular, $A_{\ten} = A_{U(2)}\perp A_{E_8(2)}$, and an isometry of $q_{\ten}$ @{term:def:group-orbit/preserves} both summands exactly when it is a pair of isometries of the summands.
So (1) says $\gent = \rho^{-1}(M)$.
The @{term:def:lattice/lattice} $\ten$ is @{term:def:even-bilinear-form/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\rho$ is surjective (@thm:two-elementary-surjectivity), and $\rho(\gent) = M$.

(3) The three nonzero classes of $A_{U(2)}$ are $[e'/2]$, $[f'/2]$ and $[(e'+f')/2]$, with $q$-values $0$, $0$ and $(e'+f')^2/4 = 1$.
So every element of $\Orth(q_{U(2)})$ fixes $[(e'+f')/2]$, and $\gent$ stabilizes it by (2).
Since $f'\in\ten$, the classes $[(e'+f')/2]$ and $[(e'-f')/2]$ are equal.
The isometry $\psi\in\Orth(L_-)$ of [@Ste91, Rem. 2.8, printed p. 7] stabilizes $\tfrac12(e'-f')+L_-$ and is not in $\Gamma$.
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

The identification of this @{term:def:lattice/lattice} isometry with a local meridian requires a family of Coble covers, the two smoothing parameters, and a [comparison]{.other-sense} of its integral transport with the product of @{term:def:reflection-in-a-vector/reflections}. A singular one-node quotient and its resolved smooth @{term:def:coble-surface} are related by @thm:coble-equivariant-one-node-boundary; the classical ten-node coarse @{term:def:period-map/period} assignment of [@DK13, Proposition 3.2, printed p. 513] alone supplies neither the family nor its local transport. Once a @{term:def:cells/morphism} from the family to the cover stack is given, its monodromy is contained in the universal monodromy by functoriality.

In the classical model the algebraic classes $e_0,\dots,e_{10}$ span the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M_X$, and their @{term:def:reflection-in-a-vector/reflections} restrict to the identity on $T_\Co=M_X^\perp$ (@prop:coble-transcendental). @{term:def:coble-marked-root/vanishing-classes} in a degeneration preserving these labels are perpendicular to $M_X$ and lie in $T_\Co$; they are not the persistent classes $e_i$.

Every integral negative-norm @{term:def:reflection-in-a-vector/reflection} of $T_\Co$ belongs to the universal @{term:def:group/group} $\Orth^+(T_\Co)$ and is realized by a stack @{term:not:paths-of-a-groupoid-quotient/loop} (@thm:gamma-co-is-the-stack-monodromy). Whether a specified such @{term:not:paths-of-a-groupoid-quotient/loop} is the local meridian of a specified degeneration, with its integral central sign, is the separate [comparison]{.other-sense} in @lem:d2-vanishing-reflections and @qst:gamma-co-sign-is-realised. For a specified ordinary-double-point smoothing, the transport is given by [@Voi07, Theorem 3.16].
:::
