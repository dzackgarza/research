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

::: {#qst:rank-of-projected-root-vectors .question title="The rank of the projected root vectors"}

The integral-affine plots for Sterk 4 and Sterk 5 project the root vectors to a space of rank $10$; the projected vectors span a space of rank $11$.
The $+1$-eigenspaces of [Explicit root vectors and the folded Sterk diagrams](#sec-root-vectors-and-folded-sterk-diagrams) have ranks $12, 12, 12, 14$; whether their image has rank $10$ is open.
:::

## The plotting procedure

::: {#cons:polygon-from-boundary-directions .construction title="From directions to a polygon with symmetry" defines="$\ell_i$; $p_i$; $\operatorname{Aut}(P)$"}

1. Fix the ordered @{term:def:primitive-embedding/primitive} boundary directions $v_i \in \ZZ^2$.

2. Solve for @{term:cons:polygon-from-boundary-directions} using $\Sum \ell_i v_i = 0$ by `A.right_kernel()`, then rescale for evenness and @{term:def:lattice-divisibility/divisibility}.

3. Walk the polygon by $p_{i+1} = p_i + \ell_i v_i$.

4. Place surgery triangles: `edge_len = gcd(v)`, base offset $|\lfloor \text{edge\_len}/2\rfloor - \lfloor \text{surg\_size}/2\rfloor|$.

5. Recentre at the centroid and call `restricted_automorphism_group(output="matrix")` to obtain $\Aut(P)$.
:::

Related: [Toolchain and recipe for a hyperbolic 2-elementary lattice](#sec-computational-toolchain-and-recipe), [CoxIter results for the Sterk cusps and the 0-cusp lattices](#sec-coxiter-results-for-cusp-lattices).
