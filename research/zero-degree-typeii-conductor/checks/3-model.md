# Independent model checks of `checks/2-proof.md`

## m1 — internal proof audit, accepted

Reviewer `smx73w1jz/m1`, direction d3, examined Propositions 1.1 and 2.1 only, assuming the cited results were applicable. Its report said:

> No gap found in my assigned internal-logic audit of `research/zero-degree-typeii-conductor/checks/2-proof.md`, Propositions 1.1 and 2.1.
>
> For 1.1 I checked the Reynolds splitting and finite-generation/flat-Proj argument; arbitrary corresponding tensor base changes; the Veronese/GIT identification of both fibres with X_b/G; descent and finite-pullback detection of ampleness; and constancy of B_kappa-degree on the flat fixed-root closure followed by nonzero finite pushforward. The generic coefficient substitution is exactly (1).
>
> For 2.1 I checked against Kollár chap. 3: normalization of (2) gives (3) with both reduced conductors; normalized finite covers are separable in characteristic zero; Proposition 99/Corollary 100 transfer lc from the normalized stable cover to the normalized quotient; Proposition 14 supplies different invariance from Q-Cartierness; Theorem 54 gives slc; and (3) plus upstairs stability gives ampleness by finite descent. The argument does not require reduced schematic central branch limits.
>
> This only validates the conditional deductions. It does not establish demi-normality or hypotheses (2)–(3) at the actual zero-degree Type II end, any central branch/conductor computation, normalized marked components or gluing, ABIP marked stability, the coefficient-specific contractions, or either graph projection. Those remain undetermined exactly as the statement says.

Orchestrator check and verdict: accepted. I independently re-read the two proofs and Kollár Definition–Lemma 12, Proposition 14, Theorem 54, Proposition 99 and Corollary 100. The normalized covers are finite separable maps between normal varieties in characteristic zero, so the discrepancy theorem is used in its actual scope. The conclusion is conditional and makes no actual zero-degree normalized or graph-fibre claim. `ultramath_verdict` accepted m1 on that limited basis.

## m3 — adversarial scope review, accepted

Reviewer `smx73w1jz/m3`, direction d2, supplied `.ultramath/smx73w1jz/m3/review.md`. It found no gap in §§4–5's adversarial-scope disposition. It checked the actual arc and its explicit limitations; the positive-degree exclusion of zero degree; the resolved-constant-family hypothesis in fixed-$j$; the missing normalized reduced data for gluing rigidity; the traitwise-not-cross-trait comparison; the inapplicability of local/Enriques countermodels; and the exact positive-curve requirement in the graph-fibre criterion. It validated no distinguishing trait and correctly claimed neither finiteness nor nonfiniteness.

The same reviewer separately posted that §3's word “exactly” omitted demi-normality as an independent explicit hypothesis. This did not change its graph-scope verdict.

Orchestrator check and verdict: accepted §§4–5 after independently re-reading every one of those source blocks and the report. The demi-normality omission was real and has now been corrected by adding it as item 1 of the five-input list at `checks/2-proof.md:55`. `ultramath_verdict` accepted m3 only for the scoped graph disposition and expressly left that correction open.

## Hypothesis auditor

`smx73w1jz/m2` is still reviewing characteristic/base-change, reduced/nonreduced branch, conductor and marked-family edge cases. No result is recorded yet.

## m2 — hypotheses and edge cases, accepted

Reviewer `smx73w1jz/m2`, direction d1, supplied `.ultramath/smx73w1jz/m2/audit.md`. It found no gap. It independently checked the characteristic-zero/base-change limitation; the exact Kollár statements and direction of the finite-cover implication; demi-normal, effective, conductor-avoiding and Q-Cartier hypotheses; the exchanged nonreduced-branch and fixed-conductor examples; ABIP labelwise dominance and relative conditions; all weighted-model/Type II scopes; and the fact that neither positive-degree transfer nor fixed-$j$ applies to zero degree. It supplied no construction or graph-fibre conclusion.

Orchestrator check and verdict: accepted after reading `audit.md` and independently repeating those source comparisons. It confirms the five distinct outstanding groups, including quotient demi-normality and an effective conductor-avoiding representative. `ultramath_verdict` accepted m2 with `finish: true`; all three reviews are complete.

## Exact check and scope of acceptance

`checks/2-exact.txt` records the direct symbolic coefficient identity and the nonreduced exchanged-branch specialization. It supports no normalized-family classification and is not evidence for a graph fibre. Acceptance covers only the invariant quotient, the explicitly conditional normalized slc argument, the marked-support dichotomy, and the correctly scoped input-gap disposition. The original zero-degree pushout and both graph projections remain open.
