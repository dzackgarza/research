# Distinguished functors and comparison {#sec-distinguished-functors}

## Specified factorizations {#sec-specified-factorizations}

::: {.definition #def:distinguished-factorization title="Factorizations through a category" defines="factorization through a category"}
For $F\colon C\to E$, a @{term:def:distinguished-factorization} $D$ consists of functors $H\colon C\to D$ and $G\colon D\to E$ together with an equality $F=G\circ H$ or a specified natural @{term:def:isomorphism-of-objects/isomorphism} $F\Rightarrow G\circ H$.

:::

::: {.example #ex:module-underlying-set-factorization title="The underlying-set functor of a module"}
The underlying-set functor of an $R$-module is the composite
$$
R\text{-}\mathbf{Mod}\too\mathbf{Ab}
\too\mathbf{Grp}\too\mathbf{Set}.
$$
:::

## Creation of limits {#sec-creation}

::: {.theorem #thm:monadic-creation title="Creation by monadic functors"}
A monadic functor $U\colon\mca\to\mcc$ @{term:def:preserve-reflect-create/creates} limits (@def:preserve-reflect-create) that exist in $\mcc$, and @{term:def:preserve-reflect-create/creates} @{term:def:limit/colimits} that exist in $\mcc$ and are preserved by the corresponding monad $T$ and $T^2$ [@Rie16, Theorem 5.6.5].
:::

::: {.proof}
Use the [comparison]{.other-sense} with the category of algebras for $T$. Let $(L,p_i)$ be a limit of the underlying diagram of algebras $(X_i,a_i)$. The maps $a_i\circ T(p_i)$ form a @{term:def:closed-cone/cone} with vertex $TL$, so there is a unique $a\colon TL\to L$ with $p_i a=a_iT(p_i)$. Composing the unit and multiplication identities for $a$ with each $p_i$ reduces them to the corresponding identities for $a_i$; the limit property gives the identities for $a$. If a @{term:def:cone/cone} of algebras induces $h\colon Y\to L$, the equalities $p_i h a_Y=p_i aT(h)$ for every $i$ prove that $h$ is an algebra @{term:def:cells/morphism}. This proves @{term:def:preserve-reflect-create/creation-of-limits}.

For a @{term:def:limit/colimit} $(Q,q_i)$ preserved by $T$ and $T^2$, the maps $q_i a_i$ form a cocone on the diagram $TX_i$. Hence there is a unique $a\colon TQ\to Q$ with $aT(q_i)=q_i a_i$. The unit identity follows after precomposing with every $q_i$, and the multiplication identity follows after precomposing with every $T^2(q_i)$. These families are jointly epimorphic by the respective @{term:def:limit/colimit} properties. The induced map from $Q$ to any algebra cocone is an algebra @{term:def:cells/morphism} by precomposition with the maps $T(q_i)$. This proves the @{term:def:limit/colimit} assertion.
:::

::: {.corollary #cor:module-limits-created title="Limits of modules on their underlying sets"}
The forgetful functor from $R\text{-}\mathbf{Mod}$ to $\mathbf{Set}$ @{term:def:preserve-reflect-create/creates} limits. The @{term:def:kernel-cokernel} of an $R$-linear @{term:def:cells/morphism} $f$ is its set-theoretic zero @{term:def:injective-map/fibre} with the restricted module operations.
:::

::: {.proof}
The module forgetful functor is monadic by [@Rie16, Corollary 5.5.3]. Apply @thm:monadic-creation to the equalizer of $f$ and the zero @{term:def:cells/morphism} (@def:kernel-cokernel); the module operations on the zero @{term:def:injective-map/fibre} are restrictions because $f$ [preserves]{.other-sense} them. The same monadicity assertion applies to @{term:def:semigroup-monoid/monoids}, @{term:def:group/groups}, abelian @{term:def:group/groups}, rings and vector spaces over a fixed field [@Rie16, Corollary 5.5.3].
:::

Creation is a statement about @{term:def:limit/limit-cones}: a subgroup of the underlying abelian @{term:def:group/group} of an $R$-module need not be a submodule, while the @{term:def:concrete-category/underlying-set} of a @{term:def:kernel-cokernel} admits exactly one module structure making it the @{term:def:kernel-cokernel} in $R\text{-}\mathbf{Mod}$.

## Parallel functors {#sec-parallel-functors}

::: {.definition #def:functor-comparison title="Comparison of parallel functors" defines="comparison of functors; comparison|comparison; comparisons"}
For @{term:def:globular-boundary/parallel} functors $F,G\colon C\to D$, a @{term:def:functor-comparison/comparison} is a specified natural transformation $\eta\colon F\Rightarrow G$.
:::

::: {.proposition #prop:pointwise-natural-isomorphism title="Invertible comparisons"}
A natural transformation of [ordinary]{.other-sense} categories is @{term:def:equivalence-of-categories/invertible} if and only if every component is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof}
If the transformation has an inverse, [evaluation]{.other-sense} at each object gives an inverse for the component. Conversely, if each $\eta_X$ is @{term:def:equivalence-of-categories/invertible}, the naturality equation $G(f)\eta_X=\eta_YF(f)$ implies $F(f)\eta_X^{-1}=\eta_Y^{-1}G(f)$. The componentwise inverses therefore define an inverse natural transformation.
:::

::: {.example #ex:ring-forgetful-functors title="Distinct functors from rings to monoids"}
The additive and multiplicative @{term:def:semigroup-monoid/monoids} of a ring give distinct functors $\mathbf{Ring}\to\mathbf{Mon}$: for a nonzero ring the identity of the additive @{term:def:semigroup-monoid/monoid} is $0$ and that of the multiplicative @{term:def:semigroup-monoid/monoid} is $1$.
:::

## Comparison through a common target {#sec-comparison-common-target}

Suppose $X\in C$, $Y\in D$, and functors $F\colon C\to E$ and $G\colon D\to E$ have been named.
A relation or operation involving $X$ and $Y$ may be formed in $E$ from $F(X)$ and $G(Y)$ when $E$ has the required relation or operation.

When several @{term:def:codomain-of-a-map/targets} are available, the [comparison]{.other-sense} data include either a chosen @{term:def:globular-boundary/target} or a functor comparing the @{term:def:globular-boundary/targets}.

## Landing statements and constructions {#sec-statements-vs-constructions}

::: {.definition #def:landing-factorization title="Landing in a replete full subcategory" defines="landing in a replete full subcategory; lands-in|lands in"}
Let $F\colon C\to D$ be a functor and $i\colon D_P\hookrightarrow D$ a @{term:def:property-structure-stuff/replete-full-subcategory} (@def:replete-subcategory). To say that $F$ @{term:def:landing-factorization/lands-in} $D_P$ is to specify a factorization through $i$ in the sense of @def:distinguished-factorization.
:::

::: {.proposition #prop:landing-objectwise title="Objectwise criterion for landing"}
For [ordinary]{.other-sense} categories, if $F(X)$ belongs to the @{term:def:property-structure-stuff/replete-full-subcategory} $D_P$ for every object $X$ of $C$, then $F=i\circ\bar F$ for a unique functor $\bar F\colon C\to D_P$.
:::

::: {.proof}
Set $\bar F(X)=F(X)$. Fullness gives a unique lift of each @{term:def:cells/morphism} $F(f)$ between these objects. Faithfulness of the inclusion implies the lifted @{term:def:cells/morphisms} preserve identities and composition, and proves uniqueness.
:::

Pulling back a property or a family along $F$ uses the square in @sec-pullback-general.
