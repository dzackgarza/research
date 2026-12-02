# The reverse marked-root implication is false: a Type II--Type II counterexample

## 1. Statement and conclusion

Let $\Gamma=\Gamma_{\mathrm{Co},2}$ and use the Enriques-marking convention for the extra $T_{\mathrm{Co}}$-root decoration. The reverse implication at cusp five is **false**. There are two actual degenerations $\xi_A,\xi_B$ of the generic degree-two Coble stable-pair locus, over the cusp-five chart, with the following properties.

1. Both have a permitted marking carrying the Coble root to the same vector $r_{12}$; in particular the identity of $\Gamma$ transports one decoration to the other.
2. Their monodromy directions lie on the $\delta$- and $r_{12}$-walls and generate two different surviving Type II rays.
3. Their central KSBA stable pairs are not isomorphic. One has the folded Type II component types $\widetilde C_6+\widetilde C_2$; the other has $\widetilde C_4+\widetilde C_4$.

Thus root transport does not imply stable-pair isomorphism, even with the same literal root and with two Type II degenerations. The argument does not use equality of cones or distinctness of normalized boundary points as a substitute for (3), and it does not use the invalid non-Gent remarking.

## 2. Coordinates and two explicit isotropic rays

Work in $T_{\mathrm{En}}=U\perp U(2)\perp E_8(-2)$, with basis $(e,f,e',f',a_1,\ldots,a_8)$ and Gram matrix
$$G=U\perp2U\perp(-2C_{E_8}).$$
Put
$$\delta=e-f,\qquad \eta=2e+2f+\bar a_1,\qquad T_{\mathrm{Co}}=\delta^\perp,$$
where $\bar A=-AC^{-1}$, as in Sterk (4.3.9). Thus, explicitly,
$$\eta=(2,2,0,0,-4,-5,-7,-10,-8,-6,-4,-2),$$
$$r_{12}=(1,1,3,3,-2,1,2,2,1,0,0,0).$$
The accepted cusp-five marking theorem supplies a permitted degree-two Enriques marking $h_0$ fixing $\mathbb Z\eta$ and satisfying $h_0\delta=r_{12}$. I use that same $h_0$ below; no $12\leftrightarrow13$ transporter is needed.

For completeness, the ordered cusp-five roots used here are exactly those of the deposited AEGS/Sterk calculation. With
$$\widetilde e=e+e'+f'-a_1,\quad \widetilde f=f+e'+f'-a_1,$$
$$B=(e'-f',a_2,f'+a_3,a_4,\ldots,a_8),\qquad D=2B(B^tGB)^{-1},$$
and columns $b_i,d_i$ of $B,D$, they are
$$\begin{aligned}
(r_1,\ldots,r_{14})=(&b_2,b_4,b_5,b_6,b_7,b_8,b_1,d_8,
2\widetilde e-b_1,2\widetilde e+d_2-d_3,\widetilde f-\widetilde e,\\
&\widetilde e+\widetilde f+d_6-d_3,
\widetilde e+\widetilde f+d_1+d_8-d_3,
\widetilde e+\widetilde f+b_3).
\end{aligned}$$
Every $r_i$ is $\eta$-orthogonal, and $r_{11}=-\delta$. The following two integral vectors are the radical generators of the indicated affine subdiagrams, with $A$ corresponding to the $53$ plane $\{3,5\}$ and $B$ to the $54$ plane $\{4,5\}$. I use the published cusp-five naming convention: at planes $\{3,5\}$ and $\{4,5\}$, the respective types are $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$ (Sterk \S4.3.9; `thm:enriques-degree-two-arithmetic(3)`).
$$\lambda_A=(2,2,7,7,-4,4,6,8,6,4,2,1),$$
$$\lambda_B=(2,2,6,7,-4,3,5,6,4,3,2,1).$$
Exact multiplication gives
$$\lambda_A^2=\lambda_B^2=0,\qquad
(\lambda_A,\eta)=(\lambda_B,\eta)=0,\qquad
(\lambda_A,\delta)=(\lambda_B,\delta)=(\lambda_A,r_{12})=(\lambda_B,r_{12})=0,$$
and both vectors are primitive. Their ordered pairings with $(r_1,\ldots,r_{14})$ are
$$\lambda_A:\ (0,0,0,0,2,0,0,2,4,0,0,0,0,2),$$
$$\lambda_B:\ (0,0,2,0,0,0,2,2,2,0,0,0,0,0).$$
Consequently each lies in the rational closure of the chosen positive chamber and in the relative interior of its Type II ray. Its vanishing simple roots form a maximal parabolic subdiagram as follows:
$$\begin{array}{c|c|l}
 &\text{vanishing labels}&\text{connected affine components (labels in brackets)}\\ \hline
A&1,2,3,4,6,7,10,11,12,13&
 \widetilde C_6[1,2,3,4,10,11,12]\ +\ \widetilde C_2[6,7,13]\\
B&1,2,4,5,6,10,11,12,13,14&
 \widetilde C_4[1,2,10,11,14]\ +\ \widetilde C_4[4,5,6,12,13].
\end{array}$$
These statements use AEGS Definition 5.1: Type II rays are precisely the isotropic rays on the chamber boundary and correspond to maximal parabolic subdiagrams.

The printed irrelevant vertices at cusp five are
$$J=\{7,9,11,12,13,14\}.$$
Every displayed component contains a vertex outside $J$: use $1$ and $6$ for $A$, and $1$ and $4$ for $B$. Hence no component is discarded by AEGS Lemma 5.8, and both Type II rays survive in the semitoroidal compactification. The exact audit `typeii_rays.py` independently enumerates all 13 maximal parabolic subdiagrams, obtains five signed-Gram orbits, and checks the totals of ten surviving subdiagrams in three orbits. It performs complete subset enumeration, not a sampled or coefficient-capped orbit search.

## 3. Actual Coble degenerations, not merely arithmetic rays

The preceding vectors give the correct Type II combinatorial instruction. The following construction puts it on actual stable-pair degenerations inside the Coble Heegner closure.

Choose the rational vector
$$f_0=\frac{e+f}{4}-\frac1{16}\eta.$$
Directly from $G$ one checks
$$f_0^2=0,\qquad(f_0,\eta)=1,\qquad(f_0,\delta)=0.$$
This gives the standard tube splitting for $T_{\mathrm{Co}}$. Let
$$V=(\eta^\perp\cap\delta^\perp)_{\mathbb Q}/\mathbb Q\eta,$$
and identify $V$ with $(\mathbb Q\eta+\mathbb Q f_0)^\perp$ in the period formula below. Write $u_A,u_B$ for the images of $\lambda_A,\lambda_B$. The space of unipotent translations at $\eta$ is a full lattice $N\subset V$; choose positive integers $m_A,m_B$ with $m_Au_A,m_Bu_B\in N$. For $*\in\{A,B\}$, take
$$z_*(t)=z_*^0+\frac{\log t}{2\pi i}\,m_*u_*,\qquad
\Omega_*(t)=f_0+z_*(t)-\tfrac12(z_*(t),z_*(t))\eta.$$
Choose $z_*^0$ with imaginary part in the open positive cone. Since $u_*$ is in its rational isotropic closure, $\Omega_*(t)$ is a period point for all sufficiently small $t\ne0$. A loop in $t$ produces translation by $m_*u_*$. As $t\to0$, the leading isotropic direction is
$$u_*-(u_*,z_*^0)\eta,$$
so the limiting Baily--Borel flag is the isotropic plane $\langle\eta,\lambda_*\rangle$, not merely the original zero-cusp. In a toroidal refinement the arc has limit in the open stratum of the Type II ray generated by $u_*$; genericity of the residual constant $z_*^0$ avoids every lower torus-orbit closure.

The actual degree-two Coble period locus is a dense algebraic open of the Heegner quotient (`prop:coble-polarized-actual-period-loci`), and the normalized closure is the restricted ambient semitoroidal compactification (`cor:coble-polarized-semitoroidal-closures`). Choose $z_*^0$ generically so the punctured arc stays in that actual open and avoids the lower Type II boundary strata. The arc extends to the normalized Coble closure.

AEGS Theorem 5.9 and its proof supply the family of KSBA stable pairs over the ambient semitoroidal normalization, and the classifying morphism to the actual KSBA compactification. Pulling back this family, or equivalently applying stable reduction after a finite base change to the lifted coarse arc, gives an actual degeneration $\xi_*$ of Coble stable pairs. Separatedness identifies its central fibre with the pair classified by the normalized boundary arc. This uses the actual proper stable-pair moduli problem, not an assertion that a point of a modular curve is a bare isotropic ray. Residual extension/modulus data are retained by $z_*^0$; no direct regular action on a Coble Kulikov model is asserted.

Attach the same permitted marking $h_0$ to both degenerations. Since $h_0$ fixes $\mathbb Z\eta$, this is compatible with the common marked cusp. Both extra decorations equal $r_{12}$, and both monodromy directions satisfy $(\lambda_*,r_{12})=0$. The marking-line root $\delta$ is also orthogonal to both directions, as required for the Coble Heegner arcs. Identity in $\Gamma$ transports the two decorations. This is boundary decoration and wall incidence only; the arcs are **not** claimed to lie in a persistent extra $r_{12}$-Heegner hyperplane on the smooth Coble covers.

AEGS Proposition 4.8 gives the matching geometric interpretation on divisor models: Type II models arise when the polarized integral-affine sphere collapses to a segment as the monodromy invariant approaches a rational isotropic ray, and general degenerations to the Type II divisor carry the Enriques involution. Corollary 4.9 then computes the stable limit from the half-divisor model by relative Proj. Theorem 4.4 and Proposition 4.5 concern the Type III spheres before this limit and are not being mistaken for a direct construction of a regular Coble action.

## 4. Nonisomorphism of the actual central pairs

AEGS Section 7.4 states that the irreducible components of a Type II Enriques stable limit are described by the **relevant connected components** of its maximal parabolic subdiagram, with the cusp-five folded surfaces given by Section 6.5. Section 7.2 gives the corresponding statement upstairs for K3 stable limits, and Corollary 4.9 identifies the downstairs stable limits with the Enriques quotients.

As checked in Section 2, none of the four components at $A$ or $B$ is irrelevant. Hence the stable pair of $\xi_A$ has component types
$$\widetilde C_6\quad\text{and}\quad\widetilde C_2,$$
whereas the stable pair of $\xi_B$ has two components of type
$$\widetilde C_4.$$
These are different AEGS stable-surface types, not merely different Coxeter labels: Sections 6.1--6.3 construct the ADE surfaces with these singularity/non-klt-locus and boundary configurations. Their extended-Dynkin rank multisets are $\{6,2\}$ and $\{4,4\}$, respectively. An isomorphism of KSBA pairs would induce an isomorphism of their normalized components, respecting their double loci, non-klt loci and ramification divisors; the Section 6 ABCDE classification distinguishes these types. Therefore the two central KSBA pairs are not isomorphic. No comparison of normalized boundary points is needed for this conclusion, and no possibility of identification under the unnormalized finite classifying map can repair it.

Together with Section 3, this proves that identity transport of the same $r_{12}$ decoration coexists with nonisomorphic actual KSBA stable pairs. The reverse implication in F1 is false.

## 5. Validation and scope

Run, in this member directory,
```text
/opt/math/bin/python typeii_rays.py
```
It exits successfully and writes the transcript `typeii_rays.out`. It checks all root/ray pairings, primitivity and isotropy, the affine component classification, all 13 subdiagrams and five orbits, and the exact irrelevant-component survival count. The reconstruction helper prints some intermediate types in the normalization used at the other cusps; the published cusp-five names above follow the explicit cross-cusp dictionary and the actual component graphs, not a blind substitution of those strings. The theorems by which this computation decides the geometric assertions are AEGS Definition 5.1 and Lemma 5.8 (Type II rays and their survival), Proposition 4.8/Corollary 4.9 (Type II stable-limit construction), Theorem 5.9 (the stable family and KSBA classifying map), and Section 7.4 (the actual stable component types).

This decides only the reverse decorated-boundary implication. It is independent of the accepted forward counterexample obtained by remarking one unchanged Type III fibre. It does not construct a direct regular Coble action or identify componentwise contractions for the direct family in `prob:restricted-semifan`; it does not address F2 or #671 Target B.
