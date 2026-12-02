# Type II candidate calculations and the geometric comparison

## 1. Current conclusion and source owners

The two vectors below give arithmetic Type II rays orthogonal to $\eta_5,\delta,r_{12}$. They do not establish the former claim that the original #760 additional-root converse is false: the geometric additional-root realization and the required Coble component-stratum intersection are unproved. The original converse requires a common marked cusp, without fixing the other degeneration data; their different rays do not invalidate these candidates by themselves.

The canonical calculation and corrected tube proof are **ex:coble-cusp-five-type-ii-rays** in [ksba.md](../../../writing/coble/stable-limits/ksba.md). The geometric realization and comparison problems are **conj:no_moduli_loss**, with the actual-family data of **def:coble-additional-root-marking**: original #760's broader equivalence, original #759's separate "differ only in their marked root" recovery assertion, and the explicit constrained variant fixing the monodromy, polarized integral affine model, limiting mixed Hodge structure with extensions, and gluing. The Coble Heegner intersection with the asserted stable component-type loci remains **qst:cusp-five-stable-pairs**.

The ordered-root and ray calculation is retained here because it specifies the inputs of the computation reports. It supplies no independent replacement for the book's geometric definitions or proofs.

## 2. Coordinates and two explicit isotropic rays

Work in $T_{\mathrm{En}}=U\perp U(2)\perp E_8(-2)$, with basis $(e,f,e',f',a_1,\ldots,a_8)$ and Gram matrix
$$G=U\perp2U\perp(-2C_{E_8}).$$
Put
$$\delta=e-f,\qquad \eta=2e+2f+\bar a_1,\qquad T_{\mathrm{Co}}=\delta^\perp,$$
where $\bar A=-AC^{-1}$, as in Sterk (4.3.9). Thus, explicitly,
$$\eta=(2,2,0,0,-4,-5,-7,-10,-8,-6,-4,-2),$$
$$r_{12}=(1,1,3,3,-2,1,2,2,1,0,0,0).$$
The ambient remarking does not define an additional root on the fixed Coble family; see prop:coble-ambient-marking-comparison in the canonical book source.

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
The classes $[\lambda_A]$ and $[\lambda_B]$ lie in the rational closure of the chosen positive chamber in
$$
\left((\eta^\perp\cap T_{\mathrm{Co}})/\mathbb Z\eta\right)\otimes\mathbb R.
$$
They lie in the relative interiors of the Type II rays $\mathbb R_{\geq0}[\lambda_A]$ and $\mathbb R_{\geq0}[\lambda_B]$, respectively. Their vanishing simple roots form the following maximal parabolic subdiagrams:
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
Every displayed component contains a vertex outside $J$: use $1$ and $6$ for $A$, and $1$ and $4$ for $B$. Hence no component is discarded by AEGS Lemma 5.8, and both Type II rays survive in the semitoroidal compactification. The retained finite audit enumerates all 13 maximal parabolic subdiagrams, obtains five signed-Gram orbits, and records ten surviving subdiagrams in three orbits. Its command and output provenance are preserved in checks/6-compute.md and the permanent computation reports. This arithmetic enumeration does not identify components of a Coble stable limit.

## 3. Projected tube coordinates

The longer original draft used the images of $\lambda_A,\lambda_B$ in a quotient by $\mathbb Q\eta$. In the orthogonal tube splitting those images are represented by
$$
f_0=\frac{e+f}{4}-\frac{\eta}{16},\qquad
\widehat\lambda_*=\lambda_*-(f_0,\lambda_*)\eta=\lambda_*-\eta,
$$
because $(f_0,\lambda_*)=1$. The tube-coordinate space is
$$
V=(\mathbb Q\eta+\mathbb Q f_0)^\perp\cap\delta^\perp.
$$
Thus both the constant coordinate and the translation direction must lie in $V_\mathbb C$. The full proof of isotropy, positivity, integral unipotent monodromy, component preservation and the limiting plane is **ex:coble-cusp-five-type-ii-rays**.

The previous book expression using $\lambda_*$ itself had nonzero square $m_*\log(t)/(\pi i)$. Correcting this expression establishes arithmetic Heegner arcs; it does not supply the geometric realization of an additional root.

## 4. What the component calculation still requires

AEGS Section 7.4 describes the ambient Type II components through the relevant parabolic subdiagrams, with cusp-five folded surfaces in Section 6.5. Applying that description to these Coble candidates requires a proof that the Coble Heegner intersection meets the loci with unchanged component configurations $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$, including any further contractions on the discriminant. This is retained explicitly in **qst:cusp-five-stable-pairs**.

The former proof inferred that intersection from generic tube constants and then reused $h_0\delta=r_{12}$ as an additional-root realization. Those steps are not justified by the arithmetic calculation. **prop:coble-ambient-marking-comparison** proves the marking-category mismatch.

A completed construction of pairs with those different component configurations, together with geometric realization of the same additional-root orbit, would refute the original #760 converse. Their different monodromy rays are allowed in that question. They exclude the candidates only from the explicit fixed-data variant in **conj:no_moduli_loss**.

## 5. Actual-family result and retained evidence

**prop:coble-type-ii-root-does-not-determine-pair** proves a separate statement by varying the elliptic $j$-invariant while retaining the contracted Heegner root $\delta$. Its proof obtains actual classical cover and polarization data from the Horikawa parameter family, then applies stable reduction in the proper KSBA stack. It does not construct the additional root required above; that missing datum, rather than its change of period data, prevents it from deciding the original #760 converse.

The permanent arithmetic script and its recorded output are [coble_650-cusp-five-typeii-rays.py](../../../computations/reports/coble_650-cusp-five-typeii-rays.py) and [coble_650-cusp-five-typeii-rays-run.txt](../../../computations/reports/coble_650-cusp-five-typeii-rays-run.txt). The original finite replay description remains [checks/6-compute.md](../checks/6-compute.md). Historical model reviews remain verbatim beneath correction pointers in [checks/6-model.md](../checks/6-model.md).

The normalized contracted closure theorem remains an input. The original direct quotient, contraction, component/conductor/gluing comparisons and research#671 Target B are not discharged by these arithmetic calculations.
