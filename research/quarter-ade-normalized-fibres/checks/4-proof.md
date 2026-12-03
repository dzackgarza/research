# Second revised candidate proof on the normal quarter-singularity + Du Val locus

## Statement and endpoint notation

Use $U,Y_{\rm res},Y_{\rm con},G^\nu,\pi_0,\pi_1$ and $\varepsilon$ from the resolved/contracted comparison. Let $z$ be a closed normalized contracted endpoint whose underlying stable pair $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface $Z_0$, exactly one $1/4(1,1)$ point and only Du Val singularities away from it. Then $\pi_1^{-1}(z)$ is finite. If $y$ is a normalized resolved point whose underlying central surface arises by the minimal extraction $\mu_0:X_0\to Z_0$ of this quarter point alone, with exceptional curve $C$, and if the boundary is
$$W_0'=\mu_0^*\bar W_0-\tfrac12C,$$
then $\pi_0^{-1}(y)$ is also finite. Here $W_0'$ is the divisorial specialization, not necessarily the strict transform under increased branch contact. No conclusion is asserted at reducible/nonnormal endpoints or at other non-Gorenstein singularities.

## 1. Traitwise extraction and simultaneous Du Val resolution

Take any generic-$U$ contracted stable family $f_1:\mathcal Z\to T$ at such a point. As proved in `prop:extra-node-reverse-fibre`, the underlying family is normal and $\mathbb Q$-Gorenstein: the generic relation $2K\sim0$ extends to the integral Weil divisor $2K_{\mathcal Z/T}$, and the sole integral reduced vertical prime removes the vertical discrepancy. The persistent non-Gorenstein locus becomes a section after finite base extension. Hacking's versal $\mathbb Q$-Gorenstein family (equation (2.1) and the paragraph following Remark 2.1), together with the $\mu_2$-fixed-locus calculation, makes the completed germ a product. Its section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ is flat near $\mathcal E$, with the minimal $1/4(1,1)$ extraction on both fibres and no exceptional vertical surface. Retaining additional Du Val points changes exactly that: they remain in place. Let $\mathcal C$ be the exceptional relative $(-4)$-curve and put
$$\mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$
The canonical formula is $K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\mathcal C/2$.

After a further finite extension, resolve the remaining Du Val points simultaneously. Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, applies to this family of rational double points, as Liedtke--Matsumoto, Proposition 3.1, makes explicit. Its output may be a regular proper algebraic space $\mathcal P\to T$, not necessarily a projective scheme over $T$. Let $S_0$ denote its special fibre, a projective but not necessarily minimal resolution of $X_0$, and let $S$ be the corresponding pullback of $\lambda$. For the intersection calculation below, independently take the ordinary minimal projective resolution $P_0$ of $X_0$ and its canonical map to $Z_0$. The natural map is a blow-down $r:S_0\to P_0$, not a map $P_0\to S_0$. No minimality is inferred from the simultaneous theorem, and no line-bundle descent along $r$ is asserted.

The generic degree-two polarization is integral on the generic resolved Coble surface: indeed $W\sim K_S+2h$ there, with $W$ an integral divisor and Picard torsion-freeness, exactly as in the generic recovery of the two pairs. After finite base extension choose its representative and extend it to a Cartier divisor $\mathcal H$ on the regular $\mathcal P$. On the generic fibre $\lambda^*\bar{\mathcal W}\sim2\mathcal H$. Extend an integral multiple of the corresponding rational equivalence to the total function field. Every vertical divisor is a multiple of the integral reduced special fibre $S_0$, which is the pullback of the principal point divisor on the trait. Thus, after multiplying by that integer, the difference between $\lambda^*\bar{\mathcal W}$ and $2\mathcal H$ is principal on the regular total space $\mathcal P$. Restricting and clearing that positive integer gives the exact relation on $S_0$:
$$2H_S\sim_{\mathbb Q}S^*\bar W_0,\qquad H_S=\mathcal H|_{S_0}.$$
This relation is direct and uses no resolution-minimality assertion.

Now transfer only the numerical class to the independently chosen minimal resolution $P_0$. Define $H_0:=r_*H_S$ in the numerical Picard group, with intersection pairings computed through the proper birational map $r:S_0\to P_0$, rather than claiming that the line bundle $\mathcal H|_{S_0}$ descends. Explicitly, for every $\mathbb Q$-Cartier class $A$ on $P_0$,
$$H_0\cdot A:=H_S\cdot r^*A.$$
Since $\lambda_S=\lambda_0\circ r$, the relation on $S_0$ gives
$$2r_*H_S=r_*S^*\bar W_0=r_*r^*(\lambda_0^*\bar W_0)
\sim_{\rm num}\lambda_0^*\bar W_0,$$
by the projection formula on the numerical classes. Consequently $2H_0=\lambda_0^*\bar W_0$ numerically on $P_0$. This proves the relation inside $\operatorname{Pic}(P_0)\otimes\mathbb Q$ without dividing in that group. In particular $H_0^2=2$ and $H_0$ has integral intersections with curves. Restriction of $H_S$ to any non-exceptional strict transform $r^{-1}_{\rm st}\bar N\subset S_0$ commutes with these pairings, so $H_0$ is nef and non-null strictly away from $C$ and the remaining ADE curves; the latter curves are precisely $H_0$-null, and every other curve has positive integral degree. In particular $(2H_0)^2=8$. The global relation $2K_{Z_0}\sim_{\mathbb Q}0$, already used for the trait family, gives $K_{P_0}=-C/2$ on this ordinary minimal resolution by the Wahl discrepancy $-1/2$ and crepancy along the ADE curves, without transferring a canonical sheaf from $S_0$. The curve $C$ has $C^2=-4$ and is disjoint from the ADE curves. No division in $\operatorname{Pic}(P_0)$ is used; the equality $2H_0=\lambda_0^*\bar W_0$ is in its numerical Picard group.

## 2. Descent to an ample class on the partially resolved surface

Put $D=2H_0-C/2$. Then
$$D^2=7,\qquad D.C=2,\qquad D.H_0=4,$$
and $D$ vanishes on each remaining ADE curve $E$ by disjointness and $H_0.E=0$. Thus it is not claimed to be positive on all curves or to be ample on $P_0$ itself.

First handle $C$ or an ADE curve directly: $D.C=2$, and $D.E=0$ for each ADE curve $E$.

Now let $N$ be any other irreducible curve, so $H_0.N\ge1$ and $C.N\ge0$. If $N^2<0$, adjunction reads
$$N^2-\tfrac12 C.N=2p_a(N)-2\ge-2,$$
hence $C.N/2\le1$. Consequently
$$D.N=2H_0.N-C.N/2\ge1.$$

It remains to consider $N^2\ge0$. Put $p=H_0.N\ge1$ and $q=C.N\ge0$, and write
$$N_{\rm sp}=\frac p2H_0-\frac q4C$$
for the projection of $N$ to the span of $H_0$ and $C$. This projected vector has the stated intersections with $H_0$ and $C$, so orthogonal projection gives
$$N^2\le N_{\rm sp}^2=\frac{p^2}{2}-\frac{q^2}{4}$$
by negative definiteness of the complementary numerical subspace. If $D.N=2p-q/2\le0$, then $q\ge4p$ and therefore
$$N^2\le N_{\rm sp}^2\le\frac{p^2}{2}-4p^2=-\frac{7p^2}{2}<0,$$
a contradiction. Hence $D.N>0$. This explicitly excludes both the zero and negative-intersection cases.

In summary, $D$ is nef and big on $P_0$, not strictly positive on the exceptional locus: its null locus is exactly the remaining ADE curves disjoint from $C$. In particular $D$ descends to a $\mathbb Q$-Cartier class on $X_0$ with square $7>0$ and positive degree on every curve there. By Nakai--Moishezon on the Du Val surface $X_0$, $W_0'$ is ample. This proves ampleness after descent and works unchanged for increased branch contact.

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
