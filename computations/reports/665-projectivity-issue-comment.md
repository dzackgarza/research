Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-quotient-family-projectivity`: projectivity of the quotient family

New `prop:quotient-family-projectivity`, on the moduli-functors page. It supplies the missing
projectivity from the list of `def:coble-surface-family` conditions.

**The argument.**

1. By `thm:presented-universal-family(4)` the class $A=2h-\alpha$ equals $\widehat\pi^*(-K_{\widetilde
   Y})$ and is relatively ample, so $\mathcal M=\widehat\pi^*(-K_{\widetilde Y})$ is a relatively
   ample line bundle on the resolved family, and it carries an $\iota$-linearization: $\iota$
   preserves the centre $\Sigma$ and the exceptional divisor $\mathcal E$, hence acts on the blow-up
   and on $-K_{\widetilde Y}$ through the canonical linearization.
2. **Only even powers are used.** At a fixed point $x\in E$ the action on a fibre is a sign, so on
   $\mathcal M^{\otimes 2n}$ it is $+1$: an invariant section of an even power may be nonzero at a
   fixed point, which is exactly what fails for an odd power. This is why no linearization with
   prescribed sign at the fixed locus has to be constructed, and why nothing here descends a class.
3. For $N\gg0$, $f_*\mathcal N$ with $\mathcal N=\mathcal M^{\otimes 2N}$ is locally free of finite
   rank with base change (cohomology and base change after Serre vanishing), and $(f_*\mathcal
   N)^\iota$ is a direct summand through the $\mathcal O_B$-linear Reynolds projection $\frac12(1+
   \iota)$, hence locally free.
4. Invariant sections separate orbits by products of translates, and directions by a product of
   translates away from $E$ and by the *sum* $t+\iota^*t$ at a fixed point — products vanish to order
   two there, so the sum is the correct device; its differential is $2d_xt$ on $T_xE$, the directions
   that survive in the quotient.
5. The resulting $\iota$-invariant morphism $X\to\mathbb P_B((f_*\mathcal N)^\iota)$ factors through
   the categorical quotient, is a monomorphism, and is proper because $S\to B$ is proper; a proper
   monomorphism is a closed immersion into a projective $B$-bundle. Hence $S\to B$ is projective.

**Not claimed.** No line bundle is descended to $S$, no class on $S$ is produced, $h_S$ is not
constructed, and nothing is said about the descent of $h$ or about the conditions on
$A_f=f_*\omega_{S/B}^{-2}$; those remain open. A linearization of $h$ itself is deliberately not
produced, so the 2-torsion obstruction recorded in `prop:presented-quotient-family(4)` is untouched.

Consistency: `prop:presented-quotient-family` item 2 and its proof now point at the new proposition
instead of disclaiming projectivity, its item 5 no longer lists projectivity as unproved, the
conditional proposition's status sentence and open list are updated, and `thm:presented-universal-
family(7)`, the $B_f$ description, `prob:B21`, `rmk:direct-coverage-scope`, the report status row and
`open-questions.md` say the same. No arithmetic quotient is substituted.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
