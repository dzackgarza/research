# Properties, structures, and classifying constructions {#sec-truncation}

## Truncation and equivalence

::: {.definition #def:path-connectedness title="Path and path-connectedness" defines="path; path-connectedness; unhyphenated|path connected; path-connected; contractible; sphere; paths; spheres; initial-path|Path"}
A @{term:def:path-connectedness} in a topological space $X$ from $p$ to $q$ is a continuous map $f\colon[0,1]\to X$ with $f(0)=p$ and $f(1)=q$. The space $X$ is @{term:def:path-connectedness/unhyphenated} if for all $p,q\in X$ there is a @{term:def:path-connectedness} in $X$ from $p$ to $q$ [@Lee11, Chapter 4].

A space $X$ is @{term:def:path-connectedness/contractible} if the identity map is homotopic to a constant map. An $n$-dimensional @{term:def:path-connectedness/sphere} is a space homeomorphic to $\{x\in\mathbb R^{n+1}:\sum_i x_i^2=1\}$.
:::

::: {.definition #def:closed-subset title="Closed subset" defines="closed subset; closed set; closed subsets; closed; closed sets"}
A subset $A$ of a topological space $X$ is @{term:def:closed-subset/closed} if $X-A$ is open [@Mun00, §17].
:::

::: {.example #ex:strict-inverse-in-core title="Strict inverses in a functor category"}

[Strict]{.other-sense} invertibility is not invariant under a @{term:def:path-connectedness} in the functor @{term:def:core/core}. For the groupoid $D$ with two objects and exactly one @{term:def:cells/morphism} between each ordered pair, $\mathrm{id}_D$ is strictly @{term:def:equivalence-of-categories/invertible} and is naturally isomorphic to a @{term:def:diagram/constant-functor}, which is not bijective on objects and hence has no [strict]{.other-sense} inverse. The unbounded @{term:def:equivalence-of-objects} space of @def:equivalence-of-objects remains the component-invariant construction.
:::

Completion may also connect two functors that lie in distinct components of the @{term:def:core/core}.

::: {.proposition #prop:completion-is-not-mapping-core title="Completion changes equivalence components"}
The @{term:def:core/core} and groupoid completion of a functor category can have different components, and completion can connect an @{term:def:equivalence-of-objects} to a non-equivalence.
:::

::: {.proof proves="prop:completion-is-not-mapping-core"}
For $D=[1]$, the natural transformation $\mathrm{id}_D\to c_1$ connects the identity to the @{term:def:initial-terminal/terminal} @{term:def:diagram/constant-functor}. The latter is not @{term:def:faithful-functor/fully-faithful}, since it sends $\operatorname{Hom}_D(1,0)=\varnothing$ to a singleton. Completion makes this transformation a @{term:def:path-connectedness}, whereas the @{term:def:core/core} does not: the two functors are not naturally isomorphic. Moreover $\operatorname{Fun}(*,D)^\simeq$ has two points, while $\Pi_\infty D$ is @{term:def:initial-terminal/contractible}. For every [ordinary]{.other-sense} $A$, $c_1$ is @{term:def:initial-terminal/terminal} in $\operatorname{Fun}(A,D)$, so all its groupoid completions are @{term:def:initial-terminal/contractible}; those completions would falsely pass the terminal-object test for $D$.
:::

::: {.question #qst:detecting-contractibility title="Which notion of contractibility can be detected from points?"}

Must one test $\operatorname{Map}_{\mathcal C}(Y,X)$ for every $Y$ to recognize a @{term:def:initial-terminal} $X$? If $\mathcal C$ has a @{term:def:initial-terminal} $1$, global points test just $Y=1$. This suffices when $\operatorname{Map}_{\mathcal C}(1,-)$ [reflects]{.other-sense} @{term:def:equivalence-of-objects/equivalences} of maps $X\to1$. Indeed, a @{term:def:initial-terminal/contractible} space of points then makes the @{term:def:codomain-of-a-map/image} of $X\to1$ an @{term:def:equivalence-of-objects}, and @{term:def:preserve-reflect-create/reflection} makes $X$ @{term:def:initial-terminal/terminal}. More generally, a family of test objects suffices if their mapping-space functors jointly detect these @{term:def:equivalence-of-objects/equivalences}.

For categories, what does the chosen functor to spaces retain? The walking arrow $[1]$ has @{term:def:initial-terminal/contractible} geometric realization: its nerve realizes to an interval. Its endpoints are inequivalent objects, so $[1]$ is inequivalent to the @{term:def:terminal-category}. The category with one object and @{term:def:endomorphism-monoid} $(\mathbb N,+)$ has @{term:def:initial-terminal/terminal} @{term:def:core/core}, since only $0$ is @{term:def:equivalence-of-categories/invertible}. Its endomorphism set prevents the category itself from being @{term:def:initial-terminal/terminal} up to @{term:def:equivalence-of-objects}. In $\mathrm{Cat}_\infty$ the global-points space $\operatorname{Map}(*,C)$ is the @{term:def:core/core} of $C$. Passing instead to the realization of the nerve inverts all arrows.
:::

::: {.definition #def:truncated title="Truncated objects and morphisms" defines="$n$-truncated object; c-y|$C_{/Y}$; n-truncated-morphism|$n$-truncated morphism; n-truncated-type|$n$-truncated type; tau-leq-n-c|$\tau_{\leq n}^C$; n--truncated|$n$-truncated"}

Let $C$ be a @{term:def:higher-category}.
For an integer $n\geq-2$, an object $X\colon*\to C$ is @{term:def:truncated/n--truncated} if $\operatorname{Map}_C(Y,X)$ is an $n$-truncated type for every $Y\colon*\to C$.
The $(-2)$-truncated objects are the @{term:def:initial-terminal/terminal-objects}.

Work in the underlying $(\infty,1)$-category whose mapping spaces are the hom-cores $\operatorname{Map}_C(-,-)$. For an object $Y\colon*\to C$, write $C_{/Y}$ for its slice in this underlying category. All @{term:def:pullback-square/pullbacks} and mapping-space @{term:def:fiber-over-point/fibres} in this definition are taken in that category; a higher lax @{term:def:comma-category} is a different construction.
A @{term:def:cells/morphism} $f\colon X\to Y$ is @{term:def:truncated/n--truncated} if it is an $n$-truncated object of $C_{/Y}$.
Equivalently, for every $Z\colon*\to C$ and every point of $\operatorname{Map}_C(Z,Y)$, the corresponding @{term:def:fiber-over-point/fiber} of
$$
\operatorname{Map}_C(Z,X)
\too
\operatorname{Map}_C(Z,Y)
$$
is an $n$-truncated type.
A $(-2)$-truncated @{term:def:cells/morphism} is an @{term:def:equivalence-of-objects}.
When the required @{term:def:pullback-square} exists and $n\geq-1$, the recursive criterion is
$$
f\text{ is }n\text{-truncated}
\quad\Longleftrightarrow\quad
\Delta_f\colon X\too X\times_YX
\text{ is }(n-1)\text{-truncated}
$$
[@Lur18c, Tags 05F8 and 05FS].

For $n\geq0$ and a type $S$, $n$-truncation means $\pi_k(S,s)=0$ for every point $s$ and every $k>n$.
A $(-2)$-truncated type is @{term:def:initial-terminal/contractible}, a $(-1)$-truncated type is empty or @{term:def:initial-terminal/contractible}, and a $0$-truncated type is a set.
When the inclusion of $n$-truncated objects of $C$ admits a @{term:def:adjunction/left-adjoint}, write its reflector as $\tau_{\leq n}^C$.
:::

::: {.definition #def:infinity-category-universe title="The truncation tower" defines="$T_{\leq n}$; cat-n|$\mathbf{Cat}_n$; iota-n|$\iota_n$; tau-leq-n|$\tau_{\leq n}$; tau-leq-n-r|$\tau_{\leq n}^{\mathrm R}$; cat-n-loc|$\mathbf{Cat}_n^{\mathrm{loc}}$; c-d-cat-infty-infty-leq-n|$[C,D]_{\mathbf{Cat}_{\infty,\infty}}^{\leq n}$; n--category-structure|$n$-category structure"}

For each integer $n\geq-2$, assume an idempotent truncation endomorphism
$$
T_{\leq n}\colon
\mathbf{Cat}_{\infty,\infty}
\too
\mathbf{Cat}_{\infty,\infty}.
$$
Define
$$
\mathbf{Cat}_n
:=\operatorname{EssIm}(T_{\leq n})
=:T_{\leq n}\mathbf{Cat}_{\infty,\infty}.
$$
Let
$$
\iota_n\colon
\mathbf{Cat}_n
\too
\mathbf{Cat}_{\infty,\infty}
$$
be the full inclusion, and write
$$
\tau_{\leq n}\colon
\mathbf{Cat}_{\infty,\infty}
\too
\mathbf{Cat}_n
$$
for the corestriction of $T_{\leq n}$ to its @{term:def:replete-subcategory/essential-image}.
Assume
$$
\tau_{\leq n}\dashv\iota_n.
$$
If $\iota_n$ also has a @{term:def:adjunction/right-adjoint}, write
$$
\iota_n\dashv\tau_{\leq n}^{\mathrm R}.
$$
The tower is
$$
\mathbf{Cat}_{-2}\too
\mathbf{Cat}_{-1}\too
\mathbf{Cat}_0\too
\mathbf{Cat}_1\too\cdots\too
\mathbf{Cat}_n\too\cdots\too
\mathbf{Cat}_{\infty,\infty}.
$$
An @{term:def:infinity-category-universe/n--category-structure} on a @{term:def:higher-category} $C=\int_*h_C$ is a lift

\begin{tikzcd}
&
\mathbf{Cat}_n
  \arrow[d, "\iota_n"]
\\
*
  \arrow[ur, "\widetilde h_C"]
  \arrow[r, "h_C"']
&
\mathbf{Cat}_{\infty,\infty}
\end{tikzcd}

together with a specified @{term:def:equivalence-of-objects} $\iota_n\circ\widetilde h_C\simeq h_C$.

For $n\geq0$, a second construction begins with the full @{term:def:replete-subcategory/replete} subcategory
$$
\mathbf{Cat}_n^{\mathrm{loc}}
\iscontainedin
\mathbf{Cat}_{\infty,\infty}
$$
on the locally $(n-1)$-truncated @{term:def:higher-category/higher-categories} (see [@Lur18c, Tag 05EA]).
Its inclusion supplies $\iota_n$ after an @{term:def:equivalence-of-objects} $\mathbf{Cat}_n^{\mathrm{loc}}\simeq\mathbf{Cat}_n$ has been established.
Its left and @{term:def:adjunction/right-adjoints}, when they exist, supply $\tau_{\leq n}$ and $\tau_{\leq n}^{\mathrm R}$.

This local-dimension construction is not the subcategory of categorically $n$-truncated objects from @def:truncated. [Even]{.other-sense} for $\mathrm{Cat}_\infty$, the [exact]{.other-sense} criterion is local $n$-truncation and an $n$-truncated @{term:def:core/core} [Kerodon, Corollary 5.5.3.19](https://kerodon.net/tag/0208). The relation to the unbounded truncation tower is @qst:higher-arrow-and-truncation-model.

For @{term:def:higher-category/higher-categories} $C,D$, define
$$
[C,D]_{\mathbf{Cat}_{\infty,\infty}}^{\leq n}
\hookrightarrow
[C,D]_{\mathbf{Cat}_{\infty,\infty}}
$$
to be the full @{term:def:replete-subcategory} on the $n$-truncated objects of $[C,D]_{\mathbf{Cat}_{\infty,\infty}}$.
These are the $n$-truncated objects of the functor category. They are not, by this definition, the @{term:def:cells/morphisms} $C\to D$ that are $n$-truncated in the ambient category of categories: that latter predicate is tested in its slice, as in @def:truncated.
:::

::: {.example #ex:low-levels title="The bottom of the tower"}

In the established underlying category $\mathrm{Cat}_\infty$, the $(-2)$-truncated objects are precisely its @{term:def:initial-terminal/terminal-objects} by @def:truncated. Thus their @{term:def:subcategory} is @{term:def:initial-terminal/contractible} and is spanned by $*$. This identifies the proposed $\mathbf{Cat}_{-2}$ only after the truncation-tower [comparison]{.other-sense} has been proved.
Both $\varnothing$ and $*$ are $(-1)$-truncated: $\operatorname{Map}(Y,*)$ is @{term:def:initial-terminal/contractible} for every $Y$, and $\operatorname{Map}(Y,\varnothing)$ is empty unless $Y\simeq\varnothing$, in which case it is @{term:def:initial-terminal/contractible}.
Thus the categorically $(-1)$-truncated subcategory contains $\varnothing$ and $*$. Its identification with the proposed level $\mathbf{Cat}_{-1}$ is a separate requirement of the tower. The walking arrow is excluded [even]{.other-sense} from categorical $(-1)$-truncation, because its mapping space from $*$ consists of two points.
:::

::: {.definition #def:equality-of-objects title="Equality" defines="definitional equality; eq-x-y|$\operatorname{Eq}(X,Y)$; x-y|$X=Y$; initial-definitional-equality|Definitional equality"}

@{term:def:equality-of-objects/initial-definitional-equality} is judgmental equality in the chosen formal language.
For objects $X,Y$, $\operatorname{Eq}(X,Y)$ is the proposition type of ways $X$ is equal to $Y$: a $(-1)$-truncated type (@def:truncated).
The notation $X=Y$ records that $\operatorname{Eq}(X,Y)$ is inhabited.
No univalence principle is assumed.
:::

Work in the 2-category $\mathbf{Cat}_{\mcu}$ fixed in @def:infinity-category-universe.
Each category of structured objects comes with a specified forgetful functor.

## Properties and structures {#sec-property-structure}

::: {.definition #def:property-structure-stuff title="Property, structure, and stuff" defines="property of objects; structure on objects; stuff; replete full subcategory; mcc-p|$\mcc_P$"}
Let $U\colon\mcs\to\mcc$ be a forgetful functor.

- If $U$ is @{term:def:faithful-functor/fully-faithful}, it describes at most a @{term:def:property-structure-stuff} of $\mcc$.

- If $U$ is @{term:def:faithful-functor/faithful}, it describes at most @{term:def:property-structure-stuff/structure-on-objects} of $\mcc$.

- A general $U$ may forget @{term:def:property-structure-stuff/stuff} (see [@BS07, §2; @nlab:stuff_structure_property]).

Repleteness is separate from these conditions.
If $U$ is @{term:def:faithful-functor/fully-faithful}, then it induces an @{term:def:equivalence-of-objects} from $\mcs$ to its @{term:def:replete-subcategory/replete} full @{term:def:replete-subcategory/essential-image} in $\mcc$.
An isomorphism-invariant property $P$ of objects of $\mcc$ defines the @{term:def:property-structure-stuff/replete-full-subcategory} $\mcc_P$ spanned by the objects satisfying $P$.
:::

::: {.proposition #prop:forgetful-homotopy-fibers title="Forgetfulness read from homotopy fibers"}
Let $U\colon\mcs\to\mcc$ be a functor between groupoids.
For $x\in\mcc$, the homotopy @{term:def:fiber-over-point/fiber} $U^{-1}(x)$ is the groupoid of objects $e\in\mcs$ with an @{term:def:isomorphism-of-objects/isomorphism} $U(e)\cong x$, and of @{term:def:cells/morphisms} of $\mcs$ compatible with these @{term:def:isomorphism-of-objects/isomorphisms}.

- If every $U^{-1}(x)$ is a $(-1)$-groupoid, that is, empty or equivalent to a point, then $U$ forgets at most properties.
- If every $U^{-1}(x)$ is a $0$-groupoid, that is, equivalent to a set, then $U$ forgets at most structure.
- If the $U^{-1}(x)$ are arbitrary groupoids, then $U$ forgets @{term:def:property-structure-stuff/stuff}.

[@BS07, §2, Fact 3]
:::

::: {.proof proves="prop:forgetful-homotopy-fibers"}
This is [@BS07, §2, Fact 3].
:::

## Chosen structure

::: {.definition #def:chosen-structure title="Chosen structure as a homotopy fiber" defines="chosen structure; chosen-structures|chosen structures"}
A structure on $X\in\mcc$ is a chosen object of the homotopy @{term:def:fiber-over-point/fiber} of $U\colon\mcs\to\mcc$ over $X$.
Several nonisomorphic choices may lie over the same $X$.
A @{term:def:cells/morphism} in $\mcs$ must preserve the @{term:def:chosen-structure}.

For example, the unit of a @{term:def:semigroup-monoid/monoid} is part of its structure.
Although a two-sided unit is unique when it exists, a @{term:def:semigroup-monoid} homomorphism between unital @{term:def:semigroup-monoid/semigroups} need not preserve it.
Hence $\mathbf{Mon}\to\mathbf{Semigrp}$ is @{term:def:faithful-functor/faithful} and is not full.
:::

## Pseudo-pullbacks {#sec-pullback-cat}

Given functors $F\colon A\to C$ and $G\colon B\to C$, their pseudo-pullback has objects $(a,b,\alpha)$ with $\alpha\colon F(a)\isoto G(b)$ and the evident compatible @{term:def:cells/morphisms}.
It is the 2-categorical @{term:def:pullback-square} up to @{term:def:equivalence-of-objects} (see [@nlab:2-pullback]).

If one leg is an isofibration, its [strict]{.other-sense} @{term:def:pullback-square} presents the pseudo-pullback up to @{term:def:equivalence-of-objects}.
A @{term:def:replete-subcategory/replete} full inclusion is an isofibration [@nlab:isofibration].
Thus [strict]{.other-sense} @{term:def:pullback-square/pullbacks} suffice for @{term:def:replete-subcategory/replete} @{term:def:subcategory/full-subcategories}, while forgetful functors from @{term:def:chosen-structure/chosen-structures} generally require pseudo-pullbacks.

## Pullback of a family {#sec-pullback-general}

Let $U\colon\mcs\to\mcc$ and $F\colon\mcd\to\mcc$ be specified functors.
The structured objects of $\mcd$ obtained from $U$ are given by the pseudo-pullback $\mathcal P$ in the square

::: {.definition #def:axiom-through-functor title="Pulling back structured objects" defines="pullback of structured objects"}

The @{term:def:axiom-through-functor} along $F$ is the upper left category in the following square.

\begin{tikzcd}
\mathcal P
  \arrow[r,"\operatorname{pr}_{\mathcal S}"]
  \arrow[d,"\operatorname{pr}_{\mathcal D}"']
  \arrow[dr,phantom,very near start,"\lrcorner"] &
\mathcal S \arrow[d,"U"]\\
\mathcal D \arrow[r,"F"'] & \mathcal C
\end{tikzcd}

If $U$ is a @{term:def:replete-subcategory/replete} full inclusion, it is an isofibration, and the [strict]{.other-sense} @{term:def:pullback-square} presents this pseudo-pullback up to @{term:def:equivalence-of-objects} (@sec-pullback-cat).
Its objects are exactly the $D\in\mcd$ for which $F(D)$ satisfies the stated property.
:::

## Classifying objects and families {#sec-axiom-classifiers-general}

::: {.definition #def:classifying-object title="Classifying objects and universal families" defines="represented functor; classifying object; universal family; represented-functors|represented functors; represented"}
A functor $H\colon\mcc^{\opop}\to\mcs$ is @{term:def:classifying-object/represented} by $B\in\mcc$ when there is a natural @{term:def:equivalence-of-objects}
$$
\eta\colon H(-)\simeq\operatorname{Map}_{\mcc}(-,B).
$$
The object $B$ is a @{term:def:classifying-object/classifying-object} for $H$.

Suppose $H(X)$ is the space of families of a specified kind over $X$.
The @{term:def:classifying-object/universal-family} $p\colon E\to B$ is the family corresponding under $\eta_B^{-1}$ to $\id_B$.
Naturality identifies @{term:def:pullback-square} of $p$ along $f\colon X\to B$ with the family corresponding to $f$.
:::

::: {.theorem #thm:yoneda title="The Yoneda lemma"}

Let $C$ be locally small, $F\colon C\to\mathbf{Set}$ a functor, and $c\in C$.
[Evaluation]{.other-sense} of a natural transformation at $\id_c$ is a bijection
$$
\operatorname{Nat}\qty{\Hom_C(c,-),\,F}
\;\cong\;
F(c),
\qquad
\alpha\longmapsto\alpha_c(\id_c),
$$
natural in $c$ and in $F$ [@Rie16, Theorem 2.2.4; @Mac98, §III.2].
Consequently the Yoneda embeddings
$$
C\hookrightarrow\mathbf{Set}^{C^{\opop}},
\qquad
C^{\opop}\hookrightarrow\mathbf{Set}^{C}
$$
are @{term:def:faithful-functor/fully-faithful}: natural transformations between @{term:def:classifying-object/represented-functors} correspond to @{term:def:cells/morphisms} between the representing objects [@Rie16, Corollary 2.2.8].
:::

::: {.proof proves="thm:yoneda"}

This is [@Rie16, Theorem 2.2.4; @Mac98, §III.2].
:::

::: {.corollary #cor:representations-unique title="Uniqueness of representations"}

Let $F\colon C^{\opop}\to\mathbf{Set}$ be a presheaf. For any two @{term:def:representable-presheaf/representations} $(X,u)$ and $(Y,v)$ of $F$, there is a unique @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon X\isoto Y$ satisfying $F(\varphi)(v)=u$.
:::

::: {.proof proves="cor:representations-unique"}
The natural @{term:def:isomorphism-of-objects/isomorphism} $(\theta^v)^{-1}\circ\theta^u\colon\Hom_C(-,X)\isoto\Hom_C(-,Y)$ corresponds by @thm:yoneda to a unique @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon X\isoto Y$.
Evaluating at $\id_X$ gives $F(\varphi)(v)=u$.
:::

## Grothendieck construction

For a pseudofunctor $F\colon C^{\opop}\to\mathbf{Cat}$, the Grothendieck construction $\int_C F\to C$ is a fibration.
The @{term:def:category-of-elements} is its $\mathbf{Set}$-valued special case [@nlab:grothendieck_construction].
A general forgetful functor need not arise from a @{term:def:category-of-elements}.

::: {.definition #def:grothendieck-construction title="Categorical families and categories of elements" defines="$F^{\sharp}$; int-b-f-sharp|$\int_B F^{\sharp}$; fiber-over-s|fiber over $s$"}

Let $G\colon c\to b$ be a family in $\mcu$, and write
$$
C:=\operatorname{Dec}_{\mcu}(c),
\qquad
B:=\operatorname{Dec}_{\mcu}(b),
\qquad
G^{\sharp}:=\operatorname{Dec}_{\mcu}(G)\colon C\to B.
$$
It is an $\mathcal M_{\mathrm{cocart}}$-family precisely when it corresponds to a classifying $1$-cell
$$
F\colon b\too b_{\mathcal M_{\mathrm{cocart}}}.
$$
Write @{term:def:grothendieck-construction} for the decoded functor
$$
F^{\sharp}:=\operatorname{Dec}_{\mcu}(F)
\colon B\too\mathbf{Cat}_{\infty,\infty}.
$$
Define its @{term:def:category-of-elements} by the cartesian square

\begin{tikzcd}
\displaystyle\int_BF^{\sharp}
  \arrow[r, "\widetilde F^{\sharp}"]
  \arrow[d, "q_{F^{\sharp}}"']
&
\widetilde{\mathbf{Cat}}_{\infty,\infty}
  \arrow[d, "p_{\mathcal V}"]
\\
B
  \arrow[r, "F^{\sharp}"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathbf{Cat}_{\infty,\infty}.
\end{tikzcd}

Under the chosen strong-classifier and decoding hypotheses, decoding the classifier square identifies $G^{\sharp}$ with $q_{F^{\sharp}}$ over $B$, and hence identifies
$$
C\simeq_B\int_BF^{\sharp}.
$$
For a point $s\colon *\to B$, the @{term:def:fiber-over-point/fiber} over $s$ is $\int_*(F^{\sharp}\circ s)$.
A point of the family over $s$ is a point
$$
x\colon *\too\int_*(F^{\sharp}\circ s).
$$
For $B=*$ and $F^{\sharp}=h_C$, this recovers the points $x\colon *\to C$ of @def:higher-category. On @{term:def:cells/morphisms} the construction transports natural transformations to strong maps of families.
:::

::: {.proposition #prop:no-full-slice-cocartesian-classifier title="The full-slice cocartesian family functor is not representable"}
Already for $(\infty,1)$-categories, the functor taking a [base]{.other-sense} $B$ to the @{term:def:subcategory} of $\mathrm{Cat}_{\infty/B}$ on small cocartesian fibrations is not naturally of the form $\operatorname{Fun}(B,K)$.
:::

::: {.proof proves="prop:no-full-slice-cocartesian-classifier"}
Let $B=D=[1]$. Over a point, the mapping space from $*\to *$ to $D\to *$ is the discrete two-point @{term:def:core/core} of $D$. Their @{term:def:pullback-square/pullbacks} over $B$ are $p=\mathrm{id}_B$ and $q:B\times D\to B$. In the full slice the mapping space from $p$ to $q$ is $\operatorname{Fun}(B,D)^\simeq$, the discrete three-point space consisting of the two @{term:def:diagram/constant-functors} and the identity. These functors have no nonidentity natural @{term:def:isomorphism-of-objects/isomorphisms}.

If a natural @{term:def:representable-presheaf} by $K$ existed, @{term:def:pullback-square} along $B\to *$ would correspond to the constant-diagram functor $K\to\operatorname{Fun}(B,K)$. This functor is @{term:def:faithful-functor/fully-faithful}: a constant diagram on $[1]$ has its value as @{term:def:limit/colimit}, so the @{term:def:limit/colimit} @{term:def:adjunction} identifies the mapping spaces between constant diagrams with those in $K$. It cannot change the above two-point space into a three-point space. This contradiction proves the claim.

The extra full-slice map is the diagonal section $i\mapsto(i,i)$. An arrow $(u,v)$ in $B\times D$ is cocartesian over $B$ exactly when $v$ is @{term:def:equivalence-of-categories/invertible}: compare it with the available cocartesian arrow $(u,\mathrm{id})$ using the universal property. The diagonal does not preserve this structure.
:::

## Operations and endomorphism operads {#sec-operations}

Let $\mcc$ have finite products.
An $n$-ary operation on $X\in\mcc$ is a @{term:def:cells/morphism}
$$
\mu\colon X^{\times n}\too X.
$$
For fixed $X$, these @{term:def:cells/morphisms} form the arity-$n$ term of the cartesian endomorphism operad $\Endo_{\mcc}(X)$.
Composition is substitution of operations, and the symmetric-group action permutes the factors.

For an arbitrary @{term:def:cells/morphism} $X\to Y$, neither precomposition nor postcomposition defines a map $\Hom(X^n,X)\to\Hom(Y^n,Y)$.
Consequently the assignment $X\mapsto\Hom(X^n,X)$ is not a presheaf on $\mcc$.
Categories of algebras instead use operations and structure-preserving @{term:def:cells/morphisms}, as in @sec-named-categories.

## Equations and coherence {#sec-filled-diagrams}

An equation between terms is equality of two @{term:def:globular-boundary/parallel} @{term:def:cells/morphisms} obtained by composing the specified operations.
In a 2-category, a weak version may instead include a chosen @{term:def:equivalence-of-categories/invertible} 2-cell between the composites; its coherence laws are further equations between 2-cells.

An operad $\mathcal O$ specifies operations, symmetric-group actions, units, and composition.
An $\mathcal O$-algebra is defined by a @{term:def:cells/morphism} of operads $\mathcal O\to\Endo_{\mcc}(X)$.
