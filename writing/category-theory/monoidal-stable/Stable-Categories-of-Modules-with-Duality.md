# Stable categories of modules with duality {#sec-stable-duality}

## Rings with involution and duality {#sec-ring-with-involution}

::: {.definition #def:ring-with-involution title="Involutions and the duality functor" defines="ring with involution; bar-a|$\bar a$; duality functor; star|$(-)^{*}$; f-star|$f^{*}$; can-m|$\operatorname{can}_M$; involution; Hermitian; hermitian-2|hermitian"}

An @{term:def:ring-with-involution/involution} on a ring $A$ is a ring @{term:def:isomorphism-of-objects/isomorphism} $A\to A^{\opop}$, written $a\mapsto\bar a$, with $\overline{\bar a}=a$ for every $a\in A$.
It defines the @{term:def:ring-with-involution/duality-functor}
$$
(-)^{*}\colon A\text{-}\mathbf{Mod}\too A\text{-}\mathbf{Mod},
\qquad
M^{*}=\Hom_A(M,A),
$$
where $M^{*}$ is an $A$-module by $(a\cdot f)(x)=f(x)\,\bar a$, and where the @{term:def:dualizable-object/dual} of $f\colon M\to N$ is $f^{*}\colon N^{*}\to M^{*}$, $g\mapsto g\circ f$.
For a @{term:def:finitely-generated-projective-module} $A$-module $M$ the map
$$
\operatorname{can}_M\colon M\too M^{**},
\qquad
\operatorname{can}_M(x)(f)=\overline{f(x)},
$$
is an @{term:def:isomorphism-of-objects/isomorphism} (see [@Ran98, §20A, paragraph before Def. 20.1]).

A pairing $h$ on a left $A$-module is @{term:def:ring-with-involution/hermitian} if it is additive in each variable and satisfies
$$
h(ax,by)=a\,h(x,y)\,\bar b,\qquad h(y,x)=\overline{h(x,y)}.
$$
For @{term:def:right-module/right-modules} the scalar rule reads $h(xa,yb)=\bar a\,h(x,y)\,b$. Over $\mathbb C$ we use complex conjugation. The symmetry condition alone imposes no positivity requirement.
:::

::: {.definition #def:epsilon-symmetric-form title="$\epsilon$-symmetric and $\epsilon$-quadratic forms" defines="$\epsilon$-symmetric form; nonsingular-epsilon-symmetric-form|nonsingular $\epsilon$-symmetric form; epsilon-symmetrization|$\epsilon$-symmetrization; epsilon--quadratic-form|$\epsilon$-quadratic form; nonsingular"}

Let $\epsilon\in A$ be a central unit with $\bar\epsilon=\epsilon^{-1}$.
An @{term:def:epsilon-symmetric-form} $(M,\phi)$ is a @{term:def:finitely-generated-projective-module} $A$-module $M$ together with an $A$-module @{term:def:cells/morphism} $\phi\colon M\to M^{*}$ making the triangle

\begin{tikzcd}
M
  \arrow[r,"\operatorname{can}_M"]
  \arrow[dr,"\phi"']
&
M^{**} \arrow[d,"\epsilon\,\phi^{*}"]
\\
& M^{*}
\end{tikzcd}

commute.
The form is @{term:def:epsilon-symmetric-form/nonsingular} if $\phi$ is an @{term:def:isomorphism-of-objects/isomorphism}.
An @{term:def:epsilon-symmetric-form/epsilon--quadratic-form} $(M,\psi)$ is a @{term:def:finitely-generated-projective-module} $A$-module $M$ together with a class of @{term:def:cells/morphisms} $\psi\colon M\to M^{*}$ modulo the relation $\psi\sim\psi+\chi-\epsilon\chi^{*}$ for $\chi\in\Hom_A(M,M^{*})$; its @{term:def:epsilon-symmetric-form/epsilon-symmetrization} is $(M,\psi+\epsilon\psi^{*})$ [@Ran98, Def. 20.1].
In both formulas the @{term:def:dualizable-object/dual} $\chi^{*}\colon M^{**}\to M^{*}$ of a @{term:def:cells/morphism} $M\to M^{*}$ is precomposed with $\operatorname{can}_M$, as in the triangle above.
:::

Take $A=R$ @{term:def:operation-axioms/commutative} with the identity @{term:def:ring-with-involution/involution} and $\epsilon=1$.
Then a $1$-symmetric form on $M$ is the @{term:def:pairing-adjoints/adjoint} map $b^{\sharp}$ of a @{term:def:form-axioms/symmetric} $R$-bilinear form $b\colon M\times M\to R$ (@def:form-axioms, @def:polarization), and nonsingularity is the perfectness of @def:polarization.
For $M$ @{term:def:finitely-generated-projective-module}, the @{term:def:hyperbolic-form/hyperbolic-form} of @def:hyperbolic-form is a @{term:def:epsilon-symmetric-form/nonsingular} $1$-symmetric form by @prop:hyperbolic-adjoint, and $0\oplus M^{*}$ is a @{term:def:lagrangian/lagrangian} in the sense of @def:lagrangian by @prop:hyperbolic-metabolic.

## Complexes, duality, and $L$-groups {#sec-poincare-complexes}

::: {.theorem #thm:dold-kan title="The Dold–Kan correspondence"}

Let $\mca$ be an @{term:def:abelian-category} and let $X$ be a simplicial object of $\mca$, with face maps $d_i$.
The normalized @{term:def:chain-complexes} has
$$
N(X)_n=\bigcap_{i=1}^{n}\ker\qty{d_i\colon X_n\to X_{n-1}}
$$
and differential induced by $d_0$.
Then $N$ is an @{term:def:equivalence-of-objects} between the category of simplicial objects of $\mca$ and $\mathbf{Ch}_{\geq0}(\mca)$ [@Wei94, Thm. 8.4.1].
:::

::: {.proof proves="thm:dold-kan"}

This is [@Wei94, Thm. 8.4.1].
Normalization throws away the [degenerate]{.other-sense} simplices: the quotient of $X_n$ by the subspace spanned by the @{term:def:codomain-of-a-map/images} of the degeneracy maps is canonically $N(X)_n$, so $N$ keeps exactly the information $d_0$ needs and no more [@Wei94, §8.3].
Enough @{term:def:projective-module/projectives} (@def:module-subcategories) is not used; the statement is for any abelian $\mca$.
:::

::: {.definition #def:comonad-resolution title="Comonad resolutions and the bar construction" defines="comonad resolution; bot|$\bot$; bar resolution; relative bar resolution"}

Let $F\colon\mcc\to\mca$ be @{term:def:adjunction/left-adjoint} to $U\colon\mca\to\mcc$.
The composite $\bot=FU$, with counit $\eps\colon\bot\Rightarrow\id_{\mca}$ and comultiplication built from the unit, is a comonad on $\mca$ [@Wei94, Def. 8.6.1, Main Application 8.6.2].
For an object $X$ of $\mca$, the associated augmented simplicial object has $\bot^{\,n+1}X$ in @{term:def:graded-object/degree} $n$, with faces and degeneracies induced by $\eps$ and the unit [@Wei94, 8.6.4].
If $\mca$ is abelian, its alternating-face @{term:def:chain-complexes} is defined, but need not be an @{term:def:exact-complex/exact} resolution of $X$.
The general result is that the augmented simplicial object becomes left @{term:def:initial-terminal/contractible} after applying $U$ [@Wei94, Prop. 8.6.10]; exactness of the augmented @{term:def:chain-complexes} in $\mca$ follows, for example, when $X$ is $\bot$-projective [@Wei94, Prop. 8.6.8].
For a counterexample to unconditional exactness, take $\mcc=\mca=\mathbf{Ab}$, $F(V)=(\bZ/2)\tensor_{\bZ}V$, $U(M)=\Hom_{\bZ}(\bZ/2,M)$, and $X=\bZ$. The tensor–Hom @{term:def:adjunction} gives $\bot X=0$, so the augmented complex $0\to X\to0$ is not @{term:def:exact-complex/exact}.

For a ring homomorphism $k\to R$, the forgetful functor $U:R\text{-}\mathbf{Mod}\to k\text{-}\mathbf{Mod}$ with @{term:def:adjunction/left-adjoint} $F(V)=R\tensor_kV$ yields the @{term:def:comonad-resolution/relative-bar-resolution}: its degree-$n$ term is $R^{\tensor_k(n+1)}\tensor_kM$, and the augmented complex is @{term:def:exact-complex/exact} over $R$ and @{term:def:split-short-exact-sequence/split} @{term:def:exact-complex/exact} over $k$; its terms need not be @{term:def:projective-module/projective} $R$-modules [@Wei94, 8.6.12].
In contrast, for $U:R\text{-}\mathbf{Mod}\to\mathbf{Sets}$ and its free-module @{term:def:adjunction/left-adjoint} $F(S)=R^{(S)}$, the cotriple yields an [ordinary]{.other-sense} @{term:def:resolution/free-resolution} of every $R$-module, suitable for computing [ordinary]{.other-sense} left-derived functors of additive functors [@Wei94, 8.6.14].
:::

::: {.definition #def:n-dual-complex title="The $n$-dual of a complex" defines="$C^{r}$; n--dual|$n$-dual; dual"}

Let $A$ be a @{term:def:ring-with-involution} and $C$ an $A$-module @{term:def:chain-complexes}, and write $C^{r}=(C_r)^{*}$.
The @{term:def:n-dual-complex/n--dual} $C^{n-*}$ is the $A$-module @{term:def:chain-complexes} with
$$
(C^{n-*})_r=C^{\,n-r},
\qquad
d_{C^{n-*}}=(-1)^{r}(d_C)^{*},
$$
[@Ran98, §20A, paragraph after Def. 20.1].
:::

::: {.definition #def:poincare-complex title="Algebraic Poincaré complexes and decorated $L$-groups" defines="$n$-dimensional $\epsilon$-symmetric Poincaré complex; epsilon-transposition-involution|$\epsilon$-transposition involution; t-epsilon|$T_{\epsilon}$; l-n-u-a-epsilon|$L^n_U(A,\epsilon)$; l-u-n-a-epsilon|$L^U_n(A,\epsilon)$; poincare|Poincaré"}

Let $C$ be a bounded complex of @{term:def:finitely-generated-projective-module} $A$-modules. The @{term:def:ring-with-involution/involution} on $A$ makes the first factor of $C\tensor_A C$ a @{term:def:right-module}; its $\epsilon$-transposition is
$$T_\epsilon(x\tensor y)=(-1)^{pq}\epsilon\,y\tensor x
\quad(x\in C_p,\ y\in C_q).$$
For a @{term:def:resolution/free-resolution} $W\to\ZZ$ over $\ZZ[\ZZ/2]$, an $n$-dimensional @{term:def:form-axioms/symmetric} structure is a degree-$n$ cycle in $\Hom_{\ZZ[\ZZ/2]}(W,C\tensor_A C)$; a quadratic structure is a degree-$n$ cycle in $W\tensor_{\ZZ[\ZZ/2]}(C\tensor_A C)$, with the total-complex conventions of [@Ran98, Def. 20.2, pp. 209–210]. Thus the structure includes its higher components.

The @{term:def:form-axioms/symmetric} complex $(C,\phi)$ is @{term:def:poincare-complex/poincare} when $\phi_0:C^{n-*}\to C$ is a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}; the quadratic condition uses $(1+T_\epsilon)\psi_0$. For a duality-invariant subgroup $U\subseteq\widetilde K_0(A)$, the @{term:def:group/groups} $L^n_U(A,\epsilon)$ and $L^U_n(A,\epsilon)$ use these @{term:def:poincare-complex/poincare} complexes with Euler class $[C]\in U$, and the correspondingly decorated cobordisms [@Ran98, Def. 20.10, pp. 213–214]. The choice $U=\widetilde K_0(A)$ is the unrestricted @{term:def:projective-module/projective} decoration. Decorations imposing freeness or a Whitehead-torsion condition are different data and are not dropped on passing to dimension zero.
:::

::: {.theorem #thm:l-zero-is-witt title="The zero-dimensional projective $L$-group"}
For $U=\widetilde K_0(A)$, the [symmetric]{.other-sense} @{term:def:group/group} $L^0_U(A,\epsilon)$ is the Witt @{term:def:group/group} of @{term:def:epsilon-symmetric-form/nonsingular} $\epsilon$-symmetric forms on @{term:def:finitely-generated-projective-module} $A$-modules. The quadratic @{term:def:group/group} $L^U_0(A,\epsilon)$ uses @{term:def:epsilon-symmetric-form/nonsingular} $\epsilon$-quadratic forms and their quadratic @{term:def:lagrangian/lagrangians}. A form with a @{term:def:lagrangian/lagrangian} in the corresponding theory is zero. For a proper subgroup $U$, both the allowed Euler classes and the decorated cobordism relation of @def:poincare-complex must be retained.
:::

::: {.proof proves="thm:l-zero-is-witt"}
In @{term:def:graded-object/degree} zero, a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence} is an @{term:def:isomorphism-of-objects/isomorphism} of the single module. The @{term:def:form-axioms/symmetric} and quadratic structures therefore give the respective @{term:def:epsilon-symmetric-form/nonsingular} forms. The identification of their @{term:def:projective-module/projective} @{term:def:poincare-complex/poincare} cobordisms with the corresponding Witt relations is [@Ran98, Ex. 20.11, p. 214]. The restriction on $U$ records exactly the data in Definition 20.10.
:::

## Forms on a chain complex {#sec-complex-forms}

Work in $\mathbf{Ch}(R\text{-}\mathbf{Mod})$ and fix an $R$-module $W$.
A $W$-valued bilinear form on an $R$-module $M$ is an element of $\Hom_R(M\tensor_RM,W)$ (@def:module-bilinear-form), and the form categories $\mathcal B_{R,W}$ of @def:form-categories are the categories of elements of the presheaves so obtained.

::: {.definition #def:complex-tensor-product title="The tensor product of complexes" defines="tensor product complex; c-tensor-rd|$C\tensor_RD$"}

For $C,D\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ the @{term:def:complex-tensor-product} $C\tensor_RD$ has
$$
(C\tensor_RD)_n=\bigoplus_{p+q=n}C_p\tensor_RD_q,
\qquad
d(x\tensor_R y)=d^Cx\tensor_R y+(-1)^p\,x\tensor_R d^Dy
$$
for $x\in C_p$ and $y\in D_q$ [@Wei94, 2.7.1, Thm. 3.6.3].

The transposition
$$
\tau\colon C\tensor_RD\too D\tensor_RC,
\qquad
\tau(x\tensor_R y)=(-1)^{pq}\,y\tensor_R x,
$$
@{term:def:commutative-diagram/commutes} with the two differentials and is an @{term:def:isomorphism-of-objects/isomorphism} of complexes; it is the symmetry of @def:braided-symmetric for this tensor product.
:::

::: {.definition #def:value-complex title="Value complexes" defines="value complex; w-langle-n-rangle|$W\langle n\rangle$"}

Regard $W$ as the complex concentrated in @{term:def:graded-object/degree} zero. For $n\in\bZ$ define $W\langle n\rangle:=W[-n]$, using @def:translation; thus @{term:def:value-complex/w-langle-n-rangle} has $W$ in @{term:def:graded-object/degree} $n$, zero modules elsewhere, and zero differentials. This placement notation is distinct from the translate $W[n]$, which is concentrated in @{term:def:graded-object/degree} $-n$.
:::

::: {.definition #def:complex-form title="Bilinear forms on a complex" defines="$W$-valued bilinear form of degree $n$ on $C$; symmetric"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$.
A @{term:def:complex-form} (@def:graded-object) is a @{term:def:chain-complexes/chain-map}
$$
\beta\colon C\tensor_RC\too W\langle n\rangle.
$$

Since $W\langle n\rangle$ vanishes outside @{term:def:graded-object/degree} $n$, such a @{term:def:chain-complexes/chain-map} is one $R$-linear map
$$
\beta_n\colon\bigoplus_{p+q=n}C_p\tensor_RC_q\too W,
$$
equivalently a family of $R$-bilinear maps $\beta_{p,q}\colon C_p\times C_q\to W$ indexed by the pairs with $p+q=n$.
The differentials of $W\langle n\rangle$ are zero, so the condition that $\beta$ be a @{term:def:chain-complexes/chain-map} is $\beta_n\circ d_{n+1}=0$, which reads
$$
\beta_{p-1,q}(d^Cx,y)+(-1)^p\beta_{p,q-1}(x,d^Cy)=0
\qquad(x\in C_p,\ y\in C_q,\ p+q=n+1).
$$
This is the compatibility of the form with the differential.

The form is @{term:def:complex-form/symmetric} if $\beta\circ\tau=\beta$, that is if
$$
\beta_{q,p}(y,x)=(-1)^{pq}\beta_{p,q}(x,y)
\qquad(x\in C_p,\ y\in C_q,\ p+q=n).
$$
:::

::: {.proposition #prop:complex-form-adjoint title="The adjoint chain map and the $n$-dual"}

Let $W=R$ with the identity @{term:def:ring-with-involution/involution}, and let $C^{n-*}$ be the $n$-dual complex of @def:n-dual-complex, so that $(C^{n-*})_r=\Hom_R(C_{n-r},R)$ with differential $(-1)^r(d^C)^{*}$.
For a bilinear form $\beta$ of @{term:def:graded-object/degree} (@def:complex-form) $n$ on $C$ set
$$
\beta^{\sharp}_r\colon C_r\too(C^{n-*})_r,
\qquad
\beta^{\sharp}_r(x)=(-1)^{r}\,\beta_{r,n-r}(x,-).
$$
Then $\beta\mapsto\beta^{\sharp}$ is a bijection from the bilinear forms of @{term:def:graded-object/degree} $n$ on $C$ to the @{term:def:chain-complexes/chain-maps} $C\to C^{n-*}$.

The nondegeneracy condition for this [strict]{.other-sense} form is that $\beta^\sharp$ be a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}. A @{term:def:poincare-complex/poincare} complex in @def:poincare-complex additionally includes its specified @{term:def:complex-form/symmetric} or quadratic structure; the leading [equivalence]{.other-sense} alone does not supply those coherence data.
:::

::: {.proof proves="prop:complex-form-adjoint"}

For each $r$, an $R$-bilinear map $C_r\times C_{n-r}\to R$ is the same as an $R$-linear map $C_r\to\Hom_R(C_{n-r},R)$, by the universal property of the hom module, and the sign $(-1)^r$ is a bijection of each such set with itself, so the two families correspond.

For $x\in C_r$ and $y\in C_{n-r+1}$,
$$
\beta^{\sharp}_{r-1}(d^Cx)(y)=(-1)^{r-1}\beta_{r-1,n-r+1}(d^Cx,y),
\qquad
\qty{(-1)^r(d^C)^{*}\beta^{\sharp}_r(x)}(y)=(-1)^{2r}\beta_{r,n-r}(x,d^Cy),
$$
the second because the differential of the $n$-dual is $(-1)^r(d^C)^{*}$ by @def:n-dual-complex, and because $(-1)^r\beta^\sharp_r(x)$ evaluates at $y$ as $(-1)^r$ times $\beta^{\sharp}_r(x)(d^Cy)=(-1)^r\beta_{r,n-r}(x,d^Cy)$.
So $\beta^{\sharp}$ @{term:def:commutative-diagram/commutes} with the differentials exactly when
$$
(-1)^{r-1}\beta_{r-1,n-r+1}(d^Cx,y)=(-1)^{2r}\beta_{r,n-r}(x,d^Cy),
$$
that is, multiplying by $(-1)^{r-1}$, exactly when $\beta_{r-1,n-r+1}(d^Cx,y)+(-1)^{r}\beta_{r,n-r}(x,d^Cy)=0$ for all $r$, which is the condition of @def:complex-form with $p=r$ and $q=n+1-r$.

If $C$ is bounded and degreewise @{term:def:finitely-generated-projective-module}, then so is $C^{n-*}$; @prop:projective-quasi-isomorphism-homotopy makes @{term:def:quasi-isomorphism} and @{term:def:chain-homotopy-equivalence/chain-equivalence} equivalent for $\beta^\sharp$. No such implication is asserted for the arbitrary module complexes in the first part of the proposition; @ex:acyclic-noncontractible-complex shows why that restriction is necessary.
:::

::: {.proposition #prop:form-on-homology title="The induced pairing on homology"}

Let $\beta$ be a $W$-valued bilinear form of @{term:def:graded-object/degree} (@def:complex-form) $n$ on $C$ and let $p+q=n$.
The assignment
$$
\bar\beta_{p,q}\qty{[x],[y]}=\beta_{p,q}(x,y)
\qquad(x\in Z_p(C),\ y\in Z_q(C))
$$
is a well-defined $R$-bilinear map $H_p(C)\times H_q(C)\to W$.
Put $T=C\tensor_RC$ and denote its differential by $d_n^T\colon T_n\to T_{n-1}$. If $\beta_n=\gamma\circ d_n^T$ for an $R$-linear $\gamma\colon T_{n-1}\to W$, then $\bar\beta_{p,q}=0$.
:::

::: {.proof proves="prop:form-on-homology"}

Let $x\in Z_p(C)$ and $y\in C_{q+1}$.
In $(C\tensor_RC)_{n+1}$ one has $d(x\tensor_R y)=d^Cx\tensor_R y+(-1)^px\tensor_R d^Cy=(-1)^px\tensor_R d^Cy$, because $x$ is a cycle; so $0=\beta_n\qty{d(x\tensor_R y)}=(-1)^p\beta_{p,q}(x,d^Cy)$, since $\beta$ is a @{term:def:chain-complexes/chain-map} into a complex with zero differentials, and hence $\beta_{p,q}(x,d^Cy)=0$.
Similarly, for $x'\in C_{p+1}$ and $y\in Z_q(C)$ one has $d(x'\tensor_R y)=d^Cx'\tensor_R y$, so $\beta_{p,q}(d^Cx',y)=0$.
Thus $\beta_{p,q}$ annihilates $Z_p(C)\times B_q(C)$ and $B_p(C)\times Z_q(C)$, and $B_p\subseteq Z_p$ makes it descend to a pairing $H_p(C)\times H_q(C)\to W$, which is the assignment displayed.

If $\beta_n=\gamma\circ d_n^T$ and $x,y$ are cycles with $p+q=n$, then $d_n^T(x\tensor_R y)=d^Cx\tensor_R y+(-1)^px\tensor_R d^Cy=0$. Hence $\beta_{p,q}(x,y)=\gamma\qty{d_n^T(x\tensor_R y)}=0$.
:::

::: {.proposition #prop:degreewise-isometry title="Degreewise isometries"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ and let $b_p\colon C_p\times C_p\to W$ be $R$-bilinear for every $p\in\bZ$.
Suppose every differential of $C$ @{term:def:form-categories/preserves} these forms:
$$
b_{p-1}(d^Cx,d^Cy)=b_p(x,y)
\qquad(x,y\in C_p,\ p\in\bZ).
$$
Then $b_p=0$ for every $p$.
:::

::: {.proof proves="prop:degreewise-isometry"}

Apply the hypothesis in @{term:def:graded-object/degree} $p$, then in @{term:def:graded-object/degree} $p-1$ to the vectors $d^Cx,d^Cy\in C_{p-1}$, which is where that instance of the hypothesis lives; for $x,y\in C_p$,
$$
b_p(x,y)=b_{p-1}(d^Cx,d^Cy)=b_{p-2}\qty{(d^C)^2x,(d^C)^2y}=b_{p-2}(0,0)=0,
$$
the last step because $(d^C)^2=0$ and a bilinear form vanishes on a pair with a zero entry.
:::

::: {.proposition #prop:complex-form-degree-2m title="Forms of degree $2m$"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ and let $n=2m$.

1. If $C$ is concentrated in @{term:def:graded-object/degree} $m$, then $(C\tensor_RC)_n=C_m\tensor_RC_m$, the compatibility condition of @def:complex-form is vacuous, and a $W$-valued bilinear form of @{term:def:graded-object/degree} $n$ on $C$ is a $W$-valued bilinear form on the module $C_m$ in the sense of @def:form-presheaves.

2. For every $C$, a @{term:def:form-axioms} $\beta$ of @{term:def:graded-object/degree} $n$ induces on $H_m(C)$ a pairing satisfying
$$
\bar\beta_{m,m}(\eta,\xi)=(-1)^m\,\bar\beta_{m,m}(\xi,\eta),
$$
so that pairing is @{term:def:form-axioms/symmetric} for [even]{.other-sense} $m$ and @{term:def:skew-symmetric-form/skew-symmetric} for [odd]{.other-sense} $m$.
:::

::: {.proof proves="prop:complex-form-degree-2m"}

For (1), $C_p=0$ for $p\neq m$, so the only summand $C_p\tensor_RC_q$ of $(C\tensor_RC)_n$ that can be nonzero is $C_m\tensor_RC_m$.
In the compatibility condition of @def:complex-form, $p+q=2m+1$, so $p\neq m$ or $q\neq m$; then $x=0$ or $y=0$, and both terms vanish.
A form of @{term:def:graded-object/degree} $n$ is therefore one $R$-linear map $C_m\tensor_RC_m\to W$, that is, an element of $\Bil_{R,W}(C_m)$ of @def:form-presheaves.

For (2), the pairing $\bar\beta_{m,m}$ on $H_m(C)$ is well defined and $R$-bilinear by @prop:form-on-homology.
The symmetry condition of @def:complex-form with $p=q=m$ gives $\beta_{m,m}(y,x)=(-1)^{m^2}\beta_{m,m}(x,y)$ for $x,y\in C_m$, and $(-1)^{m^2}=(-1)^m$.
For cycles $x,y$ with $\xi=[x]$ and $\eta=[y]$, this is the displayed identity.
:::

For a @{term:def:operation-axioms/commutative} Dedekind [domain]{.other-sense} $R$, identity @{term:def:ring-with-involution/involution} and $\epsilon=1$, this is the classical Witt @{term:def:group/group} of @{term:def:form-axioms/symmetric} unimodular forms. @{term:def:hyperbolic-form/initial-hyperbolic-forms} are zero by their displayed @{term:def:lagrangian/lagrangians} (@prop:hyperbolic-metabolic).


## Model presentation {#sec-model-presentation}

::: {.definition #def:model-category title="Model categories" defines="model category; homotopy category; weak equivalence; weak equivalences"}

A @{term:def:model-category} is a category together with three classes of maps in it, the fibrations, the cofibrations, and the @{term:def:model-category/weak-equivalences}, satisfying the axioms of [@Qui67, Ch. I §1, Def. 1].
Its @{term:def:model-category/homotopy-category} is the localization at the @{term:def:model-category/weak-equivalences} (see [@Qui67, Ch. I §1, Def. 6]).
:::

::: {.proposition #prop:strict-hocolimit-model title="Strict models of homotopy colimits"}
Let $J$ be a small [ordinary]{.other-sense} category and $\mathcal M$ a cofibrantly generated @{term:def:model-category}. Equip $\mathcal M^J$ with the [projective]{.other-sense} model structure (objectwise @{term:def:model-category/weak-equivalences} and fibrations), and choose a functorial cofibrant replacement $q\colon Q\Rightarrow\mathrm{id}_{\mathcal M^J}$, meaning that $QD$ is projectively cofibrant and $q_D$ is an objectwise @{term:def:model-category/weak-equivalence} for every $D$. Then
$$
\begin{aligned}
H_Q\colon\mathcal M^J&\to\mathcal M,\\
D&\mapsto\operatorname{colim}_J QD,\\
(u\colon D\to E)&\mapsto\qty{\operatorname{colim}_J Q(u)\colon H_Q(D)\to H_Q(E)}
\end{aligned}
$$
is a [strict]{.other-sense} functor preserving @{term:def:model-category/weak-equivalences} and computing the left-derived @{term:def:limit/colimit}. For any other functorial [projective]{.other-sense} cofibrant replacement $q'\colon Q'\Rightarrow\mathrm{id}$, there is a zigzag of natural objectwise @{term:def:model-category/weak-equivalences}
$$
H_Q
\xleftarrow{\operatorname{colim}_J Qq'}
\operatorname{colim}_J QQ'
\xrightarrow{\operatorname{colim}_J qQ'}
H_{Q'}
$$
over $\operatorname{colim}_J$.
:::

::: {.proof proves="prop:strict-hocolimit-model"}
For $i\in J$, [evaluation]{.other-sense} at $i$ has a @{term:def:adjunction/left-adjoint} $F_i$ given by $(F_i K)(j)=\coprod_{J(i,j)}K$. If $I$ and $A$ generate the cofibrations and trivial cofibrations of $\mathcal M$, use the sets $\{F_i f:i\in J,\ f\in I\}$ and $\{F_i f:i\in J,\ f\in A\}$ in the small object argument. The required smallness follows from the [evaluation]{.other-sense} @{term:def:adjunction} and pointwise @{term:def:limit/colimits}: [evaluation]{.other-sense} sends a relative cell complex for either set to a relative cell complex for the corresponding generating set in $\mathcal M$ (coproducts of cells may be attached simultaneously). The right lifting classes are precisely the objectwise trivial fibrations and objectwise fibrations, respectively. Relative cell complexes for the second set are objectwise trivial cofibrations. In particular the two factorizations, the retract argument, and two-out-of-three give the [projective]{.other-sense} model structure: a [projective]{.other-sense} cofibration that is an objectwise @{term:def:model-category/weak-equivalence} is a retract of a cell complex for the second set, by factoring it through such a complex followed by an objectwise fibration, necessarily trivial. Conversely, a map with the left lifting property against all objectwise fibrations is a retract of a cell complex for the second set and hence a [projective]{.other-sense} cofibration and an objectwise @{term:def:model-category/weak-equivalence}. The small object argument also gives functorial cofibrant replacement. In the simplicial case this is the [projective]{.other-sense} model structure of [@GJ09, §II.6, Example 6.9].

The chosen [ordinary]{.other-sense} @{term:def:limit/colimit} functor and $Q$ preserve identities and composition, so
$$
H_Q(\mathrm{id}_D)=\mathrm{id}_{H_Q(D)},\qquad
H_Q(v\circ u)=H_Q(v)\circ H_Q(u).
$$
For a @{term:def:model-category/weak-equivalence} $u\colon D\to E$, naturality gives the @{term:def:commutative-diagram/commutative} square
\begin{tikzcd}
QD \arrow[r,"Q(u)"] \arrow[d,"q_D"'] & QE \arrow[d,"q_E"]\\
D \arrow[r,"u"'] & E
\end{tikzcd}
so $Q(u)$ is a @{term:def:model-category/weak-equivalence} by two-out-of-three. The @{term:def:adjunction}
$
\adj{\mathcal M^J_{\mathrm{proj}}}{\mathcal M}{\operatorname{colim}_J}{\Delta}
$
is Quillen since $\Delta$ [preserves]{.other-sense} fibrations and trivial fibrations objectwise.
A left Quillen functor $L$ [preserves]{.other-sense} @{term:def:model-category/weak-equivalences} $f\colon X\to Y$ between cofibrant objects: factor $(f,\mathrm{id}_Y)\colon X\amalg Y\to Y$ as a cofibration $i\colon X\amalg Y\to T$ followed by a trivial fibration $p\colon T\to Y$. The restrictions $i_X,i_Y$ of $i$ to the summands are cofibrations and are @{term:def:model-category/weak-equivalences} by $pi_X=f$, $pi_Y=\mathrm{id}_Y$ and two-out-of-three. Hence $L(i_X)$ and $L(i_Y)$ are @{term:def:model-category/weak-equivalences}; $L(p)L(i_Y)=\mathrm{id}_{L(Y)}$ implies that $L(p)$ is a @{term:def:model-category/weak-equivalence}, and $L(f)=L(p)L(i_X)$ is one as well (Ken Brown's lemma). Thus $H_Q$ [preserves]{.other-sense} @{term:def:model-category/weak-equivalences} and computes the left-derived @{term:def:limit/colimit}.

For the @{term:def:functor-comparison/comparison}, $Q(q'_D)$ and $q_{Q'D}$ are @{term:def:model-category/weak-equivalences} between projectively cofibrant diagrams. Applying $\operatorname{colim}_J$ yields the stated zigzag; naturality in $D$ follows from the natural transformations $Qq'$ and $qQ'$. Naturality of $q$ at $q'_D$ gives the @{term:def:commutative-diagram/commutative} square
\begin{tikzcd}
QQ'D \arrow[r,"Q(q'_D)"] \arrow[d,"q_{Q'D}"'] & QD \arrow[d,"q_D"]\\
Q'D \arrow[r,"q'_D"'] & D
\end{tikzcd}
so the zigzag is over $\operatorname{colim}_J$.
:::

Objectwise @{term:def:equivalence-of-objects} alone does not imply natural @{term:def:equivalence-of-objects}. For example, the functors $B(\mathbb Z/2)\to\mathbf{Set}$ given by the trivial and transitive actions on a two-element set take isomorphic values at the unique object, but no bijection intertwines the two actions (their fixed-point sets have different cardinalities).

::: {.proposition #prop:bar-hocolimit-model title="The simplicial replacement"}
For $\mathcal M=\mathbf{sSet}$ with the Kan--Quillen model structure, define the bisimplicial set
$$
B_{p,q}(D)=\coprod_{j_0\to\cdots\to j_p}D(j_0)_q
$$
and put $H_{\mathrm{bar}}(D)=\operatorname{diag}B(D)$. There is a [strict]{.other-sense} functor $H_{\mathrm{bar}}\colon\mathbf{sSet}^J\to\mathbf{sSet}$ whose action on a natural transformation $u\colon D\to E$ in [degree]{.other-sense} $n$ is
$$
(j_0\to\cdots\to j_n,x)\longmapsto
(j_0\to\cdots\to j_n,u_{j_0}(x)).
$$
It computes the left-derived @{term:def:limit/colimit} and is naturally weakly equivalent by a zigzag to every model $H_Q$ in @prop:strict-hocolimit-model.
:::

::: {.proof proves="prop:bar-hocolimit-model"}
In the [horizontal]{.other-sense} simplicial direction, the first face applies $D(j_0\to j_1)$ to the simplex, the interior faces compose adjacent arrows, and the last face drops $j_p$; degeneracies insert identities. In the vertical direction, the operators act on the simplices of $D(j_0)$. The [horizontal]{.other-sense} simplicial identities follow from associativity, identities and functoriality of $D$, and the two directions commute because the diagram maps are simplicial. The diagonal is the simplicial set with $n$-simplices $B_{n,n}(D)$ and with each operator the composite of its [horizontal]{.other-sense} and vertical versions. Naturality of $u$ gives compatibility with the first [horizontal]{.other-sense} face, and all other operators commute with the displayed map by its definition and the simpliciality of $u_{j_0}$. Identities and composition are preserved on each summand. This is the simplicial replacement construction [@GJ09, §IV.1, Example 1.8].

Define a bisimplicial diagram by
$$
C_{p,q}(D)(j)=\coprod_{j_0\to\cdots\to j_p\to j}D(j_0)_q,\qquad
(Q_{\mathrm{bar}}D)(j)=\operatorname{diag} C(D)(j).
$$
The operators are those of the simplicial replacement, except that the last [horizontal]{.other-sense} face composes the last two arrows. For a @{term:def:cells/morphism} $j\to k$ of $J$, postcompose the final arrow $j_p\to j$ with $j\to k$. The augmentation $\epsilon_D\colon Q_{\mathrm{bar}}D\to D$ is induced by applying $D$ to the composite $j_0\to j$ on each simplex. This defines a natural transformation of functors on $\mathbf{sSet}^J$.

For fixed $j$ and $q$, the augmented [horizontal]{.other-sense} simplicial set over the discrete set $D(j)_q$ has a section using the chains of identities at $j$. Each @{term:def:injective-map/fiber} over $y\in D(j)_q$ is the nerve of the category of pairs $(i\to j,x\in D(i)_q)$ with $D(i\to j)(x)=y$, whose @{term:def:cells/morphisms} $i\to i'$ commute with the maps to $j$ and send $x$ to $x'$. The object $(j\xrightarrow{\mathrm{id}}j,y)$ is @{term:def:initial-terminal/terminal}. Equivalently, appending this @{term:def:initial-terminal} gives an extra last degeneracy of the augmented nerve, contracting the @{term:def:injective-map/fiber}. Hence the augmentation is a @{term:def:model-category/weak-equivalence} in the [horizontal]{.other-sense} direction for each $q$, and the diagonal lemma [@GJ09, §IV.1, Proposition 1.7] implies that $\epsilon_D(j)$ is a @{term:def:model-category/weak-equivalence}.

It remains to show that $Q_{\mathrm{bar}}D$ is projectively cofibrant. Write $C_p(D)$ for the [horizontal]{.other-sense} degree-$p$ simplicial diagram, a coproduct of $F_{j_p}(D(j_0))$ over chains $\sigma=(j_0\to\cdots\to j_p)$. The free-diagram functor $F_i$ is left Quillen, since [evaluation]{.other-sense} is right Quillen for the [projective]{.other-sense} structure. The [horizontal]{.other-sense} latching object and its map are
$$
L_pC(D)\cong
\coprod_{\substack{\sigma=(j_0\to\cdots\to j_p)\\\sigma\ \mathrm{degenerate}}}
F_{j_p}(D(j_0))
\hookrightarrow
C_p(D).
$$
Here the chains in the indexing coproduct contain an identity among their first $p$ arrows. [Horizontal]{.other-sense} degeneracies insert identities and are the identity on the corresponding free-diagram summands. Each [degenerate]{.other-sense} chain is uniquely a degeneracy of the chain obtained by deleting all identity arrows; all degeneracy presentations of it are identified by the simplicial degeneracy identities in the latching @{term:def:limit/colimit}. Thus the latching map is the inclusion of precisely these summands. The complementary summands are projectively cofibrant because every simplicial set is cofibrant and $F_i$ is left Quillen. The inclusion is a [projective]{.other-sense} cofibration, so $C_\bullet(D)$ is Reedy cofibrant.

The diagonal is the [horizontal]{.other-sense} realization: in [degree]{.other-sense} $n$ the coend identification is
$$
\int^{[p]\in\boldsymbol\Delta}\Delta[p]_n\times C_{p,n}(D)(j)
\cong C_{n,n}(D)(j)
$$
given by $[\alpha,x]\mapsto\alpha^*x$, where $\alpha\colon[n]\to[p]$ and $x\in C_{p,n}(D)(j)$; its inverse is $y\mapsto[\mathrm{id}_{[n]},y]$ by the coend relations. Filter this realization by [horizontal]{.other-sense} skeleta $R_p$, with $R_{-1}=\varnothing$. [Degenerate]{.other-sense} chain summands are already [represented]{.other-sense} in lower [degrees]{.other-sense}, by the latching-object description. For [nondegenerate]{.other-sense} $\sigma$, the coend relations for the faces identify the boundaries with the lower skeleton. Thus the following square is a @{term:def:pullback-square/pushout}, with the upper [horizontal]{.other-sense} map induced by those face identifications (each coproduct runs over the [nondegenerate]{.other-sense} chains of [length]{.other-sense} $p$):
\begin{tikzcd}
\displaystyle\coprod_\sigma F_{j_p}\qty{D(j_0)\times\partial\Delta[p]}
  \arrow[r] \arrow[d] & R_{p-1} \arrow[d]\\
\displaystyle\coprod_\sigma F_{j_p}\qty{D(j_0)\times\Delta[p]}
  \arrow[r] & R_p
  \arrow[ul,phantom,very near end,"\ulcorner"]
\end{tikzcd}
The left map is a [projective]{.other-sense} cofibration, since each boundary inclusion times a simplicial set is a monomorphism and $F_{j_p}$ is left Quillen. Starting with the initial diagram and taking the sequential @{term:def:limit/colimit} proves [projective]{.other-sense} cofibrancy.

Finally, $\operatorname{colim}_J F_i K\cong K$ naturally, by the @{term:def:adjunction/adjunctions} with [evaluation]{.other-sense} and with $\Delta$. @{term:def:limit/initial-colimits} of simplicial sets are degreewise, so this identification applied to every chain gives the natural @{term:def:isomorphism-of-objects/isomorphism} $\operatorname{colim}_J Q_{\mathrm{bar}}D\cong H_{\mathrm{bar}}(D)$, including the stated action on transformations. Apply @prop:strict-hocolimit-model to the functorial replacement $\epsilon$ to obtain both the derived @{term:def:limit/colimit} and the @{term:def:functor-comparison/comparison} zigzag.
:::

::: {.proposition #prop:hocolimit-localization title="Localization of a strict homotopy-colimit model"}
Suppose $\mathcal M$ is a combinatorial simplicial @{term:def:model-category} and $\mcc=\mathcal M[W^{-1}]$ is its $\infty$-categorical localization at the @{term:def:model-category/weak-equivalences}. Write $NJ$ for the nerve of $J$. Under the @{term:def:equivalence-of-objects}
$$
(\mathcal M^J_{\mathrm{proj}})[W_J^{-1}]
\simeq\operatorname{Fun}(NJ,\mcc),
$$
where $W_J$ consists of the objectwise @{term:def:model-category/weak-equivalences}, the localization of $H_Q$ is the @{term:def:adjunction/left-adjoint} $\operatorname{colim}_{NJ}$ to the constant diagram functor. In particular its @{term:def:equivalence-of-objects} to this @{term:def:adjunction/left-adjoint} is natural in the diagram, not merely objectwise.
:::

::: {.proof proves="prop:hocolimit-localization"}
The diagram-localization @{term:def:equivalence-of-objects} is the rectification theorem [@Lur09a, Proposition 4.2.4.4 and Remark 4.2.4.5], applied to the simplicial category $J$ with discrete mapping spaces (equivalently use the counit $\mathfrak C[NJ]\to J$ of simplicial categorification and coherent nerve, with a universe enlargement as required). It identifies the localization of the constant diagram functor with the constant $NJ$-diagram functor. The [projective]{.other-sense} model structure is simplicial, with pointwise tensors and cotensors: the pushout-product axiom follows by checking the free-diagram generating maps using the corresponding axiom in $\mathcal M$ and the preservation of @{term:def:limit/colimits} by $F_i$.

For $D\in\mathcal M^J$ and fibrant $Z\in\mathcal M$, the simplicial @{term:def:adjunction} gives
$$
\operatorname{Map}_{\mathcal M}(\operatorname{colim}_J QD,Z)
\cong
\operatorname{Map}_{\mathcal M^J}(QD,\Delta Z).
$$
Both sides compute derived mapping spaces: $QD$ and its @{term:def:limit/colimit} are cofibrant, while $Z$ and $\Delta Z$ are fibrant. The derived @{term:def:adjunction} of this simplicial Quillen @{term:def:adjunction} is an @{term:def:adjunction} of $\infty$-categories [@Lur09a, Proposition 5.2.4.6]; its left functor is the localization of $H_Q$ since $QD\to D$ is a natural @{term:def:model-category/weak-equivalence}, and its right functor is the localization of $\Delta$, which [preserves]{.other-sense} all @{term:def:model-category/weak-equivalences}. Thus, after rectification, there is a natural @{term:def:equivalence-of-objects}
$$
\operatorname{Map}_{\mcc}(H_Q(D),Z)
\simeq
\operatorname{Map}_{\operatorname{Fun}(NJ,\mcc)}(D,\Delta Z),
$$
where the arguments now denote the localized objects. This is the @{term:def:limit/colimit} @{term:def:adjunction}, so uniqueness of @{term:def:adjunction/left-adjoints} identifies the localized functor with $\operatorname{colim}_{NJ}$, compatibly with the @{term:def:adjunction}.
:::

::: {.theorem #thm:projective-model-structure title="The projective model structure on complexes"}

Let $\mca$ be an @{term:def:abelian-category} with enough @{term:def:projective-module/projectives} (@def:module-subcategories) and let $C_{+}(\mca)$ be the category of @{term:def:chain-complexes/chain-complexes} in $\mca$ that are bounded below.
Then $C_{+}(\mca)$ is a @{term:def:model-category} in which

- the @{term:def:model-category/weak-equivalences} are the @{term:def:quasi-isomorphism/quasi-isomorphisms}, the maps inducing @{term:def:isomorphism-of-objects/isomorphisms} on @{term:def:homology/homology},

- the fibrations are the epimorphisms, and

- the cofibrations are the @{term:def:injective-map/injective-maps} $i$ for which $\coker i$ has a @{term:def:projective-module/projective} object of $\mca$ in each @{term:def:graded-object/degree} (see [@Qui67, Ch. I §1, Ex. B]).
For $M\in\mca$, write $M[0]$ for the complex with $M$ in @{term:def:graded-object/degree} $0$ and zero elsewhere.
Every @{term:def:resolution/projective-resolution} of $M$ is a cofibrant replacement of $M[0]$.
Conversely, if $\epsilon:P\to M[0]$ is a cofibrant replacement, the @{term:def:good-truncation} $\tau_{\ge0}P$ with the restricted augmentation is a @{term:def:resolution/projective-resolution} of $M$, and its inclusion into $P$ is a @{term:def:quasi-isomorphism} and a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}.
The construction and inclusion are natural in the replacement.
:::

::: {.proof proves="thm:projective-model-structure"}

The model structure is [@Qui67, Ch. I §1, Ex. B]; the axioms are checked there for the three classes named.

The map $0\to C$ is a cofibration precisely when every term of $C$ is @{term:def:projective-module/projective}; in particular, $M[0]$ need not be cofibrant.
A @{term:def:resolution/projective-resolution} of $M$ is degreewise @{term:def:projective-module/projective} and its augmentation to $M[0]$ is a degreewise epimorphism and @{term:def:quasi-isomorphism}, by exactness of the augmented complex.
It is therefore a cofibrant replacement.

The converse requires truncation because a cofibrant replacement can have nonzero negative terms.
For example, over $\ZZ$, let $D$ have $D_{-1}=D_{-2}=\ZZ$ and $d_{-1}=\id$, with all other terms zero.
The complex $D$ is @{term:def:initial-terminal/contractible}, so $D\to0$ is a cofibrant replacement but not a @{term:def:resolution/projective-resolution} in the sense of @def:resolution.
For any @{term:def:resolution/projective-resolution} $Q$ of a $\ZZ$-module $M$, the augmentation $Q\oplus D\to M[0]$ (zero on $D$) gives the same obstruction.

Let $\epsilon:P\to M[0]$ be a cofibrant replacement and write $Z_i(P)=\ker(d_i:P_i\to P_{i-1})$.
Choose $a<0$ such that $P_i=0$ for $i<a$.
Then $Z_a(P)=P_a$ is @{term:def:projective-module/projective}, and for $a\le i<0$ the vanishing of $H_i(P)$ gives @{term:def:exact-complex/short-exact-sequences}
$$0\to Z_{i+1}(P)\to P_{i+1}\to Z_i(P)\to0.$$
Inductively each sequence @{term:def:split-short-exact-sequence/splits} because $Z_i(P)$ is @{term:def:projective-module/projective}; its @{term:def:kernel-cokernel} $Z_{i+1}(P)$ is a direct summand of the @{term:def:projective-module/projective} object $P_{i+1}$ and hence @{term:def:projective-module/projective}.
In particular $Z_0(P)$ is @{term:def:projective-module/projective}.

The @{term:def:good-truncation} $T=\tau_{\ge0}P$ has terms $T_i=P_i$ for $i>0$, $T_0=Z_0(P)$, and $T_i=0$ for $i<0$.
The differential $d_1$ factors through $Z_0(P)$ because $d_0d_1=0$.
The restricted augmentation $\epsilon_0|_{Z_0(P)}$ induces the @{term:def:isomorphism-of-objects/isomorphism} $Z_0(P)/\im d_1=H_0(P)\xrightarrow{\sim}M$, so it is an epimorphism with @{term:def:kernel-cokernel} $\im d_1$.
Exactness in positive @{term:def:graded-object/degrees} follows from $H_i(P)=0$ for $i>0$.
Thus $T$ is a @{term:def:resolution/projective-resolution}, and a cofibrant replacement already supported in nonnegative @{term:def:graded-object/degrees} is itself such a resolution.

The inclusion $j:T\to P$ is a @{term:def:quasi-isomorphism}, since @{term:def:good-truncation} [preserves]{.other-sense} @{term:def:homology/homology} in nonnegative @{term:def:graded-object/degrees} and both complexes have zero @{term:def:homology/homology} in negative @{term:def:graded-object/degrees}.
Its @{term:def:mapping-cone} $E$ is a bounded-below acyclic complex of @{term:def:projective-module/projective} objects.
The sequences $0\to Z_i(E)\to E_i\to Z_{i-1}(E)\to0$ @{term:def:split-short-exact-sequence/split} inductively, starting with zero cycles below the lower bound.
In the resulting decompositions $E_i\cong Z_i(E)\oplus Z_{i-1}(E)$, the differential is $(z,w)\mapsto(w,0)$ and the degree-$1$ maps $(z,w)\mapsto(0,z)$ form a contracting homotopy.
The mapping-cone argument of @prop:projective-quasi-isomorphism-homotopy uses only @{term:def:preadditive/biproducts} and @{term:def:cells/morphism} identities, so applies in $\mca$: the negative upper-right block of this contracting homotopy is a @{term:def:chain-homotopy-equivalence} inverse to $j$, with the diagonal identities giving the two required homotopies.

A @{term:def:chain-complexes/chain-map} of replacements over a @{term:def:cells/morphism} $M\to N$ restricts in @{term:def:graded-object/degree} $0$ to a map of cycles, commuting with the factored differential and restricted augmentation.
These restrictions preserve identities and composition and commute with the inclusions into the original complexes, establishing naturality.
:::

In a pointed @{term:def:model-category} the @{term:def:loops-suspension/loop} and suspension functors and the fibration and cofibration sequences are constructed on the @{term:def:model-category/homotopy-category} (see [@Qui67, Ch. I §§2–3]).
The corresponding $\infty$-categorical constructions are @def:loops-suspension, and their @{term:def:adjunction} is @sec-adjunctions.

## Stabilization {#sec-stabilization-of-modules}

::: {.definition #def:stable-infinity-category title="Stable $\infty$-categories" defines="stable $\infty$-category; fiber; cofiber; exact triangle; coexact triangle; stable|stable; exact; coexact; initial-stable|Stable"}

Here all universal properties are homotopy coherent. A @{term:def:preadditive/zero-object} $0$ is both initial and @{term:def:initial-terminal/terminal}, so every mapping space to or from it is @{term:def:initial-terminal/contractible}. For $f:X\to Y$, its @{term:def:stable-infinity-category/fiber} is the @{term:def:pullback-square} $X\times_Y0$, and its @{term:def:fiber-cofiber/cofiber} is the @{term:def:pullback-square/pushout} $Y\amalg_X0$. In particular the @{term:def:stable-infinity-category/fiber} represents
$$
T\longmapsto\operatorname{Map}(T,X)
 \times^h_{\operatorname{Map}(T,Y)}*.
$$
These are not [ordinary]{.other-sense} @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} in the @{term:def:mapping-spaces/homotopy-category}.

A triangle is a coherent square with vertices $X,Y,0,Z$ and maps $X\to Y\to Z$, including the nullhomotopy of the composite. It is @{term:def:stable-infinity-category/exact} when that square is a @{term:def:pullback-square} and @{term:def:stable-infinity-category/coexact} when it is a @{term:def:pullback-square/pushout}. An $\infty$-category is @{term:def:stable-infinity-category/stable} when it has a @{term:def:preadditive/zero-object}, every @{term:def:cells/morphism} has a @{term:def:stable-infinity-category/fiber} and @{term:def:stable-infinity-category/cofiber}, and these two classes of triangles coincide [@Lur09, Defs. 2.1, 2.4, 2.6, 2.9 and Rmk. 2.5, pp. 3–5].

Its @{term:def:mapping-spaces/homotopy-category} is triangulated, it admits finite limits and @{term:def:limit/colimits}, and suspension and @{term:def:loops-suspension/loops} are inverse @{term:def:equivalence-of-objects/equivalences} (see [@Lur09, Thm. 3.11 and Prop. 4.4]). The equivalent suspension criterion requires a pointed category with the indicated @{term:def:fiber-cofiber/cofibers} and suspension an @{term:def:equivalence-of-objects} (see [@Lur09, Rmk. 3.12]).
:::

For a pointed $\infty$-category $\mcc$ admitting the relevant finite limits and @{term:def:limit/colimits}, @sec-adjunctions gives
$$
\adj{\mcc}{\mcc}{\Sigma}{\Omega},
\qquad \Sigma\dashv\Omega.
$$
A pointed $\mcc$ is @{term:def:stable-infinity-category/stable} if and only if it admits finite limits and @{term:def:limit/colimits} and a square in $\mcc$ is a @{term:def:pullback-square/pushout} if and only if it is a @{term:def:pullback-square} (see [@Lur09, Prop. 4.4]).

::: {.definition #def:prespectrum title="Prespectrum objects" defines="prespectrum object; plural|prespectrum objects; initial|Prespectrum objects; e-n|$E_n$; structure map; sigma-n|$\sigma_n$; eps-n|$\eps_n$; psp-mcc|$\mathrm{PSp}(\mcc)$; structure-maps|structure maps; spectrum-objects|spectrum objects"}

Let $\mcc$ be an $\infty$-category.
A @term:def:prespectrum of $\mcc$ is a functor $X\colon\mathrm N(\mathbf Z\times\mathbf Z)\to\mcc$ whose value $X(i,j)$ is a @{term:def:preadditive/zero-object} (@def:stable-infinity-category) of $\mcc$ whenever $i\neq j$; write $E_n=X(n,n)$ [@Lur09, Def. 8.1, Rmk. 8.3].
@term:def:prespectrum/initial form the @{term:def:subcategory} $\mathrm{PSp}(\mcc)$ of $\operatorname{Fun}(\mathrm N(\mathbf Z\times\mathbf Z),\mcc)$.
For each $n\in\mathbf Z$, the coherent square of $X$ on the corners $(n,n)$, $(n,n+1)$, $(n+1,n)$, $(n+1,n+1)$ is

\begin{tikzcd}
E_n
  \arrow[r]
  \arrow[d]
&
0 \arrow[d]
\\
0 \arrow[r] & E_{n+1}
\end{tikzcd}

If the @{term:def:loops-suspension} $\Omega E_{n+1}$ exists, the universal property of the @{term:def:pullback-square} (@def:loops-suspension) determines the @{term:def:prespectrum/structure-map}
$$
\eps_n\colon E_n\too\Omega E_{n+1}.
$$
If the @{term:def:pullback-square/pushout} of $0\from E_n\to0$ exists, its universal property also gives the @{term:def:prespectrum/structure-map}
$$
\sigma_n\colon\Sigma E_n\too E_{n+1}.
$$
:::

::: {.definition #def:spectrum-object title="Spectrum objects" defines="spectrum object; plural|spectrum objects; initial|Spectrum objects; sp-mcc|$\mathrm{Sp}(\mcc)$"}

A @term:def:prespectrum in a pointed $\infty$-category is a @term:def:spectrum-object if every adjacent square of @def:prespectrum is a @{term:def:pullback-square}. @term:def:spectrum-object/initial span a @{term:def:subcategory} $\mathrm{Sp}(\mcc)\iscontainedin\mathrm{PSp}(\mcc)$ [@Lur09, Def. 8.4].
:::

::: {.proposition #prop:spectrum-loop-criterion title="Structure maps of spectra"}

In a pointed $\infty$-category with finite limits a @term:def:prespectrum is a @term:def:spectrum-object precisely when every $\eps_n$ is an @{term:def:equivalence-of-objects}. When the category also admits the suspension functor, the @{term:def:prespectrum/structure-maps} correspond under $\Sigma\dashv\Omega$.
:::

::: {.proof proves="prop:spectrum-loop-criterion"}
Finite limits supply each $\Omega E_{n+1}$. The @{term:def:pullback-square} universal property says that the defining square is a @{term:def:pullback-square} precisely when the induced map into its @{term:def:pullback-square} is an @{term:def:equivalence-of-objects}. The @{term:def:adjunction} identifies the two @{term:def:prespectrum/structure-maps} because both are induced by the same coherent square [@Lur09, Rmk. 8.3].
:::

::: {.example #ex:finite-limits-without-suspensions title="Finite limits do not imply the existence of suspensions"}

Let $\mathcal F$ be the full $\infty$-subcategory of spaces consisting of $\pi$-finite spaces: those with finitely many components, finite @{term:def:homotopy-groups/homotopy-groups} at each basepoint, and vanishing @{term:def:homotopy-groups/homotopy-groups} above some finite @{term:def:graded-object/degree}. It contains the @{term:def:initial-terminal/terminal} space and is [closed]{.other-sense} under homotopy @{term:def:pullback-square/pullbacks}. Indeed, the long @{term:def:exact-pair/exact} homotopy sequence of a homotopy @{term:def:fiber-over-point/fiber} of a map between such spaces gives finite @{term:def:homotopy-groups/homotopy-groups}, vanishing in sufficiently high @{term:def:graded-object/degrees}, and finitely many components (the components of the @{term:def:fiber-over-point/fiber} over a component of the @{term:def:globular-boundary} form an @{term:def:group-orbit/orbit} of the finite fundamental @{term:def:group/group} of the @{term:def:globular-boundary/target}). Applying the same sequence to the projection from a homotopy @{term:def:pullback-square} proves the assertion. Thus $\mathcal F$ has finite limits. The category $\mathcal F_*$ of pointed objects is also pointed and has finite limits, computed on underlying spaces with the induced basepoint.

Suppose that the pointed two-element discrete space $S^0$ has a reduced suspension $Y$ in $\mathcal F_*$. Its @{term:def:pullback-square/pushout} universal property gives, for every $D\in\mathcal F_*$,
$$
\operatorname{Map}_*(Y,D)\simeq
\Omega\operatorname{Map}_*(S^0,D)\simeq\Omega D.
$$
With $D=S^0$, the right side is @{term:def:initial-terminal/contractible}; the components of the left side are the pointed maps $\pi_0(Y)\to\pi_0(S^0)$. Consequently $Y$ is connected. Choose a prime $p$ not dividing the order of the finite @{term:def:group/group} $\pi_1(Y)$ and take $D=K(\ZZ/p,1)$. The @{term:def:based-loop/based} homotopy classes of maps from the connected space $Y$ to $D$ are the homomorphisms $\pi_1(Y)\to\ZZ/p$ [@Hat02, Prop. 1B.9], of which there is only the trivial one by Lagrange's theorem. But $\pi_0(\Omega D)\cong\ZZ/p$, a contradiction. Thus $\Sigma S^0$ does not exist in $\mathcal F_*$, although its @{term:def:loops-suspension/loop} functor exists.
:::

::: {.definition #def:stabilization title="Stabilization" defines="stabilization; stab-mcc|$\mathrm{Stab}(\mcc)$; initial-stabilization|Stabilization"}

For an $\infty$-category $\mcc$ with @{term:def:initial-terminal} $1$, write $\mcc_*:=\mcc_{1/}$ for its category of pointed objects. The @term:def:stabilization of $\mcc$ is $\mathrm{Stab}(\mcc):=\mathrm{Sp}(\mcc_*)$ [@Lur09, Def. 8.4]. The functor $\Omega^\infty\colon\mathrm{Stab}(\mcc)\to\mcc$ evaluates a spectrum at $E_0$ and forgets the point.
:::

::: {.proposition #prop:stabilization-finite-limits title="Stability and the loop tower"}

If $\mcc$ admits finite limits, $\mcc_*$ is pointed with finite limits, $\mathrm{Stab}(\mcc)$ is @{term:def:stable-infinity-category/stable}, and
$$
\mathrm{Stab}(\mcc)\simeq\varprojlim\qty{
\cdots\xrightarrow{\Omega}\mcc_*\xrightarrow{\Omega}\mcc_*\xrightarrow{\Omega}\mcc_*
}
$$
in the $\infty$-category of $\infty$-categories. If $\mcc$ is presentable, $\mathrm{Stab}(\mcc)$ is presentable and $\Omega^\infty$ admits a @{term:def:adjunction/left-adjoint} $\Sigma^\infty\colon\mcc\to\mathrm{Stab}(\mcc)$.
:::

::: {.proof proves="prop:stabilization-finite-limits"}
The object $\operatorname{id}_1$ is initial in the undercategory $\mcc_*$ and @{term:def:initial-terminal/terminal} because $1$ is @{term:def:initial-terminal/terminal} in $\mcc$. Finite limits in $\mcc_*$ are computed in $\mcc$ with the induced point, by the limit universal property applied to the compatible maps from $1$. Now apply [@Lur09, Props. 8.14 and 8.27(3)] to $\mcc_*$. Presentability and the @{term:def:adjunction} follow from [@Lur09, Prop. 15.4(1–2)].
:::

::: {.definition #def:reduced-excisive-functor title="Reduced excisive functors" defines="reduced excisive functor"}

For $\infty$-categories $\mathcal A$ with finite @{term:def:limit/colimits} and $\mcc$, a @term:def:reduced-excisive-functor $F\colon\mathcal A\to\mcc$ sends the @{term:def:initial-terminal/initial-object} of $\mathcal A$ to a @{term:def:initial-terminal} of $\mcc$ and @{term:def:pullback-square/pushout} squares to @{term:def:pullback-square} squares. Write $\mathrm{Exc}(\mathcal A,\mcc)$ for the @{term:def:subcategory} spanned by these functors. This is the reduced convention of [@Lur09, Def. 10.1 and Warning 10.2].
:::

::: {.definition #def:category-of-spectra title="The category of spectra" defines="category of spectra; sp|$\mathrm{Sp}$"}

The @term:def:category-of-spectra is the $\infty$-category $\mathrm{Sp}:=\mathrm{Sp}(\mcs_*)=\mathrm{Stab}(\mcs)$ [@Lur09, Def. 9.1].
:::

::: {.definition #def:sphere-spectrum title="The sphere spectrum" defines="sphere spectrum; s|$\mathbb S$"}

Let $\Sigma^\infty\colon\mcs\to\mathrm{Sp}$ be the @{term:def:adjunction/left-adjoint} to $\Omega^\infty$ given by @prop:stabilization-finite-limits. The @term:def:sphere-spectrum is $\mathbb S:=\Sigma^\infty(*)$ [@Lur09, before Cor. 15.6].
:::

::: {.theorem #thm:stabilization-universal title="The universal property of the stabilization"}

For an $\infty$-category $\mcc$ admitting finite limits and a pointed $\infty$-category $\mathcal A$ admitting finite @{term:def:limit/colimits}, composition with $\Omega^\infty$ induces an @{term:def:equivalence-of-objects}
$$
\mathrm{Exc}(\mathcal A,\mathrm{Stab}(\mcc))\simeq\mathrm{Exc}(\mathcal A,\mcc)
$$
of the @{term:def:reduced-excisive-functor} categories of @def:reduced-excisive-functor [@Lur09, Prop. 10.12].
Moreover, $\mathrm{Sp}=\mathrm{Stab}(\mcs)$ is @{term:def:stable-infinity-category/stable} and presentable. For every @{term:def:stable-infinity-category/stable} presentable $\infty$-category $\mathcal D$, [evaluation]{.other-sense} at the @term:def:sphere-spectrum induces
$$
\operatorname{Pr}^{\mathrm L}(\mathrm{Sp},\mathcal D)\simeq\mathcal D
$$
where the left side is the $\infty$-category of colimit-preserving functors [@Lur09, Cor. 15.6]. In this sense the @term:def:sphere-spectrum freely generates $\mathrm{Sp}$ as a presentable @{term:def:stable-infinity-category/stable} $\infty$-category.
:::

::: {.proof proves="thm:stabilization-universal"}

$\mathrm{Sp}=\mathrm{Sp}(\mcs_*)=\mathrm{Stab}(\mcs)$ follows directly by applying [@Lur09, Def. 8.4] to $\mcs$ and using [@Lur09, Def. 9.1]. $\mcs_*$ and $\mcs$ are inequivalent: the former has a @{term:def:preadditive/zero-object}, while the latter has distinct initial and @{term:def:initial-terminal/terminal-objects} $\varnothing$ and $*$. The trivial-fibration statement of [@Lur09, Rem. 8.5] applies only when its input $\infty$-category is already pointed.
The first @{term:def:equivalence-of-objects} is [@Lur09, Prop. 10.12] with the convention of Definition 10.1. The category of spaces is presentable, so @prop:stabilization-finite-limits gives stability and presentability of $\mathrm{Sp}$ (see also [@Lur09, Prop. 9.2(1)]). For the second @{term:def:equivalence-of-objects}, composition with $\Sigma^\infty$ gives $\operatorname{Pr}^{\mathrm L}(\mathrm{Sp},\mathcal D)\simeq\operatorname{Pr}^{\mathrm L}(\mcs,\mathcal D)$ by [@Lur09, Cor. 15.5]. [Evaluation]{.other-sense} at the @{term:def:initial-terminal/terminal} space gives an @{term:def:equivalence-of-objects} of the latter category with $\mathcal D$ by the universal property of spaces as the @{term:def:free-module/free} presentable $\infty$-category on a point [@Lur09, Cor. 15.6, proof]. The composite evaluates at $\mathbb S$.
:::

::: {.example #ex:reduced-excision-necessary title="The reduction condition is essential"}

If $\mathcal A$ is the @{term:def:terminal-category} and $\mcc=\mcs$, every functor from $\mathcal A$ carries @{term:def:pullback-square/pushouts} to @{term:def:pullback-square/pullbacks}. Without the reduction condition in @def:reduced-excisive-functor, the first @{term:def:equivalence-of-objects} of @thm:stabilization-universal would assert that $\Omega^\infty\colon\mathrm{Sp}\to\mcs$ is an @{term:def:equivalence-of-objects}. But the empty space cannot belong to its @{term:def:replete-subcategory/essential-image}, since each zeroth space admits a point.
:::

::: {.theorem #thm:derived-category-heart title="The derived $\infty$-category"}

Let $\mca$ be an @{term:def:abelian-category} with enough @{term:def:projective-module/projectives} (@def:module-subcategories).
Then $\mcd^{-}(\mca)$ is a @{term:def:stable-infinity-category/stable} $\infty$-category, the subcategories of complexes with vanishing @{term:def:homology/homology} in negative and in positive @{term:def:graded-object/degrees} determine a $t$-structure on it, and its heart is equivalent to the nerve of $\mca$ [@Lur09, Prop. 13.10].
:::

::: {.proof proves="thm:derived-category-heart"}

The three clauses are the three numbered parts of [@Lur09, Prop. 13.10]: stability, the $t$-structure given by the vanishing conditions on @{term:def:homology/homology} in negative and positive @{term:def:graded-object/degrees}, and the identification of the heart with the nerve of $\mca$.
:::

::: {.proposition #prop:perfect-derived-duality title="The duality lives on perfect complexes"}
For a ring $A$ with @{term:def:ring-with-involution/involution}, the bounded finite-projective complexes of @def:poincare-complex define the @{term:def:polarization/perfect} derived category $\operatorname{Perf}(A)$. The signed @{term:def:dualizable-object/dual} $D(C)=C^{0-*}$ gives an [exact]{.other-sense} contravariant @{term:def:equivalence-of-objects} on this category, with signed bidual @{term:def:dualizable-object/evaluation} an @{term:def:equivalence-of-objects}. This assertion is about the @{term:def:polarization/perfect} subcategory, not an involutive endofunctor of all $\mcd^{-}(A\text{-}\mathbf{Mod})$.
:::

::: {.proof proves="prop:perfect-derived-duality"}
The @{term:def:dualizable-object/dual} of a finite @{term:def:projective-module} is finite @{term:def:projective-module/projective}: exhibit it as a direct summand of a finite @{term:def:free-module} and dualize the splitting. A @{term:def:quasi-isomorphism} between bounded @{term:def:projective-module/projective} complexes is a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence} by @prop:projective-quasi-isomorphism-homotopy, and dualizing [preserves]{.other-sense} a @{term:def:chain-homotopy-equivalence} inverse. Thus this chain @{term:def:n-dual-complex/dual} descends to the @{term:def:polarization/perfect} derived category. Its bidual @{term:def:dualizable-object/evaluation} is an @{term:def:isomorphism-of-objects/isomorphism} degreewise by @def:ring-with-involution; the sign $(-1)^r$ in @{term:def:graded-object/degree} $r$ makes it commute with the double-dual differential. Duality takes @{term:def:mapping-cone/cone} triangles to the reversed @{term:def:mapping-cone/cone} triangles, with the usual shifts, so is [exact]{.other-sense} as a functor to the opposite @{term:def:stable-infinity-category/stable} category.

The unrestricted assertions fail [even]{.other-sense} over $\ZZ$. The [ordinary]{.other-sense} @{term:def:dualizable-object/dual} of $\ZZ/2$ is zero, whereas dualizing its two-term @{term:def:resolution/free-resolution} gives nonzero $\operatorname{Ext}^1_{\ZZ}(\ZZ/2,\ZZ)=\ZZ/2$. Hence termwise duality does not preserve arbitrary @{term:def:quasi-isomorphism/quasi-isomorphisms}. [Even]{.other-sense} derived duality changes boundedness: in cohomological grading let $C^i=\ZZ$ for all $i\leq0$, zero for $i>0$, and all differentials zero. It is bounded above and @{term:def:projective-module/projective}, so its derived @{term:def:n-dual-complex/dual} is [represented]{.other-sense} by its [ordinary]{.other-sense} Hom complex, with $\ZZ$ in every @{term:def:graded-object/degree} $i\geq0$. That is not bounded above.
:::

## Ring spectra and trace invariants {#sec-ring-spectra-trace}

::: {.definition #def:ring-spectrum title="Ring spectra and their modules" defines="$B$-algebra; module spectrum; a-e|$A^{e}$; enveloping-b--algebra|enveloping $B$-algebra"}

Let $B$ be a @{term:def:operation-axioms/commutative} $S$-algebra.
A @{term:def:ring-spectrum} is a @{term:def:semigroup-monoid/monoid} in the @{term:def:braided-symmetric/symmetric-monoidal-category} of $B$-modules under $\wedge_B$, and a @{term:def:ring-spectrum/module-spectrum} over it is a module for that @{term:def:monoid-object/monoid} (see [@EKMM07, Def. VII.1.1]).
The @{term:def:ring-spectrum/enveloping-b--algebra} of a $B$-algebra $A$ is $A^{e}=A\wedge_B A^{\opop}$.
:::

::: {.definition #def:thh title="Topological Hochschild homology" defines="topological Hochschild homology; thh-b-a|$THH^{B}(A; m|M)$"}

For a $B$-algebra $A$ and an $(A,A)$-bimodule $M$, the @{term:def:thh} of $A$ with coefficients in $M$ is the derived smash product
$$
THH^{B}(A;M)=M\wedge_{A^{e}}A
$$
[@EKMM07, Def. IX.1.1].
When $B$ is a discrete @{term:def:operation-axioms/commutative} ring and $A$ is a $B$-algebra that is [flat]{.other-sense} as a $B$-module, $\pi_n THH^{B}(A;M)\cong HH^{B}_n(A;M)$ [@EKMM07, Thm. IX.1.7].
For the [regular]{.other-sense} coefficient write $THH^B(A)=THH^B(A;A)$. Its [cyclic]{.other-sense} bar construction gives the usual $S^1$-action [@EKMM07, §IX.2 and Remark IX.3.9]. Arbitrary bimodule coefficients give a simplicial bar construction, without a coefficient-natural extension of this [cyclic]{.other-sense} action. Additional [cyclic]{.other-sense} coefficient structure, if supplied, is part of a different functor.
:::

::: {.proposition #prop:thh-coefficients-no-natural-circle title="The usual circle action is not natural in all coefficient maps"}
There is no circle action on $M\mapsto THH^{Hk}(HD;HM)$, natural in all $D$-bimodule maps, agreeing with the usual action at $M=D$, for $k=\mathbb Q$ and $D=k[t]$.
:::

::: {.proof proves="prop:thh-coefficients-no-natural-circle"}
The [flat]{.other-sense} discrete [comparison]{.other-sense} [@EKMM07, Theorem IX.1.7] identifies the @{term:def:homotopy-groups/homotopy-groups} with $HH_*^k(D;M)$. The circle's degree-one operator at the [regular]{.other-sense} coefficient is Connes' operator
$B:HH_0(D)=D\to HH_1(D)=\Omega^1_{D/k}$, $a\mapsto da$, up to the sign from the choice of generator of $H_1(S^1)$ (Loday, *[Cyclic]{.other-sense} [Homology]{.other-sense}*, second edition, Propositions 2.3.3–2.3.4). In normalized Hochschild chains this is [represented]{.other-sense} by $1\otimes a$, which maps to $da$; in particular $B(1)=0$ and $B(t)=\pm dt\ne0$. Multiplication by $t$ is a bimodule endomorphism of the [regular]{.other-sense} coefficient. On $HH_0$ and $HH_1$ its induced map multiplies by $t$, since it acts on the coefficient factor of the @{term:def:chain-complexes}. Naturality would imply $B(t)=tB(1)=0$, a contradiction. The usual action is functorial in algebra maps, not in arbitrary endomorphisms of the coefficient bimodule.
:::

Algebraic $K$-theory of a ring and of an [exact]{.other-sense} category, and the @{term:def:group/groups} $K_n(A)=\pi_nK(A)$, are those of [@Wei13].

## Stabilization, tensor-invertible forms, and algebraic boundaries {#sec-open-statements}

::: {#prop:stable-infinity-category-of-lattices .proposition title="The literal stabilization equation"}
Let $R$ be a Dedekind [domain]{.other-sense} with $4\cdot1_R\ne0$ and let $S=F_{H(R)}$ on $\mathbf{Lat}_R^\simeq$. There exists a functor $\iota$ to the @{term:def:core/core} of a @{term:def:stable-infinity-category/stable} infinity-category with $\iota S\simeq\Sigma\iota$. This equation alone requires no retention of @{term:def:lattice/lattices} or isometries. Such a functor cannot be @{term:def:faithful-functor/fully-faithful} on the unstabilized @{term:def:lattice/lattice} groupoid.
:::

::: {.proof proves="prop:stable-infinity-category-of-lattices"}
The @{term:def:diagram/constant-functor} at a @{term:def:preadditive/zero-object} satisfies the equation, since suspension @{term:def:preserve-reflect-create/preserves} zero. If $\iota$ were @{term:def:faithful-functor/fully-faithful}, invertibility of suspension would make $S$ @{term:def:faithful-functor/fully-faithful}: identify the mapping spaces using $\iota$, suspension, and $\iota S\simeq\Sigma\iota$. But $S$ sends the zero @{term:def:lattice/lattice}, whose @{term:def:endomorphism-monoid/automorphism-group} is trivial, to $H(R)$, which has the nonidentity isometry $-\id$. The assumption on $R$ ensures $2\cdot1_R\ne0$.
:::

::: {#prop:invertible-lattice-nonzero-witt-class .proposition title="Tensor-invertible lattices with nonzero Witt class"}
Tensor product of @{term:def:form-axioms/symmetric-forms} gives a @{term:def:braided-symmetric/symmetric} monoidal structure on [symmetric]{.other-sense} integral @{term:def:lattice/lattices} over a Dedekind [domain]{.other-sense} $R$, with unit $\langle1\rangle$. Its @{term:def:equivalence-of-categories/invertible} objects are exactly the rank-one @{term:def:projective-module/projective-modules} $P$ with a @{term:def:pairing-adjoints/perfect-pairing} $P\otimes_RP\xrightarrow{\sim}R$. Every such form has nonzero @{term:def:witt-class} and is its own tensor inverse. Over $\ZZ$, $\langle-1\rangle$ is an @{term:def:equivalence-of-categories/invertible} object not isometric to the unit.
:::

::: {.proof proves="prop:invertible-lattice-nonzero-witt-class"}
@{term:def:form-tensor/initial-tensor-product-of-forms} is @def:form-tensor; the module associator, unitors and symmetry preserve its product pairing. If $(P,b)\otimes(Q,c)\cong\langle1\rangle$, extension to the fraction field forces both @{term:def:rank-of-free-module/ranks} to equal one. At each [maximal]{.other-sense} ideal the two Gram entries multiply to a unit, so each pairing is @{term:def:polarization/perfect}. Conversely a @{term:def:polarization/perfect} line pairing $\alpha:P^{\otimes2}\simeq R$ is an isometry from its tensor square to $\langle1\rangle$: in a local generator with Gram entry $a$, the tensor-square Gram entry is $a^2$ and $\alpha(e\otimes e)=a$. This equality is local and hence global.

@{term:def:rank-of-free-module/initial-rank} modulo two descends to the Witt quotient, since a @{term:def:lagrangian/metabolic} @{term:def:polarization/perfect} form has twice the @{term:def:rank-of-free-module/rank} of its @{term:def:lagrangian/lagrangian} after passage to the fraction field. A rank-one form therefore has nonzero @{term:def:witt-class}. Over $\ZZ$, the form $\langle-1\rangle$ squares to $\langle1\rangle$ and is not isometric to it because changing an integral generator changes the Gram entry by a unit square.

Equivalently, the @{term:def:polarization/perfect} lines are pairs $(P,\alpha:P^{\otimes2}\simeq R)$, classified by $H^1_{\mathrm{fppf}}(\operatorname{Spec}R,\mu_2)$; the fppf Kummer sequence gives
$$
1\longrightarrow R^\times/(R^\times)^2
\longrightarrow\operatorname{Pic}_{\otimes}(\mathbf{Lat}_R)
\longrightarrow\operatorname{Pic}(R)[2]\longrightarrow1.
$$
Here $\operatorname{Pic}_{\otimes}$ means tensor-invertible isometry classes. This is the classification in the Stacks Project, Lemmas 59.28.3 and 59.28.5 [@stacks-03PK], and does not require $2$ @{term:def:equivalence-of-categories/invertible} in $R$.
:::

Tensoring by a @{term:def:polarization/perfect} line acts multiplicatively on the Witt ring; over $\ZZ$, tensoring by $\langle-1\rangle$ negates the @{term:def:signature}. It sends zero to zero and is not additive translation by a nonzero @{term:def:witt-class}.

::: {#rmk:discriminant-through-poincare-complexes .remark title="The discriminant-boundary factorization"}
On @{term:def:even-bilinear-form/even} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattices} and their isometries, the full discriminant quadratic-form functor factors through the [ordinary]{.other-sense} quadratic Poincare homotopy groupoid by @prop:even-discriminant-algebraic-boundary, with the coefficients and @{term:def:cells/morphisms} specified there. On @{term:def:odd-lattice/odd} @{term:def:form-axioms/symmetric} @{term:def:lattice/lattices} the [canonical]{.other-sense} invariant is the bilinear linking form; @prop:odd-discriminant-refinement-obstruction disproves an isometry-natural choice of @{term:def:epsilon-symmetric-form/nonsingular} quadratic refinement. A @{term:def:lattice/lattice} with a chosen @{term:def:characteristic-vector/characteristic} class includes additional data. The nonsymmetric descent obstruction is separate: a self-pairing on one @{term:def:dualizable-object/dual} quotient cannot be assumed to exist on arbitrary nonsymmetric forms. A lift retaining higher quadratic @{term:def:cells/morphism} coherences is a further question.
:::

::: {.proposition #prop:even-discriminant-algebraic-boundary title="The discriminant of an even lattice is its algebraic boundary"}
Let $\mathcal E$ be the groupoid of finite-rank @{term:def:free-module/free} abelian @{term:def:group/groups} $L$ with @{term:def:even-bilinear-form/even} @{term:def:form-axioms/symmetric} integral [Gram form]{.other-sense} $B$ of nonzero determinant, and integral isometries. Its full discriminant-form functor factors as
$$
\mathcal E\xrightarrow{\partial}
\mathcal P_{\QQ\text{-acyclic}}^{-1,+}(\ZZ)
\xrightarrow{\mathrm{link}}\mathcal Q_{\mathrm{fin}}^\simeq.
$$
Here $\mathcal P$ is the following [ordinary]{.other-sense} homotopy groupoid. Its objects are rationally acyclic two-term boundary complexes $K$ of finite @{term:def:free-module/free} abelian @{term:def:group/groups} in @{term:def:graded-object/degrees} $0,-1$, equipped with a Poincare quadratic class $\eta\in Q_{-1}(K,+1)$. A @{term:def:cells/morphism} is a chain-homotopy class $[f]$ of @{term:def:chain-homotopy-equivalence/chain-equivalences} for which $f_\%\eta=\eta'$. The maps on $Q$-groups are invariant under @{term:def:chain-homotopy-equivalence} (see [@Ran98, Definition 20.2 and the following discussion, printed pp. 209--211]), so composition is well defined; a chain-homotopy inverse also [preserves]{.other-sense} the class.

The full quadratic class, [represented]{.other-sense} by a cycle with all its quadratic components as in @def:poincare-complex, is retained. @{term:def:cells/initial-morphism} cochains witnessing equality of two such classes are not additional @{term:def:cells/morphism} data in this groupoid. In particular this statement does not assert a lift to the full infinity-core retaining those cochains and their higher homotopies, or to the groupoid of homotopy classes of Ranicki's pairs $(f,\chi)$ from Definition 20.4. The specified [ordinary]{.other-sense} factorization retains the full finite quadratic linking form and all its isometries, rather than passing to @{term:def:witt-class/witt-classes}.
:::

::: {.proof proves="prop:even-discriminant-algebraic-boundary"}
The intrinsic quadratic function is $x\mapsto B(x,x)/2\in\ZZ$. In Ranicki's form convention it determines the unique class
$$
[\psi]\in\operatorname{Hom}(L,L^*)/
\{\chi-\chi^*:\chi\in\operatorname{Hom}(L,L^*)\},
\qquad \psi+\psi^*=B.
$$
Existence follows by writing half the diagonal and one triangular half of the off-diagonal of $B$; uniqueness follows because every @{term:def:skew-symmetric-form/skew-symmetric} integral matrix is $\chi-\chi^*$. The class, unlike such a triangular representative, is @{term:def:based-module} independent. See [@Ran98, Definition 20.1, printed p. 208].

Put $K=(L\xrightarrow{B}L^*)$ in @{term:def:graded-object/degrees} $0,-1$. In the quadratic chain model $W\otimes_{\ZZ[C_2]}(K\otimes K)$ of [@Ran98, Definition 20.2], a representative of its boundary class has $\Psi_0:L=K^{-1}\to K_0=L$ equal to the identity, its other component of [index]{.other-sense} zero equal to zero, and $\Psi_1:L\to L^*$ equal to $-\psi$; the higher components vanish. The cycle equation is $B-\psi-\psi^*=0$. Its symmetrized index-zero duality is the identity on both terms, so it is Poincare. Since $B$ is rationally @{term:def:equivalence-of-categories/invertible}, $K$ is rationally acyclic, and its only @{term:def:homology/homology} is the finite @{term:def:group/group} $\operatorname{coker}B$.

Replacing $\psi$ by $\psi+\chi-\chi^*$ changes this quadratic cycle by a boundary: take the degree-zero quadratic chain whose only nonzero component is the index-two map $-\chi:L\to L^*$. In the displayed quadratic chain model the differential on that component is $-\chi+\chi^*$, because interchange of the two degree-$(-1)$ factors has a minus sign. Thus the class $\eta_B=[\Psi]\in Q_{-1}(K,+1)$ is independent of every triangular or @{term:def:based-module} choice. For an integral isometry $f:L\to L'$, the [canonical]{.other-sense} chain @{term:def:isomorphism-of-objects/isomorphism} is $(f,(f^{-1})^*)$. It [preserves]{.other-sense} $\Psi_0$, and its transported representative of $\psi$ differs from $\psi'$ by $\chi-\chi^*$; the same calculation gives $f_\%\eta_B=\eta_{B'}$. These @{term:def:chain-complexes/chain-maps} compose strictly. Consequently $B\mapsto(K,\eta_B)$ and $f\mapsto[(f,(f^{-1})^*)]$ define the asserted functor to the explicitly specified groupoid, without selecting any @{term:def:cells/morphism} coherence $\chi$.

This is the algebraic boundary construction in [@Ran98, Proposition 20.21 and Definition 20.22, printed pp. 219--220]. Its linking identification is given by [@COP25, Definitions 7.24--7.25, 7.29 and 7.38, Proposition 7.41].

Identify $\operatorname{coker}B$ with $L^\#/L$ by $[x]\mapsto[B^{-1}x]$. In @{term:def:dualizable-object/dual} coordinates the output is
$$
b([x],[y])=x^{\mathsf T}B^{-1}y\bmod\ZZ,\qquad
\nu([x])=\tfrac12x^{\mathsf T}B^{-1}x\bmod\ZZ .
$$
The quadratic refinement in the @{term:def:lattice/lattice} convention is $q=2\nu\in\QQ/2\ZZ$, where doubling is the @{term:def:isomorphism-of-objects/isomorphism} $\QQ/\ZZ\to\QQ/2\ZZ$. Replacing $x$ by $x+Bz$ changes $q$ by $2z^{\mathsf T}x+z^{\mathsf T}Bz\in2\ZZ$. If $b([x],-)=0$, then $B^{-1}x\in L$, so the finite pairing is @{term:def:polarization/perfect}. For an isometry $f:L\to L'$, the maps on the two terms are $f$ and $(f^{-1})^*$; the identity $B'f=(f^{-1})^*B$ proves that the induced linking isometry is the usual discriminant action. These maps preserve composition and @{term:def:orthogonal-sum}.

The boundary object is essential. Rationalization already identifies $\langle2\rangle$ and $\langle8\rangle$, whereas their @{term:def:metric-dual/discriminant-groups} have orders two and eight. Nor is the functor defined on arbitrary isometric embeddings: the @{term:def:primitive-embedding/primitive} inclusion $\langle2\rangle\to U$, $v\mapsto e+f$, sends $v/2$ outside $U^\#=U$.
:::

::: {.proposition #prop:odd-discriminant-refinement-obstruction title="No natural quadratic refinement on the odd domain"}
There is no assignment to every @{term:def:odd-lattice/odd} @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice} $L$ of a function $Q_L:A_L\to\QQ/\ZZ$ with polar form $b_L$ which is preserved by every @{term:def:lattice/lattice} isometry.
:::

::: {.proof proves="prop:odd-discriminant-refinement-obstruction"}
Take $L=\langle1\rangle\perp U(2)\perp U(2)$, with unit vector $e_0$, @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} $e_i,f_i$, and $(e_i,f_i)=2$. The discriminant is $(\ZZ/2)^4$. Put $a=[e_1/2]$, $c=[e_2/2]$; they are independent and $b(a,c)=0$.

For $u=e_1,e_2,e_1+e_2$ the vector $r=2e_0+u$ has square four and pairs evenly with $L$. Thus $s_r(v)=v-(v,r)r/2$ is an integral @{term:def:reflection-in-a-vector/reflection}. Its discriminant action is $x\mapsto x+B(x,t)t$, where $t=[u/2]$ and $B$ identifies the values $0,1/2$ of $b$ with $\mathbf F_2$. Choose $x$ with $B(x,t)=1$. Invariance under this @{term:def:reflection-in-a-vector/reflection} forces $Q_L(t)=1/2$. Applied to $a,c,a+c$, this contradicts
$Q_L(a+c)=Q_L(a)+Q_L(c)+b(a,c)=0$.

The [canonical]{.other-sense} replacement is the entire characteristic-refinement torsor. For
$$
C(L)=\{w\in L^\#:(w,z)\equiv z^2\pmod{2\ZZ}\ \text{for all }z\in L\},
$$
put $Q_w([x])=(x^2-(w,x))/2\bmod\ZZ$. The @{term:def:characteristic-vector/characteristic} condition makes this independent of the representative of $[x]$; its polar form is $b_L$. The difference for $w$ and $w+2v$ is $-b_L([v],-)$. Since the pairing is @{term:def:polarization/perfect},
$C(L)/2L\to\operatorname{Quad}(b_L)$ is an affine bijection, equivariant for isometries. This is [@DM05, Theorem 2.10 and Corollary 2.11]. A chosen @{term:def:characteristic-vector/characteristic} class is additional data; the proof above rules out forgetting that choice while retaining a single refinement functorially.
:::

::: {.proposition #prop:stable-realization-of-hyperbolic-localization title="The stabilized lattice core is not a full stable core"}
For $R=\ZZ$, the sequential homotopy @{term:def:limit/colimit} of @{term:def:lattice/lattice} isometry groupoids under $L\mapsto L\perp U$ does not embed as a full sub-groupoid of the @{term:def:core/core} of any @{term:def:stable-infinity-category/stable} infinity-category. This already fails on @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} @{term:def:lattice/lattices} and does not require compatibility with suspension.
:::

::: {.proof proves="prop:stable-realization-of-hyperbolic-localization"}
The @{term:def:mapping-spaces/homotopy-category} of a @{term:def:stable-infinity-category/stable} infinity-category is additive [@Lur09, Lemma 3.6]. Hence the components of the self-equivalence space of an object are $E^\times$ for the ring $E$ of its endomorphisms in the @{term:def:mapping-spaces/homotopy-category}. A nontrivial centerless such @{term:def:group/group} forces $\operatorname{char}E=2$, because the central unit $-1$ must be $1$. For any subset $T\subset E^\times$, its @{term:def:group/group} centralizer is the unit @{term:def:group/group} of the unital subring $E_T$ commuting with $T$.

A characteristic-two unital ring containing a unit $c$ of order five must have a unit of order three: its unital subring $\mathbf F_2[c]$ is a quotient of
$\mathbf F_2[t]/(t^5-1)=\mathbf F_2\times\mathbf F_{16}$, and $c\ne1$ forces the $\mathbf F_{16}$ factor to survive. Its multiplicative @{term:def:group/group} contains an element of order fifteen.

Now take the positive @{term:def:even-lattice/even} root @{term:def:lattice/lattice}
$A_4=\{(x_0,\ldots,x_4)\in\ZZ^5:\sum x_i=0\}$.
Its @{term:def:endomorphism-monoid/automorphism-group} in the sequential @{term:def:limit/colimit} is
$$
G=\varinjlim_n\Orth(A_4\perp U^{\perp n}),\qquad g\longmapsto g\perp1.
$$
Filtered @{term:def:limit/colimits} of spaces commute with finite limits, hence with @{term:def:based-loop/based-loop} spaces ([Kerodon, Theorem 9.1.5.1](https://kerodon.net/tag/05XR)); the inclusions here are @{term:def:injective-map/injective}. Realize $G$ on $A_4\perp\bigperp_{i\ge1}U_i$, with each element fixing a tail. Let $K$ be the analogous stabilized @{term:def:lattice-isometries} of the @{term:def:hyperbolic-plane/hyperbolic} complement, acting trivially on $A_4$.

Both $G$ and $K$ are centerless. For a central element, exchange the finitely many planes on which it is supported with disjoint tail planes. Centrality forces it to fix the entire @{term:def:hyperbolic-plane/hyperbolic} complement. For $G$, its remaining restriction to $A_4$ must commute with every integral transvection
$$
t_a(e)=e,\qquad t_a(f)=f+a-\frac{a^2}{2}e,\qquad
t_a(x)=x-(a,x)e\quad(x,a\in A_4).
$$
These preserve pairings and have inverse $t_{-a}$. Evaluating commutation at $f$ forces it to fix every $a\in A_4$. For $K$ the disjoint-support argument already gives identity.

The sublattice fixed by $K$ is precisely $A_4$, since sign change on each individual $U_i$ belongs to $K$. Thus an element centralizing $K$ @{term:def:group-orbit/preserves} $A_4$ and its complement, and on the latter lies in $Z(K)=1$. Therefore $C_G(K)=\Orth(A_4)$.

Let $c$ cyclically permute the five coordinates of $A_4$. The @{term:def:group/group} $C_{\Orth(A_4)}(c)$ contains an element of order five and no element of order three. Indeed it acts freely on the twenty roots $e_i-e_j$: the five translates of any one root under $c$ span $A_4\otimes\QQ$, as they are the @{term:def:free-category/edges} of a connected five-cycle. An element centralizing $c$ and fixing one root therefore fixes a rational @{term:def:based-module}. Its centralizer order consequently divides twenty.

If $G=E^\times$ for an object in a @{term:def:stable-infinity-category/stable} category, $E$ has @{term:def:characteristic-of-field/characteristic} two, and the subring centralizing $K\cup\{c\}$ would have unit @{term:def:group/group} $C_{\Orth(A_4)}(c)$. That @{term:def:group/group} contains an element of order five and none of order three, contradicting the ring calculation. A full @{term:def:core/core} embedding is therefore impossible.
:::
