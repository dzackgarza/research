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

Let $L$ have signature (@def:signature) $(2,n)$, with $n\geq1$, and let $b$ be its bilinear form. Its type-IV period domain is
$$
\Omega_L=\{[\omega]\in\mathbb P(L\otimes\mathbb C):
b(\omega,\omega)=0,\ b(\omega,\bar\omega)>0\}.
$$
The map $[\omega]\mapsto\langle\operatorname{Re}\omega,\operatorname{Im}\omega\rangle$, with this ordered orientation (@def:free-module-orientation), identifies it with the space of oriented positive-definite real two-planes. It has two connected components. The action on them defines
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
The first equality is [@Dol96, Proposition 3.3]; the second follows by intersecting with the period-component stabilizer.

Let $C=C(P)^+$ be the open Weyl chamber of @def:lattice-polarization-k3. Write $H_w=\{z\in\Omega_T:(z,w)=0\}$ for a period hyperplane, interpreting $z$ as its complex line, and put
$$
B=\Omega_T\setminus\bigcup_{\delta\in T,\ \delta^2=-2} H_\delta.
$$
For a fixed very irrational $h\in C$, the marked $(P,h)$-ample functor is represented by $B$, with its universal marked family [@AE25, Theorem 4.7 and Corollary 4.8]. Thus the analytic stack of $(P,h)$-ample pairs with the given embedding type and the polarization labelled pointwise is $[B/\Gamma_P]$; the quasipolarized stack is the quotient of the marked quasipolarized space, not of $\Omega_T$ [@AE25, Theorem 4.22]. See @prop:quotient-stack-of-periods for the marking-torsor construction, including the group action on families. If $\Gamma_P$ exchanges the two period components, restriction to one component gives the equivalent quotient $[B^+/\widetilde O_{\mathrm{sp}}^+(T)]$, where $B^+=B\cap\Omega_T^+$; otherwise the component quotients are separate [@BBV25, Proposition 3.8 and Theorem 5.6]. The ample condition of [@Dol96, §1, Definition] permits any ample class in $C$ and need not have this period quotient [@AE25, Remarks 4.3, 4.10 and 4.24].

::: {.proposition #prop:k3-large-chamber-period-space title="Period space for the large Weyl chamber ample condition"}

For the fixed primitive embedding $P\hookrightarrow\Lambda_{\mathrm{K3}}$ and the ample condition that $j(C\cap P)$ contains an ample class, let $h_i$ be one very irrational vector in each small cone in $C$.

The marked moduli space $Y_C$ is obtained by gluing copies $B_i=B$ by the identity on
$$
B_{ij}=B\setminus
\bigcup_{\substack{\beta\in\Lambda_{\mathrm{K3}},\ \beta^2=-2\\
(\beta,h_i)(\beta,h_j)<0,\ \beta_T^2<0}}
H_{\beta_T},
$$
where $\beta_T$ is the rational orthogonal projection to $T$. The analytic stack of ample $P$-labelled pairs of the specified embedding type is $[Y_C/\Gamma_P]$, with $\Gamma_P$ acting on the periods in each chart. The period map is induced by $Y_C\to B$.

For $z\in B$, put $N_z=\Lambda_{\mathrm{K3}}\cap z^\perp$. The geometric marked fiber is the set of full root chambers of the positive component of $(N_z)_{\mathbb R}$ containing $C$ that meet $C$. Equivalently it is the set of connected components of
$$
C\setminus\bigcup_{\beta\in N_z,\ \beta^2=-2}\beta^\perp.
$$
The same set parametrizes isomorphism classes of $P$-labelled pairs over the arithmetic period of $z$; the quotient here does not identify polarizations by automorphisms of $P$. Over $\Omega_T\setminus B$ the ample fiber is empty.
:::

::: {.proof}
By surjectivity of the K3 period map, the marked Torelli theorem and the simply transitive Weyl group action on the chambers of a chosen positive component, the marked objects over $z$ correspond to Kähler chambers [@AE25, Theorems 3.4, 3.12 and Corollary 3.13]. Since $P\subset N_z$ has signature $(1,t)$, these surfaces are projective. A root in $N_z\cap T$ obstructs ampleness: one of its signs is effective and every class in $P$ pairs to zero with it. Otherwise the full chambers meeting $C$ have open convex intersections with $C$. Each such intersection contains a rational positive class and thus an integral ample class after scaling. Distinct intersections have opposite signs for some root. The pointwise stabilizer of $P$ preserves the intersection with $C$ of every chamber it transports, so passing to the arithmetic period cannot identify distinct intersections.

Each fixed-$h_i$ chart is $B$ by the marked period theorem [@BBV25, Theorem 5.5]. It is an open subspace of the large-chamber moduli functor: the small-cone condition is independent of the choice of vector in the cone on the ample locus, and one can use a fixed integral vector there [@AE25, Proposition 4.17]. Every nonempty open chamber intersection with $C$ contains a point off the locally finite small-cone walls [@AE25, Proposition 4.14]. The small cone containing that point lies in the full chamber, since all its algebraic root inequalities have constant signs there. Hence the charts cover.

At a period $z\in B$ the full chambers containing $h_i$ and $h_j$ coincide exactly when no algebraic root separates them. A root in $P$ cannot separate two vectors of $C$; roots perpendicular to $P$ were excluded by the definition of $B$. For a separating algebraic root, its two orthogonal projections $\beta_P\in P^\vee$ and $\beta_T\in T^\vee$ are nonzero and have squares in $(-2,0)$. Indeed $\beta_P$ is perpendicular to a positive vector between the two directions in $C$, and $\beta_T$ is perpendicular to the positive period plane. Conversely each root in the displayed union is algebraic exactly on $H_{\beta_T}$, where it separates the two chambers.

The union defining $B_{ij}$ is locally finite: normalize $h_i,h_j$ in an affine slice of the positive cone of $P$ and join them by a compact segment therein. A possible $\beta_P$ is perpendicular to a point of that segment, where the orthogonal form is negative definite. Uniform negative definiteness along the segment bounds its Euclidean norm from the bound on its square. Likewise for periods in a compact subset of $\Omega_T$, the orthogonal spaces of their positive planes are uniformly negative definite, bounding the Euclidean norm of $\beta_T$. Discreteness of both dual lattices gives finitely many such pairs. Each hyperplane is proper, so $B_{ij}$ is open and dense in each component of $B$.

On $B_{ij}$ the marked objects coincide. The representing property of the fixed-vector charts identifies the corresponding universal marked families uniquely, compatibly on triple intersections, giving the asserted analytic gluing and its universal family. Forgetting the marking is descent along the torsor of markings extending the specified $P$-embedding, as in @prop:quotient-stack-of-periods. The group $\Gamma(P)$ fixes every $h_i$, so its action on $Y_C$ preserves each chart and induces the stated quotient.
:::

If two distinct points of $Y_C$ lie over $z$, the two charts through them intersect over a dense open subset of $B$. The points cannot have disjoint neighborhoods, so $Y_C$ is not separated. Any morphism from $Y_C$ to a separated analytic space factors uniquely through $B$: the restrictions to the copies of $B$ agree on dense overlaps and hence agree on all of $B$ by the closed diagonal and reducedness of $B$. By invariance, the same factorization for maps from the coarse analytic quotient to separated analytic spaces is through $B/\Gamma_P$. For rank one there is just one small cone in the chosen positive ray, so the two ample conditions agree.

::: {.example #ex:k3-u2-period-fiber title="A two-point ample period fiber for $U(2)$"}

Take hyperbolic bases $e_i,f_i$ of the three copies of $U$ in $\Lambda_{\mathrm{K3}}$, and embed $P=U(2)$ primitively by $e=e_1+e_2$, $f=f_1+f_2$. Its positive chamber is $C=\{ae+bf:a,b>0\}$, since $P$ has no roots.

At a period $z\in B$, for any root $\beta\in N_z$ whose wall meets $C$, choose its sign so that $u=(\beta,e)>0$ and $v=-(\beta,f)>0$. Its projections satisfy
$$
\beta_P=\frac{-ve+uf}{2},\qquad \beta_P^2=-uv,\qquad
\beta_T^2=-2+uv<0.
$$
The transverse projection is nonzero because $P$ is primitive and rootless. Consequently $uv<2$ and $u=v=1$. All mixed-root walls in $C$ therefore have equation $a=b$. By @prop:k3-large-chamber-period-space, the fiber has one point in the absence of a mixed-root wall and two points if such a wall occurs.

Set $\delta=e_1-f_1$ and $N=P+\mathbb Z\delta$. Its Gram matrix is
$$
\begin{pmatrix}0&2&-1\\2&0&1\\-1&1&-2\end{pmatrix}.
$$
It has determinant $4$ and signature $(1,2)$: the $P$-projection of $\delta$ has square $-1$, as does the transverse projection. The first four coordinates of a rational linear combination are $(a+c,b-c,a,b)$, so integrality forces $a,b,c\in\mathbb Z$ and $N$ is primitive. The lattice $N^\perp$ has signature $(2,17)$. A very general period in $\Omega_{N^\perp}$ satisfies $N_z=N$: exclude the countably many proper hyperplanes for vectors outside $N_{\mathbb Q}$ and use primitivity. Here
$$
N\cap T=\mathbb Z(2\delta-e+f),\qquad (2\delta-e+f)^2=-4,
$$
so $z\in B$, and $(ae+bf,\delta)=b-a$ gives two distinct ample $P$-labelled pairs with the same arithmetic period.

For $w_0=\delta-(e-f)/2$ one has $w_0\in T^\vee$, $w_0^2=-1$ and $2w_0\in T$. The two-point locus in $B$ is exactly the union of $H_w\cap B$ for $w\in T^\vee$ with $w^2=-1$ and $[w]=[w_0]\in A_T$. Indeed the normalized root has $P$-projection $(-e+f)/2$, so its difference with $-\delta$ belongs to $T$. Conversely these conditions give the integral root $(-e+f)/2+w$ by adding an element of $T$ to $-\delta$; its square is $-2$. This proves the locus description for this embedding.
:::

::: {.proposition #prop:k3-un-period-fiber title="Ample fiber counts for $U(n)$"}

Let $n\ge2$, fix a primitive embedding $P=U(n)$, with isotropic basis $e,f$ satisfying $(e,f)=n$, and take $C=\{ae+bf:a,b>0\}$. Write $\gamma:A_P\to A_T$ for the discriminant anti-isometry of the unimodular gluing. For $z\in B$ define the set of slopes
$$
S_z=\left\{\frac vu:\ u,v\in\mathbb Z_{>0},\ uv<n,\
\exists w\in T^\vee\cap z^\perp,\quad
w^2=-2+\frac{2uv}{n},\quad
[w]=\gamma\left[\frac{-ve+uf}{n}\right]\right\}.
$$
The number of geometric isomorphism classes of ample $P$-labelled pairs over the arithmetic period of $z$ equals $1+|S_z|$ and is at most $1+\sum_{m=1}^{n-1}2^{\omega(m)}$, where $\omega(m)$ counts the distinct prime divisors of $m$.
:::

::: {.proof}
Normalize each mixed root as in @ex:k3-u2-period-fiber. Its $P$-projection is $p=(-ve+uf)/n$, of square $-2uv/n$. Its transverse projection $w$ has negative square $-2+2uv/n$, which yields $uv<n$ (the small-cone inequality of [@AE25, Example 4.12]). Integrality of $p+w$ is equivalent to the discriminant gluing condition. Conversely every pair satisfying these conditions gives an algebraic root and hence the wall $a/b=v/u$. Projectivizing $C$ gives the positive real interval, divided by its distinct slopes into $1+|S_z|$ intervals; apply @prop:k3-large-chamber-period-space. Each reduced slope has coprime positive numerator and denominator whose product is less than $n$. The ordered coprime factorizations of $m$ are counted by assigning each prime power of $m$ to one factor, giving the bound.
:::

::: {.example #ex:k3-un-single-hyperplane-fibers title="Realized slopes and a three-point fiber on a single Heegner divisor"}

Fix the embedding $e=e_1$, $f=nf_1+e_2$ for $U(n)$. For coprime $u,v>0$ with $uv<n$ put
$$
\delta=u f_1-v f_2+e_3-f_3,\qquad N=P+\mathbb Z\delta,\qquad
w=\delta-\frac{-ve+uf}{n}.
$$
The coefficients of $e_3,e_2,e_1$ successively recover the coefficients of $\delta,f,e$ in a rational combination, so both embeddings are primitive. One has $\delta^2=-2$, $(\delta,e)=u$, $(\delta,f)=-v$ and $w^2=-2(n-uv)/n$, giving signature $(1,2)$ for $N$. For $Ae+Bf+c\delta$ to belong to $T$, one needs $nB=-cu$ and $nA=cv$; coprimality gives $n\mid c$. Thus $N\cap T=\mathbb Z(nw)$ with $(nw)^2=-2n(n-uv)\le-4$. A very general period of $\Omega_{N^\perp}$ has $N_z=N$ and belongs to $B$, realizing the slope $v/u$.

For a root $\beta=Ae+Bf+c\delta$ whose wall meets $C$, normalize its sign and put $u'=nB+cu>0$, $v'=-nA+cv>0$. The root-square equation and integrality become
$$
u'v'=n-c^2(n-uv)>0,\qquad u'\equiv cu\pmod n,\qquad v'\equiv cv\pmod n.
$$
Here $0<c^2(n-uv)<n$ and $1\le u',v'\le n-1$, since $P$ is rootless. For each such $c$ the congruences specify at most one pair in the range. These conditions suffice: solve for integral $A,B$ and the norm identity gives a root.

For $n=7$, $u=2$, $v=3$, the Gram matrix of $N$ has rows $(0,7,2)$, $(7,0,-3)$, $(2,-3,-2)$, determinant $14$, and $(7w)^2=-14$. For $c=1,-1,2,-2$ the candidate residues $(u',v')$ are respectively $(2,3),(5,4),(4,6),(3,1)$. Comparing the products with $7-c^2$ leaves exactly $(2,3)$ and $(3,1)$, from the roots $\delta$ and $-e+f-2\delta$. Their slopes are $3/2$ and $1/3$. Their transverse projections $w$ and $-2w$ define the same period hyperplane $H_w$; the very general period on it has exactly three geometric ample isomorphism classes.
:::

::: {.example #ex:k3-anisotropic-infinite-ample-fiber title="An infinite ample fiber for an anisotropic rank-two polarization"}

Put $u=e_1+2f_1$, $v=e_2-4f_2$, $\delta=2f_2+e_3-f_3$ in the K3 lattice and let $P=\langle u,v\rangle$, $N=P+\mathbb Z\delta$. Their Gram matrices are
$$
\operatorname{diag}(4,-8),\qquad
\begin{pmatrix}4&0&0\\0&-8&2\\0&2&-2\end{pmatrix}.
$$
Both embeddings are primitive, as the coefficients of $e_1,e_2,e_3$ recover the rational coefficients of the basis vectors. The second matrix has determinant $48$ and signature $(1,2)$. For $w=\delta+v/4\in T^\vee$, one has $w^2=-3/2$ and $N\cap T=\mathbb Z(4w)$ with $(4w)^2=-24$. The very general period in $\Omega_{N^\perp}$ satisfies $N_z=N$ and lies in $B$. Since $P$ is rootless, its positive chamber is $C=\{xu+yv:x>0,\ |y|<x/\sqrt2\}$.

For a root $\beta=au+bv+c\delta$ whose wall meets $C$, its $P$-projection has square $-2+3c^2/2<0$, so $c=\pm1$ (the case $c=0$ is impossible). Choose its sign to make $c=1$. The norm equation becomes $a^2=2b^2-b$. Setting $t=4b-1$ gives
$$
t^2-8a^2=1,\qquad t\equiv-1\pmod4,\qquad
\frac yx=\frac{2a}{t}\quad\text{on }\beta^\perp.
$$
Conversely each such solution gives an integral root whose wall meets $C$.

Let $\varepsilon=3+\sqrt8$. All norm-one elements of $\mathbb Z[\sqrt8]$ are $\pm\varepsilon^k$, $k\in\mathbb Z$: for a positive norm-one element $\alpha$, multiply by $\varepsilon^{-k}$ so that $1\le\eta<\varepsilon$. Write $\eta=p+q\sqrt8$; then $p=(\eta+\eta^{-1})/2$ is an integer in $[1,3)$. The case $p=2$ gives $8q^2=3$, impossible, so $p=1$, $q=0$, $\eta=1$. Negative elements follow by sign change. Since $t$ is odd, precisely one choice of common sign of the coefficients satisfies the congruence modulo $4$. Hence the distinct projective wall slopes are
$$
r_k=\frac1{\sqrt2}\frac{\varepsilon^k-\varepsilon^{-k}}{\varepsilon^k+\varepsilon^{-k}},
\qquad k\in\mathbb Z.
$$
They increase strictly from $-1/\sqrt2$ to $1/\sqrt2$ in the limit, leaving precisely the open intervals $(r_k,r_{k+1})$. Each contains a rational direction, so by @prop:k3-large-chamber-period-space the geometric fiber of ample $P$-labelled pairs at the chosen period is countably infinite. At every period in $H_w\cap B$ these same walls occur; additional algebraic roots may further subdivide the intervals.

The algebraic stack of primitively $P$-polarized pairs for the condition that some class of $C$ be ample is covered by the Zariski open substacks imposing ampleness of one fixed integral $h\in C\cap P$ [@BBV25, Lemma 2.10, Theorem 2.11 and Proposition 2.12]. Each such open contains at most one of the infinitely many pairs above the chosen arithmetic period (none if $h$ lies on a wall). No finite subcover exists, so this stack is not quasi-compact or of finite type, including on the fixed embedding-type locus. Its coarse algebraic space is likewise not quasi-compact, since the coarse morphism induces a homeomorphism on underlying spaces [@BBV25, §2.4]. The stack remains locally of finite type with finite inertia [@BBV25, Theorem 2.11]. The infinite-fiber phenomenon for the large-chamber predicate is described in [@AE25, Remark 4.24]; the example here computes the full wall arrangement for an explicit primitive rank-three Néron–Severi lattice.
:::
