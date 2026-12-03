---
unit: computation
status: partial
tags:
  - integral-affine
  - sterk
  - dlt-models
notes: |-
  Provenance: the archived Sterk IAS Plotting notebook. This is the only place in the corpus with concrete integral-affine output.
---

# Integral-affine edge-length data for the Sterk cusps {#sec-sterk-integral-affine-data}

## Edge-length vectors and polygon symmetry

For each cusp, $\ell$ is the ordered vector of integral-affine edge lengths of the boundary polygon $P$, obtained by solving $\Sum_i \ell_i v_i = 0$ over the ordered primitive boundary directions $v_i \in \ZZ^2$.

| Cusp | $\ell$ | $\Aut(P)$ | Generator |
| --- | --- | --- | --- |
| Sterk 1 | $(1,2,1,2,1,0,1,2,1,2,1,2,1,0,1,2,6,6,6,6)$ | $C_2$ | $\begin{psmallmatrix}-1&0\\0&-1\end{psmallmatrix}$ |
| Sterk 2 | $(4,1,2,1,2,1,2,1,2,0,2,1,2,1,2,1,2,1,4)$ | $C_2$ | $\begin{psmallmatrix}-1&0\\0&1\end{psmallmatrix}$ |
| Sterk 3 | $(2,2,2,2,2,2,2,4,2,4,2,2,2,2,2,2,24,6,30,6)$ | $C_2$ | $\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ |

Sterk 4 and Sterk 5 were never plotted.

## Boundary direction vectors

- For $(18,2,0)$: 16 primitive directions running from $(1,-1)$ around to $(1,-2)$, plus 4 surgery directions.

- For $(18,0,0)$: 17 directions, including $(-1,4), (-2,5), (-2,3), (-2,1), (-2,-1), (-2,-3), (-2,-5), (-1,-4)$.

The Coble $0$-cusp maps to the $0$-cusp $(18,0,0)_1$ of $\fttz$ (@lem:cusp_map_dP).

::: {#qst:rank-of-projected-root-vectors .question title="Root coefficient spaces, fixed lattices, and polygon parameters"}


Research: [research#785](https://github.com/dzackgarza/research/issues/785).

Let $R=(r_i)_{i\in I}$ be the specified ordered ambient root family and let
$c:\QQ^I\to V$ send the $i$th basis vector to $r_i$, where $V$ is the actual rational cusp lattice. For an involution $\sigma$ of $V$ and an action $P$ on the coefficient space, first prove $cP=\sigma c$. An involution which is composed with a root reflection need not act as a permutation of the displayed simple roots.

When $c$ is surjective and $cP=\sigma c$, taking invariants over $\QQ$ gives
$$
0\longrightarrow(\ker c)^P\longrightarrow(\QQ^I)^P
\xrightarrow{c}V^\sigma\longrightarrow0.
$$
Indeed, average any preimage of a fixed vector by $(1+P)/2$. Therefore
$\dim V^\sigma=\dim(\QQ^I)^P-\dim(\ker c)^P$.
The invariant coefficient-space dimension, the number of folded vectors, the rank of their image, and the index of their integral span in its saturation are different quantities.

The five actual fixed cusp lattices in [@AEGS25, §3.7, Lemmas 3.9--3.11 and Corollary 3.12] have rank $10$. An image in one of those rational spaces cannot have rank $11$. The archived figures $12,12,12,14$ and the reported rank $11$ must therefore be reconciled with the exact coefficient spaces, relation subspaces, involutions and maps used; they are not evidence for an eleven-dimensional subspace of a ten-dimensional target. The archived polygon table above records only cusps $1$--$3$, so it also does not establish a plotted realization for cusps $4$ and $5$.

Determine these maps and their integral saturation for all five cases, and prove the correspondence between the admissible polygon/surgery cone and the invariant monodromy cone, including its dimensions, lattice, boundary faces and nonnegativity conditions. This is the exact rank and polygon-realization obligation of research#785, with the root-transfer theorem of research#784 and the public operations sage-extensions#255/#256.
:::

## The plotting procedure

::: {#cons:polygon-from-boundary-directions .construction title="From directions to a polygon with symmetry" defines="$\ell_i$; $p_i$; $\operatorname{Aut}(P)$"}

1. Fix the ordered primitive (@def:primitive-embedding) boundary directions $v_i \in \ZZ^2$.

2. Solve $\Sum \ell_i v_i = 0$ by `A.right_kernel()`, then rescale for evenness and divisibility (@def:lattice-divisibility).

3. Walk the polygon by $p_{i+1} = p_i + \ell_i v_i$.

4. Place surgery triangles: `edge_len = gcd(v)`, base offset $|\lfloor \text{edge\_len}/2\rfloor - \lfloor \text{surg\_size}/2\rfloor|$.

5. Recentre at the centroid and call `restricted_automorphism_group(output="matrix")` to obtain $\Aut(P)$.
:::

Related: [Toolchain and recipe for a hyperbolic 2-elementary lattice](#sec-computational-toolchain-and-recipe), [CoxIter results for the Sterk cusps and the 0-cusp lattices](#sec-coxiter-results-for-cusp-lattices).
