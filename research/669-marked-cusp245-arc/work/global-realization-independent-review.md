# Independent review — Direction C (global realization audit)

Reviewer: m3 (swarm smx6pvx8v). Read-only. Object of review:
`.ultramath/smx6mcezj/m8/proof.md` and `.../m8/verification.md`.
Primary sources read from the copies retained by m8 and from the assigned
worktree at revision `637d550c782a2c629b52314caff7c80e104f3efa`.

## Verdict

**No genuine mathematical gap found** in the Direction C candidate. Every
statement it cites says what it is reported to say, the argument of
Proposition 3.1 goes through, and the conditional triangulation statement
(Proposition 5.1) and its two sub-lemmas are correct. Recorded below:
(i) the hypothesis-by-hypothesis check with exact locations, (ii) three
non-mathematical imprecisions of citation/wording, (iii) residual
obligations, which the candidate itself labels as such and which are not
errors.

I do not certify full research #669, any arc, or any family-lifting claim.

## 1. The decisive source sentences (verbatim)

AEGS page numbers are the published Nagoya Math. J. 259 (2025) text,
DOI `10.1017/nmj.2025.10`; retained as `smx6mcezj/m8/aegs25-published.txt`.

1. AEGS §4.1, p. 598: "Fixing one Kulikov model X → (C,0), we get Kulikov
   models for all other degenerations with the same Picard–Lefschetz
   transform, **of the same combinatorial type** [18, Lemma 5.6],
   [3, Definition 7.14] by deforming the gluings and moduli of components."
2. AEGS §4.1, p. 599: "By [3, Theorem 8.11(5)], **(Γ(X0), R_IA) can be
   chosen to be the same for all degenerations with fixed Picard–Lefschetz
   transform**."
3. AEGS §4.1, p. 599: "In turn, the combinatorial data of (Γ(X0), R_IA)
   determines the **combinatorial type** of the KSBA stable limit of the
   degeneration (X0, εR0) by [3, Corollary 8.13]."
4. AEGS, proof of Theorem 5.9, p. 612: "it is enough to show that **the
   j-invariant of a Type II boundary point of the Baily–Borel compactification
   can be recovered from the slc stable pair (Z, εR_Z)**. The surface Z either
   has an elliptic double curve, or a P1 double curve with four distinguished
   points, which are A1-singularities on a component containing it. The
   corresponding j-invariant is that of the double cover of P1 branched over
   these 4 points."

Consequence: (2) gives *identity* of the divisor-model combinatorics
(Γ(X0), R_IA), not merely equality of deformation type; (3) with AE23 8.13
gives identity of the slc combinatorial type, whose definition is by
deformation type plus stratum combinatorics. Proposition 3.1 states exactly
what the sources grant, and no more.

## 2. AE23 v3 at the exact statements

* Theorem 8.11 (l. 1537) lists five equivalent formulations; (5): "For every
  projective class [λ], there exists some k in N for which R* extends to a
  divisor λ-family (X, R) → S_{kλ}." The closing sentence is a genuine scope
  restriction: "If t = 0, k > 1, the above equivalences hold when the
  λ-family is a well-chosen slice." It is discharged inside AE23 by
  Proposition 8.10 (the Aut0(X0)-slice) and does not weaken AEGS's use of (5).
* Definition 8.12 (l. 1558): "The slc combinatorial type is the data of:
  (1) The deformation types of the quasipolarized minimal resolutions
  (V_i, D_i, L_i) of each component, where L_i = O_{V_i}(R_i), and (2) the
  combinatorics Γ(X) of the singular strata." Item (1) is *deformation type*,
  explicitly not an isomorphism class.
* Corollary 8.13 (l. 1565): for recognizable R, "The slc combinatorial type of
  the unique stable limit (X0, εR0) depends only on the projective class [λ]
  of the monodromy invariant."
* Corollary 9.2 (not cited by m8, stronger for the point at issue): "the
  combinatorial type of the slc stable model at any point in Str_sigma is the
  same" — a semitoroidal stratum is positive-dimensional, so the source itself
  asserts combinatorial constancy over a positive-dimensional family of
  stable pairs.
* §7 of v3 (l. 958–968), also not cited by m8 and directly supportive: "two
  Kulikov models with the same λ are related by Atiyah flops and
  **topologically trivial deformations**"; "Unlike Kulikov models, which
  depend on **continuous** parameters, the λ-families depend only on
  combinatorial parameters, and thus are countable in number"; and the
  T-component of the deformation space "consists of the topologically trivial
  deformations of X0. These result from deforming the gluings of double
  curves or the moduli of anticanonical pairs (V_i, D_i)."

**Recovered-j is stronger than m8 claims, from a second source.** AET
(1903.09742v3, `m8/aet23-v3.txt`), Theorem 3.17 and proof (pp. 20–21), quoted
by AEGS as "[5, Theorem 3.17]": "for a one-parameter family of stable K3
surfaces over (C,0), the central fiber uniquely determines if the limit in the
Baily–Borel compactification is of Type II or Type III, and if it is of Type
II then **the j-invariant of the elliptic curve is uniquely determined**",
the proof recovering j from the central fibre. So the non-isomorphism step of
Proposition 3.1 rests on a published theorem stated for *K3* stable pairs, not
only on the one-sentence Enriques sketch.

**Recognizability.** AEGS supplies it: "By [4, Theorem 3.24], our chosen
divisor R, as the fixed locus of an automorphism ι_dP on a general Enriques K3
surface, is recognizable" ([4] = Alexeev–Engel–Han, Trans. AMS Ser. B 11
(2024) 144–163). Corollary 8.13 therefore applies to every fibre used.

## 3. Proposition 3.1, hypothesis by hypothesis

| step | claim | verdict |
|---|---|---|
| 1 | B^nu carries a universal family of stable K3 pairs and a finite classifying map to the Enriques compactification | ok; AEGS pp. 611–612 |
| 2 | B^nu → BB^En is surjective onto a 1-cusp | ok; B^nu → F̄ is finite surjective (birational on the dense interior), F̄ → BB proper surjective because it dominates BB by the j-recovery; both compact |
| 3 | a Type II boundary component is Γ\H with nonconstant j | ok; type II boundary components of a type IV period domain are C+ = H, stabilizer commensurable with SL2(Z), j descends and is nonconstant |
| 4 | uncountably many points of B^nu over it with distinct j | ok; the fibres are positive-dimensional and j separates |
| 5 | an arc through each point with punctured part in the interior | ok; B^nu compact, normal, interior dense, a generic curve meets the boundary properly |
| 6 | restricting the universal family gives an actual degeneration with the chosen stable limit | ok, and cleaner than m8 says: the restriction is a family of stable pairs over a curve, so the boundary fibre *is* the KSBA limit |
| 7 | countably many integral PL operators, so two limits share one | ok; monodromy of an integral local system is integral, O(L) is countable, the identification ambiguity is π1 of the interior (countable, finite CW type). Redundant here: all points lie over one 1-cusp, so λ is already common, and by AE23 §7 same λ means same combinatorial type with continuous moduli free |
| 8 | same (Γ(X0), R_IA) | ok, AEGS p. 599 sentence (2) verbatim |
| 9 | same slc combinatorial type | ok, AE23 Cor. 8.13 (and Cor. 9.2) |
| 10 | the two limits are non-isomorphic | ok; j is an isomorphism invariant of the slc pair (AEGS p. 612, AET Thm 3.17), and the finite map B^nu → F̄ cannot identify two points with different j without one stable pair carrying two j's |

Answer to the question posed to this direction: the universal family over B^nu
does produce different-j Type II stable limits with the same PL operator, and
the sources do allow identical (not merely deformation-type-equal)
(Γ(X0), R_IA) together with an identical slc combinatorial type. Proposition
3.1 is therefore not a same-IA-data overclaim: its conclusion is only that
combinatorial data does not exhaust isomorphism classes, which is what
AEGS/AE23 claim for themselves.

## 4. Proposition 5.1 (conditional equivariant triangulation)

* Barycentric step. A cell of the barycentric subdivision is a flag
  C0 ⊂ C1 ⊂ C2; a g stabilizing the flag permutes its cells, and a bijective
  order-preserving self-map of a finite chain is the identity, so g fixes
  every barycentre. Hence barycentric cells have pointwise stabilizers, and
  these are the triangles to which the per-orbit choice is applied. m8's
  "pointwise stabilizers make this well-defined" is correct only with that
  reading; applied to the original cells it would fail, cf. the square.
* Dilation. Finitely many vertex denominators, transition translations and
  affine parts of group elements; a common multiple m makes the structure and
  the action integral-affine. Compatible with base change: t = s^m multiplies
  log-monodromy by m, i.e. λ ↦ mλ (AEGS Remark 4.2; "possibly assuming
  further divisibility of λ" in the proof of Proposition 4.8, p. 604).
* Empty triangle implies |det| = 1. If a triangle has vertices 0,u,v and
  |det(u,v)| > 1, choose nonzero w = au+bv with 0 ≤ a,b < 1. If a+b ≤ 1 then
  w is in the triangle; if a+b > 1 then u+v−w = (1−a)u+(1−b)v is, with
  0 < 1−a, 1−b ≤ 1. If a = 0 or b = 0 then w lies on an edge, where every
  lattice point was inserted as a vertex. So the triangle is nonempty unless
  |det| = 1. Correct, edge cases included.
* Emptiness of the small triangles. Every lattice point of the dilated closed
  triangle is a vertex of the triangulation of that point configuration, and a
  vertex lying in a closed simplex of a simplicial complex is a vertex of it;
  so no small triangle contains a non-vertex lattice point. Adjacent triangles
  induce the same ordered subdivision of a shared edge. Correct.
* Fixed-scale square. For [0,1]^2 with (x,y) ↦ (1−x,y) the two diagonal
  triangulations are exchanged and x = 1/2 carries no lattice point. Reran
  `checks.py` (exit 0): "fixed-line lattice points = []", "diagonals are
  exchanged by reflection: OK". Correct, and presented only as a combinatorial
  example.

Scope: Proposition 5.1 constructs a triangulation only, and m8 says so
(§5 last paragraph, §7). This matches the worktree's own open obligations
`prob:affine-realization` and `prob:algebraic-extension`
(heegner-report/.../integral-affine-structures-dlt-quotients-and-stable-models.md
ll. 303, 315) and the closing `qst:equivariant_triangulation`
(writing/coble/stable-limits/ias.md l. 404, last block of the file).

## 5. Other source-scope claims of proof.md

* ABE22 Theorem 5.16 (`thm:ias-to-kulikov`, worktree
  `writing/coble/papers/ABE22/el-arxiv-final.tex` l. 1552): "such a
  triangulated IAS with singularities at vertices determines a Type III
  central fiber X0 uniquely up to topologically trivial deformations", proof:
  "The gluings are ambiguous, but all such gluings give homeomorphic surfaces
  X0". m8 §2.1 is literal; no assertion of smoothing, period or action is
  read into it.
* AE22 Theorem 8.3 (`smoothable`, worktree `.../AE22/2el.tex` l. 3462):
  produces X0 with involution and, "by choosing the period of X0
  appropriately", a smoothing with general fibre in F_S and monodromy
  invariant λ. m8 §2.1 is literal, including the period choice. AE22's remark
  "the combinatorial type of X0 is completely determined by the vector λ …
  and has nothing to do with the source S … determined by choosing the
  period" independently confirms the phenomenon Proposition 3.1 uses.
* AEGS Theorem 4.4 (p. 601), Remark 4.2 (even divisibility), Proposition 4.5
  (pp. 601–603), Theorem 4.6 (p. 603), Proposition 4.8 (pp. 603–604),
  Corollary 4.9 (p. 605), Remark 4.11 (p. 605): page numbers and content as
  m8 reports. Remark 4.11 verbatim: "We have only proven that a half-divisor
  model (Z, R_Z) → (C,0) exists for generic degenerations with a given
  Picard–Lefschetz transform λ, since ι_En will in general be a birational
  involution … If one contracts the ADE configurations … ι_En defines a
  morphism."
* Theorem 4.6's "More generally, every degeneration of Enriques surfaces
  admits a divisor model for which ι_En defines a birational involution" is
  quoted by m8 in exactly that sense and is not used as a regularity claim.
* §6 (the Enriques global closure does not give direct Coble exhaustion) is
  correct as a scope statement: Theorem 5.9 concerns the Enriques KSBA
  compactification and its proof yields B^nu → F̄_En,2, not a comparison with
  the direct or contracted Coble moduli problems.

## 6. Non-mathematical defects (recorded, not gaps)

1. proof.md §2.2 attributes to "Proposition 4.5" the sentence "begins with a
   Type III divisor model whose general fibre is an Enriques K3 surface". That
   is the preamble of §4.3 immediately before Proposition 4.5, not the
   proposition. No consequence.
2. Prop. 3.1 step 4 compresses AEGS p. 612 to "the four distinguished A1
   points on a rational double curve"; the source has the four points as
   A1-singularities of a component *containing* the P1 double curve. Meaning
   preserved, wording compressed.
3. Prop. 3.1 says the stable combinatorial type "can be chosen identically".
   By Cor. 8.13 it is *determined* by [λ], not chosen; "chosen" is accurate
   only for (Γ(X0), R_IA), where AEGS does say "can be chosen".

## 7. Residual obligations this review does not discharge

1. Sections 1–3 are a scope audit of published theorems. The one component
   used rather than reproved is AEGS's recovery of the boundary j-invariant
   from the slc pair (p. 612), a one-sentence published proof. AET Thm 3.17
   supplies a fuller published proof in the degree-2 K3 case, so I do not
   count this a gap, but it is a reliance and should be stated as an imported
   theorem in any final write-up.
2. AE23 8.11(5) carries the "well-chosen slice" restriction when the Type II
   limit has intermediate elliptic-ruled components (t = 0, k > 1);
   discharged in AE23 Prop. 8.10, but quoting 8.11(5) without the
   parenthetical is quoting short.
3. Proposition 5.1 solves only the subdivision problem. No Coble-decorated
   affine object, no root-effective modified 245 model, no action transport,
   no period/gluing exhaustion, no direct dlt/contraction is supplied — as
   `verification.md` states. The live-issue status claims in §1 of proof.md
   (GitHub #785, #655, #666 via API) are not checkable from local sources and
   I did not verify them.
4. Nothing here establishes or refutes anything about the unmodified stable
   model, the marked 245 family, or the retracted arc; this direction never
   touches them.

## 8. What I ran

* `python3 checks.py` in `smx6mcezj/m8` → exit 0, output reproduced
  (w(α9) = α9+α10, pairing −1, both composite classes, square lattice points
  and the empty fixed line).
* `git rev-parse HEAD` in `.scratch/issue669-rectangle-correction` →
  `637d550c782a2c629b52314caff7c80e104f3efa`.
* Text reads of `aegs25-published.txt`, `ae23-v3.txt`, `aet23-v3.txt`, plus
  the worktree `.tex` of ABE22 and AE22. No file outside my directory was
  modified; no commit, no push.
