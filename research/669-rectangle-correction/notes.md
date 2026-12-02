# Notes

1. The primary PDF used here is the same tracked object as at published `main` (blob `79e501695ebd59b67526fe9378864964e484eb2a`). Its Figure 4 draws 245 with one rectangular border; 12, 13, 14 and 15 have two. Figure 3 distinguishes the fixed Type II segment at `(8,6,0)_0` from the flipped segment at `(8,8,0)_0`.
2. AEGS Proposition 4.8 states that in the single-rectangle Type II case every component is preserved, each elliptic double curve has an elliptic involution with four fixed points, and there are no other fixed points on the central fibre.
3. The current `@prop:possible-cusp-images(2)` falsely includes 245 among double rectangles and excludes it from the necessary candidate set. The correction gives {34, 35, 45, 55, 245}; this is only a necessary restriction on possible images, not realization.
4. For the primitive length-one model, each end is preserved. Its normalized quotient therefore has two components. Riemann--Hurwitz applied to `E -> E/<elliptic involution>` gives a rational conductor with four distinguished points. Rework the incorrect self-glued elliptic normalization and all dependent claims instead of preserving them by citation.
5. Total-space vanishing may be reusable independently of the rectangle case, but its central normalization, conductor, positivity and null-curve corollaries need rederivation. The alternate exchanged-end branch examples are explicitly not cusp-245 smoothings and cannot answer the corrected problem.
6. Scope: repair the source-level falsity and derive the corrected local quotient. Keep the full #669 dlt quotient, general stable-Proj/component classification and direct regular Coble construction open. No Lean task is introduced.

7. The local normalization is `W_1 disjoint_union W_2`, not V self-glued by a
   translation. Its conductor is `P^1` with four marked points. Local invariants
   `a=x^2`, `b=xy`, `c=y^2` give an A1 surface on which the smooth conductor is
   non-Cartier but twice it is Cartier, so the normalized log Cartier index is
   exactly two. The same sign calculation on equation (6) gives the nonnormal
   dualizing index exactly two. The complete argument is in
   `checks/3-proof.md` and the artefact `computations/reports/669-rectangle-classification.md`.
8. The published stable-type answer is `_2B~_8` on the index-two cover and
   `D~_10''` on the index-one cover Z'. Section 7.4 sends cusp 245 into section
   6.6; there is no one-surface-versus-ends incompatibility at the retained
   component. This does not identify precontraction W_i with that stable
   component or compute Baily--Borel descent.
9. AE Proposition 3.3 gives E on an end as an anticanonical class and the sum of
   the two normal degrees as zero. The rejected equal-normal-degree step is not
   replaced by a new numerical value. All K^2, b_2, rho and null-curve formulas
   dependent on it are deleted, not made conditional under the old model.
10. The total-space vanishing, restriction and semiampleness argument was
   rectangle-independent. It survives with no normalization or conductor-degree
   formula. Its central section-ring result is not a proof of a particular
   effective contraction or stable gluing.
11. The obsolete exchanged-end branch-family evidence and its replay files are
   deleted. The focused red text regression now passes unchanged. The docs
   source check reaches the book after restoring its untracked bibliography
   but reports pre-existing missing-key findings only on untouched pages; it is
   not reported as globally passing.

12. AEGS Theorem 5.9 explicitly recovers the Type II j-invariant from either an
   elliptic double curve or P^1 with four distinguished A1 points, in the latter
   case through the branched double cover. Proposition 4.8 selects the latter
   at 245. Proposition 6.1(6) gives exact order two for the corresponding
   normalized log class. These are additional conclusions, `checks/6-proof.md`.
   What remains specialized is the actual total gluing and fourth coordinate;
   source-based recovery must not be restated as an unproved possibility.

13. Independent checking was blocked procedurally, not disproved. `smx5v5ktu`
   (three DeepSeek members) and `smx5vjtpd` (one Kimi member) returned no
   finding or verdict. `smx5vpqav` was given a self-contained proof with no
   repository access required, reached its five-minute deadline after one
   recorded usage call and ended in deadline state with no submission. No model
   reading is recorded as PASS or imputed from these runs. Native run a98601df
   is blocked_dependency at convergence. The retained Status is `NOT YET`;
   no main push is claimed. Full details are in `proof.md`.
