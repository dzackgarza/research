# Extra-node normalized graph fibres

**Status: PROVED (narrow endpoint-fibre goal).** Gate output:

```
PROVED #23. The argument was checked by: model.
  model: PASS.
  compute: PASS.
```

The precise statement is: for the explicit fixed-node pencil, both normalized graph-projection fibres over the corresponding normalized resolved and contracted endpoints are finite. This is not a proof of any other graph fibre, unibranching, a global normalized projection isomorphism, or full research#650/A7.

The proof is `checks/18-proof.md` (62 lines). Forward, the increased-weight log ring contracts the $(-4)$-curve and commutes with arbitrary base change through fibrewise Fujino vanishing, relative generation, and Stacks 0B91; a common log resolution identifies it with the actual stable reduction. Reverse, the generic relation $2K\sim0$, integrality of the special fibre, and Hacking's versal Q-Gorenstein family force a product Wahl germ along the persistent non-Gorenstein section. Its section blowup is a genuine resolved stable family, with marking recovered by $0=W_D.C+a_0C^2=2-4a_0$ and actual stable reduction identified by the common-resolution section-ring comparison. Finite normalization preimages then give both finite graph fibres, without determining the opposite normalized coordinate.

Published source: `4d40b7e4701a753f52704ba4f14cc07a93689458` on remote `main`, refetched and verified to have the identical local HEAD and tree. It contains `prop:extra-node-reverse-fibre` and the repaired forward proof in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`.

Checks:

- Three final independent readers of the entire revised proof reported no gap; see `checks/20-model.md` and `smx6x2m4i`. Earlier independent reviewers supplied the bounded corrections recorded in `checks/17-proof.md` and incorporated in `checks/18-proof.md`.
- Self-reading: `checks/19-read.md`.
- Both exact fixed-pencil singularity scripts exited 0, with byte-identical committed transcripts; see `checks/26-compute.md`, `final-first.out`, and `final-charts.out`.
- `python3 scripts/docs_check.py --source` exited 1 on pre-existing findings. Its only finding on the canonical page is the older inline URL at line 672, outside the edited proof; there is no missing new block or citation. See `checks/source-final.out`.
- General render, engineering suite, and CI were not run. Lean was not used because the input is not a Lean statement. No broad review of other strata or exhaustive numerical search was performed.

External primary statements consulted: Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1; Fujino, *Fundamental theorems for semi log canonical pairs*, Theorems 1.10 and 1.16; Stacks Project Lemmas 36.30.4 (0B91) and 48.23.3 (0C0Z).

Remaining open: the complete question `qst:coble-resolved-contracted-ksba-comparison`, all other graph fibres and exceptional loci, higher Type II/III realization and component/gluing computations, the direct geometric comparison, and original unpolarized Target B.
