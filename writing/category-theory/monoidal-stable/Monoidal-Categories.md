# Monoidal structure and internal algebraic objects {#sec-monoidal}

A tensor product on a category is chosen structure on it (@def:chosen-structure).

## Monoidal, braided, and symmetric structures {#sec-monoidal-categories}

::: {.definition #def:monoidal-category title="Monoidal categories" defines="monoidal category; strict monoidal category"}

A *monoidal category* is a tuple $\langle B,\otimes,e,\alpha,\lambda,\varrho\rangle$ consisting of a category $B$, a bifunctor $\tensor\colon B\times B\to B$, an object $e\in B$, and natural isomorphisms (@def:isomorphism-of-objects)
$$
\alpha_{a,b,c}\colon a\tensor(b\tensor c)\;\cong\;(a\tensor b)\tensor c,
\qquad
\lambda_a\colon e\tensor a\;\cong\;a,
\qquad
\varrho_a\colon a\tensor e\;\cong\;a,
$$
such that the pentagon diagram in $\alpha$ commutes (@def:commutative-diagram) for all $a,b,c,d$, the triangle
$$
(1\tensor\lambda_c)\circ\alpha_{a,e,c}
=\varrho_a\tensor 1_c
\colon a\tensor(e\tensor c)\too a\tensor c
$$
commutes for all $a,c$, and $\lambda_e=\varrho_e$.
The category is *strict* when $\tensor$ is associative (@def:operation-axioms) and unital on the nose and $\alpha,\lambda,\varrho$ are identities [@Mac98, §VII.1].
:::

::: {.theorem #thm:coherence title="Coherence"}

In a monoidal category (@def:monoidal-category), every diagram built from instances of $\alpha$, $\lambda$, $\varrho$, identities, and $\tensor$ commutes (@def:commutative-diagram); equivalently, every monoidal category is monoidally equivalent to a strict (@def:monoidal-category) one [@Mac98, §VII.2].
:::

::: {.proof}

This is [@Mac98, §VII.2].
:::

Coherence is what licenses the notation $a_1\tensor\cdots\tensor a_n$ without parentheses.
A construction that transports data along $\alpha$, $\lambda$, or $\varrho$ names the comparison it uses, in the sense of @sec-canonical-identification.

::: {.example #ex:cartesian-monoidal title="Cartesian and cocartesian structures"}

A category with finite products is monoidal with $a\tensor b$ a chosen product $a\times b$ and $e$ a terminal object, the three isomorphisms being the unique ones commuting with the projections; this is the *cartesian* monoidal structure.
Dually, finite coproducts and an initial object give the *cocartesian* structure [@Mac98, §VII.1].
For a commutative ring $R$, the tensor product and the direct sum give two different monoidal structures on $R\text{-}\mathbf{Mod}$, namely $(R\text{-}\mathbf{Mod},\tensor_R,R)$ and $(R\text{-}\mathbf{Mod},\oplus,0)$, and a statement about "the" monoidal structure names which one it uses.
:::

::: {.definition #def:braided-symmetric title="Braided and symmetric structures" defines="braiding; symmetric monoidal category"}

A *braiding* on a monoidal category (@def:monoidal-category) is a natural isomorphism (@def:isomorphism-of-objects) $\gamma_{a,b}\colon a\tensor b\cong b\tensor a$ satisfying the two hexagon conditions relating $\gamma$ to $\alpha$.
A monoidal category is *symmetric* when it is equipped with a braiding satisfying
$$
\gamma_{a,b}\circ\gamma_{b,a}=1,
\qquad
\varrho_b=\lambda_b\circ\gamma_{b,e},
$$
together with the hexagon [@Mac98, §VII.7 and §XI.1].
These conditions again imply that all diagrams built from $\alpha,\lambda,\varrho,\gamma$ commute.
A cartesian or cocartesian monoidal structure is symmetric, with $\gamma$ the isomorphism commuting with the projections or injections.
:::

::: {.definition #def:closed-monoidal title="Closed structure and internal hom" defines="closed monoidal category; internal hom; dual object"}

A monoidal category (@def:monoidal-category) $V$ is *closed* when it is symmetric and each functor $-\tensor b\colon V\to V$ has a specified right adjoint (@def:pairing-adjoints) $[b,-]\colon V\to V$,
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
The value $[b,c]$ is the *internal hom*. For a commutative (@def:operation-axioms) ring $R$, $(R\text{-}\mathbf{Mod},\tensor_R,R)$ is closed with $[B,A]=\Hom_R(B,A)$, and $\mathbf{Set}$ and $\mathbf{Cat}$ are closed for their cartesian structures [@Mac98, §VII.7].
The *dual object* of $a$ in a closed monoidal category is $[a,e]$; that the canonical morphism $a\to[[a,e],e]$ is an isomorphism (@def:isomorphism-of-objects) is a hypothesis on $a$, stated where it is used.
:::

::: {.definition #def:dualizable-object title="Dualizable objects" defines="dualizable; coevaluation; evaluation"}

Let $\langle V,\tensor,e\rangle$ be a symmetric monoidal category (@def:braided-symmetric), with $\alpha,\lambda,\varrho$ suppressed from the notation by @thm:coherence.
An object $a\in V$ is *dualizable* when there exist an object $a^\vee$, the *dual* of $a$, and morphisms
$$
\operatorname{coev}_a\colon e\too a\tensor a^\vee,
\qquad
\operatorname{ev}_a\colon a^\vee\tensor a\too e,
$$
the *coevaluation* and the *evaluation*, satisfying the two triangle identities
$$
(1_a\tensor\operatorname{ev}_a)\circ(\operatorname{coev}_a\tensor 1_a)=1_a,
\qquad
(\operatorname{ev}_a\tensor 1_{a^\vee})\circ(1_{a^\vee}\tensor\operatorname{coev}_a)=1_{a^\vee}
$$
[@PS14, Def. 2.1].
:::

::: {.proposition #prop:projective-dualizable title="Finitely generated projective modules are dualizable"}

Let $R$ be a commutative (@def:operation-axioms) ring, let $A$ be a finitely generated projective (@def:finitely-generated-projective-module) $R$-module, and put $A^\vee\definedas\Hom_R(A,R)$.
Then $A$ is dualizable (@def:dualizable-object) in $(R\text{-}\mathbf{Mod},\tensor_R,R)$ with dual $A^\vee$ and evaluation (@def:dualizable-object) $\operatorname{ev}_A(f\tensor a)=f(a)$.
The biduality morphism
$$
\varepsilon_A\colon A\too A^{\vee\vee},
\qquad
\varepsilon_A(a)(f)=f(a),
$$
is an isomorphism (@def:isomorphism-of-objects) [@Lam99, (2.9) and (2.11)].
:::

::: {.proof}

By the dual basis (@def:based-module) lemma for a finitely generated projective module [@Lam99, (2.9) and (2.11)], there are $a_1,\dots,a_n\in A$ and $f_1,\dots,f_n\in A^\vee$ with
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
Thus $(A^\vee,\operatorname{coev}_A,\operatorname{ev}_A)$ exhibits $A$ as dualizable.

If $\varepsilon_A(a)=0$, then $f_i(a)=0$ for every $i$, so $a=\sum_i a_if_i(a)=0$.
Given $\varphi\in A^{\vee\vee}$, put $a\definedas\sum_i a_i\,\varphi(f_i)$.
For every $f\in A^\vee$,
$$
\varepsilon_A(a)(f)=\sum_{i=1}^n f(a_i)\,\varphi(f_i)=\varphi\Bigl(\sum_{i=1}^n f(a_i)f_i\Bigr)=\varphi(f),
$$
so $\varepsilon_A(a)=\varphi$.
Hence the $R$-linear map $\varepsilon_A$ is bijective, and so an isomorphism.
:::

## Internal algebraic objects {#sec-internal-objects}

::: {.definition #def:monoid-object title="Monoid objects" defines="monoid in a monoidal category"}

A *monoid in a monoidal category* $\langle B,\otimes,e\rangle$ is a triple $\langle c,\mu,\eta\rangle$ consisting of an object $c\in B$ and morphisms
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
A morphism of monoids (@def:semigroup-monoid) is a morphism of $B$ commuting with $\mu$ and $\eta$ [@Mac98, §VII.3].
:::

::: {.example #ex:monoid-object-instances title="Instances"}

A monoid in $(\mathbf{Set},\times,1)$ is a monoid in the sense of @def:semigroup-monoid, the two unit laws for $\eta$ becoming the unit laws for the element $\eta(*)$.

For a commutative ring $R$, a monoid in $(R\text{-}\mathbf{Mod},\tensor_R,R)$ is an associative unital $R$-algebra.
A monoid in the strict monoidal category of endofunctors of a category, with $\tensor$ composition, is a monad [@Mac98, §VII.3 and §VI.1].
:::

::: {.definition #def:group-object title="Group objects" defines="group object"}

Let $\mcc$ have finite products and a terminal object (@def:initial-terminal) $1$.
A *group object* of $\mcc$ is a monoid (@def:semigroup-monoid) $\langle c,\mu,\eta\rangle$ for the cartesian structure together with a morphism $\zeta\colon c\to c$ such that
$$
\mu\circ(1\times\zeta)\circ\delta=\eta\circ{!}_c
\qquad\text{and}\qquad
\mu\circ(\zeta\times 1)\circ\delta=\eta\circ{!}_c,
$$
where $\delta\colon c\to c\times c$ is the diagonal (@def:polarization-functors) and $!_c\colon c\to 1$ [@Mac98, §III.6].
:::

::: {.remark #rmk:group-objects-of-set-top-man title="Classical, topological and Lie groups"}

Group objects of $\mathbf{Set}$, of $\mathbf{Top}$, and of the category of smooth manifolds (@def:smooth-manifold) are classical groups (@def:group), topological groups, and Lie groups; in particular $\mathbf{Grp}=\operatorname{Grp}(\mathbf{Set})$.
:::

The inverse axiom uses the diagonal, which the cartesian structure supplies; group objects are therefore defined for a cartesian monoidal structure, while monoid objects need only the data of @def:monoidal-category.

## The Grothendieck group of a monoidal structure {#sec-k0}

::: {.definition #def:k0-monoidal title="$K_0$ of a symmetric monoidal category" defines="$S^{\mathrm{iso}}$; Grothendieck group; $K_0^{\tensor}(S)$"}

Let $S$ be a symmetric monoidal category (@def:braided-symmetric) whose isomorphism (@def:isomorphism-of-objects) classes of objects form a set $S^{\mathrm{iso}}=\pi_0(S^{\simeq})$.
Then $\tensor$ makes $S^{\mathrm{iso}}$ an abelian monoid (@def:semigroup-monoid) with identity $[e]$, and
$$
K_0^{\tensor}(S)
$$
is its group (@def:group) completion: the abelian group with one generator $[s]$ for each isomorphism class and the relations $[s\tensor t]=[s]+[t]$ [@Wei13, §II.5.1.2].

When $S$ has a second symmetric monoidal product that distributes over the first, the group completion inherits a multiplication from it.
For a commutative (@def:operation-axioms) ring $R$ and the category of finitely generated projective (@def:finitely-generated-projective-module) $R$-modules under $\oplus$, the tensor product makes $K_0(R)$ a commutative ring with unit $[R]$ [@Wei13, §II.2].
:::

The set $S^{\mathrm{iso}}$ is $\pi_0$ of the core $S^{\simeq}$ (@def:core), so $K_0^{\tensor}$ is an invariant of isomorphism classes and is functorial for symmetric monoidal functors.
