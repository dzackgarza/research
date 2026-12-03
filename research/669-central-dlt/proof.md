# Status: NOT YET — global dlt is decided by fixed-locus type; the full adapted classification is open

The original global-dlt question is resolved by a positive fixed-root theorem and a genuine empty-fixed-locus counterexample. The smoothed/direct-F4 candidate and its possible promotions also have precise acceptance-clause counterexamples. The full adapted/dlt model and stable component classification at cusp 245 are not constructed.

## Established results

1. **Literal global dlt.** Failure of condition (A) forces the reduced divisorial fixed locus E to be empty: Type III uses a fixed point on an exchanged rational double curve, while Type II forces interval reversal with a preserved middle elliptic double curve. At an exchanged branch point the fixed surface forces that entire double curve into P, contradicting adaptedness. Nonempty fixed root therefore yields condition (A) and global dlt through the existing quotient calculation. Conversely, AEGS Example 4.16 supplies a proper model with E empty whose coefficient-one central boundary is nonnormal by two-torsion self-gluing and therefore is not dlt. Its slc and relative log positivity remain valid. See `checks/global-dlt-resolution.md`, with the independent interval script and primary-source check in `checks/source-review.md`.

2. **Direct-F4 promotion counterexamples.** The displayed two-end F4 family cannot be compared to the accepted punctured K3 family by finite base change or generic-birational modification while preserving the generic pair. No displayed involution supplies a generic rational (-2)-fixed root. This defeats the genuine marked-family/direct-Coble and prescribed-generic-pair clauses for that candidate, not universal existence or the original global-dlt assertion. See `checks/scoped-f4-counterexample.md` and `checks/smoothing-counterexample.md`.

3. **Component period and abstract root contraction.** The normalized F4 conductor has its four distinguished coordinates yielding lambda=2 and j=1728. Promotion to an accepted realization with any other modulus is therefore impossible on this component, while the special case j=1728 remains open. Independently, B_kappa=R+kappa E0 is ample for 0<kappa<1 and gives a root-retaining abstract pushout distinct from the quarter-point contraction, which occurs at kappa=1. See `checks/component-period-counterexample.md`.

4. **Conductor transport needs adaptedness (`checks/conductor-local.md`)**. The swapped $t=yz$ chart has two conductor lines upstairs but $D_Z=\varnothing$ downstairs, despite no normalized-cover ramification. The old flat branch specializes as $2L$, so the exact relation is $K_X+D_X=q^*(K_Z+L)$, not an unrestricted normalized conductor formula. This chart violates adaptedness and condition (A), so it does not refute the fixed-root global-dlt result. The older `central-ramification-proof.md` has been restricted accordingly. The same report computes acquired $A_1$ branch discrepancy $-1/2$, the required resolved coefficient $(1+\varepsilon)/2$, the null quarter class at $\kappa=1$, and why no branch passes through the quarter point.

5. **Generalized invariant stable Proj (`checks/stable_proj.md`)**. Under explicit stable-family and log-section comparison hypotheses, Reynolds splitting and GIT prove finite generation, flat projectivity, all corresponding base changes, central fibre $X_0/G$, relatively ample log class, and a nonzero central root one-cycle. Normalized finite-cover theory gives slc only after representing the actual full branch/conductor, not from unipotent monodromy alone. ABIP Definition 2.7 requires every marked support component to dominate a base component; a newly supported central branch outside the generic labeled closures therefore obstructs the raw quotient being the unchanged marked stable family. A different comparison is needed unless the actual fixed-locus calculation excludes that case.

6. **Additional monodromy-scope check (`checks/log-monodromy-counterexample.md`)**. The abstract F4 shape has Euler characteristic $24$ and the expected unramified Type II two-end form. These necessary conditions alone do not produce a smoothing comparison; the fixed-locus obstruction still prohibits promoting that family to the accepted punctured K3 arc. This complements rather than duplicates the conclusion that no generic regularity or arithmetic invariant produces the adapted model.

## Checks actually performed

- Independent mathematical reading of AEGS Proposition 4.8 and Example 4.16 at the primary source, including the exchanged components, two-torsion conductor gluing, divisor-model hypotheses, slc and relative positivity.
- Independent mathematical reading of the F4 fixed-locus, adjunction, component-period, branch/conductor and stable-contraction arguments; no accepted-family smoothing was inferred from them.
- `interval_check.py`: exit 0, byte-identical interval output and all finite assertions passed.
- `verify_component_comparison.py`: completed successfully with byte-identical output, including lambda=2, j=1728, B_kappa positivity and the exact coefficient equality at kappa=1.
- `verify_fixed_family.py`: exit 0, all 10 checks passed and byte-identical output.
- `verify_smoothing_obstruction.py`: exit 0, byte-identical output with reciprocity, covariants, resultants and adjunction checked.
- `verify_local.py`: exit 0 with 34 exact checks and byte-identical output.
- `stable_proj_checks.py`: exit 0 with all exact checks and byte-identical output.
- `verify_scoped_counterexample.py`: exit 0 with 16 checks and byte-identical output.
- ABIP Definition 2.7 was independently read at source to verify the marked-support obstruction; the conductor counterexample was used to restrict the older formula rather than erase its support theorem.
- No suite, render, compilation or QC gate was run.

## Exact remaining obligations

Supply an actual adapted/dlt model on an accepted marked degeneration, including full fixed loci and acquired ramification, normalized conductor and discrepancies, klt/slc, relative log positivity, stable relative Proj and genuine component-period/gluing data. Prove the generic-pair and base-change comparisons and give the four marked coordinates when asserted. The accepted global-dlt theorem helps only after a nonempty fixed root is present on the actual adapted family; it does not construct that family. The F4 counterexamples do not decide another candidate or the special modulus 1728. Stable-root purity and full Type II/III realization/exhaustion remain outside the present completion.
