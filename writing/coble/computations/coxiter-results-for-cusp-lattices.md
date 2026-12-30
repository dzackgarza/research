---
unit: computation
status: computed
tags:
  - coxiter
  - coxeter-diagrams
  - cusps
  - hyperbolic-lattices
notes: |-
  Provenance: the archived Sterk 1--5 CoxIter reports and CoxIter diagram collection. None of this appears in the dissertation.
---

# CoxIter results for the Sterk cusps and the 0-cusp lattices {#sec-coxiter-results-for-cusp-lattices}


## The five Sterk cusps

::: {.example #ex:coxiter-sterk-cusp-invariants title="CoxIter invariants of the folded Sterk diagrams"}

For the folded @{term:def:coxeter-diagram} of each of the five Sterk cusps of $\fentwo$, CoxIter returns dimension $9$, non-cocompact with finite @{term:def:covolume}, Euler [characteristic]{.other-sense} $0$, and the following data.

| Cusp | Nodes | Gram field | Vertices at $\infty$ | @{term:def:signature/initial-signature} line | $f$-vector |
| --- | --- | --- | --- | --- | --- |
| Sterk 1 | 12 | $\QQ$ | 9 | $9,1,2$ | $(23,114,288,462,504,378,192,63,12,1)$ |
| Sterk 2 | 10 | $\QQ[\sqrt2]$ | 2 | $9,1,0$ | $(10,45,120,210,252,210,120,45,10,1)$ |
| Sterk 3 | 12 | $\QQ[\sqrt2]$ | 4 | $9,1,2$ | $(33,164,398,602,616,434,208,65,12,1)$ |
| Sterk 4 | 11 | $\QQ[\sqrt2]$ | 5 | $9,1,1$ | $(26,125,300,450,460,330,165,55,11,1)$ |
| Sterk 5 | 14 | $\QQ[\sqrt2]$ | 13 | $9,1,4$ | $(115,600,1352,1768,1508,875,346,90,14,1)$ |
:::

::: {.example #ex:coxiter-sterk-one-growth-rate title="Growth rate of Sterk 1"}

The growth rate of the @{term:def:coxeter-group} of the folded Sterk 1 diagram is
$$
2.6246613781819533651112379994955986218 ,
$$
a Perron number that is neither a Pisot number nor a Salem number.
At @{term:def:coxeter-subdiagram/rank} $9$ the Sterk 1 diagram has $4$ @{term:def:coxeter-system-type/spherical} @{term:def:coxeter-subdiagram/subdiagrams} of type $A_1 \oplus E_8$, each with @{term:def:weyl-group} of order $1393459200$.
:::

::: {.proposition #prop:aegs-coxeter-ray-counts title="Rays of the Coxeter fans and of the semifans"}

For $k = 1,\dots,5$ let $G^k$ be the folded @{term:def:coxeter-vinberg-diagram} of the $0$-cusp $k$ of $\fentwo$, and let $\Gamma_k = \operatorname{Aut}(G^k)\ltimes W(G^k)$ be the @{term:def:group/group} induced on $e^{\perp}/e$.
The Type II rays of the Coxeter fan correspond to the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $G^k$, and the Type III @{term:def:closed-cone/cones} to its @{term:def:elliptic-subdiagram/elliptic-subdiagrams} (see [@AEGS25, §5.1]).
The numbers of Type II and Type III rays modulo $\Gamma_k$ are $4+4$, $2+8$, $3+15$, $4+12$, $5+17$ for $k = 1,\dots,5$ [@AEGS25, Lem. 5.2].
After removal of every @{term:def:coxeter-subdiagram} with a connected component of @{term:def:generalized-coxeter-semifan/irrelevant-roots}, the numbers of Type II and Type III divisors at the cusps of the @{term:def:semitoroidal-compactification} are $2+0$, $2+7$, $2+7$, $4+7$, $3+0$ [@AEGS25, Lem. 5.8].
:::

::: {.proof proves="prop:aegs-coxeter-ray-counts"}
Work in a fundamental chamber for $W(G^k)$ and then take diagram automorphism @{term:def:group-orbit/orbits}.
A ray on the @{term:def:isotropic-subspace/isotropic} boundary is cut out by a @{term:def:parabolic-subdiagram/maximal} @{term:def:elliptic-subdiagram/parabolic} diagram.
For a positive ray the incident @{term:not:coxeter-polytope-faces/walls} span a @{term:def:definiteness/negative-definite} @{term:def:root-system-base/root-system} of corank one in the ambient @{term:def:lattice/lattice}.
These are the two parts of the enumeration of [@AEGS25, Lemma 5.2].
On replacing the fan by the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan}, crossing irrelevant @{term:not:coxeter-polytope-faces/walls} removes the rays whose diagram contains a whole connected component of irrelevant vertices.
Applying [@AEGS25, Lemma 5.8] to these same @{term:def:group-orbit/orbit} lists removes respectively
$$
(2,4),\quad(0,1),\quad(1,8),\quad(0,5),\quad(2,17)
$$
from the Type II and Type III counts.
Subtraction gives the stated pairs.
:::

::: {.example #ex:sterk-one-ideal-vertex-orbits title="Ideal vertices of Sterk 1 modulo diagram symmetries"}

An ideal vertex of the @{term:def:coxeter-polytope} of $G^1$ is a @{term:def:parabolic-subdiagram} (@cor:ideal-vertices-are-parabolic).
The polytope has nine ideal vertices (@ex:coxiter-sterk-cusp-invariants), and by @prop:aegs-coxeter-ray-counts they form four @{term:def:group-orbit/orbits} under $\operatorname{Aut}(G^1)$.
:::

## The 0-cusp lattices

::: {.example #ex:coxiter-zero-cusp-lattices title="CoxIter invariants of the $0$-cusp lattices"}

| @{term:def:lattice/initial-lattice} $(r,a,\delta)$ | Diagram | Field | Dim | Vertices at $\infty$ | $f$-vector | $\chi$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(9,9,1)_1$ | nine nodes, arms of [lengths]{.other-sense} $1,2,5$ at a branch node, label 4 on the last @{term:def:coxeter-diagram-edge/edge} of the long arm | $\QQ[\sqrt2]$ | 8 | 1 | $(9,36,84,126,126,84,36,9,1)$ | $17/1393459200$ |
| $(10,8,0)_1$ | ten nodes, arms of [lengths]{.other-sense} $1,2,6$ at a branch node, label 4 on the last @{term:def:coxeter-diagram-edge/edge} of the long arm | $\QQ[\sqrt2]$ | 9 | 2 | $(10,45,120,210,252,210,120,45,10,1)$ | $0$ |
| $(10,10,0)_1$ | $T_{2,3,7}$: ten nodes, arms of [lengths]{.other-sense} $1,2,6$ at a branch node, all @{term:def:coxeter-diagram-edge/edges} label 3 | $\QQ$ | 9 | 1 | $(10,45,120,210,252,210,120,45,10,1)$ | $0$ |
:::

::: {.proposition #prop:zero-cusp-lattice-types title="The $0$-cusp lattices by type"}

The @{term:def:even-lattice/even} $2$-elementary @{term:not:reflection-groups-sign-convention/hyperbolic-lattices} of types $(9,9,1)$, $(10,10,0)$ and $(10,8,0)$ are $\I_{1,8}(2)$, $U(2)\oplus E_8(2)$ and $U\oplus E_8(2)$.
The first is the Coble $0$-cusp @{term:def:lattice/lattice} and the other two are the two Enriques $0$-cusp @{term:def:lattice/lattices} (@thm:zero-cusp-chambers).
:::

::: {.proof proves="prop:zero-cusp-lattice-types"}

By @thm:two-elementary-classification an @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} is determined by its @{term:def:signature}, $a$ and $\delta$, so it suffices to compute these invariants.
The types of $U(2)\oplus E_8(2)$ and $U\oplus E_8(2)$ are computed in @prop:sterk-cusp-quotients.
The @{term:def:lattice/lattice} $\I_{1,8}$ is @{term:def:odd-lattice/odd} unimodular of @{term:def:rank-of-free-module/rank} $9$, so $\I_{1,8}(2)$ is [even]{.other-sense} with @{term:def:metric-dual/discriminant-group} (@def:discriminant) $\tfrac12\I_{1,8}(2)/\I_{1,8}(2)\cong(\ZZ/2)^9$, and $a = 9$.
Its quadratic form takes the value $\tfrac12 y^2$ on the class of $\tfrac12 y$, which is not in $\ZZ$ when $y^2$ is [odd]{.other-sense}, so $\delta = 1$.
The identification with the $0$-cusp @{term:def:lattice/lattices} is @thm:zero-cusp-chambers.
:::

## Elliptic subdiagram enumerations

::: {.example #ex:sterk-elliptic-subdiagram-counts title="Connected elliptic subdiagrams of the folded Sterk diagrams"}

The numbers of connected @{term:def:elliptic-subdiagram/elliptic-subdiagrams} of the folded Sterk diagrams, counted without any quotient by diagram symmetries, are:

| Cusp | @{term:def:elliptic-subdiagram/initial-elliptic-subdiagrams} | Node/@{term:def:coxeter-subdiagram/rank} range |
| --- | --- | --- |
| Sterk 1 | 121 | 0-8 |
| Sterk 2 | 65 | 0-9 |
| Sterk 3 | 67 | 0-8 |
| Sterk 4 | 78 | 0-8 |
| Sterk 5 | 119 | 0-8 |

The types that occur are the mixed-norm systems $A_n(2)$, $B_n(2)$, $D_n(2)$, $E_n(2)$ and $G_2$.
At @{term:def:coxeter-subdiagram/rank} $8$ the Sterk 1 diagram has $4$ @{term:def:coxeter-subdiagram/subdiagrams} of type $A_8(2)$, $4$ of type $E_8(2)$ and $8$ of type $D_8(2)$.
:::
