Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-marked-to-algebraic-transfer`: the marked analytic tuple algebraizes

Native run `c449e772`. New `prop:marked-tuple-algebraizes`, on the moduli-functors page. The
determination: for $Y\in\mathcal K_2(B)$ over a finite-type $\mathbb C$-scheme with a finite étale
marking cover $B'\to B$ and marked periods in $O$, the analytic tuple of `thm:B24`/`thm:B25` over
$B'^{\mathrm{an}}$ is the analytification of an **algebraic** tuple over $B'$ satisfying the four
clauses, and it descends to $B$.

**The six steps, as required by the review of the first version.**

1. *The polarized-cover functor.* $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ is the closed subfunctor
   of $\underline{\mathrm{Isom}}(X,X)\times\underline{\mathrm{Isom}}(S,S)$ of pairs with $qg_X=g_Sq$,
   $g_X\iota=\iota g_X$ and $g_S^*h_S=h_S$; the last is closed because $h_S$ is a section of the
   separated relative Picard sheaf of the smooth projective quotient. Membership already gives
   $g_X^*h=h$, so no smaller subfunctor is introduced.
2. *Contraction first, then quasi-finiteness.* $E$ is exactly the curve family contracted by the big
   nef class $h$; the relative contraction $c:X\to X^\sharp$ is constructed first, with $h=c^*A$ and
   $A$ relatively ample read off the relative section ring of $h$, so $A$ is *not* presupposed from the
   analytic tuple. Injectivity of $c^*$ now comes from $c_*\mathcal O_X=\mathcal O_{X^\sharp}$ and the
   projection formula, not from rationality of the quotient; automorphisms preserving $h$ descend and
   fix the ample $A$, hence are finite. The full automorphism group is explicitly not asserted
   finite.
3. *The section is algebraic.* A section of a quasi-finite separated morphism is an open immersion
   (Zariski) and closed (separatedness), hence clopen; clopen subsets of the analytification of a
   locally finitely presented $\mathbb C$-scheme are analytifications of algebraic clopen
   subschemes. The closed conditions defining an admissible $j$ are verified analytically.
4. *The contraction.* $j$ preserves $E$, so it descends through the relative contraction of the
   relatively $(-2)$-curve $E$; $cj=\bar jc$ is the universal property, and both equivariances hold
   because $\iota$ preserves $E$ too; $h=c^*A$ with $A$ relatively ample.
5. *The fixed locus, clause 4, and the comparison isomorphisms.* $\operatorname{Fix}(j)$ is smooth
   over $B'$ by SGA 3, Exposé XII, Corollaire 9.8 (fixed scheme of a constant group of invertible
   order acting on a smooth family), hence a relative effective Cartier divisor flat over $B'$; the
   former constant-class argument is deleted. Clause 4 follows from $j^*h=h$ with $q^*$ injective and
   from the intrinsic ramification construction for the branch divisor. Over $B'\times_BB'$ the unique
   marked comparison isomorphism is algebraized by the same clopen-section argument applied to the
   relative Isom functor between the two pullback tuples, with $(j,c)$-compatibility included, and the
   algebraic cocycle gives finite étale descent to $Y$.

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
