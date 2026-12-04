Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-local-objects-and-induced-2fibres`: the fibre where sections exist, and the input missing on the presented locus

Native run `930f75b0`. New `prop:enriched-two-fibres-over-a-base`, on the moduli-functors page.

**The fibre where a section exists.** For $\xi\in\mathfrak R_2(B)$ with underlying object
$Y\in\mathcal K_2(B)$, the automorphism sheaf
$\underline{\mathrm{Aut}}(\xi)$ has geometric fibre
$\operatorname{im}(\operatorname{Aut}(\xi_b)\to\operatorname{Aut}(Y_b))$ at $b$, of index
$\lvert T(Y_b)\rvert$ in $\operatorname{Aut}(Y_b)$; the comparison to
$\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ is injective with those fibres. For two sections,
$\underline{\mathrm{Isom}}(\xi,\xi')$ is empty or a torsor under $\underline{\mathrm{Aut}}(\xi)$, and
the sections are isomorphic over $B$ exactly when it has a section over $B$. So the 2-fibre on such a
base is described by its objects together with those torsors — and it is *not* the groupoid computed
at a geometric point: the fibre order is $\lvert\operatorname{Aut}(Y_b)\rvert/\lvert T(Y_b)\rvert$ and
nothing here makes it, or the sheaf, locally constant.

**The input missing on the presented locus.** Let $X\to B$ be the resolved presented family with its
involutions, contraction and class $h$, and $q:X\to S$ the Coble quotient. Then a class $h_S$ with
$q^*h_S=h$ satisfying the degree-two conditions of `def:coble-family-degree-two` makes
$(S\to B,q,\iota,h_S)$ an object of $\mathcal K_2(B)$ **and** makes $(Y,j,c)$ an object of
$\mathfrak R_2$ over it, items 1–4 of `def:resolved-coble-cover-tuple` being items 3 and 4 of
`thm:presented-universal-family`; conversely any object of $\mathfrak R_2$ over such a $Y$ carries
such a class, and $Y$'s own membership in $\mathcal K_2(B)$ is through it. So on the presented locus
the supply of local objects of `prop:enriched-essential-image-sections` and the availability of the
target object both amount to one thing: **the descent of $h$ from $X$ to the Coble quotient $S$** —
item 4 of `thm:presented-universal-family`, stated there as not proved, and a statement about the
relative Picard sheaf of $S$, not about the period.

**Not claimed.** No gerbe-hood, no cohomological triviality or vanishing, no atlas, no quotient or
wall result, and no reduction of the essential image to the period locus or any finer substack. Item
(3) names the missing input and does not supply it; (1)–(2) compute the fibre only where a section is
given. The analytic-to-algebraic marked-locus transfer is not used anywhere.

`prob:B21`, `rmk:direct-coverage-scope`, the report status row and `open-questions.md` point at the
new proposition.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic.
