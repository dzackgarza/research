# KSBA stable limits {#sec-ksba}


## Integral affine construction and stable contraction

::: {.construction #cons:degree-two-k3-affine-sphere title="The degree-two K3 affine sphere" defines="integral affine disc $P(\lambda)$; b-lambda|$B(\lambda)$; integral-affine-ramification-divisor-r-ia|integral affine ramification divisor $R_{\mathrm{IA}}$; a-i|$a_i$; b-i|$b_i$"}

For the degree-two K3 moduli space $F_2$, put $N=U\oplus E_8(-1)^2\oplus A_1(-1)$ and let $K$ be a fundamental chamber (@not:coxeter-polytope-faces) of the Coxeter fan in $N\otimes\RR$. An integral class $\lambda\in K\cap N$ determines a @{term:def:nef-cone/nef-class} $L$ on the rational surface $T$ used in [@AET23, §§5–6]. First take $\lambda$ in the open chamber, with all [length]{.other-sense} parameters positive. Start with the moment polygon of a @{term:def:toric-model-anticanonical} of $(T,L)$. It has eighteen sides, indexed $0,\ldots,17$. Perform Symington surgeries of positive sizes $b_{18},b_{19},b_{20}$ on sides $0,6,12$. The resulting @{term:cons:degree-two-k3-affine-sphere} has three interior $I_1$ singularities [@AET23, Construction 6.1].

The construction uses twenty-four nonnegative root pairings $a_i=\lambda\cdot r_i$, indexed $0,\ldots,23$. In the normalization of [@AET23, §6A], their associated [length]{.other-sense} parameters $b_i$ satisfy $a_i=b_i$ for [even]{.other-sense} $0\leq i<18$ and $a_i=2b_i$ for the other indices. The roots span the rank-$19$ cusp @{term:def:lattice/lattice}, so these numbers satisfy linear relations; arbitrary twenty-four positive parameters do not define a @{term:def:closed-subset/closed} polygon. In particular, if $u_0,\ldots,u_{17}$ are the oriented @{term:def:primitive-embedding/primitive} tangent vectors of its sides and $\ell_i$ their affine [lengths]{.other-sense}, closure requires $\sum_{i=0}^{17}\ell_i u_i=0$. The first eighteen parameters control the equator. The three surgery sizes $b_{18},b_{19},b_{20}$ measure the distances of the interior singularities from sides $0,6,12$; $b_{21},b_{22},b_{23}$ measure the distances of those same singularities to the opposite sides $9,15,3$. Doubling copies the three singularities into the other hemisphere. Thus the six latter parameters describe three singularities from both sides of the same disc, subject to the rank-$19$ relations, rather than six independent surgery sizes [@AET23, Construction 6.1 and Remark 6.4].

::: {#fig-k3-coxeter-19-1-1 .figure}
\begin{tikzpicture}[scale=0.56]
\pic {object=coxeter/vinberg-19-1-1};
\end{tikzpicture}

The @{term:def:coxeter-vinberg-diagram} of the cusp @{term:def:lattice/lattice} $U\oplus E_8(-1)^2\oplus A_1(-1)$; the full diagram also contains the four @{term:def:definiteness/parabolic} types that label the degree-two K3 $1$-cusps [@AET23, §5A, Fig. 1 and §3B].
:::

The @{term:def:reflection-group} (@def:group) $W(N)$ acts on the @{term:not:reflection-groups-sign-convention/positive-cone}, and the chamber $K$ is a @{term:def:fundamental-domain}. Its diagram has an $S_3$ symmetry; more precisely $\operatorname O^+(N)=S_3\ltimes W(N)$ [@AET23, §4, Lemma 4.4]. Thus the four @{term:def:elliptic-subdiagram/parabolic} labels above are types modulo this symmetry, while individual @{term:def:elliptic-subdiagram/parabolic-subdiagrams} can occur more than once in the full diagram.

![The toric fan with eighteen rays used to form the starting polygon.](/rendered/toric18.jpg){#fig-k3-toric-eighteen}

![The starting eighteen-sided polygon.](/rendered/toric18polytope.jpg){#fig-k3-eighteen-gon}

![The polygon after three interior surgeries on sides $0,6,12$.](/rendered/toric18polytope2.jpg){#fig-k3-surgery-polygon}

Glue $P(\lambda)$ to an oppositely oriented copy along the boundary. The gluing has an $I_1$ singularity at each of the eighteen corners. Thus
$$
B(\lambda)=P(\lambda)\cup_{\partial P(\lambda)}P(\lambda)^{\mathrm{op}}
$$
is an @{term:def:singular-integral-affine-surface/integral-affine-sphere} with twenty-four $I_1$ singularities when all [length]{.other-sense} coordinates are positive. The @{term:def:endomorphism-monoid/involution} exchanges its hemispheres. Its integral affine ramification divisor $R_{\mathrm{IA}}$ lies on the equator, with weight $2$ on [even]{.other-sense} indexed sides and weight $1$ on [odd]{.other-sense} indexed sides [@AET23, Construction 6.1 and Def. 6.2]. A triangulation by unit @{term:def:lattice/lattice} triangles, invariant under the @{term:def:endomorphism-monoid/involution} and containing the equator, prescribes anticanonical components and their double-curve incidences through @prop:kulikov-ias-gluing [@AE22, §8.4].

![The doubled disc with its equator and the hemispherical singularities.](/rendered/IASPuPop.jpg){#fig-k3-doubled-disc}

![A schematic unit triangulation of one hemisphere.](/rendered/IAScompletetriang.jpg){#fig-k3-hemisphere-triangulation}

::: {#fig-k3-doubled-triangulation .figure}
![](/rendered/IASdoubletriang.jpg){fig-alt="Matching triangulations of two discs glued at their equator"}

The paired triangulations on the @{term:def:singular-integral-affine-surface/integral-affine-sphere}.
:::
:::

When [length]{.other-sense} coordinates reach zero, the singularities of $B(\lambda)$ can collide: a vertex of larger @{term:def:charge} then corresponds to an anticanonical component with several interior blowups. On @{term:def:isotropic-subspace/isotropic} boundary rays the @{term:def:singular-integral-affine-surface/sphere} can collapse to an interval. The Coxeter fan divides the @{term:not:reflection-groups-sign-convention/positive-cone} by the combinatorial type of $(B(\lambda),R_{\mathrm{IA}})$ [@AET23, Intro. and §§6A–6B]. This construction supplies the combinatorial type of a Kulikov central @{term:def:base-scheme/fiber}. Its @{term:def:ksba-compactification/stable-pair} is obtained by the subsequent contraction in [@AET23, §7].

The @{term:def:endomorphism-monoid/involution} determines the ramification divisor in the generic equatorial components, but the @{term:def:flat-morphism/flat} limit $R_0$ need not equal the scheme-theoretic fixed locus $\operatorname{Fix}(\iota_0)$ on a nongeneric Kulikov central @{term:def:base-scheme/fiber}. It is the Cartier divisor obtained by pulling back the fixed divisors from the @{term:def:ksba-compactification/stable} equatorial models. [Even]{.other-sense} when the @{term:def:endomorphism-monoid/involution} extends only birationally across the total family, [@AET23, Remark 6.22, Lemma 6.34, and Theorem 6.35] proves that this $R_0$ is the @{term:def:flat-morphism/flat} limit of the ramification divisors. This is the precise recognizability statement used to identify the ramification @{term:def:semitoroidal-compactification/semifan}.

For $\lambda$ in the open Coxeter chamber, the degree-two K3 @{term:def:ksba-compactification/stable} limit is the @{term:def:maximally-degenerate-family/maximal-degeneration} made from eighteen copies of $(\PP^2,L+C)$, with a line $L$ and a conic $C$ on each. Successive gluings identify lines with lines and conics with conics, while the fixed lines form a Cartier ramification divisor [@AET23, Example 7.4]. On boundary rays, four Type II possibilities correspond to the $\widetilde A_{17}$, $\widetilde D_{10}\widetilde E_7$, $\widetilde E_8^2\widetilde A_1$, and $\widetilde D_{16}\widetilde A_1$ @{term:def:elliptic-subdiagram/parabolic-subdiagrams} (see [@AET23, §3B and Thm. 7.5]). These are stable-pair types; a choice of @{term:def:kulikov-model} can still change by flops before contraction.

For the $2$-elementary @{term:def:lattice/lattices} $T=(10+k,10-k,\delta)$ with $1\leq k\leq9$, the equatorial cycle of the @{term:def:coxeter-diagram} has $2k$ @{term:def:coxeter-vinberg-diagram/white} vertices, [alternating]{.other-sense} single and double circles. Each @{term:def:facet-maximal-face/edge} of the cycle gives a component $(\PP^2,D_1+D_2)$ with $D_1$ a line and $D_2$ a conic. An [odd]{.other-sense} single-circle vertex gives the line side; an [even]{.other-sense} double-circle vertex gives the conic side. If $\alpha_i$ is its root and $\lambda$ an integral class in the open chamber, the pairing $\ell_i=\lambda\cdot\alpha_i$ is the [length]{.other-sense} of the corresponding equatorial chain. The odd-indexed chains are of toric @{term:def:endomorphism-monoid/involution} type E1, with fixed locus a @{term:def:base-scheme/fiber} and two points; the even-indexed chains are of type E2, with two fixed @{term:def:base-scheme/fibers}. The remaining pairings locate the non-toric surfaces in the hemispheres, which contain $12-k$ exchanged pairs of single-blowup anticanonical components. The chosen invariant triangulation fixes the remaining toric components and their incidence data [@AE22, §8, Lemma on equatorial toric pairs and "Models for $T=(10+k,10-k,\delta)$"].

The unique limit asserted by separatedness of the stable-pair moduli problem is the @{term:def:ksba-compactification/stable-pair} after contraction, not a unique normal-crossings central @{term:def:base-scheme/fiber} or smoothing family. The same integral affine triangulation permits different @{term:cons:embedding-gluing-data}, and @{term:def:kulikov-model/kulikov-models} of a given punctured degeneration may differ by flops [@AE22, §6.2; @AET23, §§6–7]. The @{term:def:recognizable-divisor} controls the @{term:def:ksba-compactification/stable} contraction across these choices.

For Enriques degenerations the quotient complexes are $\RP^2$ and a disc in Type III, and a segment in Type II (@prop:enriques-quotient-dual-complex). The degree-two Enriques stable-limit components are read from the folded @{term:def:coxeter-diagram/coxeter-diagrams} (@prop:fen2-stable-limit-strata). The @{term:def:hsd-arithmetic-subgroup/arithmetic} test for marked Coble roots is @thm:coble-cusp-admissibility.

For a K3 quotient $\pi\colon X\to Y$ by a nonsymplectic @{term:def:endomorphism-monoid/involution}, the exceptional curves on $Y$ (@{term:def:irreducible-closed-subset/irreducible} curves of negative self-intersection) have square $-4$, $-2$, or $-1$. A $(-4)$-curve is the @{term:def:codomain-of-a-map/image} of a pointwise fixed $(-2)$-curve on $X$ and lies in the branch divisor. A $(-2)$-curve lifts to two disjoint $(-2)$-curves exchanged by the @{term:def:endomorphism-monoid/involution} and misses the branch divisor. A $(-1)$-curve has two possible lifts: one invariant curve meeting the ramification divisor twice, or two exchanged curves meeting once [@AE22, Lemma 4.2]. This distinction matters when a @{term:not:coxeter-polytope-faces} of the K3 @{term:def:nef-cone} descends to a @{term:not:coxeter-polytope-faces} of a quotient @{term:def:ksba-compactification/stable} model.

The degree-two K3 model also gives concrete boundary questions for the Enriques and Coble loci. At each Enriques cusp, which folded Coxeter @{term:not:coxeter-polytope-faces/walls} survive the quotient by the @{term:def:enriques-surface/enriques-involution}? Can the K3 @{term:def:singular-integral-affine-surface/integral-affine-sphere} be quotiented to an integral affine $\RP^2$ while keeping the divisor that determines its @{term:def:ksba-compactification/stable-pair}? For the Coble locus, how do the commuting Enriques and covering @{term:def:endomorphism-monoid/involutions} act on the affine complex, and how does the intersection of their ramification data mark the Coble root? Which collisions of affine singularities and equator @{term:def:facet-maximal-face/edges} change the @{term:def:ksba-compactification/stable} surface, and which are changes of @{term:def:kulikov-model} by flops? The folded Coxeter strata below answer the component question for degree-two @{term:def:enriques-surface/enriques-surfaces}, and @thm:coble-cusp-admissibility supplies the @{term:def:hsd-arithmetic-subgroup/arithmetic} marking test. The geometric contraction question for a specified stable-pair family remains part of @prob:restricted-semifan, rather than of the now-proved normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} restriction. A triangulated affine complex alone does not determine a unique smoothing or @{term:def:ksba-compactification/stable} contraction, by @def:d-semistability and [@AET23, §§6–7].

::: {.proposition #prop:fen2-limits-are-k3-quotients title="Enriques stable limits are quotients of K3 stable limits"}

Let $(Z, \eps R_Z)$, $0 < \eps \ll 1$, be the pair of a degree-$2$ numerically polarized @{term:def:enriques-surface} $Z \in \fentwo$.
Every KSBA @{term:def:ksba-compactification/stable} limit of such pairs is the quotient of a KSBA @{term:def:ksba-compactification/stable} limit of K3 pairs $(X, \eps R)$, $X \in \fttz$, by an @{term:def:enriques-surface/enriques-involution} (see [@AEGS25, §7.3]).
:::

::: {.proof}
Choose a one-parameter degeneration realizing the limit.
After finite @{term:def:base-scheme/base-change} take the covering family with the two labelled @{term:def:endomorphism-monoid/involutions}.
The equivariant @{term:def:coble-divisor-model/divisor-models} of [@AEGS25, Proposition 4.5 and Theorem 4.6] supply the @{term:def:endomorphism-monoid/involution} on the limiting K3 model.
By [@AEGS25, Proposition 4.8 and Corollary 4.9] the half-divisor contraction gives the Enriques @{term:def:ksba-compactification/stable} model.
The contraction @{term:def:commutative-diagram/commutes} with the quotient because the section algebra downstairs is obtained by invariants after passing to a divisible Veronese.
The quotient of the K3 @{term:def:ksba-compactification/stable} limit is therefore the given limit by separatedness of @{term:def:ksba-compactification/stable-pairs}.
:::

::: {.proposition #prop:fen2-stable-limit-strata title="Boundary strata of $\ksbacpt{\fentwo}$ from folded Coxeter--Vinberg diagrams"}

For $k = 1, \dots, 5$ let $G_k$ be the folded @{term:def:coxeter-vinberg-diagram} of the $0$-cusp $k$ of $\fentwo$.

1. The @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_k$ of the $0$-cusp $k$ is the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} of $G_k$, with @{term:def:generalized-coxeter-semifan/irrelevant-roots} the @{term:def:folding-bc/foldings} of the @{term:def:generalized-coxeter-semifan/irrelevant-roots} of the K3 diagrams [@AEGS25, Def. 5.4 and Lemma 5.5, printed p. 611].

2. The faces of the Coxeter fan of $G_k$ are of two types: Type II rays, in bijection with the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $G_k$, and Type III @{term:def:closed-cone/cones}, in bijection with the @{term:def:elliptic-subdiagram/elliptic-subdiagrams} of $G_k$ [@AEGS25, §5.1].

3. For a Type III @{term:def:ksba-compactification/stable} limit $Z = X/\ien$ at the $0$-cusp $k$, the largest @{term:def:irreducible-closed-subset/irreducible} components of $X$ and of $Z$ are described by the [maximal]{.other-sense} connected @{term:def:elliptic-subdiagram/elliptic-subdiagrams} of the @{term:def:coxeter-vinberg-diagram} at that cusp. Every other @{term:def:irreducible-closed-subset/irreducible} component corresponds to a @{term:def:coxeter-subdiagram} of one of these that is preserved by the @{term:def:folding-bc} symmetry, and the components are glued according to the @{term:def:coxeter-vinberg-diagram} (see [@AEGS25, §7.3]).

4. The @{term:def:irreducible-closed-subset/irreducible} components of a Type II @{term:def:ksba-compactification/stable} limit are described by the relevant connected components of the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $G_k$ [@AEGS25, §7.4].
:::

::: {.proof}
The restriction to the invariant subspace identifies the @{term:not:hyperbolic-polytope-setting/mirrors} in a @{term:def:folding-bc} @{term:def:group-orbit/orbit}.
By [@AEGS25, Definition 5.4 and Lemma 5.5] the @{term:not:hyperbolic-polytope-setting/mirrors} crossed in joining the resulting chambers are precisely those from the irrelevant @{term:def:group-orbit/orbits}.
This gives the first assertion.
For a Coxeter chamber, a face meeting the @{term:not:reflection-groups-sign-convention/positive-cone} has @{term:def:definiteness/negative-definite} normal @{term:def:root-system-base/root-system}, and an @{term:def:isotropic-subspace/isotropic} ray has [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} normal diagram [@AEGS25, §5.1].
This gives the second assertion on a fundamental chamber and its translates.

In the Type III construction of [@AEGS25, §7.3] the [maximal]{.other-sense} [elliptic]{.other-sense} pieces give the largest components.
Passing to a face retains the specified @{term:def:coxeter-subdiagram/subdiagrams}, and the @{term:def:endomorphism-monoid/involution} identifies the pieces and their attaching curves by the same @{term:def:folding-bc}.
For a Type II ray the diagram is @{term:def:elliptic-subdiagram/parabolic} instead.
The contraction retains its relevant connected components, exactly as in [@AEGS25, §7.4].
:::

## Three Type III quotient models

Write $B_k(\ell)$ for a folding-symmetric polarized @{term:def:singular-integral-affine-surface/integral-affine-sphere}
at the $k$-th Enriques $0$-cusp. In the following examples
$\widetilde V_i$ is a component of the K3 Kulikov central @{term:def:base-scheme/fiber},
$V_i$ its component in the Enriques dlt quotient, and $\overline V_i$
the component after @{term:def:ksba-compactification/stable} contraction [@AEGS25, §4.4].

::: {.example #ex:ias-cusp-three-stable-limit title="The diagonal cusp-three model"}
At cusp $3$ take
$$
\ell=(2,0^{15},2,4,6,4,0,4)\in(\ZZ_{\geq0})^{22}.
$$
The moment polygon has successive @{term:def:facet-maximal-face/edge} vectors
$(3,-3),(2,2),(-3,3),(-2,-2)$; their sum is zero. Symington
surgeries of sizes $(1,2,3,2)$ on those @{term:def:facet-maximal-face/edges} give $P(\ell)$, and
$B_3(\ell)=P(\ell)\cup P(\ell)^{\mathrm{op}}$. Its five singularities
and the two @{term:def:endomorphism-monoid/involution} equators are shown in @fig-sterk3-ias.
The del Pezzo equator has weight $2$ and gives $R_{\IA}$
[@AEGS25, Ex. 4.13].

::: {#fig-ias-stk3-three-models .figure}
![](/rendered/fig_ias_sterk3_models.png){fig-alt="Cusp three with its Kulikov and Enriques models"}

The cusp-three @{term:def:singular-integral-affine-surface/integral-affine-sphere}, Kulikov central @{term:def:base-scheme/fiber}, and Enriques dlt quotient [@AEGS25, Fig. 13].
:::

The dlt quotient has eight components. In [cyclic]{.other-sense} order along the
Enriques equator they are
$$
V_1,V_2,V_4,V_6,V_8,V_7,V_5,V_3.
$$
Each double curve along this cycle contains two $A_1$ points of the
adjacent quotient components.
The pairs $(\widetilde V_6,\widetilde D_6)$ and
$(\widetilde V_7,\widetilde D_7)$ are twofold corner blowups of
$\FF_6$; $(\widetilde V_1,\widetilde D_1)$ is the four-corner blowup
of the anticanonical square in $\PP^1\times\PP^1$.
The pairs $(\widetilde V_4,\widetilde D_4)$ and
$(\widetilde V_5,\widetilde D_5)$ are $\bF_2$.
The pair $(\widetilde V_8,\widetilde D_8)$ resolves an $A_{15}$
surface: it is the sixteenfold internal blowup of $\FF_8$ at
involution-symmetric points of a section of square $8$.

The pairs $(\widetilde V_2,\widetilde D_2)$ and
$(\widetilde V_3,\widetilde D_3)$ are internal blowups of opposite
sides of an anticanonical square in $\PP^1\times\PP^1$. For the
@{term:def:enriques-surface/enriques-involution} $(x,y)\mapsto(x^{-1},-y)$ to lift, the two
blowup points $p,q$ must be exchanged, so $y(p)=-y(q)$. This is
the anti-invariant @{term:def:period-map/period} condition at the crossed node of cusp $3$.

The quotient ramification divisor is supported on
$V_1\cup_{D_{18}}V_8$, with $R\cdot D_{18}=1$,
$R_1^2=0$ and $R_8^2=8$; its K3 preimage on
$\widetilde V_8$ has square $16$.
@{term:def:ksba-compactification/initial-stable} contraction sends $V_2,\ldots,V_7$ to points and contracts
$V_1$ along a ruling. The @{term:def:ksba-compactification/stable} surface has one @{term:def:irreducible-closed-subset/irreducible}
component, with normalization $\overline V_8$ and anticanonical
boundary $\overline D_8\cong\PP^1$ self-glued by an @{term:def:endomorphism-monoid/involution}
fixing $0$ and $\infty$ [@AEGS25, Ex. 4.13].
:::

::: {.example #ex:ias-cusp-five-stable-limit title="The cusp-five model"}
At cusp $5$ take
$$
\ell=(0,0,2,0^7,1,0^3,1,0,0,0,2,0,2,6)
\in(\ZZ_{\geq0})^{22}.
$$
The polygon has successive vectors $(2,0),(-1,1),(-1,0),(0,-1)$,
whose sum is zero. A surgery of size $1$ on the $(-1,1)$ @{term:def:facet-maximal-face/edge}
gives $P(\ell)$ and hence $B_5(\ell)$. All four components of the
Kulikov central @{term:def:base-scheme/fiber} are preserved by the @{term:def:enriques-surface/enriques-involution}.

::: {#fig-ias-stk5-three-models .figure}
![](/rendered/fig_ias_sterk5_models.png){fig-alt="Cusp five with its Kulikov and Enriques models"}

The cusp-five @{term:def:singular-integral-affine-surface/integral-affine-sphere}, Kulikov central @{term:def:base-scheme/fiber}, and Enriques dlt quotient [@AEGS25, Fig. 14].
:::

The pairs $(\widetilde V_3,\widetilde D_3)$ and
$(\widetilde V_4,\widetilde D_4)$ are corner blowups of $D_4$
@{term:def:dlt-involution-pair}; $(\widetilde V_2,\widetilde D_2)$ is a corner
blowup of a $D_8$ pair. The pair
$(\widetilde V_1,\widetilde D_1)$ is an internal blowup of
opposite @{term:def:base-scheme/fibers} of an anticanonical square in $\bF_2$, with
the blowup points exchanged by the @{term:def:endomorphism-monoid/involution}.
The K3 ramification squares are
$$
\widetilde R_1^2=0,\qquad \widetilde R_2^2=8,\qquad
\widetilde R_3^2=\widetilde R_4^2=4.
$$
In the @{term:def:ksba-compactification/stable} Enriques limit only $V_1$ is contracted, along
a ruling. The surviving $V_3,V_4$ have type
$D_4:2={}_2'B_2^-$ and $V_2$ has type
$D_8:2={}_2'B_4^-$ [@AEGS25, Ex. 4.14 and §6].
:::

::: {.example #ex:ias-cusp-two-stable-limit title="The non-simple cusp-two model"}
At cusp $2$ take
$$
\ell=(0,1,0^7,2,0^7,1,0)\in(\ZZ_{\geq0})^{19}.
$$
The successive vectors $(0,1),(-2,0),(0,-1)$ are @{term:def:closed-subset/closed} by a
[horizontal]{.other-sense} @{term:def:base-scheme/base} of vector $(2,0)$; no positive-size Symington
surgery is needed. The central [horizontal]{.other-sense} segment is fixed by
the del Pezzo affine @{term:def:endomorphism-monoid/involution} but is outside the support of
$R_{\IA}$, as required by the non-simple @{term:not:hyperbolic-polytope-setting/mirror} (see [@AEGS25, §4.2 and Ex. 4.15]).

::: {#fig-ias-stk2-three-models .figure}
![](/rendered/fig_ias_sterk2_models.png){fig-alt="Cusp two with its Kulikov and Enriques models"}

The cusp-two @{term:def:singular-integral-affine-surface/integral-affine-sphere}, Kulikov central @{term:def:base-scheme/fiber}, and Enriques dlt quotient [@AEGS25, Fig. 15].
:::

The K3 preimages of $V_2$ and $V_3$ each have two components
exchanged by the @{term:def:enriques-surface/enriques-involution}, so their @{term:def:period-map/periods} have no
@{term:def:endomorphism-monoid/involution} constraint. The pair $(V_2,D_2)$ is
$(\FF_1,\widehat L+C)$, where $\widehat L$ is the @{term:def:strict-transform}
of a line in $\PP^2$ and $C$ is a conic. Up to two corner blowups,
$(V_3,D_3)$ is the $D_8$ pair of @ex:ias-cusp-five-stable-limit.
The other two quotient pairs are @{term:def:codomain-of-a-map/images} of the Enriques equator
and are toric @{term:def:endomorphism-monoid/involution} quotients for
$(x,y)\mapsto(x^{-1},-y)$.

Only $V_3$ survives the @{term:def:ksba-compactification/stable} contraction. Its normalization has
double locus $\overline D_3\cong\PP^1\cup\PP^1$, a banana curve;
each component is self-glued by an @{term:def:endomorphism-monoid/involution} fixing its two nodes.
The surviving ramification divisor has square $\overline R_3^2=8$
[@AEGS25, Ex. 4.15].
:::

## The Type II ray at cusp 41

::: {.example #ex:type-ii-ias-41 title="The Type II ray at the $1$-cusp $41$"}

Take the monodromy invariant with barycentric coordinates
$$
\ell = (0^6, 1, 0^7, 1, 0^5, 2, 2)
$$
at $0$-cusp $4$.
The resulting @{term:def:singular-integral-affine-surface/integral-affine-sphere} agrees with the one built at $0$-cusp $1$ from $(0, 0, 1, 0^7, 1, 0^9, 2, 2)$, which is what it means for this ray to be shared: it is the Type II ray corresponding to the $1$-cusp labelled $41$, and it occurs as a limit of $\ias$ at either of the two $0$-cusps it joins [@AEGS25 Ex. 4.16].

Being Type II, the @{term:def:dual-complex} $\Gamma(\mcx_0)$ is a segment rather than a @{term:def:singular-integral-affine-surface/sphere}, here of [length]{.other-sense} one, and the central @{term:def:base-scheme/fiber} is
$$
\mcx_0 = \wV_1 \union_E \wV_2 ,
$$
two copies of the same $\wD_8$ @{term:def:dlt-involution-pair/involution-pair} glued along the [elliptic]{.other-sense} curves $E \in \abs{-K_{\wV_1}}$ with a [twist]{.other-sense} by $2$-torsion.

The @{term:def:enriques-surface/enriques-involution} flips the segment $\Gamma(\mcx_0)$, so the Enriques equator is not a subcomplex of $\Gamma(\mcx_0)$ [@AEGS25, Ex. 4.16].
The quotient central @{term:def:base-scheme/fiber} $\mcz_0$ is nonnormal. Its normalization is
$(\wV_1,E)$, and the conductor curve $E$ is self-glued by translation
by the nonzero $2$-torsion point. In this example the dlt quotient is
already the @{term:def:ksba-compactification/stable} model: $\overline{\mcz}_0=\mcz_0$
[@AEGS25, Ex. 4.16].
:::

## The polarized Coble locus

::: {.proposition #prop:gamma-co-2-line-stabilizer title="$\Gamma^{\mathrm{stab}}_{\Co, 2}$, the lattice stabilizer of the Heegner line"}

Let $\delta \in \ten$ be the $(-2)$ vector of @lem:coble-heegner-vector, so that $\delta^{\perp \ten} = T_\Co$, and let $\Gamma^{\mathrm{stab}}_{\Co, 2} \definedas \Stab_{\Orth(\ten)}(T_\Co)$ as in @sec-moduli-construction.
Then
$$
\Gamma^{\mathrm{stab}}_{\Co, 2} \;=\; \Stab_{\Orth(\ten)}(\ZZ\delta)
\;\containing\; \Stab_{\Orth(\ten)}(\delta) ,
$$
and the inclusion has @{term:def:index} $2$.
The @{term:def:group/group} $\Gamma_{\Co,2}$ is not this full @{term:def:group-orbit/stabilizer}: it is the @{term:def:transport-and-monodromy/monodromy-group} of the family of @def:coble-family-degree-two (@def:gamma-co-groups(5)), and @thm:gamma-co-is-the-stack-monodromy identifies it exactly with the positive part $R_{\gent}\cap\Orth^+(T_\Co)$. The full two-component @{term:def:group-orbit/stabilizer} is not the @{term:def:transport-and-monodromy/monodromy-group}.
:::

::: {.proof}

Write $\ten = U \oplus U(2) \oplus E_8(2)$ with $U = \ZZ u \oplus \ZZ w$ as in @lem:coble-heegner-vector, so $\delta = u - w$ and $T_\Co = \ZZ\zeta \oplus U(2) \oplus E_8(2)$ with $\zeta = u + w$.
A vector $x = au + bw + y$ with $y \in U(2) \oplus E_8(2)$ is @{term:def:orthogonal-complement/orthogonal} to $T_\Co$ exactly when $x \cdot \zeta = a + b = 0$ and $y$ is @{term:def:orthogonal-complement/orthogonal} to $U(2) \oplus E_8(2)$.
That @{term:def:lattice/lattice} is @{term:def:polarization/nondegenerate}, so $y = 0$ and $x = a\delta$.
Hence $T_\Co^{\perp \ten} = \ZZ\delta$.

An isometry $g$ of $\ten$ with $g(\ZZ\delta) = \ZZ\delta$ @{term:def:group-orbit/preserves} $\delta^{\perp \ten} = T_\Co$.
Conversely, if $g$ @{term:def:group-orbit/preserves} $T_\Co$, then it @{term:def:group-orbit/preserves} $T_\Co^{\perp \ten} = \ZZ\delta$.
So $\Stab_{\Orth(\ten)}(T_\Co) = \Stab_{\Orth(\ten)}(\ZZ\delta)$.

For $g$ in this @{term:def:group/group}, $g(\delta) \in \ZZ\delta$ and $g(\delta)^2 = -2$, so $g(\delta) = \epsilon(g)\,\delta$ with $\epsilon(g) \in \theset{\pm 1}$.
The map $\epsilon$ is a homomorphism with @{term:def:kernel-cokernel} $\Stab_{\Orth(\ten)}(\delta)$.
It is surjective, since $-\id_{\ten}$ @{term:def:group-orbit/preserves} $\ZZ\delta$ and $\epsilon(-\id_{\ten}) = -1$.
So the @{term:def:index} is $2$.
:::

::: {.corollary #cor:coble-root-orbit-unique title="The $(-2)$ vectors of $\ten$ form one $\gent$-orbit"}

Let $\delta \in \ten$ be the $(-2)$ vector of @lem:coble-heegner-vector.

1. Every $(-2)$ vector of $\ten$ lies in the $\gent$-orbit of $\delta$.

2. The @{term:def:codomain-of-a-map/image} in $\fentwo = \bD(\ten)/\gent$ of the union of the hyperplane sections $\bD(\alpha^{\perp})$ over all $(-2)$ vectors $\alpha \in \ten$ equals the @{term:def:codomain-of-a-map/image} of $\bD(\delta^{\perp})$, and the map $\bD(\delta^{\perp}) \to \fentwo$ factors through $\bD(\delta^{\perp})/\Stab_{\gent}(\ZZ\delta)$.
:::

::: {.proof}

(1) Let $\alpha \in \ten$ have $\alpha^2 = -2$.
By @thm:coble-heegner-line-unique there is $g \in \gent$ with $g(\ZZ\delta) = \ZZ\alpha$, so $g(\delta) = \pm\alpha$.
The isometry $-\id$ of $\lkt$ @{term:def:group-orbit/preserves} $\ten$ and $\tdp$. Its restriction $-\id_{\ten}$ lies in $\gent$ as defined in @def:gamma-co-groups: the @{term:def:metric-dual/discriminant-group} of $\ten$ has @{term:def:exponent-of-abelian-group/exponent} $2$, so the induced discriminant action is the identity.
Replacing $g$ by $-g$ when $g(\delta) = -\alpha$ gives an element of $\gent$ that sends $\delta$ to $\alpha$.

(2) By (1), for each $\alpha$ there is $g \in \gent$ with $g(\bD(\delta^{\perp})) = \bD(\alpha^{\perp})$, so the two hyperplane sections have the same @{term:def:codomain-of-a-map/image} in the quotient by $\gent$.
An element of $\Stab_{\gent}(\ZZ\delta)$ @{term:def:group-orbit/preserves} $\delta^{\perp}$ and hence $\bD(\delta^{\perp})$, and it identifies points of $\bD(\delta^{\perp})$ that already have the same @{term:def:codomain-of-a-map/image} in $\fentwo$.
So the map factors through the quotient by $\Stab_{\gent}(\ZZ\delta)$.
:::

## The KSBA stable pair

::: {.theorem #thm:fen2-ksba-pair title="The degree-$2$ Enriques stable pair"}

Let $Z$ be an @{term:def:enriques-surface} with ADE singularities and $[\mcl_Z] \in \Pic Z/\ZZ_2$ an @{term:def:ample-line-bundle} @{term:def:numerical-polarization} of @{term:def:numerical-polarization/degree} $2$, and put $M = \mcl_Z^{\tensor 2}$.
The @{term:def:linear-system-divisors/linear-system} $\abs{M}$ is @{term:def:base-point-free-linear-system/base-point-free} (@def:complete-linear-system) and defines a double cover $\rho \colon Z \to W$ of a quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} with $4A_1$ or $A_3 + 2A_1$ singularities.
The ramification divisor $R_Z \in \abs{M}$ of $\rho$ is @{term:def:ample-line-bundle}, and the pair $(Z, \eps R_Z)$ is log @{term:def:mmp-singularities/canonical} for $0 < \eps \ll 1$.
Hence $\fentwo$ has a compactification $\ksbacpt{\fentwo}$ in the KSBA moduli space of pairs $(Z, \eps R_Z)$ with semi log @{term:def:mmp-singularities/canonical} singularities, $K_Z \equiv 0$ and $R_Z$ an @{term:def:ample-line-bundle} $\QQ$-Cartier divisor [@AEGS25, Def. 2.10].
:::

::: {.proof}
The system and branch assertions are @prop:polarized-enriques-double-cover.
Since $K_Z$ is numerically trivial, $K_Z+\eps R_Z$ is @{term:def:ample-line-bundle} for every positive rational $\eps$.
The log @{term:def:mmp-singularities/canonical-pair} is therefore @{term:def:ksba-compactification/stable} for the stated small coefficients.
Taking the closure of the resulting locus of @{term:def:ksba-compactification/stable-pairs} gives the @{term:def:ksba-compactification/ksba-compactification} of [@AEGS25, Definition 2.10].
:::

::: {.definition #def:coble-descended-ramification title="The boundary divisor in a specified stable-pair family" defines="$R_{\bar S}$; r-bar-s|$R_{\bar S}$"}

Let $(\overline{\mathcal S},\eps\mathcal R)\to B$ be a family in the KSBA stack of degree-two Enriques pairs and their @{term:def:ksba-compactification/stable} limits [@AEGS25, Def. 2.10 and §5.3]. Its boundary on the Enriques locus is the ramification divisor of @thm:fen2-ksba-pair. For a @{term:def:base-scheme/fibre} $\bar S$ over $b\in B$, write @{term:def:coble-descended-ramification} for the restriction of the relative boundary to that @{term:def:base-scheme/fibre}.
$$
R_{\bar S}=\mathcal R|_{\bar S}.
$$
:::

For Type III @{term:def:base-scheme/fibres} the boundary of the folded @{term:def:coxeter-diagram} represents this divisor: a cycle at cusps $1$ and $5$, and a chain at cusps $2$, $3$ and $4$ [@AEGS25, §7.3]. A [comparison]{.other-sense} with a divisor constructed directly on a Coble quotient is part of the following question.

::: {.question #qst:coble-stable-pair title="Stability and divisor comparison for direct Coble quotients"}


Research: [research#669](https://github.com/dzackgarza/research/issues/669), [research#650](https://github.com/dzackgarza/research/issues/650).

Start with a punctured degree-two Coble cover family of @def:coble-family-degree-two and its contracted generic pairs $(Z,\eps\bar W)$ of @prop:coble-nodal-ksba-specialization. Construct the quotient and @{term:def:ksba-compactification/stable} contraction from a Kulikov or @{term:def:dlt-model} as required in @prob:stable-proj. Let $(\bar S,\eps R)$ be the resulting candidate, with $R$ obtained by specializing the assigned generic divisor through that construction.

Prove that $K_{\bar S}+\eps R$ is $\QQ$-Cartier and @{term:def:ample-line-bundle}, that $(\bar S,\eps R)$ is semi-log @{term:def:mmp-singularities/canonical}, and that the relative log pluricanonical sheaves satisfy the base-change condition for a KSBA family. Compare this family, including its divisor, with the Enriques specialization of @def:coble-descended-ramification.

A finite-cover argument must identify the pulled-back log @{term:def:canonical-bundle/canonical-divisor} and all ramification coefficients. For a normal degree-two quotient, the formula $R=\frac12\rho^*B$ with reduced $R$ requires $B$ to be the reduced codimension-one branch divisor, with ramification [index]{.other-sense} two over each component; it cannot be inferred from reducedness on the generic @{term:def:base-scheme/fibre}. The unresolved uniform ABCDE quotient [comparison]{.other-sense} is @qst:abcde-two-covers. For pairs on the smooth Coble resolution, the separate @{term:def:codomain-of-a-map/target} and its different log volume are @qst:coble-resolved-contracted-ksba-comparison and @prop:coble-two-pair-log-volumes.
:::

::: {.proposition #prop:coble-quarter-singularity title="The node fixed by the involution descends to a $\frac{1}{4}(1,1)$ point"}

Let $Y = \PP^1 \times \PP^1$ with $\tau(x,y) = (-x,-y)$, let $B = (f = 0)$ be a $\tau$-invariant curve of bidegree $(4,4)$, and let $X^\sharp = \theset{z^2 = f(x,y)}$ be the double cover of $Y$ branched along $B$ [@Hor77, p. 54].
Suppose that $B$ passes through exactly one $\tau$-fixed point $p$, that the quadratic term of $f$ at $p$ is @{term:def:polarization/nondegenerate}, and that $B$ is smooth away from $p$.
Let $\iota_{\Co}(x,y,z) = (-x,-y,-z)$; this is the formula of the @{term:def:enriques-surface/enriques-involution} $\ien$ (@def:enriques-surface) of @sec-aegs-projective.

1. The curve $B$ has an @{term:def:nodal-curve} at $p$, and $X^\sharp$ has an $A_1$ singularity over $p$ that $\iota_{\Co}$ fixes.

2. The quotient $\bar S = X^\sharp/\iota_{\Co}$ has a [cyclic]{.other-sense} quotient singularity of type $\frac{1}{4}(1,1)$ at the @{term:def:codomain-of-a-map/image} of this $A_1$ point.

3. Let $r \colon \wX \to X^\sharp$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, with exceptional curve $E$, let $\psi \colon \wX \to \wV$ be the quotient by the lift of $\iota_{\Co}$, and let $C = \psi(E)$. Then $C^2 = -4$ and $\abs{-2K_{\wV}} = \theset{C}$. The @{term:def:cells/morphism} $\mu \colon \wV \to \bar S$ induced by $r$ contracts $C$ to the $\frac{1}{4}(1,1)$ point and is an @{term:def:isomorphism-of-objects/isomorphism} over its complement.
:::

::: {.proof}

(1) The curve $B$ has an @{term:def:nodal-curve} at $p$ by @lem:node-condition.
By the proof of @prop:local-quarter, $X^\sharp$ is analytically $\theset{xy - z^2 = 0}$ over $p$, which is an $A_1$ singularity.
This point is $(p, 0)$, because $f(p) = 0$, and $\iota_{\Co}(p, 0) = (\tau(p), 0) = (p, 0)$.

(2) This is @prop:local-quarter.

(3) $C^2 = -4$ is computed in @sec-anti-bicanonical, and $\abs{-2K_{\wV}} = \theset{C}$ is @prop:antibicanonical-system.
Let $q \colon X^\sharp \to \bar S$ be the quotient map.
The resolution $r$ @{term:def:commutative-diagram/commutes} with the two @{term:def:endomorphism-monoid/involutions}, so it induces $\mu$ with $\mu \circ \psi = q \circ r$.
Hence $\mu(C) = q(r(E))$, which is the @{term:def:codomain-of-a-map/image} of the $A_1$ point, and by (2) this is the $\frac{1}{4}(1,1)$ point.
The curve $E$ is the ramification curve over $C$, so $(\psi^{-1}C)_{\mathrm{red}}=E$ and $\psi^*C=2E$.
Over the complement of the $A_1$ point, $r$ restricts to an equivariant @{term:def:isomorphism-of-objects/isomorphism} $\wX \setminus E \to X^\sharp \setminus r(E)$.
So $\mu$ restricts to an @{term:def:isomorphism-of-objects/isomorphism} $\wV \setminus C \to \bar S \setminus \mu(C)$.
Since $\mu$ contracts the entire unique anti-bicanonical divisor $C$, the @{term:def:discrepancy} formula gives $2K_{\wV}+C=\mu^*(2K_{\bar S})$, and therefore $2K_{\bar S}\sim0$ by @thm:coble-log-enriques-resolution.
:::

## The restricted ramification semifan

::: {.remark #rmk:restricted_ramification_semifan-status title="Normalized arithmetic restriction and effective markings"}

The normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} restriction is proved by @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures: the normalized closure of the degree-two Heegner locus is the @{term:def:semitoroidal-compactification} whose @{term:def:maximal-cone-of-fan/maximal-cones} are the full-dimensional intersections $\mathcal F^k\cap\delta^\perp$, $k=2,3,4,5$, with the induced faces and rank-two compatibility data. @thm:coble-pair-semifan computes those restricted @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} and their effective markings. The full setwise @{term:def:group-orbit/stabilizer} and normalization hypotheses of @rmk:coble-arithmetic-restriction-normalization are part of the statement, and the actual degree-two @{term:def:group/group} is handled by @thm:gamma-co-is-the-stack-monodromy and @thm:o2-positive-parabolic-families.

At cusp $3$ node $11$, relevance is not inherited from all ambient @{term:not:coxeter-polytope-faces/walls} with that restriction. The effective marking is the dihedral rule of @thm:semifan-restriction(3), applied to the intersection of the @{term:def:semitoroidal-compactification/semifan}. The @{term:def:hsd-arithmetic-subgroup/arithmetic} conclusions are fans at cusps $2,3,4$ and a nonfan at cusp $5$, with two raw ideal-ray incidences in the displayed cusp-$5$ chamber having infinite effective irrelevant @{term:def:hsd-parabolic-subgroup} before @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbit} identification.
:::

## Comparison with the KSBA compactification

::: {.question #qst:ksba_semitoroidal_comparison_residual title="Geometric comparison after normalized arithmetic restriction"}


Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

Let $Y_{\mathrm{con}}$ be the normalization of the reduced coarse KSBA closure $\bar\Delta$ of the contracted degree-two Coble pairs $(Z,\eps\bar W)$, and let $n\colon Y_{\mathrm{con}}\to\bar\Delta$ be its normalization @{term:def:cells/morphism} (@prop:coble-nodal-ksba-specialization; @cor:coble-degree-two-ksba-normalization). The @{term:def:isomorphism-of-objects/isomorphism} of $Y_{\mathrm{con}}$ with the restricted @{term:def:semitoroidal-compactification} is @cor:coble-polarized-semitoroidal-closures.

Construct the direct Coble degenerations, their quotient and @{term:def:ksba-compactification/stable} contraction from the integral affine and @{term:def:dlt-model/dlt-models} in @prob:restricted-semifan, and compare their classifying @{term:def:cells/morphism} with $n$. Determine the boundary @{term:def:base-scheme/fibres} of $n$, including any identifications of branches and their conductor data. For a geometrically defined additional boundary root, prove or refute the original common-cusp [equivalence]{.other-sense} of research#760 in @qst:no_moduli_loss, including its converse without fixing the remaining degeneration data. Retain separately research#759's [comparison]{.other-sense} of degenerations that differ only in their @{term:def:coble-marked-root/marked-root} and the explicitly constrained variant in that question. The case of cusp $5$ is @qst:cusp-five-stable-pairs.

The direct @{term:def:projective-variety/projective} [comparison]{.other-sense} and the four period-map compatibilities are @prob:comparison-theorem. If the intended compactification parameterizes the resolved pairs $(S,\frac12 C+\eps W)$, its [comparison]{.other-sense} with $Y_{\mathrm{con}}$ is the additional question @qst:coble-resolved-contracted-ksba-comparison; their log volumes differ by @prop:coble-two-pair-log-volumes.
:::

::: {.proposition #prop:ksba-period-extension-normalized-closure title="Period extension from normalized arithmetic restriction"}

The @{term:def:period-map/period-map} of the contracted degree-two pairs $(Z,\eps\bar W)$ extends from their normalized coarse KSBA closure $Y_{\mathrm{con}}$ of @qst:ksba_semitoroidal_comparison_residual to the Baily--Borel compactification of their fixed @{term:def:hsd-period-domain/period} quotient. This conclusion uses the contracted closure identified by @cor:coble-polarized-semitoroidal-closures. Extension from $Y_{\mathrm{res}}$ requires its [comparison]{.other-sense} in @qst:coble-resolved-contracted-ksba-comparison; no marked-root boundary Torelli assertion is needed for the contracted result.
:::

::: {.proof}

@cor:coble-polarized-semitoroidal-closures identifies the normalized closure with the @{term:def:semitoroidal-compactification} for the restricted @{term:def:semitoroidal-compactification/semifans}. Compose this existing identification with the semitoroidal @{term:def:cells/morphism} to the Baily--Borel compactification in @cor:toroidal-to-baily-borel. On the interior, the composite is the original @{term:def:period-map/period-map}.
:::


::: {.proposition #prop:marking-line-no-coble-lift title="The transported node class has no lift in $T_\Co$"}

Let $I=\ZZ\eta_I\subset T_\Co=\delta^\perp\subset T_\En$ be an @{term:def:isotropic-subspace/isotropic} line. Every lift of the transported node class $[\pm\delta]\in K_I/\{\pm1\}$ has the form $\pm\delta+k\eta_I$ and satisfies
$$
(\pm\delta+k\eta_I,\delta)=\mp2.
$$
Thus this class has no lift in $T_\Co$ and cannot be an additional $T_\Co$-root.
:::

::: {.proof}

Use $(\eta_I,\delta)=0$ and $\delta^2=-2$. At the printed marked cusps, the node class is label $8$ at cusps $3$ and $4$, and label $11$ at cusp $5$ (@thm:coble-cusp-admissibility). Its nonzero pairing with $\delta$ distinguishes it from the additional roots in each case.
:::

::: {.theorem #thm:face-irrelevant-marking title="Every admissible $T_\Co$-root at a marked cusp cuts the same cone of the restricted semifan"}

Let $[I]$ be a marked $0$-cusp among Sterk's cusps $3$, $4$ and $5$, with boundary @{term:def:lattice/lattice} $K_I = \eta_I^{\perp\ten}/\ZZ\eta_I$, fundamental chamber $\mathfrak{C}_I$ of the @{term:def:reflection-group} of $K_I$, and Enriques ramification @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_I$ whose @{term:def:generalized-coxeter-semifan/irrelevant-roots} are the @{term:def:folding-bc/foldings} of the @{term:def:generalized-coxeter-semifan/irrelevant-roots} of the K3 diagram (@prop:fen2-stable-limit-strata(1)).
For a simple root $r$ of $K_I$, that is a vertex of the @{term:def:coxeter-diagram} $G_I$ of the cusp, let $\mathfrak{f}(r)$ be the @{term:def:closed-cone/cone} of $\semifan{F}_I$ whose relative interior contains the relative interior of $r^{\perp}\intersect\mathfrak{C}_I$; it is unique, and one exists, because the relative interiors of the @{term:def:closed-cone/cones} of $\semifan{F}_I$ partition its support. This @{term:def:closed-cone/cone} differs from the restricted fan: the fan $r^{\perp}\intersect\semifan{F}_I$ lies in a hyperplane that depends on $r$, so two of them are compared only after an identification is chosen, whereas $\mathfrak{f}(r)$ is a @{term:def:closed-cone/cone} of the one @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_I$ and is comparable without one.

1. If $r$ is relevant then $\mathfrak{f}(r)=\mathfrak C_I^{\mathrm{gen}}\cap r^\perp=\mathfrak C_I^{\mathrm{gen}}\cap s_r(\mathfrak C_I^{\mathrm{gen}})$ is the corresponding codimension-one generalized face. It contains the original chamber @{term:def:facet-maximal-face/facet} and can be larger than it. If $r$ is irrelevant then $\mathfrak{f}(r)$ is the @{term:def:maximal-cone-of-fan/maximal-cone} $\mathfrak{C}_I^{\mathrm{gen}} = \bigcup_{h\in W^{\mathrm{irr}}_I} h(\mathfrak{C}_I)$ of $\semifan{F}_I$, and that value does not depend on which @{term:def:generalized-coxeter-semifan/irrelevant-root} $r$ is.

2. Every admissible $T_\Co$-root is irrelevant: at cusp $3$ Sterk's label $12$, at cusp $4$ his label $10$, at cusp $5$ his labels $12$, $13$ and $14$.

3. At cusp $5$ the three admissible $T_\Co$-roots lie in pairwise distinct classes of $K_5$ (`computations/reports/coble_coble-root-orbits-run.txt`), and
$$\mathfrak{f}(r_{12}) = \mathfrak{f}(r_{13}) = \mathfrak{f}(r_{14}) = \mathfrak{C}_5^{\mathrm{gen}} .$$


:::

::: {.proof}

**(1).** Near a point in the relative interior of the original chamber @{term:def:facet-maximal-face/facet}, the only two chambers are $\mathfrak C_I$ and $s_r\mathfrak C_I$. If $r$ is irrelevant, both lie in the same generalized chamber $L=\mathfrak C_I^{\mathrm{gen}}$ and their union contains a neighbourhood of that point, so the point lies in $\operatorname{relint}L$. If $r$ is relevant, the half-space formula of @thm:semifan-recognizable-divisor places $L$ and $s_rL$ on opposite sides of $r^\perp$. Their common @{term:def:facet-maximal-face/facet} is $L\cap r^\perp$: @{term:def:reflection-in-a-vector/reflection} fixes every point of this intersection, so it equals $L\cap s_rL$. Its relative interior contains the relative interior of the old @{term:def:facet-maximal-face/facet}, but it may extend beyond it. All irrelevant simple roots therefore have the same maximal-cone value. The corresponding unordered pair of adjacent @{term:def:maximal-cone-of-fan/maximal-cones} is $(L,L)$.
At cusps $3$ and $5$ the @{term:def:group/group} $W^{\mathrm{irr}}_I$ is infinite, so $\mathfrak{C}_I^{\mathrm{gen}}$ is not @{term:def:module-subcategories} and $\semifan{F}_I$ is not a fan [@AEGS25, Lemma 5.6, printed p. 611]; the @{term:def:maximal-cone-of-fan/maximal-cones} are still the unions of chambers and their $W$-images [@AEGS25, §5.2, printed p. 610], which is all that the argument uses.

**(2).** Each printed root of Sterk's diagram is a @{term:def:folding-bc} of the K3 roots of [@AEGS25, Fig. 5, printed p. 592], and by [@AEGS25, Def. 5.4, printed p. 611] a @{term:def:folded-root/folded-root} is irrelevant exactly when the roots it folds are outside the boundary $0$--$15$ of the square, respectively $2$--$18$ of the triangle [@AEGS25, §5.2, printed p. 610]. The folded constituents are (`computations/reports/coble_irrelevant-marking-face-run.txt`): cusp $3$, label $12$ is the @{term:def:folding-bc} of the printed nodes $21$, $17$, $17$, and labels $10$ and $11$ of $16$, $18$ and $21$, $19$, $19$; cusp $4$, label $10$ is the @{term:def:folding-bc} of $16$, $19$ and label $11$ of $17$, $18$; cusp $5$, label $11$ is the @{term:def:folding-bc} of $16$ and labels $7$, $9$, $12$, $13$, $14$ of $20$, $21$, $17$, $18$, $19$. Every constituent lies in $16$--$21$, so each of the listed roots is irrelevant. At cusp $5$ the printed order and the library's vertex order differ, and the eight permutations carrying one labelled Gram matrix to the other give the same set of printed labels; at cusps $3$ and $4$ the two orders agree.
The count $3+0$ in [@AEGS25, Lemma 5.8, p. 611] concerns Type II and Type III rays, hence divisors. Zero Type III rays does not mean that no higher-dimensional Type III @{term:def:closed-cone/cones} or relevant @{term:def:facet-maximal-face/facets} remain. The irrelevance assertion here is proved by the explicit folded constituents, not by that ray count.

**(3).** For two of the three root vectors $r_a$, $r_b$ the record computes the @{term:def:rank-of-free-module/rank} over $\QQ$ of the pair $(\eta_5, r_a - r_b)$ and obtains $2$ in all three cases. A difference in $\eta_5^{\perp\ten}$ that is not a rational multiple of $\eta_5$ represents a nonzero class in $K_5$, so the three classes are distinct. With (2) each of the three is irrelevant, so (1) gives the common value $\mathfrak{C}_5^{\mathrm{gen}}$. At cusps $3$ and $4$ there is one admissible root.

For the three indicated roots the @{term:def:group-orbit/orbit} problem, including the reading in the cusp quotient, is decided by @prop:coble-root-orbits-cusp-five. Its discriminant-block invariant is preserved by the whole @{term:def:group/group} $R_{\gent}$. It also exhibits an integral orientation-preserving symmetry fixing the cusp and interchanging labels $13$ and $14$. Thus the @{term:def:group-orbit/orbit} partition is $\{12\},\{13,14\}$ both for $R_{\gent}$ and, by @thm:gamma-co-is-the-stack-monodromy, for $\Gamma_{\Co,2}$.

:::

## The node class and additional boundary roots

::: {.definition #def:coble-marked-root title="The node class and its image at a marked cusp" defines="$K_I$; vanishing class; nu-xi|$\nu_\xi$; marked root; kappa-i-xi|$\kappa_{[I]}(\xi)$; marked-roots|marked roots; Vanishing classes"}

Let $\xi$ be a transverse smoothing of the @{term:def:nodal-k3-surface/nodal} K3 cover $X^\sharp$ in @prop:coble-quarter-singularity, with smooth Enriques K3 covers over the punctured smoothing disc, as constructed in @prop:coble-nodal-ksba-specialization. Choose a marking of its nearby anti-invariant integral cohomology by $T_\En$. Write $\nu_\xi\in T_\En/\{\pm1\}$ for the @{term:def:coble-marked-root/vanishing-class} of the node.

For a degeneration of such @{term:def:nodal-k3-surface/nodal} covers towards a marked cusp $I=\ZZ\eta_I$, also specify a compatible transverse smoothing and @{term:def:transport-and-monodromy/parallel-transport} of this class. When $\nu_\xi\perp\eta_I$, put
$$
K_I=\eta_I^{\perp T_\En}/\ZZ\eta_I,\qquad
\kappa_{[I]}(\xi)=[\nu_\xi]\in K_I/\{\pm1\}.
$$
The term @{term:def:coble-marked-root/marked-root} in this definition denotes this transported node class.
:::

::: {.proposition #prop:coble-marking-class-is-heegner title="The node class defines the Coble Heegner branch"}

For the transverse smoothing in @def:coble-marked-root:

1. The central resolved quotient has the unique curve $C\in|-2K_S|$ of @prop:coble-quarter-singularity. The exceptional curve of the resolved K3 cover is $E=(\psi^{-1}C)_{\mathrm{red}}$, and $\psi^*C=2E$.
2. The nearby @{term:def:coble-marked-root/vanishing-class} is @{term:def:saturation/primitive}, has square $-2$, and is anti-invariant under the nearby @{term:def:enriques-surface/enriques-involution}.
3. Its Hodge locus is the local Coble Heegner branch. In a marking identifying that branch with $\delta^\perp$ for the vector of @lem:coble-heegner-vector, $\nu_\xi=\pm\delta$. Along a degeneration within this fixed marked branch, $\kappa_{[I]}(\xi)=[\pm\delta]$ whenever $I\subset\delta^\perp$.

:::

::: {.proof}

The first assertion is @prop:coble-quarter-singularity(3), with the ramification multiplicity of the double cover written explicitly. After the quadratic @{term:def:base-scheme/base-change} of the transverse $A_1$ smoothing, simultaneous resolution identifies the @{term:def:coble-marked-root/vanishing-class} with the class of $E$ (@prop:coble-nodal-ksba-specialization). @{term:not:divisor-adjunction/initial-adjunction} on the resolved @{term:def:k3-surface/k3-surface} gives $E^2=-2$, and an integral class of square $-2$ is @{term:def:saturation/primitive}.

On the nearby Milnor @{term:def:base-scheme/fibre} the @{term:def:endomorphism-monoid/involution} $(x,y,z)\mapsto(-x,-y,-z)$ has no fixed point: its only possible fixed point is the origin, which lies only on the singular @{term:def:base-scheme/fibre}. The Milnor @{term:def:base-scheme/fibre} has the cohomology of $S^2$. Its equivariant Lefschetz number is zero, since a @{term:def:free-group-action/free} @{term:def:endomorphism-monoid/involution} admits a triangulation with simplices in exchanged pairs. Thus $1+\operatorname{tr}(\iota^*|H^2)=0$, and the @{term:def:coble-marked-root/vanishing-class} is anti-invariant. The nearby anti-invariant @{term:def:lattice/lattice} is $T_\En$ [@AEGS25, Lemma 2.4 and Defs. 2.5--2.7].

In the simultaneous resolution, the exceptional class becomes algebraic precisely on the local @{term:def:nodal-curve/nodal} discriminant. Hence the @{term:def:period-map/period} equation of that branch is $(\omega,\nu_\xi)=0$. The Coble divisor is this @{term:def:nodal-curve/nodal} discriminant [@AEGS25, Def. 2.7 and the following discussion; @DK13, §8]. Identifying the branch with $\delta^\perp$ identifies its rational normal line with $\QQ\delta$. Two @{term:def:saturation/primitive} integral normals of square $-2$ differ by sign, so $\nu_\xi=\pm\delta$. @{term:def:transport-and-monodromy/initial-parallel-transport} within this marked branch @{term:def:group-orbit/preserves} the normal line. If $\eta_I\perp\delta$, its @{term:def:codomain-of-a-map/image} in $K_I/\{\pm1\}$ is defined and equals $[\pm\delta]$.
:::

::: {.remark #rmk:coble-marked-root-scope title="The node class and a root in $T_\Co$"}

The node class lies on $\ZZ\delta$, whereas $T_\Co=\delta^\perp$. At a cusp $I\subset T_\Co$, every lift $\pm\delta+k\eta_I$ has nonzero pairing with $\delta$ (@prop:marking-line-no-coble-lift). Consequently no additional root with a lift in $T_\Co$ is this node class. In the printed cusp-five diagram the node class is label $11$, while the additional $T_\Co$-roots are labels $12,13,14$ (@thm:coble-cusp-admissibility). Their @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbit} partition is @prop:coble-root-orbits-cusp-five. A geometric assignment of one of these additional roots to an actual degeneration is required in @qst:no_moduli_loss.
:::

::: {.remark #rmk:coble-marking-conventions title="Ambient markings and a fixed Coble Heegner branch"}

The Coble marking identifies the anti-invariant @{term:def:lattice/lattice} of a resolved cover with the fixed @{term:def:lattice/lattice} $T_\Co$; this @{term:def:lattice/lattice} need not equal the surface's @{term:not:k3-automorphism-data/transcendental-lattice} at a special @{term:def:period-map/period} (@def:coble-moduli-functor). Its degree-two marking changes are governed by $\Gamma_{\Co,2}$ (@def:gamma-co-groups).

An ambient Enriques marking identifies the nearby Enriques anti-invariant @{term:def:lattice/lattice} with $T_\En$. Changing it by $g\in\gent$ changes both the @{term:def:period-map/period} and the Heegner normal:
$$
(\omega,\ZZ\delta)\longmapsto(g\omega,\ZZ g\delta),\qquad
g(T_\Co)=(g\delta)^\perp.
$$
The simultaneous quotient and its @{term:def:group-orbit/stabilizers} are computed in @prop:coble-ambient-marking-comparison. A geometric additional root in a fixed $T_\Co$ is the separate datum sought in @qst:no_moduli_loss.
:::

::: {.lemma #lem:coble-root-separation-transport title="Root separation and the normalization morphism"}

Let $n\colon Y_{\mathrm{con}}\to\bar\Delta$ be the normalization @{term:def:cells/morphism} in @qst:ksba_semitoroidal_comparison_residual. Let $\mathscr S$ be a collection of actual geometrically root-marked degenerations at a fixed cusp $I$, with maps
$$
\pi\colon\mathscr S\to Y_{\mathrm{con}}(\CC),\qquad
q=n\circ\pi\colon\mathscr S\to\bar\Delta(\CC),\qquad
\kappa\colon\mathscr S\to\mathscr R_I,
$$
where $q$ assigns the @{term:def:isomorphism-of-objects/isomorphism} class of the @{term:def:ksba-compactification/stable} limit and $\mathscr R_I$ is the set of additional root classes modulo $\Stab_{\Gamma_{\Co,2}}(I)$. Assume that $\kappa$ is constant on the @{term:def:base-scheme/fibres} of $\pi$.

1. Different $\kappa$-values imply different points of $Y_{\mathrm{con}}$.
2. They imply nonisomorphic @{term:def:ksba-compactification/stable} limits if $n$ is @{term:def:injective-map/injective} on $\pi(\mathscr S)$.
3. Without this injectivity hypothesis, separation of @{term:def:ksba-compactification/stable} limits is equivalent to constancy of $\kappa$ on the @{term:def:base-scheme/fibres} of $q$.
:::

::: {.proof}

The first assertion is the contrapositive of the fibre-constancy hypothesis. For the second, compose the resulting inequality with the @{term:def:injective-map/injective} restriction of $n$. The third states exactly that $q(\xi_1)=q(\xi_2)$ implies $\kappa(\xi_1)=\kappa(\xi_2)$; its contrapositive is the desired separation.
:::

::: {.remark #rmk:coble-transport-hypotheses title="The geometric hypotheses of root separation"}

The additional root assignment $\kappa$ and its constancy on stable-pair @{term:def:base-scheme/fibres} are the construction and recovery questions in @qst:no_moduli_loss. At cusp $5$, the two @{term:def:hsd-arithmetic-subgroup/arithmetic} root @{term:def:group-orbit/orbits} map to one Baily--Borel zero-cusp, and their @{term:not:coxeter-polytope-faces/walls} cut the same restricted @{term:def:semitoroidal-compactification/semifan} @{term:def:closed-cone/cone} (@prop:coble-root-orbits-cusp-five; @thm:face-irrelevant-marking).
:::

::: {.remark #rmk:coble-transport-failure title="The unpolarized arithmetic quotient forgets the additional polarization data"}

The universal cover-stack @{term:def:transport-and-monodromy/monodromy-groups} of @def:gamma-co-groups(1) and @def:gamma-co-groups(5) satisfy $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T)\subset\Gamma_\Co=\Orth^+(T)$ by @thm:gamma-co-is-the-stack-monodromy. Their @{term:def:hsd-arithmetic-subgroup/arithmetic} forgetful map has generic @{term:def:degree-of-finite-morphism/degree} $67\,456$, and the four polarized zero-cusps map to the single unpolarized zero-cusp. The transposition of the two roots in the full @{term:def:lattice-isometries} recorded in `computations/reports/coble_760-witness-12-13-run.txt` does not preserve the required marked discriminant blocks.
:::


::: {.definition #def:coble-additional-root-marking title="Additional root data on a Coble degeneration" defines="additional root marking; additional root markings"}

Let $\xi$ consist of a family in the classical cover locus $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ of @def:coble-family-degree-two over a punctured disc, together with a KSBA extension of its contracted pairs. After a finite @{term:def:base-scheme/base-change} assume unipotent monodromy, and choose a marking of the nearby anti-invariant local system on the universal cover of the punctured disc. Let $N$ be its logarithm of monodromy and $I=\ZZ\eta_I$ its chosen marked zero-cusp: in Type III, $I_{\QQ}=\operatorname{im}N^2$; in Type II, choose $I_{\QQ}\subset\operatorname{im}N$.

An @{term:def:coble-additional-root-marking} is a class
$$
r=[w]\in\qty{(I^\perp\cap T_\Co)/I}/\{\pm1\},
\qquad w^2=-2,\quad (\exp N-1)w\in I.
$$
A monodromy-invariant lift $w$ in the nearby @{term:def:lattice/lattice} additionally satisfies $Nw=0$; its existence is imposed only when required by the geometric construction. An @{term:def:isomorphism-of-objects/isomorphism} of these data is an @{term:def:isomorphism-of-objects/isomorphism} of the punctured cover and @{term:def:numerical-polarization/polarization} and of the extended stable-pair families, compatible with contraction, whose induced marking change $g\in\Gamma_{\Co,2}$ carries $I$, $N$ and $r$ to the corresponding @{term:def:codomain-of-a-map/target} data. [Comparisons]{.other-sense} after finite @{term:def:base-scheme/base-change} use a common @{term:def:base-scheme/base-change} for both families.
:::

::: {.question #qst:no_moduli_loss title="Geometric realization and recovery of an additional boundary root"}

Fix the degree-two contracted-pair moduli problem and the family data of @def:coble-additional-root-marking. Which @{term:def:coble-additional-root-marking/additional-root-markings} are realized by the @{term:cons:lefschetz-periods/vanishing-cycles}, component, conductor or branch constructions in the integral affine, Kulikov and @{term:def:dlt-model/dlt-models} of @prob:restricted-semifan? Construct this geometric subcategory and its forgetful @{term:def:cells/morphism} to the KSBA stack. The monodromy condition is a @{term:def:lattice/lattice} condition; realization requires the specified class to be identified in that geometric construction.

**Original common-cusp [equivalence]{.other-sense} (research#760).** For two such geometrically realized degenerations $\xi_1,\xi_2$ at the same marked cusp $I$, does
$$
(\bar S_1,\eps R_1)\cong(\bar S_2,\eps R_2)
\quad\Longleftrightarrow\quad
r_2\in\Stab_{\Gamma_{\Co,2}}(I)\cdot r_1
$$
hold? In the forward direction, determine how an @{term:def:isomorphism-of-objects/isomorphism} of the actual @{term:def:ksba-compactification/stable-pairs} induces the specified root transport; in the converse direction, determine whether root transport induces an @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:ksba-compactification/stable-pairs}. The original statement in [research#760](https://github.com/dzackgarza/research/issues/760) includes both directions. It does not require equality of the monodromy @{term:def:closed-cone/cones} or rays, polarized integral affine models, limiting mixed Hodge structures or their extensions, or component and conductor gluing. The @{term:def:isomorphism-of-objects/isomorphism} on the left is an @{term:def:isomorphism-of-objects/isomorphism} of the central @{term:def:ksba-compactification/stable-pairs}; it is not an @{term:def:isomorphism-of-objects/isomorphism} of the [complete]{.other-sense} degeneration data of @def:coble-additional-root-marking.

**Original restricted recovery question (research#759).** Retain separately the assertion that two degenerations that "differ only in their @{term:def:coble-marked-root/marked-root}", with those roots in different acting-group @{term:def:group-orbit/orbits}, have nonisomorphic @{term:def:ksba-compactification/stable-pairs}. This is the wording of [research#759](https://github.com/dzackgarza/research/issues/759). Its condition on the other data must be made precise in the geometric construction; it is not a restriction on the broader [equivalence]{.other-sense} above.

**Explicit fixed-data variant.** One may also ask the converse after fixing the monodromy @{term:def:closed-cone/cone} or ray, polarized integral affine model, limiting mixed Hodge structure including extension data, and component and conductor gluing. This is a separately constrained variant. Neither its [equivalence]{.other-sense} with research#759's "differ only" condition nor its [equivalence]{.other-sense} with the broader research#760 statement has been proved; it does not replace either original question.

A proof must show how the actual @{term:def:ksba-compactification/stable-pair} determines the geometric root @{term:def:group-orbit/orbit}, or how the specified root transport produces an @{term:def:isomorphism-of-objects/isomorphism}. A counterexample must give actual degenerations with the required geometric additional roots and compare their @{term:def:ksba-compactification/stable} limits. For the broader research#760 converse, varying the ray or [elliptic]{.other-sense} modulus is allowed; such variation alone does not invalidate a candidate. For the fixed-data variant, the enumerated data must remain fixed. Changing an ambient marking is governed by @prop:coble-ambient-marking-comparison. The Type II construction in @prop:coble-type-ii-root-does-not-determine-pair realizes the contracted node class $[\pm\delta]$, which is excluded from the additional-root problem by @prop:marking-line-no-coble-lift; the missing additional-root realization, rather than variation of its [elliptic]{.other-sense} modulus, prevents that construction from deciding research#760.
:::

::: {.proposition #prop:coble-ambient-marking-comparison title="Changing the Heegner normal also changes its perpendicular lattice"}

Put $\Gamma=\gent$, and for a root $\alpha\in\Gamma\delta$ let
$$
D_\alpha=\Omega(T_\En)\cap\PP(\alpha^\perp\otimes\CC),\qquad
G_\alpha=\Stab_\Gamma(\ZZ\alpha),
$$
where $\Omega(T_\En)$ is the two-component @{term:def:hsd-period-domain}. There is an [equivalence]{.other-sense} of @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient groupoids
$$
[D_\delta/G_\delta]\ \simeq\
\bqty{\coprod_{\ZZ\alpha\in\Gamma\cdot\ZZ\delta}D_\alpha\ /\ \Gamma},
$$
where the components on the right are labelled by the normal line. For $g\in\Gamma$,
$$
g(\delta^\perp)=(g\delta)^\perp,\qquad
G_{g\delta}=gG_\delta g^{-1}.
$$

In particular, if $h_0\delta=r_{12}$, $a r_{12}=r_{13}$ and $h_1=a h_0$ with $a,h_0\in\Gamma$, the simultaneous pairs
$$
(h_0\omega,\ZZ r_{12}),\qquad (h_1\omega,\ZZ r_{13})
$$
represent isomorphic objects of the groupoid on the right. They do not give two distinct root-marked points of the fixed-branch quotient on the left.
:::

::: {.proof}

The disjoint union is the induced $\Gamma$-space $\Gamma\times^{G_\delta}D_\delta$: the map sends $[g,\omega]$ to the point $g\omega$ in the component labelled $\ZZ g\delta$. If $g_1\delta$ and $g_2\delta$ span the same line, then $g_2^{-1}g_1\in G_\delta$, which gives both injectivity and the stated [equivalence]{.other-sense} after quotienting by $\Gamma$. The formulas for perpendicular @{term:def:lattice/lattices} and @{term:def:group-orbit/stabilizers} follow by applying the isometry $g$.

The element $a$ carries the first simultaneous pair to the second. Returning each pair to the fixed branch by $h_0^{-1}$ and $h_1^{-1}$ gives $(\omega,\ZZ\delta)$ in both cases. The @{term:def:arithmetic-group} acting on the fixed Coble @{term:def:lattice/lattice} is the restriction of $G_\delta$ to $\delta^\perp$, namely $R_\gent$; on a chosen component it is $\Gamma_{\Co,2}$ (@prop:coble-root-line-restriction; @thm:gamma-co-is-the-stack-monodromy). By contrast, $a$ acts from $r_{12}^\perp$ to $r_{13}^\perp$. Comparing $r_{12}$ and $r_{13}$ inside the original $\delta^\perp$ under $R_\gent$ concerns a different action.

Thus the valid @{term:def:group-orbit/orbit} inequality of @prop:coble-root-orbits-cusp-five does not convert this change of ambient marking into a counterexample to @qst:no_moduli_loss. The identity
$$
h_1^{-1}r_{13}=h_0^{-1}r_{12}=\delta
$$
is an equality of coordinates of one class; it proves no geometric realization of an additional root. Moreover, the zero monodromy coordinates in @ex:ias-cusp-five-stable-limit impose orthogonality to the monodromy invariant, not the @{term:def:period-map/period} equation $(\omega,r)=0$. That Enriques example alone therefore does not identify its punctured family with a prescribed Coble Heegner family.
:::

::: {.example #ex:coble-cusp-five-type-ii-rays title="Two cusp-five Type II rays orthogonal to the same root"}

Use the roots and Gram matrix of @prop:coble-root-orbits-cusp-five, with $\eta=\eta_5$ and $r_{11}=-\delta$. The two vectors
$$
\begin{aligned}
\lambda_A&=r_1+r_2+r_3+r_4+r_{10}+r_{11}+r_{12}\\
 &=(2,2,7,7,-4,4,6,8,6,4,2,1)^t,\\
\lambda_B&=r_1+r_2+r_{10}+r_{11}+r_{14}\\
 &=(2,2,6,7,-4,3,5,6,4,3,2,1)^t
\end{aligned}
$$
are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} in $\eta^\perp\cap\delta^\perp\cap r_{12}^\perp$. They define the Type II rays $\RR_{\geq0}[\lambda_A]$ and $\RR_{\geq0}[\lambda_B]$ in the real cusp space
$$
\qty{((\ZZ\eta)^\perp\cap T_\Co)/\ZZ\eta}\otimes\RR.
$$
Their pairings with $r_1,\ldots,r_{14}$ are
$$
(0,0,0,0,2,0,0,2,4,0,0,0,0,2),\qquad
(0,0,2,0,0,0,2,2,2,0,0,0,0,0).
$$
The zero-pairing diagrams are
$$
\widetilde C_6[1,2,3,4,10,11,12]+\widetilde C_2[6,7,13],
\qquad
\widetilde C_4[1,2,10,11,14]+\widetilde C_4[4,5,6,12,13].
$$
Every connected component contains a relevant vertex, so both rays survive the AEGS @{term:def:refinement-coarsening-of-fan/coarsening} (see [@AEGS25, Lemma 5.8 and Fig. 10]).
:::

::: {.proof}

Multiplication by the Gram matrix $U\perp2U\perp(-2C_{E_8})$ gives the displayed pairings and the equalities $\lambda_*^2=(\lambda_*,\eta)=(\lambda_*,\delta)=(\lambda_*,r_{12})=0$. The last coordinate is $1$, so the vectors are @{term:def:saturation/primitive}. The Gram matrices on the two zero-pairing sets give the displayed affine diagrams in the convention of [@AEGS25, §6.4 and Fig. 10]. Their relevant vertices include $1,2,3,4,10$ and $6$ in the first case, and $1,2,10$ and $4,5,6$ in the second. This proves survival by the criterion of @prop:fen2-stable-limit-strata. The coordinate calculation is reproduced in the committed computation report for the cusp-five Type II rays.

The corresponding @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:period-map/period} arcs require the projection to the tube-coordinate space. Put
$$
f_0=\frac{e+f}{4}-\frac{\eta}{16},\qquad
V=(\QQ\eta+\QQ f_0)^\perp\cap\delta^\perp.
$$
Direct pairing gives $f_0^2=0$, $(f_0,\eta)=1$, $(f_0,\delta)=0$ and $(f_0,\lambda_A)=(f_0,\lambda_B)=1$. Hence
$$
\widehat\lambda_*=\lambda_*-(f_0,\lambda_*)\eta=\lambda_*-\eta\in V,\qquad
\widehat\lambda_*^2=0.
$$
Choose $z_*^0\in V\otimes\CC$ whose imaginary part lies in the @{term:not:reflection-groups-sign-convention/positive-cone} containing $\widehat\lambda_*$ in its closure. Define the rational endomorphism $N_*$ by
$$
N_*\eta=0,\qquad N_*f_0=\widehat\lambda_*,
\qquad N_*v=-(v,\widehat\lambda_*)\eta\quad(v\in V).
$$
It is skew-adjoint and $N_*^2=0$. Choose $m_*>0$ clearing its denominators and then take a further multiple so that $\exp(m_*N_*)=1+m_*N_*$ acts trivially on the finite @{term:def:metric-dual/discriminant-group}. The @{term:def:path-connectedness} $\exp(tN_*)$, $0\leq t\leq m_*$, joins it to the identity in the real @{term:def:lattice-isometries}, so it @{term:def:group-orbit/preserves} the @{term:def:hsd-period-domain/period} component. Thus it belongs to the @{term:conv:stable-subgroup/stable} positive subgroup, hence to $\Gamma_{\Co,2}$. Set
$$
z_*(t)=z_*^0+\frac{\log t}{2\pi i}m_*\widehat\lambda_*,
\qquad
\Omega_*(t)=f_0+z_*(t)-\tfrac12(z_*(t),z_*(t))\eta.
$$
These expressions satisfy
$$
\Omega_*^2=0,\qquad
(\Omega_*,\eta)=1,\qquad
(\Omega_*,\delta)=0,\qquad
(\Omega_*,\overline{\Omega_*})=2(\operatorname{Im}z_*,\operatorname{Im}z_*)>0
$$
for sufficiently small $|t|>0$. Indeed, $V$ has @{term:def:signature} $(1,8)$, and, writing $y_0=\operatorname{Im}z_*^0$ and $T=-\log|t|/(2\pi)$, the last square is
$$
(y_0+Tm_*\widehat\lambda_*)^2
=y_0^2+2Tm_*(y_0,\widehat\lambda_*)>0.
$$
The logarithm of monodromy has @{term:def:codomain-of-a-map/image} $\QQ\eta+\QQ\widehat\lambda_*$ and square zero. Its limiting @{term:def:isotropic-subspace/isotropic} plane is therefore
$$
J_*=\QQ\eta+\QQ\lambda_*\subset T_\Co\otimes\QQ.
$$

The projection is necessary. Substituting $\lambda_*$ itself for $\widehat\lambda_*$, while keeping $z_*^0\perp f_0$, would give
$$
\Omega_*(t)^2=2(f_0,z_*(t))
=\frac{m_*\log t}{\pi i},
$$
so those unprojected expressions are not @{term:def:period-map/periods}. These arcs establish the @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner incidence. The [exact]{.other-sense} component types on its intersection with the Type II stable-pair strata are part of @qst:cusp-five-stable-pairs.
:::

::: {.proposition #prop:coble-type-ii-root-does-not-determine-pair title="The fixed Heegner root does not determine a Type II stable pair"}

Fix $0<\eps\ll1$ and the contracted-pair closure $Y_{\mathrm{con}}$ of @qst:ksba_semitoroidal_comparison_residual. Let $I=\ZZ\eta_5$, and let $J=T_\Co\cap J_*$ be the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane associated with either rational plane $J_*$ of @ex:coble-cusp-five-type-ii-rays. There are two actual degenerations of degree-two contracted Coble pairs to Type II @{term:def:ksba-compactification/stable} limits above this boundary curve with different [elliptic]{.other-sense} $j$-invariants. Their @{term:def:ksba-compactification/stable-pairs} are nonisomorphic, while the transported node class in the fixed Heegner branch is $[\pm\delta]$ for both.
:::

::: {.proof}

The Baily--Borel @{term:def:hsd-boundary-component} associated with $J$ is an @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of one half-plane in $\PP(J_\CC)\setminus\PP(J_\RR)$ (@prop:coble-boundary-modular-cover-degrees). Its map to the Enriques @{term:def:hsd-boundary-component} uses the same rational @{term:def:isotropic-subspace/isotropic} plane and the identity on the upper half-plane. The resulting [elliptic]{.other-sense} $j$-function is nonconstant. The @{term:def:cells/morphism} from $Y_{\mathrm{con}}$ to the Baily--Borel compactification is proper and surjective: it extends the interior @{term:def:period-map/period-map} by @prop:ksba-period-extension-normalized-closure, and its @{term:def:closed-subset/closed} [image]{.other-sense} contains the dense @{term:def:hsd-arithmetic-subgroup/arithmetic} interior. Choose points $p_1,p_2\in Y_{\mathrm{con}}$ over two points of the open $J$-boundary curve with different $j$-values.

By @prop:coble-polarized-actual-period-loci, there is a dense algebraic open $U\subset Y_{\mathrm{con}}$ whose points are the actual contracted pairs of @prop:coble-nodal-ksba-specialization. Let $\Phi\colon B\to U$ be the forward classifying map of the classical non-unigonal Horikawa parameter family in @prop:coble-nodal-ksba-specialization and [@DK13, §8]. Its @{term:def:codomain-of-a-map/source} is the finite-type open of $\tau$-invariant $(4,4)$ sections on $\PP^1\times\PP^1$ vanishing at a chosen $\tau$-fixed point for which the branch curve has an @{term:def:nodal-curve} there and no other singularities. The double covers, both resolved @{term:def:endomorphism-monoid/involutions}, quotient resolutions and ruling classes give actual degree-two Coble cover and @{term:def:numerical-polarization/polarization} data, with contracted pairs $(Z,\eps\bar W)$.

The contracted-pair locus $U$ is dense. To prove dominance of $\Phi$, write $\mathcal P$ for the @{term:def:period-map/period-map} of $B$ and $\mathcal P_U$ for the actual-pair @{term:def:period-map/period-map}. The proof of @cor:coble-degree-two-ksba-normalization gives generic injectivity of $\mathcal P_U$: it first recovers the resolution, exceptional curve and @{term:def:numerical-polarization/polarization} from the pair, and only then applies the @{term:def:period-map/period} identifications; on the dense Horikawa locus $\Phi(b)$ is the contracted pair of the *same* resolved K3 cover with its @{term:def:numerical-polarization/polarization} and contraction, so $\mathcal P_U\circ\Phi=\mathcal P$. By @prop:one-node-period-image, $B$ has dimension $11$, its @{term:def:period-map/period} @{term:def:injective-map/fibres} are two-dimensional, and $\mathcal P(B)$ contains a nonempty open of the nine-dimensional @{term:def:hsd-period-domain/period} component. Generic injectivity of $\mathcal P_U$ and $\mathcal P_U\circ\Phi=\mathcal P$ therefore make $\Phi$ dominant.

Because $\Phi$ is of finite type, Chevalley's theorem now gives a nonempty open $V\subset U$ contained set-theoretically in $\Phi(B)$. After shrinking to $V$, choose through each $p_i$ an integral curve with generic point in $V$, using suitable hyperplane sections and a component not contained in the @{term:def:closed-subset/closed} complement, and normalize the curve. A local branch gives a discrete valuation ring and a map to the KSBA coarse moduli space. If $\eta_i$ is the generic point, membership $\eta_i\in V\subset\Phi(B)$ is pointwise, so $B_{\eta_i}$ is nonempty. It is of finite type over $K_i=\CC(C_i)$, hence has a @{term:def:closed-subset/closed} point whose residue field $K_i'$ is finite over $K_i$ by Hilbert's Nullstellensatz. Normalize $C_i$ in $K_i'$. Finitely many ring elements spread to a common nonempty open of the normalized curve, after deleting finitely many points. Choosing such a point supplies the actual cover, both @{term:def:endomorphism-monoid/involutions} and @{term:def:numerical-polarization/polarization} as well as the contracted pair over that punctured curve.

@{term:def:ksba-compactification/initial-stable} reduction, after a further finite @{term:def:base-scheme/base-change}, extends the contracted generic pair to a family in the proper KSBA stack. Its coarse specialization is $n(p_i)$ by separatedness. The compact stable-pair moduli problem is that of [@AEGS25, §2.4 and Thm. 5.9].

The proof of [@AEGS25, Thm. 5.9, printed p. 612] recovers the Type II $j$-invariant from the @{term:def:ksba-compactification/stable-pair}: it is the invariant of an [elliptic]{.other-sense} double curve, or of the double cover of a rational double curve branched at its four distinguished $A_1$ points. Consequently the two @{term:def:ksba-compactification/stable-pairs} cannot be isomorphic. Their transported node lines are both $\ZZ\delta$ in the fixed Coble branch, by @prop:coble-marking-class-is-heegner; since $I\perp\delta$, the corresponding cusp classes are $[\pm\delta]$.

This construction gives nonisomorphic Type II @{term:def:ksba-compactification/stable} limits with the same contracted node class.
:::

::: {.theorem #thm:no-moduli-loss title="The arithmetic marked-root quotient at the marked cusps"}

For the marked cusp $[I]$ use the admissible $T_\Co$-roots of @thm:face-irrelevant-marking(2), with their cusp-quotient classes, and the action of the @{term:def:group-orbit/stabilizer} of its @{term:def:isotropic-subspace/isotropic} line in the actual degree-two @{term:def:transport-and-monodromy/monodromy-group}. At cusp $2$ no such root exists, the marking line being a different class. At cusps $3$ and $4$ there is one indicated root each. At cusp $5$ the three indicated roots give exactly two @{term:def:group-orbit/orbit} classes $\{12\}$ and $\{13,14\}$. Forgetting the root maps these two decorated cusp classes to the same unmarked Baily--Borel zero-cusp.

:::

::: {.proof}
The enumerated admissible roots are @prop:marking-line-no-coble-lift and @thm:face-irrelevant-marking(2). For the three at cusp $5$, @prop:coble-root-orbits-cusp-five proves the invariant and transporter [even]{.other-sense} modulo cusp translations, and @thm:gamma-co-is-the-stack-monodromy identifies the acting @{term:def:group/group}. The construction of the decorated @{term:def:group-orbit/orbit} set is precisely the @{term:def:equivalence-relation} just calculated. Forgetting the root maps both classes to the fixed isotropic-line @{term:def:group-orbit/orbit}, which is one Baily--Borel zero-cusp.
:::

::: {.question #qst:cusp-five-stable-pairs title="Geometric realization and separation of the cusp-five root orbits"}


Research: [research#760](https://github.com/dzackgarza/research/issues/760), [research#759](https://github.com/dzackgarza/research/issues/759).

At the marked cusp $I=\ZZ\eta_5$, construct actual Coble degenerations realizing the additional root @{term:def:group-orbit/orbits} $\{12\}$ and $\{13,14\}$ of @thm:no-moduli-loss in the geometric subcategory sought by @qst:no_moduli_loss. The family-level datum and its [equivalence]{.other-sense} are @def:coble-additional-root-marking. Compute their @{term:def:ksba-compactification/stable} contractions and decide both directions of the original common-cusp [equivalence]{.other-sense}, without imposing the extra fixed-data hypotheses: whether different root @{term:def:group-orbit/orbits} can give isomorphic @{term:def:ksba-compactification/stable-pairs}, and whether the same root @{term:def:group-orbit/orbit} can give nonisomorphic @{term:def:ksba-compactification/stable-pairs}. Retain separately research#759's "differ only in their @{term:def:coble-marked-root/marked-root}" recovery question and the explicit fixed-data variant. In the case of separation, identify the divisor, component, conductor or gluing invariant that distinguishes the pairs. In the case of coincidence, construct the stable-pair @{term:def:isomorphism-of-objects/isomorphism} and determine whether it induces the required root transport under the precise cusp @{term:def:group/group}.

Determine the @{term:def:injective-map/fibres} of the normalization @{term:def:cells/morphism} $n$ of @lem:coble-root-separation-transport on the loci of these geometrically realized degenerations. The two ambient markings in @prop:coble-ambient-marking-comparison are one simultaneous marking @{term:def:group-orbit/orbit}.

For the two Type II rays, determine the intersection of the Coble Heegner closure with the AEGS stable-pair strata. In particular, establish whether it meets the loci with component types $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$ without further component contraction, using the component @{term:def:period-map/period} and branch equations of [@AEGS25, §§6.5, 7.4]. A construction realizing the same geometric additional-root @{term:def:group-orbit/orbit} on those two rays, together with nonisomorphic @{term:def:ksba-compactification/stable} limits, would refute the broader research#760 converse. Their different monodromy rays do not exclude that possibility; they exclude the candidates only from the explicit fixed-data variant. The additional-root realization and the required component-stratum intersection remain unproved.
:::

::: {.proposition #prop:coble-root-orbits-cusp-five title="The two marked cusp-five root orbits, by an invariant of the entire arithmetic group"}

Use the marked @{term:def:lattice/lattice} of @prop:gamma-co-images(3), $T_\En=U\perp U(2)\perp E_8(2)$, with @{term:def:based-module/bases} $e,f$, $e',f'$ and the numbered negative $E_8$ simple roots, in the Cartan convention of the root-vector calculation `computations/reports/coble_759-lift-1314.py` for [@Ste91, (4.3.9), printed p. 24, Fig. 12]. Set $\delta=e-f$, $T=T_\Co=\delta^\perp$, and let $\eta=\eta_5$ be the @{term:def:saturation/primitive} cusp representative. On the three printed admissible $T$-roots $r_{12},r_{13},r_{14}$, the @{term:def:group-orbit/orbits} for $R_{\gent}$ are $\{12\}$ and $\{13,14\}$, for [exact]{.other-sense} vector transport as well as transport of their classes up to sign in $\eta^\perp/\ZZ\eta$ by the @{term:def:group-orbit/stabilizer} of the cusp line. The same partition holds for $R_{\gent}\cap\Orth^+(T)$, hence for the actual $\Gamma_{\Co,2}$ by @thm:gamma-co-is-the-stack-monodromy.

:::

::: {.proof}

**The [exact]{.other-sense} coordinates and the invariant.** In the above @{term:def:based-module} (column vectors), the cusp vector and the three root vectors are
$$
\begin{aligned}
\eta&=(2,2,0,0,-4,-5,-7,-10,-8,-6,-4,-2)^t,\\
r_{12}&=(1,1,3,3,-2,1,2,2,1,0,0,0)^t,\\
r_{13}&=(1,1,3,4,-2,2,3,4,3,2,1,0)^t,\\
r_{14}&=(1,1,2,3,-2,0,1,0,0,0,0,0)^t.
\end{aligned}
$$
These are the same marked coordinates as the earlier root calculation: writing $C$ for the $E_8$ @{term:def:cartan-matrix}, $a_i$ for the simple-root columns and $\bar a_i=-\sum_j(C^{-1})_{ji}a_j$, one has $\eta=2e+2f+\bar a_1$. In the changed @{term:def:based-module} $\tilde e=e+e'+f'-a_1$, $\tilde f=f+e'+f'-a_1$, $\tilde a=(e'-f',a_2,f'+a_3,a_4,\ldots,a_8)$, the three roots are respectively $\tilde e+\tilde f+\overline{\tilde a}_6-\overline{\tilde a}_3$, $\tilde e+\tilde f+\overline{\tilde a}_1+\overline{\tilde a}_8-\overline{\tilde a}_3$, and $\tilde e+\tilde f+\tilde a_3$. Here $\overline{\tilde a}_i$ is twice the @{term:def:dualizable-object/dual} of $\tilde a_i$ for the restricted bilinear form (its sign agrees with the negative-definite Gram matrix). The coordinate equalities, primitivity, $\eta^2=0$, $r_j^2=-2$, and all pairings with $\delta$ and $\eta$ are checked by [exact]{.other-sense} assertions in `computations/reports/coble_759-cusp5-discriminant-and-orientation.py`, with the passing output in `coble_759-cusp5-discriminant-and-orientation-run.txt`.

The @{term:def:lattice/lattice} $T=\ZZ(e+f)\perp U(2)\perp E_8(2)$ is twice a unimodular integral @{term:def:lattice/lattice}. Thus $v\mapsto[v/2]$ is defined for every $v\in T$, and the projection of this class to the marked summand $W=A_{U(2)}$ has coordinates $(v_{e'}\bmod2,v_{f'}\bmod2)$ in the @{term:def:based-module} $[e'/2],[f'/2]$. The quadratic form on $W$ is $q_W(x,y)=xy\in\mathbb F_2$. For an element of $R_{\gent}=\bar\rho^{-1}(P)$ the discriminant action @{term:def:group-orbit/preserves} $W$ and its @{term:def:orthogonal-complement/orthogonal-complement} by @prop:gamma-co-images(3); the projection @{term:def:commutative-diagram/commutes} with this action, and $q_W$ is invariant. The four projection values for $\eta,r_{12},r_{13},r_{14}$ are $(0,0),(1,1),(1,0),(0,1)$, respectively. Hence $q_W$ is $1$ on $r_{12}/2$ and $0$ on both other divided root classes. This proves that no element of $R_{\gent}$ carries $r_{12}$ to $r_{13}$ or $r_{14}$. It proves more: [even]{.other-sense} a @{term:def:codomain-of-a-map/target} $\pm r_j+k\eta$ with $j\in\{13,14\}$ and any integer $k$ has the same singular projection, because signs disappear in the exponent-two @{term:def:metric-dual/discriminant-group} and $\eta/2$ projects to zero. This excludes every transporter of the cusp-quotient classes by an element preserving the cusp line.

**An orientation-preserving transporter.** Use the following integral matrix $A$ in the same @{term:def:based-module}; the displayed rows are its rows, not its @{term:def:codomain-of-a-map/images} of @{term:def:based-module} vectors:
$$
A=\begin{pmatrix}
1&0&0&0&0&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0&0&0&0&0\\
0&0&4&3&6&-2&-2&0&0&0&0&0\\
0&0&3&4&6&-2&-2&0&0&0&0&0\\
0&0&0&0&1&0&0&0&0&0&0&0\\
0&0&6&6&12&-3&-4&0&0&0&0&0\\
0&0&6&6&12&-4&-3&0&0&0&0&0\\
0&0&10&10&20&-6&-6&0&0&0&0&1\\
0&0&8&8&16&-5&-5&0&0&0&1&0\\
0&0&6&6&12&-4&-4&0&0&1&0&0\\
0&0&4&4&8&-3&-3&0&1&0&0&0\\
0&0&2&2&4&-2&-2&1&0&0&0&0
\end{pmatrix}.
$$
With $G=U\perp 2U\perp(-2C)$, direct multiplication gives $A^tGA=G$, $A^2=1$, $A\delta=\delta$, $A\eta=\eta$, and $Ar_{13}=r_{14}$, $Ar_{14}=r_{13}$. These equalities are also asserted by the certificate above, which checks its action on all fourteen labelled roots. The matrix has zero entries modulo $2$ in both off-diagonal blocks connecting $U(2)$ and $E_8(2)$, and fixes $e,f$. Since $U$ is unimodular and the other summands are twice unimodular, their @{term:def:lattice-discriminant-class/discriminant-classes} are the half-basis classes modulo the corresponding integral @{term:def:lattice/lattice}. It follows that the discriminant action @{term:def:group-orbit/preserves} both marked summands, so $A\in\gent$ by @prop:sterk-group-identification(2), and its restriction to $T$ lies in $R_{\gent}$.

The vectors $p=e+f$ and $q=(0,0,5,3,0,6,6,10,8,6,4,2)^t$ lie in $T$, have pairings $p^2=2$, $q^2=12$, $(p,q)=0$, and satisfy $Ap=p$, $Aq=q$ (again [exact]{.other-sense} multiplication). The oriented positive plane they span is fixed pointwise. Therefore the restriction [preserves]{.other-sense} each component of the @{term:def:hsd-period-domain}: the @{term:def:hsd-period-domain/period} line spanned by $p/\sqrt{2}+iq/\sqrt{12}$, and its conjugate, are fixed. Thus $A|_T\in R_{\gent}\cap\Orth^+(T)$. This same witness fixes the cusp and interchanges the two [exact]{.other-sense} vectors, hence also the cusp-quotient classes. Combined with the invariant this proves the [complete]{.other-sense} stated partition. The equality with the polarized @{term:def:transport-and-monodromy/monodromy-group} is @thm:gamma-co-is-the-stack-monodromy.


:::


::: {.warning #warn:no-moduli-loss-vacuity title="Ambient isometries and polarized root orbits"}

An isometry of $T_\En$ fixing $\delta$ and $\eta_5$ need not lie in $\gent$. This @{term:def:group/group} @{term:def:group-orbit/preserves} the two marked summands of $A_{T_\En}$ [@AEGS25, Def. 2.6; @Ste91, Prop. 2.7]. The isometry interchanging roots $12$ and $13$ in `computations/reports/coble_760-gent-membership-run.txt` fails this condition, whereas the transporter between $13$ and $14$ in @prop:coble-root-orbits-cusp-five satisfies it. The discriminant invariant in that proposition excludes every $\Gamma_{\Co,2}$-transporter between $12$ and $13$. Thus the @{term:def:group-orbit/orbit} partition is $\{12\},\{13,14\}$; its geometric realization and recovery are @qst:cusp-five-stable-pairs.
:::

## Boundary cusp data

::: {.proposition #prop:coble-isotropic-even-in-ten title="Isotropic vectors of $T_\Co$ have even divisibility in $\ten$"}

Let $\eta \colon T_\Co \injects \ten$ be the @{term:def:primitive-embedding} of @lem:primitive_embedding_eta.
For every @{term:def:isotropic-subspace/isotropic} $e \in T_\Co$, every value $\eta(e) \cdot x$ with $x \in \ten$ is [even]{.other-sense}.
Hence, for $e$ @{term:def:saturation/primitive} and nonzero, $\divisibility_{\ten}(\eta(e))$ is [even]{.other-sense}, and the line $\ZZ\eta(e)$ lies in the $0$-cusp $(10,8,0)_1$ of $F^K_{\En}$.
:::

::: {.proof}

By @cor:eta-is-heegner-complement, $\eta(T_\Co) = \ZZ\zeta \oplus U(2) \oplus E_8(2)$ inside $\ten = U \oplus U(2) \oplus E_8(2)$, with $U = \ZZ u \oplus \ZZ w$ and $\zeta = u + w$.
Write $\eta(e) = a\zeta + y$ with $a \in \ZZ$ and $y \in U(2) \oplus E_8(2) = E_{10}(2)$.
The @{term:def:lattice/lattice} $E_{10}$ is @{term:def:even-lattice/even}, so $y^2 \in 4\ZZ$.
From $0 = \eta(e)^2 = 2a^2 + y^2$ it follows that $a^2$ is [even]{.other-sense}, so $a$ is [even]{.other-sense}.
Now $\eta(e) \cdot u = \eta(e) \cdot w = a$, and $\eta(e) \cdot z = y \cdot z \in 2\ZZ$ for $z \in E_{10}(2)$.
These vectors span $\ten$, so every value $\eta(e) \cdot x$ is [even]{.other-sense}.

For $e$ @{term:def:saturation/primitive} and nonzero, $\eta(e)$ is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic} in $\ten$, and its @{term:def:lattice-divisibility/divisibility} is [even]{.other-sense}.
The two $0$-cusps of $F^K_{\En}$ are distinguished by the @{term:def:lattice-divisibility/divisibility} $1$ or $2$ of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} (see [@AEGS25, §3.2]).
By @thm:cusp_correspondence the vector $\eta(v_1)$ has @{term:def:lattice-divisibility/divisibility} $2$ and boundary @{term:def:lattice/lattice} $(10,8,0)_1$.
So the divisibility-two $0$-cusp is $(10,8,0)_1$, and $\ZZ\eta(e)$ lies in it.
:::

::: {.theorem #thm:coble-cusp-admissibility title="The admissibility test for Coble roots at a cusp"}

Let $\delta\in\ten$ be the $(-2)$ vector of @lem:coble-heegner-vector, so that $\delta^{\perp\ten} = T_\Co$.
For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $I = \ZZ e$ and a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane $J$ of $\ten$, write $K_I = e^{\perp\ten}/\ZZ e$ and $K_J = J^{\perp\ten}/J$ for the boundary @{term:def:lattice/lattices} of @prop:sterk-cusp-quotients.
A marked $0$-cusp is a $\gent$-orbit of a pair $(I, r)$ with $r$ a root of $K_I$; a marked $1$-cusp is a $\gent$-orbit of a pair $(J, r)$ with $r$ a root of $K_J$; $(I, r)$ is incident to $(J, r)$ when $I \subset J$ and the two roots have a common lift $\alpha\in J^{\perp\ten}$, whose @{term:def:codomain-of-a-map/images} in $K_I$ and $K_J$ are the two roots.
Call the pair admissible when some lift of $r$ in $I^{\perp\ten}$, respectively $J^{\perp\ten}$, lies in the $\gent$-orbit of the Coble root $\delta$.

1. **The test.** $(I, r)$, respectively $(J, r)$, is admissible if and only if $r^2 = -2$.
   Then every lift is a $(-2)$ vector of $\ten$ @{term:def:orthogonal-complement/orthogonal} to $I$, respectively $J$, the @{term:def:reflection-in-a-vector/reflection} in every lift lies in $\gent$, and the pair is $\gent$-equivalent to one marked by $\delta$ itself.
2. **The $0$-cusps.** A $0$-cusp carries a marking if and only if its boundary @{term:def:lattice/lattice} contains a class of square $-2$.
   The marked cusps are exactly Sterk's cusps $2,3,4,5$; his representatives $\eta_2,\dots,\eta_5$ are @{term:def:orthogonal-complement/orthogonal} to $\delta$, so $\delta$ itself is a lift at each of the four, and among his printed @{term:def:weyl-chamber/simple-systems} the admissible roots are exactly the @{term:def:coxeter-vinberg-diagram/white} nodes: cusp $2$: his root $10$; cusp $3$: his roots $8$ and $12$; cusp $4$: his roots $8$ and $10$; cusp $5$: his roots $11$--$14$.
   His roots $10$, $8$, $8$ and $11$ are $\pm\delta$.
3. **The $1$-cusps.** A $1$-cusp carries a marking if and only if $J^{\perp\ten}$ contains a $(-2)$ vector of $\ten$, if and only if some $\gent$-translate of the plane lies in $T_\Co$.
   The four $1$-cusps whose closures contain cusp $1$ --- those of types $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{1,5\}$ in the type notation of [@Ste91, §4.3.15, printed p. 26] --- carry none; the remaining five, of types $\{2,4,5\}$, $\{3,4\}$, $\{3,5\}$, $\{4,5\}$ and $\{5,5\}$, each carry markings, and each has exactly $16$ classes of square $-2$ in its boundary @{term:def:lattice/lattice}.
4. **Preservation along incidences.** If $(I, r)$ is incident to $(J, r)$, then $(I, r)$ is admissible exactly when $(J, r)$ is.
   An admissible pair at a $0$-cusp extends to an admissible pair at an incident $1$-cusp if and only if that $1$-cusp carries a marking, so the extension fails exactly along the four incidences from a marked cusp $x\in\{2,3,4,5\}$ to the $1$-cusp of type $\{1,x\}$.
   In particular the test is not preserved along the incidence at Sterk's cusp $3$ to the $1$-cusp $\{1,3\}$, and along the incidence at cusp $5$ to the $1$-cusp $\{1,5\}$.
:::

::: {.proof}

**(1).** Let $I = \ZZ e$ and let $\alpha\in e^{\perp\ten}$ be a lift of $r$.
Every lift is $\alpha + ke$ with $k\in\ZZ$, and $(\alpha + ke)^2 = \alpha^2$ because $\alpha\perp e$ and $e^2 = 0$; so the square of every lift equals $r^2$, and the same argument applies at a plane $J$, whose @{term:def:two-witnesses} $J$ pairs trivially with $J^{\perp\ten}$.
If $r^2 = -2$, then $\alpha$ is a $(-2)$ vector of $\ten$, and by @cor:coble-root-orbit-unique(1) there is $g\in\gent$ with $g(\delta) = \alpha$, so some lift of $r$ lies in the $\gent$-orbit of $\delta$.
Conversely, if a lift equals $g(\delta)$, then $r^2 = \delta^2 = -2$.
For the @{term:def:reflection-in-a-vector/reflection}: a $(-2)$ vector $\alpha$ of $\ten$ has $s_\alpha(x) = x + (x, \alpha)\alpha$ for every $x$ of the @{term:def:metric-dual/dual-lattice} $\ten^*$, and $(x,\alpha)\in\ZZ$, so $s_\alpha$ maps every class of $A_{\ten} = \ten^*/\ten$ to itself; hence $s_\alpha$ lies in the @{term:def:mm-integral-spinor-data}, which is contained in $\gent$ by @prop:sterk-group-identification(2).
This holds for every lift of $r$, each of which is again a $(-2)$ vector by the first paragraph; in contrast to the $(-4)$ roots, no discriminant condition on a lift intervenes (@lem:sterk-reflection-lift-criterion(3)).
Finally, if $g(\delta) = \alpha\perp e$, then $g^{-1}$ carries the pair $(I, r)$ to the pair $(\ZZ g^{-1}(e), \bar\delta)$, where $\bar\delta$ is the @{term:def:codomain-of-a-map/image} of $\delta$ in $g^{-1}(e)^{\perp\ten}/\ZZ g^{-1}(e)$ and $g^{-1}(e)$ is an @{term:def:isotropic-subspace/isotropic-vector} of $T_\Co$.

**(2).** A $0$-cusp $[I]$ carries a marking exactly when some root $r$ of $K_I$ has $r^2 = -2$: such an $r$ is admissible by (1), and an admissible $r$ has that square.
For cusp $1$, @prop:sterk-cusp-quotients gives $K_{\eta_1} \cong U(2)\oplus E_8(2)$, in which every square is a multiple of $4$: a vector $ae'+bf'$ of the $U(2)$ summand has square $4ab$, and the $E_8(2)$ summand is twice an @{term:def:even-lattice}.
So cusp $1$ carries no marking.
For cusps $2$--$5$ the pairing $\delta\cdot\eta_j$ decides.
Write $\ten$ in the @{term:def:based-module} $e, f, e', f', \alpha_1,\dots,\alpha_8$ of @prop:sterk-cusp-quotients, so that $u = e$, $w = f$ and $\delta = u-w$. Let $C$ be the $E_8$ @{term:def:cartan-matrix}, so this summand has Gram matrix $-2C$. Write $\bar\alpha_i$ for twice its @{term:def:dualizable-object/dual} @{term:def:based-module}, with the convention of @prop:coble-root-orbits-cusp-five:
$$
(\bar\alpha_i,\alpha_j)=2\delta_{ij},
\qquad
\bar\alpha_i=-\sum_j(C^{-1})_{ji}\alpha_j.
$$
Each of $\eta_2 = e'$, $\eta_3 = e'+f'+\bar\alpha_8$ and $\eta_4 = 2e'+f'+\bar\alpha_1$ lies in the $U(2)\oplus E_8(2)$ summand, on which $\delta$ vanishes, and $\eta_5 = 2e+2f+\bar\alpha_1$ has $U$-part $2u+2w$ with $\delta\cdot(2u+2w) = -2+2 = 0$ and $E_8(2)$-part on which $\delta$ vanishes.
So $\delta\perp\eta_j$ for $j = 2,\dots,5$, the @{term:def:codomain-of-a-map/image} of $\delta$ in $K_{\eta_j}$ is a root of square $-2$, and $\delta$ itself marks the cusp; cusp $1$ is excluded by the @{term:def:lattice/lattice} type just given, so the marked cusps are exactly $2,3,4,5$ [@Ste91, Prop. 4.2.3, printed p. 16].
The inventory of the admissible printed roots, with the identifications of the @{term:def:coxeter-vinberg-diagram/white} nodes with $\pm\delta$, is the first half of `computations/reports/coble_cusp-admissibility-run.txt`, which also verifies that the @{term:def:reflection-in-a-vector/reflection} in every lift $r + k\eta_j$, $-6\leq k\leq 6$, of every @{term:def:coxeter-vinberg-diagram/white} node lies in $\gent$.

**(3).** The first [equivalence]{.other-sense} repeats the argument of (2) at a plane: a marking exists exactly when some root of $K_J$ has square $-2$, and the classes of square $-2$ of $K_J$ are exactly the @{term:def:codomain-of-a-map/images} of the $(-2)$ vectors of $\ten$ in $J^{\perp\ten}$, because every lift of such a class lies in $J^{\perp\ten}$ with the same square.
For the second [equivalence]{.other-sense}, if $[J]$ carries a marking with lift $\alpha = g(\delta)$, then $\delta\perp g^{-1}(J)$, so the translate $g^{-1}(J)$ lies in $\delta^{\perp\ten} = T_\Co$; conversely a translate contained in $T_\Co$ is @{term:def:orthogonal-complement/orthogonal} to $\delta$, and $\delta$ is a $(-2)$ vector.
For the exclusion of the four types containing $1$: if some translate $g(J)$ lies in $T_\Co$, then every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $g(J)$ lies in $T_\Co$ and has [even]{.other-sense} @{term:def:lattice-divisibility/divisibility} in $\ten$ by @prop:coble-isotropic-even-in-ten, so no line of the plane represents cusp $1$, and the type of the plane in the notation of [@Ste91, §4.3.15, printed p. 26] avoids $1$.
The four $1$-cusps whose closures contain cusp $1$ are exactly the four of Sterk's first kind, built from two inequivalent @{term:def:isotropic-subspace/isotropic-vectors} (see [@Ste91, §4.3.16, printed p. 27]), and they are of types $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{1,5\}$: cusp $1$ is incident with four $1$-cusps [@AEGS25, Lemma 5.2, printed p. 610], all of the first kind, since none of the five remaining types listed at [@Ste91, §4.3.17, printed p. 28] contains $1$, and the four first-kind types are then forced by the incidence counts $4,2,3,4,5$.
The verdicts, the counts of $16$ classes of square $-2$, and explicit $(-2)$ vectors in $J^{\perp\ten}$ witnessing them, are the second half of `computations/reports/coble_cusp-admissibility-run.txt`: the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of Sterk's five printed diagrams, with their @{term:def:two-witnesses/radicals} @{term:def:saturation/saturated} to planes, realize exactly the nine $1$-cusps of the diagram of [@Ste91, §4.4, Fig. 14, printed p. 28], with the incidences that figure shows, and the count of square-$(-2)$ classes is the same for every representative of a given type.
At each of the five second-kind types the transcript exhibits a printed @{term:def:elliptic-subdiagram/parabolic-subdiagram} whose @{term:def:two-witnesses} is @{term:def:orthogonal-complement/orthogonal} to $\delta$, so that the plane of Sterk's representative and that @{term:def:two-witnesses} lies in $T_\Co$ and is marked by $\delta$ itself.

**(4).** If $(I, r)$ is incident to $(J, r)$ with common lift $\alpha$, then $(I, r)$ is admissible exactly when $r^2 = -2$ exactly when $(J, r)$ is, by (1).
For the extension statement, let $[I]$ be a marked $0$-cusp, so that after applying an element of $\gent$ the line is spanned by an @{term:def:isotropic-subspace/isotropic-vector} $e$ of $T_\Co$ and the marking is by $\delta$; let $[J]$ be incident to $[I]$.
If some representative $J'$ of $[J]$ lies in $T_\Co$ and contains a vector of the class of $[I]$, then $I' \subset J' \subset T_\Co$ with $\delta\perp J'$, and the pair $(I', \bar\delta)$ is incident to the admissible pair $(J', \bar\delta)$.
Such a $J'$ exists exactly when $[J]$ carries a marking, by (3), and the class of $[I]$ occurs among the lines of $J'$ because the type of $J'$ is the type of $[J]$.
Conversely, if an admissible pair at $[I]$ is incident to a pair at $[J]$, then that pair is admissible by the first sentence, so $[J]$ carries a marking.
The four failures are read off the cusp diagram: each marked cusp $x\in\{2,3,4,5\}$ is incident with exactly one $1$-cusp of a type containing $1$ [@Ste91, §4.4, Fig. 14, printed p. 28], that $1$-cusp is unmarked by (3), and every other incidence from $x$ ends at a marked $1$-cusp.
:::

::: {.remark #rmk:cusp-admissibility-reflection title="Reflections in admissible cusp roots"}

At Sterk's cusps $3$ and $5$, the @{term:def:folding-bc} @{term:def:endomorphism-monoid/involutions} are composed with @{term:def:lattice/lattice} @{term:def:reflection-in-a-vector/reflections} (see [@AEGS25, Lemma 3.10, p. 594]). For admissible roots, by @thm:coble-cusp-admissibility(1) the @{term:def:reflection-in-a-vector/reflection} in every lift of a square-$(-2)$ root lies in $\gent$ unconditionally, the discriminant @{term:def:codomain-of-a-map/image} of a $(-2)$ @{term:def:reflection-in-a-vector/reflection} being trivial, so the lift-dependence that @lem:sterk-reflection-lift-criterion(3) records for the printed $(-4)$ roots at cusps $2$, $3$ and $4$ cannot arise for the marking.
What fails at cusps $3$ and $5$ --- as at cusps $2$ and $4$ --- is the cusp-level extension along the incidence to the $1$-cusp of type $\{1,3\}$, respectively $\{1,5\}$, which carries no marking at all.
The transcript `computations/reports/coble_cusp-admissibility-run.txt` also records, for every printed @{term:def:elliptic-subdiagram/parabolic-subdiagram}, which @{term:def:coxeter-vinberg-diagram/white} nodes descend along it; that datum is a datum of Sterk's frame rather than of the $\gent$-class, since it says only that the printed root is @{term:def:orthogonal-complement/orthogonal} to the printed @{term:def:two-witnesses}.
:::
