# Direct Coble geometry from invariant $(4,4)$ curves {#sec-projective-coble}

## The invariant linear system {#sec-invariant-system}

The vector space $H^0\bigl(Y,\mathcal O_Y(4,4)\bigr)^\tau$ has basis the monomials whose two affine exponents have even sum.
It has dimension $13$, so its projectivization is $\bP^{12}$.

Fix a $\tau$-fixed point $p\in Y$.
Choose local coordinates $(x,y)$ centered at $p$.
An invariant local equation has the form

\[
f(x,y)
 =a_{00}+a_{20}x^2+a_{11}xy+a_{02}y^2
  +\text{terms of degree at least }4.
\]

There are no linear terms.

::: {.lemma #lem:node-condition title="node condition"}
The curve $B=(f=0)$ has an ordinary node at $p$ if and only if $a_{00}=0$ and $a_{11}^2-4a_{20}a_{02}\ne0$.
:::

::: {.proof}
The first condition says that $p\in B$.
Invariance kills the linear part.
The second condition says that the quadratic tangent cone (@def:closed-cone) is nondegenerate (@def:polarization).
This is the analytic criterion for an ordinary plane node.
:::

## Toric interpretation {#sec-coble-toric-model}

Let $Q$ be the square polytope of $\mathcal O_Y(4,4)$.
The quotient $W=Y/\tau$ is the toric surface defined by the same rational polygon but with cocharacter lattice $\bZ^2_{\mathrm{ev}} =\{(a,b)\in\bZ^2:a+b\in2\bZ\}$.

The invariant monomials are precisely the lattice points of $Q$ in this even sublattice.
If $P$ is the pyramid over $Q$ with apex corresponding to $z^2$, the K3 hypersurface is defined in the toric threefold $V_P$.
The quotient by the sign involution uses the lattice

\[
\bZ^3_{\mathrm{ev}}
 =\{(a,b,c)\in\bZ^3:a+b+c\in2\bZ\}.
\]

Passing through a chosen torus-fixed point is the vanishing of the coefficient of the corresponding vertex monomial.
The nondegeneracy of the quadratic part is the local node condition of the preceding lemma.

## The nodal K3 cover and the Coble quotient {#sec-cover-quotient}

Let $X^\sharp=\{z^2=f(x,y)\}\too Y$.

Then $X^\sharp$ has an $A_1$-singularity over $p$.
The involutions

\[
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
\qquad
\iota_{\Co}(x,y,z)=(-x,-y,-z)
\]

commute.
The first is the del Pezzo deck involution.
The second fixes the $A_1$-point.

::: {.proposition #prop:local-quarter title="local Coble quotient"}
The quotient $X^\sharp/\iota_{\Co}$ has a singularity of type $\frac{1}{4}(1,1)$ at the image of the node.
:::

::: {.proof}

The node of the branch curve lifts to an $A_1$ singularity of the double cover, so
$$
X^\sharp_{\mathrm{an}}\cong\{xy-z^2=0\}\subseteq\bC^3
$$
at the preimage of the node.
The map $\bA^2_{u,v}\to\{xy-z^2=0\}$, $(u,v)\mapsto(u^2,v^2,uv)$, is surjective with fibres the orbits (@def:group-orbit) of $(u,v)\mapsto(-u,-v)$, so $\{xy-z^2=0\}\cong\bA^2_{u,v}/\{\pm1\}$.

The involution $\iota_{\Co}$ does not act here as the deck transformation $\iota_{\mathrm{dP}} = (x,y,-z)$ of the double cover, whose fixed locus through the node is the pair of branches $\{uv = 0\}$ of the branch curve, but as $(x,y,z)\mapsto(-x,-y,-z)$, which preserves $\{xy = z^2\}$ because $(-x)(-y) = (-z)^2$.
On $\bA^2_{u,v}$ this is $(u,v)\mapsto(iu,iv)$: the unique lift, since $z=uv$ must change sign while $x=u^2$ and $y=v^2$ are fixed, and $iu$ and $iv$ retain the correct squares.

Composing the two quotients gives $\bA^2/\mu_4$ acting by $(u,v)\mapsto(\zeta u,\zeta v)$ for $\zeta^4=1$, which is the cyclic quotient singularity $\frac14(1,1)$ of @def:coxeter-vinberg-diagram's notation for quotient weights.
So the quotient has a $\frac14(1,1)$ point at the image of the node, and that is the only singular point arising from the node because the action is free away from the origin of $\bA^2$.
:::

## Equivariant smoothing {#sec-equivariant-smoothing}

Vary the constant coefficient $a_{00}$ in a one-parameter family.
For $a_{00}\ne0$, the branch curve avoids the fixed point $p$, the K3 cover is smooth near the corresponding fiber, and the involution $\iota_{\Co}$ has no point over $p$.
If the branch curve avoids all four $\tau$-fixed points, then the same fixed-point calculation shows that $\iota_{\Co}$ is fixed-point free.
Its quotient is an Enriques surface.

::: {.proposition #prop:explicit-smoothing title="explicit Coble-to-Enriques smoothing"}
The invariant $(4,4)$ family obtained by varying $a_{00}$ gives an explicit equivariant smoothing of the singular Coble quotient (@def:singular-coble) to Enriques quotients.
:::

::: {.proof}

By @prop:local-quarter the singular quotient is $\bA^2/\mu_4$ of type $\frac14(1,1)$ at the image of the node, and the smoothing is the family obtained by restoring the constant term killed there.
For $a_{00}\ne0$ the branch curve misses the four $\tau$-fixed points, so the K3 cover is smooth over the corresponding fibre and the involution $\iota_{\Co}$ acts on it without fixed points; a fixed-point-free involution on a K3 surface is Enriques by definition, so the quotient is Enriques and the fibre is smooth.
Varying $a_{00}$ through $0$ gives a one-parameter family whose general fibre is that quotient and whose special fibre is the singular one, which is a smoothing, and the involution acts on the whole family, which is the equivariance.
:::

## Dimension and coverage {#sec-projective-coverage}

The projective invariant linear system has dimension $12$.
Imposing $a_{00}=0$ gives a hyperplane, and the connected centralizer of $\tau$ in $\Aut(Y)$ has dimension $2$.
Thus the expected moduli dimension is $12-1-2=9$.
This count is necessary and not sufficient: the essential image is decided below by the exact period loci and by the automorphism data, not by the dimension.

The finite symmetry group permutes the four fixed points.

::: {.lemma #lem:direct-presented-quotient title="The centralizer quotient of the presented locus is the deck rigidification, not the cover stack"}

Let $Y=\PP^1\times\PP^1$ and $\tau(x,y)=(-x,-y)$; put $G=C_{\Aut(Y)}(\tau)$ and $L=\OO_Y(2,2)=\omega_Y^{-1}$, linearized by the action on the canonical bundle. Let $U\subset\PP H^0(Y,\OO_Y(4,4))^\tau$ be the open locus of invariant sections with exactly one ordinary node at a $\tau$-fixed point and smooth elsewhere, and $V^\circ\subset H^0(Y,\OO_Y(4,4))^\tau$ the cone over it. Put
$$
\widetilde G=G\times\GG_m,\qquad (g,t)\cdot f=t^2(g\cdot f).
$$
Then:

1. The action is well defined on equations of the form $z^2=f$: with $z$ replaced by $t$ times the lift of $g$ to $L$, the equation becomes $z^2=t^2(g\cdot f)$. The kernel of $\widetilde G\to G$ is $\mu_2$, generated by $(1,-1)$, which fixes the equation and acts on $z$ by $-1$, that is as the deck involution $d$ of the double cover.
2. The stack of fppf forms of the presented covers, retaining the covering line and its deck involution, is $[V^\circ/\widetilde G]$: the universal branch section on $Y\times U$ is a section of $L^2\boxtimes\OO_U(1)$, its covering line is $L\boxtimes P$ for a line $P$ with $P^{\otimes2}\simeq\OO_U(1)$, and the choices of $P$ are the $\mu_2$-torsor of @prop:coble-cover-root-gerbe.
3. Consequently the composite $[V^\circ/\widetilde G]\to[V^\circ/(G\times\GG_m)]=[U/G]$, induced by the central isogeny $(g,t)\mapsto(g,t^2)$, is a $\mu_2$-gerbe, and $[U/G]$ is its deck rigidification. No quotient of the $(4,4)$ locus by the ordinary centralizer retains the K3 cover.
4. On the nonempty open subset of $U$ where $a_{20}a_{11}a_{02}a_{40}a_{04}\ne0$ and $a_{40}a_{02}^2/(a_{04}a_{20}^2)\notin\{1,-1\}$, the projective stabilizer in $G$ is $\langle\tau\rangle$. Hence the inertia of $[U/G]$ there is $\mu_2$, while that of $[V^\circ/\widetilde G]$ is $\langle\tau,(1,-1)\rangle\cong(\ZZ/2)^2$, of order four.
:::

::: {.proof}

(1) is the displayed substitution. (2) is @prop:coble-cover-root-gerbe applied to the universal branch divisor on $Y\times U$, whose double cover has multiplication section the pulled-back equation; the covering line is $L\boxtimes P$ because $L^{\otimes2}=\OO_Y(4,4)$ and the projective branch point is a section of $L^2\boxtimes\OO_U(1)$. (3) is the standard description of a quotient by a central subgroup acting trivially: the kernel $\langle(1,-1)\rangle$ is normal and acts trivially on $V^\circ$ by (1), and the quotient of $\widetilde G$ by it is $G\times\GG_m$ under $(g,t)\mapsto(g,t^2)$, so quotienting the stack by a kernel that acts trivially gives a $\mu_2$-gerbe over the quotient by that image, which is $[U/G]$ since $V^\circ\to U$ is a $\GG_m$-torsor.

(4) Write $f=\sum a_{ij}x^iy^j$ with $i+j$ even and $a_{00}=0$. An element of $C_{\operatorname{PGL}_2}([-1])$ is $z\mapsto sz$ or $z\mapsto s/z$, so an element of $G$ is a pair of such maps, composed with the exchange of the two factors or not. If either component is $z\mapsto s/z$, then $x^iy^j$ is sent to $s^is'^jx^{-i}y^{-j}$, and the image has a negative exponent, which no polynomial with $a_{20}\ne0$ can equal; so both components are linear. For a pair $(s,t)$ of linear maps the coefficients transform by $a_{ij}\mapsto s^it^ja_{ij}$ up to one scalar $\lambda$, and comparison at $(2,0)$, $(1,1)$, $(0,2)$, $(4,0)$, $(0,4)$ gives $s^2=st=t^2=s^4=t^4=\lambda$, hence $s=t=\pm1$ and $\lambda=1$: the stabilizer is $\langle\tau\rangle$. When the two factors are exchanged, the map is $(x,y)\mapsto(\alpha y,\beta x)$, and matching the coefficient of $x^iy^j$ against that of $x^jy^i$ up to one scalar $\lambda$ gives $\lambda=\alpha\beta$ at $(1,1)$, the identity $\lambda^2=\alpha^2\beta^2$ from $(2,0)$ and $(0,2)$, and $\lambda^2=\alpha^4\beta^4$ from $(4,0)$ and $(0,4)$; hence $\lambda^2=1$. Eliminating $\alpha$ between $(2,0)$ and $(4,0)$ gives
$$
\frac{a_{40}a_{02}^2}{a_{04}a_{20}^2}=\lambda\in\{1,-1\},
$$
so an exchange-type stabilizer forces that ratio to be $\pm1$. The displayed open subset is nonempty and dense in the one-node locus, which is open and dense in the hyperplane $a_{00}=0$ of the irreducible linear system, so the generic inertia is as asserted.
:::

::: {.lemma #lem:ten-a1-negative-four-mirrors title="At most $45$ square-$(-4)$ classes cut the classical nodal-sextic arrangement"}

In the notation of @lem:d2-arrangement-classes let $\mathcal C_{10A_1}\subset A_{T_\Co}$ be the set of classes $[v/2]$ of those primitive $v\in T_\Co$ of square $-4$ for which $v^\perp\cap D^+$ is one of the mirrors of the nodal-sextic arrangement $\mathcal H_{10A_1}$. Then
$$
\abs{\mathcal C_{10A_1}}\le 45=\binom{10}{2}.
$$
:::

::: {.proof}

A square-$(-4)$ mirror of $\mathcal H_{10A_1}$ is cut by a projected root $\gamma$ of square $-4$ (@lem:d2-arrangement-classes), and $\gamma^2=-8+2\sum_in_i^2$ with $\lambda=\sum_in_i\ell_i$. So $\sum_in_i^2=2$, which forces $n_i\in\{\pm1\}$ at exactly two distinct indices and $n_k=0$ elsewhere.

The gluing identifies $[\lambda/2]\in A_M$ with $[\gamma/2]\in A_Q$ under the fixed anti-isometry, so it is enough to count the classes $[\lambda/2]$. Now $M=\langle H\rangle\perp L$ with $H^2=2$ and $L=A_1^{\oplus10}$ spanned by the $\ell_i$ of square $-2$, so $[H/2],[\ell_1/2],\dots,[\ell_{10}/2]$ is an $\mathbb F_2$-basis of $A_M\cong(\ZZ/2)^{11}$. In this group $[-x]=[x]$, so
$$
[\lambda/2]=[\ell_i/2]+[\ell_j/2]
$$
for the two indices at which $n_i\ne0$, independently of their signs. Distinct two-element subsets give sums of distinct basis vectors, so there are exactly $\binom{10}{2}=45$ such classes.

Finally a square-$(-4)$ hyperplane is cut by a primitive vector: if $\gamma=mv$ with $v$ primitive, then $v^2\in2\ZZ$ and $m^2v^2=-4$ force $m=1$. Two primitive vectors defining one hyperplane are $\pm$ one another and then have the same class, since $A_{T_\Co}$ has exponent two. So distinct classes give distinct mirrors, and the arrangement has at most $45$ mirrors of square $-4$.
:::

::: {.theorem #thm:direct-projective-essential-image title="The essential image, the fibres and the automorphisms of the direct invariant $(4,4)$ construction"}

Work over $\bC$. Let $O\subset D^+$ be the exact period image of @thm:B24 of the fully marked one-node cover tuples, put
$$
H=\Gamma_{\Co,2}=R_{\mathrm{gent}}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}},
$$
and let $F$ be the forgetful map from the groupoid of resolved one-node invariant $(4,4)$ tuples of @def:resolved-coble-cover-tuple --- retaining the K3 cover, both involutions, the prescribed contraction and the relative polarization class --- to the degree-two Coble cover stack $\mathcal K_2^{\mathrm{an}}$ of @def:coble-family-degree-two. Then:

1. $F$ is faithful, and its essential image is exactly the class of objects of $\mathcal K_2^{\mathrm{an}}$ whose period lies in $O$. In the period quotient of @thm:coble-degree-two-torelli that image is $O/H$, and by @thm:one-node-44-wider-coverage-fails it is not the whole of $(D^+\setminus Z_T)/H$.
2. $F$ has singleton fibres on isomorphism classes: two tuples have isomorphic underlying polarized covers if and only if they are isomorphic as tuples. The second involution is therefore not a choice available at a fixed object of the image.
3. The automorphisms of every tuple include the Klein four group $\{\id,\iota,j,j\iota\}$ of @thm:sign-is-isotropy. Since $j$ commutes with $\iota$ it descends to an automorphism $\bar j$ of the Coble surface, and $\bar j$ preserves $h_S$ because $j$ preserves $h=q^*h_S$ and $q^*$ is injective on Picard groups (@prop:coble-relative-picard-cohomology(1)). So all four are automorphisms of the underlying object of $\mathcal K_2^{\mathrm{an}}$, and forgetting the second involution does not identify the two involutions. The quotient by the ordinary centralizer is not this target; it is the deck rigidification of the presented cover stack (@lem:direct-presented-quotient).
:::

::: {.proof}
- **Containment.** By @thm:B24 the period of a fully marked one-node tuple is a point of $O$, and $O$ is $\Gamma_{\mathrm{lab}}$-invariant (@lem:b25-O-connected), so the unmarked period lies in $O/\Gamma_{\mathrm{lab}}$. Forgetting the del Pezzo involution and the contraction changes neither the anti-invariant lattice $T_\Co$ nor the Hodge two-plane, so it does not change the period.

- **Surjectivity onto that locus.** Let $Y\in\mathcal K_2^{\mathrm{an}}$ have period $x\in O$. Since $O\subset D^+\setminus Z_T$, both $Y$ and the underlying object $F(b)$ of any one-node tuple $b$ with period $x$ --- which exists by @thm:B24 --- are objects of the wider smooth polarized problem of @lem:d2-degree-two-base(2), and they have the same period. The period bijection of @thm:coble-degree-two-torelli therefore gives an isomorphism $Y\cong F(b)$ respecting the covers and the numerical classes.

- **Faithfulness and the fibres.** $F$ forgets data, so it is faithful. If $F(b)\cong F(b')$, the two tuples have periods in one $H$-orbit; the unmarked period image of @thm:B24 with denominator $\Gamma_{\mathrm{lab}}=H$ (@thm:B25, @prop:d2b-base-covers-delta(1)) then gives $b\cong b'$. So each fibre is a single isomorphism class.

- **Automorphisms.** The four automorphisms of @thm:sign-is-isotropy are distinct, and the two displayed survive: for an arrow $(\sigma_S,\sigma_X)$ of $\mathcal K_2^{\mathrm{an}}$ the condition $\pi\sigma_X=\sigma_S\pi$ holds with $\sigma_X\in\{\id,j\}$ and $\sigma_S\in\{\id,\bar j\}$, because $j$ commutes with $\iota$ and hence induces $\bar j$ on $S=X/\langle\iota\rangle$, and the polarization condition holds by the injectivity of $q^*$.
:::

::: {.corollary #cor:direct-classical-coverage-fails title="The $(4,4)$ presentation does not cover the classical locus either"}

Keep $O$, $H$ and $F$ of @thm:direct-projective-essential-image, and let $D_{\mathrm{cl}}\subset D^+$ and $A=D^+\setminus\mathcal H_{10A_1}$ be the classical period locus and the nodal-sextic locus of @lem:d2-degree-two-base. Then:

1. The classical objects of the essential image are exactly those whose period lies in $D_{\mathrm{cl}}\cap O$; their periods are $(D_{\mathrm{cl}}\cap O)/H$, which is a nonempty open and dense subset of $D_{\mathrm{cl}}/H$.
2. It is not all of $D_{\mathrm{cl}}/H$. Let $v\in T_\Co$ be primitive of square $-4$ with $[v/2]\in\mathcal B\setminus\mathcal C_{10A_1}$, where $\mathcal B$ is the $121$-element set of @thm:B24. Then $W_v=v^\perp\cap D^+$ satisfies $W_v\cap O=\varnothing$, while $W_v\cap A$ is open and dense in $W_v$ and lies in $D_{\mathrm{cl}}$. Such a $v$ exists, because $\abs{\mathcal B}=121>45\ge\abs{\mathcal C_{10A_1}}$ (@lem:ten-a1-negative-four-mirrors).
3. Hence the classical degree-two Coble pairs with period in $W_v\cap A$ are not isomorphic to the underlying object of any one-node $(4,4)$ tuple, and the direct construction is not essentially surjective onto the classical degree-two cover stack either.
:::

::: {.proof}

(1) *Covered.* Let $x\in D_{\mathrm{cl}}\cap O$. By @lem:d2-degree-two-base(2) there is a classical degree-two Coble pair of period $x$, and by @thm:direct-projective-essential-image(1) an object of the image has period $x$; the two are isomorphic by the period bijection of @thm:coble-degree-two-torelli. Conversely a classical object of the image has its period in $D_{\mathrm{cl}}\cap O$ by definition. The set $D_{\mathrm{cl}}\cap O$ is the intersection of two dense open subsets of $D^+$ --- $O$ by @thm:B24 and $D_{\mathrm{cl}}$ since it contains $A$ --- and $D^+$ is a Baire space, so the intersection is nonempty, open and dense; passing to the quotient by the group action preserves that.

(2) *Not covered.* By @thm:B24, $O$ excludes $v^\perp$ for every $v$ of square $-4$ whose half-class lies in $\mathcal B$, so the first assertion is definitional. For the second: if $W_v\subseteq\mathcal H_{10A_1}$, then, the arrangement being a locally finite union of hyperplanes, some mirror of the arrangement contains the nonempty open subset $W_v$ of the hyperplane $v^\perp$ and hence equals it; then $[v/2]\in\mathcal C_{10A_1}$ by @lem:ten-a1-negative-four-mirrors, contrary to the choice of $v$. So $W_v\not\subseteq\mathcal H_{10A_1}$, and $W_v\cap A$ is the complement in $W_v$ of a countable union of proper closed analytic subsets, hence open and dense. It lies in $A\subseteq D_{\mathrm{cl}}$. Finally $\mathcal B\setminus\mathcal C_{10A_1}\neq\varnothing$ because $121>45$, and every class of $\mathcal B$ has a primitive representative of square $-4$ in $T_\Co$ (@thm:B24).

(3) *The missing objects.* Let $x\in W_v\cap A$ avoid the remaining countably many mirrors; such points are dense. The classical pair of period $x$ exists by @lem:d2-degree-two-base(2). Were it isomorphic to $F(b)$ for a one-node tuple $b$, the period of $b$ would lie in the same $H$-orbit as $x$, and $O$ is $H$-invariant, so $x\in O$, contradicting $x\in W_v$ and $W_v\cap O=\varnothing$. So no such tuple exists. On the geometric side the obstruction is the one of @thm:one-node-44-wider-coverage-fails: at such a period the wall class is algebraic, while on a one-node model the class $A=2H-\alpha$ is ample and, by the definition of $\mathcal B$ in @thm:B24, the square-$(-4)$ vectors with half-class in $\mathcal B$ are exactly the projected integral roots orthogonal to it; an effective class on a smooth K3 surface cannot pair to zero with an ample class.
:::

::: {.remark #rmk:direct-coverage-scope title="What the exact essential image decides, and what it leaves open"}

1. *The two historical formulations are false as stated, not merely unproved.* The quotient of the open nodal invariant $(4,4)$ locus by the full centralizer of $\tau$ is not the cover-retaining stack: by @lem:direct-presented-quotient it is the deck rigidification of the presented cover stack, with generic inertia two against four. And the period map of the construction does not have image the full relevant period-domain component: its image is $O/H$ by @thm:direct-projective-essential-image(1), a proper subset of $(D^+\setminus Z_T)/H$ and of $D^+/H$, meeting the classical image $D_{\mathrm{cl}}/H$ in the proper subset $(D_{\mathrm{cl}}\cap O)/H$ (@cor:direct-classical-coverage-fails).

2. *The three loci, one denominator.* All four quotients of this comparison use the single group $H=\Gamma_{\Co,2}=R_{\mathrm{gent}}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}}$: the classical locus $D_{\mathrm{cl}}/H$, the wider smooth locus $(D^+\setminus Z_T)/H$, the full arithmetic Heegner divisor $D^+/H$ of @lem:d2-degree-two-base(1), and the direct image $O/H$. The nesting
$$
(D_{\mathrm{cl}}\cap O)/H\;\subseteq\;O/H\;\subseteq\;(D^+\setminus Z_T)/H\;\subseteq\;D^+/H,
$$
is therefore a comparison of subsets of one arithmetic quotient, and no change of denominator is being absorbed. The last inclusion is strict on objects and not only on loci: $D^+/H$ normalizes the Heegner divisor and is not the base of the smooth problem at all (@lem:d2-degree-two-base(4)).

3. *The missing construction.* What is identified here is the exact essential image, its fibres and its automorphism data. No projective model presenting the periods on the excluded square-$(-4)$ walls is constructed in this book, and the universal family over the direct locus, together with its relative divisors, is the remaining obligation of @prob:B21.
:::

::: {.theorem #thm:one-node-44-wider-coverage-fails title="The one-node $(4,4)$ presentation does not cover the wider smooth locus"}
Work over $\bC$. Let
$$
Z_T=\bigcup_{\substack{\delta\in T_\Co\\\delta^2=-2}}
  (\delta^\perp\cap D^+),\qquad
\Gamma=R_{\mathrm{gent}}\cap\Orth^+(T_\Co),
$$
and let $\mathcal P_{\mathrm{dir}}\subset D^+$ be the periods of full integral markings of resolved one-node invariant $(4,4)$ tuples that carry the four labels to the standard model. Write $F$ for the forgetful construction from these tuples to their objects in the wider smooth nef-degree-two cover stack $\mathcal K_2^{\mathrm{an}}$ of @lem:d2-degree-two-base. There is a primitive vector $t\in T_\Co$ with $t^2=-4$ such that $W_t=t^\perp\cap D^+$ has the following properties.

1. $\mathcal P_{\mathrm{dir}}\cap W_t=\varnothing$.
2. $W_t\setminus Z_T$ is dense and open in $W_t$. Every $\Gamma$-orbit in it is the period of an actual object of $\mathcal K_2^{\mathrm{an}}$, and none of those objects is isomorphic, as a polarized Coble cover, to the underlying object of a one-node $(4,4)$ tuple.
3. Consequently $F$ is not essentially surjective, and the direct one-node period map is not onto $(D^+\setminus Z_T)/\Gamma$. In particular, the forgetful comparison cannot be an equivalence with the whole wider smooth stack or use its whole smooth period open.
4. The obstruction is special rather than generic. There is a nonempty Zariski-open subset $U$ of the relevant arithmetic period component such that every intrinsic smooth polarized object with period in $U$ is isomorphic to the underlying object of a one-node $(4,4)$ tuple. This pointwise assertion is compatible with (3) and asserts no equivalence of stacks or universal family over $U$.
:::

::: {.proof}
- **<1>1.** Construct an integral mixed root. Use the standard marked gluing of @prop:coble-enriques-ambient-isometry and @prop:coble-block-compatibility. In the $U(2)$ summand of $S_\Co$, let $e,f$ be isotropic with $e\cdot f=2$, and let $e',f'$ be such a basis in the $U(2)$ summand of $T_\Co$. Put
  $$
  H=e+f,\qquad s=e-f,\qquad t=e'-f',\qquad A=2H-\alpha.
  $$
  Here $\alpha$ is the additional $(-2)$-summand of $S_\Co$, orthogonal to the displayed $U(2)$. Thus $H^2=4$, $s^2=t^2=-4$, $t$ is primitive, and $H\cdot s=H\cdot t=\alpha\cdot s=\alpha\cdot t=0$. Each $U(2)$ discriminant block has exactly one class of quadratic value $1$ in $\bQ/2\bZ$: on the source it is $[s/2]=[H/2]$, and on the anti-invariant side it is $[t/2]=[(e'+f')/2]$. The block-compatible anti-isometry therefore identifies these two classes, so
  $$
  r:=\frac{s+t}{2}\in L_{K3},\qquad r^2=-2,\qquad
  H\cdot r=\alpha\cdot r=A\cdot r=0.
  $$
  Since $s$ is orthogonal to every anti-invariant period, $r^\perp\cap D^+=W_t$. The exact block computation is `research/669-coble-projective-coverage/checks/d7_compute.py`, with its transcript `d7_compute.out`; the displayed orthogonality to the additional $(-2)$-summand then gives $A\cdot r=0$.

- **<1>2.** Exclude every direct period from $W_t$. On a one-node model @prop:one-node-period-image identifies
  $$
  A=2H-\alpha=\widehat\pi^*(-K_{\widehat Y}),
  $$
  where $\widehat\pi$ is finite and $\widehat Y$ is the degree-seven del Pezzo obtained by blowing up $\bP^1\times\bP^1$ at the node. Hence $A$ is genuinely ample, not merely numerically nef. If $x\in\mathcal P_{\mathrm{dir}}\cap W_t$, then $r$ is orthogonal to $x$ and is algebraic on the corresponding marked K3 surface. Riemann--Roch gives
  $$
  h^0(r)+h^0(-r)=h^1(r)+\frac{r^2}{2}+2\ge1,
  $$
  so one of $r,-r$ is effective. Its intersection with the ample class $A$ would be positive, contradicting $A\cdot r=0$.

- **<1>3.** Realize the missing wider smooth objects. For any $(-2)$-root $\delta\in T_\Co$, equality $\delta^\perp\cap W_t=W_t$ would imply $\delta\in\bQ t\cap T_\Co=\bZ t$, impossible because $\delta^2=-2$ while $t^2=-4$. Thus every intersection $\delta^\perp\cap W_t$ is a proper closed analytic subset of $W_t$. Local finiteness and the Baire theorem make $W_t\setminus Z_T$ dense and open. @lem:d2-degree-two-base(2) realizes every $\Gamma$-orbit in it by an actual wider smooth polarized Coble cover with the prescribed integral ramification and numerical-polarization labels. Its proof applies Alexeev--Engel--Han Lemma 2.7(1) with both required inputs: avoidance of $Z_T$ and an invariant ample class.

  The common group is not a chamber-preserving subgroup. @prop:coble-cong-point-stabilizer(1) identifies $R_{\mathrm{gent}}$ with $\Gamma^{\mathrm{cong}}_{\Co,2}$; @thm:B25 then identifies $\Gamma$ with the restriction image of the ambient isometries preserving the four labels, so re-marking a direct tuple by such an isometry leaves its period in $\mathcal P_{\mathrm{dir}}$. This is precisely the $\Gamma$-invariance of $\mathcal P_{\mathrm{dir}}$, not an assertion that $W_t$ is $\Gamma$-invariant. If an object realized over $x\in W_t\setminus Z_T$ were isomorphic to $F(b)$, its period orbit would belong to $\mathcal P_{\mathrm{dir}}/\Gamma$. Choosing the representative of that same orbit over $x$ would then put $x$ in $\mathcal P_{\mathrm{dir}}\cap W_t$, contrary to <1>2. This proves (2), and (3) follows immediately.

- **<1>4.** Retain general-point coverage. @prop:one-node-period-image(2) supplies a nonempty Zariski-open subset of the direct period component. Every direct period avoids $Z_T$ by the same effective-root argument used in @thm:coble-period-surjectivity. If an intrinsic smooth polarized object has period in that open subset, choose a direct tuple with the same period after the common-group identification. @thm:coble-degree-two-torelli applies to these two actual nef-degree-two covers and gives the stated isomorphism respecting the covers and numerical classes. This proves (4), without making a claim about isomorphism sheaves or a universal family.
:::

::: {.remark #rmk:one-node-44-wider-coverage-scope title="Scope of the coverage obstruction"}
@thm:one-node-44-wider-coverage-fails concerns the wider smooth locus, and the wall it exhibits there is not asserted to meet the smaller classical locus; that comparison is decided separately, and negatively, in @cor:direct-classical-coverage-fails, by a wall whose half-class is explicitly not one of the classical arrangement's square-$(-4)$ mirrors. Neither result refutes the arithmetic normalization map $D^+/\Gamma\to\Delta_2$, a direct comparison on its actual image, or the normalized arithmetic Heegner restriction theorem. Neither does it concern a KSBA boundary point or supply a cusp-245 degeneration, a regular modified Enriques action, conductor or discrepancy data, stable contractions, Type II/III realization, or a resolved/contracted comparison.
:::

## Computations {#sec-computational-record}

### Explicit invariant branch curve {#sec-explicit-curve}

::: {.example #ex:one-node-branch-curve title="an invariant $(4,4)$ curve with one node"}
On the affine chart $x_0=y_0=1$ of $Y$, let

\[
\begin{aligned}
f(x,y)={}&29x^4y^4+23x^4y^2+19x^4
 +17x^3y^3+13x^3y\\
&+11x^2y^4+7x^2y^2+x^2
 +5xy^3+xy+3y^4+2y^2.
\end{aligned}
\]

Each monomial of $f$ has exponents at most $4$ in each variable and even total degree, so $f$ is a $\tau$-invariant section of $\mathcal O_Y(4,4)$.
The constant term of $f$ is $0$, and its quadratic part $x^2+xy+2y^2$ has discriminant $1-8=-7\ne0$.
So by @lem:node-condition the curve $B=(f=0)$ has an ordinary node at the $\tau$-fixed point $p=(0,0)$.

On the chart $(x,y)$ the ideal $(f,\partial_xf,\partial_yf)$ has reduced lexicographic Gröbner basis $\{x,y\}$.
On each of the other three standard affine charts of $Y=\bP^1\times\bP^1$, the ideal of the dehomogenized equation and its two partial derivatives has Gröbner basis $\{1\}$.
So $p$ is the only singular point of $B$.

Smoothness away from $p$ is a Zariski-open condition on the irreducible linear system of invariant curves through $p$, and $B$ satisfies it.
So a general invariant curve with an ordinary node at $p$ is smooth away from $p$.
:::
