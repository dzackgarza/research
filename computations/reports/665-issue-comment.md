Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Workspace, run and base revision

- Owning workspace: `repo/.scratch/wt665`, a detached worktree of the shared checkout. The shared root checkout is far behind and carries unrelated preserved edits; nothing here was edited in it.
- Base revision: `2f1dced35f3d432d56f9d75631f1927a39812b4d` (current `origin/main` at the start of the session).
- Native Spec Kit run: `814b13bf`, work unit `research-665-projective-coverage`, workflow `owner-sdd`, Spec Kit project root `~/ai-review-ci`, path `research` -> `research-framing/frame-research`.

## Result

`prob:projective-coverage` is decided and replaced by `thm:direct-projective-essential-image` with `cor:direct-classical-coverage-fails` on
`writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md`.

1. **Essential image, exactly.** The forgetful map $F$ from the resolved one-node invariant $(4,4)$ tuples of `def:resolved-coble-cover-tuple` to $\mathcal K_2^{\mathrm{an}}$ is faithful, and its essential image is exactly the objects whose period lies in $O$, the exact period image of `thm:B24`. In the period quotient of `thm:coble-degree-two-torelli` it is $O/H$ with a single denominator $H=\Gamma_{\Co,2}=R_{\mathrm{gent}}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}}$. `thm:B24` is used, not repeated.
2. **Fibres and automorphisms.** $F$ has singleton fibres on isomorphism classes, so the second involution is not a choice at a fixed object; but all four of $\{\id,\iota,j,j\iota\}$ act on the underlying object, since $j$ commutes with $\iota$ and descends to the Coble surface preserving $h_S$.
3. **The presented-cover quotient.** `lem:direct-presented-quotient` proves the deck-gerbe correction: $[V^\circ/\widetilde G]$ with $\widetilde G=G\times\mathbb G_m$, $(g,t)\cdot f=t^2(g\cdot f)$, is a $\mu_2$-gerbe over $[U/G]$, whose generic inertia is $\mu_2$ against $(\ZZ/2)^2$. The ordinary centralizer quotient is the deck rigidification and is *not* restored as the cover-retaining stack.
4. **The classical locus is not covered either — new, and strictly stronger than `thm:one-node-44-wider-coverage-fails`.** The classical image is $(D_{\mathrm{cl}}\cap O)/H$, a nonempty dense open of $D_{\mathrm{cl}}/H$, and it is proper: $D_{\mathrm{cl}}\setminus O$ contains $W_v\cap A$ for every primitive $v$ of square $-4$ with $[v/2]\in\mathcal B\setminus\mathcal C_{10A_1}$, which is nonempty because $|\mathcal B|=121>45\ge|\mathcal C_{10A_1}|$. `lem:ten-a1-negative-four-mirrors` proves the bound $45$: a square-$(-4)$ mirror of $\mathcal H_{10A_1}$ has $\sum n_i^2=2$, so $\lambda=\varepsilon_i\ell_i+\varepsilon_j\ell_j$, and $[\lambda/2]=[\ell_i/2]+[\ell_j/2]$ in $A_M\cong(\ZZ/2)^{11}$ depends only on the pair.
5. **The three loci.** $(D_{\mathrm{cl}}\cap O)/H\subseteq O/H\subseteq(D^+\setminus Z_T)/H\subseteq D^+/H$, all as subsets of one arithmetic quotient. The last is strict on objects, not only on loci (`lem:d2-degree-two-base(4)`).

Missing objects, named: the smooth degree-two Coble covers whose period lies on a square-$(-4)$ wall with half-class in $\mathcal B$. No projective model presenting them is constructed; that, and the universal family with its relative divisors, is the narrowed `prob:B21`.

## Updated uses

`prob:projective-coverage` is gone; its seven citing sites now cite the theorem, the corollary or the lemma: `direct-coble-geometry.md` (and `rmk:one-node-44-wider-coverage-scope`), `the-ksba-moduli-space-and-the-two-target-theorems.md:65`, `proof-strategies-and-research-programs.md:49` (`prob:A4`) and `:178` (`thm:B24`'s tail), `coble-heegner-research-report.md` (dependency bullet and the status row "Coverage of the complete Coble locus"), and `writing/open-questions.md`.

## Verification run, and not run

- `python3 scripts/docs_check.py --source`: no new finding on any touched page, and none of the new `@` references is flagged. The 45 printed findings are pre-existing (`hermitian-schemes.md`, `embeddings-and-overlattices.md`, `annotated-bibliography.md`, `open-questions.md:104-147`, `proof-strategies-and-research-programs.md:153,224`).
- One-page render, run directly rather than through `just docs-lint` (which starts with `docs-assets` and dies on a Git LFS pointer):
  `cd writing/.book && uvx --from quarto-cli quarto render coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md --to html`
  printed `Output created: ../../../_site/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.html`, with no Pandoc error, and the rendered page carries the new theorem (four occurrences of `direct-projective-essential-image`). The post-render dependency hook also ran and printed its usual advisory statistics (2375 blocks, 10795 edges, 16277 findings); that pass is advisory and is not a zero-finding gate, and it was not compared against a baseline.
- No whole-suite gate and no long computation was run, as instructed. The `45` of `lem:ten-a1-negative-four-mirrors` is a hand count of the `\mathbb F_2`-basis argument, not a machine search.

Independent acceptance is a separate fresh review; nothing here certifies it.
