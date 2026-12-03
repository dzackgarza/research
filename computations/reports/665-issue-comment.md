Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-presented-universal-family`: the universal direct family over the presented locus

Base `b8d88c56dcd9c7a5672033c53ca062f2006b60b8`; new isolated worktree; runs `814b13bf`, `0b477f2e`, `e6979147`, `a3e0e67e`, `a6584377`, `a2e89406` are completed and none was advanced. Run `dfdef1a10` (work unit `research-665-presented-universal-family`, route `research`).

### The construction (`thm:presented-universal-family`)

Over $V^\circ$, the cone over the one-node locus of `lem:direct-presented-quotient`:

1. **Universal branch divisor.** The evaluation section $f^{\mathrm{univ}}(y,s)=s(y)$ of $L^2\boxtimes\OO_{V^\circ}$ is $\tau$-invariant; its zero locus $\mathcal B$ is a relative effective Cartier divisor, flat over $V^\circ$, whose fibre over $s$ is the branch curve of $s$ — smooth off the section $\Sigma=\{p\}\times V^\circ$, with an ordinary node there.
2. **Universal singular model and contraction.** $\mathcal X=\Spec_{Y\times V^\circ}(\OO\oplus L^{-1}\boxtimes\OO_{V^\circ})$ with multiplication by $f^{\mathrm{univ}}$ is flat projective with exactly one $A_1$ point per fibre, along the section over $\Sigma$. Blowing up $\sigma:\widetilde{Y\times V^\circ}\to Y\times V^\circ$ along $\Sigma$ and taking $\widetilde{\mathcal B}=\sigma^*\mathcal B-2\mathcal E$ (smooth, relative genus $8$), the branched double cover $\widehat{\mathcal X}\to\widetilde{Y\times V^\circ}$ is a smooth proper family of K3 surfaces. The contraction $c:\widehat{\mathcal X}\to\mathcal X$ is constructed as $\Proj\bigoplus_m\pi_*h^m$: base change gives flatness and the fibre is the section-ring contraction; and $\Proj\cong\mathcal X$ because the two rank-two reflexive algebras $\OO\oplus L^{-1}$ and $\OO\oplus\mathcal M$, $\mathcal M=\sigma_*(\OO(-\mathcal E)\otimes\sigma^*L^{-1})$, agree off the codimension-two $\Sigma$, hence are equal, so the canonical map is an isomorphism (fibrewise iso between flat projective families). $E\to V^\circ$ is a $\PP^1$-bundle, $E^2=-2$ fibrewise, $c_*\OO=\OO$.
3. **Involutions and divisors.** $\iota_{\mathrm{dP}}$ (deck) and $\iota_\Co$ (lift of $\tau$, which fixes $p$ and so preserves $\Sigma,\mathcal E,\widetilde{\mathcal B}$) commute and both act by $-1$ on the relative two-form. $\Fix(\iota_{\mathrm{dP}})=R$ is the preimage of $\widetilde{\mathcal B}$: smooth, proper, flat, relative genus $8$, $R^2=14$; $\Fix(\iota_\Co)=E$; $R\cdot E=2$.
4. **Polarization.** $h^2=4$, $\alpha^2=-2$, $h\cdot\alpha=0$, and $A=2h-\alpha=R=\widehat\pi^*(-K_{\widetilde Y})$ is relatively ample; $h$ descends to $\mathcal X$ (relatively ample there) and further to $S=\widehat{\mathcal X}/\langle\iota_\Co\rangle$, where $h_S^2=2$ and every fibre has one $\frac14(1,1)$ point.
5. **Base change and comparison.** Everything is built from evaluation, relative spectrum, blow-up, branched cover and Proj, hence commutes with arbitrary base change; over a complex point the fibre is the tuple of `prop:tuple-of-the-construction` with the same involutions, contraction and classes, so the pointwise essential image is the image of the period map of this family.
6. **Equivariance.** For $(g,t)\in\widetilde G$, the assignment $s\mapsto t^{-1}(g^{-1})^*s$ on the eigensheaf is an algebra isomorphism onto the cover of $t^2(g\cdot f)$, since $\langle t^2(g\cdot f),t^{-2}(g^{-1})^*(ss')\rangle=\langle f,ss'\rangle$; it is natural in $s$, so the family is $\widetilde G$-equivariant and descends to a relatively representable morphism to the presented stack $[V^\circ/\widetilde G]$ of `lem:direct-presented-quotient(3)`. Its relative automorphism sheaf contains the Klein four group.
7. **Not given here:** the comparison with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift, the full relative automorphism sheaf, descent to $\mathcal C_2$ or $\mathcal K_2$ over a general base, and the enriched 2-fibres.

`prob:B21`, `rmk:direct-coverage-scope`, `writing/open-questions.md` and the report's status row are updated to record the family as delivered and to name exactly what remains.

### Checks

`docs_check --source`: the same 45 pre-existing findings as at the base, none on a touched page, none of the new references flagged. One-page render through the isolated `docs-lint` path (`--output-dir .tmp/lint8`) printed `Output created` with no Pandoc error. Both transcripts, re-run against the published revision, are recorded in `computations/reports/665-universal-family-checks-run.txt`.

### Independent review

This unit was **not** self-aligned at `audit-contribution`: the agent holds no tool that starts an independent non-author subagent, so the stage was blocked as an owner dependency rather than advanced `aligned`. A fresh independent review is required before any delivery or closure.

### Still open in research#665

1. Arbitrary-base enriched essential images and induced 2-fibres, with descent of $j$ and $c$ and the essential image as a substack of $\mathcal K_2^{\mathrm{an}}$ (partly addressed by the equivariant family, not proved as a stack statement).
2. Full source and target automorphism groups and their sheaves, and whether $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$, i.e. whether $T(Y)$ is a singleton.
3. The larger fppf comparison: local transitions, cocycles, effective descent for all double covers of $Y\times S$ with a $\tau$-lift.
4. The excluded-wall replacement construction.
