Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-marked-to-algebraic-transfer`: the marked analytic tuple algebraizes

Native run `c449e772`. New `prop:marked-tuple-algebraizes`, on the moduli-functors page. The
determination: for $Y\in\mathcal K_2(B)$ over a finite-type $\mathbb C$-scheme with a finite étale
marking cover $B'\to B$ and marked periods in $O$, the analytic tuple of `thm:B24`/`thm:B25` over
$B'^{\mathrm{an}}$ is the analytification of an **algebraic** tuple over $B'$ satisfying the four
clauses, and it descends to $B$.

**The five steps, as required by the coordinator's route correction.**

1. *The Isom functor.* For the projective flat finitely presented family $X\to B'$, the relative Isom
   functor is representable by a scheme locally of finite presentation over $B'$; $g^*h=h$ is an
   equality of relative classes and cuts out a closed subfunctor; and the analytification of the Isom
   functor represents the analytic isomorphisms of the analytified family (standard results on Isom
   functors and their comparison).
2. *Quasi-finiteness from the big-nef class, not from finiteness of $\operatorname{Aut}$.* $h$ is nef
   with $h^2=4$, hence big, so $h^\perp$ is negative definite on the Néron–Severi group by the Hodge
   index theorem. An automorphism preserving $h$ and commuting with $\iota$ preserves $E$, descends to
   $X^\sharp$, and satisfies $\bar g^*A=A$ because $c^*$ is injective on Picard groups of these
   rational surfaces; automorphisms fixing an ample class are bounded in the discrete group of lattice
   isometries, hence finite. The text says explicitly that the **full** automorphism group is not
   asserted finite.
3. *The section is algebraic.* A section of a quasi-finite separated morphism is an open immersion
   (Zariski) and closed (separatedness), hence clopen; clopen subsets of the analytification of a
   locally finitely presented $\mathbb C$-scheme are analytifications of algebraic clopen
   subschemes. The closed conditions defining an admissible $j$ are verified analytically.
4. *The contraction.* $j$ preserves $E$, so it descends through the relative contraction of the
   relatively $(-2)$-curve $E$; $cj=\bar jc$ is the universal property, and both equivariances hold
   because $\iota$ preserves $E$ too; $h=c^*A$ with $A$ relatively ample.
5. *The fixed locus and descent.* $\operatorname{Fix}(j)$ has smooth fibrewise divisors of constant
   class, hence is a relative effective Cartier divisor flat over $B'$; full markings remove
   automorphisms, so the pullbacks over $B'\times_BB'$ are isomorphic by a unique isomorphism and the
   cocycle over the triple product holds; effective descent along the finite étale cover gives the
   tuple over $Y$, so $Y$ lies in the enriched essential image.

**What is imported rather than proved.** Four standard results are used with their statements given in
the text: representability of the relative Isom functor for projective families and its
analytification comparison; Zariski's main theorem for sections; the relative contraction theorem for
$(-2)$-curves; and the flatness criterion by constant Hilbert polynomial. They are not in this corpus,
so they are named rather than cited by number.

**Not claimed.** No substitution of the full automorphism scheme, of the whole period-$O$ locus, of
geometric points, constant families, presented opens, arithmetic quotients or KSBA spaces. The
unmarked $2$-fibres are not asserted contractible: the descended tuple keeps its automorphisms.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
