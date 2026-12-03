Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Round four: the two residual proof defects of the third review

Base `a8d7250636162714941ee007ab96d5990c069bb6`; new isolated worktree of the shared checkout; runs `814b13bf`, `0b477f2e` and `e6979147` are all completed and none was advanced. This round runs as `a3e0e67e` on the same objective and issue.

**1. The false Stein assertion is removed; the Proj proof is the one used.**
The sentence claiming that $c$ is the Stein factorisation of its own restriction to $X\setminus E$ is deleted. The proof now runs as follows. Item 3 of `def:resolved-coble-cover-tuple` gives $h=c^*A$ with $A$ relatively ample on $X^\sharp$ — that is the only hypothesis. Take the canonical branch-normalized representative $L$ of $h$ (`thm:coble-branch-normalized-picard`) and a representative $\mathfrak a$ of $A$. Since $X^\sharp$ is smooth off its single $\frac14(1,1)$-type point and normal there and $c$ is proper birational, $c_*\mathcal O_X=\mathcal O_{X^\sharp}$, so the projection formula gives $c_*L^m\cong\mathfrak a^m$ for every $m\ge0$, and
$$
\operatorname{Proj}\bigoplus_{m\ge0}c_*L^m\;\cong\;\operatorname{Proj}\bigoplus_{m\ge0}\mathfrak a^m\;\cong\;X^\sharp
$$
with $c$ recovered as the section-ring morphism. The text says explicitly that this is the section-ring and uniqueness argument of `thm:coble-relative-degree-two-contraction` applied in the form in which its hypotheses hold here, with $c$ and $L$ in place of the surface morphism and $L_h$, and that the displayed $S\to Z$ formula of that theorem is not literally this morphism and is not quoted as such. An automorphism of the object acts on $c_*L^m$ up to scalars in each graded degree, Proj is unchanged by that, so $\sigma^\sharp$ exists with $c\,\sigma_X=\sigma^\sharp c$ and $(\sigma\tau)^\sharp=\sigma^\sharp\tau^\sharp$; the transported pair is checked against the four items, including that $h$ is the pullback of $(\sigma^\sharp{}^{-1})^*A$ through $\sigma^\sharp c\,\sigma_X^{-1}$. Transport, stabiliser and the index formula are retained with this source.

**2. The fppf statement is sheaf-valued, and the quotient claim is scoped.**
- The arrows over $S$ are now written $\widetilde G(S)=G(S)\times\mathcal O_S^\times(S)$ with $G$ the group scheme $C_{\operatorname{Aut}(Y)}(\tau)$. The text notes that this is not $G(\mathbb C)$ times base units and gives the review's own example: over $\mathbb C[u,u^{-1}]$ the family $(x,y)\mapsto(ux,y)$ is an element of $G(S)$ carrying the family of equations $f$ to $g_u\cdot f$.
- A new item (3) states the definition: the presented locus over $\mathbb C$-schemes has objects the sections $f\in V^\circ(S)$ of the fixed $L_S^2$ with one node per fibre, together with the double cover $\operatorname{Spec}(\mathcal O\oplus L_S^{-1})$ and its deck involution, and arrows $\widetilde G(S)$ — which item (2) identifies with the isomorphisms of those covers, over an arbitrary base.
- The item then says what is *not* asserted: that every double cover of $Y\times S$ carrying a $\tau$-lift is presented. Such a cover has eigensheaf $\mathcal M$ with $\mathcal M^{\otimes2}\cong\mathcal O(C)$, and nothing forces $\mathcal M$ to be $L_S^{-1}$ up to a pullback from $S$; when it is not, $C$ is not a section of $L_S^2$. Over a geometric point $\operatorname{Pic}(S)=0$ and there is no gap, which is why the pointwise results stand.
- The gerbe item and the deck-rigidification item are now stated about the presented locus of (3), and `rmk:direct-coverage-scope` gains a bullet recording the open comparison: the fppf-local transitions, their cocycle, and the effective descent of the cover, deck data and covering line for the larger moduli problem. `writing/open-questions.md` and the historical-refutation remark are scoped the same way. No place now claims the complete presented quotient for arbitrary fppf forms.
- The example $z^2=f$ versus $z^2=uf$ over $\mathbb C[u,u^{-1}]$ remains, and is compatible with the sheaf-valued statement: the two agree fibrewise and need a unit with square $u$ that the base does not have.

**Also corrected (wording).** $U$ is now defined as the union over the four fixed points of an open subset of the hyperplane of sections through that point, rather than as an open subset of the whole projective space; the inertia computation is unchanged.

The four repaired findings and every previously accepted pointwise result are untouched: marked-period injectivity with the $h^{-1}$ action, generic inertia, the 45 discriminant-class scope, the deck-only $\mathcal C_2$ clause, the geometric-point essential image and its $\mathcal C_2$ consequence, the classical counterexample, the denominator and nesting, the Klein-four inclusion, the corrected kernels, the split arrow computation and the intrinsic $A\cdot v=0$ obstruction.

## Checks

`docs_check --source`: the same 45 pre-existing findings as at the base, none on a touched page. One-page render through the isolated `docs-lint` path (`DOCS_LINT=1`, `--output-dir .tmp/lint4`) printed `Output created: ../../../.tmp/lint4/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.html` with no Pandoc error. No whole-suite gate, no long computation.

## Still open in research#665

1. Arbitrary-base families and 2-fibres.
2. Full automorphism groups and sheaves, and whether $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$.
3. The universal direct family with its relative divisors.
4. The actual excluded-wall replacement construction.
5. The comparison of the presented locus with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift, including the descent argument.

Independent acceptance is a fresh review; nothing here certifies it and the issue is not closed.
