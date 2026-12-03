# Status: NOT YET — global dlt is decided by fixed-locus type; the full adapted classification is open

The original global-dlt question is resolved by a positive fixed-root theorem and a genuine empty-fixed-locus counterexample. The smoothed/direct-F4 candidate and its possible promotions also have precise acceptance-clause counterexamples. The full adapted/dlt model and stable component classification at cusp 245 are not constructed.

## Established results

1. **Global dlt under the original adapted-family hypotheses.** A nonempty fixed root implies condition (A). In Type III, the equivariant SNC Čech resolution over all irreducible strata identifies \(H^2(\mathcal O_{X_0})\) with cohomology of the dual sphere. Adjunction and equivariant Serre duality make the dual action orientation reversing; a central fixed point and [@CK94, Theorem 4.1] identify it with a reflection. Every edge between exchanged vertices is individually preserved, even when two components have several double curves. Its rational curve has a fixed point, and the tangent-eigenvalue argument forces that curve into the adapted divisor, a contradiction. Type II uses interval reversal. Thus the existing quotient calculation gives global dlt on such an actual adapted family. [@AEGS25, Example 4.16] still gives the proper empty-fixed-locus counterexample with nonnormal coefficient-one boundary. See checks/global-dlt-resolution.md. This theorem does not construct the required adapted family.

2. **Direct-F4 promotion counterexamples.** The displayed two-end F4 family cannot be compared to the accepted punctured K3 family by finite base change or generic-birational modification while preserving the generic pair. No displayed involution supplies a generic rational (-2)-fixed root. This defeats the genuine marked-family/direct-Coble and prescribed-generic-pair clauses for that candidate, not universal existence or the original global-dlt assertion. See `checks/scoped-f4-counterexample.md` and `checks/smoothing-counterexample.md`.

3. **Component period and abstract root contraction.** The normalized F4 conductor has its four distinguished coordinates yielding lambda=2 and j=1728. Promotion to an accepted realization with any other modulus is therefore impossible on this component, while the special case j=1728 remains open. Independently, B_kappa=R+kappa E0 is ample for 0<kappa<1 and gives a root-retaining abstract pushout distinct from the quarter-point contraction, which occurs at kappa=1. See `checks/component-period-counterexample.md`.

4. **Conductor transport needs adaptedness (`checks/conductor-local.md`)**. The swapped $t=yz$ chart has two conductor lines upstairs but $D_Z=\varnothing$ downstairs, despite no normalized-cover ramification. The old flat branch specializes as $2L$, so the exact relation is $K_X+D_X=q^*(K_Z+L)$, not an unrestricted normalized conductor formula. This chart violates adaptedness and condition (A), so it does not refute the fixed-root global-dlt result. The older `central-ramification-proof.md` has been restricted accordingly. The same report computes acquired $A_1$ branch discrepancy $-1/2$, the required resolved coefficient $(1+\varepsilon)/2$, the null quarter class at $\kappa=1$, and why no branch passes through the quarter point.

5. **Invariant stable Proj on the actual finite-extension family.** The prescribed two-labelled stable completion and its regular actions are supplied by ../669-marked-cusp245-arc/work/corrected-cusp245-marking.md, with full logarithm \(mN\) and all local indices recorded. A high plurilog Veronese has locally free sections and arbitrary base change by relative Serre vanishing; this proves the algebra hypothesis in checks/stable_proj.md for that stable family. Reynolds splitting and finite-group invariant theory give finite generation, flat projectivity, central fibre \(X_0/G\) and the relatively ample descended log class. The root cycle has positive stable log degree \(2b\epsilon(1-\kappa)\). Slc still requires the actual full branch/conductor representation. [@ABIP23, arXiv:2108.07402v2, Definition 2.7] requires marked support components to dominate the base, so a new central branch outside the old labelled closures obstructs identifying the raw quotient with the unchanged marked stable family.

6. **Monodromy comparison for the abstract F4 shape.** The retained Euler calculation gives \(24\), but the two-end Kulikov shape has primitive Type II count. The actual algebraic family has logarithm \(mN\), so a comparison of Kulikov models must also match \(m\); stable contraction can change component counts. The generic fixed-locus and reducibility obstructions in checks/log-monodromy-counterexample.md remain valid for every \(m\), independently of this necessary topological comparison.

7. **Root-purity countermodel (`checks/root-purity-k3-countermodel.md`)**. A flat projective quartic-K3 family contains a smooth rational twisted cubic on each punctured fibre, with hyperplane degree $3$ and square $-2$. Elimination gives its exact ideal and $I:t=I$ certifies parameter-torsion-free flatness. The central ideal decomposes as $(w,F)\cap(w^2,y,xw,x^2)$: the nonzero class of $w$ is killed by $(x,y,w)$, so the embedded module has length one at the node. Its pure central plane nodal cubic has arithmetic genus one, while total Euler characteristic is one. This defeats flatness, positive degree and canonical central K3 as a proof of pure genus zero or the divisorial/scheme comparison. The central quartic is irreducible with exactly two $A_1$ singularities. No prescribed Coble action, cusp marking or exact KSBA labels are present, so this does not decide the original full marked existence question.

## Retained verification record

The following records concern earlier computations and reviews. The current
source corrections did not rerun tests, checkers, builds or renders. The Type III
sphere proof and the revised stable-family dependencies are proved in their
owning notes, rather than inferred from the retained arithmetic outputs.

- Independent mathematical reading of AEGS Proposition 4.8 and Example 4.16 at the primary source, including the exchanged components, two-torsion conductor gluing, divisor-model hypotheses, slc and relative positivity.
- Independent mathematical reading of the F4 fixed-locus, adjunction, component-period, branch/conductor and stable-contraction arguments; no accepted-family smoothing was inferred from them.
- `interval_check.py`: exit 0, byte-identical interval output and all finite assertions passed.
- `verify_component_comparison.py`: completed successfully with byte-identical output, including lambda=2, j=1728, B_kappa positivity and the exact coefficient equality at kappa=1.
- `verify_fixed_family.py`: exit 0, all 10 checks passed and byte-identical output.
- `verify_smoothing_obstruction.py`: exit 0, byte-identical output with reciprocity, covariants, resultants and adjunction checked.
- `verify_local.py`: exit 0 with 34 exact checks and byte-identical output.
- `stable_proj_checks.py`: exit 0 with all exact checks and byte-identical output.
- `verify_scoped_counterexample.py`: exit 0 with 16 checks and byte-identical output.
- ABIP Definition 2.7 was independently read at source to verify the marked-support obstruction; the conductor counterexample was used to restrict the older formula rather than erase its support theorem.
- The Singular verifier reproduced ideal generation, quotient flatness, primary decomposition, torsion annihilation and central singularity computation; the independent Python verifier checked parametrization, generic determinants, adjunction, quadratic determinants and the embedded/genus arithmetic. Both exited 0 with byte-identical outputs.
- The incoming `verify_kummer_criterion.py` output records a zero exit for local normal forms, reflection powers, deck descent and intersection identities. The simultaneous-resolution proof is supplied in its owning note; the checker was not rerun during the source repairs.
- No suite, render, compilation or QC gate was run.

## Fixed divisors and simultaneous Kulikov realization

1. `checks/canonical-fixed-divisors.md` proves \(R=2H-E\), \(R^2=14\), \(R\cdot E=2\), \(g(R)=8\), and \(B_\kappa=(1-\kappa)R+\kappa(2H)\) ample for \(0<\kappa<1\). The two fixed divisors belong to the separate invariant types \((3,3,1)\) and \((11,11,1)\). Realizing their ordered pair in one divisor-\(\lambda\) family is the simultaneous recognizability problem.
2. The integral period condition is \(\psi((1+g)\Lambda)=0\). The reflected marking gives \((1+j)\Lambda\subseteq(1+\iota)\Lambda\), so covering anti-invariance implies del Pezzo anti-invariance on all finite components. The proof in `checks/arc-chamber-compatibility.md` constructs an integral preimage for every norm vector; rational eigenspaces and restriction to two-torsion alone do not suffice. The marked ample chamber, complete period map, limiting marking and descent cocycle still have to agree with the chosen arc.
3. Full-lattice primitivity of \(N_0\) gives \(m\) elliptic double curves for a Kulikov model with logarithm \(mN_0\) [@AE23, Theorem 3.13]. In `checks/typeii-central-constraint.md`, the component-exchange sign in Mayer–Vietoris is included. The actual genus-zero and genus-eight fixed curves exclude exchange of adjacent components: the horizontal fixed surface would otherwise have entire central fibre \(2D\), forcing genus one by proper flatness. Residues then give four fixed points on each preserved double curve. Thus the literal \(R_0+\kappa E_0\) avoids all strata on a supplied common regular model. Existence of that model with the literal divisor relatively big and nef remains required.
4. On a supplied \(G\)-regular Kulikov model with a relatively basepoint-free nef/big multiple, `checks/invariant-adapted-sections.md` constructs an invariant adapted product section. Its generic divisor is linearly equivalent to a positive multiple of \(R+\kappa E\); it need not equal that effective divisor. The marked surface and separate \(R,E\) labels are retained, but identification of its stable contraction with the prescribed labelled stable pair remains a comparison problem.
5. In `checks/crepant-chamber-obstruction.md`, the involution of \(xy=uv\) interchanges the two small crepant resolutions and has no regular lift to either. This is a counterexample to automatic lifting of a stable action, not an equation asserted on the chosen family. The full simultaneous regular nef Kulikov realization remains required.

The retained `checks/verify_adapted_reduction.py` output records its earlier
final zero exit and its arithmetic checks of divisor classes, integral
\(N_0\), and discriminant action. It was not rerun during the source
corrections. `checks/adapted-reduction-review.md` distinguishes that
recorded review from the corrected specialization and norm-image arguments.

## Integral representative of the actual algebraic cover

For the algebraic generic Horikawa fibre,
`checks/actual-arc-formal-double-cover.md` gives
\[
 F=t^vf,\quad f(0)\ne0,\quad
 \delta\equiv v\pmod2,\quad
 w=t^{(\delta-v)/2}z,\qquad w^2=t^\delta f.
\]
This is a projective flat model over the given trait, finite flat of degree
two over \(Y_A\), with both regular involutions and trivial relative
dualizing sheaf. The scalar change uses the same field \(K\) and preserves
the supplied logarithm \(mN_0\). Odd \(\delta\) gives a nonreduced central
fibre; for even \(\delta\), the central singularities depend on \(f(0)\).

ARC-SEMISTABLE requires the actual same-trait reduced-SNC \(K\)-trivial
model with both regular actions and the required adapted polarizer.
For the separate analytic contact-one arc, an exact-\(N_0\) formal or
algebraic realization is also required. Neither the scalar normalization
nor the existence of a projective analytic family removes the recorded
multiplier in the algebraic construction.

## Central branch multiplicities and monodromy

In `checks/kummer-root-criterion.md`, reduced central branch data with
only multiplicity-two singularities give a central cover with only
rational double points. Simultaneous resolution of the whole proper
family after a finite extension gives finite monodromy
[@Art74, Theorem 2]. The argument also applies to odd scalar-twist
parity after the quadratic extension. Therefore the actual nontrivial
unipotent logarithm \(mN_0\) forces a nonreduced branch curve or a point
of multiplicity at least three. This condition is necessary; the
actual coefficients, parity and singularities remain to be determined.

The persistent generic branch node extends to a singular section.
Blowing up that section preserves the dualizing class by ambient
adjunction, but degeneration of the special Hessian can leave a singular
total space. The note gives an explicit local example. Neither the
parity nor an arbitrary multiplicity-two singularity determines an
exact quadratic Kulikov base-change exponent.

For the supplied algebraic family, unipotence already gives a Kulikov
model over its trait [@HT17, Theorem 35]. Constructing one common regular
model for both involutions with the prescribed literal divisor
relatively big and nef remains required, with logarithm \(mN_0\)
unchanged. The analytic contact-one family has its separate
exact-\(N_0\) realization requirement.

## Exact remaining obligations

Supply an actual adapted/dlt model on an accepted marked degeneration, including full fixed loci and acquired ramification, normalized conductor and discrepancies, klt/slc, relative log positivity, stable relative Proj and genuine component-period/gluing data. Prove the generic-pair and base-change comparisons and give the four marked coordinates when asserted. The global-dlt theorem applies after the actual adapted family, regular action and nonempty fixed root are supplied; it does not construct that family. The F4 counterexamples do not decide another candidate or the special modulus 1728. The pure genus-zero root on the required stable model, its comparison with the regular or adapted root, the full quotient/conductor formula, and full Type II/III realization/exhaustion remain requirements of the original problem. The generic-invariance argument does not establish regularity on an arbitrary $A$-section model; separate $\mathbf Q$-Cartier extensions of $R,H$ on the stable model also require proof.
