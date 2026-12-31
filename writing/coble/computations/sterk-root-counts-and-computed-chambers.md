---
unit: computation
status: partial
tags:
  - sterk
  - vinberg
  - reflection-groups
  - cusps
notes: |-
  Provenance: the Sterk root-count discrepancy note, recorded 2026-08-20 from the Sage initialization computation. The comparison data are the CoxIter cusp-lattice results and the folded Sterk-diagram computations. The criterion for the reflection subgroup at a cusp is Alexeev--Engel--Garza--Schaffler, Nagoya Math. J. 259 (2025), Definition 3.6, Lemma 3.4, Corollary 3.12 and §3.8; the lift and divisibility computations are `computations/reports/coble_sterk-root-lifts.py` and its transcript, the polytope and orbit computations `computations/reports/coble_sterk-reflection-subgroups.py` and its transcript.
---

# Sterk's simple-root counts and the computed Vinberg chambers {#sec-sterk-root-counts-and-computed-chambers}


## The lattices and the two computations

::: {.proposition #prop:sterk-cusp-quotients title="The five cusps and their hyperbolic quotients"}

Let $\Gamma$ be Sterk's @{term:def:group/group}, identified with $\gent$ in @prop:sterk-group-identification.
Every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector of $\ten = U\oplus E_{10}(2)$ lies in the $\Gamma$-orbit of exactly one of
$$
\eta_1 = e,\quad
\eta_2 = e',\quad
\eta_3 = e'+f'+\omega,\quad
\eta_4 = e'+2f'+\alpha,\quad
\eta_5 = 2e+2f+\alpha,
$$
with $\omega = 2w_8$ and $\alpha = 2w_1$ in the @{term:def:dualizable-object/dual} @{term:def:based-module} (Coble @{term:def:lattice/lattice} @{term:def:isotropic-subspace/isotropic} candidates (@sec-coble-lattice-isotropic-candidates)) [@Ste91, Prop. 4.2.3, printed p. 16].
Each quotient $\eta_j^{\perp}/\eta_j$ is a @{term:not:reflection-groups-sign-convention} of @{term:def:rank-of-free-module/rank} $10$, so it determines a copy of $\HH^9$ (@def:hyperbolic-model), and
$$
\eta_1^{\perp}/\eta_1 \cong U(2)\oplus E_8(2) = E_{10}(2),
\qquad
\eta_j^{\perp}/\eta_j \cong U\oplus E_8(2) \quad (j = 2,3,4,5)
$$
[@Ste91, Lem. 4.3.4, printed p. 18].
These @{term:def:lattice/lattices} are @{term:def:even-lattice/even} and $2$-elementary (@def:p-elementary) of types $(10,10,0)$ and $(10,8,0)$ respectively.
:::

::: {.proof proves="prop:sterk-cusp-quotients"}

The @{term:def:group-orbit/orbit} statement and the two isometries are the cited results.
For an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} $N$, the @{term:def:metric-dual/discriminant-group} of $N(2)$ is $\tfrac12 N(2)/N(2)\cong(\ZZ/2)^{\rank N}$, and its quadratic form takes the value $\tfrac12 y^2_N\in\ZZ$ on the class of $\tfrac12 y$, because $N$ is @{term:def:even-lattice/even}.
The @{term:def:lattice/lattice} $U$ is unimodular, and $U(2)$ and $E_8(2)$ are of the form $N(2)$, so $A_{U(2)\oplus E_8(2)}\cong(\ZZ/2)^{10}$ and $A_{U\oplus E_8(2)}\cong(\ZZ/2)^{8}$, both with quadratic values in $\ZZ/2\ZZ\subseteq\QQ/2\ZZ$.
By the definition of the @{term:def:lattice-coparity} in @thm:two-elementary-classification, $\delta = 0$ in both cases.
:::

::: {.proposition #prop:sterk-reflection-subgroup-diagrams title="Sterk's diagrams of the reflection subgroups"}

For $v = \eta_j$, let $G_v$ be the @{term:def:codomain-of-a-map/image} in $\Orth(v^{\perp}/\ZZ v)$ of the @{term:def:group-orbit/stabilizer} of $v$ in $\Gamma$, and let $W_v\leq G_v$ be its @{term:def:reflection-in-a-vector/reflection} subgroup.
The @{term:def:coxeter-vinberg-diagram} of $W_{\eta_j}$ has $12, 10, 12, 11, 14$ nodes for $j = 1,\dots,5$.
The squares of the corresponding roots are, in the same order,
$12\times(-4)$; $9\times(-4)$ and $1\times(-2)$; $10\times(-4)$ and $2\times(-2)$; $9\times(-4)$ and $2\times(-2)$; and $10\times(-4)$ and $4\times(-2)$
[@Ste91, §§4.3.5--4.3.9, Figs. 4, 6, 8, 10, 12].
:::

::: {.proof proves="prop:sterk-reflection-subgroup-diagrams"}
For $j=1,\ldots,5$ use respectively the @{term:not:coxeter-polytope-faces} roots in [@Ste91, §§4.3.5–4.3.9, Figures 4, 6, 8, 10 and 12].
Each @{term:not:coxeter-polytope-faces} contributes one simple @{term:def:reflection-in-a-vector/reflection}, independently of any further symmetries of the chamber in $G_v$.
Separating the listed roots by square, the numbers of square $-2$ are $0,1,2,2,4$ and the numbers of square $-4$ are $12,9,10,9,10$.
Adding within each diagram gives the five node counts.
:::

| Cusp | Nodes of the Sterk diagram | Vinberg @{term:not:coxeter-polytope-faces/walls} | Ideal vertices of the Vinberg chamber |
| --- | --- | --- | --- |
| 1 | 12 | 10 | 1 |
| 2 | 10 | 10 | 2 |
| 3 | 12 | 10 | 2 |
| 4 | 11 | 10 | 2 |
| 5 | 14 | 10 | 2 |

## The computed chambers are hyperbolic simplices

::: {.proposition #prop:nine-roots-insufficient title="A finite-volume chamber in $\HH^9$ has at least ten walls"}

Let $P\iscontainedin\HH^n_L$ be a @{term:def:coxeter-polytope} of finite volume. Then $P$ has at least $n+1$ @{term:not:coxeter-polytope-faces/walls}. In particular a finite-volume @{term:def:coxeter-polytope} in $\HH^9_L$ has at least $10$ @{term:not:coxeter-polytope-faces/walls}.
:::

::: {.proof proves="prop:nine-roots-insufficient"}

Fix $v_0\in C_L^+$ and use the affine chart $A\definedas\theset{v\in L_\RR \mid \beta_L(v,v_0) = 1}\cong\RR^n$ of $\PP(L_\RR)$. It meets every line of the @{term:def:closed-subset/closed} @{term:not:reflection-groups-sign-convention/positive-cone} in one point, so the @{term:def:projective-variety/projective} model $\BB^n_L$ of @def:hyperbolic-model is an open ball $B\iscontainedin A$ with boundary @{term:def:spheres} $\partial B$, the @{term:def:codomain-of-a-map/image} of the @{term:def:isotropic-subspace/isotropic} @{term:def:closed-cone/cone}. Let $\alpha_1,\dots,\alpha_k$ be the roots of the @{term:not:coxeter-polytope-faces/walls} of $P$ and $\ell_i\definedas\beta_L(\cdot,\alpha_i)$, affine functions on $A$, signed so that $P = B\intersect Q$ with $Q\definedas\theset{x\in A \mid \ell_i(x)\geq0 \text{ for all } i}$.

*The closure is a polytope.* By @thm:coxeter-polytope-volume(1) the closure $\overline P$ of $P$ in $A$ is the convex hull of finitely many points, so it is a polytope [@Zie95, Thm. 2.15]. It is $n$-dimensional, because $P$ is a @{term:def:fundamental-domain} of a properly discontinuous action and so has nonempty interior.

Each @{term:def:facet-maximal-face/facet} lies in a @{term:not:coxeter-polytope-faces}. Let $F$ be a @{term:def:facet-maximal-face/facet} of $\overline P$, with affine hull the hyperplane $\operatorname{aff}F$. The set $\operatorname{aff}F\intersect\partial B$ is a @{term:def:path-connectedness/sphere} of dimension at most $n-2$ or empty, so it has empty interior in $\operatorname{aff}F$, and the relative interior of $F$ contains a point $x\in B$. Near $x$ the sets $\overline P$ and $Q$ agree, because $\overline P\intersect B = P = B\intersect Q$; so $x$ lies in the boundary of $Q$ and $\ell_i(x) = 0$ for some $i$. The same holds at every point of the dense open subset $F^\circ\setminus\partial B$ of the relative interior $F^\circ$ of $F$, so the @{term:def:closed-subset/closed-subsets} $F\intersect\theset{\ell_i = 0}$, $1\leq i\leq k$, cover $F$. One of them has nonempty interior in $F$, and then $\operatorname{aff}F = \theset{\ell_i = 0}$. Distinct @{term:def:facet-maximal-face/facets} have distinct affine hulls, so $F\mapsto\alpha_i$ is an injection from the set of @{term:def:facet-maximal-face/facets} of $\overline P$ to the set of @{term:not:coxeter-polytope-faces/walls} of $P$.

An $n$-polytope has at least $n+1$ @{term:def:facet-maximal-face/facets}. By [@Zie95, Thm. 2.15(7)], $\overline P = \theset{x \mid u_j(x)\leq c_j,\ 1\leq j\leq m}$, one inequality for each of its $m$ @{term:def:facet-maximal-face/facets}, with $u_j$ linear. Suppose $m\leq n$. If $u_1,\dots,u_m$ span a subspace of dimension less than $n$, choose $d\neq0$ with $u_j(d) = 0$ for all $j$; otherwise $m = n$, the $u_j$ form a @{term:def:based-module} of the @{term:def:dualizable-object/dual} space, and there is $d$ with $u_j(d) = -1$ for all $j$. In both cases $x+td\in\overline P$ for every $x\in\overline P$ and $t\geq0$, which contradicts boundedness. So $m\geq n+1$.

Hence $k\geq m\geq n+1$, and $k\geq10$ when $n = 9$.
:::

::: {.corollary #cor:ten-walls-is-simplex title="Exactly ten walls means a simplex"}

A finite-volume @{term:def:coxeter-polytope} in $\HH^9$ with exactly $10$ @{term:not:coxeter-polytope-faces/walls} is a $9$-simplex, the case of @cor:coxeter-simplex-volume.
Its face numbers are $f_k = \binom{10}{k+1}$, that is
$$
(f_0,\dots,f_9) = (10, 45, 120, 210, 252, 210, 120, 45, 10, 1).
$$
:::

::: {.proof proves="cor:ten-walls-is-simplex"}

By @thm:coxeter-polytope-volume(1) the closure $\overline P$ of the polytope in the @{term:def:projective-variety/projective} model is a compact convex $9$-dimensional polytope with $10$ @{term:def:facet-maximal-face/facets}.
In an affine chart with an interior point of $\overline P$ as origin, the polar polytope of $\overline P$ is a $9$-dimensional polytope with one vertex for each @{term:def:facet-maximal-face/facet} of $\overline P$, so it has $10$ vertices.
Ten points that span an affine space of dimension $9$ are affinely independent, so the polar polytope is a $9$-simplex, and $\overline P$, the polar of a simplex, is a $9$-simplex.
The $k$-faces of a $9$-simplex correspond to the $(k+1)$-element subsets of its $10$ vertices, which gives $f_k = \binom{10}{k+1}$.
:::

::: {.example #ex:coxiter-f-vectors-of-sterk-diagrams title="Face numbers of the folded Sterk diagrams"}

CoxIter returns the simplex $f$-vector of @cor:ten-walls-is-simplex for the folded Sterk 2 diagram and for both rank-$10$ $0$-cusp diagrams $(10,8,0)_1$ and $(10,10,0)_1$ (CoxIter results for cusp @{term:def:lattice/lattices} (@sec-coxiter-results-for-cusp-lattices)).
For the Sterk 1, 3, 4 and 5 diagrams it returns $f_0 = 23, 33, 26, 115$, so those four polyhedra have more vertices than a simplex.
:::

::: {.example #ex:vinberg-chambers-of-cusp-quotients title="Chambers of the rank-$10$ quotient lattices"}

CoxIter, run on the $0$-cusp diagram of $(10,10,0)_1$, returns dimension $9$, one vertex at infinity, Gram field $\QQ$, and the simplex $f$-vector; run on $(10,8,0)_1$ it returns dimension $9$, two vertices at infinity, Gram field $\QQ[\sqrt2]$, and the same $f$-vector.
Vinberg's algorithm on $\eta_1^{\perp}/\eta_1 \cong E_{10}(2)$, of type $(10,10,0)$, returns ten roots and one ideal vertex; on $\eta_j^{\perp}/\eta_j\cong U\oplus E_8(2)$, of type $(10,8,0)$, it returns ten roots and two ideal vertices for each of $j = 2,3,4,5$.
:::

::: {.lemma #lem:computed-chamber-roots-gram title="The ten roots and their Gram matrix"}

Let $E_8$ be negative-definite, let $N_1 = U(2)\oplus E_8(2)$ and $N_2 = U\oplus E_8(2)$, and for $c = 1,2$ let $\eps_1,\eps_2$ be the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} of the @{term:def:hyperbolic-plane/hyperbolic} summand of $N_c$, so that $\eps_1\cdot\eps_2 = 2$ in $N_1$ and $\eps_1\cdot\eps_2 = 1$ in $N_2$.
Let $\eps_{2+i} = \alpha_i$ for the simple roots $\alpha_1,\dots,\alpha_8$ of $E_8(2)$ in Bourbaki numbering, and set
$$
r_c = c\,\eps_2 + 2\eps_3 + 3\eps_4 + 4\eps_5 + 6\eps_6 + 5\eps_7 + 4\eps_8 + 3\eps_9 + 2\eps_{10}.
$$
The coefficients $(2,3,4,6,5,4,3,2)$ are the marks of the highest root of $E_8$.
Consider the ten vectors
$$
-\eps_3,\ -\eps_4,\ \dots,\ -\eps_{10},
\qquad
\eps_1 - \eps_2,
\qquad
r_c
$$
of $N_c$.

1. In $N_1$ all ten have square $-4$ and @{term:def:lattice-divisibility/divisibility} $2$, so they are @{term:def:2elementary-long-root/long-roots}. They form a $\ZZ$-basis of $N_1$, and their @{term:def:coxeter-vinberg-diagram} is $T_{2,3,7}$ with every @{term:def:coxeter-diagram-edge/edge} of label $3$.
2. In $N_2$ the vector $\eps_1-\eps_2$ has square $-2$ and is a @{term:def:2elementary-roots}, and the other nine have square $-4$ and @{term:def:lattice-divisibility/divisibility} $2$ and are @{term:def:2elementary-long-root/long-roots}. They span a sublattice of @{term:def:index} $2$ in $N_2$. Their @{term:def:coxeter-vinberg-diagram} has the same @{term:def:free-category/underlying-graph} as in (1), with label $4$ on the @{term:def:coxeter-diagram-edge/edge} joining $\eps_1-\eps_2$ and $r_2$ and label $3$ on every other @{term:def:coxeter-diagram-edge/edge}.
3. In both cases distinct vectors of the list have products in $\{0,2\}$.
:::

::: {.proof proves="lem:computed-chamber-roots-gram"}

Order the vectors as $-\eps_3,\dots,-\eps_{10},\ \eps_1-\eps_2,\ r_c$.
In $N_1$ their Gram matrix is
$$
\begin{pmatrix}
-4 & 0 & 2 & 0 & 0 & 0 & 0 & 0 & 0 & 0\\
0 & -4 & 0 & 2 & 0 & 0 & 0 & 0 & 0 & 0\\
2 & 0 & -4 & 2 & 0 & 0 & 0 & 0 & 0 & 0\\
0 & 2 & 2 & -4 & 2 & 0 & 0 & 0 & 0 & 0\\
0 & 0 & 0 & 2 & -4 & 2 & 0 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & 2 & -4 & 2 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & 0 & 2 & -4 & 2 & 0 & 0\\
0 & 0 & 0 & 0 & 0 & 0 & 2 & -4 & 0 & 2\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & -4 & 2\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 2 & 2 & -4
\end{pmatrix},
$$
and in $N_2$ it is the same matrix with the entry in position $(9,9)$ replaced by $-2$.
The matrix expressing the ten vectors in the @{term:def:based-module} $\eps_1,\dots,\eps_{10}$ has determinant $1$ for $c=1$ and $2$ for $c=2$, which gives the $\ZZ$-basis in (1) and the @{term:def:index} in (2).

Every pairing of two vectors of $N_1 = (U\oplus E_8)(2)$ lies in $2\ZZ$. Since $U\oplus E_8$ is unimodular, every @{term:def:saturation/primitive-vector} of $N_1$ has @{term:def:lattice-divisibility/divisibility} $2$, including the ten displayed vectors.
In $N_2$ the vectors $-\eps_{2+i}$ are @{term:def:orthogonal-complement/orthogonal} to $U$ and pair evenly with $E_8(2)$, and $r_2$ has $r_2\cdot\eps_1 = 2$, $r_2\cdot\eps_2 = 0$ and pairs evenly with $E_8(2)$; so these nine vectors have @{term:def:lattice-divisibility/divisibility} $2$.

The @{term:def:bond-invariant} of @def:bond-invariant is $t = 4\cdot 2^2/((-4)(-4)) = 1$ for two vectors of square $-4$ with product $2$, which is label $3$, and $t = 4\cdot 2^2/((-2)(-4)) = 2$ for $\eps_1-\eps_2$ and $r_2$ in $N_2$, which is label $4$.
The nonzero off-diagonal entries join $-\eps_3,-\eps_5,-\eps_6,-\eps_7,-\eps_8,-\eps_9,-\eps_{10},\ r_c,\ \eps_1-\eps_2$ in a chain, with $-\eps_4$ attached to $-\eps_6$.
The three arms at $-\eps_6$ have $2$, $3$ and $7$ nodes counted with $-\eps_6$, which is the graph $T_{2,3,7}$.
:::

::: {.example #ex:computed-chamber-simple-roots title="The simple roots of the computed chambers"}

Under the isometries of @prop:sterk-cusp-quotients, $\eta_1^{\perp}/\eta_1\cong N_1$ and $\eta_2^{\perp}/\eta_2\cong N_2$ in the notation of @lem:computed-chamber-roots-gram.
The ten roots that Vinberg's algorithm returns for $\eta_1^{\perp}/\eta_1$ are the ten vectors of @lem:computed-chamber-roots-gram with $c = 1$, and those for $\eta_2^{\perp}/\eta_2$ are the ten vectors with $c = 2$.
For $\eta_2$ the squares are $9\times(-4)$ and $1\times(-2)$, the same as for Sterk's cusp-$2$ diagram in @prop:sterk-reflection-subgroup-diagrams.
:::

## The index of each published domain {#subsec-sterk-reflection-subgroup-index}

::: {.theorem #thm:sterk-reflection-subgroup-index title="Each published domain is a union of chambers, and its index"}

Let $\eta_j$ be Sterk's representative of the $j$-th cusp ([@Ste91, (4.2.3), printed p. 16]) --- except at $j = 4$, where the paper prints a second vector, $2e'+f'+\bar\alpha_1$ ([@Ste91, (4.3.8), printed p. 23]), the one Fig. 10 is drawn at and the only one its eleven @{term:not:coxeter-polytope-faces/walls} are @{term:def:orthogonal-complement/orthogonal} to --- and put $K_j = \eta_j^\perp/\ZZ\eta_j$, $W(K_j)$ the @{term:def:reflection-group} (@def:group) of the @{term:def:lattice/lattice} $K_j$, generated by the @{term:def:reflection-in-a-vector/reflections} in its roots (@def:reflection; @def:k-root), $W_j \leq W(K_j)$ the @{term:def:reflection-in-a-vector/reflection} subgroup of $G_v$ whose @{term:def:coxeter-vinberg-diagram} is the one Sterk prints, and $P_j$ the [domain]{.other-sense} that diagram bounds. Then

1. $P_j$ is a @{term:def:coxeter-polytope} and a union of chambers (@not:reflective-fundamental-polytope) of $W(K_j)$, and the number of those chambers is the @{term:def:index} of $W_j$ in $W(K_j)$;
2. that @{term:def:index} and the ideal vertices are:

| $j$ | Sterk's figure | $[W(K_j) : W_j]$ | ideal vertices of $P_j$ | constituent chambers through them | ideal vertices of chambers that are not vertices of $P_j$ | dimension of the face of $P_j$ holding them |
|:--|:--|--:|--:|:--|--:|:--|
| 1 | 4.3.5, p. 19 | 269824 | 9 | $[256^{4},30720^{2},69120^{3}]$ | 0 | --- |
| 2 | 4.3.6, p. 21 | 1 | 2 | $[1,1]$ | 0 | --- |
| 3 | 4.3.7, p. 22 | 240 | 4 | $[56,56,128,240]$ | 0 | --- |
| 4 | 4.3.8, p. 23 | 270 | 5 | $[1,1,128,140,270]$ | 0 | --- |
| 5 | 4.3.9, p. 24 | 34560 | 13 | $[128^{4},1792^{4},4480^{2},8960^{2},34560]$ | 0 | --- |

3. at $j = 2$ the @{term:def:index} is $1$, which is Sterk's own statement $O(H\oplus E_8(-2)) = \set{\pm1}W_{e'}$ ([@Ste91, (4.3.6), printed p. 21]).

The five rows correspond to [@Ste91, (4.3.5)--(4.3.9), pp. 19, 21, 22, 23 and 24, Figs. 4, 6, 8, 10 and 12].

:::

::: {.proof proves="thm:sterk-reflection-subgroup-index"}
The @{term:not:coxeter-polytope-faces} sets of $P_j$ are the [complete]{.other-sense} sets in the cited figures. Their squares, Gram matrices and $f$-vectors are computed in `computations/reports/coble_sterk-reflection-subgroup-index.py` and its transcript `coble_sterk-reflection-subgroup-index-run.txt`; the $f$-vectors agree with @sec-coxiter-results-for-cusp-lattices. For @{term:not:coxeter-polytope-faces/walls} of squares $q,q'$ and pairing $b$, the @{term:def:bond-invariant} is $4b^2/(qq')$ (@def:bond-invariant). The finite labels at these cusps are $2$, $3$ and $4$, giving dihedral angles $\pi/2$, $\pi/3$ and $\pi/4$. For a pair of @{term:not:coxeter-polytope-faces/walls} with infinite @{term:def:reflection-in-a-vector/reflection} order, the Gram data distinguish the asymptotically @{term:def:coxeter-vinberg-diagram/parallel} case ($t=4$) from the ultraparallel case ($t>4$), by @prop:bond-invariant-rational. Thus $P_j$ is a @{term:def:coxeter-polytope} and a @{term:def:fundamental-domain/strict-fundamental-domain} for its wall-reflection @{term:def:group/group} $W_j$.


Every @{term:not:coxeter-polytope-faces} of $P_j$ is a root @{term:not:hyperbolic-polytope-setting/mirror} of $K_j$, with @{term:def:reflection-in-a-vector/reflection} in $G_v$. Hence $P_j$ is a union of chambers of $W(K_j)$: each chamber is a connected component of the complement of the @{term:not:hyperbolic-polytope-setting/mirror} arrangement and lies either inside $P_j$ or outside its interior. The @{term:def:closed-cone/cones} of $P_j$ and of the constituent chambers are pointed. Convexity makes the constituent chambers connected through shared @{term:def:facet-maximal-face/facets}. Starting with a chamber containing an interior point of $P_j$, cross its @{term:def:facet-maximal-face/facets} and retain precisely those chambers satisfying every @{term:not:coxeter-polytope-faces} inequality of $P_j$. This finite enumeration gives the displayed counts. Containment is determined both from the chamber's extreme rays and from the coefficients of the @{term:not:coxeter-polytope-faces/walls} of $P_j$ in its @{term:not:coxeter-polytope-faces} @{term:def:based-module}; the two calculations agree.

To find the initial point, let $r_i$ be the extreme rays of $P_j$ and maximize $t$ subject to $\sum_i\lambda_i b(r_i,w)+t\le0$ for every @{term:not:coxeter-polytope-faces} $w$, $\lambda_i\ge0$ and $\sum_i\lambda_i=1$. The optimum is positive exactly when a nonnegative combination of the rays is strictly inside every @{term:not:coxeter-polytope-faces}: a feasible point proves one implication, and rescaling a strictly interior combination proves the other. The computation uses [exact]{.other-sense} rational [arithmetic]{.other-sense}.


The @{term:def:index} is the @{term:def:covolume} ratio $\vol(P_j)/\vol(C_j)$ of @def:covolume, and the count of chambers determines this ratio. In [odd]{.other-sense} dimension the Euler [characteristic]{.other-sense} vanishes, so it cannot determine the @{term:def:covolume}.

An ideal vertex of $P_j$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} ray of $P_j$ and the @{term:not:coxeter-polytope-faces/walls} of $P_j$ through it form a @{term:def:elliptic-subdiagram/parabolic-subdiagram} of @{term:def:coxeter-subdiagram/rank} $n-1$ (@cor:ideal-vertices-are-parabolic); an ideal ray of a constituent chamber either is such a vertex of $P_j$, and then the column counts the chambers having it, or lies in the relative interior of a proper face of $P_j$. That face is the intersection of $P_j$ with the @{term:def:orthogonal-complement/orthogonal-complement} of the @{term:not:coxeter-polytope-faces/walls} of $P_j$ through the ray, so its dimension is $9$ minus the @{term:def:rank-of-free-module/rank} of those @{term:not:coxeter-polytope-faces/walls} and not minus their number (@prop:polytope-vertex-subdiagram); the displayed dimensions use these @{term:def:coxeter-subdiagram/ranks}.
:::

::: {.example #ex:gram-fields-of-sterk-diagrams title="Gram fields of the folded Sterk diagrams"}

CoxIter returns Gram field $\QQ$ for the folded Sterk 1 diagram and for $(10,10,0)_1$, and $\QQ[\sqrt2]$ for the other four folded diagrams and for $(10,8,0)_1$ and $(9,9,1)_1$.
Here $\sqrt2 = 2\cos(\pi/4)$ comes from the label-$4$ bonds of these diagrams.
:::

## Reflection subgroups at the five cusps

Sterk describes each of his five diagrams as the diagram of the @{term:def:reflection-in-a-vector/reflection} subgroup of $G_v$ (4.3.5--4.3.9, pp. 19--24), with $G_v = \rho(\Stab_\Gamma(v))$ for $\Gamma = \gent$ and $v$ his @{term:def:isotropic-subspace/isotropic} representative. In the notation of [@AEGS25] that @{term:def:group/group} is $\Gamma_{\En,2,v}$: with $\Gamma^K_\En = \Orth(T_\En)$ the @{term:def:group/group} that [@AEGS25, Def. 2.6, printed p. 587] writes $\Gamma_\En$, $\Gamma_\dP = \Orth(T_\dP)$ and $\gent = \Gamma^K_\En\cap\Gamma_\dP$ (Definition 2.6), the @{term:def:group-orbit/stabilizer} of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$ fits into
$$
0 \to U_v \to \Stab_{\gent}(v) \to \Gamma_{\En,2,v} \to 0,
$$
where $U_v$ acts trivially on $\bar T_\En = v^\perp(\text{in } T_\En)/\ZZ v$ (Definition 3.6).

::: {.lemma #lem:sterk-reflection-lift-criterion title="The reflection subgroup at a cusp, after [@AEGS25]"}
Let $v$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector of $T_\En$, put $K = v^\perp/\ZZ v$ and $G_v = \Gamma_{\En,2,v}$. Then

1. $W(G_v)$ is generated by the @{term:def:reflection-in-a-vector/reflections} $s_\alpha$ in the roots $\alpha\in T_\En$ with $(\alpha,v) = 0$ [@AEGS25, Def. 3.6, printed p. 593]. Each $s_\alpha$ is an isometry of $T_\En$ fixing $v$, hence acts on $K$.
2. The roots that occur are of the three types of [@AEGS25, Lem. 3.4, printed p. 592]: a $(-2)$-root of $T_\dP$ lying in $T_\En$; a $(-4)$-root of $T_\dP$ lying in $T_\En$; and the folded vector $\alpha + I(\alpha)$ of a $(-2)$-root $\alpha$ of $T_\dP$ with $\alpha\cdot I(\alpha) = 0$, of square $-4$ in $T_\En$, which is a root of $T_\En$ and not of $T_\dP$.
3. The lifts in $v^\perp$ of a root $r$ of $K$ are $r + kv$, $k\in\ZZ$, and every one of them induces $s_r$ on $K$. Whether a lift is certified to lie in $\gent$ by the discriminant test --- that $\rho$ of it preserve both summands of $A_{T_\En} = \frac12U(2)/U(2)\oplus\frac12E_8(2)/E_8(2)$, which is Sterk's Proposition 2.7 --- need not be independent of $k$: at cusps $2$, $3$, $4$ and $5$ the record finds printed roots whose verdict changes with the lift, and at each of those cusps an element $u = s_{\alpha+kv}s_\alpha^{-1}$ which fixes $v$, acts trivially on $K$ and moves classes of $A_{T_\En}$, so that the @{term:def:kernel-cokernel} of $\Stab_{\Orth(T_\En)}(v)\to\Orth(K)$ has nontrivial @{term:def:codomain-of-a-map/image} in $\Orth(A_{T_\En})$. This $u$ fails the discriminant test, so membership in the full @{term:def:kernel-cokernel} does not imply membership in $U_v$; the @{term:def:codomain-of-a-map/image} of $U_v$ remains to be determined. The discriminant verdict is therefore a property of a lift and not of the class.
:::

::: {.proof proves="lem:sterk-reflection-lift-criterion"}
For (1) and (2), [@AEGS25, Definition 3.6, printed p. 593] defines $W(\Gamma_{\En,2,v})$ as the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the roots of $T_\En$ @{term:def:orthogonal-complement/orthogonal} to $v$, and Lemma 3.4 classifies those roots. That $G_v$ is $\Gamma_{\En,2,v}$ is Sterk's identification of his $\Gamma$ with the level-two subgroup [@Ste91, Prop. 2.7, printed p. 6].

For (3), with $v = \eta_j$, the transcript `coble_sterk-root-lifts-run.txt` prints for each cusp and each of Sterk's printed roots the set of $k$ at which $r+kv$ is a root of $T_\En$, the set at which it is a root of $T_\dP$, and the set at which the discriminant test passes. The verdict on a printed root changes with the lift at the roots numbered $1$ to $9$ of cusp $2$, the roots $1$ to $7$ and $11$ of cusp $3$, the roots $1$ to $7$, $9$ and $11$ of cusp $4$ and the roots $7$ and $9$ of cusp $5$; at cusp $3$ the roots $6$, $7$ and $11$, and at cusp $4$ the roots $2$, $7$ and $11$, pass exactly at the lifts of [odd]{.other-sense} $k$ and fail at $k = 0$. Every condition involved is a parity condition in $k$ --- the @{term:def:reflection-in-a-vector/reflection} in a vector of square $q<0$ is an integral isometry of a @{term:def:lattice/lattice} exactly when $(-q/2)$ divides all its pairings with that @{term:def:lattice/lattice} --- and the $E_8(2)$ coordinates shift by $k$ times those of $v$, so the set of admissible $k$ is empty, one parity class or all of $\ZZ$, and the swept range $[-6,6]$ decides it for every $k$. For the last clause the transcript verifies $uv = v$ and $ub - b\in\ZZ v$ for the ten @{term:def:based-module} vectors of $K$, then prints $\rho(u)$ on the ten classes of $A_{T_\En}$: at cusp $3$ the @{term:def:codomain-of-a-map/images} are $\{334,333,4,8,347,32,64,128,256,847\}$ against $\{1,2,4,8,16,32,64,128,256,512\}$ for the identity, which is nontrivial and does not preserve the two summands.
:::

::: {.theorem #thm:sterk-reflection-subgroups title="The five published diagrams are the five Enriques folded diagrams"}
Let $\eta_1,\dots,\eta_5$ be the representatives Sterk uses in 4.3.5--4.3.9, put $K_j = \eta_j^\perp/\ZZ\eta_j$, and let $R_j$ be his printed root set beside Fig. 4, 6, 8, 10 or 12. Then

- the five cusps are the five $M$-orbits of @{term:def:descent-class/isotropic-classes} of $A_{T_\En}$, of sizes $1,\,2,\,120,\,270,\,135$ for $j = 1,\dots,5$; his representative and the representative written on this page lie in the same @{term:def:group-orbit/orbit} at every $j$; and the class @{term:def:group-orbit/stabilizers} have orders $696\,729\,600$, $348\,364\,800$, $5\,806\,080$, $2\,580\,480$, $5\,160\,960$;
- every vector of every $R_j$ lies in $\eta_j^\perp$ and has square in $\set{-2,-4}$, and its @{term:def:reflection-in-a-vector/reflection} is an integral isometry of $T_\En$ --- the @{term:def:lattice-divisibility/divisibility} in $T_\En$ of a $(-4)$-root is $2$ and that of a $(-2)$-root $1$ --- so it is a root of $T_\En$ and a member of the generating set of @lem:sterk-reflection-lift-criterion(1) at its own cusp;
- the @{term:def:coxeter-vinberg-diagram} of $W(G_v)$ at cusp $j$ is the folded diagram $G(\bar T_\dP)^{J_j}$ of [@AEGS25, Cor. 3.12, printed p. 595], folded from the two diagrams $G(\bar T_\dP)$ of their Fig. 5, printed p. 592: $J_2$ is the @{term:def:reflection-in-a-vector/reflection} $J\colon\alpha_k\mapsto\alpha_{20-k}$ on the diagram of $(18,0,0)_1$ in their Lemma 3.9, printed p. 594, with the folded diagram in their Fig. 7, printed p. 594, and $J_1, J_3, J_4, J_5$ are the four @{term:def:endomorphism-monoid/involutions} of the diagram of $(18,2,0)_1$ in their Lemma 3.10, printed p. 594, with the folded diagrams in their Fig. 8, printed p. 595; their Corollary 3.12, printed p. 595, states that these five folded diagrams are exactly the diagrams of the five @{term:def:group/groups} $W(\Gamma_{\En,2,e})$, and §3.8, printed p. 594, states that they are the diagrams Sterk computed;
- against his printed roots the identification holds in every invariant the record computes:

| $j$ | Sterk's figure | $\abs{R_j}$ | certified at $k = 0$ | certified only at $k\neq0$ | weights | finite $+$ ideal vertices | $f_0$ of the recorded CoxIter run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | 12 | 12 | --- | $\set{3{:}10,\infty{:}3}$ | $14+9$ | 23 |
| 2 | 6 | 10 | 10 | --- | $\set{3{:}8,4{:}1}$ | $8+2$ | 10 |
| 3 | 8 | 12 | 9 | $6,7,11$ | $\set{3{:}7,4{:}4,\infty{:}1}$ | $29+4$ | 33 |
| 4 | 10 | 11 | 8 | $2,7,11$ | $\set{3{:}8,4{:}2}$ | $21+5$ | 26 |
| 5 | 12 | 14 | 14 | --- | $\set{3{:}8,4{:}8,\infty{:}1}$ | $102+13$ | 115 |

and these are the vertex counts of the polytopes his @{term:not:coxeter-polytope-faces/walls} bound, the totals being the $f_0$ of the CoxIter runs recorded for the same figures in @sec-coxiter-results-for-cusp-lattices.
:::

::: {.proof proves="thm:sterk-reflection-subgroups"}
The @{term:def:group-orbit/orbits}, the representatives' classes and the @{term:def:group-orbit/stabilizer} orders are in `coble_sterk-reflection-subgroups-run.txt`, which prints them from the nine recorded elements generating $M$; the squares, the divisibilities in $T_\En$ and the two certification columns are in `coble_sterk-root-lifts-run.txt`, whose rows are Sterk's printed roots in the frame $\eta_j^\perp = \ZZ\eta_j\oplus K_j$. The weights, the finite and ideal vertex counts are in the first transcript: for a set of roots of $K_j$ the vertex rays of $\set{x : b(x,r)\le 0}$ are the extreme rays of the polar of the @{term:def:closed-cone/cone} the roots positively span, which the record obtains from the `Cone(...).dual()` call, and a ray is finite or ideal according as its square is negative or zero. The identification of the diagrams is the cited statement [@AEGS25, Cor. 3.12, printed p. 595].
:::

::: {#rmk:third-type-roots-divisibility .remark title="Third-type roots need no divisibility condition"}
Let $\alpha$ be a $(-2)$-root of $T_\dP$ with $\alpha\cdot I(\alpha) = 0$ and let $\alpha_I = \alpha + I(\alpha)$ be the folded vector of @lem:sterk-reflection-lift-criterion(2): a root of $T_\En$ of square $-4$ whose @{term:def:lattice-divisibility/divisibility} in $T_\dP$ is $1$, so that $s_{\alpha_I}$ is not itself an isometry of $T_\dP$. The product $s_\alpha s_{I(\alpha)}$ is one --- both factors are $(-2)$-reflections of $T_\dP$ --- and it @{term:def:commutative-diagram/commutes} with $I$, since $I s_\alpha I = s_{I(\alpha)}$ and the two factors commute because $\alpha\cdot I(\alpha) = 0$. It therefore @{term:def:group-orbit/preserves} $T_\En = T_\dP^{I=1}$; and for $x\in T_\En$ one has $x\cdot I(\alpha) = I(x)\cdot I(\alpha) = x\cdot\alpha$, so
$$
s_\alpha s_{I(\alpha)}(x) = x + (x\cdot\alpha)\,\alpha + (x\cdot\alpha)\,I(\alpha) = x + \tfrac12 (x\cdot\alpha_I)\,\alpha_I = s_{\alpha_I}(x).
$$
So $s_{\alpha_I}$ extends to an isometry of $T_\dP$, and lies in $\gent$ by [@AEGS25, Def. 2.6, printed p. 587] --- the extension being the product and not the @{term:def:reflection-in-a-vector/reflection} --- and the @{term:def:lattice-divisibility/divisibility} of $\alpha_I$ in $T_\dP$ is irrelevant to that. The record repeats the construction at a printed root of this type at each cusp: it builds $\alpha$ from $\alpha_I$ in the block form of ([@AEGS25], Definition 2.3), checks $\alpha^2 = -2$, $\alpha\cdot I(\alpha) = 0$ and $\alpha + I(\alpha) = \alpha_I$, and verifies that the product is an integral isometry of $T_\dP$ commuting with $I$ and acting on $T_\En$ as $s_{\alpha_I}$. By @lem:sterk-reflection-lift-criterion(3), the *discriminant* verdict on a lift is lift-dependent: that is a property of the test, not of membership in $\gent$.
:::

::: {#rmk:sterk-chambers-as-polyhedra .remark title="The chambers, as polyhedra"}
Sterk's @{term:not:coxeter-polytope-faces} sets, their Gram matrices and the vertex counts determine the polyhedra $P_j$. The decomposition of each $P_j$ into chambers of $W(K_j)$ is given by @thm:sterk-reflection-subgroup-index.

:::

::: {#rmk:sterk-index-consequences .remark title="Reflection-subgroup and full cusp-image indices"}
The @{term:def:index} $[W(K_j):W_j]$ counts the chambers of $W(K_j)$ contained in $P_j$. The full cusp-image indices $[\Orth K_j:G_v]$ and $[G_v:W_j]$, for $G_v=\Gamma_{\En,2,\eta_j}$, remain to be determined.

:::
