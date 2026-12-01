# research#860 — Knoetzele–Moeller's prime-to-`p` classification, checked construction by construction, and the exact obstruction at the Coble discriminant form

Evidence: `computations/reports/coble_860-km-odd-prime-forms.py` with its run
`computations/reports/coble_860-km-odd-prime-forms-run.txt` (Sage 10.8, 14.2 s
wall, 178 assertions, exit 0, stderr empty). Source read in the supplied full
text `tmp/sources/knoetzele-moeller-2611.34787.html` (arXiv:2611.34787v1):
Definition 2.1 and its note, Definition 2.9 with the definition of `Hyp` that
precedes Notation 2.25, Notation 2.25, Example 2.26, Definition 4.1, the
companion matrix displayed after Lemma 4.13, Definition 4.18 and Lemma 4.19,
Lemma 2.24 and the sentence after it, Theorem 4.29, Remark 4.30, Example 4.31,
Construction 4.32, Example 4.33, Lemma A.6.

This revision answers independent review `16eca4e4`
(`tmp/sources/research-860-independent-review-findings.md`). Three corrections
were required and are made below, with the exact failure or the exact
derivation recorded in each case rather than a rescaling of the previous claim.

## What was asked and what this does

Reproduce Examples 4.31 and 4.33 exactly, implement the canonical Hensel lifts
and the eigenspace/primary invariants of Theorem 4.29, and transport the
examples into the target discriminant form preserving the quadratic refinement
rather than only the polar form — without enumerating the whole orthogonal
group and without inferring integral lifting from discriminant conjugacy.

The decisive result is that **no such transport exists**, and the obstruction is
at the level of the underlying abelian groups, before any form is involved.
`writing/coble/lattices-and-moduli/integral-line-and-plane-lifting.md:7` records
`B = I_{2,9}`, `T_Co = B(2)`, so `T_Co = <2> + E_10(2)` with `E_10 = U + E_8`
and `E_8` negative definite; `writing/research-statement/ResearchStatement.md`
102–106 records `T_Co ~ <2> + E_10(2)`. The script builds that lattice as
`<2> + U(2) + E_8(2)` with the **negative-definite** Dynkin form and verifies
`|det| = 2^11`, `2G^{-1}` integral, `q` valued in `(1/4)Z/Z`, exponent 2,
`lambda_q` regular, `q(k) = 1/4`, `b(k,k) = 1/2`, `b(x,x) = b(x,k)` for every
class (so every isometry fixes `k`), and `A^0 = k^\perp` of order 1024 with 528
classes of value 0 and 496 of value `1/2`, hence Arf invariant 0 and
`O(A^0,q) = O^+(10,2)`, of order 46 998 591 897 600 by the order formula, not
by enumeration.

Theorem 4.29 needs an Artinian local ring with finite residue field of **odd**
characteristic and Construction 4.32 an action of order **coprime to the order
of the discriminant form**. The 3- and 7-primary forms of Examples 4.31 and 4.33
satisfy those hypotheses; the Coble form does not, and cannot: an isometry into
`A_{T_Co}` is injective, that group has exponent 2, so its only class of odd
order is 0, and `gcd(3^4 7^4, 2^11) = 1`. The only odd-primary quadratic
subspace of `A_{T_Co}` is trivial. **Examples 4.31 and 4.33 have no nonzero
refinement-preserving transport into `A_{T_Co}`, and no Coble order-15 class
comes from any odd-prime construction of this paper.**

## Correction 1 — the normalization by two (review 16eca4e4, item 1)

Two separate errors, both repaired, and the repaired statement is checked
against the source rather than against the previous run.

**(a) The type-II module.** The source's `Hyp`: for a free `A`-module `U` with
dual `U*`, `q_U(x + phi) = phi(x)`; in dual bases `q_U(sum a_i x_i + sum b_j
phi_j) = sum_i a_i b_i`, whose polar form has the identity off the diagonal. By
Definition 2.9 (2 a unit), the module is written with `q(v) = Lambda(v,v)` where
`Lambda = (1/2) lambda_q`, so the off-diagonal entry of `Lambda` is `1/2` — the
inverse of 2 in `A` — and **not** `1`. The previous version entered `1`, which
models `2 q_U`; that is a different quadratic module, with a different class at
every prime where 2 is a non-square, and it is a genuine error even where the
printed signs happened to survive (they survive here only because 2 is a square
in `F_7`). The script now verifies, on every vector of each type-II model, that
`Lambda(v,v)` equals `q_U(v)` of the source, and that each companion action
preserves that function (all 2401 vectors over `Z/49`, not only the matrix
identity). Type I is checked the same way against its own source form
`tr_{E/A}(x sigma(x))`.

**(b) The discriminant-form conversion.** For a regular quadratic module
`(M, qhat)` over `Z/(p^l)` the bijection of Lemma 2.24 is defined by
`qhat = kappa_{p^l}(2q)`. The script previously divided the integer
`qhat(x) = Lambda(x,x)` by `p^l`, which is off by the factor two; the review
correctly requires the factor two, but the *exact* inverse is not the integer
quotient `qhat(x)/(2p^l)`. The paper states the reason itself, in the sentence
after 2.24: `p^{2l} q(x) = 0` and `2 p^l q(x) = 0`, "so that `q(x)` is in
`(1/p^l)Z/Z` since `p` is odd". Writing `q(x) = c/p^l`, the identity
`qhat(x) = kappa(2q(x))` reads `Lambda(x,x) = 2c` in `Z/(p^l)`, hence

    q(x) = (2^{-1} Lambda(x,x) mod p^l) / p^l ,

with the halving performed in the ring. The integer quotient
`Lambda(x,x)/(2p^l)` leaves `(1/p^l)Z/Z` whenever `Lambda(x,x)` is odd and then
differs from the correct value by `1/2`; the script *prints* that failure rather
than asserting around it: it happens on **30 of the 81** classes of the
3-primary part and on **1134 of the 2401** classes of the 7-primary part. So the
required factor two is real, and the source's own containment fixes where it
goes. The script then verifies, for each primary part, that `q` takes values in
`(1/p^l)Z/Z`, that it inverts 2.24 exactly (`qhat = kappa(2q)` on every class),
that `q(nx) = n^2 q(x)`, that `q(x+y) - q(x) - q(y) = Lambda(x,y)/p^l` (all
pairs on the 3-part, all `x` against a basis on the 7-part, which extends by
bilinearity of both sides), and that `lambda_q` is regular.

The normalization is pinned to the source's **own** displayed discriminant form
in Example 2.26, `2/3, 2/3, 2/3, 1/3, 2/49, 2/49` on generators. Those entries
must be `q` and not `lambda_q`: as `q` they lie in `(1/3)Z/Z` and `(1/49)Z/Z` as
required, whereas as `lambda_q` the fourth 3-primary generator would give
`q = 1/6`, outside `(1/3)Z/Z`, so that reading is not a discriminant form at
all. Under the admissible reading `qhat = kappa(2q)` is `diag(1,1,1,2)` over
`Z/3` (symbol `(3)^{-4}`, the printed one, and explicitly isometric to the
`diag(2,2,2,1)` module used below) and `diag(4,4)` over `Z/49`.

## Correction 2 — Construction 4.32 is outside its hypotheses for orders 3 and 15 (review item 2)

`|Gamma| = 3^4 7^4`, so an action of order 3 or 15 on
`(3)^{-4}(7^2)^{+2}` is **not** coprime to `|Gamma|` and Construction 4.32 does
not apply to the composite; the script checks `gcd(N, 3^4 7^4) != 1` for both and
says so, and the earlier framing of the four-class table as a 4.32 application is
withdrawn.

What replaces it is exact and componentwise. Each primary part is a single
homocyclic form: `|Gamma^{(3)}| = 81` with `N = 5` coprime to it, and
`|Gamma^{(7)}| = 2401` with `N = 3` coprime to it, so Theorem 4.29 (and 4.32, on
that part alone) classifies the classes of those orders there. The two parts are
`Gamma[3^\infty]` and `Gamma[7^\infty]`: 3 kills all of `Gamma_3`, 3 is a unit
mod 49 and 7 a unit mod 3, so an element of `Gamma` is annihilated by a power of
3 exactly when its `Gamma_7` coordinate vanishes, and dually. Each is therefore
cut out by a power map on `Gamma` alone, hence characteristic, hence preserved by
every isometry, so `O(q) = O(q_3) x O(q_7)` and the odd-order classes of the
composite are exactly the products of odd-order classes of the primary parts,
with the primary data multiplying componentwise. The script builds the order-5
isometry on the 3-part (data `Phi_5`) and the order-3 isometry on the 7-part
(data `{T+31 | T+19}`), verifies their exact orders 5 and 3, verifies the product
fixes the six basis elements of `Gamma` at the 15th power and so has exact order
`lcm(5,3) = 15`, and verifies the eigenspaces multiply:
`|ker(phi - 1)| = |ker(phi_3 - 1)| |ker(phi_7 - 1)| = 1` and likewise for
`ker(phi + 1)`, so the fixed-point-free property and every multiplicity are the
componentwise ones.

**The complete odd-order table of `(3)^{-4}(7^2)^{+2}`** is therefore: order 1,
one class; order 3, one class; order 5, one class; order 15, one class — the
order-15 configuration being the `Phi_5` class on the 3-primary part times the
`{T+31 | T+19}` class on the 7-primary part. Order 15 arises in no other way:
the 3-part has odd orders `{1, 5}` and the 7-part `{1, 3}`.

## Correction 3 — the signature of `T_Co` (review item 3)

The script previously inserted the positive-definite `E_8`, giving a lattice of
signature `(10,1)`. The owner's `E_8` is negative definite
(`integral-line-and-plane-lifting.md:7`: "`E_10 = U + E_8` with `E_8` negative
definite"; `ResearchStatement.md`: the lattice associated to the `E_8` Dynkin
diagram). The script now uses the Dynkin form as it stands, and computes the
inertia exactly by a congruence over `Q`: `(2,9)`, from `(1,0)` for `<2>`,
`(1,1)` for `U(2)` and `(0,8)` for `2E_8(-)`, whose negative definiteness is
checked by Sylvester's criterion on the leading principal minors; the
positive-`E_8` lattice is built alongside and shown to have `(10,1)`. As the
review states, the correction touches nothing computed: `q_{T_Co}` is compared
on all 2048 classes for the two signs of `E_8` and is identical, because that
block takes values in `(1/2)Z/Z`, where `-1/2 = 1/2`. The rank obstruction is
likewise unchanged.

## Reproduced exactly

* **A.** The canonical Hensel lift of Definition 4.18, implemented from the
  definition and calibrated on the paper's own worked example: the lift of
  `T^2+3T+1` over `Z/(7^3)` is `T^2+108T+1`, which divides `T^8-1` there while
  `T^2+3T+1` does not.
* **B.** Example 4.31, entry by entry: the three self-reciprocal irreducible
  quadratics and their orders 4, 8, 8; the printed `lambda_{E/A}` matrices as
  computed from the involution trace; the companions as isometries preserving
  `q` exhaustively on `F_7^2`; the class `Lambda` of all three models, as Lemma
  A.6 predicts for `rank_E M = 1`; and explicit isometries between the three
  models carrying `q`.
* **C.** All five rows of Example 4.33, each built as Remark 4.30 prescribes,
  with the printed polynomial confirmed to be the canonical Hensel lift of its
  reduction, the reciprocal column confirmed against Definition 4.3, the exact
  orders 4, 5, 10, 3, 6, characteristic polynomials `P` and `Q Q^*`, every
  nontrivial power fixed-point free, `q` literally the source form, and the
  symbol recomputed from the group law of 2.25 matching the printed sign in all
  five rows (`-`, `-`, `-`, `+`, `+`).
* **D.** Example 2.26's decompositions, enumerated over the actual forms: the
  3-primary part has exactly **8** orthogonal decompositions into two or more
  pieces and they are the eight printed; the 7-primary hyperbolic module has
  exactly **one**, `(7^2)^{+1}(7^2)^{-1}`.
* **E.** The complete classification of the data of Theorem 4.29: **14**
  classes on `(3)^{-4}` (orders 1, 2, 4, 5, 10) and **6** on `(7^2)^{+2}`
  (orders 1, 2, 3, 6, with the order-3 row `{T+31 | T+19}` and the order-6 row
  `{T+30 | T+18}`, and no type I row — a degree-2 type I block has rank 2, fills
  the module and has class `Lambda`, so the Witt condition forbids it). Each
  model is built and its invariants read back: exact order, characteristic
  polynomial, eigenspace sizes, `phi^T Lambda phi = Lambda`, and an explicit
  isometry onto the target module.
* **F.** The Coble form and the transport obstruction, above.

## Printed defects: two, both recorded and not repaired

1. **The `C(P)` row of Example 4.31.** The first two entries are the companion
   matrices of the *next* column's polynomial: the table prints
   `[[0,6],[1,4]]`, `[[0,6],[1,3]]`, `[[0,6],[1,3]]` where the companion matrix
   of the displayed formula gives `[[0,6],[1,0]]`, `[[0,6],[1,4]]`,
   `[[0,6],[1,3]]`. The two wrong entries are not right under any convention:
   `1+T^2` does not annihilate `[[0,6],[1,4]]`, `1+3T+T^2` does not annihilate
   `[[0,6],[1,3]]`, and neither is an isometry of the `lambda` printed in its own
   column.
2. **The 7-primary sign attached to the displayed matrix of Example 2.26.**
   Under either admissible reading of that block its symbol is `(7^2)^{-2}`:
   with the entries read as `q`, `qhat = diag(4,4)`; read as `lambda_q`,
   `qhat = diag(2,2)`; both have class `(0,-1)`, i.e. `(7^2)^{-2}`, and not the
   `(7^2)^{+2}` the text attaches to it. The symbol, the printed decomposition
   list and the Example 4.33 table are mutually consistent — the hyperbolic
   module `Hyp(Z/49)` does have `(7^2)^{+2}` — so only that matrix is
   mislabelled.

**Not a defect.** The word "nine decompositions" in Example 2.26 reads as the
total over the two prime parts, `8 + 1 = 9`, and the review is right that this
is a possible reading; the enumeration confirms the list itself has eight
entries and is complete, and no third source error is claimed.

## Lifting

No integral lifting is claimed, and none is inferred from discriminant
conjugacy. One rank obstruction is stated: if a finite-order isometry of `T_Co`
had order `N` divisible by a prime `p`, its `(N/p)`-th power would have order
`p`, hence minimal polynomial `Phi_p` of degree `p - 1`, at most
`rank T_Co = 11`; so no finite-order isometry of `T_Co` has order divisible by
13, 17, 19, 23, 29 or 31. That decides nothing about orders 15, 5 or 3, and
nothing is claimed for them.

`A_{T_Co}` does carry an order-15 isometry, and the script constructs and
transports one: the hyperbolic block of `W = F_16` with `q(w,lambda) =
lambda(w)` and multiplication by a root of `X^4+X+1`, plus a fixed hyperbolic
plane; hyperbolic bases of that model and of `A^0` are built, the isometry
between them preserves `q` on all 1024 classes of `A^0`, and the transported map
has order 15 and preserves `q_{T_Co}` on all 1024 classes. Its minimal
polynomial is `X^4+X+1` over `F_2`: it is a characteristic-two construction, not
a class from any odd-prime construction of the paper.

## What is not done

* `BINARY_MODELS`, `BINARY_TABLE`, `LIFT_OBSTRUCTION` and
  `DYADIC_AND_OTHER_LIFTS` are untouched by this report and remain unshortened
  obligations of #860 pending their own independent review, including the
  binary table `G = 24`, `P = 12` recorded earlier. The one binary object here
  is the contrast above: one explicit class, not the table.
* The two printed defects are recorded, not repaired; no statement of the
  source was replaced.
* No conclusion is drawn about odd-prime examples other than the two modules
  classified, about mixed dyadic forms, about even-order actions of the
  odd-prime theory, about arbitrary-order lifts, or about integral lifting.
* Independent review of this revision is still required and has not happened.
