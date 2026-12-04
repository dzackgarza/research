# research-665: presentation identification -- correction addendum, and the relative question

Run `66ee7d70`, work unit `research-665-presentation-identification`. This file replaces its earlier
version. The invariant proposed there is **withdrawn**: it computed the arithmetic genus of the nodal
branch on the *singular* model, not of the fixed curve on the resolved smooth K3 that
`def:resolved-coble-cover-tuple` requires. The evidence is kept, the conclusion is withdrawn, and no
determination of essential surjectivity is claimed.

## The corrected fixed-curve computation

On the resolved smooth K3 surface $X$ the fixed curve of $j$ is $R_X\simeq\widetilde B$, the
normalisation of the branch curve: connected and smooth of genus $8$. Its class is
$$[R_X]=2h-E,\qquad [R_X]^2=4h^2-4\,h\cdot E+E^2=16-0-2=14,\qquad R_X\cdot E=2h\cdot E-E^2=2,$$
using $h^2=4$, $h\cdot E=0$ and $E^2=-2$, and adjunction on a K3 surface gives
$2g(R_X)-2=R_X^2=14$, that is $g=8$.

On the singular model the branch curve $B\subset Y$ has $B^2=32$, $B\cdot K_Y=-16$ and
$p_a(B)=1+(32-16)/2=9$; the one ordinary node is what the resolution separates, and normalisation
lowers the genus by one, $9-1=8$, consistently. The node has **two separated branches** on the
resolution, so $R_X\cap E$ is a degree-two locus lying over the node, **not** two global sections;
the resolved curve $R_X$ is smooth and connected and has no second node.

In lattice terms the second involution has $S_{\mathrm{dP}}=U(2)\perp\ZZ\alpha$ with
$(r,a,\delta)=(3,3,0)$, so Nikulin's fixed-locus formulas give $g=(22-r-a)/2=(22-6)/2=8$ and $k=0$,
agreeing with the adjunction computation. This is the same one-node presentation that `thm:B24`
reconstructs on the whole period open $O$, and `prop:second-involution-fibre` gives the corresponding
cohomological uniqueness. Hence the fixed-curve type is **forced**, not free, and a counterexample
along "disconnected or different genus" cannot exist: it would need a second involution with
$S_j\ne U(2)\perp\langle-2\rangle$ while retaining both Coble labels and the required ample class.
That search is abandoned rather than pursued.

## The remaining question, stated as such

What is left is not pointwise. Essential surjectivity relative to an arbitrary locally Noetherian
base requires, fppf locally on the base:

1. an identification of the quotient $Y=X^\sharp/\langle j\rangle$ with the **constant** quadric
   $\PP^1\times\PP^1$ over that base, not merely fibre by fibre;
2. the identification of the involution induced by $\iota$ with the standard $\tau$, of the branch
   divisor and odd cover eigensheaf with $\omega_Y^{-1}$ and a section of the invariant $(4,4)$
   system, with base twists and ramification matching;
3. the unique node at a $\tau$-fixed corner with the other three corners off the branch, relatively;
4. comparison isomorphisms, their cocycle and effective descent for all of that data.

The pointwise reconstruction of `thm:B24` supplies none of 1--4: it is a statement at geometric
points with its own labelled hypotheses. The shape a counterexample must have is correspondingly
relative rather than pointwise: a family whose quadric bundle $Y$ is a nontrivial fppf form of
$\PP^1\times\PP^1$ --- every fibre presented, no global identification --- or, even if $Y$ is
isotrivial, a failure of effectivity for the descent datum of the presentation data (2)--(3). I have
not constructed either, and I do not claim one.

## Checks

Documentation workflow at this revision: the focused render of
`direct-coble-geometry.md` exits 0 with `docs-terms: 1482 term forms; 42 references verified`, and
`docs_check --source` reports no finding on any page of this unit. This report changes no page text,
so the accepted full-arrow, Picard, fixed-locus and all-isomorphism results are untouched.
