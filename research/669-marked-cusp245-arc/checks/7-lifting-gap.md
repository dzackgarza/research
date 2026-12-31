# Direction 2 review: geometric lifting and Kulikov model

## Verdict: gap at the function-field lifting step

The first gap in this assigned part is in `marked-cusp245.md`, section **“Why an actual marked arc exists”**, in the following consecutive claims (italics added only for emphasis):

> “Through $p$ choose an integral curve whose generic point lies in $U$ ... The open finite-type parameter family of one-node $\tau$-invariant $(4,4)$ sections **dominates $U$** ... **Therefore**, after a finite extension of the function field of the chosen local branch, the actual K3 cover, both regular involutions, exceptional root, resolution, and polarization lift to points of this parameter family and spread out over the punctured curve.”

Let $C$ be the selected normalized curve, $\eta=\operatorname{Spec}K(C)$, and $P\to U$ the finite-type Horikawa parameter map. The required input is
$$P_\eta:=P\times_U\eta\ne\varnothing.$$
Only then does a closed point of $P_\eta$ provide a point over a finite extension $K'/K(C)$. **Dominance of $P\to U$ says only that its image is dense; it does not say that $\eta$ belongs to the image.** Even the stronger statement that the image contains some dense open $V\subset U$ does not cover the generic point of a curve chosen before $V$ is imposed: the curve can lie in $U\setminus V$. If $P_\eta$ is empty, it remains empty after every field extension, so no cover, involution, root, or polarization is obtained by this argument.

The cited `prop:coble-type-ii-root-does-not-determine-pair` does not fill the missing hypothesis. At revision `57a72ee5a6d73d35393b5d82e6a048d4e0caf9e7`, its proof repeats the same sequence: choose the curves first, assert that the finite-type family “dominates $U$,” and infer a closed point over a finite extension of the generic function field. Also, `prop:coble-nodal-ksba-specialization` states its model at a **Picard-general point**; that is not a proof of coverage over the generic point of the already selected boundary curve. `prop:coble-polarized-actual-period-loci` distinguishes actual loci from the full arithmetic interior and does not state the needed surjectivity of this parameter map over $U$. Finally, `prop:one-node-period-image(2)`, even if imported as an additional citation, says only that the image **contains a nonempty Zariski-open subset**, which is still insufficient for the curve already selected.

Thus what is missing is pointwise coverage at $\eta$ (or an equivalent hypothesis placing this particular $\eta$ in the parameter map's image), not a universal family over the coarse moduli space and not any global Type II/III exhaustion theorem. Properness and surjectivity of $Y_{\rm con}\to$BB concern a different map and do not supply $P_\eta$.

This invalidates the subsequent application of AE23 as a proof of Theorem A: its required smooth resolved K3-cover family has not yet been obtained. It is not a counterexample to the existence of such an arc.

## Independent check of the later AE23 steps (conditional on the missing family)

I fetched and read the primary arXiv source **Alexeev–Engel, arXiv:2101.12186v3**, retained here as `AE23.pdf` and `AE23.txt`. The later reasoning does **not** have the frequently suspected $m=1$ defect:

* **Definitions 3.1–3.2.** A Kulikov model has smooth total space, $K_X\sim_C0$, reduced normal-crossings central fibre, and Kähler components. After finite base change and bimeromorphic modification, such a model exists from the stated projective input.
* **Definitions 3.10–3.11.** The line bundle on the punctured family must be relatively big and nef, with a relatively nef extension; the section divisor extends without vertical components, is relatively nef on the model, and its central restriction **contains no strata**. This is noncontainment, not an assertion of disjointness from double curves. For rational $0<\kappa<1$, a positive integral multiple of $B_\kappa=R+\kappa E$ supplies the required integral section/line-bundle formulation, once the actual family and its big-nef divisor are available.
* **Definition 3.12 and the following paragraph.** Starting with ADE K3 fibres, simultaneous resolution and a further finite base change give a divisor model; its stable extension is unique and base-change compatible. No global recognizability theorem is needed for this local assertion.
* **Theorem 3.13.** For Type II, $N^2=0\ne N$ and the invariant $\lambda\in\delta^\perp/\delta$ has $\lambda^2=0$; then its imprimitivity is the number of double curves. Here $(\lambda,\alpha_2)=1$ proves imprimitivity one even in an ambient integral quotient: $\lambda=k\mu$ modulo $\delta$ would force $k\mid1$. If the **total accumulated** reparametrization is $t=s^m$, then $T\mapsto T^m$ and $N\mapsto mN$, so the invariant is $m\lambda$ and the imprimitivity is $m$. This conclusion does not require $m=1$.
* **Proposition 3.3 and the Type II description following Theorem 3.5.** The dual complex is a segment decomposed into subsegments; therefore $m$ double curves give $m+1$ components. The double loci are elliptic (two disjoint elliptic curves on interior components), and the two ends are rational. Strictly, the rational-end assertion appears in the Type II paragraph after Theorem 3.5, rather than in the numbered Proposition 3.3 alone, but it is present in the same primary source.
* Base change does not create a problem for the marked vanishing assertion: $N(\alpha_{10})=0$ scales to $(mN)(\alpha_{10})=0$. The proof's refusal to retain a primitivity claim after reparametrization is consistent with the source, though in this special case the imprimitivity of $m\lambda$ is exactly $m$.

These checks validate the Kulikov combinatorics **only after** the missing lifted family is supplied; they do not cure the lifting gap above.

## Arithmetic artifact

Running `python3 ../../smx6h9o3i/m6/verify_cusp245.py` succeeded, and its output was byte-for-byte identical to the supplied `verify_cusp245.out` (`diff` produced no differences). This checks the displayed arithmetic only; it contains no curve-coverage or function-field-lifting certificate.
