Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-coble-polarization-descent`: the quotient family and its degree-two cover

Native run `c91851ef`. New `prop:presented-quotient-family`, on the moduli-functors page. It proves
the cover and quotient-family part of the conditions listed by the accepted conditional
(`direct-moduli-functors-arithmetic-groups-and-period-spaces.md`, item 3 of
`prop:enriched-two-fibres-over-a-base`) and records exactly which part remains.

**Proved.**

1. *The cover.* $q:X\to S=X/\langle\iota\rangle$ is **finite locally free of degree two**: $E\to B$
   is a conic bundle, hence smooth (item 2 of `thm:presented-universal-family`); at a point of $E$
   the involution acts by $+1$ on $E$, by $-1$ on the normal line and trivially on $B$, so in étale
   coordinates it is $(u,y,t)\mapsto(-u,y,t)$ and $q$ is $(u,y,t)\mapsto(u^2,y,t)$; off $E$ the
   action is free and $q$ is étale.
2. *The quotient family.* $S\to B$ is flat ($\mathcal O_S$ is locally the invariants under
   $\tfrac12(1+\iota)$, an $\mathcal O_B$-module direct summand of a flat module), smooth (local
   model along $E$, étaleness off it), proper ($X\to B$ proper with $X\to S$ finite surjective), of
   finite presentation (finite type over a locally Noetherian base) and projective (orbit products of
   sections of a relatively ample $L^N$ are invariant and embed $S$).
3. *Fibrewise canonical conditions.* $q^*K_{S_b}=\mathcal O(-E_b)$, so $|-K_{S_b}|=\emptyset$; and
   $q^*(-2K_{S_b})=2E_b$, so $-2K_{S_b}$ is the branch curve $q(E_b)$, a smooth connected rational
   curve because $\iota$ fixes $E_b$ pointwise, $q$ is injective there and $E_b\cong\mathbb P^1$. The
   uniqueness of the anti-bicanonical curve and rationality of the Coble surface are the classical
   statements cited (DZ99, Introduction; rationality and torsion-freeness recorded in
   `thm:direct-projective-essential-image(4)`).
4. *The degree-two class on each geometric fibre.* $h_b$ is $\iota$-invariant; since
   $\operatorname{Pic}(X_b)$ is free, the cokernel of $q^*:\operatorname{Pic}(S_b)\to
   \operatorname{Pic}(X_b)^\iota$ is killed by 2 (the norm of an invariant class squares into the
   image) and embeds in a free group, so it vanishes: $h_b=q^*h_{S,b}$, with $h_{S,b}^2=2$,
   $h_{S,b}$ ample, and $h_{S,b}\cdot K_{S_b}=0$ because $q^*K_{S_b}=\mathcal O(-E_b)$ and
   $h_b\cdot E_b=0$.

**Not proved, and named.** The *relative* class $h_S\in\operatorname{Pic}_{S/B}(B)$ with
$q^*h_S=h$ — of which (4) is only the fibrewise shadow — and the conditions on
$A_f=f_*\omega_{S/B}^{-2}$ required by `def:coble-surface-family` (invertibility with base change;
zero divisor of the evaluation map smooth and geometrically connected over $B$). Both are gluing
statements over the base; neither follows from the fibrewise computations, and the text says so. The
relation $q^*h_S=h$ is still not asserted to be sufficient, no normalized arithmetic quotient is
substituted, and no essential-image or 2-fibre conclusion is drawn.

Consistency: `thm:presented-universal-family(7)` now points at this proposition for flatness and
projectivity of the quotient family, and item 3 of `prop:enriched-two-fibres-over-a-base` no longer
says "none of (i)–(iii) is established" but records that (ii) is proved and (i), (iii) only in part.
`prob:B21`, `rmk:direct-coverage-scope`, the report status row and `open-questions.md` are updated to
match.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic.
