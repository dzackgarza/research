# Independent reports on checkpoint 2ad0b114

## Direction 2 report (m2)

The citation audit verified the Stacks hypotheses, the Cynk--van Straten cover data, the anti-bicanonical cohomology, the logarithmic dimensions, the perfect-complex cancellation, the Jacobian argument, and the relative-Cartier and semicontinuity steps. It identified a citation-scope defect: Cynk--van Straten Proposition 2.2(b) is a first-order deformation statement and cannot itself justify a germ-level identification. The proof must rest on its explicit converse construction.

Source: `.ultramath/smx6hsqq0/m2/review.md`.

## Direction 3 report (m3)

The adversarial review verified the numerical claims, the base-change and smoothness arguments, and the local-versus-global scope. It identified an actual displayed error: the old sequence put `L_b|_C` in the middle while `O_S` was on the left. The correction uses `0 -> O_S -> L_b -> i_*N_{C/S} -> 0`, followed by the isomorphism `H^1(S,L_b) = H^1(C,N_{C/S})` from rationality. The initial section-lifting obstruction belongs in `H^1(S,L_b)`, not `L_b|_C` or `H^1(C,L_b|_C)`.

Source: `.ultramath/smx6hsqq0/m3/review.md`.

## Independent issue review at 19:05

The review additionally required the complexification in lemma (1): `H^{1,1}(X,C)^-` is the complexification of `Pi^perp intersect T_{Co,R}`, with complex dimension nine. It is not the real nine-dimensional period complement itself. The same real/complex distinction is required throughout the period-plane proof, with the monodromy lattice unchanged.

## Repairs under review

- The branch-section sequence now uses `i:C -> S` and `i_*N_{C/S}` on `S`.
- The Jacobian cocycle is first in `H^1(S,L_b)` and then mapped to the normal obstruction.
- The period-plane statement and proof now distinguish the real summand from its complexification.
- CvS Proposition 2.2(b) now supplies only the first-order pair deformation problem; the explicit construction carries the germ-level conclusion.

These reports found defects. They are not acceptance certificates. `checks/4-proof.md` is the repaired clean argument for the next reading.

## Final independent outcomes

- Direction 1 (m1) retracted its proposed derived-base-change/section-splitting gap and reported `NO GAP FOUND` after checking the complete chain. Its detailed retraction is in `.ultramath/smx6hsqq0/m1/review.md`; our assessment is in `checks/m1-rebuttal.md`.
- Direction 2 (m2) accepted the citation audit after the first-order scope correction.
- Direction 3 (m3) supplied the branch-sequence correction already applied above.
- The writer separately replaced the indirect justification of `h^0(2K_S)=0` with the direct argument `2K_S ~ -C`, where `C` is nonzero effective.

The accepted audit concerns the repaired proof. The defective original entry remains retracted.
