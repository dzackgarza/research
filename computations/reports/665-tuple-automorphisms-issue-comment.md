Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-geometric-tuple-automorphisms`: the four defects of the review repaired

Native run `e1d54145`. The review of `215e2f5d04fdd783bc268021579bf0b5644c8f22` returned NOT MET on
four defects. Each is repaired at its object; the descent to $g\in G(T)$, the rank-two
eigensheaf/unit computation and the formal index deduction are retained, now as parts of a complete
comparison.

**1. The target no longer asserts objects it has not built.** $B_f$ is now the *presented tuple*:
the data of items 1–4 of `thm:presented-universal-family` pulled back to $T$, together with the
quotient map $q:\widehat{\mathcal X}_T\to S_T$ onto the Coble quotient, which exists as the
categorical quotient of the finite group action. No class $h_S$ on $S_T$ is part of $B_f$, no
flatness or projectivity of $S_T\to T$ is asserted or used, and the theorem says explicitly that
$B_f$ is **not** claimed to satisfy the hypotheses of `def:resolved-coble-cover-tuple`. The two items
that are not established on the presented locus are left out of the definition rather than added
later as hypotheses.

**2. The original arrow is identified, not only its contraction.** The proof now has the three
steps that were missing. Off $E_T$ the contraction $c$ is an isomorphism, so $\sigma_X$ and the
canonical $\sigma_X^{\mathrm{can}}$ agree there; $E_T=\pi_T^{-1}(\mathcal E_T)$ is the preimage of a
Cartier divisor under the finite flat $\pi_T$, so its local equation is a nonzerodivisor and
$\widehat{\mathcal X}_T\setminus E_T$ is schematically dense for possibly nonreduced $T$; the target
is projective over $T$, hence separated. Hence $\sigma_X=\sigma_X^{\mathrm{can}}$ on the resolved
family. The quotient arrows then agree because $q'\sigma_S=\sigma_Xq=\sigma_X^{\mathrm{can}}q$ and
$q'$ is the categorical quotient of a finite group action, hence an epimorphism — so no flatness of
$S_T\to T$ is used. Surjectivity of the comparison is obtained from this, not from faithfulness.

**3. The scalar/involution dictionary is corrected.** $(1,-1)\mapsto j$,
$(\tau,-1)\mapsto\iota$, $(\tau,1)=(1,-1)(\tau,-1)\mapsto j\iota$: the lift of $\tau$ to
$L=\omega_Y^{-1}$ has local sign $+1$, so it is the deck element that is $j$ and $(\tau,-1)$ that is
$\iota$. The former $(\tau,1)\mapsto\iota$ is deleted.

**4. The two targets are distinguished.** $\mathfrak F_{\mathrm{pres}}$ is the groupoid of the
presented tuples $B_f$ with all their isomorphisms — the only object computed. $\mathfrak F_{\mathrm{all}}$
is named as the larger all-isomorphisms target of `prob:B21`, with objects over an arbitrary base not
restricted to the $B_f$, and item 4 states that its essential image, automorphism sheaves, fppf
descent, diagonal and atlas are all open and none is inferred from the covering-arrow quotient.

**Conditionality made explicit.** The $T(Y)$ deduction now states its hypothesis: it requires a class
$h_S$ on $S$ with $q^*h_S=h$ at a geometric point, which `thm:presented-universal-family(4)` does not
prove, and which is neither assumed nor used by the comparison itself. The scope remark in
`rmk:direct-coverage-scope` carries the same qualifier.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches and none naming the new block's citations as naming no
block; one-page render: `Output created`, no Pandoc diagnostic; fence depth 0, 15 blocks, no
duplicate ids.
