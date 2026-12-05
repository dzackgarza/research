Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-general-base-local-objects`: the $(j,c)$-functor, and the three separate obligations

Native run `929d8ad3`. New `prop:general-base-local-objects`, on the moduli-functors page. The
question is the one left open by `prop:enriched-essential-image-sections(5)`; this unit does not
close it. It isolates what a representing scheme would supply — an fppf-local object only — and names
three separate obligations, of which representability with flatness, finite presentation and
surjectivity is only the first.

**The functor, with the complete data.** For $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ with
$h=q^*h_S$ and geometric fibres of period in $O$, $\mathcal J_Y(B')$ is the set of pairs $(j,c)$ with
$j\in\operatorname{Aut}_{B'}(X_{B'})$ and $c:X_{B'}\to X'^\sharp$ to a flat projective family, such
that all four clauses of `def:resolved-coble-cover-tuple` hold: commutation with $\iota$, the action
by $-1$ on each geometric fibre's holomorphic two-form, $j^*h=h$ with $h=q^*h_S$, $\operatorname{Fix}(j)$
a relative effective Cartier divisor flat over $B'$, $c$ fibrewise the contraction of the fixed curve
of $\iota$ to one $A_1$ point and an isomorphism elsewhere, equivariance of $c$ for both involutions,
$h=c^*A$ with $A$ relatively ample, and the induced involution on $S$ preserving $h_S$ and its branch
divisor. The fourth clause is retained as a condition, not deduced, and the two-form condition is
fibrewise.

**What is *not* proved about it.** It is not a locally closed subfunctor of the relative automorphism
functor — the contraction, its target and its conditions are extra structure, and no such
identification is shown — nor is it shown to be an fppf sheaf, nor is descent of the complete data
carried out.

**What is proved.**

1. At a geometric point $b$, $\mathcal J_Y(b)=T(Y_b)$ is nonempty when the period lies in $O$
   (`prop:enriched-forgetful-two-fibres(1)` with `thm:direct-projective-essential-image(1)`).
2. **Fibrewise nonemptiness does not give a section**: a quasi-finite nonempty morphism of
   $B$-schemes need not have one (a nontrivial finite double cover of $B$ has none). This is why the
   geometric-point computation cannot close the general-base assertion.
3. **A sufficient condition, with the mechanism.** If $\mathcal J_Y$ is representable by a
   $B$-scheme that is flat, locally of finite presentation and surjective, then it is itself an fppf
   cover of $B$, and the base change $\mathcal J_Y\times_B\mathcal J_Y\to\mathcal J_Y$ carries the
   diagonal section; the tautological pair over $\mathcal J_Y$ is then the required fppf-local
   object, natural under base change.
4. **Descent, image and 2-fibres from that point.** With local objects in hand, membership in the
   enriched essential image is decided by Isom-sheaf descent data, effectively descending along the
   fppf cover, which is `prop:enriched-essential-image-sections(3)`; the 2-fibre is then described by
   `prop:enriched-two-fibres-over-a-base(1)–(2)` with $\mathcal J_Y(B)$ as object set.

**What is missing — three separate things.** Representability of $\mathcal J_Y$ by a flat, locally
finitely presented, surjective $B$-scheme (which would give fppf-local existence only); a section of
the Isom sheaf of the two pullbacks over $J\times_BJ$ together with its cocycle; and effective
descent. "The exact residue" is therefore not representability alone, and no argument in the volume
supplies any of the three.

**Not claimed.** The quantifier over $B$ is kept. The completed presented family gives objects only
over the reduced presented opens; geometric-point and constant-family statements give none over a
general $B$; no arithmetic quotient, normalized restriction or unpolarized KSBA space is substituted.
The larger all-isomorphism target, the arrow-class comparison behind $T(Y)$, the larger fppf
comparison and the excluded walls remain separate obligations.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
