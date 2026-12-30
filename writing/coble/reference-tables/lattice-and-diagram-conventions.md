---
unit: reference
status: reference
tags:
  - lattices
  - discriminant-forms
  - coxeter-vinberg
  - conventions
---

# Lattice length table and Coxeter-Vinberg diagram conventions {#sec-lattice-and-diagram-conventions}

## Length table

$\ell(L)$ is the [minimal]{.other-sense} cardinality of a set of @{term:def:group/group} generators of the @{term:def:metric-dual/discriminant-group} $A_L$.

| $L$ | $A_L$ | $\ell(L)$ |
| --- | --- | --- |
| $A_n$ | $C_{n+1}$ | 1 |
| $D_{2n}$ | $C_2^2$ | 2 |
| $D_{2n+1}$ | $C_4$ | 1 |
| $E_6$ | $C_3$ | 1 |
| $E_7$ | $C_2$ | 1 |
| $E_8$ | $0$ | 0 |
| $E_8(2)$ | $C_2^8$ | 8 |
| $\generators{n}$ | $C_n$ | 1 |
| $U$ | $0$ | 0 |
| $U(2)$ | $C_2^2$ | 2 |
| $E_{10}(2)$ | $C_2^{10}$ | 10 |
| $I_{p,q}(2)$ | $C_2^{p+q}$ | $p+q$ |
| $V$ | $C_3$ | 1 |
| $V(2)$ | $C_2\times C_6$ | 2 |
| $L_{2d}$ | $C_{2d}$ | 1 |
| $L_{K3}$ | $0$ | 0 |

## Coxeter-Vinberg diagram conventions

| Description | Notation | $m_{ij}$ | $\angle(H_i,H_j)$ | $w_{ij}$ |
| --- | --- | --- | --- | --- |
| No @{term:def:coxeter-diagram-edge/edge} | $H_i \perp H_j$ | 2 | $\pi/2$ | $0$ |
| Simple @{term:def:coxeter-diagram-edge/edge} | $H_i \pitchfork H_j$ | 3 | $\pi/3$ | $1/2$ |
| Double @{term:def:coxeter-diagram-edge/edge} | $H_i \pitchfork H_j$ | 4 | $\pi/4$ | $\sqrt2/2$ |
| Triple @{term:def:coxeter-diagram-edge/edge} | $H_i \pitchfork H_j$ | 5 | $\pi/5$ | $(1+\sqrt5)/4$ |
| 4-fold @{term:def:coxeter-diagram-edge/edge} | $H_i \pitchfork H_j$ | 6 | $\pi/6$ | $\sqrt3/2$ |
| Labelled simple @{term:def:coxeter-diagram-edge/edge} | $H_i \pitchfork H_j$ | $m_{ij}\geq 7$ | $\pi/m_{ij}$ | $\cos(\pi/m_{ij})$ |
| Thick @{term:def:coxeter-diagram-edge/edge} | $H_i \parallel H_j$ at infinity | $\infty$ | $0$ | $1$ |
| @{term:def:coxeter-vinberg-diagram/initial-dotted} @{term:def:coxeter-diagram-edge/edge} | $H_i$ ultraparallel $H_j$ | -- | undefined; distance $\rho(H_i,H_j)$ | $\cosh\rho(H_i,H_j)$ |
| @{term:def:coxeter-vinberg-diagram/initial-white} vertex | $h_i^2 = -2$ | - | - | 2 |
| @{term:def:coxeter-vinberg-diagram/initial-black} vertex | $h_i^2 = -4$ | - | - | 4 |

### Valid node-edge configurations

$|h_1 h_2| = \sqrt{h_1^2 h_2^2}\, w_{12}$ with $w_{12}$ from the table above.

| Configuration | $h_1^2$ | $h_2^2$ | $\abs{h_1 h_2}$ |
| --- | --- | --- | --- |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/white}, no @{term:def:coxeter-diagram-edge/edge} | $-2$ | $-2$ | 0 |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/white}, simple | $-2$ | $-2$ | 1 |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/white}, thick | $-2$ | $-2$ | 2 |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/dotted} | $-2$ | $-2$ | $>2$ |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/black}, no @{term:def:coxeter-diagram-edge/edge} | $-2$ | $-4$ | 0 |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/black}, double | $-2$ | $-4$ | 2 |
| @{term:def:coxeter-vinberg-diagram/white}, @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/dotted} | $-2$ | $-4$ | $>2$ |
| @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/black}, no @{term:def:coxeter-diagram-edge/edge} | $-4$ | $-4$ | 0 |
| @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/black}, simple | $-4$ | $-4$ | 2 |
| @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/black}, thick | $-4$ | $-4$ | 4 |
| @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/black}, @{term:def:coxeter-vinberg-diagram/dotted} | $-4$ | $-4$ | $>4$ |

The tables above give the numerical conventions for the diagrams of @{term:def:reflection/initial-reflection-groups} and Vinberg (@sec-reflection-groups-and-vinberg), and the reconstruction formula
$$
\langle v_i, v_j\rangle = \sqrt{\abs{v_i^2}\,\abs{v_j^2}}\,\cos\!\qty{\frac{\pi}{m_{ij}}}
$$
of [Explicit root vectors and the folded Sterk diagrams](#sec-root-vectors-and-folded-sterk-diagrams) uses them.

## Cusp type classification

|  | Type II | Type III |
| --- | --- | --- |
| Boundary strata | 1-cusps, curves $C_i$ | 0-cusps, points $p_j$ |
| Sublattice type | @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes in $L$ | @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines in $L$ |
| @{term:def:coxeter-subdiagram/initial-subdiagram} type | [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} | [maximal]{.other-sense} @{term:def:elliptic-subdiagram/elliptic} |

## $E_8$ Gram matrix

In the negative-definite convention,
$$
G_{E_8} = \begin{pmatrix}
-2&0&1&0&0&0&0&0\\
0&-2&0&1&0&0&0&0\\
1&0&-2&1&0&0&0&0\\
0&1&1&-2&1&0&0&0\\
0&0&0&1&-2&1&0&0\\
0&0&0&0&1&-2&1&0\\
0&0&0&0&0&1&-2&1\\
0&0&0&0&0&0&1&-2
\end{pmatrix},
\qquad
G_{E_8}^{-1} = \begin{pmatrix}
-4&-5&-7&-10&-8&-6&-4&-2\\
-5&-8&-10&-15&-12&-9&-6&-3\\
-7&-10&-14&-20&-16&-12&-8&-4\\
-10&-15&-20&-30&-24&-18&-12&-6\\
-8&-12&-16&-24&-20&-15&-10&-5\\
-6&-9&-12&-18&-15&-12&-8&-4\\
-4&-6&-8&-12&-10&-8&-6&-3\\
-2&-3&-4&-6&-5&-4&-3&-2
\end{pmatrix}.
$$
The rows of $G_{E_8}^{-1}$ are the highest-root expansions used in the folded Sterk 3 @{term:def:rank-of-free-module/rank} check.

## Discriminant group cardinalities and orders

Writing $A_L = I^0(A_L) \amalg I^1(A_L)$ with $I^i = \{x : q_L(x)\equiv i \bmod 2\ZZ\}$:

| $L$ | $\#A_L$ | $\#I^0$ | $\#I^1$ |
| --- | --- | --- | --- |
| $U(2)$ | 4 | 3 | 1 |
| $E_8(2)$ | 256 | 136 | 120 |
| $E_{10}(2)$ | 1024 | 528 | 496 |

Orders of the relevant @{term:def:lattice-isometries/orthogonal-groups}:
$$
\#\Orth(A_{E_{10}(2)}) = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31,
\qquad
\#\Orth(E_8(2)) = 2^{14}\cdot3^5\cdot5^2\cdot7,
\qquad
\#\Orth(A_{E_8(2)}) = 2^{13}\cdot3^5\cdot5^2\cdot7 .
$$
The covering $F_{\En,2}\to F_{K3,\En}$ is finite of @{term:def:degree-of-finite-morphism/degree} $2^7\cdot17\cdot31$.


## The four Coble groups

The four period-domain @{term:def:group/groups} are defined in @def:gamma-co-groups and compared in @rmk:gamma-co-stable and @prop:gamma-co-images.

| @{term:def:group/group} | what defines it | [source]{.other-sense} |
| --- | --- | --- |
| $\Gamma^{\mathrm{un}}_\Co = \Orth(T_\Co)$ | the moduli space of @{term:def:coble-surface/coble-surfaces} is an open subset of $\bD(N)/\Orth(N)$, $N = \generators{2}\oplus E(2) = T_\Co$ | [@DK13, (3.6), Prop. 3.2, p. 513] |
| $\Gamma_\Co=\Orth^+(T_\Co)$ | integral anti-invariant monodromy of the universal K3 family over the unmarked cover stack $\mathcal K^{\mathrm{an}}$ | @thm:gamma-co-is-the-stack-monodromy, @def:gamma-co-groups(1) |
| $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ | integral anti-invariant monodromy of the universal K3 family over the classical degree-two cover stack $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ | @thm:gamma-co-is-the-stack-monodromy, @def:gamma-co-groups(5), @prop:gamma-co-images(3) |
| $\widetilde\Orth^+(T_\Co)$ | the @{term:conv:stable-subgroup} $\Orth^+(T_\Co)\intersect\ker\bar\rho$, equal to the @{term:def:codomain-of-a-map/image} of $\Stab_{\Gamma_\En}(\delta)$ (@prop:gamma-co-images(1)) | [@DK13, (2.1)] |

The @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} is the monodromy @{term:def:codomain-of-a-map/image} of the invariant-marked cover stack, by @cor:coble-invariant-marking-monodromy, and not of the unmarked stack. The chosen labelled plane presentation still has its own monodromy question (@qst:gamma-co-sign-is-realised).
The integral @{term:def:group-orbit/orbit} counts are as follows: the full @{term:def:group/group} and its component-preserving subgroup (the actual unpolarized monodromy) have one line @{term:def:group-orbit/orbit}, one plane @{term:def:group-orbit/orbit} and one flag @{term:def:group-orbit/orbit}; the @{term:def:discriminant-rep/discriminant-kernel} and its positive subgroup have $527$ line @{term:def:group-orbit/orbits}, $189\,720$ plane @{term:def:group-orbit/orbits} and $569\,160$ flag @{term:def:group-orbit/orbits}; the full restricted @{term:def:group-orbit/stabilizer} and its positive subgroup (the actual degree-two monodromy) have four line @{term:def:group-orbit/orbits}, seven plane @{term:def:group-orbit/orbits} and thirteen flag @{term:def:group-orbit/orbits}, with thirteen incidence @{term:def:signature-two-tits-building/edges}. The line, plane and flag theorems are @thm:coble-integral-lifting-fibre and @cor:coble-flag-counts-per-group, and the positive-group agreement is @rmk:coble-monodromy-counts. These counts describe the @{term:def:hsd-arithmetic-subgroup/arithmetic} Baily--Borel boundary.
