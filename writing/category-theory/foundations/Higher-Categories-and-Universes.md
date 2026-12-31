# Higher categories and universes {#sec-higher-categories-universes}

The unbounded universe and classifier are assumed to satisfy the structures and compatibilities of @def:universe and @def:family-classifier. Their simultaneous construction is @qst:unbounded-higher-family-classifier; @thm:strong-cocartesian-classifier gives the finite-dimensional classifiers.

::: {.convention #conv:ambient-categories title="Ambient categorical data" defines="ambient $(\infty,\infty)$-category; morphism; morphisms; higher cells; terminal object; pullback; pullbacks; base change; fibres; closed; equivalence; equivalences; full subcategory; replete; higher category; higher categories; closed under composition"}

We take the language of the @{term:conv:ambient-categories} $\mck$ as given. The same conventions apply internally in $\mcu$. In this paragraph and the classifier hypotheses, a @{term:conv:ambient-categories/higher-category} is a category in the chosen $(\infty,\infty)$ model. Its $1$-cells are its @{term:conv:ambient-categories/morphisms}, and the cells of dimension at least two are its @{term:conv:ambient-categories/higher-cells}. An @{term:conv:ambient-categories/equivalence} has an inverse up to reversible $2$-cells. A class is @{term:conv:ambient-categories/replete} if it contains every object equivalent to a member. A @{term:conv:ambient-categories/full-subcategory} retains all the hom-objects between its objects.

Write $*$ for a @{term:conv:ambient-categories/terminal-object}, so that the hom from any object to $*$ is equivalent to the one-object category with only identity cells. For a cospan $X\to B\leftarrow Y$, the @{term:conv:ambient-categories/pullback} $X\times_B Y$ represents pairs of arrows into $X,Y$ together with a coherent identification of their composites to $B$. We use the corresponding universal property on all hom-objects. The map to $Y$ is the @{term:conv:ambient-categories/base-change} of $X\to B$. Restricting along points of $B$ gives its @{term:conv:ambient-categories/fibres}. Allowed arrows are @{term:conv:ambient-categories/closed-under-composition} when the composite of any two composable allowed arrows is allowed.

A monoidal structure is @{term:conv:ambient-categories/closed} on the indicated side when it has objects $[X,Y]$ with natural @{term:conv:ambient-categories/equivalences}
$$
\operatorname{Hom}(Z\otimes X,Y)\simeq\operatorname{Hom}(Z,[X,Y]).
$$
For the cartesian structure the tensor is the product. We use this vocabulary for the input model before specifying which of its objects carry codes.
:::

::: {.definition #def:universe title="Universe and decoded objects" defines="$\mcu$-small morphism; decoded object; decoding-functor-dec-mcu|decoding functor $\operatorname{Dec}_{\mcu}$; x-y-mcu|$[x,y]_{\mcu}$; mcu-small|$\mcu$-small"}

Work in an external cartesian @{term:conv:ambient-categories/closed} $(\infty,\infty)$-category $\mck$ with @{term:conv:ambient-categories/pullbacks} and @{term:conv:ambient-categories/terminal-object} $*$.
Fix a monoidal @{term:conv:ambient-categories/closed} $(\infty,\infty)$-category $\mcu$ internal to $\mck$, and use its [canonical]{.other-sense} self-enrichment.
Fix a universe fibration
$$
p_{\mcu}\colon\widetilde{\mcu}\too\mcu.
$$
A @{term:conv:ambient-categories/morphism} $q\colon E\to B$ in $\mck$ is @{term:def:universe/mcu-small} if there is an arrow $\chi_q\colon B\to\mcu$ and a cartesian square

\begin{tikzcd}
E
  \arrow[r, "\widetilde\chi_q"]
  \arrow[d, "q"']
&
\widetilde{\mathcal U}
  \arrow[d, "p_{\mathcal U}"]
\\
B
  \arrow[r, "\chi_q"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathcal U.
\end{tikzcd}

The universe fibration classifies these @{term:conv:ambient-categories/morphisms}: @{term:conv:ambient-categories/base-change} induces an @{term:conv:ambient-categories/equivalence} of @{term:conv:ambient-categories/higher-categories}
$$
[B,\mcu]_{\mck}
\simeq
\mck^{\mcu\text{-small}}_{/B},
$$
where the right-hand side is the specified @{term:conv:ambient-categories/higher-category} of $\mcu$-small arrows over $B$ and their allowed @{term:conv:ambient-categories/morphisms} and @{term:conv:ambient-categories/higher-cells}. These @{term:conv:ambient-categories/morphisms} and cells are part of the universe data, are preserved by @{term:conv:ambient-categories/base-change}, and agree with those transported by the displayed @{term:conv:ambient-categories/equivalence}. The inclusion into the slice is not assumed full.

For a point $h_A\colon *\to\mcu$, define its @{term:def:universe/decoded-object} by the cartesian square

\begin{tikzcd}
A:=\displaystyle\int_*h_A
  \arrow[r, "\widetilde h_A"]
  \arrow[d, "!_A"']
&
\widetilde{\mathcal U}
  \arrow[d, "p_{\mathcal U}"]
\\
*
  \arrow[r, "h_A"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathcal U.
\end{tikzcd}

Assume that these @{term:conv:ambient-categories/pullbacks} extend to a decoding functor
$$
\operatorname{Dec}_{\mcu}\colon\mcu\too\mck,
\qquad
\operatorname{Dec}_{\mcu}(h_A)=A,
$$
which takes the indicated cartesian squares to cartesian squares in $\mck$.
An object of the internal category $\mcu$ is specified by a point $b\colon *\to\mcu$; below the same symbol $b$ denotes that internal object, while $\operatorname{Dec}_{\mcu}(b)$ denotes its external decoding in $\mck$.
A point of $A$ is a $1$-cell $a\colon *\to A$ in $\mck$.

For points $x,y\colon *\to\mcu$, the self-enriched hom functor supplies a classifying point
$$
h_{[x,y]_{\mcu}}:=[-,-]_{\mcu}(x,y)\colon *\too\mcu.
$$
Its external decoding, denoted $[x,y]_{\mcu}$, is defined by the cartesian square

\begin{tikzcd}
{\displaystyle [x,y]_{\mathcal U}:=\int_*h_{[x,y]_{\mathcal U}}}
  \arrow[r, "\widetilde h_{[x,y]_{\mathcal U}}"]
  \arrow[d, "!_{[x,y]_{\mathcal U}}"']
&
\widetilde{\mathcal U}
  \arrow[d, "p_{\mathcal U}"]
\\
*
  \arrow[r, "h_{[x,y]_{\mathcal U}}"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathcal U.
\end{tikzcd}

The size convention, the universe fibration, and the decoding functor are interpreted in the fixed external category $\mck$.
:::

::: {.definition #def:family-classifier title="Families and classifiers" defines="family over $b$; decoded arrow; g-sharp|$G^{\sharp}$; m-b|$\mathcal M(b)$; mathcal-m--family-over-b|$\mathcal M$-family over $b$; classifier-for-mathcal-m|classifier for $\mathcal M$"}

With the decoding of @def:universe, take points $b,c\colon *\to\mcu$. A @{term:def:family-classifier} is a $1$-cell
$$
G\colon c\too b
$$
in $\mcu$.
Equivalently, it is a point $g\colon *\to[c,b]_{\mcu}$.
Writing $B:=\operatorname{Dec}_{\mcu}(b)$ and $C:=\operatorname{Dec}_{\mcu}(c)$, its @{term:def:family-classifier/decoded-arrow} is
$$
G^{\sharp}:=\operatorname{Dec}_{\mcu}(G)\colon C\too B.
$$
Let $\mathcal M$ be a @{term:conv:ambient-categories/replete} class of $1$-cells in $\mcu$ that is [stable]{.other-sense} under @{term:conv:ambient-categories/base-change}.
An @{term:def:family-classifier/mathcal-m--family-over-b} is a family $G\colon c\to b$ that belongs to $\mathcal M$.
The family data include allowed @{term:conv:ambient-categories/morphisms} and @{term:conv:ambient-categories/higher-cells} between its members, @{term:conv:ambient-categories/closed-under-composition} and @{term:conv:ambient-categories/base-change}. Write $\mathcal M(b)$ for this @{term:conv:ambient-categories/higher-category} over $b$; its inclusion into $\mcu_{/b}$ need not be full. For cocartesian families the @{term:conv:ambient-categories/morphisms} are strong: in the $(\infty,1)$ case they are functors over the [base]{.other-sense} preserving cocartesian [edges]{.other-sense}; in finite higher dimensions they satisfy the recursive conditions of [@Nui23, Definition 5.10(b),(d)]. Write $\mathcal M_{\mathrm{lax}}(b)$ for the @{term:conv:ambient-categories/full-subcategory} of the slice on the same objects.

A @{term:def:family-classifier/classifier-for-mathcal-m} is a $1$-cell
$$
p_{\mathcal M}\colon e_{\mathcal M}\too b_{\mathcal M}
$$
for which @{term:conv:ambient-categories/base-change} induces an @{term:conv:ambient-categories/equivalence}
$$
[b,b_{\mathcal M}]_{\mcu}
\simeq
\mathcal M(b)
$$
naturally in $b$.
Explicitly, an $\mathcal M$-family $G\colon c\to b$ corresponds to a classifying $1$-cell $F\colon b\to b_{\mathcal M}$ and a cartesian square in $\mcu$

\begin{tikzcd}
c
  \arrow[r, "\widetilde F"]
  \arrow[d, "G"']
&
e_{\mathcal M}
  \arrow[d, "p_{\mathcal M}"]
\\
b
  \arrow[r, "F"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
b_{\mathcal M}.
\end{tikzcd}
:::

For categorical families the allowed maps preserve the cocartesian structure, as in @def:family-classifier. The finite-dimensional construction appears in @thm:strong-cocartesian-classifier.

::: {.theorem #thm:strong-cocartesian-classifier title="The classifier with strong morphisms"}
For each finite $d$ in Nuiten's Segal-space model, the $(d+1)$-category of $d$-cocartesian fibrations over an $(\infty,d+1)$-category $B$, with strong @{term:conv:ambient-categories/morphisms}, is naturally equivalent to
$$
\operatorname{Fun}_{d+1}(B,\mathrm{Cat}_d).
$$
In the usual $(\infty,1)$ specialization this is $\operatorname{Fun}(B,\mathrm{Cat}_\infty)\simeq\operatorname{Cocart}(B)$ with cocartesian-edge-preserving maps.
:::

::: {.proof proves="thm:strong-cocartesian-classifier"}
By [@Nui23, Definition 5.10(b),(d)], the strong maps are precisely the maps used in forming Nuiten's functor $\operatorname{Cocart}_d$.
Evaluate the natural @{term:conv:ambient-categories/equivalence} of functors of the [base]{.other-sense} in [@Nui23, Theorem 6.20] at $B$.
On objects this sends a fibration to its @{term:conv:ambient-categories/fibres} with transport along arrows of $B$.
Since the @{term:conv:ambient-categories/equivalence} is natural in $B$, @{term:conv:ambient-categories/pullback} of a fibration corresponds to precomposition.
Restricting the sizes of the @{term:conv:ambient-categories/fibres} gives the version in [@Nui23, Theorem 6.25].
For $d=1$ and a [base]{.other-sense} with reversible @{term:conv:ambient-categories/higher-cells} above dimension one, strong maps preserve cocartesian [edges]{.other-sense}, giving the asserted specialization.
:::

::: {.question #qst:unbounded-higher-family-classifier title="Construct the compatible unbounded classifier"}
Does there exist an $(\infty,\infty)$ model with the universe, decoding, strong-family classifier, @{term:def:internal-hom/local-hom-objects}, reversible cells and @{term:def:core/core} of these definitions, compatible with the finite-$d$ classifiers of @thm:strong-cocartesian-classifier, @{term:def:pullback-square/base-change}, and the universe and decoding squares? Which higher transformations do its strong and lax constructions retain? The full-slice version is excluded by @prop:no-full-slice-cocartesian-classifier. [Research #858](https://github.com/dzackgarza/research/issues/858).
:::

::: {.definition #def:cat-infty title="The category of higher categories" defines="$\mathbf{Cat}_{\infty,\infty}$; widetilde-cat-infty-infty|$\widetilde{\mathbf{Cat}}_{\infty,\infty}$; p-v|$p_{\mathcal V}$"}

Let $\mathcal M_{\mathrm{cocart}}$ have the base-change-stable arrows $G$ in $\mcu$ for which $\operatorname{Dec}_{\mcu}(G)$ is a $\mcu$-small cocartesian fibration in $\mck$, with the specified strong @{term:conv:ambient-categories/morphisms} and compatible @{term:conv:ambient-categories/higher-cells} of @def:family-classifier.
Assume, as part of the unbounded model sought in @qst:unbounded-higher-family-classifier, that this strong family theory has a classifier
$$
p_{\mathcal M_{\mathrm{cocart}}}\colon
e_{\mathcal M_{\mathrm{cocart}}}
\too
b_{\mathcal M_{\mathrm{cocart}}}.
$$
Use the classifier objects as the internal codes
$$
h_{\mathbf{Cat}_{\infty,\infty}}
:=b_{\mathcal M_{\mathrm{cocart}}},
\qquad
h_{\widetilde{\mathbf{Cat}}_{\infty,\infty}}
:=e_{\mathcal M_{\mathrm{cocart}}}.
$$
Define their external decodings @{term:def:cat-infty} and @{term:def:cat-infty/widetilde-cat-infty-infty} by
$$
\mathbf{Cat}_{\infty,\infty}
:=\operatorname{Dec}_{\mcu}(b_{\mathcal M_{\mathrm{cocart}}}),
\qquad
\widetilde{\mathbf{Cat}}_{\infty,\infty}
:=\operatorname{Dec}_{\mcu}(e_{\mathcal M_{\mathrm{cocart}}}).
$$
These decodings are exhibited by the cartesian squares

\begin{tikzcd}
\mathbf{Cat}_{\infty,\infty}
  \arrow[r, "\widetilde h_{\mathbf{Cat}_{\infty,\infty}}"]
  \arrow[d, "!_{\mathbf{Cat}_{\infty,\infty}}"']
&
\widetilde{\mathcal U}
  \arrow[d, "p_{\mathcal U}"]
\\
*
  \arrow[r, "h_{\mathbf{Cat}_{\infty,\infty}}"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathcal U
\end{tikzcd}

and

\begin{tikzcd}
\widetilde{\mathbf{Cat}}_{\infty,\infty}
  \arrow[r, "\widetilde h_{\widetilde{\mathbf{Cat}}_{\infty,\infty}}"]
  \arrow[d, "!_{\widetilde{\mathbf{Cat}}_{\infty,\infty}}"']
&
\widetilde{\mathcal U}
  \arrow[d, "p_{\mathcal U}"]
\\
*
  \arrow[r, "h_{\widetilde{\mathbf{Cat}}_{\infty,\infty}}"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathcal U.
\end{tikzcd}

Decode the universal classifier to obtain
$$
p_{\mcv}
:=
\operatorname{Dec}_{\mcu}(p_{\mathcal M_{\mathrm{cocart}}})
\colon
\widetilde{\mathbf{Cat}}_{\infty,\infty}
\too
\mathbf{Cat}_{\infty,\infty}.
$$

:::

::: {.definition #def:higher-category title="Higher categories" defines="higher category; higher-categories|higher categories"}

A @{term:def:higher-category} is a point
$$
h_C\colon *\too\mathbf{Cat}_{\infty,\infty}
$$
of the classifier of @def:cat-infty.
:::

::: {.definition #def:decoded-higher-category title="The decoded higher category" defines="decoded higher category"}

The @{term:def:decoded-higher-category} of a @{term:def:higher-category} $h_C$ is its decoding (@def:universe), exhibited by the cartesian square of $\mck$

\begin{tikzcd}
C:=\displaystyle\int_*h_C
  \arrow[r, "\widetilde h_C"]
  \arrow[d, "!_C"']
&
\widetilde{\mathbf{Cat}}_{\infty,\infty}
  \arrow[d, "p_{\mathcal V}"]
\\
*
  \arrow[r, "h_C"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
\mathbf{Cat}_{\infty,\infty}.
\end{tikzcd}

An object of $C$ is a point $x\colon *\to C$.
When $C=\mathbf{Cat}_{\infty,\infty}$, such a point is itself the classifying point of a @{term:def:higher-category}, which is decoded in the same way.
More generally, a functor $R\colon C\to\mathbf{Cat}_{\infty,\infty}$ sends a point $x\colon *\to C$ to the classifying point $R\circ x$ of a @{term:def:higher-category}.
:::

## Hom-objects and cells

::: {.definition #def:internal-hom title="Local hom-objects" defines="local hom-object; x-y-c|$[x,y]_C$; hom-bifunctor-c|hom bifunctor $[-,-]_C$; identity-point-id-x|identity point $\id_x$; composition functor; functor-higher-category-c-d-cat-infty-infty|functor higher category $[C,D]_{\mathbf{Cat}_{\infty,\infty}}$; composition-functors|composition functors; local hom-objects"}

For every @{term:def:decoded-higher-category} (@def:higher-category) $C$ and points $x,y\colon *\to C$, fix a classifying point
$$
h_{[x,y]_C}\colon
*
\too
\mathbf{Cat}_{\infty,\infty}
$$
and write
$$
[x,y]_C:=\int_*h_{[x,y]_C}.
$$
These hom-objects form a bifunctor
$$
[-,-]_C\colon
C^{\opop}\times C
\too
\mathbf{Cat}_{\infty,\infty}.
$$
Its value at $(x,y)$ is the classifying point $h_{[x,y]_C}$.
They have identity points
$$
\id_x\colon *\too[x,x]_C
$$
and @{term:def:internal-hom/composition-functors}
$$
[y,z]_C\times[x,y]_C
\too
[x,z]_C.
$$
The associativity and unit cells and their higher coherences are part of the $(\infty,\infty)$-categorical structure.

For @{term:def:higher-category/higher-categories} classified by $h_C,h_D\colon *\to\mathbf{Cat}_{\infty,\infty}$, let
$$
h_{[C,D]_{\mathbf{Cat}_{\infty,\infty}}}
:=
[-,-]_{\mathbf{Cat}_{\infty,\infty}}\circ(h_C,h_D)
\colon *\too\mathbf{Cat}_{\infty,\infty}
$$
be the classifying point supplied by the local hom bifunctor, and write
$$
[C,D]_{\mathbf{Cat}_{\infty,\infty}}
:=
\int_*h_{[C,D]_{\mathbf{Cat}_{\infty,\infty}}}
$$
for the decoded functor @{term:def:higher-category}.
Its points are functors $C\to D$.
For @{term:def:higher-category/higher-categories} $A,C,D$, closedness gives
$$
[A\times C,D]_{\mathbf{Cat}_{\infty,\infty}}
\simeq
[A,[C,D]_{\mathbf{Cat}_{\infty,\infty}}]_{\mathbf{Cat}_{\infty,\infty}}.
$$
:::

::: {.definition #def:globular-boundary title="Sources and targets" defines="source; target; sources|sources; initial-source|Source; targets; parallel"}

A $1$-cell $f\colon *\to[x,y]_C$ has @{term:def:globular-boundary} $x$ and @{term:def:globular-boundary/target} $y$; an $(n+1)$-cell, being a $1$-cell of an iterated hom-object $[u,v]^{(n)}_C$, has @{term:def:globular-boundary} $u$ and @{term:def:globular-boundary/target} $v$.
@{term:def:globular-boundary/initial-source} and @{term:def:globular-boundary/target} are defined for cells of positive dimension only, and $0$-cells have neither.
For every cell of dimension at least $2$,
$$
s(s(\xi))=s(t(\xi)),
\qquad
t(s(\xi))=t(t(\xi)),
$$
since $s(\xi)$ and $t(\xi)$ are @{term:def:globular-boundary/parallel} cells of the same iterated hom-object.

Cells of positive dimension are @{term:def:globular-boundary/parallel} if they have the same @{term:def:globular-boundary} and the same @{term:def:globular-boundary/target}. In dimension zero any two objects of the same category are @{term:def:globular-boundary/parallel}.
:::

::: {.definition #def:cells title="Higher cells" defines="$0$-cell; value-1-cell|$1$-cell; value-2-cell|$2$-cell; value-3-cell|$3$-cell; higher cell; higher-cells|higher cells; morphism; morphisms; initial-morphism|Morphism; initial-morphisms|Morphisms"}

A $0$-cell of $C$ is a point $x\colon *\to C$.
For $0$-cells $x,y$, a $1$-cell is a point
$$
f\colon *\too[x,y]_C.
$$
We also call $f$ a @{term:def:cells/morphism} from $x$ to $y$.
For @{term:def:globular-boundary/parallel} $1$-cells $f,g$, a $2$-cell is a point
$$
\alpha\colon
*
\too
[f,g]_{[x,y]_C}.
$$
For @{term:def:globular-boundary/parallel} $2$-cells $\alpha,\beta$, a $3$-cell is a point
$$
\Gamma\colon
*
\too
[\alpha,\beta]_{[f,g]_{[x,y]_C}}.
$$
Iterating the same point and @{term:def:internal-hom} constructions defines all @{term:def:cells/higher-cells}.
:::

::: {.definition #def:equivalence-of-categories title="Invertible cells" defines="structure of reversibility; invertible cell; invertible"}

A @{term:def:equivalence-of-categories} is a family $\mcr$ of positive-dimensional cells in the iterated hom-objects such that, for every cell
$$
f\colon *\too[x,y]_C
$$
in $\mcr$, there is a cell
$$
g\colon *\too[y,x]_C
$$
in $\mcr$ and cells
$$
\eta\colon
*
\too
[g\circ f,\id_x]_{[x,x]_C},
\qquad
\epsilon\colon
*
\too
[f\circ g,\id_y]_{[y,y]_C}
$$
in $\mcr$.
A cell is @{term:def:equivalence-of-categories/invertible} if it belongs to a @{term:def:equivalence-of-categories} (see [@OR23, Definition 1.5.1]).

:::

## Cores and equivalences

::: {.definition #def:core title="Underlying homotopy type and core" defines="underlying homotopy type; pi-infty|$\Pi_\infty$; core; c-simeq|$C^{\simeq}$; cores"}

Let $\mcs=\mathbf{Types}$ and let
$$
i\colon\mcs\hookrightarrow\mathbf{Cat}_{\infty,\infty}
$$
be the full inclusion of groupoidal @{term:def:higher-category/higher-categories}.
The functor
$$
\Pi_\infty\colon\mathbf{Cat}_{\infty,\infty}\too\mcs
$$
is the @{term:def:core} obtained by inverting every @{term:def:cells/morphism}.
The functor $C\mapsto C^\simeq$ is the @{term:def:core/core} obtained by retaining every object and only the reversible cells in every positive dimension (@def:equivalence-of-categories) (see [@Lur18c, Tags 01DQ and 02F5]).
:::

::: {.definition #def:equivalence-of-objects title="Equivalence of objects" defines="equivalence; equiv-c-x-y|$\operatorname{Equiv}_C(X,Y)$; x-simeq-y|$X\simeq Y$; equivalences|equivalences"}

Let $C$ be a @{term:def:higher-category} and let $X,Y\colon*\to C$ be objects.
A @{term:def:cells/morphism} $f\colon X\to Y$ is an @{term:def:equivalence-of-objects} if the cell $f\colon*\to[X,Y]_C$ is @{term:def:equivalence-of-categories/invertible} in the sense of @def:equivalence-of-categories.
Let
$$
\operatorname{Equiv}_C(X,Y)\subseteq\operatorname{Map}_C(X,Y)
$$
be the union of components containing @{term:def:equivalence-of-objects/equivalences}. This is well-defined for the specified reversible-cell @{term:def:core/core}: a reversible $2$-cell from $f$ to $f'$ transports an inverse and its reversible unit and counit by composition and whiskering. Thus $f$ is an @{term:def:equivalence-of-objects} if and only if $f'$ is. The argument applies successively along any zigzag of reversible $2$-cells.
Write $X\simeq Y$ for the claim that $\operatorname{Equiv}_C(X,Y)$ is nonempty.
:::

::: {.remark #rmk:equivalence-of-higher-categories title="Equivalences of higher categories"}

An @{term:def:equivalence-of-objects} of @{term:def:higher-category/higher-categories} $C$ and $D$ is an @{term:def:equivalence-of-objects} in $\mathbf{Cat}_{\infty,\infty}$ (@def:cat-infty): an @{term:def:equivalence-of-categories/invertible} point
$$
F\colon
*
\too
[C,D]_{\mathbf{Cat}_{\infty,\infty}}.
$$
:::

::: {.notation #not:higher-equivalence title="Notation for an equivalence of higher categories" defines="equivalence of higher categories; c-simeq-d|$C\simeq D$"}
For @{term:def:higher-category/higher-categories} $C$ and $D$, write $C\simeq D$ for a chosen @{term:not:higher-equivalence} as in @rmk:equivalence-of-higher-categories.
:::

::: {.definition #def:isomorphism-of-objects title="Isomorphisms and $n$-equivalences" defines="$0$-equivalence; isomorphism; equiv-c-n-x-y|$\operatorname{Equiv}_{C,n}(X,Y)$; isom-c-x-y|$\operatorname{Isom}_C(X,Y)$; x-simeq-n-y|$X\simeq_n Y$; x-cong-y|$X\cong Y$; n--equivalence|$n$-equivalence; isomorphisms|isomorphisms; initial-isomorphisms|Isomorphisms"}

Let $C$ be a @{term:def:higher-category} and let $f\colon x\to y$ be a cell of $C$, with $x,y$ in an iterated hom-object of $C$.
Define the $n$-equivalences by induction on $n\geq0$ [@OR23, Definitions 1.1.8 and 1.4.3]:

- $f$ is a @{term:def:isomorphism-of-objects} if there is a cell $g\colon y\to x$ with $g\circ f=\id_x$ and $f\circ g=\id_y$;
- for $n\geq1$, $f$ is an @{term:def:isomorphism-of-objects/n--equivalence} if there are a cell $g\colon y\to x$ and $(n-1)$-equivalences
$$
\eta\colon\id_x\too g\circ f\ \text{in}\ [x,x]_C,
\qquad
\epsilon\colon f\circ g\too\id_y\ \text{in}\ [y,y]_C.
$$

The cell $f$ is an @{term:def:isomorphism-of-objects/isomorphism} if there is a cell $g\colon y\to x$ with $g\circ f=\id_x$ and $f\circ g=\id_y$ such that, for every $n\geq1$, $g$ together with the identity cells $\eta=\id_{\id_x}$ and $\epsilon=\id_{\id_y}$ exhibits $f$ as an $n$-equivalence.

For objects $X,Y$, $\operatorname{Equiv}_{C,n}(X,Y)$ denotes the specified data $(f,g,\eta,\epsilon,\ldots)$ satisfying this finite recursive condition in the chosen presentation; $\operatorname{Isom}_C(X,Y)$ denotes [strict]{.other-sense} inverse data. Their forgetful maps to $\operatorname{Map}_C(X,Y)$ are not asserted to be inclusions of unions of components. Write $X\simeq_nY$ or $X\cong Y$ when the respective data exist.
:::

::: {.definition #def:adjunction title="Adjoint functors" defines="adjunction; left adjoint; right adjoint; adjoint; adjunctions; right adjoints; adjoints; left-adjoints|left adjoints"}

For functors $F\colon C\to D$ and $G\colon D\to C$, an @{term:def:adjunction} $F\dashv G$ is a natural @{term:def:equivalence-of-objects}
$$
\operatorname{Map}_D(Fx,y)\simeq\operatorname{Map}_C(x,Gy)
$$
in $x\in C$ and $y\in D$. We call $F$ the @{term:def:adjunction/left-adjoint} and $G$ the @{term:def:adjunction/right-adjoint}. For [ordinary]{.other-sense} categories this is a family of natural bijections of hom-sets [@Rie16, Definition 4.1.1].
:::

::: {.convention #conv:core-adjunctions title="The groupoidal inclusion" defines="groupoidal inclusion"}

For the @{term:conv:core-adjunctions} $i$ of @def:core, assume the @{term:def:adjunction/adjunctions}
$$
\Pi_\infty\dashv i\dashv(-)^\simeq.
$$
The @{term:def:adjunction/left-adjoint} sends $C$ to its @{term:def:core}. The @{term:def:adjunction/right-adjoint} sends $C$ to its @{term:def:core/core}, whose arrows are the @{term:def:equivalence-of-objects/equivalences} of $C$.
:::

::: {.definition #def:initial-terminal title="Initial, terminal, and contractible objects" defines="terminal object; initial object; contractible higher category; terminal-objects|terminal objects; initial-objects|initial objects; contractible|contractible; terminal"}

The following mapping-space tests concern the underlying $(\infty,1)$ category formed from the specified hom-cores. An enriched @{term:def:initial-terminal} additionally requires each whole @{term:def:internal-hom} to be @{term:def:initial-terminal/terminal} in the enriching category; a @{term:def:initial-terminal/contractible} @{term:def:core/core} alone does not assert this stronger property.

An object $t\colon*\to C$ is @{term:def:initial-terminal/terminal} in the underlying $(\infty,1)$ category if $\operatorname{Map}_C(x,t)$ is @{term:def:initial-terminal/contractible} for every $x\colon*\to C$.
An object $i\colon*\to C$ is initial if $\operatorname{Map}_C(i,x)$ is @{term:def:initial-terminal/contractible} for every $x\colon*\to C$.
A @{term:def:higher-category} is @{term:def:initial-terminal/contractible} when it is equivalent to $*$.
:::
