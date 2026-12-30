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

::: {.proposition #prop:no-full-slice-cocartesian-classifier title="The full-slice cocartesian family functor is not representable"}
Already for $(\infty,1)$-categories, the functor taking a [base]{.other-sense} $B$ to the @{term:def:subcategory} of $\mathrm{Cat}_{\infty/B}$ on small cocartesian fibrations is not naturally of the form $\operatorname{Fun}(B,K)$.
:::

::: {.proof}
Let $B=D=[1]$. Over a point, the mapping space from $*\to *$ to $D\to *$ is the discrete two-point @{term:def:core/core} of $D$. Their @{term:def:pullback-square/pullbacks} over $B$ are $p=\mathrm{id}_B$ and $q:B\times D\to B$. In the full slice the mapping space from $p$ to $q$ is $\operatorname{Fun}(B,D)^\simeq$, the discrete three-point space consisting of the two @{term:def:diagram/constant-functors} and the identity. These functors have no nonidentity natural @{term:def:isomorphism-of-objects/isomorphisms}.

If a natural @{term:def:representable-presheaf} by $K$ existed, @{term:def:pullback-square} along $B\to *$ would correspond to the constant-diagram functor $K\to\operatorname{Fun}(B,K)$. This functor is @{term:def:faithful-functor/fully-faithful}: a constant diagram on $[1]$ has its value as @{term:def:limit/colimit}, so the @{term:def:limit/colimit} @{term:def:adjunction} identifies the mapping spaces between constant diagrams with those in $K$. It cannot change the above two-point space into a three-point space. This contradiction proves the claim.

The extra full-slice map is the diagonal section $i\mapsto(i,i)$. An arrow $(u,v)$ in $B\times D$ is cocartesian over $B$ exactly when $v$ is @{term:def:equivalence-of-categories/invertible}: compare it with the available cocartesian arrow $(u,\mathrm{id})$ using the universal property. The diagonal does not preserve this structure.
:::

::: {.theorem #thm:strong-cocartesian-classifier title="The classifier with strong morphisms"}
For each finite $d$ in Nuiten's Segal-space model, the $(d+1)$-category of $d$-cocartesian fibrations over an $(\infty,d+1)$-category $B$, with strong @{term:conv:ambient-categories/morphisms}, is naturally equivalent to
$$
\operatorname{Fun}_{d+1}(B,\mathrm{Cat}_d).
$$
In the usual $(\infty,1)$ specialization this is $\operatorname{Fun}(B,\mathrm{Cat}_\infty)\simeq\operatorname{Cocart}(B)$ with cocartesian-edge-preserving maps.
:::

::: {.proof}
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
For a point $s\colon *\to B$, the @{term:def:fiber-cofiber} over $s$ is $\int_*(F^{\sharp}\circ s)$.
A point of the family over $s$ is a point
$$
x\colon *\too\int_*(F^{\sharp}\circ s).
$$
For $B=*$ and $F^{\sharp}=h_C$, this recovers the points $x\colon *\to C$ of @def:higher-category. On @{term:def:cells/morphisms} the construction transports natural transformations to strong maps of families.
:::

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

::: {.proposition #prop:iterated-hom-cells title="Cells of an iterated hom-object"}

Write $[x,y]^{(1)}_C:=[x,y]_C$ and, for a choice of @{term:def:globular-boundary/parallel} $k$-cells $u,v$ of $C$, write $[u,v]^{(k+1)}_C$ for the @{term:def:internal-hom} formed at the $k$-th stage of @def:cells.
By construction the $n$-cells of $[u,v]^{(k)}_C$ are the $(n+k)$-cells of $C$ that are @{term:def:globular-boundary/parallel} over the chosen $u,v$; in particular its $0$-cells are the $k$-cells of $C$ between them.
Passing from $C$ to a @{term:def:internal-hom} therefore lowers the dimension of every cell by one, and its @{term:def:adjunction/adjoint} direction is $B_{01}\dashv\Omega_{01}$ (@def:B01-construction).
:::

::: {.proof}

Apply the @{term:def:adjunction} characterizing the @{term:def:closed-monoidal/internal-hom} (@def:internal-hom) twice and the universal property (@def:universal-arrow) of the coproduct.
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

::: {.definition #def:bicomplete-cat-infinity title="Limits, loops, and suspensions" defines="loop object; omega-x-x|$\Omega_xX$; sigma-a|$\Sigma A$"}

The @{term:def:higher-category} $\mathbf{Cat}_{\infty,\infty}$ has an @{term:def:initial-terminal/initial-object} $\varnothing$ and a @{term:def:initial-terminal} $*$, and it is @{term:def:complete/bicomplete}.
For a pointed @{term:def:higher-category} $(X,x)$, where $x\colon *\to X$, define the @{term:def:bicomplete-cat-infinity} @{term:def:bicomplete-cat-infinity/omega-x-x} by
$$
\Omega_xX:=*\times_X*.
$$
For a @{term:def:higher-category} $A$, define its suspension (@def:loops-suspension) by the @{term:def:pullback-square/pushout}

\begin{tikzcd}
A
  \arrow[r]
  \arrow[d]
&
*
  \arrow[d]
\\
*
  \arrow[r]
  \arrow[ru, phantom, very near start, "\ulcorner"]
&
\Sigma A.
\end{tikzcd}

The two coprojections $*\to\Sigma A$ make $\Sigma A$ bipointed.
:::

::: {.definition #def:spheres title="Spheres" defines="sphere; s-n|$S^{n}$; spheres|spheres; s--1|$S^{-1}$"}

Define the @{term:def:spheres} @{term:def:spheres/s-n} recursively by
$$
S^{-1}:=\varnothing,
\qquad
S^{n}:=\Sigma S^{n-1}\quad(n\geq0).
$$
Since the @{term:def:pullback-square/pushout} of $*\from\varnothing\to*$ is the coproduct, $S^{0}=*\amalg*$, the bipointed object indexing the @{term:def:comma-category} of @def:B01-construction.
:::

::: {.example #ex:initial-terminal-cat title="The initial and terminal higher categories"}

Closedness makes $-\times C$ a @{term:def:adjunction/left-adjoint}, so it @{term:def:preserve-reflect-create/preserves} @{term:def:limit/colimits} and in particular the @{term:def:initial-terminal/initial-object}:
$$
\varnothing\times C\simeq\varnothing,
\qquad
*\times C\simeq C,
\qquad
\varnothing\amalg C\simeq C.
$$
For hom-objects, $[\varnothing,C]\simeq*$ for every $C$, since $\varnothing$ is initial; $[C,\varnothing]\simeq\varnothing$ whenever $C$ has a point, since evaluating a point of $[C,\varnothing]$ at a point of $C$ would give a point of $\varnothing$, and a @{term:def:higher-category} with no points is $\varnothing$; and $[\varnothing,\varnothing]\simeq*$.
The initial category is the empty category $\varnothing$, and the @{term:def:terminal-category} is the one-object category $*$. They are not equivalent: there is no functor $*\to\varnothing$. A @{term:def:preadditive/zero-object} would be equivalent to both the initial and @{term:def:initial-terminal/terminal-objects}, which would give such a functor. Hence $\mathbf{Cat}_{\infty,\infty}$ has no @{term:def:preadditive/zero-object}.
:::

::: {.definition #def:B01-construction title="The $B_{01}$ construction" defines="bipointed higher category; endpoint hom functor; omega-01|$\Omega_{01}$; b-01|$B_{01}$; bipointed-higher-categories|bipointed higher categories"}

The @{term:def:higher-category} of @{term:def:B01-construction/bipointed-higher-categories} is the @{term:def:comma-category}
$$
((*\amalg *)\downarrow\id_{\mathbf{Cat}_{\infty,\infty}}).
$$
Its objects are @{term:def:cells/morphisms}
$$
x_0\amalg x_1\colon *\amalg *\too X.
$$
The @{term:def:B01-construction/endpoint-hom-functor} is
$$
\Omega_{01}\colon
((*\amalg *)\downarrow\id_{\mathbf{Cat}_{\infty,\infty}})
\too\mathbf{Cat}_{\infty,\infty},
\qquad
(X;x_0,x_1)\longmapsto[x_0,x_1]_X.
$$
Assume that $\Omega_{01}$ has a @{term:def:adjunction/left-adjoint}
$$
B_{01}\dashv\Omega_{01}.
$$
For a @{term:def:higher-category} $A=\int_*h_A$, the @{term:def:B01-construction} $B_{01}A$ has distinguished objects $0,1$ and hom-objects displayed by

\begin{tikzcd}[column sep=huge]
0
  \arrow[r, bend left=18, "A"]
  \arrow[loop left, "*"]
&
1
  \arrow[l, bend left=18, "\varnothing"]
  \arrow[loop right, "*"] .
\end{tikzcd}

Composition is given by the identity actions on $A$ and the unique @{term:def:cells/morphisms} from $\varnothing$.
The suspension (@def:loops-suspension) $\Sigma A$ is the @{term:def:pullback-square/pushout} in @def:bicomplete-cat-infinity.
The object $B_{01}A$ is characterized by the @{term:def:adjunction} $B_{01}\dashv\Omega_{01}$.
:::

::: {.definition #def:walking-arrow title="Walking arrows and ordinal categories" defines="$[0]$; value-1|$[1]$; s|$s$; t|$t$; ordinal-category-n|ordinal category $[n]$; walking chain"}

Define
$$
[0]:=*,
\qquad
[1]:=B_{01}*.
$$
Write $s,t\colon[0]\to[1]$ for the two distinguished objects.
For each integer $n\geq2$, define the ordinal category $[n]$, the @{term:def:walking-arrow/walking-chain} of $n$ composable arrows, by
$$
[n]:=
\underbrace{[1]\amalg_{[0]}[1]\amalg_{[0]}\cdots\amalg_{[0]}[1]}_{n\text{ copies}},
$$
where each @{term:def:pullback-square/pushout} identifies the @{term:def:globular-boundary/target} of one copy with the @{term:def:globular-boundary} of the next.
For a @{term:def:higher-category} $C$, the hom-object
$$
[[n],C]_{\mathbf{Cat}_{\infty,\infty}}
$$
is the @{term:def:higher-category} of functors $[n]\to C$ and their @{term:def:cells/higher-cells}.
:::

::: {.definition #def:mapping-spaces title="Walking-arrow presentation and mapping types" defines="underlying mapping type; map-c-x-y|$\operatorname{Map}_C(x,y)$; map-cat-infty-infty-c-d|$\operatorname{Map}_{\mathbf{Cat}_{\infty,\infty}}(C,D)$; groupoid-completed homotopy type; homotopy category"}

Precomposition with $s$ and $t$ gives
$$
(s^*,t^*)\colon
[[1],C]_{\mathbf{Cat}_{\infty,\infty}}
\too
[[0],C]_{\mathbf{Cat}_{\infty,\infty}}
\times
[[0],C]_{\mathbf{Cat}_{\infty,\infty}}
\simeq
C\times C.
$$
For points $x,y\colon*\to C$, the @{term:def:internal-hom} is the specified object of @def:internal-hom. Its presentation by an endpoint @{term:def:fiber-over-point/fibre} requires an arrow object with the correct transformations: in an [ordinary]{.other-sense} category the [strict]{.other-sense} @{term:def:fiber-over-point/fibre} of the functor category is its discrete Hom-set; in a @{term:def:higher-category} an [ordinary]{.other-sense} cartesian internal functor object need not retain the noninvertible @{term:def:cells/higher-cells} of the local hom. The following square is a required [comparison]{.other-sense} to be constructed in the chosen higher model, not a consequence of cartesian closedness alone:

\begin{tikzcd}
{[x,y]_C}
  \arrow[r]
  \arrow[d]
&
{[[1],C]_{\mathbf{Cat}_{\infty,\infty}}}
  \arrow[d, "{(s^*,t^*)}"]
\\
*
  \arrow[r, "{(x,y)}"']
  \arrow[ru, phantom, very near start, "\lrcorner"]
&
C\times C.
\end{tikzcd}

Its equivalence-sensitive mapping type is the @{term:def:core/core}
$$
\operatorname{Map}_C(x,y):=[x,y]_C^\simeq.
$$
Likewise,
$$
\operatorname{Map}_{\mathbf{Cat}_{\infty,\infty}}(C,D)
:=
[C,D]_{\mathbf{Cat}_{\infty,\infty}}^\simeq.
$$
The @{term:def:mapping-spaces/groupoid-completed-homotopy-type} $\Pi_\infty[x,y]_C$ need not agree with the mapping type, as @prop:completion-is-not-mapping-core shows. For the established $(\infty,1)$ category of categories, this mapping-space formula is [Kerodon, Construction 5.5.3.1 and Remark 5.5.3.5](https://kerodon.net/tag/0208).

The @{term:def:mapping-spaces/homotopy-category} of the underlying $(\infty,1)$-category has the same objects as $C$ and @{term:def:cells/morphism} sets $\pi_0\operatorname{Map}_C(x,y)$. Composition descends to components since it [preserves]{.other-sense} @{term:def:path-connectedness/paths}. The associativity and unit homotopies give equalities on components.
:::

::: {.proposition #prop:completion-is-not-mapping-core title="Completion changes equivalence components"}
The @{term:def:core/core} and groupoid completion of a functor category can have different components, and completion can connect an @{term:def:equivalence-of-objects} to a non-equivalence.
:::

::: {.proof}
For $D=[1]$, the natural transformation $\mathrm{id}_D\to c_1$ connects the identity to the @{term:def:initial-terminal/terminal} @{term:def:diagram/constant-functor}. The latter is not @{term:def:faithful-functor/fully-faithful}, since it sends $\operatorname{Hom}_D(1,0)=\varnothing$ to a singleton. Completion makes this transformation a @{term:def:path-connectedness}, whereas the @{term:def:core/core} does not: the two functors are not naturally isomorphic. Moreover $\operatorname{Fun}(*,D)^\simeq$ has two points, while $\Pi_\infty D$ is @{term:def:initial-terminal/contractible}. For every [ordinary]{.other-sense} $A$, $c_1$ is @{term:def:initial-terminal/terminal} in $\operatorname{Fun}(A,D)$, so all its groupoid completions are @{term:def:initial-terminal/contractible}; those completions would falsely pass the terminal-object test for $D$.
:::

::: {.question #qst:higher-arrow-and-truncation-model title="Compare the arrow presentation and truncation tower in the chosen higher model"}
Which arrow object and which transformations over identity endpoints recover every specified @{term:def:internal-hom}? How do the answers differ for [strict]{.other-sense}, pseudonatural and lax squares? Do the truncation @{term:def:adjunction/adjunctions} of @def:infinity-category-universe exist compatibly with the finite-dimensional @{term:def:core/core} construction, and how do they relate local cell dimension to mapping-space truncation? The unbounded model is the one sought in @qst:unbounded-higher-family-classifier. [Research #843](https://github.com/dzackgarza/research/issues/843).
:::

::: {.definition #def:initial-terminal title="Initial, terminal, and contractible objects" defines="terminal object; initial object; contractible higher category; terminal-objects|terminal objects; initial-objects|initial objects; contractible|contractible; terminal"}

The following mapping-space tests concern the underlying $(\infty,1)$ category formed from the specified hom-cores. An enriched @{term:def:initial-terminal} additionally requires each whole @{term:def:internal-hom} to be @{term:def:initial-terminal/terminal} in the enriching category; a @{term:def:initial-terminal/contractible} @{term:def:core/core} alone does not assert this stronger property.

An object $t\colon*\to C$ is @{term:def:initial-terminal/terminal} in the underlying $(\infty,1)$ category if $\operatorname{Map}_C(x,t)$ is @{term:def:initial-terminal/contractible} for every $x\colon*\to C$.
An object $i\colon*\to C$ is initial if $\operatorname{Map}_C(i,x)$ is @{term:def:initial-terminal/contractible} for every $x\colon*\to C$.
A @{term:def:higher-category} is @{term:def:initial-terminal/contractible} when it is equivalent to $*$.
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
Equivalently, for every $Z\colon*\to C$ and every point of $\operatorname{Map}_C(Z,Y)$, the corresponding @{term:def:fiber-cofiber} of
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

For arbitrary transformations the conclusion can fail, as @prop:completion-is-not-mapping-core shows.

::: {.remark #rmk:equivalence-of-higher-categories title="Equivalences of higher categories" defines="equivalence of higher categories; c-simeq-d|$C\simeq D$"}

An @{term:def:equivalence-of-objects} of @{term:def:higher-category/higher-categories} $C$ and $D$ is an @{term:def:equivalence-of-objects} in $\mathbf{Cat}_{\infty,\infty}$ (@def:cat-infty): an @{term:def:equivalence-of-categories/invertible} point
$$
F\colon
*
\too
[C,D]_{\mathbf{Cat}_{\infty,\infty}}.
$$
Write $C\simeq D$ when such an @{term:def:equivalence-of-objects} has been chosen.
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

[Strict]{.other-sense} invertibility is not invariant under a @{term:def:path-connectedness} in the functor @{term:def:core/core}. For the groupoid $D$ with two objects and exactly one @{term:def:cells/morphism} between each ordered pair, $\mathrm{id}_D$ is strictly @{term:def:equivalence-of-categories/invertible} and is naturally isomorphic to a @{term:def:diagram/constant-functor}, which is not bijective on objects and hence has no [strict]{.other-sense} inverse. The unbounded @{term:def:equivalence-of-objects} space of @def:equivalence-of-objects remains the component-invariant construction.
:::

::: {.definition #def:equality-of-objects title="Equality" defines="definitional equality; eq-x-y|$\operatorname{Eq}(X,Y)$; x-y|$X=Y$; initial-definitional-equality|Definitional equality"}

@{term:def:equality-of-objects/initial-definitional-equality} is judgmental equality in the chosen formal language.
For objects $X,Y$, $\operatorname{Eq}(X,Y)$ is the proposition type of ways $X$ is equal to $Y$: a $(-1)$-truncated type (@def:truncated).
The notation $X=Y$ records that $\operatorname{Eq}(X,Y)$ is inhabited.
No univalence principle is assumed.
:::
