# Toroidal and semitoroidal compactifications {#sec-toroidal-and-semitoroidal}

## Toroidal compactifications

::: {.definition #def:toroidal-compactification defines="toroidal compactification; $\torcpt{\FG}$"}

A *toroidal compactification* $\torcpt{\FG}$ refines the singular cusps of the Baily--Borel compactification by choosing an admissible rational polyhedral fan $\torfan_I$ for each cusp $I$.

Locally, the boundary is modeled on toric varieties $X_{\torfan_I}$.
:::

For the degree-two K3 period space $F_2$ of dimension $19$, the Baily–Borel boundary has one $0$-cusp and four $1$-cusp curves, all incident to that point. The four curves have root-lattice labels $A_{17}$, $D_{10}\oplus E_7$, $E_8^2\oplus A_1$, and $D_{16}\oplus A_1$. Hence the boundary has codimension $18$. The toroidal fan supplies divisorial boundary above the $0$-cusp; its choice changes the compactification [@AET23, §3B–3C].

More generally, for primitive degree $2d$ polarizations, Scattone's cusp classification gives one orbit of $0$-cusps when $d$ is squarefree [@Sca87, §4]. A $0$-cusp $I$ determines the hyperbolic lattice $I^\perp/I$ and its positive cone, on whose rational closure the admissible fan is supported. The explicit Coxeter construction below concerns the degree-two lattice; uniqueness of a cusp by itself does not select a Coxeter fan.

At the degree-two cusp $I=\ZZ\delta$, the lattice $I^\perp/I$ has signature $(1,18)$ and rank $19$. In a tube realization, quotienting by the integral cusp translations turns its complex coordinates $z_i$ into torus coordinates $q_i=e^{2\pi i z_i}$. Along a one-parameter degeneration these have leading terms $q_i\sim c_i t^{\lambda_i}$; the exponent vector $\lambda\in I^\perp/I$ is the monodromy cocharacter that picks a ray in the positive cone. A fan decides which such rays have a limit in the toroidal chart [@AET23, §3C; @AE23, §5]. The logarithmic monodromy and the triple-point invariant of a Type III central fiber are related by @prop:type-iii-monodromy-triple-points.

::: {.example #ex:second-voronoi-semiabelic title="The second Voronoi compactification of $\mathcal A_g$"}

For $\mathcal A_g=\operatorname{Sp}_{2g}(\ZZ)\backslash\mathfrak H_g$, the cusp cone of maximal torus rank is the cone of positive definite symmetric quadratic forms $Q$ on $M_\RR$, with $M\simeq\ZZ^g$. A form determines periodic Voronoi and Delaunay decompositions of $M_\RR$. The relative interiors of the second Voronoi cones are the loci where their combinatorial type is constant; their closures form the fan [@AET23, Intro., p. 4].

Write $N=M^\vee$ and let $f_Q\colon M\to N_\RR$ be the symmetric map associated with an integral form $Q$. For a one-parameter degeneration with monodromy vector $Q$, Mumford's construction takes the cone over a shifted Voronoi tiling in $\RR\oplus N_\RR$, forms its infinite toric variety, and divides by the translation action of $M$. Its tropical polarized limit is the real torus with divisor
$$
(X_{\mathrm{trop}},\Theta_{\mathrm{trop}})
=\bigl(N_\RR,\,\ell+f_Q(\operatorname{Vor}Q)\bigr)/f_Q(M),
\qquad X_{\mathrm{trop}}=N_\RR/f_Q(M),
$$
where $\ell$ is the shift of the tiling. The cell decomposition of the tropical torus induced by the divisor is the dual complex of the central fiber. At each vertex of the tropical divisor, the local fan gives the normalization of a toric component of that fiber; shared cells give the gluing [@AET23, Intro., pp. 3–4].

The height projection $\RR\oplus N_\RR\to\RR$ defines a toric morphism from the infinite toric variety to $\AA^1$. Its generic fiber is a torus; after the $M$-quotient it recovers the punctured abelian family. The height-one cells describe the boundary components in the central fiber [@Mum72; @AN99, §1.8]. Dually, the theta-function construction forms a graded algebra from the polarization's piecewise-linear function and takes its $\operatorname{Proj}$; the domains where this function is linear give the Delaunay decomposition. The Voronoi and Delaunay decompositions are dual descriptions of the same degeneration, and the second Voronoi fan records when their combinatorial type changes [@AN99; @AET23, Intro., p. 4].

Alexeev's compactification by stable semiabelic pairs $(P,\Theta)$ has a main irreducible component containing $\mathcal A_g$, whose normalization is the toroidal compactification for this fan [@Ale02, Introduction]. The theta divisor is part of the boundary object, not just a numerical polarization.
:::

::: {.example #ex:nodal-elliptic-period title="A nodal elliptic period"}

In the family $E_t\colon y^2=x^3+x^2+t$, the fiber $E_0$ is the nodal cubic $y^2=x^2(x+1)$. Choose a vanishing cycle $\alpha$, a cycle $\beta$ with $\alpha\cdot\beta=1$, and normalize the holomorphic differential by $\int_\alpha\omega_t=1$. Picard–Lefschetz monodromy sends $\beta$ to $\beta+\alpha$, so the remaining period $\tau_t=\int_\beta\omega_t$ changes by an integer on continuation around $t=0$. Consequently $q_t=\exp(2\pi i\tau_t)$ is single valued. This is the rank-one torus coordinate that the toroidal construction extends across the cusp.
:::

For genus two, write $Q(x,y)=ax^2+by^2+c(x+y)^2$. The triangular reflection chamber and the cone over that chamber are schematic views of the fan. The Voronoi picture and its two hexagons show the cell decomposition that descends to the tropical torus; setting one of $a,b,c$ to zero changes the polygonal type along a wall [@AET23, Intro., pp. 3–4].

In the pictured honeycomb cellulation of the tropical torus, there are two vertices joined by three edges. The corresponding central fiber has two toric components, each with the fan of $\PP^2$, glued along three boundary curves. The Delaunay triangulation is dual to this cellulation. This describes that particular cell type; it does not assert the same component count for every positive form. When one of $a,b,c$ reaches zero, its hexagons collapse to quadrilaterals and the form reaches a wall of this three-coordinate chamber. Setting two to zero reaches a boundary ray; crossing a wall changes the Delaunay triangulation [@AN99, §1.8].

In period coordinates, a symplectic marking writes an abelian variety as $\CC^g/(\ZZ^g+\tau\ZZ^g)$ with $\tau\in\mathfrak H_g$. At a maximal-rank cusp, the unipotent translations act by $\tau\mapsto\tau+S$ for $S\in\operatorname{Sym}_g(\ZZ)$, so $q_{ij}=\exp(2\pi i\tau_{ij})$ are coordinates on the corresponding torus quotient. A one-parameter degeneration has a monodromy quadratic form $Q=(n_{ij})$; the exponents in $q_{ij}\sim c_{ij}t^{n_{ij}}$ record its cocharacter. The Voronoi construction above uses this same $Q$ [@AET23, Intro., pp. 3–4].

For example, $Q=\left(\begin{smallmatrix}2&1\\1&3\end{smallmatrix}\right)$ is positive definite and $Q(\ZZ^2)$ has index $5$ in $\ZZ^2$. The real torus $\RR^2/Q(\ZZ^2)$ carries the periodic Voronoi tiling associated with $Q$. Coning a lattice-compatible shift of that tiling at height $1$ gives the infinite toric fan; the quotient by $\ZZ^2$ produces the degeneration. The chosen tiling controls its central fiber, while $Q$ fixes the monodromy [@AET23, Intro., pp. 3–4].

![Schematic triangular reflection chamber in the hyperbolic disc.](/rendered/tesselate_disc.jpg){#fig-ppav-reflection-chamber}

![Cone over the schematic chamber tiling.](/rendered/tesselate_disc2.jpg){#fig-ppav-coned-chambers}

![Voronoi cells in the genus-two illustration.](/rendered/Vor_tess.jpg){#fig-ppav-voronoi-cells}

![Two hexagonal cells with edge lengths $a,b,c$ in the archive illustration.](/rendered/honeycomb_sidelengths.jpg){#fig-ppav-hexagons}

::: {.question #qst:genus-two-boundary-chamber title="Does a period map explain the genus-two specialization poset?"}

A stratum of the Deligne--Mumford boundary of $\overline{\mathcal M}_2$ has a stable dual graph: vertices record the genera of the components, and edges record nodes. Smoothing nodes contracts the corresponding edges, with the genus of the vertex increasing when the edge is a loop. On the period side, specialization of strata is read from faces of cones, modulo the arithmetic group and with any prescribed roots declared irrelevant (@def:generalized-coxeter-semifan).

For an unmarked stable graph of genus two, the vertex contributions $2g_v-2+\operatorname{val}(v)$ are positive integers with sum $2$. Hence there are at most two vertices. With one vertex, its genus and its number of loops sum to two. With two, each contribution is one, so each vertex is elliptic of valence one or rational of valence three. Connectedness now gives the following list. Order the strata by specialization from the smooth stratum. Label the smooth graph by $24$, the irreducible one-node graph by $12$, and the two elliptic vertices joined by a bridge by $8$. In codimension two, label the rational vertex with two loops by $6$, and the rational vertex with a loop joined to an elliptic vertex by $4$. The trivalent graphs have two rational vertices. Label the graph with three parallel edges by $3$ and the graph with a loop at each end of a bridge by $2$. Contracting an edge gives precisely the covers for divisibility on these labels, with $24$ at the smooth end. For instance the bridge in the last graph contracts to give $6$, and either loop contracts to give $4$. The graph labelled $3$ contracts only to $6$. Thus the comparison with the divisors of $24$ other than $1$ includes the smooth stratum; the proper boundary omits $24$.

Does a period model induce this correspondence? What lattice, cusp and reflection group would produce the proposed $D_4$-shaped diagram, with which edge labels? Which graph contraction corresponds to each face specialization, and how do the respective stabilizers act? The abstract poset calculation leaves open whether a morphism of compactifications induces it.
:

Research question: [research#883](https://github.com/dzackgarza/research/issues/883).
:::
## Semitoroidal compactifications

::: {.definition #def:semitoroidal-compactification defines="semitoroidal compactification; $\semitorcpt{\FG}$; semifan"}

Fix an even lattice $T$ of signature $(2,n)$, a Type IV domain component, and an arithmetic group $\Gamma\leq O^+(T)$. At a primitive isotropic line $\ZZ\delta$, let $K_\delta=\delta^\perp/\ZZ\delta$, with the chosen positive cone $C_\delta$ and rational closure $C_\delta^+$. A semifan decomposes $C_\delta^+$ into rational convex cones, is closed under faces and intersections, and is locally finite and locally polyhedral inside $C_\delta$. Individual cones may have infinitely many walls.

An admissible system is $\Gamma$-equivariant with finitely many arithmetic orbits and satisfies the isotropic-plane compatibility condition. For an isotropic plane $I\supset\ZZ\delta$, the induced horospherical tiling in $(I^\perp/I)_\RR$ has cells $B\times(H_I\otimes\RR)$ with $B$ bounded and $H_I\subset I^\perp/I$ primitive; $H_I$ is independent of the choice of $\delta\in I$. The corresponding normal compactification is the semitoroidal compactification. These are [@AE23, Definitions 5.9 and 5.11; @Loo02, Definition 6.1 and Theorem 6.7]. Rational polyhedral systems give the toroidal case. General nonpolyhedral cones require the semitoroidal construction, not an ordinary toric embedding of each cone.
:::

::: {.proposition #prop:semifan-refinement-morphism title="Morphisms from refinements"}

Let $\mcf$ and $\mathfrak{G}$ be semifans (@def:semitoroidal-compactification) for $\FG$ such that $\mathfrak{G}$ refines $\mcf$.
Then there is a morphism $\overline{F}^{\mathfrak{G}} \to \overline{F}^{\mcf}$ that maps strata to strata [@AE23, Thm. 5.13; @Loo02, Lem. 6.6].
:::

::: {.proof}

This is [@AE23, Thm. 5.13], which cites [@Loo02, Lem. 6.6].
:::

::: {.corollary #cor:toroidal-to-baily-borel title="The tower over the Baily--Borel compactification"}

Let $\torfan$ be a fan and $\mcf$ a semifan (@def:semitoroidal-compactification) for $\FG$ such that $\torfan$ refines $\mcf$.
Then there are morphisms
$$
\torcpt{\FG} \too
\semitorcpt{\FG} \too
\bbcpt{\FG}
.
$$
:::

::: {.proof}

Every fan is a semifan, and the semifan $\{C_I^+\}$ defines the Baily--Borel compactification [@AE23, Ex. 5.12].
Every semifan refines $\{C_I^+\}$, because its cones (@def:closed-cone) lie in $C_I^+$.
Apply @prop:semifan-refinement-morphism to $\torfan$ refining $\mcf$ and to $\mcf$ refining $\{C_I^+\}$.
:::

::: {.theorem #thm:tower-semitoroidal}

Let $F$ be a type IV arithmetic quotient and $\overline F$ a normal compactification of $F$.
Then $\overline F$ is a semitoroidal compactification (@def:semitoroidal-compactification), for some semifan $\mcf_I$, if and only if it sits between some toroidal and the Baily--Borel compactification, that is if there is a fan $\torfan$ and a tower
$$
\torcpt{\FG} \too
\overline F \too
\bbcpt{\FG}
$$
of morphisms over $\bbcpt{\FG}$ [@AE23, Thm. 5.14].
:::

::: {.proof}

This is [@AE23, Thm. 5.14].

The forward implication follows on refining the semifan to a fan.
For the converse, the maximal cones (@def:maximal-cone-of-fan) of the semifan are the unions of the classes of maximal cones of $\torfan$ under the equivalence relation (@def:equivalence-relation) generated by sharing a codimension one face whose one-dimensional boundary stratum is contracted by $\torcpt{\FG} \to \overline F$.
:::

## Generalized Coxeter semifans

::: {.definition #def:coxeter-semifan defines="Coxeter semifan; $\mathcal F^{\mathrm{cox}}$"}

Let $W\leq\Orth(L)$ be a reflection group (@def:reflection-group) (@def:group) with fundamental chamber $\mathfrak{C}$, acting on the rational closure $C_\QQ$ of a cone (@def:closed-cone).
The *Coxeter semifan* $\mathcal F^{\mathrm{cox}}$ of the chamber has, modulo $W$, the cones $\mathfrak{C}$, its faces, and their $W$-translates; it is a fan if and only if $W$ has finite covolume (@def:covolume) [@AE22, Def. 3.5, printed p. 10].
:::

::: {.definition #def:generalized-coxeter-semifan defines="relevant root; irrelevant root; $\Phi^{\relevant}$; $\Phi^{\irrelevant}$; $W^{\irrelevant}$; generalized Coxeter semifan; $\mcf_{\mathrm{gen}}$"}

Fix a discrete integral reflection group $W$ on a hyperbolic lattice $K$, a positive-cone component $C$, and a closed fundamental chamber $\mathfrak C$ in the rational closure $C^+$. Assume the $W$-translates of $\mathfrak C$ and their faces form the specified Coxeter semifan with support $C^+$. Partition its simple roots into a relevant set $I$ and an irrelevant set $J$, and put
$$
W_J=\langle s_j:j\in J\rangle,
\qquad L_J=\bigcup_{h\in W_J}h\mathfrak C.
$$
In the generalized Coxeter construction of [@AET23, Definition 4.16 and Proposition 4.17(1)--(3), pp. 26--27], the maximal cones are $wL_J$, $w\in W$. The remaining cones are their **actual faces**, with equal faces identified. Arithmetic equivariance and the compatibility at isotropic planes must additionally be checked to obtain a semitoroidal compactification for a specified period quotient.

For a Coxeter cone $F$, its image under coarsening is the smallest generalized cone $\tau(F)$ whose relative interior contains $\operatorname{relint}F$. Equivalently, it is the intersection of the generalized cones containing $F$. Thus $F\subseteq\tau(F)$; equality need not hold. Deleting an irrelevant wall can enlarge neighbouring lower-dimensional faces as well as merge maximal chambers. The instruction to retain every other original face unchanged is therefore incorrect.

For example, in the cone $t>\sqrt{x^2+y^2}$ let the two commuting reflections change the signs of $x$ and $y$, and choose the chamber $x,y\ge0$. Declaring the $x$-wall irrelevant gives the half-cone $y\ge0$. Its $y$-facet contains both signs of $x$, while the original chamber's $y$-facet contained only $x\ge0$. This proves directly why the lower face must be enlarged.

For the published elliptic/parabolic diagram descriptions, the *relevant content* of a subdiagram is obtained by deleting each connected component consisting entirely of irrelevant vertices, not by deleting every irrelevant vertex from a mixed component [@AE22, Definition 9.3, p. 53]. This is a description of the coarsening map on diagram types; actual cones still carry their embeddings and group action.
:::

::: {.proposition #prop:generalized-coxeter-semifan-is-fan title="A sufficient fan criterion and the published ramification criterion"}

If the Coxeter cones are rational polyhedral and $W_J$ is finite, the generalized Coxeter cones are rational polyhedral. Consequently an admissible generalized system with these properties is a fan. For the ramification systems $\mathfrak F_{\mathrm{ram}}(T)$ studied in [@AE22], the exact criterion is that $W_r$ have finite covolume and $W_J$ be finite, equivalently that the irrelevant subdiagram be elliptic [@AE22, Remark 9.11, p. 57].
:::

::: {.proof}

The cone $L_J$ is convex by the half-space formula in @thm:semifan-recognizable-divisor. If $W_J$ is finite, it is a finite union of rational polyhedral cones; convexity makes it the cone generated by their finitely many rational generators. Its faces and translates are therefore rational polyhedral. Admissibility supplies the global compatibility. The final, more specific equivalence is the cited criterion for the ramification systems. Infinite $W_J$ does not mean failure of local finiteness inside $C$; that local finiteness remains part of the semifan definition.
:::

::: {.theorem #thm:degree-two-k3-semifan title="The ramification semifan for degree-two K3 surfaces"}

Let $F_2$ be the moduli space of degree-two polarized K3 surfaces $(X,L)$. The covering involution of $X\to\PP^2$ has ramification divisor $R\in|3L|$. The normalization of the KSBA compactification (@def:ksba-compactification) of pairs $(X,\eps R)$ is a semitoroidal compactification (@def:semitoroidal-compactification) of $F_2$. Its semifan is a coarsening of the Coxeter fan of the hyperbolic lattice (@not:reflection-groups-sign-convention) $N=U\oplus E_8(-1)^2\oplus A_1(-1)$: equivalently, the Coxeter fan refines the ramification semifan [@AET23, Thm. 1.2].
:::

::: {.proof}

The normalization and refinement are [@AET23, Thm. 1.2]. The morphism from the Coxeter toroidal compactification (@def:toroidal-compactification) to this semitoroidal compactification follows from @prop:semifan-refinement-morphism.
:::

![Schematic reflection chamber with an ideal vertex.](/rendered/F2HyperbolicReflection.jpg){#fig-k3-ideal-reflection-chamber}

## KSBA compactifications

::: {.definition #def:ksba-compactification defines="KSBA-stable pair; semi log canonical (slc); KSBA compactification; $\oF^R$"}

A pair $(X, D = \Sum b_j D_j)$ is *KSBA-stable* [@KS88; @Ale96] if:

1. $X$ is a projective demi-normal variety;

2. $0 < b_j \le 1$;

3. the pair $(X, D)$ has *semi log canonical (slc)* singularities;

4. $K_X + D$ is ample and $\QQ$-Cartier.

For K-trivial varieties (like K3 or Enriques surfaces (@def:enriques-surface)), one uses pairs $(X, \eps R)$ for $0 < \eps \ll 1$ and a polarizing divisor $R$. On a slc K3 limit with trivial dualizing sheaf, the divisor $R$ must be ample and avoid the log canonical centers; then small $\eps>0$ preserves the slc condition and makes $K_X+\eps R$ ample [@AE23, §6B].
For a choice of polarizing divisor $R$ on the K3 surfaces of an open subset $U \subseteq F$, the *KSBA compactification* $\oF^R$ is the coarse space of the closure of $U$ in the moduli stack of stable pairs $(X, \eps R)$ [@AE23, Def. 6.11].
:::

::: {.example #ex:stable-curves-as-ksba title="The curve case of KSBA stability"}

Let $C$ be a connected projective nodal curve. The pair $(C,0)$ is KSBA-stable exactly when its dualizing sheaf $\omega_C$ is ample. For an irreducible component $E$ with normalization $\widetilde E$ and $n_E$ branches of nodes on it,
$$
\deg\bigl(\omega_C|_E\bigr)=2g(\widetilde E)-2+n_E.
$$
Thus a rational component needs at least three distinguished branches and an elliptic component needs at least one. The stable curves of [@DM69] are precisely these one-dimensional stable varieties.

For a one-parameter family of smooth curves, stable reduction first makes the family semistable after finite base change. Passing to the relative minimal model contracts exceptional curves in the total space; the relative canonical model then contracts central-fiber components on which the dualizing sheaf has degree zero. In the nodal central fiber these are rational components with two distinguished branches. The final stable curve is unique after the chosen base change, although semistable models can differ [@DM69]. The ample dualizing sheaf is the part of this construction that extends to the KSBA condition $K_X+D$ ample in higher dimensions.
:::

::: {.example #ex:degree-two-k3-branch-pair title="The sextic branch pair"}

For a generic degree-two polarized K3 surface, $\pi\colon X\to\PP^2$ is a double cover branched over a plane sextic $B$. Its ramification divisor is $R=\operatorname{Fix}(\iota)\in|3L|$. The canonical bundle formula gives
$$
K_X+\eps R=\pi^*\!\left(K_{\PP^2}+\frac{1+\eps}{2}B\right).
$$
For the degenerations in the stable-pair compactification, stability of $(X,\eps R)$ is equivalent to stability of the branch pair $(Y,\frac{1+\eps}{2}B)$; the quotient surface $Y$ can degenerate along with $B$ [@AET23, Intro., p. 3]. This is Hacking's degree-six plane-curve compactification problem [@Hac04], with the ramification divisor furnishing the chosen polarization.
:::

## Looijenga compactifications

::: {.definition #def:looijenga-compactification defines="Looijenga compactification; $\overline{\Gamma\backslash D}^{\\,\mch}$"}

Let $\mch$ be a $\Gamma$-invariant arrangement of hyperplane sections of the period domain $D$.
The *Looijenga compactification* $\overline{\Gamma\backslash D}^{\,\mch}$ is the compactification of the arrangement complement $\Gamma\backslash(D - \mch)$ determined by $\mch$ [@Loo02, Thm. 7.4].
:::

::: {.corollary #cor:looijenga-empty-arrangement title="The empty arrangement"}

If $\mch$ is empty, then the Looijenga compactification of @def:looijenga-compactification is the Baily--Borel compactification $\bbcpt{\FG}$.
:::

::: {.proof}

The hypothesis of [@Loo02, Cor. 7.5] holds vacuously for the empty arrangement, and the arrangement complement is $D$.
So the Looijenga compactification is the proj of the algebra of $\Gamma$-automorphic forms on $D$ [@Loo02, Cor. 7.5].
The automorphic line bundle on $\bbcpt{\FG}$ is ample, and the sections of its $k$-th tensor power are the $\Gamma$-automorphic forms of degree (@def:graded-object) (@def:numerical-polarization) $k$ [@Loo02, Thm. 2.4].
So this proj is $\bbcpt{\FG}$.
:::

## Recognizable divisors

::: {.definition #def:recognizable-divisor defines="recognizable divisor"}

Fix the lattice-polarized K3 moduli problem and a canonical polarizing-divisor choice, given as a rational section of the appropriate relative linear-system bundle; let $U$ be its regular locus. It is *recognizable* if every quasipolarized Kulikov central surface $X_0$ of Type I, II or III has a divisor $R_0\subset X_0$ such that, for every smoothing with punctured base in $U$, the flat limit of the chosen divisors belongs to the $\operatorname{Aut}^0(X_0)$-orbit of $R_0$ [@AE23, Definitions 6.1--6.2, p. 15]. The automorphism group here belongs to the whole central surface, not independently to its normalization components. This is a quantified smoothing-independence property of the chosen divisor, not just extension along one family.
:::

::: {.theorem #thm:recognizable-semitoroidal}

For the lattice-polarized K3 moduli problem and canonical divisor of @def:recognizable-divisor, if $R$ is recognizable, there is a unique admissible semifan system $\mathfrak F_R$ for which $F^{\mathfrak F_R}\to\overline F^{R}$ is the normalization of the coarse KSBA closure defined in [@AE23, Definition 6.11; Theorem 9.1, p. 28]. The quotient group and canonical divisor are part of this fixed moduli problem.
:::

::: {.proof}

This is [@AE23, Theorem 9.1], applied with the divisor and lattice-polarization hypotheses above.
:::

::: {.theorem #thm:semifan-stratum title="Recovering maximal cones from the stable combinatorial type"}

In @thm:recognizable-semitoroidal, let $\mathbb S_R$ be the stable-combinatorial-type function on integral monodromy invariants at the cusps. It is constant on the integral relative interior of each semifan cone, and scaling a monodromy invariant does not change the combinatorial type. The maximal cones of $\mathfrak F_R$ are precisely the top-dimensional convex cones maximal for the property that their integral interior points have one value of $\mathbb S_R$ [@AE23, Corollaries 8.13 and 9.2; Theorem 9.3, p. 29].

The function from arithmetic orbits of cones to stable combinatorial types need not be injective. A whole level set of $\mathbb S_R$ need not be one cone; distinct strata can be separated by normalization. The theorem determines maximal convex constancy regions, with their faces subsequently supplied by the semifan. It does not identify every pair with the same monodromy or combinatorial type: component periods and gluing parameters remain part of its moduli stratum.
:::

::: {.proof}

Corollary 8.13 supplies the dependence on the projective monodromy invariant, Corollary 9.2 supplies constancy on strata, and Theorem 9.3 supplies the stated maximal-convex-cone criterion. The paragraph immediately preceding that theorem explicitly allows noninjectivity of the stratum function. Arithmetic equivariance is part of the fixed moduli problem and its admissible semifan, not a new identification with an arbitrary full orthogonal group.
:::

::: {.example #ex:recognizable-divisors}

Two basic examples of recognizable divisors:

1. The **rational curve divisor** $R_{\rcop} = \Sum R_i$ (the sum of rational curves in $|L|$ on the generic surface, as in [@AE23, Def. 10.3], with the special-fibre multiplicities of [@AE23, Def. 10.6]), recognizable for all $d$ [@AE23]. The assertion is also readable in a deposited source: [@AE23a] states that $R_{\rcop}$ "was proven to be recognizable in" [@AE23], and gives $R_{\rcop}\in|n_dL|$.

2. The **ramification divisor** $R_\iota$ of a nonsymplectic involution.

:::

::: {.lemma #lem:unigonal-hyperplane-fan title="The semifan on the unigonal hyperplane, for every $d$"}

Let $\eta$ be the $0$-cusp of $F_{2d}$ with $p_*(\delta)=1$, with $t^\perp=\langle-2d\rangle^\perp=U\oplus E_8(-1)^{\oplus2}$ as in @lem:unigonal-restriction, and let $P\subset t^\perp$ be the chamber of the Coxeter fan of $t^\perp$. Then the restriction of $\mcf_{R_{\rcop},\eta}$ to $t^\perp$ is the fan of [@ABE22, §4C, printed p. 14]: it cuts $P$ by the four hyperplanes $\beta_L^\perp$, $\gamma_L^\perp$, $\beta_R^\perp$, $\gamma_R^\perp$ into nine cones (@def:closed-cone) $\sigma_{LR}$, of which $\sigma_{22}$ is one, and every one of the nine is a cone of $\mcf_{R_{\rcop},\eta}$. In particular the restriction **does not depend on $d$**: the same nine-cone fan occurs on the unigonal hyperplane at the unigonal cusp of every $F_{2d}$, because that hyperplane is $U\oplus E_8(-1)^{\oplus2}$ for every $d$ and the four cutting classes are classes of it.
:::

::: {.proof}

By @lem:unigonal-restriction(iii) the restricted fan is the fan of [@ABE22, §4C, printed p. 14], which cuts the Coxeter chamber $P$ of $U\oplus E_8(-1)^{\oplus2}$ by the four hyperplanes $\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp$ into the nine cones $\sigma_{LR}$; $\sigma_{22}$ is the one used in @lem:rcop-refinement-criterion, whose facets (@def:facet-maximal-face) lie on $\gamma_L^\perp$ and $\beta_L^\perp$. By @lem:unigonal-restriction(iv) each of the nine is a cone of $\mcf_{R_{\rcop},\eta}$ and not a slice. For the independence of $d$: $\bar T=\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ at every such cusp (@lem:cusp-lattice-p-greater-one with $k=d$), so $t^\perp=U\oplus E_8(-1)^{\oplus2}$ independently of $d$, and $\beta_L,\gamma_L,\beta_R,\gamma_R$ are classes of that summand [@ABE22, §4C, printed p. 14]; a fan defined by classes of $t^\perp$ and by the Coxeter chamber of $t^\perp$ is the same fan for every $d$.
:::

::: {.lemma #lem:unigonal-restriction title="What the restriction theorem gives at the cusp with $p_*=1$"}

Let $\eta$ be the $0$-cusp of $F_{2d}$ with $p_*(\delta)=1$, so that $k=d$ (@lem:cusp-census), with boundary lattice $\bar T=\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ and $t$ a generator of the $\langle-2d\rangle$ summand, $t^2=-2d$. Then: (i) the restriction of $\mcf_{R_{\rcop},\eta}$ to $t^\perp$ is a **fan**; (ii) $t^\perp\cap C^+$ is a union of cones (@def:closed-cone) of $\mcf_{R_{\rcop},\eta}$; (iii) that fan is the fan of [@ABE22, §4C, printed p. 14]; and (iv) each maximal cone (@def:maximal-cone-of-fan) of it is itself a cone of $\mcf_{R_{\rcop},\eta}$, not only a slice of a $19$-dimensional one. All four are [@AE23, Thm. 10.16, printed p. 38] with its proof.
:::

::: {.proof}

The cusp with $p_*(\delta)=1$ is the one the unigonal locus meets (@lem:unigonal-locus-cusp-support), and its boundary lattice is $\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $k=d$ (@lem:cusp-lattice-p-greater-one). [@AE23, Thm. 10.16, printed p. 38] states that the restriction of $\mcf_{R_{\rcop}}$ to $\langle-2d\rangle^\perp$ is a fan and that $\langle-2d\rangle^\perp\cap C_\delta^+$ is a union of cones of $\mcf_{R_{\rcop}}$, which are (i) and (ii) for $t^\perp=\langle-2d\rangle^\perp$; its proof identifies that restriction with the fan of [@ABE22, §4C, printed p. 14], which is (iii), and shows that each of its maximal cones is a cone of $\mcf_{R_{\rcop}}$ rather than only a slice, which is (iv).
:::

::: {.lemma #lem:f2-argument-does-not-transfer title="The $F_2$ determination does not transfer to the cusps with $p_*>1$ and $k=1$"}

Let $\eta$ be a $0$-cusp of $F_{N^2}$ with $N\ge2$ whose class $\{\pm q\}$ is a unit modulo $N$, so that $p_*(\delta)>1$ and $k=d/p_*^2=1$ (@lem:cusp-census). Then: (1) the boundary lattice of $\eta$ is $\langle-2\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, the lattice of the $F_2$ cusp, and its Coxeter fan is the printed fan of twenty-four $(-2)$-roots [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22]; and (2) the unigonal locus meets only the $0$-cusp with $p_*=1$ (@lem:unigonal-locus-cusp-support), so [@AE23, Thm. 10.16, printed p. 38], whose assertion is a restriction to $\langle-2d\rangle^\perp$ on the unigonal locus, yields nothing at $\eta$. Consequently the argument of @lem:f2-cusp-is-the-refinement-case **does not transfer**: no analogue of the nine-cone fan is recorded on the unigonal hyperplane of $\bar T$ at such a cusp, and no cone (@def:closed-cone) of $\mcf_{R_{\rcop},\eta}$ is recorded there in the sources (@def:globular-boundary) read.
:::

::: {.proof}

Assertion (1) is @lem:cusp-lattice-p-greater-one at $k=1$ together with @lem:k-one-two-sharp's identification of the cusp family. For (2), [@AE23, Thm. 10.16, printed p. 38] restricts $\mcf_{R_{\rcop}}$ to $\langle-2d\rangle^\perp$ and identifies it with the fan of [@ABE22, §4C, printed p. 14]; its proof uses the unigonal locus, a family of elliptic K3 surfaces with $L=s+(d+1)f$, and @lem:unigonal-locus-cusp-support records from the same proof that this locus meets only the $p_*=1$ cusp. At $\eta$ the two lattices agree but the restricting family is absent, so the theorem's hypothesis does not hold there and its conclusion is unavailable — the coincidence of boundary lattices transfers nothing by itself.
:::

::: {.lemma #lem:f2-cusp-is-the-refinement-case title="The unigonal trace of the rational-curve semifan strictly refines its Coxeter chamber"}

At the unique $0$-cusp of $F_2$, write $K=\ZZ t\perp M$, where $t^2=-2$ and $M=U\oplus E_8(-1)^{\oplus2}$, with $E_8(-1)$ denoting the negative definite $E_8$ lattice in this formula. The restriction of $\mathfrak F_{R_{\mathrm{rc}},\eta}$ to the unigonal hyperplane $t^\perp=M_\RR$ is the elliptic rational-curve fan of [@ABE22, §4C, p. 14], subdividing its Coxeter chamber into nine cones. These maximal cones of the restricted fan are actual cones of the ambient rational-curve semifan, as in the proof of [@AE23, Theorem 10.16, pp. 37--38].

This proves a strict refinement **on the unigonal hyperplane**. It does not classify the whole $F_2$ semifan off that hyperplane, and $F_2$ is a degree-two K3 moduli space, not a Coble moduli space.
:::

::: {.proof}

The cited restriction theorem identifies the fan with the nine-cone decomposition of [@ABE22]. The ambient Coxeter decomposition restricts to the Coxeter decomposition of $M$: if $r=at+w$ has square $-2$, then $w^2=2a^2-2$. For $a\ne0$ and $w\ne0$, $w^2\ge0$, so $w^\perp$ contains no positive vector in the Lorentzian space $M_\RR$. For $a=0$ one obtains an $M$-root mirror; for $w=0$ one obtains $r=\pm t$. Thus there are no additional ambient $(-2)$ mirrors cutting the interior of an $M$-chamber. The nine proper subcones strictly refine that chamber. @lem:rcop-refinement-criterion gives the resulting failure of global coarsening.
:::

::: {.lemma #lem:semifan-determined-on-one-chamber title="Whole-cone orbit representatives meeting a Coxeter chamber"}

Let $\Sigma$ be a semifan invariant under a reflection group $W$, with $C^+=\bigcup_{w\in W}w\mathfrak C$. Then
$$
\Sigma=\{w\tau:w\in W,\ \tau\in\Sigma,\ \operatorname{relint}(\tau)\cap\mathfrak C\ne\varnothing\}.
$$
Thus the **whole cones** whose relative interiors meet the closed chamber give orbit representatives. Their intersections $\tau\cap\mathfrak C$ alone need not determine how cones continue across its walls.

At a degree-$2d$ K3 cusp this applies to $\Sigma=\mathfrak F_{R_{\mathrm{rc}},\eta}$ and $W=W_2(K)$, by @lem:minus-two-reflections-lift. Finitely many arithmetic orbits do not imply finitely many $W$-orbits without an additional argument. Finite index of $W$ in the actual arithmetic cusp image is a sufficient extra hypothesis.
:::

::: {.proof}

For $\tau\in\Sigma$, choose $x\in\operatorname{relint}\tau$ and $w\in W$ with $w^{-1}x\in\mathfrak C$. Invariance gives $w^{-1}\tau\in\Sigma$ and proves the formula. The zero cone is immediate. If the cusp image has finitely many cone orbits and $W$ has finite index in it, each such orbit splits into finitely many $W$-orbits.

For the distinction between whole cones and their intersections, take a reflection chamber that is one half of a cone cut by a single mirror. The two-half-cone fan and the one-cone coarsening have the same trace on that chamber, but different continuation across its wall. The same ambiguity occurs when irrelevant walls are erased.
:::

::: {.remark #rmk:coarsening-is-one-half title="The coarsening hypothesis and the scope of the examples"}

Coarsening and refinement are separate comparisons; neither holds for arbitrary pairs of decompositions. The Coble programme asks whether its geometrically constructed semifans are refinements or coarsenings of the appropriate Coxeter decompositions. The degree-two K3 example in @lem:f2-cusp-is-the-refinement-case supplies no Coble counterexample, and refinement on one hyperplane supplies no full ambient refinement theorem.

The failure of coarsening in @lem:rcop-refinement-criterion is an unconditional conclusion about the recognizable rational-curve divisor on $F_2$. It is not itself conditional on assuming coarsening. By contrast, the wall obstruction and generalized-unigonal constraints use their explicitly stated coarsening and restriction hypotheses. Identifying a stable-pair semifan with a generalized Coxeter construction requires the actual group action and wall-merging rule of the next theorem.

Coarsening alone, without that equivariance, is insufficient even combinatorially. In the two-reflection example of @def:generalized-coxeter-semifan, merge the two chambers with $y\ge0$ but leave the two with $y\le0$ separate. This is a convex cone decomposition coarsening the four-chamber decomposition, but it is not invariant under $y\mapsto-y$ and is not the collection of $W$-translates of one $L_J$.
:::

::: {.theorem #thm:semifan-recognizable-divisor title="The generalized Coxeter form under a specified equivariant wall-merging rule"}

Fix the moduli problem of @thm:recognizable-semitoroidal, its arithmetic group $\Gamma\leq O^+(T)$ and an isotropic cusp $\eta=\ZZ\delta$. Write
$$
K=\delta^\perp/\ZZ\delta,\qquad
\Gamma_\eta^{\mathrm{lin}}=
\operatorname{im}\bigl(\operatorname{Stab}_{\Gamma}(\delta)\to O^+(K)\bigr).
$$
The vector stabilizer fixes the positive ray; if one starts with a line stabilizer, the induced positive-cone action includes the corresponding sign convention. This image, rather than all of $O(K)$ by definition, acts on the cusp semifan.

For a primitive pointwise-fixed polarization lattice $M\subset\Lambda_{K3}$, the period group is the restriction image of its stabilizer in $O(\Lambda_{K3})$ preserving the chosen domain component. It is $\widetilde O^+(T)$ for $T=M^\perp$ in this convention: unimodular gluing forces the action on $A_T$ to match the identity on $A_M$, and conversely a discriminant-trivial isometry extends by the identity on $M$. Other marking or numerical-polarization functors require their own group comparison.

Let $W\leq O^+(K)$ be the specified integral reflection group with simple roots $(r_i)_{i\in V}$ and chamber $\mathfrak C$, whose Coxeter semifan has support $C^+$. Assume that $\Sigma=\mathfrak F_{R,\eta}$ is $W$-invariant; containment $W\subseteq\Gamma_\eta^{\mathrm{lin}}$ is sufficient, but must be proved. Assume:

- **(W)** $\Sigma$ coarsens that Coxeter semifan;
- for a fixed subset $J\subseteq V$, the adjacent chambers $w\mathfrak C$ and $ws_j\mathfrak C$ belong to the same maximal cone of $\Sigma$ exactly when $j\in J$, for every $w\in W$.

Put $I=V\setminus J$, $W_J=\langle s_j:j\in J\rangle$ and $L_J=\bigcup_{h\in W_J}h\mathfrak C$. Then:

1. The maximal cones of $\Sigma$ are $wL_J$; all other cones are their actual faces. The map on a Coxeter face $F$ is $F\mapsto\tau(F)$ from @def:generalized-coxeter-semifan, not a rule retaining all undeleted faces unchanged.
2. One has
   $$
   L_J=C^+\cap\bigcap_{i\in I,\ h\in W_J}
      \{x:(x,h r_i)\ge0\},
   \qquad \operatorname{Stab}_W(L_J)=W_J.
   $$
   In particular $L_J$ is convex and locally polyhedral inside $C$. The **collection** $\{wL_J\}$ has support $C^+$; an individual $L_J$ need not have that support.
3. For each Coxeter cone $F$, $\tau(F)$ is the unique coarse cone containing its relative interior. In the published elliptic/parabolic diagram description its type is computed by the relevant-content rule of @def:generalized-coxeter-semifan. Equality of abstract diagram labels is not an equality of embedded cones or arithmetic orbits without the corresponding group identification.
4. The fan criterion is @prop:generalized-coxeter-semifan-is-fan. In particular rational polyhedral Coxeter cones and finite $W_J$ suffice, while the exact criterion quoted from [@AE22] concerns its specified ramification systems.
:::

::: {.proof}

Inside a maximal convex cone of $\Sigma$, two chamber interior points can be joined by a generic piecewise-linear path meeting only finitely many mirrors and avoiding codimension-two faces. Local finiteness inside $C$ gives a gallery through chambers in the same maximal cone. By the assumed wall rule this gallery uses precisely the generators $s_j$ with $j\in J$. Its chamber set is therefore a left coset $wW_J$. Conversely every such gallery remains in the same maximal cone. Taking closures proves (1), including the boundary faces. The case in which the entire chamber support is one cone is included.

The half-space and stabilizer formulas are [@AET23, Proposition 4.17(1)--(3), pp. 26--27], under the discrete integral reflection/chamber hypotheses stated here. Their support assertion concerns the semifan, not its single distinguished cone. Part (3) follows from the face partition of the coarsening; its diagram-type description is [@AE22, Definition 9.3, p. 53]. Part (4) follows from @prop:generalized-coxeter-semifan-is-fan. Recognizability supplies the stable-pair semifan, but it does not supply the additional group and wall hypotheses.
:::

::: {.proposition #prop:semifan-coarsening-extension title="Coarsening and extension of the stable-pair classifying map"}

Let $F_S$ be a type IV moduli quotient of lattice-polarized K3 surfaces, $R$ a recognizable divisor for which [@AE23, Thm. 9.1] applies, and $\mcf_R$ its collection of semifans. Write $Y_R$ for the coarse KSBA compactification, whose normalization is $\overline F^{\mcf_R}$. Suppose the Coxeter fans form an admissible collection $\mcf^{\mathrm{cox}}$.

The following are equivalent.

1. At every $0$-cusp, $\mcf^{\mathrm{cox}}$ refines $\mcf_R$.
2. The identity on $F_S$ extends to a morphism $\overline F^{\mcf^{\mathrm{cox}}}\to\overline F^{\mcf_R}$ over the Baily--Borel compactification.
3. The classifying map for the pairs $(X,\eps R)$ extends to a morphism $\overline F^{\mcf^{\mathrm{cox}}}\to Y_R$.

In particular, failure of the coarsening at even one $0$-cusp rules out an extension of the family of stable pairs over the Coxeter toroidal compactification. The converse assertion about existence of a family on the coarse space is not part of the equivalence.

:::

::: {.proof}

The normalization statement is [@AE23, Thm. 9.1], and the normalized space maps to the Baily--Borel compactification by its semitoroidal construction.

(1) implies (2) by [@AE23, Thm. 5.13], and (2) implies (3) by composition with the normalization map.

For (3) implies (2), the classifying map is dominant, since it is the identity on the dense common moduli open set. The toroidal compactification is normal. The universal property of normalization therefore factors the morphism uniquely through $\overline F^{\mcf_R}$. The two resulting maps to the Baily--Borel compactification agree on $F_S$, so agree everywhere by separatedness.

For (2) implies (1), apply the proof of [@AE23, Thm. 5.14] to the specified morphism from the toroidal compactification for $\mcf^{\mathrm{cox}}$. In that proof the semifan of the normal target is constructed by merging maximal cones of the given source fan along the codimension-one faces whose corresponding boundary curves are contracted; it is a coarsening of the given fan. The uniqueness of the semifan for the normalization of $Y_R$ in [@AE23, Thm. 9.1] identifies that coarsening with $\mcf_R$. This argument uses the given source fan, not merely the existence of some toroidal compactification dominating $Y_R$.

An extending stable family would induce the morphism of item 3 by composition of its map to the stack of stable pairs with the coarse moduli morphism. Consequently failure of item 1 at one cusp precludes such a family. No fine moduli property of $Y_R$ is needed for this implication. Existence of the coarse morphism alone does not supply a lift to the stack and hence does not prove existence of a universal family on the coarse space. Nor does flatness by itself imply local constancy of the combinatorial type of stable fibres.

:::

::: {.proposition #prop:semifan-coarsening-fails title="(W) is not automatic: the rational-curve divisor on the elliptic locus"}

Let $F$ be the moduli space of elliptic K3 surfaces with section $s$ and singular fibers (@def:fiber-cofiber) $f_1,\dots,f_{24}$, and let $R=s+m\sum_{i=1}^{24}f_i$ with $m\ge1$. Then the semifan (@def:semitoroidal-compactification) of the stable-pair compactification of $F$ for the divisor $R$ is the rational-curve fan $\mcf_{\mathrm{rc}}$ of [@ABE22, §4C, printed p. 14], and $\mcf_{\mathrm{rc}}$ does not coarsen the Coxeter semifan (@def:coxeter-semifan): it subdivides each chamber (@def:coxeter-semifan) of $\mcf^{\mathrm{cox}}$ by the four hyperplanes $\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp$ into nine cones (@def:closed-cone), and none of the four is the mirror (@not:hyperbolic-polytope-setting) of a root.

On a surface of $F$ the rational curves of $|L|$ specialize to $s+(d+1)f$, so the rational-curve divisor of $F_{2d}$ restricts on this locus to $n_d\bigl(s+\frac{d+1}{24}\sum_i f_i\bigr)$, proportional to $R$ [@ABE22, Intro.].
:::

::: {.proof}

The semifan is $\mcf_{\mathrm{rc}}$ by [@ABE22, Intro., Thm. 1.2], which states that the normalization of the stable-pair compactification for $R$ is the toroidal compactification (@def:toroidal-compactification) associated to "a subdivision of the Coxeter chamber into $9$ sub-chambers". The construction is [@ABE22, §4C, printed p. 14]: $\mcf_{\mathrm{rc}}$ is obtained "by subdividing the chamber $P$ by the hyperplanes $\beta_L^\perp$, $\gamma_L^\perp$, $\beta_R^\perp$, $\gamma_R^\perp$ into $3\cdot3=9$ maximal-dimensional subcones", where
$$
\beta_L=\alpha_3+2\alpha_2-\alpha_1,\qquad \gamma_L=\alpha_3-\alpha_1,\qquad
\beta_R=\alpha_{17}+2\alpha_{18}-\alpha_{19},\qquad \gamma_R=\alpha_{17}-\alpha_{19},
$$
and the simple roots satisfy $\alpha_i^2=-2$ and $\alpha_i\cdot\alpha_j\in\{0,1\}$ for $i\ne j$, with $\alpha_1$ pendant at $\alpha_4$ and $\alpha_2,\dots,\alpha_{18}$ a chain in the diagram of [@ABE22, Fig. 1, printed p. 12], so that $\alpha_1\cdot\alpha_2=\alpha_1\cdot\alpha_3=0$ and $\alpha_2\cdot\alpha_3=1$. Hence
$$
\gamma_L^2=-4-2\,\alpha_1\cdot\alpha_3=-4,\qquad
\beta_L^2=-12+4\,\alpha_2\cdot\alpha_3-2\,\alpha_1\cdot\alpha_3-4\,\alpha_1\cdot\alpha_2=-8,
$$
as [@ABE22, §4C, printed p. 14] prints them, and by the symmetry exchanging the two ends of the diagram $\gamma_R^2=-4$ and $\beta_R^2=-8$. The vectors $(1,2,-1)$ and $(1,-1)$ in the simple roots are primitive (@def:primitive-embedding), and a primitive integral vector proportional to a root has square $-2$; so none of the four is a multiple of a root and their mirrors are not mirrors of roots. The four hyperplanes cut the interior of the chamber, so $\mcf_{\mathrm{rc}}$ strictly refines $\mcf^{\mathrm{cox}}$ and (W) fails.

The proportionality is [@ABE22, Intro.]: "each curve $C_i$ specializes to a sum of the section $s$ and $d+1$ singular fibers", so $R\equiv n_d\bigl(s+\frac{d+1}{24}\sum_i f_i\bigr)$, "which is proportional to $s+m\sum_{i=1}^{24}f_i$".
:::

::: {.proposition #prop:recognizability-restricts title="Recognizability under a specified lattice-polarization restriction"}

Let $S\subseteq S'\subset\Lambda_{K3}$ be the primitive polarization lattices of [@AE23, Proposition 9.4], retaining the same polarizing class and canonical divisor. Then the restriction of a recognizable divisor for $F_S$ to $F_{S'}$ is recognizable, and its semifan is the restriction to the corresponding cusp subspaces. Use the natural map of the specified moduli stacks; it need not be a literal inclusion of unmarked objects.
:::

::: {.proof}

Every $S'$-quasipolarized Kulikov smoothing is an $S$-quasipolarized one after restriction of the marking. The same whole central surface and divisor satisfy the quantified flat-limit condition, with the same $\operatorname{Aut}^0(X_0)$ action. The assertion for the semifans is [@AE23, Proposition 9.4, pp. 29--30].
:::

::: {.remark #rmk:recognizable-gap title="Recognizability of the elliptic section-and-fibre divisor"}

Let $F_U$ be the moduli of elliptic K3 surfaces with section, and let
$$D_m=s+m\sum_{i=1}^{24}f_i,\qquad m\in\ZZ_{\ge1},$$
where singular fibres are counted with their discriminant multiplicities. The section and fibre satisfy $s^2=-2$, $s\cdot f=1$, $f^2=0$, and span $U$ of rank two; no extra rank-one summand is required.

This divisor is recognizable. Set $d=24m-1$ and $L=s+(d+1)f$. Then $L$ is primitive with $L^2=2d$ and is big and nef on the $U$-quasipolarized locus; it is ample after the usual ADE contraction. The inclusion $\ZZ L\subset U$ is primitive. On that locus [@AE23, Proposition 10.10, p. 35] gives an equality of canonical divisors
$$R_{\mathrm{rc}}|_{F_U}=n_d\left(s+\frac{d+1}{24}\sum_i f_i\right)=n_dD_m.$$
By Theorem 10.11 and Proposition 9.4 of the same paper, the left-hand divisor is recognizable. Taking the closure of a relative divisor and its flat limit commutes with multiplying all divisor multiplicities by the fixed positive integer $n_d$. Equality of the limits after an automorphism is likewise equivalent before and after this multiplication. The recognizability condition therefore holds for $D_m$.

Thus the earlier claim that recognizability is unknown for this stated ABE divisor is incorrect. Its nine-cone fan is already the comparison of [@ABE22, Theorem 1.2 and §4C]. For other coefficients, numerical proportionality alone is not a proof that two pair compactifications coincide. In particular at the degree-two unigonal locus the coefficient is $1/12$, not an arbitrary integer $m$. The identification used in @lem:rcop-refinement-criterion comes from [@AE23, Theorem 10.16 and its proof, pp. 37--38], which compares the stratum functions for that coefficient. It gives the actual rational-curve semifan on the unigonal hyperplane without a new Vinberg enumeration.
:::

::: {.remark #rmk:rcop-split-computation title="What the recorded chamber computations decide"}

The archived scripts and transcripts named `coble_679-rcop-split`, `coble_679-rcop-chamber`, and their bounded variants record particular attempts to enumerate a reflection chamber. They do not compute stable limits of the rational-curve divisor and do not determine its semifan. At the $F_2$ cusp the complete Coxeter chamber is already published, and @thm:cone-inventory-printed records it; @lem:rcop-refinement-criterion settles failure of coarsening by the published unigonal restriction.

For other degrees a chamber calculation is useful only as input to a specified geometric constancy or wall-crossing theorem. The historical time limits do not establish absence of a chamber or absence of a current software operation. The unresolved target is the rational-curve stable-limit decomposition in @qst:recognizable-semifan, with the complete geometric input described next.
:::

::: {.remark #rmk:missing-stable-limit title="The stable-limit operation required by the original computation target"}

For a fixed degree-$2d$ moduli problem and its canonical rational-curve divisor, the desired operation must take the actual cusp lattice and integral monodromy invariant $\lambda$, together with the marking, divisor/mirror and component data required by the realization theorem. A Coxeter cone is not equivalent input unless stable-type constancy on that entire cone has first been proved; the rational-curve example above shows why that cannot be assumed.

The required output is the stable combinatorial type, including the component and conductor incidence, genera, limiting-divisor multiplicities and contraction, with a proof that the supplied inputs determine that type. A reconstruction of an actual stable pair additionally retains its periods and gluing parameters. The implementation must carry out the Kulikov/divisor/dlt construction or invoke a fully applicable theorem establishing that output. A finite wall list by itself does not do so.

The original public-operation target and worked-example requirement are retained: reproduce the eighteen-component degeneration of [@AET23, Example 7.4, p. 48] with its actual ramification divisor, and implement the intended rational-curve operation with its own geometric proof. The AET ramification example is a validation case for that published divisor, not a theorem for $R_{\mathrm{rc}}$. The source mechanisms are [@AET23, Theorem 7.5; @AE22, §§8--9; @ABE22, §§7B,7G], with each divisor and realization hypothesis checked. The prior interface specification is in `computations/lattice-interface-contract/specification/test_stable_limit_workflow_interfaces.py`; its use must respect this distinction between a cone census and the stable-limit construction.
:::

::: {.theorem #thm:cone-inventory-printed title="The cones of the Coxeter semifan at the $F_2$ cusp, from the printed diagram"}

Let $N=U\oplus E_8(-1)^{\oplus2}\oplus A_1(-1)$ be the boundary lattice of the $0$-cusp of $F_2$ and $\Gamma$ its Coxeter diagram (@def:coxeter-diagram), with vertex set the $24$ roots $r_0,\dots,r_{23}$. Then the cones (@def:closed-cone) of the Coxeter semifan (@def:coxeter-semifan) $\mcf^{\mathrm{cox}}$ at that cusp are described as follows, all of it printed:

1. the faces of the fundamental chamber (@not:reflective-fundamental-polytope) $\mathcal K$ correspond, order-reversing, to the elliptic and maximal parabolic subdiagrams (@def:parabolic-subdiagram) $G\subseteq\Gamma$, by $F\mapsto\{i: F\subset r_i^\perp\}$ and $G\mapsto\bigcap_{i\in G}r_i^\perp$, the chamber itself corresponding to $G=\emptyset$;
2. the Type III cones meeting the interior of the positive cone and of dimension $d>0$ correspond to the elliptic subdiagrams (@def:elliptic-subdiagram) of rank $r=19-d$, which are the disjoint unions of Dynkin diagrams $G_i$ of ADE type with $\sum_i|G_i|=r$;
3. the Type II rays $\RR_{\ge0}v$ with $v^2=0$ correspond to the maximal parabolic subdiagrams, the disjoint unions of affine Dynkin diagrams $\widehat G_i$ with $\sum_i|G_i|=17$;
4. modulo $W(N)$ the cones are in bijection with the faces of $\mathcal K$, and modulo $O^+(N)=S_3\ltimes W(N)$ with the elliptic and maximal parabolic subdiagrams modulo $S_3$; the maximal parabolic (@def:parabolic-subdiagram) ones number $4$ modulo $S_3$, "illustrated on the right in Fig. 1".
:::

::: {.proof}

This is [@AET23, Definition 4.2, Theorem 4.3, Lemma 4.4 and Lemma 4.5, printed p. 22], with the diagram $\Gamma$ and the four maximal parabolic subdiagrams printed in [@AET23, Fig. 1, printed p. 22]: the subdiagrams (@def:coxeter-subdiagram) drawn there are $A_{17}$, $A_{17}^-$, $D_{10}E_7$, $E_8^2A_1$ and $D_{16}A_1$, five names for the four classes of the lemma. Two checks on that list, both internal to this chapter: each name meets the vertex count of part (3) above, $17$, $10+7$, $8+8+1$ and $16+1$ vertices respectively; and the four classes are the root-lattice labels $A_{17}$, $D_{10}\oplus E_7$, $E_8^2\oplus A_1$ and $D_{16}\oplus A_1$ of the four $1$-cusp curves of this chapter's opening paragraph, which is what the correspondence between $1$-cusps and maximal parabolic subdiagrams gives. The same lattice appears in [@AE22, §10, printed p. 57] as $T=(19,1,1)\cong N$, and its Vinberg diagram is the one printed in the second panel of [@AE22, Fig. 4, printed p. 57], attributed there to Vinberg--Kaplinskaja and to Kondo; that attribution is quoted, and neither of the two papers is deposited among the sources (@def:globular-boundary) of this repository, so neither is cited by its own pagination.

The reading for the issue: this is the whole cone inventory at the cusp where the library's walk does not terminate, obtained from the source at no computational cost, and it is the fan that the semifan (@def:semitoroidal-compactification) of $R_{\rcop}$ is compared against in the lemma that follows. That comparison does not go through the diagram: there is no relevant set $J\subseteq V$ for $R_{\rcop}$ at this cusp, because the semifan does not coarsen the Coxeter fan there at all.
:::

::: {.remark #rmk:cone-inventory}

The step after the chamber — the inventory of the cones the semifan would coarsen — has been attempted once, at the one cusp where the chamber is computed at all. [@ABE22, Cor. 4.3, §4A, printed p. 13] prints the counts of this fan: "In $\mcf^{\mathrm{cox}}/W$ there are $2\cdot 9+1=19$ facets and $9^2+1=82$ rays. In $\mcf^{\mathrm{cox}}/\Gamma$ there are $9+1=10$ facets and $\frac{9\cdot 10}{2}+1=46$ rays."

The chamber the library computes has $19$ walls, which is the facet count. The orbit count it returns for the family of maximal parabolic subdiagrams with one affine component is $10$; the call's own definition is the orbit set of the diagram's automorphism group $\Aut G$ acting on that family, not of the reflection group $W$, so it is neither the $82$ nor the $46$ above and no cone count is asserted here. The enumeration of maximal elliptic subdiagrams did not finish in $600$ seconds, and the run was cut by its outer bound inside the next enumeration, the script's own alarm not interrupting it; the record ends there (`computations/reports/coble_679-elliptic-cone-inventory-run.txt`).
:::

::: {.corollary #cor:semifan-computed-cases title="Published ramification coarsenings and their actual divisors"}

The generalized Coxeter identification, including the necessary group and relevance data, is established in the following cases:

1. For two-elementary K3 moduli with a fixed component $C_g$ of genus $g\ge2$, excluding the exceptional fixed-locus case $(10,8,0)$, [@AE22, Definition 9.5 and Theorem 9.10, pp. 54,56] gives the normalized KSBA compactification of $(X,\epsilon C_g)$. In the initial mirror diagram the relevant vertices are those on the $2\bar k$-cycle; under the specified mirror moves relevance is inherited from those relevant vertices, rather than from every vertex of the initial diagram. This includes the hyperelliptic quartic problem.
2. For degree-two K3 surfaces and their ramification divisor $R\in|3L|$, the relevant vertices are $0,\ldots,17$ and the irrelevant vertices $18,\ldots,23$ of the twenty-four-root diagram. The normalization and Coxeter refinement are [@AET23, Theorem 1.2, p. 3; §4D and Theorem 8.2].
3. For degree-two numerical Enriques polarizations and their canonical ramification divisor, the five folded generalized semifans are [@AEGS25, Definition 5.4 and Lemma 5.5, p. 611]. Their identification with the normalized KSBA closure is Theorem 5.9, pp. 611--612. Relevance comes from the boundary vertices of the corresponding square or triangle and their specified foldings.
:::

::: {.proof}

Each cited theorem identifies its explicitly constructed semifan with the normalization for the stated divisor. In the K3 involution cases, the ramification semifan coarsens the $(-2)$ reflection semifan, which in turn coarsens the full reflection semifan [@AE22, proof of Theorem 9.10]. The degree-two K3 and Enriques statements give the indicated generalized constructions directly. The families and quotient descent are supplied in the cited moduli-stack constructions; a coarse morphism alone does not produce a universal family on a coarse space. None of these applications identifies the entire fixed locus with the fixed positive-genus component or transfers that component's theorem to the rational Coble ramification curve.
:::

::: {.remark #rmk:semifan-not-a-fan}

For the ramification systems of [@AE22], Remark 9.11, p. 57 gives the joint finite-covolume/finite-irrelevant-subgroup criterion. For the Enriques systems, the semifans are fans at $0$-cusps $2$ and $4$, and are not fans at $1$, $3$ and $5$ [@AEGS25, Lemma 5.6, p. 611]. The failure is rational polyhedrality of the relevant generalized cones, not local finiteness inside the positive cone.
:::

::: {.example #ex:elliptic-k3-divisor-fans title="Two polarizing divisors on elliptic K3 surfaces"}

For elliptic K3 surfaces with section and singular fibres counted with multiplicity, the section-and-fibre divisor $D_m$ of @rmk:recognizable-gap gives the nine-cone subdivision of each Coxeter chamber [@ABE22, Theorem 1.2 and §4C]. For the image of the trisection of nonzero two-torsion after the specified section contraction, the corresponding chamber is a union of four Coxeter chambers [@ABE22, Theorem 1.1 and §3]. These are different canonical divisor problems and give opposite comparisons with the reflection decomposition.
:::

::: {.remark #rmk:two-questions-are-one title="Known examples and the remaining rational-curve computation"}

The preceding examples do not exhaust recognizable divisors. The source results used here establish the fixed-component cases under their genus hypotheses, the canonical rational-curve divisor in every positive degree, and the elliptic restriction and rescaling proved in @rmk:recognizable-gap. For the remaining two-elementary fixed-locus cases the genus-at-least-two theorem does not apply: rational fixed components have square $-2$ by adjunction, while elliptic components have square $0$, and some cases have empty fixed locus. These facts do not preclude a different chosen polarizing divisor.

For $R_{\mathrm{rc}}$ on $F_2$, @lem:rcop-refinement-criterion disproves global coarsening, but determines only the specified unigonal trace. Thus the full ambient rational-curve semifan is still a target even in degree two, as are the other cusp systems in higher degree. The Coble divisor and its semifan remain separate geometric construction and comparison questions.
:::

::: {.lemma #lem:rcop-refinement-criterion title="The rational-curve divisor does not coarsen the Coxeter semifan at the $F_2$ cusp"}

Let $d=1$ and let $\eta$ be the unique $0$-cusp of $F_2$, with boundary lattice $N=U\oplus E_8(-1)^{\oplus2}\oplus A_1(-1)$ and Coxeter diagram of twenty-four roots as in [@AET23, Def. 4.1] and @thm:cone-inventory-printed. Then the rational-curve divisor $R_{\rcop}$ has a cone of $\mcf_{R_{\rcop},\eta}$ that is not a union of cones of $\mcf^{\mathrm{cox}}$. Consequently the classifying map of the pairs $(X,\eps R_{\rcop})$ does not extend over the Coxeter toroidal compactification, and neither does a family of stable pairs inducing that map.

:::

::: {.proof}

The divisor is the rational-curve divisor of [@AE23, Def. 10.3] (extended to special surfaces as in that paper), recognizable by [@AE23, Thm. 10.11]. At $d=1$ the primitive isotropic cusp has invariant $p_*(\delta)=1$ by [@AE23, §10C]. Put $M=U\oplus E_8(-1)^{\oplus2}$ and write $N=\ZZ t\perp M$ with $t^2=-2$. Thus the unigonal hyperplane is $M_\RR=t^\perp$.

*The Coxeter fan on the hyperplane.* By [@AET23, Def. 4.1], the Coxeter fan in the positive cone of $N$ is cut out by the mirrors of all $r\in N$ with $r^2=-2$. In the integral orthogonal decomposition write $r=at+w$, $a\in\ZZ$, $w\in M$. Then
$$
w^2=2a^2-2.
$$
If $a=0$, the mirror restricts to the mirror of the root $w$ of $M$. Conversely every root of $M$ occurs this way. If $a\ne0$ and $w\ne0$, then $w^2\ge0$, so its perpendicular in $M_\RR$ contains no positive vector: the orthogonal complement of any positive vector in signature $(1,17)$ is negative definite. If $w=0$, the equation forces $a=\pm1$, and the mirror is the entire unigonal hyperplane. Thus no other ambient root mirror cuts the positive cone in $t^\perp$. Since $t$ is itself a root, the positive part of $t^\perp$ is a union of faces of the ambient Coxeter fan, and the induced chamber decomposition there is exactly the Coxeter chamber decomposition of $M$. In particular, in the positive part of $t^\perp$, the relative interior of an $M$-Coxeter chamber $P$ is a single relative-interior stratum of the ambient fan.

*The cone of the rational-curve semifan.* By [@AE23, Thm. 10.16 and proof], restriction of the rational-curve semifan to the unigonal hyperplane is the elliptic rational-curve fan of [@ABE22, §4C]. The same theorem, including the deformation argument in its proof, shows that its eighteen-dimensional maximal cones are actual cones of the ambient semifan, not just intersections with the hyperplane. This statement applies at $d=1$: the proof explicitly handles the smaller coefficient $m=(d+1)/24\le1/3$ by identifying the unchanged stratum function.

By [@ABE22, §4C, Fig. 2 and (4.2)], the elliptic rational-curve fan cuts $P$ into nine distinct full-dimensional cones $\sigma_{LR}$, with $L,R\in\{1,2,3\}$. In particular $\sigma_{22}$ is a proper subcone of $P$ and its relative interior meets the relative interior of $P$ in the positive cone. Choose $x$ in that intersection. The only relative-interior stratum of the ambient Coxeter fan containing $x$ is the relative interior of the cone $P$ (within the positive cone). If $\sigma_{22}$ were a union of cones of the ambient Coxeter fan, one of those cones containing $x$ would have $P$ as a face, and hence would contain all of $P$. This contradicts $\sigma_{22}\subsetneq P$. Thus $\sigma_{22}$ is an actual cone of the rational-curve semifan which is not such a union. The calculation does not require the full rational-curve semifan away from the unigonal hyperplane, any root truncation, or a general unproved Heegner restriction result.

The nonextension of the coarse classifying map, and hence of any stable family inducing it, follows from @prop:semifan-coarsening-extension.

:::


::: {.lemma #lem:cusp-lattice-p-greater-one title="The boundary lattice at every cusp with $p_*>1$"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta_\eta)=p>1$. Write $d=N^2d_0$ with $d_0$ squarefree, let $h=\gcd(q,N)$ for the class $\{\pm q\}$ of $\eta$, put $p=N/h$ and $a=q/h$, and set $k=d/p^2=d_0h^2$. Let $g$ generate the $\langle-2d\rangle$ summand of $L_{2d}$ and let $e_1,f_1$ be the basis (@def:based-module) of the first hyperbolic plane (@def:hyperbolic-plane). Then the vector
$$\delta=a g+p e_1+p d_0q^2f_1$$
is a primitive isotropic representative of $\eta$, and
$$\delta^\perp/\delta\cong\langle-2d/p_*^2\rangle\oplus U\oplus E_8(-1)^{\oplus2}=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2},$$
of rank $19$ and discriminant $2k$. At $k=1$ this is the boundary lattice of the $F_2$ cusp, whose Coxeter semifan (@def:coxeter-semifan) is the one printed there [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22]; for $k\ge2$ it is the boundary lattice of the unigonal cusp of $F_{2k}$, whose Coxeter diagram (@def:coxeter-diagram) is not printed in the sources (@def:globular-boundary) read here. The formula printed in [@AE23, §10C, printed p. 38] gives $\langle-2d/p_*(\delta)\rangle=\langle-2pk\rangle$ here, of discriminant $2pk$, so at $p_*>1$ the printed first summand is not the one these cusps have; at $p_*=1$ the two readings agree.
:::

::: {.proof}

Write $x=A g+be_1+cf_1+W$ with $W\in H(e_2,f_2)\oplus E_8^{\oplus2}$. Then $x\cdot\delta=-2daA+p(c+d_0q^2b)$, so $x\in\delta^\perp$ exactly when $c+d_0q^2b=2pkaA$. The solutions are spanned by $u=e_1-d_0q^2f_1$ and $v=g+2pkaf_1$, together with $H(e_2,f_2)\oplus E_8^{\oplus2}$: $\delta^\perp=\langle u,v\rangle\oplus H(e_2,f_2)\oplus E_8^{\oplus2}$, of rank $2+2+16=20$. One has $\delta=av+pu$, $u^2=-2d_0q^2=-2ka^2$, $v^2=-2p^2k=-2d$ and $u\cdot v=2pka$. Choose integers $r,s$ with $as-pr=1$; then $\delta$ and $z=rv+su$ form a basis of $\langle u,v\rangle$, so $z$ generates $\langle u,v\rangle/\ZZ\delta$, and $z^2=-2dr^2+4pkars-2d_0q^2s^2=-2k(pr-as)^2=-2k$, where $ka^2=d_0q^2$. So $\delta^\perp/\delta$ is generated by $z$, the second hyperbolic plane and $E_8^{\oplus2}$, with $z^2=-2k$: it is $\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, of discriminant $2k$. The printed first summand is $\langle-2pk\rangle$, of discriminant $2pk$.
:::

::: {.lemma #lem:generalized-unigonal-hyperplane title="The generalized unigonal class at every cusp with $p_*>1$"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$, with $d=N^2d_0$, $h=\gcd(q,N)$, $p=N/h$, $a=q/h$ and $k=d/p^2=d_0h^2$ as in @lem:cusp-lattice-p-greater-one, and put $u=e_1-d_0q^2f_1$. Then $u\in\delta^\perp$ and, in $\bar T=\delta^\perp/\delta=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $z$ the generator of the first summand constructed in the proof of @lem:cusp-lattice-p-greater-one, the class of $u$ is
$$\bar u=az.$$
Consequently $u^\perp$ in $\bar T$ is $z^\perp=U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$, which is unimodular of rank $18$ and signature $(1,17)$ at every such cusp, and the vectors of $\bar T$ with that mirror (@not:hyperbolic-polytope-setting) are exactly the multiples $cz$: the hyperplane is the mirror of a $(-2)$-vector exactly when $k=1$, and of a $(-2)$- or $(-4)$-vector exactly when $k\in\{1,2\}$.
:::

::: {.proof}

One has $u\cdot\delta=p(e_1\cdot e_1)+pd_0q^2(e_1\cdot f_1)-pd_0q^2(f_1\cdot e_1)-pd_0^2q^4(f_1\cdot f_1)=pd_0q^2-pd_0q^2=0$, so $u\in\delta^\perp$. In the notation of the cited proof, $\delta=av+pu$ and $z=rv+su$ with $as-pr=1$, hence $az-r\delta=arv+asu-arv-rpu=(as-pr)u=u$, and since $z$ generates $\langle u,v\rangle/\ZZ\delta$ the class of $u$ in $\bar T$ is $az$. As $\delta^\perp=\langle u,v\rangle\oplus H(e_2,f_2)\oplus E_8^{\oplus2}$ and $z\in\langle u,v\rangle$, the orthogonal complement of $z$ in $\bar T$ contains $U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$ and has rank $18=\operatorname{rank}\bar T-1$, so it equals it, and $z$ being primitive the sum $\langle z\rangle\oplus z^\perp=\bar T$ is orthogonal. A vector $v\in\bar T$ has $v^\perp=z^\perp$ exactly when $v\in(z^\perp)^\perp=\ZZ z$, that is $v=cz$, and then $v^2=-2kc^2$. This lies in $\{-2,-4\}$ exactly when $kc^2\in\{1,2\}$, and equals $-2$ exactly when $k=1$ with $c=\pm1$.
:::

::: {.lemma #lem:generalized-unigonal-constraint title="What (W) forces on the generalized unigonal hyperplane"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$ and $k=d/p^2$, and let $z$ be the generator of the $\langle-2k\rangle$ summand of $\bar T$ of @lem:generalized-unigonal-hyperplane, so that $z^\perp=U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$. Assume
$$(\mathrm H_p)\qquad z^\perp\cap C^+\ \text{is a union of cones of }\ \mcf_{R_{\rcop},\eta},$$
the $p>1$ analogue of the last sentence of [@AE23, Thm. 10.16, printed p. 38], which is printed at $p_*=1$ only. If $k\notin\{1,2\}$ then (W) fails at $\eta$. Equivalently, under (W) the hyperplane $z^\perp$ meets $C^+$ in a set that is not a union of cones (@def:closed-cone) of $\mcf_{R_{\rcop},\eta}$.
:::

::: {.proof}

One has $z^2=-2k<0$, so $z^\perp$ has signature $(1,17)$ and $z^\perp\cap C^+$ is a nonempty open subset of it. By $(\mathrm H_p)$ that set is a locally finite union of closed convex cones of $\mcf_{R_{\rcop},\eta}$, each of them contained in the closure of $C^+$ and hence, being contained in $z^\perp$, of dimension at most $18$. A cone of dimension at most $17$ has empty interior in $z^\perp$, and a locally finite union of closed sets (@def:closed-subset) with empty interior has empty interior, so one of the cones has dimension $18$ and spans $z^\perp$. By @lem:generalized-unigonal-hyperplane the vectors of $\bar T$ whose mirror (@not:hyperbolic-polytope-setting) is $z^\perp$ are the multiples $cz$, of square $-2kc^2$, and $-2kc^2\in\{-2,-4\}$ requires $k\in\{1,2\}$ because $c^2\ge1$. So for $k\notin\{1,2\}$ the span $z^\perp$ is not the mirror of a vector of $\bar T$ of square $-2$ or $-4$, and @lem:wall-criterion gives the failure of (W).
:::

::: {.lemma #lem:cusp-census title="The census of $0$-cusps by $(p,a,k)$"}

Let $d=N^2d_0$ with $d_0$ squarefree, and let $\eta$ be the $0$-cusp of $F_{2d}$ of class $\{\pm q\}$, $q\in\ZZ/N\ZZ$, with $h=\gcd(q,N)$, $p=N/h$, $a=q/h$ and $k=d/p^2=d_0h^2$ as in @lem:cusp-lattice-p-greater-one. Then:
1. $p=1$ exactly for the classes with $q\equiv0\pmod N$, that is for the single class $\{0\}$; every other $0$-cusp of $F_{2d}$ has $p_*>1$. So $F_{2d}$ has $\lfloor(N+2)/2\rfloor-1$ cusps with $p_*>1$, its $\lfloor(N+2)/2\rfloor$ cusps being the classes $\{\pm q\}$ [@AE23, §10C, printed p. 37].
2. At a cusp with $p_*>1$ one has $k=d_0h^2$, so $d_0h^2\in\{1,2\}$ exactly when $(d_0,h)\in\{(1,1),(2,1)\}$: the cusps with $k\in\{1,2\}$ are exactly those of $F_{N^2}$ and of $F_{2N^2}$ whose class $\{\pm q\}$ has $\gcd(q,N)=1$, and there $k=1$ and $k=2$ respectively.
3. Consequently, if $d$ is neither a square nor twice a square, then every $0$-cusp of $F_{2d}$ with $p_*>1$ has $k\notin\{1,2\}$, and at each of them (W) forces $(\mathrm H_p)$ of @lem:generalized-unigonal-constraint to fail.
:::

::: {.proof}

$h=\gcd(q,N)$ divides $N$, so $p=N/h=1$ exactly when $h=N$, that is when $N$ divides $q$; and $k=d/p^2=N^2d_0h^2/N^2=d_0h^2$. As $d_0\ge1$ is squarefree and $h\ge1$, the product $d_0h^2$ is $1$ only for $(d_0,h)=(1,1)$ and $2$ only for $(d_0,h)=(2,1)$. The condition $h=1$ is $\gcd(q,N)=1$, and $d_0=1$, resp. $d_0=2$, is $d=N^2$, resp. $d=2N^2$. Assertion 3 is assertion 2 with the contrapositive of @lem:generalized-unigonal-constraint.
:::

::: {.lemma #lem:k-one-two-sharp title="The cusps with $k\in\{1,2\}$ are where neither criterion fires"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$ and $k=d/p^2\in\{1,2\}$, so that $d=N^2$ or $d=2N^2$ with $N\ge2$ and the class $\{\pm q\}$ of $\eta$ is a unit modulo $N$ (@lem:cusp-census), and let $z$ generate the $\langle-2k\rangle$ summand of $\bar T$ as in @lem:generalized-unigonal-hyperplane. Then $z^2=-2$ at $k=1$ and $z^2=-4$ at $k=2$, so $z^\perp$ **is** the mirror (@not:hyperbolic-polytope-setting) of a vector of $\bar T$ of square $-2$, respectively $-4$: the wall (@not:coxeter-polytope-faces) criterion @lem:wall-criterion does not refute (W) at $\eta$, and the generalized-unigonal constraint @lem:generalized-unigonal-constraint is silent there. At $k=1$ the boundary lattice is the lattice of the $F_2$ cusp, whose Coxeter fan is the printed one of twenty-four $(-2)$-roots [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22], so at those cusps (W) is a well-posed question about a printed fan; no printed source (@def:globular-boundary) records a cone (@def:closed-cone) of $\mcf_{R_{\rcop},\eta}$ at them, so it is not decided.
:::

::: {.proof}

By @lem:cusp-census the cusps with $p_*>1$ and $k\in\{1,2\}$ are those with $d_0\in\{1,2\}$ and $h=1$, that is $d=N^2$ or $d=2N^2$ with $\gcd(q,N)=1$; $q\equiv0\pmod N$ would give $p=1$, so $N\ge2$. There $z^2=-2k$ is $-2$ or $-4$, so $z^\perp$ is the mirror of $z$ itself, a vector of square $-2$ or $-4$, and the hypothesis of @lem:wall-criterion fails; the hypothesis $(\mathrm H_p)$ of @lem:generalized-unigonal-constraint is not needed because its conclusion needs $k\notin\{1,2\}$. At $k=1$ the boundary lattice is $\langle-2\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, the lattice of the $F_2$ cusp (@lem:cusp-lattice-p-greater-one), whose Coxeter fan is cut by the twenty-four $(-2)$-roots of [@AET23, Def. 4.1, printed p. 21].
:::

::: {.lemma #lem:k-greater-one-fan-not-prism title="The comparison fan at the $k\ge2$ cusps is not a prism"}

Let $k\ge1$, $N_k=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $g$ a generator of the first summand, $e,f$ the standard basis (@def:based-module) of $U$, and $C\subset U\oplus E_8(-1)^{\oplus2}$ the fundamental chamber (@def:weyl-chamber) of its root system (@def:root-system-base). Then $r=g+(k-1)e+f$ is a $(-2)$-root of $N_k$, and its mirror (@not:hyperbolic-polytope-setting) $r^\perp$ meets the interior of $\RR g\times C$ while being neither $\RR g$ nor the preimage of a wall (@not:coxeter-polytope-faces) of $C$ under the projection $\RR g\times(U\oplus E_8^{\oplus2})\to U\oplus E_8^{\oplus2}$. Hence the Coxeter chamber of $N_k$ is strictly contained in a translate of $\RR g\times C$. For $k\ge2$ the lattice $N_k$ is not $N_1$ (their discriminants are $2k$ and $2$), and its comparison fan is not the product of the printed $F_2$ fan with a line: it cannot be read off the $24$-root diagram.
:::

::: {.proof}

$r^2=-2k+((k-1)e+f)^2=-2k+2(k-1)=-2$, and $r\cdot g=-2k\ne0$, so $r^\perp$ contains no line in the $g$-direction and is neither $\RR g$ nor the preimage of a hyperplane of $U\oplus E_8(-1)^{\oplus2}$. For $u$ in the interior of $C$ put $x=\frac{((k-1)e+f)\cdot u}{2k}\,g+u$; then $x$ lies in the interior of $\RR g\times C$ and $r\cdot x=-2k\cdot\frac{((k-1)e+f)\cdot u}{2k}+((k-1)e+f)\cdot u=0$, so $r^\perp$ cuts that interior. The roots of $N_k$ with zero $g$-coordinate are exactly the roots of $U\oplus E_8(-1)^{\oplus2}$, so the chamber of $N_k$ lies in a chamber of that subgroup, a translate of $\RR g\times C$, and the mixed wall shows it is strictly smaller. At $k\ge2$, $N_k$ is not isometric to $N_1$, so its fan is not the printed one, and the mixed wall shows that it is not the printed one times a line either.
:::

::: {.lemma #lem:k-not-two-reflective title="The reflective dichotomy for $N_k$"}

For $k\ge1$ put $N_k=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$. Then $N_k$ is two-reflective in the sense of @def:reflective-lattice if and only if $k=1$: the group (@def:group) $W_2(N_k)$ generated by the vectors of square $-2$ has finite index (@def:index) in $\Orth(N_k)$ exactly for $k=1$ [@Nik79b, Prop. 0.2.1, printed p. 1402, and the equivalence on p. 1404; @AET23, §4A, printed p. 21]. Consequently, at a $0$-cusp of $F_{2d}$ with invariants $p_*(\delta)$ and $k=d/p_*^2$, the boundary lattice is two-reflective exactly when $k=1$, that is $p_*(\delta)=\sqrt d$, that is $d=N^2$ with $\gcd(q,N)=1$; in particular the unigonal cusp of $F_{2d}$ has a two-reflective boundary lattice only for $d=1$, and when $d$ is not a perfect square no cusp of $F_{2d}$ has one. At $k=1$ the reflection group (@def:reflection-group) is the one of the printed $24$-root diagram [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22]; for $k\ge2$ it has infinite covolume (@def:covolume), so the comparison is against a semifan (@def:semitoroidal-compactification) and not a fan [@AET23, Def. 3.5, printed p. 10], and at the unigonal cusp of $F_{2d}$ with $d\ge2$ the reflection group that enters the printed proof of [@AE23, Thm. 10.16, printed pp. 38--39] is that of the hyperplane $\langle-2d\rangle^\perp\cong II_{1,17}$, not that of the $19$-dimensional lattice.
:::

::: {.proof}

For $k=1$, $N_1=U\oplus(E_8(-1)^{\oplus2}\oplus A_1)$ and $W(N_1)$ has finite index in $\Orth^+(N_1)$ with quotient $S_3$ [@AET23, §4A, printed p. 21]; it is also the exception of [@Nik79b, Thm. 0.2.2, printed p. 1403]. For $k\ge2$, write $N_k=U\oplus K_0$ with $K_0=\langle-2k\rangle\oplus E_8(-1)^{\oplus2}$, negative definite (@def:definiteness) of rank $17$. A vector $v=au+\beta$ of $K_0$ has square $-2ka^2-2|\beta|^2$, so $v^2=-2$ forces $ka^2+|\beta|^2=1$ and hence $a=0$: the $(-2)$-vectors of $K_0$ are its $E_8(-1)^{\oplus2}$ roots and span rank $16<17$. If $N_k$ were two-reflective, [@Nik79b, Prop. 0.2.1, printed p. 1402] would put $N_k$ in $\mathcal F_U$, and the equivalence (@def:equivalence-of-objects) printed on [@Nik79b, p. 1404] would make the genus of $K_0$ generated by its $(-2)$-vectors up to finite index; it is not. So $N_k$ is not two-reflective for $k\ge2$. The cusp consequence is @lem:cusp-lattice-p-greater-one with $k=d/p_*^2$: $k=1$ exactly when $d=p_*^2$, that is $d=N^2$ and $\gcd(q,N)=1$. The last clause is the proof of [@AE23, Thm. 10.16, printed pp. 38--39], whose restriction is to $\langle-2d\rangle^\perp=II_{1,17}$.
:::

::: {.lemma #lem:minus-two-reflections-lift title="Every $(-2)$-reflection of the boundary lattice is in the monodromy"}

Let $L$ be an even lattice (@def:even-lattice), $\delta\in L$ primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement), $N=\delta^\perp/\delta$, and let $x\in N$ with $x^2=-2$. Then every lift $\tilde x\in\delta^\perp$ of $x$ has $\tilde x^2=-2$, and $s_{\tilde x}\colon y\mapsto y-\frac{2(y,\tilde x)}{(\tilde x,\tilde x)}\tilde x$ is an integral isometry of $L$ that fixes $\delta$, induces $s_x$ on $N$, and acts trivially on $A_L=L^*/L$. Consequently, at a $0$-cusp $\eta$ of $F_{2d}$ with boundary lattice $\bar T=\delta^\perp/\delta$, the semifan (@def:semitoroidal-compactification) $\mcf_{R_{\rcop},\eta}$ is invariant under $W_2(\bar T)$, the group (@def:group) generated by the reflections in all $(-2)$-vectors of $\bar T$.
:::

::: {.proof}

Two lifts differ by $t\delta$, and $(\tilde x+t\delta)^2=\tilde x^2+2t(\tilde x\cdot\delta)+t^2\delta^2=\tilde x^2$ because $\tilde x\in\delta^\perp$ and $\delta^2=0$; the form on $N$ is induced from $\delta^\perp$, so $\tilde x^2=x^2=-2$. For $y\in L$ the product $y\cdot\tilde x$ is an integer, $L$ being even (@def:even-bilinear-form), so $s_{\tilde x}(y)=y+(y\cdot\tilde x)\tilde x$ lies in $L$; further $s_{\tilde x}(\delta)=\delta+(\delta\cdot\tilde x)\tilde x=\delta$, and $s_{\tilde x}$ is the reflection in the line spanned by $\tilde x$, so it induces the reflection $s_x$ on $N$. For $v\in L^*$ one has $v\cdot\tilde x\in\ZZ$, so $s_{\tilde x}(v)-v=(v\cdot\tilde x)\tilde x\in L$, that is, $s_{\tilde x}$ acts trivially on $A_L=L^*/L$. So $s_{\tilde x}$ lies in the group of changes of marking $\Gamma$ of [@AE23, Cor. 2.9, printed p. 5], which for the degree-$2d$ problem is the isometry group of $L_{2d}$, and it fixes the cusp $\ZZ\delta$; by the invariance of a semifan under the stabilizer (@def:group-orbit) of its cusp [@AE23, Def. 5.9 and Def. 5.11, printed pp. 13--14] the semifan $\mcf_{R_{\rcop},\eta}$ is invariant under $s_{\tilde x}$. Letting $x$ run over the $(-2)$-vectors of $\bar T=\delta^\perp/\delta$, the semifan is invariant under $W_2(\bar T)$.
:::

::: {.lemma #lem:wall-criterion title="A necessary condition for (W) at any $0$-cusp"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with boundary lattice $\bar T=\delta^\perp/\delta$, and let $\sigma$ be an $18$-dimensional cone (@def:closed-cone) of $\mcf_{R_{\rcop},\eta}$ whose span $H$ is a hyperplane of $\bar T_\RR$. If $H$ is not the mirror (@not:hyperbolic-polytope-setting) of a vector of $\bar T$ of square $-2$ or $-4$, then (W) fails at $\eta$. In particular, at the cusps with $d=p^2$, whose boundary lattice is that of the $F_2$ cusp (@lem:cusp-lattice-p-greater-one) and whose Coxeter fan is cut by the $24$ $(-2)$-roots [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22], (W) there implies that every $18$-dimensional cone of $\mcf_{R_{\rcop},\eta}$ spans one of those $24$ root mirrors.
:::

::: {.proof}

A cone of the Coxeter semifan (@def:coxeter-semifan) of dimension $18$ is a facet (@def:facet-maximal-face) of a $19$-dimensional chamber (@def:coxeter-semifan), hence is contained in the mirror of a simple root of the diagram [@AET23, Lemma 4.4, printed p. 22], and the simple roots of the diagrams used here are vectors of square $-2$ or $-4$: the $(-2)$-vectors in every diagram read here [@AET23, Def. 4.1, printed p. 21; @Nik79b, printed p. 1402], together with the $(-4)$-vectors of divisibility (@def:lattice-divisibility) $2$ where the boundary lattice is $2$-elementary [@AE22, §3A, printed p. 10]. At the cusps with $k\ge2$ no diagram is printed (@lem:cusp-lattice-p-greater-one), so the criterion is applied there through the $(-2)$ part of the list, which every printed diagram contains. If $\sigma$ were a union of cones of the semifan (@def:semitoroidal-compactification), the cones contained in $\sigma$ would cover it. A locally finite family of closed cones (@def:closed-cone) of dimension at most $17$ is countable, and its union has empty interior in the $18$-dimensional space $\operatorname{span}\sigma$, so by Baire it cannot fill $\sigma$. Hence one of the cones has dimension $18$ and spans $\sigma$; being a facet of a chamber it lies in a root mirror, and that mirror is $H$. So if $H$ is no root mirror, no such cover exists and (W) fails. At the unigonal cusp of $F_{2d}$ with $d\ge3$ the hyperplane $\langle-2d\rangle^\perp$ is no mirror of a vector of square $-2$ or $-4$, which gives the failure proved above; at $d=2$ it is the mirror of the $(-4)$-vector $g$, and the facet $h_\beta$ is used there instead.
:::

::: {.lemma #lem:p-cusp-meets-unigonal title="Every $p_*>1$ cusp shares a $1$-cusp with the unigonal cusp"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta_\eta)=p>1$. Write $d=N^2d_0$ with $d_0$ squarefree, let $h=\gcd(q,N)$ for the class $\{\pm q\}$ of $\eta$, so that $p=N/h$ [@AE23, §10C, printed p. 37], and put $a=q/h$ and $k=d/p^2=d_0h^2$. Let $g$ generate the $\langle-2d\rangle$ summand of $L_{2d}$ and let $e_1,f_1$ be the basis (@def:based-module) of the first hyperbolic plane (@def:hyperbolic-plane). Then
$$\delta=a g+p e_1+p d_0q^2f_1$$
is a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) representative of $\eta$ with $p_*(\delta)=p$. The vector $e_2$ of the second hyperbolic plane is primitive isotropic with $p_*(e_2)=1$, and $\delta\cdot e_2=0$; so $J=\ZZ\delta\oplus\ZZ e_2$ is a primitive isotropic rank-two sublattice. The boundary component (@rmk:hsd-boundary-components) $F_J$ is a $1$-cusp of the Baily--Borel compactification [@AET23, §3B, printed pp. 15--16], and both $F_{\ZZ\delta}$ and $F_{\ZZ e_2}$ lie in its closure: every $0$-cusp with $p_*>1$ and the unigonal cusp of $F_{2d}$ lie on a common $1$-cusp. By the compatibility clause of [@AE23, Def. 5.11, printed p. 14] the two $0$-cusp semifans (@def:semitoroidal-compactification) are constrained by the same $1$-cusp.
:::

::: {.proof}

With $d=N^2d_0$, $p=N/h$ and $a=q/h$ one has $k=d/p^2=d_0h^2$ and $ka^2=d_0q^2$. Hence $\delta^2=-2da^2+p^2(e_1+d_0q^2f_1)^2=-2da^2+2p^2d_0q^2=0$, and $\delta$ is primitive because the gcd of its coordinates $(a,p,pd_0q^2)=(q/h,N/h,Nd_0q^2/h)$ is $\gcd(q,N)/h=1$. The class of $\delta/p=(q/N)g+e_1+d_0q^2f_1$ in $\Delta_{2d}$ is that of $(q/N)g=2qNd_0\cdot g/(2d)$, namely $2qNd_0$, so $\delta$ represents the cusp $\{\pm q\}$ [@AE23, §10C, printed p. 37]; $\delta/p$ lies in $L^*$, while $\delta/p^2$ pairs as $1/p$ with $f_1$ and does not, so $p_*(\delta)=p$. The vector $e_2$ is primitive isotropic with $p_*(e_2)=1$, and $\delta\cdot e_2=0$ because $g,e_1,f_1$ are orthogonal to $e_2$. The plane $J$ is primitive: a combination $m\delta+ne_2$ has $g$-coordinate $ma$, so divisibility (@def:lattice-divisibility) in $L$ forces $m=0$ and then $n=0$; it is isotropic because both generators are. By [@AET23, §3B, printed pp. 15--16] a primitive isotropic rank-two $J$ defines a $1$-cusp $F_J$, and $F_I\subset\overline{F_J}$ exactly when the isotropic line $I$ lies in $J$; here both $\ZZ\delta$ and $\ZZ e_2$ do. The compatibility clause of [@AE23, Def. 5.11, printed p. 14] requires, for each $1$-cusp, that the direction sublattice $H_{I,\delta}$ of the tiling induced by the $0$-cusp $\delta$ be independent of $\delta$ in $I$; applied to the two lines in $J$ it gives $H_{J,\delta}=H_{J,e_2}$.
:::

::: {.lemma #lem:unigonal-locus-cusp-support title="The unigonal locus meets only the cusp with $p_*=1$"}

Let $F_H\hookrightarrow F_{2d}$ be the unigonal locus, of elliptic K3 surfaces with $L=s+(d+1)f$ [@AE23, Def. 10.9, printed p. 36]. Then the closure of $F_H$ in the Baily--Borel compactification meets only the $0$-cusps with $p_*(\delta)=1$; by [@AE23, Thm. 10.16, printed p. 38] these form a single $\Gamma$-orbit, the unigonal cusp. Consequently, at a cusp with $p_*>1$ no degeneration of a unigonal surface occurs, the identification $R_{\rcop}=n_d\bigl(s+\frac{d+1}{24}\sum_i f_i\bigr)$ of [@AE23, Prop. 10.10, printed p. 36] is not available, and the restriction theorem [@AE23, Thm. 10.16, printed p. 38] cannot be applied there.
:::

::: {.proof}

In the proof of [@AE23, Thm. 10.16, printed pp. 38--39] the cusps met by the unigonal locus are those of a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) $\delta\in H^\perp$, and the proof records that such a $\delta$ has invariant $\delta^*=0$ (loc. cit.), that is $p_*(\delta)=1$. All $\delta$ with $p_*(\delta)=1$ are $\Gamma$-equivalent [@AE23, Thm. 10.16, printed p. 38], so there is a single such cusp. At a cusp with $p_*>1$ the hypothesis of [@AE23, Thm. 10.16, printed p. 38] fails, and with it the identification of the restriction of $R_{\rcop}$ with ABE22's divisor on which the theorem's proof rests.
:::

::: {.lemma #lem:shared-one-cusp-lattice title="The lattice of the shared $1$-cusp"}

Let $\eta$, $q$, $h$, $p=N/h$, $a=q/h$, $k=d/p^2=d_0h^2$, $\delta$ and $J$ be as in @lem:p-cusp-meets-unigonal. Then
$$J^\perp/J\cong\langle-2k\rangle\oplus E_8(-1)^{\oplus2},$$
of rank $17$. At $k=1$ ($d=p^2$, $h=1$) this is $E_8(-1)^{\oplus2}\oplus A_1(-1)$, the maximal parabolic subdiagram (@def:parabolic-subdiagram) $E_8^2A_1$ of the $24$-root diagram [@AET23, Lemma 4.5, printed p. 23]; for every $k$ it is the lattice in which the tiling $F_{\delta,J}$ of [@AE23, Def. 5.11, printed p. 14] lives.
:::

::: {.proof}

Write $x=A g+be_1+cf_1+de_2+ef_2+w$ with $w\in E_8^{\oplus2}$. Then $x\cdot e_2=e$, so $e=0$, and $x\cdot\delta=-2daA+p(c+d_0q^2b)$, so $c+d_0q^2b=2pkaA$. The solutions are spanned by $u=e_1-d_0q^2f_1$, $v=g+2pkaf_1$ and $e_2$, together with $E_8^{\oplus2}$: $J^\perp=\langle u,v\rangle\oplus\ZZ e_2\oplus E_8^{\oplus2}$, of rank $2+1+16=19$. One has $\delta=av+pu$, $u^2=-2d_0q^2$, $v^2=-2p^2k=-2d$ and $u\cdot v=2pka$. Choose integers $r,s$ with $as-pr=1$; then $\delta$ and $z=rv+su$ form a basis (@def:based-module) of $\langle u,v\rangle$, so $z$ generates $\langle u,v\rangle/\ZZ\delta$. Moreover $z^2=-2dr^2+4pkars-2d_0q^2s^2=-2k(pr-as)^2=-2k$, where $ka^2=d_0q^2$. So $J^\perp/J$ is generated by $z$ and $E_8^{\oplus2}$, with $z^2=-2k$: it is $\langle-2k\rangle\oplus E_8(-1)^{\oplus2}$, of rank $17$. At $k=1$, $\langle-2\rangle\oplus E_8(-1)^{\oplus2}$ is the maximal parabolic subdiagram $E_8^2A_1$ of the $24$-root diagram [@AET23, Lemma 4.5, printed p. 23].
:::

::: {.question #qst:recognizable-semifan title="Determine the full rational-curve semifans and their Coxeter comparison"}

For every $d\ge1$ and every $0$-cusp of the fixed degree-$2d$ K3 moduli problem, determine the complete semifan of the recognizable rational-curve divisor $R_{\mathrm{rc}}$. This includes the part of the $F_2$ semifan off its unigonal hyperplanes, not only the higher-degree cusps. Determine stable combinatorial types, maximal convex constancy regions and their faces, with the actual arithmetic action and isotropic-plane compatibility.

The existence of the semifan and recognizability are established by [@AE23, Theorems 9.1 and 10.11]. At cusps with $p^*(\delta)=1$, Theorem 10.16 identifies its restriction to each specified unigonal hyperplane with the elliptic fan and proves that this hyperplane is a union of actual cones. At the $F_2$ cusp, @lem:rcop-refinement-criterion consequently disproves coarsening by the Coxeter fan. These facts do not determine all ambient cones.

Compare the full result with the Coxeter decomposition of the specified reflection group: prove refinement, coarsening or the precise regions of incomparability. If coarsening holds, determine and prove the equivariant irrelevant-root rule of @thm:semifan-recognizable-divisor. If it fails, determine the extra cuts from the stable-limit geometry. Keep the original non-unigonal cusp cases and the constraints of @lem:generalized-unigonal-constraint and @lem:wall-criterion, with their exact lattice and restriction hypotheses; an isometric boundary lattice alone does not transport a divisor or its semifan.

The required geometric operation is @rmk:missing-stable-limit. A Coxeter chamber enumeration is an input only where the construction uses it. The known ramification compactifications in @cor:semifan-computed-cases do not supply the rational-curve stable limits without an additional comparison of the actual divisors.
:::
