# Independent review: the `alpha_10` root-marking claim

Swarm `smx6vgahi`, member `m2`, direction **d2 (ALPHA10 COMPATIBILITY)**.
Worktree audited: `.scratch/issue669-rectangle-correction` at `637d550c782a2c629b52314caff7c80e104f3efa`,
read-only. Nothing outside this member directory was modified. Exact checks:
`alpha10_check.py`, `alpha10_roots.py`, `alpha10_involutions.py` and their `.out` files in this directory.
Every assertion below is decided by integer or rational arithmetic, not by a recorded label.

Targets: `.ultramath/smx6mcezj/m5/generic-fibre-lift.md` §4 (lines 101--137);
`writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/comparison-of-the-arithmetic-groups.md`
`thm:diagram-roots-coordinates` (line 520 is part 4) and `thm:theta-co-coordinates`
(`the-sign-involution.md:295`); `writing/coble/heegner-report/coble-heegner-research-report/integral-affine-structures-dlt-quotients-and-stable-models.md`
`prop:cusp2-typeii-coble-root` (line 223); `writing/coble/stable-limits/ksba.md`
`def:coble-marked-root` (line 410), `rmk:coble-marked-root-scope` (line 441), `def:coble-additional-root-marking` (line 493);
`prop:coble-cover-marking` (`the-sign-involution.md:140--171`); the record
`computations/reports/coble_a13-diagram-roots-run.txt` (+ `.py`) and
`research/669-marked-cusp245-arc/checks/claim.md`.

---

## 0. Verdict in one paragraph

§4 of `generic-fibre-lift.md` is **correct** on the point it makes, and I could not find a gap in
it. In the standard marking of `thm:theta-co-coordinates`, with `I_Co = -theta_Co`,
`alpha_ex = e_0-e_1` **is** fixed and `w_9 = e_3-e_2` **is not**: `I_Co(w_9) = w'_9 = e_5-e_4`,
`(w_9 +- w'_9)^2 = -4`, and no integral combination of `w_9, w'_9` is both `I_Co`-fixed and of
square `-2`. `I_Co`-invariance of a class is intrinsic to the pair (involution, class), hence
conjugacy-invariant, so this is not an artefact of the chosen marking. The residual is exactly
what §4 says it is: the obstruction bites only against the *dictionary* that identifies the
"prescribed `alpha_10`" with the cusp-2 diagram node realised in `W`, and that dictionary is
open. What §4 does **not** license, and what no part of my computation supports, is a
nonexistence statement about arcs at cusp 245. Two defects are on the *sources* §4 leans on
rather than on §4 itself: (i) `thm:diagram-roots-coordinates`(4)'s "and fixes `w_9`" is false as
a vector statement and true only as a node-label statement, which is exactly the ambiguity the
retracted candidate exploited; (ii) the Heegner `prop:cusp2-typeii-coble-root` defines
`I_Co = w_{alpha_10} I_En`, so its "`I_Co alpha_10 = alpha_10`" is a tautology of that
definition and is **not** a statement about the K3 covering involution, which is
`I_Co = w_{e_0-e_1} I_En`. The two operators differ (`alpha10_involutions.out` §1).

---

## 1. The setting and the sign of `I_Co` (checked before accepting anything)

Model: `Lambda = U_1 + U_2 + U_3 + E8_1 + E8_2`, basis `e_0..e_21`; `U` on `(e_0,e_1)`, `(e_2,e_3)`,
`(e_4,e_5)`; the `E8` blocks with `-Cartan(E8)`, i.e. `alpha^2 = -2`, adjacent pairing `+1`
(this is forced by the writing: `the-sign-involution.md:295` says the `E8(2)` block in the
antidiagonal basis has Gram `-2 Cartan(E8)`). `Theta` is the signed permutation of
`thm:theta-co-coordinates`.

Verified (`alpha10_check.py` §1--2, all PASS):

* `Theta^2 = id`, `Theta^T G Theta = G`, `trace Theta = 0`, `det Theta = -1`.
* `I_Co := -Theta = w_alpha . I_En` with `alpha = e_0-e_1`, where `I_En = -id` on `U_1` and the
  swap `U_2 <-> U_3`, `E8_1 <-> E8_2` elsewhere, and `w_alpha(v) = v - 2(v,alpha)/(alpha,alpha) alpha`.
  So `I_Co = J_Co`: `J_Co = w_alpha I_En` (`the-sign-involution.md:295`) and
  `prop:coble-cover-marking` has the covering involution act as `I_Co^* = -theta_Co`.
* `S_Co = ker(I_Co - 1) = <e_0-e_1, e_2+e_4, e_3+e_5, e_{6+k}+e_{14+k}>` has rank 11, Gram
  `<-2> perp U(2) perp E8(2)`; `T_Co = ker(I_Co + 1) = <e_0+e_1, e_2-e_4, e_3-e_5, e_{6+k}-e_{14+k}>`
  has rank 11, Gram `<2> perp U(2) perp E8(2)`; `S_Co perp T_Co`.
* The sign is pinned independently of the matrix: `prop:coble-cover-marking` identifies the
  ramification class `alpha = [R]` with `-f^*K_S`, and `the-sign-involution.md:237` sends
  `f^*K_S |-> delta = e_0-e_1`, so the fixed curve class is `delta` in the standard marking. With
  `I_Co = +theta_Co` instead, `delta` would be anti-invariant and would not be the class of the
  fixed locus. So `I_Co = -theta_Co` is the correct sign, and `theta_Co(delta) = -delta`,
  `I_Co(delta) = delta`.

## 2. `alpha_ex` fixed, `w_9` not fixed, symmetrisation useless

`alpha10_check.py` §3--5, all PASS:

| statement | value |
|:---|:---|
| `alpha_ex^2`, `H . alpha_ex` | `-2`, `0` |
| `I_Co(alpha_ex)` | `alpha_ex` |
| `w_9^2`, `H . w_9`, `w_9 . w'_9` | `-2`, `0`, `0` |
| `I_Co(w_9)` | `w'_9 = e_5-e_4` |
| `I_Co(w'_9)` | `w_9` |
| `I_Co(w_9) = w_9` or `= -w_9` | no |
| `(w_9 + w'_9)^2`, `(w_9 - w'_9)^2` | `-4`, `-4` |
| `a w_9 + b w'_9` fixed and of square `-2`, `|a|,|b| <= 6` | none |

So §4.1's display and §4.2's "neither symmetrisation is a `(-2)`-root" are exact.

**Marking-independence.** "`I_Co v = v`" is a property of the ordered pair `(I_Co, v)`, and an
isometry `g` carries `(I_Co, v)` to `(g I_Co g^{-1}, g v)`. Hence no marking change whatever can
turn a non-fixed pair into a fixed one. §4.2's version of this (equivariant isomorphisms preserve
the fixed divisor and intertwine `I_Co`) is a correct but narrower statement; the pair-invariance
argument is the sharp one and does not need the tuple's label group.

**`thm:diagram-roots-coordinates`(4) is misstated.** Line 520 says `I_Co` "carries these nineteen
roots to the nineteen roots of the same diagram in `W'` ... and fixes `w_9`". Both halves cannot be
vector statements: `I_Co(W) = W'` and `I_Co(w_9) = w'_9`, so no root of `W` is fixed. The record
settles what was computed: `coble_a13-diagram-roots-run.txt` §6 evaluates `-Theta * vecs[k]` and
compares with `Php`, the 19 roots built in the new `U_3` coordinates, printing `w_9 -> w_9`; it is
a node correspondence between two copies, not the equality `I_Co(e_3-e_2) = e_3-e_2`. All 19
square, adjacency, tree, rank and kernel-consistency checks on that table reproduce
(`alpha10_roots.out` §1, all PASS: squares `-2`, 18 bonds, all bonds `+1`, `w_9` adjacent exactly
to `w_8, w_10`, `(w_8,w_10) = 0`, rank 18, and the unique integer relation of the 19x19 Gram maps
to the zero lattice vector). One vacuous check in that record is worth flagging: its
"folded vectors lie in the sublattice fixed by the pairing" compares
`vecs[k]+vecs[sigma[k]]` with `vecs[sigma[k]]+vecs[k]`. The folded vectors `w_k + w_{18-k}` lie in
`W`, not in the `I_Co`-fixed sublattice of `Lambda`: their `I_Co`-images are
`w'_{18-k} + w'_k`. This does not affect §4, which uses only `w_9`.

## 3. Which involution: `J_Co` versus `w_{alpha_10} I_En`

Two operators named "the Coble involution" circulate, and they are different.

* (`W`-side, K3) `I_Co = -theta_Co = J_Co = w_{e_0-e_1} I_En`. Source: `thm:theta-co-coordinates`,
  `prop:coble-cover-marking`, `restricted-stabilizers-and-normalization.md:163`
  ("the covering involution is the composite `w_alpha I_En` ... `I_Co = -theta_Co`").
* (Heegner text) `I_Co := w_{alpha_10} I_En`, where `alpha_10` is the cusp-2 root.
  Source: `prop:cusp2-typeii-coble-root` ("Hence the composite `I_Co = w_{alpha_10}I_{En}` fixes
  `alpha_10`"); used as the target in `prob:cusp2-equivariant-contraction`,
  `thm:cusp2-no-regular-coble-involution`, `work/global-realization-audit.md` §4.

Exact comparison (`alpha10_involutions.out` §1): `w_{e_0-e_1} I_En != w_{w_9} I_En`; they differ
on `U_1` (`e_0 |-> -e_1` versus `e_0 |-> -e_0`), and `w_{w_9} w_{e_0-e_1}` is a product of two
disjoint reflections. They **agree** on `w_9`: both send `w_9 |-> w'_9`. Hence:

* In the Heegner text, "`I_Co alpha_10 = alpha_10`" is true **because `I_Co` was defined as the
  reflection in `alpha_10`**: `w_{alpha_10}(I_En alpha_10) = w_{alpha_10}(-alpha_10) = +alpha_10`,
  using `I_En alpha_10 = -alpha_10` from `alpha_10 in T_En` and `T_dP^{I=1} = T_En`
  ([AEGS25, Lem. 3.11]). As a statement about the actual covering involution it is empty: the
  conclusion is unchanged if `alpha_10` is replaced by any `(-2)`-vector of `T_En`.
* Even the Heegner operator does not fix the vector `w_9` in the standard marking
  (`w_{w_9} I_En (w_9) = w'_9 != w_9`), so the sentence cannot be transported into the K3
  marking at all. Where it is true, it lives in the cusp/folded lattice `bar T_En`, not in `Lambda`.
* `alpha_10` is a diagram node **and** a vector: `thm:diagram-roots-coordinates`(3) gives it a
  lattice vector `w_9 = e_3-e_2`, and `prop:cusp2-typeii-coble-root` uses it as a `(-2)`-vector of
  `bar T_En`. The conflation is exactly that "fixed node" (a statement about the diagram
  automorphism `J: alpha_k |-> alpha_{20-k}`, which has the single fixed label `10`) is read as
  "fixed vector". This is the precise location of the retracted candidate's error.
* In the standard marking `Lambda` is not a direct sum of `I_Co`-eigenspaces refined by the cusp
  diagram: `I_Co(W) = W'`, `W cap W' = E8_1 + E8_2`, and `I_Co` exchanges `E8_1` with `E8_2`. So
  the cusp-diagram local system (fibre `W`, rank 18) is **not** `I_Co`-stable, and an "`I_Co`-action
  on the cusp local system" exists only after the folding/quotient — another instance of the same
  missing dictionary.

## 4. The logarithm: can a `T_Co`-valued `N` be evaluated at `alpha_10`?

No. `alpha10_check.py` §5 and `alpha10_involutions.py` §3--4:

* `rk T_Co = 11`, and `w_9 !in T_Co` (`theta_Co(w_9) != w_9`, and `w_9 !in S_Co` either).
* `w_9` is **not** orthogonal to `T_Co`: `w_9 . (e_2-e_4) = +1`, `w_9 . (e_3-e_5) = -1`,
  `w_9 . (e_0+e_1) = 0`, `w_9 . (e_{6+k}-e_{14+k}) = 0`. Since `T_Co^{perp} = S_Co`
  (both primitive of rank 11 and `S_Co perp T_Co`), this is the same fact as `w_9 !in S_Co`.
* The `S_Co`- and `T_Co`-components of `w_9` are `(w_9 +- w'_9)/2`, half-integral, so
  `w_9 !in S_Co + T_Co`; its class in `Lambda/(S_Co+T_Co) = (Z/2)^11` is nonzero. `w_9` is a
  gluing vector, not a section of either isotypic component of the local system.
* Therefore `N alpha_10` has no intrinsic meaning for `N in End(T_Co)` (the anti-invariant local
  system of `def:coble-additional-root-marking` has fibre `T_Co`). The displayed formula
  `Nx = (x.lambda) delta - (x.delta) lambda` can only be applied by extending `N` to `Lambda`, and
  then `N alpha_10 = 0` follows from `lambda . alpha_10 = delta . alpha_10 = 0` — which is also
  true for every scalar multiple of `N`, so it carries no marking information (as
  `research/669-marked-cusp245-arc/work/singular-arc-scope.md:30` already records).
* A further, sharper obstruction. If `I_Co` is a flat automorphism of the local system and
  `T = exp N` is unipotent monodromy, then `[N, I_Co] = 0` is necessary. For the candidate's
  displayed cusp vector `lambda` (`claim.md`, Theorem A(1)), transported into the standard marking
  by a diagram isomorphism carrying its node `10` to `w_9` (verified to be a tree isomorphism,
  `alpha10_roots.out` §3; so `alpha_10 |-> w_9`), I get
  `lambda = 2e_2 + 2e_3 - 4e_6 - 5e_7 - 7e_8 - 10e_9 - 8e_10 - 6e_11 - 4e_12 - 2e_13 - 4e_14 - 5e_15
  - 7e_16 - 10e_17 - 8e_18 - 6e_19 - 4e_20 - 2e_21`, with `lambda^2 = 0`,
  `lambda . alpha_i = ell_i = (0,1,0^7,0,0^7,1,0)` exactly as `claim.md` prints, `lambda . w_9 = 0`,
  and `I_Co(lambda) - lambda = -2e_2 - 2e_3 + 2e_4 + 2e_5 != 0`, so `lambda` is not an `I_Co`-eigenvector.
  The set of `delta` with `[N_delta, I_Co] = 0` for this `lambda` is then one-dimensional and
  equals `Q lambda`, i.e. `N = 0` (`alpha10_involutions.out` §4). So the displayed `N` does not
  commute with `I_Co`: it cannot be the logarithm of monodromy of a local system on which `I_Co`
  acts. (The displayed `N` is in `so(Lambda)` and `N^2 = 0` exactly when `lambda . delta = 0`; both
  checked. `claim.md`'s "the covering involution is central on this local system, so `N` commutes
  with its prescribed labeled action" is therefore not verified by its data.)

**What a genuine marked `alpha_10` would have to satisfy.** `N in End(T_Co)` integral,
`N in so(T_Co)`, `N^2 = 0` (Type II), `N(F^p) subset F^{p-1}` for the Hodge filtration,
`[N, I_Co] = 0` (automatic once `T = exp N` and `I_Co` are both flat);
`alpha in T_Co` (or `S_Co`) integral, `alpha^2 = -2`, `N alpha = 0`;
`(exp N - 1) alpha in I` and `alpha in I^{perp}` if it is an additional root in the sense of
`def:coble-additional-root-marking`; if it is the fixed curve class, `alpha in S_Co`,
`H . alpha = 0`, `alpha` effective; and in either case `alpha` must be the actual specialization
(fixed component or vanishing cycle), not only a lattice class of the right square. In the
standard marking, the tuple's fixed class is `alpha_ex = e_0-e_1 in S_Co`
(`prop:coble-cover-marking`, `prop:tuple-of-the-construction`(2): `alpha = [D_g]` is fixed by
**both** involutions, `alpha^2 = -2`, `H . alpha = 0`, and for one node the divisorial fixed locus
of `iota_Co` is exactly `D`). `rmk:coble-marked-root-scope` says the same from the other side: the
node class lies on `Z delta` while `T_Co = delta^{perp}`, and "no additional root with a lift in
`T_Co` is this node class". `w_9` is in neither lattice, so the candidate's `alpha_10` cannot be
either kind of marked class in this marking.

## 5. Is this a counterexample to the retracted candidate, or only a missing condition?

Both, but the two halves must be kept apart.

**Exact refutation (a counterexample to the conjunction, not to the arc).** `claim.md` item 2 and
item 4 assert, of the same object on the same family, (a) `E^*` is the actual fixed `(-2)`-curve of
the regular covering involution on every punctured fibre, (b) its marked transported class is
`alpha_10`, and (c) `I_Co alpha_10 = alpha_10`. In the standard coordinate dictionary in which
`alpha_10 = w_9`, (a) forces the class to be `I_Co`-fixed, (c) says `w_9` is `I_Co`-fixed, and (b)
identifies them; but `I_Co(w_9) = w'_9 != w_9`. So (a), (b), (c) with `alpha_10 = w_9` are
inconsistent. Nothing in this uses `N`, contact order, or any other retracted ingredient, and no
marking change can repair it, because `I_Co`-invariance is intrinsic.

**Not a nonexistence theorem.** The refutation is conditional on the dictionary
`alpha_10 = w_9`. If the candidate intends `alpha_10` to denote the class of the fixed curve
itself, then (a), (b), (c) are consistent — the class is `alpha_ex = e_0-e_1` — but the assertion
is no longer about the cusp-2 diagram node, which is the whole point of "root-retaining". The
identification of a cusp-diagram node with the actual fixed class is precisely the open
curve-level dictionary (`prob:cusp2-primed-marking-dictionary`; `prob:cusp2-245-stable-conductor-comparison`;
`prop:cusp2-typeii-coble-root` itself rests on the "modulo (3.3)" reading and on
`prob:cusp2-primed-marking-dictionary` for curve-level content). A dictionary that makes the
candidate's sentence true must send the node to an `I_Co`-invariant class, hence **not** to `w_9`
or `w'_9`; the label `alpha_10` would then name a different vector, and the cusp arithmetic
(`lambda . alpha_10 = ell_10 = 0`, `(alpha_10, alpha_9) = 1`, ...) would have to be redone for
that vector. What is false unconditionally is only the *identification*; what remains open is the
transport. This is a missing compatibility condition, not an obstruction to arcs at 245.

**Refinement of §4.2.** Its conclusion does not need the specific name `alpha_ex = e_0-e_1`: it
needs only that the class of the fixed divisor is `I_Co`-invariant, which holds for any involution
and any pointwise-fixed divisor. The identification `[D] = e_0-e_1` is the marking of
`prop:coble-cover-marking`, which is the unnodal model, and it is not transported to the one-node
tuple for free (see the located discrepancy below). The argument of §4.2 survives either way,
because `w_9` is not `I_Co`-invariant under any choice.

**Residuals (exact).**
1. `thm:diagram-roots-coordinates`(4), line 520 of `comparison-of-the-arithmetic-groups.md`:
   replace "and fixes `w_9`" by "and sends the node labelled `9` in `W` to the node labelled `9`
   in `W'`, i.e. `I_Co(w_9) = w'_9`". As printed it is false as a vector statement and is the
   sentence the retracted candidate used.
2. `prop:cusp2-typeii-coble-root`: `I_Co := w_{alpha_10} I_En` must not be identified with the
   covering involution `-theta_Co = w_{e_0-e_1} I_En`; the proposition's "`I_Co` fixes `alpha_10`"
   is a tautology of its own definition. State in which lattice `alpha_10` lies (`bar T_En`) and
   that the equality to the K3 class is not asserted.
3. `coble_a13-diagram-roots-run.txt` §7: the "folded vectors lie in the sublattice fixed by the
   pairing" check is vacuous; the folded vectors are not `I_Co`-fixed in `Lambda`.
4. `claim.md` items 2 and 4: the `alpha_10` sentence must be withdrawn or restated with an
   exhibited marking and dictionary; and `claim.md`'s `N` does not commute with `I_Co` in the
   standard marking (see §4 above), so the sentence "the covering involution is central on this
   local system" needs its own hypothesis.

**Secondary, located outside §4 (for Direction 1, not used above).** At the one-node member the
writing's two displayed del Pezzo slots disagree:
`thm:chain-matrices`(1) has `S_dP = ker(I_dP - id) = Delta(U_2,U_3) ~ U(2)` of rank 2
(`comparison-of-the-arithmetic-groups.md:554`), while `prop:tuple-of-the-construction`(5) proves
`rank S_dP = k+2`, i.e. rank 3 at `k = 1`
(`the-one-node-direct-projective-construction.md:47`). The two agree only at `k = 0`. Since
conjugacy preserves the rank of an invariant lattice, the one-node tuple's `iota_dP` is not
conjugate to `[AEGS25, Def. 2.3]`'s `I_dP`, so the label transport `prop:tuple-of-the-construction`
performs for the del Pezzo slot at `k = 1` is not established. This does not affect the `I_Co`-side
statements used in §4 (`rank S_Co = k+10 = 11` agrees with the standard `S_Co`), but it is a
second reason not to treat the one-node tuple as AEGS-labelled without proof.

## 6. What I did not verify

* I did not fetch [AEGS25, arXiv:2312.03638]. The identification "AEGS Figure 5's node `10` `=` the
  writing's `w_9`" therefore rests on two independent repository statements that agree:
  `thm:diagram-roots-coordinates`(4) (the diagram involution `k |-> 18-k` has the single fixed
  label `w_9`, and the folded norms are `(-4^8,-2,-4)`, matching [AEGS25, Fig. 7]'s cusp-2 node of
  norm `-2`), and the Heegner text's use of `alpha_9, alpha_10, alpha_11` as an `A_3`
  (`{w_8, w_9, w_10}` in the writing's labels). Under either of the two numberings actually used in
  the repository the central node maps to `w_9` (`alpha10_roots.out` §3: the explicit diagram
  isomorphism has `10 |-> 9`), and `claim.md`'s displayed `lambda` reproduces its displayed `ell`
  exactly, so `claim.md`'s numbering is internally the AEGS one and its `alpha_10` is `w_9`.
* I did not attempt any statement about the `D_16^+`/Type II reduction, the contact order, the
  displayed `N`, or the cusp-245 arc; §4 of the audit claims nothing about those either.
* No Lean formalisation; all checks are exact integer/rational Python (`sympy`-free).
