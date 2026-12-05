::: {.lemma #lem:literal-tuple-underlying-presentation title="Underlying presentations of arbitrary retained enhancements"}

Let $Y=(q:X\to S,\iota,h_S)$ be a complex object of $\mathcal K_2^{\mathrm{an}}$, and suppose that $j$ and $c$ exist satisfying every clause of @def:resolved-coble-cover-tuple, with no condition that $j$ be the presenting involution or $j\ne\iota$. Then $Y$ is isomorphic, as a polarized Coble cover, to the underlying object of an actual one-node invariant $(4,4)$ presentation. In particular its period lies in $O$.

::: {.proof}
Write $E=\Fix(\iota)$, $h=q^*h_S$, and choose a line $H$ representing $h$. The allowed contraction gives $h=c^*A$ with $A$ ample, so $H$ is nef and big, $H\cdot E=0$, and every irreducible curve $D$ with $H\cdot D=0$ is contained in $E$. Throughout this proof $D^2$ is even, by adjunction on the K3 surface. No condition on $j$ is used below; only this permitted contraction and the Coble cover are needed.

**1. Cohomology and base-point freeness.** Big-and-nef vanishing and Riemann--Roch on a K3 surface [@Huy16, Chapter 2, Proposition 3.1 and Remark 3.3] give, for $n>0$,
$$
H^i(X,nH)=0\quad(i>0),\qquad h^0(X,nH)=2+2n^2.
$$
Trace splitting for $q$ identifies the invariant part with $H^0(S,nh_S)$. It is a direct summand, so its higher cohomology also vanishes. Rationality of $S$, $h_S^2=2$, $K_S h_S=0$, and Riemann--Roch give
$$
h^0(V_n^+)=h^0(V_n^-)=1+n^2,\qquad V_n=H^0(X,nH).
$$
In particular $h^0(H)=4$. If $|H|$ were not base-point free, Saint-Donat's fixed-part theorem [@Huy16, Chapter 2, Corollary 3.15(ii)] would give $H=mF+\Gamma$, with $F$ a smooth elliptic pencil fibre, $\Gamma\cong\PP^1$ the unique fixed rational component, $m\ge2$, and $m+1=h^0(H)=4$. Hence $m=3$, $F\Gamma=1$, and $H\Gamma=1$. The involution $\iota$ preserves $\Gamma$ but cannot fix it pointwise: its only fixed curve is $E$, and $H\Gamma=1\ne0=H\cdot E$. Thus $q|_\Gamma$ has generic degree two, and the projection formula for the actual pullback $H=q^*h_S$ makes $H\Gamma$ even, a contradiction. Therefore $|H|$ is base-point free.

**2. The image is a smooth quadric and a double cover.** The complete system gives $\varphi:X\to\PP^3$. Its image is integral and nondegenerate. In the notation of step 1, multiplication on the invariant part maps a rank-six source to $V_2^+$ of dimension five, so there is a nonzero invariant quadratic equation containing that image. The nondegeneracy and integrality force the image to be the whole quadric $Q$, and the degree formula gives
$$
4=H^2=\deg(\varphi)\,\deg(Q).
$$
Consequently $\varphi$ has generic degree two.

Suppose $Q$ were a cone. A tangent plane along a ruling has intersection $2\ell$ with $Q$ away from the vertex. Since $E$ is the only $H$-null curve, its pullback would have the form $H=2D+mE$ in $\Pic(X)$ for an integral divisor $D$ and an integer $m$. From $H\cdot E=0$ and $E^2=-2$ one obtains $DE=m$, and hence
$$
4=H^2=4D^2+2m^2.
$$
The right side is $0$ or $2\pmod8$ because $D^2$ is even, a contradiction. Therefore $Q$ is smooth, $Q\cong\PP^1\times\PP^1$. The positive-dimensional fibres of $\varphi$ are exactly the curves null for $H$, hence only $E$.

Let $X\to W\to Q$ be the Stein factorization [@stacks-03GY]. Then $W$ is normal, $\varphi$ factors as $X\xrightarrow{c_0}W\xrightarrow{\pi}Q$ with $c_{0*}\OO_X=\OO_W$, and $W$ has precisely the singularities of the section-ring contraction of a big-and-nef K3 class [@Huy16, Chapter 2, Remark 3.4]. Since only the single $(-2)$-curve $E$ is contracted, $W$ has exactly one $A_1$ point and is smooth elsewhere. The trivializing two-form on $X$ descends off that point and extends across the normal Gorenstein surface, so $\omega_W\simeq\OO_W$. Finally $\pi$ is finite of degree two and flat by miracle flatness [@stacks-00R4]: its source local rings are Cohen--Macaulay, those of $Q$ are regular, and finiteness gives the dimension equality. Thus
$$
\pi_*\OO_W=\OO_Q\oplus M^{-1},\qquad z^2=f
$$
for a line $M$ and a section $f$. The double-cover canonical formula gives $\omega_W=\pi^*(\omega_Q\otimes M)$. Since $\Pic(Q)$ is torsion-free and $\omega_W\simeq\OO_W$, $M=\omega_Q^{-1}=\OO_Q(2,2)$. The section $f$ has bidegree $(4,4)$, with exactly the ordinary node corresponding to the $A_1$ point of $W$ and no other singularity. The original $X$ is its minimal resolution, unique up to unique isomorphism; $c_0$ is the standard contraction and its trace deck is the presenting del Pezzo involution.

**3. The involution and the node have the standard form.** The Coble deck acts on the complete system and on $Q$. Step 1 gives each of its eigenspaces on $V_1$ dimension two, so its fixed locus in $\PP^3$ consists only of the projectivizations of those two subspaces. The invariant quadratic equation is block diagonal between them, and both binary blocks are nondegenerate. Hence each line meets $Q$ in two distinct points, giving four fixed corners and no fixed ruling or ruling-exchange graph on $Q$.

It follows that $\iota$ preserves both rulings and is conjugate on $Q$ to $\tau(x,y)=(-x,-y)$. If $\epsilon$ is its sheet multiplier on the covering line, then the two-form $dx\wedge dy/z$ changes by $\det(\tau)/\epsilon$. Since the given Coble involution is antisymplectic and $\det(\tau)=1$, $\epsilon=-1$; this is precisely the negative Coble lift. The unique $A_1$ node is fixed by $\iota$, hence is one of the four corners. The other corners avoid $f$: vanishing there would make the invariant equation have no linear term and would give a second singular point of the double cover. This is exactly the invariant one-node $(4,4)$ presentation of the actual construction, with the same $H$ and branch data. The unique compatible isomorphism of contracted targets identifies the original $(q,h_S)$ with that of this presentation; the retained arbitrary $j$ is not used in this identification. Its period is consequently in $O$ by the forward direction of @thm:direct-projective-essential-image(1).

:::
