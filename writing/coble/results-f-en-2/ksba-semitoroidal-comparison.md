# KSBA and semitoroidal compactifications of $\fentwo$

## Descent of semitoroidal data

::: {.proposition #prop:normalized-nl-closure-semitoroidal title="Descent of semifans to $\normalize{B}$"}

Let $B$ be the closure of the @{term:def:codomain-of-a-map/image} of $\fentwo$ in $\ksbacpt{\fttz}$ (@prop:enriques-involution-extends).

1. The normalization $\normalize{B}$ is the @{term:def:semitoroidal-compactification} of the @{term:def:nl-locus-enriques} $B$ induced by the ramification @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_{\ram}$, which gives the normalization $\normksbacpt{\fttz}$ [@AEGS25, proof of Thm. 5.9].

2. For each $0$-cusp of $\fentwo$, the @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_k$ is the intersection of the @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_{\ram}(\overline{T}_{\mathrm{dP}})$, for $\overline{T}_{\mathrm{dP}} = (18,0,0)_1$ or $(18,2,0)_1$, with the subspace $\overline{T}_{\mathrm{En}} = (10,10,0)_1$ or $(10,8,0)_1$ [@AEGS25, Def. 5.3].
   The subspace $\overline{T}_{\mathrm{En}}$ is the $(+1)$-eigenspace of the @{term:def:endomorphism-monoid/involution} $J$ of $\overline{T}_{\mathrm{dP}}$ in @cons:fen2-cusp-involutions [@AEGS25, Def. 3.5].

3. The @{term:def:semitoroidal-compactification/semifans} $\semifan{F}_k$ are the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} of the folded @{term:def:coxeter-vinberg-diagram/coxeter--vinberg-diagrams} of @prop:fen2-folded-coxeter, in which the @{term:def:generalized-coxeter-semifan/irrelevant-roots} are the @{term:def:folding-bc/foldings} of the @{term:def:generalized-coxeter-semifan/irrelevant-roots} of $\semifan{F}_{\ram}$ [@AEGS25, Sec. 5.2, Def. 5.4, Lem. 5.5].

4. The published coarse classifying @{term:def:cells/morphism} from $\normalize{B}$ identifies it with the normalization of the Enriques KSBA closure, namely $\semifancpt{\fentwo}{\semitorfan}$ for $\semitorfan=\{\semifan{F}_k\}_{k=1}^5$ [@AEGS25, proof of Thm. 5.9]. The actual tautological families are on the corresponding stacks; the [comparison]{.other-sense} question and inertia are discussed in [qst:enriques-nl-classifying-descent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent).
:::

::: {.proof proves="prop:normalized-nl-closure-semitoroidal"}
Use the finite generically @{term:def:injective-map} of [@AEGS25, Lemma 2.8].
After normalization its interior is the Enriques modular variety.
Restriction of the K3 compactification to this @{term:def:period-map/period} subdomain gives the @{term:def:closed-cone/cones} cut out on the invariant subspaces [@AEGS25, proof of Theorem 5.9].
At a cusp, [@AEGS25, Definition 3.5] identifies the subspace as the $+1$ eigenspace of $J$.
Intersecting the ramification @{term:def:closed-cone/cones} with it gives exactly the construction of [@AEGS25, Definition 5.3].
The @{term:not:coxeter-polytope-faces/walls} that disappear are the folded irrelevant @{term:not:coxeter-polytope-faces/walls} by [@AEGS25, Definition 5.4 and Lemma 5.5].
The resulting normal space maps finitely and birationally to the Enriques closure by [@AEGS25, Theorem 5.9 and its proof].
Thus it is that closure's normalization.
This identifies the coarse spaces independently of the separate [comparison]{.other-sense} of families.
:::

::: {.corollary #cor:descent_semitoroidal_data_En2 title="Projectivity of the normalized Noether--Lefschetz closure"}
The normalization $B^\nu$ of the reduced @{term:def:nl-locus-enriques/noether-lefschetz-closure} $B$ is @{term:def:projective-variety/projective}.
:::

::: {.proof proves="cor:descent_semitoroidal_data_En2"}
The coarse KSBA space is @{term:def:projective-variety/projective} (see [@AEGS25, §2.4]), and $B$ is @{term:def:closed-subset/closed} in it, hence @{term:def:projective-variety/projective}. Normalization of a variety over $\CC$ is finite, and the normalization of a @{term:def:projective-variety} is @{term:def:projective-variety/projective} (Stacks Project, Lemma 33.27.2, Tag 0GK4 [@stacks-0GK4]). This is the first assertion of [prop:normalization-pullback-family](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#prop:normalization-pullback-family).
:::

## The isomorphism theorem

::: {.theorem #thm:ksba_semitoroidal_En2 title="Isomorphism between KSBA and semitoroidal compactifications of $\fentwo$"}

Let $\fentwo$ be the moduli space of degree-$2$ numerically polarized @{term:def:enriques-surface/enriques-surfaces}, and let $\ksbacpt{\fentwo}$ be its @{term:def:ksba-compactification/ksba-compactification}.
There is an @{term:def:isomorphism-of-objects/isomorphism}
$$
\normalize{\semifancpt{\fentwo}{\semitorfan}}
\xrightarrow{\ \sim\ }
\normksbacpt{\fentwo}
$$
where $(-)^\nu$ denotes normalization.
The left-hand side is the @{term:def:semitoroidal-compactification} corresponding to an explicit collection
$$
\semitorfan = \{\, \semifan{F}_1,\ \torfan_2,\ \semifan{F}_3,\ \torfan_4,\ \semifan{F}_5 \,\}
$$
of @{term:def:semitoroidal-compactification/semifans}, one for each $0$-cusp of the Baily--Borel compactification $\bbcpt{\fentwo}$, and the right-hand side is the @{term:def:ksba-compactification/ksba-compactification} (see [@AEGS25, Thm. 1.1]).
:::

::: {.proof proves="thm:ksba_semitoroidal_En2"}

The proof is [@AEGS25, proof of Thm. 5.9].
For a @{term:def:recognizable-divisor} $R$, the normalization of the @{term:def:ksba-compactification/ksba-compactification} of K3 pairs $(X, \eps R)$ is semitoroidal (@thm:recognizable-semitoroidal).
The ramification divisor of a nonsymplectic @{term:def:endomorphism-monoid/involution} is @{term:def:recognizable-divisor/recognizable} (@ex:recognizable-divisors; [@AEH24, Thm. 3.24]).
For $\fttz$ the @{term:def:semitoroidal-compactification/semifan} of this compactification is the ramification @{term:def:semitoroidal-compactification/semifan} $\semifan{F}_{\ram}$ [@AE22, Thm. 9.10].

Let $B$ be the closure of the @{term:def:codomain-of-a-map/image} of $\fentwo$ in $\ksbacpt{\fttz}$.
The @{term:def:ksba-compactification/stable} K3 family and its @{term:def:enriques-surface/enriques-involution} are defined over the normalized stack $\mathfrak E$ with coarse space $B^\nu$ in @prop:enriques-involution-extends. The same proposition gives the coarse classifying @{term:def:cells/morphism} $\normalize{B}\to\ksbacpt{\fentwo}$.
The normalization $\normalize{B}$ is the @{term:def:semitoroidal-compactification} induced by $\semifan{F}_{\ram}$ (@prop:normalized-nl-closure-semitoroidal), with the collection $\semitorfan$ of @prop:enriques-semifan-coarsening [@AEGS25, Def. 5.3, Lem. 5.5].

By @prop:enriques-semifan-coarsening(1,2), finiteness of the classifying @{term:def:cells/morphism} follows once the @{term:def:maximal-cone-of-fan/maximal-cones} of the @{term:def:refinement-coarsening-of-fan/coarsening} $\semifan{G}_k$ are the @{term:def:maximal-cone-of-fan/maximal-cones} of $\semifan{F}_k$.
If the @{term:def:refinement-coarsening-of-fan/coarsening} were @{term:def:refinement-coarsening-of-fan/strict}, a codimension-one @{term:def:closed-cone/cone} of some $\semifan{F}_k$ would parametrize a $1$-dimensional family of pairs $(X, \eps R)$ that are not @{term:def:maximally-degenerate-family/maximally-degenerate}, whose Enriques quotients $(Z, \eps R_Z)$ have the [maximal]{.other-sense} number of double curves.
This contradicts @prop:enriques-semifan-coarsening(3).
The toroidal and strictly semitoroidal cusps are given by [@AEGS25, Lem. 5.7].
:::
