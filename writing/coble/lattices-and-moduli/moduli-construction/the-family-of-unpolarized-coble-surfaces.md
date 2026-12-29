# Plane-presentation families of Coble covers {#sec-coble-family-d2a}

::: {.definition #def:coble-family-unpolarized title="D2a: plane-presentation families and their monodromy" defines="plane-presentation families; classical surface locus; plane-presentation-family|plane-presentation family"}

The @{term:def:coble-family-unpolarized/classical-surface-locus} consists of the blow-ups of irreducible plane sextics with ten distinct ordinary nodes. This definition specifies the plane-presentation families used in D2a; the universal cover stack is $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor.

The objects in the presentation families. Over a complex space $Y$, the data are a smooth projective family $\mcs\to Y$ whose fibres admit such a plane presentation, together with its relative double cover $\pi:\mcx\to\mcs$ and deck involution $\iota$. This is an object of $\mathcal K^{\mathrm{an}}(Y)$; a morphism is a pair of family isomorphisms commuting with $\pi$ and $\iota$. A chosen plane presentation, including labelled nodes when required, is extra data on the bases below. The cover line satisfies $L^2\cong\OO_{\mcs}(\mcC)$ and need only be locally isomorphic to $\omega_{\mcs/Y}^{-1}$ after a base twist (@lem:coble-moduli-functor-stack). The families over $B$ and $\bar B$ are the particular global choices constructed in @lem:d2-unpolarised-family.
A Coble surface is rational, so $h^{2,0}=0$ on every fibre and the degree-$2$ Hodge structure of $\mcs$ is of type $(1,1)$ throughout; the variation of Hodge structure on which the monodromy acts is that of the K3 covers, which is the local system of the next item.

The spaces and their maps. The construction gives the same cover family over the labelled space $B\cong B_{\mathrm{pts}}$ and the unlabelled stack $\bar B$. Their maps to $M_\Co$ forget the plane presentation. The universal cover family on $\mathcal K^{\mathrm{an}}$ does not descend to $M_\Co$, because its deck inertia acts nontrivially on the cover and its integral cohomology (@prop:coble-cover-vhs-rigidification).

1. The intrinsic classical period space. $M_\Co$ is the variety of @not:coble-classical-moduli-space and [@DK13, Proposition 3.2]. It has no retained marking, plane model or cover. A monodromy calculation on a presentation family is a calculation on its specified base and classifying map.
2. The unlabelled base. the quotient stack $\bar B=[B/S_{10}]=[V/(\PGL_3\times S_{10})]$ of @not:d2-plane-sextic-base, whose coarse space is the space $V/(\SL_3\times S_{10})$ and whose points are irreducible ten-nodal sextics without names for the nodes, with monodromy group (@def:transport-and-monodromy) $\Gamma_\Co(\bar B)\supseteq\Gamma_\Co(B)$ (@lem:d2-local-system(4)).
3. The base $B=V/\PGL_3$. the space $B=V/\PGL_3$ of @not:d2-plane-sextic-base, whose points are sextics with the ten nodes named, up to projectivity. This is the base whose monodromy group is $\Gamma_\Co(B)=\rho(\pi_1(B,s))$.



The local system of lattices is the orthogonal complement of the invariant local system $\bM=(R^2f_*\underline{\ZZ}_{\mcx})^{\iota^*}$ in the integral K3 cohomology local system (equivalently the anti-invariant local system); on a plane presentation $\bM$ is the span of the eleven classes of @lem:d2-local-system. No plane frame is required globally on the universal stack. Its fibre is $T_\Co$, its rank is $11$, and its stalks (@def:stalk) have signature $(2,9)$.

The groups. The universal group $\Gamma_\Co$ and the period quotient $\fco$ are defined by @def:gamma-co-groups(1) on $\mathcal K^{\mathrm{an}}$. The two presentation groups $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ are its pullback monodromy images along the classifying morphisms of the specified families. Their labelled invariant-lattice transport is trivial.
:::

::: {.lemma #lem:d2-unpolarised-family title="The cover family over the labelled and unlabelled sextic presentations"}

Use the effective bases $V$, $B$ and $\bar B$ of @not:d2-plane-sextic-base.

1. Each labelled sextic has a rational Coble blow-up $S_b$, a single smooth branch curve $C_b$ in $|-2K_{S_b}|$ of square $-4$, and a smooth K3 double cover branched along it.
2. Let $q:\mathcal S_V\to V$ be the blow-up of the trivial plane bundle along the ten disjoint node sections, and let $\mathcal C_V$ be the strict transform of the universal sextic. Put $J_0=\mathcal O_V(1)$, the pullback of the hyperplane line bundle of the projective linear system of sextics. Then
$$
\mathcal O(\mathcal C_V)\cong\omega_{\mathcal S_V/V}^{-2}\otimes q^*J_0 .
$$
There is a specified algebraic square root $J$ of $J_0$, with an isomorphism $J^2\cong J_0$, equivariant under $\PGL_3$ and $S_{10}$. Thus the cyclic cover defined by the half-line bundle $\omega_{\mathcal S_V/V}^{-1}\otimes q^*J$ and the canonical branch section exists globally. It is smooth and projective over $V$.
3. This construction descends to $B$ and $\bar B$, keeping the covering involution. The eleven lattice classes of the pulled-back hyperplane and the exceptional divisors descend on $B$; on $\bar B$ the ten exceptional classes are permuted by $S_{10}$.
4. The constructed family is an object of the cover-retaining stackification of the Coble cover functor, and has the original strict anticanonical presentation locally on the base. It is not asserted that $J_0$ is trivial globally, or that the globally untwisted anticanonical-line prestack is a stack.

:::

::: {.proof}

(1) The absence of a cubic through the ten nodes follows from Bézout: its intersection multiplicities with the irreducible sextic would sum to at least $20$, whereas the product of degrees is $18$. A different sextic double at the ten nodes would similarly have intersection multiplicity at least $40>36$. Consequently $|-K_S|=\emptyset$ and $|-2K_S|=\{C\}$. The strict transform is smooth and rational, and $C^2=36-4\cdot10=-4$. The fibrewise double cover with half-line $-K_S$ is smooth. Its canonical bundle is trivial by the double-cover formula; its irregularity is zero since its structure sheaf pushes forward to $\mathcal O_S\oplus\omega_S$, and $S$ is rational. It is connected since it is branched, hence is a K3 surface.

(2) The ten sections are disjoint and the relative blow-up is smooth and projective. On the projective linear system the universal equation has bidegree $(6,1)$, not $(6,0)$. Removing its multiplicity two along each centre gives the claimed line-bundle equality by the relative canonical divisor formula for the blow-up.

**Construction of the square root.** Let $d=6$, and let $Q$ be the space of a point of $V$ together with an isomorphism $\mathbb P^1\xrightarrow{\sim}C_b$ from a fixed projective line to the strict transform of the sextic. The strict transforms form a smooth proper family of genus zero curves: at each node the blow-up separates the two branches, and the fibrewise strict transform is smooth. The space $Q\to V$ is its normalization-frame torsor under $\PGL_2$. It is locally trivial in the étale (and analytic) topology: choose three distinct smooth points of a fibre, extend them to disjoint sections locally, and use the unique projective coordinates sending them to $0,1,\infty$. Equivalently $Q$ is the space of triples of homogeneous binary forms $f=(f_0,f_1,f_2)$ of degree $d$, up to a simultaneous scalar, without common zero and defining a birational parametrization of an irreducible ten-nodal sextic, together with the ordering of its nodes. These descriptions agree in families: a map from the smooth normalization is its normalization parametrization, and the blow-up along the labelled ordinary nodes is the relative normalization. Thus $Q$ carries the pullback of the tautological line from the projective space of triples of forms, denoted $\mathcal O_Q(1)$. A normalization parametrization has degree $d$, because the pullback of a line to the normalization has degree $d$. Its three binary forms are consequently a point of the specified coefficient projective space.

The incidence construction is the classical binary resultant in Chow-form coordinates: see David Eisenbud and Frank-Olaf Schreyer, [*Resultants and Chow forms via Exterior Syzygies*, §4, Example 4.1, Proposition 4.2 and the following Sylvester construction, pp. 18–19 of arXiv:math/0111040v1](https://arxiv.org/pdf/math/0111040#page=18). Rahul Pandharipande, [*Intersections of Q-Divisors on Kontsevich's Moduli Space and Enumerative Geometry*, proofs of Lemmas 1.1.1 and 1.2.1, pp. 5 and 8 of arXiv:alg-geom/9504004v1](https://arxiv.org/pdf/alg-geom/9504004#page=5), uses the resultant incidence hypersurface for maps meeting a fixed codimension-two linear subspace and computes its intersection degree on a basepoint-free family of bidegree $(d,k)$ as $2dk$. For the plane-sextic application the incidence condition is passage through a fixed point. The following argument uses the polynomial resultant to obtain an integral equivariant line-bundle isomorphism, rather than just a rational divisor-class identity, and descends its specified square root on the plane-presentation base.

On the open locus of basepoint-free birational triples write $\ell_1,\ell_2$ for two linear forms on the target three-dimensional vector space. The homogeneous resultant
$$
R_f(\ell_1,\ell_2)=\operatorname{Res}\qty{\ell_1(f),\ell_2(f)}
$$
is homogeneous of degree $d$ in each $\ell_i$ and degree $2d$ in $f$, by the Sylvester determinant. For independent $\ell_1,\ell_2$ it vanishes exactly when their intersection belongs to the image curve. The locus of dependent pairs of covectors has codimension two; the irreducible inverse image of the image curve on the independent-pair locus is the zero locus of its irreducible implicit equation evaluated on $\ell_1\times\ell_2$. Irreducibility here follows because the map from independent pairs to their intersection point has irreducible fibres (ordered bases of the two-dimensional space of forms vanishing there), locally trivial on affine coordinate charts. The vanishing has multiplicity one at a general smooth point of the image: take a line $\ell_1$ meeting the curve in $d$ distinct smooth transverse points, at which the normalization is an isomorphism, and vary $\ell_2$ through just one such point. The resultant product formula in the $d$ simple roots of $\ell_1(f)$ then has exactly one linear factor vanishing simply. Hence
$$
R_f(\ell_1,\ell_2)=F_f(\ell_1\times\ell_2)
$$
for a unique nonzero homogeneous sextic polynomial $F_f$ (using a fixed volume form to identify the exterior product with a target vector). The bidegrees agree and no extra factor can have zero set supported on the codimension-two dependent locus. Here we take the indicated normalization of the scalar of the implicit equation.

The coefficients of $F_f$ are polynomials homogeneous of degree $2d$ in the coefficients of $f$: substitute the rows $(X_2,0,-X_0)$ and $(0,X_2,-X_1)$ into $R_f$. Their cross product is $X_2(X_0,X_1,X_2)$, so the result is $X_2^d F_f(X)$. The coefficients with $X_2$-degree less than $d$ vanish on the dense open basepoint-free birational locus and therefore vanish identically as polynomials; dividing gives homogeneous degree-$2d$ coefficients. They never vanish simultaneously on $Q$. This proves the line-bundle isomorphism
$$
(Q\to V)^*\mathcal O_V(1)\cong\mathcal O_Q(2d)=\mathcal O_Q(12).
$$

It is equivariant: binary resultants are invariant under simultaneous $\SL_2$ substitutions (factor the binary forms into linear factors and use the determinant product formula). For $g\in\SL_3$, the cross product of $g^t\ell_1,g^t\ell_2$ is $g^{-1}(\ell_1\times\ell_2)$ under the fixed volume form. Thus $F_{gf}(X)=F_f(g^{-1}X)$ with the very same scalar normalization. The coefficients do not involve the ordering of the nodes. On $\mathcal O_Q(d)=\mathcal O_Q(6)$ the central $\mu_2$ of $\SL_2$ acts trivially, since $d$ is even, and the central $\mu_3$ of $\SL_3$ acts trivially, since $3$ divides $d$. Thus this line and its squared isomorphism are equivariant for the projective groups. Descend $\mathcal O_Q(6)$ along the $\PGL_2$-torsor to obtain the promised line $J$ on $V$, with the descended squared isomorphism $J^2\cong J_0$. The construction commutes with relabelling and is $\PGL_3$-equivariant.

The line $L=\omega_{\mathcal S_V/V}^{-1}\otimes q^*J$ has $L^2\cong\mathcal O(\mathcal C_V)$. The algebra $\mathcal O\oplus L^{-1}$, with multiplication given by the branch section, defines the double cover by the cyclic-cover construction of Alessandro Arsie and Angelo Vistoli, [*Stacks of cyclic covers of projective spaces*, Proposition 2.2 and its preceding construction, p. 3 of arXiv:math/0301008v2](https://arxiv.org/pdf/math/0301008#page=3). For the relative smoothness criterion with the covering degree invertible on the base, see Ariyan Javanpeykar, Daniel Loughran and Siddharth Mathur [@JLM24, Proposition 3.15 and Remark 3.16]. It is finite locally free of degree two, with smooth fibres by (1), so flat and smooth over $V$; it is projective by finiteness over the projective blow-up. The involution acts by negation on $L^{-1}$.

(3) The family, algebra and branch are equivariant under the effective groups by the preceding construction. Descent along the principal $\PGL_3$-bundle and then along the quotient-stack atlas $B\to[B/S_{10}]$ gives the families. The plane hyperplane line itself can be used locally; its cohomology class is invariant under all projectivities, hence descends as a section of the cohomology local system. The exceptional divisors are globally labelled on $B$ and permuted on the unlabelled quotient.  Pullback along the non-effective $\SL_3$ presentation introduces a trivially acting $\mu_3$ and does not change the monodromy image.

(4) Locally trivializing $J$ supplies the presentation with half-line $\omega^{-1}$, and the cover and multiplication are intrinsic global data. Different choices of a square root with its squared isomorphism differ by a $\mu_2$-torsor on the base, and twisting changes the integral cohomology transport by the corresponding central deck sign. The chosen square root above specifies the cover family and its integral monodromy.

:::

This is precisely the local-object condition in @prop:coble-cover-stackification-algebraic and @lem:coble-moduli-functor-stack.




::: {.lemma #lem:d2a-moduli-stack title="The plane-presentation quotient"}

The effective space $B$ classifies labelled plane presentations of ten-nodal sextics; its stack quotient $\bar B=[B/S_{10}]$ classifies unlabelled plane presentations. The stack of such objects with the actual K3 cover retained is a $\mu_2$-gerbe over the effective presentation, trivialized by the family of @lem:d2-unpolarised-family. In particular neither effective presentation is the actual unpolarized stack of Coble covers.
:::

::: {.proof}
A plane presentation of the quotient with its nodes and the branch curve is equivalent to the plane sextic and its nodes: blowing up and contracting the marked exceptional curves are inverse constructions locally in families. The projective-frame charts of @lem:d2-plane-sextic-freeness show that the labelled quotient is a space. For fixed quotient and branch, two double covers differ locally by an isomorphism of their square-root line bundles carrying their multiplication sections to one another; the two choices of such isomorphism differ by the deck sign. In families their discrepancy is a square root of the trivial line with its squared trivialization, i.e. a $\mu_2$-torsor on the base, since the rational fibres have no nontrivial two-torsion line bundles and fibrewise trivial line bundles are pulled back locally from the base (proper-flat base change for $H^0$ and evaluation, as in @rmk:marked-coble-covers-after-huybrechts). This identifies the cover-retaining presentation stack with the product of the effective presentation and $B\mu_2$ once the specified global cover is chosen. The global classifier of the unmarked Coble objects is not this presentation; the precise failures of that comparison are @prop:coble-plane-model-comparison.
:::

::: {.remark #rmk:d2a-family-over-the-bases title="The family and the local system over the bases of D2a"}

Over the base $B=V/\PGL_3$ and the unlabelled base of @def:coble-family-unpolarized the family is that of @lem:d2-unpolarised-family(3) and the local system is that of @lem:d2-local-system. The eleven classes are $\PGL_3$-equivariant global sections over $V$, so they descend to $B$ with this family.


The fibres are the surfaces $S_b=\Bl_{p_1,\dots,p_{10}}\PP^2$ for $b=(Z;p_1,\dots,p_{10})$, with $C_b$ the proper transform (@def:strict-transform) of $Z$; then $[C_b]=-2K_{S_b}$, $C_b^2=-4$, and the double cover of $S_b$ branched along $C_b$ is a K3 surface $X_b$ with covering involution $\iota_b$ (@lem:d2-unpolarised-family(1)).
The base $B$ names the ten nodes; the base $\bar B$ forgets their order (@not:d2-plane-sextic-base, @lem:d2-labelling-cover).
By @lem:d2-labelled-base-monodromy the group $\Gamma_\Co(B)$ of the presentation is also $\rho\qty{\pi_1(V,s)}$; it is a proper subgroup of the actual universal image by @thm:gamma-co-is-the-stack-monodromy. It is a subgroup of $\Orth(T_\Co)$ because $\bT$ is a local system of lattices with fibre $T_\Co$ and transport along a path (@def:path-connectedness) is an isometry (@prop:local-system-of-lattices-monodromy).
:::

::: {.lemma #lem:coble-family-base-change title="Base change changes the monodromy group by a subgroup"}

Let $p\colon B'\to B$ be a continuous map of arcwise connected, locally simply connected spaces, let $(\bL,\beta)$ be a local system of lattices (@def:local-system-of-lattices) on $B$, and let $s'\in B'$ with $p(s')=s$.
Then the monodromy group (@def:transport-and-monodromy) of $p^{-1}\bL$ is $\rho\qty{p_*\pi_1(B',s')}$, the image in $\Aut(\bL_s,\beta_s)$ of the subgroup $p_*\pi_1(B',s')$ of $\pi_1(B,s)$.
In particular it is contained in the monodromy group (@def:transport-and-monodromy) of $\bL$, and if $p$ is a covering of finite [degree]{.other-sense} then it has finite index (@def:index) in it.
:::

::: {.proof}

The pullback $p^{-1}\bL$ has stalk (@def:stalk) $\bL_{p(s')}$ at $s'$, and transport along a path (@def:path-connectedness) $\gamma$ in $B'$ is transport along $p\circ\gamma$ in $B$: both are computed on sections over the interval, and $p$ carries a trivializing open set of $\bL$ to an open set on which $p^{-1}\bL$ is trivial.
So the monodromy representation of $p^{-1}\bL$ is $\rho\circ p_*$ (@def:transport-and-monodromy).
The remaining statements are those of the image of a subgroup under a group morphism, and, for a covering of finite degree, of the finite index of $\pi_1(B',s')$ in $\pi_1(B,s)$.
:::

::: {.lemma #lem:d2-local-system title="The local system of lattices, and its monodromy group"}

Let $\mcx\to\mcs\to B$ be the family of @lem:d2-unpolarised-family(3).

1. $\bV\definedas R^2f_*\underline{\ZZ}_\mcx$ modulo torsion is a local system of lattices with the cup product (@prop:primitive-cohomology-vhs(1)), of rank $22$ and signature $(3,19)$.
2. The classes $\varepsilon_0$ of $\mcH$, and $\varepsilon_1,\dots,\varepsilon_{10}$ of $\mcE_1,\dots,\mcE_{10}$, are values of global sections of $\bV$, and their span $\bM$ is a local system of lattices with fibre $M=\generators{2}\oplus\generators{-2}^{\oplus10}\cong S_\Co$, primitive (@def:primitive-embedding) in $\bV$ and of signature $(1,10)$ (@prop:coble-is-the-ten-nodal-sextic-type).
3. $\bT\definedas\bM^{\perp\bV}$ is a local system of lattices with fibre $T_\Co=M^{\perp\lkt}\cong\generators{2}\oplus E(2)$ (@prop:coble-period-domain(2), [@DK13, (3.6)]), of rank $11$ and signature $(2,9)$.
4. On $\bar B$ the same construction gives a local system of lattices $\bT_{\bar B}$ with fibre $T_\Co$ and monodromy group $\Gamma_\Co(\bar B)$, and $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)$ because $\bT_{\bar B}|_B=\bT$; the classes $\varepsilon_i$ are permuted by the elements of $S_{10}$ and fixed by no other generator. Both images are contained in the actual universal image by pullback along the classifying maps.
:::

::: {.proof}

(1) is [@prop:primitive-cohomology-vhs(1)], the fibres being K3 surfaces by @lem:d2-unpolarised-family(1). (2) Each $\mcE_i$ is a relative divisor, so its class is a global section of $\bV$; so is $\mcH$. The fibre of the span is spanned by the classes $e_0,\dots,e_{10}$ of [@DK13, §3], which is $M$ there, primitive in $L_{\mathrm{K3}}$ and of signature $(1,10)$; primitivity is an open condition on the fibre, so the span is primitive throughout (@prop:coble-is-the-ten-nodal-sextic-type). (3) is the orthogonal complement of (2) in (1). (4) The map of quotient stacks $B\to\bar B$ is a principal $S_{10}$-bundle of stacks (@lem:d2-labelling-cover), so $\pi_1(B)$ is a normal subgroup of $\pi_1(\bar B)$ with quotient $S_{10}$ (@lem:d2-label-lift(2)), the pullback $\bT_{\bar B}|_B$ is $\bT$, and the monodromy group of $\bT$ is the image of $p_*\pi_1(B)$ in that of $\bT_{\bar B}$ (@lem:coble-family-base-change); hence $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)$. The action of a permutation of the labels on the classes $\varepsilon_i$ is the permutation of the corresponding sections, and $\PGL_3$ acts trivially on the cohomology classes of the fibre.
:::


::: {.remark #rmk:d2-presentation-cover-choice title="The choice of a lift of the projective local system"}

The symbols $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ refer to the families of @lem:d2-unpolarised-family with the resultant square root. Their projective images are computed in @thm:gamma-co-is-stable and @thm:gamma-co-sextic-group. On the effective bases the integral central sign remains @qst:gamma-co-sign-is-realised. The equation-marked base $\widehat V$ and the cover gerbe both realize the deck sign.
:::

::: {.lemma #lem:d2-labelled-base-monodromy title="The family and the local system over the base $B=V/\PGL_3$"}

The family and the local system of @lem:d2-unpolarised-family(3) and @lem:d2-local-system descend to the base $B$ of the principal bundle of @lem:d2-plane-sextic-freeness(3), and the monodromy group (@def:transport-and-monodromy) of $\bT$ over $B$ is $\rho\qty{\pi_1(B,s)}=\rho\qty{\pi_1(V,s)}$, the group $\Gamma_\Co(B)$ of the presentation $B$ (@def:gamma-co-groups(1)). It is distinct from $\Gamma_\Co=\Orth^+(T_\Co)$, the actual universal image of @thm:gamma-co-is-the-stack-monodromy. The group is a subgroup of $\Orth(T_\Co)$ and lies in $\Orth^+(T_\Co)$ (@lem:monodromy-is-spinor-positive).
:::

::: {.proof}

The family and $\bT$ are $\PGL_3$-equivariant (@lem:d2-unpolarised-family(3)), so they descend to the base $B$ of the principal bundle $V\to B$. A loop of $B$ lifts to a path (@def:path-connectedness) of $V$ by local triviality and compactness of $[0,1]$; the lift ends at $gs$ for some $g\in\PGL_3$, and since $\PGL_3$ is connected a path from $e$ to $g$ turns it into a loop of $V$ over the given loop. Hence $\pi_1(V,s)\to\pi_1(B,[s])$ is surjective. The monodromy group (@def:transport-and-monodromy) of the descended system on $B$ is $\rho\qty{\pi_1(B,[s])}$, and its pullback to $V$ is $\bT$, so it equals $\rho\qty{\pi_1(V,s)}=\Gamma_\Co(B)$, which is the labelled-base monodromy group. Transport is an isometry (@prop:local-system-of-lattices-monodromy), so $\Gamma_\Co(B)\leq\Orth(T_\Co)$, and the monodromy of a family over a connected base lies in the component of the orthogonal group that preserves the period (@lem:monodromy-is-spinor-positive).
:::

::: {.theorem #thm:quotient-stack-fundamental-group title="The fundamental group and the monodromy of the quotient stack of a connected group"}

Let $G$ be a path-connected Lie group (@def:group) acting smoothly on a connected manifold $V$, let $p\colon V\to[V/G]$ be the quotient stack, $s\in V$ and $[s]$ its image. Then:

1. $p_*\colon\pi_1(V,s)\to\pi_1([V/G],[s])$ is onto, and its kernel (@def:kernel-cokernel) is the image of $\pi_1(G,e)\to\pi_1(V,s)$ under $g\mapsto g\cdot s$. Hence $\pi_1([V/G],[s])$ is $\pi_1(V,s)$ modulo the image of $\pi_1(G,e)$.
2. For a local system of abelian groups $\bL$ on $[V/G]$ and a loop $\gamma$ of $V$ at $s$, the transport of $\bL$ along the loop $p\circ\gamma$ of $[V/G]$ is the transport of the pullback $p^*\bL$ along $\gamma$ (@def:transport-and-monodromy); hence the monodromy group of $\bL$ is that of $p^*\bL$.


:::

::: {.proof}

(2) Transport along a path is computed on sections over the interval (@def:transport-and-monodromy), and a section of $p^*\bL$ over an interval of $V$ is a section of $\bL$ over its image in $[V/G]$; so the transport of $p^*\bL$ along $\gamma$ and that of $\bL$ along $p\circ\gamma$ are the same isomorphism of stalks (@def:stalk). The monodromy groups are the images of the respective representations, and the second is the first by what was just said.

*The covering correspondence.* $V$ is a connected manifold, hence connected, locally path-connected and semilocally simply connected (@def:path-connectedness), so the connected coverings of $V$ correspond to the subgroups of $\pi_1(V,s)$ ([@Hat02, Theorem 1.38]), and a local system of sets on $[V/G]$ is a $G$-equivariant local system on $V$ (@thm:quotient-local-system-descent(1)). Let $W\to V$ be the connected covering belonging to $H\leq\pi_1(V,s)$. The action $G\times V\to V$ lifts to $G\times W\to W$ exactly when the map $G\times W\to V$, $(g,w)\mapsto g\cdot\pi(w)$, lifts to $W$; the product $G\times W$ is connected, and the lifting criterion for coverings [@Hat02, Proposition 1.33] says that a lift exists exactly when the image of $\pi_1(G\times W)$ in $\pi_1(V,s)$ lies in $H$. That image is generated by the images of the two factors, $K$ and $H$; so the action lifts exactly when $K\subseteq H$. The connected coverings of $[V/G]$ are therefore the subgroups of $\pi_1(V,s)$ that contain $K$, and not the subgroups normalised by $K$.

*The universal cover.* $\pi_1([V/G],[s])$ is defined by the loops of the stack ([@Noo05, Definition 17.5]); that it is the deck group of a universal covering is the Galois correspondence for coverings of a topological stack, [@Noo05, Theorem 18.19 and Corollary 18.20], the statement used at @thm:monodromy-exact-sequence. Its hypotheses are checked: $[V/G]$ is connected, $V$ being connected and $p$ onto, and it is locally path connected and semilocally $1$-connected in the sense of [@Noo05, Definition 18.2], the two conditions being local on the atlas, whose charts are the small contractible open sets of the manifold $V$. By [@Noo05, Corollary 18.20] the universal covering corresponds to the trivial subgroup of $\pi_1([V/G],[s])$; among the coverings just listed, the subgroups containing $K$, the one that is universal is $H=K$, every other one containing it. Its deck group is $\pi_1(V,s)/K$, by the centrality below, so $\pi_1([V/G],[s])=\pi_1(V,s)/K$, which is (1). *Check on the translation action.* For $G=S^1$ acting on $V=S^1$ by translations, the orbit map is onto $\pi_1$ and $K=\pi_1(V,s)$, so the dictionary lists only $H=\pi_1(V,s)$, with trivial deck group, and $\pi_1([V/S^1],[s])=1$, as it must be for the quotient of $G$ by its own translation action.

*$K$ is central.* Let $\gamma$ be a loop of $G$ at $e$ and $\alpha$ a loop of $V$ at $s$, and consider the map $S^1\times S^1\to V$, $(t,u)\mapsto\gamma(t)\cdot\alpha(u)$. Its restriction to the circle $u=0$ is the orbit loop $t\mapsto\gamma(t)\cdot s$, whose class is in $K$, and its restriction to $t=0$ is $\alpha$; the two commute (@def:commutative-diagram) in $\pi_1(V,s)$, because the two ways around the boundary of the square are homotopic through the map of the square. So every element of $K$ commutes with every loop of $V$, $K$ is central in $\pi_1(V,s)$, hence normal, and the quotient $\pi_1(V,s)/K$ of (1) is a group.
:::

::: {.lemma #lem:d2a-monodromy-of-the-stack title="The monodromy of the base $B=V/\PGL_3$ is the monodromy on $V$"}

Let $G$ be a path-connected Lie group acting smoothly on a connected manifold $V$, let $p\colon V\to[V/G]$ be the quotient stack, and let $\bL$ be a $G$-equivariant local system of lattices on $V$: a local system with isomorphisms (@def:isomorphism-of-objects) $\varphi_g(v)\colon\bL_v\to\bL_{gv}$ for $g\in G$ and $v\in V$, continuous in $(g,v)$, with $\varphi_e=\id$ and $\varphi_{gh}(v)=\varphi_g(hv)\circ\varphi_h(v)$. By @thm:quotient-local-system-descent(1), applied to the topological action groupoid, it descends to a local system $\bL_{[V/G]}$ on $[V/G]$ with its comparisons along the $2$-morphisms and their cocycle conditions, and whose pullback is $\bL$. Let $s\in V$ and identify $\bL_s$ with a lattice $T$.

1. The loops of $[V/G]$ at $[s]$ are the images of the loops of $V$ at $s$, by the surjectivity of $p_*$ (@thm:quotient-stack-fundamental-group(1)).
2. The monodromy group (@def:transport-and-monodromy) of $\bL_{[V/G]}$ on $[V/G]$ equals the image $\rho\qty{\pi_1(V,s)}\leq\Orth(T)$ of the monodromy representation of $\bL$ on $V$: transport along a loop of $[V/G]$ is transport of $\bL$ along a loop of $V$ (@thm:quotient-stack-fundamental-group(2)), and one of the two inclusions is the surjectivity of (1).
3. For $G=\PGL_3$ acting on $V$ as in @not:d2-plane-sextic-base and $\bL=\bT$ of @lem:d2-local-system, the equivariance of @lem:d2-unpolarised-family(3) gives $\Gamma_\Co(B)=\rho\qty{\pi_1(V,s)}$. The pullback of this chosen family to the $\mu_3$-gerbe $[V/\SL_3]\to B$ has the same image: the kernel acts trivially on its cohomology, and the connected-group calculation also applies to $\SL_3$. These are presentation images, strictly smaller than the universal $\Gamma_\Co$ by @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proof}

*Surjectivity and transport.* Clause 1 is @thm:quotient-stack-fundamental-group(1): $p_*$ is onto. Clause 2 is its part (2): transport of $\bL_{[V/G]}$ along the image of a loop $\gamma$ of $V$ is transport of $p^*\bL_{[V/G]}=\bL$ along $\gamma$, so every monodromy operator of $\bL_{[V/G]}$ is one of $\bL$, and conversely by the surjectivity of clause 1.

*The groups and the space.* $\SL_3(\CC)$ is path connected: it is generated by the elementary matrices $E_{ij}(\lambda)=\id+\lambda e_{ij}$ by Gaussian elimination, and $t\mapsto E_{ij}(t\lambda)$ joins the identity to each generator. Its quotient $\PGL_3(\CC)$ is therefore path connected too. The space $V$ is a connected complex manifold: its forgetful map to the smooth ten-$A_1$ sextic stratum is a covering, and $V$ is path connected (@lem:d2-incidence-connected; [@YZZ25, §2.1]). The family and its eleven classes are $\PGL_3$-equivariant by @lem:d2-unpolarised-family(3), so (2) applies to this effective quotient. Pullback along $\SL_3\to\PGL_3$ gives the same calculation on the non-effective quotient, with trivial central $\mu_3$-action. This proves (3).

*The choices.* A path from $s$ to $s'$ conjugates $\rho\qty{\pi_1(V,s)}$ to $\rho\qty{\pi_1(V,s')}$, and another isometry $\bL_s\iso T$ conjugates the subgroup in $\Orth(T)$; so the group is well defined up to conjugacy, and is a subgroup of $\Orth(T_\Co)$ once the isometry of @def:coble-family-unpolarized is fixed.
:::

::: {.lemma #lem:coble-family-labelled-monodromy title="The labelled family has monodromy in $\widetilde\Orth^+ (T_\Co)$"}

On base 3 of @def:coble-family-unpolarized, the base $B=V/\PGL_3$, the monodromy group (@def:transport-and-monodromy) of $\bT$, that is $\Gamma_\Co(B)=\rho\qty{\pi_1(B,s)}$ (@def:gamma-co-groups(1)), is contained in $\widetilde\Orth^+(T_\Co)$. The inclusion is strict in the universal group, by @thm:gamma-co-is-the-stack-monodromy and @thm:gamma-co-sextic-group(3).
:::

::: {.proof}

The eleven classes of @lem:d2-local-system(2) are values at $s$ of global sections of $\bV$, and $\bM$ is their span, primitive (@def:primitive-embedding) and nondegenerate (@def:polarization) of signature $(1,10)$ (@lem:d2-local-system(2), @prop:coble-is-the-ten-nodal-sextic-type).
So @cor:lattice-polarized-k3-monodromy applies: the restriction of the monodromy to $T_\Co=\bM^{\perp\bV}$ takes values in $\widetilde\Orth^+(T)$.
That group is $\Orth^+(T_\Co)\intersect\discriminantkernel{T_\Co}$, which is $\widetilde\Orth^+(T_\Co)$ (@def:gamma-co-groups, @prop:gamma-co-images(1)).
:::

::: {.lemma #lem:d2-label-lift title="A path from $s$ to every $S_{10}$-translate, and the fundamental-group sequence"}

Let $B=V/\PGL_3$ be a path connected complex analytic space on which $S_{10}$ acts (@not:d2-plane-sextic-base, @lem:d2-incidence-connected(3)), let $\bar B=[B/S_{10}]$ be the quotient stack, and let $s\in B$ map to $[s]\in\bar B$. Then:

1. For every $\sigma\in S_{10}$ there is a path (@def:path-connectedness) of $B$ from $s$ to $\sigma s$.
2. The assignment that sends an orbifold loop $(\sigma,\tilde\gamma)$ of $\bar B$ at $[s]$ to $\sigma^{-1}$ is a surjective homomorphism $\pi_1(\bar B,[s])\to S_{10}$ whose kernel is the image of $\pi_1(B,s)$; equivalently, the assignment to the pair of its group element $\sigma$ is a surjective anti-homomorphism for the product convention of @def:transport-and-monodromy. In particular
$$1\too\pi_1(B,s)\too\pi_1(\bar B,[s])\too S_{10}\too1$$
is exact.
:::

::: {.proof}

1. Since $B$ is path connected (@lem:d2-incidence-connected(3)), there is a path from $s$ to $\sigma s$.

2. An orbifold loop of $\bar B$ at $[s]$ is a pair $(\sigma,\tilde\gamma)$ with $\tilde\gamma$ a path of $B$ from $s$ to $\sigma s$ --- this is the pair representation of @lem:orbifold-monodromy-of-a-nonfree-quotient, giving a $G$-loop of the action groupoid in the sense of [@BH99, Definition III.G.3.6] --- and such a pair exists for every $\sigma$ by 1. The class of $(\sigma,\tilde\gamma)$ depends only on $\sigma$ and on the homotopy class of $\tilde\gamma$ rel endpoints. For two loops $(\sigma,\tilde\gamma)$ and $(\sigma',\tilde\delta)$, the composite with the convention of @def:transport-and-monodromy, in which the left loop is traversed after the right, lifts from $s$ by $\tilde\delta$ followed by the $\sigma'$-translate of $\tilde\gamma$, and ends at $\sigma'\sigma s$; so the group element of the composite is $\sigma'\sigma$, the assignment to the pair of its group element is an anti-homomorphism, and $(\sigma,\tilde\gamma)\mapsto\sigma^{-1}$ is a homomorphism. It is onto by 1. A loop in its kernel has $\sigma=e$, so it is a pair $(e,\tilde\gamma)$ with $\tilde\gamma$ a loop of $B$ at $s$: the kernel is the image of $\pi_1(B,s)$. A loop of $B$ that becomes null-homotopic in $\bar B$ is null-homotopic in $B$, because $B\to\bar B$ is the quotient by the finite group $S_{10}$ and a null-homotopy of the image lifts at the loop. So $\pi_1(B,s)\to\pi_1(\bar B,[s])$ is injective (@def:injective-map) with that image, and the sequence is exact.
:::

::: {.lemma #lem:d2-labelling-cover title="The labels are a principal $S_{10}$-bundle of stacks"}

Let $B=V/\PGL_3$ and $\bar B=[B/S_{10}]=[V/(\PGL_3\times S_{10})]$ be the effective presentation bases of @not:d2-plane-sextic-base. Then the quotient map $p\colon B\to\bar B$ is a principal $S_{10}$-bundle in the category of stacks: the morphism
$$S_{10}\times B\too B\times_{\bar B}B,\qquad (\sigma,b)\longmapsto (b,\sigma b)$$
is an equivalence, and $p$ is finite étale of [degree]{.other-sense} $10!=3\,628\,800$.
Consequently the fundamental-group sequence of @lem:d2-label-lift(2) applies. The induced map of coarse spaces $V/\PGL_3\to V/(\PGL_3\times S_{10})$ is not asserted to be a covering; no freeness of the $S_{10}$-action on $B$ is used. The quotient $[V/(\SL_3\times S_{10})]$ is a different stack: its map to $\bar B$ is the $\mu_3$-gerbe of @not:d2-plane-sextic-base.
:::

::: {.proof}

*The fibre product.* The two actions commute, so $[B/S_{10}]\cong[V/(\PGL_3\times S_{10})]$, and it suffices to prove the statement for the quotient map $X\to[X/H]$ of a stack $X$ by a finite group $H$. An object of $X\times_{[X/H]}X$ over a test space $T$ is a pair $(x,x')$ of objects of $X(T)$ together with an isomorphism of their images in $[X/H](T)$; such an isomorphism is an $H$-arrow; an $H$-equivariant automorphism of the trivial $H$-torsor is right multiplication by an $h\in H$, so the arrow determines $h$, and $x'\cong hx$. So the fibre product is $H\times X$ and the displayed morphism is an equivalence; $X\to[X/H]$ is then a torsor under $H$, hence finite étale of degree $\abs{H}$.

*The exact sequence.* The fibre product above proves that $B\to[B/S_{10}]$ is a representable finite étale $S_{10}$-torsor, hence a covering of analytic stacks. Its path- and homotopy-lifting properties are those of this stack covering, not of the coarse quotient map. Together with the path connectedness of $B$, they give the exact sequence of @lem:d2-label-lift(2). Surjectivity onto $S_{10}$ uses the paths from $s$ to $\sigma s$ constructed in its clause (1).

*The coarse spaces and the central gerbe.* A projectivity $g$ with $gZ=Z$ and $gp_i=p_{\sigma(i)}$ identifies $(Z;p_1,\dots,p_{10})$ with its $\sigma$-translate in $V$. Its image in $B$ is therefore fixed by $\sigma$, and the corresponding point of $[B/S_{10}]$ has isotropy. This does not affect the stack torsor statement. Finally, the kernel of $\SL_3\times S_{10}\to\PGL_3\times S_{10}$ is the central subgroup $\mu_3$, acting trivially on $V$. Lifts of a target torsor exist locally, and their automorphisms over the fixed target are exactly $\mu_3$; hence the induced map of quotient stacks is a $\mu_3$-gerbe. The coarse quotients agree because the orbits agree, but the quotient stacks retain different inertia.
:::

## The invariant lattice of a family of Coble covers

::: {.lemma #lem:coble-invariant-lattice-in-families title="Invariant-lattice transport on the presentation and cover stacks"}

Let $\qty{f\colon\mcs\to B,\ \pi\colon\mcx\to\mcs,\ \iota}$ be a family of Coble covers over a connected base, that is an object of the functor $\mcM_\Co$ of @def:coble-moduli-functor over $B$, with $B$ an arcwise connected and locally simply connected complex space, and put
$$
\bM_b \definedas H^2(\mcx_b,\ZZ)^{\iota_b} = \ker\qty(\iota_b^* - \id).
$$

1. $\bM$ is a local system of lattices (@def:local-system-of-lattices) of fibre $M=\generators{2}\oplus\generators{-2}^{\oplus10}$, of $2$-elementary type $(11,11,1)$, rank $11$ and signature $(1,10)$, primitive (@def:primitive-embedding) in $R^2(f\pi)_*\underline\ZZ_\mcx$. The pullback $\pi_b^*\colon H^2(\mcs_b,\ZZ)\to\bM_b$ is injective, is an isomorphism after $\tensor\QQ$, and satisfies $\pi_b^*\alpha\cdot\pi_b^*\beta=2(\alpha\cdot\beta)$; on the labelled family of @def:coble-family-unpolarized it is an isomorphism over $\ZZ$.
2. On the base $B=V/\PGL_3$ of @not:d2-plane-sextic-base the eleven classes $\varepsilon_0,\dots,\varepsilon_{10}$ of @lem:d2-local-system(2) are global sections of $\bM$ whose values span $\bM_b$ at every $b$; hence the transport along any path (@def:local-system-of-lattices) is the identity in that frame, $\bM$ is isomorphic to the constant system $\underline M$, and the eleven classes are a marking of $M$ in families. In particular the monodromy representation $\pi_1(B,s)\to\Aut(M)$ of $\bM$ is trivial. Since $\pi_1(B,s)$ is the kernel of $\pi_1(\bar B,[s])\to S_{10}$ (@lem:d2-label-lift(2)), that kernel acts trivially on $\bM$.
3. By @thm:quotient-local-system-descent, whose hypotheses hold for the finite group $S_{10}$ acting on the locally simply connected complex space $B$, $S_{10}$-equivariant local systems of lattices on $B$ are equivalent to local systems of lattices on $\bar B=[B/S_{10}]$, with pullback along $B\to\bar B$ inverse to descent, including the comparisons along $2$-morphisms and their cocycle conditions. On the plane-sextic quotient stack $\bar B$ the monodromy group of the descended system $\bM$ is exactly $S_{10}$, of order $10!=3\,628\,800$, acting by permutation of $\varepsilon_1,\dots,\varepsilon_{10}$ with $\varepsilon_0$ fixed; $\bM$ is there the constant $\underline M$ twisted by the finite étale $S_{10}$-torsor $p\colon B\to\bar B$ of @lem:d2-labelling-cover, and is not itself constant. This is a statement about $\bar B$ and not about $\mcM_\Co$: it sees neither the plane-model equivalences nor the automorphisms of a fibre.
4. On $\mcM_\Co$ the isotropy contributes, and at an unnodal member its contribution is infinite. An automorphism $g$ of $S_b$ fixes $K_{S_b}$, hence preserves the unique anti-bicanonical curve $C_b$, hence lifts to an automorphism $\tilde g$ of the cover commuting with $\iota_b$, unique up to $\iota_b$; and $\tilde g^*\pi_b^*=\pi_b^*g^*$. So in the frame $e_0=\pi^*H$, $e_i=\pi^*E_i$ the isotropy acts on $\bM_b$ by the action of $g^*$ on $\Pic(S_b)=\generators{H,E_1,\dots,E_{10}}$, read in the same coordinates. At an unnodal classical member, for the Bertini involution $\sigma_I$ of @lem:coble-automorphism-group-is-infinite(0)--(1), that is
$$
e_0\longmapsto 17e_0-6\tsum_{i\in I}e_i,\qquad e_i\longmapsto 6e_0-3e_i-2\tsum_{j\in I,\ j\neq i}e_j\ \ (i\in I),\qquad e_a, e_b\longmapsto e_a, e_b,
$$
and $\sigma_I^*\sigma_J^*$ has characteristic polynomial $(t-1)^7(t+1)^2(t^2-14t+1)$ and infinite order (@lem:coble-automorphism-group-is-infinite(2)). At an unnodal classical member the automorphism image contains $W_{10}(2)$ [@CD12, Theorem 3.5]. On the classical stack the monodromy of $\bM$ is generated by relabellings, plane-model arrows and isotropy (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions); its exact image is $W(E_{10})$ (@thm:coble-monodromy-on-m-classical). In particular $\bM$ is not constant.

An automorphism preserves the finite-index orthogonal inclusion $M_b\oplus T_{\Co,b}\subset H^2(X_b,\ZZ)$ and fixes the period two-plane in $T_{\Co,b}\otimes\RR$. Its image on $T_{\Co,b}$ is finite by @lem:period-stabiliser-finite. That lemma applies to the signature-$(2,9)$ lattice $T_\Co$; the invariant lattice $M$ has signature $(1,10)$ and can have infinite automorphism image. At the nodal objects of [@Kon21, Table 2] the automorphism image is finite (@rmk:coble-automorphisms-infinite(2)).


:::

::: {.proof}

(1) $\iota$ is an involution of the local system $R^2(f\pi)_*\underline\ZZ_\mcx$: the involution of each fibre, $\iota_b^2=\id_{\mcx_b}$ being a morphism of the family. A fixed sublattice of a free $\ZZ$-module under an involution is saturated (if $nx\in\ker(\iota^*-1)$ then $n(\iota^*-1)x=0$ and $\iota^*-1$ is a homomorphism of free modules, so $(\iota^*-1)x=0$), so $\bM$ is a primitive local subsystem, and it is a local system of lattices once its rank is constant and the restricted form is nondegenerate. For the fibre: $\iota_b$ has the single smooth rational curve $\pi_b^{-1}(C_b)$ as fixed locus, so $\chi(\Fix\iota_b)=2$ and Lefschetz gives $\trace(\iota_b^*\mid H^2)=0$, hence rank $11$ in each eigenspace; the $(+1)$-eigenspace is $\pi_b^*\Pic(\mcs_b)=S_\Co\cong M$ of type $(11,11,1)$ (@prop:coble-invariant-lattice), and that type is unique by @thm:two-elementary-classification, whose hypothesis that both signature entries be nonzero holds, the signature being $(1,10)$. Nondegeneracy: over $\QQ$ the two eigenspaces are orthogonal and the involution preserves the form, so each is nondegenerate, that of $\bM_b$ of signature $(1,10)$. For the pullback, $\pi_{b*}\pi_b^*=2\id$ gives injectivity, $\pi_b^*\pi_{b*}=\id+\iota_b^*$ gives $x=\tfrac12\pi_b^*\pi_{b*}x$ for $x$ fixed by $\iota_b^*$, and the projection formula gives $\pi_b^*\alpha\cdot\pi_b^*\beta=\deg(\pi_b)(\alpha\cdot\beta)=2(\alpha\cdot\beta)$; the integral statement on the labelled family is the basis computation of @prop:coble-invariant-lattice. (2) The sections are @lem:d2-local-system(2), and they descend from $V$ to $B$ because they are $\SL_3$-invariant (@rmk:d2a-family-over-the-bases); their values span the fibre by the same item. Transport along a path carries the value at one end of a section to its value at the other (@def:transport-and-monodromy), so in the frame they give every transport matrix is the identity; the monodromy representation is trivial, and a local system with trivial monodromy on a connected and locally simply connected base is constant [@Voi07, Corollary 3.10], as in @lem:sublocal-system-of-constant-sheaf. Since @lem:d2-label-lift(2) identifies $\pi_1(B,s)$ with the kernel of $\pi_1(\bar B,[s])\to S_{10}$, that kernel acts trivially on $\bM$. (3) @thm:quotient-local-system-descent supplies the descended system. By @lem:d2-labelling-cover the map $p\colon B\to\bar B$ is a principal $S_{10}$-bundle in the category of stacks and its pullback of $\bM$ is $\bM$, which (2) trivializes. An orbifold loop of $\bar B$ at $[s]$ is a pair $(\sigma,\tilde\gamma)$ with $\tilde\gamma$ a path of $B$ from $s$ to $\sigma s$, in the pair representation of @lem:orbifold-monodromy-of-a-nonfree-quotient used at @lem:d2-label-lift(2). The local system $\bM$ on $\bar B$ is the descent of the constant system $\underline M$ on $B$ with the $S_{10}$-equivariant structure of @lem:d2-unpolarised-family(3); let $\varphi_\sigma\in\Aut(M)$ be the action of $\sigma$ on the frame, so that $\sigma\mapsto\varphi_\sigma$ is the representation of the descent and $\varphi_\sigma(\varepsilon_i)=\varepsilon_{\sigma(i)}$, the inverse of the index convention $\mcE_i\mapsto\mcE_{\sigma^{-1}(i)}$ written there, which is an anti-homomorphism in $\sigma$ and so the inverse of the homomorphism of the descent. By @lem:orbifold-monodromy-of-a-nonfree-quotient(2) the transport along $(\sigma,\tilde\gamma)$ is $\varphi_\sigma^{-1}$, the permutation $\varepsilon_i\mapsto\varepsilon_{\sigma^{-1}(i)}$; for two loops $(\sigma,\tilde\gamma)$ and $(\tau,\tilde\delta)$ the group element of the composite is $\tau\sigma$ (@lem:d2-label-lift(2)) and $\varphi_{\tau\sigma}^{-1}=\varphi_\sigma^{-1}\varphi_\tau^{-1}$, so the transport is a homomorphism in the pair. The map $\pi_1(\bar B,[s])\to S_{10}$, $(\sigma,\tilde\gamma)\mapsto\sigma^{-1}$, is a surjective homomorphism (@lem:d2-label-lift(2)), so the monodromy group is exactly $S_{10}$, and $\sigma$ permutes $\varepsilon_1,\dots,\varepsilon_{10}$ while fixing $\varepsilon_0$ (@lem:d2-local-system(4)), so the system is not constant on $\bar B$. (4) The lifts: $g$ acts on $H^0(-2K)$ in one dimension, so $g^*C_b=C_b$ for the unique member $C_b$ of $\abs{-2K_{\mcs_b}}=\theset{C_b}$ (@def:coble-surface-family); the double cover is branched along $C_b$, so $g$ lifts, and two lifts differ by the deck transformation $\iota_b$. Then $\tilde g^*\pi_b^*=\pi_b^*g^*$ because both sides are the pullback of $g^*$ along $\pi_b$, and the displayed matrix is @lem:coble-automorphism-group-is-infinite(1) transported by $\pi_b^*$ into the frame $e_i=\pi_b^*E_i$, $e_0=\pi_b^*H$ of @prop:coble-invariant-lattice; the characteristic polynomial and the infinite order are @lem:coble-automorphism-group-is-infinite(2). That the system on $\mcM_\Co$, on which the isotropy acts, is the descent of the system of the family: an isomorphism of objects is an isomorphism of the covers commuting with the involutions, hence an isometry carrying $M_b$ to $M_{b'}$, as for $\bT$ (@prop:gamma-co-on-the-coble-stack). Hence the monodromy group on $\mcM_\Co$ contains $S_{10}$ by (3); independently of (3) it contains the Bertini image of $\Aut(S_b)$ by the computation above, and that image is not a permutation of the frame. Its image on $M$ is infinite, the product $\sigma_I^*\sigma_J^*$ computed above having infinite order, whereas on the anti-invariant lattice the image fixes the period $2$-plane $P\subset T_\Co\tensor\RR$ and so lies in $\Stab_{\Orth(T_\Co)}(P)$, finite by @lem:period-stabiliser-finite, whose hypotheses --- signature $(2,9)$ and $P$ positive definite --- hold for $T_\Co$ and fail for $M$ of signature $(1,10)$. So the group is not contained in $S_{10}$, and a constant system has trivial isotropy action, so $\bM$ is not constant on $\mcM_\Co$.
:::

::: {.lemma #lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer title="The group acting on the invariant lattice: the canonical class is fixed, and the stabilizer of its class bounds it on both sides"}

Let $M=\generators{e_0,\dots,e_{10}}$ be the invariant lattice $\pi^*\Pic(S_b)=\generators{2}\oplus\generators{-2}^{\oplus10}$ of @prop:coble-invariant-lattice, and
$$
K \definedas -3e_0+\tsum_{i=1}^{10}e_i = \pi^*K_{S_b},\qquad K^2=2\cdot 9-2\cdot 10=-2,
$$
the class $\pi^*K_{S_b}=-[\Fix\iota_b]$ of @lem:d2-unpolarised-family(1), the negative of the fixed curve, of square $-2$. Let $G\subseteq\Orth(M)$ be the image of the group generated by the relabellings of the ten classes (@lem:d2-local-system(2)), the plane-model equivalences (@prop:coble-plane-model-comparison(4)) and $\Aut(S_b)$, which contains $W_{10}(2)$ when $S_b$ is unnodal ([@CD12, Theorem 3.5], whose hypothesis is that, and @rmk:coble-automorphisms-infinite(1)).

1. **Every generator fixes $K$.** The relabellings permute $e_1,\dots,e_{10}$ and fix $e_0$, so they fix $K$. An automorphism of $S_b$ preserves $K_{S_b}$, hence $K$; on the Bertini generator this reads, from the display of @lem:coble-automorphism-group-is-infinite(1),
$$
-3\qty(17H-6\tsum_{i\in I}E_i)+\tsum_{i\in I}\qty(6H-3E_i-2\tsum_{j\in I,\ j\neq i}E_j)+E_a+E_b=-3H+\tsum_{i=1}^{10}E_i=K_{S_b}.
$$
Every plane-model equivalence fixes $K$, and by an argument that does not inspect any particular one. A plane presentation of $S_b$ is a blowup presentation $S_b\cong\Bl_{p_1,\dots,p_{10}}\PP^2$, contributing the frame $H,E_1,\dots,E_{10}$ of $\Pic(S_b)$ of Gram matrix $\diag(1,-1,\dots,-1)$; two presentations give two frames of one lattice, and the plane-model equivalence between them is the change of basis carrying one frame to the other (@prop:coble-plane-model-comparison(4)). The canonical class is intrinsic to $S_b$, and in *each* frame the blowup formula gives it by the same combination,
$$
K_{S_b}=-3H+\tsum_{i=1}^{10}E_i=-3H'+\tsum_{i=1}^{10}E'_i,
$$
so the change of basis carries $K_{S_b}$ to itself, and hence carries $K=\pi^*K_{S_b}$ to itself in $M$. The quadratic Cremona involution of three nodes is the instance where the second frame is written out at @prop:coble-plane-model-comparison(3), and there the same identity reads
$$
-3\qty(2H-E_1-E_2-E_3)+(H-E_2-E_3)+(H-E_1-E_3)+(H-E_1-E_2)+\tsum_{i=4}^{10}E_i=-3H+\tsum_{i=1}^{10}E_i=K_{S_b}.
$$
2. **Upper bound.** Hence $G\subseteq\Stab_{\Orth(M)}(K)$. This is a proper subgroup of $\Orth(M)$, and of the stabilizer of the orientation class: the reflection $s_{e_1}\in\Orth(M)$ in the $(-2)$-class $e_1$ has $s_{e_1}(K)=K-2e_1\neq K$, since $K\cdot e_1=-2$ and $s_{e_1}(x)=x-2(x\cdot e_1)e_1/(e_1\cdot e_1)=x+(x\cdot e_1)e_1$, while it fixes $e_1^{\perp}\supseteq\RR e_0$, the positive line of the signature $(1,10)$ form, pointwise. So neither $\Orth(M)$ nor the subgroup fixing the orientation class is $G$: the image lies in the stabilizer of the $(-2)$-class $K$, a proper subgroup of both.
3. **Lower bound.** Let $S_b$ be unnodal and classical. Then $G$ contains the $45$ Bertini involutions of @prop:coble-plane-model-comparison(2), which are automorphisms of $S_b$ (@lem:coble-automorphism-group-is-infinite(0)), hence $G$ contains $\Aut(S_b)$'s subgroup $W_{10}(2)$, which by its definition is the subgroup of $W_{10}$ whose elements satisfy $w(v)-v\in 2K^{\perp}$ for every $v$ (@rmk:coble-automorphisms-infinite), so they fix $K$ and act trivially on $K^{\perp}/2K^{\perp}$, hence act trivially on $M/2M$. And $G$ is not contained in that subgroup: a transposition $\sigma$ of two of the ten labels sends the class of $\tfrac12e_1$ to that of $\tfrac12e_2$, and these differ because $e_2-e_1\notin 2M$, its $e_1$-coordinate being $1$. So the image is neither the stabilizer of $K$ alone nor a subgroup of the $2$-congruence kernel.
4. Restriction identifies $\Stab_{\Orth(M)}(K)$ with $\Orth(K^{\perp M})\cong\Orth(E_{10})$. The group $G$ is its positive subgroup $W(E_{10})$, of index two, by @lem:coble-image-on-m-is-the-weyl-group.
:::

::: {.proof}

(1) is the three computations displayed in the statement: for the relabellings because $K=-3e_0+\sum e_i$ is symmetric in the $e_i$; for the automorphisms because $K_S$ is the canonical class, with the Bertini check carried out coordinatewise in $\Pic(S_b)=\generators{H,E_1,\dots,E_{10}}$ of squares $(1,-1,\dots,-1)$, where the eight summands contribute $6\cdot 8=48$ to the coefficient of $H$, $18-3-2\cdot 7=1$ to each of the eight $E_i$ with $i\in I$, and the two fixed classes stay; for the plane-model equivalences by the change of frame displayed in the statement: both frames are blowup frames of one surface, the canonical class is intrinsic, and the blowup formula expresses it by the same combination in each, so the change of basis fixes it; the displayed quadratic Cremona identity is the instance computed in the coordinates of @prop:coble-plane-model-comparison(3), where the second frame is $A,H-E_2-E_3,H-E_1-E_3,H-E_1-E_2,E_4,\dots,E_{10}$. (2) $s_{e_1}$ is the reflection in the $(-2)$-class $e_1$, the integral isometry $s_{e_1}(x)=x+(x\cdot e_1)e_1$ of $M$, with $s_{e_1}^2=\id$. It fixes $e_1^{\perp}$ pointwise, and $e_1^{\perp}$ contains $\RR e_0$ because $e_0\cdot e_1=0$ and $\RR e_0$ is the positive line of the form $\diag(2,-2,\dots,-2)$; it moves $K$ by the computation above. So the stabilizer of $K$ is strictly smaller than $\Orth(M)$ and than the subgroup fixing the positive line. (3) The definition of $W_{10}(2)$ quoted in @rmk:coble-automorphisms-infinite reads $W_{10}(2)=\theset{w\in W_{10}\st w(v)-v\in 2E_{10}\ \text{for all } v\in\Pic(X)}$, which is the subgroup acting trivially on $K^{\perp}/2K^{\perp}$, with $E_{10}=K^{\perp}$; the action on $M/2M$ is then trivial as well, $K$ being fixed; and $e_2-e_1\notin 2M$ because its coordinate on $e_1$ is $1$, which is odd. (4) An isometry of $M$ fixing $K$ is determined by its restriction to $K^{\perp}$ because $K$ is primitive, and $K^{\perp}$ has rank $10$ and signature $(1,9)$ since $M$ has signature $(1,10)$ and $K^2<0$.
:::

::: {.lemma #lem:coble-image-on-m-is-the-weyl-group title="The image of the relabellings, the plane-model equivalences and $\Aut(S_b)$ on $M$ is $W(E_{10})$, and the stabilizer exceeds it by the sign"}

Let $M=\generators{e_0,\dots,e_{10}}=\pi^*\Pic(S_b)=\generators{2}\oplus\generators{-2}^{\oplus10}$ (@prop:coble-invariant-lattice) and $K=\pi^*K_{S_b}=-[\Fix\iota_b]$, of square $-2$, as in @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer, and let $G\subseteq\Orth(M)$ be the image of the group generated by the relabellings of the ten classes, the plane-model equivalences and $\Aut(S_b)$, which contains $W_{10}(2)$ (@rmk:coble-automorphisms-infinite; [@CD12, Thm. 3.5] gives the containment, for unnodal members). Then
$$
G=W(E_{10})=\Orth^+\qty(K^{\perp M})\subseteq\Orth\qty(K^{\perp M})\cong\Orth(E_{10}),\qquad \qty[\Stab_{\Orth(M)}(K):G]\le2,
$$
with equality when the restriction $\Stab_{\Orth(M)}(K)\to\Orth(K^{\perp M})$ is onto.

1. *The ten classes are the simple system of $E_{10}$.* Put $\delta_i\definedas\pi^*(E_i-E_{i+1})$ for $i=1,\dots,9$ and $\delta_c\definedas\pi^*(H-E_1-E_2-E_3)$. Each lies in $K^{\perp M}$, because $K_{S_b}\cdot(E_i-E_{i+1})=-1+1=0$ and $K_{S_b}\cdot(H-E_1-E_2-E_3)=-3+3=0$, and each has square $2\cdot(-2)=-4$; the only nonzero pairings are
$$
\delta_i\cdot\delta_{i+1}=2\quad(1\le i\le8),\qquad \delta_c\cdot\delta_3=2 .
$$
So the rescaled Gram matrix $\tfrac12\qty(\delta\cdot\delta)$ is $-2I+\operatorname{Adj}(T_{2,3,7})$: a chain of nine with the tenth class joined to the third vertex, which is the diagram of $E_{10}$ (@not:coxeter-polytope-faces, @def:reflection-group).
2. *Their reflections lie in $G$.* For a class of square $-4$ the reflection is $s_\delta(x)=x-\tfrac{2(x\cdot\delta)}{(\delta\cdot\delta)}\delta=x+\tfrac12(x\cdot\delta)\delta$, integral on $M$ because every $x\cdot\delta_i$ is even. The reflection in $\delta_i$ is the transposition of the labels $i,i+1$: $s_{\delta_i}(e_i)=e_{i+1}$, $s_{\delta_i}(e_{i+1})=e_i$, $e_0$ fixed. The reflection in $\delta_c$ is realized at one general plane presentation by the quadratic Cremona involution of @lem:cremona-second-plane-model-general, because in the coordinates of $\Pic(S_b)$ one has $s(H-E_1-E_2-E_3)(H)=H+(H-E_1-E_2-E_3)=2H-E_1-E_2-E_3$ and $s(H-E_1-E_2-E_3)(E_i)=E_i+(E_i\cdot(H-E_1-E_2-E_3))(H-E_1-E_2-E_3)=H-E_j-E_k$ for $i\in\theset{1,2,3}$, with $E_4,\dots,E_{10}$ fixed, which is the frame change displayed at @prop:coble-plane-model-comparison(3). The reflections in the simple system generate the reflection group (@def:reflection-group), so $W(E_{10})\subseteq G$. No arbitrary-point Cremona assertion is needed: $G$ is generated with the arrows at all points of $B$.
3. *The upper bound is the orthochronous part; the sign is outside.* By @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer, $G\subseteq\Stab_{\Orth(M)}(K)$, and restriction injects that stabilizer into $\Orth(K^{\perp M})\cong\Orth(E_{10})$. The isometry group of $E_{10}$ is $\set{\pm1}\times W(E_{10})$ with $W(E_{10})=\Orth^+(E_{10})$ [@Dol07, (5.12)]. Every generator of $G$ maps the positive cone of $M$ to itself, which is what orthochrony means here. The relabelling $\sigma$ fixes $e_0$, and $e_0^2=2>0$, so it fixes an interior point of the positive cone and therefore permutes its two sheets trivially. A plane-model change is a birational map between plane models of one smooth projective surface, so it pulls a nef and big class back to a nef and big class (@prop:coble-plane-model-comparison(3), where the substitute line class $A=2H-E_1-E_2-E_3$ of the quadratic Cremona is nef and big like $H$); carried to $M$ by $\pi^*$ and halved, that class has positive square, so the induced isometry of $M$ again fixes an interior point of the positive cone. An automorphism of $X_b$ preserves the Kähler cone, which lies in the positive cone, so it too maps the positive cone to itself. Hence every element of $G$ is orthochronous, so $G\subseteq\Orth^+(E_{10})=W(E_{10})$, and with (2) that is the equality. The other sign element $-\id_{K^{\perp M}}$ negates the positive line of $K^{\perp M}\tensor\RR$, so it is not orthochronous and lies outside $G$; $-\id_M$ does not fix $K$.
:::

::: {.proof}

(1) The squares are $2\qty(E_i-E_{i+1})^2=2\cdot(-2)$ and $2\qty(H-\tsum_{1}^{3}E_i)^2=2(1-3)$, the factor $2$ being the degree of $\pi$. For the pairings, $\delta_i\cdot\delta_{i+1}=2\qty((E_i-E_{i+1})\cdot(E_{i+1}-E_{i+2}))=2\cdot1$, and $\delta_i\cdot\delta_j=0$ for $j\neq i\pm1$; and $(H-E_1-E_2-E_3)\cdot(E_i-E_{i+1})$ is $1$ for $i=3$ and $0$ for every other $i$, since $H$ is orthogonal to the $E$'s and exactly one of $E_i,E_{i+1}$ meets exactly one of $E_1,E_2,E_3$. (2) The reflection formula is the standard reflection computation, and $\tfrac12(x\cdot\delta)$ is an integer because $M$ is even: in the frame $e_0,\dots,e_{10}$ where the form is $\diag(2,-2,\dots,-2)$ every $x\cdot y$ is even, $x\cdot\delta_i=-2(x_{i+1}-x_i)$ and $x\cdot\delta_c=2(x_0+x_1+x_2+x_3)$; the displayed values on a basis determine a reflection. The last clause is @def:reflection-group. (3) Injectivity is because $K$ is primitive (@def:primitive-embedding) in $M$; $\set{\pm1}\times W(E_{10})$ is the input (I); for the relabelling, $e_0^2=2$ makes $e_0$ an interior point of the positive cone, and an isometry of a lattice of signature $(1,n)$ fixing an interior point of the positive cone preserves that cone; for the plane-model change, its image on $M$ is the reflection $s_{\delta_c}$ of (2), which fixes $\delta_c^{\perp}$ pointwise, and $\delta_c^{\perp}$ has signature $(1,9)$ because $\delta_c^2=-4<0$, so it contains a class of positive square fixed by $s_{\delta_c}$, and the same argument applies; geometrically that class is the one carried from a nef and big class, which a birational map of smooth surfaces preserves, as displayed at @prop:coble-plane-model-comparison(3); and an automorphism of $X_b$ is a Hodge isometry preserving the Kähler cone, which lies in the positive cone, so it is orthochronous on $M$.
:::

## The fundamental groupoid of a topological stack with a chart

::: {.notation #not:paths-of-a-groupoid-quotient title="The fundamental groupoid of a topological stack with a chart" defines="$\Pi_1(\mcY)$; p-alpha|$[p\alpha]$; rho|$[\rho]$"}

Let $\mcY$ be a topological stack [@Noo05, Definition 13.8] for a class of local fibrations under which the inclusions of finite CW complexes are local trivial cofibrations [@Noo05, §17, first paragraph], let $p\colon X\to\mcY$ be a chart by a topological space $X$ [@Noo05, Definition 7.1], and let
$$s,t\colon R\definedas X\times_{\mcY}X\rightrightarrows X$$
be its groupoid, so that $\mcY\cong[X/R]$ [@Noo05, Proposition 3.4].
By the definition of the $2$-fibre product, a point $\rho$ of $R$ is an identification $\rho\colon p(s(\rho))\rightsquigarrow p(t(\rho))$ of points of $\mcY$, and a map $h\colon W\to R$ from a space is an identification $p\circ s\circ h\Rightarrow p\circ t\circ h$.

A path of $\mcY$ from a point $y$ to a point $y'$ is a triple $(\gamma,\epsilon_0,\epsilon_1)$ of a map $\gamma\colon[0,1]\to\mcY$ and identifications $\epsilon_0\colon y\rightsquigarrow\gamma(0)$ and $\epsilon_1\colon\gamma(1)\rightsquigarrow y'$ [@Noo05, Definition 17.2].
@{term:not:paths-of-a-groupoid-quotient} is the fundamental groupoid of $\mcY$ [@Noo05, Definition 17.2]: its objects are the points of $\mcY$, and its morphisms $y\to y'$ are the paths from $y$ to $y'$ modulo homotopy relative to the endpoints, that is, homotopy of maps of pairs $([0,1],\theset{0,1})\to(\mcY,y\sqcup y')$ [@Noo05, Definition 17.2].
The composite of $(\gamma,\epsilon_0,\epsilon_1)\colon y\to y'$ and $(\gamma',\epsilon_0',\epsilon_1')\colon y'\to y''$ is $(\gamma\vee_\varphi\gamma',\epsilon_0,\epsilon_1')$, the gluing of $\gamma$ and $\gamma'$ along $\varphi=\epsilon_0'\circ\epsilon_1\colon\gamma(1)\rightsquigarrow\gamma'(0)$ [@Noo05, Proposition 16.1], reparametrized to $[0,1]$.
The group $\pi_1(\mcY,y)$ of [@Noo05, Definition 17.5] is $\Pi_1(\mcY)(y,y)$, a pointed map from the circle being a path from $y$ to $y$ by the same gluing, and the groupoid axioms are verified as the group axioms are verified there.
Products in $\Pi_1(\mcY)$ are written in the order of traversal.
For a path $\alpha$ of $X$ from $a$ to $b$ and a point $\rho$ of $R$, put
$$[p\alpha]\definedas[(p\circ\alpha,\id,\id)]\in\Pi_1(\mcY)\qty(p(a),p(b)),\qquad [\rho]\definedas[(\mathrm{const}_{p(s(\rho))},\id,\rho)]\in\Pi_1(\mcY)\qty(p(s(\rho)),p(t(\rho))),$$
the second being the constant path with the identification $\rho$ at its end [@Noo05, Remark 17.3].
:::

::: {.definition #def:g-path title="$G$-path of an étale groupoid" defines="$G$-path; w|$[w]$"}

In the notation of @not:paths-of-a-groupoid-quotient, a @{term:def:g-path} of $R\rightrightarrows X$ from $a\in X$ to $b\in X$ is a sequence [@BH99, Definition III.G.3.1]
$$w=(\alpha_0,\rho_1,\alpha_1,\dots,\rho_n,\alpha_n),\qquad n\geq0,$$
of paths $\alpha_i\colon[0,1]\to X$ and points $\rho_i\in R$ with
$$\alpha_0(0)=a,\qquad s(\rho_i)=\alpha_{i-1}(1),\qquad t(\rho_i)=\alpha_i(0),\qquad\alpha_n(1)=b$$
[@Col09, §3.1, where the sequence is written $(g_0,\alpha_1,g_1,\dots,\alpha_n,g_n)$ with an arrow at each end; the two forms differ by constant paths and identity arrows].
Its class is
$$[w]\definedas[p\alpha_0]\,[\rho_1]\,[p\alpha_1]\cdots[\rho_n]\,[p\alpha_n]\in\Pi_1(\mcY)\qty(p(a),p(b)).$$
A $G$-path from $x$ to $x$ is a $G$-loop at $x$ [@BH99, Definition III.G.3.6].
The fundamental groupoid of a Lie groupoid is the groupoid of homotopy classes of $G$-paths [@Col09, Definitions 3.2 and 3.3].
:::

::: {.lemma #lem:g-paths-exhaust-the-fundamental-groupoid title="Every path of $[X/R]$ is represented by a $G$-path, and $\pi_1([X/R])$ is generated by the loops of $X$ and the arrows of $R$"}

In the notation of @not:paths-of-a-groupoid-quotient and @def:g-path:

1. For $a,b\in X$, every element of $\Pi_1(\mcY)\qty(p(a),p(b))$ is the class $[w]$ of a $G$-path $w$ from $a$ to $b$.
   Explicitly, let $(\gamma,\epsilon_0,\epsilon_1)$ be a path from $p(a)$ to $p(b)$, and let $0=t_0<t_1<\dots<t_m=1$, $\beta_j\colon[t_{j-1},t_j]\to X$ and $\theta_j\colon p\circ\beta_j\Rightarrow\gamma|_{[t_{j-1},t_j]}$ be a subdivision with lifts of $\gamma$ on its intervals. Then
   $$[(\gamma,\epsilon_0,\epsilon_1)]=[\rho_0]\,[p\beta_1]\,[\rho_1]\,[p\beta_2]\cdots[p\beta_m]\,[\rho_m],$$
   $$\rho_0=\theta_1(t_0)^{-1}\circ\epsilon_0,\qquad\rho_j=\theta_{j+1}(t_j)^{-1}\circ\theta_j(t_j)\quad(0<j<m),\qquad\rho_m=\epsilon_1\circ\theta_m(t_m),$$
   where $\rho_0$ is an arrow from $a$ to $\beta_1(t_0)$, $\rho_j$ an arrow from $\beta_j(t_j)$ to $\beta_{j+1}(t_j)$, and $\rho_m$ an arrow from $\beta_m(t_m)$ to $b$. Such a subdivision with lifts exists for every path.
2. Let $X$ be path connected, fix $x\in X$, and for every $z\in X$ fix a path $c_z$ of $X$ from $x$ to $z$, with $c_x$ constant. For a path $\alpha$ of $X$ from $a$ to $b$ and a point $\rho$ of $R$ put
   $$\ell_\alpha\definedas[pc_a]\,[p\alpha]\,[pc_b]^{-1}=p_*\qty[c_a\alpha c_b^{-1}]\in p_*\pi_1(X,x),\qquad\lambda_\rho\definedas[pc_{s(\rho)}]\,[\rho]\,[pc_{t(\rho)}]^{-1}\in\pi_1(\mcY,p(x)).$$
   Then every $G$-loop $w=(\alpha_0,\rho_1,\alpha_1,\dots,\rho_n,\alpha_n)$ at $x$ has
   $$[w]=\ell_{\alpha_0}\,\lambda_{\rho_1}\,\ell_{\alpha_1}\cdots\lambda_{\rho_n}\,\ell_{\alpha_n},$$
   and $\pi_1(\mcY,p(x))$ is generated by the subgroup $p_*\pi_1(X,x)$ and the elements $\lambda_\rho$, $\rho\in R$. For $\rho$ with $s(\rho)=t(\rho)=z$, an element of the isotropy group of $p(z)$, the element $\lambda_\rho=[pc_z]\,[\rho]\,[pc_z]^{-1}$ is the conjugate by $[pc_z]$ of the inertial loop $\omega_{p(z)}(\rho)$ of [@Noo05, §17]; the isotropy groups enter the generation through these $\lambda_\rho$.
3. If $h\colon[0,1]\to R$ is a path from $\rho$ to $\rho'$, then
   $$[\rho]=[p(s\circ h)]\,[\rho']\,[p(t\circ h)]^{-1},\qquad\lambda_\rho=\ell_{s\circ h}\,\lambda_{\rho'}\,\ell_{t\circ h}^{-1},$$
   so in (2) one point $\rho$ from each path component of $R$ suffices.
:::

::: {.proof}

*The rules for paths.* Let $(\gamma,\epsilon_0,\epsilon_1)$ be a path from $y$ to $y'$.

(a) For an identification $\Theta\colon\gamma\Rightarrow\gamma'$ of maps $[0,1]\to\mcY$,
$$[(\gamma,\epsilon_0,\epsilon_1)]=[(\gamma',\ \Theta(0)\circ\epsilon_0,\ \epsilon_1\circ\Theta(1)^{-1})]:$$
$\Theta$ is an identification of the two as maps of pairs [@Noo05, Definition 17.1], and an identification is a homotopy [@Noo05, Remark 17.3].

(b) For a continuous $r\colon[0,1]\to[0,1]$ with $r(0)=0$ and $r(1)=1$, $[(\gamma\circ r,\epsilon_0,\epsilon_1)]=[(\gamma,\epsilon_0,\epsilon_1)]$, by the homotopy $\gamma\circ K$ with $K(u,t)=(1-u)r(t)+ut$, which is constant on $u\mapsto(u,0)$ and on $u\mapsto(u,1)$.

(c) A point of an interval is the inclusion of a finite CW complex in another, hence a local trivial cofibration. So gluing data $(\gamma,\gamma',\varphi\colon\gamma(1)\rightsquigarrow\gamma'(0))$ have a glued map $\gamma\vee_\varphi\gamma'$, unique up to a unique identification; and identifications $\Theta\colon\gamma\Rightarrow\delta$, $\Theta'\colon\gamma'\Rightarrow\delta'$ with $\psi\circ\Theta(1)=\Theta'(0)\circ\varphi$ glue to one identification $\gamma\vee_\varphi\gamma'\Rightarrow\delta\vee_\psi\delta'$ restricting to $\Theta$ and $\Theta'$ [@Noo05, Theorem 16.2: the restriction functor to gluing data is an equivalence].

(d) For identifications $\varphi\colon y\rightsquigarrow y'$ and $\varphi'\colon y'\rightsquigarrow y''$ put $[\varphi]\definedas[(\mathrm{const}_y,\id,\varphi)]$. Then $[\varphi]\,[\varphi']=[\varphi'\circ\varphi]$, so $[\id]$ is an identity and $[\varphi^{-1}]=[\varphi]^{-1}$. Indeed the left side is the class of $(\mathrm{const}_y\vee_\varphi\mathrm{const}_{y'},\id,\varphi')$; the pair $(\id,\varphi^{-1})$ is an isomorphism from the gluing data $(\mathrm{const}_y,\mathrm{const}_{y'},\varphi)$ to $(\mathrm{const}_y,\mathrm{const}_y,\id)$, whose glued map is $\mathrm{const}_y$; so (c) gives $\Theta\colon\mathrm{const}_y\vee_\varphi\mathrm{const}_{y'}\Rightarrow\mathrm{const}_y$ with $\Theta$ the identity at the start and $\varphi^{-1}$ at the end, and (a) gives the class of $(\mathrm{const}_y,\id,\varphi'\circ\varphi)$.

(e) $[(\gamma,\epsilon_0,\epsilon_1)]=[\epsilon_0]\,[(\gamma,\id,\id)]\,[\epsilon_1]$. The right side is the class of $(\mathrm{const}_y\vee_{\epsilon_0}\gamma\vee_{\id}\mathrm{const}_{\gamma(1)},\id,\epsilon_1)$. The triple $(\epsilon_0,\id,\id)$ is an isomorphism from its gluing data to the data $(\mathrm{const}_{\gamma(0)},\gamma,\mathrm{const}_{\gamma(1)};\id,\id)$, whose glued map is $\gamma\circ c$ for the map $c\colon[0,3]\to[0,1]$ that is $0$ on $[0,1]$, $t-1$ on $[1,2]$ and $1$ on $[2,3]$. So (c) gives an identification of the glued map with $\gamma\circ c$ that is $\epsilon_0$ at the start and the identity at the end; (a) turns the right side into the class of $(\gamma\circ c,\epsilon_0,\epsilon_1)$, and (b) into that of $(\gamma,\epsilon_0,\epsilon_1)$.

(f) For $0<t<1$, $[(\gamma,\id,\id)]=[(\gamma|_{[0,t]},\id,\id)]\,[(\gamma|_{[t,1]},\id,\id)]$: the map $\gamma$ is the glued map of its two restrictions along the identity, by the uniqueness in (c), and (b) removes the reparametrization.

*(1).* The chart $p$ is an epimorphism [@Noo05, Definitions 7.1 and 3.1]: there are an open cover $\theset{U_i}$ of $[0,1]$, maps $a_i\colon U_i\to X$ and identifications $p\circ a_i\Rightarrow\gamma|_{U_i}$. By the Lebesgue number lemma there is a subdivision $0=t_0<\dots<t_m=1$ with each $[t_{j-1},t_j]$ inside one $U_{i(j)}$, and the restrictions of $a_{i(j)}$ and of its identification are $\beta_j$ and $\theta_j$; this is the existence statement. Now let a subdivision with lifts be given and write $\gamma_j\definedas\gamma|_{[t_{j-1},t_j]}$. By (a) for $\theta_j$, then (e) and (d),
$$[p\beta_j]=[(\gamma_j,\ \theta_j(t_{j-1}),\ \theta_j(t_j)^{-1})]=[\theta_j(t_{j-1})]\,[(\gamma_j,\id,\id)]\,[\theta_j(t_j)]^{-1}.$$
By (e), then (f), then this equation solved for $[(\gamma_j,\id,\id)]$,
$$[(\gamma,\epsilon_0,\epsilon_1)]=[\epsilon_0]\,\prod_{j=1}^m[(\gamma_j,\id,\id)]\,[\epsilon_1]
=[\epsilon_0]\,[\theta_1(t_0)]^{-1}\,[p\beta_1]\,[\theta_1(t_1)]\,[\theta_2(t_1)]^{-1}\,[p\beta_2]\cdots[p\beta_m]\,[\theta_m(t_m)]\,[\epsilon_1],$$
and (d) collects each product of two identification classes into one: $[\epsilon_0]\,[\theta_1(t_0)]^{-1}=[\rho_0]$, $[\theta_j(t_j)]\,[\theta_{j+1}(t_j)]^{-1}=[\rho_j]$ and $[\theta_m(t_m)]\,[\epsilon_1]=[\rho_m]$. Each $\rho_j$ is an identification between the images under $p$ of two points of $X$, that is a point of $R$ with the stated source and target (@not:paths-of-a-groupoid-quotient). The right side is the class of the $G$-path $(\mathrm{const}_a,\rho_0,\beta_1,\rho_1,\dots,\beta_m,\rho_m,\mathrm{const}_b)$, with each $\beta_j$ reparametrized to $[0,1]$ by (b), since the class of a constant path of $X$ is an identity.

*(2).* The equality $\ell_\alpha=p_*[c_a\alpha c_b^{-1}]$ holds because $\alpha\mapsto[p\alpha]$ is compatible with composition and with homotopy of paths of $X$. In the product $\ell_{\alpha_0}\lambda_{\rho_1}\ell_{\alpha_1}\cdots\lambda_{\rho_n}\ell_{\alpha_n}$ the factor $[pc_{\alpha_{i-1}(1)}]^{-1}$ that ends $\ell_{\alpha_{i-1}}$ cancels the factor $[pc_{s(\rho_i)}]$ that begins $\lambda_{\rho_i}$, the factor $[pc_{t(\rho_i)}]^{-1}$ that ends $\lambda_{\rho_i}$ cancels the factor $[pc_{\alpha_i(0)}]$ that begins $\ell_{\alpha_i}$, and the two outer factors are classes of the constant path $c_x$; what remains is $[p\alpha_0]\,[\rho_1]\,[p\alpha_1]\cdots[\rho_n]\,[p\alpha_n]=[w]$, every $[\rho_i]$ being kept inside its $\lambda_{\rho_i}$. By (1) every element of $\pi_1(\mcY,p(x))=\Pi_1(\mcY)(p(x),p(x))$ is such a $[w]$, hence a product of elements of $p_*\pi_1(X,x)$ and elements $\lambda_\rho$. For $s(\rho)=t(\rho)=z$ the class $[\rho]$ is the class of the constant path at $p(z)$ with the identification $\rho$, which is $\omega_{p(z)}(\rho)$.

*(3).* The map $h$ is an identification $\eta\colon p\circ s\circ h\Rightarrow p\circ t\circ h$ with $\eta(0)=\rho$ and $\eta(1)=\rho'$ (@not:paths-of-a-groupoid-quotient). By (a), then (e) and (d),
$$[p(s\circ h)]=[(p\circ t\circ h,\ \rho,\ \rho'^{-1})]=[\rho]\,[p(t\circ h)]\,[\rho']^{-1},$$
which is the first equation; the second follows by multiplying on the left by $[pc_{s(\rho)}]$ and on the right by $[pc_{t(\rho)}]^{-1}$ and inserting $[pc_{s(\rho')}]^{-1}[pc_{s(\rho')}]$ and $[pc_{t(\rho')}]^{-1}[pc_{t(\rho')}]$ around $[\rho']$.
:::

## The monodromy group of the invariant lattice on the classical Coble substack

::: {.lemma #lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions title="Generators of $\pi_1$ of the classical Coble substack: the loops of the base $B=V/\PGL_3$ and the arrows of the plane-model groupoid"}

Let $P\colon B\to\bar B\xrightarrow{\ \varphi\ }\mcM^{\mathrm{cl}}_\Co$ be the composite of the $S_{10}$-torsor of @lem:d2-labelling-cover with the smooth cover of @prop:coble-stack-as-quotient, let
$$R_B\definedas B\times_{\mcM^{\mathrm{cl}}_\Co}B\rightrightarrows B$$
be its groupoid, and let $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$, $s\in B$, be the fundamental group of the quotient stack $[B/R_B]$ of the underlying topological groupoid [@Noo05, Definitions 3.3 and 17.5].

1. A point of $R_B$ with source $b$ and target $b'$ is an isomorphism of the objects of @def:coble-moduli-functor over $b$ and $b'$: a pair $(g,\tilde g)$ of an isomorphism $g\colon S_b\to S_{b'}$ and an isomorphism $\tilde g\colon X_b\to X_{b'}$ with $\pi_{b'}\tilde g=g\pi_b$. Every isomorphism $g$ has exactly the two lifts $\tilde g$ and $\tilde g\iota_b$. The points of $R_B$ with $b'=b$ form the isotropy group of $P(b)$, which maps onto $\Aut(S_b)$ with kernel $\theset{\id,\iota_b}$. The points with $b'=\sigma b$, $g=\id_{S_b}$ and $\tilde g=\id_{X_b}$, for $\sigma\in S_{10}$, are the image of $B\times_{\bar B}B=S_{10}\times B$ (@lem:d2-labelling-cover); they are the *relabelling arrows*.
2. $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is generated by $P_*\pi_1(B,s)$ and the elements $\lambda_\rho=[Pc_b]\,[\rho]\,[Pc_{b'}]^{-1}$ of @lem:g-paths-exhaust-the-fundamental-groupoid(2), $\rho\colon b\to b'$ running over the points of $R_B$; every element is a product $\ell_{\alpha_0}\lambda_{\rho_1}\ell_{\alpha_1}\cdots\lambda_{\rho_n}\ell_{\alpha_n}$ in which every arrow $\rho_i$ of the loop is kept.
3. The subgroup generated by $P_*\pi_1(B,s)$ and the $\lambda_\rho$ of the relabelling arrows is the image of $\pi_1(\bar B,[s])$. A point of $R_B$ with source $b$ and target $b'$ is a point of the plane-model groupoid $R=\bar B\times_{\mcM^{\mathrm{cl}}_\Co}\bar B$ of @prop:coble-stack-as-quotient over the points $[b]$ and $[b']$ of $\bar B$, and conversely. Hence $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is generated by the image of $\pi_1(\bar B,[s])$ and the elements $\lambda_\rho$ of the arrows $\rho$ of $R$; the elements of the isotropy groups are the arrows with $b'=b$, and they enter through their $\lambda_\rho$.
:::

::: {.proof}

*The hypotheses of @lem:g-paths-exhaust-the-fundamental-groupoid.* $B$ is a complex space (@lem:d2-plane-sextic-freeness(3)). By @prop:coble-stack-as-quotient and @lem:d2-labelling-cover, $P$ is a smooth cover of $\mcM^{\mathrm{cl}}_\Co$ by a complex space: $R_B$ is a complex space and its two projections to $B$ are smooth. A smooth morphism of complex spaces is, locally on its source, the projection of a product with a polydisc, so the source and target maps of the underlying topological groupoid are locally cartesian with Euclidean fibres, the class of [@Noo05, Example 13.1($3'$)]. The quotient stack $[B/R_B]$ has the chart $B$ [@Noo05, §7, the paragraph after Corollary 7.6], and the groupoid of that chart is $R_B$: the map from the presheaf of groupoids $\lfloor B/R_B\rfloor$ to its stackification $[B/R_B]$ is fully faithful over every space [@Noo05, Propositions 3.6 and 3.7, Definition 3.1], so the identifications between the images of two points of $B$ are the points of $R_B$ over them. The base change of the chart along itself is therefore the source map of $R_B$, so $[B/R_B]$ is a topological stack for that class [@Noo05, Definition 13.8]; this is the construction that [@Noo05, §20] carries out for an algebraic stack with a smooth presentation. For that class the inclusions of finite CW complexes are local trivial cofibrations [@Noo05, §17, first paragraph; Example 13.7($3'$)]. $B$ is path connected (@lem:d2-incidence-connected(3)).

(1) A point of the $2$-fibre product over $(b,b')$ is an identification $P(b)\rightsquigarrow P(b')$, that is an isomorphism of the two objects, which by @def:coble-moduli-functor is a pair of isomorphisms of the surfaces and of the covers commuting with the covering maps; it commutes with the involutions as well, because $\tilde g\iota_b\tilde g^{-1}$ is a deck transformation of $\pi_{b'}$ other than the identity. An isomorphism $g$ carries the unique member $C_b$ of $\abs{-2K_{S_b}}$ to $C_{b'}$ (@lem:d2-unpolarised-family(1)), so it lifts to the double covers branched along them, and two lifts differ by the deck transformation $\iota_b$; this is the argument of @lem:coble-invariant-lattice-in-families(4). The relabelling arrows are the image of the groupoid $B\times_{\bar B}B\rightrightarrows B$ of the chart $B\to\bar B$, which is $S_{10}\times B$ by @lem:d2-labelling-cover: $b$ and $\sigma b$ are the same sextic with its nodes renamed, and they have the same surface and the same cover.

(2) is @lem:g-paths-exhaust-the-fundamental-groupoid(2) for the chart $P$.

(3) By @lem:g-paths-exhaust-the-fundamental-groupoid(2) for the chart $B\to\bar B$, whose groupoid is $S_{10}\times B\rightrightarrows B$, the group $\pi_1(\bar B,[s])$ is generated by the image of $\pi_1(B,s)$ and the elements $\lambda_\sigma$ of the points of $S_{10}\times B$; the map $\varphi_*$ carries the first to $P_*\pi_1(B,s)$ and each $\lambda_\sigma$ to the $\lambda_\rho$ of the relabelling arrow $\rho$ that is the image of $\sigma$, because $\varphi_*[qc]=[Pc]$ for a path $c$ of $B$ and the chart $q\colon B\to\bar B$, and $\varphi_*$ carries the class of an identification to the class of its image. So the image of $\pi_1(\bar B,[s])$ is the subgroup named, and the generation statement follows from (2). A point of $R$ over the points $[b]$ and $[b']$ of $\bar B$ is an identification $\varphi([b])\rightsquigarrow\varphi([b'])$, which is a point of $R_B$ with source $b$ and target $b'$.
:::

::: {.lemma #lem:transport-order-on-the-classical-coble-stack title="Path order and the orthochrony of the generators on $M$"}
Use the notation of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions, put $\bL=\bM$ of @lem:coble-invariant-lattice-in-families, and for a path of $\mcM^{\mathrm{cl}}_\Co$ let $T$ be transport along it (@def:transport-and-monodromy). For $r=(g,\tilde g)\colon b\to b'$ a point of $R_B$, let $H,H'$ be the line classes in the plane frames at $b,b'$, and let $m(r)$ be the matrix of $\tilde g_*$ between the global frames of $\bM$ at $b$ and $b'$, as in @lem:coble-invariant-lattice-in-families(2).

1. *Path order.* The product on $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is written in the order of traversal (@not:paths-of-a-groupoid-quotient), whereas the product on $\pi_1(B,s)$ is the one in which $\gamma\delta$ traverses $\delta$ and then $\gamma$ (@def:transport-and-monodromy). Transport reverses concatenation, so on loop classes of the stack
$$
T(\omega\eta)=T(\eta)\circ T(\omega).
$$
Thus $T$ is an anti-homomorphism on that loop group. The map $\omega\mapsto T(\omega^{-1})$ is a homomorphism with the same image.
2. *The arrow loops.* For $\lambda_r=[Pc_{s(r)}]\,[r]\,[Pc_{t(r)}]^{-1}$, whose convention is the traversal order of @not:paths-of-a-groupoid-quotient, the path segments $Pc_{s(r)}$ and $Pc_{t(r)}$ have identity transport in the frame of @lem:coble-invariant-lattice-in-families(2). Therefore
$$
T(\lambda_r)=T([Pc_{t(r)}]^{-1})\circ T([r])\circ T([Pc_{s(r)}])=m(r),
\qquad
T(\lambda_r^{-1})=m(r)^{-1}=m(r^{-1}).
$$
Since $R_B$ is a groupoid, $r\mapsto r^{-1}$ permutes its points, and the subgroup generated by $\{m(r)\st r\in R_B\}$ is unchanged whether one reads the loop group through $T$ or through the homomorphism of 1.
3. *The canonical class.* Every $m(r)$ fixes $K=-3e_0+\sum_i e_i$. Indeed $e_0=\pi_b^*H$ and $m(r)e_0=\pi_{b'}^*g_*H$, and the canonical class is intrinsic to the surface, so
$$
m(r)K=\pi_{b'}^*g_*K_{S_b}=\pi_{b'}^*K_{S_{b'}}=K.
$$
4. *Orthochrony.* Every $m(r)$ preserves the positive cone of $M$. The class $e_0$ has square $2$, hence is interior to one component. Its image $m(r)e_0=\pi_{b'}^*g_*H$ also has square $2$. The class $g_*H$ is the pushforward of a curve class under an isomorphism, and $H'$ is nef, so $g_*H\cdot H'\geq0$; equality would put the positive-square class $g_*H$ in the negative-definite lattice $H'^{\perp M}$, so
$$
m(r)e_0\cdot e_0=2\,g_*H\cdot H'>0.
$$
An isometry of a lattice of signature $(1,10)$ carries positive vectors into positive vectors, and a positive vector has positive pairing with exactly one of the two components; the inequality therefore puts $m(r)e_0$ in the component of $e_0$. Hence $m(r)\in\Orth^+(M)$ (@prop:spinor-plus-cone-components).
5. *Restriction to $K^{\perp M}$.* The sublattice $K^{\perp M}$ is nondegenerate of signature $(1,9)$ because $K^2=-2<0$. Since every $m(r)$ fixes $K$ and preserves a component $C_M$ of the positive cone of $M$, it restricts to an isometry of $K^{\perp M}$ preserving $C_M\cap K^{\perp M}_{\bR}$, one component of the positive cone of $K^{\perp M}$. Hence
$$
m(r)|_{K^{\perp M}}\in\Orth^+\qty(K^{\perp M}).
$$
Consequently the subgroup $H\definedas\langle m(r):r\in R_B\rangle\subseteq\Orth^+(M)$ maps under restriction into $\Orth^+(K^{\perp M})=W(E_{10})$; restriction is injective because $K$ is primitive (@def:primitive-embedding), and $M=K^{\perp M}\oplus\ZZ K$ because $(x\cdot K)/K^2\in\ZZ$ for every $x\in M$: in the frame where the form is $\diag(2,-2,\dots,-2)$ one has $x\cdot K=-6x_0-2\tsum_{i\geq1}x_i$, so $x\cdot K$ is even and $(x\cdot K)/K^2=-(x\cdot K)/2$ is an integer. Primitivity alone does not give this --- on $M=\diag(2,2)$ and $K=e_1+e_2$ the sum $K^{\perp M}+\ZZ K$ has index $2$ (record `computations/reports/coble_799-element-lattice-checks-run.txt`).
:::

::: {.proof}

(1) The identity $T(\omega\eta)=T(\eta)\circ T(\omega)$ is @prop:transport-homotopy-invariant(2) for the concatenation $\omega$ followed by $\eta$, which is the product convention of @not:paths-of-a-groupoid-quotient. The assignment $\omega\mapsto T(\omega^{-1})$ is multiplicative because
$T((\omega\eta)^{-1})=T(\eta^{-1}\omega^{-1})=T(\omega^{-1})\circ T(\eta^{-1})$.

(2) Expanding $\lambda_r$ in traversal order gives $c_{s(r)}$, then $r$, then the inverse of $c_{t(r)}$; transport composes in the reverse function order, with both path transports the identity. The inverse formula follows from the group identity $(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$ in the same traversal convention.

(3) The equality $e_0=\pi_b^*H$ is @prop:coble-invariant-lattice; under the matrix $m(r)$ it goes to $\pi_{b'}^*g_*H$. The canonical classes are related by $g_*K_{S_b}=K_{S_{b'}}$, and $K$ is the pullback of each, so this is the displayed computation.

(4) The pushforward of the nef class $H$ under the isomorphism $g$ is nef, and $H'$ is nef, so their product is nonnegative. Both have square $1$, so $g_*H$ has square $1$; if the product were zero then $g_*H\in H'^{\perp M}$, which is negative definite because $M$ has signature $(1,10)$ and $(H')^2=1>0$. This is impossible for a vector of square $1$, so the product is positive. The factor $2$ is the degree of the K3 cover in $e_0\cdot e_0=2H\cdot H$. The last sentence is @prop:spinor-plus-cone-components.

(5) On $K^{\perp M}_{\bR}$, the set of positive vectors has two components. A positive vector of $K^{\perp M}$ is positive in $M$, so exactly one of those components lies in the chosen component $C_M$; this intersection is $C_M\cap K^{\perp M}_{\bR}$. An isometry preserving both $K^{\perp M}$ and $C_M$ preserves that intersection, and $\Orth^+$ is exactly the subgroup preserving each cone component (@prop:spinor-plus-cone-components). The identification $\Orth^+(K^{\perp M})=W(E_{10})$ is [@Dol07, (5.12)]; for the identification $K^{\perp M}\cong E_{10}(2)$, the ten classes $\delta_1,\dots,\delta_9,\delta_c$ of @lem:coble-image-on-m-is-the-weyl-group(1) lie in $K^{\perp M}$, are independent, and have Gram matrix $2\qty(-2I+\operatorname{Adj}(T_{2,3,7}))$, twice the Gram matrix of $E_{10}$, of determinant $2^{10}\cdot(-1)=-2^{10}$, while $\det K^{\perp M}=\det M/K^2=2^{11}/(-2)=-2^{10}$; equal determinants of equal rank force $\langle\delta\rangle=K^{\perp M}$, and scaling the form does not change the integral orthogonal group (record `computations/reports/coble_799-element-lattice-checks-run.txt`). Injectivity of the restriction is @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer(4), and the decomposition $M=K^{\perp M}\oplus\ZZ K$ used for it and for surjectivity is the computation of the clause.
:::

::: {.theorem #thm:coble-monodromy-on-m-classical title="The monodromy group of the invariant lattice on the classical Coble substack is $W(E_{10})$"}

Let $\mcM^{\mathrm{cl}}_\Co$ be the classical Coble substack of @prop:coble-stack-as-quotient, let $\bM$ be the local system of invariant lattices $H^2(\mcx)^\iota$ of @lem:coble-invariant-lattice-in-families on its universal family, let $x=P(s)$, $s\in B$, be a base point, with $\bM_x\cong M$ the identification by the frame $\varepsilon_0(s),\dots,\varepsilon_{10}(s)$ of @lem:coble-invariant-lattice-in-families(2), and let
$$\rho\colon\pi_1(\mcM^{\mathrm{cl}}_\Co,x)\too\Aut(M),\qquad M=\generators{e_0,\dots,e_{10}}=\generators{2}\oplus\generators{-2}^{\oplus10},$$
be its monodromy representation, read through the homomorphism $\rho(\omega)=T(\omega^{-1})$ of @lem:transport-order-on-the-classical-coble-stack(1), because the products on $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ are written in the order of traversal (@not:paths-of-a-groupoid-quotient) and transport reverses them (@prop:transport-homotopy-invariant(2)); inversion is a bijection of the loop group, so the image is the monodromy group of @def:transport-and-monodromy. Then, with
$$G\definedas\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x)),$$
$$G=W(E_{10})=\Orth^+\qty(K^{\perp M}),\qquad K=-3e_0+\tsum_{i=1}^{10}e_i .$$
The group $G$ is generated by the image of $\pi_1(B,s)$ and by the classes $\lambda_\rho$ of the arrows $\rho$ of the plane-model groupoid $R_B$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(2)), and each of these acts on $M$ by an isometry that fixes $K$ and is orthochronous: the image of $\pi_1(B,s)$ trivially, in the global frame of @lem:coble-invariant-lattice-in-families(2), and an arrow $r$ as the matrix $m(r)$ of an isomorphism of surfaces between two plane frames (@lem:transport-order-on-the-classical-coble-stack(3)--(4)). That is
$$G\subseteq\Stab_{\Orth(M)}(K)\intersect\Orth^+(M).$$
That stabilizer is $W(E_{10})$: restriction to $K^{\perp M}$ is an isomorphism onto $\Orth(K^{\perp M})$, $-\id_{K^{\perp M}}\oplus\id_K$ being one extension, and its orthochronous part $\Orth^+(K^{\perp M})$ is $W(E_{10})$ [@Dol07, (5.12)], the group generated by the ten simple reflections. The index is
$$\qty[\Stab_{\Orth(M)}(K):G]=2,$$
the equality case of the index bound of @lem:coble-image-on-m-is-the-weyl-group. The other inclusion is the ten simple reflections of @lem:coble-image-on-m-is-the-weyl-group(1)--(2), the nine transpositions together with the quadratic Cremona involution at the general point of @lem:cremona-second-plane-model-general.
Every family over an arcwise connected, locally simply connected complex space has invariant-lattice monodromy contained in $W(E_{10})$ (@lem:coble-canonical-class-and-ample-component-in-families(4)). This group is infinite: it contains the infinite-order element $\sigma_I^*\sigma_J^*$ in the image of $\Aut(S_b)$ (@lem:coble-automorphism-group-is-infinite(2), @rmk:coble-automorphisms-infinite(1)). The universal invariant-lattice monodromy on both the classical substack and the whole stack is $W(E_{10})$; the marked-family chart and descent are supplied in @cor:coble-monodromy-on-m-of-the-whole-stack and @thm:quotient-local-system-descent. The inertia image on $T_\Co$ is finite because it fixes the positive period plane (@lem:period-stabiliser-finite).
:::

::: {.proof}

Take the base point $x=P(s)$, $s\in B$, in the notation of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions, and write $r=(g,\tilde g)\colon b\to b'$ for a point of $R_B$. Let $T$ be transport and put $\rho(\omega)=T(\omega^{-1})$; this is the monodromy representation in the path-order convention checked in @lem:transport-order-on-the-classical-coble-stack(1).

*Generators and their transports.* By @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(2), $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is generated by $P_*\pi_1(B,s)$ and the elements $\lambda_r=[Pc_b]\,[r]\,[Pc_{b'}]^{-1}$, $r\in R_B$. The system $\bM$ on $\mcM^{\mathrm{cl}}_\Co$ is the descent of the system of the family over $B$ (@lem:coble-invariant-lattice-in-families(4), whose proof states the descent for a general arrow): its transport along $P\circ\alpha$ is the transport of the system on $B$ along the path $\alpha$ of $B$, and its transport along the identification $r$ is the isometry $\tilde g_*=(\tilde g^*)^{-1}\colon\bM_b\to\bM_{b'}$ of the isomorphism of covers. In the global frame $\varepsilon_0,\dots,\varepsilon_{10}$ of $\bM$ over $B$ the transport along every path of $B$ is the identity matrix (@lem:coble-invariant-lattice-in-families(2)). Hence $\rho$ is trivial on $P_*\pi_1(B,s)$, and @lem:transport-order-on-the-classical-coble-stack(2) gives, for every arrow,
$$
T(\lambda_r)=m(r),\qquad \rho(\lambda_r)=m(r)^{-1}=m(r^{-1}),
$$
where $m(r)$ is the matrix of $g_*\colon\Pic(S_b)\to\Pic(S_{b'})$ in the frames $H,E_1,\dots,E_{10}$ of the two plane presentations; it does not depend on the choice between the two lifts of $g$. The product of @def:transport-and-monodromy and the traversal product of @not:paths-of-a-groupoid-quotient are opposite on the loop group, which is why $\rho=T\circ\mathrm{inv}$ is the homomorphism here; in particular $P_*\colon\pi_1(B,s)\to\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is an anti-homomorphism, and every use of $P_*$ below is through the subgroup it generates. Because the arrows are closed under inverse, the image is the subgroup
$$\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))=H\definedas\langle m(r)\st r\in R_B\rangle\subseteq\Orth(M).$$
For a relabelling arrow $b\to\sigma b$ the matrix $m(r)$ is the permutation of $e_1,\dots,e_{10}$ by $\sigma^{-1}$, that is the map $\varepsilon_i\mapsto\varepsilon_{\sigma^{-1}(i)}$ of the frame. The transport is the identity on the classes of one surface, and the two frames differ by the relabelling $\varepsilon_j(\sigma b)=\varepsilon_{\sigma(j)}(b)$, which is the pushforward $\sigma_*\mcE_i=\mcE_{\sigma^{-1}(i)}$ of @lem:d2-unpolarised-family(3) read at the points $(\sigma b)_j=b_{\sigma(j)}$ of the proof of @lem:d2-labelling-cover, and it is the same permutation that @lem:coble-invariant-lattice-in-families(3) computes as the transport along the orbifold loop. Every relabelling arrow used below is a transposition $(i\ i+1)$, for which the permutation and its inverse agree; for a point with $b'=b$ it is the action of $g\in\Aut(S_b)$ of @lem:coble-invariant-lattice-in-families(4); and for every $r$ it is the change of frame between the plane presentation $b$ of $S_b$ and the plane presentation that $g$ carries back from $b'$, the plane-model equivalence of @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer(1). These are the relabellings, the automorphisms and the plane-model equivalences of @lem:coble-image-on-m-is-the-weyl-group, taken at all points of $B$.

*Upper bound.* By @lem:transport-order-on-the-classical-coble-stack(3)--(5), every $m(r)$ fixes $K$, lies in $\Orth^+(M)$, and restricts to $\Orth^+(K^{\perp M})$. Restriction therefore identifies $H$ with a subgroup of $\Orth^+(K^{\perp M})$. That group is $W(E_{10})$ by the input (I), with $K^{\perp M}\cong E_{10}(2)$ the computation of @lem:transport-order-on-the-classical-coble-stack(5). Since $\rho$ has the same image as $T$ and the generators of $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ are those above, $\rho(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))\subseteq W(E_{10})$. Restriction is onto $\Orth(K^{\perp M})$: by @lem:transport-order-on-the-classical-coble-stack(5) one has $M=K^{\perp M}\oplus\ZZ K$, so an isometry of $K^{\perp M}$ extends by the identity on $\ZZ K$. Since by (5) the restriction of $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$ lands in $\Orth^+(K^{\perp M})$, and that group has cardinality $\tfrac12\abs{\Orth(K^{\perp M})}$, the two indices in the statement follow: the restriction image of $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$ is $\Orth^+(K^{\perp M})$, which is the restriction image of $H$.

*The orthochronous part of the stabilizer.* The group $\Orth^+(\latII_{1,9})$ is $W(E_{10})$. For an Enriques surface $X$ one has $S_X(-1)=U\perp E_8\cong E_{10}$ [@Dol07, §5.4]; the lattice $E_{10}$ is $E_{2,3,7}$ of [@Dol07, Example 4.3], generated by the fundamental root vectors of the Coxeter group $W(2,3,7)$ of [@Dol07, Example 2.7], whose Coxeter graph $T_{2,3,7}$ is the ten-node diagram of $E_{10}$; its fundamental polytope has no non-trivial symmetry, so
$$\Orth(E_{10})^+=\mathrm{Ref}(E_{10})\cong W(2,3,7)$$
[@Dol07, (5.12)], which is the group generated by the ten simple reflections, that is $W(E_{10})$. The sign of the form does not change the isometry group, so the same holds for $\latII_{1,9}$, and scaling by $2$ does not change the integral orthogonal group, so it holds for $K^{\perp M}\cong E_{10}(2)$.

*Lower bound.* The reflections $s_{\delta_1},\dots,s_{\delta_9}$ are the matrices $m(r)$ of the relabelling arrows of the transpositions $(i\ i+1)$, and $s_{\delta_c}$ is, up to a relabelling, the matrix $m(r)$ of the arrow that the quadratic Cremona transformation of three nodes defines at one general point of $B$ where it gives a second plane presentation (@lem:cremona-second-plane-model-general, @lem:coble-image-on-m-is-the-weyl-group(2)). The ten reflections generate $W(E_{10})$ (@lem:coble-image-on-m-is-the-weyl-group(1)--(2)). Since each is an involution, the inverse in the relabelling convention of the preceding paragraph does not change it. Hence $W(E_{10})\subseteq\rho(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$, and this proves the equality.

*Families.* For a family over an arcwise connected, locally simply connected complex space, the transport of its system $\bM$ along a path carries the canonical class to the canonical class and the ample component to the ample component (@lem:coble-canonical-class-and-ample-component-in-families(4)); so its monodromy group lies in the group $G_S$ of that lemma, which a plane frame identifies with $W(E_{10})$ (@lem:coble-canonical-class-and-ample-component-in-families(2)). The plane-model presentation is of the classical substack (@prop:coble-stack-as-quotient, @rmk:coble-class-smooth-antinbicanonical).
:::

::: {.proposition #prop:pi1-of-the-plane-model-quotient title="$\pi_1$ of the plane-model quotient: the atlas is not onto on $\pi_1$, and a monodromy group is generated by that of $\bar B$ and the transports of the arrows"}

Let $\varphi\colon\bar B\to\mcM^{\mathrm{cl}}_\Co$ be the smooth cover of @prop:coble-stack-as-quotient, $R$ its plane-model groupoid, and $s\in B$ a base point with images $[s]\in\bar B$ and $x=\varphi([s])=P(s)$. Let $\bL$ be one of the two local systems of lattices on $\mcM^{\mathrm{cl}}_\Co$, the system $\bM$ of invariant lattices (@lem:coble-invariant-lattice-in-families) or the system $\bT$ with fibre $T_\Co$ (@lem:d2-local-system), and let $\rho$ be the monodromy representation of $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ on its fibre at $x$, read through the homomorphism $\rho(\omega)=T(\omega^{-1})$ of @lem:transport-order-on-the-classical-coble-stack(1), as in @thm:coble-monodromy-on-m-classical.

1. *The systems agree by pullback.* $\varphi^*\bL$ is the corresponding system of the family over $\bar B$, and its monodromy representation is $\rho^{\bar B}=\rho\circ\varphi_*$.
2. *$\varphi_*$ is not onto.* $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is generated by $\varphi_*\pi_1(\bar B,[s])$ and the elements $\lambda_r$ of the arrows $r$ of $R$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(3)), and $\varphi_*\pi_1(\bar B,[s])$ is a proper subgroup: for $\bL=\bM$ its image under $\rho$ lies in the finite group of the permutations of $e_1,\dots,e_{10}$, and $\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$ contains an element of infinite order.
3. *The image.* The monodromy group $\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$ is generated by the monodromy group $\rho^{\bar B}\qty(\pi_1(\bar B,[s]))$ of $\bar B$ and the transports $\rho(\lambda_r)$ of the arrows $r$ of $R$. It is the image of a representation, and $\rho^{\bar B}$ is trivial on $\ker\varphi_*$.
4. *Consequence for $\Gamma_\Co$.* The classical image on $\bT$ is generated by $\Gamma_\Co(\bar B)$ and the transports of all arrows of $R$. By @thm:gamma-co-is-the-stack-monodromy this image is the full positive group, also the image for the wider smooth stack. Equality is obtained by the marked-family proof, not by claiming that $\varphi_*$ is onto.
:::

::: {.proof}

(1) The system on $\mcM^{\mathrm{cl}}_\Co$ is the descent of the system of the family over the base (@lem:d2-local-system, @lem:coble-invariant-lattice-in-families(4)), so its pullback along $\varphi$ is that system; transport along a loop of $\bar B$ is transport along its image loop (@lem:coble-family-base-change, whose argument uses only that the system is a pullback).

(2) The generation is @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(3), which also identifies $\varphi_*\pi_1(\bar B,[s])$ with the subgroup generated by $P_*\pi_1(B,s)$ and the $\lambda_r$ of the relabelling arrows. For $\bL=\bM$ the representation $\rho$ is trivial on $P_*\pi_1(B,s)$, and it carries the $\lambda_r$ of the relabelling arrow $b\to\sigma b$ to the permutation of $e_1,\dots,e_{10}$ by $\sigma$: by @lem:transport-order-on-the-classical-coble-stack(2) the transport is $m(r)$ and $\rho(\lambda_r)=m(r)^{-1}$, and $m(r)$ is the permutation by $\sigma^{-1}$ of @thm:coble-monodromy-on-m-classical, *Generators and their transports*, which is the pushforward of the divisor at @lem:d2-unpolarised-family(3). So $\rho\qty(\varphi_*\pi_1(\bar B,[s]))$ lies in the group of those permutations, of order $10!$. The product $g=\sigma_I\sigma_J$ of two Bertini involutions is an automorphism of $S_s$ (@prop:coble-plane-model-comparison(2)). A lift of $g$ to the cover is an arrow $r$ of $R$ from $[s]$ to $[s]$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(1), (3)), and $\rho(\lambda_r)$ is the matrix of $g_*$ in the frame $H,E_1,\dots,E_{10}$, which has infinite order for the pair $I,J$ of @lem:coble-automorphism-group-is-infinite(2). Hence $\lambda_r\notin\varphi_*\pi_1(\bar B,[s])$.

(3) Apply $\rho$ to the generators of (2) and use (1). A loop in $\ker\varphi_*$ has trivial image class, and $\rho^{\bar B}=\rho\circ\varphi_*$.

(4) is (3) for $\bL=\bT$, with $\Gamma_\Co(\bar B)=\rho^{\bar B}\qty(\pi_1(\bar B,[s]))$ (@def:gamma-co-groups(1)).
:::

::: {.proposition #prop:gamma-co-on-the-coble-stack title="The classical universal monodromy and its plane-model generators"}

The universal monodromy of $\bT$ on $\mcM^{\mathrm{cl}}_\Co$ is $\Orth^+(T_\Co)$ and in particular contains $\widetilde\Orth^+(T_\Co)$. It is generated by the chosen presentation image $\Gamma_\Co(\bar B)$ and the transports $\rho(\lambda_r)$ of all arrows $r$ in the plane-model groupoid of @prop:pi1-of-the-plane-model-quotient. The integral image of the particular effective labelled family remains the separate question @qst:gamma-co-sign-is-realised.
:::

::: {.proof}

The exact universal image on the classical locus is @thm:gamma-co-is-the-stack-monodromy, proved by paths of actual marked families and their endpoint isomorphisms. The generation statement is @prop:pi1-of-the-plane-model-quotient(3)--(4). The local system of the chosen labelled family is the pullback of $\bT$ along $B\to\mcM^{\mathrm{cl}}_\Co$, so its image is a subgroup of that universal image.
:::

## The period map of the base

::: {.lemma #lem:d2a-period-map title="The period map of the plane family and the classical Coble period map"}
Let $\per_B$ be the period map of the actual family on $B$ of @lem:d2-unpolarised-family, in the chosen component $D^+$ of $\bD(T_\Co)$.

1. On the full marking cover its period map is equivariant for transport, and descends to $B\to D^+/\Gamma_\Co(B)$; the composite with $D^+/\Gamma_\Co$ is the period map after forgetting the plane presentation.
2. This composite is the period assignment to the classical Coble surface in [@DK13, Prop. 3.2, with the classical hypothesis at the start of §3]. It factors through the actual classical stack via its period morphism, not an identification of $B$ with the unmarked Coble moduli space.
3. Local lifts of the plane-family period map have open image in $D^+$, and hence its map to $D^+/G$ has open image for any subgroup $G$ containing $\Gamma_\Co(B)$. The precise marked plane locus is $A$ of @lem:d2-degree-two-base, with the quotient groups of @thm:gamma-co-is-stable; the classical unmarked locus is the union of its full-group translates.
:::

::: {.proof}
(1) follows from the full marked Hodge line and its descent along change of marking as in @thm:coble-vhs-marking-cover. (2) follows because the assignment in [@DK13, Prop. 3.2] uses the K3 double cover of the classical surface and its lattice $N=T_\Co$ of (3.6). It forgets the choice of plane model; different plane models can give the same surface (@prop:coble-plane-model-comparison). For (3), [@YZZ25, Theorem 3.4, Proposition 6.5(i), and Proposition 6.6] give the effective period orbifold isomorphism for the irreducible nodal sextic type $10A_1$ (the actual family is its resolved double-plane family). Lifting the resulting period map locally in cohomology markings gives open images, since the effective arithmetic quotient has local charts by open subsets of the complement of its hyperplane arrangement. The label cover is étale as a stack, so the same holds on $B$. The integral central sign does not affect these period charts. Quotient maps by subgroups of the arithmetic isometries are open, so the asserted images are open. The exact classical locus and its translates are proved in @lem:d2-degree-two-base(2).
:::
