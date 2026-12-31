# Verification record for direction (7)

## Work performed

- Read the assigned `637d550c...` copies of the #669 problem/proof and the
  current direct-affine, divisor/dlt and one-node-family definitions.
- Read live #669, #785, #655 and #666 bodies and every #785/#655 comment via
  the public GitHub API on 2026-12-02. `gh issue view` was unavailable because
  the VM's GitHub CLI is unauthenticated; the public API requests succeeded.
- Compared `HEAD..omm/main` at local `5141e25b...` for all relevant writing
  and research paths: it printed no changed files. No fetch or repository
  modification was made.
- Read the publisher's AEGS PDF, not just arXiv v2. In particular, the
  Type II modulus-recovery paragraph in the proof of Theorem 5.9 was verified
  on published p. 612. The PDF was downloaded from Cambridge's VOR endpoint
  for `S0027763025000108` (DOI `10.1017/nmj.2025.10`).
- Read AE23 v3 at Theorem 8.11(5), Definition 8.12, Corollary 8.13 and
  Theorem 9.3, AE22 v2 at Theorem 8.3 and ABE22 at Theorem 5.16, including
  their input and conclusion scopes.
- Ran `python3 checks.py` (exit 0). Its output in `checks.out` reproduces
  `w(alpha_9)=alpha_9+alpha_10`, its pairing `-1` with `alpha_9`, the two
  composite-action sign calculations, and the square fixed-scale assertion.
  These are checks of the hand proofs, not proof of realization.

Primary files retained here for inspection: `aegs25-published.pdf/.txt`,
`ae23-v3.pdf/.txt`, `aegs23-primary.txt` (the older deposited copy),
`aet23-v3.txt`, `source-hashes.txt`, `checks.py`, and `checks.out`.

## Mathematical residuals

The submitted result is a source-scope proof plus two precise obstructions,
not a full #669 solution. No genuine Coble-decorated affine object is
constructed, no root-effective modified 245 model is supplied, and no direct
family-marking equivalence is inferred from a coarse closure. Period/gluing
exhaustion and the direct dlt/stable calculations remain open. Proposition
3.1 in `proof.md` is an Enriques countermodel to combinatorial object
exhaustion, not a counterexample to #669; Proposition 4.1 obstructs only a
regular action on the stated root-effective model, not every future modified
model. The triangulation result is conditional on the actual rational affine
root/action data and permitted dilation.

No repository source was edited, no commit/push was made, and the retracted
245 arc was not used or revived. No independent-review claim is made.
