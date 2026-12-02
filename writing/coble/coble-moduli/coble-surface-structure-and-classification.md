---
unit: reference
status: source-backed
tags:
  - coble
  - classification
  - automorphisms
  - halphen
---

# Structure and classification facts for Coble surfaces

## Negative curves

::: {.proposition #prop:coble-negative-curve-norms title="Norms of smooth rational negative curves"}

Let $S$ be a terminal (@def:terminal-coble-surface) Coble surface of K3 type with anti-bicanonical curve $C$.
Every smooth rational curve $E \iscontainedin S$ with $E^2 < 0$ satisfies
$$
E^2 \in \theset{-1,\, -2,\, -4},
$$
and if $E^2 = -4$ then $E$ is an irreducible component of $C$ [@DK25, Lem. 9.1.2].
:::

::: {.proof}

Adjunction on the smooth rational curve $E$ gives $E^2 = -2 - E\cdot K_S$.
Since $C\sim -2K_S$, this is $E^2 = -2 + \tfrac12\,E\cdot C$.
If $E$ is not a component of $C$, then $E\cdot C\geq 0$, and $E\cdot C = -2E\cdot K_S$ is even (@def:even-bilinear-form).
The values $E\cdot C = 0$ and $E\cdot C = 2$ give $E^2 = -2$ and $E^2 = -1$, and $E\cdot C\geq 4$ gives $E^2\geq 0$, which is excluded.
If $E$ is a component of $C$, then $E$ is a boundary component (@def:coble-boundary-component) and $E^2 = -4$ by @lem:coble-boundary-self-intersection.
:::

## Automorphisms

::: {.theorem #thm:coble-aut-lattice title="Coble's theorem, lattice form"}

Let $S$ be the blowup of $\PP^2$ at the ten nodes of an irreducible rational plane sextic whose singular points are ordinary nodes, and let $M_S \definedas K_S^{\perp\, \Pic(S)}$.
The Cremona equivalence class (@def:cremona-equivalence-of-sextics) (@def:equivalence-relation) of such a sextic is the union of finitely many projective equivalence classes.
Then $\Aut(S)$ is isomorphic to a subgroup of finite index (@def:index) in $\Orth(M_S)$.
For a general such sextic, this subgroup is isomorphic to the congruence subgroup of level $2$ of $\Orth(M_S)/\theset{\pm1}$, and $\Orth(M_S)/\theset{\pm1}$ is isomorphic to the Weyl group (@def:weyl-group) $W(E_{10})$ [@DZ99, Introduction].
:::

::: {.proposition #prop:coble-negative-curves-finite title="Finiteness of negative curves modulo automorphisms"}

Let $S$ be the blowup of $\PP^2$ at the ten nodes of an irreducible plane sextic.
Then the set of smooth rational curves on $S$ with negative self-intersection is finite modulo $\Aut(S)$.
This finiteness fails for a general blowup of $\PP^2$ at $9$ or more points [@DZ99, Introduction].
:::

::: {.question #qst:coble-negative-curves-finite title="Rational surfaces with finitely many negative curves modulo automorphisms"}

Which rational surfaces have only finitely many smooth rational curves of negative self-intersection modulo their automorphism group?
In particular, does every Coble surface of rational type in the sense of @def:coble-elliptic-rational-type contain only finitely many smooth rational curves of negative self-intersection [@DZ99, Introduction]?
:::

## The Coble-Mukai lattice

::: {.definition #def:coble-mukai-lattice title="Coble-Mukai lattice" defines="$\widetilde{\Pic}(S)$; Coble-Mukai lattice; $\CM(S)$"}

Let $S$ be a terminal (@def:terminal-coble-surface) Coble surface of K3 type (@def:terminal-coble-k3-type) with boundary components $C_1,\ldots,C_n$, and let $\beta_i\in\Pic(S)$ be the class of $C_i$.
Let $\widetilde{\Pic}(S)$ be the $\ZZ$-submodule of $\Pic(S)_\QQ$ spanned by $\Pic(S)$ and $\tfrac12\beta_1,\ldots,\tfrac12\beta_n$.
The *Coble-Mukai lattice* of $S$ is
$$
\CM(S) \definedas \theset{x\in\widetilde{\Pic}(S) \suchthat x\cdot\beta_i = 0 \text{ for } i = 1,\ldots,n}
,
$$
with the restriction of the intersection form of $\Pic(S)_\QQ$ [@DK25, §9.2].
:::

::: {.proposition #prop:coble-mukai-lattice title="The Coble-Mukai lattice is the Enriques lattice"}

Let $S$ be a terminal (@def:terminal-coble-surface) Coble surface of K3 type with $n$ boundary components.

1. The form on $\CM(S)$ takes integer values [@DK25, §9.2].
2. The quotient $\widetilde{\Pic}(S)/\Pic(S)$ is an $\bF_2$-vector space of dimension at most $n-1$.
3. $\CM(S)$ has rank $10$ and signature (@def:signature) $(1,9)$.
4. $\Aut(S)$ permutes the curves $C_1,\ldots,C_n$ and so acts on $\CM(S)$ [@DK25, §9.2].
5. If $n = 1$, then $\CM(S) = K_S^{\perp\,\Pic(S)}$, and it is isomorphic to the Enriques lattice $E_{10}$ (@def:enriques-lattice) [@DK25, §9.2].
6. Over $\CC$, $\CM(S)$ is isomorphic to $E_{10}$ for every $n$ [@DK25, Thm. 9.2.14].

:::

::: {.proof}

(1) Let $x, x'\in\CM(S)$, and write $x = y + \tfrac12\Sum_i r_i\beta_i$ and $x' = y' + \tfrac12\Sum_i r'_i\beta_i$ with $y, y'\in\Pic(S)$ and $r_i, r'_i\in\ZZ$.
By @prop:coble-boundary-intersections, $\beta_i\cdot\beta_j = -4\delta_{ij}$.
Since $x\cdot\beta_i = x'\cdot\beta_i = 0$,
$$
y\cdot y' = x\cdot x' + \tfrac14\Sum_i r_i r'_i\,\beta_i^2 = x\cdot x' - \Sum_i r_i r'_i
,
$$
so $x\cdot x' = y\cdot y' + \Sum_i r_i r'_i\in\ZZ$.

(2) The quotient is spanned by the classes of $\tfrac12\beta_1,\ldots,\tfrac12\beta_n$, and $2\cdot\tfrac12\beta_i = \beta_i\in\Pic(S)$, so it is an $\bF_2$-vector space.
Since $C\sim -2K_S$, $\Sum_i\tfrac12\beta_i = \tfrac12[C] = -K_S\in\Pic(S)$, so the $n$ spanning classes satisfy a nontrivial relation.

(3) By @prop:terminal-coble-basic-rational and @prop:blowup-geometric-basis, $\Pic(S)\cong\latI_{1,9+n}$, of rank $10+n$ and signature $(1, 9+n)$.
$\CM(S)\tensor\QQ$ is the orthogonal complement in $\Pic(S)_\QQ$ of the span of $\beta_1,\ldots,\beta_n$.
By @prop:coble-boundary-intersections, that span is negative definite (@def:definiteness) of rank $n$.
So its orthogonal complement has rank $10$ and signature $(1,9)$.

:::

::: {.question #qst:coble-mukai-naturality title="Is the Coble--Mukai lattice the natural home for the group action?"}

On the one-boundary locus, compare transport on the Coble--Mukai lattices $\CM(S)$ of the universal quotient-surface family over $\mathcal K^{\mathrm{an}}$ with transport on the invariant K3 lattices $S_{\Co}$. How are these representations related to the integral anti-invariant representation on $T_{\Co}$, whose image is $\Gamma_{\Co}$ (@def:gamma-co-groups(1))? Determine whether either representation factors through $\Gamma_{\Co}$, and which lattice gives the natural action for the Coble geometry.
:::

The Coble surfaces with finite automorphism group are classified, in nine isomorphism classes in characteristic $p\neq2$, by their dual graph of effective irreducible roots: [Coble surfaces with finite automorphism group](#sec-coble-finite-automorphism).

## The Dolgachev-Zhang classification

::: {.definition #def:coble-elliptic-rational-type title="Elliptic and rational types" defines="elliptic type with respect to $E$; rational type with respect to $E$; elliptic type; rational type"}

Let $X$ be a Coble surface (@def:coble-surface), let $E$ be a $(-1)$-curve on $X$ with blowdown $\pi\colon X\to Y$, and assume that $p_a(-2K_X + 2E) = 1$.
Write $\abs{-2K_X + 2E} = \abs{M} + P$, where $\abs{M}$ is the mobile part and $P$ is the fixed part.
Then $X$ is of *elliptic type with respect to $E$* if $p_a(M) = 1$, and of *rational type with respect to $E$* if $p_a(M) = 0$ [@DZ99, 2.1].
A Coble surface is of *elliptic type* if it is of Halphen type or of Jacobian type, and of *rational type* if it is not of elliptic type [@DZ99, 2.9].
:::

::: {.theorem #thm:coble-elliptic-type-classification title="Coble surfaces of elliptic type"}

A Coble surface (@def:coble-surface) of elliptic type (@def:coble-elliptic-rational-type) admits a birational morphism onto a surface $Y$ such that $\abs{-K_Y}$ has exactly one member and a general member of the mobile part of $\abs{-2K_Y}$ is a smooth elliptic curve.
It is obtained in one of two ways:

- **Halphen type**: as a blowup of singular points, and their infinitely near points, of a non-multiple fibre of a minimal (@def:minimal-resolution) rational elliptic surface (@def:halphen-surface-index) with one multiple fibre (@def:multiple-fibre), of multiplicity $2$;

- **Jacobian type**: as a blowdown of some disjoint sections, and possibly of components of one fibre, of a non-minimal rational elliptic surface with a section.

A Coble surface of elliptic type admits a birational morphism onto $\PP^2$ [@DZ99, Thm. 4.3].
:::

::: {.theorem #thm:dz-k3-type-criterion title="K3 type criterion"}

Let $X$ be a Coble surface (@def:coble-surface) with $M^2 = 0$, for $M$ as in @def:coble-elliptic-rational-type.

- If $X$ is of Halphen type, obtained from a minimal (@def:minimal-resolution) Halphen surface $Y_m$ of index (@def:index) (@def:halphen-surface-index) $2$ by one blowup of a singular point on its non-multiple fibre $F$, then $X$ is of K3 type if and only if $F$ has type $I_n$, $\II$, $\III$ or $\IV$.

- If $X$ is of Jacobian type, obtained from a minimal Jacobian rational elliptic surface (@def:halphen-surface-index) by blowing up a singular point of one fibre $F$ and at least one singular point, with its infinitely near points, of another fibre $F_1$, then $X$ is of K3 type if and only if each of $F$ and $F_1$ has type $I_n$, $\II$, $\III$ or $\IV$.

[@DZ99, Thm. 6.5]
:::

::: {.lemma #lem:dz-k3-type-double-cover title="K3 type and the double cover"}

For a Coble surface (@def:coble-surface) $X$ the following are equivalent:

1. $\abs{-2K_X}$ contains a reduced divisor;

2. there is a double cover $\tilde X \to X$ with $\tilde X$ a K3 surface with at most ordinary double points (@def:ordinary-double-point).

[@DZ99, Lem. 6.2]
:::

## Rational log Enriques surfaces of index 2

::: {.definition #def:rational-log-enriques title="Rational log Enriques surface of exact global index two" defines="rational log Enriques surface of exact global index $2$"}

A *rational log Enriques surface of exact global index (@def:index) $2$* is a normal projective rational surface $\bar X$ with at worst quotient singularities such that $\OO(-2K_{\bar X}) \cong \OO_{\bar X}$ [@DZ99, §6, paragraph before Prop. 6.4]. In the terminology used here, *exact global index two* additionally means that $K_{\bar X}$ is not globally Cartier. The word *global* distinguishes this two-torsion condition and exact global canonical index from the local Cartier index; additional Du Val singularities are permitted unless explicitly excluded.
:::

::: {.theorem #thm:coble-log-enriques-resolution title="The log Enriques resolution criterion"}

Work over $\CC$, and let $X$ be a Coble surface with a nonzero reduced divisor $D\in\abs{-2K_X}$.

1. The following are equivalent:
   * $X$ is the minimal resolution (@def:minimal-resolution-of-surface-singularity) of a rational projective log Enriques surface (@def:rational-log-enriques) of exact global index $2$ (additional Du Val singularities permitted);
   * the intersection matrix of the components of $D$ is negative definite (@def:definiteness);
   * every connected component of $D$ is either one $(-4)$-curve or a chain with two $(-3)$-ends and only $(-2)$-curves between them.
When these conditions hold, $D$ is the unique member of $\abs{-2K_X}$, and a projective birational contraction $\pi:X\to Y$ of exactly its components exists. When $X$ is the given minimal resolution, every exceptional graph outside $D$ is an ordinary crepant Du Val ADE configuration; contracting those additional graphs is optional, not part of the anti-bicanonical contraction.
2. The singularity obtained by contracting a connected component of length $r$ is $\frac1{4r}(1,2r-1)$, and its local index-one canonical cover is an $A_{2r-1}$ point. The residual involution on that cover is quasi-étale, fixing its vertex and acting freely elsewhere.
3. A Coble surface is terminal (@def:terminal-coble-surface) exactly when its unique anti-bicanonical divisor $D$ is reduced and a disjoint union of $(-4)$-curves. In that case, contracting **all** of $D$ produces a rational log Enriques surface with only $1/4(1,1)$ singularities. Conversely, a rational normal projective surface $Y$ with $2K_Y\sim0$ and only $1/4(1,1)$ singularities has a terminal Coble minimal resolution whose entire anti-bicanonical divisor is exceptional. A partial contraction that leaves some component of $D$ uncontracted does **not** satisfy $2K_Y\sim0$.
4. Let $n$ be the total number of components of $D$, and let $a$ be the sum of the ranks of the additional crepant ADE configurations in a minimal resolution as in (1). Then $n+a\le10$, necessarily; this inequality is not an existence or moduli classification.

The first three assertions are the corrected form of [@DZ99, Prop. 6.4], retaining the global log Enriques input required by the proof of its (1) and the full-divisor contraction in the converse of its (3).
:::

::: {.proof}

*Negative definiteness is the path criterion.* By [@DZ99, Lem. 1.4], $D$ is simple normal crossing with smooth rational components; the proof of that lemma excludes cycles, so the dual graph is a forest. If $C_i$ has valency $d_i$, then $D\cdot C_i=C_i^2+d_i$. Adjunction and $D\sim-2K_X$ give
$$
C_i^2+d_i=D\cdot C_i=-2K_X\cdot C_i=4+2C_i^2,
\qquad\text{hence } C_i^2=d_i-4.
$$
Thus the quadratic form associated to the intersection matrix $M=(C_i\cdot C_j)$ is
$$
Q(x)
 =-\!\!\sum_{i-j\text{ an edge}}\!\!(x_i-x_j)^2
  -\sum_i(4-2d_i)x_i^2 .
$$
On a path, vanishing forces all coefficients to agree and the endpoint coefficients to vanish, so $Q$ is negative definite. On a cycle all valencies are two, and $Q(1,\ldots,1)=-2n+2n=0$, so it is not negative definite. If a vertex has valency at least three, put coefficient $3$ there, coefficient $1$ on three distinct neighbours, and zero elsewhere. Since $C_i^2=d_i-4$, the central diagonal contribution is at least $-9$ and those of the three neighbours total at least $-9$, while the three chosen edge contributions total $18$ and every remaining contribution is nonnegative. Hence $Q(x)\ge-9-9+18=0$, so negative definiteness excludes a fork. This proves the equivalence of the two descriptions in (1), and also uniqueness: if $F$ is the componentwise common part of $D$ and an effective $E\sim D$, put $A=D-F$ and $B=E-F$. Then $A$ is supported on $D$, and $A\sim B$ with no common component between $A$ and $B$. If $A\ne0$, then $A^2<0$ by negative definiteness, whereas $A^2=A\cdot B\ge0$; hence $A=0$. Then $B\sim0$, and projectivity forces $B=0$, so $E=D$.

*Projectivity.* Let $H$ be ample and solve $Ma=-(H\cdot C_i)_i$. Split $a$ into positive and negative parts. If $a_-<0$, then
$$
0\le a_-^{T}Ma=a_-^{T}Ma_-+a_-^{T}Ma_+<0,
$$
using $(Ma)_i=-H\cdot C_i<0$, off-diagonal nonnegativity, and negative definiteness. Thus every $a_i\ge0$. Put $L=H+\sum_i a_iC_i$. It has degree $0$ on every $C_i$, positive degree on every other irreducible curve, and
$$
L^2=L\cdot H>0,
$$
so $L$ is nef and big. Also $(X,D/2)$ is klt and $K_X+D/2\sim_{\QQ}0$. Now $M$ is integral and invertible, so the coefficients $a_i$ are rational; take $m_0$ for which $m_0L$ is Cartier. Since $mL-(K_X+D/2)\sim_{\QQ}mL$ is nef and big for every positive $m$, the basepoint-free theorem [@KM98, Thm. 3.3] gives a further multiple $m=km_0$ for which $|mL|$ is basepoint-free. Its map is generically finite because $L$ is big. In characteristic zero, the general fibre of its Stein factorization is a reduced finite connected set, hence one point; the factor $X\to Y$ is consequently birational and contracts precisely $D$. No component is a $(-1)$-curve, so it is the minimal resolution.

*The global relation.* With compatible canonical divisors, $2K_X+D=\operatorname{div}(f)$ pushes forward to $2K_Y=\operatorname{div}(f)$. Thus $2K_Y$ is Cartier and linearly trivial, and pulling back gives
$$
K_X=\pi^*K_Y-\tfrac12D.
$$
The Hirzebruch–Jung calculation in (2) identifies the image of a length-$r$ component of $D$ as $\frac1{4r}(1,2r-1)$, and $Y$ is smooth elsewhere; hence $Y$ has quotient surface singularities. At the image of each component of $D$, the nonintegral discrepancy means that $K_Y$ is not Cartier; together with $2K_Y\sim0$, this gives exact global index two. This proves sufficiency in (1) and, in particular, that the global relation $2K_Y\sim0$ is not inferred from the local quotient type alone.

*Necessity and the crepant distinction.* Conversely let $\pi:X\to Y$ be the minimal resolution in (1), with full exceptional set $\{E_i\}$, where $K_X=\pi^*K_Y+\sum b_iE_i$. The matrix $N=(E_i\cdot E_j)$ is negative definite, $E_i^2\le-2$, and $b_i\in\frac12\ZZ$ because $2K_Y$ is Cartier. Klt gives $b_i>-1$, while adjunction gives $K_X\cdot E_i\ge0$, equivalently $Nb\ge0$. If the positive part $b_+$ were nonzero, then
$$
0\le b_+^{T}Nb=b_+^{T}Nb_++b_+^{T}Nb_-<0.
$$
Thus every $b_i$ is either $0$ or $-1/2$. Let $D_0$ be the reduced sum for which $b_i=-1/2$; then $2K_X+D_0\sim0$. If $D_0=0$, the canonical class of the smooth rational surface $X$ would be torsion in $\operatorname{Pic}(X)$, which is impossible. Hence $D_0\ne0$. Apply the preceding uniqueness argument **with $D_0$ in the role of $D$ and the given $D$ in the role of $E$**: the negative-definite matrix is the principal submatrix of $N$, and it gives $D=D_0$. If $E_i$ is crepant, so that $b_i=0$, the same equation $Nb\ge0$ gives $K_X\cdot E_i=\sum_{j\ne i}b_jN_{ij}\le0$. Adjunction gives $K_X\cdot E_i\ge0$, hence $K_X\cdot E_i=0$. Therefore $E_i^2=-2$ and $D\cdot E_i=0$, so the additional exceptional graphs form ordinary Du Val ADE configurations disjoint from $D$, rather than components of it.

*The local cover.* For $r=1$ the quotient is $1/4(1,1)$. For $r\ge2$, the negative continued fraction satisfies, inductively,
$$
[3,\underbrace{2,\ldots,2}_{r-2},3]=\frac{4r}{2r-1},
$$
which identifies $\frac1{4r}(1,2r-1)$; the same formula also holds at $r=1$ as $[4]$. Let $g$ act with weights $(1,2r-1)$ on $(u,v)$. Its action on a two-form has character $\zeta^{2r}=-1$, whose kernel is $\langle g^2\rangle$. The invariants under that kernel satisfy
$$
2a+(4r-2)b\equiv0\pmod{4r}
\quad\Longleftrightarrow\quad a\equiv b\pmod{2r},
$$
so are generated by $A=u^{2r}$, $B=v^{2r}$, $C=uv$, subject to $AB=C^{2r}$. This is the $A_{2r-1}$ singularity. The residual involution sends $(A,B,C)$ to $(-A,-B,-C)$, fixes only $(0,0,0)$ on this hypersurface, and is free away from it. Therefore the canonical cover is quasi-étale, not étale; the $A_1$ case is included at $r=1$.

*Terminal specialization and partial contractions.* The forward implication of [@DZ99, Prop. 6.4(2)] gives the unique reduced disjoint $(-4)$ configuration. Conversely, that configuration rules out a nontrivial blowdown of a Coble surface: if $X'\to X$ were a composition of blowups with $X'$ Coble, any nonzero anti-bicanonical $D'$ on $X'$ would push forward to a singular member of $\abs{-2K_X}$ by [@DZ99, Lem. 1.9(1)], contradicting uniqueness of the smooth $D$. For the converse in (3), let $\pi:X\to Y$ be the minimal resolution, with reduced exceptional divisor $E=\sum_iE_i$. Each local model has one disjoint smooth rational $(-4)$-curve, so adjunction gives $K_X\cdot E_i=2$. Write $K_X=\pi^*K_Y+\sum_i a_iE_i$. Then $-4a_i=2$, hence $a_i=-1/2$ and $2K_X+E=\pi^*(2K_Y)\sim0$. If $A\in\abs{-2K_X}$, each intersection $A\cdot E_i=-4$ is negative, so $A-E$ is effective and linearly equivalent to zero; projectivity gives $A=E$. If $A\in\abs{-K_X}$, then $2A=E$ because $\abs{-2K_X}=\{E\}$; this contradicts reducedness of $E$. Thus $X$ is a smooth projective rational Coble surface, with unique reduced disjoint $(-4)$-anti-bicanonical divisor $E$, and is terminal by the blowdown argument just given; the whole of $E$ is exceptional. Finally, let a terminal Coble surface undergo a contraction $\rho$ of only part of $D$. Since $2K_X+D\sim0$, pushforward gives $2K_{\rho(X)}\sim-\rho_*D$. If any component remains, $\rho_*D$ is a nonzero effective divisor, so this class is not trivial. The global relation arises precisely when the entire anti-bicanonical divisor is contracted.

*Numerical bound.* Blow up every node of $D$ to obtain $\tau:X'\to X$. Then $D'=\tau^*D-\sum_j2F_j\sim-2K_{X'}$, where $F_j$ ranges over the new exceptional curves. Every component of $D'$ has square $-4$, and the components are disjoint, so $X'$ is terminal [@DZ99, Prop. 6.4(4)] and
$$
K_{X'}^2=-n,\qquad \rho(X')=10-K_{X'}^2=10+n
$$
by Noether's formula for the smooth rational surface $X'$. The divisor $D'$ is smooth because its components are disjoint smooth rational curves, so the double cover $S\to X'$ branched over $D'$ is smooth; it is K3 by [@DZ99, Lem. 6.2]. Pullback of $\operatorname{Pic}(X')$ contributes rank $10+n$ to $\operatorname{Pic}(S)$, because $\pi_*\pi^*=2$ on divisor classes. Each additional crepant ADE tree is disjoint from the branch divisor and lifts to two disjoint copies; differences of corresponding components span an anti-invariant negative-definite rank-$a$ sublattice orthogonal to that pullback lattice. Consequently $20\ge\rho(S)\ge10+n+a$. No converse realizability assertion is made.
:::

::: {.example #ex:coble-local-index-is-not-global-log-enriques title="Local index two does not imply global log Enriques"}

Let $Y=\mathbb P(1,1,4)$ over $\CC$. It is normal, projective, rational, and has exactly one singular point, of type $1/4(1,1)$, whose local canonical Cartier index is two. Its minimal resolution is $\mathbb F_4$, with exceptional negative section $s$ and ruling fibre $f$. Then
$$
s^2=-4,\qquad f^2=0,\qquad s\cdot f=1,\qquad K_{\mathbb F_4}=-2s-6f.
$$
The exceptional discrepancy is $-1/2$, but $-K_{\mathbb F_4}=2s+6f$ is effective and $K_{\mathbb F_4}^2=8$, so $\mathbb F_4$ is not Coble. Equivalently $\mathcal O_Y(2K_Y)\simeq\mathcal O_Y(-12)\not\simeq\mathcal O_Y$, although $2K_Y$ is Cartier. Thus the displayed hypothesis missing from the original wording of [@DZ99, Prop. 6.4(3)] is essential.
:::

::: {.proof}

The scalar $\mu_4$ chart has invariants $\CC[u^4,u^3v,u^2v^2,uv^3,v^4]$, the cone over the degree-four rational normal curve. Its resolution is $\mathcal O_{\mathbb P^1}(-4)$, giving $s^2=-4$. Adjunction gives $K\cdot f=-2$ and $K\cdot s=2$, hence $K=-2s-6f$. Adjunction on $s$ gives $K\cdot s=2$, and comparison with $K=\pi^*K_Y+as$ gives $-4a=2$, the stated discrepancy. The scalar action multiplies a two-form by $\zeta^2$, so $2K_Y$ is Cartier; it is not trivial in the weighted-projective class group. A terminal Coble surface with one boundary component instead has $K^2=-1$.
:::

## Dolgachev-Kondo geometry of the degree 2 polarization

::: {.proposition #prop:coble-degree-two-branch-geometry title="The branch geometry of a degree 2 polarization"}

Let $S$ be a Coble surface (@def:coble-surface) with no $(-2)$-curves, and let $h = [F_1 + F_2] \in \Pic(S)$ be a polarization (@def:polarization-functors) of degree (@def:graded-object) (@def:numerical-polarization) $2$.
Then $\abs{2h}$ defines a morphism $\phi_h\colon S \to \PP^4$ whose image $\mathsf{D}$ is a $4$-nodal quartic del Pezzo surface (@def:degree-of-del-pezzo-surface).
Let $\sigma$ be its deck transformation, and let $C \in \abs{-2K_S}$ be the anti-bicanonical curve.

1. $\Fix(\sigma)$ is the union of a smooth curve $\bar W$ of genus $4$ and three isolated points.
2. $\phi_h(C) = \theset{q}$ is a singular point of $\mathsf{D}$, and the other three singular points of $\mathsf{D}$ are the images of the isolated fixed points.
3. $\bar W$ meets $C$ in two points.
4. $W \definedas \phi_h(\bar W)$ has $p_a(W) = 5$ and a double point at $q$, and it is the complete (@def:complete) intersection of a net of quadrics.

So a Coble surface is obtained as a degeneration of an Enriques surface (@def:enriques-surface) when the branch curve $W$ of $\phi_h$ passes through a singular point of $\mathsf{D}$ [@DK13, §8].
:::

::: {.proposition #prop:cuspidal-quintics-enriques title="Cuspidal quintics and Enriques surfaces"}

Let $\mcm_{\cusp}$ be the moduli space of cuspidal plane quintics, the GIT quotient of the projective space (@def:projective-morphism-of-schemes) of cuspidal plane quintics by $\PGL_3$.
Then $\mcm_{\cusp}$ is a rational variety, birationally isomorphic to the moduli space $\mcm_{\En}$ of Enriques surfaces (@def:enriques-surface) [@DK13, §4].
The locus $\mcm'_{5,\cusp}$ of @thm:coble-moduli-rational is a rational variety of dimension $9$ [@DK13, Thm. 4.1].
:::

Related: [The research program for $F_{\Co,n}$, $2 \leq n \leq 10$](#sec-coble-families-research-program), [Moduli of index 2 Halphen and rational elliptic surfaces](#sec-halphen-index-2-moduli-program), [The Coble cusp correspondence and the morphism chain](#sec-cusp-correspondence-morphism-chain).
