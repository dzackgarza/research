# Kulikov models and limiting mixed Hodge structures {#sec-kulikov-models}

## Kulikov degenerations

::: {.definition #def:kulikov-model title="Kulikov models" defines="Kulikov model; semistable; kulikov-models|Kulikov models; k--trivial|$K$-trivial; initial-semistable|Semistable"}

A @{term:def:kulikov-model} is a degeneration $\mcx \to \Delta$ of @{term:def:k3-surface/k3-surfaces} where:

1. The total space $\mcx$ is [regular]{.other-sense} (smooth as a threefold).

2. The central @{term:def:base-scheme/fiber} $\mcx_0$ is a reduced simple normal crossings (snc) divisor.

3. The relative dualizing sheaf is trivial: $\omega_{\mcx/\Delta} \cong \OO_{\mcx}$.

Such a model is @{term:def:kulikov-model/semistable} by conditions (1) and (2) and @{term:def:kulikov-model/k--trivial} by condition (3).
:::

::: {.theorem #thm:kulikov-existence title="Existence of $K$-trivial semistable modifications"}

Let $\pi\colon X\to\Delta$ be a proper @{term:def:flat-morphism} from a complex manifold $X$ of dimension $3$ to the unit disc, with [nonsingular]{.other-sense} @{term:def:fiber-cofiber/fibers} $X_t$ for $t\neq 0$.

1. Assume that $\pi$ is @{term:def:projective-variety/projective}, that the general @{term:def:base-scheme/fiber} is a @{term:def:k3-surface/k3-surface}, and that $X_0 = V_1 + \cdots + V_n$ is a normal crossings divisor whose components $V_i$ are smooth and of multiplicity $1$.
   Then $\pi$ has a modification $\pi_1\colon X'\to\Delta$ such that $X_0'$ is a normal crossings divisor with smooth components of multiplicity $1$ and $K_{X'}$ is trivial [@Kul77, Thm. I, subject to the translator's correction on p. 958].

2. Assume that every component of $X_0$ has multiplicity $1$, that $X_0$ has local normal crossings, that $K_{X_t}$ is trivial for $t\neq0$, and that every component of $X_0$ is algebraic.
   Then $\pi$ has a modification $\pi'\colon X'\to\Delta$ such that every component of $X_0'$ has multiplicity $1$, $X_0'$ has local normal crossings, and $K_{X'}$ is trivial [@PP81, opening Theorem, conditions (1)–(2)].

Here a modification of $\pi$ is a degeneration $\pi'\colon X'\to\Delta$ with a bimeromorphic map $X \dashrightarrow X'$ over $\Delta$ that is biholomorphic away from $X_0$ and $X_0'$.
:::

::: {.proof proves="thm:kulikov-existence"}
In the first case the smooth components, normal crossings and multiplicity-one conditions make this a good @{term:def:projective-variety/projective} degeneration in the terminology of [@Kul77, Theorem I].
For @{term:def:k3-surface/k3-surfaces} the integer $m$ of that theorem is one, so its conclusion $mK_{X'}\sim0$ gives the assertion.

In the second case the reduced local normal crossing condition on the central @{term:def:base-scheme/fibre} in a smooth total space is the semistability hypothesis of the Persson–Pinkham theorem cited above.
Its two additional assumptions are triviality of the @{term:def:canonical-bundle/canonical-divisor} on the nearby @{term:def:base-scheme/fibres} and algebraicity of the central components.
Both are given.
The theorem produces a @{term:def:kulikov-model/semistable} modification with trivial total @{term:def:canonical-bundle/canonical-divisor}, and the modification is an @{term:def:isomorphism-of-objects/isomorphism} over the punctured disc.
:::

**Correction (2026-12-13).** The Enriques case ($m=2$) of Kulikov's original Theorem I is false, as the translator's note on p. 958 of [@Kul77] explicitly records, citing Persson's flower-pot counterexamples (1977, §3.3 and Appendix 2). The erroneous Enriques conclusion cannot be used to infer the existence of a @{term:def:kulikov-model/semistable} modification with trivial bicanonical bundle. Alexeev–Engel–Garza–Schaffler [@AEGS25, Proposition 4.8 and Remarks 4.11–4.12] instead treat dlt quotient models. See the [[source]{.other-sense} and provenance correction](https://github.com/dzackgarza/research/issues/950#issuecomment-7673769562) for the distinction and the outstanding Enriques question.

::: {.definition #def:dual-complex title="Dual complex of a simple normal crossings divisor" defines="dual complex; dual complexes; edge; edges; initial-dual-complexes|Dual complexes"}
Let $D=\bigcup_i D_i$ be a simple normal crossings divisor. Its @{term:def:dual-complex} has a vertex for each @{term:def:irreducible-closed-subset/irreducible} component $D_i$. For each connected component of an intersection of $p+1$ distinct components, attach a $p$-simplex on the corresponding vertices. The face obtained by omitting $D_i$ belongs to the component of the intersection of the remaining divisors containing the given stratum. In particular, each connected component of $D_i\cap D_j$ for $i\ne j$ gives one @{term:def:dual-complex/edge}. For the central @{term:def:base-scheme/fibre} of a Type III @{term:def:kulikov-model} the vertices, @{term:def:dual-complex/edges} and triangles correspond respectively to components, double curves and triple points [@AE22, §6, between Definitions 6.1 and 6.2].
:::

::: {.definition #def:kulikov-types title="Type I, II, III Kulikov degenerations" defines="log monodromy; type-lati|Type $\latI$; type-latii|Type $\latII$; type-mathrm-iii|Type $\mathrm{III}$"}

Let $T$ be the unipotent Picard--Lefschetz monodromy of a @{term:def:kulikov-model} and let $N = \log T$ be the associated @{term:def:kulikov-types} operator, a @{term:def:nilpotency-index/nilpotent} endomorphism.
Depending on the @{term:def:nilpotency-index} of $N$, @{term:def:kulikov-model/kulikov-models} are classified into three types [@Kul77, Thm. II]:

- @{term:def:kulikov-types/type-lati} ($N = 0$): $\mcx_0$ is a smooth @{term:def:k3-surface/k3-surface}.

- @{term:def:kulikov-types/type-latii} ($N^2 = 0$, $N \neq 0$): $\mcx_0 = V_1 + \cdots + V_n$ is a chain of surfaces glued along [elliptic]{.other-sense} curves $V_i\cap V_{i+1}$.
  The ends $V_1$ and $V_n$ are rational surfaces and $V_2, \dots, V_{n-1}$ are [elliptic]{.other-sense} ruled surfaces.
  The @{term:def:dual-complex} is an interval.

- @{term:def:kulikov-types/type-mathrm-iii} ($N^3 = 0$, $N^2 \neq 0$): $\mcx_0$ is a union of rational surfaces glued along rational curves, forming an anticanonical cycle on each component.
  The @{term:def:dual-complex} is a triangulation of the @{term:def:spheres} $S^2$; the component intersection data give it the structure of an @{term:def:singular-integral-affine-surface/integral-affine-sphere} (see [@Eng18, Proposition 3.10; @AEGS25, Theorem 4.4]).
:::

## Anticanonical components and the dual complex

::: {.example #ex:tetrahedral-quartic-degeneration title="A tetrahedral quartic degeneration"}

Consider the pencil in $\PP^3\times\Delta$ given by
$$
x_0x_1x_2x_3=t(x_0^4+x_1^4+x_2^4+x_3^4).
$$
For $t=0$ the @{term:def:base-scheme/fiber} is the union of the four coordinate planes, with tetrahedral @{term:def:dual-complex}. The total space is singular at the points where two coordinates vanish and the sum of the fourth powers of the other two vanishes. Each of the six coordinate lines contains four such points, giving $24$ @{term:def:ordinary-double-point/ordinary-double-points}. At one of these points, two vanishing coordinates and a local coordinate for the residual quartic put the equation in the node form $uv=tw$ to first order. A choice of small resolutions yields a smooth @{term:def:kulikov-model/semistable} model; different choices can be related by flops. With a @{term:def:form-axioms/symmetric} [distribution]{.other-sense} of the resolutions, each plane component is blown up at six points, two on each of its three boundary lines. Its @{term:def:dual-complex} remains the tetrahedron, while the anticanonical components acquire the blowups needed for the triple-point formula. The general @{term:def:base-scheme/fibre} has @{term:def:degree-of-finite-morphism/degree} four.
:::

::: {#fig-tetrahedral-quartic-dual-complex .figure}
![](/rendered/dual_complex.jpg){fig-alt="Tetrahedron with a plane assigned to each vertex and pairwise intersections on the sides"}

The four planes $H_i$ give the vertices of the tetrahedral @{term:def:dual-complex}; their pairwise lines $L_{ij}$ give its @{term:def:dual-complex/edges} and their triple points give its triangular faces.
:::

For a proper variety $X$ and an effective $\QQ$-divisor $D$, a log @{term:def:index-of-calabi-yau-pair/calabi-yau-pair} has log @{term:def:mmp-singularities/canonical} singularities and $K_X+D\sim_{\QQ}0$ [@KX16, Introduction]. If a $K$-trivial degeneration has a dlt pair $(\mcx,\mcx_0)$, @{term:not:divisor-adjunction/adjunction} gives $K_{V_i}+D_i\sim_{\QQ}0$ on the normalization of each central-fiber component $V_i$, where $D_i$ is its conductor. Thus the @{term:def:anticanonical-pair/anticanonical-pairs} below are the surface components of a log Calabi–Yau degeneration. The definition of a @{term:def:kulikov-model} above is the smooth-total-space, normal-crossings case.

The dimension of the @{term:def:dual-complex} distinguishes the three Kulikov types: it is $0$ in Type I, $1$ in Type II, and $2$ in Type III. In particular, only Type III has the maximal-dimensional @{term:def:dual-complex} $S^2$. For a simply connected [strict]{.other-sense} Calabi–Yau general @{term:def:base-scheme/fiber} of dimension $n$, Kollár and Xu call a dlt Calabi–Yau degeneration *[maximal]{.other-sense}* when its @{term:def:dual-complex} has dimension $n$; they prove that this @{term:def:dual-complex} is a simply connected rational @{term:def:homology/homology} @{term:def:path-connectedness/sphere} and is homeomorphic to $S^n$ for $n\leq3$, as well as for $n=4$ with simple normal crossings central @{term:def:base-scheme/fiber} (see [@KX16, §4, Question 7 and Proposition 8]). Their question asks whether the @{term:def:path-connectedness/sphere} conclusion holds in general. The proposed mirror-symmetry relation is that this @{term:def:dual-complex} supplies the @{term:def:base-scheme/base} of a limiting [torus]{.other-sense} fibration, whose [dual]{.other-sense} [torus]{.other-sense} fibration produces a @{term:not:hyperbolic-polytope-setting/mirror}; the integral affine structures and their discrete Legendre transform make that relation more precise [@GS03]. This relation is a mirror-symmetry proposal, rather than an identification supplied by the Kulikov classification.

::: {.question #qst:monodromy-recovery-dual-complex title="What does integral local monodromy recover about a Kulikov dual complex?"}


Research: [research#740](https://github.com/dzackgarza/research/issues/740).

Let $\mathbb V$ be the integral cohomology local system on the moduli stack of polarized @{term:def:k3-surface/k3-surfaces}. A family over a punctured disc pulls $\mathbb V$ back. A positive @{term:def:based-loop} about the puncture determines a conjugacy class of an operator $T$ in the @{term:def:codomain-of-a-map/image} of the @{term:def:transport-and-monodromy/monodromy-representation} of this local system (@def:transport-and-monodromy). The @{term:def:codomain-of-a-map/image} of the fundamental @{term:def:group/group} of this disc is the @{term:def:group/cyclic} @{term:def:group/group} generated by $T$. After finite @{term:def:base-scheme/base-change} to unipotent monodromy, the nilpotency of $N=\log T$ distinguishes the Kulikov types (@def:kulikov-types). In Type III the underlying @{term:def:dual-complex} is a @{term:def:path-connectedness/sphere}.

In Type III the integral monodromy also determines the number of triangular faces. On the integral K3 @{term:def:lattice/lattice} $\Lambda$, @prop:type-iii-monodromy-triple-points gives $N^2x=-\lambda^2(x,\delta)\delta$, where $\delta$ is @{term:def:saturation/primitive} and $\lambda^2$ counts triple points. Unimodularity gives $(\Lambda,\delta)=\ZZ$. Thus the @{term:def:nilpotency-index/index} of $N^2\Lambda$ in its @{term:def:saturation} $\ZZ\delta$ counts the faces. In the tetrahedral family of @ex:tetrahedral-quartic-degeneration, however, switching a small resolution at a point of a double line transfers a blowup from one adjacent component to the other. The self-intersection of the @{term:def:strict-transform} of that line drops by one on the component receiving the blowup. The punctured family, hence $T$, stays the same.

Which further data can be recovered from the integral conjugacy class of $T$ for a fixed @{term:def:base-scheme/base} parameter? In particular, which features of the integral affine structure, the triangulation, and the incidences survive modifications of the @{term:def:kulikov-model} inducing the identity on the punctured disc? The construction in @prop:kulikov-ias-gluing starts from the central @{term:def:base-scheme/fibre} and uses the self-intersections on its individual components.
:::

::: {.proposition #prop:kulikov-ias-gluing title="Integral affine gluing from a Type III central fiber"}

Let $\mcx_0=\Union_iV_i$ be a $d$-semistable Type III Kulikov surface, and let $D_i=\Sum_jD_{ij}$ be the cycle of double curves on $V_i$. The @{term:def:dual-complex} is assembled from the @{term:def:ias-pseudofan/pseudofans} of the @{term:def:anticanonical-pair/anticanonical-pairs} $(V_i,D_i)$. Each face is a unit @{term:def:lattice/lattice} triangle. For consecutive @{term:def:saturation/primitive} @{term:def:dual-complex/edge} vectors $e_{i,j-1},e_{ij},e_{i,j+1}$ in the [star]{.other-sense} of the vertex corresponding to $V_i$ in the [dual]{.other-sense} simplicial complex, the integral affine gluing rule is
$$
e_{i,j-1}+e_{i,j+1}=-D_{ij}^{2}e_{ij}.
$$
The structure extends across the vertex exactly when $Q(V_i,D_i)=0$, equivalently when $(V_i,D_i)$ is toric [@AE22, §6.2].
:::

::: {.proof proves="prop:kulikov-ias-gluing"}

The displayed relation fixes the transition between adjacent unit triangles. In the simple normal crossings @{term:def:kulikov-model}, each $D_{ij}$ is a smooth rational curve. The relations from its two sides agree precisely when the triple point formula $D_{ij}^2+D_{ji}^2=-2$ holds [@AE22, §6.2, citing Engel, Prop. 2.2]. At a vertex, the @{term:def:ias-pseudofan} is a toric fan precisely when the @{term:def:anticanonical-pair} has @{term:def:charge} zero by @prop:charge-under-blowup. Thus positive @{term:def:charge} is the obstruction to extending the affine chart over that vertex [@AE22, §6.2].
:::

For a general anticanonical @{term:def:ias-pseudofan} with an @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} @{term:def:hsd-boundary-component/rational-boundary-component} $D_j$, the local coefficient is $-D_j^2+2$ rather than $-D_j^2$ [@AE22, §6.2]. The proposition applies to the smooth double curves of a simple normal crossings Kulikov central @{term:def:base-scheme/fiber}. The more general double-curve relation is $D_{ij}^2+D_{ji}^2=-2+2g$ for [arithmetic]{.other-sense} genus $g$ [@AE23, Prop. 3.3].

The triangulation specifies which component pairs meet along double curves and which triples meet at triple points. It does not select the gluing @{term:def:isomorphism-of-objects/isomorphisms} or a smoothing: for a fixed triangulated @{term:def:path-connectedness/sphere}, the $d$-semistable central @{term:def:base-scheme/fibers} form a [torus]{.other-sense} described in [@AE22, §6.2].

The *intersection complex* draws a polygonal tile for each component $V_i$ and labels its sides by the double curves $D_{ij}$. Its [dual]{.other-sense} cellulation places a vertex at each $V_i$, an @{term:def:dual-complex/edge} at each $D_{ij}$, and a triangle at each triple point. The latter is the @{term:def:dual-complex} $\Gamma(X_0)$ used above. Its vertex [stars]{.other-sense} are the @{term:def:ias-pseudofan/pseudofans} of the @{term:def:anticanonical-pair/anticanonical-pairs}, so dualizing the tile picture explains the gluing rule [@AE22, §6.2].

At a positive-charge vertex the @{term:def:ias-pseudofan} needs a monodromy direction in addition to the visible @{term:def:dual-complex/edges}. Two adjacent vertices give components that meet along the curve [represented]{.other-sense} by their common @{term:def:dual-complex/edge}. A triangle records a triple point [@AE22, §6.2].

::: {#fig-kulikov-monodromy-direction .figure}
![](/rendered/IASmonodromy.jpg){fig-alt="Local diagram of a singularity with its monodromy direction"}

The monodromy direction at a singular vertex of a @{term:def:ias-pseudofan}.
:::

::: {#fig-kulikov-adjacent-stars .figure}
![](/rendered/IASgluing.jpg){fig-alt="Neighbouring vertices and their common double curve"}

[Stars]{.other-sense} of two adjacent vertices, giving surfaces glued along one double curve.
:::

::: {.definition #def:d-semistability title="$d$-semistability of a Type III surface" defines="$d$-semistable"}

For a normal crossings Type III surface $X_0$, its infinitesimal smoothing sheaf is
$$
T^1_{X_0}=\mathcal{E}xt^1_{\OO_{X_0}}(\Omega^1_{X_0},\OO_{X_0}),
$$
an @{term:def:finite-locally-free-module/invertible-sheaf} on the double locus $(X_0)_{\mathrm{sing}}$. The surface is @{term:def:d-semistability} if $T^1_{X_0}\simeq\OO_{(X_0)_{\mathrm{sing}}}$ [@AET23, §2A].
:::

::: {.theorem #thm:type-iii-d-semistable-smoothing title="Smoothing a Type III surface"}

A Type III normal crossings @{term:def:k3-surface/k3-surface} is smoothable to a @{term:def:k3-surface/k3-surface} if and only if it is $d$-semistable [@Fri83a, Thm. 5.10; @AET23, §2A].
:::

::: {.proof proves="thm:type-iii-d-semistable-smoothing"}

This is Friedman's smoothing theorem as stated in [@AET23, §2A]. The condition on $T^1_{X_0}$ constrains the component deformations and the gluing @{term:def:isomorphism-of-objects/isomorphisms}, which are extra data beyond the triangulated @{term:def:dual-complex}.
:::

::: {.proposition #prop:type-iii-monodromy-triple-points title="Monodromy and triple points"}

For a Type III Kulikov degeneration, there are classes $\delta,\lambda\in H^2(X_t,\ZZ)$ with $\delta$ @{term:def:saturation/primitive}, $\delta^2=\delta\cdot\lambda=0$, such that
$$
Nx=(x\cdot\delta)\lambda-(x\cdot\lambda)\delta,
\qquad \lambda^2=\#\{\text{triple points of }X_0\}.
$$
Here $N=\log T$ is the @{term:def:kulikov-types} (see [@FS86, Lem. 1.1 and Prop. 7.1; @AET23, §2A]).
:::

::: {.proof proves="prop:type-iii-monodromy-triple-points"}

This is the Picard–Lefschetz and triple-point formula of [@FS86, Lem. 1.1 and Prop. 7.1], as quoted in [@AET23, §2A].
:::

## The monodromy weight filtration

::: {.proposition #prop:weight-filtration-by-type title="The weight filtration by type"}

Let $\mcx\to\Delta$ be a @{term:def:kulikov-model}, let $V = H^2(\mcx_t;\QQ)$ for $t\neq 0$, and let $N = \log T$.
There is a unique filtration $0\subseteq W_0\subseteq W_1\subseteq\cdots\subseteq W_4 = V$ with $N(W_l)\subseteq W_{l-2}$ such that $N^l\colon\Gr^W_{2+l}\to\Gr^W_{2-l}$ is an @{term:def:isomorphism-of-objects/isomorphism} for each $l\geq0$ [@Sch73, Lemma 6.4].
It is the following filtration.

1. Type $\latI$: $W_1 = 0$ and $W_2 = V$, so $\Gr^W_2 = V$ is the only non-trivial graded piece.

2. Type $\latII$: $W_0 = 0$, $W_1 = \operatorname{Im}N$, $W_2 = \operatorname{Ker}N$ and $W_3 = V$.
   The non-trivial graded pieces are $\Gr^W_1$, $\Gr^W_2$ and $\Gr^W_3$, and $\Gr^W_0 = \Gr^W_4 = 0$.

3. Type $\mathrm{III}$: $W_0 = W_1 = \operatorname{Im}N^2$ has dimension $1$, and $W_2 = W_3 = \operatorname{Ker}N^2 = W_0^{\perp}$ [@FS86, Sec. 1].
   The non-trivial graded pieces are $\Gr^W_0$, $\Gr^W_2$ and $\Gr^W_4$, of dimensions $1$, $20$ and $1$, and $\Gr^W_1 = \Gr^W_3 = 0$.
:::

::: {.proof proves="prop:weight-filtration-by-type"}

Each listed filtration satisfies the two conditions of [@Sch73, Lemma 6.4], so it is the unique one.

Type $\latI$: $N = 0$, and the graded pieces $\Gr^W_{2\pm l}$ vanish for $l\geq1$.

Type $\latII$: $N^2 = 0$ gives $\operatorname{Im}N\subseteq\operatorname{Ker}N$, so the spaces form a filtration.
Then $N(W_3) = W_1$ and $N(W_2) = 0$.
The map $N\colon V/\operatorname{Ker}N\to\operatorname{Im}N$ is an @{term:def:isomorphism-of-objects/isomorphism}, and $\Gr^W_0 = \Gr^W_4 = 0$.
Since $N\neq0$, $\Gr^W_1 = \operatorname{Im}N\neq0$, and so $\Gr^W_3\cong\Gr^W_1\neq0$.
The operator $N$ is @{term:def:skew-symmetric-form/skew-symmetric} for the cup product, because it is the logarithm of the isometry $T$ [@FS86, proof of Lem. 1.1].
So $(Nx\cdot Ny) = -(x\cdot N^2y) = 0$ for all $x, y$, and $\operatorname{Im}N$ is @{term:def:isotropic-subspace/totally-isotropic}.
By @prop:k3-lattice the cup product on $V\tensor\RR$ has @{term:def:signature} $(3,19)$, so a @{term:def:isotropic-subspace/totally-isotropic-subspace} has dimension at most $3$.
Thus $\dim\Gr^W_2 = \dim\operatorname{Ker}N - \dim\operatorname{Im}N = 22 - 2\dim\operatorname{Im}N\geq16$.

Type $\mathrm{III}$: $\dim W_0 = 1$ and $W_2 = W_0^\perp$ has dimension $21$, so $\Gr^W_0$, $\Gr^W_2$ and $\Gr^W_4$ have dimensions $1$, $20$ and $1$.
:::

The limiting mixed Hodge structure of a degeneration is the subject of the [nilpotent]{.other-sense} @{term:def:group-orbit/orbit} theorem and of the Clemens–Schmid sequence [@Sch73; @Cle77]; the existence of @{term:def:kulikov-model/kulikov-models} without the projectivity hypothesis is [@PP81] (@thm:kulikov-existence).

::: {.theorem #thm:lmhs title="Limiting mixed Hodge structure and degenerations"}

For a one-parameter degeneration of polarized @{term:def:k3-surface/k3-surfaces} over a punctured disk, the unipotent monodromy operator $T \in \Orth(T_{2d})$ and its @{term:def:nilpotency-index/nilpotent} logarithm $N = \log T$ induce a [canonical]{.other-sense} monodromy weight filtration $W^{\bullet}$.

The @{term:def:hsd-boundary-component/boundary-components} of $\bbcpt{\ftd}$ are classified by the @{term:def:nilpotency-index} of $N$:

- Type $\latII$ degenerations (1-cusps): $N \neq 0$, $N^2 = 0$.
  The weight filtration is 3-step ($W_0 \subset W_1 \subset W_2 \subset W_3$), and $\Gr_2^W = I^\perp / I = \overline{T}_I$ has a pure polarized Hodge structure of weight 2.

- Type $\mathrm{III}$ degenerations (0-cusps): $N^2 \neq 0$, $N^3 = 0$.
  The weight filtration is of [maximal]{.other-sense} [length]{.other-sense}.
  These correspond to normal crossing varieties whose @{term:def:dual-complex} is a triangulation of $S^2$.
:::

::: {.proof proves="thm:lmhs"}

The limiting mixed Hodge structure is constructed by the [nilpotent]{.other-sense} @{term:def:group-orbit/orbit} theorem [@Sch73, Thm. 4.9], and the @{term:def:nilpotency-index} of $N$ determines the type of the degeneration by Kulikov's classification [@Kul77, Thm. II].

For a degeneration of type II the monodromy is unipotent with $N\neq0$, $N^2=0$, so the weight filtration has the three steps $0\subset W_1\subset W_2\subset W_3$ with $\Gr^W_i=0$ otherwise; the @{term:def:primitive-cohomology/primitive} part of $H^2$ contributing to $\Gr^W_2$ is annihilated by $N$ and by its transpose, hence is the @{term:def:orthogonal-complement/orthogonal-complement} of the @{term:def:isotropic-subspace} $I$ of the special @{term:def:base-scheme/fibre}, quotiented by $I$ itself, which is $\overline{T}_I$ of the boundary @{term:def:lattice/lattice}.
So the pure Hodge structure of weight $2$ on $\Gr^W_2$ is the one on $\overline{T}_I$, and by @def:signature its @{term:def:signature} is $(2-k,n-k)$ for $\rank I=k$.
For type III the @{term:def:nilpotency-index/index} is $3$ and the weight filtration has the [maximal]{.other-sense} [length]{.other-sense} (@prop:weight-filtration-by-type).
The @{term:def:dual-complex} of the central @{term:def:base-scheme/fibre} is a triangulation of $S^2$ [@Kul77, Thm. II].
:::
