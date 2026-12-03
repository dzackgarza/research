Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Round five: the three local corrections of the fourth review

Base `d9910520b373dce2a62fdd8891f4fe1bba006a71`; new isolated worktree of the shared checkout; runs `814b13bf`, `0b477f2e`, `e6979147`, `a3e0e67e` are all completed and none was advanced. This round runs as `a6584377` on the same objective and issue.

**1. Singularity type and representative (`prop:second-involution-fibre`, proof item 1).**
- The unique singularity of $X^\sharp$ is now described correctly: $c$ contracts $E$ to a single $A_1$ point (item 2 of `def:resolved-coble-cover-tuple`), so $X^\sharp$ is smooth away from that point and has an ordinary double point there, hence is normal. The $\frac14(1,1)$ type is *not* asserted here; it belongs to the Coble quotient $X^\sharp/\iota_{\mathrm{Co}}$, where the page's own local calculation puts it.
- The canonical branch-normalized representative is no longer invoked on $X$. It is stated that the representative needed is any line representative $L$ of $h$ on $X$, which is isomorphic to $c^*\mathfrak a$ for a representative $\mathfrak a$ of $A$ because $h=c^*A$; that `thm:coble-branch-normalized-picard` is a statement about the Coble quotient $S$ and is not needed.

**2. Arbitrary rescaling replaced by a line-linearized graded-algebra map.**
The sentence "Proj is unchanged by rescaling in each graded degree" is gone. Since $\sigma_X^*h=h$, the proof now *chooses* a line-bundle isomorphism $\sigma_X^*L\cong L$; it induces, degree by degree and compatibly with multiplication, a graded $\mathbb C$-algebra automorphism of $R=\bigoplus_mH^0(X,L^m)$, hence $\sigma^\sharp$ on $X^\sharp=\operatorname{Proj}R$; on a principal open $D_+(s)$ the induced map is the substitution from that graded map, so the canonical section-ring morphisms commute with it and $c\,\sigma_X=\sigma^\sharp c$. A different choice of line isomorphism differs by a scalar $\lambda$ and rescales the degree-$m$ summand by $\lambda^m$, which *is* graded and acts trivially on Proj; the text says explicitly that independent scalars in different degrees would not be graded and are not used. Composing the chosen isomorphisms gives $(\sigma\tau)^\sharp=\sigma^\sharp\tau^\sharp$. The transported pair is checked as before, including
$$
(c')^*\bigl((\sigma^\sharp{}^{-1})^*A\bigr)=(\sigma_X^{-1})^*c^*A=(\sigma_X^{-1})^*h=h
$$
for $c'=\sigma^\sharp c\,\sigma_X^{-1}$, so $h$ is the pullback of the relatively ample class $(\sigma^\sharp{}^{-1})^*A$ through $c'$. The orbit, stabiliser and index formula are kept with this proof.

**3. Covering-$g$ wording, and the example proved for all $(g,t)$.**
- The isomorphism is now said to *cover* an automorphism $g\in G(S)$ of $(Y,\tau)_S$ — a $g$-semilinear isomorphism of the algebras — and the text says that commuting with the projection to $Y\times S$ would force $g=\mathrm{id}$ and leave only the deck.
- The example $z^2=f$ versus $z^2=uf$ over $\mathbb C[u,u^{-1}]$ is now complete. For $f$ in the open subset of item (5), an isomorphism would give $g\in G(S)$, $t\in\mathcal O_S^\times(S)$ with $uf=t^2(g\cdot f)$; then $[g(s)\cdot f]=[f]$ at every point, so $g$ takes values in the stabiliser of $[f]$ in $G$, which item (5) computes as $\langle\tau\rangle$; a morphism from the connected $S$ to a constant finite group is constant, and $\tau$ fixes $f$, so $g\cdot f=f$ and $t^2=u$, which does not exist. This excludes every pair $(g,t)$, not only $g=\mathrm{id}$.

Preserved unchanged: the scoped presented-locus action groupoid and deck rigidification, marked-period injectivity, generic inertia, the 45-class scope, the deck-only $\mathcal C_2$ clause, the geometric-point essential image and its $\mathcal C_2$ consequence, the classical counterexample, the denominator and nesting, the Klein-four inclusion, the corrected kernels, the split arrow equation and the intrinsic $A\cdot v=0$ obstruction.

## Checks

`docs_check --source`: the same 45 pre-existing findings as at the base, none on a touched page. One-page render through the isolated `docs-lint` path (`DOCS_LINT=1`, `--output-dir .tmp/lint5`): `Output created`, no Pandoc error. No whole-suite gate, no long computation.

## Still open in research#665

1. Arbitrary-base enriched families and 2-fibres.
2. Full automorphism groups and sheaves, and whether $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$ (equivalently whether $T(Y)$ is a singleton).
3. The universal direct family with its relative divisors.
4. The larger fppf comparison: fppf-local transitions, their cocycle, effective descent, and comparison with all double covers of $Y\times S$ admitting a $\tau$-lift.
5. The actual excluded-wall replacement construction, with its involutions, replacement polarization, branch and contraction data, essential image and fibres.

The historical ordinary-centralizer and full-period formulations remain refuted. Independent acceptance is a fresh review; nothing here certifies it and the issue is not closed.
