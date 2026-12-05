# Independent review, direction C — candidate a34fb4d3ee

## Verdict: NOT MET — acceptance item (3), exact essential image

**First precise gap.** In `writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md:511-514`, the converse starts with **any** enhancement satisfying the literal `def:resolved-coble-cover-tuple` and invokes `thm:direct-projective-essential-image(1)` to put its underlying geometric fibre in the presentation/period locus. That citation does not have the required scope. Its statement in `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md:172-183` defines its source as the groupoid of **resolved one-node invariant $(4,4)$ tuples**, and its proof at line 187 constructs such a tuple only after assuming the period lies in $O$. Thus it proves that the image of the narrower presented groupoid is $O$, not that an arbitrary allowed enhancement forces its underlying cover into $O$.

This distinction is essential for the literal definition. The candidate itself allows nonpresented enhancements and $j=\iota$ (`direct-moduli-functors-arithmetic-groups-and-period-spaces.md:198-204`). Moreover `direct-coble-geometry.md:537` expressly says that B24 does not treat arbitrary tuples with a second involution. Consequently the implication needed at lines 511-513 remains unproved; no actual counterexample is asserted here.

**Smallest needed repair.** Supply a geometric-point lemma for the full literal tuple definition: if any allowed $(j,c)$ exists (including nonpresented $j$ and $j=\iota$), then the underlying polarized cover has period in $O$, equivalently is isomorphic to an actual one-node presentation; prove this without circularly invoking the narrower essential-image theorem. Then its restriction to geometric points gives the desired converse. Until that lemma is proved, restrict the converse and theorem item (3) to the presented enhancement groupoid rather than claiming the exact image for all enhancements.

The report makes no edits, commits, pushes, workflow transitions, CI claims, or engineering-suite claims.
