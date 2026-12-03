Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Round six: the presented-locus arrow definition aligned with the computed arrow sheaf

Base `b695708bdfa6f87c0652a5dc4345a3d5781d3301`; new isolated worktree of the shared checkout; runs `814b13bf`, `0b477f2e`, `e6979147`, `a3e0e67e`, `a6584377` are completed and none was advanced. This round runs as `a2e89406` on the same objective and issue.

**The correction.** `lem:direct-presented-quotient(3)` no longer defines the presented-locus arrows as "isomorphisms of those covers over $Y\times S$", which literally commute with the projection and so force $g=\mathrm{id}$, leaving only $f'=t^2f$. The arrows are now defined as in item (2): $S$-morphisms of the covers that *cover* an automorphism $g\in G(S)$ of $(Y,\tau)_S$, preserving the identifications of the ambient total space of $L_S$ and commuting with the deck involutions. The item states explicitly that these are the arrows $\widetilde G(S)$ computed in (2) and that they are **not** the isomorphisms of the covers over $Y\times S$, which are the special case $g=\mathrm{id}$. The action-groupoid, stackification, $\mu_2$-gerbe and deck-rigidification statements then use that same definition.

Two further places were aligned. `rmk:direct-coverage-scope`'s bullet now says that the arrow sheaf computed over an arbitrary base in item (2) consists of the arrows covering $g\in G(S)$, not fixed-base isomorphisms. `writing/open-questions.md` now says "covering-$g$ arrow sheaf". No other site described the arrows as fixed-base isomorphisms.

**Unchanged.** No claim is reintroduced for the larger fppf problem: item (3) still states that it is not asserted that every double cover of $Y\times S$ with a $\tau$-lift is presented, and the comparison, its fppf-local transitions and cocycles and the effective descent of cover, deck data and covering line remain the open obligation recorded in the remark.

Everything the review accepts is preserved: the section-ring reconstruction of $c$, $\sigma^\sharp$ with its composition law and the transport/stabiliser/index formula, the covering-$g$ arrow-sheaf computation, the full $(g,t)$-exclusion example, marked injectivity, generic inertia, the 45-class scope, the deck-only $\mathcal C_2$ clause, the geometric-point essential image and its $\mathcal C_2$ consequence, the classical counterexample, the denominator and nesting, the Klein-four inclusion, the corrected kernels, the split arrow equation and the intrinsic $A\cdot v=0$ obstruction.

## Checks

`docs_check --source`: the same 45 pre-existing findings as at the base, none on a touched page. One-page render through the isolated `docs-lint` path (`DOCS_LINT=1`, `--output-dir .tmp/lint6`): `Output created`, no Pandoc error. No whole-suite gate, no long computation.

## Still open in research#665

1. Arbitrary-base enriched essential images and induced 2-fibres, with descent of $j$ and $c$ and the essential image as a substack of $\mathcal K_2^{\mathrm{an}}$.
2. Full source and target automorphism groups, their map and automorphism sheaves, and whether $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$, equivalently whether $T(Y)$ is a singleton.
3. The universal direct family with its relative divisors.
4. The larger fppf comparison with all double covers of $Y\times S$ admitting a $\tau$-lift: local transitions, cocycles, effective descent.
5. The actual excluded-wall replacement construction, with involution, replacement polarization, branch and contraction data, essential image and fibres.

The historical complete-centralizer and full-period formulations remain refuted; those refutations do not discharge these obligations. Independent acceptance is a fresh review; nothing here certifies it and the issue is not closed.
