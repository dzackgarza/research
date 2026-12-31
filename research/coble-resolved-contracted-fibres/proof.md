# Extra-node normalized graph fibres

**Status: PROVED (narrow endpoint-fibre goal).** Gate output:

```
PROVED #23. The argument was checked by: model.
  model: PASS.
  compute: PASS.
```

The precise statement is: for the explicit fixed-node pencil, both normalized graph-projection fibres over the corresponding normalized resolved and contracted endpoints are finite. This is not a proof of any other graph fibre, unibranching, a global normalized projection isomorphism, or full research#650/A7.

The current proof is `checks/18-proof.md`, with the family-level arguments of `thm:coble-extra-node-normalized-limits` and `prop:extra-node-reverse-fibre` in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`. Forward, the increased-weight log ring contracts the $(-4)$-curve and commutes with arbitrary base change [@Fuj14, Theorems 1.10 and 1.16; @stacks-0B91, Lemma 36.30.4]. Reverse, the relation $2K\sim0$ and the single reduced integral vertical fibre give a Cartier second canonical divisor. The persistent non-Gorenstein section forces the smoothing parameter in the versal quarter-point equation to vanish [@Hac13, arXiv:1107.2644v1, (2.1) and the paragraph following Remark 2.1]. The section blowup extracts the relative $(-4)$-curve. Its marking coefficient is $1/2$ by the generic intersection equation $0=2-4a$; restricting the resulting Cartier identity recovers the closed marking $W_D$. Common-resolution section-ring comparisons identify both actual stable reductions. The normalized graph maps finitely to the graph in the product [@stacks-0BXR, Lemma 33.27.1], so the finite sets of opposite normalized coordinates have finite inverse images. Both endpoint fibres are therefore finite.

Original publication: `4d40b7e4701a753f52704ba4f14cc07a93689458` on remote `main`. That revision contains `prop:extra-node-reverse-fibre` and the repaired forward proof in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`.

Historical checks at that publication:

- Three final independent readers of the entire revised proof reported no gap; see `checks/20-model.md` and `smx6x2m4i`. Earlier independent reviewers supplied the bounded corrections recorded in `checks/17-proof.md` and incorporated in `checks/18-proof.md`.
- Self-reading: `checks/19-read.md`.
- Both exact fixed-pencil singularity scripts exited 0, with byte-identical committed transcripts; see `checks/26-compute.md`, `final-first.out`, and `final-charts.out`.
- `python3 scripts/docs_check.py --source` exited 1 on pre-existing findings. Its only finding on the canonical page is the older inline URL at line 672, outside the edited proof; there is no missing new block or citation. See `checks/source-final.out`.
- General render, engineering suite, and CI were not run. Lean was not used because the input is not a Lean statement. No broad review of other strata or exhaustive numerical search was performed.

External primary statements: [@Hac13, arXiv:1107.2644v1, (2.1) and the paragraph following Remark 2.1; @Fuj14, Theorems 1.10 and 1.16; @stacks-0B91, Lemma 36.30.4; @stacks-0C0Z, Lemma 48.23.3].

Remaining open: the complete question `qst:coble-resolved-contracted-ksba-comparison`, all other graph fibres and exceptional loci, higher Type II/III realization and component/gluing computations, the direct geometric comparison, and original unpolarized Target B.
