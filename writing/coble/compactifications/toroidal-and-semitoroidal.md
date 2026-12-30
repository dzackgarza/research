# Toroidal and semitoroidal compactifications {#sec-toroidal-and-semitoroidal}

## Toroidal compactifications

::: {.definition #def:toroidal-compactification defines="toroidal compactification; torcpt-fg|$\torcpt{\FG}$; toroidal-compactifications|toroidal compactifications" title="Toroidal compactifications"}

A @{term:def:toroidal-compactification} $\torcpt{\FG}$ @{term:def:refinement-coarsening-of-fan/refines} the singular cusps of the Baily--Borel compactification by choosing an admissible rational polyhedral fan $\torfan_I$ for each cusp $I$.

Locally, the boundary is modeled on toric varieties $X_{\torfan_I}$.
:::

For the degree-two K3 @{term:def:hsd-period-domain/period} space $F_2$ of dimension $19$, the Baily–Borel boundary has one $0$-cusp and four $1$-cusp curves, all incident to that point. The four curves have root-lattice labels $A_{17}$, $D_{10}\oplus E_7$, $E_8^2\oplus A_1$, and $D_{16}\oplus A_1$. Hence the boundary has codimension $18$. The toroidal fan supplies divisorial boundary above the $0$-cusp; its choice changes the compactification [@AET23, §3B–3C].

More generally, for @{term:def:saturation/primitive} @{term:def:numerical-polarization/degree} $2d$ @{term:def:numerical-polarization/polarizations}, Scattone's cusp classification gives one @{term:def:group-orbit/orbit} of $0$-cusps when $d$ is squarefree [@Sca87, §4]. A $0$-cusp $I$ determines the @{term:not:reflection-groups-sign-convention} $I^\perp/I$ and its @{term:not:reflection-groups-sign-convention/positive-cone}, on whose rational closure the admissible fan is supported. The explicit Coxeter construction below concerns the degree-two @{term:def:lattice/lattice}; uniqueness of a cusp by itself does not select a Coxeter fan.

At the degree-two cusp $I=\ZZ\delta$, the @{term:def:lattice/lattice} $I^\perp/I$ has @{term:def:signature} $(1,18)$ and @{term:def:rank-of-free-module/rank} $19$. In a tube realization, quotienting by the integral cusp translations turns its complex coordinates $z_i$ into @{term:def:split-torus/torus} coordinates $q_i=e^{2\pi i z_i}$. Along a one-parameter degeneration these have leading terms $q_i\sim c_i t^{\lambda_i}$; the [exponent]{.other-sense} vector $\lambda\in I^\perp/I$ is the monodromy cocharacter that picks a ray in the @{term:not:reflection-groups-sign-convention/positive-cone}. A fan decides which such rays have a limit in the toroidal chart [@AET23, §3C; @AE23, §5]. The logarithmic monodromy and the triple-point invariant of a Type III central @{term:def:base-scheme/fiber} are related by @prop:type-iii-monodromy-triple-points.

::: {.example #ex:second-voronoi-semiabelic title="The second Voronoi compactification of $\mathcal A_g$"}

For $\mathcal A_g=\operatorname{Sp}_{2g}(\ZZ)\backslash\mathfrak H_g$, the cusp @{term:def:closed-cone/cone} of [maximal]{.other-sense} @{term:def:split-torus/torus} @{term:def:rank-of-free-module/rank} is the @{term:def:closed-cone/cone} of @{term:def:definiteness/positive-definite} @{term:def:form-axioms/symmetric} quadratic forms $Q$ on $M_\RR$, with $M\simeq\ZZ^g$. A form determines periodic Voronoi and Delaunay decompositions of $M_\RR$. The relative interiors of the second Voronoi @{term:def:closed-cone/cones} are the loci where their combinatorial type is constant; their closures form the fan [@AET23, Intro., p. 4].

Write $N=M^\vee$ and let $f_Q\colon M\to N_\RR$ be the @{term:def:form-axioms/symmetric} map associated with an integral form $Q$. For a one-parameter degeneration with monodromy vector $Q$, Mumford's construction takes the @{term:def:closed-cone/cone} over a shifted Voronoi tiling in $\RR\oplus N_\RR$, forms its infinite toric variety, and divides by the translation action of $M$. Its tropical polarized limit is the real [torus]{.other-sense} with divisor
$$
(X_{\mathrm{trop}},\Theta_{\mathrm{trop}})
=\qty{N_\RR,\,\ell+f_Q(\operatorname{Vor}Q)}/f_Q(M),
\qquad X_{\mathrm{trop}}=N_\RR/f_Q(M),
$$
where $\ell$ is the shift of the tiling. The cell decomposition of the tropical @{term:def:split-torus/torus} induced by the divisor is the @{term:def:dual-complex} of the central @{term:def:base-scheme/fiber}. At each vertex of the tropical divisor, the local fan gives the normalization of a toric component of that @{term:def:base-scheme/fiber}; shared cells give the gluing [@AET23, Intro., pp. 3–4].

The height projection $\RR\oplus N_\RR\to\RR$ defines a toric @{term:def:cells/morphism} from the infinite toric variety to $\AA^1$. Its generic @{term:def:base-scheme/fiber} is a @{term:def:split-torus/torus}; after the $M$-quotient it recovers the punctured abelian family. The height-one cells describe the [boundary components]{.other-sense} in the central @{term:def:base-scheme/fiber} (see [@Mum72; @AN99, §1.8]). Dually, the theta-function construction forms a graded algebra from the @{term:def:numerical-polarization/polarization}'s piecewise-linear function and takes its $\operatorname{Proj}$; the @{term:def:codomain-of-a-map/domains} where this function is linear give the Delaunay decomposition. The Voronoi and Delaunay decompositions are @{term:def:dualizable-object/dual} descriptions of the same degeneration, and the second Voronoi fan records when their combinatorial type changes [@AN99; @AET23, Intro., p. 4].

Alexeev's compactification by @{term:def:ksba-compactification/stable} semiabelic pairs $(P,\Theta)$ has a main @{term:def:irreducible-closed-subset/irreducible} component containing $\mathcal A_g$, whose normalization is the @{term:def:toroidal-compactification} for this fan [@Ale02, Introduction]. The theta divisor is part of the boundary object, not just a @{term:def:numerical-polarization}.
:::

::: {.example #ex:nodal-elliptic-period title="A nodal elliptic period"}

In the family $E_t\colon y^2=x^3+x^2+t$, the @{term:def:base-scheme/fiber} $E_0$ is the @{term:def:nodal-curve/nodal} cubic $y^2=x^2(x+1)$. Choose a @{term:cons:lefschetz-periods} $\alpha$, a cycle $\beta$ with $\alpha\cdot\beta=1$, and normalize the holomorphic differential by $\int_\alpha\omega_t=1$. Picard–Lefschetz monodromy sends $\beta$ to $\beta+\alpha$, so the remaining @{term:def:period-map/period} $\tau_t=\int_\beta\omega_t$ changes by an integer on continuation around $t=0$. Consequently $q_t=\exp(2\pi i\tau_t)$ is single valued. This is the rank-one @{term:def:split-torus/torus} coordinate that the toroidal construction extends across the cusp.
:::

For genus two, write $Q(x,y)=ax^2+by^2+c(x+y)^2$. The triangular @{term:def:reflection-in-a-vector/reflection} chamber and the @{term:def:closed-cone/cone} over that chamber are schematic views of the fan. The Voronoi picture and its two hexagons show the cell decomposition that descends to the tropical @{term:def:split-torus/torus}; setting one of $a,b,c$ to zero changes the polygonal type along a @{term:not:coxeter-polytope-faces} (see [@AET23, Intro., pp. 3–4]).

In the pictured honeycomb cellulation of the tropical @{term:def:split-torus/torus}, there are two vertices joined by three @{term:def:free-category/edges}. The corresponding central @{term:def:base-scheme/fiber} has two toric components, each with the fan of $\PP^2$, glued along three boundary curves. The Delaunay triangulation is @{term:def:dualizable-object/dual} to this cellulation. This describes that particular cell type; it does not assert the same component count for every positive form. When one of $a,b,c$ reaches zero, its hexagons collapse to quadrilaterals and the form reaches a @{term:not:coxeter-polytope-faces} of this three-coordinate chamber. Setting two to zero reaches a boundary ray; crossing a @{term:not:coxeter-polytope-faces} changes the Delaunay triangulation [@AN99, §1.8].

In @{term:def:hsd-period-domain/period} coordinates, a symplectic marking writes an abelian variety as $\CC^g/(\ZZ^g+\tau\ZZ^g)$ with $\tau\in\mathfrak H_g$. At a maximal-rank cusp, the unipotent translations act by $\tau\mapsto\tau+S$ for $S\in\operatorname{Sym}_g(\ZZ)$, so $q_{ij}=\exp(2\pi i\tau_{ij})$ are coordinates on the corresponding @{term:def:split-torus/torus} quotient. A one-parameter degeneration has a monodromy quadratic form $Q=(n_{ij})$; the [exponents]{.other-sense} in $q_{ij}\sim c_{ij}t^{n_{ij}}$ record its cocharacter. The Voronoi construction above uses this same $Q$ [@AET23, Intro., pp. 3–4].

For example, $Q=\qty{\begin{smallmatrix}2&1\\1&3\end{smallmatrix}}$ is @{term:def:definiteness/positive-definite} and $Q(\ZZ^2)$ has @{term:def:index} $5$ in $\ZZ^2$. The real [torus]{.other-sense} $\RR^2/Q(\ZZ^2)$ carries the periodic Voronoi tiling associated with $Q$. Coning a lattice-compatible shift of that tiling at height $1$ gives the infinite toric fan; the quotient by $\ZZ^2$ produces the degeneration. The chosen tiling controls its central @{term:def:base-scheme/fiber}, while $Q$ fixes the monodromy [@AET23, Intro., pp. 3–4].

::: {#fig-ppav-reflection-chamber .figure}
![](/rendered/tesselate_disc.jpg){fig-alt="Triangle in the disc bounded by mirror lines"}

Schematic triangular @{term:def:reflection-in-a-vector/reflection} chamber in the @{term:def:hyperbolic-model/hyperbolic} disc.
:::

::: {#fig-ppav-coned-chambers .figure}
![](/rendered/tesselate_disc2.jpg){fig-alt="Rays through a tessellated disc"}

@{term:def:closed-cone/initial-cone} over the schematic chamber tiling.
:::

![Voronoi cells in the genus-two illustration.](/rendered/Vor_tess.jpg){#fig-ppav-voronoi-cells}

::: {#fig-ppav-hexagons .figure}
![](/rendered/honeycomb_sidelengths.jpg){fig-alt="Two hexagons with side parameters a, b and c"}

Two hexagonal cells with @{term:def:facet-maximal-face/edge} [lengths]{.other-sense} $a,b,c$.
:::

::: {.question #qst:genus-two-boundary-chamber title="Does a period map explain the genus-two specialization poset?"}

A stratum of the Deligne--Mumford boundary of $\overline{\mathcal M}_2$ has a [stable]{.other-sense} @{term:def:nodal-curve/dual-graph}: vertices record the genera of the components, and @{term:def:free-category/edges} record nodes. Smoothing nodes contracts the corresponding @{term:def:free-category/edges}, with the genus of the vertex increasing when the @{term:def:free-category/edge} is a @{term:def:free-category/loop}. On the @{term:def:period-map/period} side, specialization of strata is read from faces of @{term:def:closed-cone/cones}, modulo the @{term:def:arithmetic-group} and with any prescribed roots declared irrelevant (@def:generalized-coxeter-semifan).

For an unmarked [stable]{.other-sense} graph of genus two, the vertex contributions $2g_v-2+\operatorname{val}(v)$ are positive integers with sum $2$. Hence there are at most two vertices. With one vertex, its genus and its number of @{term:def:free-category/loops} sum to two. With two, each contribution is one, so each vertex is @{term:def:elliptic-subdiagram/elliptic} of valence one or rational of valence three. Connectedness now gives the following list. Order the strata by specialization from the smooth stratum. Label the smooth graph by $24$, the @{term:def:irreducible-closed-subset/irreducible} one-node graph by $12$, and the two @{term:def:elliptic-subdiagram/elliptic} vertices joined by a bridge by $8$. In codimension two, label the rational vertex with two @{term:def:free-category/loops} by $6$, and the rational vertex with a @{term:def:free-category/loop} joined to an [elliptic]{.other-sense} vertex by $4$. The trivalent graphs have two rational vertices. Label the graph with three @{term:def:free-category/parallel} @{term:def:free-category/edges} by $3$ and the graph with a @{term:def:free-category/loop} at each end of a bridge by $2$. Contracting an @{term:def:free-category/edge} gives precisely the covers for @{term:def:lattice-divisibility/divisibility} on these labels, with $24$ at the smooth end. For instance the bridge in the last graph contracts to give $6$, and either @{term:def:free-category/loop} contracts to give $4$. The graph labelled $3$ contracts only to $6$. Thus the [comparison]{.other-sense} with the divisors of $24$ other than $1$ includes the smooth stratum; the proper boundary omits $24$.

Does a @{term:def:period-map/period} model induce this correspondence? What @{term:def:lattice/lattice}, cusp and @{term:def:reflection-group} would produce the proposed $D_4$-shaped diagram, with which @{term:def:coxeter-diagram-edge/edge} labels? Which graph contraction corresponds to each face specialization, and how do the respective @{term:def:group-orbit/stabilizers} act? The abstract @{term:def:preorder-category/poset} calculation leaves open whether a @{term:def:cells/morphism} of compactifications induces it.
:

Research question: [research#883](https://github.com/dzackgarza/research/issues/883).
:::

## Semitoroidal compactifications

::: {.definition #def:semitoroidal-compactification defines="semitoroidal compactification; semitorcpt-fg|$\semitorcpt{\FG}$; semifan; semifans|semifans; semitoroidal-compactifications|semitoroidal compactifications; initial-semifan|Semifan" title="Semitoroidal compactifications"}

Fix an @{term:def:even-lattice} $T$ of @{term:def:signature} $(2,n)$, a Type IV @{term:def:hsd-period-domain/domain} component, and an @{term:def:arithmetic-group} $\Gamma\leq O^+(T)$. At a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ZZ\delta$, let $K_\delta=\delta^\perp/\ZZ\delta$, with the chosen @{term:not:reflection-groups-sign-convention/positive-cone} $C_\delta$ and rational closure $C_\delta^+$. A @{term:def:semitoroidal-compactification/semifan} decomposes $C_\delta^+$ into rational convex @{term:def:closed-cone/cones}, is [closed]{.other-sense} under faces and intersections, and is locally finite and locally polyhedral inside $C_\delta$. Individual @{term:def:closed-cone/cones} may have infinitely many @{term:not:coxeter-polytope-faces/walls}.

An admissible system is $\Gamma$-equivariant with finitely many @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits} and satisfies the isotropic-plane compatibility condition. For an @{term:def:isotropic-subspace/isotropic} plane $I\supset\ZZ\delta$, the induced horospherical tiling in $(I^\perp/I)_\RR$ has cells $B\times(H_I\otimes\RR)$ with $B$ bounded and $H_I\subset I^\perp/I$ @{term:def:saturation/primitive}; $H_I$ is independent of the choice of $\delta\in I$. The corresponding normal compactification is the @{term:def:semitoroidal-compactification}. These are [@AE23, Definitions 5.9 and 5.11; @Loo02, Definition 6.1 and Theorem 6.7]. Rational polyhedral systems give the toroidal case. General nonpolyhedral @{term:def:closed-cone/cones} require the semitoroidal construction, not an [ordinary]{.other-sense} toric embedding of each @{term:def:closed-cone/cone}.
:::

::: {.proposition #prop:semifan-refinement-morphism title="Morphisms from refinements"}

Let $\mcf$ and $\mathfrak{G}$ be @{term:def:semitoroidal-compactification/semifans} for $\FG$ such that $\mathfrak{G}$ @{term:def:refinement-coarsening-of-fan/refines} $\mcf$.
Then there is a @{term:def:cells/morphism} $\overline{F}^{\mathfrak{G}} \to \overline{F}^{\mcf}$ that maps strata to strata [@AE23, Thm. 5.13; @Loo02, Lem. 6.6].
:::

::: {.proof}

This is [@AE23, Thm. 5.13], which cites [@Loo02, Lem. 6.6].
:::

::: {.corollary #cor:toroidal-to-baily-borel title="The tower over the Baily--Borel compactification"}

Let $\torfan$ be a fan and $\mcf$ a @{term:def:semitoroidal-compactification/semifan} for $\FG$ such that $\torfan$ @{term:def:refinement-coarsening-of-fan/refines} $\mcf$.
Then there are @{term:def:cells/morphisms}
$$
\torcpt{\FG} \too
\semitorcpt{\FG} \too
\bbcpt{\FG}
.
$$
:::

::: {.proof}

Every fan is a @{term:def:semitoroidal-compactification/semifan}, and the @{term:def:semitoroidal-compactification/semifan} $\{C_I^+\}$ defines the Baily--Borel compactification [@AE23, Ex. 5.12].
Every @{term:def:semitoroidal-compactification/semifan} @{term:def:refinement-coarsening-of-fan/refines} $\{C_I^+\}$, because its @{term:def:closed-cone/cones} lie in $C_I^+$.
Apply @prop:semifan-refinement-morphism to $\torfan$ refining $\mcf$ and to $\mcf$ refining $\{C_I^+\}$.
:::

::: {.theorem #thm:tower-semitoroidal title="Morphisms between semitoroidal compactifications"}

Let $F$ be a type IV @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient and $\overline F$ a normal compactification of $F$.
Then $\overline F$ is a @{term:def:semitoroidal-compactification}, for some @{term:def:semitoroidal-compactification/semifan} $\mcf_I$, if and only if it sits between some toroidal and the Baily--Borel compactification, that is if there is a fan $\torfan$ and a tower
$$
\torcpt{\FG} \too
\overline F \too
\bbcpt{\FG}
$$
of @{term:def:cells/morphisms} over $\bbcpt{\FG}$ [@AE23, Thm. 5.14].
:::

::: {.proof}

This is [@AE23, Thm. 5.14].

The forward implication follows on refining the @{term:def:semitoroidal-compactification/semifan} to a fan.
For the converse, the @{term:def:maximal-cone-of-fan/maximal-cones} of the @{term:def:semitoroidal-compactification/semifan} are the unions of the classes of @{term:def:maximal-cone-of-fan/maximal-cones} of $\torfan$ under the @{term:def:equivalence-relation} generated by sharing a codimension one face whose one-dimensional boundary stratum is contracted by $\torcpt{\FG} \to \overline F$.
:::

## Generalized Coxeter semifans

::: {.definition #def:coxeter-semifan defines="Coxeter semifan; f-cox|$\mathcal F^{\mathrm{cox}}$; coxeter-semifans|Coxeter semifans" title="The Coxeter semifan"}

Let $W\leq\Orth(L)$ be a @{term:def:reflection-group} (@def:group) with fundamental chamber $\mathfrak{C}$, acting on the rational closure $C_\QQ$ of a @{term:def:closed-cone/cone}.
The @{term:def:coxeter-semifan} $\mathcal F^{\mathrm{cox}}$ of the chamber has, modulo $W$, the @{term:def:closed-cone/cones} $\mathfrak{C}$, its faces, and their $W$-translates; it is a fan if and only if $W$ has finite @{term:def:covolume} in the sense of [@AE22, Def. 3.5, printed p. 10].
:::

::: {.definition #def:generalized-coxeter-semifan defines="relevant root; irrelevant root; phi-relevant|$\Phi^{\relevant}$; phi-irrelevant|$\Phi^{\irrelevant}$; w-irrelevant|$W^{\irrelevant}$; generalized Coxeter semifan; mcf-gen|$\mcf_{\mathrm{gen}}$; irrelevant-roots|irrelevant roots; relevant-roots|relevant roots; generalized-coxeter-semifans|generalized Coxeter semifans; relevant content" title="Generalized Coxeter semifans"}

Fix a discrete integral @{term:def:reflection-group} $W$ on a @{term:not:reflection-groups-sign-convention} $K$, a positive-cone component $C$, and a @{term:def:tits-cone} $\mathfrak C$ in the rational closure $C^+$. Assume the $W$-translates of $\mathfrak C$ and their faces form the specified @{term:def:coxeter-semifan} with support $C^+$. Partition its simple roots into a relevant set $I$ and an irrelevant set $J$, and put
$$
W_J=\langle s_j:j\in J\rangle,
\qquad L_J=\bigcup_{h\in W_J}h\mathfrak C.
$$
In the generalized Coxeter construction of [@AET23, Definition 4.16 and Proposition 4.17(1)--(3), pp. 26--27], the @{term:def:maximal-cone-of-fan/maximal-cones} are $wL_J$, $w\in W$. The remaining @{term:def:closed-cone/cones} are their actual faces, with equal faces identified. @{term:def:hsd-arithmetic-subgroup/initial-arithmetic} equivariance and the compatibility at @{term:def:isotropic-subspace/isotropic} planes must additionally be checked to obtain a @{term:def:semitoroidal-compactification} for a specified @{term:def:hsd-period-domain/period} quotient.

For a Coxeter @{term:def:closed-cone/cone} $F$, its @{term:def:codomain-of-a-map/image} under @{term:def:refinement-coarsening-of-fan/coarsening} is the smallest generalized @{term:def:closed-cone/cone} $\tau(F)$ whose relative interior contains $\operatorname{relint}F$. Equivalently, it is the intersection of the generalized @{term:def:closed-cone/cones} containing $F$. Thus $F\subseteq\tau(F)$; equality need not hold. Deleting an irrelevant @{term:not:coxeter-polytope-faces} can enlarge neighbouring lower-dimensional faces as well as merge [maximal]{.other-sense} chambers.

For example, in the @{term:def:closed-cone/cone} $t>\sqrt{x^2+y^2}$ let the two commuting @{term:def:reflection-in-a-vector/reflections} change the signs of $x$ and $y$, and choose the chamber $x,y\ge0$. Declaring the $x$-wall irrelevant gives the half-cone $y\ge0$. Its $y$-facet contains both signs of $x$, while the original chamber's $y$-facet contained only $x\ge0$.

For the published [elliptic]{.other-sense}/@{term:def:elliptic-subdiagram/parabolic} diagram descriptions, the @{term:def:generalized-coxeter-semifan/relevant-content} of a @{term:def:coxeter-subdiagram} is obtained by deleting each connected component consisting entirely of irrelevant vertices, not by deleting every irrelevant vertex from a mixed component [@AE22, Definition 9.3, p. 53]. This is a description of the @{term:def:refinement-coarsening-of-fan/coarsening} map on diagram types; actual @{term:def:closed-cone/cones} still carry their embeddings and @{term:def:group-orbit}.
:::

::: {.proposition #prop:generalized-coxeter-semifan-is-fan title="A sufficient fan criterion and the published ramification criterion"}

If the Coxeter @{term:def:closed-cone/cones} are rational polyhedral and $W_J$ is finite, the generalized Coxeter @{term:def:closed-cone/cones} are rational polyhedral. Consequently an admissible generalized system with these properties is a fan. For the ramification systems $\mathfrak F_{\mathrm{ram}}(T)$ studied in [@AE22], the [exact]{.other-sense} criterion is that $W_r$ have finite @{term:def:covolume} and $W_J$ be finite, equivalently that the irrelevant @{term:def:coxeter-subdiagram} be @{term:def:elliptic-subdiagram/elliptic} (see [@AE22, Remark 9.11, p. 57]).
:::

::: {.proof}

Under the chamber hypotheses of @def:generalized-coxeter-semifan the half-space formula [@AET23, Proposition 4.17(1)--(3), pp. 26--27] gives
$$
L_J=C^+\cap\bigcap_{i\in I,\ h\in W_J}
      \{x:(x,h r_i)\ge0\}.
$$
Thus $L_J$ is convex. If $W_J$ is finite, $L_J$ is a finite union of rational polyhedral @{term:def:closed-cone/cones}; convexity makes it the @{term:def:closed-cone/cone} generated by their finitely many rational generators. Its faces and translates are therefore rational polyhedral. Admissibility supplies the global compatibility. The final, more specific [equivalence]{.other-sense} is the cited criterion for the ramification systems. Infinite $W_J$ does not mean failure of local finiteness inside $C$; that local finiteness remains part of the @{term:def:semitoroidal-compactification/semifan} definition.
:::

::: {.theorem #thm:degree-two-k3-semifan title="The ramification semifan for degree-two K3 surfaces"}

Let $F_2$ be the moduli space of degree-two polarized @{term:def:k3-surface/k3-surfaces} $(X,L)$. The covering @{term:def:endomorphism-monoid/involution} of $X\to\PP^2$ has ramification divisor $R\in|3L|$. The normalization of the @{term:def:ksba-compactification/ksba-compactification} of pairs $(X,\eps R)$ is a @{term:def:semitoroidal-compactification} of $F_2$. Its @{term:def:semitoroidal-compactification/semifan} is a @{term:def:refinement-coarsening-of-fan/coarsening} of the Coxeter fan of the @{term:not:reflection-groups-sign-convention} $N=U\oplus E_8(-1)^2\oplus A_1(-1)$: equivalently, the Coxeter fan @{term:def:refinement-coarsening-of-fan/refines} the ramification @{term:def:semitoroidal-compactification/semifan} (see [@AET23, Thm. 1.2]).
:::

::: {.proof}

The normalization and refinement are [@AET23, Thm. 1.2]. The @{term:def:cells/morphism} from the Coxeter @{term:def:toroidal-compactification} to this @{term:def:semitoroidal-compactification} follows from @prop:semifan-refinement-morphism.
:::

::: {#fig-k3-ideal-reflection-chamber .figure}
![](/rendered/F2HyperbolicReflection.jpg){fig-alt="Chamber extending to a point on the circle at infinity"}

Schematic @{term:def:reflection-in-a-vector/reflection} chamber with an ideal vertex.
:::

## KSBA compactifications

::: {.definition #def:ksba-compactification defines="KSBA-stable pair; KSBA compactification; o-f-r|$\oF^R$; ksba-stable-pairs|KSBA-stable pairs; semi-log-canonical-slc|semi log canonical (slc); ksba-compactifications|KSBA compactifications; KSBA-stable; stable pair; stable pairs; stable; initial-stable|Stable; stable-pair-2|Stable Pair; initial-stable-pair|Stable pair" title="Stable pairs and their KSBA compactification"}

A pair $(X, D = \Sum b_j D_j)$ is @{term:def:ksba-compactification/ksba-stable}, as in [@KS88; @Ale96] if:

1. $X$ is a @{term:def:projective-variety/projective} @{term:def:demi-normal-slc/demi-normal} variety;

2. $0 < b_j \le 1$;

3. the pair $(X, D)$ has @{term:def:ksba-compactification/semi-log-canonical-slc} singularities;

4. $K_X + D$ is @{term:def:ample-line-bundle} and $\QQ$-Cartier.

For K-trivial varieties (like K3 or @{term:def:enriques-surface/enriques-surfaces}), one uses pairs $(X, \eps R)$ for $0 < \eps \ll 1$ and a @{term:def:numerical-polarization/polarizing} divisor $R$. On a slc K3 limit with trivial dualizing sheaf, the divisor $R$ must be @{term:def:ample-line-bundle} and avoid the log @{term:def:mmp-singularities/canonical} centers; then small $\eps>0$ @{term:def:group-orbit/preserves} the slc condition and makes $K_X+\eps R$ @{term:def:ample-line-bundle} (see [@AE23, §6B]).
For a choice of @{term:def:numerical-polarization/polarizing} divisor $R$ on the @{term:def:k3-surface/k3-surfaces} of an open subset $U \subseteq F$, the @{term:def:ksba-compactification/ksba-compactification} $\oF^R$ is the coarse space of the closure of $U$ in the moduli stack of @{term:def:ksba-compactification/stable-pairs} $(X, \eps R)$ [@AE23, Def. 6.11].
:::

::: {.example #ex:stable-curves-as-ksba title="The curve case of KSBA stability"}

Let $C$ be a connected @{term:def:projective-variety/projective} @{term:def:nodal-curve/nodal-curve}. The pair $(C,0)$ is @{term:def:ksba-compactification/ksba-stable} exactly when its dualizing sheaf $\omega_C$ is @{term:def:ample-line-bundle}. For an @{term:def:irreducible-closed-subset/irreducible} component $E$ with normalization $\widetilde E$ and $n_E$ branches of nodes on it,
$$
\deg\qty{\omega_C|_E}=2g(\widetilde E)-2+n_E.
$$
Thus a rational component needs at least three distinguished branches and an [elliptic]{.other-sense} component needs at least one. The [stable]{.other-sense} curves of [@DM69] are precisely these one-dimensional [stable]{.other-sense} varieties.

For a one-parameter family of smooth curves, @{term:def:ksba-compactification/stable} reduction first makes the family @{term:def:kulikov-model/semistable} after finite @{term:def:base-scheme/base-change}. Passing to the relative [minimal]{.other-sense} model contracts exceptional curves in the total space; the relative [canonical]{.other-sense} model then contracts central-fiber components on which the dualizing sheaf has @{term:def:degree-line-bundle-curve/degree} zero. In the @{term:def:nodal-curve/nodal} central @{term:def:base-scheme/fiber} these are rational components with two distinguished branches. The final [stable]{.other-sense} curve is unique after the chosen @{term:def:base-scheme/base-change}, although @{term:def:kulikov-model/semistable} models can differ [@DM69]. The @{term:def:ample-line-bundle} dualizing sheaf is the part of this construction that extends to the KSBA condition $K_X+D$ @{term:def:ample-line-bundle} in higher dimensions.
:::

::: {.example #ex:degree-two-k3-branch-pair title="The sextic branch pair"}

For a generic degree-two polarized @{term:def:k3-surface/k3-surface}, $\pi\colon X\to\PP^2$ is a double cover branched over a plane sextic $B$. Its ramification divisor is $R=\operatorname{Fix}(\iota)\in|3L|$. The @{term:def:canonical-bundle} formula gives
$$
K_X+\eps R=\pi^*\!\qty{K_{\PP^2}+\frac{1+\eps}{2}B}.
$$
For the degenerations in the stable-pair compactification, stability of $(X,\eps R)$ is equivalent to stability of the branch pair $(Y,\frac{1+\eps}{2}B)$; the quotient surface $Y$ can [degenerate]{.other-sense} along with $B$ [@AET23, Intro., p. 3]. This is Hacking's degree-six plane-curve compactification problem [@Hac04], with the ramification divisor furnishing the chosen @{term:def:numerical-polarization/polarization}.
:::

## Looijenga compactifications

::: {.definition #def:looijenga-compactification defines="Looijenga compactification; overline-gamma-backslash-d-mch|$\overline{\Gamma\backslash D}^{\\,\mch}$" title="The Looijenga compactification"}

Let $\mch$ be a $\Gamma$-invariant arrangement of hyperplane sections of the @{term:def:hsd-period-domain/period-domain} $D$.
The @{term:def:looijenga-compactification} $\overline{\Gamma\backslash D}^{\,\mch}$ is the compactification of the arrangement complement $\Gamma\backslash(D - \mch)$ determined by $\mch$ [@Loo02, Thm. 7.4].
:::

::: {.corollary #cor:looijenga-empty-arrangement title="The empty arrangement"}

If $\mch$ is empty, then the @{term:def:looijenga-compactification} of @def:looijenga-compactification is the Baily--Borel compactification $\bbcpt{\FG}$.
:::

::: {.proof}

The hypothesis of [@Loo02, Cor. 7.5] holds vacuously for the empty arrangement, and the arrangement complement is $D$.
So the @{term:def:looijenga-compactification} is the proj of the algebra of $\Gamma$-automorphic forms on $D$ [@Loo02, Cor. 7.5].
The automorphic line bundle on $\bbcpt{\FG}$ is @{term:def:ample-line-bundle}, and the sections of its $k$-th tensor power are the $\Gamma$-automorphic forms of weight $k$ [@Loo02, Thm. 2.4].
So this proj is $\bbcpt{\FG}$.
:::
