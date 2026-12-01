Intended comment for research#860 (not posted: the issue connector is
read-only for this session; the orchestrator posts it).

## Repair after independent review 16eca4e4: normalization by two, the primary decomposition instead of Construction 4.32, and signature (2,9)

Commit: the one carrying this file, with
`computations/reports/coble_860-km-odd-prime-forms.py` and its run
`.txt`. Sage 10.8, 14.2 s wall, 178 assertions, exit 0, stderr empty. The earlier
revision `a8beef32c1` is preserved; nothing accepted by the review was replaced,
and native run completion is not scientific acceptance.

**1. The normalization by two.** Two errors, both repaired.

(a) The type-II module entered `1` off the diagonal of `Lambda`, modelling
`2 q_U` instead of the source `Hyp`, whose quadratic map is `q_U(x + phi) =
phi(x) = sum_i x_i y_i` in dual bases; by Definition 2.9 the matrix of half the
polar form has the entry `1/2` there. That is not a harmless rescaling: it is a
different quadratic module, with a different class whenever 2 is a non-square
(the printed signs survived only because 2 is a square in `F_7`). The script now
verifies on every vector that the model's `Lambda(v,v)` is literally `q_U(v)`,
and that each companion action preserves that function (all 2401 vectors over
`Z/49`), and does the same for type I against `tr_{E/A}(x sigma(x))`.

(b) The conversion to the discriminant form divided by `p^l`; the factor two is
required. The exact inverse of Lemma 2.24 is not the integer quotient
`qhat(x)/(2p^l)` but `q(x) = (2^{-1} qhat(x) mod p^l)/p^l`, because the paper's
own sentence after 2.24 puts `q` in `(1/p^l)Z/Z`. The script records the
difference instead of glossing it: the integer quotient leaves `(1/p^l)Z/Z` on
**30 of 81** classes of the 3-primary part and **1134 of 2401** of the 7-primary
part. It then verifies for each part that `q` takes values in `(1/p^l)Z/Z`, that
it inverts 2.24 exactly (`qhat = kappa(2q)` on every class), that
`q(nx) = n^2 q(x)`, that `q(x+y) - q(x) - q(y) = Lambda(x,y)/p^l`, and that
`lambda_q` is regular. The normalization is pinned on Example 2.26's own
displayed entries, which must be `q` and not `lambda_q` — as `lambda_q` the
fourth 3-primary generator would give `q = 1/6`, outside `(1/3)Z/Z` — and under
that reading `qhat` is `diag(1,1,1,2)` over `Z/3`, symbol `(3)^{-4}` as printed,
and `diag(4,4)` over `Z/49`.

**2. Construction 4.32 is outside its hypotheses for orders 3 and 15.**
`|Gamma| = 3^4 7^4`, so neither order is coprime to it; the script checks this
and the earlier framing is withdrawn. The four-class table is proved instead
componentwise: `|Gamma^{(3)}| = 81` with `N = 5`, `|Gamma^{(7)}| = 2401` with
`N = 3`, both inside 4.29's and 4.32's hypotheses; the primary parts are
`Gamma[3^\infty]` and `Gamma[7^\infty]`, cut out by power maps on `Gamma` alone,
hence characteristic and preserved by every isometry, so
`O(q) = O(q_3) x O(q_7)` and the odd-order classes of the composite are exactly
the componentwise products with the primary data multiplying. The order-5 class
on the 3-part (`Phi_5`) times the order-3 class on the 7-part
(`{T+31 | T+19}`) has exact order `lcm(5,3) = 15`, and the eigenspaces multiply:
`|ker(phi -+ 1)| = 1`, so the class is fixed-point free. Complete odd-order
table: one class each of orders 1, 3, 5, 15.

**3. Signature.** The lattice model now uses the negative-definite `E_8` Dynkin
form of `integral-line-and-plane-lifting.md:7` and
`ResearchStatement.md:102-106`, and the inertia is computed exactly by a
congruence over `Q`: `(2,9)`; the positive-`E_8` lattice, which the previous
revision built, is constructed alongside and shown to be `(10,1)`. As the review
expected, nothing computed changes: `q_{T_Co}` is identical on all 2048 classes
for the two signs of `E_8`, and the rank obstruction is untouched.

**Source defects: two, not three.** The companion-matrix row of Example 4.31
(two entries are the next column's companion, and are neither annihilated by
their own polynomial nor isometries of their own printed `lambda`), and the
7-primary sign of Example 2.26's displayed matrix: under either admissible
reading its symbol is `(7^2)^{-2}`, not `(7^2)^{+2}`, while the hyperbolic module
used by Example 4.33 really is `(7^2)^{+2}`. The word "nine decompositions" is
accepted as the total `8 + 1 = 9` and is **not** counted as a defect.

**Surviving results**, unchanged by this revision: canonical Hensel lifting;
Example 4.31's forms, orders and inter-model isometries; the five Example 4.33
rows with their exact orders, characteristic polynomials and signs; the 14- and
6-class classifications; the four composite odd orders; the defect list; the
zero-homomorphism obstruction (an isometry into `A_{T_Co}` is injective and that
group has exponent 2, so no nonzero refinement-preserving Coble transport
exists, regardless of normalization); the rank obstruction `p - 1 > 11`; and the
characteristic-two order-15 contrast on `A^0`.

**Still open.** `BINARY_MODELS`, `BINARY_TABLE`, `LIFT_OBSTRUCTION` and
`DYADIC_AND_OTHER_LIFTS` remain unshortened original obligations of #860 pending
their own independent review, including the binary table `G = 24`, `P = 12`.
No lifting claim is made for any surviving class. Independent review of this
revision is required and has not happened.
