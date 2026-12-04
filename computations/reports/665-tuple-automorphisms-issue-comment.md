Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-geometric-tuple-automorphisms`: the automorphism sheaf of a presented tuple

Native run `e1d54145`. The all-isomorphisms question left open by the accepted representability
theorem is decided here on the presented objects, and only there.

**The target.** $\mathfrak F_{\mathrm{all}}$ is the groupoid of tuples of
`def:resolved-coble-cover-tuple` with *all* isomorphisms of tuples as arrows, restricted to the
tuples $b_f$ built from $f\in V^\circ$ by `thm:presented-universal-family`. No algebraicity is
asserted for it and none is inferred from the covering-arrow quotient.

**The theorem** (`thm:presented-tuple-automorphism-sheaf`). For $f,f'\in V^\circ(T)$ the comparison
$$\underline{\mathrm{Isom}}_{\mathcal P}(f,f')\longrightarrow\underline{\mathrm{Isom}}_{\mathfrak F_{\mathrm{all}}}(b_f,b_{f'})$$
is an isomorphism of fppf sheaves: **every isomorphism of presented tuples is already a covering-$g$
arrow**, and conversely. Hence
$\underline{\mathrm{Aut}}_{\mathfrak F_{\mathrm{all}}}(b_f)=\mathrm{Stab}_{\widetilde G}(f)$, which
is the Klein four $\{1,\iota,j,\iota j\}$ of `thm:sign-is-isotropy` at the points of
`lem:direct-presented-quotient(5)` and the correspondingly larger stabilizer where the $G$-stabilizer
of $f$ is larger — in no case an isomorphism outside the covering arrows.

**The step that decides it.** An arrow of `def:resolved-coble-cover-tuple` commutes with $j$ and with
$\iota$ and with the contraction, so it induces $\sigma^\sharp$ on $X^\sharp$ conjugating the
involutions $j^\sharp$; both quotients $X^\sharp/\langle j^\sharp\rangle$ are the fixed $Y\times T$
(item 3 of `thm:presented-universal-family`, where $\pi$ is a double cover with deck involution $j$),
so $\sigma^\sharp$ induces $g\in\Aut(Y)(T)$; and since $\iota$ induces $\tau$ there,
$\sigma_X\iota=\iota'\sigma_X$ forces $g\tau=\tau g$, i.e. $g\in G(T)$. The eigensheaf decomposition
$\mathcal O\oplus L^{-1}$ is intrinsic to the double cover, so $\sigma^\sharp$ is $g$-semilinear, is
the identity on the even summand and is a unit $\lambda$ times the canonical lift on the odd one;
comparing the two multiplications gives the relation $f'=t^2(g\cdot f)$ of
`lem:direct-presented-quotient(2)` with $t=\lambda$. That computation applies although its hypothesis
that the ambient identification of $L_T$ be preserved is not available here: that hypothesis exists
only to pin the linearization, and the freedom it gives up is exactly the unit $\lambda$.

**Relation to the second-involution data.** With $T(Y)$ as in `prop:second-involution-fibre`,
$|T(Y)|=[\Aut(Y):\mathrm{Stab}_{\widetilde G}(f)]$, so $T(Y)$ is a single point exactly when
$\Aut(Y)=\mathrm{Stab}_{\widetilde G}(f)$ — still undecided, and a separate question: the comparison
here is about arrows between presented tuples, while $|T(Y)|$ counts objects over one fixed $Y$.
What the comparison does give is that two elements of $T(Y)$ that are both presented have their
tuples related by a covering arrow.

**Not claimed.** Nothing about the objects of $\mathfrak F_{\mathrm{all}}$ beyond the $b_f$: its
essential image, its automorphism sheaves there, fppf descent, a representable diagonal and an atlas
are all outside this statement and are not inferred from the covering-arrow quotient. Intrinsic
enriched images and 2-fibres, the descent to the Coble quotient, the larger fppf comparison and the
excluded-wall replacement are untouched.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches; one-page render of `direct-coble-geometry.md`:
`Output created`, no Pandoc diagnostic; fence depth 0, 15 blocks, no duplicate block ids.
