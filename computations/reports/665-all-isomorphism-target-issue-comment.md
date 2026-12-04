Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-all-isomorphism-target`: what the larger target is, and what it still lacks

Native run `d2111ac4`. New `thm:all-isomorphism-target` on the direct-geometry page, plus the
matching corrections to `thm:presented-tuple-automorphism-sheaf(4)`,
`thm:presented-family-representability(8)`, the automorphism bullet of `rmk:direct-coverage-scope`,
and the coverage rows in `open-questions.md` and the research report.

**Setting.** $\mathfrak F_{\mathrm{all}}$ is the groupoid whose objects are the tuples of
`def:resolved-coble-cover-tuple` over an arbitrary locally Noetherian complex base and whose arrows
are **all** isomorphisms of those tuples — commuting with $q$, $c$, $\pi$, $\iota$, $j$ and carrying
$h_S$, the branch divisor and the two fixed loci. `thm:presented-tuple-automorphism-sheaf` is used
only on its presented scope.

1. **The contraction is not extra data.** $c$ and $A=\mathcal O_{X^\sharp}(1)$ are the relative
   section-ring construction of $h=q^*h_S$ with the canonical representative of
   `thm:coble-branch-normalized-picard`: $X^\sharp=\operatorname{Proj}_B\bigoplus f_*L^m$, $c$ the
   section-ring morphism, $c_*\mathcal O_X=\mathcal O_{X^\sharp}$ universally, $h=c^*A$. So an object
   is determined by $(X\to S,\iota,j,h_S)$ and the contraction clauses are properties of it; a
   morphism of the smaller data extends uniquely. The arrows are still all tuple isomorphisms.
2. **Covering arrows are a subsheaf, not the whole sheaf, and no relabelling substitutes.**
   $\underline{\mathrm{Aut}}$ of the presented objects is $\operatorname{Stab}_{\widetilde G}(f)$;
   beyond them the covering-arrow sheaf is only a subsheaf of $\underline{\mathrm{Aut}}_{\mathfrak
   F_{\mathrm{all}}}$, and $\mathfrak F_{\mathrm{all}}$ is not a quotient of covering arrows by
   relabelling, a relabelling being a change of names on the same arrow set. Whether the two agree,
   and whether every object carries a covering arrow, is the arrow-class comparison and stays open.
3. **fppf descent holds for the complete objects and their morphisms.** The underlying family
   descends `[@stacks-0D1G]`; $h_S$ descends as a section of the fppf-sheaf
   $\mathrm{Pic}_{S/B}$ `[@stacks-0D24]` and its canonical representative descends by the
   base-change clause of `thm:coble-branch-normalized-picard`; $\iota$ and $j$ descend by full
   faithfulness, with the identities and two-form signs checked after the covering; the fixed-locus
   conditions descend by fppf locality of invertibility `[@stacks-04W8]` and flatness
   `[@stacks-02L2]`; the contraction descends by (1). Arrows likewise. Hence an fppf stack.
4. **Isom sheaves and the diagonal are representable.** $\underline{\mathrm{Isom}}(\xi_1,\xi_2)$ is
   the closed subfunctor of $\underline{\mathrm{Isom}}(X_1,X_2)\times\underline{\mathrm{Isom}}(S_1,S_2)$
   — an algebraic space locally of finite presentation and separated `[@stacks-0DPL;
   @stacks-0DPM; @stacks-0DPP]` — cut out by the tuple equations, the class condition being the
   preimage of the zero section of the separated relative Picard space `[@stacks-0D2C;
   @stacks-0DNJ; @stacks-03KP]`. Hence a representable diagonal.
5. **What is missing: an atlas.** No smooth cover is constructed, so $\mathfrak F_{\mathrm{all}}$ is
   not shown to be an algebraic stack in the atlas sense, and neither representability nor an
   obstruction is claimed. The only candidate is the presented locus
   $\mathcal P=[V^\circ/\widetilde G]\to\mathfrak F_{\mathrm{all}}$, whose essential surjectivity is
   item 2's open question and whose smoothness is not proved. This is stated as the missing
   construction rather than papered over.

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
