# Status

**NOT YET accepted for publication: the independent mathematical review required
by the delivery workflow was not obtained.** The local source correction and
additional stable conclusions have direct primary-source checks and focused
recomputations, but no independent reviewer returned a finding or a no-gap
report. That missing check is not itself a mathematical gap, and none of these
attempts proves or disproves the statements.

The claims ledger leaves overall goal #1 OPEN. Entries #3 and #6 are recorded
PROVED as submitted local derivations, with self/source reading in both cases
and an exact algebraic recomputation for #3. They are not independent
acceptance. Native Spec Kit run `a98601df` is `blocked_dependency` at
`delivery-loop/0/converge`. Published `main` is not changed by this work.

# Locally established correction


The false premise at the starting revision is that cusp 245 is a double
rectangle. Inspection of the rendered AEGS Figure 4 itself shows one border at
245 and two at 12,13,14,15. Therefore:

1. The necessary candidate set in `@prop:possible-cusp-images(2)` is
   `{34,35,45,55,245}`; the root-square obstruction excludes only the four
   double rectangles. No realization of all five is asserted.
2. Under the explicitly retained hypothesis of a regular half-divisor model
   with primitive length-one invariant, the two ends are preserved. Its
   normalized Enriques quotient is `W_1 disjoint_union W_2`, with a common
   reduced P^1 conductor carrying four marked branch points. Each normal end
   has four A1 singularities on its boundary. The non-Cartier conductor and its
   doubled divisor give exact local Q-Cartier index two. The character of
   equation (6) gives nonnormal dualizing index two separately, without adding
   the conductor twice.
3. AE Proposition 3.3 supplies the sum of the two end normal degrees only, so
   the former equal-normal-degree proof, the individual K^2 and rank values,
   the conductor-degree formula, and the derived null-curve classification do
   not survive. The primitive/two-end arithmetic and the normal-degree sum are
   preserved. The total cohomology and central section-ring proof is preserved,
   without these improper central-normalization consequences.
4. AEGS §7.4 and Lemma 6.5(3) supply retained index-two type `_2 B~_8`, with
   `D~_10''` on the index-one cover Z'. Proposition 6.1(6) gives exact log-class
   order two for the retained normalized pair. The proof of Theorem 5.9 gives
   the Enriques Type II j-invariant from the four-point P^1 conductor using its
   branched double cover, not a two-isogeny.

The complete arguments are in `checks/3-proof.md` and `checks/6-proof.md`.
The manuscript-level statement is `../../computations/reports/669-rectangle-classification.md`.
The intended issue record, including every general #669 obligation left open,
is `../../computations/reports/669-issue-comment.md`.

# Checks actually completed

- The focused regression in
  `../../computations/reports/coble_669_cusp_rectangle_regression.py`
  was run against the starting statement first: commit `9439892844` preserves
  its RED output, identifying the erroneous candidate exclusion and absent
  corrected geometry. It later passed with the expanded structural, index,
  stable-type and Theorem 5.9 guards. A malformed duplicated proof marker made
  during editing was separately detected and removed; the test checks that
  splice too.
- `3-compute.py` returned zero after checking the A1 Jacobian singularity,
  the invariant substitution, Riemann--Hurwitz's g(D)=0, and the n=4 parameter
  substitution. The first erroneous zero assertion and an unavailable SymPy
  helper were diagnosed and corrected; no proof hypothesis was changed to make
  it pass.
- `scripts/docs_check.py --source`, with the shared untracked bibliography
  restored only in this worktree, returned nonzero on 48 existing
  missing-bibliography findings on untouched pages. It reports none on the
  edited Heegner report. No new external citation key was introduced; obsolete
  citations were removed with the rejected model. This is not a global pass.
- Rendered Figure 4 was examined directly; Proposition 4.8 (including equation
  (6)), Corollary 4.9, Proposition 6.1 (including its clauses (4) and (6)),
  Lemma 6.5(3), Theorem 5.9's proof and section 7.4 were read at their numbered
  hypotheses. AE Proposition 3.3 was read at the supplied extraction symlink.
- Independent model reading was attempted but not obtained:
  `smx5v5ktu` ended exhausted with three members and no report or verdict;
  `smx5vjtpd` ended exhausted with one member and no report or verdict;
  `smx5vpqav` reached its five-minute deadline and produced no submitted
  solution. No verdict claim is inferred from any of these runs.

No full documentation render, engineering pytest run, Lean proof, lattice
enumeration, or sampled completeness test was done or is claimed.

# Exact remaining gaps

The correction does not assert that an arbitrary Kulikov model has the regular
Enriques involution required for the conditional local calculation. For a
chosen realization, the total retained gluing and fourth branch-point
coordinate are not determined by the bare fan. Theorem 5.9 proves what that
coordinate recovers from the actual stable pair, not its numerical value.

Research #669 remains open in full generality. Its affine realization,
algebraic extension, direct dlt quotient, stable-Proj and component-classification
obligations are not discharged, and no regular direct Coble involution,
effective fixed curve, conductor or stable Coble limit is constructed.
Publication of this bounded source correction waits on a genuine independent
review; another unsupported approval is not a remedy.
