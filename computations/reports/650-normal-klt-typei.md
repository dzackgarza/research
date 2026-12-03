# Research #650: normal-klt/Type I restriction

## Result and exact scope

`prop:coble-normal-klt-contracted-typei` in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md` states that an actual generic-$U$ contracted endpoint with geometrically integral normal **klt underlying surface** has potential good reduction of its generic canonical K3 cover after finite extension, with Type I period monodromy. Any genuine geometrically integral normal Type II/III endpoint is therefore strictly lc somewhere, and every such germ lies off the effective branch support. This is a necessary search restriction only, with no Type II/III endpoint existence, conductor/component construction, zero-degree argument, or A7/unpolarized completion.

## Checked primary inputs

- CKM, *Higher Dimensional Complex Geometry*: Definition 6.8 (index-one cover), Proposition 6.7 (finite-discrepancy comparison), Proposition 6.9 (log terminal via free-in-codimension-one quotient), Proposition 6.10 (canonical surface equals Du Val), the index-one-cover argument in Proposition 6.11, and Proposition 6.12 (log terminal/simple elliptic/cusp/quotient). Primary PDF: `research/normal-klt-typei-restriction/work/sources/ckm-1988.pdf`.
- AE, *Compact moduli of K3 surfaces*: Definition 3.1 and Theorem 3.13, distinguishing Type I from Type II/III by the logarithm of integral monodromy. Primary PDF: `research/normal-klt-typei-restriction/work/sources/ae-2101.12186v3.pdf`.
- Wahl, *Simultaneous resolution of rational singularities*: the introductory definition requires each fibre's map to be a **minimal** resolution, followed by Brieskorn's stated theorem on versal RDP deformations after Galois base change. Pullbacks at finitely many relevant points and gluing give the simultaneous smooth family; an arbitrary nonminimal Artin output is not called K3. Primary PDF: `research/normal-klt-typei-restriction/work/sources/wahl-1979.pdf`.
- Stacks Lemma 48.23.3 (0C0Z) for relative dualizing base change, and the repaired proof's relative second-canonical/index-one-cover argument. The cover is flat over the trait, not flat of rank two over the singular surface.

## Proof coverage

The written proof checks all index points, not only a quarter point. It constructs connected normal trait-flat covers, obtains Du Val singularities upstairs, computes Euler characteristic two and $h^1=0$, resolves ordinary fibres to smooth K3 surfaces, and then applies simultaneous RDP resolution. The actual generic Coble VHS is identified with the anti-invariant subsystem of this actual generic K3 VHS by `thm:coble-boundary-integral-vhs`; vanishing integral monodromy then gives Type I by AE Theorem 3.13. It is not inferred from surface invariants alone. The off-support step uses discrepancy $(-1)$, a positive Cartier multiple of the effective branch, and log canonicity; CKM Proposition 6.12 supplies only the stated germ restriction.

`python3 scripts/docs_check.py --source` exited 1; its only finding on the touched polarizing page is the same pre-existing inline URL at line 672, with no new finding on the repaired block. See `research/normal-klt-typei-restriction/checks/3-source.out`. `git diff --check` passed. No general render, engineering suite, Lean build, or CI was run. No numerical classification required an additional computation.

Independent replacement review `smx76ixa0` accepted every direction after complete reports and orchestrator source checking: Wahl/simultaneous resolution (m2), scope/citations (m3), and the repaired cover calculation also independently confirmed in m1/audit-m1.md. The initial minimality and isolated-point defects were repaired before acceptance; see `research/normal-klt-typei-restriction/checks/3-defect.md`. The final ledger gate is `PROVED #3` with model and self checks, recorded in `research/normal-klt-typei-restriction/checks/4-model.md` and `5-read.md`.
