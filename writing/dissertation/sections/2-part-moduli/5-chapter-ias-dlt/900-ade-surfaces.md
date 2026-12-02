### ADE Surfaces

The surfaces of Alexeev--Thompson provide the normal components, with their boundary and branch data, used in the stable degenerations considered here. We work over $\CC$. The definitions and classification below follow [@AT17, §§2--4]; their use in Enriques degenerations is developed in [@AEGS25, §6, pp. 612--619]. The page references to @AT17 refer to the printed pagination of arXiv:1712.07932v3.

#### Boundary, branch divisor, and anticanonical cover {#sec:ade-boundary-branch-cover}

Let $Y$ be a normal projective surface and $C$ a reduced effective Weil divisor, possibly zero. An index-at-most-two log del Pezzo surface with boundary has $(Y,C)$ log canonical and
$$
L=-2(K_Y+C)
$$
an ample Cartier divisor. In particular, it is $2(K_Y+C)$ that is Cartier; $C$ itself need not be Cartier. To specify a double-cover pair, choose a reduced divisor
$$
B\in |L|,
\qquad
\left(Y,C+\frac{1+\eps}{2}B\right)\ \text{log canonical for }0<\eps\ll1.
$$
Here $C$ is the **boundary**, while $B$ is the **branch divisor** and varies in the indicated linear system. These are separate pieces of data [@AT17, Lemma 2.3 and Remark 2.4, pp. 6--7].

Write $\mathcal M=\omega_Y(C)$, a rank-one reflexive sheaf, so that $\mathcal M^{[2]}\simeq\mathcal O_Y(-L)$. A section $s\in H^0(Y,\mathcal O_Y(L))$ with divisor $B$ defines the algebra
$$
\mathcal A=\mathcal O_Y\oplus\mathcal M,
\qquad
\mathcal M\otimes\mathcal M\longrightarrow
\mathcal M^{[2]}\xrightarrow{s}\mathcal O_Y.
$$
The associated cover $\pi\colon X=\operatorname{Spec}_Y\mathcal A\to Y$ is normal under the stated hypotheses. This reflexive construction also specifies the cover when $\mathcal M$ is not a line bundle. Let $\sigma$ be its deck involution, $D=(\pi^{-1}C)_{\mathrm{red}}$, and $R=(\pi^{-1}B)_{\mathrm{red}}$. Then $R$ is an ample Cartier divisor, and, as Weil divisors,
$$
D=\pi^*C,\qquad 2R=\pi^*B.
$$
With compatible canonical divisors, logarithmic Hurwitz gives
$$
\begin{aligned}
K_X+D&=\pi^*\left(K_Y+C+\frac12B\right)\sim0,\\
K_X+D+\eps R
&=\pi^*\left(K_Y+C+\frac{1+\eps}{2}B\right).
\end{aligned}
$$
The first divisor is Cartier. The second is ample, since it is $\QQ$-linearly equivalent to $\eps R$; downstairs the corresponding divisor is $\QQ$-linearly equivalent to $\eps B/2$. Log canonicity of these two weighted pairs is equivalent [@AT17, Lemma 2.3, p. 6]. Thus the branch contribution is already present in $K_X$; the unweighted identity has no additional $R$ on its left side.

Conversely, the objects upstairs are **$(K+D)$-trivial polarized involution pairs**: $X$ is normal projective, $D$ is reduced and invariant, $K_X+D$ is Cartier and linearly trivial, the divisorial fixed locus is an ample Cartier divisor $R$, and $(X,D+\eps R)$ is log canonical for sufficiently small positive $\eps$. Isolated fixed points are allowed. This is the precise correspondence of [@AT17, Definition 2.1 and Lemma 2.3, pp. 5--6]. In particular $R\ne0$. A generator of $H^0(X,\mathcal O_X(K_X+D))$ changes sign under $\sigma$: at a general point of $R$, the action is $(u,v)\mapsto(u,-v)$ and the logarithmic form is an ordinary nonvanishing two-form there.

The weighted log-canonicity condition controls the branch singularities. It implies that $B\cap C$ consists of smooth transverse intersection points of $Y$, and that a singular point of $Y$ lying on $B$ is Du Val and lies outside $C$ [@AT17, Lemma 2.3(5) and Remark 3.3, pp. 6, 8]. The latter necessary condition alone is insufficient: on $Y=\PP^2$ with $C=0$, take a reduced sextic containing four distinct lines through one point. Blowing up that point gives discrepancy
$$
1-4\frac{1+\eps}{2}=-1-2\eps<-1,
$$
although $Y$ is smooth and $B\in|-2K_Y|$.

At a point where $Y$ and $B$ are smooth, the cover is smooth: the local equation $u^2=x$ has coordinates $(u,y)$. If also $C=(y=0)$, then $D=(y=0)$ and $R=(u=0)$ meet transversely on this smooth cover. An ordinary node of the branch curve on a smooth base instead gives $u^2=xy$, an $A_1$ singularity. These calculations distinguish singularities of the branch curve, singularities of the base, and singularities of the cover.

#### Types I, II, and III

Let $f\colon\widetilde X\to X$ be the minimal resolution of such an involution pair. Define the crepant boundary by
$$
K_{\widetilde X}+\widetilde D=f^*(K_X+D).
$$
This $\widetilde D$ is effective and reduced, and can include exceptional curves as well as the strict transform of $D$. The alternatives in [@AT17, Lemma 2.5, p. 7] are:

| Type | Boundary on the resolution and geometry |
| --- | --- |
| I | $D=\widetilde D=0$; $X$ is a K3 surface with at worst Du Val singularities, and $\sigma$ is nonsymplectic. |
| II | $(X,D)$ is strictly log canonical and $\widetilde D$ consists of one smooth elliptic curve or two disjoint isomorphic smooth elliptic curves. |
| III | $(X,D)$ is strictly log canonical and $\widetilde D$ is a cycle of rational curves. |

The type is therefore read from the crepant boundary on the resolution. In Type I the ample ramification divisor $R$ is still present. In Types II and III, contracting part or all of $\widetilde D$ can change the visible boundary on $X$; an assertion about $\widetilde D$ cannot be transferred to $C$, $D$, or $B$ without analyzing those maps.

#### ADE shapes, toric polygons, and priming

An **ADE surface**, respectively an **affine ADE surface**, is a surface with boundary $(Y,C)$ obtained by the explicit pure-shape and priming constructions of [@AT17, §3, Definitions 3.1--3.2, p. 7]. The ADE cases have Type III and the affine cases have Type II. The decorated Dynkin diagram specifies the shape and its associated root lattice. It does not give the dual graph of $C$: a pure Type III shape has exactly two boundary components, irrespective of the rank of its root lattice [@AT17, Definition 3.6, p. 8]. Choosing the additional $B$ satisfying the preceding conditions gives an ADE pair and its ADE double cover.

The toric construction begins with an integral polygon $P$ in the character lattice $M\simeq\ZZ^2$ and a distinguished vertex $p_*$. Let $(Y,L_P)$ be its polarized toric surface and let $C$ be the sum of the divisors for the edges through $p_*$. Suppose every other edge is at lattice distance two from $p_*$. If $C'$ is the sum of those other toric divisors, the section indexed by $p_*$ has divisor $2C'$. Consequently
$$
L_P\sim2C',\qquad K_Y+C+C'\sim0,
\qquad L_P\sim-2(K_Y+C).
$$
The toric boundary pair $(Y,C+C')$ is log canonical, hence so is $(Y,C)$ [@AT17, Lemma 3.4, p. 8]. All pure Type III shapes are obtained torically; the affine list also has the nontoric constructions of §3B. The fan of a toric surface here is the two-dimensional normal fan of $P$.

The four illustrated polygons below are entries of [@AT17, Table 1, p. 9]:

| Shape | $p_*$ | Vertices of $P$ |
| --- | --- | --- |
| $A_3$ | $(0,2)$ | $(0,2),(0,0),(4,0)$ |
| $A_4^-$ | $(0,2)$ | $(0,2),(0,0),(5,0)$ |
| $D_5^-$ | $(2,2)$ | $(2,2),(0,2),(0,0),(3,0)$ |
| ${}^-E_8^-$ | $(2,2)$ | $(2,2),(0,3),(0,0),(5,0)$ |

For a pure shape, a boundary side $C_s$ is long when $L\cdot C_s=2$ or $4$, and short when it is $1$ or $3$. In the displayed Type III polygons these degrees are the edge lengths two and one; the affine toric examples have degrees four and three. Superscript minus signs record short sides [@AT17, Definition 3.6 and Notation 3.8, pp. 8--10].

Priming has specific centers and a positivity condition. Choose distinct smooth points $P_i$ of $Y$ and $C$, and length-two ideals locally of the form $(y,x^2)$ with the chosen tangent direction transverse to $C$. The weighted blowup $f\colon Y'\to Y$ can be constructed by two ordinary blowups followed by contraction of the resulting $(-2)$-curve. For the strict boundary $C'$ and the sum $F$ of its exceptional divisors,
$$
C'=f^*C-F,\qquad K_{Y'}=f^*K_Y+2F,
\qquad L'=-2(K_{Y'}+C')=f^*L-2F.
$$
A primed surface is the contraction defined by a sufficiently divisible multiple of $L'$, when $L'$ is big, nef, and semiample. Starting from a **pure** shape, [@AT17, Theorem 3.18, p. 12] proves that these requirements hold exactly when
$$
(L')^2>0,\qquad L'\cdot C'_s\ge0
\quad\text{for every boundary side }C_s.
$$
For $k$ centers, with $k_s$ on $C_s$, the numerical changes are $(L')^2=L^2-2k$ and $L'\cdot C'_s=L\cdot C_s-k_s$ [@AT17, Definitions 3.13--3.15 and Lemma 3.17, pp. 11--12]. If the center is $B\cap C$ and the direction is tangent to $B$, the corresponding operation upstairs is an ordinary blowup at $R\cap D$. Its strict boundary satisfies $K_{X'}+D'=p^*(K_X+D)$, because $K_{X'}=p^*K_X+E$ and $D'=p^*D-E$. The subsequent contraction must still satisfy the stated positivity criterion. The construction does not require the resulting surface to be toric.

The classification has a precise domain: the normal log canonical **non-klt** pairs $(Y,C)$ with reduced, possibly empty $C$ and ample Cartier $-2(K_Y+C)$ are exactly the pure and primed ADE and affine ADE surfaces [@AT17, Theorem A, p. 19; proof in §4, pp. 19--24]. Type I belongs to the separate klt case. Applying this classification to a component of a degeneration requires checking these hypotheses for that component and its actual boundary.

#### Stable limits and the moduli fan

For a stable pair, normalization adds the reduced conductor to the strict transform of the boundary. In the present notation this gives
$$
\nu^*\left(K_Y+C+\frac{1+\eps}{2}B\right)
=K_{Y^\nu}+C^\nu+\frac{1+\eps}{2}B^\nu,
$$
where $C^\nu$ includes the conductor. Fix $e>0$ and a rational $0<\eps\ll1$. A **stable del Pezzo pair** here is an slc pair $(Y,C+(1+\eps)B/2)$ with $B$ ample Cartier, $B^2=e$, and $2(K_Y+C)+B\sim0$. A **stable ADE pair** is such a pair whose normalized components, with the displayed conductor boundary, are ADE pairs [@AT17, Definitions 6.1--6.3 and 6.7, pp. 29--30]. Families are objects of @def:moduli-functor with this coefficient vector, with $B$ relative Cartier and the divisorial sheaf $(\omega_{Y/T}^{\otimes2}(2C+B))^{**}$ trivial locally on the base; morphisms preserve both $C$ and $B$. These are relative conditions, including the base-change conditions of the stated KSBA functor [@AT17, Definition 6.4].

Fix one ADE shape and take its reduced closure in the stable-pair moduli space, as in [@AT17, Definition 6.6, p. 30]. Theorem 6.38 on p. 37 proves that this closure is proper and all its stable limits are stable ADE pairs. For a pure shape of root lattice $\Lambda$, its normalization is
$$
V^{\mathrm{semi}}_\Lambda/W_\Lambda,
$$
where $V^{\mathrm{semi}}_\Lambda$ is the projective toric variety for the generalized Coxeter fan. For primed shapes the theorem specifies the necessary lattice extension $\Lambda\subseteq\Lambda'$ and additional action $W_0$, giving $V^{\mathrm{semi}}_{\Lambda'}/(W_\Lambda\rtimes W_0)$ with the data of Theorems 5.11--5.12. This is a description of the normalization of the specified moduli space. For the pure shape, its fan lives in $\operatorname{Hom}(\Lambda,\RR)$; it is distinct from the two-dimensional normal fan defining an individual toric surface.

There is also a specific use of **folded** in this stable-pair construction. By [@AT17, Theorem 6.8 and Definition 6.9, p. 30], an irreducible stable ADE component is either normal, or its normalization is generically one-to-one on the surface and two-to-one on one or two long boundary sides. This is self-gluing along the conductor. It must be distinguished from a finite quotient of an entire surface by a second involution.

#### Two involutions and the geometric quotient problem

For the latter construction, start with an actual ADE involution pair $(X,D,\sigma)$ and a distinct regular involution $\eta$ commuting with $\sigma$, preserving $D$, and acting by $-1$ on the logarithmic two-form. Then $\eta$ also preserves $R$, and the product $\nu=\sigma\eta$ acts by $+1$. The quotients
$$
Y=X/\sigma,\qquad Z=X/\eta,\qquad Z'=X/\nu,
\qquad W=X/\langle\sigma,\eta\rangle
$$
are the geometric starting data of [@AEGS25, §6.4, pp. 615--617]. An automorphism of a root diagram supplies none of the required regular actions, lifts to the cover, or extension across a projective boundary by itself.

The divisor bookkeeping can be fixed independently of a classification. For a finite quotient $q\colon S\to T$ of normal surfaces and an invariant divisor $\Delta$, let $a$ be the coefficient of a prime upstairs and $e$ its ramification index. If
$$
K_S+\Delta=q^*(K_T+\Delta_T),
$$
then the corresponding downstairs coefficient is
$$
b=\frac{e-1+a}{e}.
$$
Indeed, the coefficient of the ramification divisor is $e-1$, so comparison gives $eb=e-1+a$. For a double quotient, a ramified divisor with upstairs coefficient $0$, $1$, or $\eps$ therefore has downstairs coefficient $1/2$, $1$, or $(1+\eps)/2$, respectively. These are coefficients of the logarithmic quotient divisor. Ordinary pushforward of an integral Weil divisor has integral coefficients, determined by degrees of residue-field extensions; it does not create half-integral coefficients.

For example, if the divisorial ramification $F$ is contained in an invariant reduced boundary $D$, and $D_T$ is its reduced image, then
$$
q^*D_T=D+F,\qquad K_S=q^*K_T+F,
\qquad K_S+D=q^*(K_T+D_T).
$$
This accounts for boundary ramification without changing the coefficient-one boundary. At a general boundary point, an involution fixing that boundary pointwise has action $(x,y)\mapsto(-x,y)$ with $D=(x=0)$; it preserves $dx/x\wedge dy$. Thus a nonsymplectic involution has no fixed boundary curve, while a symplectic involution has no fixed curve outside the boundary. This is the local distinction used in [@AEGS25, §6.4].

In particular, if $\eta$ has no fixed curves, $X\to Z$ is quasi-étale and
$$
2(K_Z+D_Z)\sim0,\qquad K_Z+D_Z\not\sim0,
$$
for the reduced boundary image $D_Z$. To see this, the square of the logarithmic two-form descends and has divisor $-2D_Z$. A trivialization of $K_Z+D_Z$ would instead pull back to an invariant nonzero logarithmic two-form, contradicting the character $-1$. For $X\to Z'$, all divisorial ramification is in $D$, and the invariant logarithmic two-form descends using the preceding Hurwitz identity, giving $K_{Z'}+D_{Z'}\sim0$. The order-two assertion for $Z$ concerns its log canonical divisor class; it does not assert local Cartier index two at every point.

A full non-simply-laced quotient classification additionally has to determine $(W,C_W,B_W)$, Cartier and reflexive classes, every divisorial and isolated branch locus, and the actual families realizing each decorated $B$, $C$, or $BC$ shape. The existing [two-cover question (`qst:abcde-two-covers`)](https://github.com/dzackgarza/research/blob/main/writing/coble/stable-limits/abcde-surfaces.md#qst:abcde-two-covers), owned by [research#875](https://github.com/dzackgarza/research/issues/875), retains precisely this target. It also reconciles the hypotheses and divisor conventions of [@AEGS25, Proposition 6.1, pp. 615--616] with the boundary-ramified Example 6.4 on p. 618: the del Pezzo involution has the nonzero fixed divisor $R$, and that example has a fixed boundary curve for the induced involution of $Y$.

The torus calculation illustrates why quotient geometry needs its own data. Under $(x,y)\mapsto(-x,-y)$, a character $x^ay^b$ is invariant exactly when $a+b$ is even. The invariant character lattice is therefore
$$
M_{\mathrm{even}}=\{(a,b)\in\ZZ^2:a+b\in2\ZZ\}.
$$
The finite toric quotient has the same fan in the common real cocharacter space and the enlarged cocharacter lattice $\operatorname{Hom}(M_{\mathrm{even}},\ZZ)$. Its polarization polygon is read in $M_{\mathrm{even}}$ after choosing a descended polarization; replacing the original polarization by a positive power scales its polygon. This is the lattice change used for the compatible toric models of [@AEGS25, §6.5, pp. 617--618], and it determines the quotient and its ramification. A lift preserving the branch equation and the separate branch calculations remain essential.

#### Quasi-étale covers of $\tfrac14(1,1)$ singularities

For a smooth complex Enriques surface, the canonical K3 cover is étale and its involution is free [@AEGS25, §2.1]. The canonical cover of an index-two log Enriques surface can instead have isolated fixed points. The local canonical cover of a $\tfrac14(1,1)$ singularity is a different construction from the polarized Type I case above. Let $\mu_4$ act on $\AA^2$ by $(u,v)\mapsto(iu,iv)$. The determinant character has kernel $\mu_2$, so the index-one cover of $\tfrac14(1,1)$ is
$$
\AA^2/\mu_2\longrightarrow\AA^2/\mu_4.
$$
The source has invariant ring
$$
\CC[a,b,c]/(ac-b^2),\qquad (a,b,c)=(u^2,uv,v^2),
$$
and hence an $A_1$ singularity. The residual involution sends $(a,b,c)$ to $(-a,-b,-c)$ and fixes only the origin. The cover is étale away from that point, but not at it. It is also not flat: the maximal ideal of the quotient vertex pulls back to the degree-two invariant monomials, so its fibre has coordinate ring
$$
\CC[a,b,c]/(a,b,c)^2
$$
of length four, whereas the generic fibre has length two. Thus this quasi-étale canonical cover is distinct from a finite flat double cover with an invertible trace-zero module; absence of divisorial branch does not identify the two constructions.

The target is the cone over the rational normal quartic, whose minimal resolution has one exceptional curve $E$ with $E^2=-4$. Writing $K_{\widetilde S}=f^*K_S+aE$, adjunction gives
$$
K_{\widetilde S}\cdot E=-2-E^2=2=-4a,
\qquad a=-\frac12.
$$
Thus the quotient is klt and noncanonical. This cover has no divisorial ramification; the ample fixed divisor required in an Alexeev--Thompson polarized involution pair is absent. It demonstrates directly that quasi-étale does not mean étale at a singular point.

#### Illustrated pure shapes

The distinguished vertices and boundary sides in these four examples are those specified in the polygon table above.

![The $A_3$ surface.](figures/rendered/objects/ade/A3.pdf){width=48%} ![The $A_4^-$ surface.](figures/rendered/objects/ade/A4-minus.pdf){width=48%}

*Left:* the $A_3$ surface.
*Right:* the $A_4^-$ surface.

![The $D_5^-$ surface.](figures/rendered/objects/ade/D5-minus.pdf){width=48%} ![The ${}^-E_8^-$ surface.](figures/rendered/objects/ade/minus-E8-minus.pdf){width=48%}

*Left:* the $D_5^-$ surface.
*Right:* the ${}^-E_8^-$ surface.

