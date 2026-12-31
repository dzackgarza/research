Intended comment for research#860 (not posted: the issue connector is
read-only for this session; the orchestrator posts it).

## BINARY_MODELS constructed, and the two assertions review 84db6f38 falsified are corrected

Commit: the one carrying this file, with
`computations/reports/coble_860-binary-models.py` (new, 537 assertions, 6.2 s),
its run `.txt`, the corrections to
`computations/reports/coble_860-km-odd-prime-forms.py` (187 assertions, 14.2 s),
and the updated report. `ODD_PRIME_CONSTRUCTIONS` is not reopened: the diff of
the odd-prime artifact against `434a72e9ca` is confined to the seventeen lines of
its part F that the review falsified, and every other assertion is unchanged.

**The two falsified assertions.**

1. *The order-15 model on `A^0`.* Its minimal polynomial is
   `(X+1)(X^4+X+1)(X^4+X^3+1)` and its characteristic polynomial
   `(X+1)^2(X^4+X+1)(X^4+X^3+1)` — a reciprocal-dual block contributing both
   quartics and a fixed hyperbolic plane contributing `X+1`. Both are now
   computed from the 10x10 matrix, and the script checks negatively that
   `X^4+X+1` does not annihilate the model, nor does `(X^4+X+1)(X^4+X^3+1)`.
   `X^4+X+1` is the minimal polynomial of the action on one half `W` of the
   block. That half is `g`-invariant by `g = (T, (T^{-1})^\vee)`, but it is
   totally isotropic, so it is not a nondegenerate orthogonal summand.
2. *The prime-order obstruction.* What is forced is that the minimal polynomial
   of an element of order `p` is divisible by `Phi_p`, so its degree is `p-1` or
   `p`; `(X-1)Phi_p` is permitted exactly when there are fixed vectors. With
   `deg <= rank T_Co = 11` this still gives `p - 1 <= 11`, so the excluded set is
   unchanged and the criterion is now `p - 1 > 11`. The script verifies
   `T^p - 1 = (T-1)Phi_p` over `Z`, the irreducibility of `Phi_p` over `Q`, that
   both `Phi_13` and `(T-1)Phi_13` exceed rank 11, and that both fit inside it
   for `p = 11`, which is therefore *not* excluded.

**BINARY_MODELS.** The prime-2 theory is set up from scratch, because at 2 none
of Theorem 4.29's machinery is available: Definition 2.9 identifies a quadratic
module with `lambda = (1/2) lambda_q` and 2 is not a unit. The script exhibits
the failure — the hyperbolic and anisotropic planes share a polar form and
differ in `Q`, so the identity preserves `B` but not `Q` — and carries `Q` as a
function, testing every isometry on all vectors.

*Three block models, constructed and proved.* (1) The fixed block: the
quadratic space `ker(g-1)` with `g = id`, data `(2s, a_1)`. (2) The
self-reciprocal block: `f` self-reciprocal irreducible of degree `2d >= 2`,
`E = F_2[X]/(f) = F_{2^{2d}}`, `alpha = X`, `F = F_{2^d}` the fixed field of
`z -> z^{2^d} = zbar`; self-reciprocity forces `alpha^{2^d} = alpha^{-1}`
(inversion on the root indices is `i -> i+d` mod `2d`), so the model
`V = E^m`, `Q(x) = Tr_{F/F_2}(sum x_i xbar_i)`, `g(x) = alpha x` has polar form
`Tr_{E/F_2}` and `g` preserves `Q`. (3) The dual-pair block: `f != f*` of degree
`d`, `F = F_2[X]/(f)`, `W = F^m`, `V = W (+) W^dual`,
`Q(w,lam) = lam(w)`, `g = (T,(T^{-1})^dual)` — the source hyperbolic map read
over `F_2`. Each is verified nondegenerate, `Q`-preserving on every one of the
`2^dim` vectors, of exact order `ord(f)`, with minimal polynomial `f` resp.
`f f*` and characteristic polynomial `f^m` resp. `(f f*)^m`. Fifteen block models
are built, one per primary type of dimension at most ten plus two
multiplicity-two cases.

*Quadratic refinements.* A refinement of `B` is `Q + l`, `g`-invariant exactly
when `l` vanishes on `im(g-1)`, so the invariant refinements are a torsor for the
dual of `ker(g-1)`: on a block with no fixed vector the refinement is unique.
Checked exactly — exactly one of the `2^n` refinements is invariant on every
block.

*Uniqueness of the block.* What remains is the polar form: for a self-reciprocal
block it is a Hermitian form of rank `m`, unique up to isometry since Hermitian
elimination diagonalises it and the norm `E^* -> F^*` is surjective; for a dual
pair it is the duality pairing between coprime primary modules. Both are checked
exhaustively where affordable: on `E^1`, `E^2` (`d = 1`) and `E^1` (`d = 2`)
*every* `g`-invariant nondegenerate quadratic form is taken and all lie in one
orbit under the invertible `g`-equivariant maps, with orbit-stabilizer counts
`1 = 3/3`, `10 = 180/18`, `3 = 15/5` matching `|GL(m,q^2)|/|U(m,q)|`.

*Centralizers, proved and counted.* Commuting with `g` preserves each `ker f(g)`,
so the centralizer is the product
`O(V_1,Q_1) x prod U(m_f, 2^{d_f}) x prod GL(m_f, 2^{d_f})`. The commutant of
each block is computed exactly as a matrix algebra (dimension `m^2 deg f` resp.
`2 m^2 deg f`), its isometry-preserving units are counted by enumerating the
*commutant's* units — no orthogonal group is enumerated — giving `|U(1,2)| = 3`,
`|U(2,2)| = 18`, `|U(1,4)| = 5`, `|GL(1,8)| = 7`, `|GL(1,16)| = 15` against the
closed formula. On a dual pair every commuting isometry is the graph
`A -> (A^{-1})^dual`; on a self-reciprocal block the scalars are the norm-one
subgroup of `E^*`, order `2^d + 1`; and the composite's commutant is the sum of
the blocks' with no cross terms.

*The classification, by construction.* All admissible data — multiset of
self-reciprocal blocks, multiset of reciprocal pairs, fixed space, subject to
`n = s + sum d_f m_f` and `Arf = a_1 + sum_{f=f*} m_f` — are enumerated, every
model built, transported into its standard space by an explicit `Q`-preserving
matrix, and its invariants read back off the matrix (order, minimal polynomial,
multiplicities, fixed space's dimension and Arf). Distinct data give distinct
invariants. For every nondegenerate space of dimension at most 10 the counts
come out as `1; 1,2; 3,3; 6,6; 12,12; 24,24`. In particular `O^+(10,2)` has
**24** classes of odd order with multiplicities `(1,4,2,1,2,4,2,2,3,1,2)` for
orders `(1,3,5,7,9,15,17,21,31,45,51)`, and `O^+(8,2)` has **12** with
`(1,4,2,1,2,2)`. These agree with the recorded `G = 24`, `P = 12`, but that is a
consistency check: the figures here come from the enumerated data and the models
built for them, no finite orthogonal group is enumerated, and nothing was entered
by hand.

*The Coble application.* `A_{T_Co}` is rebuilt from `T_Co = <2> + U(2) + E_8(2)`
with the negative-definite `E_8`; `A^0 = k^perp` is an exact binary space of
dimension 10 and Arf 0, `A_{U(2)}` a hyperbolic plane whose group is `{id, swap}`
and `A_{E8(2)}` an orthogonal 8-dimensional plus space, so
`G = O^+(10,2)` and `P = O(A_{U(2)}) x O(A_{E8(2)})`. Criterion: an odd-order
class of `G` meets `P` iff `ker(g-1)` contains a hyperbolic plane. Necessity: an
odd-order element of `P` acts trivially on the plane, whose isometry group has
order 2. Sufficiency is *constructed*: for each such class a hyperbolic pair of
`ker(g-1)` is extended to a hyperbolic decomposition, matched onto one of `A^0`
beginning with the `A_{U(2)}` pair, and the resulting `psi` preserves `Q` on all
1024 classes and carries the plane onto `A_{U(2)}`; the conjugate then lies in
`P`, acts as the identity on the plane, and restricts to an isometry of
`A_{E8(2)}` of the same order. Twelve classes meet `P` and twelve do not, the
latter having fixed space zero or anisotropic. The block-class correspondence is
a bijection: `id` on the plane perp `g_W` over the 12 classes of `O^+(8,2)`
gives 12 distinct `G`-classes, all meeting `P`, and their invariants are exactly
those of the 12 that do, with `s = s_W + 1` and `a_1 = a_1^W`.

*Order 15.* Exactly four classes in `O^+(10,2)`: the `X^4+X+1` dual pair with a
fixed hyperbolic plane; `Phi_3 + Phi_5` with a fixed 4-space of Arf 0; two
`Phi_3` blocks with `Phi_5` and a fixed anisotropic plane; and three `Phi_3`
blocks with `Phi_5` and no fixed part. The two minus-type configurations of the
earlier record are confirmed to have Arf 1. `O^-(10,2)` has **five** order-15
configurations here, not two: the record listed the two with zero fixed part, and
a nonzero fixed space need not have Arf 0 when the total is odd. That refines the
record and is reported rather than smoothed over.

**Still open.** `BINARY_TABLE`, `LIFT_OBSTRUCTION` and `DYADIC_AND_OTHER_LIFTS`
are untouched and unshortened; the order counts above are a classification of
elements, not a published table with full invariant data, and they are not
lifting evidence. No lifting conclusion is drawn for any class, and no mixed
dyadic or even-order statement is made. Independent review of this revision is
required and has not happened.
