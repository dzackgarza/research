# Direction 1 (GENERIC-FIBRE LIFT): independent review of
# `.ultramath/smx6mcezj/m5/generic-fibre-lift.md`

Audited at worktree `.scratch/issue669-rectangle-correction`, revision
`637d550c782a2c629b52314caff7c80e104f3efa`. Read-only outside this directory.
Sources read in that worktree: `writing/coble/lattices-and-moduli/
the-heegner-line-and-the-coble-arithmetic-group/the-one-node-direct-projective-construction.md`
(`prop:local-operators`, `prop:del-pezzo-type-on-the-resolution`,
`prop:tuple-of-the-construction`, `prop:one-node-family`,
`prop:one-node-connected`, `thm:one-node-transport`),
`writing/coble/heegner-report/coble-heegner-research-report/coble-lattice-conventions.md`
(`prop:one-node-period-image`),
`writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md`
(`def:resolved-coble-cover-tuple`, `def:geometric-monodromy`,
`prob:cover-singular-equivalence`),
`writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`
(`prop:coble-nodal-ksba-specialization`, `prop:coble-two-pair-log-volumes`,
`cor:coble-degree-two-ksba-normalization`),
`writing/coble/stable-limits/ksba.md` (`prop:coble-quarter-singularity`,
definition of `Y_con`, `prop:coble-type-ii-root-does-not-determine-pair`),
and `research/669-marked-cusp245-arc/checks/7-lifting-gap.md`, `checks/claim.md`.

Exact checks in `forward_data_check.py`, run output in
`forward_data_check.out` (27 checks, 0 failures).

---

## Verdict

**No mathematical gap in §1 (Lemma 1.1), §1.2, §1.3 or in the forward
transport of §2.1–§2.2.** The Chevalley/spreading chain is correct, the
reordering really does repair the inference error isolated in
`checks/7-lifting-gap.md`, and every source attribution I checked in §2 and §5
is accurate (including the two Stacks tags). The note's declared scope — forward
transport only, no inverse `prob:cover-singular-equivalence`/#666 equivalence —
is respected in the text.

There is exactly **one place where the note asserts more than the text proves**,
and it is the load-bearing one: the **dominance of `Φ : B → U` (§2.2, last
paragraph)**. It is not a false statement and (with three facts supplied) it is
true, but as written the note derives it from `prop:one-node-period-image`(2),
which is a statement about the *period map* of `B`, not about `Φ`. This is the
"first exact place to push on"; I state below exactly what has to be added, and
why the statement is nevertheless true.

Everything that remains genuinely open is in the note's own §6 list; I
re-derive and sharpen that list as R1–R6 below.

---

## 1. Lemma 1.1: independent statement and proof

I restate the lemma with the hypotheses the proof actually uses; the note's
statement is correct but leaves three of them implicit.

**Lemma 1.1'.** Let `f : P → U` be a dominant morphism of finite-type `C`-schemes,
`U` integral and locally Noetherian, and let `F` be a family of objects of a
specified kind, finitely presented over `P`. Then:

(i) there is a nonempty open `V ⊆ U` with `V ⊆ f(P)` set-theoretically;
(ii) if `C` is an integral `C`-curve, `φ : C ⇢ U` a rational map defined at the
generic point `η` of `C` with `φ(η) ∈ V` (in particular `φ` nonconstant), then
`P_η := P ×_U Spec K`, `K = C(C)`, is nonempty;
(iii) `P_η` has a closed point `x` with `κ(x)/K` finite, and the induced
`Spec κ(x) → P` spreads out, after deleting finitely many points of the
normalization `C'` of `C` in `κ(x)`, to `C'° → P` over `C'° → C ⇢ U`, and the
pullback of `F` spreads with it.

**Proof.** (i) `f` is of finite presentation because `C` is Noetherian and `f`
is finite type. By Stacks `00FE` (Theorem 10.29.10, *Chevalley*), `f(P)` is
constructible. Write `f(P) = ⋃ᵢ (Oᵢ ∩ Zᵢ)` with `Oᵢ` open, `Zᵢ` closed. Density
of `f(P)` gives `η_U ∈ f(P)`; for the piece containing `η_U` we have `η_U ∈ Zᵢ`,
so `Zᵢ = U` by closedness and irreducibility, and `Oᵢ ⊆ f(P)` is the required
open. (Note: `V` is *inside* `f(P)`, not merely dense in it.)

(ii) `φ(η) =: u ∈ V ⊆ f(P)`, so `P_u ≠ ∅`. Since `Spec K → C → U` factors
through `u`, `P_η = P_u ×_{κ(u)} Spec K`, and a nonempty scheme base-changed
along a field extension stays nonempty. `P_η` is finite type over `K`.

(iii) `P_η ≠ ∅` finite type over a field has a closed point `x`. By Stacks
`00FV` (Theorem 10.34.1, *Hilbert Nullstellensatz*; the final sentence "the same
is true in any finite type `k`-algebra") `κ(x)/K` is finite. Choose an affine
open `Spec A ⊂ P` around the image of `x`; the `K`-point gives `A → κ(x)`, and
`A` is a finitely generated `C`-algebra, so the images of finitely many
generators lie in `κ(x) = C(C')` (`C'` = normalization of `C` in `κ(x)`, a
finite `C`-curve by Krull–Akizuki, since `C` is a finite-type `C`-curve). Each
element of `C(C')` is regular on some nonempty open of `C'`; finitely many give
a common `C'°`. This yields `A → O(C'°)`, hence `C'° → Spec A → P`. The two
morphisms `C'° → U` (via `P` and via `C`) agree at `η`, and `U` is separated
(it is a scheme over `C`; in the application an open of the proper
`Y_con`), and `C'°` is reduced, so they agree everywhere. ∎

Checks on the tagged citations (fetched, exact): Stacks `00FE` is indeed
*Theorem 10.29.10 (Chevalley's Theorem): "Suppose that R → S is of finite
presentation. The image of a constructible subset of Spec(S) in Spec(R) is
constructible."*; Stacks `00FV` is *Theorem 10.34.1 (Hilbert Nullstellensatz)*
with the finite-type final clause the note invokes. Both citations are exact.

### 1.1 The one structural point the note does not spell out

For finite-type `Φ : B → U` with `U` Noetherian integral, "there is a nonempty
open `V ⊆ Φ(B)`" is **equivalent** to "`Φ` is dominant": one direction is
Chevalley as above, the other is that a nonempty open is dense. So §1 does not
weaken the hypothesis of the old argument; it only makes explicit that the
hypothesis is *dominance of `Φ`* and that the curve must be chosen afterwards.
Consequently **the whole repair reduces to dominance of `Φ : B → U`**, which is
therefore the single point to audit. (The note is honest about this in §5:
"prop:one-node-period-image: ... its conclusions are period fibres, an image
containing an open ... Here Chevalley plus postselection of C is what turns the
image statement into a lift.")

### 1.2 Distinguishing `C → U` and `η = Spec K(C)`

The note's Lemma 1.1 states `C → U` as a *morphism*; in the application
(§1.3, Theorem 3.1) the curve `C ⊂ Y_con` passes through the *boundary* point
`p`, so `C ⇢ U` is only a rational map defined at `η`. This is harmless — the
proof only uses the germ at `η` and conclusion (3) is a statement about `C'°` —
but the lemma as printed does not literally apply, and the note should say
"rational map defined at `η`". With that reading, `K = C(C)` and
`η = Spec K` are correct, and `P_η = P ×_U Spec K` is the fibre at the image
point `u = φ(η) ∈ U`, base-changed to `K`. Nothing else changes.

The rest of the hypotheses are satisfied in the application and I checked each:
`U` is an open of the normal proper `Y_con`, hence integral and separated;
`P = B` is a nonempty open of the projective incidence hyperplane
`H_p = {f(p) = 0}`, hence smooth, irreducible, finite type, normal, of dimension
11 (`h⁰(O(4,4))^τ = 13`, one linear condition at `p`); the family on `B` is
explicit, so finitely presented; `C` is an integral curve obtained by hyperplane
sections and normalized. No normality of `U`, no reducedness of `P`, no
separability of `K'/K`, and no properness of `P → U` is used.

---

## 2. The one place the proof is incomplete: dominance of `Φ`

Location: §2.2, the two sentences

> "Since `B` is normal and this map is dominant on the classical dense locus, it
> lifts to the normalization `Y_con`. Dominance is checked by
> `prop:one-node-period-image`(2): its period image contains a nonempty open of
> a period component, its period fibres are the two-dimensional gauge orbits,
> and the actual polarized pair/period identifications on the dense locus are
> those of `prop:coble-polarized-actual-period-loci` and
> `cor:coble-degree-two-ksba-normalization`."

`prop:one-node-period-image` (coble-lattice-conventions.md, l. 212–223) states:
(1) the fibres of `𝒫 : B → Γ_lab\D(T_Co)` are the `G`-orbits, `dim G = 2`;
(2) `im 𝒫` contains a nonempty Zariski-open subset of a component and
`rank d𝒫 = 9` on a dense open; (3) `Pic = S_Co` for very general `b`. None of
these mentions `Φ`, `U` or `Y_con`.

To get dominance of `Φ` one needs three additional facts:

* **(D1)** a dense open `U ⊂ Y_con` of actual contracted pairs (true:
  `prop:coble-polarized-actual-period-loci`, and ksba.md l. 648 uses exactly
  this);
* **(D2)** the period map on that locus is generically injective, i.e. the pair
  determines/recovers its period point (true: this is the content of the *proof*
  of `cor:coble-degree-two-ksba-normalization`, l. 639 — "the pair determines
  its period ... the finite map is generically injective" — not of its
  statement);
* **(D3)** compatibility `𝒫_U ∘ Φ = 𝒫` on a dense open, i.e. the period of the
  classifying map of the `B`-family equals the period of the K3 fibre.

(D3) is the one that is nowhere stated. It is true — for a pair in the image of
`Φ` the period is by construction the period of its own K3 canonical cover, and
this is verified pointwise in `prop:coble-nodal-ksba-specialization` ("the
polarized period quotient ... identifies this limit with the degree-2 Coble
point") — but as written the note only cites a pointwise statement, not a
statement about the classifying map over an open of `B`.

Given (D1)–(D3) the count closes exactly: `dim B = 11`, period fibres `2`, so
`dim im 𝒫 = 9 = rank T_Co − 2`; `U` has the same dimension; `Φ` is compatible
with `𝒫` and `𝒫_U` is generically injective, so `Φ(B) ⊇ U ∩ U' ∩ 𝒫_U^{-1}(im 𝒫)`
is a nonempty open of `U` and `Φ` is dominant. My independent checks confirm the
two numerical inputs: `rank S_Co = (χ(Fix)+20)/2 = 11` for `k = 1` fixed
rational curve, `rank T_Co = 11`, `dim D(T_Co) = 9 = 11 − 2`
(`forward_data_check.out`, last block).

**Status of this point:** not a false statement and not a counterexample, but
the only inference in the note that is not discharged by its citations. It
should be repaired by inserting (D3) and the dimension count. Everything after
it (Chevalley, choice of `C`, `K'`, spreading) is then correct by §1.

---

## 3. Forward one-node data: what is actually carried

I re-derived the forward transport from the primary propositions rather than
taking the note's word. All statements check out; the exact numbers are verified
in `forward_data_check.py/.out` (27/27).

`prop:one-node-family` (the-one-node-direct-projective-construction.md, l. 69)
gives over the open one-node locus `B ⊂ H_p`:

1. a flat projective `X^♯ = Spec_{Y×B}(O ⊕ O(−2,−2))`, `z² = f_b`, smooth away
   from the section `σ` over `p`; `X̂ = Bl_{σ(B)} X^♯` smooth and proper over
   `B` with K3 fibres;
2. commuting fibrewise involutions `ι_Co`, `ι_dP` fixing `σ`, lifting to `X̂`;
3. `H = π^*O_Y(1,1)`, nef and big of square 4, degree 0 on the exceptional
   curves;
4. the exceptional divisor `D`, a smooth conic bundle, `D_b² = −2`,
   `H_b·D_b = 0`, with `c₁(H)`, `[D]` flat for Gauss–Manin.

`prop:tuple-of-the-construction` gives (1) `H² = 4`, `H` fixed by both
involutions; (2) `α = [D_g]`, `α² = −2`, `H·α = 0`, fixed by both; (4) both
nonsymplectic, product symplectic; (5) `rank S_Co = k + 10`, `rank S_dP = k + 2`.
`prop:del-pezzo-type-on-the-resolution`(1) makes `ι_Co` act trivially on the
exceptional `P²`, so for `k = 1` the divisorial fixed locus of `ι_Co` is exactly
`D_b` — the note's use in §2.1 and §4.2 is correct, and the Lefschetz count
`(χ(Fix)+20)/2 = 11` agrees.

`prop:coble-quarter-singularity` (ksba.md l. 303) confirms the quotient claims
used in §2.2: `X^♯/ι_Co` has exactly one `¼(1,1)` point, its minimal resolution
`S` carries `C = ψ(E)` with `C² = −4`, `|−2K_S| = {C}`, and `μ : S → Z` is the
contraction. This is consistent with the group computation: with
`X^♯ = {z² = q} ≅ C²/{±1}` near the node and `ι_Co` lifting to `(u,v) ↦ (iu,iv)`,
the quotient is `C²/μ₄(1,1)`, i.e. `¼(1,1)`, and `ω^{[2]}` is invertible (the
canonical class corresponds to the character `2 ∈ Z/4`), which is exactly the
condition in `def:coble-contracted-polarized-family`.

The §2.2 numbers are the source's, and I verified them from the Horikawa model
independently (script): `R = π^*O(2,2)`, `R² = 16`, `g(R) = 9`;
`q^*h^♯ = H` ⇒ `(h^♯)² = 4/2 = 2`; `q^*C = 2D` ⇒ `C² = 4(−2)/2 = −4`;
`q^*\bar W = R` ⇒ `(\bar W)² = 16/2 = 8`; `\bar W·C = (R·2D)/2 = 0`; then
`μ^*\bar W = W + C/2` and `(W + C/2)² = 7 + 2 − 1 = 8`, `W² = 7`, `W·C = 2`,
matching `prop:coble-two-pair-log-volumes`. `K_{X^♯} = 0`, so
`q^*(K_Z + ε\bar W) = εR` with `R = π^*O(2,2)` ample (π finite), and finite
pullback detects ampleness. `\bar W` is ample by Nakai–Moishezon
(`\bar W² = 8 > 0`, and `\bar W·γ = ½ R·q^*γ > 0` since `O(4,4)` is ample and
`π` is finite).

Two small imprecisions, neither affecting the mathematics:

* §2.1 "hence these are genuine objects of `def:resolved-coble-cover-tuple`,
  and therefore of ... `R_2^node`". `def:resolved-coble-cover-tuple` is met
  (all four items, as checked above). `R_2^node` in `def:geometric-monodromy`
  additionally requires *the labelled conjugacy type of
  `thm:reflected-pair-integral-gluing`* and *a chosen period component*. These
  are discrete data that are constant on `B` (all one-node tuples are conjugate
  by `thm:a21-labels`), so membership is true, but it is a choice, not a
  consequence, and `B` itself carries no marking of `H²`.
* §2.1 "Markings are chosen analytically on the punctured curve". A global
  trivialization of `R²π̂_*Z` exists only if the monodromy of the punctured
  curve is trivializable; in general one gets a section of the marked period
  atlas only after an étale cover that kills the monodromy, and a *finite*
  extension of `C(C)` need not do that. As `R_2^node` does not carry markings,
  nothing in Theorem 3.1 depends on this, but the sentence should not be read as
  producing a marked family.

---

## 4. Is the forward "HSBS" data set complete?

("HSBS" is not defined in the note or in any source I could find — `rg` over the
worktree returns nothing. I read it as the forward data set that the stable-
reduction input requires: family, polarization, section/divisor, local systems,
and the classifying map.)

As a forward data set for the argument of `checks/7-lifting-gap.md`, it is
**complete and correctly qualified**:

* the family is a genuine smooth proper K3 family with the two regular
  involutions, the flat `H` of square 4, the flat exceptional divisor fixed by
  `ι_Co`, and the contraction to the `¼(1,1)` pair (`prop:one-node-family`,
  `prop:tuple-of-the-construction`, `prop:coble-quarter-singularity`);
* the integral local systems and their invariant/anti-invariant subsystems are
  honest local systems on `B` (locally, `L^ι = ker(1−ι)` is a direct summand
  because `L/L^ι` is torsion-free), `c₁(H)` and `[D]` are flat global sections,
  and the involutions commute with parallel transport;
* the quotient family `(𝒵, ε\bar 𝒲) → B` is flat, projective, with `S₂`
  reflexive log-pluricanonical sheaves commuting with base change, and yields a
  classifying map; this reproduces the construction of
  `prop:coble-nodal-ksba-specialization` over the 11-dimensional base rather
  than over a pencil, which is legitimate because every step there is either
  fibrewise or a direct-summand/flatness argument;
* the note nowhere claims the inverse comparison; §2.2 and §5 explicitly
  exclude `prob:cover-singular-equivalence` and issue #666 clan clauses 2–6.

What the data set does **not** contain, and must not be read as containing, is
everything the retracted `checks/claim.md` Theorem A needed beyond the existence
of a family: the monodromy/contact order `N`, the root marking `α₁₀`, the central
model, and the identification of the chosen boundary point with cusp 245. Those
are exactly R1, R2, R4, R5 below. In that sense the forward data are complete
for "there is an actual family over a punctured curve through `p`" and
incomplete for Theorem A.

---

## 5. Residual obligations (sharper than the note's §6)

**R1 (contact order).** `K'/K` is uncontrolled: if `t = s^m`, the logarithm of
monodromy becomes `mN`, and the finite extension can also change the local
branch at `p`. `C` can be chosen with a prescribed *jet/tangent direction* at
`p` (the conditions are open), but the monodromy invariant is not a jet
condition on the curve, so Theorem 3.1 supplies no `N`. The note says this;
it is the first genuine open item.

**R2 (root marking).** `α₁₀` is not part of the forward data; the note's §4
obstruction is Direction 2's target, and my verdict does not depend on it.

**R3 (dominance).** Imported, as in §2 above; requires (D1)–(D3). This is the
one incomplete inference.

**R4 (central model).** No modified central model, central fixed loci, branch
components or conductors; not produced by a generic lift.

**R5 (marked/labelled structure).** `R_2^node`'s labelled conjugacy type and
period component are choices; the family over `C'°` carries the tuple, not a
marking of `H²`.

**R6 (the inverse).** Everything in `prob:cover-singular-equivalence`: canonical
covers and simultaneous resolutions from a bare contracted pair, essential
images and fibres, gerbes, automorphisms, the wider ADE locus. Not used, not
claimed.

---

## 6. Spot-checks of the note's §5 source audit

* `prop:coble-type-ii-root-does-not-determine-pair` (ksba.md l. 646–666) does
  contain the same defective step the note attributes to the retracted
  candidate: "This finite-type parameter family dominates `U` by the cited
  non-unigonal construction. In particular its fibre over the generic point of
  either curve has a closed point over a finite extension of the fraction
  field." So §5's remark is accurate, and Lemma 1.1 repairs it only with the
  reordering.
* `Y_con` is defined (ksba.md l. 347) as the normalization of the reduced coarse
  KSBA closure of the contracted pairs; so the lift of `Φ` to `Y_con` and the
  Chevalley step are well posed.
* The note's §1.2 example is correct: for `U = A²`, `P = D(x)`, `f` the
  inclusion, `V = D(x) ⊆ f(P)`, while the curve `V(x)` has generic point
  `(x) ∉ D(x)` and `P_η = ∅`.

---

## 7. Bottom line

* Lemma 1.1 and its application: **correct**, with the hypotheses listed in §1.
* Forward transport §2.1–§2.2: **correct**, all cited statements verified, all
  numbers verified exactly.
* The note's scope statements (no #666 inverse, no #669 closure, no α₁₀):
  **correct and consistently maintained**.
* The single incomplete inference is the dominance of `Φ : B → U` in §2.2; the
  statement is true, the proof needs (D1)–(D3) inserted.
* No counterexample and no false claim was found in the audited part.
