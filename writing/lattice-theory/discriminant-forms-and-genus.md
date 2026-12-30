# Discriminant forms and the genus {#sec-discriminant-genus}

::: {.convention #conv:discriminant-lattice-notation title="Discriminant-form notation" defines="$A_L$; a-l-q|$A_{L,q}$"}

Throughout, $L\in\mathbf{Lat}_{\bZ}^{\mathrm{nd}}$.
Write @{term:conv:discriminant-lattice-notation} and $A_{L,q}$ for the bilinear and quadratic discriminant objects of @def:discriminant.
:::

::: {.definition #def:coble-discriminant-forms title="Discriminant generator length" defines="generator length; minimal number of generators of a finite abelian group; ell-a|$\ell(A)$; discriminant generator length; ell-l|$\ell(L)$; generator-lengths|generator lengths; length"}

For a finite $\bZ$-module $A$, its @{term:def:coble-discriminant-forms} $\ell(A)$ is the [minimal]{.other-sense} cardinality of a set of module generators of $A$ [@Nik80, §1.9].
The @{term:def:coble-discriminant-forms/discriminant-generator-length} of a @{term:def:lattice/lattice} $L$ is $\ell(L)\definedas\ell(A_L)$. It is not the composition @{term:def:module-of-finite-length/length} of $A_L$ (@def:module-of-finite-length): for example, $\bZ/4\bZ$ has @{term:def:coble-discriminant-forms} $1$ and composition @{term:def:module-of-finite-length/length} $2$.
:::

::: {.proposition #prop:discriminant-nondegenerate title="Nondegeneracy and polarization of discriminant forms"}

For a @{term:def:form-axioms/symmetric} @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} $L$, the @{term:def:discriminant/bilinear-discriminant-form} $A_L$ is @{term:def:polarization/nondegenerate}, by @prop:metric-mixed-biduality and @thm:metric-discriminant-perfect-linking.
For @{term:def:even-lattice/even} $L$, the quadratic refinement $A_{L,q}$ has bilinearization given by postcomposition of $\bar{\beta}_L$ with
$$
d_L\colon
\tfrac1{N_b(L)}\bZ/\bZ
\too
\tfrac2{N_q(L)}\bZ/2\bZ,
\qquad
a+\bZ\longmapsto2a+2\bZ.
$$
Thus $b_{q_L}=d_L\circ\bar{\beta}_L$.
:::

::: {.proof}
Nondegeneracy is discriminant-pairing duality for the @{term:def:polarization/nondegenerate} form on $L_\QQ$ [@Nik80, §1.1].
For $x,y\in L^\#$,
$$
q_L\qty{\pi_L(x+y)}
-q_L\qty{\pi_L(x)}
-q_L\qty{\pi_L(y)}
=
2\beta_{L_\QQ}(x,y)+2\bZ
=
d_L\qty{\bar{\beta}_L\qty{\pi_L(x),\pi_L(y)}}.
$$
:::

## Metric-dual identities

::: {.proposition #prop:dual-properties title="Orthogonal sums and twists of metric duals"}

Let $L,M\in\mathbf{Lat}_{\bZ}^{\mathrm{nd}}$ and let $m\in\bZ\setminus\theset{0}$.
Then
$$
\begin{aligned}
(L\perp M)^\#&\isoto L^\#\perp M^\#,\\
(L(m))^\#&\isoto L^\#(1/m),\\
\disc{L(m)}&=m^{\rank L}\disc{L}.
\end{aligned}
$$
:::

::: {.proof}
The first two @{term:def:isomorphism-of-objects/isomorphisms} follow by applying the metric-dual @{term:def:pullback-square} of @def:metric-dual to the orthogonal-sum and @{term:def:form-twist} functors of @def:form-twist.
The determinant of the twisted [adjoint]{.other-sense} (@def:polarization) is $m^{\rank L}$ times the determinant of the original @{term:def:pairing-adjoints/adjoint}, which gives the discriminant identity.
:::

## The genus, class set, and spinor genera

::: {.definition #def:spinor-genus-partition title="Spinor genera" defines="$V$; a-k-f|$\mathbb A_{K,f}$; widehat-r|$\widehat R$; widehat-l|$\widehat L$; v-a-f|$V_{\mathbb A_f}$; spinornorm-a-f|$\spinornorm_{\mathbb A_f}$; adelic spinor kernel; theta-a-f-v|$\Theta_{\mathbb A_f}(V)$; spinor genus; spin-gen-l|$\operatorname{SpinGen}(L)$"}

Let $R$ be the ring of integers of a global field $K$ of @{term:def:characteristic-of-field/characteristic} different from $2$, let
$L\in\mathbf{Lat}_R^{\mathrm{nd}}$ have @{term:def:form-axioms/symmetric} pairing, and put $V\definedas L\tensor_RK$.
Write $v\nmid\infty$ for places corresponding to primes of $R$ and $\mathbb A_{K,f}$ for the restricted product at these places.
Write
$$
\widehat R\definedas\prod_{v\nmid\infty}R_v,
\qquad
\widehat L\definedas L\tensor_R\widehat R,
\qquad
V_{\mathbb A_f}\definedas V\tensor_K\mathbb A_{K,f}.
$$
The local @{term:def:spinor-norm/normalized-spinor-norms} of @def:spinor-norm assemble to
$$
\spinornorm_{\mathbb A_f}\colon
\Orth(V_{\mathbb A_f})
\too
\mathbb A_{K,f}^{\times}/(\mathbb A_{K,f}^{\times})^2.
$$
For spinor genera the @{term:def:spinor-genus-partition/adelic-spinor-kernel} is the @{term:def:kernel-cokernel} on the special @{term:def:lattice-isometries}, i.e. the intersection of the determinant-one subgroup with the full normalized spinor @{term:def:kernel-cokernel}:
$$
\Theta_{\mathbb A_f}(V)
\definedas
\ker\qty{\spinornorm_{\mathbb A_f}\vert_{\SO(V_{\mathbb A_f})}}.
$$
Equivalently this is the @{term:def:kernel-cokernel} of the [ordinary]{.other-sense} spinor @{term:def:spinor-norm/norm} on the special @{term:def:lattice-isometries}: a determinant-one local isometry is a product of an [even]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections} by Cartan--Dieudonné, so the factors $-1/2$ in the normalized @{term:def:reflection-in-a-vector/reflection} @{term:not:lattice-basic-invariants/norms} multiply to a square. In particular, $\Theta_{\mathbb A_f}(V)$ is normal in $\Orth(V_{\mathbb A_f})$, being the intersection of the @{term:def:kernel-cokernel/kernels} of two homomorphisms. The full normalized @{term:def:kernel-cokernel} of @def:spinor-norm need not lie in the special @{term:def:lattice-isometries}. For the classical rational case see [@Man15, Definition 1.1(3), p. 3].
For $M\in\operatorname{Gen}(L)$, the integral local isometries of @def:genus give isometries of the rational spaces at all places. By Hasse--Minkowski ([Yihang Zhu, Algebraic Number Theory (II), Theorem 3.3.1, p. 75](https://yhzhumath.github.io/ANT2.pdf)), identify $M\tensor_R K$ isometrically with $V$.
Under this identification regard $M$ and $L$ as full @{term:def:lattice/lattices} in $V$. Clearing denominators in both inclusions gives $0\ne a\in R$ with $aL\subset M\subset a^{-1}L$. At primes not dividing $a$ their completions agree. At every remaining prime use the $R_v$-linear isometry of @def:genus and extend scalars to $K_v$; at other primes use the identity. These maps form a finite adelic isometry $\alpha\in\Orth(V_{\mathbb A_f})$ satisfying
$\alpha(\widehat L)=\widehat M$.
Changing the rational identification of $M\tensor_RK$ with $V$ changes $\alpha$ on the left by an element of $\Orth(V)$.
The @{term:def:lattice/lattices} $L$ and $M$ lie in the same @{term:def:spinor-genus-partition/spinor-genus} exactly when
$$
\alpha
\in
\Orth(V)\,
\Theta_{\mathbb A_f}(V)\,
\Orth(\widehat L).
$$
Since $\Theta_{\mathbb A_f}(V)$ is normal, $\Orth(V)\Theta_{\mathbb A_f}(V)$ is a subgroup of $\Orth(V_{\mathbb A_f})$. Its @{term:def:group-orbit/orbits} on @{term:def:lattice/lattices} in the genus give an @{term:def:equivalence-relation} containing integral isometry. Thus the [ordinary]{.other-sense} spinor genera partition $\Cl(L)$; their set is denoted $\operatorname{SpinGen}(L)$. In the [ordinary]{.other-sense} (rather than proper) class problem the two outer factors remain full @{term:def:lattice-isometries/orthogonal-groups}, [even]{.other-sense} though the middle factor consists of determinant-one isometries at every finite place.
:::

::: {.proposition #prop:spinor-genus-representative-independent title="The spinor genus does not depend on the adelic representative"}
In @def:spinor-genus-partition, let $\alpha,\alpha'\in\Orth(V_{\mathbb A_f})$ both satisfy $\alpha(\widehat L)=\widehat M=\alpha'(\widehat L)$.
Then $\alpha\in\Orth(V)\,\Theta_{\mathbb A_f}(V)\,\Orth(\widehat L)$ if and only if $\alpha'\in\Orth(V)\,\Theta_{\mathbb A_f}(V)\,\Orth(\widehat L)$.
:::

::: {.proof}
Put $u\definedas\alpha^{-1}\alpha'$.
Then $u(\widehat L)=\alpha^{-1}(\widehat M)=\widehat L$, so $u\in\Orth(\widehat L)$, and $\alpha'=\alpha u$.
Since $\Orth(\widehat L)$ is a @{term:def:group/group}, $\Orth(V)\,\Theta_{\mathbb A_f}(V)\,\Orth(\widehat L)\,u=\Orth(V)\,\Theta_{\mathbb A_f}(V)\,\Orth(\widehat L)$.
So $\alpha$ lies in this set if and only if $\alpha u=\alpha'$ does.
:::

::: {.example #ex:binary-same-genus-not-isometric title="Two binary lattices of one genus but distinct isometry classes"}

Let $L$ and $M$ have Gram matrices $\operatorname{diag}(1,55)$ and $\operatorname{diag}(5,11)$, respectively. They belong to the same genus but are not integrally isometric. This is the specimen attributed to Milnor--Husemoller, §II, Example 3, p. 44 in the [original lattice-research assertion](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/tests/test_lattices.py#L280-L292).

:::

::: {.proof}

For every [odd]{.other-sense} prime $p$, the matrix
$$
P=\frac14\begin{pmatrix}1&-11\\1&5\end{pmatrix}
$$
belongs to $\operatorname{SL}_2(\ZZ_p)$ and satisfies $P^{\mathsf T}\operatorname{diag}(5,11)P=\operatorname{diag}(1,55)$. For $p=2$, the unit $-43/5$ is congruent to $1$ modulo $8$ and hence is a square in $\ZZ_2$: starting with an [odd]{.other-sense} square root modulo $8$, a root modulo $2^n$ for $n\ge3$ can be adjusted by $2^{n-1}$ to obtain a root modulo $2^{n+1}$, since the change in its square is $2^n$ modulo $2^{n+1}$. The resulting sequence converges in $\ZZ_2$. Choose $a\in\ZZ_2$ with $a^2=-43/5$. Then
$$
Q=\begin{pmatrix}a&-22\\2&5a\end{pmatrix}
$$
has determinant $5a^2+44=1$ and satisfies $Q^{\mathsf T}\operatorname{diag}(5,11)Q=\operatorname{diag}(1,55)$. Both real forms are @{term:def:definiteness/positive-definite}. Thus $L$ and $M$ are locally isometric at all places. But $L$ represents $1$ and every nonzero integral vector of $M$ has @{term:not:lattice-basic-invariants} at least $5$, so no integral isometry exists.

:::

::: {.example #ex:rank16-genus-spinor-partition title="A rank-16 genus and its spinor partition"}

Let $L_{16}\definedas E_8^{\perp2}$.
Under @conv:root-sign, $L_{16}$ and $D_{16}^+$ are the two negative-definite @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattices} of @{term:def:rank-of-free-module/rank} $16$ up to isometry: this is the $(-1)$-twist of the classical rank-$16$ classification [@CS10, Table 2.2], with $D_{16}^+$ as in @def:plus-construction.
Hence
$$
\Cl(L_{16})
=
\theset{[E_8^{\perp2}],[D_{16}^+]}.
$$
The genus of an @{term:def:even-lattice/even} unimodular $\bZ$-lattice is a single @{term:def:spinor-genus-partition/spinor-genus} (see [@CS10, Ch. 15]), so
$$
\operatorname{SpinGen}(L_{16})
=
\theset{\Cl(L_{16})}.
$$
:::

::: {.proposition #prop:eichler-spinor-class title="Eichler's theorem on indefinite spinor genera"}

For $R=\bZ$, every @{term:def:spinor-genus-partition/spinor-genus} of an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} at least $3$ contains one integral isometry class [@CS10, Ch. 15, Thm. 14].
:::

::: {.proof}

Apply Eichler's theorem for @{term:def:polarization/nondegenerate} [indefinite]{.other-sense} integral quadratic forms in at least three variables [@CS10, Ch. 15, Thm. 14]; see also [@Man15, §1.2, p. 4]. Its [ordinary]{.other-sense} @{term:def:spinor-genus-partition/spinor-genus} is defined using the special-orthogonal spinor @{term:def:kernel-cokernel}, as in @def:spinor-genus-partition, and the conclusion concerns [ordinary]{.other-sense} integral isometry classes. The normalization of the @{term:def:reflection-in-a-vector/reflection} @{term:not:lattice-basic-invariants/norms} does not change their restriction to determinant-one isometries, as proved in that definition.
:::

## Mass

::: {.definition #def:mass title="Mass of a lattice genus" defines="mass of a lattice genus; m-l|$m(L)$; mass|mass"}

When the @{term:def:genus} $\operatorname{Gen}(L)$ is @{term:def:groupoid-cardinality} in the sense of @def:groupoid-cardinality, its @{term:def:mass/mass} is the @{term:def:groupoid-cardinality/groupoid-cardinality}
$m(L)\definedas\cardinality{\operatorname{Gen}(L)}$.
:::

## Brown invariant and Milgram's formula

::: {.definition #def:brown-invariant title="Brown invariant" defines="normalized Gauss sum; gamma-a-q|$\gamma(A,q)$; Brown invariant; br-a-q|$\operatorname{Br}(A,q)$; normalized-gauss-sums|normalized Gauss sums; brown-invariants|Brown invariants"}

Let $(A,q)$ be a @{term:def:polarization/nondegenerate} finite quadratic module with $q\colon A\too\bQ/2\bZ$.
Its @{term:def:brown-invariant} is
$$
\gamma(A,q)
\definedas
\frac{1}{\sqrt{\cardinality{A}}}
\sum_{x\in A}
\exp\qty{\pi i\,q(x)}
\in\mu_8.
$$
The @{term:def:brown-invariant/brown-invariant} $\operatorname{Br}(A,q)\in\bZ/8\bZ$ is defined by
$$
\gamma(A,q)
=
\exp\qty{2\pi i\,\operatorname{Br}(A,q)/8}.
$$
:::

::: {.theorem #thm:milgram title="Milgram's formula"}

Let $L$ be a @{term:def:polarization/nondegenerate} @{term:def:even-lattice} of @{term:def:signature} $(n_+,n_-)$.
Then
$$
\operatorname{Br}(A_{L,q})
\equiv
n_+-n_-
\pmod 8
$$
[@MH73, Ch. II §5, Rem. 2].
:::

::: {.proof}

This is Milgram's theorem [@MH73, Ch. II §5, Rem. 2], proved in Appendix 4 of the same book.
:::

::: {.corollary #cor:primitive-complement-signature title="Signature congruence for primitive complements"}

Let $\iota\colon S\injects\Lambda$ be a @{term:def:primitive-embedding} into an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice}, and let $\kappa\colon T\injects\Lambda$ represent its @{term:def:orthogonal-complement/orthogonal-complement}.
The gluing construction of @cons:embedding-gluing-data gives an isometry $A_{S,q}\isoto A_{T,q}(-1)$.
Hence
$$
\operatorname{Br}(A_{S,q})
=
-\operatorname{Br}(A_{T,q})
\quad\text{in }\bZ/8\bZ,
$$
and @thm:milgram gives $\signature{S}+\signature{T}\equiv0\pmod8$.
:::

::: {.proof}

The restricted form on $S_{\bR}$ is @{term:def:polarization/nondegenerate}, hence @{term:def:polarization/perfect}. Applying @thm:orthogonal-decomposition after @{term:def:extension-of-scalars} gives $\Lambda_{\bR}\cong S_{\bR}\perp T_{\bR}$, so @{term:def:signature/signatures} add by @def:signature. The discriminant-form anti-isometry from @cons:embedding-gluing-data and @thm:milgram give the stated congruence.
:::
