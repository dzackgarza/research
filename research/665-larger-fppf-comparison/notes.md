# Research notes

## 1. Exact question and quantifiers

The question is the arbitrary-base comparison in `problem.md`, not the already accepted pointwise nonpresentation counterexample and not a claim that every intrinsic enhancement is presented. The locus is defined geometrically, using actual one-node invariant $(4,4)$ presentations; period language is used only where the accepted identification applies.

## 2. Evidence already established at the starting revision

- `thm:direct-projective-essential-image` gives the accepted geometric-point image; `thm:presentation-fails-on-complex-points` proves that the presented atlas misses a genuine enhancement with quotient canonical square $0$ rather than $8$.
- `thm:all-isomorphism-target` proves fppf descent and diagonal representability for the full tuple target, and full faithfulness on presented objects.
- `prop:enriched-essential-image-sections`, `prop:general-base-local-objects`, and `rmk:direct-coverage-scope` explicitly leave arbitrary-base local existence, the full enhancement classification, and the larger fppf comparison open.

Issue comments 7405570196 and 7403146748 propose detailed arguments. They are unproved leads until each step and external citation is checked.

## 3. Proof obligations

A. Reconstruct the presenting enhancement algebraically: relative cohomology and base change, the two Coble eigenspace ranks, a scheme-theoretic nondegenerate quadric, the fixed section and blowup, a finite locally free rank-two cover and its trace deck, and the section-ring contraction with the exact node and branch data. Every assertion must include nonreduced bases and parameter base change.

B. Describe every allowed enhancement on the normalized finite atlas by scheme-theoretic equalizers. Prove that the atlas arrows account for all underlying polarized-cover arrows, descend the finite unramified choice scheme, retain its canonical presenting section, and compute the exact lift/stabilizer condition for arrows. Check the advertised nonflat deformation and any fibre-count table independently.

C. Deduce the arbitrary-base essential image and identify the canonical presented component as a clopen section where the separated-unramified hypotheses are proved. Do not call it an atlas of $\mathfrak F_{\mathrm{all}}$: the accepted pointwise counterexample forbids essential surjectivity.

## 4. Verification plan and boundaries

Use the book's own page proofs as the primary evidence. Check Stacks tags and SGA/Saint-Donat statements at their actual statements and hypotheses. Recompute the normalized-atlas group action, the nonflat example, and finite fibre counts. Run a non-author mathematical review of the final page proof, then source checks and one-page renders on every touched page. No engineering suite is claimed as mathematical evidence.

## 5. Accepted cohomological lemma (Ultramath m6)

The first reconstruction step is now independently checked: $V_1^\pm$ have rank two, $V_2^\pm$ have rank five, multiplication splits as a 6-to-5 surjection and a locally split 4-to-5 injection, and the invariant Segre line defines a smooth relative quadric with its complete-system map and $\tau$-fixed node section over arbitrary locally Noetherian bases. The clean proof and independent reading are `checks/2-proof.md` and `checks/2-read.md`. This does not yet prove the blow-up/trace-deck construction or any full-enhancement claim.

## 6. Accepted source and 2-fibre lemmas (Ultramath m7)

The derived perfect-complex/vector-bundle statement is proved independently. The framed fibre is a setoid, a specified arrow lifts exactly when it transports the first enhancement to the second, and the automorphism sheaf is the stabilizer in that orbit. Naturality of the complete linear system, blow-up and trace deck gives full lifting at the canonical presenting enhancement. A section of a finite-unramified enhancement scheme is clopen without any flatness assertion. These results preserve all nonpresented fibre components and leave normalized-atlas exhaustiveness and geometric reconstruction open. Proofs and the independent citation reading are `checks/5-proof.md` and `checks/5-read.md`.

## 7. Accepted fixed-section and trace-deck lemmas (Ultramath m5)

The fixed-section ideal is $\mathcal O_X(-E)$, the section blowup carries a canonical finite locally free rank-two cover, and its trace deck satisfies the required commutation, fixed-divisor and relative-class conditions over nonreduced bases. The contracted and blown-up algebras compare by $\widehat N(-e)\simeq\beta^*N$, with multiplication obtained by cancelling $e^2$. These are contingent on the already identified quadric and section-ring hypotheses; they do not classify other enhancements. See `checks/8-proof.md` and `checks/8-read.md`.

## 8. Accepted clopen-component lemma (Ultramath m1)

A section and any equalizer of a separated unramified choice morphism are clopen over every test base. In the finite case, the canonical component and its complement are both finite unramified and base-change stable. The complement can be nonflat. This preserves all extra enhancements and supplies the general arrow/open-component framework, but the finite-unramified atlas itself is still an input. See `checks/11-proof.md` and `checks/11-read.md`.

## 9. Scoped goal PROVED and gate passed (Ultramath m2 plus accepted component lemmas)

The complete arbitrary-base reconstruction and finite-unramified enhancement comparison on the actual one-node locus is proved. The full cleaned proof is `proof.md`; its independent reading is `checks/14-read.md`, and the independent atlas computation is `checks/14-compute.md` with `checks/atlas_compute.out`. The goal does not claim flatness, connectedness, full presentation of every enhancement, excluded-wall models or off-locus theory. The ledger gate reports PROVED #14 with model and compute checks.

## 10. Additional independent atlas and deformation checks (Ultramath m3 and m4)

The local node lemma proves the strict branch smooth and the node-branch scheme finite étale of rank two, with ordered branches after its pullback and no inferred splitting of the exceptional conic. The symmetric deformation has exactly $U^{\sqcup3}\sqcup U_0^{\sqcup2}$ enhancements with Coble deck excluded, and one more copy of $U$ if $j=\iota$ is allowed. Its independent-sign labels have equalizer $V(2t)$ and fail dual-number lifting; centralizer/orbit formulas are distinct from the discrete framed fibres. These accepted reports further check #14 without altering its result.

## 11. Final independent normalized atlas (Ultramath m8)

The complete normalized-atlas proof independently derives the residual arrow groupoid, exact enhancement equalizers, fixed-divisor conditions, finite-unramified descent, stabilizers, canonical clopen component and nonflat deformation. Its arbitrary-family corollary correctly invokes the separate reconstruction as prerequisite. The exact enumeration was rerun successfully with all assertions passed; see `checks/20-proof.md`, `checks/20-read.md` and `checks/atlas_check.out`.

## 12. Independent review gap and required repair (direction C)

Entry #14 is retracted. The missing statement is: **if any tuple satisfying the literal four clauses exists over a complex point, with no presentedness assumption on either its involution or contraction, then its underlying polarized cover is isomorphic to the underlying object of an actual one-node invariant $(4,4)$ presentation, hence has period in $O$.** The failed proof had instead cited the narrower presented-source essential-image theorem. The repair must construct this presentation intrinsically from the allowed $E$-only contraction and $h=c^*A$, or else narrow acceptance item (3). The same repair must cover nonpresented $j$ and the literal $j=\iota$ case. Other accepted lemmas remain in force but do not settle this implication.

## 13. Direct geometric-point repair awaiting independent review

`literal-presentation-lemma.md` proves the missing implication directly. An allowed $E$-only contraction makes $H$ big and nef with $E$ the only null curve. Big/nef cohomology and the Coble trace eigenspaces exclude the Saint-Donat fixed-part alternative, force a smooth quadric by the invariant quadratic relation and cone parity, and recover the standard double cover, its four fixed corners and the unique corner node. Only after this presentation is constructed does the proof use the forward image theorem for period $O$. The retained arbitrary $j$ and the literal $j=\iota$ play no role in the identification. The standard form is forced by the two rank-two eigenspaces on $V_1$, not by an unsupported assertion about fixed curves.

All repetitions of the converse in the moduli page now cite the new lemma together with the forward theorem, and the surviving-label list includes $\tau$. The ledger has the new geometric-point obligation open; #1 remains open pending a fresh independent check.

## 14. Repaired goal accepted by independent second-pass review

Direction C and direction B found the converse citation gap; direction A initially returned MET but then withdrew it after checking the same defect. All three reviews are recorded: a34fb4d3ee remains NOT MET on item (3), while items (1), (2) and (4) stand. Review-second.md independently accepts the direct contraction/quadric repair, and the page now makes its final negative Coble-lift sign explicit. The new lemma closes the literal arbitrary-enhancement converse at every repetition. The ledger has #25 for the repair and #27 for the re-closed goal, with independent corrected full review.
