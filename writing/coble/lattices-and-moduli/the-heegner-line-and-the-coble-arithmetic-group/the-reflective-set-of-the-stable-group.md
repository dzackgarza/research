# The reflective set of the stable group {#sec-gamma-co-reflective-set}

::: {#not:discriminants-of-twists-by-2 .notation title="Discriminants of twists by $2$" defines="$T_\Co^*$; s-en-star|$S_\En^*$"}
$T_\Co = B(2)$ and $S_\En = C(2)$ are @{term:def:form-twist/twists} by $2$ of @{term:def:unimodular/unimodular-lattices}, so their @{term:def:metric-dual/duals} @{term:not:discriminants-of-twists-by-2} and @{term:not:discriminants-of-twists-by-2/s-en-star} are obtained by dividing by two,
$$
T_\Co^* = \tfrac12 T_\Co \subset T_\Co\tensor\bQ,
\qquad
S_\En^* = \tfrac12 S_\En
,
$$
and $A_L = L^*/L = (\tfrac12 L)/L\cong L/2L$.
Under that identification the discriminant action of $g\in\Orth(L)$ is reduction modulo $2$, so
$$
\rho_L(g) = \id \quad\Longleftrightarrow\quad g\equiv\id \pmod 2
.
$$
The pairing of two vectors of $L^*$ lies in $\tfrac12\ZZ$.
By @def:2elementary-roots, the roots of the $2$-elementary @{term:def:lattice/lattice} $T_\Co$ are the @{term:def:2elementary-roots/short-roots}, of square $-2$, and the @{term:def:2elementary-long-root/long-roots}, of square $-4$ and @{term:def:lattice-divisibility/divisibility} $2$.
:::

::: {.definition #def:reflective-set title="The reflective set of an arithmetic group" defines="reflective set"}

Let $T$ be an @{term:def:even-lattice} and $\Gamma\leq\Orth(T)$. The @{term:def:reflective-set} of $\Gamma$ is the set of @{term:def:saturation/primitive-vectors} $v\in T$ with $v^2\neq0$ whose @{term:def:reflection-in-a-vector/reflection} $s_v\colon x\mapsto x-2\frac{(x,v)}{v^2}v$ is an element of $\Gamma$.
:::

::: {.proposition #prop:gamma-co-reflective-set title="The reflective set of the stable Coble group"}

Let $T_\Co = B(2)$ be the Coble @{term:def:lattice/lattice} of @prop:tco-as-twist, @{term:def:even-lattice/even} of @{term:def:signature} $(2,9)$ and determinant $-2048$, so that every @{term:def:saturation/primitive-vector} of $T_\Co$ has @{term:def:lattice-divisibility/divisibility} $2$ (@lem:divisibilityAlwaysTwoTco), and let $\widetilde\Orth^+(T_\Co) = \Orth^+(T_\Co)\intersect\ker\rho_{T_\Co}$, with $\Orth^+(T_\Co) = \Theta_\bR(T_\Co)$ of @def:lattice-spinor-kernels and $\spinornorm_\bR$ the real spinor @{term:def:spinor-norm/norm} of @def:spinor-norm.
Write $s_v$ for the @{term:def:reflection-in-a-vector/reflection} of @def:spinor-norm in a nonisotropic vector $v$.
Then, for a @{term:def:saturation/primitive} $v$, $s_v$ is an isometry of $T_\Co$ exactly for $v^2\in\{2,-2,4,-4\}$, and among those:

1. if $v^2 = -2$ then $s_v\in\widetilde\Orth^+(T_\Co)$; hence the @{term:def:2elementary-roots/short-roots} generate a subgroup
   $$
   W(T_\Co) \definedas \generators{\,s_v \;:\; v \in T_\Co,\ v^2 = -2\,}
   \iscontainedin \widetilde\Orth^+(T_\Co)
   ,$$
   which is infinite;
2. if $v^2 = 2$ or $v^2 = 4$ then $s_v\notin\Orth^+(T_\Co)$, hence $s_v\notin\widetilde\Orth^+(T_\Co)$; for $v^2 = 2$ one has in addition $s_v\in\ker\rho_{T_\Co}$, and for $v^2 = 4$ never;
3. if $v^2 = -4$ then $s_v\in\Orth^+(T_\Co)$ and $s_v\notin\ker\rho_{T_\Co}$.

Consequently the @{term:def:reflective-set} of $\widetilde\Orth^+(T_\Co)$ is exactly the set of @{term:def:saturation/primitive} @{term:def:2elementary-roots/short-roots}, which is every vector of square $-2$, and no @{term:def:2elementary-long-root} lies in it.
:::

::: {.proof proves="prop:gamma-co-reflective-set"}

*Integrality.*
A @{term:def:saturation/primitive} $v$ has $\divisibility_{T_\Co}(v) = 2$ (@lem:divisibilityAlwaysTwoTco), so $\beta(v,T_\Co) = 2\ZZ$; then $2\beta(x,v)/\beta(v,v)$ is an integer for every $x\in T_\Co$ exactly when $\beta(v,v)$ divides $4$, because $2\beta(x,v)$ runs over $4\ZZ$ while $\beta(v,v)$ need not divide it.
So for @{term:def:saturation/primitive} $v$ the @{term:def:reflection-in-a-vector/reflection} is integral exactly for $v^2\in\{2,-2,4,-4\}$.
Primitivity cannot be dropped from that clause: $s_v$ depends only on the line $\ZZ v$, so $v = 2w$ with $w^2 = -2$ has $v^2 = -8$ and $s_v = s_w$, which is integral.
The real spinor @{term:def:spinor-norm/norm} of @def:spinor-norm is $\spinornorm_\bR(s_w) = [-\tfrac12\beta(w,w)]$ for any nonisotropic $w$, so $\spinornorm_\bR(s_v)$ is $[-1]$ for $v^2 = 2$, $[1]$ for $v^2 = -2$, $[-2] = [-1]$ for $v^2 = 4$, and $[2] = [1]$ for $v^2 = -4$.

(1) For $v^2 = -2$ the @{term:def:reflection-in-a-vector/reflection} is $s_v(x) = x + \beta(x,v)v$.
The spinor @{term:def:spinor-norm/norm} is $[1]$, so $s_v\in\Theta_\bR(T_\Co)$.
For $x^*\in T_\Co^*$ the pairing $\beta(x^*,v)$ is an integer, because $x^*$ pairs integrally with every element of $T_\Co$ and $v$ lies in $T_\Co$; hence $s_v(x^*)-x^* = \beta(x^*,v)v\in T_\Co$ and $\rho_{T_\Co}(s_v) = \id$.
So $s_v\in\widetilde\Orth^+(T_\Co)$.
The @{term:def:group/group} $W(T_\Co)$ is infinite, because distinct lines $\ZZ v$ give distinct @{term:def:reflection-in-a-vector/reflections} and there are infinitely many such lines: for [odd]{.other-sense} $a\in\ZZ$,
$$
x_a \definedas a\zeta + e' - \tfrac{a^2+1}{2}f'
\qquad\text{has}\qquad
x_a^2 = 2a^2 + 4\cdot\qty{-\tfrac{a^2+1}{2}} = -2
,$$
since $\zeta$ is @{term:def:orthogonal-complement/orthogonal} to the $U(2)$ summand and $\beta(e',f') = 2$ there.

(2) Both squares give $\spinornorm_\bR(s_v) = [-1]$, which is not the identity of $\bR^\times/(\bR^\times)^2$, so $s_v\notin\Theta_\bR(T_\Co)$ and hence $s_v\notin\widetilde\Orth^+(T_\Co)$.
For $v^2 = 2$ the @{term:def:reflection-in-a-vector/reflection} is $s_v(x) = x - \beta(x,v)v$, and $\beta(x^*,v)\in\ZZ$ for $x^*\in T_\Co^*$, so $s_v(x^*)-x^*\in T_\Co$ and $s_v\in\ker\rho_{T_\Co}$: such a @{term:def:reflection-in-a-vector/reflection} is discriminant-trivial and fails only the component condition.
For $v^2 = 4$ it never is.
In the coordinates of $B$ one has $b_B(v,v) = 2$ and $s_v(x) = x - b_B(x,v)v$; $B$ is unimodular and $v$ @{term:def:saturation/primitive}, so $b_B(\cdot,v)$ is unimodular and some $x$ has $b_B(x,v) = 1$, whence
$$
s_v(x) - x = -v \notin 2B
,$$
so $s_v\not\equiv\id\bmod 2$ and $\rho_{T_\Co}(s_v)\neq\id$ — the argument of (3), with the sign of the coefficient reversed.

(3) Let $v^2 = -4$, and write the same @{term:def:reflection-in-a-vector/reflection} in the coordinates of $B$, where $b_B = \tfrac12\beta_{T_\Co}$ and $b_B(v,v) = -2$; then
$$
s_v(x) = x + b_B(x,v)\,v
\qquad (x\in B = T_\Co).
$$
$B$ is unimodular and $v$ is @{term:def:saturation/primitive}, so the functional $b_B(\cdot,v)$ is unimodular and some $x\in B$ has $b_B(x,v) = 1$; for that $x$,
$$
s_v(x) - x = v \notin 2B
,$$
because $v$ is @{term:def:saturation/primitive}.
Under the convention above, $A_{T_\Co} = B/2B$ and $\rho_{T_\Co}(g) = \id$ means $g\equiv\id\bmod 2$; so $\rho_{T_\Co}(s_v)\neq\id$ and $s_v\notin\widetilde\Orth^+(T_\Co)$.
With (2) this excludes the two positive squares and the @{term:def:2elementary-long-root/long-roots}, leaving exactly (1), and the @{term:def:reflective-set} is the @{term:def:2elementary-roots/short-roots}.
:::

::: {.lemma #lem:minus-two-vectors-use-the-two-summand title="Every $(-2)$-vector of $T_\Co$ has odd coefficient on the $\langle2\rangle$ summand"}

Write $T_\Co = \langle\zeta\rangle\perp U(2)\perp E_8(2)$ with $\zeta^2 = 2$ (@prop:coble-transcendental), and let $v = a\zeta + u + w$ with $u\in U(2)$ and $w\in E_8(2)$. Then
$$v^2 \equiv 2a \pmod 4,$$
and consequently every vector of $T_\Co$ of square $-2$ has $a$ [odd]{.other-sense} and in particular $a\neq0$. So

1. no vector of the sublattice $U(2)\perp E_8(2)$ has square $-2$, and no @{term:def:reflection-in-a-vector/reflection} in such a vector lies in $W(T_\Co)$;
2. the @{term:def:reflection-in-a-vector/reflection} in an $E_8(2)$-vector of square $-4$, in particular the @{term:def:reflection-in-a-vector/reflection} used to write $-\id_{E_8(2)}$ as a product of eight of them, is not in $W(T_\Co)$ — it is not [even]{.other-sense} in $\ker\rho_{T_\Co}$ (@prop:gamma-co-reflective-set, part 3).
:::

::: {.proof proves="lem:minus-two-vectors-use-the-two-summand"}

$u^2 = 2ab\cdot2\equiv0\pmod4$ for $u = ae' + bf'$ in $U(2)$ with $e'\cdot f' = 2$, and $w^2\in4\ZZ$ because the form on $E_8(2)$ is twice the @{term:def:even-bilinear-form/even} form on $E_8$; $a^2\equiv a\pmod 2$, so $v^2 = 2a^2 + u^2 + w^2\equiv2a\pmod4$. For $v^2 = -2\equiv2\pmod4$ this gives $2a\equiv2$, that is $a$ [odd]{.other-sense}.

(1) A vector of $U(2)\perp E_8(2)$ has $a = 0$, so its square is divisible by $4$ and is not $-2$; $W(T_\Co)$ is generated by the @{term:def:reflection-in-a-vector/reflections} in the classes of square $-2$ (@prop:gamma-co-reflective-set, part 1).

(2) is that part of the same proposition: for $v^2 = -4$ the @{term:def:reflection-in-a-vector/reflection} lies in $\Orth^+(T_\Co)$ and outside $\ker\rho_{T_\Co}$, while the @{term:def:reflection-in-a-vector/reflections} in the classes of square $-2$ lie in the @{term:def:kernel-cokernel}, so it is not a word in them.

The mod-2 count agrees: of the $1024$ classes of $A_{T_\Co}$ whose $\beta$-square is $-2$ modulo $4$, none has $\zeta$-coefficient zero (`computations/reports/coble_663-rel-level2-shadow-run.txt` computes the same @{term:def:genus/class-set}).
:::

::: {.remark #rmk:longest-element-route-closed title="The block sign and the $E_8(2)$ reflections"}

The block sign $\delta_{E_8}=-\id_{E_8(2)}$, extended by the identity, is the @{term:def:codomain-of-a-map/image} of the longest element of $W(E_8)$. That element is $-\id$, since the @{term:def:exponent-of-abelian-group/exponents} $1,7,11,13,17,19,23,29$ are [odd]{.other-sense} [@Bou08, Chapter VI, §4, no. 10]. Its membership in the short-root @{term:def:group/group} $W(T_\Co)$ is @thm:coble-block-sign-in-w.

By @lem:minus-two-vectors-use-the-two-summand, the @{term:def:reflection-in-a-vector/reflections} generating $W(T_\Co)$ are those in vectors of square $-2$, and every such vector has [odd]{.other-sense} coefficient on $\langle\zeta\rangle$; the @{term:def:reflection-in-a-vector/reflections} in $E_8(2)$'s own vectors have square $-4$ and lie outside $\ker\rho_{T_\Co}$. So the $E_8(2)$ summand carries no generator of $W(T_\Co)$ at all. Every word in short-root @{term:def:reflection-in-a-vector/reflections} representing $\delta_{E_8}$ contains at least one @{term:def:reflection-in-a-vector/reflection} whose root has nonzero $U(2)$-component. Indeed, write $B_0=\langle1\rangle\perp E_8(-1)$ for the @{term:def:orthogonal-complement/orthogonal-complement} of $U$ in $B=T_\Co(1/2)$. After reversing its form, $B_0$ is the @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(8,1)$. Everitt, Ratcliffe and Tschantz (“Right-angled @{term:def:coxeter-polytope/coxeter-polytopes}, @{term:def:hyperbolic-model/hyperbolic} 6-manifolds, and a problem of Siegel”, [Math. Ann. 354 (2012), §2, arXiv:1009.3231v1, pp. 5–7](https://arxiv.org/pdf/1009.3231#page=5)) identify the subgroup generated by norm-one @{term:def:reflection-in-a-vector/reflections} as an index-two subgroup of the time-cone-preserving @{term:not:coble-polarizing-setting/level-two-group}, with the nontrivial coset [represented]{.other-sense} by the longest element of the $E_8$ @{term:def:group-orbit/stabilizer}. Heckman and Rieken ([*An [Odd]{.other-sense} Presentation for W(E6)*, Theorem 2.2 and proof, manuscript pp. 9–10](https://www.math.ru.nl/~heckman/An%20odd%20presentation%20for%20W(E_6).pdf#page=9)) identify the intersection of that @{term:def:group-orbit/stabilizer} with the @{term:not:coble-polarizing-setting/level-two-group} as $\{\pm\id\}$ on its $E_8$ complement. In the diagonal model of @{term:def:signature} $(8,1)$, the @{term:def:characteristic-vector} $(1,\ldots,1,3)$ has square $-1$ and @{term:def:lattice-split/splits} off an @{term:def:even-lattice/even} unimodular @{term:def:definiteness/positive-definite} rank-eight complement. Under this splitting the longest element fixes the @{term:def:two-elementary-isotropic-types/characteristic} line and negates its complement, so it corresponds to $\delta_{E_8}|_{B_0}$. A word using only roots @{term:def:orthogonal-complement/orthogonal} to $U$ would restrict to a word in the norm-one @{term:def:reflection-in-a-vector/reflections} of the sign-reversed $B_0$, contrary to the cited index-two result.
:::

::: {.lemma #lem:root-shadow-residues title="Root residues and the dimension of the level-two shadow"}

Write $T_\Co=B(2)$ with $B=\langle1\rangle\perp E$ and $E=U\perp E_8(-1)$. For $g\in\Orth(T_\Co)$ congruent to the identity modulo $2$, put $h(g)=(g-\id)/2\bmod2$. Define $q(\bar x)=x^2_E/2\bmod2$ on $E/2E$. The shadow $h$ is additive on the level-two congruence subgroup, and the following hold.

1. The residues of the $(-2)$-vectors of $T_\Co$ are exactly $(1,\bar x)$ with $q(\bar x)=1$. There are $496$ such residues, and every one has an integral root representative.
2. The @{term:def:codomain-of-a-map/image} $h(W(T_\Co))$ is the span of the actual root shadows and has dimension $55$. The weaker test $v^2_{T_\Co}\equiv-2\pmod4$ admits $1024$ candidate residues; their shadow matrices span a larger space of dimension $56$.
:::

::: {.proof proves="lem:root-shadow-residues"}

For a root $v=(a,x)$, $v_B^2=-1$ gives $a$ [odd]{.other-sense} and
$$-1\equiv1+2q(\bar x)\pmod4.$$
Thus $q(\bar x)=1$. The weaker congruence modulo $4$ on $T=B(2)$ only forces $a$ [odd]{.other-sense}.

For the count and realization, use a simple-root @{term:def:based-module} of $E_8$ whose @{term:def:coxeter-diagram-edge/edges} are
$$(0,1),(0,2),(2,3),(0,4),(4,5),(5,6),(6,7).$$
Its quadratic form modulo $2$ is
$$q_8(w)=\sum_{i=0}^7w_i+\sum_{(i,j)\text{ an edge}}w_iw_j.$$
The Gauss sum is $16$: summing successively over $w_1,w_2,w_4,w_7$ forces $w_0=1,w_3=0,w_5=0,w_6=1$ and gives four factors of $2$ with positive final sign. Hence $q_8$ has $136$ zeros and $120$ ones. In the coordinate model $E_8=D_8^+$, the $240$ roots are the $112$ vectors with two entries $\pm1$ and the $128$ vectors with entries $\pm1/2$ and an [even]{.other-sense} number of minus signs. Two roots congruent modulo $2E_8$ differ by a vector of square divisible by $8$; Cauchy--Schwarz then forces them to be equal or opposite. They therefore realize all $120$ classes of value one.

The @{term:def:hyperbolic-plane/hyperbolic} factor has three classes of value zero and one of value one, so $q$ has $3\cdot120+136=496$ classes of value one. Write such a class as $(b,c,\bar w)$, choose $w\in E_8$ and put $n=w^2_{E_8}$. If $b=1$, the vector $(1,1,n/2-1,w)$ has the required parity and $B$-square $-1$. If $b=0,c=1$, use $(1,n/2-1,1,w)$. If $b=c=0$, then $q_8(\bar w)=1$; choose its square-two root representative and use $(1,0,0,w)$. This proves (1).

The identity $h(g_1g_2)=h(g_1)+h(g_2)$ follows by multiplying $\id+2h_1$ and $\id+2h_2$ modulo $4$. If $\bar G_B$ is the Gram matrix modulo $2$, then
$$h(s_v)=\bar v\bar v^{\,t}\bar G_B.$$
Right multiplication by $\bar G_B^{-1}$ [preserves]{.other-sense} dimensions. For all candidates $\bar v=(1,x)$, the independent coordinates of $(1,x)(1,x)^t$ are $1,x_i,x_ix_j$ for $i<j$. They are linearly independent as functions on $\bF_2^{10}$, by [evaluation]{.other-sense} at zero, coordinate vectors and sums of two coordinate vectors. Their span has dimension $1+10+\binom{10}{2}=56$.

The @{term:def:polarization/nondegenerate} quadratic space $(E/2E,q)$ is [split]{.other-sense}: its positive Gauss sum gives Arf invariant zero. Explicitly, a nonzero @{term:def:isotropic-subspace/isotropic-vector} and a vector pairing to one [split]{.other-sense} a @{term:def:hyperbolic-plane} after replacing the latter by $v+q(v)u$; iteration and the Gauss-sum sign give five @{term:def:hyperbolic-plane/hyperbolic-planes}. In such coordinates write $q=\sum_{i=1}^5u_iv_i$. A Boolean polynomial $f$ of @{term:def:degree-of-polynomial/degree} at most two vanishing on $q=1$ is a multiple of $1+q$. Indeed, toggle one variable from each of two different @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pairs} while setting both coordinates in a third pair to one. The four [evaluations]{.other-sense} remain on $q=1$, so their second difference kills every cross-pair coefficient. Toggling a single variable then kills every linear coefficient. Thus $f=c+\sum d_i u_iv_i$, and [evaluation]{.other-sense} on each individual pair gives $d_i=c$. There is exactly one relation. The actual root-shadow span therefore has dimension $56-1=55$, proving (2).
:::

::: {.lemma #lem:sign-reduces-to-positive-plane title="The sign element is nine sign changes composed with $-1$ on a positive plane"}

Let $B\cong\latI_{2,9}$ be the @{term:def:unimodular/unimodular-lattice} with $T_\Co = B(2)$ (@prop:tco-as-twist), and write
$$B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle,\qquad u_i^2 = 1,\quad c_j^2 = -1,$$
the @{term:def:orthogonal-complement/orthogonal} normal form of $\latI_{2,9}$. Then $c_1,\dots,c_9$ are pairwise @{term:def:orthogonal-complement/orthogonal} vectors of square $-2$ in $T_\Co$, the nine @{term:def:reflection-in-a-vector/reflections} $s_{c_j}$ lie in $W(T_\Co)$, and
$$\iota = -\id_{T_\Co} = \epsilon\cdot s_{c_1}\cdots s_{c_9},\qquad
\epsilon\definedas -\id_{\langle u_1,u_2\rangle}\oplus\id_{\langle c_1,\dots,c_9\rangle}.$$
So $\iota\in W(T_\Co)$ if and only if $\epsilon\in W(T_\Co)$.


:::

::: {.proof proves="lem:sign-reduces-to-positive-plane"}

$T_\Co = B(2)$ means $\beta_{T_\Co} = 2b_B$, so a $B$-basis vector of square $-1$ has $T_\Co$-square $-2$, and the displayed @{term:def:orthogonal-sum/orthogonal} decomposition is a $\ZZ$-basis of pairwise @{term:def:orthogonal-complement/orthogonal} vectors. The @{term:def:reflection-in-a-vector/reflection} of $T_\Co$ in $c_j$ is $x\mapsto x + \beta(x,c_j)c_j = x + 2b_B(x,c_j)c_j$, integral because $\beta(c_j,T_\Co)\subseteq 2\ZZ$, so $s_{c_j}\in W(T_\Co)$ by @prop:gamma-co-reflective-set, part 1.
Their product is $-1$ on $\langle c_1,\dots,c_9\rangle$ and $+1$ on its @{term:def:orthogonal-complement/orthogonal-complement}, and composing with $\epsilon$ gives $-\id_{T_\Co}$ on both pieces.
Multiplication by an element of $W(T_\Co)$ is a bijection of $\Orth(T_\Co)$, so $\iota\in W(T_\Co)$ exactly when $\epsilon\in W(T_\Co)$.
:::

::: {.proposition #prop:kernel-exceeds-short-roots title="The congruence kernel is strictly larger than the short-root reflection group"}

Let $g\in T_\Co$ span the $\langle 2\rangle$ summand of $T_\Co = \langle 2\rangle\oplus U(2)\oplus E_8(2)$, and let $s_g(x) = x-(x\cdot g)g$ be the @{term:def:reflection-in-a-vector/reflection} in it. Then

1. $s_g$ is an integral isometry of $T_\Co$, and $s_g\in\ker\rho_{T_\Co}$;
2. $s_g\notin\Orth^+(T_\Co)$, while $W(T_\Co)\subseteq\Orth^+(T_\Co)$;
3. hence $\ker\rho_{T_\Co}\neq W(T_\Co)$, and the @{term:def:reflection-in-a-vector/reflection} @{term:def:index} that remains is the one inside $\widetilde\Orth^+(T_\Co) = \ker\rho_{T_\Co}\intersect\Orth^+(T_\Co)$.
:::

::: {.proof proves="prop:kernel-exceeds-short-roots"}

(1) $g^2 = 2$, and $x\cdot g\in 2\Z$ for every $x\in T_\Co$: the three summands of the decomposition are mutually @{term:def:orthogonal-complement/orthogonal} and each has all its pairings [even]{.other-sense}, so every pairing in $T_\Co$ is @{term:def:even-lattice/even}. Hence $s_g(x) = x-(x\cdot g)g$ is integral, and being a @{term:def:reflection-in-a-vector/reflection} it is an isometry with $s_g^2 = \id$. For $x\in T_\Co$ the difference $s_g(x)-x = -(x\cdot g)g$ lies in $2T_\Co$, so $s_g\equiv\id\bmod 2$ and $\rho_{T_\Co}(s_g) = \id$, under the convention that $\rho_{T_\Co}(h) = \id$ means $h\equiv\id\bmod 2$ (proof of @prop:gamma-co-reflective-set, part (3)).

(2) The class of a @{term:def:reflection-in-a-vector/reflection} in $\pi_0\Orth(T_\Co\tensor\RR) = \pi_0\Orth(2)\times\pi_0\Orth(9)$ is read off from the sign of its square. If $v^2<0$ then the @{term:not:hyperbolic-polytope-setting/mirror} $v^\perp$ contains a @{term:def:maximal-positive-definite-subspace/maximal} @{term:def:definiteness/positive-definite} $2$-plane (@def:maximal-positive-definite-subspace) on which $s_v$ is the identity, so $s_v$ @{term:def:group-orbit/preserves} the @{term:def:free-module-orientation/orientation} of the positive part; if $v^2>0$ then a @{term:def:maximal-positive-definite-subspace/maximal} @{term:def:definiteness/positive-definite} $2$-plane containing $v$ is preserved by $s_v$, which acts on it with determinant $-1$. So every @{term:def:reflection-in-a-vector/reflection} in a vector of square $-2$ lies in $\Orth^+(T_\Co)$, hence $W(T_\Co)\subseteq\Orth^+(T_\Co)$, while $s_g$ has $g^2 = 2$ and does not.

(3) By (1) $s_g\in\ker\rho_{T_\Co}$ and by (2) $s_g\notin\Orth^+(T_\Co)$, so $\ker\rho_{T_\Co}$ is not contained in $\Orth^+(T_\Co)$; since $W(T_\Co)$ is contained there, the two @{term:def:group/groups} differ.
:::

::: {.lemma #lem:coble-2adic-closure-short-roots title="The $2$-adic closure of the short-root reflections contains $\Gamma(8)$"}

Let $B=\latI_{2,9}$ and let $W_0\subseteq W(T_\Co)$ be the subgroup generated by the @{term:def:reflection-in-a-vector/reflections} $s_v$ in the @{term:not:lattice-basic-invariants} $-1$ vectors $v\in B$ whose coordinates in the [diagonal]{.other-sense} @{term:def:based-module} lie in $\{-1,0,1\}$. There are $3\,282$ such vectors and, since $s_v=s_{-v}$, $1\,641$ distinct @{term:def:reflection-in-a-vector/reflections}. Write
$$
\Gamma(2^k)=\ker\qty{\Orth(B)\to\Orth(B/2^kB)},\qquad
B_2=B\tensor\ZZ_2,
$$
and let
$$
\Gamma_{\ZZ_2}(2^k)=\ker\qty{\Orth(B_2)\to\Orth(B_2/2^kB_2)}
$$
be the compact local congruence subgroup. Thus $\Gamma(2^k)=\Orth(B)\cap\Gamma_{\ZZ_2}(2^k)$. The closure of $W_0$ in $\Orth(B_2)$ contains $\Gamma(8)$, and
$$
\delta_{E_8},\qquad -\id_{T_\Co},\qquad \epsilon'=\delta_{E_8}(-\id_{T_\Co})
\;\in\; W_0\cdot\Gamma(16).
$$
:::

::: {.proof proves="lem:coble-2adic-closure-short-roots"}

Integral pivot words are recorded in `computations/reports/coble_766_rel_mod16_independent.py`. It uses the diagonal unimodular form and exactly 1641 @{term:def:reflection-in-a-vector/reflections} in @{term:not:lattice-basic-invariants} $-1$ vectors with coordinates in $\{-1,0,1\}$, up to sign. Each inserted pivot is the reduction of an integral word: it starts with these @{term:def:reflection-in-a-vector/reflections}, then uses squares, commutators and multiplication by inverses of already inserted pivots. The leading pivots at levels $2,4,8$ number $55,54,55$ respectively. In particular the 55 pivots at level $8$ certify the full third layer. The script sifts both signs to the identity modulo $16$. Its block sign is taken on the @{term:def:orthogonal-complement/orthogonal-complement} of the @{term:def:characteristic-of-field/characteristic} positive unit $c=(3,0,1,1,1,1,1,1,1,1,0)$ in the diagonal $I_{1,8}$ on coordinates $0,2,\dots,9$. That complement is @{term:def:even-lattice/even} @{term:def:definiteness/negative-definite} unimodular of @{term:def:rank-of-free-module/rank} eight, hence $E_8(-1)$; the remaining three coordinates (the line of $c$ and the other positive and negative @{term:def:based-module} vectors) give $\langle1\rangle\perp U$. This is therefore the required integral block sign up to conjugation. The full root @{term:def:group/group} is normal, so the resulting local membership and full third layer transport to the stipulated marking.


The subgroup collection in `computations/reports/coble_663-rel-lemma-c.py` uses the diagonal model $B=I_{2,9}$ and the isometry $T_\Co\cong B(2)$. It transports the block sign and collects leading matrices of integral words, closing the pivot set under squares and commutators. The block sign's negative eigenspace is $E_8(-1)$. The collected @{term:def:rank-of-free-module/ranks} are $(55,54,55)$; the positive-plane sign $\epsilon$ lies in the resulting @{term:def:codomain-of-a-map/image} modulo $16$, whereas @{term:def:reflection-in-a-vector/reflection} in the positive unit vector $e_0$ does not.

The layers of the computed @{term:def:codomain-of-a-map/image} are $(55,54)$ modulo $8$ and $(55,54,55)$ modulo $16$. For the local @{term:def:group/group}, if $g=1+2^j A\in\Gamma_{\ZZ_2}(2^j)$ with $j\ge2$ and $A\in\operatorname{Mat}_{11}(\ZZ_2)$, the orthogonality equation in the diagonal unimodular @{term:def:based-module} gives $A_{ij}=A_{ji}\bmod2$ and, by dividing its diagonal equations by $2^{j+1}$, $A_{ii}=0\bmod2$. Thus $\Gamma_{\ZZ_2}(2^j)/\Gamma_{\ZZ_2}(2^{j+1})$ embeds in the space of @{term:def:alternating-form/alternating} $11$ by $11$ matrices of dimension $55$. The $55$ integral pivots at level eight therefore fill the local quotient $\Gamma_{\ZZ_2}(8)/\Gamma_{\ZZ_2}(16)$. The trace condition is automatic and does not explain the @{term:def:rank-of-free-module/rank} $54$ in the second layer. $\delta_{E_8}$, $\epsilon'$ and $-\id$ all reduce to the identity against the pivot set of the level-sixteen @{term:def:codomain-of-a-map/image}.

For the closure, the third layer being full is enough. For $j\ge2$ the squaring map
$$
\Gamma_{\ZZ_2}(2^j)/\Gamma_{\ZZ_2}(2^{j+1})\longrightarrow\Gamma_{\ZZ_2}(2^{j+1})/\Gamma_{\ZZ_2}(2^{j+2}),\qquad [g]\longmapsto[g^2],
$$
@{term:def:group-orbit/preserves} leading matrices, because $g=\id+2^jA$ gives $g^2\equiv\id+2^{j+1}A\pmod{2^{j+2}}$. Squares of elements of $W_0\cap\Gamma(2^j)$ lie in $W_0\cap\Gamma(2^{j+1})$, so the $55$ integral witnesses at level eight supply all $55$ leading matrices at every level $j\ge3$. Given $x\in\Gamma_{\ZZ_2}(8)$, first choose a word in $W_0\cap\Gamma(8)$ agreeing with $x$ modulo $16$, then correct its [discrepancy]{.other-sense} by a word in $W_0\cap\Gamma(16)$, and continue. The resulting products converge to $x$ in $\Orth(B_2)$. Hence the closure contains $\Gamma_{\ZZ_2}(8)$ and therefore the integral subgroup $\Gamma(8)$. Since $\Gamma(16)\subseteq\Gamma(8)$, the three named elements lie in the closure.

The exponential and logarithm give inverse bijections between $4\operatorname{Mat}_{11}(\ZZ_2)$ and $I+4\operatorname{Mat}_{11}(\ZZ_2)$. If $A^\dagger$ denotes @{term:def:adjoint-morphism/adjoint} with respect to the Gram matrix of $B_2$, then $g^\dagger=g^{-1}$ implies $(\log g)^\dagger=-\log g$, and conversely $A^\dagger=-A$ implies $(\exp A)^\dagger=(\exp A)^{-1}$. Thus the local logarithm restricts to
$$
\log\colon\Gamma_{\ZZ_2}(4)\isoto4\mathfrak{so}(B_2).
$$
:::

::: {.theorem #thm:coble-block-sign-in-w title="The block sign and $-\id$ lie in the short-root reflection group"}

Let $T_\Co=\langle2\rangle\perp U(2)\perp E_8(2)=B(2)$ with $B=\latI_{2,9}$, and let $W(T_\Co)$ be the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the $(-2)$-vectors of $T_\Co$, that is, by $s_v(x)=x+2b_B(x,v)v$ for $v\in B$ with $v^2=-1$. Then
$$
\delta_{E_8}\definedas\id_{\langle2\rangle\perp U(2)}\oplus(-\id_{E_8(2)})\in W(T_\Co),
\qquad
-\id_{T_\Co}\in W(T_\Co).
$$
Consequently $\epsilon'=\delta_{E_8}(-\id_{T_\Co})$ and $\epsilon=-\id_{\langle u_1,u_2\rangle}\oplus\id_{\langle c_1,\dots,c_9\rangle}$ of @lem:sign-reduces-to-positive-plane lie in $W(T_\Co)$, and $W(T_\Co)$ has finite @{term:def:index} in $\Orth(B)$.
:::

::: {.proof proves="thm:coble-block-sign-in-w"}

Step 0. @{term:def:reflection-in-a-vector/initial-reflection} and spinor characters. For $v\in B$ with $v^2=-1$, $s_v(x)-x=2b_B(x,v)v\in2B$, so $W(T_\Co)\subseteq\Gamma(2)$, and $gs_vg^{-1}=s_{gv}$ makes $W(T_\Co)$ normal in $\Orth(B)$. The rational spinor @{term:def:spinor-norm/norm} $\Theta_\QQ$ below satisfies $\Theta_\QQ(s_v)=[b_B(v,v)]=[-1]=\det s_v$, so $\Theta_\QQ=\det$ on $W(T_\Co)$.

On $B$ the block sign is $\id_{\langle1\rangle\perp U}\oplus(-\id_{E_8(-1)})$, with determinant $(+1)^3(-1)^8=1$; it acts as the identity on the rank-three summand $\langle1\rangle\perp U$, of @{term:def:signature} $(2,1)$, so it fixes a @{term:def:definiteness/positive-definite} plane pointwise and lies in $\SO(B)\cap\SO(2,9)^0$.

The conventions for spin lifts are those of @sec-clifford-lifting. In the Clifford algebra $C(B_\QQ)$, with $u^2=b_B(u,u)$ for $u\in B_\QQ$, an element $c$ acts by the twisted [adjoint]{.other-sense} formula $c\cdot b=cb(c')^{-1}$, and $N(c)=c\bar c$. For a vector $u$ of nonzero square, $u'=-u$, so $u\cdot b=-ubu^{-1}=s_u(b)$; for an [even]{.other-sense} element, $c'=c$ and the action is conjugation. $\pi\colon\Spin(B_\QQ)\to\SO(B_\QQ)$ is this action on the [even]{.other-sense} elements with $N(c)=1$. Its @{term:def:kernel-cokernel} is $\{\pm1\}$: an [even]{.other-sense} element that @{term:def:commutative-diagram/commutes} with every vector is a scalar (O'Meara, *Introduction to Quadratic Forms*, 54:4), and $N(\alpha)=\alpha^2=1$. The spinor @{term:def:spinor-norm/norm} is O'Meara's $\theta$ (§55): $\theta(s_{u_1}\cdots s_{u_r})=[u_1^2\cdots u_r^2]\in\QQ^\times/(\QQ^\times)^2$, well defined and multiplicative, with @{term:def:kernel-cokernel} $\mathrm{O}'(V)$ on the rotations; it is the $\Theta_\QQ$ used above. Every $\sigma\in\mathrm{O}'(B_\QQ)$ lifts: write $\sigma=s_{u_1}\cdots s_{u_{2k}}$ (a rotation is a product of an [even]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections}, O'Meara 43:3), choose $\alpha\in\QQ^\times$ with $\alpha^2=\prod_iu_i^2$, and put $x=u_1\cdots u_{2k}/\alpha$. Then $N(x)=\prod_iu_i^2/\alpha^2=1$ (the identity $(u_1\cdots u_r)(u_r\cdots u_1)=\prod_iu_i^2$ of O'Meara p. 137), and $\pi(x)=\sigma$ because the signs of the $2k$ factors $-ubu^{-1}$ cancel. Write
$$
\Spin_B\definedas\{x\in\Spin(B_\QQ):xBx^{-1}=B\},\qquad \mathrm{O}'(B)\definedas\SO(B)\cap\ker\theta .
$$
Then $\pi(\Spin_B)=\mathrm{O}'(B)$, with @{term:def:kernel-cokernel} $\pm1$, because a lift of an element of $\SO(B)$ stabilizes $B$ by definition. Over $\RR$ the elements of $\mathrm{O}'(B)$ have positive spinor @{term:def:spinor-norm/norm}, so $\mathrm{O}'(B)\subseteq\SO(2,9)^0$. The real spinor @{term:def:spinor-norm/norm} is not the criterion for a rational spin lift. Take a root $r$ of $E_8(-1)$ and a vector $c$ of square $-1$ in the diagonal unimodular model of $B$. Both @{term:def:reflection-in-a-vector/reflections} preserve $B$: $s_r(x)=x+b_B(x,r)r$ and $s_c(x)=x+2b_B(x,c)c$. Both preserve the oriented positive-plane component, since each reflecting vector is negative. Their product $s_rs_c$ therefore lies in $\SO(B)\cap\SO(2,9)^0$, but $\theta(s_rs_c)=[-2][-1]=[2]\neq1$, so it has no rational spin lift.

Both elements lie in $\mathrm{O}'(B)$, by their @{term:def:reflection-in-a-vector/reflection} decompositions. For $\delta_{E_8}$, take pairwise @{term:def:orthogonal-complement/orthogonal} roots $r_1,\dots,r_8$ of $E_8(-1)$, each of square $-2$: $\delta_{E_8}=s_{r_1}\cdots s_{r_8}$ and $\theta(\delta_{E_8})=[-2]^8=[1]$. For $-\id_{T_\Co}s_v$, take an @{term:def:orthogonal-complement/orthogonal} integral @{term:def:based-module} $e_1,\dots,e_{11}$ of $B$: $-\id_{T_\Co}=s_{e_1}\cdots s_{e_{11}}$, so $\theta(-\id_{T_\Co})=\prod_i[e_i^2]=[\det B]=[-1]$, while $\theta(s_v)=[-1]$; the product is $[1]$.

The lifts can be written down. $x_\delta\definedas r_1\cdots r_8/16$ satisfies $N(x_\delta)=\prod_ir_i^2/256=1$ and $x_\delta bx_\delta^{-1}=\delta_{E_8}(b)$, so $x_\delta\in\Spin_B$ lifts $\delta_{E_8}$. It is moreover a unit of the integral Clifford algebra $C(B)$: in the model $B=\langle1\rangle\perp U\perp E_8(-1)$ with $E_8=D_8^+\subset\QQ^8$ and the roots $f_1\pm f_2,\dots,f_7\pm f_8$, one has $(f_{2i-1}+f_{2i})(f_{2i-1}-f_{2i})=-2f_{2i-1}f_{2i}$, so $x_\delta=f_1\cdots f_8$, which is $\pm$ the volume element of the @{term:def:unimodular/unimodular-lattice} $E_8(-1)$. So $x_\delta$ also lies in the @{term:def:group/group} $\Spin(B)(\Z)$ of @sec-clifford-lifting. $x_v\definedas e_1\cdots e_{11}v$, an [even]{.other-sense} product of twelve vectors of $B$, satisfies $N(x_v)=\prod_ie_i^2\cdot v^2=(\det B)(-1)=1$ and $x_vbx_v^{-1}=s_{e_1}\cdots s_{e_{11}}s_v(b)=-s_v(b)$, so it lies in $\Spin(B)(\Z)\subseteq\Spin_B$ and lifts $-\id_{T_\Co}s_v$. These four identities, the integrality of $x_\delta$ in $C(B)$, and the sign $ubu^{-1}=-s_u(b)$ are checked by [exact]{.other-sense} [arithmetic]{.other-sense} in `computations/reports/coble_663-rel-spin-lifts.py` (output `coble_663-rel-spin-lifts-run.txt`).

Step 1, finite @{term:def:index}. $\Gamma=\Orth(B)\cap\SO(2,9)^0$ is an @{term:def:irreducible-closed-subset/irreducible} @{term:def:hsd-arithmetic-subgroup/arithmetic} [lattice]{.other-sense} in the simple @{term:def:group/group} $\SO(2,9)^0$ of real @{term:def:rank-of-free-module/rank} $2$ and finite centre (Borel--Harish-Chandra, in the form of Witte Morris, “Introduction to @{term:def:arithmetic-group/arithmetic-groups-2}”, arXiv:math/0106063v6, Theorem 1.3.9: for $G\subseteq\mathrm{SL}(\ell,\RR)$ a product of simple Lie @{term:def:real-lie-group/groups} with $G\cap\mathrm{SL}(\ell,\QQ)$ dense in $G$, $G\cap\mathrm{SL}(\ell,\Z)$ is a @{term:def:lattice/lattice}; here $G=\SO(2,9)^0$ in the @{term:def:based-module} of $B$, the identity component of the $\QQ$-group $\SO(B_\QQ)$, whose rational points are dense, and $G\cap\mathrm{SL}(11,\Z)=\Gamma$ because $B$ is unimodular). $W(T_\Co)\cap\Gamma$ is normal in $\Gamma$. It is infinite: in the model $B=\langle a\rangle\perp U\perp E_8(-1)$ (an @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(2,9)$, hence isometric to $B$), with $a^2=1$, @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pair} $e,f$, and roots $r,r'$ of $E_8(-1)$ with $r\cdot r'=1$, the vectors $v=a+r$ and $w=a+f+r'$ have $v^2=w^2=-1$ and $v\cdot w=2$, so $s_vs_w$ acts on the @{term:def:hyperbolic-coxeter/lorentzian} plane $\langle v,w\rangle$ as a [hyperbolic]{.other-sense} element; $(s_vs_w)^2\in\Gamma$ has infinite order. It is not central, the centre of $\Gamma$ being finite. By the Margulis normal subgroup theorem (Witte Morris, “Introduction to @{term:def:arithmetic-group/arithmetic-groups-2}”, arXiv:math/0106063v6, Theorem 17.1.1, where it is attributed to Margulis, “Discrete Subgroups of Semisimple Lie @{term:def:real-lie-group/initial-groups}”, Theorem VIII.2.6) $W(T_\Co)\cap\Gamma$ has finite @{term:def:index} in $\Gamma$. Since $\Gamma$ has @{term:def:index} two in $\SO(B)$ and $\det$ is onto on both $W$ and $\Orth(B)$, $W(T_\Co)$ has finite @{term:def:index} in $\Orth(B)$; so $W(T_\Co)\cap\SO(B)$ has finite @{term:def:index} in $\SO(B)$, and $\widetilde W\definedas\pi^{-1}(W(T_\Co)\cap\SO(B))\subseteq\Spin_B$ has finite @{term:def:index} in $\Spin_B$, because $\pi(\Spin_B)=\mathrm{O}'(B)\supseteq W(T_\Co)\cap\SO(B)$ with @{term:def:kernel-cokernel} $\pm1$ (Step 0); it contains $\pm1$.

**Step 2, congruence.** Let $G=\Spin(B_\QQ)$, absolutely simple and simply connected of type $B_5$, of rational @{term:def:witt-index} and $\QQ$-rank two, and take $S=\{\infty\}$. The centrality theorem for spin @{term:def:group/groups} (Kneser, *Normalteiler ganzzahliger Spingruppen*, J. reine angew. Math. 311/312 (1979), 191--214; as stated in Prasad--Rapinchuk, *Developments on the congruence subgroup problem after the work of Bass, Milnor and Serre*, §5.1, manuscript pp. 12--13) applies since the form is @{term:def:polarization/nondegenerate} in eleven variables and $\rank_\RR G=2$. The primary rank-two centrality argument is also available in Raghunathan, *On the congruence subgroup problem*, Publ. Math. IHÉS 46 (1976), Theorem (3.15)(ii), p. 132: the intersection of the congruence @{term:def:kernel-cokernel} with the closure of $G(\QQ)^+$ is central there. Here $G(\QQ)^+=G(\QQ)$ by the Kneser--Tits theorem over global fields (as stated in Prasad--Rapinchuk, §3.5), so the closure is the whole @{term:def:hsd-arithmetic-subgroup/arithmetic} completion and the entire @{term:def:kernel-cokernel} is central. Raghunathan's Remark (6.19), p. 152, explicitly states Kneser's spin-group centrality result with hypotheses $n\ge5$ and total $S$-rank at least two. The same Kneser--Tits theorem supplies the Margulis--Platonov hypothesis. Theorem 2(1), manuscript p. 9, identifies the central congruence @{term:def:kernel-cokernel} with the @{term:def:metric-dual/dual} of the metaplectic @{term:def:kernel-cokernel}. Alternatively, Prasad--Rapinchuk, “Computation of the metaplectic @{term:def:kernel-cokernel}”, Publ. Math. IHÉS 84 (1996), pp. 91--92, gives this identification under centrality and perfectness; $G(\QQ)$ is @{term:def:polarization/perfect} since it is rationally @{term:def:isotropic-subspace/isotropic} of type $B_5$. Their Main Theorem, p. 92, gives trivial metaplectic @{term:def:kernel-cokernel} at a real place where the real @{term:def:group/group} is not topologically simply connected. Here the [maximal]{.other-sense} compact subgroup of $\Spin(2,9)$ is $(\Spin(2)\times\Spin(9))/\{\pm1\}$, with fundamental @{term:def:group/group} $\ZZ$. Thus $C(S,G)=1$, and the $S$-arithmetic and $S$-congruence topologies on $G(\QQ)$ agree.

$\Spin_B$ is an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} of this kind. For each prime $p$ put $G_p\definedas\pi_p^{-1}(\mathrm{O}'(B_p))\subseteq\Spin(B_{\QQ_p})$, the @{term:def:group-orbit/stabilizer} of $B_p=B\otimes\Z_p$; it is open, as the preimage of the open subgroup $\mathrm{O}'(B_p)$, and compact, because $\pi_p$ is a continuous surjection of $\Spin(B_{\QQ_p})$ onto the @{term:def:closed-subset/closed} subgroup $\mathrm{O}'(B_{\QQ_p})$ with finite @{term:def:kernel-cokernel}, hence open (open mapping theorem) and proper. Then $\Spin_B=G(\QQ)\cap\prod_pG_p$. The finite-index subgroup $\widetilde W$ of Step 1 is open in the $S$-arithmetic topology, hence in the congruence topology: there is an open subgroup $U=\prod_{p\mid N}U_p\times\prod_{p\nmid N}G_p$ of $\prod_pG_p$, for some $N=2^am$ with $m$ [odd]{.other-sense}, such that $\widetilde W\supseteq G(\QQ)\cap U$.

Step 3, [odd]{.other-sense} local @{term:def:codomain-of-a-map/images}. Write $W'\definedas W(T_\Co)\cap\SO(B)$; it lies in $\mathrm{O}'(B)$ because $\theta=\det$ on $W(T_\Co)$, and $\widetilde W=\pi^{-1}(W')$. Fix an [odd]{.other-sense} prime $\ell$. $B_\ell$ is unimodular, $r\colon\SO(B_\ell)\to\SO_{11}(\F_\ell)$ is reduction, $\Omega_{11}(\F_\ell)\definedas\mathrm{O}'_{11}(\F_\ell)$, and $K'_\ell$ is the closure of $W'$ in $\SO(B_\ell)$.

(a) *Density.* The strong approximation theorem for rotations (O'Meara 104:4; also Miranda--Morrison, *Embeddings of Integral Quadratic Forms*, Theorem 7.2, p. 127) applies to $V=B_\QQ$ ([regular]{.other-sense}, $\dim V\ge3$) with $S$ the set of finite primes, which is @{term:def:definiteness/indefinite} for $V$ because $V_\infty$ has @{term:def:signature} $(2,9)$. For a finite set $T$ of primes and $\varphi_p\in\mathrm{O}'(B_p)$, $p\in T$, it gives $\sigma\in\mathrm{O}'(V)$ arbitrarily close to $\varphi_p$ at $p\in T$ and with $\|\sigma\|_p=1$ at the other primes, in the @{term:not:lattice-basic-invariants} of a @{term:def:based-module} of $B$. Then $\sigma$ and $\sigma^{-1}=G_B^{-1}\sigma^{t}G_B$ are integral, so $\sigma\in\mathrm{O}'(B)$. Hence $\mathrm{O}'(B)$ is dense in $\prod_{p\in T}\mathrm{O}'(B_p)$. Since $W(T_\Co)$ is normal in $\Orth(B)$, $K'_\ell$ is normal in $\mathrm{O}'(B_\ell)$.

(b) *The bottom.* For $u\in B_\ell$ with $u^2\in\Z_\ell^\times$ the @{term:def:reflection-in-a-vector/reflection} $s_u$ @{term:def:group-orbit/preserves} $B_\ell$. Every element of $\Omega_{11}(\F_\ell)$ is a product $s_{\bar u_1}\cdots s_{\bar u_{2k}}$ (O'Meara 43:3) with $\prod_i\bar u_i^2$ a square. Lift each $\bar u_i$ to $u_i\in B_\ell$: $\prod_iu_i^2$ is a unit whose residue is a square, hence a square in $\Z_\ell$ (O'Meara's Local Square Theorem 63:1: in a non-dyadic field $1+4\pi\alpha$ is a square for every integer $\alpha$, so a unit $\varepsilon$ with $\varepsilon\equiv c^2\pmod\ell$ has $\varepsilon/c^2\equiv1\pmod\ell$ a square), and $s_{u_1}\cdots s_{u_{2k}}\in\mathrm{O}'(B_\ell)$ reduces to the given element. So $r(\mathrm{O}'(B_\ell))\supseteq\Omega_{11}(\F_\ell)$; the same lifting without the square condition shows that $r$ is onto $\SO_{11}(\F_\ell)$. Let $H=r(W')$. An element of $W'$ is a word of [even]{.other-sense} [length]{.other-sense} in @{term:def:reflection-in-a-vector/reflections} $s_v$ with $v^2=-1$, so its reduction has spinor @{term:def:spinor-norm/norm} $[(-1)^{2k}]=1$: $H\subseteq\Omega_{11}(\F_\ell)$. $H$ is normalized by $r(\mathrm{O}'(B))$, which equals $r(\mathrm{O}'(B_\ell))$ by (a) and so contains $\Omega_{11}(\F_\ell)$; thus $H\trianglelefteq\Omega_{11}(\F_\ell)$. $H\neq1$: it contains $s_vs_w\neq\id$ for $v=e_2$ and $w=e_2+e_3+e_0$, whose inner product is $-1$. $\Omega_{11}(\F_\ell)$ is simple: Kleidman--Liebeck, *The Subgroup Structure of the Finite [Classical Groups]{.other-sense}*, Theorem 2.1.3, p. 16, gives simplicity of the @{term:def:projective-action/projective} @{term:def:orthogonal-complement/orthogonal} commutator @{term:def:group/group} in dimension at least seven (the spinor @{term:def:kernel-cokernel} in [odd]{.other-sense} @{term:def:characteristic-of-field/characteristic}); in dimension eleven the projectivization has trivial @{term:def:kernel-cokernel}, since the only determinant-one scalar is the identity. Equivalently, Hahn--O'Meara, *The [Classical Groups]{.other-sense} and K-Theory*, Theorem 6.4.27, gives $\mathrm{EO}_{11}(V)=\mathrm{O}'_{11}(V)$ for @{term:def:isotropic-subspace/isotropic} $V$; Theorem 6.3.16, says that every proper normal subgroup of $\mathrm{EO}_n(V)$ lies in its centre, for $V$ @{term:def:isotropic-subspace/isotropic} and not in the listed exceptions ($\mathrm{O}_4$ of @{term:def:witt-index} two, $\mathrm{O}_3(\F_3)$ and @{term:def:group/groups} that are not @{term:def:orthogonal-complement/orthogonal}); every $11$-dimensional quadratic space over $\F_\ell$ is @{term:def:isotropic-subspace/isotropic}; and the centre is trivial, the only scalars of $\Orth_{11}$ being $\pm1$ and $-1$ having determinant $-1$. Hence $H=\Omega_{11}(\F_\ell)$.

(c) *The layers.* Let $\Gamma_\ell(\ell^j)=\ker(\SO(B_\ell)\to\SO(B/\ell^jB))$. For $j\ge1$ the map $\id+\ell^jA\mapsto\bar A$ identifies $\Gamma_\ell(\ell^j)/\Gamma_\ell(\ell^{j+1})$ with $\mathfrak{so}(B/\ell B)=\{A:A^tG_B+G_BA=0\}$, of dimension $55$; it is onto, by the Cayley transform $(\id-\ell^jA/2)^{-1}(\id+\ell^jA/2)\equiv\id+\ell^jA\pmod{\ell^{2j}}$. $\Gamma_\ell(\ell)$ is a pro-$\ell$ @{term:def:group/group} and $\theta$ takes values in a @{term:def:group/group} of @{term:def:exponent-of-abelian-group/exponent} two, so $\Gamma_\ell(\ell)\subseteq\mathrm{O}'(B_\ell)$. For $k\in K'_\ell$ and $\gamma=\id+\ell^jA$ the commutator $k\gamma k^{-1}\gamma^{-1}$ lies in $K'_\ell$, by (a), and is $\equiv\id+\ell^j(\bar k\bar A\bar k^{-1}-\bar A)\pmod{\ell^{j+1}}$. As $\bar k$ runs over $H=\Omega_{11}(\F_\ell)$ these differences span $\mathfrak{so}_{11}(\F_\ell)$ exactly when its $\Omega_{11}(\F_\ell)$-coinvariants vanish. They do: $\mathfrak{so}_{11}(\F_\ell)\cong\Lambda^2V$ is self-dual, so the coinvariants are @{term:def:metric-dual/dual} to the invariants, and an invariant vector corresponds to an invariant @{term:def:alternating-form} on $V$. In the diagonal @{term:def:based-module} of @{term:def:signature} $(2,9)$ every pair of distinct @{term:def:based-module} vectors involving a negative vector has one entry of @{term:not:lattice-basic-invariants} $-1$, say $u$; choose a third negative @{term:def:based-module} vector $t$ @{term:def:orthogonal-complement/orthogonal} to both entries. The product $s_us_t$ has determinant and spinor @{term:def:spinor-norm/norm} one, flips $u$ and fixes the other entry. For the pair of positive @{term:def:based-module} vectors choose $t$ in two negative coordinates with square $+1$ (the equation $a^2+b^2=-1$ has a solution since the sets of squares and of $-1$ minus squares in $\F_\ell$ both have size $(\ell+1)/2$); then $s_us_t$, with $u$ one of the positive vectors, again flips just one entry of the pair and has trivial spinor @{term:def:spinor-norm/norm}. An invariant @{term:def:alternating-form} therefore vanishes on every @{term:def:based-module} pair, since $\ell$ is [odd]{.other-sense}. For $\ell=3,5,7,11,13$ the span is also computed directly, of @{term:def:rank-of-free-module/rank} $55$, over $46$ unipotent elements of $\Orth(B)$ in `computations/reports/coble_663-rel-odd-local-perfection.py` (output `coble_663-rel-odd-local-perfection-run.txt`); their reductions lie in $\Omega_{11}(\F_\ell)$, which contains every unipotent element (Hahn--O'Meara 6.4.21, with 6.4.27). So $K'_\ell\cap\Gamma_\ell(\ell^j)$ maps onto every layer, and $K'_\ell$, being @{term:def:closed-subset/closed}, contains $\Gamma_\ell(\ell)$. With (b), $K'_\ell=r^{-1}(\Omega_{11}(\F_\ell))$.

(d) *$K'_\ell=\mathrm{O}'(B_\ell)$, and it is topologically [perfect]{.other-sense}.* $K'_\ell\subseteq\mathrm{O}'(B_\ell)\subsetneq\SO(B_\ell)$. The last inclusion is [strict]{.other-sense}: take from the diagonal @{term:def:based-module} $u$ of square $1$ and $f_1,f_2$ of square $-1$, choose $a,b\in\Z_\ell$ with $a^2+b^2\equiv c$ for a nonsquare $c$ (every residue is a sum of two squares) and put $w=af_1+bf_2$; then $\theta(s_us_w)=[-(a^2+b^2)]$ differs from $\theta(s_us_{f_1})=[-1]$ by the nonsquare class $[c]$, so one of the two rotations is not in $\mathrm{O}'(B_\ell)$. Since $r$ is onto, $[\SO(B_\ell):r^{-1}(\Omega_{11}(\F_\ell))]=[\SO_{11}(\F_\ell):\Omega_{11}(\F_\ell)]=2$ (Hahn--O'Meara 6.4.28: $\Orth_n/\mathrm{EO}_n\cong\F_\ell^\times/\F_\ell^{\times2}\times\Z/2$), so $K'_\ell=\mathrm{O}'(B_\ell)$. Its @{term:def:closed-subset/closed} commutator subgroup maps onto the [perfect]{.other-sense} @{term:def:group/group} $\Omega_{11}(\F_\ell)$ and, by the commutators of (c), contains $\Gamma_\ell(\ell)$; so it is $K'_\ell$.

(e) *The spin level.* Let $K_\ell$ be the closure of $\widetilde W$ in $G_\ell=\pi_\ell^{-1}(\mathrm{O}'(B_\ell))$. It contains $\pm1$, and $\pi_\ell(K_\ell)=K'_\ell=\mathrm{O}'(B_\ell)$ by compactness, so $K_\ell=G_\ell$. $G_\ell$ is topologically [perfect]{.other-sense}: its @{term:def:closed-subset/closed} commutator subgroup $D_\ell$ maps onto the @{term:def:closed-subset/closed} commutator subgroup of $\mathrm{O}'(B_\ell)$, which is all of it by (d), so $D_\ell\{\pm1\}=G_\ell$; and $-1\in D_\ell$, because for pairwise @{term:def:orthogonal-complement/orthogonal} $f_1,f_2,f_3\in B$ of square $-1$ the elements $a=f_1f_2$ and $b=f_2f_3$ of $\Spin_B$ satisfy $ab=-ba$, so $aba^{-1}b^{-1}=-1$ (checked in `coble_663-rel-spin-lifts-run.txt`, item 4).

**Step 4, the $2$-adic input.** By @lem:coble-2adic-closure-short-roots the closure of $W(T_\Co)\cap\SO(B)$ in $\SO(B\otimes\Z_2)$ contains $\Gamma(8)$, and $\delta_{E_8}\in W_0\Gamma(16)$; since $\Gamma(16)\subseteq\Gamma(8)$, $\delta_{E_8}$ lies in that closure. So does $-\id_{T_\Co}s_v$, which is $-\id_{T_\Co}$ times the @{term:def:reflection-in-a-vector/reflection} $s_v\in W(T_\Co)$. Because $\Gamma(8)$ lies in the closure, for every $k$ the @{term:def:codomain-of-a-map/image} of $W(T_\Co)\cap\SO(B)$ in $\SO(B/2^kB)$ is the @{term:def:codomain-of-a-map/image} of the closure in that finite quotient and contains $\delta_{E_8}$ and $-\id s_v$. An approximant $w\in W_0$ with $w\equiv\delta_{E_8}\pmod{2^k}$, $k\ge2$, has $\det w\equiv\det\delta_{E_8}=1\pmod 4$, hence $\det w=1$ and $w\in W'$; so $\delta_{E_8}$, and likewise $-\id_{T_\Co}s_v$, lies in the closure of $W'$ in $\SO(B\otimes\Z_2)$.

**Step 5, conclusion.** Let $T$ be the set of primes dividing $N$, $\mathcal G=\prod_{p\in T}G_p$, and $K$ the closure of the diagonal @{term:def:codomain-of-a-map/image} of $\widetilde W$ in $\mathcal G$.

First, an element $y\in\Spin_B$ whose @{term:def:codomain-of-a-map/image} lies in $K$ lies in $\widetilde W$. Choose $w\in\widetilde W$ with $w^{-1}y\in\prod_{p\in T}U_p$; since $w$ and $y$ stabilize $B$, $w^{-1}y\in G_p$ for $p\notin T$, so $w^{-1}y\in G(\QQ)\cap U\subseteq\widetilde W$ by Step 2.

Second, $K$ contains every element of $\mathcal G$ supported at a single [odd]{.other-sense} $\ell\in T$. Let $C$ be the closure of $\Spin_B$ in $\mathcal G$. By Step 3(a), $\pi(C)\supseteq\prod_{p\in T}\mathrm{O}'(B_p)$, so $\mathcal G=C\cdot Z$ with $Z=\prod_{p\in T}\{\pm1\}$ central. $\widetilde W$ is normal in $\Spin_B$, because $W(T_\Co)$ is normal in $\Orth(B)$, so $K$ is normal in $C$, and $[k,g]\in K$ for all $k\in K$ and $g\in\mathcal G$. The projection of $K$ to $G_\ell$ is $K_\ell=G_\ell$ (Step 3(e)). For $g$ supported at $\ell$ and $k\in K$ with prescribed $k_\ell$, $[k,g]$ is supported at $\ell$ with entry $[k_\ell,g_\ell]$. So $K$ contains the subgroup supported at $\ell$ that these commutators generate, and its closure $D_\ell=G_\ell$.

Third, the projection of $K$ to $G_2$ (when $2\in T$) contains both lifts of $\delta_{E_8}$. It is the closure $K_2$ of $\widetilde W$ in $G_2$; it contains $\pm1$, and $\pi(K_2)$ is the closure of $W'$ in $\SO(B_2)$, which contains $\delta_{E_8}$ by Step 4.

Now take $x=x_\delta\in\Spin_B$. If $2\in T$, choose $k\in K$ whose $2$-component is that of $x$; otherwise take $k=1$; for each [odd]{.other-sense} $\ell\in T$ the element $x_\ell k_\ell^{-1}\in G_\ell$, supported at $\ell$, lies in $K$; their product with $k$ is the @{term:def:codomain-of-a-map/image} of $x$. So the @{term:def:codomain-of-a-map/image} of $x$ lies in $K$, and $x\in\widetilde W$ by the first point. Projecting to $\SO(B)$ gives $\delta_{E_8}\in W(T_\Co)$. The same argument with $x_v$ in place of $x_\delta$, using Step 4 for $-\id_{T_\Co}s_v$, gives $-\id_{T_\Co}s_v\in W(T_\Co)$, and multiplying by $s_v$ gives $-\id_{T_\Co}\in W(T_\Co)$; then $\epsilon'=\delta_{E_8}(-\id)\in W$, and $\epsilon=\iota\,(s_{c_1}\cdots s_{c_9})^{-1}$ with $\iota=-\id_{T_\Co}$ and $s_{c_j}\in W$ (@lem:sign-reduces-to-positive-plane) lies in $W$ too.
:::

::: {.lemma #lem:block-sign-reduces-to-gamma-four title="The block sign is a word in the reflections times an explicit element of $\Gamma(4)$"}

Let $T_\Co = \langle2\rangle\perp U(2)\perp E_8(2)$, let $h(g) = (g-\id)/2\bmod 2$ be the level-two shadow of @lem:root-shadow-residues, and let $\delta_{E_8}=\id_{\langle2\rangle\perp U(2)}\oplus(-\id_{E_8(2)})$ be the block sign of @rmk:block-signs-not-both-in-w. Then the $\bF_2$-span of the $h(s_v)$ over the classes of $T_\Co$ that carry a vector of square $-2$ has dimension $55$ and contains $h(\delta_{E_8})$. More precisely, there are

1. a product $w$ of $14$ @{term:def:reflection-in-a-vector/reflections} in classes of square $-2$ with $w\equiv\delta_{E_8}\pmod 4$, also recorded in `computations/reports/coble_663-rel-gamma4-reduction-run.txt`;
2. an element $k\definedas w^{-1}\delta_{E_8}$ with $k\equiv\id\pmod 4$, so $k\in\Gamma(4)$, integral and an [exact]{.other-sense} isometry, and $k\neq\id$.

Hence $\delta_{E_8} = wk$ and
$$\delta_{E_8}\in W(T_\Co)\iff k\in W(T_\Co),$$
and the remaining factor belongs to $W(T_\Co)$ by @thm:coble-block-sign-in-w.
:::

::: {.proof proves="lem:block-sign-reduces-to-gamma-four"}

By @lem:root-shadow-residues the shadow is additive and the span has dimension $55$.
Write $G_B=\operatorname{diag}(1,U,-C)$, where $C$ is the $E_8$ @{term:def:cartan-matrix} with @{term:def:coxeter-diagram-edge/edges}
$01,12,23,34,45,56,27$ in the numbering $0,\ldots,7$.
Let $v_i=(-1,-2,-2,z_i)$, where $z_i$ runs through the rows of
$$
\begin{pmatrix}
-2&-2&-2&-2&-1&-2&-2&-2 \\
-2&-2&-2&-2&-1&-1&-2&-2 \\
-2&-2&-2&-2&-1&-1&1&-2 \\
-2&-2&-2&-1&-2&0&-1&-1 \\
-2&-2&-2&-1&-2&-1&-2&-1 \\
-2&-2&-2&-1&-2&-1&1&-1 \\
-2&-2&-2&-1&1&0&-1&-1 \\
-2&-2&-1&-2&-2&-2&-2&0 \\
-2&-2&-1&-2&-2&-2&-2&-1 \\
-2&-1&-2&-2&-2&-2&-2&-2 \\
-1&-2&-2&-2&-2&-2&-1&1 \\
-1&-2&-2&-2&-2&-1&0&1 \\
-1&-2&-2&-2&-2&-1&-1&1 \\
-1&-1&0&-2&-2&-2&-2&0
\end{pmatrix}.
$$
Each row gives $z_i^t C z_i=10$, so $v_i^t G_B v_i=1+8-10=-1$.
Thus $s_{v_i}(x)=x+2(x^t G_B v_i)v_i$ is an integral @{term:def:reflection-in-a-vector/reflection} of $T_\Co=B(2)$.
For $w=s_{v_1}\cdots s_{v_{14}}$, reduction modulo $2$ gives
$$
h(w)=\sum_i v_i v_i^t G_B=\operatorname{diag}(0,0,0,I_8)=h(\delta_{E_8}).
$$
Indeed, the column sums of the displayed matrix are [even]{.other-sense} and its column Gram matrix modulo $2$ is $C^{-1}$.
This proves $w\equiv\delta_{E_8}\pmod4$, so $k=w^{-1}\delta_{E_8}$ is an integral isometry congruent to the identity modulo $4$.
To see that $k\ne\id$, start with the first coordinate vector and apply the displayed formula for $s_{v_i}$ in increasing order of $i$.
The successive first coordinates modulo $5$ are
$$3,0,3,3,4,2,2,2,4,4,1,0,1,2.$$
The input is fixed by $\delta_{E_8}$, so the output is its $k$-translate.
Finally $w\in W(T_\Co)$ gives the two implications, and @thm:coble-block-sign-in-w gives $\delta_{E_8}\in W(T_\Co)$.
:::

::: {.proposition #prop:level-two-shadow-consistent-with-both-answers title="The candidate residue span and the actual root shadow"}

Write $T_\Co=B(2)$ with $B=\langle1\rangle\perp E$ and $E=U\perp E_8(-1)$. For $g\in\Orth(T_\Co)$ congruent to the identity modulo $2$, put $h(g)=(g-\id)/2\bmod2$. Define $q(\bar x)=x^2_E/2\bmod2$ on $E/2E$. Then:

1. The residues of the $(-2)$-vectors of $T_\Co$ are exactly $(1,\bar x)$ with $q(\bar x)=1$. There are $496$ such residues, and every one has an integral root representative.
2. The @{term:def:codomain-of-a-map/image} $h(W(T_\Co))$ is the span of the actual root shadows and has dimension $55$. The weaker test $v^2_{T_\Co}\equiv-2\pmod4$ admits $1024$ candidate residues; their shadow matrices span a larger space of dimension $56$.
3. The shadow of $\delta_{E_8}$ lies in the actual root span, as witnessed by the $14$-reflection product of @lem:block-sign-reduces-to-gamma-four. Consequently no linear functional of $h$ vanishing on $W(T_\Co)$ is nonzero at $\delta_{E_8}$. Its integral membership, together with that of $\iota=-\id_T$, $\epsilon'$ and the positive-plane $\epsilon$, is established by @thm:coble-block-sign-in-w. Every word in short-root @{term:def:reflection-in-a-vector/reflections} representing $\delta_{E_8}$ uses a root with nonzero $U(2)$-component (@rmk:longest-element-route-closed).
4. The distinct hyperbolic-block sign
   $$\sigma_U=\id_{\langle2\rangle}\oplus(-\id_{U(2)})\oplus\id_{E_8(2)}$$
   is outside $W(T_\Co)$, and its shadow is outside the actual $55$-dimensional span, although it belongs to the $56$-dimensional candidate span. It differs from the positive-plane $\epsilon$ of @lem:sign-reduces-to-positive-plane.

The candidate test in `computations/reports/coble_663-rel-level2-shadow-run.txt` gives $1024$ classes and a $56$-dimensional span. The actual root span has dimension $55$, by part (2).
:::

::: {.proof proves="prop:level-two-shadow-consistent-with-both-answers"}

Parts (1) and (2) follow from @lem:root-shadow-residues.

The [exact]{.other-sense} product in @lem:block-sign-reduces-to-gamma-four satisfies $w\equiv\delta_{E_8}\pmod4$, so $h(\delta_{E_8})=h(w)$ lies in the actual root span. This proves the linear-functional assertion in (3); the stated integral memberships have the separate proof @thm:coble-block-sign-in-w.

For (4), in coordinates $G_B=\operatorname{diag}(1,U,-C_{E_8})$, put $S=M\bar G_B^{-1}$ and define the linear functional
$$\Lambda(M)=S_{00}+S_{12}+\sum_{i=3}^{10}S_{ii}
+\sum_{(i,j)\text{ an }E_8\text{ edge}}S_{3+i,3+j}.$$
For every root shadow it is $1+q(x)=0$. For the projection $h(\sigma_U)$ onto the $U$-coordinates, the only nonzero entries of $S$ are $S_{12}=S_{21}=1$, so $\Lambda(h(\sigma_U))=1$. Thus the actual shadow already separates $\sigma_U$ from $W$. Independently, $\sigma_U$ acts with determinant $-1$ on the positive plane $\langle\zeta,e+f\rangle$, whereas a negative-root @{term:def:reflection-in-a-vector/reflection} fixes a positive plane in its perpendicular space and @{term:def:group-orbit/preserves} the type-IV component.
:::

::: {.corollary #cor:coble-rel-section title="The block-diagonal section of $\rho_{T_\Co}$ exists, so $(REL)$ holds"}

Let $H_0=\langle\tau\rangle\times W(E_8)\subseteq\Orth(T_\Co)$, with $\tau$ the transposition of the two @{term:def:isotropic-subspace/isotropic} generators of $U(2)$ and $W(E_8)$ acting on $E_8(2)$. Then $\rho_{T_\Co}(H_0)=P$ and $H_0\cap\ker\rho_{T_\Co}=\langle\delta_{E_8}\rangle\subseteq W(T_\Co)$. Consequently $H_0\subseteq\Gamma^{\mathrm{cong}}_{\Co,2}$, and a normalized set-theoretic section $\sigma\colon P\to H_0$, with $\sigma(1)=1$, of $\rho_{T_\Co}|_{H_0}$ satisfies $\sigma(p)w\sigma(p)^{-1}\in W(T_\Co)$ and $\sigma(p)\sigma(q)\sigma(pq)^{-1}\in H_0\cap\ker\rho_{T_\Co}\subseteq W(T_\Co)$; that is, $\sigma$ is a homomorphism modulo $W(T_\Co)$ whose @{term:def:codomain-of-a-map/image} normalizes $W(T_\Co)$. This is the statement $(REL)$ about the section in @qst:gamma-co-generators.
:::

::: {.proof proves="cor:coble-rel-section"}

Barth and Peters, [@BP83, §1.4, p. 388 and Proposition 1.7(a)], prove the surjectivity of the reduction of $W(E_8)$ onto the binary quadratic @{term:def:lattice-isometries} by lifting transvections to root @{term:def:reflection-in-a-vector/reflections}; they give the finite @{term:def:group/group} order $2^{13}3^5 5^2 7=348\,364\,800$ and the @{term:def:kernel-cokernel} $\{\pm\id\}$. Their finite-group order uses Dieudonné, *La géométrie des [groupes]{.other-sense} classiques*, Chapter III, §10. In our notation the class of $x/2$ in the @{term:def:metric-dual/discriminant-group} of $E_8(2)$ has quadratic value $x^2/2\bmod 2\Z$, precisely their binary form on $E_8/2E_8$ (with $x^2$ computed before scaling). Thus the mod-$2$ @{term:def:codomain-of-a-map/image} and @{term:def:kernel-cokernel} used here are the published ones; the report `computations/reports/coble_rel_block_diagonal_section-run.txt` reproduces the finite computation in the repository's marking. The transposition $\tau$ has nontrivial @{term:def:codomain-of-a-map/image} on the separate $U(2)$ block, so $\rho_{T_\Co}(H_0)=P$ has order $2\cdot348\,364\,800$, and $H_0\subseteq\rho_{T_\Co}^{-1}(P)=\Gamma^{\mathrm{cong}}_{\Co,2}$. Since the two factors act on disjoint discriminant summands, $\tau^i w$ acts trivially if and only if $i=0\bmod2$ and $w\in\{\pm\id_{E_8}\}$. Hence $H_0\cap\ker\rho_{T_\Co}=\langle\delta_{E_8}\rangle$, which lies in $W(T_\Co)$ by @thm:coble-block-sign-in-w. The section [even]{.other-sense} lies in the component-preserving subgroup: the transposition is @{term:def:reflection-in-a-vector/reflection} in the negative vector $e-f$, and the $E_8$ block acts trivially on the positive plane. The normalization clause is automatic because $W(T_\Co)$ is normal in $\Orth(T_\Co)$, and the cocycle defect lies in $H_0\cap\ker\rho_{T_\Co}$.

For the fourteen-reflection product $w$ of @lem:block-sign-reduces-to-gamma-four, the element $k=w^{-1}\delta_{E_8}\in\Gamma(4)$ belongs to $W(T_\Co)$, since both $w$ and $\delta_{E_8}$ do.

:::

::: {.question #qst:gamma-co-reflection-index title="The finite quotient by the short-root reflection group"}

Put $\Gamma=\widetilde\Orth^+(T_\Co)$ and let $W=W(T_\Co)$ be generated by all $(-2)$-reflections. The inclusion $W\triangleleft\Gamma$ follows from @prop:gamma-co-reflective-set and $gs_rg^{-1}=s_{gr}$. Its @{term:def:index} is finite by @thm:coble-block-sign-in-w. Determine the finite @{term:def:group/group} $\Gamma/W$, its order, and integral representatives of its cosets. Give an [exact]{.other-sense} certificate that the @{term:def:kernel-cokernel} of the proposed quotient is $W$, together with the generation and membership statements used by that certificate. A finite matrix @{term:def:group/generating-family} for $\Gamma$ is the related constructive task of @qst:gamma-co-generators(1); a @{term:def:group/generating-family} alone does not determine the quotient by $W$.

The unrestricted equality $\ker\rho_{T_\Co}=W$ is false: @prop:kernel-exceeds-short-roots gives an element of that @{term:def:kernel-cokernel} outside $\Orth^+(T_\Co)$. The present question is the quotient inside the specified @{term:conv:stable-subgroup/stable}, component-preserving @{term:def:group/group}.

The @{term:def:hsd-symmetric-space/symmetric} [domain]{.other-sense} of @{term:def:definiteness/positive-definite} $2$-planes for $T_\Co$ has real dimension $18$. For a negative root $r$, a positive $2$-plane fixed by $s_r$ must lie in $r^\perp$: a reflection-invariant plane containing its negative eigendirection could not be @{term:def:definiteness/positive-definite}. Its fixed [domain]{.other-sense} consequently has @{term:def:signature} $(2,8)$ and real dimension $16$. These fixed loci have real codimension two; they do not give the codimension-one @{term:not:coxeter-polytope-faces/walls} of a @{term:def:hyperbolic-model/hyperbolic} @{term:def:reflection-in-a-vector/reflection} chamber. A Coxeter chamber or a Coxeter presentation of $W$ is therefore not supplied by this @{term:def:period-component-character/type-iv-period-domain}, nor is it an equivalent formulation of the @{term:def:index} problem. @{term:def:hyperbolic-model/initial-hyperbolic} chambers in @{term:def:lattice/lattices} of @{term:def:signature} $(1,n)$ used elsewhere in the book belong to a different construction.

Research question: [research#876](https://github.com/dzackgarza/research/issues/876).
:::
