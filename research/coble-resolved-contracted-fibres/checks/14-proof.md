# Status: bounded finite graph fibre, not a completed global classification

Published main revision: `f3d8c1544f1f35a3b00abf602919bfdf93578ceb`.

For the explicit fixed-node pencil in `thm:coble-extra-node-normalized-limits` (owner:
`writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`), the fixed-point base blowup
and normalization provide a genuine normalized flat projective family with a single normal central
component and four A1 points, not the asserted unavoidable F0-cup-C model. Its contracted partner has
the same four A1 points and one 1/4(1,1) point. Both are checked to be stable. The completed ramification
pullback has class K+2h (square 7) with each D_i exactly once, and the flat marking has class 2h
(square 8), with the appropriate positivity argument for central curves.

The normalized marked stable families have their endpoint relative log canonical rings and arbitrary
base change proved by the cited positive-generation theorem, not by coarse separatedness alone. A true
moduli-stack trait and its two reductions replace the old generic coarse-curve normalization. A relative
(-4)-contraction identifies the contracted coarse pair, with coefficient (1+epsilon)/2. Consequently
all normalized graph points over this endpoint lie over one coarse c1 class. Finiteness of normalization
fibres then gives a finite normalized graph fibre there. There need not be only one branch.

This says nothing about the opposite projection or the full boundary graph. Type II/III, fixed-(J,j)
normalized component variation, zero-degree and wholly Type III pushouts, nonreduced gluing, regular
prescribed actions, prescribed effective-root realization and unibranching remain open. Full A7 and
#671 retain their separate obligations. Proposed alternative smoothing and two-component models are
not interchanged with this fixed-node family.

Validation: `computations/reports/650-extra-node-family-verification.md`; both exact singularity
scripts and transcripts pass identically. No full suite/render or CI result is claimed. The source
check fails on six pre-existing PTVV11 lines elsewhere and names nothing in this proof.
