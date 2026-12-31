Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-presented-family-representability`: the two residuals of the sixth review repaired

Native run `2533d663`. The review of `d3a390b6e32b7e3c9277bc526c37c20377b7a163` returned NOT MET on
two residuals. Both are repaired below; what that review accepted is kept: the diagonal-self-product
correction, the fppf proof of faithfulness over an arbitrary base, positive representability by
algebraic spaces, and every larger intrinsic, geometric-automorphism, fppf and excluded-wall
obligation.

**1. Positive representability now has the target the construction actually needs.**
$\mathfrak F_{\mathrm{cov}}$ is defined as the stackification of exactly the presented covers with
their covering-$g$ arrows: objects are the presented covers of `lem:direct-presented-quotient(3)`
with the tuple of items 1–4 of `thm:presented-universal-family`, arrows are the pairs
$(g,t)\in\widetilde G(T)$ with $f'=t^2(g\cdot f)$ acting by the map of that theorem's item 6. By
`lem:direct-presented-quotient(2)–(3)` that is the action groupoid of $\widetilde G$ on $V^\circ$,
whose stackification is $\mathcal P$, so $\mathfrak F_{\mathrm{cov}}=\mathcal P$ — the requested
identification, stated explicitly. That quotient's algebraicity is applied as established, by
`stacks-06FI` for the groupoid $(V^\circ,\widetilde G\times V^\circ)$; the algebraicity of
$\mathcal P$ is not transferred to any other target. Hence $\Phi:\mathcal P\to\mathfrak F_{\mathrm{cov}}$
is an equivalence, and representability by algebraic spaces follows positively and unconditionally:
no moduli problem is assumed algebraic, and the previous conditional clause is deleted rather than
restated.

The all-isomorphisms tuple stack is now a separate open obligation (item 8): the Isom comparison with
the covering arrows, and that stack's own fppf descent, representable diagonal and atlas. Nothing
about it is claimed in the theorem.

**2. The equivariant relatively ample lines are not denied.** The sentence saying that nothing of the
kind is available is gone. The theorem now names them: $q^*L$ on the singular family, with $q$ finite
and $L=\mathcal O_Y(2,2)$ ample, and the line underlying $A=[R]=\widehat\pi^*(-K_{\widetilde Y})$ on
the resolved family, both linearized by the equivariance of `thm:presented-universal-family(6)`. The
conclusion stays at the algebraic-space level through `stacks-04ZP`; neither representability by
schemes nor its failure is claimed, and effective polarized descent of those lines is left as a
separate obligation — distinct from the non-descent of $h$ to the Coble quotient, which is not
contradicted by them.

Scope documents (`prob:B21`, `rmk:direct-coverage-scope`, `writing/open-questions.md`, the report
status row) name the identification of the covering-arrow stack with the presented quotient, and the
"not by schemes" phrase is removed.

Still open in research#665: the geometric automorphism sheaves and the all-isomorphisms tuple stack
with its Isom comparison; the intrinsic enriched images and 2-fibres over arbitrary bases with descent
of $j$ and $c$; the descent of $h$ to the Coble quotient and the quotient family; the larger fppf
comparison; the excluded-wall replacement construction.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches; one-page render of `direct-coble-geometry.md`:
`Output created`, no Pandoc diagnostic; fence depth 0, 14 blocks, no duplicate ids.
