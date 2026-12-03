# Notes

1. Candidate: `.ultramath/smx6h9o3i/m1/coble-quotient.md` (member m1, direction d3), copied verbatim to `checks/claim.md`.
2. Current open statements explicitly require the branch/conductor ramification terms and distinguish the two Coble pair spaces; `qst:abcde-two-covers` records that a literal reduced-boundary pullback formula fails in the explicit quadric. Hence the proof is judged on the **reflexive log**, not separate boundary pullbacks.
3. The isolated chart in the issue's last comment has new discrepancy 1/2, not crepancy; the report preserves that sign.
4. The resulting formulas cannot select or realize a marked Coble model. Their exact scope is conditional geometry on an actual Kulikov/divisor model and the realized (4,4) one-node model.
5. Referee: model reading plus independent exact intersection recompute. Publication review is not performed by this verdict.

## Correction after publication review

The earlier PASS did not establish Sections 1–3 as written. The current `checks/claim.md` replaces those proofs completely. Norms use invariant prime-orbit sums; the common-prime image C_D is subtracted with coefficient1/2. The normalized quotient formula is K + D_Z + F + B/2 + epsilon Pi, where F is the folded double-locus image, not conductor. The branch-swap invariant-ring calculation retains the specialization multiplicity2 in s²−4t. Its upstairs coefficient1+epsilon proves that the existing lc and P≥E hypotheses exclude folding, recovering the claimed slc implication without assuming branch preservation.

At fixed points, the no-lc-centre hypothesis rules out permutation of central branch ideals. Equivariant eigen-generators and an invariant unit give the exact t=y and t=yz charts and then exclude triple points. Sufficiently small epsilon must account for every marked multiplicity. A separate global condition is necessary for the chart-to-dlt argument: distinct meeting components must not be identified (condition(A)), or their quotient boundary normality and SNC locus must be proved another way. The free elliptic-translation local example in the claim explains the distinction from a fixed branch swap; it is not claimed as a proper K3 counterexample. This global component-action obligation remains part of the actual degeneration problem.

The normalized sheaf identity now uses nu_Z pushforward. The scalar-extraction calculation uses correctly typed maps b,p,q,pi; its numerical discrepancy is unchanged. Sections4–6's polarization/intersection classifications have not otherwise been modified. The direct report consumer in `research/669-full-degeneration/proof.md`, item5, is corrected. Historical numerical outputs are preserved and have not been rerun. The previous source-reading verdict is explicitly superseded; the repaired proof is ready for independent review.

Primary source added for the dlt criterion: de Fernex–Kollár–Xu, *The dual complex of singularities*, arXiv:1212.1675v3, §1 item6, pp.4–5. The finite-cover discrepancy argument continues to use Kollár–Mori, Proposition5.20.
