# research#650: original comparison obligations and corrected evidence

The two previously asserted marked-root refutations are withdrawn. Neither the ambient remarking argument nor the Type II ray calculation establishes the claimed geometric counterexample. The full A7 comparison remains required.

## Original questions retained

[Research#760](https://github.com/dzackgarza/research/issues/760) asks for the equivalence between stable-pair isomorphism and transport of the geometric additional root at a common marked cusp, including the converse, without fixing the remaining degeneration data. [Research#759](https://github.com/dzackgarza/research/issues/759) separately asks for recovery for degenerations that "differ only in their marked root". The geometric construction must make that comparison condition precise.

The converse with fixed monodromy cone or ray, polarized integral affine model, limiting mixed Hodge structure with extension data, and component/conductor gluing is an explicit constrained variant. It does not replace either original question. These distinctions are now recorded in `conj:no_moduli_loss` and `qst:cusp-five-stable-pairs` in [ksba.md](../../writing/coble/stable-limits/ksba.md), and in the [current mathematical record](../../research/ksba-comparison/proof.md).

## What the evidence establishes

The arithmetic partition of the three cusp-five roots remains $\{12\},\{13,14\}$ by `prop:coble-root-orbits-cusp-five`. The discriminant invariant has values $q_W(r_{12}/2)=1$ and $q_W(r_{13}/2)=q_W(r_{14}/2)=0$, including the stated sign and cusp-translation comparisons. This does not construct the additional root geometrically or compare stable pairs.

The first $12\leftrightarrow13$ matrix is an integral isometry of determinant $-1$, fixes $\delta$ and $\eta_5$, and lies in the full $O(T_{\mathrm{En}})$ stabilizer of $\mathbb Z\delta$. The [marking audit](coble_650-cusp-five-marking-audit-run.txt) finds discriminant-summand defects and places it outside $\Gamma_{\mathrm{En},2}$. It is not a permitted relative degree-two marking. Replacing it with an allowed ambient transporter does not prove the proposed forward counterexample: `prop:coble-ambient-marking-comparison` transports the perpendicular lattice and its stabilizer with the normal, and the two simultaneous period/normal pairs are one ambient orbit. The inverse-coordinate identity concerns $\delta$, not a geometrically realized additional root.

The two Type II vectors and their pairings, affine diagrams and survival calculation remain in `ex:coble-cusp-five-type-ii-rays`. The tube direction is the projected vector $\widehat\lambda_*=\lambda_*-\eta$. The old argument did not establish the required Coble Heegner intersections with unchanged stable component types $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$, or a geometric additional-root realization. Those are the missing steps. Different rays or elliptic moduli are allowed in the broader original #760 converse; variation alone is not a reason to dismiss these candidates.

The separate `prop:coble-type-ii-root-does-not-determine-pair` supplies actual contracted Type II stable pairs with different elliptic $j$-invariants and the same transported node class $[\pm\delta]$. It does not supply an additional $T_{\mathrm{Co}}$-root. That missing datum, rather than variation of $j$, keeps the result from deciding #760.

## Full compactification obligations

The normalized arithmetic restriction and normalized contracted stable-pair closure theorems remain in force. The direct ADE/dlt constructions, regular actions, quotients and contractions, component/conductor/gluing normal forms, and branch identifications before normalization remain required by `prob:restricted-semifan` and `prob:ksba_semitoroidal_comparison_residual`. #669 retains the actual degenerations. #671 Target B retains the direct projective comparison, agreement of the stable divisors with Heegner specialization, and all four period-map compatibilities.

The distinct `qst:coble-resolved-contracted-ksba-comparison` also remains required: extension of the birational correspondence between the two normalized KSBA closures in either direction; isomorphism or determination of exceptional loci and graph normalization; common stable reduction; the proposed relative log canonical model with coefficient $(1+\epsilon)/2$; component and conductor behavior; and independence from extensions and modifications or an actual counterexample.

The historical review suffixes and numerical outputs are retained with correction notices. The [corrected acceptance report](650-acceptance-item-by-item.txt) records their valid scope and withdraws the earlier geometric certification. Historical source checks and renders do not verify the withdrawn mathematics or establish completion of A7. This report correction claims no new numerical replay, issue closure, or completed compactification theorem.
