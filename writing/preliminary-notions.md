# Preliminary notions {#sec-preliminary-notions}

## Fields and roots of unity

::: {.definition #def:degree-of-polynomial title="Degree of a polynomial" defines="degree of a polynomial; degree|degree; degrees"}

For a nonzero polynomial $f=\sum_{i=0}^{n}a_iX^i$ with $a_n\ne0$, the @{term:def:degree-of-polynomial/degree} of $f$ is $n$, the largest [exponent]{.other-sense} occurring in $f$ [@Lan05, Ch. II, §3].
In several variables the total @{term:def:degree-of-polynomial/degree} is the largest sum of [exponents]{.other-sense} of a monomial with nonzero coefficient. For a homogeneous polynomial each such sum gives the same @{term:def:degree-of-polynomial/degree}.
:::

::: {.definition #def:algebraically-closed-field title="Algebraically closed field" defines="algebraically closed field; algebraically-closed|algebraically closed"}

A field $k$ is @{term:def:algebraically-closed-field/algebraically-closed} if every polynomial in $k[X]$ of @{term:def:degree-of-polynomial/degree} $\ge1$ has a root in $k$ [@Lan05, Ch. IV, §1].
:::

::: {.definition #def:degree-of-field-extension title="Degree of a field extension" defines="degree of a field extension; e-f|$[E:F]$; degree|degree"}

For an extension field $E$ of a field $F$, the @{term:def:degree-of-field-extension/degree} $[E:F]$ is the dimension of $E$ as a vector space over $F$, possibly infinite [@Lan05, Ch. V, §1].
:::

::: {.definition #def:primitive-root-of-unity title="Primitive root of unity" defines="primitive root of unity; m-th-root-of-unity|$m$-th root of unity; primitive-m--th-root-of-unity|primitive $m$-th root of unity; primitive"}

Let $k$ be a field.
An element $\zeta\in k$ with $\zeta^m=1$ for some integer $m\ge1$ is an $m$-th root of unity.
If $m$ is not divisible by the @{term:def:characteristic-of-field/characteristic} of $k$ (@def:characteristic-of-field), the $m$-th roots of unity in an algebraic closure of $k$ form a @{term:def:group/cyclic} @{term:def:group/group} of order $m$, and a generator of it is a @{term:def:primitive-root-of-unity/primitive-m--th-root-of-unity}, that is, an $m$-th root of unity of [exact]{.other-sense} multiplicative order $m$ [@Lan05, Ch. VI, §3].
:::

::: {.definition #def:maximal-real-subfield-cyclotomic title="Maximal real subfield of a cyclotomic field" defines="maximal real subfield of a cyclotomic field; maximal totally real subfield of a cyclotomic field; k-plus|$K^+$; maximal-real-subfield|maximal real subfield"}

Let $\zeta_n$ be a @{term:def:primitive-root-of-unity/primitive} $n$-th root of unity (@def:primitive-root-of-unity) in $\bC$ and let $K=\bQ(\zeta_n)$ be the cyclotomic field of $n$-th roots of unity.
Complex conjugation restricts to the automorphism $\zeta_n\mapsto\zeta_n^{-1}$ of $K$.
The subfield of real elements of $K$ is $K^+=\bQ(\zeta_n+\zeta_n^{-1})$, the @{term:def:maximal-real-subfield-cyclotomic/maximal-real-subfield} of $K$ [@DF04, §14.5, Exercise 7].
:::

## Topology and schemes

::: {.definition #def:locally-closed-subset title="Locally closed subset" defines="locally closed subset; locally closed"}
A subset of a topological space is @{term:def:locally-closed-subset/locally-closed} if it is an open subset of its closure, or, equivalently, if it is the intersection of an open set with a @{term:def:closed-subset/closed-set} (see [@Har77, Chapter I, Ex. 3.10]).
:::

::: {.definition #def:irreducible-closed-subset title="Irreducible closed subset" defines="irreducible closed subset; irreducible subset; irreducible; irreducible closed subsets"}
A nonempty subset $Y$ of a topological space $X$ is @{term:def:irreducible-closed-subset/irreducible} if it cannot be expressed as the union $Y=Y_1\cup Y_2$ of two proper subsets, each one of which is @{term:def:closed-subset/closed} in $Y$. The empty set is not @{term:def:irreducible-closed-subset/irreducible} (see [@Har77, Chapter I, §1]). An @{term:def:irreducible-closed-subset} of $X$ is a @{term:def:closed-subset} of $X$ that is @{term:def:irreducible-closed-subset/irreducible}.
:::

::: {.definition #def:closed-analytic-subset title="Closed analytic subset" defines="closed analytic subset; analytic subset; closed analytic subsets; analytic subsets"}
Let $X$ be a complex manifold and let $Z\subset X$ be a @{term:def:closed-subset}. Then $Z$ is an @{term:def:closed-analytic-subset/analytic-subset} of $X$ if $X$ admits a covering by open sets $U\subset X$ such that $U\cap Z$ is the zero locus of holomorphic functions $f_1,\dots,f_N\in\Gamma(U,\mathcal O_U)$ [@Voi07a, §11.1.1, Def. 11.2].
:::

## Locally ringed spaces and atlases

::: {.definition #def:stalk title="Stalks" defines="stalk of a sheaf; stalk; stalks|stalks; fibre; fibres"}

Let $X$ be a topological space, $x\in X$, and $\mathcal F$ a presheaf of sets on $X$.
The @{term:def:stalk/stalk} of $\mathcal F$ at $x$ is
$$
\mathcal F_x=\operatorname{colim}_{x\in U}\mathcal F(U),
$$
where the @{term:def:limit/colimit} is over the open neighbourhoods $U$ of $x$, partially ordered by reverse inclusion, with transition maps the restriction maps of $\mathcal F$ [@The25, Tag 0078].
A sheaf, and in particular a local system, has a @{term:def:stalk/stalk} at each point by this definition. For a local system we also call this @{term:def:stalk/stalk} its @{term:def:stalk/fibre} at $x$.
:::

::: {.definition #def:smooth-manifold title="Smooth manifolds as locally ringed spaces" defines="$\mathsf{LRS}_{\bR}$; standard local model; m-n|$M_n$; smooth atlas; smooth manifold; smooth-manifolds|smooth manifolds"}

Let $\mathsf{LRS}_{\bR}$ denote the category of locally $\bR$-ringed spaces: topological spaces equipped with a sheaf of $\bR$-algebras whose @{term:def:stalk/stalks} are local rings [@nlab:locally_ringed_space].
The @{term:def:smooth-manifold/standard-local-model} of dimension $n$ is
$$
M_n := (\bR^n,\, C^\infty_{\bR^n}),
$$
the @{term:def:euclidean-structure/initial-euclidean-space} with its sheaf of smooth real-valued functions.

A @{term:def:smooth-manifold/smooth-atlas} for an object $X \in \mathsf{LRS}_{\bR}$ is a @{term:def:cells/morphism} $p\colon U \to X$ such that:

1. $U$ is isomorphic to a coproduct of local models: $U \cong \coprod_{i \in I} M_{n_i}$.

2. For every component inclusion $\iota_i\colon M_{n_i} \hookrightarrow U$, the composite $p \circ \iota_i\colon M_{n_i} \to X$ is an open immersion.

3. $p$ is an effective epimorphism: it is the coequalizer of its @{term:def:kernel-cokernel} pair
   $$
   U \times_X U \;\rightrightarrows\; U \;\xrightarrow{p}\; X.
   $$

A @{term:def:smooth-manifold/smooth-manifold} is an object $X \in \mathsf{LRS}_{\bR}$ whose underlying topological space is Hausdorff and second countable and which admits a [smooth atlas]{.other-sense} [@nlab:effective_epimorphism; @nlab:smooth_manifold].

The object $U$ is the disjoint union of charts.
The fibered product $U \times_X U$ represents the pairwise intersections of charts in $X$.
The two projections $\pi_1, \pi_2\colon U \times_X U \to U$ encode the transition functions.
The coequalizer condition forces $X$ to be the @{term:def:limit/colimit} obtained from charts glued along their transitions.
:::

::: {.definition #def:scheme-as-lrs title="Schemes as locally ringed spaces" defines="$\mathsf{LRS}$; m-a|$M_A$; Zariski atlas; scheme; schemes|schemes; initial-scheme|Scheme; initial-schemes|Schemes"}

Let $\mathsf{LRS}$ denote the category of all locally ringed spaces.
The local models are affine @{term:def:scheme-as-lrs/schemes}: for a @{term:def:operation-axioms/commutative} ring $A$, write
$$
M_A := (\Spec(A),\, \mathcal{O}_{\Spec(A)}).
$$
A @{term:def:scheme-as-lrs/zariski-atlas} for an object $X \in \mathsf{LRS}$ is a @{term:def:cells/morphism} $p\colon U \to X$ such that:

1. $U$ is isomorphic to a coproduct of affine @{term:def:scheme-as-lrs/schemes}: $U \cong \coprod_{i \in I} M_{A_i}$.

2. For every component inclusion $\iota_i\colon M_{A_i} \hookrightarrow U$, the composite $p \circ \iota_i\colon M_{A_i} \to X$ is an open immersion.

3. $p$ is an effective epimorphism: it is the coequalizer of its @{term:def:kernel-cokernel} pair
   $$
   U \times_X U \;\rightrightarrows\; U \;\xrightarrow{p}\; X.
   $$

A @{term:def:scheme-as-lrs/scheme} is an object $X \in \mathsf{LRS}$ that admits a @{term:def:scheme-as-lrs/zariski-atlas}.

The intersection of two affine open subschemes need not be affine.
The fibered product $U \times_X U$ encodes the scheme-theoretic intersections of the affine covers without requiring the intersections themselves to be local models.
:::

::: {.proposition #prop:lrs-open-atlas title="Open gluing in locally ringed spaces"}

Let $X$ be a locally ringed space (respectively a locally $\bR$-ringed space), and let $p\colon U=\coprod_i U_i\to X$ have open-immersion components $U_i\to X$.
The following are equivalent:

1. The @{term:def:codomain-of-a-map/images} of the $U_i$ cover $X$.
2. $p$ is an effective epimorphism.
3. $p$ is an epimorphism.
:::

::: {.proof proves="prop:lrs-open-atlas"}

If the @{term:def:codomain-of-a-map/images} cover, a @{term:def:cells/morphism} $U\to Y$ equalizing the projections of $U\times_X U$ is a family of @{term:def:cells/morphisms} $U_i\to Y$ agreeing on $U_i\times_X U_j$.
The continuous maps and the homomorphisms of structure sheaves glue uniquely on the open cover.
The homomorphism on each @{term:def:stalk/stalk} is local because it is local on a chart containing that point.
This gives the unique @{term:def:cells/morphism} $X\to Y$ factoring the family, hence (1) implies (2).
Every coequalizer is an epimorphism, so (2) implies (3).

For (3) implies (1), write $V=\bigcup_i p(U_i)$ and suppose $V\ne X$.
Glue two copies of $X$ along the open subspace $V$, identifying their structure sheaves by the identity on $V$.
The resulting space $Y$ is locally ringed (and locally $\bR$-ringed in the relative case): every point lies in an open copy of $X$, with the same @{term:def:stalk/stalk}.
The two inclusions $X\rightrightarrows Y$ agree after composition with $p$ but differ at every point of $X\setminus V$, contradicting epimorphy.
:::

Thus the @{term:def:scheme-as-lrs/zariski-atlas} of @def:scheme-as-lrs is equivalent to an affine open covering, and the [smooth atlas]{.other-sense} of @def:smooth-manifold is equivalent to an open covering by smooth local models.
Hausdorffness and second countability do not follow from this atlas condition: the line with two origins, obtained by gluing two copies of $M_1$ along $\bR\setminus\{0\}$, admits such an atlas but its two origins have no disjoint neighborhoods.
An uncountable disjoint union of copies of $M_1$ is Hausdorff and admits such an atlas, but a countable @{term:def:based-module} cannot meet every nonempty open component with a @{term:def:based-module} element contained in that component.

::: {.definition #def:representable-morphism title="Representable morphisms of stacks" defines="representable morphism; representable; initial-representable|Representable"}

A @{term:def:cells/morphism} of stacks $\mathcal X\to\mathcal Y$ is @{term:def:representable-morphism/representable} by spaces of a specified kind if for each test space $T$ and object $T\to\mathcal Y$, the $2$-fibre product $T\times_{\mathcal Y}\mathcal X$ is equivalent over $T$ to such a space. For algebraic stacks, $T$ ranges over @{term:def:scheme-as-lrs/schemes} and the spaces are algebraic spaces unless @{term:def:scheme-as-lrs/schemes} are specified [@stacks-04SX]. For topological stacks both are topological spaces [@Noo05, Definition 4.2]. The analytic version uses analytic spaces.
:::

::: {.definition #def:grothendieck-topology-generalization title="Generalization by Grothendieck topology" defines="admissible morphism; mca--atlas|$\mca$-atlas; admissible morphisms"}

Fix a category $\mcc$ of locally ringed spaces, a class $\mcl$ of local models, and a class $\mca$ of @{term:def:grothendieck-topology-generalization/admissible-morphisms}.
A @{term:def:grothendieck-topology-generalization/mca--atlas} for $X \in \mcc$ is an effective epimorphism $p\colon \coprod_{i \in I} L_i \to X$ with each $L_i \in \mcl$ and each component an $\mca$-morphism.
The @{term:def:smooth-manifold/smooth-atlas} uses $\mcl = \{M_n\}_{n \geq 0}$ and $\mca =$ open immersions in $\mathsf{LRS}_{\bR}$.
:::

A Grothendieck pretopology requires a choice of covering families satisfying the @{term:def:isomorphism-of-objects/isomorphism}, base-change and composition axioms [@stacks-03NH], not just a class of @{term:def:grothendieck-topology-generalization/admissible-morphisms}.
For algebraic spaces and stacks, the ambient category and the reconstruction of the object from its atlas also change.

Fix a @{term:def:base-scheme} $S$. Write $\mathrm{Sch}/S$ for the category of @{term:def:scheme-as-lrs/schemes} over $S$ and use the fppf topology for the descent of algebraic spaces and algebraic stacks.
The @{term:def:scheme-as-lrs/scheme}, algebraic-space and stack atlas conditions are:

| Geometric object | Ambient category | Diagonal | Atlas |
| --- | --- | --- | --- |
| @{term:def:scheme-as-lrs/initial-scheme} | Locally ringed spaces | — | @{term:def:scheme-as-lrs/zariski-atlas} by affine @{term:def:scheme-as-lrs/schemes} |
| Algebraic space over $S$ | fppf sheaves of sets on $\mathrm{Sch}/S$ | @{term:def:representable-morphism/initial-representable} by @{term:def:scheme-as-lrs/schemes} | @{term:def:representable-morphism/initial-representable}, surjective étale map from a @{term:def:scheme-as-lrs/scheme} |
| Deligne–Mumford stack over $S$ | fppf stacks in groupoids on $\mathrm{Sch}/S$ | @{term:def:representable-morphism/initial-representable} by algebraic spaces | @{term:def:representable-morphism/initial-representable} by algebraic spaces, surjective étale map from a @{term:def:scheme-as-lrs/scheme} |
| Algebraic (Artin) stack over $S$ | fppf stacks in groupoids on $\mathrm{Sch}/S$ | @{term:def:representable-morphism/initial-representable} by algebraic spaces | @{term:def:representable-morphism/initial-representable} by algebraic spaces, surjective smooth map from a @{term:def:scheme-as-lrs/scheme} |

The last three rows use the definitions in [@stacks-025X; @stacks-03YO; @stacks-026O].
Representability of a diagonal is tested by @{term:def:pullback-square} along maps from @{term:def:scheme-as-lrs/schemes} into its @{term:def:globular-boundary/target}; the stated properties of atlas @{term:def:cells/morphisms} are tested after @{term:def:pullback-square/base-change} by @{term:def:scheme-as-lrs/schemes}.
An fpqc sheaf, by contrast, means a sheaf on the fpqc site, whose coverings include single faithfully [flat]{.other-sense} quasi-compact @{term:def:cells/morphisms} (see [@stacks-022B]); the sheaf condition does not impose an atlas or a @{term:def:representable-morphism/representable} diagonal.

::: {.proposition #prop:etale-equivalence-relation-atlas title="Reconstruction of algebraic spaces"}

For an algebraic space $X$ over $S$ with surjective étale atlas $U\to X$ from a @{term:def:scheme-as-lrs/scheme}, the @{term:def:pullback-square/fibre-product} $R=U\times_X U$ is a @{term:def:scheme-as-lrs/scheme} and
$$
(s,t)\colon R \hookrightarrow U\times_S U
$$
is an étale @{term:def:equivalence-relation}. The [comparison]{.other-sense} $U/R\to X$ from the quotient sheaf is an @{term:def:isomorphism-of-objects/isomorphism}.
Conversely, every étale @{term:def:equivalence-relation} $R\rightrightarrows U$ in @{term:def:scheme-as-lrs/schemes} over $S$ presents an algebraic space $U/R$ with surjective étale atlas $U\to U/R$.
:::

::: {.proof proves="prop:etale-equivalence-relation-atlas"}

Representability of the diagonal makes $R$ a @{term:def:scheme-as-lrs/scheme}, and since $X$ is a sheaf of sets the relation on $U(T)$ is equality of the @{term:def:codomain-of-a-map/images} in $X(T)$ for every test @{term:def:scheme-as-lrs/scheme} $T$.
Both projections are étale by @{term:def:pullback-square/base-change}.
Every section of $X$ admits local lifts to $U$ for the fppf topology, and two lifts of a section are related by $R$.
Therefore the fppf sheafification of the presheaf $T\mapsto U(T)/R(T)$, where the quotient is by this @{term:def:equivalence-relation}, maps bijectively onto $X$: local surjectivity gives surjectivity as a sheaf, and equality of local lifts modulo $R$ gives injectivity as a sheaf.
The converse is [@stacks-02WW].
:::

::: {.proposition #prop:stack-atlas-groupoid title="Reconstruction of algebraic stacks"}

Let $\mathcal X$ be an algebraic stack over $S$ and $U\to\mathcal X$ a surjective [smooth atlas]{.other-sense} from a @{term:def:scheme-as-lrs/scheme} (étale if $\mathcal X$ is Deligne–Mumford).
The $2$-fibre product
$$
R=U\times_{\mathcal X}U
$$
is an algebraic space, and $R\rightrightarrows U$ is a smooth (respectively étale) groupoid in algebraic spaces over $S$.
The [comparison]{.other-sense} from the quotient stack
$$
[U/R]\longrightarrow\mathcal X
$$
is an @{term:def:equivalence-of-objects}.
Conversely, a groupoid $R\rightrightarrows U$ in algebraic spaces over $S$ with $U$ a @{term:def:scheme-as-lrs/scheme} and with both projections smooth (respectively étale) presents an algebraic stack (respectively Deligne–Mumford stack) with atlas $U\to[U/R]$.
:::

::: {.proof proves="prop:stack-atlas-groupoid"}

Representability of the diagonal gives the algebraic space $R$.
For a @{term:def:scheme-as-lrs/scheme} $T$, an element of $R(T)$ consists of $a,b\colon T\to U$ and an @{term:def:isomorphism-of-objects/isomorphism} between their @{term:def:codomain-of-a-map/images} in $\mathcal X(T)$; composition, identities and inverses are those of the @{term:def:isomorphism-of-objects/isomorphisms}.
@{term:def:pullback-square/initial-base-change} of the atlas gives the stated properties of $s,t$.
In contrast to the sheaf-of-sets case, the @{term:def:cells/morphism} $(s,t)\colon R\to U\times_S U$ need not be a monomorphism.

The quotient stack is the fppf stackification of the groupoid-valued prestack with objects $U(T)$ and arrows $R(T)$.
Every object of $\mathcal X(T)$ lifts fppf-locally to $U$, by surjectivity and smoothness of the atlas.
The @{term:def:isomorphism-of-objects/isomorphisms} identifying the lifts on overlaps are arrows of $R$, and their cocycle identity is exactly the composition law of the groupoid.
Effectivity of descent for objects in a stack yields a global object from such local data.
Moreover, the @{term:def:isomorphism-of-objects/isomorphisms} between two local lifts are precisely the arrows of $R$ with their prescribed endpoints; these satisfy sheaf descent, so compatible local @{term:def:isomorphism-of-objects/isomorphisms} glue uniquely.
It follows that the [comparison]{.other-sense} is essentially surjective and @{term:def:faithful-functor/fully-faithful} on each @{term:def:fiber-over-point/fibre} groupoid.

For the converse, the diagonal of $[U/R]$ is @{term:def:representable-morphism/representable} by algebraic spaces and $U\to[U/R]$ is @{term:def:representable-morphism/representable}, smooth and surjective by [@stacks-04TJ].
When $s,t$ are étale, the atlas is étale as well: after the surjective smooth @{term:def:pullback-square/base-change} by the atlas itself its @{term:def:pullback-square} is a projection $R\to U$, and étaleness is local on the @{term:def:globular-boundary/target} for the fppf topology.
This gives the Deligne–Mumford case.
:::

The smoothness assumption in the groupoid presentation can also be relaxed: if $R\rightrightarrows U$ is a groupoid in algebraic spaces with both projections [flat]{.other-sense} and @{term:def:finite-presentation/locally-of-finite-presentation}, then $[U/R]$ is an algebraic stack [@stacks-06FI].
This is a theorem about the fppf quotient stack; it does not assert an [ordinary]{.other-sense} coequalizer in locally ringed spaces.

::: {.example #ex:classifying-stack-atlas title="An étale atlas whose ordinary coequalizer loses automorphisms"}

Over $k=\bC$, let $G$ be the constant @{term:def:group-object/group} @{term:def:scheme-as-lrs/scheme} associated to $C_2$, and let $BG$ denote the stack of $G$-torsors and equivariant @{term:def:isomorphism-of-objects/isomorphisms}, equivalently $[\Spec k/G]$ [@stacks-04UV].
The map $U=\Spec k\to BG$ classifying the trivial torsor is a surjective étale atlas: its @{term:def:pullback-square/base-change} along a @{term:def:cells/morphism} $T\to BG$ classifying a torsor $P$ is the @{term:def:scheme-as-lrs/scheme} of trivializations of $P$, itself a $G$-torsor and hence finite étale and surjective over $T$.
Its Čech groupoid is
$$
U\times_{BG}U\cong G \;\rightrightarrows\; \Spec k.
$$
Both [structure maps]{.other-sense} are the same, so their [ordinary]{.other-sense} coequalizer in locally ringed spaces is $\Spec k$, with coequalizer map the identity.
But the trivial torsor has @{term:def:endomorphism-monoid/automorphism-group} $G(k)\cong C_2$ in $BG(k)$.
Any functor @{term:def:classifying-object/represented} by a locally ringed space is set-valued, and its values regarded as groupoids have only identity automorphisms.
Since @{term:def:equivalence-of-objects/equivalences} of groupoids preserve @{term:def:endomorphism-monoid/automorphism-groups}, $BG$ is not @{term:def:classifying-object/represented} by any locally ringed space.
The quotient stack of this groupoid is $BG$, not the [ordinary]{.other-sense} coequalizer.
:::

## Morphisms of schemes

::: {.definition #def:closed-subscheme title="Closed immersion and closed subscheme" defines="closed subscheme; closed immersion; closed immersions"}
A @{term:def:closed-subscheme/closed-immersion} is a @{term:def:cells/morphism} $f\colon Y\to X$ of @{term:def:scheme-as-lrs/schemes} such that $f$ induces a homeomorphism of $\operatorname{sp}(Y)$ onto a @{term:def:closed-subset} of $\operatorname{sp}(X)$, and the induced map $f^\#\colon\mathcal O_X\to f_*\mathcal O_Y$ of sheaves on $X$ is surjective. A @{term:def:closed-subscheme} of a @{term:def:scheme-as-lrs/scheme} $X$ is an @{term:def:equivalence-relation/equivalence-class} of @{term:def:closed-subscheme/closed-immersions}, where $f\colon Y\to X$ and $f'\colon Y'\to X$ are equivalent if there is an @{term:def:isomorphism-of-objects/isomorphism} $i\colon Y'\to Y$ with $f'=f\circ i$ [@Har77, Chapter II, §3].
A @{term:def:closed-subscheme/closed-immersion} defined by an ideal sheaf whose powers eventually vanish is a @{term:def:nilpotency-index/nilpotent} thickening.
:::

::: {.definition #def:base-scheme title="Scheme over a base scheme" defines="base scheme; scheme-over-s|scheme over $S$; s-morphism|$S$-morphism; base; base change; fibre; fiber; geometric fibre; geometric fiber; fibre product; fiber product; fibers; fibres; fibre products; initial-fibre|Fibre; base changes; geometric fibres; bases; initial-base-change|Base change; base schemes; horizontal; structure map; horizontal sections; initial-fibres|Fibres"}
Let $S$ be a fixed @{term:def:scheme-as-lrs/scheme}. A @{term:def:base-scheme/scheme-over-s} is a @{term:def:scheme-as-lrs/scheme} $X$ together with a @{term:def:cells/morphism} $X\to S$. If $X$ and $Y$ are @{term:def:scheme-as-lrs/schemes} over $S$, a @{term:def:cells/morphism} of $X$ to $Y$ as @{term:def:scheme-as-lrs/schemes} over $S$, also called an @{term:def:base-scheme/s-morphism}, is a @{term:def:cells/morphism} $f\colon X\to Y$ compatible with the given @{term:def:cells/morphisms} to $S$ [@Har77, Chapter II, §3]. The @{term:def:scheme-as-lrs/scheme} $S$ is the @{term:def:base-scheme}, as in [@Har77, Chapter II, §3, base extension].

For $S'\to S$, the @{term:def:base-scheme/base-change} of $X$ to $S'$ is the @{term:def:base-scheme/fibre-product} $X\times_S S'\to S'$ of @def:pullback-square.
For $s\in S$ take $S'=\Spec\kappa(s)$ to obtain the @{term:def:base-scheme/fibre} $X_s$. Taking $S'$ to be the spectrum of an @{term:def:algebraically-closed-field/algebraically-closed} extension of $\kappa(s)$ gives a @{term:def:base-scheme/geometric-fibre} over $s$, as in [@Har77, Ch. II, §3].

For $X\to S$ with $S$ integral, an @{term:def:irreducible-closed-subset/irreducible} component of a divisor on $X$ is @{term:def:base-scheme/horizontal} if it dominates $S$. A divisor is @{term:def:base-scheme/horizontal} if all its components are @{term:def:base-scheme/horizontal}.
:::

::: {.definition #def:flat-morphism title="Flatness over a base" defines="flat morphism; flat; initial-flat|Flat"}
Let $f\colon X\to S$ be a @{term:def:cells/morphism} of @{term:def:scheme-as-lrs/schemes}. A quasi-coherent sheaf $\mathcal F$ on $X$ is @{term:def:flat-morphism/flat} over $S$ if, for each $x\in X$, tensoring with $\mathcal F_x$ over $\mathcal O_{S,f(x)}$ [preserves]{.other-sense} injections. The map $f$ is a @{term:def:flat-morphism} if $\mathcal O_X$ has this property [@stacks-01U3]. For a @{term:def:cells/morphism} of algebraic spaces, test flatness on étale charts of the @{term:def:codomain-of-a-map/source} and @{term:def:codomain-of-a-map/target} (see [@stacks-03MK]).
:::

::: {.definition #def:finite-presentation-of-morphism title="Finite presentation over a base" defines="finite presentation; locally of finite presentation; finitely presented; initial-finite-presentation|Finite presentation"}
A @{term:def:cells/morphism} $f\colon X\to S$ of @{term:def:scheme-as-lrs/schemes} is @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} if every $x\in X$ has an affine neighbourhood $\Spec A$ mapping into an affine open $\Spec R\subseteq S$ such that $A$ has finitely many generators and relations as an $R$-algebra. For algebraic spaces one tests this condition on étale charts. In either case $f$ is @{term:def:finite-presentation-of-morphism/finitely-presented}, or of @{term:def:finite-presentation-of-morphism}, if it also satisfies quasi-compactness and quasi-separatedness [@stacks-01TP; @stacks-03XP].
:::

::: {.definition #def:regular-scheme title="Regular scheme" defines="regular scheme; regular; nonsingular"}
A @{term:def:scheme-as-lrs/scheme} is @{term:def:regular-scheme/regular} if all of its local rings are @{term:def:regular-scheme/regular} local rings [@Har77, Chapter II, Rem. 6.11.1A].
:::

::: {.definition #def:projective-variety title="Projective variety" defines="projective variety; projective algebraic variety; quasi-projective variety; quasiprojective variety; abstract variety; quasi-projective varieties; projective; initial-projective|Projective"}
Let $k$ be an @{term:def:algebraically-closed-field}. A @{term:def:projective-variety} is an @{term:def:irreducible-closed-subset/irreducible} algebraic set in $\mathbf P^n$, with the induced topology. An open subset of a @{term:def:projective-variety} is a @{term:def:projective-variety/quasi-projective-variety}, as in [@Har77, Chapter I, §2]. An @{term:def:projective-variety/abstract-variety} is an integral separated @{term:def:scheme-as-lrs/scheme} of finite type over $k$. The varieties of Chapter I of [@Har77] are identified with their associated @{term:def:scheme-as-lrs/schemes}, which are abstract varieties [@Har77, Chapter II, §4, Def. and Rem. 4.10.1].
:::

::: {.definition #def:closed-subvariety title="Closed subvariety" defines="closed subvariety; subvariety; reduced induced closed subscheme structure"}
If $X$ is a @{term:def:projective-variety/quasi-projective-variety} and $Y\subset X$ is an @{term:def:irreducible-closed-subset/irreducible} @{term:def:locally-closed-subset}, then $Y$ with the induced structure is a @{term:def:closed-subvariety/subvariety} of $X$ [@Har77, Chapter I, Ex. 3.10]. It is a @{term:def:closed-subvariety} if $Y$ is a @{term:def:closed-subset} of $X$. For a @{term:def:closed-subset} $Y$ of a @{term:def:scheme-as-lrs/scheme} $X$, the smallest of the @{term:def:closed-subscheme} structures on $Y$ is the @{term:def:closed-subvariety/reduced-induced-closed-subscheme-structure}, as in [@Har77, Chapter II, Example 3.2.6].
:::

::: {.definition #def:relative-evaluation title="Evaluation and base change of sections" defines="evaluation map; evaluation; commutes; initial-evaluation|Evaluation"}

For a @{term:def:cells/morphism} $f\colon X\to S$ of ringed spaces and an $\mathcal O_X$-module $\mathcal F$, the @{term:def:relative-evaluation} is the counit
$$
f^*f_*\mathcal F\longrightarrow\mathcal F
$$
of the @{term:def:adjunction} $f^*\dashv f_*$. It sends $a\otimes s$ locally to $a\,s$. On a variety over a field this evaluates global sections.

For a @{term:def:base-scheme/base-change} $g\colon S'\to S$ write $X'=X\times_S S'$ with projections $g'\colon X'\to X$ and $f'\colon X'\to S'$. Pulling back @{term:def:relative-evaluation/evaluation} along $g'$ and taking its @{term:def:adjunction/adjoint} gives
$$
g^* f_*\mathcal F\longrightarrow f'_*g'^*\mathcal F.
$$
We say that formation of $f_*\mathcal F$ @{term:def:relative-evaluation/commutes} with this @{term:def:base-scheme/base-change} if the displayed map is an @{term:def:isomorphism-of-objects/isomorphism}. For other constructions the same phrase means that the natural map comparing the two orders of construction and @{term:def:base-scheme/base-change} is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.definition #def:finite-locally-free-module title="Locally free and finite locally free module" defines="finite locally free module; finite locally free; locally free module; locally free sheaf; locally free; invertible sheaf; invertible; rank; fiber; fibers; fibre; ranks"}
Let $(X,\mathcal O_X)$ be a ringed space and let $\mathcal F$ be a sheaf of $\mathcal O_X$-modules. Then $\mathcal F$ is @{term:def:finite-locally-free-module/locally-free} if for every point $x\in X$ there exist a set $I$ and an open neighbourhood $x\in U\subset X$ such that $\mathcal F|_U$ is isomorphic to $\bigoplus_{i\in I}\mathcal O_X|_U$ as an $\mathcal O_X|_U$-module. It is @{term:def:finite-locally-free-module/finite-locally-free} if the [index]{.other-sense} sets $I$ can be chosen finite [@The25, Definition 17.14.1, Tag 01C6].
For a @{term:def:finite-locally-free-module/locally-free} $\mathcal O_X$-module on a @{term:def:scheme-as-lrs/scheme}, the @{term:def:finite-locally-free-module/rank} at $x$ is the dimension of its @{term:def:base-scheme/fibre} over $\kappa(x)$. This is the size of a local @{term:def:based-module} at $x$. A @{term:def:finite-locally-free-module/locally-free-module} of @{term:def:finite-locally-free-module/rank} one is an @{term:def:finite-locally-free-module/invertible-sheaf} or line bundle.
:::

::: {.definition #def:ample-line-bundle title="Ample and relatively ample line bundles" defines="ample; relatively ample; very ample; ample line bundle; ample class; initial-very-ample|Very ample; ample classes; initial-ample|Ample"}
A line bundle $L$ on a @{term:def:scheme-as-lrs/scheme} $X$ is @{term:def:ample-line-bundle} if $X$ is quasi-compact and admits a cover by affine opens $X_s$ on which a section $s$ of some $L^{\otimes n}$, $n>0$, does not vanish. Here $X_s$ is the entire nonvanishing locus of $s\in\Gamma(X,L^{\otimes n})$ [@stacks-01PS]. A Cartier divisor is @{term:def:ample-line-bundle} when its associated line bundle is @{term:def:ample-line-bundle}. Its numerical class is then an @{term:def:ample-line-bundle/ample-class}.

For $f\colon X\to S$, call $L$ @{term:def:ample-line-bundle/relatively-ample} if $f$ is quasi-compact and $L$ is @{term:def:ample-line-bundle} over every affine open of $S$. It is @{term:def:ample-line-bundle/very-ample} over $S$ if an immersion $i\colon X\to\mathbf P_S(\mathcal E)$ over $S$ for some quasi-coherent $\mathcal E$ gives $L\simeq i^*\mathcal O(1)$ [@stacks-01VH; @stacks-01VM]. For algebraic spaces, relative ampleness requires that $f$ be @{term:def:representable-morphism/representable} by @{term:def:scheme-as-lrs/schemes} and that the line bundle be @{term:def:ample-line-bundle/relatively-ample} after every @{term:def:base-scheme/base-change} by a @{term:def:scheme-as-lrs/scheme} (see [@stacks-0D30]).
:::

::: {.definition #def:projective-morphism-of-schemes title="Projective space and projective morphism" defines="projective space; projective-n-space|projective $n$-space; projective morphism of schemes; projective morphism; projective-n-space-over-y|projective $n$-space over $Y$; projective; projective spaces"}
For a @{term:def:scheme-as-lrs/scheme} $Y$, @{term:def:projective-morphism-of-schemes/projective-n-space-over-y} is $\mathbf P^n_Y=\mathbf P^n_{\mathbf Z}\times_{\operatorname{Spec}\mathbf Z}Y$. A @{term:def:cells/morphism} $f\colon X\to Y$ of @{term:def:scheme-as-lrs/schemes} is @{term:def:projective-morphism-of-schemes/projective} if it factors as a @{term:def:closed-subscheme/closed-immersion} $X\to\mathbf P^n_Y$ for some $n$ followed by the projection $\mathbf P^n_Y\to Y$ [@Har77, Chapter II, §4].
:::

::: {.definition #def:degree-of-finite-morphism title="Degree of a finite morphism of curves" defines="degree of a finite morphism; degree of a finite morphism of curves; degree; degrees; initial-degree|Degree"}
Let $f\colon X\to Y$ be a finite dominant @{term:def:cells/morphism} of integral curves and $K(X),K(Y)$ their function fields. The @{term:def:degree-of-finite-morphism/degree} of $f$ is the field-extension @{term:def:degree-of-field-extension/degree} $[K(X):K(Y)]$ [@Har77, Chapter II, §6].
More generally, for a dominant @{term:def:cells/morphism} of integral @{term:def:scheme-as-lrs/schemes} locally of finite type with finite extension of function fields, we use the same formula for the generic @{term:def:degree-of-finite-morphism/degree} (see [@stacks-02NV, Definition 29.52.8]). For a @{term:def:finite-locally-free-module/finite-locally-free} @{term:def:cells/morphism} the @{term:def:degree-of-finite-morphism/degree} is the @{term:def:finite-locally-free-module/rank} of $f_*\mathcal O_X$ when this @{term:def:finite-locally-free-module/rank} is constant [@stacks-02K9, Definition 29.49.1].
:::

::: {.definition #def:split-torus title="Split torus" defines="split torus; f-split-torus|$F$-split torus; torus; f-split|$F$-split"}
Let $F$ be a subfield of the @{term:def:algebraically-closed-field} $k$. An $F$-torus is an $F$-group that is a @{term:def:split-torus/torus}, that is, isomorphic over $k$ to a product $\mathbf G_m^n$. An $F$-torus $T$ that is $F$-isomorphic to some @{term:def:group/group} $\mathbf D_n$ of [invertible]{.other-sense} diagonal $n\times n$ matrices, that is, to $\mathbf G_m^n$, is @{term:def:split-torus/f-split}, as in [@Spr09, §3.2, paragraph preceding Proposition 3.2.12]. Equivalently, all characters of $T$ are defined over $F$ [@Spr09, Proposition 3.2.12 (i)].
:::

## Quotients, local systems and cohomology

::: {.definition #def:orbifold-quotient-structure title="Quotient orbifold structure" defines="orbifold quotient structure; quotient orbifold structure; quotient orbifold"}
Let $M$ be a manifold and let $\Gamma$ be a @{term:def:group/group} acting properly discontinuously on $M$. The @{term:def:orbifold-quotient-structure/quotient-orbifold-structure} on $M/\Gamma$ has the following charts. For $x\in M/\Gamma$, choose $\tilde x\in M$ over $x$, let $I_x$ be the isotropy @{term:def:group/group} of $\tilde x$, and choose a neighbourhood $\widetilde U_x$ of $\tilde x$ invariant by $I_x$ and disjoint from its translates by the elements of $\Gamma$ not in $I_x$. The projection of $U_x=\widetilde U_x/I_x$ to $M/\Gamma$ is a homeomorphism onto its @{term:def:codomain-of-a-map/image}. The cover $\{U_x\}$, augmented by its finite intersections, gives $M/\Gamma$ the structure of an orbifold [@Thu79, Prop. 13.2.1].
:::

::: {.definition #def:regular-singular-point title="Linear ordinary differential equation and regular singular point" defines="ordinary differential equation; linear ordinary differential equation; regular singular point; regular singularity"}
Let $U$ be an open neighbourhood of $0$ in $\mathbf C$. A @{term:def:regular-singular-point/linear-ordinary-differential-equation} of order $n$ with coefficients holomorphic on $U-\{0\}$ is an equation
$$y^{(n)}+\sum_{i=0}^{n-1}a_i(x)\,y^{(i)}=0,$$
with each $a_i$ holomorphic on $U-\{0\}$. The point $0$ is a @{term:def:regular-singular-point/regular-singular-point} of the equation if the functions $x^{n-i}a_i(x)$ are holomorphic at $0$. Equivalently, after multiplication by $x^n$ the equation takes the form $(x\tfrac{d}{dx})^ny+\sum_{i=0}^{n-1}b_i(x)(x\tfrac{d}{dx})^iy=0$ with every $b_i$ holomorphic at $0$ [@Del70, Chapter II, §1, 1.1].
:::

## Local systems and transport

Let $B$ be an arcwise connected, locally simply connected topological space. A *local system* on $B$ is a sheaf of abelian @{term:def:group/groups} that is locally isomorphic to a constant sheaf [@Voi07a, Definition 9.8].

::: {.definition #def:pullback-of-local-system title="Inverse image of a sheaf and pullback of a local system" defines="inverse image sheaf; pullback of a sheaf; pullback of a local system; inverse image; pullback; initial-pullback|Pullback; initial-pullback-of-a-local-system|Pullback of a local system"}
Let $\pi\colon X\to Y$ be a continuous map and $\mathcal F$ a sheaf on $Y$. The @{term:def:pullback-of-local-system/inverse-image} (@{term:def:pullback-of-local-system/pullback}) $\pi^{-1}\mathcal F$ is the sheaf associated to the presheaf $U\mapsto\varinjlim_{\pi(U)\subset V}\mathcal F(V)$, with the @{term:def:limit/colimit} taken over open $V\subset Y$ containing $\pi(U)$ [@Voi07a, §5.3.2]. Its @{term:def:stalk/stalk} at $x\in X$ is the @{term:def:stalk/stalk} $\mathcal F_{\pi(x)}$. For a local system $\mathcal F$ on $Y$, locally isomorphic to a constant sheaf of @{term:def:stalk/stalk} $G$ [@Voi07a, Definition 9.8], the @{term:def:pullback-of-local-system/pullback} $\pi^{-1}\mathcal F$ is again a local system of @{term:def:stalk/stalk} $G$: if $\mathcal F|_V\cong\underline G_V$, then $\pi^{-1}\mathcal F|_{\pi^{-1}V}\cong\underline G_{\pi^{-1}V}$, since $\pi^{-1}$ takes the constant sheaf to the constant sheaf.
:::

::: {.lemma #lem:local-system-on-interval title="A local system on an interval is constant"}

For a local system $\bL$ and a @{term:def:path-connectedness} $\gamma\colon[0,1]\to B$, the sheaf $\gamma^{-1}\bL$ is constant [@Voi07, Lemma 3.6], and both restriction maps
$$
\bL_{\gamma(0)}
\longleftarrow
\Gamma\qty{[0,1],\gamma^{-1}\bL}
\too
\bL_{\gamma(1)}
$$
are @{term:def:isomorphism-of-objects/isomorphisms}.
:::

::: {.proof proves="lem:local-system-on-interval"}

The @{term:def:pullback-of-local-system/inverse-image} local system is locally constant on $[0,1]$. Choose a finite chain of overlapping open intervals on each of which it is constant, refining so that consecutive intersections are connected and no nonconsecutive intervals intersect. A section on the first interval extends uniquely across each consecutive overlap because restriction of sections of a constant sheaf to a nonempty connected subinterval is an @{term:def:isomorphism-of-objects/isomorphism}. Starting at either endpoint gives mutually inverse identifications of the global sections with the endpoint @{term:def:stalk/stalk}. The same construction starting at any point identifies the local system with the constant sheaf of its global sections.
:::

::: {.definition #def:transport-and-monodromy title="Transport and the monodromy representation" defines="transport along $\gamma$; gamma-star|$\gamma^*$; monodromy representation; rho|$\rho$; monodromy group; monodromy-groups|monodromy groups; monodromy-representations|monodromy representations; parallel transport; initial-parallel-transport|Parallel transport; flat section; flat sections"}

The @{term:def:transport-and-monodromy} is the composite
$$
\gamma^*\colon\bL_{\gamma(0)}\iso\bL_{\gamma(1)}
$$
of the inverse of the first @{term:def:isomorphism-of-objects/isomorphism} of @lem:local-system-on-interval with the second.
For $s\in B$, the @{term:def:transport-and-monodromy/monodromy-representation}
$$
\rho\colon\pi_1(B,s)\too\Aut(\bL_s)
$$
of $\bL$ sends the class of a @{term:def:based-loop} $\gamma$ @{term:def:based-loop/based} at $s$ to $\gamma^*$ [@Voi07, Corollary 3.10, Definition 3.13].
Its @{term:def:codomain-of-a-map/image} $\rho\qty{\pi_1(B,s)}\leq\Aut(\bL_s)$ is the @{term:def:transport-and-monodromy/monodromy-group} of $\bL$ at $s$ [@Voi07, §3.1.3].
The product on $\pi_1(B,s)$ is the one in which $\gamma\delta$ is the @{term:def:based-loop} $\delta$ followed by the @{term:def:based-loop} $\gamma$.

A @{term:def:transport-and-monodromy/flat-section} over $U$ is a section of $\bL|_U$. In any local trivialization its values are locally constant, so the value at the end of a @{term:def:path-connectedness} in $U$ is obtained by transporting the value at its beginning.
:::

::: {.proposition #prop:transport-homotopy-invariant title="Transport depends only on the homotopy class"}

1. The transport $\gamma^*$ depends only on the homotopy class of $\gamma$ relative to its endpoints [@Voi07, proof of Proposition 3.9].
2. If the @{term:def:path-connectedness} $\delta$ ends where the @{term:def:path-connectedness} $\gamma$ begins, the transport along $\delta$ followed by $\gamma$ is $\gamma^*\circ\delta^*$.
3. The @{term:def:transport-and-monodromy/monodromy-representation} $\rho$ is a well-defined @{term:def:group/group} @{term:def:cells/morphism}.
:::

::: {.proof proves="prop:transport-homotopy-invariant"}

Statement (1) is cited.
For (2), let $\epsilon$ be the @{term:def:path-connectedness} $\delta$ followed by $\gamma$.
A section of $\epsilon^{-1}\bL$ over $[0,1]$ restricts to sections of $\delta^{-1}\bL$ and of $\gamma^{-1}\bL$ over $[0,1]$ under the two reparametrizations, with the same value at the common point, so $\epsilon^*=\gamma^*\circ\delta^*$.
Statement (3) follows from (1) and (2).
:::

::: {.definition #def:projective-action title="The projective action of a linear group" defines="projective action; projective image; projective kernel; projective monodromy; projective"}
A linear @{term:def:permutation-representation/representation} $\rho\colon G\to\GL(V)$ on a nonzero finite-dimensional vector space induces a @{term:def:projective-action} on $\PP(V)$ by $g[v]=[\rho(g)v]$. Its @{term:def:projective-action/projective-image} and @{term:def:projective-action/projective-kernel} are the @{term:def:codomain-of-a-map/image} and @{term:def:kernel-cokernel} of the composite $G\to\GL(V)\to\PGL(V)$. The @{term:def:kernel-cokernel} consists of those $g$ for which $\rho(g)$ is scalar. For a @{term:def:transport-and-monodromy/monodromy-representation} the induced action is its @{term:def:projective-action/projective-monodromy}.
:::
