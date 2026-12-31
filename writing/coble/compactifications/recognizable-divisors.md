# Recognizable divisors {#sec-recognizable-divisors}

::: {.definition #def:recognizable-divisor defines="recognizable divisor; recognizable; recognizable divisors; initial-recognizable-divisors|Recognizable divisors" title="Recognizable divisors"}

Fix the lattice-polarized K3 moduli problem and a [canonical]{.other-sense} polarizing-divisor choice, given as a rational section of the appropriate relative linear-system bundle; let $U$ be its @{term:def:regular-scheme/regular} locus. It is @{term:def:recognizable-divisor/recognizable} if every quasipolarized Kulikov central surface $X_0$ of Type I, II or III has a divisor $R_0\subset X_0$ such that, for every smoothing with punctured @{term:def:base-scheme/base} in $U$, the @{term:def:flat-morphism/flat} limit of the chosen divisors belongs to the $\operatorname{Aut}^0(X_0)$-orbit of $R_0$ [@AE23, Definitions 6.1--6.2, p. 15]. The @{term:def:endomorphism-monoid/automorphism-group} here belongs to the whole central surface, not independently to its normalization components. This is a quantified smoothing-independence property of the chosen divisor, not just extension along one family.
:::

::: {.theorem #thm:recognizable-semitoroidal title="Semitoroidal compactification from a recognizable divisor"}

For the lattice-polarized K3 moduli problem and @{term:def:canonical-bundle/canonical-divisor} of @def:recognizable-divisor, if $R$ is @{term:def:recognizable-divisor/recognizable}, there is a unique admissible @{term:def:semitoroidal-compactification/semifan} system $\mathfrak F_R$ for which $F^{\mathfrak F_R}\to\overline F^{R}$ is the normalization of the coarse KSBA closure defined in [@AE23, Definition 6.11; Theorem 9.1, p. 28]. The quotient @{term:def:group/group} and @{term:def:canonical-bundle/canonical-divisor} are part of this fixed moduli problem.
:::

::: {.proof proves="thm:recognizable-semitoroidal"}

This is [@AE23, Theorem 9.1], applied with the divisor and lattice-polarization hypotheses above.
:::

::: {.theorem #thm:semifan-stratum title="Recovering maximal cones from the stable combinatorial type"}

In @thm:recognizable-semitoroidal, let $\mathbb S_R$ be the stable-combinatorial-type function on integral monodromy invariants at the cusps. It is constant on the integral relative interior of each @{term:def:semitoroidal-compactification/semifan} @{term:def:closed-cone/cone}, and scaling a monodromy invariant does not change the combinatorial type. The @{term:def:maximal-cone-of-fan/maximal-cones} of $\mathfrak F_R$ are precisely the top-dimensional convex @{term:def:closed-cone/cones} [maximal]{.other-sense} for the property that their integral interior points have one value of $\mathbb S_R$ [@AE23, Corollaries 8.13 and 9.2; Theorem 9.3, p. 29].

The function from @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits} of @{term:def:closed-cone/cones} to @{term:def:ksba-compactification/stable} combinatorial types need not be @{term:def:injective-map/injective}. A whole level set of $\mathbb S_R$ need not be one @{term:def:closed-cone/cone}; distinct strata can be separated by normalization. The theorem determines [maximal]{.other-sense} convex constancy regions, with their faces subsequently supplied by the @{term:def:semitoroidal-compactification/semifan}. It does not identify every pair with the same monodromy or combinatorial type: component @{term:def:period-map/periods} and gluing parameters remain part of its moduli stratum.
:::

::: {.proof proves="thm:semifan-stratum"}

The @{term:def:ksba-compactification/stable} combinatorial type depends only on the @{term:def:projective-action/projective-monodromy} invariant by [@AE23, Corollary 8.13]. It is constant on strata by [@AE23, Corollary 9.2]. Applying [@AE23, Theorem 9.3] gives the maximal-convex-cone criterion. The paragraph immediately preceding that theorem explicitly allows noninjectivity of the stratum function. @{term:def:hsd-arithmetic-subgroup/initial-arithmetic} equivariance is part of the fixed moduli problem and its admissible @{term:def:semitoroidal-compactification/semifan}.
:::

::: {.example #ex:recognizable-divisors title="Examples of recognizable divisors"}

Two basic examples of @{term:def:recognizable-divisor/recognizable-divisors}:

1. The rational curve divisor $R_{\rcop} = \Sum R_i$ (the sum of rational curves in $|L|$ on the generic surface, as in [@AE23, Def. 10.3], with the special-fibre multiplicities of [@AE23, Def. 10.6]), @{term:def:recognizable-divisor/recognizable} for all $d$ [@AE23]. It lies in $|n_dL|$ [@AE23a].

2. The ramification divisor $R_\iota$ of a nonsymplectic @{term:def:endomorphism-monoid/involution}.

:::

## Comparison with the Coxeter semifan

::: {.lemma #lem:semifan-determined-on-one-chamber title="Whole-cone orbit representatives meeting a Coxeter chamber"}

Let $\Sigma$ be a @{term:def:semitoroidal-compactification/semifan} invariant under a @{term:def:reflection/reflection-group} $W$, with $C^+=\bigcup_{w\in W}w\mathfrak C$. Then
$$
\Sigma=\{w\tau:w\in W,\ \tau\in\Sigma,\ \operatorname{relint}(\tau)\cap\mathfrak C\ne\varnothing\}.
$$
Thus the whole @{term:def:closed-cone/cones} whose relative interiors meet the @{term:def:closed-subset/closed} chamber give @{term:def:group-orbit/orbit} representatives. Their intersections $\tau\cap\mathfrak C$ alone need not determine how @{term:def:closed-cone/cones} continue across its @{term:not:coxeter-polytope-faces/walls}.

At a degree-$2d$ K3 cusp this applies to $\Sigma=\mathfrak F_{R_{\mathrm{rc}},\eta}$ and $W=W_2(K)$, by @lem:minus-two-reflections-lift. Finitely many @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits} do not imply finitely many $W$-orbits without an additional argument. Finite @{term:def:index} of $W$ in the actual @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp @{term:def:codomain-of-a-map/image} is a sufficient extra hypothesis.
:::

::: {.proof proves="lem:semifan-determined-on-one-chamber"}

For $\tau\in\Sigma$, choose $x\in\operatorname{relint}\tau$ and $w\in W$ with $w^{-1}x\in\mathfrak C$. Invariance gives $w^{-1}\tau\in\Sigma$ and proves the formula. The zero @{term:def:closed-cone/cone} is immediate. If the cusp @{term:def:codomain-of-a-map/image} has finitely many @{term:def:closed-cone/cone} @{term:def:group-orbit/orbits} and $W$ has finite @{term:def:index} in it, each such @{term:def:group-orbit/orbit} [splits]{.other-sense} into finitely many $W$-orbits.

For the distinction between whole @{term:def:closed-cone/cones} and their intersections, take a @{term:def:reflection-in-a-vector/reflection} chamber that is one half of a @{term:def:closed-cone/cone} cut by a single @{term:not:hyperbolic-polytope-setting/mirror}. The two-half-cone fan and the one-cone @{term:def:refinement-coarsening-of-fan/coarsening} have the same trace on that chamber, but different continuation across its @{term:not:coxeter-polytope-faces}. The same ambiguity occurs when irrelevant @{term:not:coxeter-polytope-faces/walls} are erased.
:::

::: {.remark #rmk:coarsening-is-one-half title="Coarsening and reflection equivariance"}

The rational-curve @{term:def:semitoroidal-compactification/semifan} of $F_2$ does not coarsen its Coxeter fan by @lem:rcop-refinement-criterion; its trace on the unigonal hyperplane strictly @{term:def:refinement-coarsening-of-fan/refines} the induced Coxeter chamber. This determines neither the full ambient refinement relation nor the corresponding relation for the Coble @{term:def:semitoroidal-compactification/semifan}. A generalized Coxeter description also requires the @{term:def:group-orbit} and wall-merging hypotheses of @thm:semifan-recognizable-divisor.

@{term:def:refinement-coarsening-of-fan/initial-coarsening} alone, without that equivariance, is insufficient [even]{.other-sense} combinatorially. In the two-reflection example of @def:generalized-coxeter-semifan, merge the two chambers with $y\ge0$ but leave the two with $y\le0$ separate. This is a convex @{term:def:closed-cone/cone} decomposition @{term:def:refinement-coarsening-of-fan/coarsening} the four-chamber decomposition, but it is not invariant under $y\mapsto-y$ and is not the collection of $W$-translates of one $L_J$.
:::

::: {.theorem #thm:semifan-recognizable-divisor title="The generalized Coxeter form under a specified equivariant wall-merging rule"}

Fix the moduli problem of @thm:recognizable-semitoroidal, its @{term:def:arithmetic-group} $\Gamma\leq O^+(T)$ and an @{term:def:isotropic-subspace/isotropic} cusp $\eta=\ZZ\delta$. Write
$$
K=\delta^\perp/\ZZ\delta,\qquad
\Gamma_\eta^{\mathrm{lin}}=
\operatorname{im}\qty{\operatorname{Stab}_{\Gamma}(\delta)\to O^+(K)}.
$$
The vector @{term:def:group-orbit/stabilizer} fixes the positive ray; if one starts with a line @{term:def:group-orbit/stabilizer}, the induced positive-cone action includes the corresponding sign convention. This @{term:def:codomain-of-a-map/image}, rather than all of $O(K)$ by definition, acts on the cusp @{term:def:semitoroidal-compactification/semifan}.

For a @{term:def:saturation/primitive} pointwise-fixed @{term:def:numerical-polarization/polarization} @{term:def:lattice/lattice} $M\subset\Lambda_{K3}$, the @{term:def:period-map/period} @{term:def:group/group} is the restriction @{term:def:codomain-of-a-map/image} of its @{term:def:group-orbit/stabilizer} in $O(\Lambda_{K3})$ preserving the chosen [domain]{.other-sense} component. It is $\widetilde O^+(T)$ for $T=M^\perp$ in this convention: unimodular gluing forces the action on $A_T$ to match the identity on $A_M$, and conversely a discriminant-trivial isometry extends by the identity on $M$. Other marking or numerical-polarization functors require their own @{term:def:group/group} [comparison]{.other-sense}.

Let $W\leq O^+(K)$ be the specified integral @{term:def:reflection/reflection-group} with simple roots $(r_i)_{i\in V}$ and chamber $\mathfrak C$, whose @{term:def:coxeter-semifan} has support $C^+$. Assume that $\Sigma=\mathfrak F_{R,\eta}$ is $W$-invariant; containment $W\subseteq\Gamma_\eta^{\mathrm{lin}}$ is sufficient. Assume:

- (W) $\Sigma$ coarsens that @{term:def:coxeter-semifan};
- for a fixed subset $J\subseteq V$, the adjacent chambers $w\mathfrak C$ and $ws_j\mathfrak C$ belong to the same @{term:def:maximal-cone-of-fan/maximal-cone} of $\Sigma$ exactly when $j\in J$, for every $w\in W$.

Put $I=V\setminus J$, $W_J=\langle s_j:j\in J\rangle$ and $L_J=\bigcup_{h\in W_J}h\mathfrak C$. Then:

1. The @{term:def:maximal-cone-of-fan/maximal-cones} of $\Sigma$ are $wL_J$; all other @{term:def:closed-cone/cones} are their actual faces. The map on a Coxeter face $F$ is $F\mapsto\tau(F)$ from @def:generalized-coxeter-semifan, not a rule retaining all undeleted faces unchanged.
2. One has
   $$
   L_J=C^+\cap\bigcap_{i\in I,\ h\in W_J}
      \{x:(x,h r_i)\ge0\},
   \qquad \operatorname{Stab}_W(L_J)=W_J.
   $$
   In particular $L_J$ is convex and locally polyhedral inside $C$. The collection $\{wL_J\}$ has support $C^+$; an individual $L_J$ need not have that support.
3. For each Coxeter @{term:def:closed-cone/cone} $F$, $\tau(F)$ is the unique coarse @{term:def:closed-cone/cone} containing its relative interior. In the published [elliptic]{.other-sense}/@{term:def:elliptic-subdiagram/parabolic} diagram description its type is computed by the relevant-content rule of @def:generalized-coxeter-semifan. Equality of abstract diagram labels is not an equality of embedded @{term:def:closed-cone/cones} or @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits} without the corresponding @{term:def:group/group} identification.
4. The fan criterion is @prop:generalized-coxeter-semifan-is-fan. In particular rational polyhedral Coxeter @{term:def:closed-cone/cones} and finite $W_J$ suffice, while the [exact]{.other-sense} criterion quoted from [@AE22] concerns its specified ramification systems.
:::

::: {.proof proves="thm:semifan-recognizable-divisor"}

Inside a [maximal]{.other-sense} convex @{term:def:closed-cone/cone} of $\Sigma$, two chamber interior points can be joined by a generic piecewise-linear @{term:def:path-connectedness} meeting only finitely many @{term:not:hyperbolic-polytope-setting/mirrors} and avoiding codimension-two faces. Local finiteness inside $C$ gives a gallery through chambers in the same @{term:def:maximal-cone-of-fan/maximal-cone}. By the assumed @{term:not:coxeter-polytope-faces} rule this gallery uses precisely the generators $s_j$ with $j\in J$. Its chamber set is therefore a left coset $wW_J$. Conversely every such gallery remains in the same @{term:def:maximal-cone-of-fan/maximal-cone}. Taking closures proves (1), including the boundary faces. The case in which the entire chamber support is one @{term:def:closed-cone/cone} is included.

The half-space and @{term:def:group-orbit/stabilizer} formulas are [@AET23, Proposition 4.17(1)--(3), pp. 26--27], under the discrete integral @{term:def:reflection-in-a-vector/reflection}/chamber hypotheses stated here. Their support assertion concerns the collection $\{wL_J\}$. Part (3) follows from the face partition of the @{term:def:refinement-coarsening-of-fan/coarsening}; its diagram-type description is [@AE22, Definition 9.3, p. 53]. Part (4) follows from @prop:generalized-coxeter-semifan-is-fan.
:::

::: {.proposition #prop:semifan-coarsening-extension title="Coarsening and extension of the stable-pair classifying map"}

Let $F_S$ be a type IV moduli quotient of lattice-polarized @{term:def:k3-surface/k3-surfaces}, $R$ a @{term:def:recognizable-divisor} for which [@AE23, Thm. 9.1] applies, and $\mcf_R$ its collection of @{term:def:semitoroidal-compactification/semifans}. Write $Y_R$ for the coarse @{term:def:ksba-compactification/ksba-compactification}, whose normalization is $\overline F^{\mcf_R}$. Suppose the Coxeter fans form an admissible collection $\mcf^{\mathrm{cox}}$.

The following are equivalent.

1. At every $0$-cusp, $\mcf^{\mathrm{cox}}$ @{term:def:refinement-coarsening-of-fan/refines} $\mcf_R$.
2. The identity on $F_S$ extends to a @{term:def:cells/morphism} $\overline F^{\mcf^{\mathrm{cox}}}\to\overline F^{\mcf_R}$ over the Baily--Borel compactification.
3. The classifying map for the pairs $(X,\eps R)$ extends to a @{term:def:cells/morphism} $\overline F^{\mcf^{\mathrm{cox}}}\to Y_R$.

In particular, failure of the @{term:def:refinement-coarsening-of-fan/coarsening} at [even]{.other-sense} one $0$-cusp rules out an extension of the family of @{term:def:ksba-compactification/stable-pairs} over the Coxeter @{term:def:toroidal-compactification}.

:::

::: {.proof proves="prop:semifan-coarsening-extension"}

The normalization statement is [@AE23, Thm. 9.1], and the normalized space maps to the Baily--Borel compactification by its semitoroidal construction.

(1) implies (2) by [@AE23, Thm. 5.13], and (2) implies (3) by composition with the normalization map.

For (3) implies (2), the classifying map is dominant, since it is the identity on the dense common moduli open set. The @{term:def:toroidal-compactification} is normal. The universal property of normalization therefore factors the @{term:def:cells/morphism} uniquely through $\overline F^{\mcf_R}$. The two resulting maps to the Baily--Borel compactification agree on $F_S$, so agree everywhere by separatedness.

For (2) implies (1), apply the proof of [@AE23, Thm. 5.14] to the specified @{term:def:cells/morphism} from the @{term:def:toroidal-compactification} for $\mcf^{\mathrm{cox}}$. In that proof the @{term:def:semitoroidal-compactification/semifan} of the normal @{term:def:codomain-of-a-map/target} is constructed by merging @{term:def:maximal-cone-of-fan/maximal-cones} of the given @{term:def:codomain-of-a-map/source} fan along the codimension-one faces whose corresponding boundary curves are contracted; it is a @{term:def:refinement-coarsening-of-fan/coarsening} of the given fan. The uniqueness of the @{term:def:semitoroidal-compactification/semifan} for the normalization of $Y_R$ in [@AE23, Thm. 9.1] identifies that @{term:def:refinement-coarsening-of-fan/coarsening} with $\mcf_R$.

An extending @{term:def:ksba-compactification/stable} family would induce the @{term:def:cells/morphism} of item 3 by composition of its map to the stack of @{term:def:ksba-compactification/stable-pairs} with the coarse moduli @{term:def:cells/morphism}. Consequently failure of item 1 at one cusp precludes such a family.

:::

::: {.proposition #prop:semifan-coarsening-fails title="(W) is not automatic: the rational-curve divisor on the elliptic locus"}

Let $F$ be the moduli space of [elliptic]{.other-sense} @{term:def:k3-surface/k3-surfaces} with section $s$ and singular @{term:def:base-scheme/fibers} $f_1,\dots,f_{24}$, and let $R=s+m\sum_{i=1}^{24}f_i$ with $m\in\ZZ_{\ge1}$. Then the @{term:def:semitoroidal-compactification/semifan} of the stable-pair compactification of $F$ for the divisor $R$ is the rational-curve fan $\mcf_{\mathrm{rc}}$ of [@ABE22, §4C, printed p. 14], and $\mcf_{\mathrm{rc}}$ does not coarsen the @{term:def:coxeter-semifan}: it subdivides each chamber (@def:coxeter-semifan) of $\mcf^{\mathrm{cox}}$ by the four hyperplanes $\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp$ into nine @{term:def:closed-cone/cones}, and none of the four is the @{term:not:hyperbolic-polytope-setting/mirror} of a root.

For the unigonal class $L=s+(d+1)f$, the rational-curve divisor of $F_{2d}$ restricts to $n_d\qty{s+\frac{d+1}{24}\sum_i f_i}$. When $d=24m-1$, this is $n_dR$ [@AE23, Proposition 10.10].
:::

::: {.proof proves="prop:semifan-coarsening-fails"}

The normalization of the stable-pair compactification for $R$ is the @{term:def:toroidal-compactification} associated to the nine-cone subdivision [@ABE22, Theorem 1.2]. Its four cutting hyperplanes have normals [@ABE22, §4C, printed p. 14]
$$
\beta_L=\alpha_3+2\alpha_2-\alpha_1,\qquad \gamma_L=\alpha_3-\alpha_1,\qquad
\beta_R=\alpha_{17}+2\alpha_{18}-\alpha_{19},\qquad \gamma_R=\alpha_{17}-\alpha_{19},
$$
and the simple roots satisfy $\alpha_i^2=-2$ and $\alpha_i\cdot\alpha_j\in\{0,1\}$ for $i\ne j$, with $\alpha_1$ pendant at $\alpha_4$ and $\alpha_2,\dots,\alpha_{18}$ a chain [@ABE22, Figure 1, printed p. 12], so that $\alpha_1\cdot\alpha_2=\alpha_1\cdot\alpha_3=0$ and $\alpha_2\cdot\alpha_3=1$. Hence
$$
\gamma_L^2=-4-2\,\alpha_1\cdot\alpha_3=-4,\qquad
\beta_L^2=-12+4\,\alpha_2\cdot\alpha_3-2\,\alpha_1\cdot\alpha_3-4\,\alpha_1\cdot\alpha_2=-8,
$$
and by symmetry $\gamma_R^2=-4$ and $\beta_R^2=-8$. A vector of square $-4$ proportional to a $(-2)$-root would have irrational ratio to that root. For square $-8$ the vector would have to be twice a root up to sign, whereas $\beta_L\cdot\alpha_2=-3$ and $\beta_R\cdot\alpha_{18}=-3$. This excludes root @{term:not:hyperbolic-polytope-setting/mirrors} in all four cases. The four hyperplanes cut the interior of the chamber, so $\mcf_{\mathrm{rc}}$ strictly @{term:def:refinement-coarsening-of-fan/refines} $\mcf^{\mathrm{cox}}$ and (W) fails.

The specialization of the rational curves gives each of the $24$ singular @{term:def:base-scheme/fibres}, counted with multiplicity, coefficient $n_d(d+1)/24$ and the section coefficient $n_d$ [@ABE22, Introduction, formula preceding Theorem 1.2; @AE23, Proposition 10.10]. This determines $m$ by comparing the two coefficients. For $d=1$ the value is $1/12$. For example, at $d=1$, where $n_1=324$, it is $324s+648f$, which is not proportional to $s+24mf$ for any integer $m\ge1$ (`computations/reports/coble_679-proportionality-run.txt`). The equality of the fans in this range follows by comparing the level sets of the stratum functions [@AE23, proof of Theorem 10.16, pp. 38--39].
:::

::: {.proposition #prop:recognizability-restricts title="Recognizability under a specified lattice-polarization restriction"}

Let $S\subseteq S'\subset\Lambda_{K3}$ be the @{term:def:saturation/primitive} @{term:def:numerical-polarization/polarization} @{term:def:lattice/lattices} of [@AE23, Proposition 9.4], retaining the same @{term:def:numerical-polarization/polarizing} class and @{term:def:canonical-bundle/canonical-divisor}. Then the restriction of a @{term:def:recognizable-divisor} for $F_S$ to $F_{S'}$ is @{term:def:recognizable-divisor/recognizable}, and its @{term:def:semitoroidal-compactification/semifan} is the restriction to the corresponding cusp subspaces. Use the natural map of the specified moduli stacks; it need not be a literal inclusion of unmarked objects.
:::

::: {.proof proves="prop:recognizability-restricts"}

Every $S'$-quasipolarized Kulikov smoothing is an $S$-quasipolarized one after restriction of the marking. The same whole central surface and divisor satisfy the quantified flat-limit condition, with the same $\operatorname{Aut}^0(X_0)$ action. The assertion for the @{term:def:semitoroidal-compactification/semifans} is [@AE23, Proposition 9.4, pp. 29--30].
:::

::: {.remark #rmk:recognizable-gap title="Recognizability of the elliptic section-and-fibre divisor"}

Let $F_U$ be the moduli of [elliptic]{.other-sense} @{term:def:k3-surface/k3-surfaces} with section, and let
$$D_m=s+m\sum_{i=1}^{24}f_i,\qquad m\in\ZZ_{\ge1},$$
where singular @{term:def:base-scheme/fibres} are counted with their discriminant multiplicities. The section and @{term:def:injective-map/fibre} satisfy $s^2=-2$, $s\cdot f=1$, $f^2=0$, and span $U$ of @{term:def:rank-of-free-module/rank} two; no extra rank-one summand is required.

This divisor is @{term:def:recognizable-divisor/recognizable}. Set $d=24m-1$ and $L=s+(d+1)f$. Then $L$ is @{term:def:saturation/primitive} with $L^2=2d$ and is big and @{term:def:nef-cone/nef} on the $U$-quasipolarized locus; it is @{term:def:ample-line-bundle} after the usual ADE contraction. The inclusion $\ZZ L\subset U$ is @{term:def:saturation/primitive}. On that locus [@AE23, Proposition 10.10, p. 35] gives an equality of @{term:def:canonical-bundle/canonical-divisors}
$$R_{\mathrm{rc}}|_{F_U}=n_d\qty{s+\frac{d+1}{24}\sum_i f_i}=n_dD_m.$$
By Theorem 10.11 and Proposition 9.4 of the same paper, the left-hand divisor is @{term:def:recognizable-divisor/recognizable}. Taking the closure of a relative divisor and its @{term:def:flat-morphism/flat} limit @{term:def:commutative-diagram/commutes} with multiplying all divisor multiplicities by the fixed positive integer $n_d$. Equality of the limits after an automorphism is likewise equivalent before and after this multiplication. The recognizability condition therefore holds for $D_m$.

Its nine-cone fan is given by [@ABE22, Theorem 1.2 and §4C]. For other coefficients, numerical proportionality alone is not a proof that two pair compactifications coincide. In particular at the degree-two unigonal locus the coefficient is $1/12$, not an arbitrary integer $m$. The identification used in @lem:rcop-refinement-criterion comes from [@AE23, Theorem 10.16 and its proof, pp. 38--39], which compares the stratum functions for that coefficient. It gives the rational-curve @{term:def:semitoroidal-compactification/semifan} on the unigonal hyperplane.
:::

::: {.remark #rmk:rcop-split-computation title="Reflection chambers and stable-limit strata"}

At the $F_2$ cusp the Coxeter chamber is given in @thm:cone-inventory-printed, while @lem:rcop-refinement-criterion shows that the rational-curve @{term:def:semitoroidal-compactification/semifan} does not coarsen it. In other @{term:def:numerical-polarization/degrees}, identifying a @{term:def:reflection-in-a-vector/reflection} chamber with a region of constant @{term:def:ksba-compactification/stable} combinatorial type requires the geometric constancy or wall-crossing theorem for the chosen rational-curve divisor. The full rational-curve stable-limit decomposition is the problem of @qst:recognizable-semifan.
:::

::: {.remark #rmk:missing-stable-limit title="Stable combinatorial type from monodromy and divisor data"}

Fix a degree-$2d$ moduli problem and its [canonical]{.other-sense} rational-curve divisor. Given its cusp @{term:def:lattice/lattice}, an integral monodromy invariant $\lambda$, and the marking, @{term:not:hyperbolic-polytope-setting/mirror} and component data of the realization theorem, determine the @{term:def:ksba-compactification/stable} combinatorial type: component and conductor incidence, genera, limiting-divisor multiplicities, and contraction. Prove which of these inputs determine that type. Reconstructing an individual @{term:def:ksba-compactification/stable-pair} also requires its @{term:def:period-map/periods} and gluing parameters. A whole Coxeter @{term:def:closed-cone/cone} determines the type only if geometric constancy on that @{term:def:closed-cone/cone} has been proved.

The construction uses the Kulikov @{term:def:coble-divisor-model} and its dlt and @{term:def:ksba-compactification/stable} contractions [@AET23, Theorem 7.5; @AE22, §§8--9; @ABE22, §§7B,7G]. For the ramification divisor, reproduce the eighteen-component degeneration of [@AET23, Example 7.4, p. 48]. The corresponding operation for the rational-curve divisor requires its own realization and stable-limit theorem; the ramification example concerns a different divisor.
:::

::: {.theorem #thm:cone-inventory-printed title="The Coxeter semifan at the $F_2$ cusp"}

Let $N=U\oplus E_8(-1)^{\oplus2}\oplus A_1(-1)$ be the boundary @{term:def:lattice/lattice} of the $0$-cusp of $F_2$ and $\Gamma$ its @{term:def:coxeter-diagram}, with vertex set the $24$ roots $r_0,\dots,r_{23}$. Then the @{term:def:closed-cone/cones} of the @{term:def:coxeter-semifan} $\mcf^{\mathrm{cox}}$ at that cusp are as follows:

1. the faces of the fundamental chamber (@not:reflective-fundamental-polytope) $\mathcal K$ correspond, order-reversing, to the [elliptic]{.other-sense} and @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} $G\subseteq\Gamma$, by $F\mapsto\{i: F\subset r_i^\perp\}$ and $G\mapsto\bigcap_{i\in G}r_i^\perp$, the chamber itself corresponding to $G=\emptyset$;
2. the Type III @{term:def:closed-cone/cones} meeting the interior of the @{term:not:reflection-groups-sign-convention/positive-cone} and of dimension $d>0$ correspond to the @{term:def:elliptic-subdiagram/elliptic-subdiagrams} of @{term:def:coxeter-subdiagram/rank} $r=19-d$, which are the disjoint unions of Dynkin diagrams $G_i$ of ADE type with $\sum_i|G_i|=r$;
3. the Type II rays $\RR_{\ge0}v$ with $v^2=0$ correspond to the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}, the disjoint unions of affine Dynkin diagrams $\widehat G_i$ with $\sum_i(|\widehat G_i|-1)=17$;
4. modulo $W(N)$ the @{term:def:closed-cone/cones} are in bijection with the faces of $\mathcal K$, and modulo $O^+(N)=S_3\ltimes W(N)$ with the [elliptic]{.other-sense} and @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} modulo $S_3$; the @{term:def:parabolic-subdiagram/maximal} @{term:def:elliptic-subdiagram/parabolic} (@def:parabolic-subdiagram) ones number $4$ modulo $S_3$ [@AET23, Lemma 4.5 and Figure 1].
:::

::: {.proof proves="thm:cone-inventory-printed"}

The face description and the two symmetry quotients follow from [@AET23, Definition 4.2, Theorem 4.3 and Lemma 4.4, p. 22]. The four affine types are $\wA_{17}$, $\wD_{10}\wE_7$, $\wE_8^2\wA_1$ and $\wD_{16}\wA_1$ [@AET23, Figure 1 and Lemma 4.5, p. 22]. The associated finite @{term:def:root-system-base/root-systems} have @{term:def:rank-of-free-module/rank} $17$, expressed as $17$, $10+7$, $8+8+1$ and $16+1$ respectively. The four root-lattice labels $A_{17}$, $D_{10}\oplus E_7$, $E_8^2\oplus A_1$ and $D_{16}\oplus A_1$ correspond to the four $1$-cusp curves. The identification $T=(19,1,1)\cong N$ gives the same Vinberg diagram [@AE22, §10, Figure 4, second panel, p. 57].
:::

::: {.remark #rmk:cone-inventory title="Cone counts and diagram-automorphism orbits"}

For the [elliptic]{.other-sense} K3 Coxeter fan, the quotient by $W$ has $19$ @{term:def:facet-maximal-face/facets} and $82$ rays; the quotient by $\Gamma$ has $10$ @{term:def:facet-maximal-face/facets} and $46$ rays [@ABE22, Corollary 4.3, §4A, p. 13].

Let $G$ be the nineteen-vertex diagram of [@ABE22, Figure 1], with vertex set $V=\{1,\ldots,19\}$, and let $H_S$ be the @{term:not:schlafli-matrix-normalization} of the induced @{term:def:coxeter-subdiagram} on $S\subseteq V$. Consider the family
$$
\mathcal P_1=
\max_{\subseteq}\{S\subseteq V:H_S\text{ is positive semidefinite and }
\dim\ker H_S=1\}.
$$
The ten $\Aut G$-orbits in $\mathcal P_1$ have representatives
$$
\{1,\ldots,9\}\cup\qty{\{11,\ldots,19\}\setminus\{j\}}
\quad(11\le j\le19),
\qquad
V\setminus\{2,18\}.
$$
This is the family counted by the nullity-one predicate in the recorded calculation.[^nullity-one-orbits]

Indeed, the [maximal]{.other-sense} affine unions in $G$ are
$\widetilde E_8\sqcup\widetilde E_8$ on
$\{1,\ldots,9\}\cup\{11,\ldots,19\}$ and
$\widetilde D_{16}$ on $V\setminus\{2,18\}$ [@ABE22, §4A, Figure 1].
The first has Schläfli nullity two. Its @{term:def:parabolic-subdiagram/maximal} @{term:def:coxeter-subdiagram/subdiagrams} of nullity one are obtained by deleting one vertex from exactly one of its two affine components: every proper principal submatrix of the connected affine $E_8$ diagram is @{term:def:definiteness/positive-definite}. The second has nullity one already. Every @{term:def:definiteness/positive-semidefinite} induced @{term:def:coxeter-subdiagram} with a nonzero @{term:def:two-witnesses} is contained in the full diagram of @{term:not:coxeter-polytope-faces/walls} through the corresponding ideal vertex, so these two [maximal]{.other-sense} affine unions exhaust the possibilities. The only nontrivial automorphism of $G$ exchanges its ends; it pairs the nine deletions on the left with the nine on the right and fixes the $\widetilde D_{16}$ diagram. This gives ten @{term:def:group-orbit/orbits}.

The nine representatives of the first kind all define the same Type II ray: vanishing of the nine left @{term:not:coxeter-polytope-faces} coordinates forces vanishing of all nine right @{term:not:coxeter-polytope-faces} coordinates by the positive-coefficient relation of [@ABE22, Lemma 4.2]. The $\widetilde D_{16}$ representative defines the other Type II ray. Thus the map from these ten @{term:def:coxeter-subdiagram} @{term:def:group-orbit/orbits} to Type II rays has @{term:def:injective-map/fibres} of sizes $9$ and $1$; the $82$ and $46$ ray counts also include Type III rays.

[^nullity-one-orbits]: `computations/reports/coble_679-elliptic-cone-inventory.py` calls `maximal_parabolic_subdiagram_orbits()`; its predicate is positive semidefiniteness with nullity exactly one, followed by maximality for vertex inclusion and quotient by diagram automorphisms. The ten-orbit output is in `computations/reports/coble_679-elliptic-cone-inventory-run.txt`.
:::

::: {.corollary #cor:semifan-computed-cases title="Published ramification coarsenings and their actual divisors"}

The generalized Coxeter identification, including the necessary @{term:def:group/group} and relevance data, is established in the following cases:

1. For two-elementary K3 moduli with a fixed component $C_g$ of genus $g\ge2$, excluding the exceptional fixed-locus case $(10,8,0)$, [@AE22, Definition 9.5 and Theorem 9.10, pp. 54,56] gives the normalized @{term:def:ksba-compactification/ksba-compactification} of $(X,\epsilon C_g)$. In the initial @{term:not:hyperbolic-polytope-setting/mirror} diagram the relevant vertices are those on the $2\bar k$-cycle; under the specified @{term:def:mirror-move/mirror-moves} relevance is inherited from those relevant vertices, rather than from every vertex of the initial diagram. This includes the hyperelliptic quartic problem.
2. For degree-two @{term:def:k3-surface/k3-surfaces} and their ramification divisor $R\in|3L|$, the relevant vertices are $0,\ldots,17$ and the irrelevant vertices $18,\ldots,23$ of the twenty-four-root diagram. The normalization and Coxeter refinement are [@AET23, Theorem 1.2, p. 3; §4D and Theorem 8.2].
3. For degree-two numerical Enriques @{term:def:numerical-polarization/polarizations} and their [canonical]{.other-sense} ramification divisor, the five folded generalized @{term:def:semitoroidal-compactification/semifans} are [@AEGS25, Definition 5.4 and Lemma 5.5, p. 611]. Their identification with the normalized KSBA closure is Theorem 5.9, pp. 611--612. Relevance comes from the boundary vertices of the corresponding square or triangle and their specified @{term:def:folding-bc/foldings}.
:::

::: {.proof proves="cor:semifan-computed-cases"}

Each cited theorem identifies its explicitly constructed @{term:def:semitoroidal-compactification/semifan} with the normalization for the stated divisor. In the K3 @{term:def:endomorphism-monoid/involution} cases, the ramification @{term:def:semitoroidal-compactification/semifan} coarsens the $(-2)$ @{term:def:reflection-in-a-vector/reflection} @{term:def:semitoroidal-compactification/semifan}, which in turn coarsens the full @{term:def:reflection-in-a-vector/reflection} @{term:def:semitoroidal-compactification/semifan} (see [@AE22, proof of Theorem 9.10]). The degree-two K3 and Enriques statements give the indicated generalized constructions directly. The families and quotient descent are supplied in the cited moduli-stack constructions; a coarse @{term:def:cells/morphism} alone does not produce a @{term:def:classifying-object/universal-family} on a coarse space. None of these applications identifies the entire fixed locus with the fixed positive-genus component or transfers that component's theorem to the rational Coble ramification curve.
:::

::: {.remark #rmk:semifan-not-a-fan title="When the semifan has nonpolyhedral cones"}

For the ramification systems of [@AE22], Remark 9.11, p. 57 gives the joint finite-covolume/finite-irrelevant-subgroup criterion. For the Enriques systems, the @{term:def:semitoroidal-compactification/semifans} are fans at $0$-cusps $2$ and $4$, and are not fans at $1$, $3$ and $5$ [@AEGS25, Lemma 5.6, p. 611]. The failure is rational polyhedrality of the relevant generalized @{term:def:closed-cone/cones}, not local finiteness inside the @{term:not:reflection-groups-sign-convention/positive-cone}.
:::

::: {.example #ex:elliptic-k3-divisor-fans title="Two polarizing divisors on elliptic K3 surfaces"}

For [elliptic]{.other-sense} @{term:def:k3-surface/k3-surfaces} with section and singular @{term:def:base-scheme/fibres} counted with multiplicity, the section-and-fibre divisor $D_m$ of @rmk:recognizable-gap gives the nine-cone subdivision of each Coxeter chamber [@ABE22, Theorem 1.2 and §4C]. For the @{term:def:codomain-of-a-map/image} of the trisection of nonzero two-torsion after the specified section contraction, the corresponding chamber is a union of four Coxeter chambers [@ABE22, Theorem 1.1 and §3]. These are different @{term:def:canonical-bundle/canonical-divisor} problems and give opposite [comparisons]{.other-sense} with the @{term:def:reflection-in-a-vector/reflection} decomposition.
:::

::: {.remark #rmk:two-questions-are-one title="Known examples and the remaining rational-curve computation"}

The preceding examples do not exhaust @{term:def:recognizable-divisor/recognizable-divisors}. The [source]{.other-sense} results used here establish the fixed-component cases under their genus hypotheses, the [canonical]{.other-sense} rational-curve divisor in every positive @{term:def:numerical-polarization/degree}, and the [elliptic]{.other-sense} restriction and rescaling proved in @rmk:recognizable-gap. For the remaining two-elementary fixed-locus cases the genus-at-least-two theorem does not apply: rational fixed components have square $-2$ by @{term:not:divisor-adjunction/adjunction}, while [elliptic]{.other-sense} components have square $0$, and some cases have empty fixed locus. These facts do not preclude a different chosen @{term:def:numerical-polarization/polarizing} divisor.

For $R_{\mathrm{rc}}$ on $F_2$, @lem:rcop-refinement-criterion disproves global @{term:def:refinement-coarsening-of-fan/coarsening}, but determines only the specified unigonal trace. Thus the full ambient rational-curve @{term:def:semitoroidal-compactification/semifan} is still a [target]{.other-sense} [even]{.other-sense} in @{term:def:numerical-polarization/degree} two, as are the other cusp systems in higher @{term:def:numerical-polarization/degree}. The Coble divisor and its @{term:def:semitoroidal-compactification/semifan} remain separate geometric construction and [comparison]{.other-sense} questions.
:::

::: {.lemma #lem:rcop-refinement-criterion title="The rational-curve divisor does not coarsen the Coxeter semifan at the $F_2$ cusp"}

Let $d=1$ and let $\eta$ be the unique $0$-cusp of $F_2$, with boundary @{term:def:lattice/lattice} $N=U\oplus E_8(-1)^{\oplus2}\oplus A_1(-1)$ and @{term:def:coxeter-diagram} of twenty-four roots as in [@AET23, Def. 4.1] and @thm:cone-inventory-printed. Then the rational-curve divisor $R_{\rcop}$ has a @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$ that is not a union of @{term:def:closed-cone/cones} of $\mcf^{\mathrm{cox}}$. Consequently the classifying map of the pairs $(X,\eps R_{\rcop})$ does not extend over the Coxeter @{term:def:toroidal-compactification}, and neither does a family of @{term:def:ksba-compactification/stable-pairs} inducing that map.

:::

::: {.proof proves="lem:rcop-refinement-criterion"}

The divisor is the rational-curve divisor of [@AE23, Def. 10.3] (extended to special surfaces as in that paper), @{term:def:recognizable-divisor/recognizable} by [@AE23, Thm. 10.11]. At $d=1$ the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} cusp has invariant $p_*(\delta)=1$ by [@AE23, §10C]. Put $M=U\oplus E_8(-1)^{\oplus2}$ and write $N=\ZZ t\perp M$ with $t^2=-2$. Thus the unigonal hyperplane is $M_\RR=t^\perp$.

*The Coxeter fan on the hyperplane.* By [@AET23, Def. 4.1], the Coxeter fan in the @{term:not:reflection-groups-sign-convention/positive-cone} of $N$ is cut out by the @{term:not:hyperbolic-polytope-setting/mirrors} of all $r\in N$ with $r^2=-2$. In the integral @{term:def:orthogonal-sum/orthogonal} decomposition write $r=at+w$, $a\in\ZZ$, $w\in M$. Then
$$
w^2=2a^2-2.
$$
If $a=0$, the @{term:not:hyperbolic-polytope-setting/mirror} restricts to the @{term:not:hyperbolic-polytope-setting/mirror} of the root $w$ of $M$. Conversely every root of $M$ occurs this way. If $a\ne0$ and $w\ne0$, then $w^2\ge0$, so its perpendicular in $M_\RR$ contains no positive vector: the @{term:def:orthogonal-complement/orthogonal-complement} of any positive vector in @{term:def:signature} $(1,17)$ is @{term:def:definiteness/negative-definite}. If $w=0$, the equation forces $a=\pm1$, and the @{term:not:hyperbolic-polytope-setting/mirror} is the entire unigonal hyperplane. Thus no other ambient root @{term:not:hyperbolic-polytope-setting/mirror} cuts the @{term:not:reflection-groups-sign-convention/positive-cone} in $t^\perp$. Since $t$ is itself a root, the positive part of $t^\perp$ is a union of faces of the ambient Coxeter fan, and the induced chamber decomposition there is exactly the Coxeter chamber decomposition of $M$. In particular, in the positive part of $t^\perp$, the relative interior of an $M$-Coxeter chamber $P$ is a single relative-interior stratum of the ambient fan.

The @{term:def:closed-cone/cone} of the rational-curve @{term:def:semitoroidal-compactification/semifan}. By [@AE23, Thm. 10.16 and proof], restriction of the rational-curve @{term:def:semitoroidal-compactification/semifan} to the unigonal hyperplane is the [elliptic]{.other-sense} rational-curve fan of [@ABE22, §4C]. The same theorem, including the deformation argument in its proof, shows that its eighteen-dimensional @{term:def:maximal-cone-of-fan/maximal-cones} are actual @{term:def:closed-cone/cones} of the ambient @{term:def:semitoroidal-compactification/semifan}, not just intersections with the hyperplane. This statement applies at $d=1$: the proof explicitly handles the smaller coefficient $m=(d+1)/24\le1/3$ by identifying the unchanged stratum function.

By [@ABE22, §4C, Fig. 2 and (4.2)], the [elliptic]{.other-sense} rational-curve fan cuts $P$ into nine distinct full-dimensional @{term:def:closed-cone/cones} $\sigma_{LR}$, with $L,R\in\{1,2,3\}$. In particular $\sigma_{22}$ is a proper subcone of $P$ and its relative interior meets the relative interior of $P$ in the @{term:not:reflection-groups-sign-convention/positive-cone}. Choose $x$ in that intersection. The only relative-interior stratum of the ambient Coxeter fan containing $x$ is the relative interior of the @{term:def:closed-cone/cone} $P$ (within the @{term:not:reflection-groups-sign-convention/positive-cone}). If $\sigma_{22}$ were a union of @{term:def:closed-cone/cones} of the ambient Coxeter fan, one of those @{term:def:closed-cone/cones} containing $x$ would have $P$ as a face, and hence would contain all of $P$. This contradicts $\sigma_{22}\subsetneq P$. Thus $\sigma_{22}$ is an actual @{term:def:closed-cone/cone} of the rational-curve @{term:def:semitoroidal-compactification/semifan} which is not such a union.

The nonextension of the coarse classifying map, and hence of any @{term:def:ksba-compactification/stable} family inducing it, follows from @prop:semifan-coarsening-extension.

:::

By @lem:rcop-refinement-criterion, the @{term:def:semitoroidal-compactification/semifan} of $R_{\rcop}$ does not coarsen the @{term:def:coxeter-semifan} of @thm:cone-inventory-printed. Hence no choice of irrelevant vertex set $J$ in this diagram produces it.

## The $0$-cusps of $F_{2d}$

::: {.lemma #lem:cusp-lattice-p-greater-one title="The boundary lattice at every cusp with $p_*>1$"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta_\eta)=p>1$. Write $d=N^2d_0$ with $d_0$ squarefree, let $h=\gcd(q,N)$ for the class $\{\pm q\}$ of $\eta$, put $p=N/h$ and $a=q/h$, and set $k=d/p^2=d_0h^2$. Let $g$ generate the $\langle-2d\rangle$ summand of $L_{2d}$ and let $e_1,f_1$ be the @{term:def:based-module} of the first @{term:def:hyperbolic-plane}. Then the vector
$$\delta=a g+p e_1+p d_0q^2f_1$$
is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} representative of $\eta$, and
$$\delta^\perp/\delta\cong\langle-2d/p_*^2\rangle\oplus U\oplus E_8(-1)^{\oplus2}=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2},$$
of @{term:def:rank-of-free-module/rank} $19$ and discriminant $2k$. This is the boundary @{term:def:lattice/lattice} of the unigonal cusp of $F_{2k}$; at $k=1$ its @{term:def:coxeter-semifan} is the twenty-four-root fan [@AET23, Definition 4.1 and Figure 1, pp. 21--22]. The denominator $p_*(\delta)$ in the first summand displayed in [@AE23, §10C, p. 38] must be squared: the quotient has discriminant $2d/p_*^2=2k$, whereas the displayed $\langle-2d/p_*(\delta)\rangle$ would give $2pk$.
:::

::: {.proof proves="lem:cusp-lattice-p-greater-one"}

Write $x=A g+be_1+cf_1+W$ with $W\in H(e_2,f_2)\oplus E_8^{\oplus2}$. Then $x\cdot\delta=-2daA+p(c+d_0q^2b)$, so $x\in\delta^\perp$ exactly when $c+d_0q^2b=2pkaA$. The solutions are spanned by $u=e_1-d_0q^2f_1$ and $v=g+2pkaf_1$, together with $H(e_2,f_2)\oplus E_8^{\oplus2}$: $\delta^\perp=\langle u,v\rangle\oplus H(e_2,f_2)\oplus E_8^{\oplus2}$, of @{term:def:rank-of-free-module/rank} $2+2+16=20$. One has $\delta=av+pu$, $u^2=-2d_0q^2=-2ka^2$, $v^2=-2p^2k=-2d$ and $u\cdot v=2pka$. Choose integers $r,s$ with $as-pr=1$; then $\delta$ and $z=rv+su$ form a @{term:def:based-module} of $\langle u,v\rangle$, so $z$ generates $\langle u,v\rangle/\ZZ\delta$, and $z^2=-2dr^2+4pkars-2d_0q^2s^2=-2k(pr-as)^2=-2k$, where $ka^2=d_0q^2$. So $\delta^\perp/\delta$ is generated by $z$, the second @{term:def:hyperbolic-plane} and $E_8^{\oplus2}$, with $z^2=-2k$: it is $\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, of discriminant $2k$. The printed first summand is $\langle-2pk\rangle$, of discriminant $2pk$.
:::

::: {.lemma #lem:generalized-unigonal-hyperplane title="The generalized unigonal class at every cusp with $p_*>1$"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$, with $d=N^2d_0$, $h=\gcd(q,N)$, $p=N/h$, $a=q/h$ and $k=d/p^2=d_0h^2$ as in @lem:cusp-lattice-p-greater-one, and put $u=e_1-d_0q^2f_1$. Then $u\in\delta^\perp$ and, in $\bar T=\delta^\perp/\delta=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $z$ the generator of the first summand constructed in the proof of @lem:cusp-lattice-p-greater-one, the class of $u$ is
$$\bar u=az.$$
Consequently $u^\perp$ in $\bar T$ is $z^\perp=U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$, which is unimodular of @{term:def:rank-of-free-module/rank} $18$ and @{term:def:signature} $(1,17)$ at every such cusp, and the vectors of $\bar T$ with that @{term:not:hyperbolic-polytope-setting/mirror} are exactly the multiples $cz$: the hyperplane is the @{term:not:hyperbolic-polytope-setting/mirror} of a $(-2)$-vector exactly when $k=1$, and of a $(-2)$- or $(-4)$-vector exactly when $k\in\{1,2\}$.
:::

::: {.proof proves="lem:generalized-unigonal-hyperplane"}

One has $u\cdot\delta=p(e_1\cdot e_1)+pd_0q^2(e_1\cdot f_1)-pd_0q^2(f_1\cdot e_1)-pd_0^2q^4(f_1\cdot f_1)=pd_0q^2-pd_0q^2=0$, so $u\in\delta^\perp$. In the notation of the cited proof, $\delta=av+pu$ and $z=rv+su$ with $as-pr=1$, hence $az-r\delta=arv+asu-arv-rpu=(as-pr)u=u$, and since $z$ generates $\langle u,v\rangle/\ZZ\delta$ the class of $u$ in $\bar T$ is $az$. As $\delta^\perp=\langle u,v\rangle\oplus H(e_2,f_2)\oplus E_8^{\oplus2}$ and $z\in\langle u,v\rangle$, the @{term:def:orthogonal-complement/orthogonal-complement} of $z$ in $\bar T$ contains $U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$ and has @{term:def:rank-of-free-module/rank} $18=\operatorname{rank}\bar T-1$, so it equals it, and $z$ being @{term:def:saturation/primitive} the sum $\langle z\rangle\oplus z^\perp=\bar T$ is @{term:def:orthogonal-complement/orthogonal}. A vector $v\in\bar T$ has $v^\perp=z^\perp$ exactly when $v\in(z^\perp)^\perp=\ZZ z$, that is $v=cz$, and then $v^2=-2kc^2$. This lies in $\{-2,-4\}$ exactly when $kc^2\in\{1,2\}$, and equals $-2$ exactly when $k=1$ with $c=\pm1$.
:::

::: {.lemma #lem:wall-criterion title="A necessary condition for (W) at any $0$-cusp"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with boundary @{term:def:lattice/lattice} $\bar T=\delta^\perp/\delta$, and let $\sigma$ be an $18$-dimensional @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$ whose span $H$ is a hyperplane of $\bar T_\RR$. In (W) compare with a chamber decomposition whose @{term:not:coxeter-polytope-faces/walls} have integral normals of square $-2$ or $-4$. If $H$ is not the @{term:not:hyperbolic-polytope-setting/mirror} of a vector of $\bar T$ of square $-2$ or $-4$, then (W) fails at $\eta$. In particular, at the cusps with $d=p^2$, whose boundary @{term:def:lattice/lattice} is that of the $F_2$ cusp (@lem:cusp-lattice-p-greater-one) and whose fundamental chamber for the $(-2)$ arrangement has the $24$ simple roots [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22], (W) there implies that every $18$-dimensional @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$ spans a Weyl translate of one of those $24$ root @{term:not:hyperbolic-polytope-setting/mirrors}.
:::

::: {.proof proves="lem:wall-criterion"}

For a general choice of the @{term:def:coxeter-semifan}, (W) forces $H$ to be a @{term:not:coxeter-polytope-faces} hyperplane. Indeed, $\sigma$ would be a union of faces of chambers. The @{term:not:coxeter-polytope-faces} hyperplanes are indexed by integral normals. If no @{term:not:coxeter-polytope-faces} spans $H$, the @{term:not:coxeter-polytope-faces/walls} meet it in countably many proper linear subspaces. The relative interior of $\sigma$ contains positive vectors since a @{term:def:isotropic-subspace/totally-isotropic-subspace} has dimension at most one. Baire gives such a point off all the @{term:not:coxeter-polytope-faces/walls}. It would lie in the interior of a full chamber, which cannot be contained in $\sigma$.

A @{term:not:coxeter-polytope-faces} in the stated arrangement has a normal of square $-2$ or $-4$. For the $(-2)$ arrangement of the $F_2$ cusp, @thm:cone-inventory-printed gives its @{term:not:coxeter-polytope-faces/walls} up to chamber translation [@AET23, Definition 4.1 and Lemma 4.4]. This proves both assertions.

The bound on the squares is a hypothesis on the [comparison]{.other-sense}. For example, on the @{term:def:orthogonal-sum/orthogonal} summand $\ZZ z$ of @lem:generalized-unigonal-hyperplane one can negate $z$ and fix $z^\perp$ integrally for every $k$, although $z^2=-2k$. At the unigonal cusp the same calculation gives $-2d$. For $d\ge3$ no integral normal on that line has either of the two indicated squares. For $d=2$ the square is $-4$ and this numerical test alone is inconclusive.
:::

::: {.lemma #lem:generalized-unigonal-constraint title="What (W) forces on the generalized unigonal hyperplane"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$ and $k=d/p^2$, and let $z$ be the generator of the $\langle-2k\rangle$ summand of $\bar T$ of @lem:generalized-unigonal-hyperplane, so that $z^\perp=U(e_2,f_2)\oplus E_8(-1)^{\oplus2}$. Use the [comparison]{.other-sense} of @lem:wall-criterion. Assume
$$(\mathrm H_p)\qquad z^\perp\cap C^+\ \text{is a union of cones of }\ \mcf_{R_{\rcop},\eta},$$
the $p>1$ analogue of the last sentence of [@AE23, Thm. 10.16, printed p. 38], which is printed at $p_*=1$ only. If $k\notin\{1,2\}$ then (W) fails at $\eta$. Equivalently, under (W) the hyperplane $z^\perp$ meets $C^+$ in a set that is not a union of @{term:def:closed-cone/cones} of $\mcf_{R_{\rcop},\eta}$.
:::

::: {.proof proves="lem:generalized-unigonal-constraint"}

One has $z^2=-2k<0$, so $z^\perp$ has @{term:def:signature} $(1,17)$ and $z^\perp\cap C^+$ is a nonempty open subset of it. By $(\mathrm H_p)$ that set is a locally finite union of @{term:def:closed-subset/closed} convex @{term:def:closed-cone/cones} of $\mcf_{R_{\rcop},\eta}$, each of them contained in the closure of $C^+$ and hence, being contained in $z^\perp$, of dimension at most $18$. A @{term:def:closed-cone/cone} of dimension at most $17$ has empty interior in $z^\perp$, and a locally finite union of @{term:def:closed-subset/closed-sets} with empty interior has empty interior, so one of the @{term:def:closed-cone/cones} has dimension $18$ and spans $z^\perp$. By @lem:generalized-unigonal-hyperplane the vectors of $\bar T$ whose @{term:not:hyperbolic-polytope-setting/mirror} is $z^\perp$ are the multiples $cz$, of square $-2kc^2$, and $-2kc^2\in\{-2,-4\}$ requires $k\in\{1,2\}$ because $c^2\ge1$. So for $k\notin\{1,2\}$ the span $z^\perp$ is not the @{term:not:hyperbolic-polytope-setting/mirror} of a vector of $\bar T$ of square $-2$ or $-4$, and @lem:wall-criterion gives the failure of (W).
:::

::: {.lemma #lem:cusp-census title="The census of $0$-cusps by $(p,a,k)$"}

Let $d=N^2d_0$ with $d_0$ squarefree, and let $\eta$ be the $0$-cusp of $F_{2d}$ of class $\{\pm q\}$, $q\in\ZZ/N\ZZ$, with $h=\gcd(q,N)$, $p=N/h$, $a=q/h$ and $k=d/p^2=d_0h^2$ as in @lem:cusp-lattice-p-greater-one. Then:
1. $p=1$ exactly for the classes with $q\equiv0\pmod N$, that is for the single class $\{0\}$; every other $0$-cusp of $F_{2d}$ has $p_*>1$. So $F_{2d}$ has $\lfloor(N+2)/2\rfloor-1$ cusps with $p_*>1$, its $\lfloor(N+2)/2\rfloor$ cusps being the classes $\{\pm q\}$ [@AE23, §10C, printed p. 37].
2. At a cusp with $p_*>1$ one has $k=d_0h^2$, so $d_0h^2\in\{1,2\}$ exactly when $(d_0,h)\in\{(1,1),(2,1)\}$: the cusps with $k\in\{1,2\}$ are exactly those of $F_{2N^2}$ and of $F_{4N^2}$ whose class $\{\pm q\}$ has $\gcd(q,N)=1$, and there $k=1$ and $k=2$ respectively.
3. Consequently, if $d$ is neither a square nor twice a square, then every $0$-cusp of $F_{2d}$ with $p_*>1$ has $k\notin\{1,2\}$, and at each of them (W) for the arrangement of @lem:wall-criterion forces $(\mathrm H_p)$ of @lem:generalized-unigonal-constraint to fail.
:::

::: {.proof proves="lem:cusp-census"}

$h=\gcd(q,N)$ divides $N$, so $p=N/h=1$ exactly when $h=N$, that is when $N$ divides $q$; and $k=d/p^2=N^2d_0h^2/N^2=d_0h^2$. As $d_0\ge1$ is squarefree and $h\ge1$, the product $d_0h^2$ is $1$ only for $(d_0,h)=(1,1)$ and $2$ only for $(d_0,h)=(2,1)$. The condition $h=1$ is $\gcd(q,N)=1$, and $d_0=1$, resp. $d_0=2$, is $d=N^2$, resp. $d=2N^2$. Assertion 3 is assertion 2 with the contrapositive of @lem:generalized-unigonal-constraint.
:::

::: {.lemma #lem:k-one-two-sharp title="The exceptional cusp parameters $k=1,2$"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta)=p>1$ and $k=d/p^2\in\{1,2\}$, so that $d=N^2$ or $d=2N^2$ with $N\ge2$ and the class $\{\pm q\}$ of $\eta$ is a unit modulo $N$ (@lem:cusp-census). For the generator $z$ of the $\langle-2k\rangle$ summand in @lem:generalized-unigonal-hyperplane, one has $z^2=-2$ at $k=1$ and $z^2=-4$ at $k=2$. Thus $z^\perp$ satisfies the square condition in @lem:wall-criterion. At $k=1$ the [comparison]{.other-sense} Coxeter fan is the twenty-four-root fan of the $F_2$ cusp [@AET23, Definition 4.1 and Figure 1, pp. 21--22]. Whether $\mcf_{R_{\rcop},\eta}$ coarsens this fan is the $k=1$, $p>1$ case of @qst:recognizable-semifan.
:::

::: {.proof proves="lem:k-one-two-sharp"}

By @lem:cusp-census the cusps with $p_*>1$ and $k\in\{1,2\}$ are those with $d_0\in\{1,2\}$ and $h=1$, that is $d=N^2$ or $d=2N^2$ with $\gcd(q,N)=1$; $q\equiv0\pmod N$ would give $p=1$, so $N\ge2$. There $z^2=-2k$ is $-2$ or $-4$, so $z^\perp$ is the @{term:not:hyperbolic-polytope-setting/mirror} of $z$ itself, a vector of square $-2$ or $-4$, and the hypothesis of @lem:wall-criterion fails; the hypothesis $(\mathrm H_p)$ of @lem:generalized-unigonal-constraint is not needed because its conclusion needs $k\notin\{1,2\}$. At $k=1$ the boundary @{term:def:lattice/lattice} is $\langle-2\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, the @{term:def:lattice/lattice} of the $F_2$ cusp (@lem:cusp-lattice-p-greater-one), whose $(-2)$ arrangement has twenty-four @{term:not:coxeter-polytope-faces/walls} in a fundamental chamber [@AET23, Definition 4.1 and Figure 1, pp. 21--22].
:::

::: {.lemma #lem:k-greater-one-fan-not-prism title="The comparison fan at the $k\ge2$ cusps is not a prism"}

Let $k\ge1$, $N_k=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $g$ a generator of the first summand, $e,f$ the standard @{term:def:based-module} of $U$, and $C\subset U\oplus E_8(-1)^{\oplus2}$ the fundamental chamber (@def:weyl-chamber) of its @{term:def:root-system-base/root-system}. Then $r=g+(k-1)e+f$ is a $(-2)$-root of $N_k$, and its @{term:not:hyperbolic-polytope-setting/mirror} $r^\perp$ meets the interior of $\RR g\times C$ while being neither $\RR g$ nor the preimage of a @{term:not:coxeter-polytope-faces} of $C$ under the projection $\RR g\times(U\oplus E_8^{\oplus2})\to U\oplus E_8^{\oplus2}$. Hence the Coxeter chamber of $N_k$ is strictly contained in a translate of $\RR g\times C$. For $k\ge2$ the @{term:def:lattice/lattice} $N_k$ is not $N_1$ (their discriminants are $2k$ and $2$), and its [comparison]{.other-sense} fan is not the product of the printed $F_2$ fan with a line: it cannot be read off the $24$-root diagram.
:::

::: {.proof proves="lem:k-greater-one-fan-not-prism"}

$r^2=-2k+((k-1)e+f)^2=-2k+2(k-1)=-2$, and $r\cdot g=-2k\ne0$, so $r^\perp$ contains no line in the $g$-direction and is neither $\RR g$ nor the preimage of a hyperplane of $U\oplus E_8(-1)^{\oplus2}$. For $u$ in the interior of $C$ put $x=\frac{((k-1)e+f)\cdot u}{2k}\,g+u$; then $x$ lies in the interior of $\RR g\times C$ and $r\cdot x=-2k\cdot\frac{((k-1)e+f)\cdot u}{2k}+((k-1)e+f)\cdot u=0$, so $r^\perp$ cuts that interior. The roots of $N_k$ with zero $g$-coordinate are exactly the roots of $U\oplus E_8(-1)^{\oplus2}$, so the chamber of $N_k$ lies in a chamber of that subgroup, a translate of $\RR g\times C$, and the mixed @{term:not:coxeter-polytope-faces} shows it is strictly smaller. At $k\ge2$, $N_k$ is not isometric to $N_1$, so its fan is not the printed one, and the mixed @{term:not:coxeter-polytope-faces} shows that it is not the printed one times a line either.
:::

::: {.lemma #lem:k-not-two-reflective title="The reflective dichotomy for $N_k$"}

For $k\ge1$ put $N_k=\langle-2k\rangle\oplus U\oplus E_8(-1)^{\oplus2}$. Then $N_k$ is @{term:def:reflective-lattice/two-reflective} in the sense of @def:reflective-lattice if and only if $k=1$: the @{term:def:group/group} $W_2(N_k)$ generated by the vectors of square $-2$ has finite @{term:def:index} in $\Orth(N_k)$ exactly for $k=1$ [@Nik83, Prop. 0.2.1, printed p. 1403, and the equivalence on p. 1404; @AET23, §4A, printed p. 21]. Consequently, at a $0$-cusp of $F_{2d}$ with invariants $p_*(\delta)$ and $k=d/p_*^2$, the boundary @{term:def:lattice/lattice} is @{term:def:reflective-lattice/two-reflective} exactly when $k=1$, that is $p_*(\delta)=\sqrt d$, that is $d=N^2$ with $\gcd(q,N)=1$; in particular the unigonal cusp of $F_{2d}$ has a @{term:def:reflective-lattice/two-reflective} boundary @{term:def:lattice/lattice} only for $d=1$, and when $d$ is not a [perfect]{.other-sense} square no cusp of $F_{2d}$ has one. At $k=1$ the @{term:def:reflection/reflection-group} is the one of the printed $24$-root diagram [@AET23, Def. 4.1 and Fig. 1, printed pp. 21--22]; for $k\ge2$ it has infinite @{term:def:covolume}, so the [comparison]{.other-sense} is against a @{term:def:semitoroidal-compactification/semifan} and not a fan [@AET23, Def. 3.5, printed p. 10], and at the unigonal cusp of $F_{2d}$ with $d\ge2$ the @{term:def:reflection/reflection-group} that enters the printed proof of [@AE23, Thm. 10.16, printed pp. 38--39] is that of the hyperplane $\langle-2d\rangle^\perp\cong II_{1,17}$, not that of the $19$-dimensional @{term:def:lattice/lattice}.
:::

::: {.proof proves="lem:k-not-two-reflective"}

For $k=1$, $N_1=U\oplus(E_8(-1)^{\oplus2}\oplus A_1)$ and $W(N_1)$ has finite @{term:def:index} in $\Orth^+(N_1)$ with quotient $S_3$ [@AET23, §4A, printed p. 21]; it is also the exception of [@Nik83, Thm. 0.2.2, printed p. 1403]. For $k\ge2$, write $N_k=U\oplus K_0$ with $K_0=\langle-2k\rangle\oplus E_8(-1)^{\oplus2}$, @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} $17$. A vector $v=au+\beta$ of $K_0$ has square $-2ka^2-2|\beta|^2$, so $v^2=-2$ forces $ka^2+|\beta|^2=1$ and hence $a=0$: the $(-2)$-vectors of $K_0$ are its $E_8(-1)^{\oplus2}$ roots and span @{term:def:rank-of-free-module/rank} $16<17$. If $N_k$ were @{term:def:reflective-lattice/two-reflective}, [@Nik83, Prop. 0.2.1, printed p. 1403] would put $N_k$ in $\mathcal F_U$, so the $(-2)$-vectors would span a subgroup of finite @{term:def:index} in every complement $K_0$ in such a decomposition [@Nik83, arithmetic corollary of Theorem 0.2.2, equivalence of (1)--(3), p. 1404]. This contradicts the @{term:def:rank-of-free-module/rank} computation. So $N_k$ is not @{term:def:reflective-lattice/two-reflective} for $k\ge2$. The cusp consequence is @lem:cusp-lattice-p-greater-one with $k=d/p_*^2$: $k=1$ exactly when $d=p_*^2$, that is $d=N^2$ and $\gcd(q,N)=1$. The last clause is the proof of [@AE23, Thm. 10.16, printed pp. 38--39], whose restriction is to $\langle-2d\rangle^\perp=II_{1,17}$.
:::

::: {.lemma #lem:minus-two-reflections-lift title="Every $(-2)$-reflection of the boundary lattice is in the monodromy"}

Let $L$ be an @{term:def:even-lattice}, $\delta\in L$ @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}, $N=\delta^\perp/\delta$, and let $x\in N$ with $x^2=-2$. Then every lift $\tilde x\in\delta^\perp$ of $x$ has $\tilde x^2=-2$, and $s_{\tilde x}\colon y\mapsto y-\frac{2(y,\tilde x)}{(\tilde x,\tilde x)}\tilde x$ is an integral isometry of $L$ that fixes $\delta$, induces $s_x$ on $N$, and acts trivially on $A_L=L^*/L$. Consequently, at a $0$-cusp $\eta$ of $F_{2d}$ with boundary @{term:def:lattice/lattice} $\bar T=\delta^\perp/\delta$, the @{term:def:semitoroidal-compactification/semifan} $\mcf_{R_{\rcop},\eta}$ is invariant under $W_2(\bar T)$, the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in all $(-2)$-vectors of $\bar T$.
:::

::: {.proof proves="lem:minus-two-reflections-lift"}

Two lifts differ by $t\delta$, and $(\tilde x+t\delta)^2=\tilde x^2+2t(\tilde x\cdot\delta)+t^2\delta^2=\tilde x^2$ because $\tilde x\in\delta^\perp$ and $\delta^2=0$; the form on $N$ is induced from $\delta^\perp$, so $\tilde x^2=x^2=-2$. For $y\in L$ the product $y\cdot\tilde x$ is an integer, $L$ being @{term:def:even-bilinear-form/even}, so $s_{\tilde x}(y)=y+(y\cdot\tilde x)\tilde x$ lies in $L$; further $s_{\tilde x}(\delta)=\delta+(\delta\cdot\tilde x)\tilde x=\delta$, and $s_{\tilde x}$ is the @{term:def:reflection-in-a-vector/reflection} in the line spanned by $\tilde x$, so it induces the @{term:def:reflection-in-a-vector/reflection} $s_x$ on $N$. For $v\in L^*$ one has $v\cdot\tilde x\in\ZZ$, so $s_{\tilde x}(v)-v=(v\cdot\tilde x)\tilde x\in L$, that is, $s_{\tilde x}$ acts trivially on $A_L=L^*/L$. So $s_{\tilde x}$ lies in the @{term:def:group/group} of changes of marking $\Gamma$ of [@AE23, Cor. 2.9, printed p. 5], which for the degree-$2d$ problem is the isometry @{term:def:group/group} of $L_{2d}$, and it fixes the cusp $\ZZ\delta$; by the invariance of a @{term:def:semitoroidal-compactification/semifan} under the @{term:def:group-orbit/stabilizer} of its cusp [@AE23, Def. 5.9 and Def. 5.11, printed pp. 13--14] the @{term:def:semitoroidal-compactification/semifan} $\mcf_{R_{\rcop},\eta}$ is invariant under $s_{\tilde x}$. Letting $x$ run over the $(-2)$-vectors of $\bar T=\delta^\perp/\delta$, the @{term:def:semitoroidal-compactification/semifan} is invariant under $W_2(\bar T)$.
:::

::: {.lemma #lem:p-cusp-meets-unigonal title="Every $p_*>1$ cusp shares a $1$-cusp with the unigonal cusp"}

Let $\eta$ be a $0$-cusp of $F_{2d}$ with $p_*(\delta_\eta)=p>1$. Write $d=N^2d_0$ with $d_0$ squarefree, let $h=\gcd(q,N)$ for the class $\{\pm q\}$ of $\eta$, so that $p=N/h$ [@AE23, §10C, printed p. 37], and put $a=q/h$ and $k=d/p^2=d_0h^2$. Let $g$ generate the $\langle-2d\rangle$ summand of $L_{2d}$ and let $e_1,f_1$ be the @{term:def:based-module} of the first @{term:def:hyperbolic-plane}. Then
$$\delta=a g+p e_1+p d_0q^2f_1$$
is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} representative of $\eta$ with $p_*(\delta)=p$. The vector $e_2$ of the second @{term:def:hyperbolic-plane} is @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} with $p_*(e_2)=1$, and $\delta\cdot e_2=0$; so $J=\ZZ\delta\oplus\ZZ e_2$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} rank-two sublattice. The @{term:def:hsd-boundary-component} (@rmk:hsd-boundary-components) $F_J$ is a $1$-cusp of the Baily--Borel compactification [@AET23, §3B, printed pp. 15--16], and both $F_{\ZZ\delta}$ and $F_{\ZZ e_2}$ lie in its closure: every $0$-cusp with $p_*>1$ and the unigonal cusp of $F_{2d}$ lie on a common $1$-cusp. By the compatibility clause of [@AE23, Def. 5.11, printed p. 14] the two $0$-cusp @{term:def:semitoroidal-compactification/semifans} are constrained by the same $1$-cusp.
:::

::: {.proof proves="lem:p-cusp-meets-unigonal"}

With $d=N^2d_0$, $p=N/h$ and $a=q/h$ one has $k=d/p^2=d_0h^2$ and $ka^2=d_0q^2$. Hence $\delta^2=-2da^2+p^2(e_1+d_0q^2f_1)^2=-2da^2+2p^2d_0q^2=0$, and $\delta$ is @{term:def:saturation/primitive} because the gcd of its coordinates $(a,p,pd_0q^2)=(q/h,N/h,Nd_0q^2/h)$ is $\gcd(q,N)/h=1$. The class of $\delta/p=(q/N)g+e_1+d_0q^2f_1$ in $\Delta_{2d}$ is that of $(q/N)g=2qNd_0\cdot g/(2d)$, namely $2qNd_0$, so $\delta$ represents the cusp $\{\pm q\}$ [@AE23, §10C, printed p. 37]; $\delta/p$ lies in $L^*$ and $(\delta,f_1)=p$, so $p_*(\delta)=p$. The vector $e_2$ is @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} with $p_*(e_2)=1$, and $\delta\cdot e_2=0$ because $g,e_1,f_1$ are @{term:def:orthogonal-complement/orthogonal} to $e_2$. The plane $J$ is @{term:def:saturation/primitive}: if $m\delta+ne_2\in L$ for rational $m,n$, its $g$- and $e_1$-coordinates give $ma,mp\in\ZZ$. Since $\gcd(a,p)=1$, this forces $m\in\ZZ$; its $e_2$-coordinate then gives $n\in\ZZ$. It is @{term:def:isotropic-subspace/isotropic} because both generators are @{term:def:isotropic-subspace/isotropic} and @{term:def:orthogonal-complement/orthogonal}. By [@AET23, §3B, printed pp. 15--16] a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} rank-two $J$ defines a $1$-cusp $F_J$, and $F_I\subset\overline{F_J}$ exactly when the @{term:def:isotropic-subspace/isotropic} line $I$ lies in $J$; here both $\ZZ\delta$ and $\ZZ e_2$ do. The compatibility clause of [@AE23, Def. 5.11, printed p. 14] requires, for each $1$-cusp, that the direction sublattice $H_{I,\delta}$ of the tiling induced by the $0$-cusp $\delta$ be independent of $\delta$ in $I$; applied to the two lines in $J$ it gives $H_{J,\delta}=H_{J,e_2}$.
:::

::: {.lemma #lem:unigonal-locus-cusp-support title="The unigonal locus meets only the cusp with $p_*=1$"}

Let $F_H\hookrightarrow F_{2d}$ be the unigonal locus, of [elliptic]{.other-sense} @{term:def:k3-surface/k3-surfaces} with $L=s+(d+1)f$ [@AE23, Def. 10.9, printed p. 36]. Then the closure of $F_H$ in the Baily--Borel compactification meets only the $0$-cusps with $p_*(\delta)=1$; by [@AE23, Thm. 10.16, printed p. 38] these form a single $\Gamma$-orbit, the unigonal cusp. Consequently, at a cusp with $p_*>1$ no degeneration of a unigonal surface occurs, the identification $R_{\rcop}=n_d\qty{s+\frac{d+1}{24}\sum_i f_i}$ of [@AE23, Prop. 10.10, printed p. 36] is not available, and the restriction theorem [@AE23, Thm. 10.16, printed p. 38] cannot be applied there.
:::

::: {.proof proves="lem:unigonal-locus-cusp-support"}

In the proof of [@AE23, Thm. 10.16, printed pp. 38--39] the cusps met by the unigonal locus are those of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $\delta\in H^\perp$, and the proof records that such a $\delta$ has invariant $\delta^*=0$ (loc. cit.), that is $p_*(\delta)=1$. All $\delta$ with $p_*(\delta)=1$ are $\Gamma$-equivalent [@AE23, Thm. 10.16, printed p. 38], so there is a single such cusp. At a cusp with $p_*>1$ the hypothesis of [@AE23, Thm. 10.16, printed p. 38] fails, and with it the identification of the restriction of $R_{\rcop}$ with ABE22's divisor on which the theorem's proof rests.
:::

## The unigonal restriction in degree two

::: {.lemma #lem:unigonal-restriction title="Restriction at the cusp with $p_*=1$"}

Let $\eta$ be the $0$-cusp of $F_{2d}$ with $p_*(\delta)=1$, so that $k=d$ (@lem:cusp-census), with boundary @{term:def:lattice/lattice} $\bar T=\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ and $t$ a generator of the $\langle-2d\rangle$ summand, $t^2=-2d$. Then: (i) the restriction of $\mcf_{R_{\rcop},\eta}$ to $t^\perp$ is a fan; (ii) $t^\perp\cap C^+$ is a union of @{term:def:closed-cone/cones} of $\mcf_{R_{\rcop},\eta}$; (iii) that fan is the fan of [@ABE22, §4C, printed p. 14]; and (iv) each @{term:def:maximal-cone-of-fan/maximal-cone} of it is itself a @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$, not only a slice of a $19$-dimensional one. All four are [@AE23, Thm. 10.16, printed p. 38] with its proof.
:::

::: {.proof proves="lem:unigonal-restriction"}

The cusp with $p_*(\delta)=1$ is the one the unigonal locus meets (@lem:unigonal-locus-cusp-support), and its boundary @{term:def:lattice/lattice} is $\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ with $k=d$ (@lem:cusp-lattice-p-greater-one). [@AE23, Thm. 10.16, printed p. 38] states that the restriction of $\mcf_{R_{\rcop}}$ to $\langle-2d\rangle^\perp$ is a fan and that $\langle-2d\rangle^\perp\cap C_\delta^+$ is a union of @{term:def:closed-cone/cones} of $\mcf_{R_{\rcop}}$, which are (i) and (ii) for $t^\perp=\langle-2d\rangle^\perp$; its proof identifies that restriction with the fan of [@ABE22, §4C, printed p. 14], which is (iii), and shows that each of its @{term:def:maximal-cone-of-fan/maximal-cones} is a @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop}}$ rather than only a slice, which is (iv).
:::

::: {.lemma #lem:unigonal-hyperplane-fan title="The semifan on the unigonal hyperplane, for every $d$"}

Let $\eta$ be the $0$-cusp of $F_{2d}$ with $p_*(\delta)=1$, with $t^\perp=\langle-2d\rangle^\perp=U\oplus E_8(-1)^{\oplus2}$ as in @lem:unigonal-restriction, and let $P\subset t^\perp$ be the chamber of the Coxeter fan of $t^\perp$. Then the restriction of $\mcf_{R_{\rcop},\eta}$ to $t^\perp$ is the fan of [@ABE22, §4C, printed p. 14]: it cuts $P$ by the four hyperplanes $\beta_L^\perp$, $\gamma_L^\perp$, $\beta_R^\perp$, $\gamma_R^\perp$ into nine @{term:def:closed-cone/cones} $\sigma_{LR}$, of which $\sigma_{22}$ is one, and every one of the nine is a @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$. In particular the restriction does not depend on $d$: the same nine-cone fan occurs on the unigonal hyperplane at the unigonal cusp of every $F_{2d}$, because that hyperplane is $U\oplus E_8(-1)^{\oplus2}$ for every $d$ and the four cutting classes are classes of it.
:::

::: {.proof proves="lem:unigonal-hyperplane-fan"}

By @lem:unigonal-restriction(iii) the restricted fan is the fan of [@ABE22, §4C, printed p. 14], which cuts the Coxeter chamber $P$ of $U\oplus E_8(-1)^{\oplus2}$ by the four hyperplanes $\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp$ into the nine @{term:def:closed-cone/cones} $\sigma_{LR}$; $\sigma_{22}$ is the one used in @lem:rcop-refinement-criterion, whose @{term:def:facet-maximal-face/facets} lie on $\gamma_L^\perp$ and $\beta_L^\perp$. By @lem:unigonal-restriction(iv) each of the nine is a @{term:def:closed-cone/cone} of $\mcf_{R_{\rcop},\eta}$ and not a slice. For the independence of $d$: $\bar T=\langle-2d\rangle\oplus U\oplus E_8(-1)^{\oplus2}$ at every such cusp (@lem:cusp-lattice-p-greater-one with $k=d$), so $t^\perp=U\oplus E_8(-1)^{\oplus2}$ independently of $d$, and $\beta_L,\gamma_L,\beta_R,\gamma_R$ are classes of that summand [@ABE22, §4C, printed p. 14]; a fan defined by classes of $t^\perp$ and by the Coxeter chamber of $t^\perp$ is the same fan for every $d$.
:::

::: {.lemma #lem:f2-argument-does-not-transfer title="The $F_2$ determination does not transfer to the cusps with $p_*>1$ and $k=1$"}

Let $\eta$ be a $0$-cusp of $F_{2N^2}$ with $N\ge2$ whose class $\{\pm q\}$ is a unit modulo $N$, so that $p_*(\delta)>1$ and $k=d/p_*^2=1$ (@lem:cusp-census). Its boundary @{term:def:lattice/lattice} is $\langle-2\rangle\oplus U\oplus E_8(-1)^{\oplus2}$, with the twenty-four-root Coxeter fan of the $F_2$ cusp [@AET23, Definition 4.1 and Figure 1, pp. 21--22]. The closure of the unigonal locus is disjoint from $\eta$ (@lem:unigonal-locus-cusp-support). The nine-cone restriction in @lem:f2-cusp-is-the-refinement-case is obtained from that locus at the cusp with $p_*=1$ [@AE23, Theorem 10.16, p. 38]; the @{term:def:semitoroidal-compactification/semifan} at $\eta$ is among those to be determined in @qst:recognizable-semifan.
:::

::: {.proof proves="lem:f2-argument-does-not-transfer"}

The @{term:def:lattice/lattice} is @lem:cusp-lattice-p-greater-one at $k=1$. By @lem:unigonal-locus-cusp-support, a degeneration of an [elliptic]{.other-sense} @{term:def:k3-surface/k3-surface} with $L=s+(d+1)f$ has $p_*(\delta)=1$. Since $\eta$ has $p_*(\delta)>1$, it is outside the cusp locus of this restricting family.
:::

::: {.lemma #lem:f2-cusp-is-the-refinement-case title="The unigonal trace of the rational-curve semifan strictly refines its Coxeter chamber"}

At the unique $0$-cusp of $F_2$, write $K=\ZZ t\perp M$, where $t^2=-2$ and $M=U\oplus E_8(-1)^{\oplus2}$, with $E_8(-1)$ denoting the @{term:def:definiteness/negative-definite} $E_8$ @{term:def:lattice/lattice} in this formula. The restriction of $\mathfrak F_{R_{\mathrm{rc}},\eta}$ to the unigonal hyperplane $t^\perp=M_\RR$ is the [elliptic]{.other-sense} rational-curve fan of [@ABE22, §4C, p. 14], subdividing its Coxeter chamber into nine @{term:def:closed-cone/cones}. These @{term:def:maximal-cone-of-fan/maximal-cones} of the restricted fan are actual @{term:def:closed-cone/cones} of the ambient rational-curve @{term:def:semitoroidal-compactification/semifan}, as in the proof of [@AE23, Theorem 10.16, pp. 38--39].

This proves a @{term:def:refinement-coarsening-of-fan/strict} refinement on the unigonal hyperplane. It does not classify the whole $F_2$ @{term:def:semitoroidal-compactification/semifan} off that hyperplane, and $F_2$ is a degree-two K3 moduli space, not a Coble moduli space.
:::

::: {.proof proves="lem:f2-cusp-is-the-refinement-case"}

The restriction has the nine-cone decomposition [@AE23, proof of Theorem 10.16, pp. 38--39; @ABE22, Theorem 1.2 and §4C]. The ambient Coxeter decomposition restricts to the Coxeter decomposition of $M$: if $r=at+w$ has square $-2$, then $w^2=2a^2-2$. For $a\ne0$ and $w\ne0$, $w^2\ge0$, so $w^\perp$ contains no positive vector in the @{term:def:definiteness/lorentzian} space $M_\RR$. For $a=0$ one obtains an $M$-root @{term:not:hyperbolic-polytope-setting/mirror}; for $w=0$ one obtains $r=\pm t$. Thus there are no additional ambient $(-2)$ @{term:not:hyperbolic-polytope-setting/mirrors} cutting the interior of an $M$-chamber. The nine proper subcones strictly refine that chamber. @lem:rcop-refinement-criterion gives the resulting failure of global @{term:def:refinement-coarsening-of-fan/coarsening}.
:::

::: {.lemma #lem:shared-one-cusp-lattice title="The lattice of the shared $1$-cusp"}

Let $\eta$, $q$, $h$, $p=N/h$, $a=q/h$, $k=d/p^2=d_0h^2$, $\delta$ and $J$ be as in @lem:p-cusp-meets-unigonal. Then
$$J^\perp/J\cong\langle-2k\rangle\oplus E_8(-1)^{\oplus2},$$
of @{term:def:rank-of-free-module/rank} $17$. At $k=1$ ($d=p^2$, $h=1$) this is $E_8(-1)^{\oplus2}\oplus A_1(-1)$, the @{term:def:parabolic-subdiagram} $E_8^2A_1$ of the $24$-root diagram [@AET23, Lemma 4.5, printed p. 23]; for every $k$ it is the @{term:def:lattice/lattice} in which the tiling $F_{\delta,J}$ of [@AE23, Def. 5.11, printed p. 14] lives.
:::

::: {.proof proves="lem:shared-one-cusp-lattice"}

Write $x=A g+be_1+cf_1+de_2+ef_2+w$ with $w\in E_8^{\oplus2}$. Then $x\cdot e_2=e$, so $e=0$, and $x\cdot\delta=-2daA+p(c+d_0q^2b)$, so $c+d_0q^2b=2pkaA$. The solutions are spanned by $u=e_1-d_0q^2f_1$, $v=g+2pkaf_1$ and $e_2$, together with $E_8^{\oplus2}$: $J^\perp=\langle u,v\rangle\oplus\ZZ e_2\oplus E_8^{\oplus2}$, of @{term:def:rank-of-free-module/rank} $2+1+16=19$. One has $\delta=av+pu$, $u^2=-2d_0q^2$, $v^2=-2p^2k=-2d$ and $u\cdot v=2pka$. Choose integers $r,s$ with $as-pr=1$; then $\delta$ and $z=rv+su$ form a @{term:def:based-module} of $\langle u,v\rangle$, so $z$ generates $\langle u,v\rangle/\ZZ\delta$. Moreover $z^2=-2dr^2+4pkars-2d_0q^2s^2=-2k(pr-as)^2=-2k$, where $ka^2=d_0q^2$. So $J^\perp/J$ is generated by $z$ and $E_8^{\oplus2}$, with $z^2=-2k$: it is $\langle-2k\rangle\oplus E_8(-1)^{\oplus2}$, of @{term:def:rank-of-free-module/rank} $17$. At $k=1$, $\langle-2\rangle\oplus E_8(-1)^{\oplus2}$ is the @{term:def:parabolic-subdiagram} $E_8^2A_1$ of the $24$-root diagram [@AET23, Lemma 4.5, printed p. 23].
:::

::: {.question #qst:recognizable-semifan title="Determine the full rational-curve semifans and their Coxeter comparison"}


Research: [research#679](https://github.com/dzackgarza/research/issues/679).

For every $d\ge1$ and every $0$-cusp of the fixed degree-$2d$ K3 moduli problem, determine the [complete]{.other-sense} @{term:def:semitoroidal-compactification/semifan} of the @{term:def:recognizable-divisor/recognizable} rational-curve divisor $R_{\mathrm{rc}}$. This includes the part of the $F_2$ @{term:def:semitoroidal-compactification/semifan} off its unigonal hyperplanes, not only the higher-degree cusps. Determine @{term:def:ksba-compactification/stable} combinatorial types, [maximal]{.other-sense} convex constancy regions and their faces, with the actual @{term:def:hsd-arithmetic-subgroup/arithmetic} action and isotropic-plane compatibility.

The existence of the @{term:def:semitoroidal-compactification/semifan} and recognizability are established by [@AE23, Theorems 9.1 and 10.11]. At cusps with $p^*(\delta)=1$, Theorem 10.16 identifies its restriction to each specified unigonal hyperplane with the [elliptic]{.other-sense} fan and proves that this hyperplane is a union of actual @{term:def:closed-cone/cones}. At the $F_2$ cusp, @lem:rcop-refinement-criterion consequently disproves @{term:def:refinement-coarsening-of-fan/coarsening} by the Coxeter fan.

Compare the full result with the Coxeter decomposition of the specified @{term:def:reflection/reflection-group}: prove refinement, @{term:def:refinement-coarsening-of-fan/coarsening} or the precise regions of incomparability. If @{term:def:refinement-coarsening-of-fan/coarsening} holds, determine and prove the equivariant irrelevant-root rule of @thm:semifan-recognizable-divisor. If it fails, determine the extra cuts from the stable-limit geometry. Treat the non-unigonal cusp cases with the constraints of @lem:generalized-unigonal-constraint and @lem:wall-criterion, under their [exact]{.other-sense} @{term:def:lattice/lattice} and restriction hypotheses. Compare the divisors and @{term:def:semitoroidal-compactification/semifans} under any boundary-lattice isometry used.

Construct the rational-curve @{term:def:ksba-compactification/stable} limits described in @rmk:missing-stable-limit. When using the known ramification compactifications in @cor:semifan-computed-cases, compare their divisors with the rational-curve divisor.
:::
