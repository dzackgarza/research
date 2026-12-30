# Loops and suspension {#sec-loops-suspension}

Let $\mcc$ be a pointed $\infty$-category, with @{term:def:preadditive/zero-object} $*$, and suppose that it has the finite limits and @{term:def:limit/colimits} required below.

::: {.definition #def:fiber-cofiber title="Fibers and cofibers" defines="fiber; cofiber; fib-f|$\operatorname{Fib}(f)$; cof-f|$\operatorname{Cof}(f)$; fibers|fibers; cofibers"}
[]{#sec-cobase-changes}

For $f\colon X\to Y$, its @{term:def:fiber-cofiber} over the zero @{term:def:cells/morphism} $0\colon *\to Y$ is defined by the cartesian square

\begin{tikzcd}
\operatorname{Fib}(f)
  \arrow[r,"p_X"]
  \arrow[d,"p_*"']
  \arrow[dr,phantom,very near start,"\lrcorner"] &
X \arrow[d,"f"]\\
* \arrow[r,"0"'] & Y
\end{tikzcd}

The fiber-product notation for its apex is
$$
\operatorname{Fib}(f)=X\times_Y *.
$$
The @{term:def:fiber-cofiber/cofiber} is defined by the cocartesian square

\begin{tikzcd}
X
  \arrow[r,"f"]
  \arrow[d,"0"']
  \arrow[dr,phantom,very near end,"\ulcorner"] &
Y \arrow[d,"i_Y"]\\
* \arrow[r,"i_*"'] & \operatorname{Cof}(f)
\end{tikzcd}

The @{term:def:pullback-square/pushout} notation for its apex is
$$
\operatorname{Cof}(f)=Y\amalg_X *.
$$
In the notation of @def:fiber-over-point, $\operatorname{Fib}(f)$ is the @{term:def:fiber-over-point/fiber} over the zero point.
These definitions specialize in pointed spaces to the usual homotopy @{term:def:fiber-cofiber} and homotopy @{term:def:fiber-cofiber/cofiber}.
:::

::: {.definition #def:loops-suspension title="Loops and suspension" defines="loop object; suspension object; omega-x|$\Omega X$; sigma-x|$\Sigma X$; loops; loop"}

For an object $X$ of $\mcc$, the @{term:def:loops-suspension} @{term:def:loops-suspension/omega-x} is defined by the @{term:def:pullback-square} square

\begin{tikzcd}
\Omega X
  \arrow[r,"\operatorname{pr}_2"]
  \arrow[d,"\operatorname{pr}_1"']
  \arrow[dr,phantom,very near start,"\lrcorner"] &
* \arrow[d,"0"]\\
* \arrow[r,"0"'] & X
\end{tikzcd}

The @{term:def:loops-suspension/suspension-object} @{term:def:loops-suspension/sigma-x} is defined by the @{term:def:pullback-square/pushout} square

\begin{tikzcd}
X
  \arrow[r,"0"]
  \arrow[d,"0"']
  \arrow[dr,phantom,very near end,"\ulcorner"] &
* \arrow[d,"j_1"]\\
* \arrow[r,"j_2"'] & \Sigma X
\end{tikzcd}

Thus
$$
\Omega X=*\times_X *,
\qquad
\Sigma X=*\amalg_X *.
$$
In pointed spaces these are the usual loop-space and reduced-suspension constructions.
:::

## Suspensions and walking arrows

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

::: {.definition #def:spheres title="Spheres" defines="sphere; s-n|$S^{n}$; spheres|spheres; s--1|$S^{-1}$"}

Define the @{term:def:spheres} @{term:def:spheres/s-n} recursively by
$$
S^{-1}:=\varnothing,
\qquad
S^{n}:=\Sigma S^{n-1}\quad(n\geq0).
$$
Since the @{term:def:pullback-square/pushout} of $*\from\varnothing\to*$ is the coproduct, $S^{0}=*\amalg*$, the bipointed object indexing the @{term:def:comma-category} of @def:B01-construction.
:::

For $n\geq1$ the two hemispheres are the [cones]{.other-sense} on the equator, giving the suspension description of @def:spheres.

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

::: {.proposition #prop:iterated-hom-cells title="Cells of an iterated hom-object"}

Write $[x,y]^{(1)}_C:=[x,y]_C$ and, for a choice of @{term:def:globular-boundary/parallel} $k$-cells $u,v$ of $C$, write $[u,v]^{(k+1)}_C$ for the @{term:def:internal-hom} formed at the $k$-th stage of @def:cells.
By construction the $n$-cells of $[u,v]^{(k)}_C$ are the $(n+k)$-cells of $C$ that are @{term:def:globular-boundary/parallel} over the chosen $u,v$; in particular its $0$-cells are the $k$-cells of $C$ between them.
Passing from $C$ to a @{term:def:internal-hom} therefore lowers the dimension of every cell by one, and its @{term:def:adjunction/adjoint} direction is $B_{01}\dashv\Omega_{01}$ (@def:B01-construction).
:::

::: {.proof}

Apply the @{term:def:adjunction} characterizing the @{term:def:closed-monoidal/internal-hom} (@def:internal-hom) twice and the universal property (@def:universal-arrow) of the coproduct.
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

::: {.question #qst:higher-arrow-and-truncation-model title="Compare the arrow presentation and truncation tower in the chosen higher model"}
Which arrow object and which transformations over identity endpoints recover every specified @{term:def:internal-hom}? How do the answers differ for [strict]{.other-sense}, pseudonatural and lax squares? Do the truncation @{term:def:adjunction/adjunctions} of @def:infinity-category-universe exist compatibly with the finite-dimensional @{term:def:core/core} construction, and how do they relate local cell dimension to mapping-space truncation? The unbounded model is the one sought in @qst:unbounded-higher-family-classifier. [Research #843](https://github.com/dzackgarza/research/issues/843).
:::

## Evaluation with a variable point {#sec-evaluation-variable-point}

Let $\mathcal C$ be a cartesian @{term:def:closed-monoidal/closed} category with @{term:def:pullback-square/pullbacks} and @{term:def:initial-terminal} $1$. The identity of $B^A$ corresponds under the exponential @{term:def:adjunction} (@def:closed-monoidal) to $\mathrm{ev}\colon B^A\times A\to B$. Equivalently, internal composition gives $B^A\times A^1\to B^1$ under the [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} $A^1\cong A$ and $B^1\cong B$. For any test object $U$, [evaluation]{.other-sense} sends a pair $f\colon U\times A\to B$, $a\colon U\to A$ to $f\circ(\mathrm{id}_U,a)\colon U\to B$. This formula @{term:def:commutative-diagram/commutes} with precomposition in $U$.

A point $a\colon1\to A$ alone gives $\mathrm{ev}_a\colon B^A\to B$ by restriction along $(\mathrm{id},a\circ !)$. A point $b\colon1\to B$ alone gives a @{term:def:pullback-square} with two projections:
$$
B^A\xleftarrow{\ \mathrm{pr}_1\ } E_b=(B^A\times A)\times_B1
\xrightarrow{\ \mathrm{pr}_2\ } A.
$$
Over a point $f\colon1\to B^A$ corresponding to $\bar f\colon A\to B$, the @{term:def:fiber-over-point/fibre} of $E_b\to B^A$ is $A\times_{B}1$ along $\bar f$ and $b$. Over $a\colon1\to A$, the @{term:def:fiber-over-point/fibre} of $E_b\to A$ is $B^A\times_{B}1$ along $\mathrm{ev}_a$ and $b$. These identifications follow by pasting @{term:def:pullback-square/pullbacks}. In sets, the first projection sends $(f,a)$ with $f(a)=b$ to $f$. Its @{term:def:codomain-of-a-map/image} consists of the maps that hit $b$, whereas its @{term:def:fiber-over-point/fibre} over $f$ retains every choice of preimage. The second projection has as its @{term:def:fiber-over-point/fibre} over $a$ the maps $(A,a)\to(B,b)$.

External global points $\Gamma=\operatorname{Hom}_{\mathcal C}(1,-)$ preserve @{term:def:pullback-square/pullbacks}. Applied to the defining square of $E_b$, this gives
$$
\Gamma(E_b)\cong
\qty{\operatorname{Hom}_{\mathcal C}(A,B)\times\Gamma(A)}
\times_{\Gamma(B)}\Gamma(1).
$$
Here $\Gamma(B^A)\cong\operatorname{Hom}_{\mathcal C}(A,B)$ by @{term:def:adjunction}. The two maps to $\Gamma(B)$ send $(f,a)$ to $f\circ a$ and the unique element of $\Gamma(1)$ to $b$, respectively. In a cartesian @{term:def:closed-monoidal/closed} $\infty$-category with @{term:def:pullback-square/pullbacks}, external points form mapping spaces and the displayed @{term:def:pullback-square} is a homotopy @{term:def:pullback-square}. A point of this @{term:def:fiber-over-point/fibre} includes a @{term:def:path-connectedness} from $f\circ a$ to $b$.

For an interval presented by a factorization $1\amalg1\xrightarrow{j}I\to1$, its endpoints are $a_i=j\circ\iota_i$ for the coprojections $\iota_i\colon1\to1\amalg1$. Hence a @{term:def:path-connectedness} starting at $b$ is [represented]{.other-sense} by the @{term:def:pullback-square} of $\mathrm{ev}_{a_0}\colon B^I\to B$ along $b$. Letting the point of $I$ vary instead gives @{term:def:path-connectedness/paths} equipped with a point at which they take the value $b$.

## Arrow categories and path spaces {#sec-interval-presentations}

For a @{term:def:higher-category} $C$, [evaluation]{.other-sense} at the endpoints of the constructed walking arrow gives
$$
[[1],C]\too C\times C.
$$

For [ordinary]{.other-sense} categories the [strict]{.other-sense} endpoint @{term:def:fiber-over-point/fibre} is the discrete Hom-set. In a higher model, identifying an endpoint @{term:def:fiber-over-point/fibre} with the full local hom-category requires the specified arrow object and its transformations; this is @qst:higher-arrow-and-truncation-model. Once the @{term:def:internal-hom} is supplied, its @{term:def:core/core} gives $\operatorname{Map}_C(x,y)$; its groupoid completion is a different homotopy type (@prop:completion-is-not-mapping-core). The analogous local object $[x,x]_C$ is the endomorphism category, and its @{term:def:subcategory} on @{term:def:equivalence-of-objects} $1$-cells retains higher transformations; the @{term:def:core/core} of that subcategory is the @{term:def:equivalence-of-objects} space.

::: {.question #qst:arrow-fibre-fullness title="In what sense does the arrow category contain a hom-category?"}

For an [ordinary]{.other-sense} category $C$, the endpoint functor $\operatorname{Fun}([1],C)\to C\times C$ sends a @{term:def:commutative-diagram/commutative} square to its two vertical maps. Its [strict]{.other-sense} @{term:def:fiber-over-point/fibre} over $(x,y)$ contains the arrows $x\to y$. A square in that @{term:def:fiber-over-point/fibre} must have vertical maps $\id_x,\id_y$, so its two [horizontal]{.other-sense} arrows agree. The @{term:def:fiber-over-point/fibre} is the discrete category on $\Hom_C(x,y)$.

Is it full on those objects? In vector spaces the square from $\id_V$ to itself with both vertical maps zero @{term:def:commutative-diagram/commutes}. For $V\ne0$, the square lies outside the endpoint @{term:def:fiber-over-point/fibre}. In a [strict]{.other-sense} $2$-category there is a further choice. Strictly commuting squares with identity endpoints still impose equality of the [horizontal]{.other-sense} arrows. A lax square with the same endpoints can carry a specified $2$-cell between them; reversing the lax convention reverses its direction. Which arrow construction and which cells over the identities recover the intended hom-category? This choice is part of interpreting the endpoint square in @def:mapping-spaces.
:::

## The suspension-loop adjunction {#sec-adjunctions}

When $\mcc$ is pointed and has finite limits and @{term:def:limit/colimits}, suspension is @{term:def:adjunction/left-adjoint} to @{term:def:loops-suspension/loops}:
$$
\adj{\mcc}{\mcc}{\Sigma}{\Omega},
\qquad \Sigma\dashv\Omega.
$$
For $\mcc=\mcs_*$, the $\infty$-category of pointed spaces, this recovers the classical @{term:def:adjunction}
$$
\operatorname{Map}_*(\Sigma X,Y)\simeq
\operatorname{Map}_*(X,\Omega Y).
$$

::: {.question #qst:loops-derived-endomorphisms title="Which object is being looped when endomorphisms appear?"}

In a @{term:def:stable-infinity-category/stable} $\infty$-category $\mathcal C$, the @{term:def:loops-suspension} $\Omega B=0\times_B0$ belongs to $\mathcal C$. The mapping spectrum $\operatorname{map}_{\mathcal C}(A,-)$ @{term:def:preserve-reflect-create/preserves} this @{term:def:pullback-square}. Hence
$$
\operatorname{map}_{\mathcal C}(A,\Omega B)\simeq\Omega\operatorname{map}_{\mathcal C}(A,B).
$$
For the derived $\infty$-category of an [ordinary]{.other-sense} ring $R$, put a module $A$ in @{term:def:graded-object/degree} zero. With cohomological shift $[n]$, its derived endomorphisms give
$$
\pi_{-n}\operatorname{map}(A,A)=\Hom_{D(R)}(A,A[n])=\operatorname{Ext}^n_R(A,A),\qquad n\ge0 .
$$

What does a @{term:def:loops-suspension/loop} *at* $A$ in the space of objects give? The @{term:def:core/core} $\mathcal C^\simeq$ retains only @{term:def:equivalence-of-objects/equivalences}, so $\Omega_A(\mathcal C^\simeq)\simeq\operatorname{Aut}_{\mathcal C}(A)$. Inside $\Omega^\infty\operatorname{map}(A,A)$ this is the union of components @{term:def:equivalence-of-categories/invertible} under composition.
:::

## Extending the sequences {#sec-extended-sequences}

For $f\colon X\to Y$ the @{term:def:fiber-cofiber} square of @def:fiber-cofiber may be extended to the left, since the @{term:def:fiber-cofiber} of $\operatorname{Fib}(f)\to X$ is computed by a pasted @{term:def:pullback-square} square and is $\Omega Y$:
$$
\cdots\too
\Omega X\too
\Omega Y\too
\operatorname{Fib}(f)\too
X\xrightarrow{\;f\;}Y .
$$
Dually the @{term:def:fiber-cofiber/cofiber} square extends to the right,
$$
X\xrightarrow{\;f\;}Y\too
\operatorname{Cof}(f)\too
\Sigma X\too
\Sigma Y\too\cdots,
$$
each stage being the @{term:def:fiber-cofiber} or @{term:def:fiber-cofiber/cofiber} of the preceding @{term:def:cells/morphism} (see [@nlab:fiber_sequence]).

::: {.definition #def:based-loop title="Loop and base point" defines="loop; based loop; base point of a loop; loops; based; base point; loop-based-at-x-0|loop based at $x_0$"}
A @{term:def:based-loop} in a topological space $X$ is a @{term:def:path-connectedness} $f\colon[0,1]\to X$ with $f(0)=f(1)=x_0$. The common endpoint $x_0$ is its @{term:def:based-loop/base-point}, and $f$ is a @{term:def:based-loop/loop-based-at-x-0}. The set of homotopy classes, relative to the endpoints, of @{term:def:based-loop/loops} @{term:def:based-loop/based} at $x_0$ is the fundamental @{term:def:group/group} $\pi_1(X,x_0)$ [@Hat02, Chapter 1, §1.1].
:::

::: {.definition #def:homotopy-groups title="Homotopy groups of a pointed space" defines="homotopy group; pi-n-x-x|$\pi_n(X,x)$; omega-n-x-x|$\Omega^n_xX$; homotopy-groups|homotopy groups"}

Let $\mcs_*$ be the $\infty$-category of pointed spaces.
For $(X,x)\in\mcs_*$ and $n\geq0$, set
$$
\pi_n(X,x):=\pi_0\qty{\Omega^n_xX},
$$
where $\Omega^0_xX:=X$ and $\Omega^{n}_xX:=\Omega_x\Omega^{n-1}_xX$, each @{term:def:loops-suspension} taken at the basepoint supplied by the previous stage.
For $n\geq1$ the composition of @{term:def:based-loop/loops} (@def:loops-suspension) makes $\pi_n(X,x)$ a @{term:def:group/group}, and for $n\geq2$ an abelian @{term:def:group/group}.
These are the @{term:def:group/groups} appearing in the truncation conditions of @def:truncated and in the long @{term:def:exact-pair} of @{term:def:homotopy-groups/homotopy-groups}.
:::

::: {.definition #def:fiber-sequence title="Fiber sequences" defines="fiber sequence"}

A composable pair $F\to E\to B$ is a @{term:def:fiber-sequence} when $F$ is equivalent to the homotopy @{term:def:fiber-cofiber} over a specified basepoint of $B$.
Applying @{term:def:homotopy-groups/homotopy-groups} gives the long @{term:def:exact-pair}.
Its component-level portion is the pointed-set sequence of @sec-pi0-fiber.
:::

## Connected components and fibers {#sec-pi0-fiber}

The functor $\pi_0\colon\mcs\to\mathbf{Set}$ sends a space to its set of components.
It does not preserve arbitrary homotopy @{term:def:pullback-square/pullbacks}.
For a @{term:def:fiber-sequence} $F\to E\to B$, the associated @{term:def:exact-pair} of @{term:def:exact-pair/pointed-sets} contains
$$
\pi_1(B,b)\too\pi_0(F)\too\pi_0(E)
\too\pi_0(B).
$$
Consequently, the @{term:def:injective-map/fiber} of $\pi_0(E)\to\pi_0(B)$ need not equal $\pi_0(F)$ [@May99, Ch. 9 §3, last display].

## The spaces of the sphere spectrum {#sec-sphere-spectrum-spaces}

::: {.definition #def:q-construction title="The infinite loop space $QX$" defines="$QX$"}
For a @{term:def:based-loop/based} CW complex $X$, define @{term:def:q-construction} by
$$
QX=\operatorname*{colim}_{r\geq 0}\Omega^r\Sigma^r X .
$$
The transition map at stage $r$ is $\Omega^r$ applied to the unit $\Sigma^r X\to\Omega\Sigma(\Sigma^r X)$ of the suspension-loop @{term:def:adjunction} (@sec-adjunctions) [@May99, p. 233].
:::

::: {.question #qst:stable-stem-from-qs title="Can the geometry of $QS^n$ compute a stable stem independently?"}
For $n\geq0$ and $k>0$, take the constant @{term:def:loops-suspension/loop} as basepoint. The definition gives [@May99, p. 233]
$$
\pi_{n+k}(QS^n)\cong\operatorname*{colim}_r\pi_{n+k+r}(S^{n+r})
=\pi_k^{\mathrm s}(S^0).
$$
For which $k$ can one compute the left side from a geometric model of $QS^n$ (@def:q-construction)? In a model by configurations of points labelled in $S^n$, which attaching maps or operations determine a homotopy class and its order? For $n=0$, which positive stems can one obtain from the [ordinary]{.other-sense} homotopy of the degree-zero component $Q_0S^0$ after @{term:def:group/group} completion?

Research question: [research#879](https://github.com/dzackgarza/research/issues/879).
:::

::: {.example #ex:qs-zero-first-stem title="The first stable stem from permutations"}
Under disjoint union, the groupoid of finite sets and bijections has classifying space $\coprod_{m\geq0}B\mathfrak S_m$. The Barratt–Priddy–Quillen theorem identifies its @{term:def:group/group} completion with $QS^0$ [@Seg74, Prop. 3.5 and §4]. On components, @{term:def:group/group} completion sends cardinality in $\mathbb N$ to @{term:def:degree-of-polynomial/degree} in $\ZZ$. In @{term:def:degree-of-polynomial/degree} zero it gives a @{term:def:homology/homology} @{term:def:isomorphism-of-objects/isomorphism} $B\mathfrak S_\infty\to Q_0S^0$, where $\mathfrak S_\infty=\bigcup_m\mathfrak S_m$ under the inclusions fixing the new letter.

The transpositions generate $\mathfrak S_\infty$, are conjugate, and have order two. The sign map detects their common class in the abelianization. Hence $H_1(B\mathfrak S_\infty;\ZZ)=\ZZ/2$. The fundamental @{term:def:group/group} of the infinite @{term:def:loops-suspension/loop} space $Q_0S^0$ is abelian, so its degree-one Hurewicz map is an @{term:def:isomorphism-of-objects/isomorphism}. This computes $\pi_1(Q_0S^0)=\ZZ/2$ from permutations and gives $\pi_1^{\mathrm s}(S^0)=\ZZ/2$ by @qst:stable-stem-from-qs.
:::
