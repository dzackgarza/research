# Research #650: normal-klt/Type I restriction

## Result

For every actual generic-$U$ contracted stable family of `thm:coble-two-pair-arcwise-models`, including coefficient traits over extension fields of $\mathbb C$, a geometrically integral normal klt special surface gives potential good reduction of the prescribed generic canonical K3 cover. The pulled-back étale realization has zero monodromy logarithm after unipotent base change. On complex analytic arcs, the actual integral K3 VHS has Type I limiting monodromy.

A geometrically integral normal Type II or III endpoint is therefore strictly log canonical somewhere. Every strictly log canonical point lies off the effective branch divisor. Its germ is simple elliptic, cusp, or a finite quotient of one of these types.

The proposition is `prop:coble-normal-klt-contracted-typei` in `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`; the current research proof is `research/normal-klt-typei-restriction/proof.md`.

## Proof

Normality of the fibres, flatness and the uniformizer calculation give a normal total space. The generic relation $2K\sim0$ extends because the reduced integral special fibre is the only vertical prime and is principal. The relative dualizing sheaf therefore defines the algebra $\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T}$, flat over the trait. Its generic multiplication agrees with that of the prescribed cover after adjoining the square root of their constant ratio.

On geometric fibres the cover is $S_2$ and étale in codimension one, hence normal. The index-two point persists under specialization and prevents disconnection. The canonical sheaf upstairs is trivial. The finite-cover discrepancy formula takes klt to klt; integer discrepancies then give canonical, hence Du Val, singularities. Constancy of Euler characteristic gives $\chi=2$, and connectedness and Serre duality give $h^1=0$.

Artin's Theorem 2 gives simultaneous minimal resolution after finite extension. The resulting proper smooth algebraic space has K3 fibres, and its generic fibre is the prescribed K3 surface. Smooth proper base change kills inertia on $\ell$-adic cohomology. Universal Betti--étale comparison identifies this with the realization of the actual K3 local system and its Coble anti-invariant subsystem; complex analytic arcs consequently have finite integral monodromy and Type I limit.

For a normal Type II or III endpoint, non-klt and lc imply strictly lc. The divisor $\bar W_0$ is $\mathbb Q$-Cartier. A discrepancy-$(-1)$ divisor centred on its support has positive valuation on $\bar W_0$, contradicting log canonicity of $(Z_0,\varepsilon\bar W_0)$.

## Primary sources

- Clemens--Kollár--Mori, *Higher Dimensional Complex Geometry*, Definition 6.8 and Propositions 6.7--6.12, pp. 40--42: index-one covers, discrepancies and surface singularities [@CKM88, Definition 6.8 and Propositions 6.7--6.12, pp. 40--42]. Source text and PDF: `research/normal-klt-typei-restriction/work/sources/ckm.txt` and `ckm-1988.pdf`.
- [@Art74, Introduction and Theorem 2]: the resolution functor uses minimal resolutions on geometric fibres, and rational-double-point families admit simultaneous resolution after finite extension.
- [@LM18, §2.1, Theorem 2.4 and proof of Proposition 3.1]: proper smooth algebraic-space models, their unramified cohomology, and the Artin simultaneous-resolution step. Source: `research/coble-resolved-contracted-fibres/work/sources/liedtke-matsumoto-1411.4797.txt`.
- [@stacks-0BV8; @stacks-0C0Z]: relative dualizing flatness and fibre restriction; [@stacks-0C09]: openness of the relatively Gorenstein locus; [@stacks-0B9T]: constancy of Euler characteristic.
- [@AGV72, Exposé XVI, Theorem 4.1]: Betti--étale comparison on the algebraic complex charts of the universal family.
- [@AE23, Theorem 3.13]: the monodromy logarithm distinguishes the three Kulikov types. Source: `research/normal-klt-typei-restriction/work/sources/ae.txt`.

## Earlier review records

The acceptance reports in `research/normal-klt-typei-restriction/checks/4-model.md` and `5-read.md` concern the earlier proof in `checks/2-proof.md`. Its claim that Artin's resolutions may be nonminimal is superseded by the source identification above. The current proof also fixes the generic-cover multiplication and the coefficient-trait cohomology comparison. The earlier source-check output, review files and ledger retain their original contents.
