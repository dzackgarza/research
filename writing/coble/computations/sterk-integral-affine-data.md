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

For each cusp, $\ell$ is the ordered vector of integral-affine @{term:def:facet-maximal-face/edge} [lengths]{.other-sense} of the boundary polygon $P$, obtained by solving $\Sum_i \ell_i v_i = 0$ over the ordered @{term:def:saturation/primitive} boundary directions $v_i \in \ZZ^2$.

| Cusp | $\ell$ | $\Aut(P)$ | Generator |
| --- | --- | --- | --- |
| Sterk 1 | $(1,2,1,2,1,0,1,2,1,2,1,2,1,0,1,2,6,6,6,6)$ | $C_2$ | $\begin{psmallmatrix}-1&0\\0&-1\end{psmallmatrix}$ |
| Sterk 2 | $(4,1,2,1,2,1,2,1,2,0,2,1,2,1,2,1,2,1,4)$ | $C_2$ | $\begin{psmallmatrix}-1&0\\0&1\end{psmallmatrix}$ |
| Sterk 3 | $(2,2,2,2,2,2,2,4,2,4,2,2,2,2,2,2,24,6,30,6)$ | $C_2$ | $\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ |

## Boundary direction vectors

- For $(18,2,0)$: 16 @{term:def:saturation/primitive} directions running from $(1,-1)$ around to $(1,-2)$, plus 4 surgery directions.

- For $(18,0,0)$: 17 directions, including $(-1,4), (-2,5), (-2,3), (-2,1), (-2,-1), (-2,-3), (-2,-5), (-1,-4)$.

The Coble $0$-cusp maps to the $0$-cusp $(18,0,0)_1$ of $\fttz$ (@lem:cusp_map_dP).

::: {#qst:rank-of-projected-root-vectors .question title="Root coefficient spaces, fixed lattices, and polygon parameters"}


Research: [research#785](https://github.com/dzackgarza/research/issues/785).

Let $R=(r_i)_{i\in I}$ be the specified ordered ambient root family and let
$c:\QQ^I\to V$ send the $i$th @{term:def:based-module} vector to $r_i$, where $V$ is the actual rational cusp @{term:def:lattice/lattice}. For an @{term:def:endomorphism-monoid/involution} $\sigma$ of $V$ and an action $P$ on the coefficient space, first prove $cP=\sigma c$. An @{term:def:endomorphism-monoid/involution} which is composed with a root @{term:def:reflection-in-a-vector/reflection} need not act as a permutation of the displayed simple roots.

When $c$ is surjective and $cP=\sigma c$, taking invariants over $\QQ$ gives
$$
0\longrightarrow(\ker c)^P\longrightarrow(\QQ^I)^P
\xrightarrow{c}V^\sigma\longrightarrow0.
$$
Indeed, average any preimage of a fixed vector by $(1+P)/2$. Therefore
$\dim V^\sigma=\dim(\QQ^I)^P-\dim(\ker c)^P$.
The five actual fixed cusp @{term:def:lattice/lattices} in [@AEGS25, §3.7, Lemmas 3.9--3.11 and Corollary 3.12, printed pp. 594--595] have @{term:def:rank-of-free-module/rank} $10$. An @{term:def:codomain-of-a-map/image} in one of those rational spaces cannot have @{term:def:rank-of-free-module/rank} $11$. The archived figures $12,12,12,14$ and the reported @{term:def:rank-of-free-module/rank} $11$ must therefore be reconciled with the [exact]{.other-sense} coefficient spaces, relation subspaces, @{term:def:endomorphism-monoid/involutions} and maps used.

Determine these maps and their integral @{term:def:saturation} for all five cases, and prove the correspondence between the admissible polygon/surgery @{term:def:closed-cone/cone} and the invariant monodromy @{term:def:closed-cone/cone}, including its dimensions, @{term:def:lattice/lattice}, boundary faces and nonnegativity conditions.
:::

## Constructing the polygon

::: {#cons:polygon-from-boundary-directions .construction title="From directions to a polygon with symmetry" defines="$\ell_i$; p-i|$p_i$; aut-p|$\operatorname{Aut}(P)$"}

1. Fix the ordered @{term:def:saturation/primitive} boundary directions $v_i \in \ZZ^2$.

2. For the @{term:def:facet-maximal-face/edge} [lengths]{.other-sense} @{term:cons:polygon-from-boundary-directions} solve $\Sum \ell_i v_i = 0$ by `A.right_kernel()`, then rescale for evenness and @{term:def:lattice-divisibility/divisibility}.

3. Walk the polygon by $p_{i+1} = p_i + \ell_i v_i$.

4. Place surgery triangles: `edge_len = gcd(v)`, [base]{.other-sense} offset $|\lfloor \text{edge\_len}/2\rfloor - \lfloor \text{surg\_size}/2\rfloor|$.

5. Recentre at the centroid and call `restricted_automorphism_group(output="matrix")` to obtain $\Aut(P)$.
:::
