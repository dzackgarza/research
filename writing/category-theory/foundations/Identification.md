# Equivalences and witnesses {#sec-identification}

## Spaces of equivalences {#sec-equivalence-spaces}

For objects $X,Y$ of a @{term:def:higher-category} $C$, $\operatorname{Equiv}_C(X,Y)\subseteq\operatorname{Map}_C(X,Y)$ is the space of @{term:def:equivalence-of-objects/equivalences} of @def:equivalence-of-objects.
The automorphism space is $\Aut_C(X)=\operatorname{Equiv}_C(X,X)$.
The spaces $\operatorname{Equiv}_{C,n}(X,Y)$ of $n$-equivalences and $\operatorname{Isom}_C(X,Y)$ of @{term:def:isomorphism-of-objects/isomorphisms} are those of @def:isomorphism-of-objects.

For a $1$-category, $\operatorname{Isom}_C(X,Y)$ is a set.
Its nonemptiness asserts $X\cong Y$; a chosen element $f\in\operatorname{Isom}_C(X,Y)$ is additional data.

## Isomorphisms as data {#sec-witnesses}

If $\operatorname{Isom}_C(X,Y)$ is nonempty, postcomposition gives a @{term:def:free-group-action/free} and transitive left action of $\Aut_C(Y)$ and precomposition gives a @{term:def:free-group-action/free} and transitive right action of $\Aut_C(X)$.
These actions commute, so $\operatorname{Isom}_C(X,Y)$ is an $(\Aut_C(Y),\Aut_C(X))$-bitorsor [@nlab:torsor].

## Inverse data and coherence {#sec-inverse-data}

Let $F\colon C\to D$ be an @{term:def:equivalence-of-objects} with a chosen inverse $G$ and chosen @{term:def:isomorphism-of-objects/isomorphisms} $\eta\colon 1_C\cong GF$ and $\epsilon\colon FG\cong 1_D$.
Such a triple $(G,\eta,\epsilon)$ need not satisfy the triangle identities, and any one that does not may be replaced by one that does: redefining either $\eta$ or $\epsilon$ promotes the triple to an @{term:def:adjunction/adjoint} @{term:def:equivalence-of-objects}, in which $\eta$ and $\epsilon$ are the unit and counit of $F\dashv G$ [@Rie16, Proposition 4.4.5].

For a map $f\colon A\to B$ of types with an inverse, the type of triples $(g,\eta,\epsilon)$ is equivalent to $\prod_{x:A}(x=x)$ [@Uni13, Lemma 4.1.1], which is not in general @{term:def:initial-terminal/contractible}, so such a triple is a choice.
Adding the coherence datum relating $\eta$ and $\epsilon$ gives the type of half-adjoint @{term:def:equivalence-of-objects} data, which is inhabited whenever an inverse exists [@Uni13, Theorem 4.2.3] and is a mere proposition [@Uni13, Theorem 4.2.13].
Being an @{term:def:equivalence-of-objects} is therefore a property of $f$, while a chosen inverse together with uncohered @{term:def:isomorphism-of-objects/isomorphisms} is data of the kind named in @sec-witnesses.

## Canonical comparisons {#sec-canonical-identification}

A [comparison]{.other-sense} is available without a new choice in either of the following situations:

1. a universal property supplies a unique [comparison]{.other-sense} compatible with the specified structure;

2. the construction includes a distinguished @{term:def:isomorphism-of-objects/isomorphism} or natural @{term:def:isomorphism-of-objects/isomorphism}.

Associators, unitors, and [comparison]{.other-sense} maps between two limits of the same diagram are examples.
Their naturality and coherence are part of the [comparison]{.other-sense}.

## Images under functors {#sec-coarse-identification}

For a functor $F\colon C\to D$, an @{term:def:isomorphism-of-objects/isomorphism} or @{term:def:equivalence-of-objects} $X\to Y$ induces one $F(X)\to F(Y)$.
An @{term:def:equivalence-of-objects} between $F(X)$ and $F(Y)$ is a [comparison]{.other-sense} in $D$.
Genus, [stable]{.other-sense} [equivalence]{.other-sense}, and isospectrality use different functors and therefore define different relations.
