# A compatible cusp-245 marking, with the actual logarithm after base change

## Result

I construct a single K3 cohomology marking on a genuine one-node K3-cover degeneration at the cusp-245 Type II stratum.  It carries the effective covering-fixed curve to the cusp-2 Sterk root `alpha_10`, and simultaneously carries a rank-two Type II logarithm commuting with the actual covering involution.  The normalization is stated without asserting an uncomputed contact exponent or hiding ramification.

**Theorem (finite-base-change form).**  There are a genuine resolved one-node Horikawa K3-cover degeneration, its two regular commuting involutions, its degree-four class and its flat effective exceptional curve, a stable completion over a trait, and a reference-fibre integral K3 marking
\[
 m:H^2(X_{t_0},\mathbf Z)\xrightarrow{\sim}L_{K3}
\]
with the following properties.

1. If \(D\subset X_{t_0}\) is the pointwise covering-fixed exceptional curve, then
   \[
   m([D])=\alpha=\alpha_{10},
   \]
   where \(\alpha_{10}\) is Sterk's cusp-2 white root (equivalently, the cusp root transported below from the AEGS central node).
2. On the same marked anti-invariant local system there are the explicit primitive arithmetic Type II logarithm \(N_0\) below and a positive integer \(d\), recording the AE23 restricted-translation exponent together with all ramification of the required family lifts and stable completions at the chosen boundary point, such that the actual logarithm of oriented Gauss--Manin monodromy on the final arc is
   \[
   \boxed{N=dN_0.}
   \]
   The cusp invariant is correspondingly \(d\lambda\).  The operator \(N\) is integral, skew, has rank two and \(N^2=0\), and shifts the actual Hodge filtration by \(-1\).
3. For the actual covering involution \(I_{\rm Co}\), and in fact also for the reflected one-node del Pezzo involution \(I_{\rm dP}\),
   \[
   [N,I_{\rm Co}]=[N,I_{\rm dP}]=0.
   \]
4. With \(H=m(c_1(\mathcal H_{t_0}))\),
   \[
   N\alpha=0,\qquad H\cdot\alpha=0,\qquad NH=0.
   \]
5. The two involutions extend regularly to the stable completion.  The pure one-dimensional part \(D_0\) of the central marked exceptional cycle is a nonempty effective cycle, invariant under the second involution and contained pointwise in the fixed locus of the covering involution.  The limiting numerical polarization is obtained from the same relative divisor classes.

Here \(m\) is a reference-fibre marking together with its Gauss--Manin transport, not a flat trivialization of a local system with nonzero monodromy.

No coefficient-one assertion is made for the initial branch or after the function-field lift: the actual final-family logarithm is \(dN_0\), not automatically \(N_0\).  Ordinary contact with the discriminant does not determine the AE23 restricted-translation exponent; that exponent is included in \(d\), not set equal to one.  No irreducibility, genus-zero assertion, central conductor computation, or no-new-central-ramification assertion for \(D_0\) is used or made.

## 1. The corrected root and cusp plane

### 1.1 The actual one-node labels

Use the corrected theorem `thm:reflected-pair-integral-gluing`.  It applies to every actual member of `prop:tuple-of-the-construction` and gives an integral K3 marking carrying
\[
 (H,[D],I_{\rm Co},I_{\rm dP})
 \longmapsto(H,\alpha,s_\alpha I_{\rm En},s_\alpha I_{\rm dP}),\qquad \alpha=e-f,
\]
in \(T_{\rm En}=U\oplus U(2)\oplus E_8(2)\).  In particular \(s_\alpha I_{\rm dP}\), with del Pezzo invariant rank three, is used, **not** the unreflected rank-two operator.  Both reflected involutions fix \(\alpha\), and both act as \(-1\) on
\[
 T_{\rm Co}=\alpha^{\perp T_{\rm En}}
 =\langle \zeta\rangle\oplus U(2)\oplus E_8(2),
 \qquad \zeta=e+f.
\]
The actual covering involution fixes \(D\) pointwise.  The second involution preserves \(D\) and fixes the polarization.  These are the labels used below; no transport from the incompatible unreflected representation is inferred.

### 1.2 The cusp root really is this alpha, not the old `w_9` lift

There are two independent, compatible ways to record the identification.

First, `thm:coble-cusp-admissibility(2)` proves that at Sterk's cusp 2 his white root 10 is \(\pm\alpha\), with \(\alpha=e-f\).  Part (4), together with the recorded maximal parabolic on nodes \(2,\dots,10\) in `computations/reports/coble_cusp-admissibility-run.txt`, shows that this same root descends along the unique marked incidence of type \(\{2,4,5\}=245\).  This is exactly the root/cusp statement needed here, not a claim that a diagram label is an invariant vector of some other involution.

Second, for comparison with the old AEGS/\(w_9\) presentation, put, in the standard K3 basis of `thm:diagram-roots-coordinates`,
\[
 \psi(e_2)=e_1,\qquad \psi(e_3)=e_0,\qquad
 \psi|_{E_{8,1}}=\mathrm{id},\qquad \psi|_{E_{8,2}}=-\mathrm{id}.
\]
This is an isometry
\[
 W=U_2\oplus E_8^2\longrightarrow U_1\oplus E_8^2\subset T_{\rm dP}.
\]
It sends \(w_9=e_3-e_2\) to \(e_0-e_1=\alpha\).  It also sends the old null vector to
\[
 \lambda=2(e_0+e_1)+\sum_{k=0}^{7}c_k(e_{6+k}-e_{14+k}),
 \qquad (c_k)=(-4,-5,-7,-10,-8,-6,-4,-2).
\]
All nineteen transported roots lie in \(T_{\rm dP}\).  The pairings in the AEGS numbering remain
\[
 \ell_i=(\lambda,\alpha_i),\qquad
 \ell=(0,1,0^7,0,0^7,1,0),\qquad (\lambda,\alpha_{10})=0.
\]
The old coefficient vector was not changed; only its embedding was corrected.  In particular \(\psi\) is not being mistaken for the covering involution.

This also explains the failure of the old assignment: an auxiliary copy of \(U\oplus E_8^2\) had been used as though it were the actual quotient inside \(T_{\rm dP}\).  At the isotropic vector \(\eta=e_2-e_4\) below,
\[
 \eta^{\perp T_{\rm dP}}=U_1\oplus E_8^2\oplus\mathbf Z\eta,
 \qquad
 \eta^{\perp T_{\rm dP}}/\mathbf Z\eta\simeq U_1\oplus E_8^2.
\]
The corrected roots lie in that quotient.

### 1.3 The null vector and the 245 plane

For a self-contained coordinate derivation, use the \(T_{\rm En}\)-basis
\[
 (e,f,e',f',a_1,\dots,a_8),\qquad
 \alpha=e-f,\qquad \eta=e'.
\]
The ten Sterk cusp-2 roots are the eight simple \(E_8(2)\)-roots, the ninth root \(r_9\), and \(\alpha\).  The Gram matrix on nodes \(2,\dots,10\) has rank eight.  Its primitive isotropic radical is
\[
 \boxed{\lambda=2(e+f)-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8.}
\]
These are exactly the nodes of the \(\{2,4,5\}\) maximal parabolic in the admissibility computation.  Directly,
\[
 \eta^2=\lambda^2=(\eta,\lambda)=0,\qquad
 (\alpha,\eta)=(\alpha,\lambda)=0.
\]
The finite Sterk-reflection computation also gives the three Enriques line labels
\[
 [\mathbf Z\eta]=2,\qquad[\mathbf Z\lambda]=5,\qquad[\mathbf Z(\eta+\lambda)]=4,
\]
and the maximal minors of the coordinate matrix have gcd \(1\).  Thus \(\Pi=\mathbf Z\eta+\mathbf Z\lambda\) is the primitive totally isotropic \(\{2,4,5\}\)-plane, that is, the 245 plane.  The root \(\alpha\) is orthogonal to it.  The script `sterk_radical_check.py` derives the radical from the Sterk Gram kernel and independently checks the three labels and plane saturation.

## 2. The operator and its exact discriminant comparison

On \(T_{\rm Co}\), and on the full K3 lattice by the same formula, define
\[
 \boxed{N_0(x)=(x,\lambda)\eta-(x,\eta)\lambda.}
\]
In the ordered \(T_{\rm Co}\)-basis \((\zeta,\eta,f',a_1,\dots,a_8)\), direct pairing calculation gives
\[
 N_0(\zeta)=4\eta,\qquad N_0(f')=-2\lambda,\qquad
 N_0(a_1)=2\eta,
\]
and \(N_0\) kills every other basis vector.  Consequently \(N_0\) has rank two.  The displayed formula proves skew-symmetry.  Since \(N_0x\in\mathbf Z\eta+\mathbf Z\lambda\), both subsequent pairings vanish, so \(N_0^2=0\).  Integrality on the full K3 lattice is also checked directly, including the gluing vector \(e\), for which \(N_0e=2\eta\).

Since \(\eta,\lambda\in T_{\rm Co}\) and \(S_{\rm Co}=T_{\rm Co}^{\perp L}\), \(N_0\) vanishes on \(S_{\rm Co}\).  In particular \(N_0\alpha=N_0H=0\), and hence \(N\alpha=NH=0\) after scalar extension to \(N=dN_0\).  On \(T_{\rm Co}\), both actual reflected involutions act as \(-1\).  Therefore \(N_0\), and every scalar multiple of it, commutes with both.  More geometrically, regular fibrewise involutions are flat for Gauss--Manin, so their commutator with the logarithm of flat unipotent monodromy must vanish.

For the discriminant comparison, write \(T_{\rm Co}=B(2)\), with \(B\) odd unimodular.  Then \(T_{\rm Co}^\#=\tfrac12B\) and \(A_{T_{\rm Co}}\simeq B/2B\).  Every nonzero entry of the displayed coordinate matrix of \(N_0\) is even, so \(N_0(B)\subset2B\), and \(\exp N_0-1\) maps \(T_{\rm Co}^\#\) into \(T_{\rm Co}\).  Hence
\[
 \exp N_0\in\ker\rho_{T_{\rm Co}}
 \subset R_{\rm gent}\cap O^+(T_{\rm Co}).
\]
The continuous path \(s\mapsto\exp(sN_0)\) proves the positive-component assertion.

This is not a primitivity-only normalization.  The nonzero matrix entries have gcd \(2\), so if \(0<a<1\) and \(aN_0\) is integral, necessarily \(a=\tfrac12\).  But
\[
 (\exp(N_0/2)-1)(a_1/2)=\eta/2\pmod{B}.
\]
Thus \(\exp(N_0/2)\) sends the nonzero \(E_8\)-discriminant class \([a_1/2]\) to one having a nonzero \(U(2)\)-component \([\eta/2]\).  It does **not** preserve the decomposition defining
\[
 P=O(q_{U(2)})\times O(q_{E_8(2)}).
\]
Therefore \(\exp(N_0/2)\notin R_{\rm gent}\), while \(\exp N_0\) lies in the discriminant kernel.  This excludes the only possible smaller integral scalar and identifies \(N_0\), up to orientation, as the primitive normal generator available to the degree-two group in this unipotent direction.  This is a group-level normalization only: it does not compute the exponent of a selected arc.  Independently, this agrees with the exhaustive \(S_1\)-stratum calculation in `coble_index_check.out`; the explicit calculation here does not depend on that enumeration.

Finally, \(\eta\) lies in the \(U(2)\) block, so its discriminant class is the label-2/\(S_1\) class, as required for 245.  Multiplication by \(d\) preserves skewness, the Type II nilpotence, commutation, orthogonality, and discriminant triviality.

## 3. Simultaneous realization on an actual family

The construction uses the repaired forward family lift, not the inverse contracted-pair/cover equivalence.

1. The forward Horikawa map \(\Phi:B\to U\) is dominant by `generic-fibre-dominance-completion.md` (D1--D3).  Chevalley gives a nonempty Zariski-open \(V\subset U\) contained in its actual image.  Choose this \(V\) before choosing a curve.
2. At a very general point \(p\) of the prescribed Type II stratum, choose \(p\) regular on the normalized closure, smooth on the reduced discriminant, and with the residual quotient a local analytic isomorphism.  The tangent-controlled algebraic-branch lemma gives an integral algebraic branch \(C\) through \(p\), with generic point in \(V\) and contact order one.  The hypotheses \(p\in D\) and \(dq_p\ne0\), omitted in the first version of that lemma, are included here.  Contact order one in the reduced discriminant is used only for the boundary-chart application.  It is **not** used to identify the logarithm.  AE23's Type II enlargement has its own restricted-translation coordinate, and Section 2 leaves its positive exponent undetermined.
3. Since \(\eta_C\in V\subset\Phi(B)\), the generic fibre of \(\Phi\) is nonempty.  The repaired lifting argument (`generic-fibre-lift-candidate.md`, Lemma 1.1 and Theorem 3.1) gives a finite extension \(K'/K\) and a genuine pulled-back one-node Horikawa family over a punctured normalization \(C'^\circ\).  It includes both regular involutions, the relative degree-four line bundle, the flat effective exceptional divisor, the contracted pair, and their integral local systems.  Write the AE23 restricted-translation logarithm on this arithmetic Type II branch as \(mN_0\), with \(m\in\mathbf Z\).  Membership in the degree-two group gives its integrality, and nontriviality of Type II degeneration gives \(m\ne0\); after choosing the orientation consistent with degeneration, \(m>0\).  Let \(r\) be the ramification index of the selected point over \(p\).  Pullback multiplies this logarithm by \(r\).  Thus the lifted actual family has \(mrN_0\); no coefficient-one assertion is made.
4. Choose a reference fibre and a full marking compatible with the arithmetic marking.  Here `thm:B24/B25` is used only within its stated scope: the fully marked actual one-node tuple space has period space \(O\), and its integral monodromy is the same positive congruence group \(R_{\rm gent}\cap O^+\).  By `thm:reflected-pair-integral-gluing`, simultaneously impose the actual labels in Section 1.1.  Flatness of \(H\) and \([D]\) and equivariance of Gauss--Manin preserve these identities along the arc.  Sections 1 and 2 therefore concern one and the same marked local system, not two separate dictionaries.
5. The pulled-back family has its limiting mixed Hodge structure on the Type II extension.  Its logarithm \(mrN_0\) satisfies \(F^p\to F^{p-1}\); equivalently, this is the Hodge-shift property of the logarithm of local monodromy of an admissible weight-two VMHS.  Extension by zero on the algebraic invariant part causes no additional Hodge component.

The involution commutation also follows now from geometry: the actual fibrewise automorphisms and Gauss--Manin monodromy commute.  The explicit matrix calculation is an independent check, not the reason invoked in place of the geometry.

## 4. Effective central specialization and regular involutions

Fix \(0<\kappa<1\) and sufficiently small \(\epsilon>0\).  Write \(\mathcal Q\) for the relative branch divisor, so that \(\mathcal Q+\mathcal D=2\mathcal H\), and take the two marked divisors \((\mathcal Q,\mathcal D)\).  On each punctured fibre,
\[
 B_\kappa=\mathcal Q+\kappa\mathcal D
 =(1-\kappa)\mathcal Q+2\kappa\mathcal H
\]
is ample for the standard one-node numerical reason, and the small-coefficient pair is stable.  ABIP Definitions 2.11--2.12 and Theorem 2.13 ([arXiv:2108.07402v2](https://arxiv.org/html/2108.07402v2)) apply to **this supplied family**: they give properness of the fixed-dimension, fixed-volume, two-divisor stable functor over seminormal bases.  After any required further base change, properness supplies a central stable family over the chosen trait.  If a further finite cover is used to remove finite local inertia or make the monodromy unipotent, include that cover as well.  Incorporate the positive integer \(m\) and all this ramification into the integer called \(d\) in the theorem.  The same winding calculation gives final logarithm \(dN_0\).

Each involution preserves the family and both marked divisors.  Its pullback of a stable limit is another stable limit, so separatedness gives a unique extension of the automorphism and its inverse over the trait.  Hence both involutions are regular on the completed family and preserve the limiting numerical class \(\mathcal H=(\mathcal Q+\mathcal D)/2\).

The central marked exceptional fibre need not be pure; this was a genuine defect of the old genus argument.  I therefore discard its zero-dimensional embedded part and let \(D_0\) be the associated pure one-dimensional cycle.  It is nonempty: the associated central marked divisor in a two-marked stable family is one-dimensional, and its support is nonempty by properness over the base.  It is effective by construction.  The fixed subscheme of the covering involution is closed and contains the generic exceptional family, hence contains its closure and then \(D_0\); similarly the second involution preserves the closure and \(D_0\).  No purity stronger than this cycle assertion, no irreducibility, and no arithmetic-genus conclusion is needed for the compatible-marking theorem.

The root and monodromy statements are on the punctured fibres and their integral VMHS.  Effectivity of \(D_0\) is on the central stable fibre of the same completed degeneration.  Thus every datum in the theorem exists on one family after the recorded finite base change.

## 5. Exact computations and scope

Run, from the directory containing this file,
```sh
python3 compatible_marking_check.py
python3 sterk_radical_check.py
```
Both exit zero.  The first independently verifies the full 22-dimensional K3 formulas: \(\psi(w_9)=\alpha\), the displayed \(\ell\)-vector, primitivity, all intersection identities, commutation, and discriminant actions.  The second derives the radical from the Sterk Gram kernel and verifies the \(11\)-dimensional \(N_0\) matrix and normal-generator comparison.  Their outputs are in `compatible_marking_check.out` and `sterk_radical_check.out`, including the three independently recomputed plane labels \([2,5,4]\).

This resolves the compatible-marking assignment itself and supplies its actual finite-base-changed family realization.  It refutes the old \(w_9\)-transport as a valid lift, but does not assert nonexistence of other cusp-245 arcs.  Nor does it determine coefficient-one monodromy for the initially selected branch, a full central ramification/conductor theorem, purity or genus zero of the central root curve, the \(\kappa=1\) stable contraction, a regular action of `w_{alpha_10}` on an unchanged root-effective model, or exhaustion of cusp-245 stable objects.  Those statements are separate from the marking theorem proved above.
