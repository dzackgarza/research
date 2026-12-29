---
title: Orbits of isotropic vectors and the Tits building of a cusp configuration
unit: method
status: reusable
tags:
  - isotropic-orbits
  - cusps
  - baily-borel
  - tits-buildings
  - method
notes: |-
  Provenance: the Dawes-2022 orbit-algorithm research notes for the algorithms and examples of [@Daw22], and the Enriques-moduli computation notes for those of [@SH23].
---

# Orbits of isotropic vectors and the Tits building of a cusp configuration {#sec-isotropic-orbits-and-tits-buildings}

## The Tits building of a lattice of signature $(2,n)$

::: {.lemma #lem:signature-two-isotropic-dimension title="Totally isotropic subspaces in signature $(2,n)$"}

Let $T$ be a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$.
Every totally @{term:def:orthogonal-complement/isotropic} subspace of $T\tensor\RR$ has dimension at most $2$.
:::

::: {.proof}

Write $T\tensor\RR = P\perp N$ with $P$ @{term:def:definiteness/positive-definite} of dimension $2$ and $N$ @{term:def:definiteness/negative-definite} of dimension $n$.
A @{term:def:isotropic-subspace/totally-isotropic-subspace} $W$ meets $N$ only in $0$, because every nonzero vector of $N$ has negative square.
Hence $\dim W\leq\dim(T\tensor\RR)-\dim N = 2$.
:::

::: {.definition #def:signature-two-tits-building title="The Tits building of a lattice of signature $(2,n)$" defines="Tits building; edge; edges; initial-edge|Edge; Tits buildings"}

Let $T$ be a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$.
The @{term:def:signature-two-tits-building} of $T$ is the bipartite graph whose vertices are the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} planes of $T$, with an @{term:def:signature-two-tits-building/edge} from a line $I$ to a plane $J$ when $I\subset J$.
A subgroup $\Gamma\leq\Orth(T)$ acts on it by graph automorphisms.
By @lem:signature-two-isotropic-dimension these are all the nonzero @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} sublattices of $T$.
:::

## Deciding orbit equivalence of two vectors

::: {.proposition #prop:orbit-necessary-conditions title="Conditions necessary for equivalence"}

Let $L$ be a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}, $\Gamma\leq\Orth(L)$, and $v_1, v_2\in L$ @{term:def:primitive-embedding/primitive} with $\phi(v_1) = v_2$ for some $\phi\in\Gamma$.
Then

1. $v_1^2 = v_2^2$;

2. $\divisibility_L(v_1) = \divisibility_L(v_2)$, and the isometry induced by $\phi$ on $A_L$ carries $[v_1^*]$ to $[v_2^*]$;

3. $\phi$ restricts to an isometry $v_1^{\perp L}\to v_2^{\perp L}$, so the two complements are isometric and in particular have equal discriminants.
:::

::: {.proof}

(1) $\phi$ @{term:def:form-categories/preserves} the form, so $v_2^2=\phi(v_1)^2=v_1^2$.

(2) $\phi$ induces an @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:metric-dual/dual-lattices}, so $\beta_{L}(\phi v_1,\phi x)=\beta_L(v_1,x)$ shows that the @{term:def:lattice-divisibility/divisibility-ideals} of @def:lattice-divisibility agree, hence $\divisibility_L(v_1)=\divisibility_L(v_2)$ as positive generators of the same ideal.
For the classes: $\phi$ carries $v_1/\divisibility_L(v_1)$ to $v_2/\divisibility_L(v_2)$ because it is linear and [preserves]{.other-sense} the @{term:def:lattice-divisibility/divisibility}, and it passes to the quotient $A_L=L^\#/L$ because it maps $L$ to $L$; so the induced automorphism of $A_L$ sends $[v_1^*]$ to $[v_2^*]$ by @def:lattice-discriminant-class.

(3) $\phi(v_1)=v_2$ gives $\phi(v_1^{\perp L})=v_2^{\perp L}$: if $x\perp v_1$ then $\beta(\phi x,v_2)=\beta(x,v_1)=0$, and conversely by applying $\phi^{-1}$.
The restriction is an isometry onto, hence an isometry of @{term:def:lattice/lattices}, so the complements are isometric and by @def:discriminant they have the same discriminant form.
:::

::: {.lemma #lem:complement-determinant title="The determinant of a complement is fixed by the square and the divisibility"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} and $v\in L$ @{term:def:primitive-embedding/primitive} with $q(v)\neq0$.
Then
$$
\abs{\det\qty{v^{\perp L}}}
=
\abs{\det L}\cdot\frac{\abs{q(v)}}{\divisibility_L(v)^{2}}
.
$$
:::

::: {.proof}

The map $\varphi\colon L\to\ZZ$, $x\mapsto\beta(x,v)$, has @{term:def:codomain-of-a-map/image} $\divisibility_L(v)\ZZ$ and @{term:def:kernel-cokernel} $v^{\perp L}$, and it carries $\ZZ v$ onto $q(v)\ZZ$; so
$$
L/\qty{\ZZ v+v^{\perp L}} \;\iso\; \divisibility_L(v)\ZZ/ q(v)\ZZ
,\qquad
\bqty{L:\ZZ v+v^{\perp L}} = \frac{\abs{q(v)}}{\divisibility_L(v)}
,$$
the quotient on the right being finite of that order because $q(v)\in\divisibility_L(v)\ZZ$.
On the other hand $\det(\ZZ v\oplus v^{\perp L}) = q(v)\cdot\det(v^{\perp L})$ and $\det(\ZZ v\oplus v^{\perp L}) = [L:\ZZ v+v^{\perp L}]^{2}\cdot\det L$; substituting the @{term:def:index} gives the formula.
:::

::: {.proposition #prop:dawes-orbit-decision title="Deciding equivalence of non-isotropic vectors"}

Let $L$ be an @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}, let $\Gamma\leq\Orth(L)$, and let $v_1, v_2\in L\tensor\QQ$ with $v_1$ non-isotropic.
Whether $g(v_1) = v_2$ for some $g\in\Gamma$ is decidable in each of the following cases:

1. $v_1^{\perp}$ is @{term:def:definiteness/definite} and membership in $\Gamma$ is decidable [@Daw22, Alg. 2.1];

2. $v_1^{\perp}$ is @{term:def:definiteness/indefinite}, $\Gamma$ is the preimage in $\Orth(L)$ of a subgroup $\mathcal A\leq\Orth(q_L)$, and $\Orth(L)\too\Orth(q_L)$ is surjective [@Daw22, Alg. 2.2, Alg. 2.3].
:::

::: {.proof}
Clear the common denominator, compare @{term:not:lattice-basic-invariants/norms} and contents, and pass to @{term:def:saturation/primitive} generators with the signs determined by the given vectors.
An isometry taking the first vector to the second must identify their @{term:def:orthogonal-complement/orthogonal-complements}.
Conversely the isometry of the two rational lines together with such a complement isometry determines the only possible rational extension.
If the complements are @{term:def:definiteness/definite}, there are only finitely many integral isometries between them.
Enumerate them and test integrality of the extension and membership in $\Gamma$, as in [@Daw22, Algorithm 2.1].

In the second case $\Gamma$ is explicitly [arithmetic]{.other-sense} in the rational @{term:def:lattice-isometries}.
Indeed the Gram matrix gives the rational defining equations, the @{term:def:index} in the integral @{term:def:group/group} is bounded by $\abs{\Orth(q_L)}$, and integral membership is decided by the action on the finite @{term:def:group/group} $L^\sharp/L$.
Apply the Grunewald–Segal @{term:def:group-orbit/orbit} algorithm in the natural @{term:def:faithful-rational-representation/rational-representation} [Theorem 7.29](https://arxiv.org/pdf/1311.3937#page=70).
This proves decidability independently of the choice of complement lifts in the discriminant calculation of [@Daw22, Algorithms 2.2 and 2.3].
:::

::: {.corollary #cor:dawes-orbit-decision-two-elementary title="The surjectivity hypothesis for $2$-elementary lattices"}

Let $L$ be an @{term:def:even-bilinear-form/even} @{term:def:definiteness/indefinite} @{term:def:polarization/nondegenerate} $2$-elementary @{term:def:lattice/lattice}.
Then $\Orth(L)\too\Orth(q_L)$ is surjective, so case 2 of @prop:dawes-orbit-decision applies to every non-isotropic $v_1\in L\tensor\QQ$ with $v_1^\perp$ @{term:def:definiteness/indefinite}.
In particular it applies to $L = T_\Co$.
:::

::: {.proof}

The surjectivity is @thm:two-elementary-surjectivity.
:::

::: {.example #ex:dawes-u-a3 title="Two specimens in $U\oplus A_3$"}

Let $L = U\oplus A_3$ have Gram matrices
$$
G_U = \begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
G_{A_3} = \begin{pmatrix}-2&-1&0\\-1&-2&-1\\0&-1&-2\end{pmatrix},
$$
in the chosen @{term:def:based-module}.

For [@Daw22, Ex. 2.2], $v_1 = (4,4,1,2,-1)$ and $v_2 = (36,144,5,-30,83)$, and both have $v^2 = 20$: the $U$-part contributes $32$ and $10368$, the $A_3$-part $-12$ and $-10348$.
The paper's conclusion is $v_1\sim v_2$ under the @{term:def:group/group} it denotes $\wh{\Orth}^+(L)$.

For Example 2.6, $v_1 = (1,-1,0,0,0)$ and $v_2 = (1,0,1,0,0)$, and both have $v^2 = -2$.
The paper's conclusion is $v_1\sim v_2$ under the @{term:def:group/group} it denotes $\wh{S\Orth}^+(L)$.
:::

::: {.proposition #prop:dawes-example-22 title="The two vectors of Example 2.2 are equivalent"}

Let $L$, $v_1$ and $v_2$ be as in Example 2.2 of @ex:dawes-u-a3, and let $\wh{\Orth}^+(L)$ be the subgroup of $\Orth(L)$ of the isometries that act trivially on $A_L$ and preserve each component of $\set{x\in L\tensor\RR : x^2>0}$.
Then $g(v_1) = v_2$ for some $g\in\wh{\Orth}^+(L)$.
:::

::: {.proof}

*The complements.*
Both vectors are @{term:def:primitive-embedding/primitive}, with $v^2 = 20$ and $\divisibility_L(v) = 4$, so by @lem:complement-determinant both complements $N_i = v_i^{\perp L}$ have determinant $4\cdot 20/4^{2} = 5$.
In $\ZZ$-bases of $N_1$ and $N_2$ their Gram matrices are
$$
G_1 = \begin{pmatrix} -2&-1&1&-1\\ -1&-2&1&-1\\ 1&1&-2&1\\ -1&-1&1&-2\end{pmatrix},
\qquad
G_2 = \begin{pmatrix} -182&-192&-445&-590\\ -192&-206&-476&-631\\ -445&-476&-1102&-1459\\ -590&-631&-1459&-1934\end{pmatrix}.
$$
Each is @{term:def:definiteness/negative-definite} with $20$ roots of type $A_4$, and a rank-$4$ @{term:def:lattice/lattice} whose roots are of type $A_4$ and whose determinant equals $\det A_4 = 5$ is the root @{term:def:lattice/lattice} $A_4$; so $N_1\iso N_2\iso -A_4$.
The @{term:def:metric-dual/discriminant-group} (@def:discriminant) $A_{N_i}$ is $\ZZ/5$, and for a generator $m_i$ the form $q_{N_i}$ takes the value $6/5$ on $\pm m_i$ and $4/5$ on $\pm 2m_i$.

*An isometry of $L$ carrying $v_1$ to $v_2$.*
Since $|A_{\generators{v_i}}|\cdot|A_{N_i}| = 20\cdot 5 = 5^2\cdot|A_L|$, the @{term:def:lattice/lattice} $L$ is an @{term:def:overlattice} of @{term:def:index} $5$ of $\generators{v_i}\oplus N_i$, and it corresponds to an @{term:def:orthogonal-complement/isotropic} subgroup $\Lambda_i\leq A_{\generators{v_i}}\oplus A_{N_i}\iso\ZZ/20\oplus\ZZ/5$ of order $5$.
Since $\generators{v_i} = L\intersect\QQ v_i$ and $N_i = L\intersect(N_i\tensor\QQ)$, the subgroup $\Lambda_i$ meets neither summand, so it is the graph of an @{term:def:isomorphism-of-objects/isomorphism} from the subgroup generated by the class of $v_i/5$ onto $A_{N_i}$: $\Lambda_i = \set{(j\,v_i/5,\ j c_i m_i)}$ for some $c_i\in(\ZZ/5)^\times$.
Isotropy at $j = 1$ requires $q(v_i/5) + q_{N_i}(c_i m_i) = 4/5 + q_{N_i}(c_i m_i)\in 2\ZZ$, so $q_{N_i}(c_im_i) = 6/5$ and $c_i = \pm1$.
Choose an isometry $h\colon N_1\to N_2$; composing it with $-1$ if necessary, its action on @{term:def:metric-dual/discriminant-groups} carries $c_1m_1$ to $c_2m_2$.
Then $v_1\mapsto v_2$ together with $h$ is an isometry $\generators{v_1}\oplus N_1\to\generators{v_2}\oplus N_2$ carrying $\Lambda_1$ to $\Lambda_2$, so it extends to an isometry $g$ of the @{term:def:overlattice} $L$ with $g(v_1) = v_2$.

*The isometry lies in $\wh{\Orth}^+(L)$.*
The @{term:def:group/group} $A_L\iso A_{A_3}\iso\ZZ/4$ has $q$ equal to $5/4$ on its two generators and $1$ on its element of order $2$.
The class of $v_1/4$ has $q = 20/16 = 5/4$, so it generates $A_L$.
Since $v_2 - v_1 = 4\,(8,35,1,-8,21)\in 4L$, the classes of $v_1/4$ and $v_2/4$ in $A_L$ are equal, so $g$ fixes a generator of $A_L$ and acts trivially on $A_L$.
Since $(v_1, v_2) = 820 > 0$, the vectors $v_1$ and $v_2$ of positive square lie in the same component of $\set{x^2>0}$, and $g$ @{term:def:group-orbit/preserves} each component.
So $g\in\wh{\Orth}^+(L)$.
:::

::: {.proposition #prop:dawes-building-descent title="Computing quotients of the Tits building"}

Let $T$ be an @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$, and for a subgroup $G\leq\Orth^+(T\tensor\QQ)$ let $G\backslash\mathcal B(T)$ be the quotient by $G$ of the @{term:def:signature-two-tits-building} of @def:signature-two-tits-building.

1. If $G_1\leq G_2\leq\Orth^+(T\tensor\QQ)$ with $[G_2:G_1]<\infty$, then $G_1\backslash\mathcal B(T)$ is computable from $G_2\backslash\mathcal B(T)$ and a transversal of $G_2/G_1$, with representatives and effective @{term:def:group-orbit/stabilizer} actions on the cosets [@Daw22, Alg. 3.1].

2. If $T$ is @{term:def:maximal-lattice/maximal} and $T\iso U\oplus U\oplus T_0$ for a @{term:def:lattice/lattice} $T_0$, and $n\geq2$, then $\Orth^+(T)\backslash\mathcal B(T)$ is computable [@Daw22, Alg. 3.2].
:::

::: {.proof}
For a representative $x$ of a vertex or a flag, the $G_1$-orbits inside $G_2x$ are
$$
G_1\backslash G_2/\Stab_{G_2}(x).
$$
Indeed two translates agree up to $G_1$ exactly when their translating elements differ by left multiplication by $G_1$ and right multiplication by the @{term:def:group-orbit/stabilizer}.
Compute the @{term:def:group-orbit/stabilizer} @{term:def:group-orbit/orbits} on the finite coset set using the given action, inverting the transversal if needed.
Projecting each resulting flag representative to its two vertices computes the incidence maps.
For the graph of incident endpoint pairs take their @{term:def:codomain-of-a-map/image}, as in [@Daw22, Algorithm 3.1].

For a @{term:def:maximal-lattice} @{term:def:lattice-split/split-2} by two @{term:def:hyperbolic-plane/hyperbolic-planes}, [@Daw22, Algorithm 3.2] gives one line @{term:def:group-orbit/orbit} and enumerates the plane @{term:def:group-orbit/orbits} by the @{term:def:definiteness/definite} genus of the residual @{term:def:rank-of-free-module/rank} $n-2$ @{term:def:lattice/lattice}.
Each plane contains a @{term:def:saturation/primitive} line and is therefore incident to the unique line @{term:def:group-orbit/orbit}.
:::

## The polarized Enriques computation

::: {.theorem #thm:sh23-enriques-moduli-groups title="The arithmetic groups of polarized Enriques moduli"}

Let $\ten = U\oplus U(2)\oplus E_8(2)$, of @{term:def:signature} $(2,10)$.
For a @{term:def:numerical-polarization/polarization} $h$ of an @{term:def:enriques-surface}, let $\Gamma_h^+\leq\Orth^+(\ten)$ be the @{term:def:arithmetic-group} with $\mathcal M_{\En,h} = \Gamma_h^+\backslash\mathcal D_{\ten}$ [@SH23, §2, (5)].

1. The @{term:def:group/groups} $\Gamma_h^+$ fall into exactly $87$ conjugacy classes [@SH23, Thm. 3.5].

2. Every moduli space $\mathcal M_{\En,h}$ is dominated by a moduli space of polarized @{term:def:enriques-surface/enriques-surfaces} (@def:numerical-polarization) of @{term:def:numerical-polarization/degree} $1240$ [@SH23, §3.4].

3. The $0$- and $1$-dimensional cusps of $\mathcal M_{\En,h}$ are the $\Gamma_h^+$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes of $\ten$, and $\Gamma_h^+\backslash\mathcal B(\ten)$ is computed for every $h$ [@SH23, §3.6, Tables 1 and 2].
:::

::: {.proof}
Reduction on the @{term:def:metric-dual/discriminant-group} identifies the possible @{term:def:group/groups} with the @{term:def:codomain-of-a-map/inverse-images} of the finite @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} of @{term:def:numerical-polarization/polarizations} (see [@SH23, equation (5)]).
The @{term:def:group-orbit/orbit} and conjugacy calculation of [@SH23, Theorems 3.3 and 3.5] gives the $87$ classes.
By [@SH23, Theorem 3.1] a vector of square $1240$ realizes the @{term:conv:stable-subgroup/stable} @{term:def:group/group}.
This @{term:def:group/group} lies in every $\Gamma_h^+$, so the map on @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients gives the asserted domination.
Finally the @{term:def:hsd-boundary-component/rational-boundary-components} are indexed by @{term:def:isotropic-subspace/isotropic} lines and planes.
Intersecting with $\ten$ gives their @{term:def:saturation/primitive} representatives.
The resulting quotient calculations for the @{term:def:group/groups} just classified are [@SH23, §3.6, Tables 1 and 2].
:::

::: {.corollary #cor:sh23-full-preimage-positive-comparison title="Full discriminant preimages compute the polarized Enriques cusp orbits"}

For each @{term:def:numerical-polarization/polarization} $h$ in the families of @thm:sh23-enriques-moduli-groups, let $M_h\leq\Orth(A_{\ten},q_{\ten})$ denote the finite discriminant @{term:def:codomain-of-a-map/image} defining the associated full @{term:def:hsd-arithmetic-subgroup/arithmetic} preimage $\Gamma_h=\rho^{-1}(M_h)$, and put $\Gamma_h^+=\Gamma_h\intersect\Orth^+(\ten)$. Then the natural maps
$$
\Gamma_h^+\backslash\mathcal I_k(\ten)\longrightarrow\Gamma_h\backslash\mathcal I_k(\ten),\qquad k=1,2,
$$
and
$$
\Gamma_h^+\backslash\mathcal F_{1,2}(\ten)\longrightarrow\Gamma_h\backslash\mathcal F_{1,2}(\ten)
$$
are bijections, where $\mathcal I_k$ denotes @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} rank-$k$ sublattices and $\mathcal F_{1,2}$ their incident flags. Moreover $\rho(\Gamma_h^+)=\rho(\Gamma_h)=M_h$. The cusp tables of [@SH23, §3.6] therefore also give the $\Gamma_h$-orbits for this polarization-family @{term:def:codomain-of-a-map/image} $M_h$.

:::

::: {.proof}

Apply @cor:enriques-preimage-vs-positive with $N=\ten$ and $M=M_h$. Its first item gives the equality of finite @{term:def:codomain-of-a-map/images}; its second gives the two @{term:def:group-orbit/orbit} bijections for lines and planes and, by @thm:enriques-flag-witnesses, for flags. The argument uses the spinor-negative elements of $\ker\rho$ in every object @{term:def:group-orbit/stabilizer}. An arbitrary proper subgroup of $\rho^{-1}(M_h)$ with the same finite @{term:def:codomain-of-a-map/image} need not contain these elements. The finite @{term:def:codomain-of-a-map/image} $M_h$ is determined by the @{term:def:numerical-polarization/polarization} family in [@SH23, §2, (5)].

:::
