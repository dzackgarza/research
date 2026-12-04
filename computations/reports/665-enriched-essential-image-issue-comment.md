Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-intrinsic-enriched-essential-image`: the enriched forgetful map, its 2-fibres, and what is not yet known

Native run for `research-665-intrinsic-enriched-essential-image`. The intrinsic source and target
objects and the enriched forgetful map are now named, their 2-fibres at complex points are computed,
and the gap between that and the arbitrary-base essential image is stated precisely rather than
papered over. The larger all-isomorphisms target, the $T(Y)$ automorphism-class comparison, quotient
descent, the larger fppf comparison and the excluded walls are outside this unit.

**The objects and the map.** $F:\mathfrak R_2\to\mathcal K_2$ sends
$(q:X\to S,h_S,j,c)\mapsto(q:X\to S,h_S)$, using `def:resolved-coble-cover-tuple` for the source and
`def:coble-family-degree-two` for the target. Over $\mathbb C$ this is the functor of
`thm:direct-projective-essential-image`, whose item 1 already gives faithfulness and the
geometric-point essential image; what it does not give is the fibre structure.

**`prop:enriched-forgetful-two-fibres`.**

1. For $Y\in\mathcal K_2^{\mathrm{an}}(\operatorname{Spec}\mathbb C)$ with period in $O$, the 2-fibre
   $F^{-1}(Y)$ is the *connected* groupoid with object set $T(Y)$ and automorphism group
   $\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$; it is equivalent to the
   classifying groupoid of that group, the comparison
   $\operatorname{Aut}_{\mathfrak R_2}(b)\to\operatorname{Aut}_{\mathcal K_2}(Y)$ is injective with
   that image, and its index $\lvert T(Y)\rvert$ is the band.
2. The comparison on isomorphism sheaves at $Y$ is surjective — every automorphism of $Y$ lifts —
   **exactly** when $T(Y)$ is a single point, i.e. when
   $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$. When
   $\lvert T(Y)\rvert>1$ the index is a genuine defect of fullness, not an artefact.
3. The geometric-point statement does not give the family statement. An object of $\mathfrak R_2$
   over $Y$ is a *section over the base* of the stack of pairs $(j,c)$, whose fibre category at a
   geometric point is the nonempty connected groupoid of (1). Nonempty connected fibres do not force
   a section: `prop:coble-cover-root-gerbe` records in this volume a $\mu_2$-gerbe with nonempty
   geometric fibres that is not an equivalence. So the arbitrary-base essential image and the induced
   2-fibres there are the locus and the groupoids over which that stack has a section, and are **not**
   asserted here to be the period locus or the whole of $\mathcal K_2^{\mathrm{an}}$. In particular an
   isomorphism of underlying families on every geometric fibre does not give one of enriched families.

Scope sentences are updated: `prob:B21`, `rmk:direct-coverage-scope`, the report status row and
`open-questions.md` now credit the 2-fibre computation and keep the arbitrary-base descent and the
essential image as a substack open.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches; both touched pages render with `Output created` and no
Pandoc diagnostic; block structure balanced, no duplicate ids.
