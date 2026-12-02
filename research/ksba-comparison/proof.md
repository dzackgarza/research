# Status

REFUTED. The forward marked-root boundary Torelli implication is false at cusp $5$: two permitted degree-two markings of one AEGS cusp-five degeneration have exactly the same KSBA stable pair, while their additional $T_{\mathrm{Co}}$-roots lie in different actual $\Gamma_{\mathrm{Co},2}$-orbits.

The gate reports:

```
REFUTED #2. The argument was checked by: model.
  self: PASS: statement, allowed-group hypotheses, folded lengths, vanishing-class identity, distinct root invariant, normalized-versus-unnormalized scope and all base consumers checked.
  compute: PASS: exact Sage run verifies discriminant-summand controls, q_W projections, folded lengths and all square/orthogonality relations; no capped search is used for the invariant.
  model: PASS: two independent mathematical reviews accept the allowed-group counterexample and its scope, with no non-Gent matrix or #671 claim.
```

## The counterexample and its proof

Use `checks/2-proof.md` and `writing/coble/stable-limits/ksba.md`, `ex:coble-no-moduli-loss-counterexample`.

The B2 pair theorem and `thm:cusp-diagram-tco(1)` put $(\eta_5,\delta)$, $(\eta_5,r_{12})$ and $(\eta_5,r_{13})$ in one $\Gamma_{\mathrm{En},2}$-orbit, with a cusp-preserving transporter. AEGS Definition 2.6 makes this transporter degree-two compatible. The inverse identity $h_1^{-1}(r_{13})=h_0^{-1}(r_{12})$ preserves the actual vanishing class. The underlying AEGS Kulikov/dlt/stable fibre is unchanged. Meanwhile projection to $W=A_{U(2)}$ gives $q_W=1$ for $r_{12}$ and $q_W=0$ for $r_{13}$, with zero projection for $\eta_5$. Every element of the actual smaller monodromy group preserves this invariant, so no root transporter exists, including after sign or cusp translation changes. Folded labels $12$ and $13$ have zero monodromy coordinate on the AEGS fibre.

## What was checked

- Exact computation: `/opt/math/bin/python computations/reports/coble_650-cusp-five-marking-audit.py`, exit 0, output in `computations/reports/coble_650-cusp-five-marking-audit-run.txt`.
- Independent replay: `computations/reports/coble_759-cusp5-discriminant-and-orientation.py`, exit 0, output in `checks/cusp5-certificate-replay.txt`.
- Independent reviews: `.ultramath/smx60a6uy/m1/gent-counterexample.md` and `.ultramath/smx60a6uy/m2/REPORT-v2.md`, both accepted by the coordinating referee. Their directions are A and C; an earlier non-$\Gamma_{\mathrm{En},2}$ shortcut was correctly rejected before the allowed transporter was used.
- Source statement review: `checks/2-read.md`.
- Documentation source checker: `python3 scripts/docs_check.py --source`, which fails on pre-existing missing-bibliography-key findings, none on the three edited pages. The log is `checks/docs-source.txt`.
- The one-page render was attempted directly. Pandoc starts, then fails with `withBinaryFile: does not exist`; see `checks/render-ksba.txt`. No render pass is claimed. The `docs-lint` wrapper cannot reach source checks because the shared `~/.pandoc/bib/references.bib` is absent; see `checks/docs-lint-ksba.txt`.

## Scope and remaining obligations

The normalized arithmetic restriction and normalized stable-pair closure are unchanged. The decorated orbit partition $\{12\},\{13,14\}$ remains a theorem, not a stable-pair separation. The conditional transport lemma is also unchanged; this example supplies no decorated semitoroidal identification. The direct projective construction, stable-divisor agreement with Heegner specialization and all four period-map compatibilities required by #671 Target B remain open, as do the direct degeneration obligations of #669.

A Lean declaration was not produced because the accepted result is a counterexample with exact computation, not a contested proof of the conjecture. No Sage stabilizer-completeness assumption, bounded orbit decision or #860 finite-class theorem is used. The old non-$\Gamma_{\mathrm{En},2}$ matrix is retained only as a negative audit and is not a premise of the final result.
