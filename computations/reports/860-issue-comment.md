Intended comment for research#860 (not posted: the issue connector is
read-only for this session; the orchestrator posts it).

## Odd-prime trial: Examples 4.31 and 4.33 reproduced exactly, three printed defects recorded, and the transport into the Coble discriminant form is obstructed at the level of the groups

Commit: the one carrying `computations/reports/coble_860-km-odd-prime-forms.py`,
its run `.txt`, and `computations/reports/860-km-odd-prime-constructions.md`.
Sage 10.8, 12.6 s wall, 137 assertions, exit 0.

**The decisive result.** `A_{T_Co}` is 2-primary. From `T_Co = B(2)`,
`B = I_{2,9}`, i.e. `T_Co = <2> + U(2) + E_8(2)`, the script rebuilds the form
from the Gram matrix and verifies `|A_{T_Co}| = 2^11`, `2 G^{-1}` integral,
`q` valued in `(1/4)Z/Z`, exponent 2, `lambda_q` regular, `q(k) = 1/4`,
`b(k,k) = 1/2`, `b(x,x) = b(x,k)` for every class (so every isometry fixes
`k`), and `A^0 = k^\perp` of order 1024 with 528 zeros and 496 classes of value
`1/2`, so Arf invariant 0 and `O(A^0,q) = O^+(10,2)`, of order
46 998 591 897 600 by the standard formula. Theorem 4.29 needs odd residue
characteristic and Construction 4.32 an odd-order discriminant form. An
isometry into `A_{T_Co}` is injective, the group has exponent 2, and
`gcd(3^4 7^4, 2^11) = 1`: the only odd-primary quadratic subspace of
`A_{T_Co}` is trivial. Examples 4.31 and 4.33 therefore have **no** nonzero
refinement-preserving transport into `A_{T_Co}`, and no Coble order-15 class
comes from Construction 4.32. This is the exact incompatibility the trial was
to test, and it is reported, not worked around.

**Reproduced exactly.** The canonical Hensel lift of 4.18, calibrated on the
paper's own `T^2+108T+1` over `Z/(7^3)`. All of Example 4.31: the three
self-reciprocal quadratics, their orders `4, 8, 8`, the printed
`lambda_{E/A}` matrices, the companion actions as isometries preserving `q`
exhaustively, and explicit isometries between the three models carrying `q`.
All five rows of Example 4.33, each built as Remark 4.30 prescribes, with the
printed polynomial verified to be the canonical Hensel lift of its reduction,
exact orders `4, 5, 10, 3, 6`, characteristic polynomials `P` and `Q Q^*`,
every nontrivial power fixed-point free, and the symbol recomputed from the
group law of 2.25 matching the printed sign in all five rows. Example 2.26's
decompositions enumerated over the actual forms.

**Three printed defects, recorded and not repaired.**

1. Example 4.31's `C(P)` row: the first two entries are the companion matrices
   of the next column's polynomial. `1+T^2` does not annihilate the printed
   `[[0,6],[1,4]]`, `1+3T+T^2` does not annihilate `[[0,6],[1,3]]`, and
   neither matrix is an isometry of the `lambda` printed in its own column. The
   correct companions are `[[0,6],[1,0]]`, `[[0,6],[1,4]]`, `[[0,6],[1,3]]`.
2. Example 2.26: the list of decompositions of `(3)^{-4}` has eight entries
   and the text calls it "the nine decompositions"; 8 + 1 = 9 is the total over
   the two prime parts. And `(7^2)^{+2}` has exactly one rank-one
   decomposition, `(7^2)^{+1}(7^2)^{-1}`, where the text says "the two
   decompositions".
3. Example 2.26: the displayed diagonal form `diag(2/3,2/3,2/3,1/3, 2/7^2,
   2/7^2)` has 7-primary symbol `(7^2)^{-2}`, not `(7^2)^{+2}` — its two
   rank-one decompositions are `{+,+}` and `{-,-}`, and the printed `{+,-}` is
   not one of them. The symbol, the decomposition list and the Example 4.33
   table are mutually consistent; only that matrix is off.

**Complete odd-order table of `(3)^{-4}(7^2)^{+2}`**, by enumerating the data of
4.29 for each prime part (every type I and type II block with multiplicities,
rank equation and Witt condition), building every model and reading its
invariants back: `(3)^{-4}` has 14 classes of order prime to 3, of orders
`1, 2, 4, 5, 10`; `(7^2)^{+2}` has 6, of orders `1, 2, 3, 6`, with the order-3
row `{T+31|T+19}` and the order-6 row `{T+30|T+18}` — exactly the two rows of
Example 4.33 — and no type I row, forced by the Witt condition. The composite
form has exactly four classes of odd order: one of order 1, one of order 3,
one of order 5 and **one of order 15**, the `Phi_5` class times the
`{T+31|T+19}` class, with exact order 15 and `q` preserved on both components.

**Lifting.** No integral lifting is claimed. One rank obstruction is recorded:
if a finite-order isometry of `T_Co` had order `N` divisible by `p`, its
`(N/p)`-th power would have minimal polynomial `Phi_p`, of degree `p-1` at most
`rank T_Co = 11`; so no such isometry has order divisible by 13, 17, 19, 23, 29
or 31. That decides nothing about orders 15, 5
and 3, and nothing is claimed for them.

`BINARY_MODELS`, `BINARY_TABLE`, `LIFT_OBSTRUCTION` and `DYADIC_AND_OTHER_LIFTS`
are untouched. Independent review of this artifact is required and has not
happened.
