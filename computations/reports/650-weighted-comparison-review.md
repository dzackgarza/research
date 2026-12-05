# research#650 weighted comparison — correction disposition

Base: `7852c8a64cc4ad1b0e47f932e1ef6fc33c1a6122`.
Scoped problem: `qst:coble-resolved-contracted-ksba-comparison`, not completed A7, direct root realization, or #671 Target B.

## Proved and integrated so far

- On a fixed trait and fixed stable reductions, the common log-resolution argument identifies both stable relative Proj models, including normality, every exceptional discrepancy, Veronese indexing and refinement independence.
- The normalization restriction uses normalization adjunction/different and is exact for multiplicities of the full special fibre of M.
- ABIP independent reductions produce a proper normal weighted coarse model over the normalized graph; no finiteness or isomorphism of original closures is claimed.
- The exact normalized graph fibre criterion requires one reduction to factor through the other, or a curve killed by just one reduction.

## Two auditor findings about special-fibre multiplicities

The first auditor proposed adding `(2-m_k)` terms. The second independently refuted that proposal and its reasoning is the correct one. If `Phi=f_M^*(0)=sum_k m_k V_k`, then `K_{M/T}=K_M-Phi`, while `Phi|_{V_j}` is trivial in divisor class because `V_j` maps to the distinguished point of the trait. Consequently

    (K_{M/T}+V)|_{V_j}
      = K_{V_j}+(V-V_j)|_{V_j}-Phi|_{V_j}
      ~ K_{V_j}+sum_{k ne j} V_k|_{V_j},

without any `(2-m_k)` correction. Ordinary absolute adjunction and `K_{M/T}` must not be combined by subtracting the full special fibre twice. The surviving component has `m_j=1`, but nothing requires multiplicities at other components to be one. The current page restores the original multiplicity-independent formula and gives this cancellation explicitly. It names the exact different, using normality of the total space so no total-space double locus contributes along the special component.

## Other defects corrected after the audits

- Restored definitions of `U`, `Y_res`, `Y_con` before either is used.
- Changed `H` to the reduced sum of all horizontal primes exceptional over the generic surface, not an arbitrary containing divisor.
- Distinguished the canonical/stable model of `(S,c_1 C+eps W)` from the non-ample weighted pair on S itself; its generic pair is `(Z,eps Wbar)`.
- Made the local one-dimensional total-ring argument precise for normality; the residue after the uniformizer is the reduced zero-dimensional local ring.
- Chose `eps < eps' <= 1/2`.
- Cited ABIP Definitions 2.7, 2.11, 2.12, rather than calling a marked family just Definition 2.7.
- Replaced shorthand "empty first label" and "survives birationally" with standard zero-divisor and birational-map wording.
- ABIP theorems are cited by authors and exact numbered statements, directly read in the preprint. No new key was fabricated and no Zotero import was made; the named `zotero` platform service is unavailable.
- The projection question and full A7 remain explicitly open. ABIP's terminal map to the contracted model is alpha, not quasi-finite beta; alpha can have positive-dimensional fibres; raw and normalized graph fibres differ.

## Conditional cusp-specific normal forms

- On the generic K3 cover, $R_0=R-\bar C$. In a root-effective realization of the $A_3$ chain with $R\cdot C_i=0$ and the root curve actually represented by $C_{10}$, $R_0$ has degrees $(-1,2,-1)$ on $C_9,C_{10},C_{11}$. This is a proved obstruction to using the unchanged big-nef cusp-245 half-divisor section-ring construction. Its whole $A_3$-chain and affine null directions nevertheless have degree zero, so contracting only the root is not the required model.
- Under the common root-effective minimal-resolution and chain-supported-correction hypotheses, the exhaustive integer check over all $2^{15}$ subsets of an $A_{15}$ chain has exactly one admissible contraction: the two outer $A_7$ chains. The retained middle curve has square $-1/4$ and contracts back to the $c_1$ model. The coefficients are $\min(i,16-i)/8$, and the conductor and gluing are unchanged because that chain is conductor-disjoint.
- The normalized models are explicitly conditional: actual traits, regular direct involution, quotient conductor pushouts and traitwise section-ring base change remain open. They are not global normalized graph-fibre decisions and do not close direct ADE/dlt realization or A7.

Exact replays, all with exit status zero and byte-identical stdout to the committed transcripts:

- `python3 computations/reports/coble_650-root-wall.py`; replay SHA-256 `2da7c6ad04940413627230895a38c4e2636623640ea9ffcb0a9b5a51fc20b26f`.
- `python3 computations/reports/coble_650-cusp2-two-a7.py`; replay SHA-256 `24c331254e35b4f915e66a35c510dec1f2729f9d0362aaf9254bbd32204e54f3`.

The second computation explicitly enumerates all $32768$ subsets; it is not sampled or capped. It creates no trait, quotient, action or base-change theorem.

## Type II normal forms and limiting Hodge comparison

- On a smooth anticanonical single-rectangle end with big-nef $H$, every $H$-null curve avoids the four fixed points of the involution. The two options from adjunction are $(-1,1)$ and $(-2,0)$. A $(-1)$ curve through a fixed point is invariant. Contracting it gives a smooth isolated fixed image point with tangent action $-1$ in both directions; blowing up that point recovers the curve and makes it fixed pointwise, contradicting finiteness of the original fixed locus. Positive $H\cdot E$ therefore preserves the conductor $\mathbf P^1$, its four $A_1$ points, normalized gluing and Legendre modulus during actual stable contraction at $c_1$. The common $H$-degree rules out an asymmetric collapsed/retained conductor alternative without excluding entire component collapse.
- On a punctured generic-$U$ Type II trait, `thm:coble-equivariant-one-node-boundary` supplies the contracted singular arc and `thm:coble-boundary-integral-vhs` provides the intrinsic anti-invariant specialization local system and filtration. The vanishing-cycle complement carries the same integral Coble VHS and nilpotent-orbit LMHS as its resolved cover. The published proof of [@AEGS25, Theorem 5.9] then gives the same weight-one modulus from elliptic double curves or four branch points on rational conductors.  This fixes the earlier unsupported assertion that the nodal and resolved covers simply are the same Hodge structure family; it relies on the actual boundary comparison, not section-ring equality and not on naive $i^{-1}j_*$ base change.
- For an irreducible Type II family with the branch-marked resolved normalized limit constant, the lemma on finitely many admissible stable covers and its Hurwitz/purity applicability proof give only finitely many cover pairs. The argument uses finite étale covers of the fixed smooth complement, unique normalizations, and finitely many conductor involutions. It permits reflexive or nonflat covers; the earlier Picard-two-torsion classification did not. The fixed genus-eight ramification curve is recognizable by AEH Theorem 3.26; Definition 3.7 realizes its semitoroidal stable-pair space as a finite normalization of the stable-pair closure. Each fixed cover pair therefore has finitely many Baily--Borel images. The fixed positive class makes invariant-lattice monodromy finite, so the full and Coble anti-invariant Type II degenerations have the same saturated integral monodromy plane and elliptic modulus. Algebraicity and irreducibility then make the finite set of possible contracted moduli constant. The cusp class, represented by a chosen rational isotropic plane, and normalized component/conductor types are fixed after further shrinking; no global marking of the local system is asserted. Thus naive $j$-variation and comparison of $53$ with $54$ cannot exhibit the required nonfinite resolved-constant fibre. Opposite orientation compatibility, Type III and the fixed-$(J,j)$ normalized relative Proj limit calculations remain open.
- Replays: `computations/reports/coble_650-four-point-transfer.py` matches byte-for-byte with `coble_650-four-point-transfer-run.txt`; the independently repeated complete Type II ray enumeration in `coble_650-fixed-j-typeii-replay.txt` matches the accepted member replay byte-for-byte and has SHA-256 `a81b17f3267c151813116ba74794cd4482c3dc0b99d4fd6ccc1a4ec7e1b11c48`.

## Equivariance and normalized-gluing limitations

- The two-$A_7$ proposition has two specificity repairs after independent review: the degree vector has the correct 15 entries and the ampleness used for strict positivity outside the contraction is now an explicit stable-pair hypothesis. `A3` and `full A15` shortcuts give coefficient vectors $(0,-1,0)$ and $-E_8$, respectively.
- Conductor invariance additionally requires an **explicit interior/disjointness hypothesis**: every chain curve is disjoint from the conductor. The prior inference from crepancy and $D\cdot E_i=0$ alone was invalid since intersection coefficients can cancel while a curve belongs to the support. With this premise the normalized component/gluing conclusion is valid; without it, no such conclusion is drawn.
- The unique numerical two-$A_7$ contraction does **not** preserve the prescribed root reflection or its componentwise Coble composite: the discarded side-root span is not stable, and the retained middle curve is sent to a nonzero class or its negative. An actual direct model must permute components or contain additional effective components receiving those classes. This is `rmk:cusp2-two-a7-action-obstruction`; `python3 computations/reports/coble_650-root-mmp.py` replayed byte-identically, including the analytic recursive proof of the same two-$A_7$ candidate.
- A fixed normalized polarized component system permits only finitely many reduced-curve marked gluing isomorphisms and prescribed involutions, proved using the positive different and positive marked-curve degree. Therefore a graph fibre moving only reduced conductor/gluing data is impossible; normalized component moduli must vary. An ordinary pinch point has reduced conductor and is described by ramified gluing on its normalized conductor; it is not an example of nonreduced conductor gluing. Arbitrary nonreduced gluing schemes and nonreduced-base phenomena are distinct questions outside this reduced-curve assertion. This is `prop:coble-reduced-curve-gluing-rigidity`; `python3 computations/reports/coble_650-gluing-rigidity.py` replayed byte-identically. The small cusp-41 example has exactly three fixed-point-free two-torsion self-gluings.
- These are actual normalized component/conductor complement computations, not global graph-fibre decisions. They neither construct direct traits nor discharge traitwise section-ring base change, A7, direct root realization or #671 Target B.

## Final independent review outcomes

- The narrow ABIP/marking review returned VERIFIED. It checked Kollár Temporary Definition 4.2.4 and Theorem 4.4 alongside ABIP Definitions 1.3, 1.6, 2.7, 2.11, 2.12 and Remark 2.8. The page explicitly localizes to the smooth support locus before applying Theorem 4.4; it does not assert relative Cartierness globally.
- A separate whole-block review found no inference error and applied the fresh mathematical-auditor priming. It singled out only the shorthand "quarter singularity". The new text now says "cyclic quotient singularity of type $1/4(1,1)$", matching `prop:local-quarter`.
- Two DeepSeek attempts returned no accepted solution and no final mathematical report. They are not counted as independent passes. The successful final checks are the above Kimi reports plus independent source readings and the exhaustive exact replay records.
- The relative-marking review verifies that prescribed marked closures forget to the original manuscript closures. It does not claim that arbitrary alternate boundary decompositions are unique.
- The ABIP coarse-normalization statements were checked against the named numbered statements and direct quotient reasoning but no full independent Keel–Mori source review was performed.

## What is not accepted here

- No actual decision of either graph projection, no distinguishing Coble trait and no factorization has been found yet.
- No general test suite or render was run, following current `AGENTS.md` "Writing work is writing only" because those actions were not separately requested by name in this prose assignment. Only the scoped exact certificate scripts and their independent replays were run.
- No attempted special-fibre `(2-m_k)` correction is being published. The first round of the reviewed arcwise report is not being reused as mathematical authority after its multiplicity error.


## Merge-review repairs

The source now proves the two-A7 uniqueness by a positive-definite complementarity argument in addition to the historical enumeration. The fixed-j finiteness proof is the manuscript lemma on admissible stable covers and its Hurwitz/purity application, replacing the invalid Picard-two-torsion argument. The contraction argument and the ordinary pinch-point conductor terminology have been corrected above. These repairs do not promote the unresolved full graph comparison to a theorem.
