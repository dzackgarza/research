Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-coble-polarization-descent`: the five defects of the review repaired

The review of `d11f1d12996a008e05682245d60e7c6ba8f26ffe` kept the cover calculation, the invariant
algebra retraction, flatness, smoothness, properness and finite presentation, and asked for the
class/projectivity claims and the stale scope to be repaired rather than promoted. All five are
repaired.

**1. No ampleness of the descended class.** Withdrawn. Since $h_b\cdot E_b=0$ on the effective curve
$E_b$, a class $h_{S,b}$ with $q^*h_{S,b}=h_b$ **cannot** be ample: $q^*$ of an ample class is ample
and would give $h_b\cdot E_b>0$. The text now proves and asserts only **nefness** (a pullback of a
nef class under finite surjective $q$) and **bigness** (nef with square 2), which is what
`def:coble-family-degree-two` asks for; ampleness is stated to be impossible.

**2. The Picard-descent inference is withdrawn.** The norm identity gives only that $2[h_b]$ lies in
the image of $q^*$, so the obstruction is $2$-torsion; the text now says explicitly that a free
$\operatorname{Pic}(X_b)$ does **not** remove it, since an index-two subgroup of a free group has a
$\mathbb Z/2$ quotient. The existence of $h_{S,b}$ is no longer claimed; the numerical consequences
($h_{S,b}^2=2$, nef, not ample, big, $h_{S,b}\cdot K_{S_b}=0$) are stated as conditional on it.

**3. Correct citation for uniqueness and rationality.** `@DZ99, Introduction` is gone. The statement
now cites `lem:d0-coble-stack-in-involution-stack(2)`, with its hypothesis made explicit: the
invariant lattice of $\iota_b$ is $S_\Co$, of invariants $(11,11,1)$, so $(X_b,\iota_b)$ is an object
of the stack that lemma requires. Its item 2 supplies the nonsingular projective rational surface,
$|-K|=\emptyset$, $|-2K|=\{C_b\}$ with $C_b$ smooth rational of self-intersection $-4$ and the
branched double cover — and the independent computation $(2E_b)^2/2=-4$ agrees.

**4. No unlinearized ample class.** Projectivity is no longer claimed. The argument needs a
relatively ample class together with an $\iota$-linearization, so that sections and their translates
are defined and the invariant ones separate points and tangent vectors including at the fixed locus,
and at a point of $E$ the stabilizer may act on the fibre by $-1$, in which case every invariant
section vanishes there. The item was then titled "the quotient family, except projectivity"; after the projectivity proof was accepted it is titled "The quotient family".

**5. Scope made consistent**, in two rounds. `thm:presented-universal-family(7)` attributes
flatness, smoothness, properness and finite presentation to the proposition and keeps projectivity
open; item 3 of `prop:enriched-two-fibres-over-a-base` no longer says the quotient is projective or
that a degree-two class is supplied; `prob:B21`, `rmk:direct-coverage-scope`, the report status row
and `open-questions.md` say the same. On the reviewer's follow-up three further sentences were
corrected. Item 4 of `prop:enriched-two-fibres-over-a-base` no longer says "none of those hypotheses
is established": it records that (ii) is proved and that, of (i) and (iii), exactly the components of
`prop:presented-quotient-family` hold --- flatness, smoothness, properness and finite presentation of
the quotient family, its fibrewise canonical conditions, and the invariant nef class with its
2-torsion obstruction --- with projectivity, the relative class $h_S$, $A_f$ and the general-base
comparisons open. Its proof no longer lists flatness among the unproved hypotheses and points at
`prop:presented-quotient-family` for what is proved, leaving projectivity, the relative class and
$A_f$ open there. And the replacement-construction bullet of `rmk:direct-coverage-scope` no longer
lists "its quotient family" as not established; it lists the relative projectivity, the relative
class, the $A_f$ conditions and the later intrinsic-stack comparisons, and says the flat, smooth,
proper, finitely presented quotient family itself is supplied by the proposition. No arithmetic
quotient is substituted anywhere.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
