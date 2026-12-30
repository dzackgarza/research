# Coble lattices {#sec-coble-lattice-table}

Let $S$ be a @{term:def:terminal-coble-surface} of K3 type with $\abs{-2K_S} = \theset{C}$, where $C = C_1 + \cdots + C_n$ is a disjoint union of $n$ $(-4)$-curves, and let $f\colon X\to S$ be its @{term:not:coble-ten-point-blowup/k3-double-cover}.
By @prop:coble-k3-cover, $S$ is the blowup of $\PP^2$ at a set $\Sigma$ of $\abs{\Sigma} = 9+n$ points, possibly infinitely near, and $K_S^2 = -n$.
For a very general such $S$, $\Pic(X)$ is a $2$-elementary @{term:def:lattice/lattice} $M$ of @{term:def:rank-of-free-module/rank} $r = 10+n$ with $a(M) = 12-n$, and the ramification divisor of $f$ is as in @prop:nikulin-fixed-locus with $g = 0$ and $k = n-1$.
@tbl-coble-lattices lists these @{term:def:lattice/lattices} $M$.
The triples $(r,a,\delta)$ are those of [@CDL25, Table 5.1, p. 553]. The notation $\mathrm{II}_{p,q}$ denotes the @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(p,q)$, with $\mathrm{II}_{1,1}=U$ (@thm:indefinite-unimodular-classification). The corrections at $n=2$ and $n=10$ are proved in @prop:coble-table-cdl-corrections.
@prop:coble-table-invariants gives the @{term:def:orthogonal-complement/orthogonal-complements} $N$ of the @{term:def:lattice/lattices} $M$ in $\lkt$.

| $n$ | $\abs{\Sigma}$ | $K_{\mathrm{V}}^{2}$ | $M = (r, a, \delta)$ | 2-elementary @{term:def:lattice/lattice} $M$ | $N=M^{\perp}$ |
|---:|---:|---:|:---:|:---|:---|
| 1 | 10 | -1 | $(11,11,1)$ | $\bracket{{-2}} \oplus \mathrm{II}_{1,9}(2)$ | $\mathrm{I}_{2,9}(2)$ |
| 2 | 11 | -2 | $(12,10,1)$ | $\bracket{{-2}}^{\oplus 2} \oplus \mathrm{II}_{1,1} \oplus \mathrm{E}_{8}(2)$ | $\mathrm{I}_{2,8}(2)$ |
| 3 | 12 | -3 | $(13,9,1)$ | $\bracket{{-2}}^{\oplus 7} \oplus \mathrm{II}_{1,1} \oplus \mathrm{D}_{4}$ | $\mathrm{I}_{2,7}(2)$ |
| 4 | 13 | -4 | $(14,8,1)$ | $\bracket{{-2}}^{\oplus 5} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7}$ | $\mathrm{I}_{2,6}(2)$ |
| 5 | 14 | -5 | $(15,7,1)$ | $\bracket{{-2}}^{\oplus 5} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,5}(2)$ |
| 6 | 15 | -6 | $(16,6,1)$ | $\bracket{{-2}}^{\oplus 6} \oplus \mathrm{II}_{1,9}$ | $\mathrm{I}_{2,4}(2)$ |
| 7 | 16 | -7 | $(17,5,1)$ | $\bracket{{-2}} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7}^{\oplus 2}$ | $\mathrm{I}_{2,3}(2)$ |
| 8 | 17 | -8 | $(18,4,0)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{D}_{8} \oplus \mathrm{E}_{8}$ | $\mathrm{II}_{1,1}(2)^{\oplus 2}$ |
| 8 | 17 | -8 | $(18,4,1)$ | $\bracket{{-2}} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7} \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,2}(2)$ |
| 9 | 18 | -9 | $(19,3,1)$ | $\bracket{{-2}} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{8}^{\oplus 2}$ | $\mathrm{I}_{2,1}(2)$ |
| 10 | 19 | -10 | $(20,2,1)$ | $\bracket{{-2}}^{\oplus 2} \oplus \mathrm{II}_{1,17}$ | $\langle 2\rangle^{\oplus 2}$ |

: Table of Coble @{term:def:lattice/lattices} {#tbl-coble-lattices}

::: {.lemma #lem:coble-halving-the-form title="Halving the form on the complement"}

The halving and parity criterion of Brandhorst--Sonel--Veniani [@BSV25, Lemma 3.11, [pp. 26–27 of arXiv:2003.08914v7](https://arxiv.org/pdf/2003.08914v7#page=26)], citing Nikulin (1980, §1.16, p. 130), specializes as follows; the elementary @{term:def:metric-dual/discriminant-group} makes the halved @{term:def:lattice/lattice} unimodular.

Let $N$ be an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} with $a(N)=\rank N$. Then $N\cong L(2)$ for a @{term:def:unimodular/unimodular-lattice} $L$ of the same @{term:def:signature}. The @{term:def:lattice/lattice} $L$ is @{term:def:even-lattice/even} exactly when $\delta(N)=0$.

:::

::: {.proof proves="lem:coble-halving-the-form"}

Write $r=\rank N$. Since $N^\#/N\cong(\bZ/2)^r$, we have $2N^\#\subseteq N$, and both @{term:def:lattice/lattices} have @{term:def:index} $2^r$ in $N^\#$. Hence $N=2N^\#$. On the module $N$ put $b_L=b_N/2$. This form is integral because $x/2\in N^\#$ for every $x\in N$. Its determinant has absolute value $2^{-r}\abs{\disc N}=1$, so $L=(N,b_L)$ is unimodular and $N=L(2)$.

Every @{term:def:lattice-discriminant-class/discriminant-class} has a representative $x/2$ with $x\in N$. Its value under $q_N$ is $b_L(x,x)/2\bmod 2\bZ$. Thus $q_N$ takes only integral values exactly when $L$ is @{term:def:even-lattice/even}.

:::

::: {.proposition #prop:coble-table-invariants title="Invariants of the Coble lattices"}

Each row of the table satisfies $\rank M = 10+n$, $a(M)=12-n$, and $K_S^2=-n$, where $a=\dim_{\bF_2}(A_M/2A_M)$ is the @{term:def:coble-discriminant-forms} of @def:p-elementary; and the @{term:def:orthogonal-complement/orthogonal-complement} $N=M^{\perp\lkt}$ has @{term:def:rank-of-free-module/rank} $22-(10+n)=12-n$ and is as listed.

:::

::: {.proof proves="prop:coble-table-invariants"}

The invariants of an @{term:def:orthogonal-sum} are the sums of those of the summands: @{term:def:rank-of-free-module/ranks} add, and $A_M$ is the @{term:def:orthogonal-sum} of the $A_{M_i}$ by @def:discriminant, so $a$ adds.
The unimodular summands contribute zero to $a$. For a @{term:def:unimodular/unimodular-lattice} $L$, twisting the form by $2$ gives $A_{L(2)}\cong L/2L$ by @prop:scaled-discriminant-ses, so $a(L(2))=\rank L$. The remaining summands $\generators{-2},E_7,D_4,D_8$ have @{term:def:metric-dual/discriminant-groups} $\bZ/2,\bZ/2,(\bZ/2)^2,(\bZ/2)^2$, respectively. Adding their contributions in the order displayed gives

| $n$ | $\delta$ | $\rank M$ | $a(M)$ |
|---:|---:|---:|:---|
| 1 | 1 | 11 | $1+10=11$ |
| 2 | 1 | 12 | $2+0+8=10$ |
| 3 | 1 | 13 | $7+0+2=9$ |
| 4 | 1 | 14 | $5+2+1=8$ |
| 5 | 1 | 15 | $5+2+0=7$ |
| 6 | 1 | 16 | $6+0=6$ |
| 7 | 1 | 17 | $1+2+2=5$ |
| 8 | 0 | 18 | $2+2+0=4$ |
| 8 | 1 | 18 | $1+2+1+0=4$ |
| 9 | 1 | 19 | $1+2+0=3$ |
| 10 | 1 | 20 | $2+0=2$ |

Each displayed $M$ is @{term:def:even-lattice/even} of @{term:def:signature} $(1,9+n)$. In every row with a $\generators{-2}$ summand, half its generator has discriminant value $-1/2$, so $\delta=1$. In the remaining row, $\mathrm{II}_{1,1}(2)$ has integral discriminant values since $\mathrm{II}_{1,1}$ is @{term:def:even-lattice/even}. For $D_8$ the @{term:def:metric-dual/discriminant-group} is generated in the @{term:def:definiteness/negative-definite} coordinate model by the classes of $(1,0,\ldots,0)$ and $(1/2,\ldots,1/2)$, of squares $-1$ and $-2$ and mutual pairing $-1/2$. Thus all its discriminant values are integral as well, and $\delta=0$. By @thm:two-elementary-classification these invariants identify each displayed $M$ with the @{term:def:lattice/lattice} of its row.

For the complement, $M$ is @{term:def:saturation/primitive} in $\lkt$, which has @{term:def:rank-of-free-module/rank} $22$ and @{term:def:signature} $(3,19)$. The restricted form on $M_{\bR}$ is @{term:def:polarization/nondegenerate}, hence @{term:def:polarization/perfect}, so @thm:orthogonal-decomposition gives $(\lkt)_{\bR}\cong M_{\bR}\perp N_{\bR}$. Thus $N$ has @{term:def:rank-of-free-module/rank} $22-(10+n) = 12-n$ and @{term:def:signature} $(2,\,19-(9+n)) = (2,10-n)$.
By @cor:primitive-complement-signature, $N$ has the opposite discriminant form to $M$, hence the same $a$ and $\delta$. By @lem:coble-halving-the-form, $N=L(2)$ for a @{term:def:unimodular/unimodular-lattice} $L$ that is @{term:def:even-lattice/even} exactly when $\delta=0$. For $n<10$ its @{term:def:signature} is @{term:def:definiteness/indefinite}, so @thm:indefinite-unimodular-classification gives the displayed complement in each row. For $n=10$ the complement is $\generators{2}^{\perp2}$ by [@CDL25, Table 5.1, p. 553].
Finally $K_S^2=-n$: since $-2K_S=C=C_1+\cdots+C_n$ with $C_i^2=-4$ and $C_i\cdot C_j=0$, $K_S^2=\tfrac14C^2=-\tfrac14\cdot4n=-n$, which is the entry in the $K_{\mathrm V}^2$ column, and $K_S^2=9-\abs{\Sigma}$ together with $K_S^2=-n$ fixes $\abs{\Sigma}=9+n$.
:::

::: {#not:coble-table-invariants .notation title="Coble table invariants" defines="$a$; delta|$\delta$"}

In @tbl-coble-lattices, $a=a(M)$ is the @{term:def:coble-discriminant-forms} of @def:p-elementary and @{term:not:coble-table-invariants/delta} is the @{term:def:lattice-coparity} $\delta_M$ of @def:p-elementary.
In [@CDL25, Table 5.1, p. 553] the number $n$ of components of $C$ is written $k$, the number $\abs{\Sigma}$ of blown-up points is written $N$, and $a(M)$ is written $l$.

:::

::: {.proposition #prop:coble-table-cdl-corrections title="The rows $n=2$ and $n=10$ of the Coble table"}

1. For a general $S$ with $n=2$, $\Pic(X)\cong\generators{-2}^{\oplus2}\oplus\mathrm{II}_{1,1}\oplus\mathrm E_8(2)$.
   The @{term:def:lattice/lattice} $\mathrm{E}_{10}(2)\oplus\mathrm{A}_1^{\oplus 2}$ of the row $k=2$ of [@CDL25, Table 5.1, p. 553] has $a = 12$, so it does not have the invariants $(12,10,1)$ of that row.
2. For $n=10$, $\abs{\Sigma} = 19$.
   The row $k=10$ of [@CDL25, Table 5.1, p. 553] gives $N = 20$, which contradicts $K_{\mathrm V}^2 = -10$.

:::

::: {.proof proves="prop:coble-table-cdl-corrections"}

1. By @cor:coble-k3-cover-lattice-chain, for a general $S$ the @{term:def:lattice/lattice} $f^*\Pic(S)\cong\latI_{1,11}(2)$ has finite @{term:def:index} in $\Pic(X)$, so $\Pic(X)$ has @{term:def:signature} $(1,11)$.
   By @prop:coble-k3-cover (6), $\Pic(X)$ is $2$-elementary with $a = 12-n = 10$, and $\delta = 1$ is the entry of [@CDL25, Table 5.1, p. 553] at $k=2$.
   The @{term:def:lattice/lattice} $L\definedas\generators{-2}^{\oplus2}\oplus\mathrm{II}_{1,1}\oplus\mathrm E_8(2)$ is @{term:def:even-lattice/even}.
   It has @{term:def:signature} $(0,2)+(1,1)+(0,8) = (1,11)$, and $a(L) = 2+0+8 = 10$ by the summand values in the proof of @prop:coble-table-invariants.
   The @{term:def:based-module} vector $x$ of $\mathrm{A}_1 = \generators{-2}$ gives the class of $x/2$ in $A_L$, with $q_L(x/2) = -\tfrac12\notin\bZ/2\bZ$, so $\delta(L) = 1$.
   By @thm:two-elementary-classification, the @{term:def:signature}, $a$ and $\delta$ determine an @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} up to isometry, so $\Pic(X)\cong L$.
   For the @{term:def:lattice/lattice} of [@CDL25, Table 5.1, p. 553], $\mathrm{E}_{10}$ is unimodular, and @prop:scaled-discriminant-ses gives $A_{\mathrm{E}_{10}(2)}\cong(\bZ/2)^{10}$, so
   $$
   a\qty(\mathrm{E}_{10}(2)\oplus\mathrm{A}_1^{\oplus 2}) = 10+2 = 12 \neq 10
   .
   $$
2. By [@CDL25, (5.4.1), p. 552], $K_{\mathrm V}^2 = 9-N = -n$, so $n=10$ gives $N = 19$.
   This agrees with [@CDL25, Example 5.4.4 (2), p. 553], where the blowup of the $15$ intersection points of the ten lines on a quintic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} has $N=19$ and realizes the bottom row of the table.
   The @{term:def:lattice/lattices} $\generators{2}^{\oplus 2}$ and $\latI_{2,0}(2)$ have the same Gram matrix $\diag(2,2)$.

:::

## Fibre roots and the integral invariant lattice {#sec-coble-fibre-root-realizations}

All surfaces in this section are complex, and all ADE @{term:def:lattice/lattices} are @{term:def:definiteness/negative-definite}. Put $M=H^2(X,\ZZ)^\iota$ for the [canonical]{.other-sense} covering @{term:def:endomorphism-monoid/involution}. The presentations
$$
\begin{array}{c|l}
n&M\\\hline
3&U(2)\perp D_4^{\perp2}\perp A_1^{\perp3}\\
7&U(2)\perp E_8\perp D_6\perp A_1\\
9&U\perp E_8\perp D_8\perp A_1\\
10&U\perp E_8\perp D_{10}
\end{array}
$$
are alternative presentations of the corresponding rows of @tbl-coble-lattices. Indeed they have @{term:def:signature} $(1,9+n)$, discriminant @{term:def:coble-discriminant-forms/length} $12-n$, and parity $1$, so @thm:two-elementary-classification identifies them. For a specified @{term:def:base-scheme/fibre}, the sublattice generated by its components depends on their integral embedding in $M$.

::: {.proposition #prop:coble-three-conic-fibre-lattices title="Three branch conics: two integral $D_4$ factors"}
Let $C_1,C_2,C_3$ be general smooth plane conics with transverse pairwise intersections and no triple points. The pencil generated by $C_1,C_2$ induces a genus-one pencil on the [canonical]{.other-sense} K3 cover of the associated @{term:def:coble-surface}. It has reducible @{term:def:base-scheme/fibres} $2I_0^*+3I_2$, a rational bisection, and no section on a very general member. Its two $D_4$ @{term:def:base-scheme/fibre} @{term:def:lattice/lattices} are @{term:def:orthogonal-sum/orthogonal} direct factors of $M$.
:::

::: {.proof proves="prop:coble-three-conic-fibre-lattices"}
Comparin--Garbagnati [@CG15, arXiv v2, Construction 6.1 and Example 6.5] give the three-conic double-plane model and the method of lifting rational plane pencils with four residual branch points. Their Example 6.5 uses a line pencil, not the sectionless conic pencil considered here. Blow up the four points $C_1\cap C_2$, and then the eight remaining branch nodes, as in [@DK25, §9.1]. Let $F$ be the upstairs @{term:def:base-scheme/fibre} class. Over each $C_i$, $i=1,2$, the ramification curve $R_i$ has multiplicity two and the four @{term:def:codomain-of-a-map/inverse-images} $A_{ij}$ of the exceptional curves separating $C_i$ from $C_3$ have multiplicity one. Each exceptional is doubly covered with two branch points, so its @{term:def:codomain-of-a-map/inverse-image} is a rational curve. The intersection graph is affine $D_4$, hence the @{term:def:base-scheme/fibre} is $I_0^*$. The other three reducible conics in the pencil are the line pairs obtained from the three partitions of its four @{term:def:base-point-linear-system/base-points}. Each line is doubly covered with two branch points from $C_3$; the node is unramified and lifts to two intersections. Thus each line pair gives $I_2$.

The @{term:def:codomain-of-a-map/inverse-image} $B$ of one of the first four exceptional curves is rational, since it is branched at its intersections with $C_1,C_2$. It is a bisection with $B^2=-2$, $B\cdot F=2$, $B\cdot R_i=1$, and $B\cdot A_{ij}=0$. Choose in each $I_2$ @{term:def:base-scheme/fibre} its component $Z_j$ not meeting $B$. For each $i$ omit one arm of the $I_0^*$ and put
$$
P_i=\langle R_i,A_{i1},A_{i2},A_{i3}\rangle\simeq D_4,
\qquad w_i=-2R_i-A_{i1}-A_{i2}-A_{i3},\qquad B'=B-w_1-w_2.
$$
Direct intersection gives $w_i\cdot R_i=1$, $w_i\cdot A_{ij}=0$, $w_i^2=-2$. Hence $B'$ is @{term:def:orthogonal-complement/orthogonal} to $P_1,P_2$ and the $Z_j$, while $B'^2=2$ and $F\cdot B'=2$. The displayed curves therefore generate
$$
D_4^{\perp2}\perp A_1^{\perp3}\perp\langle2\rangle\perp\langle-2\rangle.
$$
Its @{term:def:rank-of-free-module/rank} is thirteen and its determinant has absolute value $2^9$. All its generators are invariant. The fixed locus consists of the three ramification curves, so @prop:nikulin-fixed-locus gives the same @{term:def:rank-of-free-module/rank} and determinant for $M$; the @{term:def:index} is one. With $p=B'$, $q=F-B'$, $z=Z_1$, the vectors $p+q,p+z,p+q+z$ have change-of-basis determinant $-1$ and Gram matrix $U(2)\perp\langle-2\rangle$. The two $D_4$ factors remain unchanged.

The @{term:def:base-scheme/fibre} $F$ has @{term:def:lattice-divisibility/divisibility} two in $M$, so has no section when $\Pic(X)=M$. The eleven roots already exhaust the @{term:def:rank-of-free-module/rank} of $F^\perp/\ZZ F$; hence there are no further reducible @{term:def:base-scheme/fibres}. This conclusion does not exclude @{term:def:irreducible-closed-subset/irreducible} singular @{term:def:base-scheme/fibres}. Special members with larger Picard @{term:def:lattice/lattice} require a separate section calculation.
:::

For the higher rows write $D=\operatorname{Bl}_{p_1,\ldots,p_4}\PP^2$, with $H,E_i$ the line and exceptional classes and $L_{ij}=H-E_i-E_j$ the six lines. These are geometric indices, not complementary-duad indices. The five conic pencils are $|H-E_i|$ and $|2H-\sum E_i|$ [@DK25, §9.1]. Blow up all [ordinary]{.other-sense} branch nodes to obtain $S$, and write $f:X\to S$ for the [canonical]{.other-sense} cover.

::: {.proposition #prop:coble-natural-conic-pencils title="The natural conic pencils and their nontrivial gluing"}
For $n=10$ every one of the five natural pencils gives $3I_2^*$ on $X$. For $n=9$, replace $L_{12}+L_{34}$ in the ten-line branch by a general $K\in|2H-\sum E_i|$; every natural pencil then gives $2I_2^*+I_0^*+I_2$.

For $n=7$ take branch
$$
(E_2+L_{12})+K_2+K_3+K_4+(L_{13}+L_{24}),\qquad K_i\in|H-E_i|\text{ general}.
$$
The pencil $|H-E_1|$ gives $I_2^*+I_0^*+5I_2$. Each of these pencils has four branch sections. The @{term:def:lattice/lattice} generated by the @{term:def:base-scheme/fibre}, a zero section and the reducible-fibre roots has @{term:def:index} four in $M$, and adjoining the other three branch sections gives $M$. In the $n=7$ pencil the embedded $D_6$ is not an @{term:def:orthogonal-sum/orthogonal} direct factor of $M$.
:::

::: {.proof proves="prop:coble-natural-conic-pencils"}
The @{term:def:base-scheme/fibre} types and Mordell--Weil @{term:def:group/groups} in this proposition occur in the classification of Comparin--Garbagnati [@CG15, arXiv v2, Propositions 4.8 and 6.7, §8.1, ranks 17, 19 and 20, cases 12, 13 and 9, respectively], whose construction builds on Oguiso and Kloosterman. At $n=10$, the surface is the singular K3 with transcendental form $\operatorname{diag}(2,2)$ identified by Dolgachev--Kondō [@DK25, Example 9.2.7]; Nishiyama's classification (1996, as reproduced by [Artebani--Sarti, Table 4, case 12](https://sarti.pages.math.cnrs.fr/home/ArtebaniSartiordine4final.pdf#page=17)) and Shimada--Zhang [@SZ00, Theorem 1.1, Table 2, no. 136] give the $3D_6$ @{term:def:base-scheme/fibre} @{term:def:root-system-base/root-system} with Mordell--Weil @{term:def:group/group} $(\ZZ/2)^2$. The calculation below identifies the particular pencils on the stated del Pezzo models and their embedded @{term:def:base-scheme/fibre} @{term:def:lattice/lattices}, rather than classifying the abstract fibration types. All @{term:def:base-scheme/fibre} calculations follow from the indicated intersections on $D$ and the local double cover. A reducible conic with both components in the branch, and two [horizontal]{.other-sense} branch sections meeting each component, gives a chain of three multiplicity-two curves and four multiplicity-one arms: $I_2^*$. A single branched component meeting three @{term:def:base-scheme/horizontal-sections}, with the fourth section on its unbranched companion, gives $I_0^*$. An unbranched pair meeting two [horizontal]{.other-sense} branch sections on each component gives two rational curves meeting twice, hence $I_2$. A crossing of two [horizontal]{.other-sense} branch sections on a smooth @{term:def:base-scheme/fibre} gives another $I_2$ after separating the crossing. The Kodaira types follow from the @{term:def:base-scheme/fibre} graphs [@SS10, §§4.3--4.4, Figures 3 and 4].

For $n=10$, $|H-E_1|$ has the three fully branched pairs $E_j+L_{1j}$, $j=2,3,4$, and the four disjoint branch sections $E_1,L_{23},L_{24},L_{34}$. Permuting the four points treats the other line pencils. The fifth pencil has pairs $L_{ij}+L_{kl}$ and sections $E_i$. Thus all five give $3I_2^*$.

For $n=9$, the fifth pencil has two fully branched pairs, one unbranched pair $L_{12}+L_{34}$, and the smooth vertical branch @{term:def:base-scheme/fibre} $K$. The last gives $I_0^*$, with its four section intersections giving the four arms. For $|H-E_1|$, the pairs indexed by $j=3,4$ are fully branched, the pair $E_2+L_{12}$ has only $E_2$ branched, and the single crossing $E_1\cap K$ gives $I_2$. Permutations preserving $\{\{1,2\},\{3,4\}\}$ treat all four line pencils. This proves the stated list.

For $n=7$, the @{term:def:base-scheme/horizontal-sections} are $K_2,K_3,K_4,L_{24}$. The @{term:def:base-scheme/fibres} $E_2+L_{12}$, $E_3+L_{13}$, $E_4+L_{14}$ have respectively two, one, zero branched components and give $I_2^*,I_0^*,I_2$. There are four [horizontal]{.other-sense} crossings: the three $K_i\cap K_j$ and $K_3\cap L_{24}$. For general sections they lie over distinct smooth @{term:def:base-scheme/fibre} values: at a fixed smooth @{term:def:base-scheme/fibre}, each moving section can vary its intersection point freely, while imposing two collisions imposes two equations; varying the @{term:def:base-scheme/fibre} value leaves a proper @{term:def:closed-subset/closed} exceptional locus. The four crossings give four further $I_2$ @{term:def:base-scheme/fibres}. The respective Euler sums $24$, $24$, $8+6+5\cdot2=24$ leave no other singular @{term:def:base-scheme/fibres}.

Choose one branch section as zero. The four sections are the four two-torsion points on the generic double cover of a line, because its covering @{term:def:endomorphism-monoid/involution} fixes them and becomes inversion. The trivial @{term:def:lattice/lattices} have respectively absolute determinants $64,128,512$ and @{term:def:rank-of-free-module/ranks} $20,19,17$; $M$ has determinants $4,8,32$. Thus each @{term:def:index} is four. The sections have four distinct classes modulo the trivial @{term:def:lattice/lattice}: restricting a divisor to the generic @{term:def:base-scheme/fibre} and subtracting its @{term:def:degree-line-bundle-curve/degree} times the zero section sends these classes to the four distinct Jacobian points and kills that @{term:def:lattice/lattice}. Hence they generate the entire index-four extension.

For the last assertion, the four sections meet the four multiplicity-one arms of the $I_2^*$. After omitting the identity arm, the other three are the [terminal]{.other-sense} nodes of $D_6$. The section meeting the vector-weight [terminal]{.other-sense} node projects to $\pm e_1$ in $D_6\otimes\QQ$, where $D_6=\{x\in\ZZ^6:\sum x_i\equiv0\pmod2\}$. Its pairings with the simple roots determine this projection, and $e_1\notin D_6$. An @{term:def:orthogonal-sum/orthogonal} direct factor would make every such projection integral in $D_6$. This proves the obstruction for this particular embedded @{term:def:base-scheme/fibre} @{term:def:lattice/lattice}.
:::

::: {.proposition #prop:coble-explicit-nine-ten-pencils title="Explicit pencils realizing the $D_8$ and $D_{10}$ factors"}
On the preceding $n=9,10$ models there is a different [elliptic]{.other-sense} pencil with section whose integral frame is respectively $E_8\perp D_8\perp A_1$ and $E_8\perp D_{10}$. Its reducible @{term:def:base-scheme/fibres} are respectively $II^*+I_4^*+I_2$ for general $K$, and $II^*+I_6^*$ for $n=10$.
:::

::: {.proof proves="prop:coble-explicit-nine-ten-pencils"}
Comparin--Garbagnati [@CG15, arXiv v2, Proposition 6.7, §§6.8--6.9 and §8.1, case 2 in each of ranks 19 and 20] realize these reducible-fibre configurations with trivial Mordell--Weil @{term:def:group/group}; their rank-19 table allows either $I_2$ or $III$ for the two-component @{term:def:base-scheme/fibre}, with $I_2$ realized in §6.8. For $n=10$, Nishiyama's classification (as reproduced by [Artebani--Sarti, Table 4, case 2](https://sarti.pages.math.cnrs.fr/home/ArtebaniSartiordine4final.pdf#page=17)) and Shimada--Zhang [@SZ00, Theorem 1.1, Table 2, no. 320] give the $E_8+D_{10}$ @{term:def:root-system-base/root-system} with trivial Mordell--Weil @{term:def:group/group} on the @{term:def:k3-surface/k3-surface} identified in Dolgachev--Kondō [@DK25, Example 9.2.7]. The following divisor computation identifies the pencils and sections on the particular branch model. Write $R_A$ for the ramification curve over a branch component $A$, and $Q_{A,B}$ for the @{term:def:codomain-of-a-map/inverse-image} of the exceptional over its node with $B$. They are $(-2)$-curves, and their incidence graph subdivides the branch-intersection graph: $R_A\cdot Q_{A,B}=1$, with no other intersections except the analogous incidence at $B$. Put $B=K$ for $n=9$ and $B=L_{12}$ for $n=10$, and take the actual effective divisor
$$
\begin{split}
F={}&6R_{E_1}+3Q_{E_1,B}+4Q_{E_1,L_{13}}+2R_{L_{13}}\\
&+5Q_{E_1,L_{14}}+4R_{L_{14}}+3Q_{E_4,L_{14}}+2R_{E_4}+Q_{E_4,L_{24}}.
\end{split}
$$
This is the affine $E_8$ graph with arm [lengths]{.other-sense} $1,2,5$ and multiplicities $6;3;4,2;5,4,3,2,1$. Twice each multiplicity equals the sum at its neighbours, so $F$ pairs to zero with its components and $F^2=0$. Every other @{term:def:irreducible-closed-subset/irreducible} curve has nonnegative intersection with this effective divisor, hence $F$ is @{term:def:nef-cone/nef}. The curve $O=R_{L_{24}}$ meets only its last arm, giving $O\cdot F=1$. Thus $F$ is @{term:def:saturation/primitive} and its @{term:def:complete-linear-system} is an [elliptic]{.other-sense} pencil with section $O$ [@Huy16, Ch. 2, Prop. 3.10]. The displayed divisor is a $II^*$ @{term:def:base-scheme/fibre}, and $F,O+F$ span $U$.

For $n=10$ the following chain of eight vertices, with two additional short arms at its first vertex, is a vertical $D_{10}$:
$$
R_{E_2}-Q_{E_2,L_{23}}-R_{L_{23}}-Q_{E_3,L_{23}}-R_{E_3}-Q_{E_3,L_{34}}-R_{L_{34}}-Q_{L_{12},L_{34}},
$$
with short arms $Q_{E_2,L_{12}},Q_{E_2,L_{24}}$. In plane coordinates
$$p_1=[1:0:0],\quad p_2=[0:1:0],\quad p_3=[0:0:1],\quad p_4=[1:1:1],$$
let $\ell$ be $z=x+y$, joining $p=L_{13}\cap L_{24}$ and $q=L_{14}\cap L_{23}$. The @{term:def:strict-transform} of $\ell$ has class $H-e_p-e_q$ and is branched only at its two distinct transverse intersections with $L_{12},L_{34}$. Its @{term:def:codomain-of-a-map/inverse-image} $Z$ is a rational $(-2)$-curve meeting only $R_{L_{34}}$ among the displayed roots. This [completes]{.other-sense} affine $D_{10}$. The resulting weighted divisor is $F$: this follows by substituting
$$R_A=\tfrac12 f^*\qty{[A]-\sum_{b\in A\cap\operatorname{Sing}(C)}e_b},\qquad Q_{A,B}=f^*e_{A\cap B}.$$
The multiplicities are two on the chain between the two forks, one on its four arms. The remaining class after subtracting the weighted ten roots from $F$ is exactly $f^*(H-e_p-e_q)=Z$. Thus this is an actual $I_6^*$ @{term:def:base-scheme/fibre}.

For $n=9$ the vertical $D_8$ has chain
$$R_{E_2}-Q_{E_2,L_{23}}-R_{L_{23}}-Q_{E_3,L_{23}}-R_{E_3}-Q_{E_3,K},$$
with short arms $Q_{E_2,K},Q_{E_2,L_{24}}$. The same $Z=f^*(H-e_p-e_q)$ is now branched at two general intersections with $K$. It is @{term:def:orthogonal-complement/orthogonal} to $F,O$, to the $E_8$ roots, and to this $D_8$, so supplies an $A_1$ factor. Projection of a vertical class $d$ into the frame is $d-(d\cdot O)F$; it @{term:def:group-orbit/preserves} all pairings of vertical classes. The constructed @{term:def:lattice/lattices} have @{term:def:rank-of-free-module/ranks} $19,20$ and absolute determinants $8,4$. All generators are invariant, and these equal the @{term:def:rank-of-free-module/ranks} and determinants of $M$. Hence the @{term:def:index} is one. For a very general member $M=\Pic(X)$.

The root @{term:def:lattice/lattice} of $F^\perp/\ZZ F$ is generated by reducible-fibre components: a square $-2$ class has effective sign by Riemann–Roch, and nefness forces every component of an effective divisor @{term:def:orthogonal-complement/orthogonal} to $F$ to be vertical. Conversely each reducible @{term:def:base-scheme/fibre} gives its finite ADE system after quotienting by the @{term:def:base-scheme/fibre} relation. Thus the full frame determines the stated $E_8,D_8$ or $D_{10}$ factors as actual @{term:def:base-scheme/fibres}, and excludes additional reducible @{term:def:base-scheme/fibres}. This root argument alone would leave $I_2$ versus $III$ for the $A_1$ in the $n=9$ row; the following calculation decides it.

Write $K=(a xy+b xz+c yz=0)$, where $a+b+c=0$. The conic
$$C'=(c x(x-y)-a y(y-z)=0)$$
passes through $p_3,p_4,q$, is tangent to $L_{13}$ at $p_3$ and to $K$ at $p_4$. Its strict-transform class is
$$2H-E_3-E_4-e_{E_3,L_{13}}-e_{E_4,K}-e_q.$$
The @{term:def:pullback-square} formula above gives $F-Z=f^*C'$. For general $a,c$ the conic is smooth (its matrix determinant is $-a^2c/4$). After the stated blowups it meets the branch in two distinct simple points: one on $L_{24}$ and one on $K$. The first is $[-a:c:-a]$, where $K=-a(a+c)^2\ne0$ generically, so those branch points differ. Therefore $f^*C'$ is a smooth rational curve. The @{term:def:strict-transform/strict-transforms} of $C'$ and $\ell$ meet once, at $[c-a:c:2c-a]$; they meet transversely generically. This point avoids the branch lines and lies on $K$ exactly when $a(a^2-ac-c^2)=0$. Off these finitely many parameters it has two unramified @{term:def:codomain-of-a-map/inverse-images}, so $Z$ and $f^*C'$ meet at two distinct transverse points. The @{term:def:base-scheme/fibre} is $I_2$.
:::

::: {.proposition #prop:coble-seven-sectionless-frame title="The sectionless $n=7$ frame"}
On a very general $n=7$ cover a different genus-one pencil has @{term:def:base-scheme/fibre} @{term:def:lattice-divisibility/divisibility} two and integral quotient $F^\perp/\ZZ F\simeq E_8\perp D_6\perp A_1$. It has a bisection and no section; the reducible @{term:def:base-scheme/fibres} are $II^*,I_2^*$ and one @{term:def:base-scheme/fibre} of type $I_2$ or $III$.
:::

::: {.proof proves="prop:coble-seven-sectionless-frame"}
In $M=U(2)\perp E_8\perp D_6\perp A_1$ take @{term:def:saturation/primitive} @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors $u,v$ with $u\cdot v=2$. Choose the sign of $u$ in the positive-cone closure. @{term:def:reflection-in-a-vector/initial-reflections} in effective $(-2)$-curves send $u$ to a @{term:def:nef-cone/nef-class} $F=w(u)$: if $u\cdot C<0$, @{term:def:reflection-in-a-vector/reflection} decreases its positive integral pairing with a fixed @{term:def:ample-line-bundle/ample-class} and @{term:def:group-orbit/preserves} the positive-cone closure, so the procedure terminates. The resulting @{term:def:saturation/primitive} @{term:def:nef-cone/nef} @{term:def:isotropic-subspace/isotropic-class} gives a genus-one pencil [@Huy16, Ch. 2, Proposition 3.10, and Ch. 8, §2, Proposition 2.6]. Its @{term:def:lattice-divisibility/divisibility} remains two. The class $w(v)$ has square zero and pairs to two with $F$; Riemann–Roch makes its positive sign effective. Since every [horizontal]{.other-sense} @{term:def:degree-line-bundle-curve/degree} is a positive multiple of two, its effective representative contains a bisection. @{term:def:lattice-divisibility/initial-divisibility} excludes a section. The displayed quotient follows integrally from the @{term:def:orthogonal-sum/orthogonal} decomposition before applying $w$, and the vertical-root argument in the preceding proof identifies its three @{term:def:base-scheme/fibre} factors.
:::

::: {.question #qst:coble-seven-explicit-sectionless-pencil title="The explicit sectionless pencil in the seven-boundary branch model"}
For the $n=7$ del Pezzo branch model, identify the class $w(u)$ and its components by named effective divisors, and distinguish the $A_1$ @{term:def:base-scheme/fibre} as $I_2$ or $III$ on a general member. The sectionless pencil of @prop:coble-seven-sectionless-frame has integral frame $E_8\perp D_6\perp A_1$; the Jacobian pencil of @prop:coble-natural-conic-pencils has nontrivial gluing. See [issue #846](https://github.com/dzackgarza/research/issues/846).
:::


## The two rows at $n=8$ {#sec-coble-two-rows-at-eight}

Let $f\colon X\to V$ be the [canonical]{.other-sense} K3 cover of a complex @{term:def:terminal-coble-surface} with $n$ @{term:def:coble-boundary-component/boundary-components}. Write $M=\Pic(X)_0$ for the @{term:def:lattice/lattice} generated by $f^*\Pic(V)$ and the ramification curves, as in @prop:coble-k3-cover. For a very general member of each component, $M=\Pic(X)$ by @cor:coble-k3-cover-lattice-chain.

::: {.proposition #prop:coble-complement-is-scaled-unimodular title="Parity of the unimodular lattice underlying the complement"}

For each row of @tbl-coble-lattices the complement $N=M^\perp$ is $L(2)$ with $L$ unimodular of @{term:def:signature} $(2,10-n)$. The only rows with the same $n$ and different values of $\delta(M)$ occur at $n=8$. Their @{term:def:lattice/lattices} $L$ are $U^{\perp2}$ for $\delta=0$ and $\latI_{2,2}$ for $\delta=1$.

:::

::: {.proof proves="prop:coble-complement-is-scaled-unimodular"}

By @prop:coble-table-invariants and @cor:primitive-complement-signature, $a(N)=12-n=\rank N$ and $q_N\cong-q_M$. Apply @lem:coble-halving-the-form. For $1\le n<10$, $L$ is @{term:def:definiteness/indefinite}. If $L$ is @{term:def:even-lattice/even}, @thm:indefinite-unimodular-classification gives $n-8\equiv0\bmod 8$, hence $n=8$. In @{term:def:signature} $(2,2)$ the same theorem gives the two stated isometry classes, and the table realizes both. Both complements @{term:def:lattice-split/split-2} as @{term:def:orthogonal-sum/orthogonal-sums}. For $n=10$, the table gives $N=\generators{2}^{\perp2}$, so $L=\generators{1}^{\perp2}$ is @{term:def:odd-lattice/odd}.

:::

::: {.lemma #lem:coble-eight-quadric-models title="The two branch configurations on the quadric"}

A general member of each component with $n=8$ has one of the following branch models on $Q=\PP^1\times\PP^1$.

(a) Four lines of each ruling.

(b) Three lines of each ruling and a smooth conic of bidegree $(1,1)$ through exactly one crossing of the lines.

In each case $V$ is the blowup of the double and triple points of this divisor. Over the triple point one also blows up the three tangent directions. The boundary consists of the @{term:def:strict-transform/strict-transforms} of the branch curves and, in (b), the @{term:def:strict-transform} of the first exceptional curve over the triple point.

:::

::: {.proof proves="lem:coble-eight-quadric-models"}

Dolgachev and Kondō construct a general member for $5\le n\le10$ on the degree-five @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface}, the blowup of $\PP^2$ at four points $p_i$ in general position [@DK25, §9.1]. In the geometric @{term:def:based-module} $e_0,\ldots,e_4$, one takes a conic from each of the four pencils $\abs{e_0-e_i}$ and from $\abs{2e_0-\sum_{i=1}^4 e_i}$. For $n=8$ three conics [split]{.other-sense}. The two resulting configurations up to quadratic Cremona transformation are those of [@DK25, Fig. 9.1]. The pencils of lines through $p_3$ and $p_4$ give the two coordinates on $Q$ and carry these configurations to (a) and (b), respectively [@DK25, §9.1, immediately after Fig. 9.1].

The branch divisor on $Q$ has class $(4,4)=-2K_Q$. On blowing up a point of multiplicity $m$, the new anti-bicanonical divisor is the @{term:def:strict-transform} plus $(m-2)$ times the exceptional curve. At a double point this separates the branches. At the triple point it adds the exceptional curve, which meets the three @{term:def:strict-transform/strict-transforms} at distinct double points. Blowing up these three points separates all eight components.

:::

::: {.lemma #lem:coble-ruling-fibres title="Singular fibres of the two rulings"}

In either model of @lem:coble-eight-quadric-models, each ruling induces an [elliptic]{.other-sense} fibration on $X$ with four sections given by ramification points. Its singular @{term:def:base-scheme/fibres} are
$$
\begin{array}{c|l}
\text{branch model}&\text{Kodaira fibres}\\ \hline
\mathrm{(a)}&4I_0^*\\
\mathrm{(b)}&I_2^*+2I_0^*+2I_2 .
\end{array}
$$

:::

::: {.proof proves="lem:coble-ruling-fibres"}

Fix a ruling with [base]{.other-sense} coordinate $t$ and @{term:def:base-scheme/fibre} coordinate $x$. The generic @{term:def:base-scheme/fibre} is a double cover of the $x$-line branched at four rational points. Their preimages give the sections. In (a) the four points are constant. Each vertical branch line gives a ramified quadratic @{term:def:form-twist} of a smooth @{term:def:base-scheme/fibre}, hence an $I_0^*$ @{term:def:base-scheme/fibre} (see [@SS10, §5.4, (16)]). Away from the four vertical lines the family is smooth.

In (b) take the conic as the diagonal $x=t$, the triple point as $(\infty,\infty)$, and the other [horizontal]{.other-sense} lines as $x=0,1$. The other vertical lines are $t=a,b$, with $a,b$ distinct and outside $\{0,1,\infty\}$. The double cover has affine equation
$$
y^2=(t-a)(t-b)\,x(x-1)(x-t).
$$
The untwisted Legendre pencil has @{term:def:base-scheme/fibres} $I_2$ at $0,1$ and $I_2^*$ at $\infty$ [@SS10, §7.11]. The @{term:def:form-twist} ramifies only at $a,b$, turning those two smooth @{term:def:base-scheme/fibres} into $I_0^*$ @{term:def:base-scheme/fibres}. This gives the stated list for either ruling. It corrects the @{term:def:base-scheme/fibre} types printed after Fig. 9.1 in [@DK25, §9.1].

:::

::: {.lemma #lem:coble-grid-kummer-cover title="The Kummer cover of the eight lines"}

For every configuration (a), let $E$ and $F$ be the double covers of the two ruling @{term:def:base-scheme/bases} branched over their respective sets of four points. With a ramification point as origin on each curve, $X\cong\operatorname{Km}(E\times F)$. The deck @{term:def:endomorphism-monoid/involution} is induced by $(x,y)\mapsto(x,-y)$. Conversely, this @{term:def:endomorphism-monoid/involution} on every product Kummer surface gives configuration (a) on the quotient.

:::

::: {.proof proves="lem:coble-grid-kummer-cover"}

The quotient by the sign change on one factor contracts to the quadric [@KK01, §5, Case I, description of the involution before Lemma 5.1]. The branch construction gives this quotient for arbitrary $E$ and $F$ as follows. Each double cover has genus one by Riemann–Hurwitz, and its deck map is negation for the chosen origin. The quotient of $E\times F$ by independent sign changes is $Q$. The intermediate quotient by simultaneous negation is the double cover of $Q$ branched along the eight lines. Its sixteen nodes lie under the pairs of two-torsion points [@KK01, §1, construction of the Kummer surface, and §2, configuration of curves before Lemma 2.1].

Blow up the sixteen crossings on $Q$. Locally the double cover $z^2=uv$ then has normalization $w^2=s$ in the chart $v=us$, where $w=z/u$. It is smooth and branches along the @{term:def:strict-transform/strict-transforms}. This resolves the nodes and gives $\operatorname{Km}(E\times F)$ over $V$. Its branch divisor is the Coble boundary. Since $\Pic(V)$ is @{term:def:torsion-free-module/torsion-free}, $\OO_V(-K_V)$ is the unique square root of the boundary bundle. The cover is therefore the [canonical]{.other-sense} one of @prop:coble-k3-cover. The remaining sign change induces its deck map. Starting with two [elliptic]{.other-sense} curves and their quotients by negation gives the same eight lines and blowups.

:::

::: {.lemma #lem:coble-product-picard title="Picard and transcendental lattices of the product cover"}

In configuration (a), if $E$ and $F$ are non-isogenous, then $\Pic(X)=M$, $T_X\cong U(2)^{\perp2}$ and $\delta(M)=0$. For isogenous pairs, $M$ is a proper sublattice of $\Pic(X)$. In both cases the deck @{term:def:endomorphism-monoid/involution} fixes $M$ pointwise and acts by $-1$ on $T_X$.

:::

::: {.proof proves="lem:coble-product-picard"}

Put $A=E\times F$, and let $U$ be the @{term:def:lattice/lattice} spanned by the two factor classes. Both classes have square zero and their intersection is one. The correspondence theorem [@BL04, Thm. 11.5.1] identifies line bundles on $E\times F$ modulo @{term:def:pullback-square/pullbacks} from the factors with homomorphisms $E\to F$, using the origins to identify the curves with their Jacobians. Since $\Pic^0(A)=\Pic^0(E)\times\Pic^0(F)$, this gives
$$
\operatorname{NS}(A)/U\cong\operatorname{Hom}(E,F).
$$

For non-isogenous factors the quotient vanishes. By Künneth, $T_A=U^\perp$ is the tensor product of the two integral first cohomology @{term:def:group/groups}. Pairing symplectic @{term:def:based-module/bases} gives $T_A\cong U^{\perp2}$. The Kummer isometry [@Mor84, Prop. 4.3(i)] now gives $T_X\cong T_A(2)\cong U(2)^{\perp2}$, as in [@KK01, §1, Case I, display for $T_X$ before Lemma 1.1]. By @cor:primitive-complement-signature, $\Pic(X)$ has @{term:def:rank-of-free-module/rank} $18$, discriminant of absolute value $16$, and $\delta=0$. The sublattice $M$ has the same @{term:def:rank-of-free-module/rank} and discriminant by @prop:coble-k3-cover, so its @{term:def:index} is one.

For isogenous factors $\operatorname{Hom}(E,F)$ has positive @{term:def:rank-of-free-module/rank}. Thus $\rank\operatorname{NS}(A)>2$ and $\rank T_A<4$. The same Kummer isometry gives $\rank\Pic(X)>18$.

The deck @{term:def:endomorphism-monoid/involution} fixes all @{term:def:pullback-square/pullbacks} from $V$ and each ramification curve, hence fixes $M$ pointwise. On $A$ the map $(x,y)\mapsto(x,-y)$ acts by $-1$ on the tensor summand containing $T_A$. The Kummer isometry is induced by pushforward, so the action on $T_X$ is also $-1$. If $F=E$, the diagonal and the anti-diagonal give distinct smooth rational curves on $X$ that the @{term:def:endomorphism-monoid/involution} exchanges. Their classes are distinct because a $(-2)$-curve has negative self-intersection and meets any other @{term:def:irreducible-closed-subset/irreducible} curve nonnegatively.

:::

::: {.theorem #thm:coble-eight-components title="The two components with eight boundary curves"}

The eight-line configuration gives a general member of the component $(18,4,0)$, and the six lines and conic give a general member of $(18,4,1)$. In the first component the general [canonical]{.other-sense} cover, with its deck @{term:def:endomorphism-monoid/involution}, is the product Kummer surface of @lem:coble-grid-kummer-cover.

:::

::: {.proof proves="thm:coble-eight-components"}

Dolgachev and Kondō distinguish the two components by their discriminant forms [@DK25, §9.1, after Fig. 9.1]. In (b) the blowups exhibit a @{term:def:lattice-discriminant-class/discriminant-class} with half-integral square. Choose a vertical and a [horizontal]{.other-sense} branch line away from the triple point. These two lines and the conic meet pairwise in three distinct double points. Let $D$ be the sum of the exceptional curves over those points on $V$. Then $D^2=-3$, and $D$ meets each of the three chosen boundary curves twice and every other boundary curve zero times. Thus $f^*D/2$ pairs integrally with both $f^*\Pic(V)$ and the ramification curves: for a @{term:def:coble-boundary-component/boundary-component} $C_i$ the latter pairing is $D\cdot C_i/2$. These classes generate $M$. Consequently $f^*D/2\in M^\#$ has square $-3/2$, proving $\delta(M)=1$.

In (a) the four points in either ruling can vary independently, so one may choose non-isogenous factors. Then @lem:coble-product-picard gives $\delta(M)=0$. This value holds for every grid: in the ruling and exceptional @{term:def:based-module} of $\Pic(V)$ the boundary classes are the ruling classes minus the four exceptional classes on each line. Thus the @{term:def:lattice/lattice} generated by the @{term:def:pullback-square/pullbacks} and the half-pullbacks of these boundary classes has the same @{term:def:coxeter-gram-form} for every choice of the two quadruples. By @lem:coble-eight-quadric-models the two constructions give general members, and [@DK25, §9.1] gives exactly two @{term:def:irreducible-closed-subset/irreducible} components. The computed values of $\delta(M)$ distinguish them.

:::

::: {.corollary #cor:coble-eight-picard-presentations title="Picard lattices and fibre root lattices"}

For very general members of (a) and (b), respectively, the Picard @{term:def:lattice/lattices} in @tbl-coble-lattices also admit the presentations of [@DK25, §9.1]
$$
U\perp D_8^{\perp2},\qquad U\perp E_7^{\perp2}\perp A_1^{\perp2}.
$$
In (a) the table presents the same @{term:def:lattice/lattice} as $\mathrm{II}_{1,1}(2)\oplus D_8\oplus E_8$, and the root @{term:def:lattice/lattice} of each singular @{term:def:base-scheme/fibre} of either ruling is $D_4$. The @{term:def:base-scheme/fibre} types of (b) are the distinct configurations in @lem:coble-ruling-fibres.

:::

::: {.proof proves="cor:coble-eight-picard-presentations"}

Both @{term:def:lattice/lattices} displayed in [@DK25, §9.1] have @{term:def:signature} $(1,17)$ and @{term:def:metric-dual/discriminant-group} $(\bZ/2)^4$, with integral discriminant values for $D_8$ and a half-integral value on $A_1^\#/A_1$. By @thm:coble-eight-components and @thm:two-elementary-classification these invariants determine the two Picard @{term:def:lattice/lattices}. By @lem:coble-ruling-fibres each singular @{term:def:base-scheme/fibre} in (a) is $I_0^*$, with root @{term:def:lattice/lattice} $D_4$.

:::
