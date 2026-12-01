# research#860 — Knoetzele–Moeller's prime-to-`p` classification, checked construction by construction, and the exact obstruction at the Coble discriminant form

Two artifacts, because the two obligations are different mathematics.

* `computations/reports/coble_860-km-odd-prime-forms.py` with its run
  `computations/reports/coble_860-km-odd-prime-forms-run.txt` (Sage 10.8, 14.2 s
  wall, 187 assertions, exit 0, stderr empty). This is the accepted odd-prime
  artifact of `434a72e9ca` with exactly two assertions replaced, the two that
  independent review `84db6f38` falsified; every other assertion is unchanged,
  and the diff against `434a72e9ca` is confined to the last seventeen lines of
  its part F (see §"The two falsified assertions" below).
* `computations/reports/coble_860-binary-models.py` with its run
  `computations/reports/coble_860-binary-models-run.txt` (Sage 10.8, 6.2 s wall,
  537 assertions, exit 0, stderr empty). This is the BINARY_MODELS obligation:
  the characteristic-two models, their invariants, refinements, centralizers and
  Arf invariants, and their application to the Coble complement.

Source read in the supplied full
text `tmp/sources/knoetzele-moeller-2611.34787.html` (arXiv:2611.34787v1):
Definition 2.1 and its note, Definition 2.9 with the definition of `Hyp` that
precedes Notation 2.25, Notation 2.25, Example 2.26, Definition 4.1, the
companion matrix displayed after Lemma 4.13, Definition 4.18 and Lemma 4.19,
Lemma 2.24 and the sentence after it, Theorem 4.29, Remark 4.30, Example 4.31,
Construction 4.32, Example 4.33, Lemma A.6.

The previous revision answered independent review `16eca4e4`
(`tmp/sources/research-860-independent-review-findings.md`). Three corrections
were required there and are recorded in Corrections 1–3 below, with the exact
failure or the exact derivation in each case rather than a rescaling of the
previous claim. `ODD_PRIME_CONSTRUCTIONS` was then accepted at `434a72e9ca`,
and is not reopened here: Corrections 1–3 stand as accepted.

This revision answers independent review `84db6f38`, which accepted the
odd-prime work and falsified two assertions of this report, and it carries the
BINARY_MODELS obligation. The two falsified assertions were

* the claim that the `A^0` order-15 model of part F has minimal polynomial
  `X^4+X+1`. It does not: the model is a reciprocal-dual block with a fixed
  hyperbolic plane, so its minimal polynomial is `(X+1)(X^4+X+1)(X^4+X^3+1)`
  and its characteristic polynomial `(X+1)^2(X^4+X+1)(X^4+X^3+1)`. Both are now
  computed from the matrix, with the negative check that `X^4+X+1` does not
  annihilate it.
* the claim that a prime order `p` in the order of a finite-order isometry
  forces minimal polynomial `Phi_p`. What is forced is divisibility by `Phi_p`:
  fixed vectors allow `(X-1)Phi_p`. The conclusion — no finite-order isometry
  of `T_Co` has order divisible by 13, 17, 19, 23, 29 or 31 — is unchanged,
  and the criterion `p - 1 > 11` is now derived from the weaker hypothesis.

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
conjugacy. One rank obstruction is stated, in its corrected form (review
`84db6f38`): if a finite-order isometry `h` of `T_Co` had order `N` divisible by
a prime `p`, then `h^{N/p}` would have order exactly `p`, so its minimal
polynomial `mu` would divide `T^p - 1 = (T-1)Phi_p` over `Z`, would be neither
`1` nor `T-1`, and — `Phi_p` being irreducible over `Q` — would be `Phi_p` or
`(T-1)Phi_p`. So `mu` is **divisible by** `Phi_p`, and the extra factor `T-1` is
exactly what a nonzero fixed space allows; `deg mu` is `p-1` or `p`. Since
`deg mu <= rank T_Co = 11`, both cases force `p - 1 <= 11`, i.e. `p <= 12`: no
finite-order isometry of `T_Co` has order divisible by 13, 17, 19, 23, 29 or 31.
The set is the same as before, because `(T-1)Phi_p` has the larger degree and so
can rescue no prime that `Phi_p` alone excludes; what changed is the derivation,
which previously (and incorrectly) asserted `mu = Phi_p`. The script verifies
`T^p - 1 = (T-1)Phi_p` and the irreducibility of `Phi_p` over `Q` for every
listed prime, checks that for `p = 13` both `Phi_13` (degree 12) and
`(T-1)Phi_13` (degree 13) exceed rank 11, and checks that for `p = 11` both fit
inside it, so `p = 11` is *not* excluded by this argument. Nothing is claimed
about orders 15, 5 or 3.

`A_{T_Co}` does carry an order-15 isometry, and the script constructs and
transports one: the hyperbolic block of `W = F_16` with `q(w,lambda) =
lambda(w)` and multiplication by a root of `X^4+X+1`, plus a fixed hyperbolic
plane; hyperbolic bases of that model and of `A^0` are built, the isometry
between them preserves `q` on all 1024 classes of `A^0`, and the transported map
has order 15 and preserves `q_{T_Co}` on all 1024 classes. Its minimal
polynomial is `(X+1)(X^4+X+1)(X^4+X^3+1)` and its characteristic polynomial is
`(X+1)^2(X^4+X+1)(X^4+X^3+1)`, both computed from the matrix; `X^4+X+1` alone
does not annihilate it. It is a characteristic-two construction, not a class
from any odd-prime construction of the paper.

## The two falsified assertions, corrected

**1. The order-15 model on `A^0`.** The model of part F is a reciprocal-dual
block on `W = F_16` (multiplication by a root of `X^4+X+1` on `W`, its
transpose-inverse on the dual) plus a fixed hyperbolic plane. The block's
minimal polynomial is `(X^4+X+1)(X^4+X^3+1)`: the second factor is the minimal
polynomial of the transpose-inverse, i.e. of multiplication by `alpha^{-1}`,
whose roots are the inverses of those of `X^4+X+1`. The plane contributes one
further factor `X+1` to the minimal polynomial and `(X+1)^2` to the
characteristic polynomial. Hence

    minimal polynomial        (X+1)(X^4+X+1)(X^4+X^3+1)     of degree 9
    characteristic polynomial (X+1)^2 (X^4+X+1)(X^4+X^3+1)   of degree 10

and the script computes both from the 10x10 matrix rather than asserting them,
then checks negatively that `X^4+X+1` does not annihilate the model (and neither
does `(X^4+X+1)(X^4+X^3+1)`), which is what makes the earlier claim false
rather than merely imprecise. `X^4+X+1` is the minimal polynomial of the action
on `W` alone, one half of the block; that half is not a `g`-invariant subspace
of `A^0` all by itself, being only `B`-totally isotropic, and the block it
belongs to has dimension 8 and minimal polynomial of degree 8.

**2. The prime-order integral obstruction.** See "Lifting": the minimal
polynomial of an element of order `p` is divisible by `Phi_p`, so
`deg mu in {p-1, p}`, and `(X-1)Phi_p` is permitted exactly when there are fixed
vectors. The excluded set is unchanged.

## BINARY_MODELS: the characteristic-two classification

`computations/reports/coble_860-binary-models.py`, 537 assertions, 6.2 s. At the
prime 2 none of Theorem 4.29's machinery is available: Definition 2.9 identifies
a quadratic module with `lambda = (1/2) lambda_q`, and `2` is not a unit. The
script exhibits the failure concretely — the hyperbolic plane `Q(x,y) = xy` and
the anisotropic plane `Q(x,y) = x + y + xy` have the *same* polar form and
different `Q`, and the identity therefore preserves `B` but not `Q`. So `Q` is
carried as a function, not as a matrix, everywhere below, and every isometry is
tested on all vectors.

### The classification (proved, then checked through the models)

Let `(V,Q)` be a nondegenerate quadratic space over `F_2` with polar form `B`,
and `g` an isometry of odd order `N`.

*Since `N` is odd, `X^N - 1` is squarefree, so `g` is semisimple and
`V = (+)_f ker f(g)` over the irreducible divisors `f` of its minimal
polynomial.* For `x in V_f` and `y in V_h`, `B(gx,gy) = B(x,y)` gives
`B(f(g)x, y) = B(x, f(g^{-1})y)`; if `h != f*` then `f(g^{-1})` is invertible on
`V_h`, so `B(V_f, V_h) = 0`. Hence `V = V_1 (+)_perp (+)_perp (V_f (+) V_{f*})
(+)_perp (+)_perp V_f` over the self-reciprocal `f != X+1`; each summand is
`B`-nondegenerate, because a vector of its radical is orthogonal to all of `V`.
This is the reciprocal-primary decomposition, and it is orthogonal for `Q`
as well as for `B`.

The three block types, each constructed explicitly and each verified to be
nondegenerate with the stated invariants:

1. **fixed block.** `V_1 = ker(g-1)` with `Q_1 = Q|`, `g = id`. Its data are
   `(2s, a_1)`, dimension and Arf invariant, since binary quadratic spaces are
   classified by those two numbers.
2. **self-reciprocal block.** `f` self-reciprocal irreducible of degree
   `2d >= 2`, `E = F_2[X]/(f) = F_{2^{2d}}`, `alpha = X`, and `F = F_{2^d}` the
   fixed field of `z -> z^{2^d} =: zbar`. Self-reciprocity forces
   `alpha^{2^d} = alpha^{-1}`: inversion on the root set is `i -> i + j` on the
   exponent indices modulo `2d`, which is an involution only for
   `j = 0` (excluded: `alpha^2 = 1` gives `f = X+1`) or `j = d`. So
   `alpha alphabar = 1`, and `V_f` is free of rank `m` over `E`, with
   `g = alpha`. The model is
   `V = E^m`, `Q(x) = Tr_{F/F_2}(sum_i x_i xbar_i)`.
   Its polar form is `B(x,y) = Tr_{E/F_2}(sum_i x_i ybar_i)`, and `g` preserves
   `Q` because `alpha alphabar = 1`.
3. **dual-pair block.** `f` irreducible of degree `d` with `f != f*`,
   `F = F_2[X]/(f)`, `W = F^m`, `V = W (+) W^dual`, and

       Q(w, lam) = lam(w),   g = (T, (T^{-1})^dual),   T = mult by alpha.

   This is the hyperbolic quadratic map of Definition 2.9 read over `F_2`; `g`
   preserves `Q` because `lam(w) = (T^{-1}lam)(Tw)`. Since the two primary
   modules have coprime characteristic polynomials `f` and `f*`, a commuting
   endomorphism has no cross terms at all — verified below — so the commutant is
   `M_m(F) (+) M_m(F)`.

**Uniqueness of each block given its type and multiplicity.** A refinement of
`B` is `Q + l` for a linear functional `l`, and `l` is `g`-invariant exactly when
it vanishes on `im(g-1)`; so the `g`-invariant refinements of `B` form a torsor
for the dual of `ker(g-1)`. On a block with no fixed vector `ker(g-1) = 0` and
**the refinement is unique** — the script confirms this exactly, by exhibiting
that exactly one of the `2^n` refinements is invariant. What remains is the
polar form, and that is settled by the standard linear algebra of the two
structures: for the self-reciprocal block `B` corresponds to a Hermitian form of
rank `m`, which is unique up to isometry because Hermitian elimination
diagonalises it and the norm `E^* -> F^*` is surjective; for the dual pair `B`
is the duality pairing between the two primary modules, which is likewise
unique. Both are checked exhaustively where the enumeration is affordable: on
`E^1` and `E^2` for `d = 1` and on `E^1` for `d = 2`, *every* `g`-invariant
nondegenerate quadratic form on the underlying space is taken, and all of them
lie in a single orbit under the invertible `g`-equivariant maps, with the
orbit-stabilizer counts `1 = 3/3`, `10 = 180/18` and `3 = 15/5` matching
`|GL(m,q^2)|/|U(m,q)|` exactly.

**Centralizers.** Commuting with `g` forces preserving each `ker f(g)`, so the
centralizer is the product over the blocks:

    C_{O(V,Q)}(g) = O(V_1, Q_1) x prod_{f=f*, f != X+1} U(m_f, 2^{d_f})
                                x prod_{{f,f*}} GL(m_f, 2^{d_f}),

with `U(m,q)` the unitary group of the Hermitian form of rank `m` over
`F_{q^2}/F_q`. The script computes the commutant of each block exactly as a
matrix algebra (its dimension is `m^2 deg f` for a self-reciprocal block and
`2 m^2 deg f` for a dual pair, both verified), then counts the part preserving
`Q` by enumerating the commutant's units — not any orthogonal group — and finds
`|U(1,2)| = 3`, `|U(2,2)| = 18`, `|U(1,4)| = 5`, `|GL(1,8)| = 7` and
`|GL(1,16)| = 15`, each against the closed formula
`|U(m,q)| = q^{m(m-1)/2} prod_i (q^i - (-1)^i)`. On the dual pair every
commuting endomorphism is block diagonal and every commuting isometry has
`W^dual`-part equal to the transpose-inverse of its `W`-part, i.e. is exactly the
graph `A -> (A^{-1})^dual` of `GL(m, 2^d)`. On the self-reciprocal block the
commuting isometries are the `E`-linear maps preserving the Hermitian form, and
their scalar part is the norm-one subgroup of `E^*`, of order `2^d + 1`. Finally
the composite's commutant is the sum of the blocks' (`6 = 2 + 4` for a block of
order 3 and one of order 5) with no cross terms, which is the primary
decomposition statement at the level of the centralizer.

### The class counts, produced by the construction

Every admissible datum — a multiset of self-reciprocal blocks with
multiplicities, a multiset of reciprocal pairs with multiplicities, and the fixed
space, subject to `n = s + sum d_f m_f` and
`Arf = a_1 + sum_{f=f*} m_f mod 2` — is built as a model, transported into the
standard space of its dimension and Arf invariant by an explicit `Q`-preserving
matrix, and its invariants read back off the matrix: exact order, minimal
polynomial, multiplicity of every irreducible in the characteristic polynomial,
and the fixed space's dimension and Arf invariant. Distinct data give distinct
invariants, so the models are pairwise non-conjugate; completeness is the
semisimple decomposition above.

For every nondegenerate space of dimension at most 10 the counts are: dimension
0, 1 class; 2, 1 and 2; 4, 3 and 3; 6, 6 and 6; 8, 12 and 12; 10, 24 and 24
(plus type then minus type). In particular

* `O(A^0,q) = O^+(10,2)` has **24** classes of odd order, by exact order
  `1, 3, 5, 7, 9, 15, 17, 21, 31, 45, 51` with multiplicities
  `1, 4, 2, 1, 2, 4, 2, 2, 3, 1, 2`;
* `O(A_{E8(2)}) = O^+(8,2)` has **12**, with multiplicities
  `1, 4, 2, 1, 2, 2` for orders `1, 3, 5, 7, 9, 15`.

These agree with the totals `G = 24`, `P = 12` recorded earlier on #860, which
is a consistency check and not their source: the numbers here come from the
enumeration of admissible data and the models built for them, no finite
orthogonal group is enumerated anywhere, and no figure was entered by hand.

### The Coble complement, the full group and the block-preserving subgroup

`A_{T_Co}` is rebuilt from `T_Co = <2> + U(2) + E_8(2)` with the
negative-definite `E_8` (`|det| = 2^11`, exponent 2, `q(k) = 1/4`), and
`A^0 = k^perp` is realised as an exact binary space of dimension 10 and Arf
invariant 0, with `A_{U(2)}` a hyperbolic plane (two nonzero singular vectors,
so its isometry group is `{id, swap}`) and `A_{E8(2)}` an 8-dimensional plus
space, orthogonal to it. Then `G = O(A^0,q) = O^+(10,2)` and
`P = O(A_{U(2)}) x O(A_{E8(2)})`.

**Criterion.** For an odd-order `g` in `G`, the class of `g` meets `P` if and
only if `ker(g-1)` contains a hyperbolic plane.

*Necessity.* An odd-order element of `P` has odd order on `A_{U(2)}`, whose
isometry group has order 2, so it acts trivially there; hence `A_{U(2)}` is a
hyperbolic plane inside its fixed space, and a `Q`-preserving conjugacy carries
it to one inside the fixed space of the conjugate.

*Sufficiency, by construction.* For each of the classes that does meet `P`, the
script takes a hyperbolic pair `(e,f)` of `ker(g-1)`, extends it to a hyperbolic
decomposition of `A^0`, matches that decomposition onto one of `A^0` beginning
with `(e', f')` of `A_{U(2)}`, and so builds an explicit matrix `psi` with
`Q(psi x) = Q(x)` for all 1024 classes and `psi(e) = e'`, `psi(f) = f'`. The
conjugate `psi g psi^{-1}` then preserves both blocks, acts as the identity on
`A_{U(2)}` (verified), and restricts to an isometry of `A_{E8(2)}` of the same
exact order. Twelve of the 24 classes meet `P` this way; the other twelve have
fixed space zero or a 2-dimensional anisotropic plane and so meet it in no
conjugate.

**Block-class correspondence.** `id` on the plane perp `g_W` on the block, for
`g_W` running through the 12 classes of `O(A_{E8(2)})`, gives 12 pairwise
distinct classes of `G` (injectivity, by the invariants), each meeting `P` by
the plane it fixes; and the invariants of the 12 classes that meet `P` are
exactly those 12 images, with `s = s_W + 1` and `a_1 = a_1^W`, the plane
contributing a fixed point and Arf invariant 0 (surjectivity). So odd-order
`G`-classes meeting `P` correspond bijectively to odd-order
`O(A_{E8(2)})`-classes, under the same group, the same hypotheses (odd order,
nondegenerate `Q` in characteristic two) and the same transport that proves the
criterion. Within `P` the intersection of a `G`-class is one `P`-class, because
the `G`-invariants determine the block invariants and the block classification
then gives `O(A_{E8(2)})`-conjugacy.

### The order-15 configurations

The construction gives exactly four classes of order 15 in `O^+(10,2)`:

    dua(X^4+X+1) + fixed hyperbolic plane          (dim 8 + 2)
    sel(X^2+X+1) + sel(Phi_5) + fixed(4,0)         (dim 2 + 4 + 4)
    sel(X^2+X+1)^2 + sel(Phi_5) + fixed(2,1)       (dim 4 + 4 + 2)
    sel(X^2+X+1)^3 + sel(Phi_5)                    (dim 6 + 4)

the first and the third meeting `P`. These are the six configurations of the
earlier record with the two minus-type ones excluded, and the script confirms
those two directly: `dua(X^4+X+1) + fixed(2,1)` and
`sel(X^2+X+1) + dua(X^4+X+1)` have Arf invariant 1 and are classes of
`O^-(10,2)`, not of `G`. On `O^-(10,2)` the construction finds **five** order-15
configurations, not two: the record listed the two with zero fixed part, and a
nonzero fixed space does not force its Arf invariant to be 0 when the total is
odd. That is a refinement of the earlier record, and it is reported rather than
smoothed over.

## What is not done

* `BINARY_MODELS` is delivered in this revision, in the scope the owner set:
  the fixed, self-reciprocal and dual-pair models with their invariants,
  refinements, centralizers and Arf invariants; the classification of the
  odd-order classes of every nondegenerate binary space of dimension at most 10
  by construction; and the Coble full-group and block-subgroup correspondence
  with its explicit plane transport. Its independent review has not happened.
* `BINARY_TABLE`, `LIFT_OBSTRUCTION` and `DYADIC_AND_OTHER_LIFTS` remain
  unshortened obligations of #860 and are untouched here. In particular the
  order counts above are a classification of *elements*, not a published table
  with their full invariant data, they are not lifting evidence for anything,
  and no mixed dyadic or even-order statement is made.
* The two printed defects are recorded, not repaired; no statement of the
  source was replaced.
* No conclusion is drawn about odd-prime examples other than the two modules
  classified, about mixed dyadic forms, about even-order actions of the
  odd-prime theory, about arbitrary-order lifts, or about integral lifting.
* Independent review of this revision is still required and has not happened.
