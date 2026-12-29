# Algebraic categories from operations {#sec-named-categories}

## Algebras for a signature

Let $\Sigma$ be a @{term:def:algebraic-signature/one-sorted} @{term:def:algebraic-signature}.
A $\Sigma$-algebra in $\mathbf{Set}$ is a set $X$ together with one function $X^n\to X$ for every $n$-ary @{term:def:algebraic-signature/operation-symbol} of $\Sigma$.
A homomorphism is a function preserving every operation.
Equations between $\Sigma$-terms define a @{term:def:subcategory} of $\Sigma$-algebras.

::: {.definition #def:operation-categories title="Magmas" defines="magma; magma homomorphism; mag|$\mathbf{Mag}$; magmas"}

A @{term:def:operation-categories} is a set $X$ with a binary operation $\mu\colon X\times X\to X$.
A @{term:def:operation-categories/magma-homomorphism} $f\colon X\to Y$ satisfies
$$
f\circ\mu_X=\mu_Y\circ(f\times f).
$$
The resulting category is denoted $\mathbf{Mag}$.
The forgetful functor $\mathbf{Mag}\to\mathbf{Set}$ is @{term:def:faithful-functor/faithful} and is not full.
:::

::: {.definition #def:operation-axioms title="Associativity and commutativity" defines="associative; commutative"}

A @{term:def:operation-categories} is @{term:def:operation-axioms} if
$$
\mu\circ(\mu\times\id)
=\mu\circ(\id\times\mu)
\colon X^3\too X.
$$
It is @{term:def:operation-axioms/commutative} if $\mu=\mu\circ\tau$, where $\tau(x,y)=(y,x)$.
These are isomorphism-invariant properties of @{term:def:operation-categories/magmas} and define @{term:def:replete-subcategory/replete} @{term:def:subcategory/full-subcategories} of $\mathbf{Mag}$.
:::

::: {.definition #def:semigroup-monoid title="Semigroups and monoids" defines="semigroup; monoid; monoid homomorphism; monoids|monoids; semigroups"}

A @{term:def:semigroup-monoid} is an associative (@def:operation-axioms) @{term:def:operation-categories}.
A @{term:def:semigroup-monoid/monoid} is a tuple $(X,\mu,e)$ consisting of a @{term:def:semigroup-monoid} and a chosen element $e\in X$ such that
$$
\mu(e,x)=x=\mu(x,e)
$$
for every $x\in X$.
A @{term:def:semigroup-monoid/monoid-homomorphism} [preserves]{.other-sense} both $\mu$ and $e$.

The functor $\mathbf{Mon}\to\mathbf{Semigrp}$ is @{term:def:faithful-functor/faithful} and is not full: a @{term:def:semigroup-monoid} homomorphism between @{term:def:semigroup-monoid/monoids} need not preserve the unit.
:::

::: {.definition #def:group title="Classical groups" defines="classical group; group; classical-groups|classical groups; groups|groups; initial-group|Group; initial-groups|Groups"}

A @{term:def:group} (a @{term:def:group/group}) is a @{term:def:group-object} of $\mathbf{Set}$ for its cartesian structure: a @{term:def:semigroup-monoid/monoid} $(G,\mu,e)$ in $\mathbf{Set}$ with a map $\zeta\colon G\to G$ that satisfies the inverse axiom of @def:group-object.
The inverse is unique and is preserved by every @{term:def:semigroup-monoid/monoid-homomorphism}.
Therefore $\mathbf{Grp}\to\mathbf{Mon}$ is @{term:def:faithful-functor/fully-faithful}, with @{term:def:replete-subcategory/replete} @{term:def:replete-subcategory/essential-image} the @{term:def:semigroup-monoid/monoids} in which every element is @{term:def:equivalence-of-categories/invertible}.
:::

## Commutative algebraic categories

Commutative @{term:def:semigroup-monoid/semigroups}, commutative @{term:def:semigroup-monoid/monoids}, and abelian @{term:def:group/groups} are obtained by imposing commutativity on @{term:def:semigroup-monoid/semigroups}, @{term:def:semigroup-monoid/monoids}, and @{term:def:group/groups}.
Their inclusions are @{term:def:replete-subcategory/replete} and full.
The category of abelian @{term:def:group/groups} is equivalent to $\bZ\text{-}\mathbf{Mod}$.

::: {.example #ex:ring title="Rings"}

A ring is a tuple
$$
(R,0,1,+,-,\cdot)
$$
such that $(R,0,+,-)$ is an abelian @{term:def:group/group}, $(R,1,\cdot)$ is a @{term:def:semigroup-monoid/monoid}, and multiplication distributes over addition.
A ring homomorphism [preserves]{.other-sense} $0$, $1$, addition, negation, and multiplication.
A commutative ring also satisfies $xy=yx$.
:::

## Forgetful functors

::: {.definition #def:tower title="Towers of forgetful functors" defines="tower of forgetful functors; towers of forgetful functors"}
The standard definitions give the following @{term:def:tower/towers-of-forgetful-functors}
$$
\mathbf{Grp}\too\mathbf{Mon}\too
\mathbf{Semigrp}\too\mathbf{Mag}\too\mathbf{Set}
$$
and
$$
\mathbf{Ring}\too\mathbf{Ab}\too\mathbf{Grp}
\too\mathbf{Set}.
$$
The additive and multiplicative functors from rings are distinct.
:::

Combining two categories of structures over the same underlying category uses the pseudo-pullback of their forgetful functors.
Combining two object properties uses the intersection described in @sec-join-meet.

## Free algebras {#sec-free-algebras}

::: {.definition #def:free-algebra title="The free algebra on a set" defines="free algebra on a set; u|$U$; f-x|$F(X)$; f|$F$; unit-eta-x|unit $\eta_X$; sigma-text---mathbf-alg-e|$\Sigma\text{-}\mathbf{Alg}_E$"}

Let $\Sigma$ be a @{term:def:algebraic-signature/one-sorted} @{term:def:algebraic-signature}, let $E$ be a set of equations between $\Sigma$-terms, and write @{term:def:free-algebra/sigma-text---mathbf-alg-e} for the @{term:def:subcategory} of $\Sigma$-algebras satisfying $E$, with forgetful functor $U\colon\Sigma\text{-}\mathbf{Alg}_E\to\mathbf{Set}$.

For a set $X$ let $F(X)$ be the set of $\Sigma$-terms in the variables $X$ modulo the congruence generated by $E$, with each @{term:def:algebraic-signature/operation-symbol} acting on representatives.
Sending a function $X\to Y$ to the substitution it induces on terms makes $F$ a functor, and
$$
\adj{\mathbf{Set}}{\Sigma\text{-}\mathbf{Alg}_E}{F}{U},
\qquad
F\dashv U.
$$
The unit $\eta_X\colon X\to U(F(X))$ sends a variable to its class, and the @{term:def:adjunction} states that composition with $\eta_X$ is a bijection
$$
\Hom_{\Sigma\text{-}\mathbf{Alg}_E}(F(X),A)
\xrightarrow{\ \sim\ }
\Hom_{\mathbf{Set}}(X,U(A)),
$$
so a homomorphism out of $F(X)$ is an assignment of a value in $A$ to each variable.
:::

Each category of @def:tower is a category of $\Sigma$-algebras satisfying equations, so each of its forgetful functors to $\mathbf{Set}$ has such a @{term:def:adjunction/left-adjoint}: the @{term:def:free-module/free} @{term:def:operation-categories}, @{term:def:free-module/free} @{term:def:semigroup-monoid}, [free]{.other-sense} @{term:def:semigroup-monoid/monoid}, [free]{.other-sense} @{term:def:group/group}, @{term:def:free-module/free} abelian @{term:def:group/group}, and @{term:def:free-module/free} ring on a set.
The @{term:def:free-module/free} abelian @{term:def:group/group} on $X$ is $\bZ^{(X)}$ and the @{term:def:free-module/free} commutative ring on $X$ is the polynomial ring $\bZ[X]$.
Their values on a one-element set, $\bZ$ and $\bZ[x]$, are the @{term:def:element-functor/corepresenting-objects} named in @def:element-functor.
