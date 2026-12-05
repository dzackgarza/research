# Verification: quarter-singularity + Du Val normalized graph fibres

## Result and exact scope

`prop:coble-quarter-ade-normalized-fibres` in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md` proves that, at every closed normalized contracted endpoint whose underlying stable pair has geometrically integral normal surface with exactly one $1/4(1,1)$ point and otherwise only Du Val singularities, the reverse normalized graph fibre is finite. At the corresponding resolved endpoint extracted from that same quarter point, the forward normalized graph fibre is also finite.

The proof supplies actual normalized stable families on every generic-$U$ trait, the recovered boundaries, and arbitrary-coefficient specialization after a sufficiently high Veronese. Both finite-fibre conclusions also give a common open subset of the normalized graph on which the projections are isomorphisms onto their open images. Type II/III, nonnormal or reducible endpoints, other non-Gorenstein singularities, global graph finiteness, unibranching, opposite-normalized-coordinate uniqueness outside that comparison, and full #650/A7 are not asserted.

## Main mathematical checks

* Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, is applied to the remaining rational double points after a finite base extension. Liedtke--Matsumoto, Proposition 3.1, was read for that exact application. The total resolution may be a regular proper algebraic space, and is not assumed projective or minimal.
* Hacking's equation (2.1) and the paragraph following Remark 2.1 give only the versal Q-Gorenstein family. Combined with the persistent non-Gorenstein section, the special-family computation is the same accepted Wahl extraction as the specimen; no Type II/III claim follows.
* Artin's special surface $S_0$ and the independently chosen minimal resolution $P_0$ are kept distinct, with $r:S_0\to P_0$. The class $H_0=r_*H_S$ is the integral Weil pushforward on the smooth $P_0$, hence an integral Cartier divisor; no line-bundle descent is asserted. Pushforward of principal divisors and $r_*r^*B=B$ give $2H_0\sim_{\mathbb Q}\lambda_0^*\bar W_0$. Integrality of intersections is asserted only for integral Cartier divisors and integral curves, not for every rational Cartier class.
* On minimal $P_0$, $K_{P_0}=-C/2$ follows independently from the global second-canonical relation and the Wahl/ADE discrepancies. The formula $D=2H_0-C/2$ has square $7$, meets $C$ with degree $2$ and is zero on the ADE curves. It is not asserted ample on $P_0$.
* For other curves: if $N^2<0$, adjunction gives $C.N/2\le1$ and $D.N\ge1$. If $N^2\ge0$, the projection $N_{\rm sp}=(p/2)H_0-(q/4)C$ satisfies $N^2\le p^2/2-q^2/4$. If $D.N\le0$, then $q\ge4p$ and hence $N^2\le-7p^2/2<0$, a contradiction. Descending this big nef class along the ADE curves produces an ample class on $X_0$ by Nakai--Moishezon.
* The actual reverse stable reduction is identified using the extracted family and the common log resolution. The forward increased-weight family is identified separately by the same common-resolution identity. For both coefficient classes, base change comes from a trait lemma using fibrewise $g_t$ with $L_t=g_t^*M_t$, $M_t$ ample, and $Rg_{t*}\mathcal O=\mathcal O$: Serre vanishing is applied to $M_t$ on the ample target, then Stacks 0B91 supplies finite-free positive graded pieces and arbitrary base change, degree-zero perfectness supplies degree zero, and the special ample section ring and Nakayama prove finite generation, flatness and the expected fibrewise contractions. No assertion about all reflexive pluricanonical powers is made.
* Finite preimages of unnormalized coarse classes under normalization control the graph fibres. Normalization injectivity is not assumed.

## High-weight repair required before renewed acceptance

The prior version invoked ample Serre vanishing on the extracted source even though the increased-coefficient class is null on the retained $(-4)$-curve. The replacement now proves the required higher-direct-image vanishing directly at the quarter germ: the vertex maximal ideal pulls back to $\mathcal O(-C)$, the exact sequence $0\to\mathcal O_C(4n)\to\mathcal O_{(n+1)C}\to\mathcal O_{nC}\to0$ gives $H^i(\mathcal O_{nC})=0$ for all $n\ge1,i>0$, and the theorem on formal functions (Stacks 02OC) plus faithful flatness of completion gives $R^ig_{t*}\mathcal O=0$. Proper birationality gives $g_{t*}\mathcal O=\mathcal O_{Z_t}$, hence $Rg_{t*}\mathcal O\simeq\mathcal O_{Z_t}$. The resulting high-weight relative Proj is constructed before it is identified with the actual contracted stable reduction.

The index-one-cover family is flat over the trait, not flat of rank two over the singular surface. After both finite-fibre conclusions, Stacks 0BFP(3) and normality give the actual common open-isomorphism consequence, with no unibranching or global claim.

The replacement independent review `smx74se42` accepted all three directions after complete reports and independent orchestrator checking: trait/base change (m1), quarter germ/integral/cover (m2), and graph scope/common open comparison (m3). The old gate is recorded as retracted, and the repaired proof received a new model-and-computation gate. See `research/quarter-ade-normalized-fibres/checks/14-model.md` and `14-read.md`.

## Independent reviews and corrections

The earlier `checks/2-proof.md` had a false D-positive-on-ADE assertion and an unexcluded negative-intersection case. The amended argument proves big-nef with exact ADE-null locus and descends it. An attempted transfer to Artin's minimal resolution incorrectly assumed pullback; it was replaced by the numerical $r_*H_S$ construction above.

`research/quarter-ade-normalized-fibres/checks/7-model.md` records the final numerical audit `smx6zopmu/m1`, which found no invalid inference in that new construction and the complete intersection/ampleness proof. The earlier independent family direction `smx6yomu8/m2` checked the Wahl extraction, reverse stability, forward log canonical model and arbitrary Veronese base change. The ledger gate is `PROVED` for this scoped goal and records the model checks explicitly; no aggregate `solved` label is used as evidence.

## Executed checks

`verify_intersection.py` from the first numerical reviewer was rerun, producing `ALL CHECKS PASSED` in `checks/intersection-final.out`: exact intersections including an ADE-null curve, the rejected D.N=-3 inequality example, and all sign checks in the corrected projection argument. No bounded enumeration is used as a classification proof; the controlling argument is the Hodge-index proof written on the manuscript page.

`python3 scripts/docs_check.py --source` exited 1. Its only finding on the modified polarizing-divisors page is the pre-existing inline URL at line 672. It reports no missing declaration or citation for the new proposition or Stacks reference. Output: `research/quarter-ade-normalized-fibres/checks/source-final.out`.

`python3 computations/reports/coble_650-quarter-ade-repair.py` passed in two byte-identical runs (`13-repair-computation.out`, `13-repair-computation-rerun.out`): thickening recursion, zero degree of the increased pullback, and the pinned base-versus-repair source regression. These are arithmetic/text checks, not cohomological or moduli evidence.

`python3 scripts/docs_check.py --source` exited 1; its only finding on the touched polarizing page is the same pre-existing inline URL at line 672, with no new finding on the repaired block. See `13-source.out`.

`git diff --check` passed. No general render, engineering suite, Lean build, or CI was run. The separate `prop:coble-normal-klt-contracted-typei` now identifies the period-monodromy scope of normal klt contracted limits: potential good reduction and Type I only. A genuine geometrically integral normal Type II/III endpoint must be strictly lc somewhere off the effective branch support. This is a necessary search restriction, with no endpoint construction and no change to the global or zero-degree objectives.

The general Type II/III question remains open.
