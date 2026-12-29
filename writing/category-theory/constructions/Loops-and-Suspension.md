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

::: {.definition #def:fiber-sequence title="Fiber sequences" defines="fiber sequence"}

A composable pair $F\to E\to B$ is a @{term:def:fiber-sequence} when $F$ is equivalent to the homotopy @{term:def:fiber-cofiber} over a specified basepoint of $B$.
Applying @{term:def:homotopy-groups/homotopy-groups} gives the long @{term:def:exact-complex/exact} sequence.
Its component-level portion is the pointed-set sequence of @sec-pi0-fiber.
:::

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

::: {.definition #def:homotopy-groups title="Homotopy groups of a pointed space" defines="homotopy group; pi-n-x-x|$\pi_n(X,x)$; omega-n-x-x|$\Omega^n_xX$; homotopy-groups|homotopy groups"}

Let $\mcs_*$ be the $\infty$-category of pointed spaces.
For $(X,x)\in\mcs_*$ and $n\geq0$, set
$$
\pi_n(X,x):=\pi_0\qty{\Omega^n_xX},
$$
where $\Omega^0_xX:=X$ and $\Omega^{n}_xX:=\Omega_x\Omega^{n-1}_xX$, each @{term:def:bicomplete-cat-infinity} taken at the basepoint supplied by the previous stage.
For $n\geq1$ the composition of @{term:def:based-loop/loops} (@def:loops-suspension) makes $\pi_n(X,x)$ a @{term:def:group/group}, and for $n\geq2$ an abelian @{term:def:group/group}.
These are the @{term:def:group/groups} appearing in the truncation conditions of @def:truncated and in the long @{term:def:exact-complex/exact} sequence of @{term:def:homotopy-groups/homotopy-groups}.
:::
