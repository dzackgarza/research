# Monoidal structure and internal algebraic objects {#sec-monoidal}

## Monoidal, braided, and symmetric structures {#sec-monoidal-categories}

::: {.definition #def:monoidal-category title="Monoidal categories" defines="monoidal category; strict monoidal category; strict"}

A @{term:def:monoidal-category} is a tuple $\langle B,\otimes,e,\alpha,\lambda,\varrho\rangle$ consisting of a category $B$, a bifunctor $\tensor\colon B\times B\to B$, an object $e\in B$, and natural @{term:def:isomorphism-of-objects/isomorphisms}
$$
\alpha_{a,b,c}\colon a\tensor(b\tensor c)\;\cong\;(a\tensor b)\tensor c,
\qquad
\lambda_a\colon e\tensor a\;\cong\;a,
\qquad
\varrho_a\colon a\tensor e\;\cong\;a,
$$
such that the pentagon diagram in $\alpha$ @{term:def:commutative-diagram/commutes} for all $a,b,c,d$, the triangle
$$
(\varrho_a\tensor 1_c)\circ\alpha_{a,e,c}
=1_a\tensor\lambda_c
\colon a\tensor(e\tensor c)\too a\tensor c
$$
@{term:def:commutative-diagram/commutes} for all $a,c$, and $\lambda_e=\varrho_e$.
The category is @{term:def:monoidal-category/strict} when $\tensor$ is @{term:def:operation-axioms} and unital on the nose and $\alpha,\lambda,\varrho$ are identities [@Mac98, §VII.1].
:::

::: {.theorem #thm:coherence title="Coherence"}

In a @{term:def:monoidal-category}, every diagram built from instances of $\alpha$, $\lambda$, $\varrho$, identities, and $\tensor$ @{term:def:commutative-diagram/commutes}; equivalently, every @{term:def:monoidal-category} is monoidally equivalent to a @{term:def:monoidal-category/strict} one [@Mac98, §VII.2].
:::

::: {.proof}

This is [@Mac98, §VII.2].
:::

By @thm:coherence, write $a_1\tensor\cdots\tensor a_n$ without parentheses.

::: {.example #ex:cartesian-monoidal title="Cartesian and cocartesian structures"}

Let $B$ have finite products. Choose a product $a\times b$ for each pair of objects and a @{term:def:initial-terminal} $e$. For @{term:def:cells/morphisms} $f\colon a\to a'$ and $g\colon b\to b'$, define
$$
f\times g=\langle f\pi_1,g\pi_2\rangle\colon a\times b\longrightarrow a'\times b',
$$
where $\pi_1,\pi_2$ denote the projections of the product in their @{term:def:codomain-of-a-map/domain}. Uniqueness in the product universal property gives
$(f'\times g')(f\times g)=(f'f)\times(g'g)$ and $1_a\times1_b=1_{a\times b}$, so these assignments define a bifunctor.

The unit is $e$, and the constraint maps are
$$
\alpha_{a,b,c}
=\langle\langle\pi_1,\pi_1\pi_2\rangle,\pi_2\pi_2\rangle
\colon a\times(b\times c)\longrightarrow(a\times b)\times c,
\qquad
\lambda_a=\pi_2,\qquad\varrho_a=\pi_1.
$$
Their inverses are the corresponding product maps; for example
$\lambda_a^{-1}=\langle !_a,1_a\rangle$ and
$\varrho_a^{-1}=\langle1_a,!_a\rangle$.
Naturality and the pentagon identity follow because the two composites have the same projection to every factor. The two sides of the triangle project to $a$ and $c$ in the same way, and $\lambda_e=\varrho_e$ because $e$ is @{term:def:initial-terminal/terminal}. This is the *cartesian* monoidal structure.

Applying the construction to $B^{\opop}$ gives the *cocartesian* monoidal structure when $B$ has finite coproducts [@Mac98, §VII.1].
For a @{term:def:operation-axioms/commutative} ring $R$, tensor product and direct sum give the monoidal structures $(R\text{-}\mathbf{Mod},\tensor_R,R)$ and $(R\text{-}\mathbf{Mod},\oplus,0)$. If $R\neq0$, these have nonisomorphic unit objects and hence are different structures.
:::

::: {.definition #def:braided-symmetric title="Braided and symmetric structures" defines="braiding; symmetric monoidal category; symmetric"}

A @{term:def:braided-symmetric} on a @{term:def:monoidal-category} is a natural @{term:def:isomorphism-of-objects/isomorphism} $\gamma_{a,b}\colon a\tensor b\cong b\tensor a$ satisfying the two hexagon conditions relating $\gamma$ to $\alpha$.
A @{term:def:monoidal-category} is @{term:def:braided-symmetric/symmetric} when it is equipped with a @{term:def:braided-symmetric} satisfying
$$
\gamma_{a,b}\circ\gamma_{b,a}=1,
\qquad
\varrho_b=\lambda_b\circ\gamma_{b,e},
$$
together with the hexagon [@Mac98, §VII.7 and §XI.1].
Two composites of $\alpha,\lambda,\varrho,\gamma$, their inverses and tensor products agree when they have the same @{term:def:globular-boundary} and @{term:def:globular-boundary/target} and induce the same permutation of the labelled factor occurrences [@Mac98, §XI.1]. Repeated occurrences of one object retain separate labels in this condition.
A cartesian or cocartesian monoidal structure is @{term:def:braided-symmetric/symmetric}, with $\gamma$ the @{term:def:isomorphism-of-objects/isomorphism} commuting with the projections or injections.
:::

::: {.definition #def:closed-monoidal title="Closed structure and internal hom" defines="closed monoidal category; internal hom; dual object; internal-hom-ce95993|internal Hom; closed"}

A @{term:def:monoidal-category} $V$ is @{term:def:closed-monoidal/closed} when it is @{term:def:braided-symmetric/symmetric} and each functor $-\tensor b\colon V\to V$ has a specified @{term:def:adjunction/right-adjoint} $[b,-]\colon V\to V$,
$$
\adj{V}{V}{-\tensor b}{[b,-]},
\qquad
-\tensor b\dashv[b,-],
$$
so that there are bijections
$$
\Hom_V(a\tensor b,\,c)\;\cong\;\Hom_V(a,\,[b,c]),
$$
natural in $a$ and $c$.
The value $[b,c]$ is the @{term:def:closed-monoidal/internal-hom}. For a @{term:def:operation-axioms/commutative} ring $R$, $(R\text{-}\mathbf{Mod},\tensor_R,R)$ is @{term:def:closed-subset/closed} with $[B,A]=\Hom_R(B,A)$, and $\mathbf{Set}$ and $\mathbf{Cat}$ are @{term:def:closed-subset/closed} for their cartesian structures [@Mac98, §VII.7].
The @{term:def:closed-monoidal/dual-object} of $a$ in a @{term:def:closed-monoidal} is $[a,e]$. The [canonical]{.other-sense} @{term:def:cells/morphism} $a\to[[a,e],e]$ need not be an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.definition #def:dualizable-object title="Dualizable objects" defines="dualizable; coevaluation; evaluation; initial-evaluation|Evaluation; dual; duals; evaluation map; initial-dual|Dual"}

Let $\langle V,\tensor,e\rangle$ be a @{term:def:braided-symmetric/symmetric-monoidal-category}, with $\alpha,\lambda,\varrho$ suppressed from the notation by @thm:coherence.
An object $a\in V$ is @{term:def:dualizable-object} when there exist an object $a^\vee$, the @{term:def:dualizable-object/dual} of $a$, and @{term:def:cells/morphisms}
$$
\operatorname{coev}_a\colon e\too a\tensor a^\vee,
\qquad
\operatorname{ev}_a\colon a^\vee\tensor a\too e,
$$
the @{term:def:dualizable-object/coevaluation} and the @{term:def:dualizable-object/evaluation}, satisfying the two triangle identities
$$
(1_a\tensor\operatorname{ev}_a)\circ(\operatorname{coev}_a\tensor 1_a)=1_a,
\qquad
(\operatorname{ev}_a\tensor 1_{a^\vee})\circ(1_{a^\vee}\tensor\operatorname{coev}_a)=1_{a^\vee}
$$
[@PS14, Def. 2.1].
:::

::: {.proposition #prop:projective-dualizable title="Finitely generated projective modules are dualizable"}

Let $R$ be a @{term:def:operation-axioms/commutative} ring, let $A$ be a @{term:def:finitely-generated-projective-module} $R$-module, and put $A^\vee\definedas\Hom_R(A,R)$.
Then $A$ is @{term:def:dualizable-object} in $(R\text{-}\mathbf{Mod},\tensor_R,R)$ with @{term:def:dualizable-object/dual} $A^\vee$ and @{term:def:dualizable-object/evaluation} $\operatorname{ev}_A(f\tensor a)=f(a)$.
The biduality @{term:def:cells/morphism}
$$
\varepsilon_A\colon A\too A^{\vee\vee},
\qquad
\varepsilon_A(a)(f)=f(a),
$$
is an @{term:def:isomorphism-of-objects/isomorphism} by [@Lam99, (2.9) and (2.11)].
:::

::: {.proof}

By the @{term:def:dualizable-object/dual} @{term:def:based-module} lemma for a @{term:def:finitely-generated-projective-module} module [@Lam99, (2.9) and (2.11)], there are $a_1,\dots,a_n\in A$ and $f_1,\dots,f_n\in A^\vee$ with
$$
a=\sum_{i=1}^n a_i\,f_i(a)
\qquad\text{for all }a\in A.
$$
Define $\operatorname{coev}_A\colon R\too A\tensor_RA^\vee$ by $1\mapsto\sum_i a_i\tensor f_i$.

For $f\in A^\vee$ and $a\in A$, applying $f$ to the displayed equation gives $f(a)=\sum_i f(a_i)f_i(a)$, so
$$
f=\sum_{i=1}^n f(a_i)\,f_i .
$$

The first triangle identity sends $a$ to $\sum_i a_i\tensor f_i\tensor a$ and then to $\sum_i a_if_i(a)=a$.
The second sends $f$ to $\sum_i f\tensor a_i\tensor f_i$ and then to $\sum_i f(a_i)f_i=f$.
Thus $(A^\vee,\operatorname{coev}_A,\operatorname{ev}_A)$ exhibits $A$ as @{term:def:dualizable-object}.

If $\varepsilon_A(a)=0$, then $f_i(a)=0$ for every $i$, so $a=\sum_i a_if_i(a)=0$.
Given $\varphi\in A^{\vee\vee}$, put $a\definedas\sum_i a_i\,\varphi(f_i)$.
For every $f\in A^\vee$,
$$
\varepsilon_A(a)(f)=\sum_{i=1}^n f(a_i)\,\varphi(f_i)=\varphi\qty{\sum_{i=1}^n f(a_i)f_i}=\varphi(f),
$$
so $\varepsilon_A(a)=\varphi$.
Hence the $R$-linear map $\varepsilon_A$ is bijective, and so an @{term:def:isomorphism-of-objects/isomorphism}.
:::

## Internal algebraic objects {#sec-internal-objects}

::: {.definition #def:monoid-object title="Monoid objects" defines="monoid in a monoidal category; monoid; monoids"}

A @{term:def:monoid-object} $\langle B,\otimes,e\rangle$ is a triple $\langle c,\mu,\eta\rangle$ consisting of an object $c\in B$ and @{term:def:cells/morphisms}
$$
\mu\colon c\tensor c\too c,
\qquad
\eta\colon e\too c,
$$
such that the associativity diagram
$$
\mu\circ(\mu\tensor 1)\circ\alpha_{c,c,c}=\mu\circ(1\tensor\mu)
\colon c\tensor(c\tensor c)\too c
$$
and the two unit diagrams
$$
\mu\circ(\eta\tensor 1)=\lambda_c\colon e\tensor c\to c,
\qquad
\mu\circ(1\tensor\eta)=\varrho_c\colon c\tensor e\to c
$$
commute.
A @{term:def:cells/morphism} of @{term:def:semigroup-monoid/monoids} is a @{term:def:cells/morphism} of $B$ commuting with $\mu$ and $\eta$ [@Mac98, §VII.3].
:::

::: {.example #ex:monoid-object-instances title="Instances"}

A @{term:def:monoid-object/monoid} in $(\mathbf{Set},\times,1)$ is a @{term:def:semigroup-monoid/monoid} in the sense of @def:semigroup-monoid, the two unit laws for $\eta$ becoming the unit laws for the element $\eta(*)$.

For a @{term:def:operation-axioms/commutative} ring $R$, a @{term:def:monoid-object/monoid} in $(R\text{-}\mathbf{Mod},\tensor_R,R)$ is an @{term:def:operation-axioms} unital $R$-algebra.
A @{term:def:monoid-object/monoid} in the @{term:def:monoidal-category/strict-monoidal-category} of endofunctors of a category, with $\tensor$ composition, is a monad [@Mac98, §VII.3 and §VI.1].
:::

::: {.definition #def:group-object title="Group objects" defines="group object; group; groups; Group objects; group-objects-2|group objects; initial-group|Group"}

Let $\mcc$ have finite products and a @{term:def:initial-terminal} $1$.
A @{term:def:group-object} of $\mcc$ is a @{term:def:semigroup-monoid/monoid} $\langle c,\mu,\eta\rangle$ for the cartesian structure together with a @{term:def:cells/morphism} $\zeta\colon c\to c$ such that
$$
\mu\circ(1\times\zeta)\circ\delta=\eta\circ{!}_c
\qquad\text{and}\qquad
\mu\circ(\zeta\times 1)\circ\delta=\eta\circ{!}_c,
$$
where $\delta\colon c\to c\times c$ is the diagonal (@def:diagonal-morphism) and $!_c\colon c\to 1$ [@Mac98, §III.6].
:::

::: {.remark #rmk:group-objects-of-set-top-man title="Classical, topological and Lie groups"}

@{term:def:group-object/group-objects} of $\mathbf{Set}$, of $\mathbf{Top}$, and of the category of @{term:def:smooth-manifold/smooth-manifolds} are @{term:def:group/classical-groups}, topological @{term:def:group/groups}, and Lie @{term:def:real-lie-group/groups}; in particular $\mathbf{Grp}=\operatorname{Grp}(\mathbf{Set})$.
:::

The inverse axiom uses the diagonal, which the cartesian structure supplies; @{term:def:group-object/group-objects-2} are therefore defined for a cartesian monoidal structure, while @{term:def:monoid-object/monoid} objects need only the data of @def:monoidal-category.

## The Grothendieck group of a monoidal structure {#sec-k0}

::: {.construction #cons:monoidal-localization title="Quillen's symmetric monoidal localization" defines="$C^{-1}C$"}
Let $S$ be a @{term:def:braided-symmetric/symmetric-monoidal-category} with small @{term:def:core/core} $C=S^{\simeq}$ (@def:core), and write $e$ for its monoidal unit. In a @{term:def:monoidal-category/strict} monoidal model of $C$, Quillen's localization @{term:cons:monoidal-localization} has objects $(x,y)$ with $x,y\in C$. A @{term:def:cells/morphism} $(x,y)\to(x',y')$ is @{term:def:classifying-object/represented} by an object $t\in C$ and @{term:def:isomorphism-of-objects/isomorphisms}
$$
f\colon t\tensor x\isoto x',\qquad g\colon t\tensor y\isoto y'.
$$
Representatives $(t,f,g)$ and $(u,f',g')$ are equivalent if an @{term:def:isomorphism-of-objects/isomorphism} $a\colon t\isoto u$ satisfies $f=f'\circ(a\tensor\id_x)$ and $g=g'\circ(a\tensor\id_y)$. Composition uses the tensor product of the stabilizing objects and composition of the respective @{term:def:isomorphism-of-objects/isomorphisms}. The monoidal operation on pairs is componentwise, using the symmetry to compose the [stabilizations]{.other-sense} [@Wei13, Ch. IV, Definition 4.2 and Remark 4.2.2].
:::

::: {.definition #def:monoidal-k-space title="Monoidal K-theory space" defines="$K(S)$; monoidal-k-theory-space|monoidal K-theory space"}
The @{term:def:monoidal-k-space/monoidal-k-theory-space} of $S$ is the classifying space $K(S)=B(C^{-1}C)$ of @cons:monoidal-localization [@Wei13, Ch. IV, Definition 4.3].
:::

::: {.definition #def:k0-monoidal title="Monoidal Grothendieck group" defines="monoidal Grothendieck group; k-0-s|$K_0(S)$"}
The @{term:def:k0-monoidal} of $S$ is $K_0(S)=\pi_0K(S)$ (@def:monoidal-k-space), with its operation induced by the monoidal structure.
:::

::: {.proposition #prop:k0-group-completion title="The group-completion property of monoidal K-theory"}
The [canonical]{.other-sense} map $\pi_0(C)\to K_0(S)$, $[x]\mapsto[(x,e)]$, exhibits $K_0(S)$ as the universal abelian @{term:def:group/group} completion of the @{term:def:operation-axioms/commutative} @{term:def:semigroup-monoid/monoid} $\pi_0(C)$ [@Wei13, Ch. IV, Lemma 4.3.1].
:::

::: {.proof}
The component of $(y,x)$ is the inverse of that of $(x,y)$: their product is isomorphic to $(x\tensor y,x\tensor y)$, to which $(e,e)$ has a [stabilization]{.other-sense} @{term:def:cells/morphism}. Thus $K_0(S)$ is an abelian @{term:def:group/group}, and the indicated map is a @{term:def:semigroup-monoid/monoid-homomorphism}. For any @{term:def:semigroup-monoid/monoid-homomorphism} $\varphi\colon\pi_0(C)\to A$ to an abelian @{term:def:group/group}, set $\widetilde\varphi([(x,y)])=\varphi([x])-\varphi([y])$. A @{term:def:cells/morphism} [represented]{.other-sense} by $t$ identifies $[x']=[t]+[x]$ and $[y']=[t]+[y]$, so this difference is invariant along each [edge]{.other-sense} of the nerve. It therefore descends to components and is additive. It extends $\varphi$, and uniqueness follows since every component $[(x,y)]$ is the difference of $[(x,e)]$ and $[(y,e)]$.
:::

::: {.corollary #cor:k0-multiplicative title="Multiplication on monoidal K-theory in degree zero"}
If a second @{term:def:braided-symmetric/symmetric} monoidal product on $S$ distributes over the first and induces a unital @{term:def:operation-axioms/commutative} semiring structure on $\pi_0(C)$, then $K_0(S)$ is a @{term:def:operation-axioms/commutative} ring under the induced multiplication.
:::

::: {.proof}
Distributivity makes the second product additive in each variable. By @prop:k0-group-completion it extends uniquely in each variable to a bilinear map on $K_0(S)$. Associativity, commutativity, and the unit identity hold on the generating [images]{.other-sense} of objects and hence on the whole @{term:def:group/group} by additivity.
:::

::: {.example #ex:k0-projective-modules title="The Grothendieck ring of a commutative ring"}
For a @{term:def:operation-axioms/commutative} ring $R$, take the @{term:def:braided-symmetric/symmetric-monoidal-category} of @{term:def:finitely-generated-projective-module} $R$-modules under direct sum. Tensor product of such modules induces the second product, so @cor:k0-multiplicative gives the usual ring $K_0(R)$ with unit $[R]$ [@Wei13, Ch. II, §2].
:::
