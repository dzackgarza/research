# Notes

## Objective and completion conditions

The objects are a complex Coble cover `p:X -> S` with `S=Bl_10 P^2`, one smooth rational branch `C in |-2K_S|` with `C^2=-4`, its versal surface-deformation chart, and the smooth-branch pair germ. Required: a complete proof of the logarithmic cohomology calculation and of the scheme-theoretic germ identification, with all cited hypotheses checked. No global moduli equivalence is claimed.

## Starting revision and run

- `main`: `7852c8a64cc4ad1b0e47f932e1ef6fc33c1a6122`.
- owner-sdd: `66f27d69`, work unit `research#820`.
- The stale shared checkout has unrelated edits; this isolated worktree contains only issue-820 work.

## Source reading

- Issue #820 body and its sole comment: exact logarithmic and `Rf_*L` route.
- Cynk--van Straten §2: smooth complex base and smooth reduced branch; equation (2.1), Proposition 2.2(a)--(b).
- Stacks Tag 0B91 (Lemma 36.30.4(2)): proper finitely presented `f`, finite-presentation base-flat sheaf; perfect derived direct image commuting with arbitrary base change.

## Open mathematical steps

1. Compute the logarithmic exact sequence and its cohomology at the actual K3 cover.
2. Construct the minimal perfect complex for `Rf_* omega_f^{-2}` near the central point and the section zero scheme `Z`.
3. Identify the three section equations with the normal obstruction and prove `Z` smooth of codimension three.
4. Prove relative Cartier, smooth connected boundary, and `h^0(-K)=0` on an open neighbourhood.
5. Prove the converse: every local smooth-branch pair deformation factors through `Z`; no global assertion.

## Annotation and dependency record

The defect is a false proof mechanism, not a wording issue. Its occurrences are the old clauses (2)--(3) and their proof; the affected question pages distinguish the repaired local germ from the still-open larger fibrewise functor. The old pullback identification is absent from the replacement.

Notation: `p:X -> S` and deck `iota`; smooth rational `C`; logarithmic tangent sheaf; versal `f:S/B`, `L=omega_f^{-2}`; perfect complex `E^0 -> E^1`; its zero scheme `Z`; universal Cartier divisor `C_Z`. All constructions are scheme-theoretic and local at the central fibre. The consumers are the original lemma, the open relative-locus question, and the general open-questions index.

## Settled steps

3. The invariant derivation calculation identifies `(p_*Theta_X)^iota` with `Theta_S(-log C)`. Finite pushforward and exact involution averaging identify their cohomology. The normal sequence gives the short exact sequence with dimensions `9 -> 12 -> 3`, and `H^2(Theta_S)=0`. No cotangent pullback is used.

4. The anti-bicanonical cohomology is `(h^0,h^1,h^2)=(1,3,0)`, using Serre duality, the blow-down to `P^2`, and Riemann--Roch. Stacks `0B91` gives perfect derived base change; cancelling unit differential blocks gives `E^0 -> E^1` of ranks `1,3`. Its differential has zero central value.

5. The differential of the three equations is the normal obstruction, up to sign, by restricting first-order differences of local lifts to `C`. It is surjective by versality and step 3. Hence `Z` is smooth of codimension three.

6. Stacks `062Y` gives relative Cartier; `01V4` gives smoothness and universal openness; `0BDI` gives semicontinuity. Properness supplies closed images. These prove smooth connected boundary fibres and retain `h^0(-K)=0`. Castelnuovo--Zariski retains rationality. The converse applies the same perfect-complex argument to `O(C_T) tensor omega_T^2`, yielding the base-line form and forcing factorization through `Z`.

## Scope check

The theorem identifies the local one-smooth-boundary deformation germ only. The larger essential image of `C -> C^fib` over arbitrary bases remains an open problem and is explicitly retained on both open-question pages.

## Reproduction record

The old pullback claim fails by determinants: `det(Omega^1_S tensor K_S) = 3K_S`, so pullback would give `p^*(3K_S) = K_X = O_X`; their self-intersections are `-18` and `0`. See `checks/false-pullback-reproduction.md`. The issue already carried this red evidence before correction. The historical false premise and its replacement were checked at the starting and pushed revisions.

## Independent-review corrections

The independent reports found the displayed-sequence error, a real-versus-complex confusion in the period-plane summand, and an over-broad germ-level reading of CvS Proposition 2.2(b). Their exact findings are retained in `checks/3-model.md`. The corrected clean argument is `checks/4-proof.md`. No independent acceptance is claimed for the old checkpoint.

## Checks of the repaired argument

- `checks/4-read.md`: complete first reading of the corrected clean argument, with each use traced to its actual input.
- `checks/4-recompute.md`: direct arithmetic recomputation of the dimensions and the original contradiction. No executable program was run, in accordance with the writing-only restriction.
- Independent citation audit m2 accepted under d3; the remaining independent logic report is awaited before the result is called proved.

## Direction-1 proposed gap and its assessment

The last reviewer asserted that every first-order section lifts and that the derived base change is different. This was rejected for two precise reasons: finite free complex terms make derived pullback termwise, and the Picard isomorphism does not split global sections. See `checks/m1-rebuttal.md`. The report is under reassessment; there is no completion claim based solely on this rebuttal.

## Independent outcomes

Both m1 and m2 accepted the repaired argument after re-evaluation. m1 explicitly retracted its earlier splitting error; m2 confirmed the citation repair. The original proposed defects and the retraction remain documented. The last secondary note was repaired by proving `h^0(2K_S)=0` directly from `2K_S ~ -C` with `C` nonzero effective. The final clean argument is regenerated in `checks/4-proof.md`.
