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

Let $Y=\PP^1\times\PP^1$ and $\tau(x,y)=(-x,-y)$; put $G=C_{\Aut(Y)}(\tau)$ and $L=\OO_Y(2,2)=\omega_Y^{-1}$, linearized by the action on the canonical bundle. Let $U\subset\PP H^0(Y,\OO_Y(4,4))^\tau$ be the union, over the four $\tau$-fixed points $p$, of the open subset of the hyperplane of invariant sections vanishing at $p$ on which the quadratic part at $p$ is nondegenerate and the curve is smooth elsewhere; $U$ is open in those four hyperplanes and not in the whole projective space. Let $V^\circ\subset H^0(Y,\OO_Y(4,4))^\tau$ be the cone over it. Put
$$
\widetilde G=G\times\GG_m,\qquad (g,t)\cdot f=t^2(g\cdot f).
$$
Then:

1. The action is well defined on equations of the form $z^2=f$: with $z$ replaced by $t$ times the lift of $g$ to $L$, the equation becomes $z^2=t^2(g\cdot f)$. The projection $\widetilde G\to G$ has kernel $\{1\}\times\GG_m$, not $\mu_2$. The order-two group that acts as the deck group of the equation is the kernel of $\pi\colon\widetilde G\to G\times\GG_m$, $(g,t)\mapsto(g,t^2)$, namely $\langle(1,-1)\rangle\cong\mu_2$; that element fixes the equation and acts on $z$ by $-1$, that is as the deck involution $d$ of the double cover.
2. *The relative arrow sheaf is $\widetilde G$.* For $f\in V^\circ$ the double cover is the relative spectrum of the $\OO_Y$-algebra $\OO_Y\oplus L^{-1}$ whose multiplication $L^{-1}\otimes L^{-1}\to\OO_Y$ is $s\otimes s'\mapsto\langle f,ss'\rangle$, and $L^{-1}$ is the $(-1)$-eigensheaf of the deck involution. Over a base $S$, an isomorphism of two presented covers is an $S$-morphism of the total spaces that commutes with the deck involutions, preserves the identifications of the ambient total space of $L_S$, and *covers* an automorphism $g\in G(S)$ of $(Y,\tau)_S$: it does not commute with the projection to $Y\times S$, which would force $g=\id$ and leave only the deck. Such an isomorphism is $g$-semilinear for the algebras, its restriction to $\OO$ is $g^*$ because an algebra isomorphism carries $1$ to $1$, and on the eigensheaf $L_S^{-1}$ it is a $g$-semilinear isomorphism of $L_S^{-1}$ with itself covering $g$, any two of which differ by a unit of $\OO_{Y\times S}$. Since $Y$ is proper and connected with $H^0(Y,\OO_Y)=\bC$ and $H^1(Y,\OO_Y)=0$, flat base change gives $\Gamma(Y\times S,\OO)=\Gamma(S,\OO_S)$ as rings, so those units are exactly the units of the base. The restriction is therefore $t$ times the canonical lift for a unique $t\in\OO_S^\times(S)$, and compatibility with the two multiplications is the identity $f'=t^2(g\cdot f)$; conversely every such pair defines an isomorphism. Hence the arrows over $S$ are $\widetilde G(S)=G(S)\times\OO_S^\times(S)$, where $G$ is the group scheme $C_{\Aut(Y)}(\tau)$ acting linearly on $V$; they are not $G(\bC)$ times the units of the base, and the difference is visible over $S=\Spec\bC[u,u^{-1}]$, where $(x,y)\mapsto(ux,y)$ is an element of $G(S)$ carrying the family of equations $f$ to $g_u\cdot f$. The scalar is a unit of the base and not a complex number. Take $f$ in the open subset of (5) and $S=\Spec\bC[u,u^{-1}]$: the equations $z^2=f$ and $z^2=uf$ have isomorphic geometric fibres and become isomorphic after the fppf extension adjoining $\sqrt u$. They are not isomorphic over $S$. An isomorphism would supply $g\in G(S)$ and $t\in\OO_S^\times(S)$ with $uf=t^2(g\cdot f)$; then $[g(s)\cdot f]=[f]$ at every point $s$, so $g$ takes values in the stabiliser of $[f]$ in $G$, which is $\langle\tau\rangle$ by (5); a morphism from the connected $S$ to a constant finite group is constant, and $\tau$ fixes $f$, so $g\cdot f=f$ and $t^2=u$, which does not exist in $\bC[u,u^{-1}]$. This excludes every pair $(g,t)$, not only $g=\id$. So the action groupoid of $\widetilde G(S)$ on $V^\circ(S)$ is computed; what is made of it is the subject of (3).
3. *The presented locus, and what is not claimed.* Define the presented locus over $\bC$-schemes by: objects over $S$ are sections $f\in V^\circ(S)$ of the fixed line $L_S^2$ on $Y\times S$, cutting on every fibre a divisor with exactly one ordinary node, together with the double cover $\Spec(\OO\oplus L_S^{-1})$ with the multiplication by $f$ and its deck involution; arrows are the $S$-morphisms of those covers that *cover* an automorphism $g\in G(S)$ of $(Y,\tau)_S$ — preserving the identifications of the ambient total space of $L_S$ and commuting with the deck involutions — and these are exactly the arrows $\widetilde G(S)$ computed in (2). They are not the isomorphisms of the covers over $Y\times S$: literal commutation with the projection to $Y\times S$ forces $g=\id$ and leaves only the special case $f'=t^2f$ of a vertical arrow, which is not the arrow sheaf being computed. This is the action groupoid of $\widetilde G$ on $V^\circ$, and its stackification is the quotient stack $[V^\circ/\widetilde G]$. What is *not* asserted is that every double cover of $Y\times S$ carrying a $\tau$-lift is presented: such a cover has an eigensheaf $\mathcal M$ with $\mathcal M^{\otimes2}\cong\OO(C)$ for its branch divisor $C$, and nothing forces $\mathcal M$ to be $L_S^{-1}$ up to a pullback from $S$; when it is not, $C$ is not a section of $L_S^2$ and the cover is not an object of the presented locus. Over a geometric point $\Pic(S)=0$ there is no gap, which is why the pointwise results of @thm:direct-projective-essential-image hold; the comparison with the moduli of all such covers over an arbitrary base, its fppf-local transitions and cocycles and the effective descent of cover, deck data and covering line, is the open obligation recorded in @rmk:direct-coverage-scope.
4. Consequently the composite $[V^\circ/\widetilde G]\to[V^\circ/(G\times\GG_m)]=[U/G]$, induced by the central isogeny $(g,t)\mapsto(g,t^2)$, is a $\mu_2$-gerbe, and $[U/G]$ is the deck rigidification of the presented locus of (3). No quotient of the $(4,4)$ locus by the ordinary centralizer retains the K3 cover.
5. On the nonempty open subset of $U$ where $a_{20}a_{11}a_{02}a_{40}a_{04}\ne0$ and $a_{40}a_{02}^2/(a_{04}a_{20}^2)\notin\{1,-1\}$, the projective stabilizer in $G$ is $\langle\tau\rangle$. Hence the inertia of $[U/G]$ there is $\mu_2$, while that of $[V^\circ/\widetilde G]$ is $\langle\tau,(1,-1)\rangle\cong(\ZZ/2)^2$, of order four.
:::

::: {.proof}

(1) is the displayed substitution, with the two kernels computed: the projection is onto $G$ with kernel $\{1\}\times\GG_m$, and $\pi$ has kernel $\{(1,1),(1,-1)\}$. (2) is the eigensheaf computation, made over a base. The algebra $\OO_Y\oplus L^{-1}$ with the displayed multiplication is the standard form of the double cover branched on the zero locus of $f\in H^0(Y,L^{\otimes2})$, and the deck involution is $+1$ on $\OO_Y$ and $-1$ on $L^{-1}$. Comparing two such algebras over $Y\times S$: an isomorphism is determined by its restrictions to the two eigensheaves, it is $g^*$ on $\OO$ as stated, and on $L_S^{-1}$ it is an $\OO_{Y\times S}$-linear isomorphism covering $g$, which is a torsor under $\Gamma(Y\times S,\OO^\times)=\OO_S^\times(S)$ by the same base-change computation. That is the step a complex scalar cannot supply, the pair $z^2=f$ and $z^2=uf$ over $\bC[u,u^{-1}]$ being the example: the two agree fibrewise and need a square root of $u$ that the base does not have. Substituting $t$ times the canonical lift into the multiplication gives $t^2$ times the equation, and conversely a pair $(g,t)$ defines an isomorphism.

(3) The identification of the presented locus with the action groupoid is the pair of statements in the definition and in (2): the objects over $S$ are the sections $f$, which form a sheaf on the category of $\bC$-schemes because $V^\circ$ is a scheme, and the isomorphisms between two of them are the sheaf $\widetilde G$ by (2); the stackification of the resulting action groupoid presheaf is the quotient stack $[V^\circ/\widetilde G]$. Nothing beyond this is used: in particular no assertion is made that a double cover of $Y\times S$ with a $\tau$-lift is presented, and the descent statement for that larger moduli problem is left open.

(4) The kernel $\ker\pi=\mu_2$ is normal in $\widetilde G$ and acts trivially on $V^\circ$ by (1), and $\widetilde G/\ker\pi=G\times\GG_m$ under $(g,t)\mapsto(g,t^2)$; quotienting a groupoid by a normal subgroup that acts trivially on the objects gives a gerbe banded by that subgroup, and the quotient $[V^\circ/(G\times\GG_m)]$ is $[U/G]$ because $V^\circ\to U$ is a $\GG_m$-torsor. The same $\mu_2$ is the ambiguity in a square root of $\OO_U(1)$ in the root-gerbe description of @prop:coble-cover-root-gerbe.

(5) Write $f=\sum a_{ij}x^iy^j$ with $i+j$ even and $a_{00}=0$. An element of $C_{\operatorname{PGL}_2}([-1])$ is $z\mapsto sz$ or $z\mapsto s/z$, so an element of $G$ is a pair of such maps, composed with the exchange of the two factors or not. *No component is an inversion.* If a component of $g$ is $z\mapsto s/z$, then that component sends $0$ to $\infty$, so $g$ carries $p=(0,0)$ to a point whose first or second coordinate is $\infty$, that is away from $p$. But $[f]\in U$ means that the branch curve has exactly one node, at $p$, and a stabiliser of $[f]$ preserves the curve and hence its singular locus, which is the single point $p$; so the stabiliser fixes $p$ and no element of it has an inversion component. (The naive exponent count is not available here: a monomial is a section of $\OO_Y(4,4)$, and under inversion of a coordinate the exponent $i$ becomes $4-i$ in the homogeneous trivialization, so "negative exponent" is not the obstruction.) Hence both components of a stabiliser are linear. For a pair $(s,t)$ of linear maps the coefficients transform by $a_{ij}\mapsto s^it^ja_{ij}$ up to one scalar $\lambda$, and comparison at $(2,0)$, $(1,1)$, $(0,2)$, $(4,0)$, $(0,4)$ gives $s^2=st=t^2=s^4=t^4=\lambda$, hence $s=t=\pm1$ and $\lambda=1$: the stabilizer is $\langle\tau\rangle$. When the two factors are exchanged, the map is $(x,y)\mapsto(\alpha y,\beta x)$, and matching the coefficient of $x^iy^j$ against that of $x^jy^i$ up to one scalar $\lambda$ gives $\lambda=\alpha\beta$ at $(1,1)$, the identity $\lambda^2=\alpha^2\beta^2$ from $(2,0)$ and $(0,2)$, and $\lambda^2=\alpha^4\beta^4$ from $(4,0)$ and $(0,4)$; hence $\lambda^2=1$. Eliminating $\alpha$ between $(2,0)$ and $(4,0)$ gives
$$
\frac{a_{40}a_{02}^2}{a_{04}a_{20}^2}=\lambda\in\{1,-1\},
$$
so an exchange-type stabilizer forces that ratio to be $\pm1$. The displayed open subset is nonempty and dense in the one-node locus, which is open and dense in the hyperplane $a_{00}=0$ of the irreducible linear system, so the generic inertia is as asserted.
:::

::: {.lemma #lem:ten-a1-negative-four-mirrors title="At most $45$ square-$(-4)$ discriminant classes occur among the mirrors of the classical arrangement"}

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

Finally a square-$(-4)$ hyperplane of the arrangement is cut by a primitive vector: if the projected root is $\gamma=mv$ with $v$ primitive, then $v^2\in2\ZZ$ and $m^2v^2=-4$ force $m=1$ and $v^2=-4$, and $[v/2]=[\gamma/2]$ is one of the $45$ classes. This bounds the set of classes, and it does not bound the number of hyperplanes: one class can be represented by nonproportional primitive vectors of square $-4$, and those cut different hyperplanes. For example in $T_\Co=I_{2,9}(2)$ the vectors $v=e_3+e_4$ and $v'=e_3-e_4$ are primitive of square $-4$ with $[v/2]=[v'/2]$, since $v-v'=2e_4$, and they are not proportional. Only the class bound $\abs{\mathcal C_{10A_1}}\le45$ is used below, and it is exactly what the count gives.
:::

::: {.theorem #thm:direct-projective-essential-image title="The essential image on geometric points, the fibres, and the automorphisms that survive forgetting"}

Work over $\bC$. Let $O\subset D^+$ be the exact period image of @thm:B24 of the fully marked one-node cover tuples, put
$$
H=\Gamma_{\Co,2}=R_{\mathrm{gent}}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}},
$$
and let $F$ be the forgetful map from the groupoid of resolved one-node invariant $(4,4)$ tuples of @def:resolved-coble-cover-tuple --- retaining the K3 cover, both involutions, the prescribed contraction and the relative polarization class --- to the degree-two Coble cover stack $\mathcal K_2^{\mathrm{an}}$ of @def:coble-family-degree-two. **Every clause below is asserted for complex geometric points**, that is for objects over $\Spec\bC$ and their isomorphism classes; none is asserted for a family over an arbitrary base, and the passage to families is listed among the open obligations in @rmk:direct-coverage-scope. Then:

1. $F$ is faithful, and its essential image is exactly the class of objects of $\mathcal K_2^{\mathrm{an}}$ over $\bC$ whose period lies in $O$. In the period quotient of @thm:coble-degree-two-torelli that image is $O/H$, and by @thm:one-node-44-wider-coverage-fails it is not the whole of $(D^+\setminus Z_T)/H$.
2. $F$ is injective on isomorphism classes: two one-node tuples whose periods lie in one $H$-orbit are isomorphic as tuples. This is proved from the injectivity of the *marked* period map, not from the unmarked period image, which is an image statement only.
3. The automorphisms of a tuple include the Klein four group $\{\id,\iota,j,j\iota\}$ of @thm:sign-is-isotropy, and all four act on the underlying object of $\mathcal K_2^{\mathrm{an}}$: $j$ commutes with $\iota$ and hence descends to an automorphism $\bar j$ of the Coble surface, and $\bar j$ preserves $h_S$ because $j$ preserves $h=q^*h_S$ and $q^*$ is injective on Picard groups (@prop:coble-relative-picard-cohomology(1)). This is an inclusion and not a determination: the full automorphism group of a tuple, the full automorphism group of an underlying object, the map between the two, and the corresponding automorphism sheaves over a base are not computed here. What the period does decide is the set of second-involution data carried by a fixed object, which is @prop:second-involution-fibre.
4. *The $\mathcal C_2$ target.* A classical Coble surface is rational, so $\Pic(S)$ is torsion-free and the double cover branched on its intrinsic branch divisor is unique up to isomorphism; every object of $\mathcal K_2^{\mathrm{an}}$ above a given object of $\mathcal C_2^{\mathrm{an}}$ therefore has the same K3 surface and the same period. At geometric points the image in $\mathcal C_2^{\mathrm{an}}$ is exactly the objects whose K3 cover has period in $O$.
:::

::: {.proof}
- **Containment.** By @thm:B24 the period of a fully marked one-node tuple is a point of $O$, and $O$ is $\Gamma_{\mathrm{lab}}$-invariant (@lem:b25-O-connected), so the unmarked period lies in $O/\Gamma_{\mathrm{lab}}$. Forgetting the del Pezzo involution and the contraction changes neither the anti-invariant lattice $T_\Co$ nor the Hodge two-plane, so it does not change the period.

- **Surjectivity onto that locus.** Let $Y\in\mathcal K_2^{\mathrm{an}}$ over $\bC$ have period $x\in O$. Since $O\subset D^+\setminus Z_T$, both $Y$ and the underlying object $F(b)$ of any one-node tuple $b$ with period $x$ --- which exists by @thm:B24 --- are objects of the wider smooth polarized problem of @lem:d2-degree-two-base(2), and they have the same period. The period bijection of @thm:coble-degree-two-torelli therefore gives an isomorphism $Y\cong F(b)$ respecting the covers and the numerical classes.

- **Injectivity on isomorphism classes.** Let $b$ and $b'$ be one-node tuples with periods $x$ and $x'$ in one $H$-orbit, so $x'=h\cdot x$ for some $h\in H=\Gamma_{\mathrm{lab}}$. Choose full integral markings, giving fully marked tuples with marked periods $x$ and $x'$. By definition $\Gamma_{\mathrm{lab}}$ is the set of restrictions to $T_\Co$ of isometries of $L_{K3}$ carrying the labels $(S_\Co,S_{\mathrm{dP}},H,\alpha)$ to themselves, so, since $h^{-1}\in H$, there is such an isometry $\gamma$ with $\gamma|_{T_\Co}=h^{-1}$. Re-marking $b'$ by $\gamma$ keeps its labels in the standard model, since $\gamma$ preserves the four labels by the definition of $\Gamma_{\mathrm{lab}}$, and changes its marked period to $h^{-1}$ acting on $x'=h\cdot x$, that is to $x$. Two fully marked tuples with equal marked period are isomorphic, because the marked period map is injective: this is @thm:B25 together with @lem:chamber-from-marked-period, whose input is the ample class $A=2H-\alpha$. Forgetting the markings gives $b\cong b'$. The argument uses the injectivity of the map on fully marked tuples; it does not use, and does not need, an identification of the unmarked stack with a quotient of the period domain, which @thm:gamma-co-is-the-stack-monodromy explicitly does not assert.

- **Automorphisms.** @thm:sign-is-isotropy gives four distinct automorphisms of a tuple, and the computation in the statement shows that both involutions survive to the underlying object. Nothing here bounds the automorphism group of a tuple or of an object from above, and no automorphism sheaf is computed.

- **The $\mathcal C_2$ clause.** The double cover of $S$ branched on its intrinsic branch divisor has class $-2K_S$; since $\Pic(S)$ is free, the square root of the corresponding line bundle is unique up to isomorphism (@prop:coble-cover-root-gerbe), so the K3 surface and its covering involution are determined by $S$. Two objects of $\mathcal K_2^{\mathrm{an}}$ over one object of $\mathcal C_2^{\mathrm{an}}$ consequently have the same period, and the image in $\mathcal C_2^{\mathrm{an}}$ is the image in $\mathcal K_2^{\mathrm{an}}$ pushed forward. What this determines is the K3 surface together with its deck involution; the auxiliary involution $j$ is not part of an object of $\mathcal K_2$ or $\mathcal C_2$ and is not determined by $S$, its possibilities on a fixed underlying object being @prop:second-involution-fibre.
:::

::: {.proposition #prop:second-involution-fibre title="The set of second-involution data carried by a fixed underlying object"}

Work over $\bC$. Let $Y=(X\xrightarrow{q}S,\iota,h_S)$ be an object of $\mathcal K_2^{\mathrm{an}}$ over $\bC$ whose period lies in $O$, and let $T(Y)$ be the set of pairs $(j,c)$ for which $Y$, with $j$ and $c$ added, is a one-node invariant $(4,4)$ tuple. Then:

1. *The transport.* Every automorphism $\sigma=(\sigma_S,\sigma_X)$ of $Y$ induces an automorphism $\sigma^\sharp$ of $X^\sharp$ with $c\,\sigma_X=\sigma^\sharp c$, so that
$$
\sigma\cdot(j,c)=\bigl(\sigma_Xj\sigma_X^{-1},\ \sigma^\sharp c\,\sigma_X^{-1}\bigr)
$$
is again a pair satisfying the four items of @def:resolved-coble-cover-tuple. Hence $\Aut(Y)$ acts on $T(Y)$.
2. $T(Y)$ is nonempty and is a single orbit for this action, and two pairs lie in one orbit exactly when the corresponding tuples are isomorphic. So $T(Y)$ is a homogeneous space of $\Aut(Y)$ and not merely a set of isomorphism classes.
3. The stabiliser of $(j,c)$ is the image of $\Aut(b)\to\Aut(Y)$ for the corresponding tuple $b$, and it contains $\langle(\id,\iota),(\bar j,j)\rangle\cong(\ZZ/2)^2$. Hence
$$
\abs{T(Y)}=\bigl[\Aut(Y):\im(\Aut(b)\to\Aut(Y))\bigr],
$$
and $T(Y)$ is a single point exactly when every automorphism of $Y$ preserves the second involution and the contraction. When it is not a single point, the distinct elements are distinct data on one fixed representative while the corresponding tuples are isomorphic.
4. The class $A=2h-\alpha$ separates no two elements of $T(Y)$: $h$ is the relative polarization class of $Y$, $\alpha$ is the class of the fixed curve of $\iota$, and both are functions of $Y$; every automorphism of $Y$ preserves $h$ by the definition of $\mathcal K_2^{\mathrm{an}}$ and preserves $\alpha$ because it commutes with $\iota$. So $A$ is preserved by all of $\Aut(Y)$, and no argument from ampleness or divisibility of $A$ can single out the second involution.
:::

::: {.proof}
1. *The induced automorphism of $X^\sharp$ exists.* By item 3 of @def:resolved-coble-cover-tuple the class $h$ that $Y$ carries is $c^*A$ for a relatively ample class $A\in\Pic_{X^\sharp/B}(B)$; that is the only hypothesis used. Over the complex point choose any line representative $L$ of $h$ on $X$ and a representative $\mathfrak a$ of $A$; since $h=c^*A$, $L$ is isomorphic to $c^*\mathfrak a$, and that is all that is used — the branch-normalized representative of @thm:coble-branch-normalized-picard is a statement about the Coble quotient $S$, not about $X$, and is not needed here. The contraction $c$ sends $E$ to a single $A_1$ point by item 2 of @def:resolved-coble-cover-tuple; $X^\sharp$ is smooth away from that point and has there an ordinary double point, so it is normal, and with $c$ proper and birational this gives $c_*\OO_X=\OO_{X^\sharp}$. The projection formula gives $c_*L^m=c_*(c^*\mathfrak a^m)\cong\mathfrak a^m\otimes c_*\OO_X\cong\mathfrak a^m$ for every $m\ge0$, hence $\Proj\bigoplus_{m\ge0}c_*L^m\cong\Proj\bigoplus_{m\ge0}\mathfrak a^m\cong X^\sharp$, the last isomorphism because $\mathfrak a$ is relatively ample, so that $\Proj$ of its full section ring is the original scheme; and $c$ is recovered as the section-ring morphism into that $\Proj$. This is the section-ring argument and the uniqueness step of @thm:coble-relative-degree-two-contraction, applied in the form in which its hypotheses hold here — a relatively ample class and a line representative of its pullback — with $c:X\to X^\sharp$ in place of the surface morphism and $L$ in place of $L_h$; the displayed formula of that theorem for $S\to Z$ is not literally this morphism and is not quoted as such. An automorphism $\sigma=(\sigma_S,\sigma_X)$ of $Y$ satisfies $\sigma_S^*h_S=h_S$ by the definition of $\mathcal K_2^{\mathrm{an}}$, hence $\sigma_X^*h=h$, so $\sigma_X^*L$ is isomorphic to $L$. Choose such a line-bundle isomorphism; it induces, degree by degree and compatibly with the multiplication, a graded $\bC$-algebra automorphism of $R=\bigoplus_mH^0(X,L^m)$, hence an automorphism $\sigma^\sharp$ of $X^\sharp=\Proj R$. On a principal open $D_+(s)$ for a homogeneous $s$ the induced map is the substitution coming from that graded automorphism, so the canonical section-ring morphisms into $\Proj$ commute with it and $c\,\sigma_X=\sigma^\sharp c$. Another choice of the line isomorphism differs by a scalar $\lambda\in\bC^\times$ and rescales the degree-$m$ summand by $\lambda^m$; that is again a graded automorphism, so it acts trivially on $\Proj$ and $\sigma^\sharp$ does not depend on the choice (independent scalars in different degrees would not be graded and are not used). Composing the chosen line isomorphisms gives $(\sigma\tau)^\sharp=\sigma^\sharp\tau^\sharp$. *The transported pair is again a tuple.* The involution $\sigma_Xj\sigma_X^{-1}$ commutes with $\sigma_X\iota\sigma_X^{-1}=\iota$, acts by $-1$ on the two-form, and preserves $h$; the morphism $c'=\sigma^\sharp c\,\sigma_X^{-1}$ contracts the single curve $\sigma_X(E)$ to one $A_1$ point and is an isomorphism elsewhere; equivariance for both involutions is transported along the isomorphisms; and $(c')^*((\sigma^\sharp{}^{-1})^*A)=(\sigma_X^{-1})^*c^*(\sigma^\sharp)^*(\sigma^\sharp{}^{-1})^*A=(\sigma_X^{-1})^*c^*A=(\sigma_X^{-1})^*h=h$, so $h$ is the pullback of the relatively ample class $(\sigma^\sharp{}^{-1})^*A$ through $c'$, which is what item 3 requires. So the displayed formula defines an action of $\Aut(Y)$ on $T(Y)$.

2. *One orbit.* If $\sigma_*(j,c)=(j',c')$, then $\sigma$ is an isomorphism of the two tuples, with underlying automorphism $\sigma$. Conversely an isomorphism of two tuples over $Y$ has an underlying automorphism of $Y$ and carries one pair to the other. Nonemptiness is @thm:direct-projective-essential-image(1), and transitivity follows from its item 2: any two tuples over $Y$ are isomorphic, and their isomorphism has underlying automorphism in $\Aut(Y)$ because both have underlying object $Y$.

3. *The stabiliser.* A $\sigma$ stabilises $(j,c)$ exactly when $\sigma_Xj=j\sigma_X$ and $c\,\sigma_X=\sigma^\sharp c$; together with $q\sigma_X=\sigma_Sq$ and $\sigma_X\iota=\iota\sigma_X$, which hold for every $\sigma\in\Aut(Y)$, this says that $\sigma$ lifts to an automorphism of the tuple, i.e. that it lies in the image of $\Aut(b)\to\Aut(Y)$. The element $(\id,\iota)$ is an automorphism of the tuple: $q\iota=q$, $\iota\iota=\iota\iota$, $\iota j=j\iota$ by item 1 of @def:resolved-coble-cover-tuple, and $c$ is equivariant for $\iota$ by item 3. The element $(\bar j,j)$ is one as well: $\pi j=\bar j\pi$ by the definition of $\bar j$, $j\iota=\iota j$, $jj=jj$, and $c$ is equivariant for $j$ by item 3. The two are distinct, because $j$ does not preserve the fibres of $\pi$: were $j$ to do so it would lie in the deck group $\{\id,\iota\}$, whereas $j$ and $\iota$ have different fixed loci, one a curve of class $A$ and the other the boundary curve of class $\alpha$. The orbit-stabiliser theorem applied to (2) gives the index formula.

4. *$A$ is preserved.* By the definition of $\mathcal K_2^{\mathrm{an}}$, $\sigma_S^*h_S=h_S$, hence $\sigma_X^*h=\sigma_X^*q^*h_S=q^*\sigma_S^*h_S=h$. And $\sigma_X\iota=\iota\sigma_X$, so $\sigma_X$ carries the fixed locus of $\iota$ to itself and $\sigma_X^*\alpha=\alpha$. Therefore $\sigma_X^*A=2h-\alpha=A$ for every $\sigma$, and $A$ takes the same value at every element of $T(Y)$ because it is computed from $Y$ alone.
:::

::: {.corollary #cor:direct-classical-coverage-fails title="The $(4,4)$ presentation does not cover the classical locus either"}

Keep $O$, $H$ and $F$ of @thm:direct-projective-essential-image, and let $D_{\mathrm{cl}}\subset D^+$ and $A=D^+\setminus\mathcal H_{10A_1}$ be the classical period locus and the nodal-sextic locus of @lem:d2-degree-two-base. Then:

1. The classical objects of the essential image are exactly those whose period lies in $D_{\mathrm{cl}}\cap O$; their periods are $(D_{\mathrm{cl}}\cap O)/H$, which is a nonempty open and dense subset of $D_{\mathrm{cl}}/H$.
2. It is not all of $D_{\mathrm{cl}}/H$. Let $v\in T_\Co$ be primitive of square $-4$ with $[v/2]\in\mathcal B\setminus\mathcal C_{10A_1}$, where $\mathcal B$ is the $121$-element set of @thm:B24. Then $W_v=v^\perp\cap D^+$ satisfies $W_v\cap O=\varnothing$, while $W_v\cap A$ is open and dense in $W_v$ and lies in $D_{\mathrm{cl}}$. Such a $v$ exists, because $\abs{\mathcal B}=121>45\ge\abs{\mathcal C_{10A_1}}$ (@lem:ten-a1-negative-four-mirrors).
3. Hence the classical degree-two Coble pairs with period in $W_v\cap A$ are not isomorphic to the underlying object of any one-node $(4,4)$ tuple, and the direct construction is not essentially surjective onto the classical degree-two cover stack either.
4. *The obstruction is a function of the object, not of a marking.* The class $A=2h-\alpha$ is determined by the underlying object, and at these periods it is orthogonal to the wall class. Indeed @thm:B24 defines $\mathcal B$ as the image under the fixed gluing of the roots of $A^{\perp L_0}$, and the representative $v$ it attaches to a class of $\mathcal B$ is the projection $2t$ of such a root $r=s+t$, so $A\cdot v=2A\cdot t=0$; that identity is between classes of $H^2(X,\bZ)$ and is therefore independent of the marking. And $v$ is algebraic at every period of $W_v$. A one-node model has $A=\widehat\pi^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ ample (@prop:one-node-period-image). So the failure is a property of the object and of the class $A$, not of a marking, a chamber, or a choice made inside the construction: no one-node invariant $(4,4)$ tuple presents these periods, whichever representative of the period is chosen.

5. *What a replacement would have to supply, and what is not done here.* A construction covering $W_v\cap A$ must produce, for each such object, an involution $j$ of $X$ commuting with $\iota$, acting by $-1$ on the holomorphic two-form and preserving $h$; its quotient $\widehat Y=X/\langle j\rangle$; a relative polarization class in place of $h$; the branch divisor of $j$; and the contraction. The model cannot be the one-node one: those periods are excluded from $O$, so no one-node tuple lies over them (2), and its auxiliary class $A$ is orthogonal to the wall class while on a one-node member $A=\widehat\pi^*(-K_{\widehat Y})$ is the pullback of an ample class. The candidates in the corpus are the invariant $(4,4)$ curves with nodes at more than one fixed corner, whose surfaces, involutions and divisor data are @qst:fixed-incidence-branch-singularities and @qst:quadric-sextic-exceptional-curves (research#675). Nothing in this book constructs such a model, proves that it covers $W_v\cap A$, or computes its fibres, and this clause of research#665 is open.
:::

::: {.proof}

(1) *Covered.* Let $x\in D_{\mathrm{cl}}\cap O$. By @lem:d2-degree-two-base(2) there is a classical degree-two Coble pair of period $x$, and by @thm:direct-projective-essential-image(1) an object of the image has period $x$; the two are isomorphic by the period bijection of @thm:coble-degree-two-torelli. Conversely a classical object of the image has its period in $D_{\mathrm{cl}}\cap O$ by definition. The set $D_{\mathrm{cl}}\cap O$ is the intersection of two dense open subsets of $D^+$ --- $O$ by @thm:B24 and $D_{\mathrm{cl}}$ since it contains $A$ --- and $D^+$ is a Baire space, so the intersection is nonempty, open and dense; passing to the quotient by the group action preserves that.

(2) *Not covered.* By @thm:B24, $O$ excludes $v^\perp$ for every $v$ of square $-4$ whose half-class lies in $\mathcal B$, so the first assertion is definitional. For the second: if $W_v\subseteq\mathcal H_{10A_1}$, then, the arrangement being a locally finite union of hyperplanes, some mirror of the arrangement contains the nonempty open subset $W_v$ of the hyperplane $v^\perp$ and hence equals it; then $[v/2]\in\mathcal C_{10A_1}$ by the definition of that set, the primitive generator of a square-$(-4)$ mirror having square $-4$ (@lem:ten-a1-negative-four-mirrors), contrary to the choice of $v$. So $W_v\not\subseteq\mathcal H_{10A_1}$, and $W_v\cap A$ is the complement in $W_v$ of a countable union of proper closed analytic subsets, hence open and dense. It lies in $A\subseteq D_{\mathrm{cl}}$. Finally $\mathcal B\setminus\mathcal C_{10A_1}\neq\varnothing$ because $121>45$, and every class of $\mathcal B$ has a primitive representative of square $-4$ in $T_\Co$ (@thm:B24).

(3) *The missing objects.* Let $x\in W_v\cap A$ avoid the remaining countably many mirrors; such points are dense. The classical pair of period $x$ exists by @lem:d2-degree-two-base(2). Were it isomorphic to $F(b)$ for a one-node tuple $b$, the period of $b$ would lie in the same $H$-orbit as $x$, and $O$ is $H$-invariant, so $x\in O$, contradicting $x\in W_v$ and $W_v\cap O=\varnothing$. So no such tuple exists. On the geometric side the obstruction is the one of @thm:one-node-44-wider-coverage-fails: at such a period the wall class is algebraic, while on a one-node model the class $A=2H-\alpha$ is ample and, by the definition of $\mathcal B$ in @thm:B24, the square-$(-4)$ vectors with half-class in $\mathcal B$ are exactly the projected integral roots orthogonal to it; an effective class on a smooth K3 surface cannot pair to zero with an ample class.

(4) *Intrinsicality.* The relative polarization section of the object is $h$, and $\alpha$ is the class of the fixed curve of $\iota$, so $A=2h-\alpha$ is computed from $Y$ alone. The identity $A\cdot v=0$ is the projection formula applied to the root $r=s+t$ that @thm:B24 exhibits, whose $T$-part is $v/2$; and the ampleness of $\widehat\pi^*(-K_{\widehat Y})$ for a one-node member is @prop:one-node-period-image. Neither depends on the marking of $Y$, so no re-marking removes the obstruction.

(5) records the data such a construction would have to supply. No construction of this kind is given anywhere in this work, so the clause remains open.
:::

::: {.theorem #thm:presented-universal-family title="The universal direct family over the presented locus, with its relative divisors"}

Keep $Y=\PP^1\times\PP^1$, $\tau(x,y)=(-x,-y)$, $L=\OO_Y(2,2)=\omega_Y^{-1}$, the group $G=C_{\Aut(Y)}(\tau)$, and let $p_1,\dots,p_4$ be the $\tau$-fixed points. Let
$$
V^\circ=\coprod_{i=1}^{4}V^\circ_i
$$
be the cone over the one-node locus of @lem:direct-presented-quotient, its piece $V^\circ_i$ being the cone over the one-node locus $U_{p_i}$ at the fixed point $p_i$; the pieces are disjoint, since a section of $U_{p_i}$ is smooth away from $p_i$ and so has no node at another fixed point. Then:

1. *The universal branch divisor.* The evaluation section $f^{\mathrm{univ}}\in H^0(Y\times V^\circ,L^2\boxtimes\OO_{V^\circ})$, $f^{\mathrm{univ}}(y,s)=s(y)$, is $\tau$-invariant, and its zero locus $\mathcal B\subset Y\times V^\circ$ is a relative effective Cartier divisor, flat over $V^\circ$; its fibre over $s\in V^\circ_i$ is the branch curve of $s$, smooth away from $p_i$ and with an ordinary node there.
2. *The doubling locus, the resolution and the contraction.* Put
$$
\Sigma=\coprod_{i=1}^{4}\bigl(\theset{p_i}\times V^\circ_i\bigr)\subset Y\times V^\circ .
$$
Each piece has dimension $\dim V^\circ_i=12$ in the variety $Y\times V^\circ$ of dimension $14$, so $\Sigma$ is a smooth closed subvariety of **codimension two**, not a divisor; the projection $\Sigma\to V^\circ$ is an isomorphism, because a section lies in $V^\circ_i$ exactly when its node is at $p_i$. The section $f^{\mathrm{univ}}$ vanishes to order exactly two along $\Sigma$, so $\mathcal B$ has multiplicity exactly two along it. Let $\sigma:\widetilde{Y\times V^\circ}\to Y\times V^\circ$ be the blow-up along $\Sigma$, with exceptional divisor $\mathcal E$, a $\PP^1$-bundle over $\Sigma$ and hence over $V^\circ$, and let $\widetilde{\mathcal B}=\sigma^*\mathcal B-2\mathcal E$ be the strict transform. Then $\widetilde{\mathcal B}$ is a relative effective Cartier divisor, smooth over $V^\circ$, of relative genus $8$, and the double cover $\widehat{\mathcal X}\to\widetilde{Y\times V^\circ}$ branched on $\widetilde{\mathcal B}$ is smooth and proper over $V^\circ$, with $\mathrm{K3}$ fibres: the canonical class is trivial by adjunction, and $h^1(\OO)=0$: the covering has $\pi_*\OO=\OO\oplus\mathcal N'$ with $\mathcal N'$ the $(-1)$-eigensheaf, whose square is $\OO(-\widetilde{\mathcal B})=\OO(2K_{\widetilde Y})$, so $\mathcal N'=K_{\widetilde Y}$ up to a two-torsion class, trivial because $\Pic(\widetilde Y)=\Z^3$ is torsion-free; hence $H^1(\OO_{\widehat{\mathcal X}_s})=H^1(\OO_{\widetilde Y})\oplus H^1(K_{\widetilde Y})$, which vanishes by rationality and Serre duality, and the surface is a $\mathrm{K3}$ surface by the Enriques--Kodaira classification. The composite $g=\sigma\circ\pi:\widehat{\mathcal X}\to Y\times V^\circ$ is proper and satisfies $g_*\OO_{\widehat{\mathcal X}}=\OO\oplus L^{-1}$: the eigensheaf $\mathcal N'$ of $\pi$ is a line bundle, its pushforward $\sigma_*\mathcal N'$ is a rank-one reflexive sheaf on the smooth variety $Y\times V^\circ$ and hence invertible, and it agrees with $L^{-1}$ over the open subset $\sigma^{-1}\bigl((Y\times V^\circ)\setminus\Sigma\bigr)$, on which $\sigma$ is an isomorphism and $\mathcal N'$ restricts to $L^{-1}$; the complement $\Sigma$ has codimension two. The algebra structure is the one given by $f^{\mathrm{univ}}$, because $\sigma_*$ of a defining equation of $\widetilde{\mathcal B}$ is a defining equation of $\mathcal B$ and two such sections agreeing off a codimension-two subset agree. Hence the Stein factorisation of $g$ is $\widehat{\mathcal X}\to\mathcal X\to Y\times V^\circ$, where $\mathcal X=\Spec_{Y\times V^\circ}(\OO\oplus L^{-1})$ is the relative spectrum of item 3, and the first map
$$
c:\widehat{\mathcal X}\longrightarrow\mathcal X
$$
is the required contraction: it is proper, $c_*\OO_{\widehat{\mathcal X}}=\OO_{\mathcal X}$, and its positive-dimensional fibres are exactly the curves $E_s$. The exceptional family $E=\pi^{-1}(\mathcal E)$ is **a conic bundle over $V^\circ$**, nonempty over every parameter and with $E_s$ a smooth rational curve of self-intersection $\widehat\pi^*\mathcal E^2=2\cdot(-1)=-2$; it is not asserted to be a $\PP^1$-bundle. The classes used in items 3 and 4 are fixed here: $h:=g^*[\OO_Y(1,1)]$ on $\widehat{\mathcal X}$ and $h_{\mathcal X}:=q^*[\OO_Y(1,1)]$ on $\mathcal X$, where $q:\mathcal X\to Y\times V^\circ$ is the finite projection.
3. *The singular model, the two involutions and the relative divisors.* The relative spectrum
$$
\mathcal X=\Spec_{Y\times V^\circ}\bigl(\OO\oplus L^{-1}\boxtimes\OO_{V^\circ}\bigr),
$$
with multiplication $s\otimes s'\mapsto\langle f^{\mathrm{univ}},ss'\rangle$ on the second summand, is a flat projective family of surfaces, since $\OO\oplus L^{-1}$ is locally free of rank two; its fibre over $s$ is the double cover of $Y$ branched on the curve of $s$, with exactly one $A_1$ point on each fibre, over $p_i$ on the $i$-th piece. The deck involution $\iota_{\mathrm{dP}}$ of $\pi$ and the lift $\iota_\Co$ of $\tau$ commute, both act by $-1$ on the relative holomorphic two-form, and $\iota_{\mathrm{dP}}^*h=h$. The preimage of $\widetilde{\mathcal B}$ is not reduced: $\pi^{-1}(\widetilde{\mathcal B})=2R$, and the reduced divisor $R=\Fix(\iota_{\mathrm{dP}})$ is the ramification curve, mapping isomorphically to $\widetilde{\mathcal B}$; it is a smooth proper relative curve of genus $8$, flat over $V^\circ$, with $R^2=14$; the fixed locus of $\iota_\Co$ is $E$, and $R\cdot E=2$.
4. *The relative polarization, and what is not claimed for the Coble quotient.* With $\alpha=[E]$ one has $h^2=4$, $\alpha^2=-2$, $h\cdot\alpha=0$, and
$$
A\ :=\ 2h-\alpha\ =\ [R]\ =\ \widehat\pi^*\bigl(-K_{\widetilde{Y}}\bigr)
$$
is relatively ample. With the classes fixed in item 2, $q\circ c=g$ gives $h=c^*h_{\mathcal X}$ identically, with no appeal to a general theorem about contracted curves; and $h_{\mathcal X}$ is relatively ample because $q$ is finite and $\OO_Y(1,1)$ is ample. **The descent of $h$ to the Coble quotient $S=\widehat{\mathcal X}/\langle\iota_\Co\rangle$ is not claimed.** Invariance of the numerical class under $\iota_\Co$ is necessary but not sufficient for a class to descend along a $\Z/2$-quotient; that needs a linearization whose stabilizer acts trivially on the fibres, it is not proved here, and accordingly neither $h_S$ nor the value $h_S^2=2$ is asserted.
5. *Base change of the constructed objects, over an arbitrary base.* Let $T\to V^\circ$ be any morphism, and write $W_T=Y\times T$ and $\Sigma_T,\sigma_T,\mathcal E_T,\widetilde{\mathcal B}_T,\widehat{\mathcal X}_T,g_T$ for the pullbacks. Then
$$
g_{T*}\OO_{\widehat{\mathcal X}_T}\;=\;\OO_{W_T}\oplus L_T^{-1}
$$
as sheaves of $\OO_{W_T}$-algebras, so the pulled-back relative spectrum $\mathcal X_T=\Spec_{W_T}(\OO_{W_T}\oplus L_T^{-1})$ is the Stein factorisation of $g_T$, and the base change of the contraction $c$, of the ramification divisor $R$, of the conic family $E$, of the classes $h,\alpha,A$ and of the divisors follows from that identification. Here $R_T$ denotes the pullback of the constructed divisor $R$; over a reduced base it is the reduced divisor with $\pi_T^{-1}(\widetilde{\mathcal B}_T)=2R_T$, and when $T$ is nonreduced the pullback is not asserted to be reduced as an absolute scheme. The proof is a computation with the Rees algebra of the centre together with a finite-flat base change for the double cover; it uses no flatness, reducedness or normality hypothesis on $T$.
6. *Equivariance, and the stabilizer that the construction uses.* For $(g,t)\in\widetilde G=G\times\GG_m$ the automorphism $g$ permutes the four fixed points and hence the four pieces, $g(V^\circ_i)=V^\circ_{g(i)}$, carries $\mathcal B_s$ to $\mathcal B_{t^2(g\cdot s)}$ and $\Sigma$, $\mathcal E$, $\widetilde{\mathcal B}$ to their counterparts, so it acts on the blow-up and on the family. On the eigensheaf the assignment
$$
L^{-1}\longrightarrow L^{-1},\qquad s\longmapsto t^{-1}(g^{-1})^*s
$$
is an isomorphism of the cover algebra of $f$ with that of $t^2(g\cdot f)$, because $\langle t^2(g\cdot f),t^{-2}(g^{-1})^*(ss')\rangle=\langle f,ss'\rangle$, and it is natural in $s$; the assignments compose on the nose, so they define a functor from the action groupoid of $\widetilde G$ on $V^\circ$ to the groupoid of families, that is the family is $\widetilde G$-equivariant. Where the construction singles out one fixed point — the piece $\{p_i\}\times V^\circ_i$ and the statement that $\iota_\Co$ preserves $\Sigma$ — what is used is that $\tau$ fixes each $p_i$; an element $g\in G$ only permutes the four pieces, and a statement about a single piece belongs to the stabilizer of that point, not to the whole centralizer.
7. *What this does not give.* The Isom sheaves of the presented stack, the faithfulness of the covering arrows on fibre categories, the identification of the covering-arrow stack with the presented quotient and the algebraicity of that quotient, and the representability by algebraic spaces of the descended total families are in @thm:presented-family-representability; what remains open there is the comparison of the covering arrows with the full automorphism sheaf of the geometric tuples, that is whether the tuples have isomorphisms beyond the covering arrows, and with it the algebraicity of the tuple stack with all isomorphisms as arrows. Not proved here either: the descent of $h$ to $S$ excluded in item 4; flatness and projectivity of the quotient family $S\to V^\circ$; the comparison with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift; the descent of the family to $\mathcal C_2$ or $\mathcal K_2$ over an arbitrary base; and the 2-fibres of the enriched forgetful maps. Those remain open, as recorded in @prob:B21 and @rmk:direct-coverage-scope.
:::

::: {.proof}
*1.* The evaluation map $V^\circ\times Y\to L^2$ is a morphism of vector bundles, hence a section of the pullback of $L^2$, and it is $\tau$-invariant because $V^\circ\subset H^0(L^2)^\tau$. Its zero locus is defined by a section of an invertible sheaf on a flat family, so it is a relative effective Cartier divisor and is flat over the base; its fibre over $s$ is $\theset{f_s=0}$, which by the definition of $U_{p_i}$ is smooth away from $p_i$ and has an ordinary node there.

*2.* At a point of $\Sigma$, in local coordinates $(x,y)$ on $Y$ at $p_i$, the equation of $\mathcal B$ is $q(x,y)+(\text{terms vanishing at the point})$ with $q$ a nondegenerate quadratic form, so the vanishing order is exactly two in the transverse directions and $\mathcal B$ has multiplicity exactly two along $\Sigma$; and $\Sigma$ has dimension $12$ in a variety of dimension $14$. The blow-up of a smooth variety along a smooth centre is smooth, and for a centre of multiplicity two one has $\sigma^*\mathcal B=\widetilde{\mathcal B}+2\mathcal E$ with $\widetilde{\mathcal B}$ the strict transform; the transverse type at $\Sigma$ is the zero locus of a nondegenerate quadratic form in two variables, that is two smooth branches meeting transversally, which the blow-up separates, so $\widetilde{\mathcal B}$ is smooth and flat over $V^\circ$, with fibres the proper transforms of the curves $f_s$ and arithmetic genus $9-1=8$. A double cover of a smooth variety branched on a smooth divisor is smooth, so $\widehat{\mathcal X}$ is smooth and proper over $V^\circ$. Its fibre over $s$ has $K=\pi^*(K_{\widetilde Y}+\widetilde{\mathcal B}/2)=0$ because $\widetilde{\mathcal B}\in\vert-2K_{\widetilde Y}\vert$; and $h^1(\OO)=0$: the covering has $\pi_*\OO=\OO\oplus\mathcal N'$ with $\mathcal N'$ the $(-1)$-eigensheaf, a line bundle whose square is $\OO(-\widetilde{\mathcal B})=\OO(2K_{\widetilde Y})$, so $\mathcal N'=K_{\widetilde Y}$ up to a two-torsion class, trivial because $\Pic(\widetilde Y)=\Z^3$ is torsion-free; hence $H^1(\OO_{\widehat{\mathcal X}_s})=H^1(\OO_{\widetilde Y})\oplus H^1(K_{\widetilde Y})$, and both summands vanish, the first by rationality and the second because $H^1(K_{\widetilde Y})=H^1(\OO_{\widetilde Y})^*$ by Serre duality. A smooth projective surface with trivial canonical class and $h^1(\OO)=0$ is a $\mathrm{K3}$ surface. For the contraction: $\pi_*\OO$ is locally free of rank two with the deck involution, so its anti-invariant summand $\mathcal N'$ is a line bundle; $\sigma_*\mathcal N'$ is a rank-one reflexive sheaf on the smooth variety $Y\times V^\circ$ and hence invertible; over $\sigma^{-1}\bigl((Y\times V^\circ)\setminus\Sigma\bigr)$ the map $\sigma$ is an isomorphism and $\mathcal N'$ restricts to $L^{-1}$, so the two invertible sheaves agree there, and since $\Sigma$ has codimension two they agree everywhere. Thus $g_*\OO=\OO\oplus L^{-1}$ as sheaves, and as algebras because the multiplication is $\sigma_*$ of the multiplication of $\pi_*\OO$, which off the same codimension-two subset is multiplication by $f^{\mathrm{univ}}$, and a section of the line bundle $L^2$ is determined by its restriction to that subset. Hence the Stein factorisation of $g$ is $\widehat{\mathcal X}\to\Spec(\OO\oplus L^{-1})=\mathcal X\to Y\times V^\circ$; the first map is proper with $c_*\OO=\OO_{\mathcal X}$, and its positive-dimensional fibres are the fibres of $g$ of positive dimension, which are exactly the $E_s$. Finally $E_s$ is the double cover of the rational curve $\mathcal E_s$ branched at the two points where $\widetilde{\mathcal B}$ meets it, hence a smooth rational curve, of self-intersection $\pi^*\mathcal E^2=2\cdot(-1)=-2$.

*3.* The lift of $\tau$ exists because $\tau$ preserves $L$ and $f^{\mathrm{univ}}$ and fixes each $p_i$, hence preserves $\Sigma$, $\sigma$, $\mathcal E$ and $\widetilde{\mathcal B}$; on $\widehat{\mathcal X}$ it commutes with the deck involution because both are induced by the same automorphism of the branch data. Both act by $-1$ on the relative two-form: the deck involution because the branch divisor is nonzero, so the two-form changes sign under $z\mapsto -z$, and $\iota_\Co$ because in the local form $dx\wedge dy/z$ of the holomorphic two-form the simultaneous change of sign of $x,y,z$ multiplies it by $-1$. The relative spectrum is flat projective over $V^\circ$ because $\OO\oplus L^{-1}$ is locally free of rank two, and its fibres and singular locus are as stated. The preimage $\pi^{-1}(\widetilde{\mathcal B})$ equals $2R$, and the reduced fixed locus $R$ maps isomorphically to the branch divisor, so it is smooth, proper, flat, of relative genus $8$, with class $R=\pi^*\widetilde{\mathcal B}/2$ and $R^2=2(\widetilde{\mathcal B}/2)^2=2\cdot7=14$ because $\widetilde{\mathcal B}/2=-K_{\widetilde Y}$ and $K_{\widetilde Y}^2=7$. The lift $\iota_\Co$ fixes $E$ pointwise: it fixes $p_i$ and acts on the tangent space there by the scalar $-1$, which acts trivially on the projectivised tangent space. Finally $R\cdot E=\pi^*\widetilde{\mathcal B}/2\cdot\pi^*\mathcal E=\widetilde{\mathcal B}\cdot\mathcal E=2$.

*4.* Intersection numbers double under the finite map $\pi$: $h^2=2\cdot(\OO(1,1))^2=4$, $\alpha^2=2\cdot\mathcal E^2=-2$, $h\cdot\alpha=2\cdot(\OO(1,1)\cdot\mathcal E)=0$. Moreover $\widetilde{\mathcal B}=\sigma^*\OO(4,4)-2\mathcal E$ gives $\widetilde{\mathcal B}/2=2\sigma^*\OO(1,1)-\mathcal E$, whose pullback is $2h-\alpha=R$; and $\widetilde{\mathcal B}/2=-K_{\widetilde Y}$ with $-K_{\widetilde Y}=\sigma^*\OO(2,2)-\mathcal E$ ample because $\widetilde Y$ is a del Pezzo surface of degree $7$, so $A$ is ample as the pullback of an ample class under a finite map. The identity $h=c^*h_{\mathcal X}$ is the one displayed in the statement, $q\circ c=g$, and it needs no general theorem about contracted curves; the ampleness of $h_{\mathcal X}$ follows because it is the pullback of the ample $\OO(1,1)$ under the finite morphism $q$. Nothing here produces a linearization of a line bundle for $\iota_\Co$ whose stabilizer acts trivially, so no class $h_S$ is claimed.

*5.* Fix $T\to V^\circ$ arbitrary and pull everything back. *(5.1) The centre and the blow-up.* $\Sigma$ is the constant-corner section $V^\circ_i\mapsto(p_i,s)$ of the smooth relative family $W=Y\times V^\circ\to V^\circ$, so it is a relative regular immersion whose ideal is generated locally by the two coordinates $x,y$ of $Y$ at $p_i$; the condition $s(p_i)=0$ alone would not cut it out, since it already holds on all of $V^\circ_i$. On $W_T=Y\times T$ the pair $(x,y)$ is still a regular sequence, because the Koszul complex of $(x,y)$ on $Y$ is exact and $Y\times T\to Y$ is flat, so $\Sigma_T$ is again a regular immersion of codimension two and $\widetilde W_T=\Proj\mathcal R(\mathcal I_T)=\Bl_{\Sigma_T}W_T$, the blow-up being the Proj of the pulled-back Rees algebra. *(5.2) $\sigma_{T*}\OO=\OO$.* On the $i$-th piece the centre $\Sigma_i=\set{p_i}\times V^\circ_i$ is the pullback of the point $p_i\in Y$ along the projection $W\to Y$, so $\widetilde W$ restricts to $(\Bl_{p_i}Y)\times V^\circ_i$ and $\sigma$ to $\beta\times\id$ with $\beta=\beta_i:\Bl_{p_i}Y\to Y$. The morphism $\beta$ is proper and birational onto the normal surface $Y$, so $\beta_*\OO=\OO_Y$ by Zariski's main theorem. The morphism $\beta$ is *not* flat --- away from $p_i$ it is an isomorphism while $\beta^{-1}(p_i)\cong\PP^1$, so its fibre dimensions vary --- and no flatness of it is used. What is flat is the projection $\pi:Y\times T\to Y$ of the cartesian square formed with $\beta_T=\beta\times\id_T$, and $\beta$ is proper, hence quasi-compact and quasi-separated. Flat base change (Stacks Lemma 30.5.2, tag 02KH) along $\pi$ therefore identifies $\pi^*\beta_*\OO$ with $\beta_{T*}\OO_{\Bl_{p_i}Y\times T}$, and since $\beta_*\OO=\OO_Y$ the left side is $\OO_{Y\times T}$; hence $\beta_{T*}\OO=\OO_{Y\times T}$ and, taking the product with the identity on $V^\circ_i$, $\sigma_{T*}\OO_{\widetilde W_T}=\OO_{W_T}$ for arbitrary $T$. No flatness of $\beta$, no vanishing of $R^1\beta_*\OO$ and no base-change theorem over an arbitrary $T'\to Y$ is used. *(5.3) $\sigma_{T*}\OO(\mathcal E_T)=\OO$.* The effective Cartier divisor $\mathcal E_T$ gives the exact sequence $0\to\OO\to\OO(\mathcal E_T)\to\OO_{\mathcal E_T}(\mathcal E_T)\to0$, and $\OO_{\mathcal E_T}(\mathcal E_T)\cong\OO_{\PP^1}(-1)$ on the relative $\PP^1$ of the exceptional family; that sheaf has vanishing $H^0$ and $H^1$ on every fibre and is flat over $T$, so cohomology and base change give $\sigma_{T*}\OO_{\mathcal E_T}(\mathcal E_T)=0=R^1\sigma_{T*}\OO_{\mathcal E_T}(\mathcal E_T)$, and pushing the sequence forward yields $\sigma_{T*}\OO(\mathcal E_T)=\sigma_{T*}\OO=\OO_{W_T}$. *(5.4) The algebra.* $\pi_T$ is finite flat of degree two, so $\pi_{T*}\OO=\OO\oplus\mathcal N'_T$ with $\mathcal N'_T=\sigma_T^*\mathcal N'$; over the smooth base $W$ the two line bundles $\mathcal N'$ and $\sigma^*L^{-1}(\mathcal E)$ have the same square $\OO(-\widetilde{\mathcal B})=\sigma^*L^{-2}(2\mathcal E)$ --- equivalently their inverse squares are $\OO(\widetilde{\mathcal B})$ and $\sigma^*L^2(-2\mathcal E)$, which is the same statement and is the sign used in the $\mathrm{K3}$ computation --- and they agree over the complement of the codimension-two $\Sigma$, so they are isomorphic, a nowhere-vanishing section of a line bundle extending across codimension two on a smooth variety. Pulling that isomorphism back and applying $\sigma_{T*}$ with the projection formula, $g_{T*}\OO=\OO_{W_T}\oplus\bigl(\sigma_{T*}\OO(\mathcal E_T)\otimes L_T^{-1}\bigr)=\OO_{W_T}\oplus L_T^{-1}$. The multiplication $\mathcal N_T'^{\otimes2}\to\OO$ is a section of $\sigma_T^*L_T^2(-2\mathcal E_T)$; pushed forward it is a section of the line bundle $L_T^2$, and it agrees with $f^{\mathrm{univ}}$ over $U_T=W_T\setminus\Sigma_T$. That agreement propagates by the regular sequence, not by a general density rule. Locally around $\Sigma_T$, on an affine chart of $W_T=Y\times T$ with the two coordinate functions $x,y$ at $p_i$, the complement of $\Sigma_T$ is the union of the principal opens $D(x)$ and $D(y)$; each of $x,y$ is a nonzerodivisor on the local rings of $W_T$, because it is a nonzerodivisor on $\OO_Y$ and $\OO_T$ is flat over $\bC$. So for such a local ring $A$ the localization $A\to A_x$ is injective, a section vanishing on $D(x)$ is zero there, and likewise for $D(y)$; the two sections therefore agree on the two principal opens of that chart, and the charts cover a neighbourhood of $\Sigma_T$, so they agree everywhere. Hence they agree everywhere, with no reducedness or irreducibility hypothesis on $T$. Hence $g_{T*}\OO=\OO\oplus L_T^{-1}$ as algebras over an arbitrary base $T$, and the pulled-back relative spectrum is the Stein factorisation of $g_T$. No step assumes $T$ flat, reduced or normal, and none compares reflexive sheaves over $T$; the only reflexivity used is the coincidence of two line bundles over the smooth presented base. That is the whole content of item 5, which asserts nothing about the quotient family or the stack.

*6.* The displayed assignment is $g$-semilinear and multiplicative up to the computed scalar, because for $s,s'$ in the eigensheaf of $f$ the image of $ss'$ is $t^{-2}(g^{-1})^*(ss')$ and pairing with the equation $t^2(g\cdot f)$ of the target gives $\langle f,ss'\rangle$; naturality in $s$ is the identity $f^{\mathrm{univ}}(g\cdot s)=g_*f^{\mathrm{univ}}(s)$, and composing two such assignments multiplies the scalars and composes the pullbacks, which is the functoriality of the action groupoid. The final sentence records which group acts on a statement that singles out one fixed point.

*7.* records the statements not proved here.
:::

::: {.theorem #thm:presented-family-representability title="The covering-arrow stack of the presented locus, and representability of the descended families"}

Let $\mathcal P=[V^\circ/\widetilde G]$ be the presented stack of @lem:direct-presented-quotient(3), with atlas $q:V^\circ\to\mathcal P$, as in @thm:presented-universal-family. Let $\mathfrak F_{\mathrm{cov}}$ be the stack over $\bC$-schemes defined by: objects over $T$ are the presented covers of @lem:direct-presented-quotient(3) --- a section $f\in V^\circ(T)$ of the fixed line $L_T^2$ together with its double cover, its deck involution, and the tuple of items 1--4 of @thm:presented-universal-family attached to $f$ --- and arrows $f\to f'$ over $T$ are the covering-$g$ isomorphisms of @lem:direct-presented-quotient(2), that is the pairs $(g,t)\in\widetilde G(T)$ with $f'=t^2(g\cdot f)$, acting on the tuple by the map of @thm:presented-universal-family(6). Let $\Phi:\mathcal P\to\mathfrak F_{\mathrm{cov}}$ send $f$ to the tuple of $f$, so that by @lem:direct-presented-quotient(2) it is the identity on arrow sheaves, and let $\mathfrak X\to\mathcal P$ and $\widehat{\mathfrak X}\to\mathcal P$ be the descended total families of singular and of resolved surfaces. Then:

1. *The presentation and the descent.* $V^\circ\times_{\mathcal P}V^\circ\cong\widetilde G\times V^\circ$, the isomorphisms being the arrows of @lem:direct-presented-quotient(2), so $q$ is an fppf atlas and in particular representable; a $\widetilde G$-equivariant family corresponds to an object over $\mathcal P$, unique up to unique isomorphism, so $\mathfrak X$ and $\widehat{\mathfrak X}$ exist and restrict to the family of @thm:presented-universal-family over $V^\circ$.
2. *The Isom sheaf of the presentation.* For $T$-points $f,f'$ of $V^\circ$ and $T'\to T$,
$$
\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')=\bigl\{(g,t)\in\widetilde G(T'):f'_{T'}=t^2(g\cdot f_{T'})\bigr\},
$$
and in particular $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$: the arrow sheaves of @lem:direct-presented-quotient(2).
3. *The covering arrows are faithful on the tuple, over an arbitrary base.* Let $T$ be any $\bC$-scheme, $f\in V^\circ(T)$ a section and $(g,t)\in\widetilde G(T)$ a covering arrow from $f$ to itself, and suppose that the induced automorphism of the tuple of items 1--4 is the identity. The projection $q_T:\mathcal X_T\to Y\times T$ is finite locally free of rank two by @thm:presented-universal-family(3), hence faithfully flat and an fppf cover, and it commutes with the induced automorphisms, so the induced automorphism of $Y\times T$, namely $g$, is the identity. On the eigensheaf the induced automorphism is multiplication by $t^{-1}$ by @thm:presented-universal-family(6), so $t=1$. Hence an arrow of $\mathcal P$ acting trivially on the tuple is the identity, and $\Phi$ is faithful on fibre categories: the arrow sheaves of $\mathfrak F_{\mathrm{cov}}$ are the subobjects of the tuple Isom sheaves that the covering arrows cut out. Equality is checked on the fppf cover and descends, both sides being fppf sheaves; no reducedness, Noetherian or geometric-fibre hypothesis is used.
4. *The covering-arrow stack is the presented quotient, and is algebraic.* The stackification of the presented covers with their covering-$g$ arrows is the action groupoid of $\widetilde G$ on $V^\circ$, hence $\mathcal P$, by @lem:direct-presented-quotient(3); that is $\mathfrak F_{\mathrm{cov}}=\mathcal P$. The quintuple $(V^\circ,\widetilde G\times V^\circ,s,t,c)$ is a groupoid in algebraic spaces over $\bC$ whose structure morphisms are flat and locally of finite presentation --- $s$ is the projection, $\widetilde G$ is smooth over $\bC$ because a group scheme locally of finite type over a field of characteristic zero is smooth (Cartier), and $t$ differs from $s$ by the automorphism $(g,x)\mapsto(g,g\cdot x)$ of $\widetilde G\times V^\circ$ --- so $\mathcal P$ is an algebraic stack by [@stacks-06FI], with atlas $q$. No Artin criterion, boundedness assertion or deformation theory is used, and this algebraicity is that of $\mathcal P$ and of $\mathfrak F_{\mathrm{cov}}$, which are the same stack; nothing is asserted here about the larger target in (8).
5. *Representability, positively.* By (4) the functor $\Phi$ is an equivalence of stacks --- the two sides are the same stack --- hence representable by algebraic spaces, its base change along any morphism being an isomorphism onto a scheme. That is the entire representability content of this theorem, and it is unconditional: no moduli problem is assumed algebraic. The substantive statements are (3), (4) and (7).
6. *The fibre products.* The automorphism group of $(f,\id)$ in the fibre product of $\Phi$ with the morphism classifying $\Phi(f)$, that is in $\Spec\bC\times_{\Phi(f),\mathfrak F_{\mathrm{cov}},\Phi}\mathcal P$, is the kernel of the map from $\mathrm{Stab}_{\widetilde G}(f)$ to $\mathrm{Aut}(\Phi(f))$, the relative-Isom group of [@stacks-0CPJ], and by (3) it is trivial. In $\mathcal P\times_{\mathfrak F_{\mathrm{cov}}}\mathcal P=\mathcal P\times_{\mathcal P}\mathcal P$, where an automorphism of $(f,\id)$ is a pair $(u_1,u_2)$ of arrows of $\mathcal P$ with $\Phi(u_1)=\Phi(u_2)$, (3) gives only $u_1=u_2$: that group is the diagonal copy of $\mathrm{Stab}_{\widetilde G}(f)$, which is $\langle\tau,(1,-1)\rangle\cong(\ZZ/2)^2$ at the points of @lem:direct-presented-quotient(5) and is therefore *not* trivial. The triviality proved in (3) is a statement about the fibre product over $\Spec\bC$ only.
7. *The descended total families, at the algebraic-space level.* Let $Z\to\mathcal P$ be descended from a scheme family $\mathcal Z\to V^\circ$, as $\mathfrak X$ and $\widehat{\mathfrak X}$ are. Then $Z$ is an algebraic stack by [@stacks-06FI] applied to the groupoid $(\mathcal Z,\widetilde G\times\mathcal Z)$, and $Z\times_{\mathcal P}V^\circ\cong\mathcal Z$; since $q$ is flat, surjective and locally of finite presentation, [@stacks-04ZP] gives that $Z\to\mathcal P$ is representable by **algebraic spaces**. The conclusion is stated at that level and nowhere else. Equivariant relatively ample invertible sheaves do exist on these families --- $q^*L$ on $\mathcal X$, with $q$ finite and $L=\OO_Y(2,2)$ ample, and the line underlying $A=[R]=\widehat\pi^*(-K_{\widetilde Y})$ on $\widehat{\mathcal X}$, both linearized by the equivariance of @thm:presented-universal-family(6) --- and they are not used here: neither representability by schemes nor its failure is claimed, and effective polarized descent of those lines is a separate obligation, distinct from the non-descent of $h$ to the Coble quotient recorded in @thm:presented-universal-family(4).
8. *What is open.* The stack of tuple families of items 1--4 with *all* isomorphisms of tuples as arrows, and the Isom comparison between it and the covering arrows, that is whether every isomorphism of tuples is a covering arrow: that is a different and larger target, for which no fppf descent, no representable Isom sheaves or diagonal and no atlas is proved here, and nothing about it is claimed in this theorem. Also open: the descent of $h$ to the Coble quotient and the quotient family; the intrinsic enriched images and 2-fibres over an arbitrary base; the larger fppf comparison; and the excluded walls. The facts about $\iota_{\mathrm{dP}}$ on the exceptional divisor $E$ recorded in @thm:presented-universal-family are statements about source inertia; they are not used as obstructions.
:::



::: {.proof}
*1.* The fibre product $V^\circ\times_{\mathcal P}V^\circ$ has as objects the triples $(f,f',(g,t))$ with $f'=t^2(g\cdot f)$, and sending such a triple to $(f,(g,t))$ is a natural isomorphism onto $\widetilde G\times V^\circ$. So $q$ is an fppf atlas, and descent along it with respect to the groupoid $\widetilde G\times V^\circ$ is the standard equivalence between $\widetilde G$-equivariant objects over $V^\circ$ and objects over $\mathcal P$; the family is $\widetilde G$-equivariant by @thm:presented-universal-family(6), and the descent is unique up to unique isomorphism.

*2.* An arrow $f\to f'$ of the quotient groupoid is by definition a pair $(g,t)\in\widetilde G$ with $f'=t^2(g\cdot f)$, stable under base change; that is the displayed sheaf, the computation of @lem:direct-presented-quotient(2).

*3.* Work over an arbitrary $T$, with no reducedness or Noetherian hypothesis beyond the standing one that $T$ is a $\bC$-scheme. The induced isomorphism of tuples is the map of @thm:presented-universal-family(6) on $\mathcal X_T$; if it is the identity, then the induced map on $Y\times T$ is the identity, because $q_T$ is faithfully flat and therefore an epimorphism of fppf sheaves, and that induced map is $g$. On the odd invertible summand the same map is multiplication by the unit $t^{-1}$, so being the identity forces $t^{-1}=1$. For two arrows $u,u':f\to f'$ with the same image, $u'u^{-1}$ is an arrow of $\mathcal P$ at $f$ acting trivially on the tuple, hence is the identity; equivalently, the question is fppf-local on $T$ and descends, both arrow sheaves being fppf sheaves.

*4.* The first sentence is @lem:direct-presented-quotient(3), which names the presented locus with the arrows of (2) as the action groupoid of $\widetilde G$ on $V^\circ$ and its stackification as $[V^\circ/\widetilde G]$. For the groupoid: $s$ is projection onto the second factor, flat and locally of finite presentation because $\widetilde G$ is smooth of finite type over $\bC$; the map $(g,x)\mapsto(g,g\cdot x)$ is an automorphism of $\widetilde G\times V^\circ$ with inverse $(g,y)\mapsto(g,g^{-1}\cdot y)$, and $t$ is its composite with the projection, so $t$ is flat and locally of finite presentation as well; $c$ is the multiplication of $\widetilde G$ followed by the projection. Hence [@stacks-06FI] applies to this quintuple and exhibits $q$ as its atlas.

*5.* The identification of the two stacks is (4), so $\Phi$ is an equivalence and is its own inverse up to unique isomorphism; for an equivalence, the base change along any morphism $T\to\mathfrak F_{\mathrm{cov}}$ is isomorphic to $T$ itself, so it is representable by algebraic spaces. Nothing in this step uses an algebraicity hypothesis on a moduli problem, which is why the statement is unconditional.

*6.* An object of $\Spec\bC\times_{\Phi(f),\mathfrak F_{\mathrm{cov}},\Phi}\mathcal P$ over $T$ is a presentation together with an identification of its image with $\Phi(f)_T$, and an automorphism of $(f,\id)$ is an arrow of $\mathcal P$ at $f$ acting trivially on the tuple: the kernel displayed, trivial by (3). In $\mathcal P\times_{\mathfrak F_{\mathrm{cov}}}\mathcal P$ an object is a pair of presentations with an isomorphism of their images, so an automorphism of $(f,\id)$ is a pair $(u_1,u_2)$ with $\Phi(u_1)=\Phi(u_2)$; by (3) that is $u_1=u_2$, with no further condition, so the group is $\mathrm{Stab}_{\widetilde G}(f)$ embedded diagonally, of order four where @lem:direct-presented-quotient(5) computes the stabiliser.

*7.* The scheme $\mathcal Z$ carries the $\widetilde G$-action of @thm:presented-universal-family(6), and the same computation as in (4) shows that $(\mathcal Z,\widetilde G\times\mathcal Z)$ is a groupoid in algebraic spaces with flat and locally of finite presentation structure morphisms, so $Z=[\mathcal Z/\widetilde G]$ is algebraic by [@stacks-06FI]. Its pullback along $q$ is $\mathcal Z$ by (1). Apply [@stacks-04ZP] with $W=V^\circ\to\mathcal P$, which is flat, surjective and locally of finite presentation: the fibre product $V^\circ\times_{\mathcal P}Z$ is the scheme $\mathcal Z$, hence an algebraic space, so $Z\to\mathcal P$ is representable by algebraic spaces. The lines named in the statement are the relatively ample ones of @thm:presented-universal-family(3) and (4), with the linearizations supplied by the equivariance of item (6); using them to pass to schemes is a descent statement about these data and is not claimed.

*8.* records what is not claimed and what is not used.
:::

::: {.remark #rmk:direct-coverage-scope title="What the exact essential image decides, and what it leaves open"}

1. *The two historical formulations are false as stated, not merely unproved.* The quotient of the open nodal invariant $(4,4)$ locus by the full centralizer of $\tau$ is not the cover-retaining stack: by @lem:direct-presented-quotient(4) it is the deck rigidification of the presented locus of that lemma's item (3), with generic inertia two against four; the identification of that locus with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift is not proved and is listed below. And the period map of the construction does not have image the full relevant period-domain component: its image is $O/H$ by @thm:direct-projective-essential-image(1), a proper subset of $(D^+\setminus Z_T)/H$ and of $D^+/H$, meeting the classical image $D_{\mathrm{cl}}/H$ in the proper subset $(D_{\mathrm{cl}}\cap O)/H$ (@cor:direct-classical-coverage-fails).

2. *The three loci, one denominator.* All four quotients of this comparison use the single group $H=\Gamma_{\Co,2}=R_{\mathrm{gent}}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}}$: the classical locus $D_{\mathrm{cl}}/H$, the wider smooth locus $(D^+\setminus Z_T)/H$, the full arithmetic Heegner divisor $D^+/H$ of @lem:d2-degree-two-base(1), and the direct image $O/H$. The nesting
$$
(D_{\mathrm{cl}}\cap O)/H\;\subseteq\;O/H\;\subseteq\;(D^+\setminus Z_T)/H\;\subseteq\;D^+/H,
$$
is therefore a comparison of subsets of one arithmetic quotient, and no change of denominator is being absorbed. The last inclusion is strict on objects and not only on loci: $D^+/H$ normalizes the Heegner divisor and is not the base of the smooth problem at all (@lem:d2-degree-two-base(4)).

3. *What is decided, and what is open.* Decided, at the level of complex geometric points: the essential image (@thm:direct-projective-essential-image(1)), injectivity on isomorphism classes, the inclusion of the Klein four group in the automorphisms of the underlying object, the common denominator and the nesting above, and the classical noncoverage (@cor:direct-classical-coverage-fails). Open, and each of these is a clause of research#665 rather than a consequence of the above:
   - *Families.* Descent of the second involution and of the contraction over an arbitrary base, the essential image as a substack of $\mathcal K_2^{\mathrm{an}}$ rather than a class of objects, and the induced 2-fibres. An isomorphism of underlying families on every geometric fibre does not by itself supply an isomorphism of enriched families.
   - *Automorphism groups and sheaves.* The full automorphism group of a tuple and of an underlying object, the map between them, and the automorphism sheaves over a base. The Klein four group is a subgroup only, and @prop:second-involution-fibre reduces the uniqueness of the second-involution datum on a fixed object to the question whether $\Aut(Y)=\im(\Aut(b)\to\Aut(Y))$, which is not decided here.
   - *The presented quotient over a general base.* The arrow sheaf of the presented locus is computed over an arbitrary base in @lem:direct-presented-quotient(2) — those are the arrows covering an automorphism $g\in G(S)$, not the fixed-base isomorphisms over $Y\times S$ — but the comparison with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift needs the fppf-local transitions and their cocycles and the effective descent of the cover, the deck data and the covering line. That larger moduli problem has eigensheaf $\mathcal M$ with $\mathcal M^{\otimes2}\cong\OO(C)$ for its branch divisor $C$, and nothing forces $\mathcal M$ to be the fixed $L_S^{-1}$ up to a pullback from $S$; when it is not, $C$ does not lie in the fixed linear system $|L_S^2|$. So the quotient and rigidification statements are proved for the presented locus and are open for the larger problem.
   - *The replacement construction.* No projective model presents the periods on the excluded square-$(-4)$ walls (@cor:direct-classical-coverage-fails(5)), and what remains of the universal family is @prob:B21: the family over the presented locus with its relative divisors is now @thm:presented-universal-family, while the Isom sheaves of the presented stack, the faithfulness of the covering arrows, the identification of the covering-arrow stack with the presented quotient and the representability by algebraic spaces of the descended total families are in @thm:presented-family-representability, and the descent of its polarization to the Coble quotient, its quotient family, its descent to the intrinsic stacks over a general base and the comparison with the larger fppf problem are not.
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
