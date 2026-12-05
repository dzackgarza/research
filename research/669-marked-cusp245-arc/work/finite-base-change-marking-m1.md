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
2. On the same marked anti-invariant local system there are the explicit primitive arithmetic Type II logarithm \(N_0\) below and a positive integer \(d\), recording the restricted-translation exponent of [@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14] together with all ramification of the required family lifts and stable completions at the chosen boundary point, such that the actual logarithm of oriented Gauss--Manin monodromy on the final arc is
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
5. The two involutions extend regularly to the stable completion.  The pure one-dimensional part \(D_0\) of the central marked exceptional cycle is a nonempty effective cycle, invariant under the second involution and contained pointwise in the fixed locus of the covering involution.  The relatively ample plurilog class is the one attached to the same two labeled divisors. Separate $\mathbb Q$-Cartier extensions of $H,R,D$ on this stable model remain a required comparison.

Here \(m\) is a reference-fibre marking together with its Gauss--Manin transport, not a flat trivialization of a local system with nonzero monodromy.

No coefficient-one assertion is made for the initial branch or after the function-field lift: the actual final-family logarithm is \(dN_0\), not automatically \(N_0\).  Ordinary contact with the discriminant does not determine the restricted-translation exponent of [@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14]; that exponent is included in \(d\), not set equal to one.  The genus-zero stable root, its scheme comparison, and the full central branch/conductor formula remain requirements of `../problem.md`; this theorem is not a completion of that problem.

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

## 3. Simultaneous realization on an actual algebraic family

Use the construction in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md),
Section 4, with the original \(\eta,\lambda,\alpha_{10}\) above.

1. Shrink the actual forward Horikawa parameter space to the locus
   with smooth transverse \(R,D\), then take an actual full
   cohomology level cover and the finite refinement placing its
   monodromy in a neat subgroup. This removes the full-lattice
   kernel and finite invariant-side ambiguity; a coarse period
   cover alone would not do so.
2. In a projective toroidal compactification of that period cover,
   take the proper closure of the graph of the actual parameter
   morphism. Its projection is surjective by properness and
   dominance. Select an algebraic curve through a point over the
   245 divisor with generic point in the actual graph, and
   normalize it. Its punctured part carries the given cover
   tuple, both regular involutions, \(H\), and its fixed root.
3. If the neat central subgroup is generated by \(\exp(cN_0)\)
   and its disk coordinate has order \(k>0\) on this normalized
   branch, its full logarithm is \(ckN_0\). Every later
   ramification index \(r_i\) multiplies this logarithm. In the
   notation of the theorem,
   \[
    d=ck\prod_i r_i .
   \]
   Thus the integer called \(m\) for the initial arithmetic
   branch in the earlier version is \(ck\); it is not silently
   set equal to one.

Contact in this proof is contact with the zero section of the
toroidal disk bundle, not with the codimension-eight Baily--Borel
curve. The separate analytic contact-one construction in
[global-marking.md](global-marking.md), Section 4, uses the
pre-residual chart and the specified full lift
\(\operatorname{id}_S\oplus\exp(N_{0,T})\); it is not an
algebraization of the curve just selected.

A reference-fibre marking identifies the actual labels with the
ones in Sections 1--2 and extends equivariantly on the universal
cover. At any actual K3 period,
\(F^2=\mathbb C\omega\), \(F^1=\omega^\perp\), and
\((N_0\omega,\omega)=0\) by skewness. This proves the filtration
shift. An exact nilpotent orbit is a separate arithmetic
certificate, not a consequence of Griffiths transversality.

## 4. The prescribed stable completion and effective root

For rational \(0<\kappa<1\), the actual pair
\((X,\epsilon R+\kappa\epsilon D)\) has ample log divisor
\(\epsilon(R+\kappa D)\), as proved by the intersection calculation
in corrected-cusp245-marking.md, Section 5. The volume is
\(\epsilon^2(14+4\kappa-2\kappa^2)\), and the labels are effective
Cartier divisors on the generic smooth family. [@ABIP23, arXiv:2108.07402v2, Definitions 2.7, 2.11, 2.12 and Theorem 2.13] therefore supply
the two-marked stable completion after finite extension.
Its local ramification belongs to \(d\).

Adaptation, when used, is applied to the actual section
\(aR+a\kappa D\) of \(\mathcal O(a(R+\kappa D))\).
[@AE23, arXiv:2101.12186v3, Section 3B; @AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15]
allow further finite base change at this step. A general section
of a high multiple would define a different generic pair.
[@HT17, arXiv:1411.6259v2, Theorem 35] supplies same-trait Kulikov
existence for full unipotent monodromy, not same-trait
adaptation of these labels.

On the stable family each generic involution extends by the
proper diagonal of the stable-pair stack. Separatedness makes
the extension unique, and the same uniqueness proves the
involution and commutation relations. The scheme-theoretic
root closure is flat over the DVR and lies in the closed
covering fixed scheme. If \(F\) is its ordinary central fibre,
then
\[
 \chi(\mathcal O_F)=1,\qquad
 \deg_{\mathcal L_0}[F]_1=2b\epsilon(1-\kappa)>0
\]
for a Cartier multiple
\(\mathcal L=\mathcal O(b(K+\epsilon R+\kappa\epsilon D))\).
Thus its central fundamental cycle is effective and nonzero.

The relative-Mumford label, this ordinary fibre, its pure
curve, and its scheme-theoretic image under a contraction
must still be compared. If the zero-dimensional torsion in
\(\mathcal O_F\) has length \(\ell\), the pure curve has
arithmetic genus \(\ell\). The genus-zero target requires
\(\ell=0\); discarding embedded structure does not prove it.
Likewise only the weighted log divisor is known to be
\(\mathbb Q\)-Cartier on the stable model. The separate
extensions are proved on the regular adapted model and
remain to be compared after contraction.

The actual stable plurilog section ring and its invariant
ring commute with central and finite base change by
corrected-cusp245-marking.md, Section 6. The full central
branch/conductor formula and stable-root genus requirement
remain those of the original problem.

## 5. Exact computations and scope

The retained arithmetic records were produced from the directory containing this file by
```sh
python3 compatible_marking_check.py
python3 sterk_radical_check.py
```
The retained outputs record exit status zero.  The first independently verifies the full 22-dimensional K3 formulas: \(\psi(w_9)=\alpha\), the displayed \(\ell\)-vector, primitivity, all intersection identities, commutation, and discriminant actions.  The second derives the radical from the Sterk Gram kernel and verifies the \(11\)-dimensional \(N_0\) matrix and normal-generator comparison.  Their outputs are in `compatible_marking_check.out` and `sterk_radical_check.out`, including the three independently recomputed plane labels \([2,5,4]\).

The preceding argument supplies the compatible marking on the actual finite-base-changed family, with all the factors in $d$ recorded.  It refutes the old \(w_9\)-transport as a valid lift, but does not assert nonexistence of other cusp-245 arcs.  Nor does it determine coefficient-one monodromy for the initially selected branch, a full central ramification/conductor theorem, purity or genus zero of the central root curve, the \(\kappa=1\) stable contraction, a regular action of `w_{alpha_10}` on an unchanged root-effective model, or exhaustion of cusp-245 stable objects.  Those statements are separate from the marking theorem proved above.
