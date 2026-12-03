# Repaired proof on the normal quarter-singularity + Du Val locus

## Statement and endpoint notation

Use $U,Y_{\rm res},Y_{\rm con},G^\nu,\pi_0,\pi_1$ and $\varepsilon$ from the resolved/contracted comparison. Let $z$ be a closed normalized contracted endpoint whose underlying stable pair $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface $Z_0$, exactly one $1/4(1,1)$ point and only Du Val singularities away from it. Then $\pi_1^{-1}(z)$ is finite. If $y$ is a normalized resolved point whose underlying central surface arises by the minimal extraction $\mu_0:X_0\to Z_0$ of this quarter point alone, with exceptional curve $C$, and if the boundary is
$$W_0'=\mu_0^*\bar W_0-\tfrac12C,$$
then $\pi_0^{-1}(y)$ is also finite. Here $W_0'$ is the divisorial specialization, not necessarily the strict transform under increased branch contact. All such matched endpoints also lie in one common open subset of $G^\nu$ on which both projections are isomorphisms onto open images. No conclusion is asserted at reducible/nonnormal endpoints or at other non-Gorenstein singularities, for unnormalized closure branches, or globally undecided projections.

## 1. Traitwise extraction and simultaneous Du Val resolution

Take any generic-$U$ contracted stable family $f_1:\mathcal Z\to T$ at such a point. As proved in `prop:extra-node-reverse-fibre`, the underlying family is normal and $\mathbb Q$-Gorenstein: the generic relation $2K\sim0$ extends to the integral Weil divisor $2K_{\mathcal Z/T}$, and the sole integral reduced vertical prime removes the vertical discrepancy. The persistent non-Gorenstein locus becomes a section after finite base extension. Hacking's versal $\mathbb Q$-Gorenstein family (equation (2.1) and the paragraph following Remark 2.1), together with the $\mu_2$-fixed-locus calculation, makes the completed germ a product. Its section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ is flat near $\mathcal E$, with the minimal $1/4(1,1)$ extraction on both fibres and no exceptional vertical surface. Retaining additional Du Val points changes exactly that: they remain in place. Let $\mathcal C$ be the exceptional relative $(-4)$-curve and put
$$\mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$
The canonical formula is $K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\mathcal C/2$. The cyclic index-one-cover total family is flat over the trait; it is not claimed to be flat of rank two over the singular surface.

After a further finite extension, resolve the remaining Du Val points simultaneously. Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, applies to this family of rational double points, as Liedtke--Matsumoto, Proposition 3.1, makes explicit. Its output may be a regular proper algebraic space $\mathcal P\to T$, not necessarily a projective scheme over $T$. Let $S_0$ denote its special fibre, a projective but not necessarily minimal resolution of $X_0$, and let $S$ be the corresponding pullback of $\lambda$. For the intersection calculation below, independently take the ordinary minimal projective resolution $P_0$ of $X_0$ and its canonical map to $Z_0$. The natural map is a blow-down $r:S_0\to P_0$, not a map $P_0\to S_0$. No minimality is inferred from the simultaneous theorem, and no line-bundle descent along $r$ is asserted.

The generic degree-two polarization is integral on the generic resolved Coble surface: indeed $W\sim K_S+2h$ there, with $W$ an integral divisor and Picard torsion-freeness, exactly as in the generic recovery of the two pairs. After finite base extension choose its representative and extend it to a Cartier divisor $\mathcal H$ on the regular $\mathcal P$. On the generic fibre $\lambda^*\bar{\mathcal W}\sim2\mathcal H$. Extend an integral multiple of the corresponding rational equivalence to the total function field. Every vertical divisor is a multiple of the integral reduced special fibre $S_0$, which is the pullback of the principal point divisor on the trait. Thus, after multiplying by that integer, the difference between $\lambda^*\bar{\mathcal W}$ and $2\mathcal H$ is principal on the regular total space $\mathcal P$. Restricting and clearing that positive integer gives the exact relation on $S_0$:
$$2H_S\sim_{\mathbb Q}S^*\bar W_0,\qquad H_S=\mathcal H|_{S_0}.$$
This relation is direct and uses no resolution-minimality assertion.

Now transfer $H_S$ to the independently chosen minimal resolution $P_0$ by birational divisor pushforward. Define $H_0:=r_*H_S$ as an integral Weil divisor on the smooth surface $P_0$, hence as an integral Cartier divisor; no descent of a chosen line bundle is asserted. Pushforward takes principal divisors to principal divisors, and $r_*r^*B=B$ for a rational Cartier class $B$. Since $\lambda_S=\lambda_0\circ r$, the relation on $S_0$ gives
$$2H_0\sim_{\mathbb Q}r_*S^*\bar W_0=r_*r^*(\lambda_0^*\bar W_0)
=\lambda_0^*\bar W_0.$$
Thus $2H_0$ is rationally equivalent, hence numerically equivalent, to $\lambda_0^*\bar W_0$ on $P_0$, without dividing in that group. Integrality of intersections is asserted only for integral Cartier divisors and integral curves, not for every rational Cartier class. In particular $H_0^2=2$ and $H_0$ has integral intersections with integral curves. Restriction of $H_S$ to any non-exceptional strict transform $r^{-1}_{\rm st}\bar N\subset S_0$ commutes with these pairings, so $H_0$ is nef and non-null strictly away from $C$ and the remaining ADE curves; the latter curves are precisely $H_0$-null, and every other curve has positive integral degree. In particular $(2H_0)^2=8$. The global relation $2K_{Z_0}\sim_{\mathbb Q}0$, already used for the trait family, gives $K_{P_0}=-C/2$ on this ordinary minimal resolution by the Wahl discrepancy $-1/2$ and crepancy along the ADE curves, without transferring a canonical sheaf from $S_0$. The curve $C$ has $C^2=-4$ and is disjoint from the ADE curves. No division in $\operatorname{Pic}(P_0)$ is used; the equality $2H_0=\lambda_0^*\bar W_0$ is in its numerical Picard group.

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

## 3. Actual stable families, high-weight section rings, and the common open comparison

**Actual stable families and section-ring base change.** We first prove the required semiampleness statement without assuming a relative contraction in advance. Let $T=\operatorname{Spec}A$ be a trait, and let $f:\mathcal X\to T$ be projective and flat with geometrically integral normal fibres. Let $\mathcal L$ be invertible on $\mathcal X$. Suppose that on each fibre $t$ there is a projective birational contraction $g_t:X_t\to Z_t$ onto a normal projective surface and an ample invertible $M_t$ such that
$$L_t\simeq g_t^*M_t,\qquad Rg_{t*}\mathcal O_{X_t}\simeq\mathcal O_{Z_t}.$$
Then, after a sufficiently high Veronese, the positive graded pieces of $R=\bigoplus_{j\ge0}f_*\mathcal L^{Nj}$ are finite free and commute with every base change, $R$ is finitely generated, and $\operatorname{Proj}_TR$ is flat and projective over $T$, commutes with arbitrary base change, and its morphism from $\mathcal X$ restricts on each fibre to the stated contraction $g_t$.

Indeed, the projection formula and Leray spectral sequence give
$$H^i(X_t,L_t^m)=H^i(Z_t,M_t^m).$$
By Serre vanishing on the **ample target** $Z_t$ [@stacks-0B5U], choose $N$ so that these groups vanish for $i>0$ and $m\ge N$ on both fibres and $M_t^N$ is generated on both fibres. For $j>0$, Stacks Project Lemma 36.30.4 [@stacks-0B91] makes $Rf_*\mathcal L^{Nj}$ perfect with arbitrary derived base change. Its fibre complexes are concentrated in degree zero, hence the perfect complex over the local DVR is represented by a finite free module in degree zero. Thus the positive graded pieces have every ordinary base-change compatibility. Degree zero is $\mathcal O_T$ by reduced geometrically connected proper fibres. More explicitly, the uniformizer sequence shows no uniformizer torsion in $H^1(\mathcal X,\mathcal O)$, and the perfect complex for $Rf_*\mathcal O$ with its Tor spectral sequence gives arbitrary base change in degree zero as well.

The special-fibre graded ring is the ample section ring on $Z_0$, hence finitely generated. Lift a finite set of homogeneous algebra generators to $R$ using the proved special base change. Nakayama in each degree proves that their span is all of $R$. Joint generation on both fibres gives generation on $\mathcal X$ by Nakayama, so evaluation defines the section-ring morphism from $\mathcal X$. Formation of Proj commutes with arbitrary base change, and its degree-zero homogeneous charts are direct summands of localizations of a base-flat graded algebra, hence flat. On each fibre this Proj is $\operatorname{Proj}\bigoplus_jH^0(Z_t,M_t^{Nj})$, so its morphism is exactly $g_t$. This proves the claimed trait lemma.

**Higher direct images at the quarter germ.** Apply the lemma first to the actual quarter extraction $g_t$ on either fibre. Its entire exceptional curve is $C\simeq\mathbb P^1$, with $\mathcal O_C(C)=\mathcal O_{\mathbb P^1}(-4)$; away from that point $g_t$ is an isomorphism onto the normal target $Z_t$. The completed vertex germ is the cone on the fourth Veronese of $\mathbb P^1$, resolved by its vertex blowup. On the two standard charts, the maximal ideal of the vertex pulls back to $\mathcal O(-C)$: the five degree-four generators have a common factor defining the zero section, and one is a generator of that ideal on each chart. For every $n\ge1$ there is an exact sequence
$$0\longrightarrow\mathcal O_C(4n)\longrightarrow\mathcal O_{(n+1)C}
 \longrightarrow\mathcal O_{nC}\longrightarrow0.$$
All higher cohomology of $\mathcal O_C(4n)$ and of $\mathcal O_C$ vanishes, so induction gives
$$H^i(\mathcal O_{nC})=0\qquad(n\ge1,\ i>0).$$
The theorem on formal functions [@stacks-02OC], applied over the local ring of the vertex, and faithful flatness of completion therefore give $R^ig_{t*}\mathcal O=0$ there for $i>0$. It vanishes away from the vertex as well, and proper birationality with normal target gives $g_{t*}\mathcal O=\mathcal O_{Z_t}$. Hence $Rg_{t*}\mathcal O\simeq\mathcal O_{Z_t}$ without assuming a relative contraction before the section ring is constructed.

**Reverse identification.** The stability input is the crepant identity: on each fibre the increased-coefficient log class is $\mu^*(K_Z+\varepsilon\bar W)$, relatively nef and big with special null locus exactly $C$. Extracting and subtracting the effective part gives log canonicity by decreasing an effective boundary, and the actual normal projective flat family has reduced geometrically connected fibres. Inversion of adjunction gives log canonicity after adding the special fibre.
On each fibre of the already constructed extraction $\widehat{\mathcal S}$, the low-weight log class
$$K+\tfrac12C+\varepsilon W'=\varepsilon W'$$
is ample by the numerical descent above. Apply the trait lemma with the identity contractions to a divisible Cartier multiple of this class. Its positive Veronese therefore has finite-free graded pieces with arbitrary base change, degree zero $\mathcal O_T$, and flat relative Proj. The common-regular-log-resolution comparison of @thm:coble-two-pair-arcwise-models identifies this section ring with the actual resolved stable reduction, including its boundary, rather than inferring a family from its special surface: coefficient one is included on the reduced vertical and generic-exceptional support, discrepancy differences are effective, and normality pushes their positive multiples back to the structure sheaf. Its special pair is precisely $(X_0,C/2+\varepsilon W_0')$.

**Forward comparison from the high-weight ring.** Start instead with a resolved stable family over generic $U$ having closed pair $(X_0,C/2+\varepsilon W_0')$. Put
$$D_{\rm inc}=K_{\mathcal X/T}+\tfrac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W'.$$
After passing to a sufficiently divisible Cartier multiple $\mathcal L$, the preceding calculation shows that on each fibre $L_t=g_t^*M_t$, where $g_t$ is the quarter contraction and $M_t$ is the ample invertible multiple of $K_{Z_t}+\varepsilon\bar W_t$. Apply the trait lemma to construct the high-weight relative Proj. The common-resolution calculation of @thm:coble-two-pair-arcwise-models, with coefficient one on the reduced vertical and generic-exceptional support and the generic crepant identity on $C$, identifies that Proj with the **actual contracted stable reduction**, including its boundary, and identifies its special pair with $(Z_0,\varepsilon\bar W_0)$. Arbitrary base change is part of the lemma, not an invocation of ample Serre vanishing on $\mathcal X_t$ or on the null curve $C$. No assertion about all reflexive pluricanonical powers is made.

Every closed normalized graph point above $z$ or $y$ is realized by such an actual generic-$U$ trait after finite base change. The reverse and forward high-Veronese comparisons force its opposite unnormalized class to be respectively $(X_0,C/2+\varepsilon W_0')$ or $(Z_0,\varepsilon\bar W_0)$, in each case a single class. The possible normalized coordinates then lie in a finite normalization fibre, so both $\pi_1^{-1}(z)$ and $\pi_0^{-1}(y)$ are finite schemes. Unibranching and injectivity of normalization are not used.

**The common open comparison.** Let $U_i\subset Y_i$ be the maximal open over which the proper birational projection $\pi_i:G^\nu\to Y_i$ is an isomorphism. Since each $Y_i$ is normal, Stacks Project Lemma 33.17.3(3) [@stacks-0BFP] puts every finite-fibre point proved above in the corresponding $U_i$. In particular, $\pi_1$ is an isomorphism near $z$, so its scheme fibre there is one reduced point $g$. That point lies over $y$, and the forward finite-fibre conclusion puts $g$ over $y$ in $\pi_0^{-1}(U_0)$ as well. Hence
$$V=\pi_0^{-1}(U_0)\cap\pi_1^{-1}(U_1)$$
is an open subset of $G^\nu$ containing every matched graph point above the quarter--ADE endpoints. Its two projections are isomorphisms onto their open images in $Y_{\rm res}$ and $Y_{\rm con}$, so the dense-locus correspondence is an isomorphism on those common open images. All previous Type II/III, other-singularity, reducible/nonnormal, unnormalized-branch, and global limitations remain unchanged.

## Source inputs checked

* Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, with the exact simultaneous-RDP application stated in Liedtke--Matsumoto, *Good Reduction of K3 Surfaces*, Proposition 3.1; arXiv:1411.4797v3. Projectivity of the total simultaneous resolution is not assumed.
* Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1, for versality among $\mathbb Q$-Gorenstein deformations only.
* Stacks Project Lemmas 30.17.1 (0B5U), 36.30.4 (0B91), Theorem 30.20.5 (02OC), Lemma 33.17.3(3) (0BFP), and Lemma 48.23.3 (0C0Z).
* ABIP normalized marked-family reductions only for the actual generic-$U$ high-weight traits and their stable reductions, not as classification of central components.
