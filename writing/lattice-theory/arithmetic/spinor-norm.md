# Determinant and spinor norm {#sec-lattice-spinor-norm}

::: {.definition #def:spinor-norm title="Determinant and spinor-norm exact sequences" defines="$s_w$; normalized spinor norm; spinornorm-f|$\spinornorm_F$; so-v|$\SO(V)$; theta-f-v|$\Theta_F(V)$; normalized-spinor-norms|normalized spinor norms; norm; norms; reflection; reflections; initial-reflection|Reflection; initial-reflections|Reflections"}

Let $F$ be a field of @{term:def:characteristic-of-field/characteristic} different from $2$, and let $(V,\beta)$ be a finite-dimensional @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} $F$-bilinear space.
For anisotropic $w\in V$, define the @{term:def:spinor-norm/reflection}
$$
s_w(x)
\definedas
x-2\frac{\beta(x,w)}{\beta(w,w)}w.
$$
By the Cartan--Dieudonné theorem, these @{term:def:spinor-norm/reflections} generate the @{term:def:group/group} $\Orth(V)$ [@Mei13, Theorem 1.1].

The @{term:def:spinor-norm/normalized-spinor-norm} is
$$
\spinornorm_F\colon
\Orth(V)
\too
F^\times/(F^\times)^2,
$$
with
$$
\spinornorm_F(s_w)
=
\bqty{-\frac{\beta(w,w)}2}.
$$
Define $\SO(V)$ and $\Theta_F(V)$ by the @{term:def:exact-pair/short-exact-sequences}
$$
1
\too
\SO(V)
\too
\Orth(V)
\xrightarrow{\det}
\operatorname{im}(\det)
\too
1
$$
and
$$
1
\too
\Theta_F(V)
\too
\Orth(V)
\xrightarrow{\spinornorm_F}
\operatorname{im}(\spinornorm_F)
\too
1.
$$
:::

::: {.definition #def:lattice-spinor-kernels title="Spinor kernels of an integral symmetric lattice" defines="spinor kernel of an integral lattice; theta-f-l|$\Theta_F(L)$; orth-plus-l|$\Orth^+(L)$; so-f-l|$\SO_F(L)$"}

Let $L$ be a finite-rank @{term:def:free-module/free} integral module with a @{term:def:form-axioms/symmetric} pairing @{term:def:polarization/nondegenerate} over $\QQ$. For a field $F$ with a ring map $\ZZ\to F$, scalar extension gives $\Orth(L)\to\operatorname{GL}(L_F)$. Its determinant character defines @{term:def:lattice-spinor-kernels/so-f-l} without a nondegeneracy assumption on the reduced form.

The spinor character is defined here only if $\operatorname{char}F\ne2$ and the scalar-extended @{term:def:form-axioms} on $L_F$ is @{term:def:polarization/nondegenerate}, as required by @def:spinor-norm. Under these hypotheses, put
$$
\Theta_F(L)=\ker\qty{\Orth(L)\longrightarrow
\Orth(L_F)\xrightarrow{\spinornorm_F}F^\times/(F^\times)^2}.
$$
Each character gives the @{term:def:exact-pair/short-exact-sequence} from its @{term:def:kernel-cokernel} to $\Orth(L)$ to its @{term:def:codomain-of-a-map/image}. For an integral Gram matrix $B$, the spinor hypotheses hold in @{term:def:characteristic-of-field/characteristic} zero and at an [odd]{.other-sense} prime $p$ exactly when $p\nmid\det B$.

Define $\Orth^+(L)=\Theta_{\RR}(L)$. At a bad [odd]{.other-sense} prime the local character on $\Orth(L\otimes\ZZ_p)$ is evaluated after extension to $\QQ_p$, as below; it is not the [ordinary]{.other-sense} field spinor @{term:def:spinor-norm/norm} of the @{term:def:definiteness} reduction. @{term:def:characteristic-of-field/initial-characteristic} two requires a separate construction.
:::

::: {.proposition #prop:odd-prime-graded-spinor-character title="Intrinsic odd-prime determinant and spinor characters"}

Let $p$ be [odd]{.other-sense}, $R=\ZZ_p$, $k=\mathbf F_p$, and let $(L,b)$ be finite @{term:def:free-module/free} over $R$ with an integral @{term:def:form-axioms/symmetric} pairing @{term:def:polarization/nondegenerate} over $\QQ_p$. Set
$$
L(i)=\{x\in L:b(x,L)\subset p^iR\},\qquad
F_i=(L(i)+pL)/pL,\qquad
V_i=F_i/F_{i+1}.
$$
These are the intrinsic Jordan graded spaces of Simon Brandhorst and Davide Cesare Veniani, [*Hensel lifting algorithms for quadratic forms*, arXiv:2303.11981v2, Definition 5.2 and Remark 5.3, p. 20](https://arxiv.org/pdf/2303.11981#page=20): their $H_i=L(i)+pL$ gives $\rho_i(L)=V_i$. They prove surjectivity of the graded action in Proposition 5.4. The character identities below are obtained from this structure and @{term:def:spinor-norm/reflection} parity in the normalization of @def:spinor-norm.

For representatives in $L(i)$ the formula $b_i=p^{-i}b\bmod p$ induces a @{term:def:polarization/nondegenerate} @{term:def:form-axioms} on $V_i$. Every $g\in\Orth(L)$ induces $g_i\in\Orth(V_i,b_i)$. Write $\epsilon_i=0$ or $1$ according as $\det g_i=1$ or $-1$, and let $\iota:k^\times/k^{\times2}\to R^\times/R^{\times2}$ be the map given by any unit lift. With the @{term:def:spinor-norm/normalized-spinor-norms} of @def:spinor-norm,
$$
\det g=\prod_i\det g_i,\qquad
\spinornorm_{\QQ_p}(g)
=[p]^{\sum_i i\epsilon_i}\prod_i\iota(\spinornorm_k(g_i)).
$$
:::

::: {.proof proves="prop:odd-prime-graded-spinor-character"}
@{term:def:orthogonal-complement/initial-orthogonal} elimination gives a Jordan decomposition
$L=\perp_jU_j(p^j)$ with $U_j$ unimodular: choose a vector of [minimum]{.other-sense} @{term:not:lattice-basic-invariants} valuation; if the [minimum]{.other-sense} pairing valuation occurs off the diagonal, a sum of the two vectors realizes it because $2$ is a unit. @{term:def:lattice-split/split} off its rank-one summand and iterate. In this decomposition,
$$
L(i)=\bigoplus_jp^{\max(i-j,0)}U_j,\qquad
F_i=\bigoplus_{j\ge i}U_j/pU_j,\qquad
(V_i,b_i)\cong(U_i/pU_i,\overline b_{U_i}).
$$
These formulas also prove that changes of representatives by $L(i+1)$ or $pL\cap L(i)$ do not affect the scaled pairing. The filtration itself is defined by $b$, so every isometry @{term:def:group-orbit/preserves} it.

By Cartan--Dieudonne, each $g_i$ is a product of anisotropic @{term:def:spinor-norm/reflections}. Lift the reflecting vectors to $U_i$; they have unit @{term:not:lattice-basic-invariants}. Their @{term:def:spinor-norm/reflections} extend integrally by the identity on the other Jordan constituents. Thus $\Orth(L)\to\prod_i\Orth(V_i)$ is onto. A @{term:def:spinor-norm/reflection} lifted at scale $i$ has local spinor class $[p]^i$ times the lift of its normalized residue spinor class. Unit lifts define the same square class because $1+pR$ consists of squares by Hensel's lemma. @{term:def:spinor-norm/initial-reflection} parity is $\epsilon_i$.

Brandhorst and Veniani describe the graded-action @{term:def:kernel-cokernel} and its congruence filtration in the same paper, pp. 23–24. At [odd]{.other-sense} $p$ this @{term:def:kernel-cokernel} $N$ is pro-$p$. Its reduction modulo $p$ is block-unitriangular for the filtration, and successive congruence @{term:def:kernel-cokernel/kernels} are subgroups of additive matrix @{term:def:group/groups} over $k$. Every element of $N$ has a square root in $N$: in the closure of its @{term:def:group/cyclic} subgroup, the compatible @{term:def:group/cyclic} finite $p$-group quotients have unique square roots. Both the determinant and spinor characters have exponent-two @{term:def:codomain-of-a-map/targets}, so they vanish on $N$. Comparing $g$ with a product of the lifted @{term:def:spinor-norm/reflections} gives both formulas.
:::

::: {.corollary #cor:odd-prime-discriminant-kernel-character title="Character image of the local discriminant kernel"}

Let $A=L^\#/L$ and $\widetilde\Orth(L)=\ker(\Orth(L)\to\Aut(A))$. Rick Miranda and David R. Morrison [@MM09, Ch. VII, Theorem 9.3, p. 170] compute its determinant--spinor @{term:def:codomain-of-a-map/image} in all three cases of the @{term:def:rank-of-free-module/rank} of the unimodular constituent. In their convention a @{term:def:spinor-norm/reflection} has spinor class $[b(w,w)/2]$; to use @def:spinor-norm multiply the spinor class by $[-1]$ when the determinant is $-1$. In the notation of @prop:odd-prime-graded-spinor-character, their classification reads
$$
\{(\det u,\iota(\spinornorm_k(u))):u\in\Orth(V_0,b_0)\}.
$$
It is trivial when $\dim V_0=0$, is generated by $(-1,\iota([-a/2]))$ for $\dim V_0=1$ with Gram entry $a$, and equals
$\{\pm1\}\times R^\times/R^{\times2}$ when $\dim V_0\ge2$.
:::

::: {.proof proves="cor:odd-prime-discriminant-kernel-character"}
If $g$ acts trivially on $A$ and $x\in L(i)$, then $p^{-i}x\in L^\#$ and $g(x)-x\in p^iL$. Therefore $g_i=1$ for $i>0$. The graded formula gives the indicated containment. Conversely any $u\in\Orth(V_0)$ lifts to an isometry of $U_0$, extended by identity on all other constituents; the unimodular constituent contributes no discriminant, so the lift is discriminant-trivial. This proves equality.

In dimension at least two a @{term:def:polarization/nondegenerate} binary diagonal subform $ax^2+by^2$ over $k$ represents every nonzero value $t$: the two sets of values $ax^2$ and $t-by^2$ have size $(p+1)/2$ and intersect. @{term:def:spinor-norm/initial-reflections} therefore realize both unit square classes at determinant $-1$, and products realize the determinant-$1$ classes. Dimensions zero and one follow directly.
:::

The bad-reduction distinction is visible in
$L=\langle2\rangle\perp\langle6\rangle\perp\langle12\rangle$ at $p=3$. The sign changes on the last two coordinate lines both act trivially on the @{term:def:two-witnesses} quotient and both have determinant $-1$, while their local normalized spinor classes are $[-3]$ and $[-6]$. Their ratio is the nonsquare unit $2$ in $\QQ_3$. The @{term:def:two-witnesses} quotient and full determinant therefore do not recover the local character. The graded formula supplies the odd-prime data of @def:mm-integral-spinor-data; no dyadic analogue follows from this pro-$p$ argument.

::: {.definition #def:simultaneous-discriminant-spinor-kernel title="Simultaneous discriminant and spinor kernel" defines="simultaneous discriminant and spinor kernel; widetilde-orth-l|$\widetilde\Orth^+(L)$"}
Let $\Orth^+(L)\injects\Orth(L)$ be the spinor @{term:def:kernel-cokernel} of @def:lattice-spinor-kernels. Define @{term:def:simultaneous-discriminant-spinor-kernel/widetilde-orth-l} by the @{term:def:pullback-square}

\begin{tikzcd}
\widetilde\Orth^+(L) \arrow[r] \arrow[d] & \widetilde\Orth(L) \arrow[d] \\
\Orth^+(L) \arrow[r] & \Orth(L).
\end{tikzcd}

:::

::: {.convention #conv:spinor-positive-subgroup title="Spinor-positive subgroups" defines="spinor-positive subgroup; g-plus|$G^+$; so-plus-l|$\SO^+(L)$; widetilde-orth-plus-l|$\widetilde\Orth^+(L)$; spinor-positive subgroups"}

For a subgroup $G\le\Orth(L)$, define @{term:conv:spinor-positive-subgroup/g-plus} by the @{term:def:pullback-square}

\begin{tikzcd}
G^+ \arrow[r] \arrow[d] \arrow[dr,phantom,very near start,"\lrcorner"] & G \arrow[d] \\
\Orth^+(L) \arrow[r] & \Orth(L)
\end{tikzcd}

[@GHS08, eq. (2)].
For $G=\SO_\bR(L)$ this defines $\SO^+(L)$, and for $G=\widetilde\Orth(L)$ it defines the simultaneous discriminant-and-spinor @{term:def:kernel-cokernel} (@def:simultaneous-discriminant-spinor-kernel)
$$
\widetilde\Orth^+(L)
\definedas
\widetilde\Orth(L)\times_{\Orth(L)}\Orth^+(L),
$$
which is also the case $G=\Orth^+(L)$ of @conv:stable-subgroup.
:::

::: {.lemma #lem:minus-identity-spinor-norm title="The spinor norm of $-\id$"}

Let $L$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(p,q)$. Then
$$
\spinornorm_\bR(-\id_L) = [(-1)^p],
$$
and consequently $-\id_L\in\Orth^+(L)$ exactly when $p$ is [even]{.other-sense}.
:::

::: {.proof proves="lem:minus-identity-spinor-norm"}

Since $\bR^*/(\bR^*)^2=\theset{\pm1}$ and $2>0$, the class $[(-1)^p/2^{p+q}]$ is $[(-1)^p]$.
Diagonalising $L_\bR$ presents it as $\generators{1}^p\perp\generators{-1}^q$ with @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} $f_1,\dots,f_{p+q}$, and $-\id_L=s_{f_1}\circ\cdots\circ s_{f_{p+q}}$.
Multiplicativity of $\spinornorm_\bR$ over the composition and $\spinornorm_\bR(s_w)=[-\beta(w,w)/2]$ give
$$
\spinornorm_\bR(-\id_L)
=\prod_{i=1}^{p}\qty[-\tfrac12]\prod_{j=p+1}^{p+q}\qty[\tfrac12]
=\qty[\frac{(-1)^p}{2^{p+q}}],
$$
which is $[(-1)^p]$.
:::

::: {.proposition #prop:spinor-plus-cone-components title="$\Orth^+$ in signature $(1,n)$ preserves each component of the positive cone"}

Let $L$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(1,n)$ and let
$$
C(L)\definedas\theset{x\in L\otimes\bR \st x^2>0}
$$
be its @{term:not:reflection-groups-sign-convention/positive-cone}, which has two components.
Then $\Orth^+(L)=\Theta_\bR(L)$ is the subgroup of $\Orth(L)$ preserving each component of $C(L)$.
:::

::: {.proof proves="prop:spinor-plus-cone-components"}

Write $\chi\colon\Orth(L)\to\theset{\pm1}$ for the action on the two components of $C(L)$; it is a homomorphism because composition of linear maps is composition of permutations of a two-element set.
Restriction of $\spinornorm_\bR$ to $\Orth(L)$ also takes values in $\theset{\pm1}\subset\bR^*/(\bR^*)^2$, since $\bR^*/(\bR^*)^2=\theset{\pm1}$, so $\chi$ and $\spinornorm_\bR$ are two homomorphisms $\Orth(L)\to\theset{\pm1}$.

They agree on every @{term:def:spinor-norm/reflection}. For $w$ with $w^2<0$ one has $\spinornorm_\bR(s_w)=[-\tfrac12 w^2]=[1/2]=1$, and $s_w$ @{term:def:group-orbit/preserves} $C(L)$ and each of its components: for $x\in C(L)$ the identity $s_w(x)^2=x^2>0$ keeps $x$ inside $C(L)$, and for a timelike $e$ one computes $\beta(e,s_we)=e^2-2\beta(e,w)^2/w^2>e^2>0$, so $s_we$ stays in the component of $e$. For $w$ with $w^2>0$ one has $\spinornorm_\bR(s_w)=[-\tfrac12 w^2]=[-1/2]=-1$, and $s_w(w)=-w$ carries the component containing $w$ to the other one, so $s_w$ exchanges the two components.

By the Cartan--Dieudonné theorem [@Mei13, Theorem 1.1] the @{term:def:spinor-norm/reflections} generate $\Orth(L_\bR)$, so the two homomorphisms agree on $\Orth(L_\bR)$ and hence on $\Orth(L)$: $\chi=\spinornorm_\bR$ there, and $\Orth^+(L)=\Theta_\bR(L)=\ker\spinornorm_\bR=\ker\chi$ @{term:def:group-orbit/preserves} each component.
:::

## Orientation classes of a real quadratic space {#sec-orientation-classes}

Throughout this section $(V,\beta)$ is a finite-dimensional @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} $\bR$-bilinear space of @{term:def:signature} $(p,q)$ in the sense of @def:signature.
Write $\Gr^+(V)$ for the set of $p$-dimensional subspaces of $V$ on which $\beta$ is @{term:def:definiteness/positive-definite}, topologized as a subset of the Grassmannian of $p$-planes in $V$, and write
$$
\widetilde\Gr^+(V)\too\Gr^+(V)
$$
for the restriction to $\Gr^+(V)$ of the two-sheeted covering of that Grassmannian by the Grassmannian of oriented $p$-planes; its @{term:def:injective-map/fibre} over $W$ is the set of the two @{term:def:orientation-classes/orientations} of $W$ modulo $\bR_{>0}$ (@def:free-module-orientation).
The zero space has $\det(0)=\bR$ and hence the two @{term:def:orientation-classes/orientation} classes of $\pm1$, so the covering is defined for $p=0$ too.
The @{term:def:group/group} $\Orth(V)$ acts continuously on both spaces, by $g\cdot(W,o)=(gW,g_*o)$.
When the form must be named, these spaces are written $\Gr^+(V,\beta)$ and $\widetilde\Gr^+(V,\beta)$.

::: {.lemma #lem:positive-grassmannian title="Maximal positive-definite subspaces form a contractible space"}

Let $W_0\in\Gr^+(V)$, and let $\pi_{W_0}\colon V\to W_0$ be the projection with @{term:def:kernel-cokernel} $W_0^\perp$.

1. For every $W\in\Gr^+(V)$, the restriction $\pi_{W_0}|_W\colon W\to W_0$ is an @{term:def:isomorphism-of-objects/isomorphism}.
2. The space $\Gr^+(V)$ is @{term:def:path-connectedness/contractible}, and $\widetilde\Gr^+(V)$ has exactly two connected components.
3. Two points $(W,o)$ and $(W',o')$ of $\widetilde\Gr^+(V)$ lie in the same component exactly when $\pi_W|_{W'}\colon W'\to W$ carries $o'$ to $o$.
:::

::: {.proof proves="lem:positive-grassmannian"}

By @thm:sylvester, $\beta$ is @{term:def:definiteness/negative-definite} on $W_0^\perp$.
A vector of $W\cap W_0^\perp$ has both nonnegative and nonpositive square, so it is zero; since $\dim W=\dim W_0$, this proves (1).

By (1), every $W\in\Gr^+(V)$ is the graph of a unique linear map $\phi_W\colon W_0\to W_0^\perp$.
The graph of $\phi$ is @{term:def:definiteness/positive-definite} exactly when
$$
-\beta(\phi x,\phi x)<\beta(x,x)
\qquad\text{for all }0\neq x\in W_0,
$$
which says that $\phi$ has @{term:def:operator-norm} (@not:lattice-basic-invariants) less than $1$ for the @{term:def:euclidean-structure/euclidean} [norms]{.other-sense} $\beta|_{W_0}$ and $-\beta|_{W_0^\perp}$.
The map $W\mapsto\phi_W$ is therefore a homeomorphism from $\Gr^+(V)$ onto an open ball of $\Hom_\bR(W_0,W_0^\perp)$.
A covering of a @{term:def:path-connectedness/contractible} space is trivial, so $\widetilde\Gr^+(V)$ has two components, and they are exchanged by $(W,o)\mapsto(W,-o)$.

For (3), define $c\qty{(W,o),(W',o')}\in\theset{\pm1}$ to be $+1$ when $\pi_W|_{W'}$ carries $o'$ to $o$ and $-1$ otherwise.
By (1) this function is defined on all of $\widetilde\Gr^+(V)\times\widetilde\Gr^+(V)$.
The @{term:def:isomorphism-of-objects/isomorphism} $\pi_W|_{W'}$ depends continuously on $(W,W')$, so $c$ is locally constant, and it is constant on each of the four components of the product.
It equals $+1$ on the diagonal and changes sign when $o'$ is replaced by $-o'$.
Hence $c=+1$ exactly on the two components of the product that meet the diagonal.
:::

::: {.definition #def:orientation-classes title="Orientation classes of maximal positive-definite subspaces" defines="positive orientation class; negative orientation class; positive-orientation-classes|positive orientation classes; negative-orientation-classes|negative orientation classes; preserves the positive orientation classes; orientation; initial-orientation|Orientation; orientations"}

The two components of $\widetilde\Gr^+(V)$ are the @{term:def:orientation-classes/positive-orientation-classes} of $V$.
An isometry $g\in\Orth(V)$ @{term:def:orientation-classes/preserves-the-positive-orientation-classes} when it maps each of them to itself.
The @{term:def:orientation-classes/negative-orientation-classes} of $V$ are the @{term:def:orientation-classes/positive-orientation-classes} of the @{term:def:form-twist} $V(-1)$ of @def:form-twist, under the equality $\Orth(V)=\Orth(V(-1))$.
:::

::: {.lemma #lem:orientation-classes-action title="The action of $\Orth(V)$ on the positive orientation classes"}

1. For every $W\in\Gr^+(V)$, an isometry $g\in\Orth(V)$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/positive-orientation-classes} exactly when
$$
\det\qty{\pi_W\circ g|_W\colon W\too W}>0.
$$
2. The isometries that preserve the @{term:def:orientation-classes/positive-orientation-classes} form a subgroup of $\Orth(V)$ of @{term:def:index} at most $2$, and this subgroup contains $\Orth(V)^\circ$.
3. If $p=0$, then every $g\in\Orth(V)$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/positive-orientation-classes}.
:::

::: {.proof proves="lem:orientation-classes-action"}

An isometry $g$ maps a @{term:def:maximal-positive-definite-subspace/maximal-positive-definite-subspace-dc8bdee} $W$ with @{term:def:free-module-orientation/orientation} $o$ to the @{term:def:maximal-positive-definite-subspace/maximal-positive-definite-subspace-dc8bdee} $gW$ with @{term:def:orientation-classes/orientation} $g_*o$.
This is an action of $\Orth(V)$ on $\widetilde\Gr^+(V)$ by homeomorphisms, so $\Orth(V)$ acts on the two-element set of components.

For (1), let $o$ be an @{term:def:orientation-classes/orientation} of $W$.
By @lem:positive-grassmannian (3), the points $(gW,g_*o)$ and $(W,o)$ lie in the same component exactly when $\pi_W|_{gW}$ carries $g_*o$ to $o$, that is, when the automorphism $\pi_W\circ g|_W$ of $W$ @{term:def:group-orbit/preserves} $o$.
An automorphism of a real vector space @{term:def:group-orbit/preserves} an @{term:def:orientation-classes/orientation} exactly when its determinant is positive.

For (2), the subgroup is the @{term:def:kernel-cokernel} of the action on the two-element set of components, so its @{term:def:index} is at most $2$.
For fixed $W$, the determinant in (1) is a continuous function of $g$, so the subgroup is open and @{term:def:closed-subset/closed} in $\Orth(V)$; it contains $\id$, and hence it contains the connected component $\Orth(V)^\circ$.

For (3), if $p=0$ then $W=0$ is the only point of $\Gr^+(V)$, and $\pi_W\circ g|_W$ is the identity of the zero space, of determinant $1$.
:::

::: {.proposition #prop:spinor-norm-orientation-classes title="The real spinor norm and the orientation classes"}

Identify $\bR^\times/(\bR^\times)^2$ with $\theset{\pm1}$.

1. An isometry $g\in\Orth(V)$ satisfies $\spinornorm_\bR(g)=+1$ exactly when $g$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/positive-orientation-classes} of $V$.
2. For $g\in\Orth(V)=\Orth(V(-1))$, the real spinor @{term:not:lattice-basic-invariants} (@def:spinor-norm) of $g$ as an isometry of $V(-1)$ is $\det(g)\,\spinornorm_\bR(g)$. It is $+1$ exactly when $g$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/negative-orientation-classes} of $V$.
3. If $V=V_1\perp V_2$ and $g_i\in\Orth(V_i)$, then $\spinornorm_\bR(g_1\oplus g_2)=\spinornorm_\bR(g_1)\,\spinornorm_\bR(g_2)$.
4. If $L$ is a @{term:def:lattice/lattice} with $L_\bR=V$, then $\Orth^+(L)$ is the subgroup of $\Orth(L)$ of isometries that preserve the @{term:def:orientation-classes/positive-orientation-classes} of $V$, and $\Orth^+(L(-1))$ is the subgroup of isometries that preserve the @{term:def:orientation-classes/negative-orientation-classes} of $V$.
:::

::: {.proof proves="prop:spinor-norm-orientation-classes"}

For (1), the action on the two @{term:def:orientation-classes/positive-orientation-classes} is a @{term:def:group/group} @{term:def:cells/morphism} $\Orth(V)\to\theset{\pm1}$ (@lem:orientation-classes-action (2)), and so is $\spinornorm_\bR$.
The @{term:def:spinor-norm/reflections} generate $\Orth(V)$ [@Mei13, Theorem 1.1], so it suffices to compare the two @{term:def:cells/morphisms} on a @{term:def:spinor-norm/reflection} $s_w$.
If $\beta(w,w)>0$, choose $W\in\Gr^+(V)$ containing $w$.
Then $s_w$ @{term:def:group-orbit/preserves} $W$ and acts on it with determinant $-1$, so $s_w(W,o)=(W,-o)$ and $s_w$ exchanges the two classes; also $\spinornorm_\bR(s_w)=[-\beta(w,w)/2]=-1$ (@def:spinor-norm).
If $\beta(w,w)<0$, the space $w^\perp$ has @{term:def:signature} $(p,q-1)$; choose $W\in\Gr^+(V)$ inside $w^\perp$.
Then $s_w$ fixes $W$ pointwise, so it @{term:def:group-orbit/preserves} the two classes; also $\spinornorm_\bR(s_w)=+1$.

For (2), the @{term:def:spinor-norm/reflection} in an anisotropic vector $w$ is the same isometry for $\beta$ and for $-\beta$, and its real spinor @{term:def:spinor-norm/norm} for $-\beta$ is $[\beta(w,w)/2]=-\spinornorm_\bR(s_w)=\det(s_w)\,\spinornorm_\bR(s_w)$.
Both sides of the stated equality are @{term:def:group/group} @{term:def:cells/morphisms} that agree on the @{term:def:spinor-norm/reflections}, which generate $\Orth(V)$.
The second statement is (1) for $V(-1)$.

For (3), write each $g_i$ as a composite of @{term:def:spinor-norm/reflections} of $V_i$.
For $w\in V_1$, the isometry $s_w\oplus\id_{V_2}$ is the @{term:def:spinor-norm/reflection} of $V$ in $w$, and the value $\beta(w,w)$ is the same in $V_1$ and in $V$; the same holds for $w\in V_2$.

Statement (4) is (1) and (2) together with $\Orth^+(L)=\Theta_\bR(L)$ and $\Orth^+(L(-1))=\Theta_\bR(L(-1))$ from @def:lattice-spinor-kernels.
:::

::: {.proposition #prop:orth-plus-definite title="$\Orth^+$ of a definite lattice"}

Let $L$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(p,q)$.

1. If $p=0$, then
$$
\Orth^+(L)=\Orth(L).
$$
2. If $q=0$, then
$$
\Orth^+(L)=\SO_\bR(L)=\theset{g\in\Orth(L)\st\det g=1}.
$$
:::

::: {.proof proves="prop:orth-plus-definite"}

Put $V\definedas L_\bR$.

(1) If $p=0$, then every $g\in\Orth(V)$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/positive-orientation-classes} by @lem:orientation-classes-action (3), so $\Orth^+(L)=\Orth(L)$ by @prop:spinor-norm-orientation-classes (4).

(2) If $q=0$, then $V(-1)$ has @{term:def:signature} $(0,p)$, and @lem:orientation-classes-action (3) for $V(-1)$ shows that every $g\in\Orth(V)$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/negative-orientation-classes} of $V$.
By @prop:spinor-norm-orientation-classes (2), $\det(g)\,\spinornorm_\bR(g)=+1$, so $\spinornorm_\bR(g)=\det(g)$ for every $g\in\Orth(V)$.
The @{term:def:kernel-cokernel} of $\det$ on $\Orth(L)$ is $\SO_\bR(L)$ (@def:lattice-spinor-kernels).
:::

::: {.lemma #lem:spinor-determinant-identity-component title="The common kernel of the determinant and the real spinor norm is the identity component"}

$$
\SO(V)\cap\Theta_\bR(V)=\Orth(V)^\circ.
$$
:::

::: {.proof proves="lem:spinor-determinant-identity-component"}

By @prop:spinor-norm-orientation-classes (1) and (2), an isometry lies in $\SO(V)\cap\Theta_\bR(V)$ exactly when it @{term:def:group-orbit/preserves} both the positive and the @{term:def:orientation-classes/negative-orientation-classes} of $V$.
The inclusion $\supseteq$ is therefore @lem:orientation-classes-action (2) for $V$ and for $V(-1)$.
Let $g\in\SO(V)\cap\Theta_\bR(V)$, fix $W\in\Gr^+(V)$, and let $\phi\colon W\to W^\perp$ be the linear map whose graph is $gW$ (@lem:positive-grassmannian).
For $t\in[0,1]$ let $W_t$ be the graph of $t\phi$; it lies in $\Gr^+(V)$, and $W_t^\perp$ is the graph of $t\phi^*\colon W^\perp\to W$, where $\beta(\phi x,y)=-\beta(x,\phi^*y)$.
Choose @{term:def:based-module/bases} of $W$ and of $W^\perp$ that are @{term:def:orthonormal-basis/orthonormal} for $\beta$ and for $-\beta$.
Applying the Gram--Schmidt process to their @{term:def:codomain-of-a-map/images} under $x\mapsto x+t\phi x$ and $y\mapsto y+t\phi^*y$ gives @{term:def:based-module/bases} of $W_t$ and of $W_t^\perp$, @{term:def:orthonormal-basis/orthonormal} for $\beta$ and for $-\beta$, that depend continuously on $t$.
Let $h_t\in\Orth(V)$ carry the chosen @{term:def:based-module/bases} to these.
Then $h_0=\id$, so $h_1\in\Orth(V)^\circ$, and $h_1W=gW$.

The isometry $h_1^{-1}g$ lies in $\SO(V)\cap\Theta_\bR(V)$ and @{term:def:group-orbit/preserves} $W$ and $W^\perp$; write it as $a\oplus b$ with $a\in\Orth(W)$ and $b\in\Orth(W^\perp)$.
On the positive-definite space $W$ every @{term:def:spinor-norm/reflection} has real spinor @{term:not:lattice-basic-invariants} (@def:spinor-norm) $-1$ and determinant $-1$, so $\spinornorm_\bR(a)=\det a$.
On the negative-definite space $W^\perp$ every @{term:def:spinor-norm/reflection} has real spinor @{term:def:spinor-norm/norm} $+1$, so $\spinornorm_\bR(b)=+1$.
By @prop:spinor-norm-orientation-classes (3),
$$
\det a=\spinornorm_\bR(a)\,\spinornorm_\bR(b)=\spinornorm_\bR(h_1^{-1}g)=1,
\qquad
\det b=\det(h_1^{-1}g)\,(\det a)^{-1}=1.
$$
The @{term:def:group/group} $\SO(W)\times\SO(W^\perp)$ is connected, so $h_1^{-1}g\in\Orth(V)^\circ$, and therefore $g\in\Orth(V)^\circ$.
:::
