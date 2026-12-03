# Normal-klt/Type I restriction

**Status: PROVED (bounded scoped goal).** Gate output:

```
PROVED #3. The argument was checked by: model.
  model: PASS: all three independent directions accepted after source review
  self: PASS: cover, potential good reduction, actual VHS, off-branch discrepancy and scope
```

`prop:coble-normal-klt-contracted-typei` proves that an actual generic-$U$ contracted endpoint with geometrically integral normal **klt underlying surface** has potential good reduction of its generic canonical K3 cover after finite extension and Type I integral limiting monodromy. It therefore cannot be a genuine Type II/III endpoint. If such an endpoint is Type II/III with geometrically integral normal surface, some germ is strictly lc; every such germ lies off the effective branch support. This directs the remaining search; it does not assert existence or construct those endpoints, settle zero-degree Type II, decide global graph projections, or complete A7/unpolarized compactification.

The full proposition and proof are in `checks/2-proof.md` and the owning manuscript block. The generic-degree-two index cover is flat over the trait, not flat of rank two over the singular surface. CKM 6.7–6.11 supplies the discrepancy and Du Val analysis. Wahl supplies simultaneous **minimal** RDP resolutions, which is essential: the first draft's use of possibly nonminimal Artin fibres was rejected. Smooth K3 fibres trivialize full integral monodromy; `thm:coble-boundary-integral-vhs` identifies the actual anti-invariant Coble subsystem, and AE Theorem 3.13 gives Type I. CKM 6.12 and the positive-Cartier-branch valuation establish the off-support strictly-lc restriction.

Independent acceptance: `smx76ixa0/m3` (scope/citations) and `/m2` (Wahl/VHS) were independently read and accepted with final verdict; `smx75t9oh/m1`'s separate report also confirms the repaired cover and K3 calculations. See `checks/4-model.md` and `5-read.md`. No acceptance is taken from an aggregate swarm status.

Focused source check: `python3 scripts/docs_check.py --source` exited 1; its only finding on the touched polarizing page is the pre-existing inline URL at line 672, with no new finding on this proposition or affected scope pages. See `checks/3-source.out`. `git diff --check` passed. No broad suite, render, engineering suite, Lean build or CI was run. No numerical classification required another computation.

Primary PDFs checked and retained in `work/sources/`: Wahl 1979, CKM 1988, and AE v3. Review finding and repair history: `checks/3-defect.md`. Full A7 and all prior research#650/#671 objectives remain open, and the failed zero-degree construction is not resumed.
