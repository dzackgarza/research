# Elements, subobjects, and scalar extension {#sec-elements-containment}

## Elements {#sec-elements}

A @{term:def:generalized-element} of $X$ with @{term:def:codomain-of-a-map/domain} $T$ is a @{term:def:cells/morphism} $T\to X$ (@def:generalized-element).
If $F\colon C^{\opop}\to\mathbf{Set}$ is a presheaf, an element $x\in F(T)$ is the object $(T,x)$ of $\int_C F$ defined in @def:category-of-elements.

::: {.definition #def:element-functor title="Elements as maps from a corepresenting object" defines="corepresenting object; corepresenting-objects|corepresenting objects"}
If a concrete functor $U\colon C\to\mathbf{Set}$ is corepresented by $P$, a specified natural @{term:def:isomorphism-of-objects/isomorphism}
$$
U\cong\Hom_C(P,-)
$$
identifies an element of $U(X)$ with a @{term:def:cells/morphism} $P\to X$.
The @{term:def:element-functor/corepresenting-objects} are a singleton for $\mathbf{Set}$, $\bZ$ for $\mathbf{Grp}$, $R$ for $R\text{-}\mathbf{Mod}$, and $\bZ[x]$ for $\mathbf{CommRing}$.
:::

An isomorphism-invariant property $P$ defines the @{term:def:property-structure-stuff/replete-full-subcategory} $C_P$ of objects satisfying $P$.
A disjunction $P\lor Q$ defines the join of $C_P$ and $C_Q$ in the inclusion @{term:def:preorder-category} (@def:join-diagram).
Categories of objects with @{term:def:chosen-structure} are instead described by their forgetful functors.

## Subobjects {#sec-containment}

::: {.definition #def:subobject-relation title="Subobjects as monomorphisms up to isomorphism" defines="subobject; subobjects|subobjects; represented"}
A @{term:def:subobject-relation} of $M\in C$ is an @{term:def:isomorphism-of-objects/isomorphism} class of monomorphisms $i\colon N\hookrightarrow M$.
A representative of the @{term:def:subobject-relation} is a specific monomorphism.
Two representatives $i\colon N\hookrightarrow M$ and $i'\colon N'\hookrightarrow M$ define the same @{term:def:subobject-relation} when there is an @{term:def:isomorphism-of-objects/isomorphism} $u\colon N\isoto N'$ with $i=i'\circ u$ [@MM12, I.5].
:::

A factorization from the @{term:def:subobject-relation} @{term:def:subobject-relation/represented} by $i\colon N\hookrightarrow M$ to the one @{term:def:subobject-relation/represented} by $j\colon P\hookrightarrow M$ is a @{term:def:cells/morphism} $f\colon N\to P$ with $i=j\circ f$.

::: {.example #ex:real-subsets-ambient-and-components title="A real subset and its interval components"}

For $A\subseteq X\subseteq\mathbb R$ with the induced topologies, the inclusion $A\hookrightarrow X$ determines the relative topology operations. For example,
$$
\overline A^{\,X}=X\cap\overline A^{\,\mathbb R}.
$$
Indeed a neighborhood of $x\in X$ in $X$ is the intersection with $X$ of an ambient neighborhood of $x$, and since $A\subseteq X$, either neighborhood meets $A$ exactly when its intersection with $X$ meets $A$. In particular $[0,1]$ is open in itself and has empty boundary there, whereas its boundary in $\mathbb R$ is $\{0,1\}$.

For a subset [represented]{.other-sense} as a finite union of intervals, its [maximal]{.other-sense} connected intervals form a finite set of components; these components are not the points of the subset. The subset $(0,1)\cup(2,3)$ has two interval components, but infinitely many points. In the absolute real-line topology the boundary of the normalized union is the union of the component boundaries: the finite union of their closures is the closure, and a shared finite endpoint at which the union is a neighborhood would join the intervals into a single connected component.

The measure of a measurable subset is evaluated using a specified measure, here Lebesgue measure on $\mathbb R$; a sigma-algebra alone does not select such a measure.
:::

::: {.proposition #prop:subobject-in-slice title="Representatives of subobjects as subterminal objects"}
A representative $m\colon X\to Y$ of a @{term:def:subobject-relation} is a subterminal object of the slice $C_{/Y}$. Conversely each subterminal object in the slice represents a @{term:def:subobject-relation}. If the @{term:def:pullback-square} $X\times_YX$ exists, this condition is equivalent to the diagonal $X\to X\times_YX$ being an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="prop:subobject-in-slice"}
For each $t\colon T\to Y$, two maps from $t$ to $m$ are maps $u,v$ satisfying $mu=t=mv$. Thus there is at most one such map from each object of the slice exactly when $m$ is monic. For the @{term:def:pullback-square}, monicity of $m$ implies equality of its projections, which makes the diagonal and either projection inverse by the @{term:def:pullback-square} property. Conversely, if the diagonal is an @{term:def:isomorphism-of-objects/isomorphism} then the projections agree, so every pair $u,v$ with $mu=mv$ factors through equal projections and $u=v$.
:::

In [ordinary]{.other-sense} $\mathbf{Cat}$, a monic functor is @{term:def:injective-map/injective} on objects and @{term:def:faithful-functor/faithful}: cancellation against functors out of the @{term:def:terminal-category} tests injectivity, and cancellation against functors out of the walking arrow tests faithfulness. Conversely these two properties imply cancellation of arbitrary functors. In $\operatorname{Cat}_{\infty,\infty}$ the condition is the diagonal @{term:def:equivalence-of-objects}; the corresponding full @{term:def:equivalence-of-objects/equivalences} between [image]{.other-sense} objects must be present.

## Fibers of a morphism {#sec-fibers}

::: {.definition #def:fiber-over-point title="The fiber over a point" defines="fiber of $f$ over $y$; fibres; fibre; fiber; fibers"}

Let $C$ have a @{term:def:initial-terminal} $1$ and the relevant @{term:def:pullback-square/pullbacks}, let $f\colon X\to Y$, and let $y\colon 1\to Y$ be a global point.
Choose a @{term:def:pullback-square} $F_y$ of $f$ along $y$:

\begin{tikzcd}
F_y
  \arrow[r]
  \arrow[d]
  \arrow[dr,phantom,very near start,"\lrcorner"] &
X \arrow[d,"f"]\\
1 \arrow[r,"y"'] & Y
\end{tikzcd}

The @{term:def:fiber-over-point}, denoted $f^{-1}(y)$, is $F_y$.
:::

Let $U\colon C\to\mathbf{Set}$ be an underlying-set functor corepresented by $P$ as in @def:element-functor, and represent an element $y\in U(Y)$ by $y\colon P\to Y$. Form the @{term:def:pullback-square}

\begin{tikzcd}
E_y \arrow[r,"a"] \arrow[d,"q"'] \arrow[dr,phantom,very near start,"\lrcorner"] & X \arrow[d,"f"]\\
P \arrow[r,"y"'] & Y
\end{tikzcd}

so that $E_y=X\times_Y P$. Under the specified corepresenting @{term:def:isomorphism-of-objects/isomorphism}, there is a natural bijection
$$
U(f)^{-1}(y)=\{x\colon P\to X:fx=y\}
\;\xrightarrow{\ \sim\ }\;
\{s\colon P\to E_y:qs=\id_P\}.
$$
By the @{term:def:pullback-square} universal property [@stacks-001V], $x$ determines the unique $s$ satisfying $as=x$ and $qs=\id_P$. Conversely, a section $s$ gives $x=as$, with $fx=yqs=y$. These assignments are inverse by uniqueness. For a commuting square from $f\colon X\to Y$ to $f'\colon X'\to Y'$ with $u\colon X\to X'$, $v\colon Y\to Y'$ and $vf=f'u$, set $y'=vy$; the induced map $E_y\to E_{y'}$ over $P$ takes the section for $x$ to that for $ux$, since its composite with the projection to $X'$ is $ua$.

Thus the underlying @{term:def:injective-map/fiber} is the set of sections of $q$, not in general the set of all $P$-points of $E_y$. When $P=1$, every such point is a section and this recovers the description by global points of the categorical @{term:def:fiber-over-point/fiber}.

In the category of left modules over a unital ring $R$, the @{term:def:initial-terminal} is $0$, so the only global point of $Y$ is zero and its categorical @{term:def:fiber-over-point/fiber} is $\ker f$, whose @{term:def:concrete-category/underlying-set} contains zero. In contrast, $P=R$ corepresents the underlying-set functor. For example, multiplication by $2$ on $\bZ$ has an empty underlying @{term:def:injective-map/fiber} over $1$, whereas its global-zero @{term:def:injective-map/fiber} is the zero module.

For $y\in Y$ [represented]{.other-sense} by $r\mapsto ry$, the @{term:def:pullback-square} above is
$$
E_y=\{(x,r)\in X\oplus R:f(x)=ry\},
\qquad q(x,r)=r.
$$
A section is determined by its value at $1$, and has the form $s(r)=(rx_0,r)$ for a unique $x_0$ with $f(x_0)=y$. Hence the underlying @{term:def:injective-map/fiber} is nonempty precisely when $y\in\operatorname{im} f$, equivalently when $q$ is surjective: surjectivity gives a preimage $(x_0,1)$, and such a preimage defines a section by the displayed formula.

The inclusion $k\mapsto(k,0)$ identifies $\ker f$ with $\ker q$. When a section exists, the sequence $0\to\ker f\to E_y\xrightarrow{q}R\to0$ is @{term:def:split-short-exact-sequence/split} @{term:def:exact-pair/exact}. Its sections form a torsor under $\Hom_R(R,\ker f)\cong\ker f$: the difference of two sections takes values in $\ker q$, and adding any such kernel-valued map to a section gives another section. On the underlying @{term:def:injective-map/fiber} this is the translation action of $\ker f$, which is @{term:def:free-group-action/free} by cancellation and transitive since $f(x'-x)=0$ for any two preimages of $y$ [@nlab:torsor]. Choosing a preimage $x_0$ gives the affine bijection
$$
\ker f\;\xrightarrow{\ \sim\ }\;U(f)^{-1}(y),
\qquad k\longmapsto x_0+k.
$$
For $y=0$ the @{term:def:fiber-over-point/fiber} is the @{term:def:concrete-category/underlying-set} of $\ker f$ with its [canonical]{.other-sense} zero; for $y\ne0$, the @{term:def:fiber-over-point/fiber}, if nonempty, is an affine torsor and not a submodule of $X$, since it does not contain $0_X$.

## Comparison after a named functor

Let $F\colon C\to E$ and $G\colon D\to E$.
A [comparison]{.other-sense} between $X\in C$ and $Y\in D$ is made between $F(X)$ and $G(Y)$ in $E$.
A relation or @{term:def:cells/morphism} involving the @{term:def:codomain-of-a-map/images} is formed in $E$ and does not identify either @{term:def:globular-boundary} object with its [image]{.other-sense}.

## Solution functors {#sec-solution-functors}

::: {.definition #def:solution-presheaf title="Solution presheaves as equalizers" defines="solution presheaf; sol|$\operatorname{Sol}$; universal solution"}
Let $A,B\colon C^{\opop}\to\mathbf{Set}$ be presheaves and let $\alpha,\beta\colon A\Rightarrow B$ be natural transformations.
Their equalizer
$$
\operatorname{Sol}:=\operatorname{Eq}(\alpha,\beta)
$$
is the presheaf of solutions of the corresponding equations.
If $\operatorname{Sol}\cong\Hom_C(-,X)$, the identity of $X$ determines its @{term:def:solution-presheaf/universal-solution}.
:::

## Disjunction and cases {#sec-disjunction-and-cases}

For object properties $P$ and $Q$, the @{term:def:subcategory} defined by $P\lor Q$ is valid.
A proof by cases consists of implications $P\Rightarrow R$ and $Q\Rightarrow R$ together with the hypothesis $P\lor Q$.
For @{term:def:chosen-structure/chosen-structures}, a coproduct or union of their @{term:def:codomain-of-a-map/domains} does not automatically define a category of objects equipped with either structure; its @{term:def:cells/morphisms} and universal property must be specified.

## Scalar extension, localization, and completion {#sec-scalar-extension}

@{term:def:extension-of-scalars/initial-extension-of-scalars} along $\bZ\to\bZ_{(p)}$ is localization at the prime ideal $(p)$.
@{term:def:extension-of-scalars/initial-extension-of-scalars} along $\bZ\to\bZ_p$ sends a $\bZ$-module $L$ to $L\tensor_{\bZ}\bZ_p$.
If $L$ is @{term:def:module-subcategories}, the [canonical]{.other-sense} map
$$
L\tensor_{\bZ}\bZ_p
\too
\projectivelim_n L/p^nL
$$
is an @{term:def:isomorphism-of-objects/isomorphism}, so this scalar extension computes the $p$-adic completion of $L$.
Without the finite-generation hypothesis, scalar extension and completion need not agree.
