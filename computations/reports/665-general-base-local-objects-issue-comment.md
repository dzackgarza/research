Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-general-base-local-objects`: the general-base question reduced to flatness of the $(j,c)$-functor

Native run `929d8ad3`. New `prop:general-base-local-objects`, on the moduli-functors page. The
question is the one left open by `prop:enriched-essential-image-sections(5)`; this unit does not
close it, it reduces it exactly and states what is missing.

**The functor.** For $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ with geometric fibres of period in $O$,
let $\mathcal J_Y$ be the functor $B'\mapsto$ (pairs $(j,c)$ on $Y_{B'}$ satisfying the four items of
`def:resolved-coble-cover-tuple`, natural in $B'$). It is an fppf sheaf and a locally closed
subfunctor of the relative automorphism functor of $X$, cut out by $j^2=\mathrm{id}$,
$j\iota=\iota j$, $j$ acting by $-1$ on $\omega_{X/B}$, $j^*h_S=h_S$, $c$ the contraction of the
fixed curve $E$ of $\iota$, and commutation of $j$ with $c$.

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

**What is missing.** Neither representability of $\mathcal J_Y$ by a scheme nor its flatness and
finite presentation over $B$ is established for an arbitrary $Y$. That is the exact residue of the
general-base assertion, and no argument in the volume supplies it.

**Not claimed.** The quantifier over $B$ is kept. The completed presented family gives objects only
over the reduced presented opens; geometric-point and constant-family statements give none over a
general $B$; no arithmetic quotient, normalized restriction or unpolarized KSBA space is substituted.
The larger all-isomorphism target, the arrow-class comparison behind $T(Y)$, the larger fppf
comparison and the excluded walls remain separate obligations.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
