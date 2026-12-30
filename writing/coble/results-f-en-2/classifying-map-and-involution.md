# The classifying map and the Enriques involution

## Global extension of the Enriques involution

::: {.proposition #prop:enriques-involution-extends title="The retained involution and the induced coarse classifying morphism"}
Let $B$ be the reduced closure of the Enriques @{term:def:codomain-of-a-map/image} in the coarse K3 stable-pair compactification. The normalized stack $\mathfrak E$ of [prop:existence-uniqueness-universal-family](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#prop:existence-uniqueness-universal-family) has coarse space $B^\nu$ and carries the @{term:def:ksba-compactification/stable} K3 family with its two commuting labelled @{term:def:endomorphism-monoid/involutions}. The Enriques action is global on this stack by [thm:global-extension-enriques-involution](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#thm:global-extension-enriques-involution). Its quotient gives the specified Enriques @{term:def:ksba-compactification/stable} models on the divisor-model charts in [@AEGS25, Prop. 4.8 and Cor. 4.9]. The question of relative [comparison]{.other-sense} with the @{term:def:ksba-compactification/stable} Enriques stack, including the canonical-power conditions, is posed in [qst:enriques-nl-classifying-descent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent).

The coarse classifying @{term:def:cells/morphism}
$$\phi:B^\nu\longrightarrow\ksbacpt{\fentwo}$$
is the @{term:def:cells/morphism} constructed in [@AEGS25, proof of Thm. 5.9]. It agrees with the polarized Enriques identification on the interior. The tautological family on $\mathfrak E$ does not descend to $B^\nu$ by [prop:enriques-tautological-coarse-nondescent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#prop:enriques-tautological-coarse-nondescent).
:::

::: {.proof proves="prop:enriques-involution-extends"}
The automorphism space over a separated Deligne--Mumford stable-pair stack has finite @{term:def:base-scheme/fibres} and proper diagonal data, so its inertia is finite.
The commuting pair is retained in the product of two inertia stacks.
Consequently normalization of the indicated component carries both automorphisms on the pulled-back family, and their identities persist by separatedness.
Its coarse map to $B$ is finite and generically one-to-one by [@AEGS25, Lemma 2.8] and the stack construction cited in the statement.
The coarse space is normal since locally its rings are finite-group invariants of normal rings.
This identifies it with $B^\nu$.

The quotient and contraction on the divisor-model charts are [@AEGS25, Proposition 4.8 and Corollary 4.9].
The coarse @{term:def:cells/morphism} obtained in [@AEGS25, proof of Theorem 5.9] agrees with the Enriques identification on the dense interior, hence is determined there by separatedness.
Inertia acts trivially on a @{term:def:pullback-square} from a coarse space, whereas the retained @{term:def:endomorphism-monoid/involution} acts nontrivially on the K3 @{term:def:base-scheme/fibre}.
This proves the asserted failure of tautological descent.
:::

## Finiteness of the classifying map

::: {.theorem #thm:classifying-map-finite title="Finiteness of the classifying map"}

The classifying @{term:def:cells/morphism}
$$
\phi\colon \normalize{B} \to \ksbacpt{\fentwo}
$$
of @prop:enriques-involution-extends, from the normalization $\normalize{B}$ of the @{term:def:nl-locus-enriques/noether-lefschetz-closure}, is finite [@AEGS25, proof of Thm. 5.9].
:::

::: {.proof proves="thm:classifying-map-finite"}

The normalization of the @{term:def:ksba-compactification/ksba-compactification} dominates its Baily–Borel compactification: at a Type II boundary point, the [elliptic]{.other-sense} modulus can be recovered from the slc Enriques pair. Either its double curve is [elliptic]{.other-sense}, or it is a rational curve with four distinguished $A_1$ points. In the latter case, the double cover of $\PP^1$ branched at those points has the required $j$-invariant [@AEGS25, proof of Thm. 5.9; @AET23, Thm. 3.17].

The normalized KSBA space therefore lies between the @{term:def:semitoroidal-compactification} determined by the folded @{term:def:semitoroidal-compactification/semifans} $\semifan{F}_k$ and Baily–Borel. The semitoroidal [comparison]{.other-sense} theorem makes its @{term:def:semitoroidal-compactification/semifans} @{term:def:refinement-coarsening-of-fan/coarsenings} $\semifan{G}_k$ of the $\semifan{F}_k$ [@AE23, Thm. 7.18]. If a @{term:def:maximal-cone-of-fan/maximal-cone} were lost in a @{term:def:refinement-coarsening-of-fan/strict-coarsening}, a codimension-one @{term:def:closed-cone/cone} of some $\semifan{F}_k$ would parametrize a one-dimensional family of K3 pairs with fewer than the [maximal]{.other-sense} number of double curves while their Enriques quotients had the [maximal]{.other-sense} number. The explicit quotient models have the [maximal]{.other-sense} number of double curves exactly when their K3 covers do [@AEGS25, Prop. 4.8, Cor. 4.9]. Thus the @{term:def:maximal-cone-of-fan/maximal-cones} remain distinct, and the classifying @{term:def:cells/morphism} is finite by the semitoroidal @{term:def:closed-cone/cone} [comparison]{.other-sense} [@AEGS25, proof of Thm. 5.9].
:::

::: {.proposition #prop:enriques-semifan-coarsening title="The semifans of the normalized KSBA compactification"}

Let $\semitorfan = \theset{\semifan{F}_k}_{k=1}^5$ be the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} of the folded @{term:def:coxeter-vinberg-diagram/coxeter--vinberg-diagrams} of the five $0$-cusps of $\fentwo$ [@AEGS25, Def. 5.3, Lem. 5.5].

1. The normalization $\normksbacpt{\fentwo}$ dominates the Baily--Borel compactification $\bbcpt{\fentwo}$, and it is the @{term:def:semitoroidal-compactification} for a collection of @{term:def:semitoroidal-compactification/semifans} $\semifan{G}_k$ that coarsen the $\semifan{F}_k$.

2. If the @{term:def:maximal-cone-of-fan/maximal-cones} of the $\semifan{G}_k$ are the @{term:def:maximal-cone-of-fan/maximal-cones} of the $\semifan{F}_k$, then $\phi$ is finite.

3. A degeneration of $(\mcz, \eps\mcr_\mcz)$ has the [maximal]{.other-sense} number of double curves if and only if the corresponding degeneration of $(\mcx, \eps\mcr)$ does.

[@AEGS25, proof of Thm. 5.9].
:::

::: {.proof proves="prop:enriques-semifan-coarsening"}
For a Type II limit one recovers the [elliptic]{.other-sense} modulus from the double curve, either directly or from the double cover of the rational double curve branched at its four distinguished points.
This gives the map to Baily--Borel by the criterion used in [@AEGS25, proof of Theorem 5.9].
The intermediate compactification theorem [@AE23, Theorem 7.18] then gives @{term:def:semitoroidal-compactification/semifans} @{term:def:refinement-coarsening-of-fan/coarsening} the original ones.
If the @{term:def:maximal-cone-of-fan/maximal-cones} coincide, all their faces coincide and there is no contraction between the two normalized spaces.
The remaining map to the stable-pair closure is the finite normalization map.
Finally the quotient and contraction in [@AEGS25, Proposition 4.8 and Corollary 4.9] preserve the condition of having the [maximal]{.other-sense} number of double curves, as verified in the proof of [@AEGS25, Theorem 5.9].
:::

## Zariski's Main Theorem and the classifying isomorphism

::: {.theorem #thm:zariski_main_theorem title="Finite birational maps onto a normal variety"}

Let $f\colon X \to Y$ be a finite birational @{term:def:cells/morphism} of varieties, with $Y$ normal.
Then $f$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="thm:zariski_main_theorem"}

A finite @{term:def:cells/morphism} is affine, so locally $Y = \Spec A$ and $X = \Spec B$ with $B$ a finite $A$-module containing $A$; birationality identifies $\Frac B$ with $\Frac A = K$, giving $A\iscontainedin B\iscontainedin K$.
Since $Y$ is normal, $A$ is @{term:def:integrally-closed-ring/integrally-closed} in $K$, and $B$ is integral over $A$, so $B = A$.

:::

::: {.theorem #thm:classifying-map-isomorphism title="The classifying map is an isomorphism onto the normalization"}

Let $\nu\colon\normksbacpt{\fentwo}\to\ksbacpt{\fentwo}$ be the normalization @{term:def:cells/morphism}, and let $\phi\colon\normalize{B}\to\ksbacpt{\fentwo}$ be the classifying @{term:def:cells/morphism} of @thm:classifying-map-finite.
Then there is a unique @{term:def:cells/morphism}
$$
\psi\colon\normalize{B}\too\normksbacpt{\fentwo}
$$
with $\nu\circ\psi=\phi$, and $\psi$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="thm:classifying-map-isomorphism"}

The relevant connected @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient is @{term:def:irreducible-closed-subset/irreducible} and normal. Its reduced closure and the reduced closure $B$ of its @{term:def:codomain-of-a-map/image} are @{term:def:irreducible-closed-subset/irreducible}. The @{term:def:cells/morphism} $\phi$ is finite by @thm:classifying-map-finite and agrees on the dense interior with the original degree-two moduli identification [@AEGS25, Lem. 2.8 and proof of Thm. 5.9]; hence it is birational. Since $B^\nu$ is normal, finite birationality identifies it with the normalization of its @{term:def:codomain-of-a-map/target}. Explicitly, on affine charts $A\subset D\subset\Frac A$, the algebra $D$ is finite over $A$ and @{term:def:integrally-closed-ring/integrally-closed}, so it equals the integral closure of $A$. This gives the unique @{term:def:isomorphism-of-objects/isomorphism} $\psi$ and its compatibility with $\phi$.
:::
