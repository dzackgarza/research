Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Run, workspace, base revision

- Run of record: `814b13bf`, work unit `research-665-projective-coverage`, completed at `delivery-not-complete`. It could not be reopened: `speckit-flow resume` refuses a completed run and `speckit-flow start` on the same work unit returns that run. The repair round therefore runs as `0b477f2e` on the same work unit and objective, route `revise`, and `814b13bf` remains the run carrying the round-one evidence.
- Workspace: `repo/.scratch/wt665c`, a detached worktree of the shared checkout at base `80c19383e3c05e50640c67733b0585c6d4c69000` (current `origin/main`); the previous candidate `2fea7a3878ff` is an ancestor of it. Nothing was edited in the shared checkout.
- Review answered: the independent review at `2fea7a3878ff`, issue comment 7382955157.

## Verdict on each finding

**1. Essential image on families — corrected by scoping; the family assertion is not proved and is retained as an obligation.**
`thm:direct-projective-essential-image` is now stated at complex geometric points in its own statement, and `rmk:direct-coverage-scope(3)` lists the family obligation as a separate open clause: descent of $j$ and $c$ over an arbitrary base, the essential image as a substack rather than a class of objects, and the induced 2-fibres, with the warning that an isomorphism on every fibre is not an isomorphism of enriched families. The $\mathcal C_2$ target is now treated in item 4: a classical Coble surface is rational, so $\Pic(S)$ is torsion-free, the double cover branched on its intrinsic branch divisor is unique up to isomorphism, all objects of $\mathcal K_2^{\mathrm{an}}$ above one object of $\mathcal C_2^{\mathrm{an}}$ have the same K3 surface and the same period, and the image in $\mathcal C_2^{\mathrm{an}}$ is exactly the objects whose cover has period in $O$ — again at geometric points.

**2. Fibres and second-involution data — the unsupported inference is replaced, and the fibre is computed.**
The step through the unmarked period image is gone. Injectivity on isomorphism classes is now proved from the *injectivity of the marked period map*: re-marking by an ambient isometry realising $h\in\Gamma_{\mathrm{lab}}=H$ equalises the marked periods, and `lem:chamber-from-marked-period` then gives an isomorphism of marked tuples. The proof records that `thm:gamma-co-is-the-stack-monodromy` asserts no equivalence of the unmarked stack with a period quotient, so that route cannot be used.

New `prop:second-involution-fibre` computes the set $T(Y)$ of pairs $(j,c)$ on a fixed object $Y$: nonempty, a single $\Aut(Y)$-orbit under transport, with stabiliser $\im(\Aut(b)\to\Aut(Y))$ containing $\langle(\id,\iota),(\bar j,j)\rangle\cong(\ZZ/2)^2$, hence $\abs{T(Y)}=[\Aut(Y):\im(\Aut(b)\to\Aut(Y))]$. So $T(Y)$ is a point exactly when every automorphism of $Y$ preserves the second involution and the contraction, and when it is not, the distinct elements are distinct data on one fixed representative while the tuples are isomorphic. Its item 3 shows the suggested $A=2h-\alpha$ route cannot decide this: $h$ and $\alpha$ are functions of $Y$, every automorphism of $Y$ preserves both, so $A$ separates no two elements of $T(Y)$. The unsupported assertion that the second involution is "not a choice" is removed.

**3. Automorphisms and the presented cover stack — kernel corrected, arrows proved, claims weakened.**
- `ker(G̃→G) = {1}×G_m`, not $\mu_2$. The $\mu_2=\langle(1,-1)\rangle$ is the kernel of $(g,t)\mapsto(g,t^2)$ and acts on $z$ by $-1$, i.e. as the deck involution.
- The fppf-form arrow identification is now proved rather than cited: the cover is the relative spectrum of $\OO_Y\oplus L^{-1}$ with multiplication $s\otimes s'\mapsto\langle f,ss'\rangle$ and $L^{-1}$ the $(-1)$-eigensheaf; an algebra isomorphism restricts to an $\OO_Y$-linear $L^{-1}\to L^{-1}$ covering $g$, which since $\Gamma(Y,\OO_Y^\times)=\bC^\times$ is $t$ times the canonical one, and compatibility with multiplication is exactly $f'=t^2(g\cdot f)$. So the arrows are exactly $\widetilde G$ and the presented covers are the action groupoid of $\widetilde G$ on $V^\circ$.
- The automorphism statement is now an inclusion only. The full automorphism group of a tuple, of an underlying object, the map between them and the automorphism sheaves over a base are named as open obligations, and every use that claimed they were determined is corrected.

**4. The replacement construction — not supplied; the obstruction is made intrinsic and the obligation is kept open.**
`cor:direct-classical-coverage-fails(4)` shows the failure is a function of the object: $A=2h-\alpha$ is computed from $Y$, and $A\cdot v=0$ for the representative $v$ that `thm:B24` attaches to a class of $\mathcal B$ (the projection $2t$ of a root $r=s+t$ orthogonal to $A$), an identity independent of the marking, so no re-marking or choice inside the construction removes it. Item (5) lists the data a construction covering $W_v\cap A$ would have to supply — the involution $j$, its quotient, a relative polarization class in place of $h$, the branch divisor of $j$, and the contraction — and states that none is given here. Candidates are the invariant $(4,4)$ curves with nodes at more than one fixed corner, whose surfaces, involutions and divisor data are `qst:fixed-incidence-branch-singularities` and `qst:quadric-sextic-exceptional-curves` (research#675). This clause of research#665 stays open.

**5. Owning statements and uses — corrected.**
`prob:A4`'s paragraph, `thm:B24`'s tail, `prob:B21`, the report's status row and dependency bullet, the KSBA page and `writing/open-questions.md` now distinguish what is proved (faithfulness and essential image on objects, injectivity on isomorphism classes, the Klein-four inclusion, the presented-cover quotient, the second-involution fibre, the arithmetic denominator and nesting, the classical noncoverage) from what is not (families and 2-fibres, full automorphism groups and sheaves, the universal family with its divisors, and a model for the excluded walls).

## Checks run

- `python3 scripts/docs_check.py --source`: 45 findings, all pre-existing, none on a touched page; none of the new references is flagged.
- One-page render through `just docs-lint`'s isolated path (`DOCS_LINT=1 quarto render … --output-dir .tmp/lint1`): `Output created`, no Pandoc error.
- No whole-suite gate, no long computation. The `45` is a hand count of the $\mathbb F_2$-basis argument.

## What remains unproved in research#665

1. Descent of the second involution and contraction over arbitrary bases, the essential image as a substack, and the 2-fibres.
2. The full automorphism groups and automorphism sheaves, and whether $\Aut(Y)=\im(\Aut(b)\to\Aut(Y))$, i.e. whether $T(Y)$ is a single point.
3. A geometric construction presenting the periods on the excluded square-$(-4)$ walls, with its involutions, polarization and divisor data, and the universal family over the direct locus.

Independent acceptance is a separate fresh review; nothing here certifies it.
