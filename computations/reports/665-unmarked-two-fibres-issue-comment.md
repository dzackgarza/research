Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-unmarked-two-fibres`: the essential image and the 2-fibres of the forgetful map

Native run `ac430d32`. New `thm:unmarked-essential-image-and-two-fibres`, on the moduli-functors
page, together with the matching line in `rmk:direct-coverage-scope`. The input is the accepted
`prop:marked-tuple-algebraizes`; nothing here re-derives it and nothing here is an unmarked
2-fibre computation in disguise.

**The result.** For $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ over a finite type $\mathbb C$-scheme,
with geometric periods in $O$ and a finite étale marking cover $B'\to B$ trivializing the local
system with marked periods in $O$:

1. *Essential image.* $Y$ lies in the essential image of $F:\mathfrak R_2\to\mathcal K_2$: the tuple
   produced over $B'$ by the accepted theorem descends along $B'\to B$ by its own conclusion, with
   the four clauses of `def:resolved-coble-cover-tuple` and underlying object $Y$. The locus is the
   period locus $O$; nothing is asserted outside it or on the excluded walls.
2. *The 2-fibre is a groupoid of descent data, with base change.* Since $\mathfrak R_2$ is an fppf
   stack, $F^{-1}(Y)$ is the groupoid of pairs $(\xi',\varphi)$ with $\xi'\in F^{-1}(Y_{B'})$ and
   $\varphi$ a descent datum whose underlying isomorphism is the canonical one on
   $Y_{B'\times_BB'}$, with the cocycle on the triple product. Objects, arrows and Isom sheaves are
   pullbacks and equalizers, so the formation commutes with arbitrary base change, and the arrows
   are all isomorphisms of lifts because they lie over $\mathrm{id}_Y$.
3. *Automorphism and Isom sheaves.* With $p:B'\to B$, $r:B''=B'\times_BB'\to B$ and
   $p_1,p_2:B''\to B'$,
   $p_*\underline{\mathrm{Isom}}_{B'}(\xi'_1,\xi'_2)\rightrightarrows r_*\underline{\mathrm{Isom}}_{B''}(p_1^*\xi'_1,p_2^*\xi'_2)$
   with the maps $\alpha\mapsto p_2^*\alpha\circ\varphi_1$ and
   $\alpha\mapsto\varphi_2\circ p_1^*\alpha$, and $\underline{\mathrm{Isom}}(\xi_1,\xi_2)$ is their
   equalizer, empty or a torsor under $\underline{\mathrm{Aut}}(\xi_1)$; $\underline{\mathrm{Aut}}$
   is the case $\xi_1=\xi_2$. Conjugation by $\varphi$ compares the two pullbacks and is not an
   endomorphism over $B'$. The map
   $\underline{\mathrm{Aut}}(\xi)\to\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ is injective with
   image the $(j,c)$-preserving automorphisms, fibrewise of index $|T(Y_b)|$; neither sheaf is
   asserted locally constant, so **no global index formula** is claimed: the index is a fibrewise
   count.
4. *Inertia and the pointwise-versus-global distinction.* The 2-fibre is a groupoid with inertia,
   not a set, and the complex-point set $T(Y_b)$ is not the set of object sections over a base.
   That this is not a technicality is exhibited: over $S=\operatorname{Spec}\mathbb C[u,u^{-1}]$
   the deck-marked covers $z^2=f$ and $z^2=uf$ are non-isomorphic over $S$ (an isomorphism of the algebras in that direction needs a
   unit with square $u$, and the units are the $au^m$), while at every geometric point they become
   isomorphic since $u$ is then a square. So an Isom sheaf is empty over $S$ and nonempty at every
   geometric point of $S$; the same conclusion is drawn for the 2-fibres of $F$, not inferred away.

**Not claimed.** No constant-family or geometric-point substitution, no enlarged all-isomorphism
stack, no arithmetic quotient and no normalized arithmetic restriction; every tuple clause,
including both equivariances and the fixed divisor, is retained in the descent data. Whether the
presented obstruction is realized inside $F^{-1}(Y)$ itself is the question whether $|T(Y_b)|>1$ for
some member, which is not decided in this volume. The arrow-class comparison behind $T(Y)$, the
larger fppf comparison and the excluded walls remain open, and research#665 is not closed.

Checks, in `computations/reports/665-unmarked-two-fibres-checks-run.txt`: `docs_check --source`
gives 45 findings, identical after sorting to a clean worktree at `fcd01f72`; both touched pages
render with `Output created`, no Pandoc diagnostic, no undefined macro; the theorem renders as one
ordered list of five items.
