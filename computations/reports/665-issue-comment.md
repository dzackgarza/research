Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Round three: the six proof corrections of the second review

Base revision `a69bab930d9138db8ae2edd908f0cc3eb8fd84f5`; new isolated worktree of the shared checkout; earlier runs `814b13bf` and `0b477f2e` are both completed and neither was advanced. This round runs as `e6979147` on the same objective and issue (run name `research-665-projective-coverage-repair2`, because `speckit-flow start` for the exact identity returns the completed `814b13bf`).

**1. Marked-period action direction.** Fixed. With $x'=h\cdot x$ the proof now chooses the isometry with $\gamma|_{T_{\mathrm{Co}}}=h^{-1}$, which exists because $h^{-1}\in H$; re-marking gives $h^{-1}$ acting on $h\cdot x$, that is $x$, and the label preservation is justified from the definition of $\Gamma_{\mathrm{lab}}$. The previous display was wrong as printed.

**2. Transport of the contraction.** Constructed. The contracted model is canonical rather than extra data: $c$ is proper and birational with $c_*\mathcal O_X=\mathcal O_{X^\sharp}$ — the contraction of the single $(-2)$-curve $E$ and an isomorphism off it — so it is the Stein factorisation of its restriction to $X\setminus E$, unique up to unique isomorphism; equivalently $X^\sharp=\operatorname{Proj}\bigoplus_{m\ge0}f_*h^m$ for the relative class $h=q^*h_S$ that the object carries (`thm:coble-relative-degree-two-contraction`, with the canonical representative of `thm:coble-branch-normalized-picard`). An automorphism $\sigma=(\sigma_S,\sigma_X)$ of $Y$ has $\sigma_X^*h=h$, acts on each $f_*h^m$, and functoriality of Proj gives $\sigma^\sharp$ with $c\,\sigma_X=\sigma^\sharp c$. The transport is then $\sigma\cdot(j,c)=(\sigma_Xj\sigma_X^{-1},\ \sigma^\sharp c\,\sigma_X^{-1})$, and the four items of `def:resolved-coble-cover-tuple` are checked for the result. With that, transitivity, the stabiliser identification and the index formula follow; the Klein-four inclusion and the $A$-invariance are unchanged.

**3. Relative fppf arrows.** Proved over a base. An isomorphism of the two algebras over $Y\times S$ is $g^*$ on $\mathcal O$ and, on the eigensheaf, a torsor under $\Gamma(Y\times S,\mathcal O^\times)$; flat base change from $H^0(\mathcal O_Y)=\mathbb C$, $H^1(\mathcal O_Y)=0$ gives $\Gamma(Y\times S,\mathcal O)=\Gamma(S,\mathcal O_S)$ as rings, so the scalar is a *unit of the base*, and the arrows over $S$ are $\widetilde G(S)=G\times\mathcal O_S^\times(S)$. The example over $\mathbb C[u,u^{-1}]$ is now part of the proof: $z^2=f$ and $z^2=uf$ agree fibrewise, are not isomorphic over the base, and become isomorphic after adjoining $\sqrt u$. The gerbe step is also stated: $\ker\pi=\mu_2$ is normal and acts trivially, $\widetilde G/\ker\pi=G\times\mathbb G_m$, and $V^\circ\to U$ is a $\mathbb G_m$-torsor.

**4. Generic stabilizer.** Re-proved by the unique-node geometry rather than by an exponent count, which was wrong: under inversion a monomial of $\mathcal O_Y(4,4)$ has exponent $4-i$, so "negative exponent" is not the obstruction. A component $z\mapsto s/z$ sends $p=(0,0)$ to a point at infinity, while the branch curve has exactly one node, at $p$, and a stabiliser preserves the singular locus, so it fixes $p$; hence no inversion occurs. The linear part is then excluded by the coefficient comparison as before.

**5. Scope of the 45 bound.** Restricted to what is true. The lemma now bounds the set of discriminant classes, $\abs{\mathcal C_{10A_1}}\le45$, and states explicitly that this does not bound the number of mirrors, with the reviewer's example: $v=e_3+e_4$ and $v'=e_3-e_4$ are primitive of square $-4$, have $[v/2]=[v'/2]$ since $v-v'=2e_4$, and cut distinct hyperplanes. The $121>45$ comparison uses only the class bound, and the corollary's use of a square-$(-4)$ mirror now cites the *definition* of $\mathcal C_{10A_1}$, not a converse.

**6. The $\mathcal C_2$ aside.** Corrected. The proof now says that uniqueness of the cover algebra determines the K3 surface and its covering involution only, and that the auxiliary involution $j$ is not part of an object of $\mathcal K_2$ or $\mathcal C_2$ and is not determined by $S$; its possibilities are `prop:second-involution-fibre`.

## Preserved

Geometric-point essential image and its $\mathcal C_2$ consequence, the classical counterexample and the 45-class bound, the single denominator and the nesting, the Klein-four inclusion, the corrected kernels, the split-cover arrow calculation, and the intrinsic $A\cdot v=0$ obstruction. The historical complete-centralizer and full-period assertions remain refuted.

## Checks

- `python3 scripts/docs_check.py --source`: the same 45 pre-existing findings as at the base, none on a touched page, none of the new references flagged.
- One-page render through the isolated `docs-lint` path (`DOCS_LINT=1 … --output-dir .tmp/lint3`): `Output created`, no Pandoc error.
- No whole-suite gate and no long computation.

## Still open in research#665

1. The forgetful maps to $\mathcal C_2/\mathcal K_2$ over arbitrary bases, descent of $j$ and $c$, the essential image as a substack, and the induced 2-fibres.
2. The full source and target automorphism groups, the map between them, and their automorphism sheaves.
3. Whether $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$, hence whether $T(Y)$ is a singleton.
4. The universal family over the direct locus with its relative divisors.
5. An actual geometric construction for the excluded square-$(-4)$ walls, with involutions, polarization, branch and contraction data, essential image and fibres.

Independent acceptance is a fresh review; nothing here certifies it and the issue is not closed.
