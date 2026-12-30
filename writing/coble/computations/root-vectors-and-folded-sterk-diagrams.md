---
unit: computation
status: computed
tags:
  - roots
  - folding
  - coxeter-diagrams
  - sterk
notes: |-
  Provenance: the archived "Lattices and Coxeter Diagrams DZG" notebook, rank-check reports, and root-correspondence tables A.3.2a/b in the archived thesis tables and figures. These sources agree.
  Provenance: an author annotation in the archived Enriques appendix, attached to a hand-drawn reproduction of Scattone's Figure 6.3.1.
---

# Explicit root vectors and the folded Sterk diagrams {#sec-root-vectors-and-folded-sterk-diagrams}

## Coordinates

::: {#not:coordinates-on-l-20-2-0 .notation title="Coordinates on $L_{20,2,0}$" defines="$L_{20,2,0}$; e-f|$e,f$; e-prime-f-prime|$e',f'$; alpha-i|$\alpha_i$; tilde-alpha-i|$\tilde\alpha_i$; w-i|$w_i$; tilde-w-i|$\tilde w_i$"}

Work in $L_{20,2,0} = U \oplus U(2) \oplus E_8 \oplus E_8$, with @{term:not:coordinates-on-l-20-2-0/e-f} the $U$ @{term:def:based-module}, $e',f'$ the $U(2)$ @{term:def:based-module}, $\alpha_i$ and $\tilde\alpha_i$ the simple roots of the two $E_8$ summands, and $w_i, \tilde w_i$ the @{term:def:root-system-base/bases} of the @{term:def:metric-dual/dual-lattices} $E_8^\# = E_8$ [dual]{.other-sense} to them.
:::

## The $(18,2,0)_1$ diagram: 22 roots

$\Phi_{(18,2,0)}$, in $U(2)\oplus E_8^{\oplus2}$.
@{term:not:lattice-basic-invariants/initial-norms} are $-2$ for $v_1 \ldots v_{20}$ and $-4$ for $v_{21}, v_{22}$.

| Node | Root | Node | Root |
| --- | --- | --- | --- |
| $v_1$ | $\tilde\alpha_8$ | $v_{12}$ | $\tilde\alpha_3$ |
| $v_2$ | $e'+f'+w_1+\tilde w_8$ | $v_{13}$ | $\tilde\alpha_4$ |
| $v_3$ | $\alpha_1$ | $v_{14}$ | $\tilde\alpha_5$ |
| $v_4$ | $\alpha_3$ | $v_{15}$ | $\tilde\alpha_6$ |
| $v_5$ | $\alpha_4$ | $v_{16}$ | $\tilde\alpha_7$ |
| $v_6$ | $\alpha_5$ | $v_{17}$ | $e'+\tilde w_8$ |
| $v_7$ | $\alpha_6$ | $v_{18}$ | $\alpha_2$ |
| $v_8$ | $\alpha_7$ | $v_{19}$ | $e'+w_8$ |
| $v_9$ | $\alpha_8$ | $v_{20}$ | $\tilde\alpha_2$ |
| $v_{10}$ | $e'+f'+w_8+\tilde w_1$ | $v_{21}$ | $f'-e'$ |
| $v_{11}$ | $\tilde\alpha_1$ | $v_{22}$ | $5e'+3f'+2w_2+2\tilde w_2$ |

## The $(18,0,0)_1$ diagram: 19 roots

$\Phi_{(18,0,0)}$, in $U \oplus E_8^{\oplus2}$.
All 19 roots have @{term:not:lattice-basic-invariants} $-2$.

| Node | Root | Node | Root |
| --- | --- | --- | --- |
| $w_1$ | $\alpha_1$ | $w_{11}$ | $\tilde\alpha_8$ |
| $w_2$ | $\alpha_3$ | $w_{12}$ | $\tilde\alpha_7$ |
| $w_3$ | $\alpha_4$ | $w_{13}$ | $\tilde\alpha_6$ |
| $w_4$ | $\alpha_5$ | $w_{14}$ | $\tilde\alpha_5$ |
| $w_5$ | $\alpha_6$ | $w_{15}$ | $\tilde\alpha_4$ |
| $w_6$ | $\alpha_7$ | $w_{16}$ | $\tilde\alpha_3$ |
| $w_7$ | $\alpha_8$ | $w_{17}$ | $\tilde\alpha_1$ |
| $w_8$ | $w_8+e$ | $w_{18}$ | $\alpha_2$ |
| $w_9$ | $f-e$ | $w_{19}$ | $\tilde\alpha_2$ |
| $w_{10}$ | $\tilde w_8+e$ |  |  |

Under $\tilde\eta$ the Coble $0$-cusp maps to the $0$-cusp $(18,0,0)_1 = U\oplus E_8^{\oplus2}$ (@lem:cusp_map_dP).

## The folded diagrams

@{term:def:folding-bc/initial-folding} is performed by summing a root with its @{term:def:codomain-of-a-map/image} under the relevant @{term:def:endomorphism-monoid/involution}, $s = v + \sigma(v)$.

::: {#cons:sterk-1-root-vectors .construction title="Sterk 1: 12 nodes, all of norm -4" defines="$s^1_k$"}

The @{term:def:endomorphism-monoid/involution} is $v_k\leftrightarrow v_{k+8}$ for $1\le k\le 8$, $v_{17}\leftrightarrow v_{19}$, $v_{18}\leftrightarrow v_{20}$, with $v_{21}$ and $v_{22}$ fixed; it @{term:def:group-orbit/preserves} the products of @prop:eighteen-two-zero-vinberg-diagram.
The @{term:def:folded-root/folded-roots} @{term:cons:sterk-1-root-vectors} are $s^1_k = v_k + v_{k+8}$ for $1\le k\le 8$, $s^1_9 = v_{17}+v_{19}$, $s^1_{10} = v_{18}+v_{20}$, $s^1_{11} = v_{21}$ and $s^1_{12} = v_{22}$.
Their Gram matrix has @{term:def:rank-of-free-module/rank} $10$.
:::

::: {#cons:sterk-2-root-vectors .construction title="Sterk 2: 10 nodes, norms $(-4^{\times 8}, -2, -4)$" defines="$s^2_k$"}

For cusp $2$ the roots @{term:cons:sterk-2-root-vectors} are given by $s^2_k = w_k + w_{18-k}$, together with $s^2_9 = w_9$ and $s^2_{10} = w_{18}+w_{19}$.
:::

::: {#cons:sterk-3-root-vectors .construction title="Sterk 3: 12 nodes, norms $(-2,-4,-4,-4,-4,-4,-4,-4,-2,-4,-4,-4)$" defines="$w_\alpha$; i|$I$; s-3-11|$s^3_{11}$; s-3-12|$s^3_{12}$"}

Define @{term:cons:sterk-3-root-vectors} and @{term:cons:sterk-3-root-vectors/i} by
$$
w_\alpha(x) = x + \tfrac12\inner{v_{22}}{x}\, v_{22},
\qquad
I(x) = x + w_\alpha(x),
$$
so that $s^3_{11} = I(v_{20})$ and $s^3_{12} = I(v_{18})$.
:::

::: {#cons:sterk-4-root-vectors .construction title="Sterk 4: 11 nodes, norms $(-2,-4,-4,-4,-4,-4,-4,-4,-2,-4,-4)$" defines="$s^4_{12}$"}

The vector @{term:cons:sterk-4-root-vectors} given by $v_{22}+v_{21}$ is invariant under the @{term:def:endomorphism-monoid/involution}.
It has square $v_{21}^2 + v_{22}^2 + 2(v_{21},v_{22}) = -4-4+8 = 0$ (@prop:eighteen-two-zero-vinberg-diagram), so it is not a root and is dropped.
:::

::: {#cons:sterk-5-root-vectors .construction title="Sterk 5: 14 nodes, norms $(-4^{\times 8}, -2,-2,-2,-2, -4,-4)$" defines="$s^5_k$"}

The roots @{term:cons:sterk-5-root-vectors} are given by $s^5_k = v_{2k-2} + 2 v_{2k-1} + v_{2k}$.
:::

::: {.example #ex:folded-sterk-norm-multisets title="Squares of the folded nodes"}

For $j = 1,\dots,5$, the multiset of squares of the nodes of the folded Sterk $j$ diagram above is the multiset of squares of the roots of the diagram of $W_{\eta_j}$ in @prop:sterk-reflection-subgroup-diagrams:

| Diagram | Nodes | Squares |
| --- | --- | --- |
| Sterk 1 | 12 | $12\times(-4)$ |
| Sterk 2 | 10 | $9\times(-4)$, $1\times(-2)$ |
| Sterk 3 | 12 | $10\times(-4)$, $2\times(-2)$ |
| Sterk 4 | 11 | $9\times(-4)$, $2\times(-2)$ |
| Sterk 5 | 14 | $10\times(-4)$, $4\times(-2)$ |
:::

## Eigenspace ranks of the Sterk involution

On the 22-dimensional root space, the $+1$-eigenspace @{term:def:rank-of-free-module/ranks} are 12, 12, 12, 14 for Sterk 1, 3, 4, 5 respectively.

## Ranks of the root Gram matrices

::: {.example #ex:gram-ranks-of-root-systems title="Ranks of Gram matrices"}

| Root set | Squares | @{term:def:rank-of-free-module/initial-rank} of the Gram matrix |
| --- | --- | --- |
| $v_1,\dots,v_{22}$ of $\Phi_{(18,2,0)}$ | $(-2^{\times20}, -4, -4)$ | 18 |
| roots of Sterk's diagram of $W_{\eta_j}$, $j = 1,2,3,4$ [@Ste91, §§4.3.5--4.3.8] | as in @ex:folded-sterk-norm-multisets | 10 |

The Gram matrix of $v_1,\dots,v_{22}$ is the one given by the products in the proof of @prop:eighteen-two-zero-vinberg-diagram.
The vectors $v_1,\dots,v_{22}$ span a sublattice of @{term:def:rank-of-free-module/rank} $18$ of $U(2)\oplus E_8^{\oplus2}$.
:::

## Comparison with the published $(18,2,0)$ diagram

::: {.proposition #prop:eighteen-two-zero-vinberg-diagram title="The 22 roots give the Vinberg diagram of $(18,2,0)$"}

The displayed vectors $v_1,\ldots,v_{22}$, with their displayed signs, integrally generate $L=U(2)\oplus E_8^{\oplus2}$. Under $\alpha_i\leftrightarrow v_{i+1}$ they are the simple roots of the full integral-root @{term:def:reflection-in-a-vector/reflection} chamber in [@AEGS25, §3.4 and Figure 5, pp. 591–592]. All their distinct pairings are nonnegative.
:::

::: {.proof proves="prop:eighteen-two-zero-vinberg-diagram"}

The dual-weight convention in @not:coordinates-on-l-20-2-0 is $(\alpha_i,w_j)=\delta_{ij}$. Pairing the displayed vectors gives precisely the following nonzero off-diagonal entries; all others vanish.

| Value | Pairs |
| --- | --- |
| $1$ | the $16$-cycle $\{1,2\},\{2,3\},\ldots,\{15,16\},\{16,1\}$, and $\{1,17\},\{5,18\},\{9,19\},\{13,20\}$ |
| $2$ | $\{17,21\},\{19,21\},\{18,22\},\{20,22\}$ |
| $4$ | $\{21,22\}$ |

For example $(v_1,v_2)=1$ and $(v_{18},v_{22})=2$. The diagonal entries are $-2$ for $v_1,\ldots,v_{20}$ and $-4$ for $v_{21},v_{22}$.

The sixteen simple roots visible in the list generate both $E_8$ factors. Modulo these, $v_{17}$ gives $e'$, and $v_{21}=f'-e'$ then gives $f'$. Hence the vectors generate $L$ integrally.

The Gram matrix agrees under $\alpha_i\leftrightarrow v_{i+1}$ with [@AEGS25, §3.4, Figure 5 and relation (3.4), pp. 591–592]. The [source]{.other-sense} roots also generate that @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}. For either @{term:def:group/generating-family}, a coefficient vector is an integral relation precisely when its linear combination pairs to zero with every generator. Both relation @{term:def:kernel-cokernel/kernels} therefore equal the @{term:def:kernel-cokernel} of their common Gram matrix. Their identified free-module quotients give an integral isometry carrying the published @{term:not:coxeter-polytope-faces} roots to the displayed vectors. Transporting the published chamber and its positive-cone component proves completeness.
:::

| @{term:def:period-map/initial-period} problem | @{term:def:definiteness/initial-hyperbolic} cusp @{term:def:lattice/lattice} | @{term:def:rank-of-free-module/initial-rank} and @{term:def:metric-dual/discriminant-group} |
| --- | --- | --- |
| The divisibility-one cusp of $F_{(2,2,0)}$ | $U(2)\oplus E_8^2$ | $18$, $(\mathbb Z/2)^2$ |
| Degree-two polarized @{term:def:k3-surface/k3-surfaces}, AET | $U\oplus E_8^2\oplus\langle-2\rangle$ | $19$, $\mathbb Z/2$ |
| Quartic @{term:def:k3-surface/k3-surfaces}, Scattone | $U\oplus E_8^2\oplus\langle-4\rangle$ | $19$, $\mathbb Z/4$ |

The first chamber has the $22$ @{term:not:coxeter-polytope-faces/walls} above. The degree-two AET chamber has $24$ @{term:not:coxeter-polytope-faces/walls} (see [@AET23, arXiv:1903.09742v3, §4A, Figure 1, p. 22]). Scattone Figure 6.3.1 instead concerns the quartic @{term:def:lattice/lattice} and its square-$-2$ @{term:def:reflection/reflection-group}. Thus the latter two diagrams are not alternative Gram diagrams for $(18,2,0)$: @{term:def:coxeter-subdiagram/rank} and discriminant already distinguish the @{term:def:lattice/lattices}. Scattone then asserts a finite-volume six-root completion for all integral @{term:def:reflection-in-a-vector/reflections}, whereas [@AEGS25, Remark 3.15, p. 598] calls that quartic @{term:def:lattice/lattice} nonreflective. The actual @{term:def:group/group} meant by the latter remark and the six-root completion must be reconciled at @qst:scattone-quartic-reflection-comparison. The @{term:conv:stable-subgroup/stable} and full @{term:def:reflection-in-a-vector/reflection} subgroups are different by @lem:quartic-stable-reflections; their effective [projective]{.other-sense} cusp actions must also be specified.

The [source]{.other-sense} graphs themselves also differ. The AET figure has an outer $18$-cycle, six internal vertices and a @{term:def:coxeter-vinberg-diagram/dotted} triangle on vertices $21,22,23$ whose root pairings are $6$ (§4A). Scattone Figure 6.3.1 has an outer $16$-cycle, eight internal vertices and no @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edges}. Their equal total of $24$ vertices does not identify the decorated diagrams.

::: {.proposition #prop:aegs-toroidal-cusps title="Toroidal cusps of the stable-pair compactification"}

The normalization of $\ofentwo$ is semitoroidal for the @{term:def:semitoroidal-compactification/semifans} $\mathfrak F^k$, $k = 1,\dots,5$, of [@AEGS25, §5.2].
It is toroidal over the $0$-cusps $2$ and $4$, over the $1$-cusps adjacent to them and over the $1$-cusp $35$, and strictly semitoroidal over the remaining cusps [@AEGS25, Thm. 5.9].
:::

::: {.proof proves="prop:aegs-toroidal-cusps"}
By [@AEGS25, Theorem 5.9] the normalized compactification uses the five restricted @{term:def:semitoroidal-compactification/semifans}.
The irrelevant @{term:def:reflection-in-a-vector/reflection} subgroup produces a fan exactly for $k=2,4$ by [@AEGS25, Lemma 5.6].
At a one-dimensional cusp the criterion is that no connected component of the @{term:def:parabolic-subdiagram/maximal} @{term:def:elliptic-subdiagram/parabolic} diagram consist entirely of irrelevant vertices.
The check in [@AEGS25, Lemma 5.7 and Figure 10] gives the incident cusps of $2$ and $4$ together with $35$.
All remaining cusps fail the corresponding fan criterion.
:::
