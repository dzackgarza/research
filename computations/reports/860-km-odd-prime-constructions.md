# research#860 — Knoetzele–Moeller's prime-to-`p` classification, checked construction by construction, and the exact obstruction at the Coble discriminant form

Evidence: `computations/reports/coble_860-km-odd-prime-forms.py` with its run
`computations/reports/coble_860-km-odd-prime-forms-run.txt` (Sage 10.8, 12.6 s
wall, 137 assertions, exit 0, stderr empty). Source read in the supplied full
text `tmp/sources/knoetzele-moeller-2611.34787.html` (arXiv:2611.34787v1):
Definition 2.1, Definition 2.9, Notation 2.25, Example 2.26, Definition 4.1,
the companion matrix displayed after Lemma 4.13, Definition 4.18 and Lemma
4.19, Theorem 4.29, Remark 4.30, Example 4.31, Construction 4.32, Example
4.33, and Lemma A.6.

## What was asked and what this does

Reproduce Examples 4.31 and 4.33 exactly, implement the canonical Hensel lifts
and the eigenspace/primary invariants of Theorem 4.29, and transport the
examples into the target discriminant form preserving the quadratic refinement
rather than only the polar form — without enumerating the whole orthogonal
group and without inferring integral lifting from discriminant conjugacy.

The decisive result of this trial is that **no such transport exists**, and the
obstruction is at the level of the underlying abelian groups, before any form
is involved. `writing/coble/lattices-and-moduli/integral-line-and-plane-lifting.md`
records `T_Co = B(2)` for `B = I_{2,9}`, so `T_Co = <2> + U(2) + E_8(2)`, and
`prop:coble-discriminant-group` records `A_{T_Co} ~ (Z/2)^11` even and
2-elementary. The script rebuilds that form from the Gram matrix and verifies:
`|A_{T_Co}| = 2^11`, `2 G^{-1}` integral, `q` valued in `(1/4)Z/Z`, exponent 2,
`lambda_q` regular, `q(k) = 1/4`, `b(k,k) = 1/2`, `b(x,x) = b(x,k)` for every
class (so every isometry fixes `k`), `A^0 = k^perp` of order 1024 with 528
classes of value 0 and 496 of value `1/2`, hence Arf invariant 0 and
`O(A^0,q) = O^+(10,2)` with `|O^+(10,2)| = 46 998 591 897 600` by the order
formula, not by enumeration.

Theorem 4.29 needs an Artinian local ring with finite residue field of **odd**
characteristic and Construction 4.32 an **odd-order** discriminant form. The
3- and 7-primary forms of Examples 4.31 and 4.33 satisfy those hypotheses; the
Coble form does not, and cannot: an isometry into `A_{T_Co}` is injective, the
group has exponent 2, so its only class of odd order is 0, and
`gcd(|(3)^{-4}(7^2)^{+2}|, |A_{T_Co}|) = gcd(3^4 7^4, 2^11) = 1`. The only
odd-primary quadratic subspace of `A_{T_Co}` is trivial. **Examples 4.31 and
4.33 have no nonzero refinement-preserving transport into `A_{T_Co}`, and no
Coble order-15 class comes from Construction 4.32.**

## A. Canonical Hensel lifts (Definition 4.18)

Implemented from the definition — linear Hensel lifting of the factor of
`T^{ord P_0} - 1` — and calibrated on the paper's own worked example: the
canonical Hensel lift of `T^2+3T+1` over `Z/(7^3)` is `T^2+108T+1`, which
divides `T^8-1` over `Z/(7^3)` while `T^2+3T+1` itself does not, exactly as
4.18 states. Lifts exist and reduce correctly for `p` in {3,5,7}, `l` in {1,2},
degree at most 3.

## B. Example 4.31, entry by entry

Over `F_7` the self-reciprocal irreducible quadratics are
`1+T^2`, `1+3T+T^2`, `1+4T+T^2` with orders `4, 8, 8`, as printed — verified by
enumerating all 21 monic irreducible quadratics with nonzero constant term and
filtering by `P^* = P` in the sense of Definition 4.3.

The involution trace `lambda_{E/A}(x,y) = tr_{E/A}(x sigma(y))` of Definition
4.1 in the basis `(1,t)`, with `sigma(t) = t^{-1}`, equals the three printed
matrices `[[2,0],[0,2]]`, `[[2,4],[4,2]]`, `[[2,3],[3,2]]` exactly. The
quadratic refinement `q(x) = lambda(x,x)` of 2.9 is checked to satisfy
`q(av) = a^2 q(v)` on all of `F_7^2` and to have polar form `2 lambda`, so
(isometry preserving `lambda`) and (isometry preserving `q`) coincide here, and
the script tests both.

**Printed defect (reported, not repaired).** The `C(P)` row of the table in
Example 4.31 is wrong in its first two entries. The companion matrix of the
displayed formula after 4.13 gives `C(1+T^2) = [[0,6],[1,0]]`,
`C(1+3T+T^2) = [[0,6],[1,4]]`, `C(1+4T+T^2) = [[0,6],[1,3]]`; the table prints
`[[0,6],[1,4]]`, `[[0,6],[1,3]]`, `[[0,6],[1,3]]`. Each printed entry is the
companion matrix of the *next* column's polynomial, with the third repeated.
The two wrong entries are not right under any convention: `1+T^2` does not
annihilate `[[0,6],[1,4]]`, `1+3T+T^2` does not annihilate `[[0,6],[1,3]]`,
and neither matrix is an isometry of the `lambda` printed in its own column.
The corrected companions are isometries preserving `q` exhaustively on all 49
vectors, with the exact orders 4, 8, 8.

The three models are isometric: each has Witt class `(0,-1) = Lambda` (trivial
discriminant, Arf invariant `-1`), as Lemma A.6 predicts for `rank_E M = 1`,
and an explicit isometry matrix is exhibited for each pair, carrying `q` (not
only the polar form) and verified on all 49 vectors.

## C. Example 4.33, all five rows

Each row is built as Remark 4.30 says: type I as the involution-trace module
of the canonical Hensel lift with companion action; type II as the hyperbolic
module of `A[T]/(Q)` with `C(Q)` on `U` and `(C(Q)^{-1})^t` on the dual. For
each row the script verifies: the printed polynomial is the canonical Hensel
lift of its stated reduction (`T+31 = T-18` lifts `T+3`, `T+19 = T-30` lifts
`T+5`, `T+30 = T-19` lifts `T+2`, `T+18 = T-31` lifts `T+4`, all over
`Z/49`); the reciprocal column is the reciprocal in the sense of 4.3; the
isometry preserves `q`; its order is exactly the tabulated `4, 5, 10, 3, 6`;
its characteristic polynomial is `P` or `Q Q^*`, so its minimal polynomial is
that polynomial; every nontrivial power is fixed-point free (the table is the
fixed-point-free table of Section 5); and the symbol of the resulting module,
computed from the group law of Notation 2.25, has the tabulated sign in all
five rows. No row is inconsistent.

The type II rows are the reason the sign convention has to be read off 2.25
rather than guessed: the class of `<a,b>` is `(0, -ab)` there, so the module
`<2,2>` over `Z/49` is `(7^2)^{-2}`, while the hyperbolic module is
`(7^2)^{+2}`. The table's `(7^2)^{+2}` rows use the hyperbolic module, as 4.30
prescribes, and come out `+`, as printed.

## D. Example 2.26, the decompositions

Exhaustive over the actual forms: every subspace of the 4-dimensional `F_3`
space (all 40+130+40 nonzero ones) restricted, tested for nondegeneracy, and
every orthogonal splitting into two or more pieces enumerated with
nondecreasing dimensions; for `(Z/49)^2`, every primitive vector and its
orthogonal complement.

* `(3)^{-4}` has exactly **8** orthogonal decompositions into two or more
  pieces, and they are exactly the eight printed. The text calls that list
  "the nine decompositions"; the list itself has eight, and 8 + 1 = 9 is the
  total count over the two prime parts.
* `(7^2)^{+2}` has exactly **one** decomposition, `(7^2)^{+1}(7^2)^{-1}`. The
  text says "the two decompositions" and displays one.

**Second printed defect (reported, not repaired).** The diagonal form
displayed in Example 2.26, `diag(2/3,2/3,2/3,1/3, 2/7^2, 2/7^2)`, does not
have the symbol the text attaches to it. Its 3-primary block is `(3)^{-4}`
correctly. Its 7-primary block has Witt class `(0,-1)`, i.e. the symbol
`(7^2)^{-2}`, not `(7^2)^{+2}`: its two rank-one decompositions are
`(7^2)^{+1}(7^2)^{+1}` and `(7^2)^{-1}(7^2)^{-1}`, both of which sum to
`(7^2)^{-2}` by the addition rule of 2.25, and the printed
`(7^2)^{+1}(7^2)^{-1}`, which does sum to `(7^2)^{+2}`, is not a decomposition
of that form. The symbol, the decomposition list and the Example 4.33 table
are mutually consistent; only the displayed matrix is off.

## E. The complete classification of §4.29 data on these modules, and order 15

Theorem 4.29's data are enumerated for each module — every self-reciprocal
irreducible of degree at least 2 (type I) and every reciprocal pair of
non-self-reciprocal irreducibles (type II) with their multiplicities, subject
to the rank equation and the Witt condition `[M] = [h_+] + [h_-] + sum r_i
Lambda` — then every model is built and the invariants are read back off it:
exact order, characteristic polynomial, eigenspace sizes `|ker(phi - 1)|` and
`|ker(phi + 1)|`, `phi^T Lambda phi = Lambda`, and an explicit isometry onto
the target module.

`(3)^{-4} = diag(2,2,2,1)` over `Z/3` (class `(0,-1)`), **14 classes**:
orders `1` (1), `2` (7), `4` (4), `5` (1), `10` (1). The order-5 and order-10
rows are exactly the two rows of Example 4.33; the four order-4 rows are
classes the paper's table does not list, which is consistent with that table
being a selection, not a classification.

`(7^2)^{+2} = Hyp(Z/49)` (class 0), **6 classes**: orders `1` (1), `2` (3),
`3` (1), `6` (1). The order-3 row is `{T+31 | T+19}` and the order-6 row is
`{T+30 | T+18}`, exactly the two `(7^2)^{+2}` rows of Example 4.33. That the
enumeration produces no type I row here is a nontrivial check: a degree-2
type I block has rank 2, fills the module, and has nontrivial Witt class
`Lambda`, so it cannot satisfy the Witt condition. It also reproduces the
`p = 7, d = 1` entry of the paper's own enumeration table 4.37 (`3_1 6_1`:
one pair of order 3, one of order 6).

**The complete odd-order table of the composite discriminant form
`(3)^{-4}(7^2)^{+2}`** (an odd-order class is a product of odd-order classes on
the prime parts, by Construction 4.32): order `1`, one class; order `3`, one
class; order `5`, one class; order `15`, one class. The order-15 configuration
is `Phi_5` on `(3)^{-4}` times `{T+31 | T+19}` on `(7^2)^{+2}`; the script
builds it, verifies the components have exact orders 5 and 3, verifies the
composite fixes the six basis elements of the composite group at the 15th
power and has exact order `lcm(5,3) = 15`, and verifies `q` is preserved on
both components, i.e. on
`q(x) = lambda_3(x,x)/3 + lambda_7(y,y)/49` in `Q/Z` (the coefficient change of
2.24), with `q(ng) = n^2 q(g)` checked on the generators. Order 15 arises in no
other way: `lcm` of a 3-part order in `{1,2,4,5,10}` and a 7-part order in
`{1,2,3,6}` is 15 only for `(5,3)`; there is no class of order 3 on
`(3)^{-4}` and none of order 5 on `(7^2)^{+2}`.

## F. Lifting

No integral lifting is claimed anywhere, and none is inferred from
discriminant conjugacy. What is stated is one rank obstruction: if a finite-order
isometry of `T_Co` had order `N` divisible by a prime `p`, its `(N/p)`-th
power would have order `p`, hence minimal polynomial `Phi_p` of degree `p - 1`,
which must be at most `rank T_Co = 11`; so no such isometry has order divisible
by 13, 17, 19, 23, 29 or 31. That argument decides nothing about orders 15, 5
or 3, and nothing is claimed for them.

`A_{T_Co}` does carry an order-15 isometry, and the script constructs one
explicitly and transports it: the hyperbolic block of `W = F_16` with
`W + W^*`, `q(w,lambda) = lambda(w)`, and multiplication by a root of
`X^4+X+1`, plus a fixed hyperbolic plane; a hyperbolic basis of that model and
of `A^0` are built, the isometry between them preserves `q` on all 1024
classes of `A^0`, and the transported map has order 15 and preserves
`q_{T_Co}` on all 1024 classes. Its minimal polynomial is `X^4+X+1` over
`F_2`: it is a characteristic-two construction, not a class from Construction
4.32.

## What is not done, and what remains open

* `BINARY_MODELS`, `BINARY_TABLE`, `LIFT_OBSTRUCTION` and
  `DYADIC_AND_OTHER_LIFTS` are untouched by this report. The one binary object
  here is the contrast in part F; it is one explicit class, not the table.
* The three printed defects above are recorded, not repaired, and no statement
  of the source was replaced.
* No conclusion is drawn about odd-prime examples other than the two modules
  classified, about mixed dyadic forms, about even-order actions of the
  odd-prime theory, about arbitrary-order lifts, or about integral lifting.
* Independent review of this artifact is required and has not happened.
