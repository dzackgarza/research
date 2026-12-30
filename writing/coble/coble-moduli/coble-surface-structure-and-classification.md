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

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type with anti-bicanonical curve $C$.
Every smooth rational curve $E \iscontainedin S$ with $E^2 < 0$ satisfies
$$
E^2 \in \theset{-1,\, -2,\, -4},
$$
and if $E^2 = -4$ then $E$ is an @{term:def:irreducible-closed-subset/irreducible} component of $C$ [@DK25, Lem. 9.1.2].
:::

::: {.proof proves="prop:coble-negative-curve-norms"}

@{term:not:divisor-adjunction/initial-adjunction} on the smooth rational curve $E$ gives $E^2 = -2 - E\cdot K_S$.
Since $C\sim -2K_S$, this is $E^2 = -2 + \tfrac12\,E\cdot C$.
If $E$ is not a component of $C$, then $E\cdot C\geq 0$, and $E\cdot C = -2E\cdot K_S$ is [even]{.other-sense}.
The values $E\cdot C = 0$ and $E\cdot C = 2$ give $E^2 = -2$ and $E^2 = -1$, and $E\cdot C\geq 4$ gives $E^2\geq 0$, which is excluded.
If $E$ is a component of $C$, then $E$ is a @{term:def:coble-boundary-component/boundary-component} and $E^2 = -4$ by @lem:coble-boundary-self-intersection.
:::

## Automorphisms

::: {.theorem #thm:coble-aut-lattice title="Coble's theorem, lattice form"}

Let $S$ be the blowup of $\PP^2$ at the ten nodes of an @{term:def:irreducible-closed-subset/irreducible} rational plane sextic whose singular points are @{term:def:nodal-curve/ordinary-nodes}, and let $M_S \definedas K_S^{\perp\, \Pic(S)}$.
The @{term:def:cremona-equivalence-of-sextics/cremona-equivalence-class} (@def:equivalence-relation) of such a sextic is the union of finitely many @{term:def:projective-action/projective} @{term:def:equivalence-relation/equivalence-classes}.
The action of $\Aut(S)$ on $M_S$ is @{term:def:permutation-representation/faithful}. Its @{term:def:codomain-of-a-map/image} has finite @{term:def:index} in $\Orth(M_S)$ if and only if $S$ is @{term:def:unnodal-coble-point-set/unnodal}.
For a general such sextic, this subgroup is isomorphic to the congruence subgroup of level $2$ of $\Orth(M_S)/\theset{\pm1}$, and $\Orth(M_S)/\theset{\pm1}$ is isomorphic to the @{term:def:weyl-group} $W(E_{10})$ [@DZ99, Introduction].
:::

::: {.proof proves="thm:coble-aut-lattice"}
The @{term:def:strict-transform} $C$ of the sextic has class $-2K_S$ and square $-4$.
A cubic through the ten nodes would meet the sextic with total multiplicity at least $20>18$.
Hence $\abs{-K_S}$ is empty.
Two @{term:def:cremona-equivalence-of-sextics/cremona-equivalent} models give birational double planes with the same branch valuation of [odd]{.other-sense} multiplicity along the sextic.
Indeed a plane Cremona transformation between sextics has @{term:def:base-scheme/base} multiplicities $m_i$ satisfying $\sum m_i=3(d-1)$ for @{term:def:degree-of-plane-pencil/degree} $d$.
The @{term:def:degree-of-plane-pencil/degree} formula gives $\sum m_i\operatorname{mult}_{p_i}C_{\mathrm{plane}}=6(d-1)$, so every proper or infinitely near centre has multiplicity two on the current @{term:def:strict-transform}.
Only the ten @{term:def:nodal-curve/ordinary-nodes} can occur.
Resolving these centres on both sides and blowing up the remaining nodes identifies the two smooth pairs.
Equivalently, the covering @{term:def:k3-surface/k3-surfaces} are birational, hence isomorphic, with their deck @{term:def:endomorphism-monoid/involutions} identified.

Each plane contraction determines a face of the effective @{term:def:nef-cone} of $(S,C/2)$, and the face determines the contracted curves and hence the plane model up to @{term:def:projective-action/projective} [equivalence]{.other-sense}.
The pair is klt and $K_S+C/2\sim_{\QQ}0$.
Totaro's [Theorem 4.1](https://www.math.ucla.edu/~totaro/papers/public_html/cone.pdf#page=8) gives finitely many @{term:def:group-orbit/orbits} of those faces, proving the first assertion.

Since $K_S^2=-1$, the Picard @{term:def:lattice/lattice} @{term:def:lattice-split/splits} as $\ZZ K_S\perp M_S$.
An automorphism acting trivially on $M_S$ fixes the exceptional classes and the line class, so it descends to a projectivity fixing the ten nodes.
These contain a @{term:def:projective-action/projective} frame, since no line contains more than three of them by Bézout.
The action is therefore @{term:def:permutation-representation/faithful}.
The @{term:def:characteristic-vector} $K_S$ has @{term:def:even-lattice/even} unimodular complement of @{term:def:signature} $(1,9)$.
Thus $M_S\cong E_{10}$, and the @{term:def:reflection-in-a-vector/reflections} of @def:cremona-special generate the component-preserving subgroup by [@Dol07, equation (5.12)].
Since $-\id$ exchanges the components, this subgroup maps isomorphically to $\Orth(M_S)/\theset{\pm1}$.
By @thm:cremona-special-classification the @{term:def:codomain-of-a-map/image} has finite @{term:def:index} exactly in the @{term:def:unnodal-coble-point-set/unnodal} case.
There it contains the level-two @{term:def:kernel-cokernel} by [@CD12, Theorem 3.5], with equality for a general member as in [@CD12, Remark 3.11].
:::

::: {.proposition #prop:coble-negative-curves-finite title="Negative-curve orbits on complex Coble surfaces of K3 type"}

Let $S$ be a smooth @{term:def:projective-variety/projective} complex @{term:def:coble-surface} and let $D\in|-2K_S|$ be reduced. There are finitely many $\Aut(S,D)$-orbits of @{term:def:irreducible-closed-subset/irreducible} curves of negative self-intersection, hence finitely many $\Aut(S)$-orbits. This includes nonterminal K3-type @{term:def:coble-surface/coble-surfaces} and the classical ten-nodal-sextic surfaces.
:::

::: {.proof proves="prop:coble-negative-curves-finite"}
By [@DZ99, Lemmas 1.4 and 6.2], $D$ has simple normal crossings and existence of a reduced such $D$ is the K3-type condition. Thus $(S,D/2)$ is a @{term:def:projective-variety/projective} klt @{term:def:index-of-calabi-yau-pair/calabi-yau-pair}. Totaro's [Theorem 4.1](https://www.math.ucla.edu/~totaro/papers/public_html/cone.pdf#page=8) gives finitely many $\Aut(S,D)$-orbits of faces of its effective @{term:def:nef-cone} corresponding to birational contractions.

Every negative @{term:def:irreducible-closed-subset/irreducible} curve $C$ determines such a face and is recoverable from it. Indeed, choose an effective @{term:def:ample-line-bundle/very-ample} divisor $H$ and put
$$
L=H+\frac{H\cdot C}{-C^2}C.
$$
Then $L\cdot C=0$, $L\cdot C'>0$ for every other @{term:def:irreducible-closed-subset/irreducible} curve $C'$, and
$L^2=H^2+(H\cdot C)^2/(-C^2)>0$. Hence $L$ is a @{term:def:nef-cone/nef} effective rational divisor. Totaro's Lemma 3.2 makes it semiample. After clearing denominators and Stein factorization it defines a birational contraction whose unique contracted curve is $C$. The face is $\operatorname{Nef}^e(S)\cap C^\perp$. An automorphism taking this face to the analogous face for $C'$ takes its unique contracted curve to $C'$. The assignment is consequently @{term:def:injective-map/injective} on @{term:def:group-orbit/orbits}. Totaro's finiteness proves the claim.
:::

The hypothesis cannot be dropped: [@DZ99, Example 6.10] constructs a @{term:def:minimal-coble-surface} of Halphen type with infinitely many automorphism @{term:def:group-orbit/orbits} of $(-1)$-curves. The rational-type question below concerns finiteness of the curves themselves, a different property from finiteness of their @{term:def:group-orbit/orbits}.

::: {.question #qst:coble-negative-curves-finite title="Rational surfaces with finitely many negative curves modulo automorphisms"}


Research: [research#677](https://github.com/dzackgarza/research/issues/677).

Which rational surfaces have only finitely many smooth rational curves of negative self-intersection modulo their @{term:def:endomorphism-monoid/automorphism-group}?
In particular, does every @{term:def:coble-surface} of @{term:def:coble-elliptic-rational-type/rational-type} in the sense of @def:coble-elliptic-rational-type contain only finitely many smooth rational curves of negative self-intersection [@DZ99, Introduction]?
:::

## The Coble-Mukai lattice

::: {.definition #def:coble-mukai-lattice title="Coble-Mukai lattice" defines="$\widetilde{\Pic}(S)$; Coble-Mukai lattice; cm-s|$\CM(S)$"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with @{term:def:coble-boundary-component/boundary-components} $C_1,\ldots,C_n$, and let $\beta_i\in\Pic(S)$ be the class of $C_i$.
Let $\widetilde{\Pic}(S)$ be the $\ZZ$-submodule of $\Pic(S)_\QQ$ spanned by $\Pic(S)$ and $\tfrac12\beta_1,\ldots,\tfrac12\beta_n$.
The @{term:def:coble-mukai-lattice/coble-mukai-lattice} of $S$ is
$$
\CM(S) \definedas \theset{x\in\widetilde{\Pic}(S) \suchthat x\cdot\beta_i = 0 \text{ for } i = 1,\ldots,n}
,
$$
with the restriction of the intersection form of $\Pic(S)_\QQ$ [@DK25, §9.2].
:::

::: {.proposition #prop:coble-mukai-lattice title="The Coble-Mukai lattice is the Enriques lattice"}

In this subsection $E_8(-1)$ denotes the @{term:def:definiteness/negative-definite} $E_8$ @{term:def:lattice/lattice}. Let $S$ be a smooth @{term:def:projective-variety/projective} rational surface over an @{term:def:algebraically-closed-field}, with disjoint smooth rational curves $C_1,\ldots,C_n$ satisfying $C_i^2=-4$ and $\sum_i C_i\sim-2K_S$. In particular this includes the @{term:def:terminal-coble-surface/terminal} K3-type @{term:def:coble-surface/coble-surfaces} of @def:coble-mukai-lattice, in every @{term:def:characteristic-of-field/characteristic}.

1. The intersection form on $\CM(S)$ is integral and @{term:def:even-lattice/even}.
2. $\widetilde{\Pic}(S)/\Pic(S)\cong\mathbf F_2^{\,n-1}$.
3. $\CM(S)$ has @{term:def:rank-of-free-module/rank} $10$ and @{term:def:signature} $(1,9)$.
4. Every automorphism preserving the boundary set induces an isometry of $\CM(S)$; for the Coble boundary this includes every automorphism of $S$.
5. If $n=1$, then $\CM(S)=K_S^{\perp\,\Pic(S)}$.
6. $\CM(S)\cong E_{10}=U\perp E_8(-1)$, without a @{term:def:characteristic-of-field/characteristic} restriction.

:::

::: {.proof proves="prop:coble-mukai-lattice"}

Write $P=\Pic(S)$, $b_i=[C_i]$, $d_i=b_i/2$, $Q=P+\sum_i\ZZ d_i$, and $M=Q\cap\langle b_i\rangle_{\QQ}^{\perp}$. A [minimal]{.other-sense} rational surface has unimodular Picard intersection form, and blowing up a point adds an @{term:def:orthogonal-complement/orthogonal} $\langle-1\rangle$. Thus $P$ is unimodular and $\operatorname{rk}P+K_S^2=10$. Riemann--Roch gives $y^2\equiv(y,K_S)\pmod2$ for every $y\in P$, so $K_S$ is @{term:def:characteristic-vector/characteristic}. The boundary relation gives $K_S^2=-n$.

For $x=y+\sum r_i d_i\in M$, orthogonality gives $(y,b_i)=2r_i$. Consequently, for $x'=y'+\sum r_i'd_i\in M$,
$$
(x,x')=(y,y')+\sum_i r_ir_i'\in\ZZ,\qquad
x^2\equiv(y,K_S)+\sum_i r_i^2
=-\sum_i r_i+\sum_i r_i^2=0\pmod2.
$$
This proves (1).

Here $Q$ need not be integral; take its metric @{term:def:metric-dual/dual} in the rational quadratic space:
$$
Q^*=\{w\in P_{\QQ}:(w,Q)\subset\ZZ\}
=\{w\in P:(w,b_i)\in2\ZZ\text{ for every }i\}.
$$
The @{term:def:orthogonal-complement/orthogonal} projection onto $M_{\QQ}$ is
$$
p(w)=w+\sum_i\frac{(w,b_i)}4b_i.
$$
It maps $Q^*$ into $M$. The subgroup $M$ is @{term:def:saturation/saturated} in the @{term:def:free-module/free} abelian @{term:def:group/group} $Q$, since it is the intersection with a rational vector subspace. Every integral functional on $M$ therefore extends to $Q$. Given $z\in M^*$, extend $(z,-)$ in this way and represent the extension by $w\in Q^*$ using the @{term:def:polarization/nondegenerate} rational pairing. For every $m\in M$ one has $(p(w)-z,m)=0$. Nondegeneracy on $M_{\QQ}$ gives $z=p(w)\in M$. Thus $M^*=M$.

The @{term:def:signature} of $P$ is $(1,9+n)$ by the Hodge [index]{.other-sense} theorem; removing the $n$ negative @{term:def:orthogonal-complement/orthogonal} directions $b_i$ gives (3). The classification of @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattices} now gives $M\cong U\perp E_8(-1)$, proving (6); see [@Huy16, Chapter 14, Corollary 1.3].

For (2), suppose a nonempty proper subset $J$ had $F=\sum_{i\in J}d_i\in P$. Then $F^2=-|J|$ and $(K_S,F)=|J|$, whence $\chi(\mathcal O_S(-F))=1$. Both $-F$ and $K_S+F=-\sum_{i\notin J}d_i$ have negative @{term:def:degree-line-bundle-curve/degree} against an @{term:def:ample-line-bundle} divisor. Thus $h^0(-F)=h^2(-F)=0$ by Serre duality, contradicting $\chi=1$. Therefore
$$
\qty{\bigoplus_i\ZZ d_i}\cap P
=2\bigoplus_i\ZZ d_i+\ZZ\sum_i d_i,
$$
and the sole binary relation among the generators of $Q/P$ is $\sum_i d_i=-K_S$. This proves (2). Boundary permutations preserve $Q$ and its boundary-orthogonal subspace, giving (4). If $n=1$, then $d_1=-K_S\in P$, proving (5).
:::

::: {.remark #rmk:coble-mukai-source-comparison title="Exact definition and the characteristic-independent argument"}

The @{term:def:group/group} $Q$ here is precisely the span of $\Pic(S)$ and the individual half-boundary classes in [@DK25, §9.2, (9.2.1), printed p. 288]; it is not a different @{term:def:saturation}. That [source]{.other-sense} states the general isometry as Conjecture 9.2.13 and proves it over $\CC$ in Theorem 9.2.14. The dual-and-projection argument proves the assertion in every @{term:def:characteristic-of-field/characteristic} for disjoint $(-4)$-boundaries.
:::

### The boundary isotropic subgroup and the Picard extension group

Use the notation of @prop:coble-mukai-lattice and put
$$
D=\bigoplus_i\ZZ d_i,\quad R=M\perp D,\quad
J=P\cap R,\quad V=M/2M,\quad F=\mathbf F_2^n,\quad
B=\mathbf1^\perp\subset F.
$$
The @{term:def:lattice/lattice} $D$ has Gram matrix $-I_n$, so $R$ is unimodular. On $V$ use $q_V(\bar x)=x^2/2\bmod2$ and its polar form $b_V(\bar x,\bar y)=(x,y)\bmod2$. The symbol $T_0$ below denotes a subspace of $V$, never the anti-invariant K3 @{term:def:lattice/lattice}.

::: {.proposition #prop:coble-boundary-code title="The isotropic subgroup determined by the boundary classes"}

One has
$$
J=Q^*,\qquad Q=P+R,\qquad 2R,2P\subset J,\qquad
[P:J]=[R:J]=2^{n-1}.
$$
Under $R/2R=V\oplus F$, the subspace
$$
W=2Q/2R=(J/2R)^\perp
$$
is the graph of a unique linear map $t:B\to V$. It satisfies
$$
q_V(t(c))=\frac{\operatorname{wt}(c)}2\bmod2,\qquad
b_V(t(c),t(c'))=c\cdot c'.
$$
Set $T_0=t(B)$.
:::

::: {.proof proves="prop:coble-boundary-code"}

A vector $p\in P=P^*$ pairs integrally with every $d_i$ precisely when its $D_{\QQ}$-projection lies in $D$. Its other projection then lies in $Q\cap D_{\QQ}^\perp=M$, proving $Q^*=P\cap R$. The functional-extension argument in @prop:coble-mukai-lattice also proves that projection $J\to M$ is onto. Since $D\subset R\subset Q$, one has $Q=P+R$ and $[R:J]=[Q:P]=2^{n-1}$. Unimodularity of $P$ and $R$ gives the same @{term:def:index} $[P:J]$. The identities $2Q\subset P$ and $Q(2)$ integral give $2Q\subset Q^*=J$; indeed for generators $p,d_i$ of $Q$ all doubled pairings are integral. In particular $2R,2P\subset J$.

The inclusion $2Q/2R\subset(J/2R)^\perp$ follows by pairing with $Q^*=J$, and dimensions agree by the @{term:def:index} calculation. Projection $W\to F$ is @{term:def:injective-map/injective} because $J\to M$ is onto. Its @{term:def:codomain-of-a-map/image} annihilates $\sum d_i=-K_S\in J$, hence is contained in $B$; both dimensions are $n-1$, so the @{term:def:codomain-of-a-map/image} is $B$. For $w=2p$ representing $(t(c),c)$, use $w^2\in4\ZZ$ and $(2p,2p')\in4\ZZ$. Its $D$-coordinate has square $-\operatorname{wt}(c)$ modulo four. These give the two identities.
:::

::: {.proposition #prop:coble-labelled-picard-extension title="Necessary and sufficient labelled Picard extension criterion"}

Let $G_\partial$ be the @{term:def:codomain-of-a-map/image} in $O(M)$ of the isometries of $P$ fixing each $b_i$, and let
$$
H=\{h\in O(V,q_V):h|_{T_0}=1\},\qquad
G_{T_0}=\operatorname{red}_2^{-1}(H).
$$
For $g\in G_{T_0}$ define
$$
\Delta_g(\bar x,\bar y)=
\qty{\frac{gx-x}{2},y}\bmod2
\quad(\bar x,\bar y\in T_0).
$$
Then $\Delta:G_{T_0}\to\operatorname{Alt}^2(T_0,\mathbf F_2)$ is a well-defined homomorphism and
$$
G_\partial=\ker\Delta.
$$
The restriction of the boundary-fixing subgroup of $O(P)$ to $M$ is @{term:def:injective-map/injective}. In particular $\ker(O(M)\to O(M/4M))\subset G_\partial$.

For $n=1$, $G_\partial=O(M)$. For $n=2$, $T_0=\mathbf F_2a$ with $q_V(a)=1$, and
$$
G_\partial=\operatorname{red}_2^{-1}O(V,q_V)_a,\qquad
[O(M):G_\partial]=496.
$$
Allowing the two @{term:def:coble-boundary-component/boundary-components} to be exchanged gives the same @{term:def:codomain-of-a-map/image} in $O(M)$.
:::

::: {.proof proves="prop:coble-labelled-picard-extension"}

Changing $x$ by $2z$ changes the expression for $\Delta_g$ by $(gz-z,y)$, which is [even]{.other-sense} because $g^{-1}\bar y=\bar y$. Changing $y$ by $2z$ also leaves it unchanged. If $z=(gx-x)/2$, equality of squares gives $(x,z)=-z^2\in2\ZZ$, so the form is @{term:def:alternating-form/alternating}. Expanding $gh-1$ and using that $g^{-1}$ fixes $T_0$ proves additivity.

Any extension fixing the boundary has the unique rational form $g\perp1_D$. It @{term:def:group-orbit/preserves} $R$, $J$ and hence $W$, so its reduction fixes $T_0$ pointwise. Conversely, for $g\in G_{T_0}$ and $p,p'\in P$, put $x=2p_M$, $y=2p'_M$ in $M$. Then
$$
(g\perp1_D)p-p=(gx-x)/2\in M.
$$
This vector pairs integrally with $p'$ exactly when $\Delta_g(\bar x,\bar y)=0$. The classes $\bar x,\bar y$ range independently over $T_0$. Since $P=P^*$, vanishing is equivalent to $(g\perp1_D)P\subset P$, and equal @{term:def:covolume/covolumes} give equality. This proves the criterion and injectivity.

For $n=1$ the code is zero and $P=R$. For $n=2$ the code has the sole nonzero word $(1,1)$; its @{term:def:codomain-of-a-map/image} $a$ is anisotropic, and an @{term:def:alternating-form} on its one-dimensional span vanishes. A boundary swap fixes this word and therefore cannot enlarge the @{term:def:codomain-of-a-map/image}. The reduction $O(M)\to O(V,q_V)$ is onto and $V$ is [split]{.other-sense} of dimension ten; see [@All18, paragraphs before and after Theorem 1.1, arXiv manuscript p. 2, and proof of Theorem 1.1, pp. 6--8]. Witt extension over $\mathbf F_2$ gives transitivity on anisotropic vectors. In a [split]{.other-sense} space of dimension $2m$, the difference between the numbers of zeros and ones of $q$ is $2^m$: adjoining a @{term:def:hyperbolic-plane} multiplies this difference by two. For $m=5$ there are $(2^{10}-2^5)/2=496$ anisotropic vectors, giving the @{term:def:index}. Multiplication by $-1_M$, trivial modulo two and reversing the @{term:not:reflection-groups-sign-convention/positive-cone}, gives the same @{term:def:index} for cone-preserving @{term:def:group/groups}.
:::

### Comparison with the actual invariant K3 lattice

For the rest of this subsection take $S$ over $\CC$ and let $f:X\to S$ be its smooth branched @{term:not:coble-ten-point-blowup/k3-double-cover}, with deck @{term:def:endomorphism-monoid/involution} $\iota$. Put
$$
I=H^2(X,\ZZ)^\iota,\qquad T=I^\perp\subset H^2(X,\ZZ).
$$
Both are actual local systems in a smooth family of these cover objects.

::: {.proposition #prop:coble-invariant-boundary-code title="The invariant lattice and its discriminant at every period"}

@{term:def:pullback-square/initial-pullback} identifies $I=f^*Q\cong Q(2)$. Under this identification
$$
(A_I,q_I)\cong
\qty{W^\perp/W,\ \overline{q_V(x)-\operatorname{wt}(d)/2}},
\qquad (x,d)\in V\oplus F,
$$
where the quadratic values lie in $\QQ/2\ZZ$ and perpendiculars use the binary pairing $b_V$ plus the dot product on $F$. Moreover
$$
\begin{aligned}
\delta(I)=0
&\Longleftrightarrow n\text{ is even and }t(\mathbf1)=0\\
&\Longleftrightarrow K_S/2\in Q\\
&\Longleftrightarrow [K_S]\in\langle[b_1],\ldots,[b_n]\rangle\subset P/2P.
\end{aligned}
$$
The @{term:def:kernel-cokernel} of $t$ is zero if $\delta(I)=1$, and equals $\mathbf F_2\mathbf1$ if $\delta(I)=0$.
:::

::: {.proof proves="prop:coble-invariant-boundary-code"}

@{term:def:pullback-of-divisor/initial-pullback} multiplies intersections by two and takes $d_i$ to the integral ramification class, so $Q(2)\subset I$. The fixed locus is exactly $n$ disjoint rational curves. The @{term:def:endomorphism-monoid/involution} formula gives $\operatorname{rk}I=10+n$ and $|A_I|=2^{12-n}$; apply [@AST11, Theorem 3.1] with $g=0$ and $k=n-1$. On the other hand
$$
|\det Q(2)|=2^{10+n}[Q:P]^{-2}=2^{12-n}.
$$
Equality of @{term:def:rank-of-free-module/rank} and determinant proves $I=Q(2)$, including special @{term:def:period-map/periods}.

The discriminant form of $R(2)$ is $q_V(x)-\operatorname{wt}(d)/2$ on $V\oplus F$. The inclusion $R(2)\subset Q(2)$ has @{term:def:discriminant/isotropic-subgroup} $W$, so its @{term:def:orthogonal-complement/orthogonal} reduction is $A_I$; this also follows directly from $Q(2)^\vee=\tfrac12Q^*$. Integer-valuedness on $W^\perp/W$ says that every $d$ occurring in $W^\perp$ has [even]{.other-sense} weight. By nondegeneracy, this is equivalent to $(0,\mathbf1)\in W$. The graph description and $\sum d_i=-K_S$ give the next two [equivalences]{.other-sense}; multiplying by two gives the final one. The pairing identity in @prop:coble-boundary-code puts $\ker t$ in the @{term:def:polarization/radical} of $B$. This @{term:def:polarization/radical} is zero for [odd]{.other-sense} $n$ and is $\mathbf F_2\mathbf1$ for [even]{.other-sense} $n$, proving the @{term:def:kernel-cokernel} assertions.
:::

::: {.theorem #thm:coble-finite-boundary-group title="Exact finite discriminant and boundary-permutation comparison"}

Define the compatible finite @{term:def:group/group}
$$
G=\{(h,\sigma)\in O(V,q_V)\times S_n:
h\,t(c)=t(\sigma c)\text{ for all }c\in B\}.
$$
Let $\pi:G\to O(A_I,q_I)$ be its action on $W^\perp/W$. Then
$$
(\pi,\operatorname{pr}_{S_n}):G\xrightarrow{\sim}O(A_I,q_I)\times S_n.
$$
In particular $H\cong O(A_I,q_I)$. Every element of $G$ lifts to a cone-preserving isometry of $I$ permuting its ramification classes. This last statement concerns $I$, not yet preservation of $P$ or of effective curves.
:::

::: {.proof proves="thm:coble-finite-boundary-group"}

For $x\in V$, choose $d_x\in F$ with
$$
d_x\cdot c=b_V(x,t(c))\quad(c\in B).
$$
It exists and is unique modulo $\mathbf1$. For $\sigma\in S_n$ put
$$
g_\sigma(x)=x+t(\sigma d_x+d_x).
$$
This is well-defined and linear, and $g_\sigma t(c)=t(\sigma c)$. With $e=\sigma d_x+d_x$,
$$
q_V(g_\sigma x)-q_V(x)
=\operatorname{wt}(e)/2+d_x\cdot e=0\pmod2:
$$
both terms are $\operatorname{wt}(d_x)-|\operatorname{supp}(d_x)\cap
\operatorname{supp}(\sigma d_x)|$ modulo two. Nondegeneracy makes $g_\sigma$ [invertible]{.other-sense}. On $W^\perp$ the difference under $(g_\sigma,\sigma)$ is $(t(\sigma d+d),\sigma d+d)\in W$, so this pair belongs to $\ker\pi$.

Conversely, every $x\in V$ occurs in $W^\perp$, and the graph condition forces this same formula whenever $(h,\sigma)$ acts trivially on $W^\perp/W$. Thus the @{term:def:kernel-cokernel} is exactly this copy of $S_n$. Uniqueness makes $\sigma\mapsto(g_\sigma,\sigma)$ a homomorphism. Each compatible pair has a unique factorization $(h,1)(g_\sigma,\sigma)$ with $h\in H$. These factors commute because $h$ fixes $t(B)$ and $d_{hx}=d_x\bmod\mathbf1$. Hence $G=H\times S_n$, and $\pi|_H$ is @{term:def:injective-map/injective}.

To prove its surjectivity, choose a @{term:def:polarization/nondegenerate} subspace $U\subset B$: take $U=B$ for [odd]{.other-sense} $n$, and a complement of $\mathbf F_2\mathbf1$ for [even]{.other-sense} $n$. Write
$$
V=t(U)\perp L,\qquad F=U\perp F_0.
$$
Reducing by the graph over $U$ eliminates $t(U)\oplus U$.

If $n$ is [odd]{.other-sense}, the remainder is $L\oplus\mathbf F_2\mathbf1$. Its integer-valued subspace is exactly $L$, so $O(A_I)=O(L)=H$.

If $n$ is [even]{.other-sense}, $F_0$ is a @{term:def:polarization/nondegenerate} binary plane containing $\mathbf1$. Choose an odd-weight $v\in F_0$ with $v\cdot\mathbf1=1$ and put $a=t(\mathbf1)\in L$. The residual graph is $\langle(a,\mathbf1)\rangle$. If $a=0$, reduction removes $F_0$ and again $O(A_I)=O(L)=H$. If $a\ne0$, each class has a unique representative
$$
(x,b_L(x,a)v),\qquad
q_I(x)=q_L(x)+b_L(x,a)q_F(v).
$$
The functional $\lambda(x)=b_L(x,a)$ detects half-integral values. An isometry of $q_I$ @{term:def:group-orbit/preserves} $\lambda$, hence also $q_L=q_I-\lambda q_F(v)$; conversely an isometry of $q_L$ fixing $a$ @{term:def:form-categories/preserves} $q_I$. Thus $O(A_I)=O(L,q_L)_a=H$. This proves surjectivity in all cases.

Finally lift $h$ to $O(M)$ using the surjective reduction in @prop:coble-labelled-picard-extension and act by $\sigma$ on $D$. The resulting isometry of $R(2)$ @{term:def:group-orbit/preserves} $W$, hence extends to $I=Q(2)$. Composing its $M$-factor with $-1_M$ changes the @{term:not:reflection-groups-sign-convention/positive-cone} and leaves its reduction unchanged, so the lift can preserve the chosen @{term:def:closed-cone/cone}.
:::

For a transposition $(ij)$ the @{term:def:kernel-cokernel} action is explicitly
$$
g_{(ij)}x=x+b_V(x,t(e_i+e_j))t(e_i+e_j),
$$
a nontrivial quadratic transvection since $q_V(t(e_i+e_j))=1$. Thus the invariant-lattice discriminant alone loses boundary-permutation information.

The @{term:def:saturation/primitive} complementary gluing in the unimodular K3 @{term:def:lattice/lattice} gives a natural anti-isometry $A_I\cong A_T$. Consequently, for @{term:def:permutation-representation/representations} $\rho_M,\rho_T$ of the same family or stack fundamental @{term:def:group/group}, the pair consisting of the action of $\rho_T$ on $A_T$ and the boundary permutation determines $\rho_M\bmod2$ by @thm:coble-finite-boundary-group. With labelled boundaries, $\ker\rho_T\subset\ker(\rho_M\bmod2)$. This is a [comparison]{.other-sense} of actual @{term:def:permutation-representation/representations}; it asserts no surjectivity of their @{term:def:codomain-of-a-map/images} onto $G$.

### The genuine mod-four and boundary-permutation obstructions

Write $O^\uparrow(M)$ for the subgroup preserving a chosen @{term:not:reflection-groups-sign-convention/positive-cone}, and
$$
K_j=\ker(O(M)\to O(M/jM)),\qquad K_j^\uparrow=K_j\cap O^\uparrow(M).
$$

::: {.proposition #prop:enriques-level-two-four title="Exact level-two to level-four image"}

Identify $\bigwedge^2V$ with @{term:def:alternating-form/alternating} binary forms using $b_V$, and let
$\kappa(u\wedge v)=b_V(u,v)$. The homomorphism
$$
g\longmapsto L_g,\qquad
L_g(\bar x,\bar y)=((g-1)x/2,y)\bmod2
$$
induces
$$
K_2/K_4\cong\bigwedge^2V,\qquad
K_2^\uparrow/K_4^\uparrow\cong\ker\kappa.
$$
These @{term:def:group/groups} have orders $2^{45}$ and $2^{44}$ respectively.
:::

::: {.proof proves="prop:enriques-level-two-four"}

Well-definedness, additivity and alternation are as in @prop:coble-labelled-picard-extension. Nondegeneracy modulo two identifies the @{term:def:kernel-cokernel} with $K_4$.

For a null @{term:def:based-module} vector $e$ of $U\subset M$ and $a\in e^\perp$, the Eichler isometry
$$
E(e,2a)x=x-2(a,x)e+2(e,x)a-2a^2(e,x)e
$$
belongs to $K_2^\uparrow$ and maps to $\bar e\wedge\bar a$. Its inverse is $E(e,-2a)$, and the same formula with a real parameter supplies a @{term:def:path-connectedness} from the identity, proving @{term:def:closed-cone/cone} preservation. This formula requires one @{term:def:hyperbolic-plane} only; compare [@GHS08, Lemma 3.1]. Reduction of $e^\perp$ is $\bar e^\perp$. Surjectivity of $O(M)\to O(V)$ and transitivity on nonzero @{term:def:isotropic-subspace/isotropic-vectors} therefore realize every $u\wedge v$ with $q_V(u)=0$ and $b_V(u,v)=0$.

For a [split]{.other-sense} @{term:def:based-module} $e_i,f_i$, $1\le i\le5$, these elements span $\ker\kappa$: they include the forty off-pair @{term:def:based-module} wedges, while
$(e_i+e_j)\wedge(f_i+f_j)$ gives the four independent differences between the five diagonal wedges. The form of $-1_M$ corresponds to $\sum_i e_i\wedge f_i$, of contraction $5=1$, giving all of $\bigwedge^2V$.

For the upper bound on the cone-preserving @{term:def:codomain-of-a-map/image} use the normal-generation theorem for $K_2^\uparrow$: it is generated by conjugates of $1_U\perp(-1)_{E_8(-1)}$ [@All18, proof of Theorem 1.1, arXiv manuscript pp. 6--8]. The associated form is the polar form on the eight-dimensional summand and has contraction $4=0$. Contraction is invariant under conjugation, and $g\mapsto L_g$ is additive. Hence the cone-preserving @{term:def:codomain-of-a-map/image} is exactly $\ker\kappa$.
:::

::: {.corollary #cor:coble-labelled-picard-index title="Every compatible labelled finite action lifts, with the exact integral index"}

For a complex Coble row, let $s=\dim T_0\le n-1\le9$. Then
$$
\operatorname{red}_2(G_\partial^\uparrow)=H,\qquad
[O^\uparrow(M):G_\partial^\uparrow]
=[O(V,q_V):H]\,2^{\binom{s}{2}}.
$$
The same @{term:def:index} formula holds without the @{term:def:closed-cone/cone} condition.
:::

::: {.proof proves="cor:coble-labelled-picard-index"}

Restriction $\ker\kappa\to\operatorname{Alt}^2(T_0,\mathbf F_2)$ is onto. Indeed extend an @{term:def:alternating-form} to $V$; if its contraction is one, choose $0\ne u\in T_0^\perp$ and $v$ with $b_V(u,v)=1$. Adding $u\wedge v$ changes the contraction and vanishes on $T_0\times T_0$. @prop:enriques-level-two-four realizes the correction by an element of $K_2^\uparrow$. Thus $\Delta|_{K_2^\uparrow}$ is onto. Lift any $h\in H$ to $O^\uparrow(M)$ and multiply by a level-two element with the same defect; its corrected lift lies in $G_\partial^\uparrow$. The @{term:def:exact-pair} given by $\Delta$ now gives the @{term:def:index}. The same proof with $K_2$ gives the unrestricted @{term:def:index}.
:::

::: {.proposition #prop:coble-setwise-picard-extension title="Setwise Picard lifting and the eight-boundary bipartition"}

For $(h,\sigma)\in G$, choose a cone-preserving integral lift $g\in O(M)$ and put $A=g\perp\sigma$ on $R_{\QQ}$. It @{term:def:group-orbit/preserves} $R,Q,J$. For $w\in W$, choose $p_w,v_w\in P$ representing $w,A^{-1}w$ under $P/J\cong W$ and put
$$
r_w=Av_w-p_w\in R,\qquad
F_A(w,w')=2(r_w,p_{w'})\bmod2.
$$
This is a well-defined @{term:def:alternating-form} on $W$. Some level-two correction of $g$ makes $A(P)=P$ if and only if
$$
F_A\qty{\ker(W\to T_0),W}=0.
$$
Thus every compatible pair lifts when $t$ is @{term:def:injective-map/injective}. When $\ker t=\mathbf F_2\mathbf1$, put $q_0=\tfrac12\sum d_i\in Q$ and choose $d\in D$ with $q_0-d\in P$. A compatible pair lifts precisely when
$$
\sigma\bar d=\bar d
\quad\text{in }D/(2D+\ZZ\sum d_i).
$$
This class is an intrinsic subset of boundary labels modulo complementation.

For the eight-boundary surface obtained by blowing up a $4\times4$ grid on $\mathbf P^1\times\mathbf P^1$, the boundary-permutation @{term:def:codomain-of-a-map/image} of the @{term:def:hsd-arithmetic-subgroup/arithmetic} Picard @{term:def:group-orbit/stabilizer} is exactly
$$
(S_4\times S_4)\rtimes C_2\subset S_8,
$$
of order $1152$ and @{term:def:index} $35$. The invariant K3 @{term:def:lattice/lattice} allows all $S_8$ by @thm:coble-finite-boundary-group.
:::

::: {.proof proves="prop:coble-setwise-picard-extension"}

Changes of the representatives in $P/J$ alter $r_w$ by elements of $J$, and $J$ pairs integrally with $P$. This proves independence; $2P\subset R$ makes the displayed expression integral. Expanding the pairings of $Av_w,Av_{w'}$ and $p_w,p_{w'}$ proves symmetry. The vector $k=K_S=-\sum d_i$ is @{term:def:characteristic-vector/characteristic} on both $P$ and $R$ and is fixed by $A$. Hence
$$
2(r_w,p_w)=(Av_w)^2-p_w^2-r_w^2
\equiv(r_w,k)-r_w^2=0\pmod2.
$$
Thus $F_A$ is @{term:def:alternating-form/alternating}. It vanishes identically exactly when each $r_w$ pairs integrally with $P$, hence lies in $P=P^*$; equal @{term:def:covolume/covolumes} then give $A(P)=P$.

Replacing $A$ by $(u\perp1_D)A$ with $u\in K_2^\uparrow$ adds to $F_A$ the @{term:def:pullback-of-divisor/pullback} of $L_u|_{T_0}$ under $W\to T_0$. The surjectivity proved in @cor:coble-labelled-picard-index says that all such @{term:def:alternating-form/alternating-forms} occur. An @{term:def:alternating-form} on $W$ descends to $T_0$ exactly when it annihilates the @{term:def:kernel-cokernel} in both variables. This proves the criterion.

If that @{term:def:kernel-cokernel} is spanned by $w_0=(0,\mathbf1)$, use $p_0=q_0-d$ for its two representatives. Then $r_{w_0}=d-\sigma d$. Its defect against every word vanishes exactly when $d-\sigma d\in P$, by unimodularity. The formula for $D\cap P$ in @prop:coble-mukai-lattice gives the stated condition, independent of the choice of $d$.

In the grid model let $H_1,H_2$ be the ruling classes and $E_{ij}$ the sixteen exceptional classes. The four row boundaries sum to $4H_1-\sum E_{ij}$ and the four column boundaries to $4H_2-\sum E_{ij}$. Taking $d$ to be the sum of the four row half-classes gives
$$
q_0-d=(\sum B_{\rm columns}-\sum B_{\rm rows})/4=H_2-H_1\in P.
$$
Therefore $\bar d$ is exactly the unordered partition into the two sets of four @{term:def:base-scheme/fibers}. Its @{term:def:group-orbit/stabilizer} is the stated subgroup. The preceding necessary and sufficient criterion realizes every compatible action preserving it and excludes all others, giving both the @{term:def:codomain-of-a-map/image} and its @{term:def:index}.
:::

### The one-boundary inertia comparison

::: {.proposition #prop:coble-unpolarized-inertia-comparison title="The two integral actions do not determine one another on the unpolarized cover stack"}

Take the stack whose objects are smooth complex one-boundary Coble covers $f:X\to S$ with their deck @{term:def:endomorphism-monoid/involution}, and whose @{term:def:cells/morphisms} are commuting cover @{term:def:isomorphism-of-objects/isomorphisms}. No @{term:def:numerical-polarization/polarization} is included in this statement. At an object put
$$
G_S=\operatorname{im}(\Aut(S)\to O(M)),\qquad
J_S=\Aut(f:X\to S,\iota).
$$
Then
$$
\operatorname{im}\qty{\ker(J_S\to O(T))\to O(M)}=G_S\cap K_2.
$$
On its @{term:def:unnodal-coble-point-set/unnodal} locus the natural integral @{term:def:permutation-representation/representation} on $M$ does not factor through the @{term:def:codomain-of-a-map/image} of the @{term:def:permutation-representation/representation} on $T$. The @{term:def:permutation-representation/representation} on $T$ does not factor through the @{term:def:codomain-of-a-map/image} on $M$ either. The mod-two factorization stated after @thm:coble-finite-boundary-group does hold.
:::

::: {.proof proves="prop:coble-unpolarized-inertia-comparison"}

Here $P=\ZZ K_S\perp M$ and $I=\ZZ r\perp M(2)$, where $r=-f^*K_S$ is the ramification class of square $-2$. Thus
$$
A_I=\langle r/2\rangle\perp M/2M.
$$
The discriminant anti-isometry $A_I\cong A_T$ is preserved by every cover automorphism. Trivial action on $T$ therefore forces trivial mod-two action on $M$, proving one inclusion.

For the reverse inclusion, let $a\in\Aut(S)$ have action $w\in G_S\cap K_2$. The isometry $1_{\ZZ r}\perp w(2)$ on $I$ is discriminant-trivial and glues with $1_T$ to an integral isometry of $H^2(X,\ZZ)$. It is Hodge since $I$ is algebraic. It takes $f^*H$ to $f^*(a^*H)$ for an @{term:def:ample-line-bundle} $H$ on $S$, so it takes a Kähler class to a Kähler class. Effective global Torelli gives a unique automorphism of $X$ with this action [@Huy16, Chapter 7, Theorem 5.3]. Its cohomological action @{term:def:commutative-diagram/commutes} with that of $\iota$, so uniqueness makes it commute with $\iota$ and descend to a cover automorphism. Its $T$-action is trivial and its $M$-action is $w$.

For an @{term:def:unnodal-coble-point-set/unnodal-coble-surface}, $G_S$ contains the infinite level-two subgroup $W_{10}(2)$ [@CD12, Theorem 3.5 and Remark 3.6]. Thus inertia contains elements trivial on $T$ but nontrivial on $M$, obstructing the first integral factorization. The deck @{term:def:endomorphism-monoid/involution} is trivial on $M$ and equals $-1_T$ on $T$, obstructing the reverse factorization. These are statements about the same unpolarized cover stack. Passing to a polarized enhancement requires its own @{term:def:group-orbit/stabilizers} and @{term:def:kernel-cokernel} calculation.
:::

::: {.question #qst:coble-mukai-naturality title="Geometric Coble--Mukai images and comparison of the actual family representations"}


Research: [research#673](https://github.com/dzackgarza/research/issues/673).

For a @{term:def:terminal-coble-surface/terminal} K3-type @{term:def:coble-surface} use the [exact]{.other-sense} @{term:def:lattice/lattices} $P=\Pic(S)$, $Q=P+\sum_i\ZZ\,\beta_i/2$ and $M=\CM(S)$ of @def:coble-mukai-lattice. The abstract @{term:def:lattice/lattice} is $E_{10}$ in every @{term:def:characteristic-of-field/characteristic} by @prop:coble-mukai-lattice, so its discriminant is zero.

Over $\CC$, @prop:coble-labelled-picard-extension, @cor:coble-labelled-picard-index and @prop:coble-setwise-picard-extension determine the @{term:def:codomain-of-a-map/images} in $O(M)$ of Picard isometries fixing or permuting the boundary, including the genuine mod-four test and the eight-boundary bipartition. The invariant K3 @{term:def:lattice/lattice} is $Q(2)$ at every @{term:def:period-map/period}, and its finite compatible @{term:def:group/group} is $O(A_I)\times S_n$ by @prop:coble-invariant-boundary-code and @thm:coble-finite-boundary-group.

For each connected family problem fixed in @qst:coble-n-moduli-comparison, determine the corresponding geometric [images]{.other-sense} inside these @{term:def:arithmetic-group/arithmetic-groups}. Construct the Coble--Mukai local system, specify the same @{term:def:base-scheme/base} stack for its @{term:def:permutation-representation/representation} and the invariant and anti-invariant K3 @{term:def:permutation-representation/representations}, and determine their @{term:def:kernel-cokernel/kernels} and forgetting maps for labelled and unlabelled boundaries and each chosen polarized enhancement. A factorization through another @{term:def:permutation-representation/representation}'s @{term:def:codomain-of-a-map/image} requires the corresponding containment of @{term:def:kernel-cokernel/kernels}.

The universal integral factorization already fails on the unpolarized one-boundary cover stack by @prop:coble-unpolarized-inertia-comparison, while the labelled mod-two factorization holds by @thm:coble-finite-boundary-group. Determine the remaining [comparisons]{.other-sense} on the actual polarized and multi-boundary family objects, including the relation to the @{term:def:group/groups} in @def:gamma-co-groups. A surface automorphism @{term:def:codomain-of-a-map/image}, a Picard extension @{term:def:group/group} and universal monodromy are separate @{term:def:permutation-representation/representations} [even]{.other-sense} when they act on isometric @{term:def:lattice/lattices}.
:::

The @{term:def:coble-surface/coble-surfaces} with finite @{term:def:endomorphism-monoid/automorphism-group} are classified, in nine @{term:def:isomorphism-of-objects/isomorphism} classes in @{term:def:characteristic-of-field/characteristic} $p\neq2$, by their @{term:def:effective-irreducible-root/dual-graph} of @{term:def:effective-irreducible-root/effective-irreducible-roots}: @{term:def:coble-surface/coble-surfaces} with finite @{term:def:endomorphism-monoid/automorphism-group} (@sec-coble-finite-automorphism).

## The Dolgachev-Zhang classification

::: {.definition #def:coble-elliptic-rational-type title="Elliptic and rational types" defines="elliptic type with respect to $E$; elliptic type; rational type; rational-type-with-respect-to-e|rational type with respect to $E$"}

Let $X$ be a @{term:def:coble-surface}, let $E$ be a $(-1)$-curve on $X$ with blowdown $\pi\colon X\to Y$, and assume that $p_a(-2K_X + 2E) = 1$.
Write $\abs{-2K_X + 2E} = \abs{M} + P$, where $\abs{M}$ is the mobile part and $P$ is the fixed part.
Then $X$ is of @{term:def:coble-elliptic-rational-type} if $p_a(M) = 1$, and of @{term:def:coble-elliptic-rational-type/rational-type-with-respect-to-e} if $p_a(M) = 0$ [@DZ99, 2.1].
A @{term:def:coble-surface} is of @{term:def:coble-elliptic-rational-type/elliptic-type} if it is of Halphen type or of Jacobian type, and of @{term:def:coble-elliptic-rational-type/rational-type} if it is not of @{term:def:coble-elliptic-rational-type/elliptic-type} (see [@DZ99, 2.9]).
:::

::: {.theorem #thm:coble-elliptic-type-classification title="Coble surfaces of elliptic type"}

A @{term:def:coble-surface} of @{term:def:coble-elliptic-rational-type/elliptic-type} admits a birational @{term:def:cells/morphism} onto a surface $Y$ such that $\abs{-K_Y}$ has exactly one member and a general member of the mobile part of $\abs{-2K_Y}$ is a smooth [elliptic]{.other-sense} curve.
After a birational contraction to a model of @{term:def:coble-elliptic-rational-type/elliptic-type} with respect to a $(-1)$-curve, the two constructions are the following.

- Halphen type: as a blowup of singular points, and their infinitely near points, of a non-multiple @{term:def:base-scheme/fibre} of a @{term:def:relatively-minimal-fibration/relatively-minimal} @{term:def:halphen-surface-index} with one @{term:def:multiple-fibre}, of multiplicity $2$;

- Jacobian type: as a blowdown of some disjoint sections, and possibly of components of one @{term:def:base-scheme/fibre}, of a blown-up rational [elliptic]{.other-sense} fibration with a section.

A @{term:def:coble-surface} of @{term:def:coble-elliptic-rational-type/elliptic-type} admits a birational @{term:def:cells/morphism} onto $\PP^2$ [@DZ99, Thm. 4.3].
:::

::: {.proof proves="thm:coble-elliptic-type-classification"}
By [@DZ99, Definitions 2.6 and 2.9], one may first contract to a model $X$ of the indicated type with respect to an exceptional curve $E$.
Contracting $E$ gives $Y$ with $\abs{-2K_X+2E}$ pulled back from $\abs{-2K_Y}$.
The uniqueness of the anticanonical member and genus-one mobile part are the [elliptic]{.other-sense} case of [@DZ99, §2.1].
The general moving member is smooth by the [elliptic]{.other-sense} pencil construction and, in the case of positive moving square, the construction of [@DZ99, Theorem 2.8].
For the index-two pencil, [@DZ99, Theorem 2.5 and Definition 2.6] give the blowup on a non-multiple singular @{term:def:base-scheme/fibre}.
For the Jacobian fibration, [@DZ99, Theorem 2.8 and Remark 2.9] describe the blowups on the @{term:def:base-scheme/fibres} and the contractions of the disjoint sections and @{term:def:base-scheme/fibre} components.
Finally [@DZ99, Theorem 4.3] gives a plane contraction, which can be composed with the initial @{term:def:cells/morphism}.
:::

::: {.theorem #thm:dz-k3-type-criterion title="K3 type criterion"}

Let $X$ be a @{term:def:coble-surface} with $M^2 = 0$, for $M$ as in @def:coble-elliptic-rational-type.

- If $X$ is of Halphen type, obtained from a @{term:def:relatively-minimal-fibration/relatively-minimal} Halphen surface $Y_m$ of @{term:def:halphen-surface-index/index} $2$ (@def:halphen-surface-index) by one blowup of a singular point on its non-multiple @{term:def:base-scheme/fibre} $F$, then $X$ is of K3 type if and only if $F$ has type $I_n$, $\II$, $\III$ or $\IV$.

- If $X$ is of Jacobian type, obtained from a [minimal]{.other-sense} Jacobian @{term:def:halphen-surface-index} by blowing up a singular point of one @{term:def:base-scheme/fibre} $F$ and at least one singular point, with its infinitely near points, of another @{term:def:base-scheme/fibre} $F_1$, then $X$ is of K3 type if and only if each of $F$ and $F_1$ has type $I_n$, $\II$, $\III$ or $\IV$.

[@DZ99, Thm. 6.5]
:::

::: {.proof proves="thm:dz-k3-type-criterion"}
In the index-two case the relevant @{term:def:base-scheme/fibre} represents $-2K_{Y_m}$.
After blowing up its singular point the anti-bicanonical member is the total transform less twice the exceptional divisor.
A component of multiplicity greater than one persists on its @{term:def:strict-transform}.
For a reduced Kodaira @{term:def:base-scheme/fibre} the blowup at a singular point subtracts two from multiplicity two or three and leaves a reduced divisor.
The reduced singular @{term:def:base-scheme/fibres} are precisely $I_n$ for $n\geq1$, $\II$, $\III$ and $\IV$.
In the Jacobian case the two @{term:def:base-scheme/fibres} together represent the anti-bicanonical class.
The same test applies separately over their disjoint supports, including the successive centres specified in [@DZ99, Theorem 6.5].
That criterion gives necessity and sufficiency for the prescribed models.
:::

::: {.lemma #lem:dz-k3-type-double-cover title="K3 type and the double cover"}

For a @{term:def:coble-surface} $X$ the following are equivalent:

1. $\abs{-2K_X}$ contains a reduced divisor;

2. there is a double cover $\tilde X \to X$ with $\tilde X$ a @{term:def:k3-surface/k3-surface} with at most @{term:def:ordinary-double-point/ordinary-double-points}.

[@DZ99, Lem. 6.2]
:::

::: {.proof proves="lem:dz-k3-type-double-cover"}
Let $B$ be a reduced member.
By [@DZ99, Lemma 1.4] its only singularities are transverse double points.
Take the square root $\OO_X(-K_X)$ of $\OO_X(B)$ and form the corresponding cover.
The local equation over a crossing is $z^2=xy$, giving an @{term:def:ordinary-double-point}.
The @{term:def:canonical-bundle/canonical-sheaf} is trivial and $H^1(\OO_{\tilde X})=H^1(\OO_X)\oplus H^1(\omega_X)=0$.
Resolution @{term:def:group-orbit/preserves} these properties because the singularities are rational double points.

Conversely a normal double cover of the smooth surface is @{term:def:flat-morphism/flat}, since the @{term:def:codomain-of-a-map/source} is Cohen--Macaulay.
Its trace splitting has the form $\OO_X\oplus L^{-1}$, and normality makes the branch member of $\abs{2L}$ reduced.
Triviality of the @{term:def:canonical-bundle/canonical-sheaf} makes the @{term:def:pullback-of-divisor/pullback} of $K_X+L$ trivial.
Taking the @{term:not:lattice-basic-invariants} gives $2(K_X+L)\sim0$, so the branch member lies in $\abs{-2K_X}$, as in [@DZ99, Lemma 6.2].
:::

## Rational log Enriques surfaces of index 2

::: {.definition #def:rational-log-enriques title="Rational log Enriques surface of exact global index two" defines="rational log Enriques surface of exact global index $2$; index"}

A @{term:def:rational-log-enriques} is a normal @{term:def:projective-variety/projective} rational surface $\bar X$ with at worst quotient singularities for which
$$
\omega_{\bar X}^{[2]}\cong\OO_{\bar X},
\qquad \omega_{\bar X}\not\cong\OO_{\bar X}.
$$
Thus two is the least positive integer $m$ for which the reflexive power $\omega_{\bar X}^{[m]}$ is trivial. This is a global linear-equivalence condition, not merely the local Cartier-index condition $2K_{\bar X}$ Cartier. In this rational surface setting $K_{\bar X}$ must in fact fail to be Cartier somewhere, as the @{term:def:discrepancy} argument below shows; additional Du Val singularities have local @{term:def:index-of-log-del-pezzo-surface/index} one and are permitted unless explicitly excluded [@DZ99, §6, paragraph before Prop. 6.4].
:::

::: {.theorem #thm:coble-log-enriques-resolution title="The log Enriques resolution criterion"}

Work over $\CC$. The @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of every rational @{term:def:projective-variety/projective} log @{term:def:enriques-surface} of [exact]{.other-sense} global @{term:def:rational-log-enriques/index} two is a @{term:def:coble-surface} with a unique nonzero reduced anti-bicanonical divisor. For a @{term:def:coble-surface} $X$ with a nonzero reduced divisor $D\in\abs{-2K_X}$, the following more precise assertions hold.

1. The following are equivalent:
   * $X$ is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of a rational @{term:def:projective-variety/projective} log @{term:def:enriques-surface} (@def:rational-log-enriques) of [exact]{.other-sense} global @{term:def:rational-log-enriques/index} $2$ (additional Du Val singularities permitted);
   * the intersection matrix of the components of $D$ is @{term:def:definiteness/negative-definite};
   * every connected component of $D$ is either one $(-4)$-curve or a chain with two $(-3)$-ends and only $(-2)$-curves between them.
When these conditions hold, $D$ is the unique member of $\abs{-2K_X}$, and a @{term:def:projective-variety/projective} birational contraction $\pi:X\to Y$ of exactly its components exists. When $X$ is the given @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, every exceptional graph outside $D$ is an [ordinary]{.other-sense} crepant Du Val ADE configuration; contracting those additional graphs is optional, not part of the anti-bicanonical contraction.
2. The singularity obtained by contracting a connected component of [length]{.other-sense} $r$ is $\frac1{4r}(1,2r-1)$, and its local index-one [canonical]{.other-sense} cover is an $A_{2r-1}$ point. The residual @{term:def:endomorphism-monoid/involution} on that cover is quasi-étale, fixing its vertex and acting freely elsewhere.
3. A @{term:def:coble-surface} is @{term:def:terminal-coble-surface/terminal} exactly when its unique anti-bicanonical divisor $D$ is reduced and a disjoint union of $(-4)$-curves. In that case, contracting all of $D$ produces a rational log @{term:def:enriques-surface} with only $1/4(1,1)$ singularities. Conversely, a rational normal @{term:def:projective-variety/projective} surface $Y$ with $2K_Y\sim0$ and a nonempty singular set consisting of $1/4(1,1)$ points has a @{term:def:terminal-coble-surface/terminal} Coble @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} whose entire anti-bicanonical divisor is exceptional. The same conclusion holds if additional Du Val points are allowed: their crepant exceptional curves are disjoint from, and do not belong to, that divisor. A partial contraction that leaves some component of $D$ uncontracted does not satisfy $2K_Y\sim0$.
4. Let $n$ be the total number of components of $D$, and let $a$ be the sum of the @{term:def:rank-of-free-module/ranks} of the additional crepant ADE configurations in a @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} as in (1). Then $n+a\le10$, necessarily; this inequality is not an existence or moduli classification.

The first three assertions are the corrected form of [@DZ99, Prop. 6.4], retaining the global log Enriques input required by the proof of its (1) and the full-divisor contraction in the converse of its (3).
:::

::: {.proof proves="thm:coble-log-enriques-resolution"}

*The intersection matrix.* By [@DZ99, Lem. 1.4], $D$ is simple normal crossing with smooth rational components; the proof of that lemma excludes cycles, so the @{term:def:nodal-curve/dual-graph} is a forest. If $C_i$ has valency $d_i$, then $D\cdot C_i=C_i^2+d_i$. @{term:not:divisor-adjunction/initial-adjunction} and $D\sim-2K_X$ give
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
On a linear chain, vanishing forces all coefficients to agree and the endpoint coefficients to vanish, so $Q$ is @{term:def:definiteness/negative-definite}. On a cycle all valencies are two, and $Q(1,\ldots,1)=-2n+2n=0$, so it is not @{term:def:definiteness/negative-definite}. If a vertex has valency at least three, put coefficient $3$ there, coefficient $1$ on three distinct neighbours, and zero elsewhere. Since $C_i^2=d_i-4$, the central diagonal contribution is at least $-9$ and those of the three neighbours total at least $-9$, while the three chosen off-diagonal pairs of terms contribute $18$ and every remaining contribution is nonnegative. Hence $Q(x)\ge-9-9+18=0$, so negative definiteness excludes a fork. This proves the [equivalence]{.other-sense} of the two descriptions in (1), and also uniqueness: if $F$ is the componentwise common part of $D$ and an effective $E\sim D$, put $A=D-F$ and $B=E-F$. Then $A$ is supported on $D$, and $A\sim B$ with no common component between $A$ and $B$. If $A\ne0$, then $A^2<0$ by negative definiteness, whereas $A^2=A\cdot B\ge0$; hence $A=0$. Then $B\sim0$, and projectivity forces $B=0$, so $E=D$.

*Projectivity.* Let $H$ be @{term:def:ample-line-bundle} and solve $Ma=-(H\cdot C_i)_i$. [Split]{.other-sense} $a$ into positive and negative parts. If the nonpositive part $a_-$ is nonzero, then
$$
0\le a_-^{T}Ma=a_-^{T}Ma_-+a_-^{T}Ma_+<0,
$$
using $(Ma)_i=-H\cdot C_i<0$, off-diagonal nonnegativity, and negative definiteness. Thus every $a_i\ge0$. Put $L=H+\sum_i a_iC_i$. It has @{term:def:degree-line-bundle-curve/degree} $0$ on every $C_i$, positive @{term:def:degree-line-bundle-curve/degree} on every other @{term:def:irreducible-closed-subset/irreducible} curve, and
$$
L^2=L\cdot H>0,
$$
so $L$ is @{term:def:nef-cone/nef} and big. Also $(X,D/2)$ is klt and $K_X+D/2\sim_{\QQ}0$. Now $M$ is integral and [invertible]{.other-sense}, so the coefficients $a_i$ are rational; take $m_0$ for which $m_0L$ is Cartier. Since $mL-(K_X+D/2)\sim_{\QQ}mL$ is @{term:def:nef-cone/nef} and big for every positive $m$, the basepoint-free theorem [@KM98, Thm. 3.3] gives a further multiple $m=km_0$ for which $|mL|$ is basepoint-free. Its map is generically finite because $L$ is big. In @{term:def:characteristic-of-field/characteristic} zero, the general @{term:def:base-scheme/fibre} of its Stein factorization is a reduced finite connected set, hence one point; the factor $X\to Y$ is consequently birational and contracts precisely $D$. No component is a $(-1)$-curve, so it is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}.

*The global relation.* With compatible @{term:def:canonical-bundle/canonical-divisors}, $2K_X+D=\operatorname{div}(f)$ pushes forward to $2K_Y=\operatorname{div}(f)$. Thus $2K_Y$ is Cartier and linearly trivial, and pulling back gives
$$
K_X=\pi^*K_Y-\tfrac12D.
$$
The displayed crepant identity and the klt property of $(X,D/2)$ imply that $Y$ is klt, hence has quotient surface singularities [@KM98, Prop. 4.18]. More explicitly, the Hirzebruch–Jung calculation in (2) identifies the @{term:def:codomain-of-a-map/image} of a length-$r$ component of $D$ as $\frac1{4r}(1,2r-1)$, and $Y$ is smooth elsewhere. At the @{term:def:codomain-of-a-map/image} of each component of $D$, the nonintegral @{term:def:discrepancy} means that $K_Y$ is not Cartier; together with $2K_Y\sim0$, this gives [exact]{.other-sense} global @{term:def:rational-log-enriques/index} two. This proves sufficiency in (1).

*Necessity and the crepant distinction.* Let $\pi:X\to Y$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of any rational @{term:def:projective-variety/projective} log @{term:def:enriques-surface} of [exact]{.other-sense} global @{term:def:rational-log-enriques/index} two, without assuming in advance that $X$ is Coble, with full exceptional set $\{E_i\}$, where $K_X=\pi^*K_Y+\sum b_iE_i$. The matrix $N=(E_i\cdot E_j)$ is @{term:def:definiteness/negative-definite}, $E_i^2\le-2$, and $b_i\in\frac12\ZZ$ because $2K_Y$ is Cartier. Klt gives $b_i>-1$, while @{term:not:divisor-adjunction/adjunction} gives $K_X\cdot E_i\ge0$, equivalently $Nb\ge0$. If the positive part $b_+$ were nonzero, then
$$
0\le b_+^{T}Nb=b_+^{T}Nb_++b_+^{T}Nb_-<0.
$$
Thus every $b_i$ is either $0$ or $-1/2$. Let $D_0$ be the reduced sum for which $b_i=-1/2$; then $2K_X+D_0\sim0$. If $D_0=0$, the @{term:def:canonical-bundle/canonical-class} of the smooth rational surface $X$ would be @{term:def:torsion-module/torsion} in $\operatorname{Pic}(X)$, which is impossible. Hence $D_0\ne0$. Its intersection matrix is a negative-definite principal submatrix of $N$. Applying the preceding common-part argument to $D_0$ and any effective divisor linearly equivalent to it gives
$$
\abs{-2K_X}=\{D_0\}.
$$
If $A\in\abs{-K_X}$, then $2A=D_0$ by this uniqueness, contradicting the nonzero reduced divisor $D_0$. Thus $X$ is Coble, proving the unconditional minimal-resolution assertion; any given reduced anti-bicanonical divisor $D$ equals $D_0$. Moreover, if $K_Y$ were Cartier, all discrepancies would be integral and hence zero, giving the already excluded case $D_0=0$. This proves the non-Cartier assertion in the definition on this rational locus.

If $E_i$ is crepant, so that $b_i=0$, the same equation $Nb\ge0$ gives $K_X\cdot E_i=\sum_{j\ne i}b_jN_{ij}\le0$. @{term:not:divisor-adjunction/initial-adjunction} gives $K_X\cdot E_i\ge0$, hence $K_X\cdot E_i=0$. Therefore $E_i^2=-2$ and $D\cdot E_i=0$, so the additional exceptional graphs form [ordinary]{.other-sense} Du Val ADE configurations disjoint from $D$, rather than components of it.

*The local cover.* For $r=1$ the quotient is $1/4(1,1)$. For $r\ge2$, the negative continued fraction satisfies, inductively,
$$
[3,\underbrace{2,\ldots,2}_{r-2},3]=\frac{4r}{2r-1},
$$
which identifies $\frac1{4r}(1,2r-1)$; the same formula also holds at $r=1$ as $[4]$. Let $g$ act with weights $(1,2r-1)$ on $(u,v)$. Its action on a two-form has character $\zeta^{2r}=-1$, whose @{term:def:kernel-cokernel} is $\langle g^2\rangle$. The invariants under that @{term:def:kernel-cokernel} satisfy
$$
2a+(4r-2)b\equiv0\pmod{4r}
\quad\Longleftrightarrow\quad a\equiv b\pmod{2r},
$$
so are generated by $A=u^{2r}$, $B=v^{2r}$, $C=uv$, subject to $AB=C^{2r}$. This is the $A_{2r-1}$ singularity. The residual @{term:def:endomorphism-monoid/involution} sends $(A,B,C)$ to $(-A,-B,-C)$, fixes only $(0,0,0)$ on this hypersurface, and is @{term:def:free-group-action/free} away from it. Therefore the [canonical]{.other-sense} cover is quasi-étale, not étale; the $A_1$ case is included at $r=1$.

@{term:def:terminal-coble-surface/initial-terminal} specialization and partial contractions. The forward implication of [@DZ99, Prop. 6.4(2)] gives the unique reduced disjoint $(-4)$ configuration. Conversely, that configuration rules out a nontrivial blowdown of a @{term:def:coble-surface}: if $X'\to X$ were a composition of blowups with $X'$ Coble, any nonzero anti-bicanonical $D'$ on $X'$ would push forward to a singular member of $\abs{-2K_X}$ by [@DZ99, Lem. 1.9(1)], contradicting uniqueness of the smooth $D$. For the converse in (3), let $\pi:X\to Y$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, with reduced exceptional divisor $E=\sum_iE_i$. Each local model has one disjoint smooth rational $(-4)$-curve, so @{term:not:divisor-adjunction/adjunction} gives $K_X\cdot E_i=2$. Write $K_X=\pi^*K_Y+\sum_i a_iE_i$. Then $-4a_i=2$, hence $a_i=-1/2$ and $2K_X+E=\pi^*(2K_Y)\sim0$. If $A\in\abs{-2K_X}$, each intersection $A\cdot E_i=-4$ is negative, so $A-E$ is effective and linearly equivalent to zero; projectivity gives $A=E$. If $A\in\abs{-K_X}$, then $2A=E$ because $\abs{-2K_X}=\{E\}$; this contradicts reducedness of $E$. Thus $X$ is a smooth @{term:def:projective-variety/projective} rational @{term:def:coble-surface}, with unique reduced disjoint $(-4)$-anti-bicanonical divisor $E$, and is @{term:def:terminal-coble-surface/terminal} by the blowdown argument just given; the whole of $E$ is exceptional. Finally, let a @{term:def:terminal-coble-surface} undergo a contraction $\rho$ of only part of $D$. Since $2K_X+D\sim0$, pushforward gives $2K_{\rho(X)}\sim-\rho_*D$. If any component remains, $\rho_*D$ is a nonzero effective divisor, so this class is not trivial. The global relation arises precisely when the entire anti-bicanonical divisor is contracted.

*Numerical bound.* Blow up every node of $D$ to obtain $\tau:X'\to X$. Then $D'=\tau^*D-\sum_j2F_j\sim-2K_{X'}$, where $F_j$ ranges over the new exceptional curves. Every component of $D'$ has square $-4$, and the components are disjoint, so $X'$ is @{term:def:terminal-coble-surface/terminal} (see [@DZ99, Prop. 6.4(4)]) and
$$
K_{X'}^2=-n,\qquad \rho(X')=10-K_{X'}^2=10+n
$$
by Noether's formula for the smooth rational surface $X'$. The divisor $D'$ is smooth because its components are disjoint smooth rational curves, so the double cover $S\to X'$ branched over $D'$ is smooth; it is K3 by [@DZ99, Lem. 6.2]. @{term:def:pullback-of-divisor/initial-pullback} of $\operatorname{Pic}(X')$ contributes @{term:def:rank-of-free-module/rank} $10+n$ to $\operatorname{Pic}(S)$, because $\pi_*\pi^*=2$ on divisor classes. Each additional crepant ADE tree is disjoint from the branch divisor and lifts to two disjoint copies; differences of corresponding components span an anti-invariant negative-definite rank-$a$ sublattice @{term:def:orthogonal-complement/orthogonal} to that @{term:def:pullback-of-divisor/pullback} @{term:def:lattice/lattice}. Consequently $20\ge\rho(S)\ge10+n+a$.
:::

::: {.example #ex:coble-local-index-is-not-global-log-enriques title="Local index two does not imply global log Enriques"}

Let $Y=\mathbb P(1,1,4)$ over $\CC$.
:::

::: {.lemma #lem:weighted-plane-local-and-global-index title="The canonical class of $\mathbb P(1,1,4)$"}

The surface $Y$ of @ex:coble-local-index-is-not-global-log-enriques is normal, @{term:def:projective-variety/projective}, rational, and has exactly one singular point, of type $1/4(1,1)$, whose local [canonical]{.other-sense} Cartier @{term:def:index-of-log-del-pezzo-surface/index} is two. Its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} is $\mathbb F_4$, with exceptional negative section $s$ and ruling @{term:def:base-scheme/fibre} $f$. Then
$$
s^2=-4,\qquad f^2=0,\qquad s\cdot f=1,\qquad K_{\mathbb F_4}=-2s-6f.
$$
The exceptional @{term:def:discrepancy} is $-1/2$, but $-K_{\mathbb F_4}=2s+6f$ is effective and $K_{\mathbb F_4}^2=8$, so $\mathbb F_4$ is not Coble. Equivalently $\mathcal O_Y(2K_Y)\simeq\mathcal O_Y(-12)\not\simeq\mathcal O_Y$, although $2K_Y$ is Cartier. Thus the displayed hypothesis missing from the original wording of [@DZ99, Prop. 6.4(3)] is essential.
:::

::: {.proof proves="lem:weighted-plane-local-and-global-index"}

The scalar $\mu_4$ chart has invariants $\CC[u^4,u^3v,u^2v^2,uv^3,v^4]$, the @{term:def:closed-cone/cone} over the degree-four rational normal curve. Its resolution is $\mathcal O_{\mathbb P^1}(-4)$, giving $s^2=-4$. @{term:not:divisor-adjunction/initial-adjunction} gives $K\cdot f=-2$ and $K\cdot s=2$, hence $K=-2s-6f$. @{term:not:divisor-adjunction/initial-adjunction} on $s$ gives $K\cdot s=2$, and [comparison]{.other-sense} with $K=\pi^*K_Y+as$ gives $-4a=2$, the stated @{term:def:discrepancy}. The scalar action multiplies a two-form by $\zeta^2$, so $2K_Y$ is Cartier; it is not trivial in the weighted-projective class @{term:def:group/group}. A @{term:def:terminal-coble-surface} with one @{term:def:coble-boundary-component/boundary-component} instead has $K^2=-1$.
:::


## Dolgachev-Kondo geometry of the degree 2 polarization

::: {.proposition #prop:coble-degree-two-branch-geometry title="The branch geometry of a degree 2 polarization"}

Let $S$ be a smooth one-boundary @{term:def:coble-surface} with no $(-2)$-curves, and let $h = [F_1 + F_2] \in \Pic(S)$ be a @{term:def:coble-polarization-classes} given by two @{term:def:isotropic-subspace/isotropic-classes} with $F_1\cdot F_2=1$.
Then $\abs{2h}$ defines a @{term:def:cells/morphism} $\phi_h\colon S \to \PP^4$ whose @{term:def:codomain-of-a-map/image} $\mathsf{D}$ is a $4$-nodal quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface}.
Let $\sigma$ be its deck transformation, and let $C \in \abs{-2K_S}$ be the anti-bicanonical curve.

1. $\Fix(\sigma)$ is the union of a smooth curve $\bar W$ of genus $4$ and three isolated points.
2. $\phi_h(C) = \theset{q}$ is a singular point of $\mathsf{D}$, and the other three singular points of $\mathsf{D}$ are the @{term:def:codomain-of-a-map/images} of the isolated fixed points.
3. $\bar W$ meets $C$ in two points.
4. $W \definedas \phi_h(\bar W)$ has $p_a(W) = 5$ and a double point at $q$, and it is the @{term:def:complete-intersection-variety} of a net of quadrics.

So a @{term:def:coble-surface} is obtained as a degeneration of an @{term:def:enriques-surface} when the branch curve $W$ of $\phi_h$ passes through a singular point of $\mathsf{D}$ [@DK13, §8, first paragraph].
:::

::: {.proof proves="prop:coble-degree-two-branch-geometry"}
The pair of @{term:def:isotropic-subspace/isotropic-classes} with $F_1\cdot F_2=1$ gives the @{term:def:hyperbolic-plane} used in [@CD12, §3.4, proof of Theorem 3.5].
The resulting map contracts $C$ and is generically of @{term:def:degree-of-finite-morphism/degree} two onto the four-nodal quartic.
In the branch description of Dolgachev and Kondō cited above, the contracted point $q$ is one of the four nodes.
Over the other three the @{term:def:endomorphism-monoid/involution} has isolated fixed points.
Over $q$ the two branches meet the exceptional curve in distinct points, so the fixed curve on $S$ is the normalization of $W$.
The quartic is the intersection of two quadrics, and its branch section is cut by a third.
@{term:not:divisor-adjunction/initial-adjunction} for this $(2,2,2)$ @{term:def:complete-intersection-variety} gives $\omega_W=\OO_W(1)$ of @{term:def:degree-line-bundle-curve/degree} eight, hence $p_a(W)=5$.
Normalization at its one node lowers the genus to four.
Moving the third quadric off $q$ gives the Enriques branch model, since the branch now avoids the four singular points.
:::

::: {.proposition #prop:cuspidal-quintics-enriques title="Cuspidal quintics and Enriques surfaces"}

Let $\mcm_{\cusp}$ be the moduli space of cuspidal plane quintics, the quotient of the cuspidal locus in the parameter space of plane quintics by $\PGL_3$.
Then $\mcm_{\cusp}$ is a rational variety, birationally isomorphic to the moduli space $\mcm_{\En}$ of @{term:def:enriques-surface/enriques-surfaces} (see [@DK13, §4]).
The locus $\mcm'_{5,\cusp}$ of @thm:coble-moduli-rational is a rational variety of dimension $9$ [@DK13, Thm. 4.1].
:::

::: {.proof proves="prop:cuspidal-quintics-enriques"}
For a general cuspidal quintic adjoin its cuspidal tangent to the branch curve.
The resulting sextic defines the double-plane K3 model in Kondō's birational correspondence, recalled in [@DK13, §4 before Theorem 4.1].
That correspondence identifies the rational quintic moduli space birationally with $\mcm_{\En}$.
Requiring a second tangency at a smooth point is Case 1 of the same section, so [@DK13, Theorem 4.1] gives rationality and dimension nine for the indicated locus.
:::

Related: [The research program for $F_{\Co,n}$, $2 \leq n \leq 10$](#sec-coble-families-research-program), Moduli of @{term:def:halphen-surface-index/index} 2 Halphen and @{term:def:halphen-surface-index/rational-elliptic-surfaces} (@sec-halphen-index-2-moduli-program), The Coble cusp correspondence and the @{term:def:cells/morphism} chain (@sec-cusp-correspondence-morphism-chain).
