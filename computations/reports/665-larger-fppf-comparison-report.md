# research#665: larger fppf comparison — framing

Run: `4e88ebd9`.

Starting revision: `ee6dc73b6a73017c2f1110c74f0003711ca9b434` on `omm/main`.

Clean isolated worktree: `.scratch/wt665fppf`, branch `research-665-larger-fppf`.

The authorized residue is the arbitrary-base comparison of `def:resolved-coble-cover-tuple` with the fixed degree-two cover functor. The precise question, accepted inputs, proof obligations and exclusions are in `research/665-larger-fppf-comparison/problem.md` and `notes.md`.

The intended specimens are the explicit normalized symmetric member $f_0=x^2+y^2+x^4+y^4+x^4y^4$, its deformation $f_t=f_0+txy$, and the nonpresented coordinate-sign enhancement. They distinguish the canonical presenting section from the full, possibly nonflat enhancement scheme and test the arrow-stabilizer statement. The earlier genus-9/GIT route was rejected and is not reused. The accepted canonical-square counterexample remains in force.

## Proved result

`thm:larger-fppf-comparison` is now proved in `direct-moduli-functors-arithmetic-groups-and-period-spaces.md`. It constructs the canonical algebraic presentation over every locally Noetherian complex base in the actual one-node locus, including nonreduced bases; identifies the complete finite-unramified framed enhancement scheme and all enhanced arrow and centralizer sheaves; proves the exact essential image; and exhibits the canonical clopen component without claiming that the full enhancement scheme is flat or connected.

The normalized-atlas formula includes the $\tau$-summand because the literal definition allows $j=\iota$. If “second involution” is intended to mean $j\ne\iota$, delete exactly that summand and subtract one from each displayed fibre count. The accepted counterexample to presentation of every enhancement is preserved.

The former `prop:general-base-local-objects` placeholder and the superseded analytic algebraization proof have been replaced. `direct-coble-geometry.md`, `proof-strategies-and-research-programs.md` and `open-questions.md` now reserve only the genuinely remaining excluded-wall, off-locus and further-forgetful problems.

The proof and claims-ledger gate are in `research/665-larger-fppf-comparison/proof.md`. The gate accepts #14 with independent model and compute checks; the atlas recomputation is in `checks/atlas_compute.out`. Seven Ultramath solutions were independently judged and accepted, including the complete argument, the local node-branch lemma and the explicit nonflat deformation. Document source/render checks and the non-author review of this integration are separate and are recorded below when complete.

Excluded-wall constructions, off-locus enhancement theory and the further forgetful functors remain outside this unit.

## Documentation checks

- `python3 scripts/docs_check.py --source`: completed with exit status 1 because the baseline findings remain. Normalizing only `file:line` locators and comparing with the clean accepted worktree gives **zero new findings** (66 lines before and after). The bibliography and macro inputs were copied directly from `~/.pandoc`, avoiding the unrelated `just docs-assets` LFS path.
- A first draft had an imported top-level Markdown heading inside the new theorem block and a `coble`/`cobble` misspelling downstream; both were corrected before this final comparison. No other finding on the touched pages was introduced.
- Four one-page renders and the independent integration review are pending at this checkpoint.

- `DOCS_LINT=1 uvx --from quarto-cli quarto render ...`: all four touched pages completed with exit status 0 and `Output created` in `665-larger-fppf-comparison-render-run.txt`. The two fenced-div warnings on `direct-moduli-functors...md` are also present verbatim in the clean accepted baseline render of that page; they are not introduced by this change. The other warnings are unresolved section references caused by rendering individual pages, and no new math/citation diagnostic appears.

## Independent review and repair

Two independent reviewers found that the exact-image converse used the narrower presented-tuple theorem for every literal enhancement. Their objection was accepted and claims-ledger #14 was retracted (`4a0ef2ae1d`). A third reviewer returned MET but did not test that citation, so that verdict was rejected. The required direct proof is now `lem:literal-tuple-underlying-presentation`: it recovers the actual smooth quadric and standard one-node double cover from the allowed $E$-only contraction, using big/nef cohomology, Saint-Donat, cone parity, and the two rank-two eigenspaces. All converse repetitions now cite this lemma. The surviving-label list includes $\tau$.

After the repair, `docs_check --source` again has zero new findings against baseline. The repaired direct moduli page renders with exit status 0 in `665-larger-fppf-comparison-repair-render.txt`. The repaired proof awaits independent acceptance before delivery.

## Corrected independent verdict

The corrected non-author review distinguishes the original candidate from its repair: `a34fb4d3ee` remains NOT MET only on the essential-image converse, while acceptance items (1), (2) and (4) stand. After inspecting `lem:literal-tuple-underlying-presentation`, the reviewer judges the repair sufficient and item (3) MET. The initial MET report was rejected before correction. The independent records are `checks/25-review.md` and `checks/27-review.md`; the final gate accepts #27. The page now also states explicitly why the covering-line sign is $\epsilon=-1$.

- Final accepted-revision render `665-larger-fppf-comparison-final-render.txt`: exit status 0 and `Output created`, with only the same pre-existing fenced-div warning class already checked against baseline.

## Contribution alignment

- The two finite-atlas computations test mathematical coefficient substitutions, exact group composition, stabilizers, square-one labels, equalizers and centralizers. They are substantive mathematical checks with independent oracles, not mocks, masked tests, process counters or test-suite changes. No existing test was removed, weakened or edited.
- The accepted non-author review covers the complete writing contribution and its later repair, not only the last commit. Independent proof reading found and forced repair of the essential-image scope defect before acceptance.
- Frontier measurement (`890e74413a`): `2339` validator/support-pattern LOC against `526746` mathematical product LOC, with `348/13484` subject-heuristic loop candidates. That heuristic is repository-global history and is not used as an acceptance count. This unit's ledger, render logs and proof scripts are required mathematical evidence; no additional production gate or validator was added.
