Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-geometric-tuple-automorphisms`: the four residuals of the review repaired

Native run `e1d54145`. The review of `624bbc4b780062beecdad14c58f9118d800592f7` returned NOT MET as
written on four residuals. The presented-object formation without $h_S$, the resolved-density
argument, the scalar relation and the corrected dictionary are kept; the four residuals are fixed
below. The target is not broadened.

**1. The arrow data are consistent.** An isomorphism $B_f\to B_{f'}$ is now defined as a *triple*
$(\sigma_X,\sigma^\sharp,\sigma_S)$ of isomorphisms of the resolved families, of the singular models
and of the Coble quotients, with the two compatibilities $\sigma^\sharp c=c'\sigma_X$ and
$\sigma_Sq=q'\sigma_X$ stated in the definition, together with commuting with $\pi$, $\iota$, $j$ and
carrying $R,E,h,\alpha,A$. The third component is no longer introduced only in the proof.

**2. Quotient cancellation corrected.** The non-composable chain is replaced by
$\sigma_Sq=q'\sigma_X=q'\sigma_X^{\mathrm{can}}=\sigma_S^{\mathrm{can}}q$, and the cancellation is of
the **source** quotient $q$, through its universal property as the categorical quotient of
$\langle\iota\rangle$. The schematic-density argument for $\sigma_X=\sigma_X^{\mathrm{can}}$ is kept,
and no flatness of the Coble quotient is used anywhere.

**3. Even transport corrected.** The even component of $\sigma^\sharp$ is the structural map $g^*$ on
$\mathcal O_{Y_T}$ — the identity after transporting by $g$, not before. The same correction is made
where the canonical arrow is compared with $\sigma^\sharp$. The scalar relation $f'=\lambda^2(g\cdot f)$
is unchanged.

**4. The $T(Y)$ deduction is withdrawn.** Existence of $h_S$ supplies an object of
`def:resolved-coble-cover-tuple`, but `prop:second-involution-fibre(3)` states its formula for the
automorphism group *in that groupoid*, whose arrows are the resolved-cover arrows, whereas the
theorem computes the automorphisms of the presented package. An arrow of that groupoid need not
preserve the presented copy of $Y$, and an arrow of $\mathfrak F_{\mathrm{pres}}$ need not preserve
$h_S$; identifying the two needs a comparison of arrow classes that is not proved here. So no formula
for $|T(Y)|$ and no identification of $\mathrm{Stab}_{\widetilde G}(f)$ with
$\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$ is asserted, and the index formula
is left open. `rmk:direct-coverage-scope` is updated to say the same.

What remains asserted: the comparison of Isom sheaves on the presented objects is an isomorphism,
$\underline{\mathrm{Aut}}_{\mathfrak F_{\mathrm{pres}}}(B_f)=\mathrm{Stab}_{\widetilde G}(f)$, and
at the generic points that group is the Klein four $\{1,\iota,j,\iota j\}$ with
$(1,-1)\mapsto j$, $(\tau,-1)\mapsto\iota$, $(\tau,1)\mapsto j\iota$.

Everything of the larger target stays open: its essential image, automorphism sheaves, fppf descent,
diagonal and atlas; and intrinsic enriched images and 2-fibres, quotient descent, the larger fppf
comparison and the excluded walls.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches; one-page render: `Output created`, no Pandoc diagnostic;
fence depth 0, 15 blocks, no duplicate ids.
