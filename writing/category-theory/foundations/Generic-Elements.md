# Generic Elements, Hypotheses, and Localization {#sec-generic}

## Generic solutions {#sec-generic-solutions}

::: {.definition #def:generic-solution title="Generic solution" defines="generic solution"}

A defining equation denotes its @{term:def:generic-solution}: the distinguished element of the object the equation presents.
The generic cube root of $2$ is the class of $x$ in $\mathbb Q[x]/(x^3 - 2)$; the generic root of a monic separable polynomial is an element of its étale algebra.
Because the @{term:def:generic-solution} is a single element, its occurrences are correlated: for $z$ the generic cube root, $z \cdot z^{-1} = 1$ and $z^3 = 2$ identically.
The individual values are the images of the @{term:def:generic-solution} under the embeddings of the presented object ($\mathbb Q[x]/(x^3-2) \to \mathbb C$, three of them); the *set* of values is the image of the @{term:def:generic-solution} under all embeddings — a different object, produced by a different question.
:::

A single value is obtained only by naming a morphism out of the presented object:

- **Stated membership** selects the unique compatible image where one exists — the real cube root is the image of the generic root under the unique embedding into $\mathbb R$.

- **A convention** (a principal branch, a sign normalization) is a declared selection, applied at the point of use and recorded on every statement that consumed it; it is a named morphism like any other, changeable without touching the presented object.

The presented object is primary and choice-free; every choice is a named morphism out of it.

## Hypotheses {#sec-hypotheses}

A computed statement may hold under hypotheses — nonvanishing, convergence, finiteness, flatness, characteristic restrictions, existence of a limit:
$$
\text{statement} \quad \text{provided} \quad C_1, \ldots, C_n.
$$
This is an ordinary implication whose hypotheses are formal propositions: discharged when they follow from memberships in scope (@sec-elements-containment), and stated as hypotheses of the statement when not.
Hypotheses are part of the statement, not commentary attached to it, and a statement is never displayed stripped of undischarged hypotheses.

A relational hypothesis among already-named objects — $g \circ f = \mathrm{id}$, an equation between named elements — is a formal proposition and may be stated as a hypothesis.
When the relation is to be *consumed as data* rather than asserted — when later constructions depend on the retraction, not merely on its existence — the named objects are re-sited as a single object of the category of such diagrams (the retraction pair $(f, g, \, g \circ f = \mathrm{id})$ as an object of the category of retraction data), following the principle that a proposition becomes a morphism one level up.

## Case decomposition {#sec-case-decomposition}

There is no categorical union of classifiers (@sec-join-meet), so "the $A$ case or the $B$ case" is not a membership statement about one object.
Case analysis is a family of implications: a stated decomposition of a classifier (the prime $2$ and the odd primes; a stratification by rank), one conditional statement per case (@sec-hypotheses), and the exhaustiveness of the decomposition as a proposition of its own — discharged or stated like any other hypothesis.
Nothing is concluded from an undischarged decomposition.

## Localization {#sec-localization}

A hypothesis is membership; there is no assumption form to localize.
Passage to a local setting is application of the named base-change functor, and the local invariants live on the local object: one does not "work $p$-adically" with $L$, one works with $L \otimes_\ZZ \mathbb Z_p$, an object of its own category reached by a distinguished 1-cell (@sec-distinguished-functors), and statements proved there are statements about $L \otimes_\ZZ \mathbb Z_p$.
Transferring a local statement back along the base change is a descent claim, stated and discharged as one — never an effect of closing a scope.
The genus construction is the worked instance: local profiles are read off the base changes, and the global-to-local comparison is the $\pi_0$ fiber-sequence machinery of @sec-pi0-fiber.
