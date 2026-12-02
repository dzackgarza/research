# Equality

## What equality should encode {#sec-equality-encodes}

Three distinct notions must be specified before comparing them: judgmental equality in a formal language, an identity type in a chosen universe, and equivalence in a semantic category. A proposed predicate of canonical identification must say which of these it intends to recover and which extra structure is retained. The double-quotient proposal below does not yet supply such a predicate: its claimed reflexivity does not follow from the existence of an identity point.

## The identification space {#sec-identification-space}

Fix a model with local hom-objects and the reversible-cell core of @def:core. Write
$$
\mathcal E(C,D)\subset[C,D]
$$
for the full higher subcategory on equivalence functors, and write
$$
E(C,D)=\mathcal E(C,D)^\simeq
$$
for its core. The first retains noninvertible higher transformations; the second is a space. These are not interchangeable in homotopy quotients. The space $E(C,C)$ is the automorphism space under composition. An action of the whole higher category $\mathcal E(C,C)$ would require a separately specified higher categorical quotient.

::: {.proposition #prop:identification-aut-invariance title="Full automorphism invariance cannot select special equivalences"}
Suppose $\operatorname{Way}(C,D)$ is a replete subspace of $E(C,D)$, meaning a union of connected components, or equivalently a $(-1)$-truncated inclusion of spaces, and is invariant under all automorphisms of the endpoints. If it contains an equivalence, then it is all of $E(C,D)$.
:::

::: {.proof}
Choose $e\in\operatorname{Way}(C,D)$ and an inverse. For any $f\in E(C,D)$, the composite $f e^{-1}$ is an automorphism of $D$ and $(f e^{-1})e\simeq f$. Invariance and repleteness therefore put $f$ in $\operatorname{Way}(C,D)$. Thus the subspace is full on every component and equals $E(C,D)$.
:::

Consequently a nonempty selection of special identifications cannot simultaneously be invariant under **all** endpoint automorphisms and distinguish some equivalences from others. If identifications must preserve maps to a base $W$, the relevant automorphism spaces are those **over $W$**.

## The equality predicate {#sec-equality-predicate}

For an actual space of chosen identifications with specified endpoint actions, the well-defined double homotopy quotient is
$$
Q(C,D)=
\operatorname{Way}(C,D)\mathbin{/\mkern-6mu/}
\bigl(\operatorname{Aut}(D)\times\operatorname{Aut}(C)\bigr),
\qquad
(b,a)\cdot f=bfa^{-1}.
$$
The order and variance of the actions are part of the data.

A proposed further construction would require **specified, equivariant** endpoint maps descending to
$$
(\bar s,\bar t):Q(C,D)\longrightarrow Q(C,C)\times Q(D,D)
$$
and specified base points before the homotopy fibre
$$
Q^0(C,D)=*\times_{Q(C,C)\times Q(D,D)}Q(C,D)
$$
can be formed. Composition by itself does not define those maps from a single $C\to D$ equivalence; inverse data, their action on morphisms, and coherent descent have to be supplied. Even after supplying them, a point of $Q^0(C,C)$ does not prove that this space is contractible.

::: {.proposition #prop:equality-double-quotient-inertia title="The double quotient retains an automorphism stabilizer"}
For a nontrivial discrete group $G$, acting on itself by $(b,a)\cdot f=bfa^{-1}$, the quotient $G\mathbin{/\mkern-6mu/}(G\times G)$ is equivalent to $BG$, not to a point.
:::

::: {.proof}
The action is transitive. The stabilizer of $1$ consists exactly of $(a,a)$ with $a\in G$. The full subgroupoid on $1$ is therefore the one-object groupoid with automorphism group $G$, and its inclusion into the action groupoid is fully faithful and essentially surjective. Its nerve is $BG$, with fundamental group $G$, so it is not contractible.

This occurs already for a discrete two-element category $C$, whose equivalence functors form $G=S_2$. Thus reflexivity cannot be proved merely by finding the identity orbit. In the natural choice in which both endpoint maps identify this $BG$ with itself, the remaining homotopy fibre is the fibre of the diagonal $BG\to BG\times BG$, namely $\Omega BG\simeq G$, also noncontractible. This last calculation is a counterexample to that specific repaired choice of endpoint maps, not a claim that all possible extra structures have been classified.
:::

::: {.question #conj:equality-construction title="Can the intended canonical-identification predicate be constructed?"}
Specify the formal notion of equality to be recovered, the actual identification space, endpoint automorphism groups, quotient model and coherent endpoint maps. Prove reflexivity, symmetry and transitivity, and prove the proposed comparison with that fixed equality notion. The old assertion
$\bigl(Q^0(C,D)\simeq *\bigr)\simeq\operatorname{Eq}(C,D)$
was not a well-formed established construction: the endpoint maps were unspecified and the purported reflexivity proof was false. The target must address @prop:identification-aut-invariance and @prop:equality-double-quotient-inertia, rather than rename equivalence or mere existence of an identification.
:

Research question: [research#878](https://github.com/dzackgarza/research/issues/878).
:::
## Presentation by the walking equivalence {#sec-walking-equivalence}

In an established $(\infty,1)$ model the space of equivalence functors can be presented by equivalence data and then forgetting their inverse and coherences; the space of such coherent inverse data is contractible for an equivalence (@sec-inverse-data). This is a statement about the **core** and fully coherent data. It does not identify the higher category retaining arbitrary noninvertible transformations with that space. An unbounded higher version must use the model and comparison sought in @qst:unbounded-higher-family-classifier.

## Properties of the construction {#sec-equality-properties}

There is a precise comparison predicate after a base is fixed. In a specified $(\infty,1)$ category, for objects $p_C:C\to W$ and $p_D:D\to W$ of its slice, let
$$
E_W(C,D)=\operatorname{Equiv}_{/W}(p_C,p_D),
\qquad
P_W(C,D)=\tau_{\le -1}E_W(C,D).
$$
This defines **existence of an equivalence over $W$**, not judgmental equality and not the stronger canonical-identification goal.

::: {.proposition #prop:slice-equivalence-predicate title="The fixed-base existence predicate is an equivalence relation"}
The proposition $P_W$ is reflexive, symmetric and transitive.
:::

::: {.proof}
The identity over $W$ gives reflexivity. Taking an inverse in the slice gives symmetry, and composition in the slice gives transitivity. These operations induce maps on propositional truncations by their universal property, because the targets are propositions. They assert existence and do not remove or trivialize automorphism spaces. For example $E_*(C,C)=S_2$ for the discrete two-element category while $P_*(C,C)$ is true.
:::

Requiring $E_W(C,D)$ itself to be contractible expresses uniqueness with all coherences; it fails on $C=D$ whenever $C$ has nontrivial automorphisms over $W$. This is why the existence predicate and unique-identification condition cannot be interchanged.

## Over an equality-bearing universe {#sec-equality-universe}

A map to $W$ is retained structure. The allowed equivalences and automorphisms must preserve it, including the specified homotopy to the base. Forgetting $W$ can enlarge both the equivalence space and its automorphisms.

::: {.question #qst:canonical-equality-universe title="What determines the universe and the allowed identifications?"}
For the intended mathematical objects, specify the data represented by $W$ and the functor assigning $p_C:C\to W$. Is this assignment canonical in a stated sense, and under which changes of presentation is it invariant? Compare its equivalence predicate $P_W$, its full identification spaces $E_W$, and the stronger target @conj:equality-construction. A choice of $W$ is additional structure until its existence and characterization are proved.
:

Research question: [research#878](https://github.com/dzackgarza/research/issues/878).
:::
## Truncation to propositional equality {#sec-equality-reduction}

The functors $(-)^\simeq$, $\Pi_\infty$ and $\tau_{\le-1}$ perform different operations: retain only reversible cells, invert all cells, and retain only inhabitedness. None of these definitions supplies a theorem that a semantic identification is judgmental equality in an external formal language. Such a theorem needs a specified syntax, interpretation and equality rules. In particular, two distinct singleton sets are isomorphic but are not equal as sets; an equivalence-invariant predicate on abstract objects cannot recover that presentation-sensitive equality. The original canonical-equality objective remains @conj:equality-construction with these distinctions fixed.
