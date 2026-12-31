# Generic elements, hypotheses, and localization {#sec-generic}

## Generic solutions {#sec-generic-solutions}

::: {.definition #def:generic-solution title="Generic solution" defines="generic solution"}

A defining equation denotes its @{term:def:generic-solution}: the distinguished element of the object the equation presents.
The generic cube root of $2$ is the class of $x$ in $\mathbb Q[x]/(x^3 - 2)$; the generic root of a monic separable polynomial is an element of its étale algebra.
Because the @{term:def:generic-solution} is a single element, its occurrences are correlated: for $z$ the generic cube root, $z \cdot z^{-1} = 1$ and $z^3 = 2$ identically.
The three embeddings $\mathbb Q[x]/(x^3-2)\to\mathbb C$ send the generic root to the three complex cube roots of $2$. The set of values is the set of these @{term:def:codomain-of-a-map/images}.
:::

A single value is obtained only by naming a @{term:def:cells/morphism} out of the presented object:

- Stated membership selects the unique compatible @{term:def:codomain-of-a-map/image} where one exists — the real cube root is the @{term:def:codomain-of-a-map/image} of the generic root under the unique embedding into $\mathbb R$.

- A convention such as a principal branch or a sign normalization selects a @{term:def:cells/morphism} out of the presented object.

## Hypotheses {#sec-hypotheses}

A computed statement may hold under hypotheses — nonvanishing, convergence, finiteness, flatness, @{term:def:characteristic-of-field/characteristic} restrictions, existence of a limit:
$$
\text{statement} \quad \text{provided} \quad C_1, \ldots, C_n.
$$
This is an [ordinary]{.other-sense} implication whose hypotheses are formal propositions: discharged when they follow from memberships in scope (@sec-elements-containment), and stated as hypotheses of the statement when not.

A relational hypothesis among already-named objects — $g \circ f = \mathrm{id}$, an equation between named elements — is a formal proposition and may be stated as a hypothesis.
When the relation is to be *consumed as data* rather than asserted — when later constructions depend on the retraction, not merely on its existence — the named objects are re-sited as a single object of the category of such diagrams (the retraction pair $(f, g, \, g \circ f = \mathrm{id})$ as an object of the category of retraction data), following the principle that a proposition becomes a @{term:def:cells/morphism} one level up.

## Case decomposition {#sec-case-decomposition}

There is no categorical union of classifiers (@sec-join-meet), so "the $A$ case or the $B$ case" is not a membership statement about one object.
Case analysis is a family of implications: a stated decomposition of a classifier (the prime $2$ and the [odd]{.other-sense} primes; a stratification by @{term:def:rank-of-free-module/rank}), one conditional statement per case (@sec-hypotheses), and the exhaustiveness of the decomposition as a proposition of its own — discharged or stated like any other hypothesis.

## Localization {#sec-localization}

A hypothesis is membership; there is no assumption form to localize.
The base-change functor $-\otimes_\ZZ\mathbb Z_p$ sends $L$ to $L\otimes_\ZZ\mathbb Z_p$; its local invariants are invariants of that object (@sec-distinguished-functors).
For the genus construction, local profiles are invariants of the @{term:def:pullback-square/base-changes}, and the global-to-local [comparison]{.other-sense} uses the $\pi_0$ @{term:def:fiber-sequence} of @sec-pi0-fiber.
