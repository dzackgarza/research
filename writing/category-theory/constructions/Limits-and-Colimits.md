# Limits and colimits {#sec-limits-colimits}

Throughout, $\mcc$ is a category and $J$ is a small category, the *shape* of the diagrams considered.

## Diagrams and cones {#sec-diagrams-cones}

::: {.definition #def:diagram title="Diagrams and the diagonal functor" defines="diagram of shape $J$; constant functor; diagonal functor; constant functors"}

A @{term:def:diagram} in $\mcc$ is a functor $D\colon J\to\mcc$.
For an object $c\in\mcc$, the @{term:def:diagram/constant-functor} $\Delta c\colon J\to\mcc$ sends every object of $J$ to $c$ and every @{term:def:cells/morphism} of $J$ to $\id_c$.
The assignment $c\mapsto\Delta c$, together with the constant natural transformation on a @{term:def:cells/morphism} $f\colon c\to c'$, is the @{term:def:diagram/diagonal-functor}
$$
\Delta\colon\mcc\too\mcc^{J}
$$
[@Rie16, Definition 3.1.1].
:::

::: {.definition #def:cone title="Cones and cocones" defines="cone over $D$ with apex $c$; legs; cocone-under-d-with-nadir-c|cocone under $D$ with nadir $c$; category-of-cones-over-d|category of cones over $D$; cone; cones"}

A @{term:def:cone} is a natural transformation $\lambda\colon\Delta c\Rightarrow D$.
Its components $\lambda_j\colon c\to D(j)$ are its @{term:def:cone/legs}, and naturality says that
$$
D(u)\circ\lambda_j=\lambda_k
\qquad\text{for every }u\colon j\to k\text{ in }J.
$$
A @{term:def:cone/cocone-under-d-with-nadir-c} is a natural transformation $\mu\colon D\Rightarrow\Delta c$, so that $\mu_k\circ D(u)=\mu_j$ for every $u\colon j\to k$ [@Rie16, Definition 3.1.2; @Mac98, §III.4].

Precomposition with $h\colon c'\to c$ sends a @{term:def:cone/cone} with apex $c$ to one with apex $c'$, so the @{term:def:cone/cones} over $D$ assemble into a presheaf
$$
\operatorname{Cone}(-,D)\colon\mcc^{\opop}\too\mathbf{Set},
$$
and dually the cocones under $D$ into a covariant functor $\operatorname{Cone}(D,-)$.
The @{term:def:category-of-elements} $\int_{\mcc}\operatorname{Cone}(-,D)$ of @def:category-of-elements is the @{term:def:cone/category-of-cones-over-d}: its objects are the @{term:def:cone/cones}, and a @{term:def:cells/morphism} from $\lambda$ with apex $c$ to $\lambda'$ with apex $c'$ is a @{term:def:cells/morphism} $h\colon c\to c'$ with $\lambda'_j\circ h=\lambda_j$ for every $j$.
:::

## Limits {#sec-limits}

::: {.definition #def:limit title="Limits and colimits" defines="limit of $D$; limit cone; colimit; colimits|colimits; limit-cones|limit cones; initial-colimit|Colimit; initial-colimits|Colimits"}

A @{term:def:limit} is a @{term:def:representable-presheaf} of $\operatorname{Cone}(-,D)$ (@def:representable-presheaf): an object $\lim D$ together with a @{term:def:cone/cone} $\lambda\colon\Delta\lim D\Rightarrow D$ inducing a natural @{term:def:isomorphism-of-objects/isomorphism}
$$
\Hom_{\mcc}(-,\lim D)\;\cong\;\operatorname{Cone}(-,D).
$$
The @{term:def:cone/cone} $\lambda$ is the @{term:def:limit/limit-cone}, and it is the @{term:def:representable-presheaf/universal-element} of the @{term:def:representable-presheaf}.
Equivalently, $\lambda$ is a @{term:def:initial-terminal} of the category of @{term:def:cone/cones} over $D$.
Dually, a @{term:def:limit/colimit} of $D$ is a @{term:def:representable-presheaf} of $\operatorname{Cone}(D,-)$, equivalently an @{term:def:initial-terminal/initial-object} of the category of cocones under $D$ [@Rie16, Definitions 3.1.5 and 3.1.6].

Limits of $D$ are unique up to a unique @{term:def:isomorphism-of-objects/isomorphism} compatible with the @{term:def:limit/limit-cones}, since @{term:def:initial-terminal/terminal-objects} are.
:::

::: {.question #qst:colimit-functor-model title="What turns objectwise universal constructions into one functor?"}

Fix the diagram shape $J$. Two constructions of the homotopy @{term:def:limit/colimit} agree up to @{term:def:equivalence-of-objects} on each diagram. What compares these choices as the diagram varies?

In an [ordinary]{.other-sense} category, choose a universal cocone $\eta_D\colon D\to\Delta C_D$ for each $D$. A natural transformation $u\colon D\to E$ gives the cocone $\eta_Eu$. Universality gives a unique arrow $C_u\colon C_D\to C_E$ with $\Delta(C_u)\eta_D=\eta_Eu$. The identity and composition laws follow by applying the same uniqueness to $\eta_D$ and to $\eta_Fvu$. Two choices of universal cocones consequently give a unique natural @{term:def:isomorphism-of-objects/isomorphism} compatible with their @{term:def:cone/legs}.

In an $\infty$-category admitting $J$-shaped @{term:def:limit/colimits}, the corresponding structure is the @{term:def:adjunction}
$$
\adj{\operatorname{Fun}(J,\mcc)}{\mcc}{\operatorname{colim}_J}{\Delta}.
$$
Its mapping-space @{term:def:equivalence-of-objects} is natural in both the diagram and the @{term:def:globular-boundary/target} (see [@Lur18c, Definition 7.1.1.18, Tag 05Q9]). The @{term:def:subcategory} of universal cocones is @{term:def:initial-terminal/contractible}: its objects are @{term:def:initial-terminal/initial-objects} of the $\infty$-category of cocones under the fixed diagram, so [@Lur18c, Corollary 4.7.3.14, Tag 02HM] applies. To obtain a [strict]{.other-sense} functor between specified categories presenting the homotopy theory, which representative of the induced map does the construction give for each arrow? How does it preserve composition on the nose, and how does its localization compare with the @{term:def:adjunction/left-adjoint}?
:::

## Named shapes {#sec-named-shapes}

Each standard construction is the limit or @{term:def:limit/colimit} of a diagram of a specific shape [@Rie16, Definitions 3.1.9–3.1.23; @Mac98, §III.3–4].

| Shape $J$ | Limit | @{term:def:limit/initial-colimit} |
| --- | --- | --- |
| empty | @{term:def:initial-terminal} | @{term:def:initial-terminal/initial-object} |
| discrete on a set $I$ | product $\prod_{i\in I}D_i$ | coproduct $\coprod_{i\in I}D_i$ |
| @{term:def:globular-boundary/parallel} pair $\bullet\rightrightarrows\bullet$ | equalizer | coequalizer |
| $\bullet\to\bullet\from\bullet$ | @{term:def:pullback-square} | — |
| $\bullet\from\bullet\to\bullet$ | — | @{term:def:pullback-square/pushout} |
| $\omega^{\opop}$ | inverse limit of a tower | — |
| $\omega$ | — | @{term:def:limit/colimit} of a sequence |

A @{term:def:cone/cone} over the empty diagram is an object with no further data, so the category of such @{term:def:cone/cones} is $\mcc$ itself and the limit is a @{term:def:initial-terminal} of $\mcc$ [@Mac98, §III.4].
A @{term:def:cone/cone} over a @{term:def:globular-boundary/parallel} pair $f,g\colon A\to B$ is determined by a single @{term:def:cells/morphism} $a\colon C\to A$ with $fa=ga$, its leg at $B$ being the common composite [@Rie16, Definition 3.1.13].

::: {.definition #def:pullback-square title="Pullbacks" defines="pullback; x-times-z-y|$X\times_Z Y$; pushout; x-amalg-z-y|$X\amalg_Z Y$; pullbacks|pullbacks; initial-pullback|Pullback; fibre product; fiber product; base change; initial-base-change|Base change; base changes; pushouts"}

For @{term:def:cells/morphisms} $f\colon X\to Z$ and $g\colon Y\to Z$, the limit of the diagram they form has apex written $X\times_ZY$ and @{term:def:cone/legs} $p,q$, displayed by the cartesian square

\begin{tikzcd}
X\times_Z Y
  \arrow[r,"q"]
  \arrow[d,"p"']
  \arrow[dr,phantom,very near start,"\lrcorner"] &
Y \arrow[d,"g"]\\
X \arrow[r,"f"'] & Z
\end{tikzcd}

The leg at $Z$ is the common composite $fp=gq$, so a @{term:def:cone/cone} with apex $W$ is a pair $(h\colon W\to X,\;k\colon W\to Y)$ with $fh=gk$, and the universal property is the bijection
$$
\Hom_{\mcc}(W,X\times_ZY)
\;\cong\;
\{(h,k)\;:\;fh=gk\},
$$
natural in $W$ [@Rie16, Definition 3.1.15].
The [dual]{.other-sense} construction, the @{term:def:limit/colimit} of $X\from Z\to Y$, is the @{term:def:pullback-square/pushout} $X\amalg_ZY$, displayed by the cocartesian square

\begin{tikzcd}
Z \arrow[r,"g"] \arrow[d,"f"'] &
Y \arrow[d,"i_Y"]\\
X \arrow[r,"i_X"']
  \arrow[ur,phantom,very near end,"\ulcorner"] &
X\amalg_Z Y
\end{tikzcd}

Viewed over $Y$, the @{term:def:pullback-square} $X\times_ZY\to Y$ is the @{term:def:pullback-square/base-change} of $X\to Z$ along $Y\to Z$.
:::

## Shape categories {#sec-shape-categories}

::: {.definition #def:preorder-category title="Preorders and thin categories" defines="preorder; poset; posets|posets"}

A @{term:def:preorder-category} is a category $P$ with at most one @{term:def:cells/morphism} $p\to p'$ for each pair of objects.
Writing $p\leq p'$ when such a @{term:def:cells/morphism} exists gives a reflexive transitive relation on the objects, and every reflexive transitive relation arises this way from a unique @{term:def:preorder-category}.
A @{term:def:preorder-category} is a @{term:def:preorder-category/poset} when the relation is antisymmetric, so that $p\leq p'$ and $p'\leq p$ imply $p=p'$ [@Mac98, §I.2].
:::

::: {.definition #def:galois-connection title="Antitone Galois connections" defines="antitone Galois connection; Galois connection"}
For @{term:def:preorder-category/posets} $P,Q$, an @{term:def:galois-connection} consists of order-reversing maps $F\colon P\to Q$ and $G\colon Q\to P$ such that, for every $p\in P$ and $q\in Q$,
$$
q\leq F(p)\quad\Longleftrightarrow\quad p\leq G(q).
$$
Equivalently $F\colon P\to Q^{\opop}$ is @{term:def:adjunction/left-adjoint} to $G\colon Q^{\opop}\to P$ [@Mac98, §IV.5, Thm. 1].
:::

The shapes for products, @{term:def:pullback-square/pullbacks}, @{term:def:pullback-square/pushouts}, and towers are @{term:def:preorder-category/posets}.
The @{term:def:globular-boundary/parallel} pair is not a @{term:def:preorder-category}, since it has two distinct @{term:def:cells/morphisms} between the same pair of objects; it is the @{term:def:free-category/free-category} on a graph with two @{term:def:free-category/parallel} @{term:def:free-category/edges}.

::: {.definition #def:free-category title="Free categories on graphs" defines="directed graph; underlying graph; free category; insertion; path; paths; edge; undirected graph; loop; edges; source; target; parallel; loops"}

A @{term:def:free-category} $G$ consists of a set $O$ of vertices, a set $A$ of @{term:def:free-category/edges}, and functions $\del_0,\del_1\colon A\to O$ assigning to each @{term:def:free-category/edge} its @{term:def:free-category/source} and @{term:def:free-category/target}; a @{term:def:cells/morphism} of graphs is a pair of functions commuting with $\del_0$ and $\del_1$.
Every category $\mcc$ has an @{term:def:free-category/underlying-graph} $U\mcc$ with the same objects and @{term:def:cells/morphisms}, and this defines $U\colon\mathbf{Cat}\to\mathbf{Grph}$.

A directed @{term:def:free-category/path} is a finite sequence of @{term:def:free-category/edges} in which the @{term:def:free-category/target} of each @{term:def:free-category/edge} is the @{term:def:free-category/source} of the next. At each vertex we also allow the empty sequence.

The @{term:def:free-category/free-category} $F(G)$ on a graph $G$ has the vertices of $G$ as objects and finite directed @{term:def:free-category/paths} in $G$ as @{term:def:cells/morphisms}, with composition given by concatenation and the empty @{term:def:free-category/path} at a vertex as its identity.
The @{term:def:free-category/insertion} $\eta\colon G\to UF(G)$ is universal: every @{term:def:cells/morphism} of graphs $G\to U\mcc$ extends along $\eta$ to a unique functor $F(G)\to\mcc$, so that
$$
\adj{\mathbf{Grph}}{\mathbf{Cat}}{F}{U},
\qquad F\dashv U
$$
[@Mac98, §II.7].

For an @{term:def:free-category/undirected-graph} the incidence map assigns to each @{term:def:free-category/edge} an unordered pair of vertices, with repetition allowed. Different @{term:def:free-category/edges} may have the same endpoints. A @{term:def:free-category/loop} has both endpoints equal. Forgetting the direction sends an @{term:def:free-category/edge} $a$ to the pair $\{\del_0 a,\del_1 a\}$ with multiplicities. In an undirected @{term:def:free-category/path} one may traverse an @{term:def:free-category/edge} in either direction.
:::

::: {.definition #def:commutative-diagram title="Commutative diagrams" defines="commutative diagram; commutes; commutative; commutative-diagrams|commutative diagrams"}

A diagram (@def:diagram) presented as a @{term:def:free-category} of @{term:def:cells/morphisms} in a category @{term:def:commutative-diagram/commutes} if any two @{term:def:free-category/paths} of composable arrows in the graph with the same @{term:def:globular-boundary} and the same @{term:def:globular-boundary/target} have the same composite; the diagram is then a @{term:def:commutative-diagram}, as in [@Rie16, §1.6].

For @{term:def:cells/morphisms} $f\colon X\to Y$, $u\colon X\to X$ and $v\colon Y\to Y$, we say that $f$ @{term:def:commutative-diagram/commutes} with the given endomorphisms when $fu=vf$. In particular, two endomorphisms $f,u$ of the same object commute if $fu=uf$.
:::

::: {.definition #def:presented-category title="Presented categories" defines="presented category"}

Let $G$ be a graph and let $R$ be a set of pairs of @{term:def:free-category/parallel} @{term:def:free-category/paths} of $G$.
The category presented by $(G,R)$ is the quotient of $F(G)$ by the congruence generated by $R$: its @{term:def:cells/morphisms} are the classes of @{term:def:free-category/paths} under the smallest @{term:def:equivalence-of-objects} relation containing $R$ and compatible with composition [@Mac98, §II.8].
A functor out of the @{term:def:presented-category} is a graph @{term:def:cells/morphism} $G\to U\mcc$ whose extension identifies the two sides of each pair in $R$.
:::

In $\mathbf{Cat}$ the walking arrow $[1]$ is the @{term:def:free-category/free-category} on the graph with two vertices and one @{term:def:free-category/edge}, and the ordinal category $[n]$ of @def:walking-arrow is the @{term:def:free-category/free-category} on the linear graph with $n$ @{term:def:free-category/edges}; the walking @{term:def:isomorphism-of-objects/isomorphism} is presented by two @{term:def:free-category/edges} $f,g$ in opposite directions with the relations $gf=\id$ and $fg=\id$.
Each of these represents a functor on $\mathbf{Cat}$: $[0]$ represents the object functor, $[1]$ the @{term:def:cells/morphism} functor, and $[n]$ the functor sending a small category to its set of @{term:def:free-category/paths} of $n$ composable @{term:def:cells/morphisms} (see [@Rie16, Example 2.1.5]).
A @{term:def:commutative-diagram/commutative} square is presented by the four-edge square graph with the relation identifying its two @{term:def:free-category/paths}; the @{term:def:free-category/free-category} on that graph, without the relation, has two distinct @{term:def:cells/morphisms} between the opposite corners.

## Existence {#sec-completeness}

::: {.definition #def:complete title="Complete and cocomplete categories" defines="complete category; cocomplete category; bicomplete category; finitely complete; finitely cocomplete; complete; cocomplete; bicomplete"}

$\mcc$ is @{term:def:complete/complete} when every diagram of small shape has a limit, @{term:def:complete/cocomplete} when every such diagram has a @{term:def:limit/colimit}, and @{term:def:complete/bicomplete} when both hold.
It is @{term:def:complete/finitely-complete} when every diagram of finite shape has a limit, and @{term:def:complete/finitely-cocomplete} dually.
:::

::: {.theorem #thm:limits-from-products-equalizers title="Limits from products and equalizers"}

Let $\mcc$ have equalizers of all @{term:def:globular-boundary/parallel} pairs and products indexed by $\operatorname{ob}J$ and $\operatorname{ar}J$.
Then every diagram $D\colon J\to\mcc$ has a limit, namely the equalizer of the two @{term:def:cells/morphisms}
$$
f,g\colon\prod_{j\in J}D_j\too\prod_{u\in\operatorname{ar}J}D_{\operatorname{cod}u},
\qquad
p_uf=p_{\operatorname{cod}u},
\quad
p_ug=D(u)\circ p_{\dom u},
$$
with @{term:def:limit/limit-cone} $\lambda_j=p_j\circ e$ for the equalizer $e$.
Consequently a category with equalizers and all small products is @{term:def:complete/complete}, and a category with a @{term:def:initial-terminal}, binary products, and equalizers is @{term:def:complete/finitely-complete} (see [@Mac98, §V.2, Theorem 1 and Corollaries 1–2]).
:::

::: {.proof proves="thm:limits-from-products-equalizers"}

This is [@Mac98, §V.2, Theorem 1 and Corollaries 1-2].
:::

A @{term:def:initial-terminal} and @{term:def:pullback-square/pullbacks} also suffice for finite completeness: the product $X\times Y$ is the @{term:def:pullback-square} of $X\to *\from Y$, and the equalizer of $f,g\colon X\to Y$ is the @{term:def:pullback-square} of $(\id,f)$ and $(\id,g)\colon X\to X\times Y$.
Completeness is a stronger hypothesis than finite completeness, and a small category that is @{term:def:complete/complete} is a @{term:def:preorder-category} with all small meets [@Mac98, §V.2, Proposition 3].

## Preservation, reflection, and creation {#sec-preservation}

::: {.definition #def:preserve-reflect-create title="Preservation, reflection, and creation of limits" defines="preservation of limits; reflection of limits; creation of limits; preserves|preserves; reflects|reflects; creates|creates; reflection"}

Let $F\colon\mcc\to\mcd$ and fix a class of diagrams in $\mcc$.
$F$ @{term:def:preserve-reflect-create/preserves} those limits when the [image]{.other-sense} of a @{term:def:limit/limit-cone} over $K$ is a @{term:def:limit/limit-cone} over $FK$.
$F$ @{term:def:preserve-reflect-create/reflects} them when a @{term:def:cone/cone} over $K$ whose [image]{.other-sense} is a @{term:def:limit/limit-cone} over $FK$ is already a @{term:def:limit/limit-cone}.
$F$ @{term:def:preserve-reflect-create/creates} them when, whenever $FK$ has a limit in $\mcd$, some @{term:def:limit/limit-cone} over $FK$ lifts to a @{term:def:limit/limit-cone} over $K$, and $F$ @{term:def:preserve-reflect-create/reflects} those limits.
The [dual]{.other-sense} conditions define preservation, @{term:def:preserve-reflect-create/reflection}, and creation of @{term:def:limit/colimits} (see [@Rie16, Definition 3.3.1]).

If $F$ @{term:def:preserve-reflect-create/creates} limits of a class of diagrams and $\mcd$ has those limits, then $\mcc$ has them and $F$ @{term:def:preserve-reflect-create/preserves} them [@Rie16, Proposition 3.3.3].
:::

## Kan extensions {#sec-kan}

::: {.definition #def:kan-extension title="Right and left Kan extensions" defines="$\mca^{K}$; left Kan extension; right-kan-extension-of-t-along-k|right Kan extension of $T$ along $K$"}

Let $K\colon M\to\mcc$ and $T\colon M\to\mca$ be functors, and let $\mca^{K}\colon\mca^{\mcc}\to\mca^{M}$ be the functor given by precomposition with $K$.
A @{term:def:kan-extension/right-kan-extension-of-t-along-k} is a pair
$$
\qty{\operatorname{Ran}_KT\in\mca^{\mcc},\quad
\eps\colon(\operatorname{Ran}_KT)\circ K\Rightarrow T}
$$
that is universal among arrows from $\mca^{K}$ to $T$: every pair $(S,\sigma\colon S\circ K\Rightarrow T)$ factors as $\sigma=\eps\cdot(\alpha K)$ for a unique $\alpha\colon S\Rightarrow\operatorname{Ran}_KT$.
Dually, a @{term:def:kan-extension/left-kan-extension} is a pair $(\operatorname{Lan}_KT,\;\eta\colon T\Rightarrow(\operatorname{Lan}_KT)\circ K)$ universal among arrows from $T$ to $\mca^{K}$ [@Mac98, §X.3].
When these exist for every $T$, they are the @{term:def:adjunction/adjoints} of precomposition:
$$
\adj{\mca^{M}}{\mca^{\mcc}}{\operatorname{Lan}_K}{\mca^{K}},
\qquad
\adj{\mca^{\mcc}}{\mca^{M}}{\mca^{K}}{\operatorname{Ran}_K},
\qquad
\operatorname{Lan}_K\dashv\mca^{K}\dashv\operatorname{Ran}_K .
$$

When the relevant limits exist, the right Kan extension is computed pointwise as
$$
(\operatorname{Ran}_KT)(c)\;=\;\lim\qty{(c\downarrow K)\too M\xrightarrow{\;T\;}\mca},
$$
the limit over the @{term:def:comma-category} $(c\downarrow K)$ of @def:comma-category, and dually $(\operatorname{Lan}_KT)(c)$ is the @{term:def:limit/colimit} over $(K\downarrow c)$ [@Mac98, §X.3, Theorem 1 and §X.5].
:::

::: {.theorem #thm:limits-as-kan title="Limits as Kan extensions"}

Let $!\colon J\to\mathbf 1$ be the unique functor to the @{term:def:terminal-category}.
A functor $\mathbf 1\to\mca$ is an object of $\mca$, and a natural transformation $T\Rightarrow S\circ{!}$ is a cocone under $T$ with nadir the object $S$.
Hence the @{term:def:kan-extension/left-kan-extension} $\operatorname{Lan}_{!}T$ is the @{term:def:limit/colimit} of $T$, with its universal transformation the @{term:def:limit/colimit} cocone, and dually $\operatorname{Ran}_{!}T$ is the limit of $T$ [@Mac98, §X.7].
:::

::: {.proof proves="thm:limits-as-kan"}

This is [@Mac98, §X.7].
:::
