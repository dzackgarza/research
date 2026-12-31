# Cusp Diagrams

::: {#fig-nikulin-table .figure}
\begin{tikzpicture}[x=0.6cm, y=0.6cm]
\pic {object=nikulin/two-elementary-table};
\end{tikzpicture}

Nikulin's table of @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattices}. @{term:def:coxeter-vinberg-diagram/initial-white} nodes are $\delta=0$, @{term:def:coxeter-vinberg-diagram/black} are $\delta=1$, double circled are $\delta = 0,1$.
:::

## Mirror moves {#sec-mirror-moves}

The @{term:def:mirror-move} algorithm of [@AE22, Thm. 5.10], applied to the $2$-elementary @{term:def:lattice/lattice} $S_\Co = (11, 11, 1)_1$, gives the 0-cusps and 1-cusps of $F^{\mathrm{un}}_\Co$ in @fig-mirror-moves-coble.

::: {#fig-mirror-moves-coble .figure}
\begin{tikzpicture}
\pic[mirror targets=all] {object=mirror-moves/coble};
\end{tikzpicture}

Blue (resp. red) indicate @{term:def:lattice/lattices} which are valid (resp. invalid) @{term:def:mirror-move/targets} of @{term:def:mirror-move/mirror-moves}.
:::

By @thm:unpolarized-cusps there is one $\Orth^+(T_\Co)$-orbit of $0$-cusps, [represented]{.other-sense} by an @{term:def:isotropic-subspace/isotropic-vector} $v_0$ with

$$
v_0^{\perp T_{\Co}}/\generators{v_0} \cong (9,9,1)_1 \cong \generators{2} \oplus E_{8}(2).
$

The @{term:def:group/group} $\widetilde\Orth^+(T_\Co)$ has $527$ @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} (@lem:stable-orthogonal-not-transitive), one for each nonzero @{term:def:descent-class/isotropic-class} of $A_{T_\Co}$ (@thm:coble-zero-cusp-count(2)), the @{term:def:injective-map/fibre} over one class being a single @{term:def:group-orbit/orbit} (@thm:coble-integral-lifting-fibre(2)), and the @{term:def:discriminant-rep/discriminant-kernel} has $527$ as well.

By @cor:coble-integral-incidence-rows(2) there is a single
$\Orth^+(T_\Co)$-orbit of flags. Thus the
@{term:def:group-orbit/stabilizer} of $\ZZ v_0$ acts transitively on the
@{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}
planes containing it. Choose such a plane $J=\generators{v_0,v_1}$.
Then

$$
J^{\perp T_{\Co}}/J \cong (7,7,1)_0 \cong A_1^{\oplus 7}.
$$

The second @{term:def:mirror-move} uses the class of $v_1$ in $v_0^{\perp T_{\Co}}/\generators{v_0}$.
In the diagrammatic language of [@AE22, Fig. 1, Thm. 5.10], this corresponds to a composite of two @{term:def:two-elementary-isotropic-types/even-ordinary} @{term:def:mirror-move/mirror-moves}, with $H = U(2)$, summarized in the following @{term:def:mirror-move} diagram:

::: {#fig-mirror-moves-coble-simplified .figure}
\begin{tikzpicture}
\pic {object=mirror-moves/coble};
\end{tikzpicture}

The @{term:def:mirror-move/mirror-moves} for $S_{\Co} = (11,11,1)_1$.
:::

The $0$-cusp $v_0$ corresponds to a Type $\rm{III}$ boundary, and the $1$-cusp $J$ to a Type $\rm{II}$ boundary.

## A representative flag and its images

Use the coordinates of @lem:primitive_embedding_eta and the @{term:def:primitive-embedding}
$(h,x,y)\mapsto(e+f,x,y,y)$ of @lem:sequence_of_embeddings.
This is the marking obtained by changing the sign on the second
$E_8$ summand in @thm:chain-matrices(3). With the Bourbaki numbering
$\alpha_1\cdot\alpha_2=0$ and $\alpha_1\cdot\alpha_3=2$ in $E_8(2)$.
Set
$$
v_0=e',\qquad v_1=2h+\alpha_1+\alpha_2,\qquad
J=\generators{v_0,v_1}.
$$
Here $v_0^2=v_0\cdot v_1=0$ and $v_1^2=4\cdot2-4-4=0$.
Projection onto the $e'$ and $\alpha_1$ coordinates identifies $J$ with
$\ZZ^2$, so $J$ is @{term:def:saturation/primitive}.
This gives a representative of the flag @{term:def:group-orbit/orbit}
of @cor:coble-integral-incidence-rows(2) (see also [@AE22, Prop. 5.5]).
The pairings $v_0\cdot f'=v_1\cdot\alpha_3=2$ and
$T_\Co\cong \latI_{2,9}(2)$ give
$$
\divisibility_{T_\Co}(v_0,v_1)
\definedas \qty{\divisibility_{T_\Co}(v_0),\divisibility_{T_\Co}(v_1)}
=(2,2).
$$

::: {.example #ex:coble-cusp-divisibilities title="Divisibilities of $v_0$ and $v_1$"}

| @{term:def:lattice/initial-lattice} | @{term:def:codomain-of-a-map/initial-image} of $v_0$ | @{term:def:codomain-of-a-map/initial-image} of $v_1$ | @{term:def:lattice-divisibility/initial-divisibility} |
| :-------- | :------------- | :----------------------------------------------------------------- | :----------- |
| $T_{\Co}$ | $e'$ | $2h + \alpha_1 + \alpha_2$ | $(2, 2)$ |
| $\ten$ | $e'$ | $2e + 2f + \alpha_1 + \alpha_2$ | $(2, 2)$ |
| $\tdp$ | $e'$ | $2e + 2f + \alpha_1 + \tilde\alpha_1 + \alpha_2 + \tilde \alpha_2$ | $(2, 1)$ |

: @{term:def:codomain-of-a-map/initial-images} of the @{term:def:isotropic-subspace/isotropic-vectors} of $T_{\Co}$ and their divisibilities. {#tbl-coble-cusp-divisibilities}

In $\ten$ the pairings of $e'$ with $f'$ and of
$2e+2f+\alpha_1+\alpha_2$ with $e$ are both two.
All pairings of either vector with $\ten$ belong to $2\bZ$, since
$U(2)\oplus E_8(2)$ has form divisible by two and both $U$ coordinates
are multiples of two.

In $\tdp$ the @{term:def:codomain-of-a-map/image} of $v_0$ is $e'\in U(2)$ and $e'f' = 2$, so $\divisibility_{\tdp}(v_0) = 2$. Since $v_1\alpha_3 = 1$, $\divisibility_{\tdp}(v_1) = 1$.
:::

## The reflection chamber and its semifan

::: {.theorem #thm:coble-cusp-chamber title="The reflection chamber at the one $0$-cusp of $F^{\mathrm{un}}_\Co$"}
Let $v_0$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of $T_\Co$, $\bar T = v_0^{\perp}/\langle v_0\rangle\cong(9,9,1)_1 = \generators{2}\oplus E_8(2)$ its boundary @{term:def:lattice/lattice}, and $W^{(2,4)}(\bar T)$ the @{term:def:reflection/reflection-group} of $\bar T$, generated by the @{term:def:reflection-in-a-vector/reflections} in all $(-2)$- and $(-4)$-roots ([@AN06, List of Notations and Thm. 3.1]). Then $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth(T_\Co)$ (@def:gamma-co-groups) has one $0$-cusp (@thm:unpolarized-cusps, in the $\Orth(T_\Co)$ case), and at it the chamber of $W^{(2,4)}(\bar T)$ is the simplex with nine @{term:not:coxeter-polytope-faces/walls} whose adjacencies are

| @{term:not:coxeter-polytope-faces} | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adjacent | 3 | 4 | 1, 4 | 3, 2, 5 | 4, 6 | 5, 7 | 6, 8 | 7, 9 | 8 |

with every bond of label $3$ except $8-9$, of label $4$. It is the chamber $\mathcal M^{(2,4)}$ of [@AN06, Table 1], entry $N = 10$, that is $(r,a,\delta) = (9,9,1)$ with $k = 0$, $g = 2$ and $l(H) = 0$; the [source]{.other-sense}'s convention is that a @{term:not:reflection-groups-sign-convention} of @{term:def:rank-of-free-module/rank} $r$ has @{term:def:signature} $(1, r-1)$, here $(1,8)$, with roots of square $-2$ and $-4$, which is this volume's convention. Its normalized Coxeter Gram matrix lies over $\QQ[\sqrt2]$ (the integral lattice-root Gram matrix is a separate matrix), it has $8$ finite vertices and one ideal vertex, and its $f$-vector is $(9,36,84,126,126,84,36,9,1)$.
:::

::: {.proof proves="thm:coble-cusp-chamber"}
The single cusp and its boundary @{term:def:lattice/lattice} follow from @thm:unpolarized-cusps.
Apply [@AN06, Theorem 3.1 and Table 1, entry 10] to that @{term:def:lattice/lattice} with invariants $(9,9,1)$.
The [source]{.other-sense}'s diagram and this @{term:not:coxeter-polytope-faces} list agree node by node, under
$$
1\mapsto v_1,\quad 3\mapsto v_2,\quad 4\mapsto v_3,\quad 2\mapsto v_9,\quad 5\mapsto v_4,\quad 6\mapsto v_5,\quad 7\mapsto v_6,\quad 8\mapsto v_7,\quad 9\mapsto v_8,
$$
where $v_1-\cdots-v_8$ is the [source]{.other-sense}'s chain, $v_9$ its node below $v_3$, $v_7-v_8$ its double bond, and $v_8$ its open vertex. The nine one-node deletions are the diagrams of the nine vertices. Eight are @{term:def:elliptic-subdiagram/elliptic} and one is @{term:def:elliptic-subdiagram/parabolic}. The latter has underlying affine @{term:def:coxeter-diagram} $\wt B_7$, with long-root squares $-4$ and short-root squares $-2$; write $\wt B_7(2)$ for this form-doubled integral root configuration. It gives the unique ideal vertex of the fundamental chamber and the adjacent $1$-cusp. The diagram has no nontrivial automorphism. An ideal vertex is the intersection of eight @{term:not:coxeter-polytope-faces/walls}, not a @{term:def:facet-maximal-face/facet}.

Here is the integral calculation, with indices separate from the printed @{term:not:coxeter-polytope-faces} numbers above. Use
$$
K=\ZZ H_0\oplus\bigoplus_{i=1}^8\ZZ E_i,
\qquad H_0^2=2,\quad E_i^2=-2,
$$
with all distinct @{term:def:based-module} vectors @{term:def:orthogonal-complement/orthogonal}. It has invariants $(9,9,1)_1$, so $K\cong\bar T$ by @thm:two-elementary-classification. Put
$$
r_0=H_0-E_1-E_2-E_3,\qquad
r_i=E_i-E_{i+1}\ (1\le i\le7),\qquad r_8=E_8.
$$
These roots are an integral @{term:def:based-module}: successively recover $E_8,E_7,\ldots,E_1$, and then $H_0$. The roots $r_0,\ldots,r_7$ have square $-4$ and $r_8$ has square $-2$. Their nonzero off-diagonal pairings are $r_0\cdot r_3=2$ and $r_i\cdot r_{i+1}=2$ for $1\le i\le7$. Thus their ordered @{term:not:coxeter-polytope-faces} numbers are
$$
(r_0,r_1,r_2,r_3,r_4,r_5,r_6,r_7,r_8)
\longleftrightarrow(2,1,3,4,5,6,7,8,9),
$$
which recovers exactly the displayed diagram and its double bond.

The rays obtained by deleting $r_j$ are generated by
$$
u_0=H_0,\qquad u_1=H_0-E_1,\qquad
u_2=2H_0-E_1-E_2,\qquad
u_j=3H_0-\sum_{i=1}^jE_i\quad(3\le j\le8).
$$
Direct substitution gives
$$
u_j\cdot r_i=2\delta_{ij},\qquad
(u_0^2,u_1^2,\ldots,u_8^2)=(2,0,4,12,10,8,6,4,2).
$$
Since the $r_i$ form a @{term:def:based-module}, the @{term:def:closed-subset/closed} chamber @{term:def:closed-cone/cone} is precisely the nonnegative span of the $u_j$; all these vectors lie in the closure of the same positive-cone component. Consequently $u_1$ is its only @{term:def:isotropic-subspace/isotropic} generating ray and the other eight rays project to finite vertices. The retained roots satisfy
$$
u_1=r_0+r_2+2(r_3+r_4+r_5+r_6+r_7+r_8).
$$
Moreover $u_1^\perp/\ZZ u_1$ has @{term:def:based-module} the @{term:def:codomain-of-a-map/images} of $E_2,\ldots,E_8$, with Gram matrix $-2I_7$, so it is $A_1^{\oplus7}$. Modulo $u_1$, the retained roots are
$$
-E_2-E_3,\quad E_2-E_3,\quad E_3-E_4,\ldots,E_7-E_8,\quad E_8.
$$
These are the affine $B_7$ roots with the squared [lengths]{.other-sense} just specified, proving the precise $\wt B_7(2)$ identification and its integral scaling. The unique ideal ray gives one @{term:def:group-orbit/orbit} under $W^{(2,4)}(K)$ and hence under any larger @{term:def:group/group} preserving this chamber tessellation; this does not identify the @{term:def:group-orbit/orbits} for a smaller cusp @{term:def:codomain-of-a-map/image}.

Normalizing the roots gives successive nonzero off-diagonal entries of absolute value $1/2$ and $1/\sqrt2$ for the single and double bonds.
The diagram has a unique trivalent node and three branches of different [lengths]{.other-sense}, so every automorphism fixes every node.
An eight-dimensional simplex has $\binom{9}{j+1}$ faces of dimension $j$, giving the stated vector.
:::

::: {.proof proves="thm:coble-cusp-chamber" title="The chamber diagram and its automorphisms"}
The boundary @{term:def:lattice/lattice} is $v_0^{\perp}/\generators{v_0}\cong(9,9,1)_1\cong\generators{2}\oplus E_8(2)$, of @{term:def:signature} $(1,8)$. By [@AN06, Thm. 3.1; @AN06, Table 1], the fundamental chamber $\mathcal M^{(2,4)}$ of $W^{(2,4)}(S)$ for the $2$-elementary @{term:def:even-lattice/even} @{term:not:reflection-groups-sign-convention} of invariants $(9,9,1)$ is the diagram printed in row $N = 10$ of that table, p. 52: a chain $v_1-\cdots-v_8$ with the single double bond $v_7-v_8$, one further node $v_9$ attached to $v_3$, and $v_8$ drawn open, with $k = 0$ and $l(H) = 0$. Reading its bonds off gives the @{term:not:coxeter-polytope-faces} list displayed in the statement, which is the bond list of the recorded input `computations/coxiter/9-9-1_1.coxiter`; the two agree. Its transcript `computations/coxiter/logs/9-9-1_1.txt` reports nine vertices, the Gram field $\QQ[\sqrt2]$, the $f$-vector $(9,36,84,126,126,84,36,9,1)$ and one vertex at infinity, all consistent with that entry.

The automorphism claim is immediate from the bond list: the single label-$4$ bond pins its endpoints, the arm $4-2$ has [length]{.other-sense} one and the arm $1-3$ [length]{.other-sense} two, so the branch node, the two short arms and the long arm are each determined, and every node is fixed.
:::

::: {.example #ex:coble-cusp-parabolic title="The maximal parabolic subdiagram at $v_0$"}

The @{term:def:coxeter-diagram} $G_{(9,9,1)_1}$ of $v_0^{\perp T_\Co}/\generators{v_0}\cong\generators{2}\oplus E_8(2)$ (@fig-coble-coxeter-diagrams) has exactly one @{term:def:parabolic-subdiagram}, of type $\wB_7(2)$ (@fig-coble-cusp-9-9-1-parabolics).
It is the diagram at the unique ideal vertex computed in @thm:coble-cusp-chamber. The transitivity on incident flags is @cor:coble-integral-incidence-rows(2).
:::

::: {.theorem #thm:coble-coxeter-semifan title="The Coxeter semifan at the one $0$-cusp of $F^{\mathrm{un}}_\Co$"}
Let $G$ be the nine-node chamber diagram of @thm:coble-cusp-chamber at the one $0$-cusp of $F^{\mathrm{un}}_\Co$ and $W = W^{(2,4)}(\bar T)$ its @{term:def:reflection-group}. Then:

1. the @{term:def:coxeter-semifan} $\F^{\cox}$ of [@AEGS25, Def. 5.1] --- support $C_\QQ$, @{term:def:maximal-cone-of-fan/maximal-cones} the chambers of $W$ --- is a fan, the chamber having finite volume;
2. its Type II rays are the $W$-translates of the single ideal ray in the @{term:def:tits-cone}. The corresponding @{term:def:parabolic-subdiagram} is the unique affine one-node deletion, of type $\wt B_7(2)$ in the integral scaling specified above; the other eight deletions are @{term:def:elliptic-subdiagram/elliptic}. The ideal vertex is the projectivization of that ray, the intersection of eight chamber @{term:not:coxeter-polytope-faces/walls}. Its adjacent $1$-cusp has boundary @{term:def:lattice/lattice} $(7,7,1)_0=A_1^{\oplus7}$ (`computations/reports/one_cusp_plane_quotient.py` and its transcript);
3. its Type III @{term:def:closed-cone/cones} are the $W$-translates of the chamber faces $\bigcap_{j\in S}\alpha_j^\perp\cap C$ for @{term:def:elliptic-subdiagram/elliptic-subdiagrams} $S\subseteq\{1,\ldots,9\}$. A face with $|S|=k$ has @{term:def:closed-cone/cone} dimension $9-k$, hence @{term:def:projective-module/projective} dimension $8-k$; the empty @{term:def:coxeter-subdiagram} gives the full chamber. All subsets of size at most seven are @{term:def:elliptic-subdiagram/elliptic}, eight of the nine subsets of size eight are @{term:def:elliptic-subdiagram/elliptic}, and the remaining one is the @{term:def:elliptic-subdiagram/parabolic} diagram of (2). Thus the @{term:def:tits-cone} has exactly
$$
1+9+36+84+126+126+84+36+8=510
$$
Type III faces. These give the $510$ $W$-orbits of Type III @{term:def:closed-cone/cones}.

For a specified relevant/irrelevant partition, the generalized Coxeter construction has @{term:def:maximal-cone-of-fan/maximal-cones} $C_{\mathrm{gen}}=\bigcup_{h\in W_{\mathrm{irr}}}hC$ and their translates, with their actual faces. An original Coxeter face maps to the smallest generalized face containing its relative interior; other faces need not remain unchanged after a @{term:not:coxeter-polytope-faces} is removed (@def:generalized-coxeter-semifan). The relevance partition in [@AEGS25, §5.2, p. 610] is proved from the actual Enriques/K3 ramification divisor. For the direct Coble stable-pair problem, construct its relative divisor and families and compare them with these @{term:def:hsd-arithmetic-subgroup/arithmetic} restrictions as in @qst:coble-stable-pair and @qst:ksba_semitoroidal_comparison_residual. The geometric @{term:not:coxeter-polytope-faces}/@{term:def:semitoroidal-compactification/semifan} [comparison]{.other-sense} is research#768, using #669 and #740.
:::

::: {.proof proves="thm:coble-coxeter-semifan"}
(1) is [@AEGS25, Def. 5.1], read with @thm:coble-cusp-chamber. The criterion stated there for the @{term:def:semitoroidal-compactification/semifan} to be a fan is that the Coxeter polyhedron $P$ have finite volume, equivalently that $W$ have finite @{term:def:index} in $\Orth(\Lambda)$; the chamber here is a simplex of finite volume with one ideal vertex, its $f$-vector being $(9,36,84,126,126,84,36,9,1)$ and its transcript reporting one vertex at infinity.

(2) Type II rays are @{term:def:isotropic-subspace/isotropic} rays on the rational boundary of the @{term:not:reflection-groups-sign-convention/positive-cone}. A vertex is ideal exactly when the diagram of the @{term:not:coxeter-polytope-faces/walls} through it is @{term:def:elliptic-subdiagram/parabolic}; a finite vertex has an @{term:def:elliptic-subdiagram/elliptic} diagram. The vectors $u_j$ in @thm:coble-cusp-chamber prove directly that exactly one of the nine one-node deletions is @{term:def:elliptic-subdiagram/parabolic}. The retained integral roots and the quotient by $\ZZ u_1$ identify its affine configuration as $\wt B_7(2)$ and its quotient @{term:def:lattice/lattice} as $A_1^{\oplus7}$. This agrees with the cited integral plane-quotient calculation. The @{term:def:weyl-chamber} theorem gives all other Type II rays as translates of this ray; uniqueness is a statement about the ray in the fundamental chamber and the resulting $W$-orbit.

For the last clause: the adjacent $1$-cusp has boundary @{term:def:lattice/lattice} $(7,7,1)_0 = A_1^{\oplus 7}$, and the @{term:def:parabolic-subdiagram} selected by the ideal vertex of the chamber at $v_0$ is affine; @thm:coble-cusp-chamber identifies it as the unique eight-node deletion, of type $\wt B_7(2)$.

(3) The nine @{term:not:coxeter-polytope-faces} normals are linearly independent, so imposing the $k$ equations indexed by $S$ leaves a @{term:def:closed-cone/cone} face of dimension $9-k$. In a finite-volume simplex with just one ideal vertex, every positive-dimensional @{term:def:projective-variety/projective} face meets @{term:def:hyperbolic-model/hyperbolic} space, and its normal diagram is @{term:def:elliptic-subdiagram/elliptic}. At @{term:def:projective-module/projective} dimension zero the eight finite vertices are @{term:def:elliptic-subdiagram/elliptic} and the ideal vertex is @{term:def:elliptic-subdiagram/parabolic}. This gives the binomial count displayed above. Every Weyl @{term:def:group-orbit/orbit} meets the @{term:def:closed-subset/closed} chamber in exactly one point; applying this to relative interiors of the faces shows that distinct chamber faces represent distinct $W$-orbits of @{term:def:closed-cone/cones}.
:::

::: {.remark #rmk:reflection-data-synthesis title="Chambers and semitoroidal boundary strata"}
At a fixed $0$-cusp, the boundary strata of a @{term:def:semitoroidal-compactification} correspond to the @{term:def:group-orbit/orbits} of @{term:def:closed-cone/cones} of its admissible @{term:def:semitoroidal-compactification/semifan} under the cusp @{term:def:group-orbit/stabilizer} (see [@AE23, Theorem 5.13]). For a @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan}, these @{term:def:closed-cone/cones} depend on the relevance partition as well as on the @{term:def:reflection-in-a-vector/reflection} chamber. The cusp @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} for the Coble and Enriques quotients are given in @sec-reflection-data-and-replacements.
:::

## The boundary and ampleness of the Coble pair

::: {.proposition #prop:coble-pair-boundary title="The boundary of the Coble pair, derived from the degree-$2$ construction"}
Let $S$ be an @{term:def:unnodal-coble-point-set/unnodal} @{term:def:coble-surface} over $\CC$ with a single smooth rational anti-bicanonical curve $\mathfrak c$ and a @{term:def:coble-polarization-classes} $h=[F_1+F_2]$ as in @rmk:d2-degree-two-vs-DK13. Let $\varphi_h\colon S\to D\subset\PP^4$ be the map given by $\abs{2h}$ onto a $4$-nodal quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} $D$, let $\sigma$ be its deck transformation, and let $W$ be the fixed curve of $\sigma$. Then:

1. the fixed locus of $\sigma$ is the smooth curve $W$ of genus $4$ together with three isolated points, so $W$ is the ramification divisor on the finite part of $\varphi_h$ and the isolated points contribute no component; $\mathfrak c$ maps to a singular point $q$ of $D$, $W$ meets $\mathfrak c$ in two points, and the @{term:def:codomain-of-a-map/image} $\bar W\subset D$ has [arithmetic]{.other-sense} genus $5$ with a double point at $q$ and is a @{term:def:complete-intersection-variety} of a net of quadrics [@DK13, §8, opening paragraph, p. 522];
2. $K_S\sim_\QQ -\tfrac12\mathfrak c$, since $\mathfrak c\in\abs{-2K_S}$, so $K_S+\tfrac12\mathfrak c\equiv0$; and $\mathfrak c^2 = -4$ gives $K_S^2 = -1$, so $K_S$ is not numerically trivial. On the standard model $S = \Bl_{p_1,\dots,p_{10}}\PP^2$, where $\mathfrak c = 6H-2\sum_iE_i$ and $K_S = -3H+\sum_iE_i$, every exceptional curve has $K_S\cdot E_i = -1$ and $\mathfrak c\cdot E_i = 2$;
3. consequently $(S,\eps W)$ is not a KSBA pair for any small $\eps>0$: $(K_S+\eps W)\cdot E_i = -1+\eps(W\cdot E_i) < 0$ for $\eps\ll1$;
4. the boundary must carry $\mathfrak c$ with the coefficient that makes the pair numerically Calabi--Yau: for $0<\eps\le\tfrac12$,
$$
\Delta \definedas \tfrac12\mathfrak c + \eps W, \qquad K_S+\Delta \equiv \eps W,
$$
and $(S,\Delta)$ is lc (hence slc): the two smooth curves form a simple normal crossings divisor, and their coefficients are at most one;
5. hence $(S,\tfrac12\mathfrak c+\eps W)$ is a KSBA pair with $0<\eps\le\tfrac12$ exactly when $W$ is @{term:def:ample-line-bundle}.
:::


::: {.proof proves="prop:coble-pair-boundary"}

(1) Blow up the node $q=\varphi_h(\mathfrak c)$ of $D$. The map factors through a finite double cover of this partial resolution, and the @{term:def:codomain-of-a-map/inverse-image} of its exceptional $(-2)$-curve is $\mathfrak c$ [@CD12, Lemma 3.10 and proof of Theorem 3.5]. The branch curve is the smooth genus-four @{term:def:strict-transform} of a quadric section through $q$. The three remaining nodes each have a single isolated fixed point over them [@DK25, §9.6, discussion following Theorem 9.6.1]. The smooth branch lifts to $W$ and the isolated points have codimension two, so $W$ gives the ramification divisor of the finite map.

The map of $\mathfrak c$ to the exceptional curve is a double cover of rational curves. Hurwitz gives two distinct ramification points in @{term:def:characteristic-of-field/characteristic} zero. These are the intersections with $W$. The two tangent directions at each point have opposite eigenvalues under $\sigma$, hence are transverse. On contracting the exceptional curve on the @{term:def:codomain-of-a-map/target}, the two transverse branches give a double point of $\bar W$ at $q$. The surface $D$ is the intersection of two quadrics [@CD12, discussion following Lemma 3.10], so the quadric section $\bar W$ is of type $(2,2,2)$ in $\PP^4$. Its dualizing sheaf is $\mathcal O_{\bar W}(1)$ of @{term:def:degree-line-bundle-curve/degree} eight, giving $p_a(\bar W)=5$.

(2) Since $\mathfrak c\in\abs{-2K_S}$, one has $K_S+\tfrac12\mathfrak c\sim_\QQ0$. Since $\mathfrak c$ is smooth rational, $-2=(K_S+\mathfrak c)\cdot\mathfrak c=\mathfrak c^2/2$. Thus $4K_S^2=\mathfrak c^2=-4$. On the blow-up of $\PP^2$ at the ten nodes of a rational sextic, $\mathfrak c$ is the @{term:def:strict-transform/proper-transform} $6H-2\sum_iE_i$ and $K_S = -3H+\sum_iE_i$, so $K_S\cdot E_i = -1$ and $\mathfrak c\cdot E_i = 2$.

(3) is immediate from (2): $(K_S+\eps W)\cdot E_i = -1+\eps(W\cdot E_i)$, and $W\cdot E_i\ge0$ because $E_i$ and $W$ are distinct @{term:def:irreducible-closed-subset/irreducible} curves; the value is negative for $\eps$ small enough, so $K_S+\eps W$ is not @{term:def:nef-cone/nef} and in particular not @{term:def:ample-line-bundle}.

(4) adds the two classes: $K_S+\tfrac12\mathfrak c+\eps W\equiv\eps W$ by (2). For log canonicity, the unique curve $\mathfrak c\in|-2K_S|$ is preserved by the @{term:def:endomorphism-monoid/involution} and is not fixed pointwise, since its fixed curve is $W$. Uniqueness follows from $\mathfrak c^2=-4$: any effective member must contain $\mathfrak c$ and its residual effective divisor has trivial class, hence is zero. The transversality in (1) gives simple normal crossings. The pair with coefficients in $[0,1]$ is log @{term:def:mmp-singularities/canonical} by the simple normal crossings criterion, hence slc.

(5) is the definition of a KSBA pair: slc with $K+\Delta$ @{term:def:ample-line-bundle}, and $K_S+\Delta\equiv\eps W$ is @{term:def:ample-line-bundle} exactly when $W$ is.
:::

::: {.proposition #prop:coble-pair-class title="The class of the fixed curve, and what Nakai--Moishezon gives for it"}
With $S$, $h$, $\varphi_h\colon S\to D\subset\PP^4$, $W$ and $\mathfrak c$ as in @prop:coble-pair-boundary, and $\varphi_h^*\mathcal O_D(1) = 2h$:

1. $W \equiv K_S + 2h$. Consequently $W^2 = 7$, $K_S\cdot W = -1$, $W\cdot\mathfrak c = 2$, and $2g(W)-2 = W^2 + K_S\cdot W = 6$, that is $g(W) = 4$ [@DK13, §8, p. 522];
2. $W^2 = 7 > 0$ and $W\cdot\mathfrak c = 2 > 0$;
3. the branch curve $B=\bar W\subset D$ is a Cartier divisor in $|\mathcal O_D(2)|$, and $\varphi_h^*B=2W+\mathfrak c$. For every @{term:def:irreducible-closed-subset/irreducible} curve $C\neq\mathfrak c$, the projection formula therefore gives
$$
W\cdot C=2(h\cdot C)-\tfrac12(\mathfrak c\cdot C)=\tfrac12\qty{\deg(\varphi_h|_C)(B\cdot\varphi_h(C))-\mathfrak c\cdot C}.
$$

:::

::: {.proof proves="prop:coble-pair-class"}

(1) On $S\smallsetminus\mathfrak c$, Hurwitz in codimension one gives $K_S\sim\varphi_h^*K_D+W$ by @prop:coble-pair-boundary(1). The @{term:def:complete-intersection-variety} of two quadrics in $\PP^4$ has $\omega_D=\mathcal O_D(-1)$. Thus $W-K_S-2h$ is trivial away from $\mathfrak c$, so
$$
W\sim K_S+2h+m\mathfrak c
$$
for some integer $m$. Intersect with $\mathfrak c$. By @prop:coble-pair-boundary(1)--(2), $W\cdot\mathfrak c=K_S\cdot\mathfrak c=2$. Since $h\cdot\mathfrak c=0$ and $\mathfrak c^2=-4$, this gives $2=2-4m$, hence $m=0$.

Now $h\cdot K_S=0$ and $h^2=2$ by @def:coble-polarization-classes. Consequently
$$
W^2=-1+4\cdot2=7,\qquad K_S\cdot W=-1,\qquad
\mathfrak c\cdot W=-2K_S\cdot W=2.
$$
By @{term:not:divisor-adjunction/adjunction}, $2g(W)-2=7-1=6$, as in @prop:coble-pair-boundary(1).

(2) Both @{term:def:intersection-number-divisor-curve/intersection-numbers} are positive by (1).

(3) The description of $\bar W$ in @prop:coble-pair-boundary(1) gives $B\in|\mathcal O_D(2)|$. Away from $\mathfrak c$ the finite map is ramified to order two along $W$, so its Cartier @{term:def:pullback-of-divisor/pullback} is $2W+m\mathfrak c$ for an integer $m$. Intersect with $\mathfrak c$: the projection formula gives zero because $\mathfrak c$ is contracted, while $(2W+m\mathfrak c)\cdot\mathfrak c=4-4m$ by (1). Hence $m=1$. Intersecting the @{term:def:pullback-of-divisor/pullback} with any noncontracted $C$ gives the stated equality; the other expression follows from (1).
:::

The [strict]{.other-sense} positivity of $W\cdot C$ on the resolution is proved in @thm:coble-pair-ksba.

::: {.proposition #prop:coble-negative-curves title="The curves of negative square on an unnodal Coble surface, and $W$ on each"}
Keep $S,h,\mathfrak c,W$ as in @prop:coble-pair-class. Then $\Pic(S) = E\perp\ZZ K_S$ with $E = K_S^{\perp}\cong\II_{1,9}$ @{term:def:even-bilinear-form/even} unimodular. Let $C$ be an @{term:def:irreducible-closed-subset/irreducible} curve with $C^2<0$. Write $C = x + mK_S$ with $x\in E$ and $m = -K_S\cdot C$, so that $\mathfrak c\cdot C = 2m$ and $W\cdot C = 2\,(h\cdot x) - m$. Then:

1. @{term:not:divisor-adjunction/adjunction} gives $p_a(C) = 1 + \tfrac12(C^2 - m)$, so $C^2 \ge m-2$; with $C^2<0$ this forces $m\le1$;
2. $m\le-1$: then $W\cdot C = 2(h\cdot x) + \abs{m} \ge 1$;
3. $m = 0$: then $C^2 = -2$ and $p_a(C) = 0$, that is $C$ is a $(-2)$-curve, and there is none;
4. $m = 1$: then $C^2 = -1$ and $p_a(C) = 0$, that is $C$ is a $(-1)$-curve, $x^2 = 0$, and $h\cdot C = h\cdot x \ge 1$; so $W\cdot C = 2(h\cdot C)-1 \ge 1$.

Consequently $W\cdot C>0$ for every @{term:def:irreducible-closed-subset/irreducible} curve of negative square.
:::

::: {.proof proves="prop:coble-negative-curves"}
(1) @{term:not:divisor-adjunction/initial-adjunction} on the smooth surface $S$ gives $2p_a(C)-2 = C^2 + K_S\cdot C = C^2 - m$, so $p_a(C) = 1 + \tfrac12(C^2-m)$, which is a non-negative integer; hence $C^2 \ge m-2$, and $C^2<0$ gives $m < 2$.

(2) is the formula $W\cdot C = 2(h\cdot x) - m$ with $m\le-1$ and $h\cdot x = h\cdot C \ge 0$, the latter because $h$ is @{term:def:nef-cone/nef} and $C$ is effective.

(3) With $m = 0$ the integrality in (1) forces $C^2$ [even]{.other-sense}, and $C^2<0$ with $C^2\ge-2$ leaves $C^2 = -2$, so $p_a(C) = 0$ and $C$ is a smooth rational curve of self-intersection $-2$. This contradicts the @{term:def:unnodal-coble-point-set/unnodal} hypothesis.

(4) With $m = 1$ the integrality forces $C^2$ [odd]{.other-sense}, and $C^2<0$ with $C^2\ge-1$ leaves $C^2 = -1$, $p_a(C) = 0$. Then $x^2 = C^2 - K_S^2m^2 = -1+1 = 0$, $x\perp K_S$, and $h\cdot C = h\cdot x$. If $h\cdot x = 0$ then $x$ lies in $h^{\perp}\cap E$, which is @{term:def:definiteness/negative-definite} because $E$ has @{term:def:signature} $(1,9)$ and $h^2 = 2>0$; a vector of square $0$ in a @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} is $0$, so $x = 0$ and $C = K_S$, which is not effective since $\abs{K_S} = \varnothing$. Hence $h\cdot x\ge1$.
:::

::: {.theorem #thm:coble-pair-ksba title="The fixed curve is ample, and the Coble pair is a KSBA stable pair"}
Let $S,h,W,\mathfrak c$ be as in @prop:coble-pair-boundary. Then $W$ is @{term:def:ample-line-bundle}, and for $0<\eps\le\tfrac12$ the pair $\qty{S,\;\tfrac12\mathfrak c+\eps W}$ is a KSBA @{term:def:ksba-compactification/stable-pair}.
:::

::: {.proof proves="thm:coble-pair-ksba"}
Ampleness by the Nakai--Moishezon criterion, in the two cases of the sign of $C^2$ for an @{term:def:irreducible-closed-subset/irreducible} curve $C$.

$W^2 = 7>0$ by @prop:coble-pair-class(1).

*$C^2\ge0$.* $W$ is the fixed curve of an @{term:def:endomorphism-monoid/involution}, hence effective, and $W^2 = 7>0$, so $W$ lies in the interior of the @{term:not:reflection-groups-sign-convention/positive-cone} of $S$; $C$, being effective, lies in its closure. Write $C = aW + C'$ with $C'\perp W$. Since the intersection form is @{term:def:definiteness/negative-definite} on $W^{\perp}$ (the Hodge [index]{.other-sense} theorem, $W^2>0$) one has $C'^2\le0$, so $C^2 = 7a^2 + C'^2 \ge 0$ forces $a\neq0$ whenever $C\neq0$; then $W\cdot C = 7a$, and $a>0$ because $W$ and $C$ lie in the same @{term:def:closed-cone/cone}. Hence $W\cdot C>0$.

*$C^2<0$.* @prop:coble-negative-curves gives $W\cdot C>0$ in every case of its list.

So $W$ is @{term:def:ample-line-bundle}. For the pair: $K_S+\tfrac12\mathfrak c+\eps W\equiv\eps W$ by @prop:coble-pair-boundary(4), which is @{term:def:ample-line-bundle} since $W$ is; and $(S,\tfrac12\mathfrak c+\eps W)$ is slc by the transverse intersection and simple normal crossings argument of @prop:coble-pair-boundary(4). A pair that is slc with $K+\Delta$ @{term:def:ample-line-bundle} is a KSBA @{term:def:ksba-compactification/stable-pair}.
:::

In @prop:coble-pair-boundary(5), the criterion now applies. The ampleness of $W$ follows from @thm:coble-pair-ksba.

## Relevance markings at the cusps

::: {.remark #rmk:coble-relevance-state title="Relevance markings at the cusps"}
The ramification @{term:def:semitoroidal-compactification/semifans} of $F_{(2,2,0)}$ are the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} of [@AE22, §9A]: the @{term:def:generalized-coxeter-semifan/relevant-roots} lie on the boundary of the square or triangle in [@AEGS25, Figure 5]. Restricting them to $T_\En$ gives the @{term:def:semitoroidal-compactification/semifans} of $\fentwo$ [@AEGS25, Definition 5.3]. Lemmas 3.8 and 5.5 identify the restriction with the folded @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} carrying the marking of Definition 5.4.

The cusp @{term:def:lattice/lattices} are $U(2)\oplus E_8(2)$ at cusp $1$ and $U\oplus E_8(2)$ at cusps $2,3,4,5$ [@AEGS25, Lemmas 3.9--3.10 and Corollary 3.12, printed pp. 594--595]. Among the four isometric @{term:def:lattice/lattices}, the irrelevant @{term:def:reflection/reflection-group} is $S_2$ at cusp $2$, $S_2^2$ at cusp $4$, and infinite at cusps $3$ and $5$; it is also infinite at cusp $1$ [@AEGS25, Lemma 5.6]. Thus the @{term:def:lattice/lattice} isometry class does not determine the relevance marking.


The effective marking under restriction to a $(-2)$-Heegner sublattice is given by the dihedral criterion of @thm:semifan-restriction. At a $0$-cusp of $F_{\En,2}$ a $(-2)$-root $\delta\perp e$ has its @{term:def:reflection-in-a-vector/reflection} among the generators of $W(\Gamma_{\En,2,e})$ ([@AEGS25, Def. 3.6]), so $\bar\delta$ is a @{term:not:hyperbolic-polytope-setting/mirror} of $W$. Case B, including the possibility of an irrelevant cut @{term:not:hyperbolic-polytope-setting/mirror}, applies at all four @{term:def:hsd-arithmetic-subgroup/arithmetic} Coble cusps: its hypotheses are verified in @thm:coble-pair-semifan. The effective marks are not in general the literal ambient marks. This calculation does not give the intrinsic dictionary from roots to curves at the unpolarized cusp.
:::

::: {.warning #warn:coble-marking title="The intrinsic Coble cusp marking"}
At the unpolarized Coble cusp, a geometric marking must identify the nine simple roots of the chamber with the relevant curve classes in a degeneration and compare their intersections with $\tfrac12\mathfrak c+\eps W$. This dictionary is not supplied by the @{term:def:lattice/lattice} chamber or the degree-two presentation of $S$ in [@DK13, §8, p. 522]. The analogous AEGS marking comes from the explicit component geometry [@AEGS25, §5.2, p. 610]. Construct the Coble specialization maps and curve dictionary, determine each root's relevance, and prove that its wall-merging rule gives the @{term:def:ksba-compactification/stable} contraction. The required [comparison]{.other-sense} of cusp roots, @{term:not:hyperbolic-polytope-setting/mirror} cycles and component curves is @prob:cusp2-primed-marking-dictionary.

:::
