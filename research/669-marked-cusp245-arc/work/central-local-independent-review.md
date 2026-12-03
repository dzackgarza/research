# Review, direction B (central/local criteria)

Scope: read-only audit of
`.ultramath/smx6mcezj/m7/central-ramification-proof.md` (cited below as **M7**) and
`.ultramath/smx6mcezj/m4/root-action-obstruction.md` (**M4**), against the worktree
`repo/.scratch/issue669-rectangle-correction` at revision
`637d550c782a2c629b52314caff7c80e104f3efa` (verified: `git rev-parse HEAD`).
No repository file was edited. My own computations: `verify_dirB.py` in this directory.

## Verdict

**No genuine mathematical error found** in the bounded claims of M7 §§1–4 (no-jump
lemma, no-new-central-ramification criterion, complete fixed SNC charts, normalized
quotient coefficients) or of M4 §§1–5 (fixed-locus jump, genus-seven deck obstruction,
null configuration, quarter-point branch statement, use of
`thm:cusp2-no-regular-coble-involution`). Every conclusion I checked is true.

Two **defects in the written arguments** (conclusions survive; see §D below for exact
locations):
1. **M7, l.311–315 and M4, l.129–131**: the sentence identifying
   `(U,V,W) = (A^2,B^2,AB)` with the *minimal resolution* and hence concluding
   “fixes `A:B` ⟹ fixes the exceptional `(-2)`-curve pointwise”. As written it is not
   a valid inference (that presentation is the Veronese/2:1 presentation of the `A1`
   cone, not `ν: V → S_0`; “the lift to `V` is multiplication by `i`” is not a
   well-defined statement). The conclusion is nevertheless true; I verified it
   independently by the blow-up computation (§C6).
2. **M7, l.91–92**, in the proof of Theorem 2.2: “Since `F∩X` has dimension one
   there, `dim F = 2`” is circular — `dim_p(F∩X) = 1` is what has to be shown. The
   repair is one line from Lemma 2.1 (`G ⊆ F∩X` ⟹ `dim_p(F∩X) ≥ 1` ⟹
   `dim F ≥ 2`, and `F ⊊ X` gives `dim F ≤ 2`). Theorem 2.2 is true.

Both are proof-presentation defects, not false mathematics; neither affects the
criterion, and neither is a residual obligation of the #669 programme.

## Checks performed (all passed)

**C1 — Lemma 2.1 (finite-order linearization; M7 l.44–76).** For `L = dφ_p`,
`L^N = id`; `h = N^{-1}Σ L^{-j}φ^j` satisfies `h∘φ = L∘h` (re-index `k=j+1` and use
`L^{-N}φ^N = id`) and `dh_p = id`; hence `F` is, in `h`-coordinates, the `(+1)`
eigenspace: smooth, `T_pF = Eig_{+1}`. Since `ι^*t = t`, `dt_p` kills the `(-1)`
eigenspace; `dt_p ≠ 0` (smooth reduced central point) then forces `dt_p|_{T_pF} ≠ 0`.
Submersion, nearby-fibre points and `dim_p(F∩X) = dim_pF − 1` follow. Correct, and the
averaging argument is legitimate in the completed local ring in char. 0.

**C2 — Theorem 2.2 (M7 l.79–99).** `Ram(q̃)` is the fixed locus of `ι` on `X̃ = X`;
a ramification curve `G` over a smooth `p ∈ X` lies in a fixed component `F` with
`p` smooth central; C1 gives `F` smooth, `t|_F` a submersion, `dim F = 2`, and fixed
curves `F_t ⊂ X_t` for `t` near `0`. On a *smooth* fibre, `ι_t^*Ω_t = −Ω_t` and
`det(dι_t)_p = −1` force eigenvalues `(1,−1)`, so no isolated fixed points and
`F_t` is a fixed curve. Conclusion correct. The one place where this could
fail (a fixed curve not coming from a fixed surface, i.e. `dim F = 1` over a smooth
point) is genuinely excluded: C1 would give `dim_p(F∩X) = 0`, contradicting
`G ⊆ F∩X`.

**C3 — Lemma 2.3 and `q̃^*D_Z = D_X` (M7 l.101–133, l.176–200).** Pointwise-fixed
component: residue `dx∧dz` of the log generator is `ι`-fixed but must be `−1`-eigen
(`Res(ι^*Θ) = ι|_C^*Res Θ`). Pointwise-fixed conductor `D = (y=0)` on a normalized
component: `ι(x,y) = (x, a(x)y+…)` gives `ι^*(u dx∧dy/y)|_{y=0} = u(x,0)dx∧dy/y`,
eigenvalue `+1`, contradicting `−1`. Both correct, so the conductor is not a
divisorial ramification locus. I re-derived `q̃^*D_Z = D_X` in all three local types
(preserved `(1,1)`; preserved `(−1,−1)`, where the `A1` component normalizes to
`q̃ = id` and the conductor `(t=0)` pulls back to `(z=0)` with multiplicity 1 and *not*
to `2(x=0)` — the `u`-axis is `{v = w = 0}`, so its preimage is `(z=0)`; exchanged
pair). No multiplicity defect.

**C4 — complete fixed charts (M7 §3).** Log eigenvalues `abc/(monomial)`:
`t=y`: `ac = −1` with `a,c ∈ {±1}` ⟹ `(−1,1)` after swapping `x,z`; `t=yz` preserved:
`bc = 1`, `a = −1` ⟹ exactly `(−1,1,1)` and `(−1,−1,−1)`; exchanged: `−a = −1` ⟹ the
swap `(x,z,y)`; `t=xyz`: all-preserved gives `+1` (symplectic), a 3-cycle gives `+1`,
and only transpositions give `−1` — verified by enumerating the six permutations and
the sign rule. By Lemma 2.1 the action is linear (hence diagonalizable, no shear
terms), and an invariant unit `u` in `t = u·yz` or `t = u·y` changes neither the log
eigenvalue nor the (non-)submersion conclusions. Quotient checks: `t=y`/`(1,1)` branch `(u=0)`;
`(−1,−1)`: `(x,z) ↦ (−x,−z)` has invariant ring `(x^2,xz,z^2)` with `uw = v^2`, an
`A1` point lying on the conductor image `z=0 ↦ (x^2,0,0)`; exchanged chart: fixed
surface `y=z` with `t = y^2` (not a submersion); triple point: `a = y+z`, `b = yz`,
`a^2 − 4b = (y−z)^2`, so the reduced branch `(a^2−4b=0)` pulls back to `2·(y=z)` and
the conductor `b=0` pulls back to the reduced conductor. Exhaustiveness of the chart
list is correct.

**C5 — coefficients (M7 §4).** `q̃^*W_0 = R_0` for `W_0 = ½q̃_*R_0` holds in both the
unramified 2-point orbit (`2m·½ = m` per point) and the ramified orbit
(`q̃^*(m/2)·2 = m`). Adding `εR_0 + εκE_0` to (4.1) and using `q̃^*C_0 = 2E_0` gives
(4.2) exactly, in `Q`; `Z̃` is normal hence `Q`-Gorenstein (quotient singularities
only), so the pullback is defined. No disjointness of `R_0` and `E_0` is needed, as
stated.

**C6 — `A1`, `E_0`, `μ_4(1,1)` (M7 §6; M4 §2, §4).** This is the check behind D1.
`dσ_p = −I` on the ambient `C^3` (verified: `σ(1+u, w, z) = (1−u+…, −w(1−4u+…),
−z(1−6u+…))`). Hence `σ` acts trivially on `P(T_p) = P^2`, and the exceptional conic
`E_0 ⊂ P^2` is fixed pointwise; in the blow-up chart `(x,w,z) = (1+u, u w_1, u z_1)`
the strict transform is `z_1^2 = a(1+u)w_1^2 + q(1+u)` and the induced action is
`u ↦ −u, w_1 ↦ w_1, z_1 ↦ z_1`, identity on `u=0`. So `ψ^*C_0 = 2E_0`,
`C_0^2 = 2E_0^2 = −4`, and contracting a `(−4)`-curve gives a `1/4(1,1)` point
(Hirzebruch–Jung `[4]`); equivalently `S_0/σ = C^2/μ_4(1,1)`, whose coarse space is
`A1`. `μ_4(1,1)` has trivial stabilizers off the origin, so its quotient has no branch
divisor in codimension one: **M4 §4 (no branch divisor through the contracted origin)
is correct.**

**C7 — `F_4` model numerics (M7 §6; M4 §§1–3).** Via sympy: reciprocity
`x^4a(1/x) = a`, `x^{12}c_t(1/x) = c_t`, `q(x^2−1) = x^{12}−1`; `c_t(1) = 24t`,
`c_t(−1) = 24`; `gcd(a,c_0) = 1`, `c_0` has a simple root at `x=1` only, and
`c_0''(1) = 12`, `a(1) = 2`, so the branch form at `p` is `2w^2 + 6(x−1)^2` (`A1`);
total-equation gradient `(0,0,0,−24)` at `p` (total space regular, `dt_p = 0`).
Fixed-point equations of `σ`: `x^2 = 1`, `w = 0`, `z = 0`, `c_t(x) = 0`: none for
`t ≠ 0`; on `E = {u=0, s^2 = a(x)}`, `σ(x,s) = (1/x, s/x^2)` gives `x = ±1`,
`s^2 = 2`: four points, of `dσ = −I` type at `u=0`, hence isolated (a fixed curve
would have eigenvalues `(1,−1)`). So M4's Proposition (four boundary points, no
divisorial component) is correct, and no finite base change can produce a relative
pointwise-`σ`-fixed divisor over the punctured base.

**C8 — intersection numbers and genus seven (M4 §1–3).** With `K_{F_4} = −2C−6F`,
`C^2 = −4`, `M = C+6F`: `M^2 = 8`, `M·C = 2`, so `H^2 = 16`, `H·E = 4`, `E^2 = −8`,
`K_{S} = π^*(K_Y+M) = −E`; `2g−2 = R·(R+K) = 16−4 = 12`, `g = 7`. Independent check:
`R_t ≅ B_t = {a w^2 + c_t = 0}` is a double cover of `P^1_x` branched at the
`12 + 4 = 16` roots of `a·c_t`, so `g = (16−2)/2 = 7`. `E_0^2 = −2`, and the strict
transform of `R_0` is `R = ν^*H − E_0` (the local equation `z` has order one at the
singular point), giving `R^2 = 14`, `R·E_0 = 2`, `K_V = ν^*K_S` (crepant), hence
`2g−2 = 14 − 4 = 10`, `g = 6`, equal to `p_a(B_0) − 1 = 7 − 1`. M4's script numbers
`(14, 2, −4, 7)` are all correct.

**C9 — M4 §3, §5 and the primary sources.** `{D : H·D = 0} = {E_0}` follows since
`ν_*D = 0` forces `D ⊆ E_0`. The absence of
`computations/reports/669-cusp245-effective-null-alternatives.md` is confirmed (it is
absent; `669-stable-conductor-null-restrictions.md` is present). M4's use of
`thm:cusp2-no-regular-coble-involution` is faithful to the stated hypothesis
`(α_10,α_9) = 1`, `α_10^2 = −2` (source: `heegner-report/.../integral-affine-
structures-dlt-quotients-and-stable-models.md`, l.238–250), and `w_{α_10}(α_9) =
α_9+α_10`, `(α_9+α_10)·α_9 = −1` is right. M4's quotation of
`prop:del-pezzo-type-on-the-resolution(1)` and `prop:one-node-family(1)-(4)`
(`.../the-one-node-direct-projective-construction.md`, l.30–86) is verbatim-accurate,
in particular `D_b^2 = −2`, `H_b·D_b = 0`, Gauss–Manin flatness, and the pointwise
fixing of `D` by `î_Co`.

**C10 — M7 §5 (AE22).** Checked against `writing/coble/papers/AE22/2el.tex`,
`lemma heegner-move-interp`, and against the official `arxiv.org/html/2208.10383v2`
page: the lemma is **Lemma 4.10**, and the proof says verbatim “the small contraction
`X → X̄` … The birational involution on `X` equaling `ι_t` on the general fiber
extends to a regular involution of `X̄`”, with `R̄_0 = R_0 ∪ E` (`(+1,+1)`) and
`R_0 = R̄_0 ⊔ E` (`(+1,−1)`). M7's reading — the involution is *not* regular on the
smooth total space, so Corollary 2.4's hypotheses fail and Lemma 4.10 is no
counterexample — is exactly the source's content. The adapted-divisor condition is
quoted correctly (“extends to `X_0` as a divisor not containing singular strata, and
the limit of any component of positive genus is nef”); M7 uses only the first clause,
which is all the coefficient formula needs. M7 §3.2's exclusion of the exchanged
chart and §3.3's exclusion of the triple-point chart are consistent with the literal
reading of that clause (the limit then contains the conductor, resp. a triple point).

## D — the two defects at exact locations

* **D1. M7 `central-ramification-proof.md` l.310–315; M4 `root-action-obstruction.md`
  l.129–131.** “write the `A1` germ in the standard smoothing presentation
  `(U,V,W)=(A^2,B^2,AB)`. The lift of ambient scalar `−1` is `(A,B)↦i(A,B)`. It fixes
  the ratio `A:B`, hence fixes the exceptional `(−2)`-curve `E_0` pointwise”
  (M4: “its lift to `V` is multiplication by `i`, so the exceptional conic is fixed
  pointwise”). `(A,B) ↦ (A^2,B^2,AB)` is a 2:1 *quotient* presentation of the `A1`
  cone, not the minimal resolution `ν: V → S_0`, and multiplication by `i` is not a
  self-map of `V`. The conclusion is true — `dσ_p = −I` kills the projectivised
  tangent action, which is C6 — but the stated argument does not establish it, and
  §6's “a new resolved central ramification divisor is explicit” is the *only*
  content of the published `F_4` sharpness example. Two false intermediate
  statements, true conclusion.
* **D2. M7 l.91–92** (proof of Theorem 2.2, first inference). Circular as written;
  one-line repair from Lemma 2.1 as in C2.

Not a defect, but a place where a naive reading goes wrong and the memo is right:
`p` is simultaneously the `A1` point of `S_0` and the node of the branch curve `R_0`.
Because `R_0 = {z = 0}` is *Cartier* with local equation `z` of order one at `p`
(`z ∉ m_p^2`), the strict transform is `R = ν^*H − E_0` (multiplicity **1**, not 2);
hence `R^2 = 14`, `R·E_0 = 2`, `K_V = ν^*K_S` (the `A1` resolution is crepant,
`E_0^2 = −2`), and `2g−2 = 14 − 4 = 10`. The “node ⇒ mult 2” reading would give
`R^2 = 8`, `R·E_0 = 4`, `g = 5`, which contradicts
`g = (16−2)/2 = 7 − 1 = 6`; M4's `(14, 2, −4, 7)` is the correct set. Also, the `F_4`
chart `u = w^{-1}, s = z/w` of M4 §2 is legitimate near the negative section
(`(x,u)` is a chart of `P(O ⊕ O(4))`, `C = {u = 0}`, transition `u = x'^4u'`), so the
`E` and `σ|_E` computations are on solid ground.

## Scope limits — no accidental overclaim

M7 §7 and M4 §6 correctly refuse: (a) any assertion about the unmodified stable
model — M7 §7.2 and M4 §2 both state that on a contracted/stable model or for a
birational action new resolved ramification can occur, and exhibit it; (b) any
assertion about a marked cusp-245 family — M7 §7.3 explicitly says no model with a
regular `w_{α_10}ι_En` has been supplied, and M4 §6 lists the remaining family,
operator, polarization, marking and smoothing obligations. M7's Corollary 2.4 is a
support statement about `Supp Ram(q̃) ⊆ Supp(F^{(2)}|_{X̃})`, not a multiplicity or
coefficient statement, and the memo says so (“This is a support statement, not a claim
that every old component retains its expected central multiplicity”, l.178–186).
M4's obstruction is a countermodel to a *specific* proposed repair, and M4 says so.
No statement in either memo proves stable-model or 245-family non-ramification.

## Residual unproved obligations (not errors)

(1) The actual marked cusp-245 modified model with a regular prescribed
`w_{α_10}ι_En` — supplied by neither memo. (2) An actual family lift carrying the
relative `σ`-fixed `(−2)`-divisor; M4 shows the displayed family cannot supply it but
does not exclude another. (3) The Wahl discrepancy/Wahl singularities at the
`A1`-quotient double points on the *un-normalized* quotient: (4.2) is stated for the
normalized pair and does not compute them (M7 §6, §7.2 say this). (4) `M7 §6`’s
“`1/4(1,1)`” is a stack/coarse-space statement about `S_0/σ`; it is not an assertion
about a KSBA-stable limit.

## Not verified

I did not re-derive the source-side `thm:coble-equivariant-one-node-boundary`
(base-change compatibility) of M4 §1 beyond reading its statement, and I did not audit
M4 §3's cited Ferrand-pushout computation on the zero-polarization end. Neither is
load-bearing for the verdict above.
