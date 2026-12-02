# Research notes

## Objects and the geometric question

The current family data and equivalence are **def:coble-additional-root-marking** in [ksba.md](../../writing/coble/stable-limits/ksba.md): a classical degree-two Coble cover family, its contracted-pair stable extension, nearby integral marking, the logarithm $N$ of unipotent monodromy, cusp $I$, and an additional root class modulo $I$ and sign. Class-level monodromy compatibility is $(\exp N-1)w\in I$; a monodromy-invariant lift additionally requires $Nw=0$.

The geometric subcategory furnished by the intended vanishing-cycle, component, conductor or branch construction remains to be constructed. **conj:no_moduli_loss** retains the original #760 equivalence at a common marked cusp, including its converse without fixing the other degeneration data, and the separate original #759 recovery question for degenerations that "differ only in their marked root". The explicit converse fixing the monodromy cone or ray, polarized integral affine model, limiting mixed Hodge structure with extensions, and component/conductor gluing is a constrained variant; it does not replace either original formulation. The transported node root $\delta$ is separate, by **prop:coble-marking-class-is-heegner** and **prop:marking-line-no-coble-lift**.

## The two ambient remarking attempts

The first matrix in work/remarking_witness.py is an integral isometry fixing $\delta$ and $\eta_5$ and interchanging $r_{12},r_{13}$, but it does not belong to $\Gamma_{\mathrm{En},2}$. Its form and discriminant calculations are retained in the raw reports. It therefore cannot be used as a relative degree-two marking.

Replacing that matrix by an allowed ambient transporter does not complete the argument. For $h_0\delta=r_{12}$ and $h_1=a h_0$, the simultaneous period/normal pairs are related by $a\in\Gamma_{\mathrm{En},2}$. Their perpendicular lattices are $r_{12}^\perp$ and $r_{13}^\perp$. **prop:coble-ambient-marking-comparison** proves the precise quotient equivalence and conjugation of stabilizers. The smaller group acting on the original fixed $\delta^\perp$ cannot be substituted for these transported stabilizers.

The finite discriminant invariant is unchanged: **prop:coble-root-orbits-cusp-five** separates $\{12\}$ from $\{13,14\}$ under the actual classical $\Gamma_{\mathrm{Co},2}$, including signs and cusp translations. This supplies arithmetic orbits, not their geometric realization.

## Folded lengths and the AEGS example

The corrected dictionary sends printed labels $(11,12,13,14)$ to K3 nodes $(16,17,18,19)$, with lengths $(0,0,0,2)$ in AEGS Example 4.14. The earlier $(1,0,0,0)$ list was an indexing error. The exact record remains checks/2-compute.md and the referenced computation output.

Zero monodromy lengths at labels $12,13$ do not establish a period equation $(\omega,r)=0$ or realize an additional geometric root. AEGS Example 4.14 supplies an Enriques Kulikov/dlt/stable model. Identifying an appropriate Coble specialization requires the extra period and family argument retained in **qst:cusp-five-stable-pairs**.

## Retained Type II calculations

The vectors
$$
\lambda_A=(2,2,7,7,-4,4,6,8,6,4,2,1),\qquad
\lambda_B=(2,2,6,7,-4,3,5,6,4,3,2,1)
$$
are primitive, isotropic, and orthogonal to $\eta_5,\delta,r_{12}$. Their complete ordered-root calculation is retained in [work/reverse-proof.md](work/reverse-proof.md) and the raw report. The zero-pairing diagrams are
$$
\widetilde C_6[1,2,3,4,10,11,12]+\widetilde C_2[6,7,13],
\qquad
\widetilde C_4[1,2,10,11,14]+\widetilde C_4[4,5,6,12,13].
$$
The earlier proposed diagram that omitted label $13$ and treated $6,7$ as isolated vertices is superseded by these complete zero-pairing diagrams. Their relevance and survival are **ex:coble-cusp-five-type-ii-rays**.

The same source proves the tube construction with
$$
f_0=(e+f)/4-\eta_5/16,\qquad \widehat\lambda_*=\lambda_*-\eta_5.
$$
The projection is essential because $(f_0,\lambda_*)=1$. The longer draft used the projected classes $u_*$; the published formula omitted that projection.

The older Type III candidate $(24,24,45,47,-48,-6,0,-10,-12,-12,-10,-6)$ and its recorded square $172$ remain in the computation reports. No stable-pair realization or comparison is inferred from that candidate here.

## Geometric deductions still required

The Type II arithmetic calculation does not prove that the Coble Heegner intersections meet the ambient loci with unchanged stable component configurations $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$. That intersection and contraction question remains **qst:cusp-five-stable-pairs**, as does geometric realization of the additional root. The two rays have different monodromy data, which is allowed in the original #760 converse. Realizing the same geometric additional-root orbit and nonisomorphic stable limits on them would refute that converse; the differing rays exclude them only from the explicit fixed-data variant.

**prop:coble-type-ii-root-does-not-determine-pair** gives the separate actual-family result obtained by varying $j$. Its proof uses the classical Horikawa parameter family, curve selection, finite base change and the proper stable-pair stack. The common root in that statement is $\delta$; no geometric additional root is supplied. That missing root, rather than variation of $j$, prevents it from resolving the broader additional-root problem.

The normalized contracted closure remains identified by **cor:coble-polarized-semitoroidal-closures**. The direct quotient/contraction and component/conductor/gluing comparisons, the possible identifications before normalization, and research#671 Target B retain their original obligations. Historical review verdicts in checks/ are preserved with correction pointers; their former acceptance does not supply a missing geometric theorem.
