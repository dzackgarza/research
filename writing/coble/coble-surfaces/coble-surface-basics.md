# Basics of Coble surfaces

::: {.proposition #prop:coble-k3-type-snc title="Coble surfaces of K3 type and their terminal models"}

Let $S$ be a @{term:def:coble-surface} of K3 type, so that $\abs{-2K_S} = \theset{C}$ with $C$ a reduced divisor.
Then $C$ is a reduced union of smooth rational curves and is a simple normal crossing divisor.
Blowing up the singular points of $C$ gives a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type in the sense of @def:terminal-coble-k3-type [@DK25, §9.1].
:::

::: {.proof proves="prop:coble-k3-type-snc"}
By [@DZ99, Lemma 1.4] every component of the reduced member is a smooth rational curve and all its singularities are transverse double points.
At each such point the blowup $\pi$ with exceptional curve $E$ gives
$$
C'=\pi^*C-2E\sim -2(\pi^*K_S+E)=-2K_{S'}.
$$
It separates the two branches.
A member of $\abs{-K_{S'}}$ would push down to a member of $\abs{-K_S}$, and any anti-bicanonical member must push down to $C$ with the exceptional coefficient determined by its class.
After all the blowups the unique member is smooth.
A further blowup yielding a @{term:def:coble-surface} would require multiplicity at least two in this member, which is impossible [@DK25, §9.1].
:::

::: {.lemma #lem:coble-boundary-pairing title="Pairwise intersection numbers of the boundary curves"}
Let $C_1,\ldots,C_n$ be the @{term:def:coble-boundary-component/boundary-components} of a @{term:def:coble-surface} $S$ @{term:def:terminal-coble-k3-type}. Then $C_i\cdot C_j=-4\delta_{ij}$.
:::

::: {.proof proves="lem:coble-boundary-pairing"}
For $i=j$ this is @lem:coble-boundary-self-intersection. For $i\ne j$, the curves are smooth by @lem:coble-boundary-rational and disjoint by @lem:coble-boundary-disjoint, so @lem:intersection-disjoint-curves gives $C_i\cdot C_j=0$.
:::

::: {.lemma #lem:coble-canonical-boundary-degree title="Canonical degree of a boundary curve"}
Let $C_i$ be a @{term:def:coble-boundary-component/boundary-component} on a @{term:def:coble-surface} $S$ @{term:def:terminal-coble-k3-type}. Then $K_S\cdot C_i=2$.
:::

::: {.proof proves="lem:coble-canonical-boundary-degree"}
The smooth divisor $C$ of @lem:coble-boundary-unique is reduced, so it is the sum of its @{term:def:coble-boundary-component/boundary-components}, each with multiplicity one. Since $C\in\abs{-2K_S}$, the definition of the @{term:def:complete-linear-system} gives $C\sim-2K_S$.
By @lem:intersection-additive-divisor and @lem:intersection-linear-equivalence,
$$
-2(K_S\cdot C_i)=C\cdot C_i=\sum_j C_j\cdot C_i.
$$
The sum is $-4$ by @lem:coble-boundary-pairing.
:::

::: {.proposition #prop:coble-boundary-intersections title="Intersection numbers of the boundary components"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with @{term:def:coble-boundary-component/boundary-components} $C_1, \ldots, C_n$.
Then
$$
C_i\cdot C_j = -4\,\delta_{ij},
\qquad
K_S\cdot C_i = 2
.
$$

:::

::: {.proof proves="prop:coble-boundary-intersections"}

The first formula is @lem:coble-boundary-pairing. The second is @lem:coble-canonical-boundary-degree.

:::

::: {.definition #def:minimal-coble-surface title="Minimal Coble surface" defines="minimal Coble surface; minimal|minimal"}

A @{term:def:coble-surface} $S$ is @{term:def:minimal-coble-surface/minimal} if, for every $(-1)$-curve $E$ on $S$, the surface obtained by blowing down $E$ is not a @{term:def:coble-surface}&#32;[@DK25, proof of Prop. 9.1.4].

:::

::: {.proposition #prop:coble-one-boundary-minimal title="One boundary component implies minimal"}

A @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n = 1$ is @{term:def:minimal-coble-surface/minimal} in the sense of @def:minimal-coble-surface [@DK25, proof of Prop. 9.1.4].

:::

::: {.proof proves="prop:coble-one-boundary-minimal"}
The unique @{term:def:coble-boundary-component/boundary-component} $C$ satisfies $C^2=-4$ by @lem:coble-boundary-self-intersection. Since $C\sim-2K_S$, this implies $K_S^2=-1$. Let $f\colon S\to S'$ contract any $(-1)$-curve. Then $S'$ is a smooth @{term:def:projective-variety/projective} rational surface and the @{term:def:canonical-bundle/canonical-divisor} formula gives $K_{S'}^2=K_S^2+1=0$ (@prop:canonical-class-of-blowup). Riemann–Roch gives $\chi(\OO_{S'}(-K_{S'}))=\chi(\OO_{S'})+K_{S'}^2=1$. Serre duality gives $h^2(-K_{S'})=h^0(2K_{S'})=0$ because $S'$ is rational. Consequently $h^0(-K_{S'})=1+h^1(-K_{S'})\geq1$, so $S'$ is not a @{term:def:coble-surface}.
:::


::: {.definition #def:cremona-special title="Cremona-special point sets" defines="$\Aut(S)^*$; w-s|$W_S$; Cremona special point set; Cremona special"}

Let $\mathcal{P} = \theset{p_1, \ldots, p_n}\iscontainedin\PP^2$ be a set of points, some possibly infinitely near, and let $S$ be the blowup of $\PP^2$ at $\mathcal{P}$.
Let @{term:def:cremona-special} be the @{term:def:codomain-of-a-map/image} of $\Aut(S)$ in $\Orth(\Pic(S))$.
For a geometric @{term:def:based-module} $e_0, \ldots, e_n$ of $\Pic(S)$, let $W_S$ be the @{term:def:group/group} of isometries of $\Pic(S)$ generated by the @{term:def:reflection-in-a-vector/reflections} in the classes $e_0 - e_1 - e_2 - e_3$ and $e_i - e_{i+1}$ for $1\leq i\leq n-1$.

$\mathcal{P}$ is @{term:def:cremona-special/cremona-special} if $n\geq 9$ and $\Aut(S)^*$ has finite @{term:def:index} in $W_S$. Then $S$ is also called @{term:def:cremona-special/cremona-special}.
:::

::: {.definition #def:unnodal-coble-point-set title="Unnodal point sets" defines="unnodal point set; unnodal Coble surface; unnodal-point-sets|Unnodal point sets; unnodal-coble-surfaces|unnodal Coble surfaces; unnodal|unnodal; initial-unnodal|Unnodal"}
A point set $\mathcal P$ is @{term:def:unnodal-coble-point-set/unnodal} if its blowup $S$ contains no smooth rational curve of self-intersection $-2$. In this case the surface is also called @{term:def:unnodal-coble-point-set/unnodal}.
:::

The independence of $W_S$ from the geometric @{term:def:based-module} is the assertion of [@CD12, §1.1, §1.3, §1.4].

::: {.theorem #thm:cremona-special-classification title="Cremona special point sets over the complex numbers"}

Let $\mathcal{P}\iscontainedin\PP^2_\CC$ be a @{term:def:cremona-special/cremona-special} point set.
Then $\mathcal{P}$ is @{term:def:unnodal-coble-point-set/unnodal}, and either $n = 9$ and $\mathcal{P}$ is a Halphen set, or $n = 10$ and $\mathcal{P}$ is a Coble set: the set of the ten points blown up to give a @{term:def:coble-surface} $S$ with $K_S^2 = -1$ and $\abs{-2K_S}$ consisting of one @{term:def:irreducible-closed-subset/irreducible} curve.
Conversely, every @{term:def:unnodal-coble-point-set/unnodal} Halphen set and every @{term:def:unnodal-coble-point-set/unnodal} Coble set is @{term:def:cremona-special/cremona-special}.
@{term:def:unnodal-coble-point-set/unnodal-point-sets} form a Zariski open subset among Halphen sets of each fixed @{term:def:halphen-surface-index/index} and among the point sets defining @{term:def:coble-surface/coble-surfaces}.
:::

::: {.proof proves="thm:cremona-special-classification"}
The Main Theorem of [@CD12, §1.4] gives unnodality and the alternatives of a Halphen set, a Coble set, or a Harbourne set in positive @{term:def:characteristic-of-field/characteristic}.
Over $\CC$ only the first two occur.
It also proves the converse for each @{term:def:unnodal-coble-point-set/unnodal} set.
In the second case blowing up ten points gives $K_S^2=9-10=-1$, and the anti-bicanonical description is the Coble-set condition of [@CD12, §3.1].
For each fixed @{term:def:halphen-surface-index/halphen-index} the excluded configurations form a @{term:def:closed-subset/closed-set} by [@CD12, Proposition 2.5 and Remark 2.9].
The corresponding assertion for Coble sets is [@CD12, Theorem 3.2 and Remark 3.3].
:::
