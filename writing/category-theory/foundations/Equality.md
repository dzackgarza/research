# Equality

## Formal equality and semantic equivalence {#sec-equality-encodes}

Judgmental equality is relative to a formal language, an identity type to a chosen universe, and @{term:def:equivalence-of-objects} to a semantic category. The canonical-identification problem @qst:equality-construction asks for a [comparison]{.other-sense} with a fixed equality notion and specified retained structure.

## The identification space {#sec-identification-space}

Fix a model with @{term:def:internal-hom/local-hom-objects} and the reversible-cell @{term:def:core/core} of @def:core. Write
$$
\mathcal E(C,D)\subset[C,D]
$$
for the full higher subcategory on @{term:def:equivalence-of-objects} functors, and write
$$
E(C,D)=\mathcal E(C,D)^\simeq
$$
for its @{term:def:core/core}. The first retains noninvertible higher transformations; the second is a space. These are not interchangeable in homotopy quotients. The space $E(C,C)$ is the automorphism space under composition. An action of the whole @{term:def:higher-category} $\mathcal E(C,C)$ would require a separately specified higher categorical quotient.

::: {.proposition #prop:identification-aut-invariance title="Full automorphism invariance cannot select special equivalences"}
Suppose $\operatorname{Way}(C,D)$ is a @{term:def:replete-subcategory/replete} subspace of $E(C,D)$, meaning a union of connected components, or equivalently a $(-1)$-truncated inclusion of spaces, and is invariant under all automorphisms of the endpoints. If it contains an @{term:def:equivalence-of-objects}, then it is all of $E(C,D)$.
:::

::: {.proof proves="prop:identification-aut-invariance"}
Choose $e\in\operatorname{Way}(C,D)$ and an inverse. For any $f\in E(C,D)$, the composite $f e^{-1}$ is an automorphism of $D$ and $(f e^{-1})e\simeq f$. Invariance and repleteness therefore put $f$ in $\operatorname{Way}(C,D)$. Thus the subspace is full on every component and equals $E(C,D)$.
:::

For identifications preserving maps to a [base]{.other-sense} $W$, the endpoint automorphism spaces are taken over $W$.

## The equality predicate {#sec-equality-predicate}

For an actual space of chosen identifications with specified endpoint actions, the well-defined double homotopy quotient is
$$
Q(C,D)=
\operatorname{Way}(C,D)\mathbin{/\mkern-6mu/}
\qty{\operatorname{Aut}(D)\times\operatorname{Aut}(C)},
\qquad
(b,a)\cdot f=bfa^{-1}.
$$

A proposed further construction would require specified equivariant endpoint maps descending to
$$
(\bar s,\bar t):Q(C,D)\longrightarrow Q(C,C)\times Q(D,D)
$$
and specified @{term:def:base-point-linear-system/base-points} before the homotopy @{term:def:fiber-over-point/fibre}
$$
Q^0(C,D)=*\times_{Q(C,C)\times Q(D,D)}Q(C,D)
$$
can be formed. Composition by itself does not define those maps from a single $C\to D$ @{term:def:equivalence-of-objects}; inverse data, their action on @{term:def:cells/morphisms}, and coherent descent have to be supplied. [Even]{.other-sense} after supplying them, a point of $Q^0(C,C)$ does not prove that this space is @{term:def:initial-terminal/contractible}.

::: {.proposition #prop:equality-double-quotient-inertia title="The double quotient retains an automorphism stabilizer"}
For a nontrivial discrete @{term:def:group/group} $G$, acting on itself by $(b,a)\cdot f=bfa^{-1}$, the quotient $G\mathbin{/\mkern-6mu/}(G\times G)$ is equivalent to $BG$, not to a point.
:::

::: {.proof proves="prop:equality-double-quotient-inertia"}
The action is transitive. The @{term:def:group-orbit/stabilizer} of $1$ consists exactly of $(a,a)$ with $a\in G$. The full subgroupoid on $1$ is therefore the one-object groupoid with @{term:def:endomorphism-monoid/automorphism-group} $G$, and its inclusion into the action groupoid is @{term:def:faithful-functor/fully-faithful} and essentially surjective. Its nerve is $BG$, with fundamental @{term:def:group/group} $G$, so it is not @{term:def:initial-terminal/contractible}.

For a discrete two-element category $C$, the @{term:def:equivalence-of-objects} functors form $G=S_2$. In the natural choice in which both endpoint maps identify this $BG$ with itself, the remaining homotopy @{term:def:fiber-over-point/fibre} is the @{term:def:fiber-over-point/fibre} of the diagonal $BG\to BG\times BG$, namely $\Omega BG\simeq G$, also noncontractible.
:::

::: {.question #qst:equality-construction title="Can the intended canonical-identification predicate be constructed?"}
For a fixed formal equality notion $\operatorname{Eq}$, which identification spaces, endpoint @{term:def:endomorphism-monoid/automorphism-groups}, quotient models and coherent endpoint maps make the predicate $Q^0(C,D)\simeq *$ reflexive, @{term:def:form-axioms/symmetric} and transitive, with a [comparison]{.other-sense}
$$
\qty{Q^0(C,D)\simeq *}\simeq\operatorname{Eq}(C,D)?
$$
The equality notion and retained structure are part of the question. Full endpoint automorphism invariance and the double quotient impose the obstructions of @prop:identification-aut-invariance and @prop:equality-double-quotient-inertia.

Research question: [research#878](https://github.com/dzackgarza/research/issues/878).
:::

## Presentation by the walking equivalence {#sec-walking-equivalence}

In an established $(\infty,1)$ model the space of @{term:def:equivalence-of-objects} functors can be presented by @{term:def:equivalence-of-objects} data and then forgetting their inverse and coherences; the space of such coherent inverse data is @{term:def:initial-terminal/contractible} for an @{term:def:equivalence-of-objects} (@sec-inverse-data). The construction applies to the @{term:def:core/core} with fully coherent inverse data. The [comparison]{.other-sense} for an unbounded @{term:def:higher-category} retaining noninvertible transformations is @qst:unbounded-higher-family-classifier.

## Properties of the construction {#sec-equality-properties}

In a specified $(\infty,1)$ category, for objects $p_C:C\to W$ and $p_D:D\to W$ of its slice, let
$$
E_W(C,D)=\operatorname{Equiv}_{/W}(p_C,p_D),
\qquad
P_W(C,D)=\tau_{\le -1}E_W(C,D).
$$
The predicate $P_W$ asserts existence of an @{term:def:equivalence-of-objects} over $W$; its [comparison]{.other-sense} with the canonical-identification predicate is part of @qst:equality-construction.

::: {.proposition #prop:slice-equivalence-predicate title="The fixed-base existence predicate is an equivalence relation"}
The proposition $P_W$ is reflexive, @{term:def:equivalence-relation/symmetric} and transitive.
:::

::: {.proof proves="prop:slice-equivalence-predicate"}
The identity over $W$ gives reflexivity. Taking an inverse in the slice gives symmetry, and composition in the slice gives transitivity. These operations induce maps on propositional truncations by their universal property, because the @{term:def:codomain-of-a-map/targets} are propositions. They assert existence and do not remove or trivialize automorphism spaces. For example $E_*(C,C)=S_2$ for the discrete two-element category while $P_*(C,C)$ is true.
:::

Requiring $E_W(C,D)$ itself to be @{term:def:initial-terminal/contractible} expresses uniqueness with all coherences; it fails on $C=D$ whenever $C$ has nontrivial automorphisms over $W$.

## Objects over a fixed base {#sec-equality-universe}

A map to $W$ is retained structure. The allowed @{term:def:equivalence-of-objects/equivalences} and automorphisms must preserve it, including the specified homotopy to the [base]{.other-sense}. Forgetting $W$ can enlarge both the @{term:def:equivalence-of-objects} space and its automorphisms.

::: {.question #qst:canonical-equality-universe title="What determines the universe and the allowed identifications?"}
Which [base]{.other-sense} $W$ and functor $C\mapsto(p_C:C\to W)$ classify the retained structure of the intended mathematical objects? Is this assignment [canonical]{.other-sense}, and under which changes of presentation is it invariant? How are its @{term:def:equivalence-of-objects} predicate $P_W$ and full identification spaces $E_W$ related to the predicate sought in @qst:equality-construction?

Research question: [research#878](https://github.com/dzackgarza/research/issues/878).
:::

## Truncation to propositional equality {#sec-equality-reduction}

The functors $(-)^\simeq$, $\Pi_\infty$ and $\tau_{\le-1}$ perform different operations: retain only reversible cells, invert all cells, and retain only inhabitedness. A [comparison]{.other-sense} with judgmental equality is relative to a syntax, an interpretation and equality rules. In particular, two distinct singleton sets are isomorphic but are not equal as sets; an equivalence-invariant predicate on abstract objects cannot recover that presentation-sensitive equality.
