# Source and hypothesis notes

The family $(\mathcal Z,\varepsilon\overline{\mathcal W})\to T$ and its generic locus $U$ are those of `thm:coble-two-pair-arcwise-models`. Write $T=\operatorname{Spec}A$ and $K=\operatorname{Frac}A$. The normal-klt proposition includes coefficient traits over extension fields of $\mathbb C$ and their finite extensions.

## Relative canonical cover

Normal surface fibres are Cohen--Macaulay. Flatness over the trait and the uniformizer calculation at the generic point of the reduced integral special fibre give a normal total space. A rational function for the generic relation $2K\sim0$ differs from $2K_{\mathcal Z/T}$ by an integral multiple of the principal special fibre. Hence $\omega_{\mathcal Z/T}^{[2]}\simeq\mathcal O_{\mathcal Z}$.

The relative dualizing sheaf is flat over the trait and restricts to the fibre dualizing sheaves [@stacks-0BV8; @stacks-0C0Z]. Its square trivialization restricts on the relatively Gorenstein locus and extends reflexively over each normal fibre. Openness of that locus keeps the specialization of the generic non-Gorenstein section non-Gorenstein [@stacks-0C09]. Each fibre consequently has an index-two point.

The multiplication defines $\mathcal V=\operatorname{Spec}_{\mathcal Z}(\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T})$, flat over $T$. Its generic multiplication differs from that of the prescribed canonical cover by a constant $c\in K^\times$. Adjoining $\sqrt c$ identifies the two covers. On each geometric fibre the algebra is $S_2$ and étale in codimension one, hence normal. A disconnected degree-two cover would have two degree-one components, each isomorphic to the normal base, contradicting the connected index-one cover at an index-two point.

Clemens--Kollár--Mori, *Higher Dimensional Complex Geometry*, Definition 6.8 and Propositions 6.7, 6.9--6.11, pp. 40--42, give the index-one cover and finite-cover discrepancy comparison [@CKM88, Definition 6.8 and Propositions 6.7, 6.9--6.11, pp. 40--42]. A klt surface has a klt index-one cover; its integral discrepancies are nonnegative, so Proposition 6.10 makes it Du Val. The Gorenstein points satisfy the same discrepancy calculation. Primary text: `work/sources/ckm.txt`; PDF: `work/sources/ckm-1988.pdf`.

## Smooth proper K3 model and monodromy

Connectedness and the tautological trivialization give $\omega_{V_s}\simeq\mathcal O_{V_s}$. Flat proper constancy of $\chi$ gives $\chi(\mathcal O_{V_s})=2$ on both fibres [@stacks-0B9T], and Serre duality gives $h^1=0$. The minimal Du Val resolutions are crepant and preserve these cohomology groups.

Artin's resolution functor requires minimal resolutions on every geometric fibre [@Art74, Introduction]. The relative singular locus of $\mathcal V/T$ is finite because the family is proper and the fibres have only rational double points. Theorem 2 then gives a simultaneous resolution after finite extension, as a proper smooth algebraic space over the trait; see also [@LM18, proof of Proposition 3.1]. The generic-cover identification above and uniqueness of the minimal resolution identify its generic fibre with the prescribed K3 surface.

Smooth proper base change gives trivial inertia on the $\ell$-adic cohomology after that extension [@LM18, Theorem 2.4]. The source is `../coble-resolved-contracted-fibres/work/sources/liedtke-matsumoto-1411.4797.txt`, §2.1--2.2 and the proof of Proposition 3.1. On algebraic complex charts, [@AGV72, Exposé XVI, Theorem 4.1] identifies the étale realization with the integral K3 local system tensored with $\mathbb Z_\ell$, compatibly with the involution. The étale sheaf pulls back to every coefficient trait; on complex analytic arcs the comparison gives finite integral monodromy. `thm:coble-boundary-integral-vhs` identifies the actual Coble subsystem and Hodge filtration. The zero logarithm gives Type I on those analytic arcs [@AE23, Theorem 3.13]; primary text: `work/sources/ae.txt`, §3C.

## Strictly log canonical points and the branch divisor

The normality and second-canonical argument also apply when the normal endpoint is not klt. Log canonicity of the stable pair then makes its underlying surface log canonical. Clemens--Kollár--Mori, Proposition 6.12, p. 42, classifies its strictly log canonical germs as simple elliptic, cusp, or finite quotients of those types [@CKM88, Proposition 6.12, p. 42].

Both $K_{Z_0}$ and $K_{Z_0}+\varepsilon\bar W_0$ are $\mathbb Q$-Cartier, hence so is $\bar W_0$. If a discrepancy-$(-1)$ divisor $E$ is centred on its support, a positive Cartier multiple of $\bar W_0$ has positive valuation along $E$. The pair discrepancy is then $-1-\varepsilon\nu_E(\bar W_0)<-1$, contradicting log canonicity.

## Earlier source interpretation

The reviews and outputs in `checks/` concern the earlier proof. Their replacement of Artin by Wahl relied on the incorrect assertion that Artin's simultaneous resolution could have nonminimal geometric fibres. Artin's introduction imposes minimality in the resolution functor used by Theorem 2. The current proof uses that theorem, fixes the generic-cover multiplication, and distinguishes the étale realization on coefficient traits from the integral VHS on complex analytic arcs.
