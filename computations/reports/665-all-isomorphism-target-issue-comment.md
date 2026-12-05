Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-all-isomorphism-target`: what the larger target is, and what it still lacks

Native run `d2111ac4`. New `thm:all-isomorphism-target` on the direct-geometry page, plus the
matching corrections to `thm:presented-tuple-automorphism-sheaf(4)`,
`thm:presented-family-representability(8)`, the automorphism bullet of `rmk:direct-coverage-scope`,
and the coverage rows in `open-questions.md` and the research report.

**Setting.** $\mathfrak F_{\mathrm{all}}$ is the groupoid whose objects are the tuples of
`def:resolved-coble-cover-tuple` over an arbitrary locally Noetherian complex base and whose arrows
are **all** isomorphisms of those tuples. `thm:presented-tuple-automorphism-sheaf` is used only on
its presented scope.

1. **The contraction is not extra data.** $c$ and $A=\mathcal O_{X^\sharp}(1)$ are the relative
   section-ring construction of $h$ with the canonical representative of
   `thm:coble-branch-normalized-picard`; objects are determined by $(X\to S,\iota,j,h_S)$, morphisms
   of the smaller data extend uniquely, and the arrows stay all tuple isomorphisms.
2. **Covering arrows, at the two scopes.** On presented objects the comparison is proved only as an
   **inclusion** $\underline{\mathrm{Aut}}_{\mathfrak F_{\mathrm{all}}}(\xi)\hookrightarrow
   \operatorname{Stab}_{\widetilde G}(f)$: the presented tuple of
   `thm:presented-tuple-automorphism-sheaf` carries no $h_S$, and equality would require every
   covering arrow to preserve $h_S$, which that theorem's item 3 reserves and which is not
   established here. Beyond the presented objects **no covering-arrow sheaf is defined** — a
   covering arrow is an arrow of $\mathcal P=[V^\circ/\widetilde G]$ attached to a supplied
   presentation — so no subsheaf or equality statement is made there, and $\mathfrak F_{\mathrm{all}}$
   is not a quotient of covering arrows by relabelling.
3. **fppf descent of the complete objects and their morphisms**, with every $\mathcal K_2$ clause:
   families by `[@stacks-0D1G]`; $q$ finite locally free of degree two, fppf-local in source and
   target; the geometric K3/Coble fibre conditions, checked on geometric fibres; $h_S$ as a section
   of the fppf sheaf $\mathrm{Pic}_{S/B}$ `[@stacks-0D24]` with its canonical representative
   descending by the base-change clause of `thm:coble-branch-normalized-picard`; and the relative
   condition on $A_f=f_*\omega^{-2}$ — invertibility, arbitrary base change, smooth geometrically
   connected evaluation divisor — decided by `thm:coble-relative-branch-fitting-locus` with its
   hypotheses checked (the Fitting ideal of the coherent $R^1f_*\omega^{-2}$ is fppf-local, and
   membership in $\mathcal C$ is equivalent to its vanishing, hence checked on the cover).
4. **Isom sheaves and the diagonal are representable**, cut out by exactly the compatibility
   equations $q_2\sigma_X=\sigma_Sq_1$, $\sigma_X\iota_1=\iota_2\sigma_X$, $\sigma_Xj_1=j_2\sigma_X$,
   the two-form signs and $\sigma_S^*h_{S,2}=h_{S,1}$. **No equation $\sigma_X^2=\mathrm{id}$ is
   imposed**: it is undefined between distinct families, and an automorphism of a tuple need not be
   an involution.
5. **What is missing: an atlas.** No smooth cover is constructed, so algebraicity in the atlas sense
   is not claimed, and neither representability nor an obstruction is asserted; the candidate
   $\mathcal P\to\mathfrak F_{\mathrm{all}}$ has essential surjectivity equal to item 2's open
   question and smoothness unproved.

**Not substituted.** No arithmetic-group equality, ordinary centralizer quotient, normalized
arithmetic restriction or contracted/non-stack moduli problem stands in for the geometric stack and
its stabilizers, and no single-fibre automorphism computation is used as a statement about a sheaf or
about diagonal representability; the fibrewise index $|T(Y_b)|$ is labelled as fibrewise wherever it
appears.

**Remaining obligations.** The arrow-class comparison behind $T(Y)$ (hence the automorphism sheaf of
$\mathfrak F_{\mathrm{all}}$ beyond the presented objects and the essential image of the presented
construction there), an atlas or a representability obstruction, the larger fppf comparison, and the
excluded walls. research#665 is not closed.

Checks, in `computations/reports/665-all-isomorphism-target-checks-run.txt`: `docs_check --source`
gives 45 findings, identical after sorting to a clean worktree at `35698c58`; all four touched pages
render with `Output created` and no diagnostic; the new theorem renders as one ordered list of six
items.
