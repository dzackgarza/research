# Current mathematical status

The original #760 equivalence between stable-pair isomorphism and geometric additional-root transport at a common marked cusp, including its converse without fixing the remaining degeneration data, is open. Original #759 separately retains recovery for degenerations that "differ only in their marked root". The explicit variant fixing the monodromy cone or ray, polarized integral affine model, limiting mixed Hodge structure with extensions, and component/conductor gluing is a constrained variant, not a replacement for either original question. The two arguments previously called counterexamples do not establish their refutation. The corrected statements and proofs are owned by [ksba.md](../../writing/coble/stable-limits/ksba.md), **conj:no_moduli_loss**; this directory records the calculations and the disposition of those arguments.

## Forward argument: the marking comparison

Use **prop:coble-ambient-marking-comparison**. An ambient marking with $h_0\delta=r_{12}$ sends the fixed Coble lattice $\delta^\perp$ to $r_{12}^\perp$. A transporter $a\in\Gamma_{\mathrm{En},2}$ taking $r_{12}$ to $r_{13}$ acts between those perpendicular lattices. The two simultaneous period/normal pairs are isomorphic in the ambient arithmetic quotient. Returning both to the fixed $\delta$-branch returns the same pair.

The distinct orbits of $r_{12},r_{13}$ under the original fixed $R_{\mathrm{gent}}$ are a valid arithmetic statement, proved in **prop:coble-root-orbits-cusp-five**. They do not turn a change of ambient marking into two geometrically distinct additional-root data. The inverse-coordinate identity and zero monodromy lengths supply no missing geometric realization.

The precise nearby cover-family, cusp, monodromy and class-level root data are **def:coble-additional-root-marking**. Their geometric realization and recovery are **conj:no_moduli_loss** and **qst:cusp-five-stable-pairs**.

## Reverse argument: arithmetic rays and the remaining geometry

The two primitive isotropic vectors and their root pairings are retained in [work/reverse-proof.md](work/reverse-proof.md). Their affine diagrams and survival in the AEGS coarsening are the arithmetic calculation **ex:coble-cusp-five-type-ii-rays**.

That example also supplies the corrected tube construction. Since $(f_0,\lambda_*)=1$, use $\widehat\lambda_*=\lambda_*-\eta$ in the orthogonal tube splitting. The published formula using $\lambda_*$ itself had $\Omega_*^2=m_*\log(t)/(\pi i)$ and was not a period. The longer draft had used projected classes; its remaining inference of the specified stable component types on the Coble Heegner intersection still required proof.

The exact intersection with the ambient component-type loci, the geometric meaning of the additional root, and the stable-pair comparison remain in **qst:cusp-five-stable-pairs**. The two rays have different monodromy data, which is allowed in the original #760 converse. Realizing the same geometric additional-root orbit on them and proving nonisomorphism of their stable pairs would refute that broader converse. Their different rays exclude them only from the explicit fixed-data variant; they are not a reason to dismiss them as candidates for #760.

The separate **prop:coble-type-ii-root-does-not-determine-pair** proves that the contracted Heegner root $\delta$ alone does not classify all stable limits: varying the Type II elliptic $j$-invariant gives nonisomorphic contracted stable pairs. Its proof supplies actual classical cover and polarization data from a finite-type Horikawa parameter family and applies stable reduction in the KSBA stack. It does not recover or geometrically realize an additional $T_{\mathrm{Co}}$-root. This missing root realization, rather than variation of $j$, prevents it from deciding the original #760 converse.

## Existing results and full remaining objective

The arithmetic root partition, cone calculation, and normalized contracted stable-pair closure theorem remain in force. The direct quotient, contraction, component/conductor/gluing classification, branch identifications before normalization, and comparison of the assigned divisors remain required by **prob:ksba_semitoroidal_comparison_residual** and **prob:restricted-semifan**. The direct projective comparison and all four period-map compatibilities of research#671 Target B remain separate requirements. The resolved-pair closure is a different moduli problem, as stated in **qst:coble-resolved-contracted-ksba-comparison**.

The run records in checks/ retain their original computational output and review verdicts. Correction notices distinguish those historical verdicts from the current mathematical conclusions. A computation or accepted review of either withdrawn argument does not discharge the original geometric assertion in [problem.md](problem.md).
