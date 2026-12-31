# Superseded historical candidate — defective high-weight argument

The high-weight Veronese step below is withdrawn and must not be cited as a proof. The repaired argument is `checks/4-proof.md`; numerical-Cartier and index-cover formulations there supersede this draft as well.

# Candidate proof on the normal quarter-singularity + Du Val locus

## Statement and endpoint notation

Use $U,Y_{\rm res},Y_{\rm con},G^\nu,\pi_0,\pi_1$ and $\varepsilon$ from the resolved/contracted comparison. Let $z$ be a closed normalized contracted endpoint whose underlying stable pair $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface $Z_0$, exactly one $1/4(1,1)$ point and only Du Val singularities away from it. Then $\pi_1^{-1}(z)$ is finite. If $y$ is a normalized resolved point whose underlying central surface arises by the minimal extraction $\mu_0:X_0\to Z_0$ of this quarter point alone, with exceptional curve $C$, and if the boundary is
$$W_0'=\mu_0^*\bar W_0-\tfrac12C,$$
then $\pi_0^{-1}(y)$ is also finite. Here $W_0'$ is the divisorial specialization, not necessarily the strict transform under increased branch contact. No conclusion is asserted at reducible/nonnormal endpoints or at other non-Gorenstein singularities.

## 1. Traitwise extraction and simultaneous Du Val resolution

Take any generic-$U$ contracted stable family $f_1:\mathcal Z\to T$ at such a point. As proved in `prop:extra-node-reverse-fibre`, the underlying family is normal and $\mathbb Q$-Gorenstein: the generic relation $2K\sim0$ extends to the integral Weil divisor $2K_{\mathcal Z/T}$, and the sole integral reduced vertical prime removes the vertical discrepancy. The persistent non-Gorenstein locus becomes a section after finite base extension. Hacking's versal $\mathbb Q$-Gorenstein family (equation (2.1) and the paragraph following Remark 2.1), together with the $\mu_2$-fixed-locus calculation, makes the completed germ a product. Its section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ is flat near $\mathcal E$, with the minimal $1/4(1,1)$ extraction on both fibres and no exceptional vertical surface. Retaining additional Du Val points changes exactly that: they remain in place. Let $\mathcal C$ be the exceptional relative $(-4)$-curve and put
$$\mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$
The canonical formula is $K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\mathcal C/2$.

After a further finite extension, resolve the remaining Du Val points simultaneously. Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, applies to this family of rational double points, as Liedtke--Matsumoto, Proposition 3.1, makes explicit. Its output may be a regular proper algebraic space $\mathcal P\to T$, not necessarily a projective scheme over $T$. Its special fibre $P_0$ is the ordinary projective minimal resolution of $X_0$. Write $\lambda:\mathcal P\to\mathcal Z$ for the composite.

The generic degree-two polarization is integral on the generic resolved Coble surface: indeed $W\sim K_S+2h$ there, with $W$ an integral divisor and Picard torsion-freeness, exactly as in the generic recovery of the two pairs. After finite base extension choose its representative and extend it to a Cartier divisor $\mathcal H$ on the regular $\mathcal P$. On the generic fibre $\lambda^*\bar{\mathcal W}\sim2\mathcal H$. Extend an integral multiple of the corresponding rational equivalence to the total function field; since $P_0$ is integral and reduced, the residual vertical class is principal. Restricting gives the exact special relation
$$2H_0\sim_{\mathbb Q}\lambda_0^*\bar W_0.$$
Consequently $H_0$ is an integral nef degree-two class measured over $\mathbb Q$, with no division in its Picard group. Pullback of the ample $\bar W_0$ specializes its square to $2$ and its null curves exactly to $C$ and every ADE exceptional curve; all other curves have positive integral $H_0$-degree. The canonical restriction is $K_{P_0}=-C/2$, crepantly along all ADE curves. The curve $C$ has $C^2=-4$ and is disjoint from the ADE curves.

## 2. The extracted divisor is automatically ample

Put $D=2H_0-C/2$. Then $D^2=7$ and $D\cdot C=2$. Let $N$ be any irreducible curve on $P_0$.

If $N^2<0$, adjunction reads $N^2-C.N/2=2p_a(N)-2$. Since $K_{P_0}=-C/2$ is an integral canonical class, $C.N/2$ is integral. It is also nonnegative. The formula forces $C.N/2\le1$, hence
$$D.N=2H_0.N-C.N/2\ge1,$$
because non-null-curve $H_0$-degrees are positive integers.

If $N^2\ge0$, first note $H_0.N>0$, for otherwise $N$ belongs to $H_0^\perp$, negative definite by Hodge index, forcing $N^2<0$. Also $D.H_0=4$. Decompose $N=aD+N'$ with $N'\in D^\perp$, where $a=(D.N)/D^2$. Hodge index gives $N'^2\le0$, hence
$$N^2=a^2D^2+N'^2\le (D.N)^2/D^2.$$
Thus $(D.N)^2\ge D^2N^2\ge0$. Moreover $D.N>0$, for otherwise this forces $N^2=0$ and $N'^2=0$; then $N$ and $D$ are proportional in the rank-one positive subspace, orthogonal to $H_0^\perp$, and hence $D.N=0$ would imply $H_0.N=0$ as well, already excluded. This explicit Hodge-index argument avoids a coordinate assertion about nullity or an equality case overlooked by the sign test. Therefore $D$ is strictly positive on every curve. It descends with square $7$ to $X_0$, so $W_0'$ is big and nef and, by Nakai--Moishezon on the Du Val surface, is ample. This proves ampleness intrinsically on each special fibre and does not depend on preserved branch contacts.

## 3. Reverse stability and normalized finiteness

On either fibre of $\widehat{\mathcal S}$, $\mathcal W'$ is the indicated pullback-minus-half-curve, as the local product calculation and restriction of Cartier multiples show. It has no vertical component and is effective. The original boundary $C/2+\varepsilon W_0'$ now uses only this divisorial specialization. On the special and generic fibres
$$K+\tfrac12C+\varepsilon W'=\varepsilon W',$$
which is ample by Section 2. Equivalently the increased-coefficient log class satisfies
$$K+\tfrac{1+\varepsilon}{2}C+\varepsilon W'=\mu^*(K_Z+\varepsilon\bar W).$$
The latter is relatively nef and big, with null locus exactly $C$ on the special fibre. Extracting and subtracting lowers effective boundary from the pullback of the given log canonical pair, so the new candidate is log canonical and stable on each fibre. The actual total log family is Cohen--Macaulay projective flat with reduced geometrically connected normal fibres. Inversion of adjunction gives log canonicity after adding the special fibre.

For sufficiently divisible sufficiently high $m$, ample Serre vanishing on the generic and special fibres, flatness of the line bundles, and Stacks Project Lemma 36.30.4 (0B91) give locally free direct images and arbitrary-base-change compatibility in every positive degree of that Veronese, with degree zero supplied by $f_*\mathcal O=\mathcal O_T$. Flat graded pieces give flat relative Proj commuting with base change. The common-regular-log-resolution comparison of `thm:coble-two-pair-arcwise-models` identifies these rings with the existing actual resolved and contracted stable reductions: coefficient one is included on the reduced vertical and generic-exceptional support, discrepancy differences are effective, and normality pushes multiples of these differences back to the structure sheaf. No assertion about every reflexive pluricanonical power is needed. Thus the constructed family is the actual resolved stable reduction at every such trait, with exact closed pair $(X_0,C/2+\varepsilon W_0')$.

Every closed normalized graph point above $z$ lifts to the high-weight normalized marked model and therefore has a generic-$U$ trait realization. This computation forces the opposite unnormalized coarse class to be this single class. Since normalization of the reduced coarse closure and of the graph is finite, the possible normalized first coordinates form a finite set. There are no more closed $\mathbb C$-points than that, so $\pi_1^{-1}(z)$ is finite as a scheme. Unibranching and injectivity of normalization are not used.

## 4. Forward comparison and finiteness

Start instead with a resolved stable family $f_0:\mathcal X\to T$ over generic $U$ whose closed pair has the specified quarter plus Du Val surface $X_0$ and boundary $C/2+\varepsilon W_0'$. The increased class is
$$D_{\rm inc}=K_{\mathcal X/T}+\tfrac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W',$$
with $\mathcal W'$ the horizontal divisorial specialization defined by the same coefficient calculation. It is $\mathbb Q$-Cartier and, on both fibres, is the pullback of the ample contracted log class with null locus exactly $C$. Discrepancy and the common log-resolution identity identify its relative log canonical model with the existing actual contracted stable reduction, whose central pair is $(Z_0,\varepsilon\bar W_0)$. The arbitrary-base-change statement follows exactly as in Section 3 from the same high Veronese and degree-zero hypotheses. This forward step is not inferred from simultaneous resolution of the central pair alone, nor by increasing the coefficient on an arbitrary abstract special pair.

Consequently every closed normalized graph point over $y$ has the unique unnormalized contracted coarse class $(Z_0,\varepsilon\bar W_0)$. Its possible second normalized coordinates lie in one finite normalization fibre. Hence $\pi_0^{-1}(y)$ is finite. The two proofs make no global projection, endpoint-neighbourhood equivalence, or Type II/III statement.

## Source inputs checked

* Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, with the exact simultaneous-RDP application stated in Liedtke--Matsumoto, *Good Reduction of K3 Surfaces*, Proposition 3.1; arXiv:1411.4797v3. Projectivity of the total simultaneous resolution is not assumed.
* Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1, for versality among $\mathbb Q$-Gorenstein deformations only.
* Stacks Project Lemmas 48.23.3 (0C0Z) and 36.30.4 (0B91).
* ABIP normalized marked-family reductions only for the actual generic-$U$ high-weight traits and their stable reductions, not as classification of central components.
