# Quarter-singularity + Du Val normalized graph fibres

**Status: PROVED (repaired scoped goal).** Gate output:

```
PROVED #14. The argument was checked by: model.
  model: PASS: all three independent directions accepted by source review
  compute: PASS: exact thickening recurrences and nullity; no moduli inference from the script
  self: PASS: item-by-item review of the repaired mechanisms and complete scope
```

This proves both normalized graph projections finite at every endpoint on the normal irreducible one-quarter-singularity plus Du Val locus, in both orientations. It also proves the common open-isomorphism consequence inside that locus: all matched graph points lie in one open subset of $G^\nu$ on which both projections are isomorphisms onto open images. The exact closed normalized endpoint has precisely one $1/4(1,1)$ point, all other singularities Du Val. It asserts neither Type II/III nor full #650, unibranching, other singularities, or global graph comparison.

The full proof is `checks/4-proof.md` and is byte-identical in statement and proof to `work/publication-block.md`. The accepted Wahl/Du Val extraction and numerical descent are retained. The invalid high-weight vanishing is replaced by fibrewise rational-contraction semiampleness: Serre vanishing occurs only on the ample targets, followed by 0B91, per-degree Nakayama and flat relative Proj. At the quarter germ, the exact exceptional-thickening sequence and theorem on formal functions prove $Rg_*\mathcal O=\mathcal O$, before the high-weight section ring is identified with the actual contracted stable reduction. The independent integral class is the integral Weil-hence-Cartier pushforward on the smooth minimal resolution, with no Picard division or line-bundle descent. The index-one-cover family is flat over the trait, not flat of rank two over the singular surface.

Checks:

- Independent repair review `smx74se42`: three accepted reports, covering trait/base change (m1), quarter germ/integral/cover (m2), and finite fibres/common open/scope (m3); see `checks/14-model.md`.
- Orchestrator item-by-item reading: `checks/14-read.md`.
- Exact arithmetic and source regression: `checks/13-repair-computation.out`, repeated byte-identically in `13-repair-computation-rerun.out`.
- `python3 scripts/docs_check.py --source` exited 1 on pre-existing findings; its only finding on this page is the old inline URL at line 672, with no new finding on the repaired block: `checks/13-source.out`.
- `git diff --check` passed. No general render, engineering suite, Lean build or CI has been run. The mathematical-auditor-priming file was unavailable at its dangling link; direction (3) is the fresh scope/language review, not a priming-file-specific audit.

Primary external statements read: Artin Theorem 2 and Liedtke--Matsumoto Proposition 3.1; Hacking equation (2.1) and the paragraph following Remark 2.1; Stacks 0B5U, 0B91, 02OC, 0BFP(3) and 0C0Z.

Remaining open: Type II/III model realization (including the separate zero-degree case), nonnormal or reducible strata, other non-Gorenstein singularities, the complete global normalized graph comparison, and all other requirements of #650/#671.
