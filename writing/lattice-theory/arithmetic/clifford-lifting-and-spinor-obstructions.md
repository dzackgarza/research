# Clifford lifting and spinor obstructions {#sec-clifford-lifting}

An identification
$$
\operatorname{Mon}(\mathcal L)=\widetilde O^+(L)
$$
is a theorem about a specified moduli problem and its integral variation $\mathcal L$. The algebraic group on the right is constructed from the lattice: it is the common kernel of the discriminant action and the real spinor character.

## Quadratic modules and Clifford lifts

Let $R$ be a commutative ring, let $M$ be a finitely generated projective $R$-module, and let $q\colon M\to R$ be a quadratic form. Write
$$
b_q(x,y)=q(x+y)-q(x)-q(y),\qquad
b_q^\sharp\colon M\longrightarrow M^\vee.
$$
The polar form is *perfect* if $b_q^\sharp$ is an isomorphism. For a free module of finite rank, perfectness is equivalent to the polar Gram determinant being a unit. Over an integral domain, injectivity of $b_q^\sharp$ is equivalent to nondegeneracy over the fraction field.

Hahn–O'Meara call the quadratic module *nonsingular* when its associated bilinear form is nonsingular; their bilinear definition requires an isomorphism to the dual. This is the hypothesis in their ring-valued spinor-norm construction, together with freeness of finite rank [@HO89, §5.1A, Proposition 5.1.5, §5.1D, and §7.2C, pp. 418–419].

The Clifford algebra is
$$
C(M,q)=T_R(M)/(v\otimes v-q(v)1\mid v\in M).
$$
It has a parity involution $c\mapsto c'$ and a Clifford conjugation $c\mapsto\bar c$, the anti-involution with $\bar v=-v$ for $v\in M$. Put $N(c)=c\bar c$. A homogeneous unit $c$ acts by the twisted adjoint formula
$$
v\longmapsto c v(c')^{-1}.
$$
For an $R$-algebra $A$, put $M_A=M\otimes_R A$ and $C_A=C(M_A,q_A)$. Define the group functor
$$
G(A)=\{c\in C_A^\times:
c\text{ is locally homogeneous},\quad
cM_A(c')^{-1}=M_A,\ c\bar c=1\}.
$$
Locally homogeneous means homogeneous on an open cover of $\operatorname{Spec}A$, with the degree allowed to vary between components. The twisted adjoint action defines $p\colon G\to O(q)$. A *norm-one Clifford lift* of $g\in O(q)(A)$ is an element of $p^{-1}(g)(A)$. Define $\operatorname{Spin}(M,q)(A)=G(A)\cap C_{A,0}$. Both functors are fppf sheaves.

## Lifting torsors

Let $S=\operatorname{Spec}R$. The phrase *fppf locally* means after a faithfully flat cover locally of finite presentation. A torsor under a group sheaf $K$ is a sheaf with a $K$-action which is locally isomorphic to $K$ acting on itself. Its class lies in the pointed set $H^1_{\mathrm{fppf}}(S,K)$; the distinguished class is the trivial torsor.

::: {.proposition #prop:clifford-lift-obstruction title="Local existence and global lifting"}

Let $p\colon G\to H$ be a homomorphism of fppf sheaves of groups (@def:group). Put $K=\ker p$ and let $I\subseteq H$ be its sheaf image. Then
$$
1\longrightarrow K\longrightarrow G\longrightarrow I\longrightarrow1
$$
is exact (@def:exact-complex). For $g\in I(S)$, the fiber (@def:fiber-cofiber) $P_g=p^{-1}(g)$ is a right $K$-torsor. There is an exact sequence of pointed sets
$$
1\longrightarrow K(S)\longrightarrow G(S)\longrightarrow I(S)
\xrightarrow{\delta}H^1_{\mathrm{fppf}}(S,K),\qquad
\delta(g)=[P_g].
$$
Thus $g$ lifts globally if and only if $\delta(g)$ is trivial. Membership in $I(S)$ is the preceding, separate condition that $g$ lifts locally. If $K$ is central in $G$, then $\delta$ is a homomorphism to the abelian group $H^1_{\mathrm{fppf}}(S,K)$.
:::

::: {.proof}

1. **Local trivialization.** Membership in the sheaf image means that a cover admits lifts $u_i$ of $g$. On each member of this cover, $k\mapsto u_i k$ identifies $K$ with $P_g$: two lifts differ by a unique element of $\ker p$.
2. **Exactness.** The fiber has a global section precisely when $g\in p(G(S))$. A torsor has a global section precisely when it is trivial. This proves exactness at $I(S)$; the preceding terms follow from $K=\ker p$.
3. **Central case.** For local lifts $u_i$ of $g$ and $v_i$ of $h$, write $u_j=u_i k_{ij}$ and $v_j=v_i\ell_{ij}$. Centrality gives $u_jv_j=u_iv_i k_{ij}\ell_{ij}$. The cocycle of the product is therefore the product of the cocycles.
:::

For the Clifford map $p\colon G\to O(q)$, the sheaf $I$ consists of isometries with fppf-local norm-one lifts, and $K$ consists of norm-one units acting trivially on $M$. The obstruction of $g\in I(R)$ is the torsor $p^{-1}(g)$.

## Discriminant modules and the classical exact sequence

A *discriminant module* over $R$ is a pair $(P,f)$ consisting of an invertible $R$-module and an isomorphism $f\colon P^{\otimes2}\simeq R$. Tensor product defines the group $\operatorname{Disc}(R)$ of their isomorphism classes. There are canonical identifications and an exact sequence
$$
\operatorname{Disc}(R)\simeq H^1_{\mathrm{fppf}}(R,\mu_2),\qquad
1\longrightarrow R^\times/(R^\times)^2
\longrightarrow\operatorname{Disc}(R)
\longrightarrow\operatorname{Pic}(R)[2]\longrightarrow1.
$$
The last map forgets $f$. The first sends $[a]$ to the trivial line with pairing $f(1,1)=a$. The fppf Kummer sequence gives these statements for every commutative ring [@stacks-03PK, Lemmas 59.28.3 and 59.28.5].

For $g\in O(M,q)$, define the graded intertwiner module by
$$
(L_g)_i=\{d\in C_i(M,q):g(x)d=(-1)^i d x\text{ for every }x\in M\},
\qquad L_g=(L_g)_0\oplus(L_g)_1.
$$
Suppose $M$ is free of finite rank and $b_q$ is perfect. Then $L_g$ is invertible, and Clifford conjugation gives a perfect pairing
$$
f_g\colon L_g^{\otimes2}\longrightarrow R,\qquad
d\otimes e\longmapsto d\bar e.
$$
The *spinor norm* is the homomorphism $\theta_R\colon O(M,q)(R)\to\operatorname{Disc}(R)$ defined by
$$
\theta_R(g)=[L_g,f_g]\in\operatorname{Disc}(R).
$$
Multiplication of intertwiner lines proves that this is a homomorphism. Its torsor consists of local generators $u$ with $u\bar u=1$. A generator of norm $a\in R^\times$ acquires norm one after adjoining a square root of $a$ and rescaling [@HO89, §7.2C, pp. 418–421].

Write $O_{\mathrm{rot}}(M)$ for the kernel of their Clifford residue, the locally constant parity of the intertwiner line. Their notation for this group is $O^+(M)$. Restricting to even lifts gives
$$
1\longrightarrow\mu_2(R)\longrightarrow\operatorname{Spin}(M)
\longrightarrow O_{\mathrm{rot}}(M)
\xrightarrow{\theta_R}\operatorname{Disc}(R).
$$
Exactness gives $\operatorname{im}\operatorname{Spin}(M)=O_{\mathrm{rot}}(M)\cap\ker\theta_R$. For $M$ free of finite rank with perfect polar form, $O_{\mathrm{rot}}(M)=SO(M)$ when $2$ is not a zero divisor [@HO89, 7.2.19 and Theorem 7.2.21].

## Square classes and change of base

If $\operatorname{Pic}(R)[2]=0$, the Kummer exact sequence identifies $\operatorname{Disc}(R)$ with $R^\times/(R^\times)^2$. This holds for $R=\mathbb Z$ and for fields.

Let $(V,q)$ be a finite-dimensional quadratic space over a field $F$ of characteristic different from $2$, with nondegenerate polar form. For an anisotropic vector $v$, the vector $v\in C(V,q)^\times$ lifts the reflection $s_v(x)=x-b_q(x,v)v/q(v)$. Consequently
$$
\theta_F(s_v)=[v\bar v]=[-q(v)],\qquad
\theta_F(s_{v_1}\cdots s_{v_r})=
\left[\prod_{i=1}^r(-q(v_i))\right].
$$
The first identity is [@HO89, §7.2C, Example 1, p. 421]; the second follows from multiplicativity.

Base change sends $(L_g,f_g)$ to $(L_g\otimes_R A,f_g\otimes_R A)$. Whenever the integral construction applies, it follows that
$$
\theta_A(g_A)=\operatorname{Disc}(R\to A)(\theta_R(g)).
$$
For a domain $R$ with fraction field $F$, a generically nondegenerate form has the *generic* obstruction $\theta_F(g_F)$.

Assume $\operatorname{char}F\ne2$ and put $V=M\otimes_R F$. Let $\operatorname{Pin}(V)$ denote the norm-one homogeneous Clifford group defined by Clifford conjugation. Define $E_R^{\mathrm{gen}}$ by the Cartesian square of groups

\begin{tikzcd}
E_R^{\mathrm{gen}} \arrow[r] \arrow[d] \arrow[dr, phantom, "\lrcorner", very near start]
  & \operatorname{Pin}(V)(F) \arrow[d,"p"] \\
O(M,q)(R) \arrow[r,"g\mapsto g_F"]
  & O(V,q_F)(F).
\end{tikzcd}

Thus
$$
E_R^{\mathrm{gen}}
=O(M,q)(R)\mathbin{\times}_{O(V,q_F)(F)}\operatorname{Pin}(V)(F).
$$
There is an exact sequence
$$
1\longrightarrow\mu_2(F)\longrightarrow E_R^{\mathrm{gen}}
\longrightarrow O(M,q)(R)
\xrightarrow{\,g\mapsto\theta_F(g_F)\,}F^\times/(F^\times)^2.
$$
Indeed, projection from the pullback has the same kernel as the field Clifford map, and its image consists precisely of isometries admitting a norm-one Clifford lift over $F$.

## Algebraic spinor morphisms and their kernels

::: {.definition #def:integral-clifford-lifting-subgroup title="Integral Clifford lifting subgroup" defines="integral lifting subgroup; $K_{\mathrm{lift},R}(M)$"}

For the norm-one Clifford map $p\colon G\to O(q)$ over an arbitrary ring, define the *integral lifting subgroup*
$$
K_{\mathrm{lift},R}(M)=\operatorname{im}\bigl(G(R)\xrightarrow{p}O(M,q)(R)\bigr).
$$
With $I$ and $K$ as in @prop:clifford-lift-obstruction, this is the inverse image of the trivial torsor under the pointed-set map $\delta\colon I(R)\to H^1_{\mathrm{fppf}}(R,K)$. Its domain consists of the isometries admitting fppf-local lifts.
:::

::: {.definition #def:algebraic-spinor-kernels title="Full algebraic spinor kernel" defines="full algebraic spinor kernel; $K_R(M)$"}

For $M$ free (@def:free-module) of finite rank with perfect (@def:polarization) polar form, the *full algebraic spinor kernel* is
$$
K_R(M)=\ker\bigl(\theta_R\colon O(M,q)(R)\to\operatorname{Disc}(R)\bigr).
$$
:::

::: {.definition #def:even-algebraic-spinor-kernel title="Even algebraic spinor kernel" defines="even algebraic spinor kernel; $K_R^{\mathrm{ev}}(M)$"}

For $M$ free (@def:free-module) of finite rank with perfect (@def:polarization) polar form, the *even algebraic spinor kernel* is
$$
K_R^{\mathrm{ev}}(M)=K_R(M)\cap O_{\mathrm{rot}}(M).
$$
:::

The lifting interpretation gives
$$
K_R(M)=K_{\mathrm{lift},R}(M),\qquad
K_R^{\mathrm{ev}}(M)=\operatorname{im}\bigl(\operatorname{Spin}(M)(R)\to O(M,q)(R)\bigr).
$$
Thus the image of $\operatorname{Spin}$ is the residue-zero subgroup of the full spinor kernel.

::: {.definition #def:generic-spinor-kernel title="Generic spinor kernel" defines="generic spinor kernel; $\theta_F^M$; $K_F(M)$"}

For a domain $R$ with fraction field $F$ of characteristic different from $2$, assume only that $q_F$ is nondegenerate (@def:polarization). Define
$$
\theta_F^M\colon O(M,q)(R)\to F^\times/(F^\times)^2,\quad
g\mapsto\theta_F(g_F),\qquad
K_F(M)=\ker\theta_F^M.
$$
Then $K_F(M)$ is the image of $E_R^{\mathrm{gen}}$, and base change (@def:module-base-change) of lifts gives
$K_{\mathrm{lift},R}(M)\subseteq K_F(M)$.
:::

Over a field of characteristic different from $2$, reversion, the anti-involution fixing $V$, gives the alternative reflection value $[q(v)]$. Denote that character by $\theta_F^{\mathrm{rev}}$. If $\epsilon(g)\in\{0,1\}$ satisfies $\det(g)=(-1)^{\epsilon(g)}$, then
$$
\theta_F(g)=[-1]^{\epsilon(g)}\theta_F^{\mathrm{rev}}(g).
$$
Indeed, a product of $r$ reflections has determinant $(-1)^r$, and each reflection contributes one factor $[-1]$ to the ratio. The two characters agree on $SO(V)$, and on all of $O(V)$ if $-1$ is a square in $F$.

::: {.proposition #prop:spinor-kernel-base-change title="Exact comparison of kernels"}

Let $M$ be free (@def:free-module) of finite rank over $R$ with perfect (@def:polarization) polar form, and let $R\to A$ be a ring homomorphism. Write $j(g)=g_A$ and $c=\operatorname{Disc}(R\to A)$. Then $\theta_A\circ j=c\circ\theta_R$, and
$$
1\longrightarrow K_R(M)
\longrightarrow j^{-1}\bigl(K_A(M_A)\bigr)
\xrightarrow{\theta_R}
\operatorname{im}(\theta_R)\cap\ker(c)
\longrightarrow1
$$
is exact (@def:exact-complex). In particular, the two kernels (@def:kernel-cokernel) agree precisely when
$\operatorname{im}(\theta_R)\cap\ker(c)=\{1\}$.
:::

::: {.proof}

1. **Image.** The identity $\theta_A(j(g))=c(\theta_R(g))$ says that $j(g)\in K_A(M_A)$ exactly when $\theta_R(g)\in\ker c$. Thus the indicated restriction of $\theta_R$ maps onto $\operatorname{im}(\theta_R)\cap\ker c$.
2. **Kernel.** The kernel of that restriction is $\ker\theta_R=K_R(M)$.
:::

For a nondegenerate integral lattice $L$, set
$$
\theta_{\mathbb Q}^L(g)=\theta_{\mathbb Q}(g_{\mathbb Q}),\qquad
\chi_{\mathrm{sp}}(g)=\operatorname{sgn}\bigl(\theta_{\mathbb Q}^L(g)\bigr),
\qquad K_{\mathbb R}(L)=\ker\chi_{\mathrm{sp}}.
$$
Here $\operatorname{sgn}\colon\mathbb Q^\times/(\mathbb Q^\times)^2\to\{+1,-1\}$ is induced by the real embedding; it identifies the real spinor norm with a sign. If $L$ is specified by a bilinear form $b$, use $q=b/2$ over $\mathbb Q$. This $q$ is integer-valued precisely when $L$ is even. The exact comparison is
$$
1\longrightarrow K_{\mathbb Q}(L)
\longrightarrow K_{\mathbb R}(L)
\xrightarrow{\theta_{\mathbb Q}^L}
\operatorname{im}(\theta_{\mathbb Q}^L)\cap
\bigl(\mathbb Q_{>0}^\times/(\mathbb Q^\times)^2\bigr)
\longrightarrow1.
$$
The proof is the image-and-kernel argument of @prop:spinor-kernel-base-change. Equality holds exactly when no nontrivial positive square class occurs in the rational spinor image.

If $L$ is even and its polar form is unimodular, the integral construction applies. Both maps
$$
\operatorname{Disc}(\mathbb Z)=\{[1],[-1]\}
\longrightarrow\operatorname{Disc}(\mathbb Q)
\longrightarrow\operatorname{Disc}(\mathbb R)=\{+1,-1\}
$$
are injective on the image of $\operatorname{Disc}(\mathbb Z)$. Therefore
$$
K_{\mathbb Z}(L)=K_{\mathbb Q}(L)=K_{\mathbb R}(L),
\qquad
\operatorname{im}\operatorname{Spin}(L)(\mathbb Z)
=SO(L)\cap K_{\mathbb R}(L).
$$
For a nonunimodular lattice, the rational-to-real equality criterion still applies. The integral lifting subgroup is @def:integral-clifford-lifting-subgroup.

## The real spinor kernel and its period interpretation

For an integral lattice of signature $(2,n)$, write
$$
O_{\mathrm{sp}}^+(L)=K_{\mathbb R}(L)
=\ker\bigl(\operatorname{sgn}\circ\theta_{\mathbb Q}^L\bigr).
$$
This is the group denoted $O^+(L)$ in [@Daw22, §1.3]. The subscript distinguishes it from Hahn–O'Meara's rotation group $O_{\mathrm{rot}}(L)$.

::: {.definition #def:period-component-character title="Period-component character" defines="period-component character; type-IV period domain; $\Omega_L$; $\chi_{\mathrm{per}}$"}

Let $L$ have signature (@def:signature) $(2,n)$, with $n\geq0$, and let $b$ be its bilinear form. Its type-IV period domain is
$$
\Omega_L=\{[\omega]\in\mathbb P(L\otimes\mathbb C):
b(\omega,\omega)=0,\ b(\omega,\bar\omega)>0\}.
$$
The map $[\omega]\mapsto\langle\operatorname{Re}\omega,\operatorname{Im}\omega\rangle$, with this ordered orientation (@def:free-module-orientation), identifies it with the space of oriented positive-definite real two-planes. It has two connected components (two points when $n=0$). The action on them defines
$\chi_{\mathrm{per}}\colon O(L)\to\{+1,-1\}$, where $+1$ means that each component is preserved.
:::

::: {.proposition #prop:period-spinor-character title="The period character is the real spinor character"}

With the conjugation normalization $\theta(s_v)=[-q(v)]$,
$$
\chi_{\mathrm{per}}=\chi_{\mathrm{sp}}
=\operatorname{sgn}\circ\theta_{\mathbb Q}^L,\qquad
O_{\mathrm{sp}}^+(L)=K_{\mathbb R}(L)
=\operatorname{Stab}_{O(L)}(\Omega_L^+).
$$
In particular,
$$
O_{\mathrm{sp}}^+(L)=K_{\mathbb Q}(L)
\quad\Longleftrightarrow\quad
\operatorname{im}(\theta_{\mathbb Q}^L)\cap
\bigl(\mathbb Q_{>0}^\times/(\mathbb Q^\times)^2\bigr)=\{[1]\}.
$$
For the reflection normalization and component interpretation, see [@Daw22, §§1.3–1.4].
:::

::: {.proof}

Assume signature (@def:signature) $(2,n)$.

1. **Negative reflection vector.** If $q(v)<0$, then $v^\perp$ contains a positive two-plane. The reflection fixes that plane pointwise and hence fixes its oriented point in $\Omega_L$. It preserves both components, so its component character is $+1=\operatorname{sgn}(-q(v))$.
2. **Positive reflection vector.** If $q(v)>0$, choose a positive vector $w\in v^\perp$. On the positive plane $\langle v,w\rangle$, the reflection reverses orientation (@def:free-module-orientation). The two orientations lie in opposite components, so its component character is $-1=\operatorname{sgn}(-q(v))$.
3. Real orthogonal transformations are products of anisotropic reflections by Cartan–Dieudonné. Steps 1–2 identify the characters on generators; restriction to $O(L)$ and base change (@def:module-base-change) identify the asserted maps and kernels (@def:kernel-cokernel).
:::

For signature $(1,n)$ the analogous geometric character is the action on the two components of $\{x:b(x,x)>0\}$. The same reflection argument identifies it with $\chi_{\mathrm{sp}}$. The geometric spaces are the positive-cone components in signature $(1,n)$ and the oriented-positive-two-plane components in signature $(2,n)$.

For an even unimodular lattice $L$ of signature $(2,n)$,
$$
O_{\mathrm{rot}}(L)=SO(L)=\ker\det,\qquad
O_{\mathrm{sp}}^+(L)=\ker\chi_{\mathrm{sp}}.
$$
On a subgroup $\Gamma\subseteq O(L)$ their intersections agree exactly when
$\det|_\Gamma=\chi_{\mathrm{sp}}|_\Gamma$: two sign characters with the same kernel are equal. Their common intersection without this hypothesis is
$\ker(\det,\chi_{\mathrm{sp}})$.

::: {.example #ex:rotation-versus-period title="Distinct determinant and spinor kernels"}

Take $L=U\oplus U$, where $U=\mathbb Ze\oplus\mathbb Zf$ has $q(ae+bf)=ab$. Extend each isometry of the first summand by the identity on the second. Put $r=s_{e-f}$ and $s=s_{e+f}$. The reflection formulas give
$$
r(e)=f,\quad r(f)=e,\qquad
s(e)=-f,\quad s(f)=-e.
$$
Hence $\det r=-1$ and $\theta_{\mathbb Z}(r)=[1]$, so $r\in O_{\mathrm{sp}}^+(L)\setminus SO(L)$. Conversely, $\det(rs)=+1$ and $\theta_{\mathbb Z}(rs)=[-1]$, so $rs\in SO(L)\setminus O_{\mathrm{sp}}^+(L)$. The integral, rational, and real spinor kernels coincide here, but neither inclusion between the rotation and real spinor groups holds.
:::

## Discriminant kernels and spinor comparison

For an even integral lattice $L$ of signature $(2,n)$, define
$$
L^\vee=\{x\in L_{\mathbb Q}:b(x,L)\subseteq\mathbb Z\},
\qquad A_L=L^\vee/L,\qquad
q_{A_L}([x])=q(x)\bmod\mathbb Z.
$$
The induced action is $\rho_L\colon O(L)\to O(A_L,q_{A_L})$. Define
$$
\widetilde O(L)=\ker\rho_L,\qquad
\widetilde O_{\mathrm{sp}}^+(L)
=\ker(\rho_L,\chi_{\mathrm{sp}})
=\widetilde O(L)\cap K_{\mathbb R}(L).
$$
The notation $\widetilde O^+(L)$ denotes $\widetilde O_{\mathrm{sp}}^+(L)$ in [@Daw22, §§1.2–1.4], with discriminant form normalized as $b(x,x)\bmod2\mathbb Z$.

There is also a stable rational spinor kernel $\widetilde K_{\mathbb Q}(L)=\ker\rho_L\cap K_{\mathbb Q}(L)$. Their precise comparison is
$$
1\longrightarrow\widetilde K_{\mathbb Q}(L)
\longrightarrow\widetilde O_{\mathrm{sp}}^+(L)
\xrightarrow{\theta_{\mathbb Q}^L}
\theta_{\mathbb Q}^L(\ker\rho_L)\cap
\bigl(\mathbb Q_{>0}^\times/(\mathbb Q^\times)^2\bigr)
\longrightarrow1.
$$
If $L$ is even unimodular, $A_L=0$, and
$$
\widetilde K_{\mathbb Q}(L)=\widetilde O_{\mathrm{sp}}^+(L)
=K_{\mathbb Z}(L)=K_{\mathbb Q}(L)=K_{\mathbb R}(L).
$$

### Kneser's comparison theorem

For a prime $p$, define $\operatorname{rank}_p(L)$ as the maximal rank of a sublattice whose Gram determinant is prime to $p$. Define the *rational spinorial kernel*
$$
O'(L)=SO(L)\cap K_{\mathbb Q}(L),\qquad
\widetilde{SO}_{\mathrm{sp}}^+(L)=SO(L)\cap\widetilde O_{\mathrm{sp}}^+(L).
$$

::: {.theorem #thm:kneser-spinor-comparison title="Kneser conditions"}

Let $L$ be an even lattice (@def:even-lattice) of signature (@def:signature) $(2,n)$ with $n\geq2$. Suppose $L$ represents $-2$, $\operatorname{rank}_3(L)\geq5$, and $\operatorname{rank}_2(L)\geq6$. Then
$$
O'(L)=\widetilde{SO}_{\mathrm{sp}}^+(L)
=\langle s_u s_v:u,v\in L,\ b(u,u)=b(v,v)=-2\rangle.
$$
The generation statement is Kneser's theorem, as stated in [@GHS08, Theorem 1.1]; the equality with the stable real kernel (@def:kernel-cokernel) is [@GHS08, Corollary 1.2].
:::

::: {.proof}

This is [@GHS08, Theorem 1.1; @GHS08, Corollary 1.2].
:::

::: {.corollary #cor:kneser-full-spinor-kernel title="Integral and rational lifts under the Kneser conditions"}

Under the hypotheses of @thm:kneser-spinor-comparison,
$$
K_{\mathrm{lift},\mathbb Z}(L)=K_{\mathbb Q}(L)=\widetilde O_{\mathrm{sp}}^+(L)
=\langle s_a:a\in L,\ b(a,a)=-2\rangle.
$$
Moreover,
$$
\operatorname{im}\bigl(\operatorname{Spin}(L)(\mathbb Z)\to O(L)\bigr)
=O'(L)=\widetilde{SO}_{\mathrm{sp}}^+(L).
$$
:::

::: {.proof}

Assume the Kneser conditions and choose a root $a\in L$.

1. **Root reflection.** The formula $s_a(x)=x+b(x,a)a$ gives an integral isometry. For $x\in L^\vee$, its difference from $x$ lies in $L$, so $\rho_L(s_a)=1$. Also $\det(s_a)=-1$ and $\theta_{\mathbb Q}(s_a)=[1]$.
2. **Even parts (@def:even-odd-part-reflection-group).** The determinant-one parts of $K_{\mathbb Q}(L)$ and $\widetilde O_{\mathrm{sp}}^+(L)$ coincide and are generated by pairs of root reflections, by @thm:kneser-spinor-comparison.
3. **Odd parts (@def:even-odd-part-reflection-group).** Multiplication by $s_a$ identifies the determinant-minus-one part of each of these two groups (@def:group) with its determinant-one part, by step 1.
4. **Integral lifts.** The Clifford vector $a$ has $a^2=q(a)=-1$ and $a\bar a=1$. It is an integral norm-one lift of $s_a$. Products of these vectors lift the group generated by the root reflections; products of pairs lie in $\operatorname{Spin}(L)(\mathbb Z)$.
5. Steps 2–3 identify $K_{\mathbb Q}(L)$ with $\widetilde O_{\mathrm{sp}}^+(L)$ and give the stated generators. Step 4 and $K_{\mathrm{lift},\mathbb Z}(L)\subseteq K_{\mathbb Q}(L)$ identify the integral lifting subgroup (@def:integral-clifford-lifting-subgroup). For the even subgroup, step 4 gives surjectivity onto $O'(L)$; scalar extension places the image of $\operatorname{Spin}(L)(\mathbb Z)$ in $O'(L)$.
:::

::: {.example #ex:polarized-k3-spinor-kernel title="The polarized K3 period lattice"}

For a primitive polarization of degree $2d$, $d>0$, the orthogonal complement in $\Lambda_{\mathrm{K3}}$ is
$$
L_{2d}=2U\oplus2E_8(-1)\oplus\langle-2d\rangle
$$
[@GHS08, equation (3)]. Its unimodular summand has rank $20$, so $\operatorname{rank}_2(L_{2d})$ and $\operatorname{rank}_3(L_{2d})$ are at least $20$. It contains $2U$ and a vector of square $-2$. Consequently @cor:kneser-full-spinor-kernel gives
$$
K_{\mathrm{lift},\mathbb Z}(L_{2d})
=K_{\mathbb Q}(L_{2d})=\widetilde O_{\mathrm{sp}}^+(L_{2d}).
$$
By [@Dol96, Proposition 3.3], this is the component-preserving period group for the fixed primitive polarization embedding.
:::

## Clifford groups for nonperfect forms

Let $M^\perp=\ker b_q^\sharp$, and let $O_{M^\perp}(M,q)$ denote the subgroup fixing $M^\perp$ pointwise. Zemel's Clifford group and twisted center are
$$
\Gamma(M,q)=\{c\in C(M,q)^\times:cM(c')^{-1}=M\},
\qquad
\widetilde Z(C)=\{c\in C:cx=xc'\text{ for every }x\in M\}.
$$
Twisted adjoint action gives
$$
1\longrightarrow\widetilde Z(C)^\times
\longrightarrow\Gamma(M,q)
\xrightarrow{\pi}O_{M^\perp}(M,q),
\qquad N(c)\in\widetilde Z(C)^\times.
$$
Suppose $O_{M^\perp}(M,q)$ is generated by the $e$-reflections and Euler transformations of [@Zem21, eq. (8) and Def. 2.7]. Suppose also that $R\hookrightarrow S$, that $M_S$ has an orthogonal basis $(x_i)$, and that every nonzero member of $\{2\}\cup\{q_S(x_i)\}$ is a non-zero-divisor in $S$. Then $\pi$ is surjective [@Zem21, Corollary 3.3, Proposition 3.7, and Theorem 3.8].

::: {.example #ex:spinor-integral-extension title="A generic spinor class which does not extend over the integers"}

Let $M=\mathbb Z^2$ with $q(x,y)=x^2-2y^2$. Its polar Gram matrix is $\operatorname{diag}(2,-4)$. The isometry $g(x,y)=(x,-y)$ is the reflection in $v=(0,1)$ over $\mathbb Q$.

1. **Generic obstruction.** The reflection formula gives $\theta_{\mathbb Q}(g)=[-q(v)]=[2]$.
2. **Integral discriminant classes.** Since $\operatorname{Pic}(\mathbb Z)=0$, the image of $\operatorname{Disc}(\mathbb Z)$ in $\operatorname{Disc}(\mathbb Q)$ consists of $[1]$ and $[-1]$. Each has even $2$-adic valuation, whereas $[2]$ has odd valuation.
3. No element of $\operatorname{Disc}(\mathbb Z)$ specializes to this generic spinor obstruction. In particular, a $\operatorname{Disc}(\mathbb Z)$-valued invariant on all integral isometries, compatible with the stated generic spinor norm, cannot exist for this quadratic module.

After passage to $\mathbb Z[1/2]$, the polar form is perfect and $2$ is a unit. The class is then represented by the discriminant line with pairing $2$, or equivalently by the $\mu_2$-torsor $t^2=2$.

For $L=M\oplus\langle2\rangle$, where the last summand has bilinear Gram matrix $(2)$, extend $g$ by the identity. Then $L$ has signature $(2,1)$ and $\theta_{\mathbb Q}^L(g)=[2]$. Thus $g\in O_{\mathrm{sp}}^+(L)\setminus K_{\mathbb Q}(L)$.
:::

## Period groups and monodromy applications

::: {.definition #def:vhs-monodromy title="Monodromy of a lattice-valued variation" defines="monodromy of a lattice-valued variation; $m_{\mathbb V}$; $\Gamma_{\mathbb V}$"}

Let $\mathbb V_{\mathbb Z}$ be a polarized integral variation of Hodge structure (@def:polarized-integral-vhs) of weight two on a connected complex manifold $B$, with a base point $b$ and an isometry $\mathbb V_{\mathbb Z,b}\simeq L$. Its parallel transport (@rmk:calculus-flat-analytic) defines
$$
m_{\mathbb V}\colon\pi_1(B,b)\longrightarrow O(L),\qquad
\Gamma_{\mathbb V}=\operatorname{im}m_{\mathbb V}.
$$
For a moduli stack, use its orbifold fundamental group (@def:group). A different choice of fiber (@def:fiber-cofiber) isometry conjugates $\Gamma_{\mathbb V}$ in $O(L)$.
:::

For a weight-two variation of K3 type, with Hodge numbers $(1,n,1)$ and the type-IV sign convention, the period map from the connected universal cover of $B$ lands in one component of $\Omega_L$. Equivariance implies $\Gamma_{\mathbb V}\subseteq O_{\mathrm{sp}}^+(L)$. If the induced discriminant local system is constant, then $\rho_L\circ m_{\mathbb V}=1$, and consequently
$$
\Gamma_{\mathbb V}\subseteq\widetilde O_{\mathrm{sp}}^+(L).
$$
### Lattice-polarized K3 periods

Fix a primitive embedding $P\hookrightarrow\Lambda_{\mathrm{K3}}$ of an even lattice of signature $(1,t)$, where $\Lambda_{\mathrm{K3}}$ is the even unimodular lattice of signature $(3,19)$. Put $T=P^\perp$. The group of changes of marking fixing the polarization pointwise is
$$
\Gamma(P)=\{\gamma\in O(\Lambda_{\mathrm{K3}}):\gamma|_P=1\}.
$$
Restriction to $T$ is injective. Its image $\Gamma_P$ is
$$
\Gamma_P=\ker\bigl(O(T)\to O(A_T,q_{A_T})\bigr)=\widetilde O(T),
\qquad
\operatorname{Stab}_{\Gamma_P}(\Omega_T^+)=\widetilde O_{\mathrm{sp}}^+(T).
$$
The first equality is [@Dol96, Proposition 3.3]; the second follows by intersecting with the period-component stabilizer. Dolgachev's Corollary 3.2 rests on Theorem 3.1, whose assertion about the period fibres is false for the original ample and pseudo-ample definitions (see [@AE25, Remarks 4.3, 4.10, 4.24]). In particular the ample condition of @def:lattice-polarization-k3, namely that the chosen Weyl chamber contain some ample class, does not in general determine a unique marked surface from its period, even after excluding the root hyperplanes of $T$. The corrected quasipolarized problem, for a fixed very irrational vector, is @prop:quotient-stack-of-periods; the theorem below treats both ample problems.

Fix an open Weyl chamber $C=C(P)^+$ in a component of the positive cone of $P_{\mathbb R}$ as in @def:lattice-polarization-k3. For a period $z\in\Omega_T$ put $N_z=\Lambda_{\mathrm{K3}}\cap z^\perp$. For $w\in T_{\mathbb Q}$ of negative square let $H_w=\{z\in\Omega_T:(z,w)=0\}$, and set
$$
B=\Omega_T\setminus\bigcup_{\substack{r\in T\\r^2=-2}}H_r.
$$
A marking of a $P$-polarized surface is an isometry of its integral second cohomology with $\Lambda_{\mathrm{K3}}$ identifying the specified embedding of $P$ with the fixed embedding.

::: {.theorem #thm:k3-ample-period-chamber-gluing title="Ample lattice-polarized K3 period spaces"}

Let $\mathcal F_C$ denote the analytic moduli stack of pairs $(X,j)$ of the fixed primitive embedding type satisfying $j(C\cap P)\cap\operatorname{Amp}(X)\ne\varnothing$, and let $\mathcal F_h$ be the analogous stack for a fixed @term:def:very-irrational-vector $h\in C$ with $j_{\mathbb R}(h)$ ample.

1. The marked period map for $\mathcal F_h$ is an isomorphism onto $B$, and $\mathcal F_h\simeq[B/\Gamma_P]$.
2. Choose a @term:def:very-irrational-vector $h_i$ in each @term:def:small-cone-k3 of $C$. The marked space $Y_C$ for $\mathcal F_C$ is obtained by gluing copies $B_i=B$ along the identity on the open subsets
$$
B_{ij}=B\setminus
\bigcup_{\substack{\beta\in\Lambda_{\mathrm{K3}},\ \beta^2=-2\\
(\beta,h_i)(\beta,h_j)<0,\ \beta_T^2<0}}
H_{\beta_T},
$$
where $\beta_T$ denotes rational orthogonal projection to $T$. Its period map $Y_C\to B$ is locally an isomorphism, and $\mathcal F_C\simeq[Y_C/\Gamma_P]$.
3. At $z\notin B$ the ample fiber is empty. At $z\in B$ the marked fiber is the set of connected components of
$$
C\setminus\bigcup_{\substack{\beta\in N_z\\\beta^2=-2}}\beta^\perp .
$$
The same set parametrizes geometric isomorphism classes of pointwise $P$-labelled pairs over the arithmetic period class of $z$.
4. Every morphism from $Y_C$ to a separated complex analytic space factors uniquely through $Y_C\to B$. The analogous assertion for its coarse analytic quotient holds with target $\Gamma_P\backslash B$. If a fiber of $Y_C\to B$ has more than one point, $Y_C$ is nonseparated.

For the fixed-vector problem on one component $B^+=B\cap\Omega_T^+$ the quotient is $[B^+/\widetilde O_{\mathrm{sp}}^+(T)]$. This presents the entire fixed-vector stack if $\Gamma_P$ exchanges the two period components; otherwise the two component quotients are separate. The same component convention applies to $Y_C$.
:::

::: {.proof}

Since $P$ contains a positive vector, a marked K3 surface with period in $\Omega_T$ is projective and has hyperbolic Néron–Severi lattice $N_z$. An algebraic root perpendicular to $P$ is effective up to sign and precludes ampleness of any class in $P_{\mathbb R}$. In its absence, each full open root chamber of $N_z$ in the positive component containing $C$ that meets $C$ determines a marked isomorphism class, by period surjectivity and the strong Torelli theorem with its Weyl-chamber description [@AE25, Theorems 3.4, 3.12 and Corollary 3.13]. The intersections of full chambers with $C$ are convex and relatively open; each nonempty intersection contains an integral positive class after rescaling a rational vector. They are exactly the components in (3): every root has constant sign on a component, and different full chambers have different root signs. A change of marking in $\Gamma(P)$ fixes every vector of $C$ and therefore preserves each intersection with $C$ under transport. In particular its period stabilizer cannot identify distinct components. This proves (3) for geometric points, without taking a quotient by $O(P)$.

For fixed very irrational $h$ the marked quasipolarized space is smooth, with an étale period map whose fiber is a torsor under the Weyl group of the transverse algebraic roots. Its ample locus is isomorphic to $B$ [@AE25, Theorem 4.7 and Corollary 4.8]. The change-of-marking quotient gives (1) [@AE25, Theorem 4.22; @BBV25, Theorems 5.5–5.6]. The restriction to the ample locus is essential: the quasipolarized stack is the quotient of the marked quasipolarized space, not in general the quotient of $\Omega_T$.

The small-cone decomposition is locally finite and the ample condition is constant within a small cone for a fixed surface of the prescribed embedding type [@AE25, Propositions 4.14 and 4.17]. Thus the condition for $h_i$ is equivalent to ampleness of any one integral class in that small cone, an open condition on families. Every full chamber meeting $C$ contains a small cone, since its intersection with $C$ is open, the small-cone walls are locally finite, and each small cone is disjoint from every eligible root mirror. The fixed-vector charts therefore cover the functor in (2).

At a period of $B$, the chambers containing $h_i$ and $h_j$ coincide precisely when no algebraic root separates the two vectors. Roots in $P$ cannot separate them, and no algebraic root is perpendicular to $P$. A separating algebraic root has nonzero projections $\beta_P\in P^\vee$ and $\beta_T\in T^\vee$, each of negative square, since the first projection is perpendicular to a positive vector of $C$ and the second to the period's positive two-plane. Conversely a root in the union defining $B_{ij}$ is algebraic on $H_{\beta_T}$ and separates $h_i$ and $h_j$. No endpoint is on a root mirror by very irrationality and the definition of $B$. This proves the overlap formula.

The union in that formula is locally finite. The separating projection $\beta_P$ has $-2<\beta_P^2<0$ and is perpendicular to some point of the compact segment joining $h_i$ and $h_j$ in the positive cone. Negative definiteness on the perpendicular spaces, uniformly over the segment, bounds its Euclidean norm. For $\beta_T$, whose square also lies in $(-2,0)$, the same argument over any compact family of positive two-planes in $\Omega_T$ bounds its Euclidean norm when its hyperplane meets that family. Both dual lattices are discrete, so only finitely many pairs of projections contribute on a compact subset. Every such hyperplane is proper, hence $B_{ij}$ is open dense in $B$.

The charts represent the corresponding marked open subfunctors, and the universal marked families agree on their overlaps by the fine marked moduli property [@AE25, Theorem 4.7]. Their unique marked isomorphisms satisfy the cocycle condition. Gluing therefore represents the entire marked functor. The action of $\Gamma(P)$ fixes the polarization lattice pointwise, so each chart is invariant and the action on each chart is its restriction action on $B$. Forgetting the full marking gives the quotient in (2). Restriction to a period component gives the stated stabilizer and component convention.

If two distinct points lie over $z$, their chart neighborhoods meet over the dense intersection $B_{ij}$ and cannot be separated. A map to a separated analytic space restricts to maps from the copies of $B$ agreeing on the dense open overlaps. These restrictions agree everywhere by separatedness and reducedness, so they define the unique map from $B$. For the coarse quotient the common restriction is $\Gamma_P$-invariant and descends to the analytic quotient. This proves (4).
:::

For rank one there is only one positive ray in the chosen positive component, and every positive vector lies in the same small cone. Thus the two ample predicates have the same period presentation in rank one. In higher rank they can differ even over the open root complement [@AE25, Remarks 4.3, 4.10 and 4.24]. The following calculations determine the chamber fibers in explicit embedding types.

::: {.proposition #prop:un-ample-period-fibers title="Ample period fibers for $U(n)$"}

For $n\geq2$, fix a primitive embedding $P=U(n)\hookrightarrow\Lambda_{\mathrm{K3}}$ with basis $e,f$, $e^2=f^2=0$, $(e,f)=n$, and take $C=\{xe+yf:x,y>0\}$. Let $\gamma:A_P\to A_T$ be the discriminant anti-isometry of unimodular gluing, so $\Lambda_{\mathrm{K3}}\subset P^\vee\oplus T^\vee$ is defined by the graph of $\gamma$.
For $z\in B$, set
$$
S_z=\left\{\frac vu:
\begin{array}{l}
u,v\in\mathbb Z_{>0},\ uv<n,\ \exists w\in T^\vee\cap z^\perp,\\
w^2=-2+\frac{2uv}{n},\quad
[w]=\gamma\left[\frac{-ve+uf}{n}\right]
\end{array}\right\}.
$$
The fiber of $\mathcal F_C$ over the arithmetic period class of $z$ has exactly $1+|S_z|$ geometric isomorphism classes, and
$$
1+|S_z|\leq 1+\sum_{m=1}^{n-1}2^{\omega(m)},
$$
where $\omega(m)$ counts distinct prime divisors. The fiber outside $B$ is empty.
:::

::: {.proof}

The lattice $P$ has no roots because its squares are multiples of $2n$. For a root $\beta\in N_z$ whose hyperplane meets $C$, change its sign so that $u=(\beta,e)>0$ and $v=-(\beta,f)>0$. Write its orthogonal projections as
$$
\begin{aligned}
p&=\frac{-ve+uf}{n}, & p^2&=-\frac{2uv}{n},\\
w&=\beta-p, & w^2&=-2+\frac{2uv}{n}.
\end{aligned}
$$
Primitivity and the absence of roots in $P$ imply $w\ne0$. Since $N_{z,\mathbb R}\cap T_{\mathbb R}$ is negative definite, $uv<n$ (cf. [@AE25, Example 4.12]). The discriminant-graph condition is precisely integrality of $p+w$ in the unimodular overlattice. Conversely a pair $p,w$ satisfying these conditions yields an algebraic root with wall $x/y=v/u$. Projectivizing $C$ thus gives the positive interval cut by the distinct slopes in $S_z$. The count follows from @thm:k3-ample-period-chamber-gluing(3). Each eligible slope has a unique coprime pair of positive numerator and denominator with product $m<n$. The number of coprime ordered factorizations of $m$ is $2^{\omega(m)}$, obtained by assigning each prime power of $m$ to exactly one factor.
:::

::: {.example #ex:u2-ample-period-two-point title="Two ample $U(2)$-polarizations with the same period"}

In $\Lambda_{\mathrm{K3}}=U^{\oplus3}\oplus E_8(-1)^{\oplus2}$ with hyperbolic bases $e_i,f_i$, embed $U(2)$ by $e=e_1+e_2$, $f=f_1+f_2$. Set $\delta=e_1-f_1$ and $N=\langle e,f,\delta\rangle$. In this basis
$$
\operatorname{Gram}(N)=
\begin{pmatrix}0&2&-1\\2&0&1\\-1&1&-2\end{pmatrix},
\qquad
\det N=4,\qquad
N\cap T=\mathbb Z(2\delta-e+f).
$$
The last generator has square $-4$. Both $P$ and $N$ are primitive: the coefficients of a rational combination $ae+bf+c\delta$ in the first two hyperbolic planes are $(a+c,b-c,a,b)$, and integrality forces $a,b,c$ to be integers. The projection of $\delta$ to $P_{\mathbb Q}$ has square $-1$ and its transverse projection also has square $-1$, so $N$ has signature $(1,2)$.

Choose a very general period of $\Omega_{N^\perp}$. The domain is nonempty by signature $(2,17)$, and outside the countably many proper extra algebraic hyperplanes, primitivity gives $N_z=N$. Period surjectivity realizes this lattice as the Néron–Severi lattice [@AE25, Theorem 3.12]. There are no transverse roots. By @prop:un-ample-period-fibers only the pair $u=v=1$ is eligible, and $\delta$ gives the wall $x=y$. The fiber therefore has exactly two points, even after quotienting by the pointwise marking stabilizer.

In fact for this embedding, put $w_0=\delta-(e-f)/2\in T^\vee$, so $w_0^2=-1$ and $2w_0\in T$. Over $B$ the two-point fibers occur exactly on
$$
B\cap\bigcup_{\substack{w\in T^\vee,\ w^2=-1\\[w]=[w_0]\in A_T}}H_w .
$$
Every root normalized as in @prop:un-ample-period-fibers has $P$-projection $(-e+f)/2$; subtracting $-\delta$ shows that its transverse projection is congruent to $-w_0$ modulo $T$. Conversely $(-e+f)/2+w$ for any such $w$ differs from $-\delta$ by a vector of $T$, and has square $-2$. Since $[w_0]=[-w_0]$, this is precisely the discriminant-class condition. Off the indicated union the fiber has one point.
:::

::: {.proposition #prop:un-ample-wall-realization title="Realizing wall slopes for $U(n)$"}

For $n\geq2$, fix the primitive embedding $P=U(n)$ defined by $e=e_1$ and $f=nf_1+e_2$. Every slope $v/u$ with $u,v\in\mathbb Z_{>0}$ coprime and $uv<n$ occurs on $B$.

More precisely, put $\delta=uf_1-vf_2+e_3-f_3$, $N=P+\mathbb Z\delta$ and $w=\delta-(-ve+uf)/n$. At a very general period of $\Omega_{N^\perp}$, the set of slopes is
$$
\left\{\frac{v'}{u'}:
\begin{array}{l}
c\in\mathbb Z,\quad 0<c^2(n-uv)<n,\quad 1\leq u',v'<n,\\
u'\equiv cu\pmod n,\quad v'\equiv cv\pmod n,\quad
u'v'=n-c^2(n-uv)
\end{array}\right\}.
$$
:::

::: {.proof}

The coefficients at $e_3,e_2,e_1$ recover in that order the coefficients of $\delta,f,e$ in any rational combination, proving primitivity of $P$ and $N$. We have
$$
\begin{aligned}
\delta^2&=-2, &(\delta,e)&=u, &(\delta,f)&=-v,\\
w^2&=-2(n-uv)/n,\qquad&
N\cap T&=\mathbb Z(nw), &(nw)^2&=-2n(n-uv).
\end{aligned}
$$
Indeed $Ae+Bf+c\delta\in T$ is equivalent to $nB=-cu$ and $nA=cv$, which force $n\mid c$ by coprimality of $u,v$. Since $(nw)^2\leq-4$, there are no transverse roots at a very general period with $N_z=N$, obtained as in @ex:u2-ample-period-two-point since $N$ has signature $(1,2)$. The root $\delta$ realizes the prescribed slope.

Normalize the sign of any root $Ae+Bf+c\delta$ meeting $C$ as in @prop:un-ample-period-fibers. Its pairings are $u'=nB+cu>0$ and $v'=-nA+cv>0$, and its transverse projection is $cw$. Substituting into the square identity gives
$$
-\frac{2u'v'}{n}-\frac{2c^2(n-uv)}{n}=-2.
$$
Thus $0<c^2(n-uv)<n$ and $1\leq u',v'<n$. For each such $c$ there is at most one candidate pair in that range, determined by the two residues. Conversely the congruences recover integral $A,B$ and the product identity guarantees a root. Counting distinct ratios gives the exact set of slopes at this period.
:::

::: {.example #ex:u7-ample-period-three-point title="Three ample pairs on a single Heegner hyperplane"}

Use @prop:un-ample-wall-realization with $n=7,u=2,v=3$. Then
$$
\operatorname{Gram}(N)=
\begin{pmatrix}0&7&2\\7&0&-3\\2&-3&-2\end{pmatrix},
\quad
\det N=14,\quad
N\cap T=\mathbb Z(7w),\quad (7w)^2=-14 .
$$
Only $c=\pm1,\pm2$ are eligible. For $c=1,-1,2,-2$ the candidate pairs $(u',v')$ are respectively $(2,3),(5,4),(4,6),(3,1)$. The product condition $u'v'=7-c^2$ leaves $(2,3)$ and $(3,1)$, corresponding to the roots $\delta$ and $-e+f-2\delta$. The walls have slopes $3/2$ and $1/3$; their transverse projections $w$ and $-2w$ define the same period hyperplane. Thus at a very general point of $H_w$ the fiber has exactly three geometric isomorphism classes of ample $U(7)$-labelled K3 surfaces. The number of distinct period hyperplanes alone does not determine the fiber cardinality.
:::

::: {.example #ex:anisotropic-ample-period-infinite title="An infinite ample fiber and a Pell equation"}

In the same K3 lattice take
$$
\begin{aligned}
u&=e_1+2f_1,& v&=e_2-4f_2,& \delta&=2f_2+e_3-f_3,\\
P&=\langle u,v\rangle,& N&=\langle u,v,\delta\rangle .
\end{aligned}
$$
The Gram matrices and determinant are
$$
\operatorname{Gram}(P)=\operatorname{diag}(4,-8),\qquad
\operatorname{Gram}(N)=
\begin{pmatrix}4&0&0\\0&-8&2\\0&2&-2\end{pmatrix},
\qquad \det N=48.
$$
The coefficients at $e_1,e_2,e_3$ show that $P$ and $N$ are primitive. Put $w=\delta+v/4\in T^\vee$. Then $w^2=-3/2$ and the orthogonality equations give
$$
N\cap T=\mathbb Z(4w)=\mathbb Z(4\delta+v),\qquad (4w)^2=-24 .
$$
The positive component $C=\{xu+yv:x>0,\ |y|<x/\sqrt2\}$ is a full Weyl chamber, since $P$ has no roots. At a very general period of $\Omega_{N^\perp}$ we have $N_z=N$ as in @ex:u2-ample-period-two-point, since $N$ has signature $(1,2)$. In particular the period is in $B$.

A root $\beta=au+bv+c\delta$ meeting $C$ has negative $P$-projection, whose square is $-2+3c^2/2$. Therefore $c=\pm1$ (the value $c=0$ is excluded by rootlessness of $P$). Change sign to take $c=1$. The root-square identity and wall equation become
$$
\begin{aligned}
a^2&=2b^2-b,\\
t^2-8a^2&=1,\quad t=4b-1\equiv-1\pmod4,\\
y/x&=2a/t.
\end{aligned}
$$
Conversely every such Pell solution gives a root with negative $P$-projection, hence a wall in $C$.

The Pell generator theorem is classical [@IR98, §17.5]; see also the formal statement [`Pell.IsFundamental.eq_zpow_or_neg_zpow`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Pell.html#Pell.IsFundamental.eq_zpow_or_neg_zpow). The following is a direct proof for this particular arithmetic equation, not a formal verification of the geometric argument. Write $\varepsilon=3+\sqrt8$. The norm-one elements $t+a\sqrt8$ are exactly $\pm\varepsilon^k$ for $k\in\mathbb Z$: if $\alpha=t+a\sqrt8>0$ has norm one, multiply it by a suitable integral power of $\varepsilon$ to obtain $\eta=p+q\sqrt8$ with $1\leq\eta<\varepsilon$. Then $p=(\eta+\eta^{-1})/2\in[1,3)$ is integral. The value $p=2$ is impossible since it would give $8q^2=3$, and $p=1$ forces $q=0$. Negative norm-one elements follow by multiplication by $-1$. Each solution has odd $t$, so exactly one common sign of its two coefficients gives $t\equiv-1\pmod4$. The wall slopes are consequently
$$
r_k=\frac{1}{\sqrt2}
\frac{\varepsilon^k-\varepsilon^{-k}}{\varepsilon^k+\varepsilon^{-k}},
\qquad k\in\mathbb Z .
$$
They are strictly increasing with limits $-1/\sqrt2$ and $1/\sqrt2$ at the two ends. The restricted root arrangement therefore has precisely the projective chamber intervals $(r_k,r_{k+1})$. By @thm:k3-ample-period-chamber-gluing(3), the ample fiber at this very general period consists of countably infinitely many geometric isomorphism classes, indexed by $\mathbb Z$. At every period of $H_w\cap B$ the displayed roots are still algebraic, so the fiber is infinite there as well, though additional roots can subdivide the intervals. Infinite small-cone decompositions and infinite fibers for the large-chamber ample predicate are discussed in [@AE25, Example 4.13, Proposition 4.14 and Remark 4.24].
:::

::: {.corollary #cor:k3-large-chamber-not-quasicompact title="Failure of quasi-compactness for the large-chamber ample moduli"}

For the anisotropic $P$ and $C$ of @ex:anisotropic-ample-period-infinite, the algebraic moduli stack of primitive $P$-polarizations satisfying the ample predicate of @def:lattice-polarization-k3 over $\mathbb C$ is not quasi-compact, even on the fixed embedding-type locus. Its coarse algebraic space is not quasi-compact either.
:::

::: {.proof}

For the choice of allowed ample classes $C$, the algebraic moduli stack is locally of finite type and quasi-separated, with finite inertia; its primitive locus is open [@BBV25, Lemma 2.10, Theorem 2.11 and Proposition 2.12]. It has the Zariski open cover by the conditions $j(h)$ ample for $h\in C\cap P$. Each of these opens contains at most one point of the infinite fiber in @ex:anisotropic-ample-period-infinite, since $h$ either lies on a wall or belongs to one of its chamber intervals. Consequently no finite subfamily covers the stack, or its fixed embedding-type locus. The coarse morphism induces a homeomorphism on underlying topological spaces [@BBV25, §2.4], yielding the same conclusion for the coarse space. In particular these spaces need not be of finite type over $\mathbb C$.
:::
