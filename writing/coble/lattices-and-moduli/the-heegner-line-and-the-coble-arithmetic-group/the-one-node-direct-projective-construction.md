# The one-node direct-projective construction {#sec-one-node-direct-projective}

::: {.proposition #prop:local-operators title="The two involutions of the nodal cover, their fixed loci and their symplectic characters"}

Let $X^\sharp = \set{z^2 = f(x,y)}$ over the $\tau$-fixed point $p$ of $Y$, with $f$ having a @{term:def:polarization/nondegenerate} quadratic part there, and let
$$\iota_{\mathrm{dP}}(x,y,z) = (x,y,-z),\qquad \iota_\Co(x,y,z) = (-x,-y,-z).$$
Then:
1. the two commute, and $\iota_\Co\iota_{\mathrm{dP}}(x,y,z) = (-x,-y,z)$;
2. all three act on the holomorphic $2$-form $\omega = \frac{dx\wedge dy}{2z}$ by $\iota_{\mathrm{dP}}^*\omega = -\omega$, $\iota_\Co^*\omega = -\omega$ and $(\iota_\Co\iota_{\mathrm{dP}})^*\omega = +\omega$: both @{term:def:endomorphism-monoid/involutions} are nonsymplectic and their product is symplectic;
3. $\mathrm{Fix}(\iota_{\mathrm{dP}}) = \set{z = 0}\cap X^\sharp$, the branch curve, @{term:def:nodal-curve/nodal} at $p$;
4. $\mathrm{Fix}(\iota_\Co)$ is contained in the singular points of $X^\sharp$: if $\iota_\Co(x,y,z) = (x,y,z)$ then $x = y = 0$ and $z = -z$, so $z = 0$ and $f(0,0) = 0$; and $f$ is $\tau$-invariant, so its terms of [odd]{.other-sense} order at the $\tau$-fixed point $p$ vanish and the vanishing order there is [even]{.other-sense} — the point is singular, of type $A_1$ when the quadratic part is @{term:def:polarization/nondegenerate}. There is no fixed point on the smooth locus.
:::

::: {.proof}

(1) is substitution. (2) is the residue form: on $X^\sharp$ away from $z = 0$ one has $\omega = \frac{dx\wedge dy}{2z}$, and $\iota_{\mathrm{dP}}^*(dx\wedge dy) = dx\wedge dy$ with $\iota_{\mathrm{dP}}^*(2z) = -2z$, while $\iota_\Co^*(dx\wedge dy) = (-dx)\wedge(-dy) = dx\wedge dy$ with $\iota_\Co^*(2z) = -2z$; the product fixes $z$ and acts by $(-dx)\wedge(-dy)$ on the $x,y$-form, so it scales $\omega$ by $+1$.
(3) $z = -z$ gives $z = 0$, and then $f(x,y) = z^2 = 0$.
(4) $x = -x$ and $y = -y$ give $x = y = 0$; then $z = -z$ gives $z = 0$ and $f(0,0) = 0$. Since $f(-x,-y) = f(x,y)$, every monomial of [odd]{.other-sense} total @{term:def:degree-of-polynomial/degree} has coefficient $0$, so the lowest-order part at the origin is [even]{.other-sense} and $f$ vanishes there to order at least $2$; with @{term:def:polarization/nondegenerate} quadratic part that is an $A_1$ point. At a smooth isolated fixed point $d\iota$ has no eigenvalue $1$, so being an @{term:def:endomorphism-monoid/involution} it equals $-\id$ and $\iota^*\omega = \det(d\iota)\,\omega = +\omega$ there, against $\iota^*\omega = -\omega$.
:::

::: {.example #ex:product-eight-points title="The fixed points of the product involution"}

The product $\rho = \iota_\Co\iota_{\mathrm{dP}}$ of @prop:local-operators is $\rho(x,y,z) = (-x,-y,z)$, so its fixed points are the points over the four $\tau$-fixed points of $Y$, where $z^2 = f$.
Over a fixed point at which $f\ne0$ there are two, $z = \pm\sqrt f$.
Over one at which $f = 0$ the single point is the node, which the resolution replaces by the two points $[1:\pm i:0]$ of @prop:del-pezzo-type-on-the-resolution(2).
So $\rho$ has $2\cdot4 = 8$ fixed points when $I_\Co$ has no fixed point, and $2\cdot3+2 = 8$ with one node.
By the formula of @prop:tuple-of-the-construction, $\rank S_\rho = \tfrac12(8+20) = 14$, and $S_\Co\cap S_{\mathrm{dP}}\subseteq S_\rho$ because a class fixed by both @{term:def:endomorphism-monoid/involutions} is fixed by their product.
:::

::: {.proposition #prop:del-pezzo-type-on-the-resolution title="The invariant type of the lifted del Pezzo involution on the resolution"}

Let $\widehat X\to X^\sharp$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the node at $p$, $D$ the exceptional $(-2)$-curve, and $\widehat\iota_{\mathrm{dP}}$, $\widehat\iota_\Co$ the lifts. Then:
1. $\widehat\iota_\Co$ acts trivially on the exceptional $\PP^2$ and hence fixes $D$ pointwise;
2. $\widehat\iota_{\mathrm{dP}}$ acts on that $\PP^2$ by $[X:Y:Z]\mapsto[X:Y:-Z]$, so it @{term:def:group-orbit/preserves} the conic $D = \set{Z^2 = X^2+Y^2}$ and fixes on it exactly the two points $[1:\pm i:0]$, which are also where the @{term:def:strict-transform/proper-transform} of the branch curve meets $D$;
3. consequently $\mathrm{Fix}(\widehat\iota_{\mathrm{dP}})$ is the normalization of the branch curve: for $f$ with exactly $k$ nodes and otherwise smooth, the branch curve has [arithmetic]{.other-sense} genus $9$ and geometric genus $9-k$, so $\chi(\mathrm{Fix}) = 2-2(9-k) = 2k-16$, and Lefschetz gives $\rank S_{\mathrm{dP}} = \tfrac12(22+(2k-16)-2) = 2+k$;
4. $S_{\mathrm{dP}}$ contains $\pi^*\Pic(Y)\perp\ZZ D_1\perp\cdots\perp\ZZ D_k$, of @{term:def:rank-of-free-module/rank} $2+k$: the @{term:def:pullback-square/pullbacks} of $\Pic(Y) = \ZZ^2$ have Gram matrix $U(2)$, each $D_g$ is a $(-2)$-class because it is preserved by $\widehat\iota_{\mathrm{dP}}$, and $D_g\perp\pi^*\Pic(Y)$ and $D_g\perp D_{g'}$ for $g\ne g'$ because the resolution contracts them.
So $S_{\mathrm{dP}}$ contains $U(2)\perp\langle-2\rangle^{\oplus k}$ with finite @{term:def:index}, and $S_{\mathrm{dP}}\not\cong U(2)$ whenever $k\neq0$.
:::

::: {.proof}

(1) and (2) are the substitution $(-x,-y,-z)$ and $(x,y,-z)$ in homogeneous coordinates on the exceptional $\PP^2$, whose intersection with the resolved surface is the conic $\set{Z^2 = X^2+Y^2}$; the fixed points of $[X:Y:Z]\mapsto[X:Y:-Z]$ on it satisfy $Z = 0$, that is $X^2+Y^2 = 0$, and the two branches of the @{term:def:nodal-curve/nodal-curve} $\set{z = 0, f = 0}$ have exactly those tangent directions.
(3) the @{term:def:strict-transform/proper-transform} of the branch curve under the resolution of its node is its normalization, of geometric genus $9-k$; the two fixed points on $D$ are its two points over the node, so they are part of it and contribute nothing further.
(4) as stated, with the projection formula giving $(\pi^*F)\cdot(\pi^*G) = \deg\pi\,(F\cdot G) = 2(F\cdot G)$, which is $U(2)$ on the @{term:def:based-module} of $\Pic(\PP^1\times\PP^1)$.
:::

::: {.proposition #prop:tuple-of-the-construction title="Lattice data of the resolved cover"}

Let $\pi\colon X^\sharp = \set{z^2 = f(x,y)}\to Y = \PP^1\times\PP^1$ be the double cover branched along $B = \set{f = 0}\in\abs{\OO_Y(4,4)}$, so that $K_{X^\sharp} = \pi^*(K_Y+\OO_Y(2,2)) = 0$, and let $\widehat X\to X^\sharp$ be the resolution of the $k$ nodes of $B$, all of them at $\tau$-fixed points. Put $H\definedas\pi^*\OO_Y(1,1)$, and let $\alpha\definedas[D_g]$ be the class of the exceptional curve over one of them. Then
1. $H^2 = 4$, and $H$ is fixed by both $I_\Co$ and $I_{\mathrm{dP}}$;
2. $\alpha^2 = -2$, $H\cdot\alpha = 0$, and $\alpha$ is fixed by $I_\Co$ and by $I_{\mathrm{dP}}$;
3. $H$ is @{term:def:nef-cone/nef} and big, $h^0(\widehat X,H) = 4$, and $\alpha$ is the class of an effective curve;
4. both @{term:def:endomorphism-monoid/involutions} are nonsymplectic and their product is symplectic;
5. $\rank S_{\mathrm{dP}} = k+2$ and $\rank S_\Co = k+10$;
6. $\pi^*\Pic(Y)\perp\ZZ D_1\perp\cdots\perp\ZZ D_k\subseteq S_\Co\cap S_{\mathrm{dP}}$, and $S_{\mathrm{dP}}\subseteq S_\Co$.
For $k\ge1$, the quotient by $I_\Co$ is not Enriques.
:::

::: {.proof}

(1) $(\pi^*\OO(1,1))^2 = \deg\pi\,(\OO(1,1))^2 = 2\cdot2 = 4$. Both @{term:def:endomorphism-monoid/involutions} satisfy $\pi\circ\iota = \iota'\circ\pi$, with $\iota' = \id_Y$ for $\iota_{\mathrm{dP}}$ and $\iota' = \tau$ for $\iota_\Co$; and $\tau$ acts by $[-1]$ on each factor, with $[-1]^*\OO(1) = \OO(1)$, so $\iota'^*\OO(1,1) = \OO(1,1)$ in both cases and $\widehat\iota^*H = \pi^*\iota'^*\OO(1,1) = H$, the resolution being equivariant.
(2) $D_g$ is a $(-2)$-curve, fixed pointwise by $\widehat\iota_\Co$ and preserved by $\widehat\iota_{\mathrm{dP}}$ (@prop:del-pezzo-type-on-the-resolution, parts 1 and 2); and $H\cdot D_g = \OO(1,1)\cdot\pi_*D_g = 0$ because $\pi_*D_g = 0$, the curve lying in a @{term:def:base-scheme/fibre} of the resolution.
(3) $\OO_Y(1,1)$ is @{term:def:ample-line-bundle/very-ample}, the Segre embedding, hence @{term:def:nef-cone/nef}; for a curve $C$ one has $H\cdot C = \OO(1,1)\cdot\pi_*C\ge0$, so $H$ is @{term:def:nef-cone/nef}, and $H^2 = 4>0$ with $H$ @{term:def:nef-cone/nef} makes $H$ big on a surface. The surface $X^\sharp$ is normal, so the resolution $\nu\colon\widehat X\to X^\sharp$ has $\nu_*\OO_{\widehat X} = \OO_{X^\sharp}$, and $\pi_*\OO_{X^\sharp} = \OO_Y\oplus\OO_Y(-2,-2)$; by the projection formula $h^0(\widehat X,H) = h^0(\OO_Y(1,1))+h^0(\OO_Y(-1,-1)) = 4+0$. $\alpha$ is the class of the curve $D_g$.
(4) @prop:local-operators, part 2, computes the two characters on $X^\sharp$; away from the nodes the resolution is an @{term:def:isomorphism-of-objects/isomorphism} and both @{term:def:endomorphism-monoid/involutions} act on the exceptional curves, so the characters are unchanged.
(5) For a nonsymplectic @{term:def:endomorphism-monoid/involution} of a K3 with fixed locus $F$, Lefschetz gives $\chi(F) = 2+\tr$. Decompose over $\QQ$, where the eigensplitting is available: $H^2(\widehat X,\QQ) = S_\QQ\oplus T_\QQ$ with $\id$ on $S$ and $-\id$ on $T$, so $\tr = \rank S-\rank T$ and, with $\rank S+\rank T = 22$, $\tr = 2\rank S-22$ and $\rank S = \tfrac12(\chi(F)+20)$. For $\widehat\iota_{\mathrm{dP}}$ the fixed locus is the normalization of $B$, of $\chi = 2k-16$ (@prop:del-pezzo-type-on-the-resolution, part 3), so $\rank S_{\mathrm{dP}} = k+2$. For $\widehat\iota_\Co$ it is the disjoint union of the $k$ exceptional curves: @prop:local-operators, part 4, puts every fixed point of $\iota_\Co$ at a singular point, and @prop:del-pezzo-type-on-the-resolution, part 1, makes the curve over each of them fixed pointwise. So $\chi(F) = 2k$ and $\rank S_\Co = k+10$. At $k = 0$ this last value is $10$, the @{term:def:rank-of-free-module/rank} of the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of an @{term:def:enriques-surface/enriques-involution} of a K3, which is what $I_\Co$ is when its fixed locus is empty.
(6) The @{term:def:endomorphism-monoid/involution} $\iota_{\mathrm{dP}}$ is the deck transformation of $\pi$, so it fixes every class $\pi^*c$; the @{term:def:endomorphism-monoid/involution} $\iota_\Co$ covers $\tau$, and $\tau^*\OO_Y(a,b) = \OO_Y(a,b)$, so it fixes every $\pi^*c$ too. Each $D_g$ is fixed by both @{term:def:endomorphism-monoid/involutions} by (2), and $D_g\cdot\pi^*c = c\cdot\pi_*D_g = 0$, while $D_g\cdot D_{g'} = 0$ for $g\ne g'$. This gives the first containment. That sublattice has @{term:def:rank-of-free-module/rank} $k+2 = \rank S_{\mathrm{dP}}$ by (5) and @prop:del-pezzo-type-on-the-resolution, part 4. The @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$ of an isometry is @{term:def:saturation/primitive} in $H^2(\widehat X,\ZZ)$, so $S_\Co\cap S_{\mathrm{dP}}$ is @{term:def:saturation/primitive} in $S_{\mathrm{dP}}$; it has full @{term:def:rank-of-free-module/rank}, so it is $S_{\mathrm{dP}}$.
:::

::: {.proposition #prop:one-node-family title="The one-node equivariant family with its quasi-polarization"}

Let $B\subset\abs{\OO_Y(4,4)}^\tau$ be the set of $\tau$-invariant sections whose branch curve has exactly one node, at the $\tau$-fixed point $p$, and is otherwise smooth with @{term:def:polarization/nondegenerate} quadratic part at $p$; it is open in the incidence hyperplane $H_p=\{[f]:f(p)=0\}$ of the invariant @{term:def:linear-system-divisors/linear-system} of @sec-invariant-system, and it is nonempty by @ex:one-node-branch-curve. Put $\mathcal L\definedas\OO_Y(2,2)$, a square root of $\OO_Y(4,4)$, and $\mathcal Y\definedas Y\times B$. Then:
1. $\mathcal X^\sharp = \Spec_{\mathcal Y}(\OO_{\mathcal Y}\oplus\mathcal L^{-1})$, with algebra structure $z^2 = f_b$ for $z$ the coordinate on the $\mathcal L$-summand, is a @{term:def:flat-morphism/flat} family of surfaces, finite over $\mathcal Y$ and @{term:def:projective-morphism-of-schemes/projective} over $B$, smooth away from the section $\sigma$ over $p$; the blow-up $\beta\colon\widehat{\mathcal X}\to\mathcal X^\sharp$ of $\sigma(B)$ is smooth and proper over $B$ with K3 @{term:def:base-scheme/fibres};
2. $\iota_\Co$ and $\iota_{\mathrm{dP}}$ act fibrewise, commute, and fix $\sigma$, hence lift to $\widehat{\mathcal X}$ commuting with $\beta$;
3. $\mathcal H\definedas\pi^*\OO_Y(1,1)$ is a line bundle on $\widehat{\mathcal X}$ whose restriction to every @{term:def:base-scheme/fibre} is @{term:def:nef-cone/nef} of @{term:def:numerical-polarization/degree} $4$, hence big, and not @{term:def:ample-line-bundle}, its @{term:def:degree-line-bundle-curve/degree} on the exceptional curves being $0$; its class is $H_b$;
4. the exceptional divisor $\mathcal D$ of $\beta$ is a smooth conic bundle over $B$ with $\mathcal D_b^2 = -2$ and $\mathcal H_b\cdot\mathcal D_b = 0$, and $c_1(\mathcal H)$ and $[\mathcal D]$ are sections of $R^2\widehat\pi_*\ZZ$ @{term:def:flat-morphism/flat} for the Gauss–Manin @{term:def:calculus-connection}.
:::

::: {.proof}

@{term:def:relative-evaluation/initial-evaluation} at $p$ is a nonzero linear functional on invariant sections. Vanishing of its corner coefficient cuts out $H_p$. In local coordinates on which $\tau$ acts by $(x,y)\mapsto(-x,-y)$, an invariant section through $p$ has no linear term. A nonzero Hessian determinant makes its singularity an @{term:def:nodal-curve} (@lem:node-condition). On this open subset of $H_p$, the @{term:def:strict-transform/proper-transforms} on $\Bl_p Y$ form a family of divisors; smoothness away from the node is equivalent to smoothness of the transform, an open condition by properness. To take the double cover over $B$, fix a second $\tau$-fixed corner $q$ and a @{term:def:based-module} of $\OO_Y(4,4)|_q$. Its coefficient never vanishes on $B$, since incidence there would give a second singularity. Normalize it to one to obtain the equation $f_b$ in the family.
(1) The algebra $\OO_{\mathcal Y}\oplus\mathcal L^{-1}$ is @{term:def:finite-locally-free-module/locally-free} of @{term:def:finite-locally-free-module/rank} two on $\mathcal Y$, so the cover is finite @{term:def:flat-morphism/flat} there. Since $\mathcal Y=Y\times B$ is @{term:def:flat-morphism/flat} and @{term:def:projective-morphism-of-schemes/projective} over $B$, the cover is @{term:def:flat-morphism/flat} and @{term:def:projective-morphism-of-schemes/projective} over $B$. Its branch divisor in each @{term:def:base-scheme/fibre} is $f_b=0$. The double-cover formula gives trivial dualizing sheaf on that @{term:def:base-scheme/fibre} since $K_Y+\mathcal L=0$ in $\Pic Y$. Also $H^1(\OO_Y\oplus K_Y)=0$. Along the @{term:def:nodal-curve/nodal} section the local equation has a @{term:def:polarization/nondegenerate} quadratic part $z^2-q_b(x,y)$. Blowing up the section resolves each @{term:def:ordinary-double-point}: the exceptional conic is smooth, so in the blow-up charts the @{term:def:strict-transform} is smooth over $B$ along the exceptional divisor, by the relative Jacobian criterion. The resolution of an @{term:def:ordinary-double-point} is crepant and the singularity is rational. Its smooth @{term:def:resolution/projective-resolution} therefore has trivial @{term:def:canonical-bundle} and vanishing $H^1(\OO)$, so it is a @{term:def:k3-surface/k3-surface}.
(2) $\iota_{\mathrm{dP}}$ acts by $z\mapsto-z$ and $\iota_\Co$ by $(z,x,y)\mapsto(-z,-x,-y)$ on the $\mathcal L$-coordinate and on $Y$; both preserve each equation, commute, and fix the point over $p$, where $z = 0$; an automorphism fixing the centre of a blow-up lifts to it.
(3) $H_b\cdot C = \OO(1,1)\cdot\pi_b(C)\ge0$ for every curve $C$ on a @{term:def:base-scheme/fibre}, since $\OO(1,1)$ is @{term:def:ample-line-bundle}, so $H_b$ is @{term:def:nef-cone/nef}; $H_b^2 = \deg\pi_b\cdot(\OO(1,1))^2 = 4>0$, so $H_b$ is big; and $H_b\cdot D_b = 0$ against the curve $D_b$, so $H_b$ is not @{term:def:ample-line-bundle}.
(4) The exceptional divisor is the projectivized relative tangent [cone]{.other-sense} along the section. Its @{term:def:base-scheme/fibres} have equation $z^2=q_b(x,y)$ in $\PP^2$. Each smooth conic $D_b$ has square $-2$ by @{term:not:divisor-adjunction/adjunction} on the resolved @{term:def:k3-surface/k3-surface}, and $\mathcal H_b\cdot D_b=0$ because $\pi$ contracts it. Restricting the global classes of $\mathcal H$ and $\mathcal D$ gives locally constant sections of $R^2\widehat\pi_*\ZZ$.
:::

::: {.proposition #prop:one-node-connected title="Path connectedness of the one-node locus"}

Let $H = \set{f(p) = 0}\subset\abs{\OO_Y(4,4)}^\tau$, of dimension $11$ since @{term:def:relative-evaluation/evaluation} at $p$ is a nonzero functional, and let $B\subset H$ be the members whose branch curve is smooth away from $p$ and has a @{term:def:polarization/nondegenerate} node at $p$, exactly the locus of @prop:one-node-family. Then $B$ is nonempty, and for any $f_0,f_1\in B$ the pencil through them meets the complement of $B$ in at most finitely many points, so $f_0$ and $f_1$ lie in one @{term:def:path-connectedness/path-connected} subfamily of $B$.
:::

::: {.proof}

For distinct $f_0,f_1$, their @{term:def:projective-morphism-of-schemes/projective} line $\ell$ lies in $H$ because vanishing at $p$ is linear. The complement of $B$ in $H$ is @{term:def:closed-subset/closed} by @prop:one-node-family. Its intersection with $\ell$ is proper since $f_0\in B$, hence finite. When $f_0=f_1$ the constant @{term:def:path-connectedness} suffices.

A @{term:def:projective-morphism-of-schemes/projective} line with finitely many points removed is @{term:def:path-connectedness/path-connected}, so $f_0$ and $f_1$ are joined by a @{term:def:path-connectedness} in $\ell\cap B$.
:::

::: {.question #qst:fixed-incidence-branch-singularities title="What does passage through specified fixed corners force on an invariant $(4,4)$-curve?"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675).

In the invariant $(4,4)$ system, fix the subset of the four corners through which an @{term:def:irreducible-closed-subset/irreducible} branch curve passes. The Newton polygon records the convex hull of the support of its equation. The coefficients determine which corner values vanish and the quadratic term at each incident corner. A @{term:def:polarization/nondegenerate} quadratic term gives an @{term:def:nodal-curve} at that corner. Requiring the rest of the curve to be smooth gives the one-node locus of @prop:one-node-family when only one corner is incident. When it @{term:def:definiteness/degenerates}, which singularities of the *curve* occur there, and which can occur away from the fixed points? What restrictions do the local jets, the @{term:def:endomorphism-monoid/involution} and the genus formula $g(\widetilde C)+\sum_p\delta_p=9$ impose on their joint occurrence? Can their embedded resolution graphs be determined on the resulting strata?
:::

::: {.question #qst:quadric-sextic-exceptional-curves title="How do the quadric and sextic constructions produce the same Coble surface when several fixed nodes occur?"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675).

Start with an invariant $(4,4)$ curve with @{term:def:nodal-curve/ordinary-nodes} at a nonempty set of fixed corners and smooth elsewhere. Resolve its double cover and take the quotient by the lift fixing the exceptional curves (@prop:tuple-of-the-construction). Which plane models does the resulting smooth @{term:def:coble-surface} admit? For each such model, trace the curves on the resolution through the blowdown to $\PP^2$ and through contraction of the @{term:def:coble-boundary-component/boundary-components} to singularities of type $\tfrac14(1,1)$. In particular, when several fixed nodes occur, what becomes of each of their exceptional curves? The local quotient calculation identifies the singularity over an individual node. Identifying the same surface on the plane side also requires its blowdown data (@prop:coble-plane-model-comparison). Compare the sextic branch pairs of @rmk:sextic-moduli-maps.
:::

## The lattice labels and the chamber

::: {.theorem #thm:a21-labels title="The labels of any two tuples of the one-node direct-projective construction are conjugate"}

Let $\mathfrak L$, $\mathfrak L'$ be tuples of the direct @{term:def:projective-variety/projective} construction arising from one-node members, in the sense of @rmk:coble-rigidity. Then there is $\gamma\in\Orth(\lkt)$ mapping the @{term:def:endomorphism-monoid/involutions} to the @{term:def:endomorphism-monoid/involutions}, the degree-$4$ class to the degree-$4$ class, and the @{term:def:effective-irreducible-root/effective-root} to the @{term:def:effective-irreducible-root/effective-root}:
$$\gamma S_{\Co} = S'_{\Co},\qquad \gamma S_{\mathrm{dP}} = S'_{\mathrm{dP}},\qquad \gamma H = H',\qquad \gamma\alpha = \alpha'.$$
:::

::: {.proof}

By @prop:one-node-connected both parameter points lie in one connected $B$, so they are joined by a @{term:def:path-connectedness}; the family of @prop:one-node-family is smooth and proper over $B$ with $\mathcal H$ and $\mathcal D$ @{term:def:flat-morphism/flat}; @thm:one-node-transport applied to the @{term:def:path-connectedness} gives the conclusion.
:::

::: {.theorem #thm:one-node-transport title="Parallel transport preserves the lattice labels"}

In the situation of @prop:one-node-family let $\theta$ be a @{term:def:path-connectedness} in $B$ from $b$ to $b'$, and let $\psi_\theta\colon H^2(\widehat X_b,\ZZ)\iso H^2(\widehat X_{b'},\ZZ)$ be the Gauss–Manin @{term:def:transport-and-monodromy/parallel-transport} (@rmk:calculus-flat-analytic). Then $\psi_\theta H_b = H_{b'}$, $\psi_\theta\alpha_b = \alpha_{b'}$, and $\psi_\theta$ intertwines $\widehat\iota_{\Co,b},\widehat\iota_{\mathrm{dP},b}$ with $\widehat\iota_{\Co,b'},\widehat\iota_{\mathrm{dP},b'}$; hence, after markings, there is $\gamma\in\Orth(\lkt)$ with
$$\gamma S_{\Co,b} = S_{\Co,b'},\qquad \gamma S_{\mathrm{dP},b} = S_{\mathrm{dP},b'},\qquad \gamma H_b = H_{b'},\qquad \gamma\alpha_b = \alpha_{b'}.$$
:::

::: {.proof}

@{term:def:transport-and-monodromy/initial-parallel-transport} is an isometry of the @{term:def:stalk/fibres} of $R^2\widehat\pi_*\ZZ$ and is compatible with @{term:def:transport-and-monodromy/flat-sections}, which $c_1(\mathcal H)$ and $[\mathcal D]$ are (@prop:one-node-family, part 4); that gives the first two. The @{term:def:endomorphism-monoid/involutions} act on the total space, so transport intertwines them; a $(+1)$-eigenspace is determined by its @{term:def:endomorphism-monoid/involution}, so the fixed @{term:def:lattice/lattices} go to fixed @{term:def:lattice/lattices}. Choosing markings and composing the transports gives $\gamma$.
:::

::: {.lemma #lem:face-at-H title="Contracted curves and the nef face through $H$"}

In the situation of @prop:one-node-family, on every @{term:def:base-scheme/fibre}, with $\Delta_b$ and the chamber $\mathfrak c_b$ as in @def:coble-kahler-chamber, the following hold:
1. $\alpha_b = \pi_b^*e$, where $e\subset\widehat Y = \Bl_pY$ is the exceptional curve;
2. $\overline{\mathrm{NE}}(\widehat X_b)\cap H_b^\perp = \RR_{\ge0}\alpha_b$, and the classes of the @{term:def:irreducible-closed-subset/irreducible} curves contracted by $\pi_b$ are exactly the positive multiples of $\alpha_b$;
3. the @{term:def:nef-cone} $\mathcal N_b = \overline{\mathrm{NE}}(\widehat X_b)^\vee$ has a unique face $F_b$ whose relative interior contains $H_b$, namely
$$F_b = \set{v\in\mathcal N_b : v\cdot\alpha_b = 0},$$
and $H_b\cdot\gamma>0$ for every curve class $\gamma$ outside the ray $\RR_{\ge0}\alpha_b$;
4. no @{term:not:coxeter-polytope-faces} $\delta^\perp$ with $\delta\in\Delta_b\setminus\set{\alpha_b}$ passes through $H_b$, and the chamber $\mathfrak c_b$ has $H_b$ in its closure and lies on the side $x\cdot\alpha_b>0$.
:::

::: {.proof}

(1) $\pi^{-1}(p)$ is the single node $\hat p$ of $X^\sharp_b$, the cover being ramified there, so the @{term:def:pullback-square} of the [maximal]{.other-sense} ideal of $p$ is [invertible]{.other-sense} on $\widehat X_b$ and $\pi_b$ factors through $\widehat X_b\to\widehat Y = \Bl_pY$, the double cover branched along the @{term:def:strict-transform/proper-transform} $\widetilde B$. The preimage of $e$ is therefore $D_b$, and $D_b\to e$ is the double cover branched at $e\cap\widetilde B$, of @{term:def:degree-line-bundle-curve/degree} $e\cdot\widetilde B = -2e^2 = 2$; being branched, $\pi_b^*e = D_b$, that is $\alpha_b = \pi_b^*e$, and $(\pi_b^*e)^2 = 2e^2 = -2$.
(2) $H_b\cdot C = \OO(1,1)\cdot\pi_b(C)$ with $\OO(1,1)$ @{term:def:ample-line-bundle}, so it vanishes exactly when $\pi_b(C)$ is a point, that is when $C$ is contracted by $\pi_b$. Since $\pi_b$ factors through the finite map $X^\sharp_b\to Y$, which contracts no curve, $C$ is contracted by the resolution $\widehat X_b\to X^\sharp_b$, whose only exceptional curve is $D_b$; so $[C]\in\QQ_{\ge0}\alpha_b$. Passing to the closure of the @{term:def:closed-cone/cone} spanned by curve classes gives the same ray.
(3) For a @{term:def:closed-subset/closed} convex @{term:def:closed-cone/cone} $K$ and $y\in K^\vee$, the set $F = \set{z\in K^\vee : \langle z,x\rangle = 0 \ \text{for all } x\in K \text{ with } \langle y,x\rangle = 0}$ is the smallest face of $K^\vee$ containing $y$, and $y$ lies in its relative interior. Taking $K = \overline{\mathrm{NE}}(\widehat X_b)$, whose @{term:def:metric-dual/dual} @{term:def:closed-cone/cone} is the @{term:def:nef-cone}, and using (2), the defining set is $\RR_{\ge0}\alpha_b$ and $F = F_b$ as displayed. For the last clause: $H_b$ is @{term:def:nef-cone/nef}, so $H_b\cdot\gamma\ge0$ for every curve class, and it vanishes only on the ray by (2).
(4) Let $\delta\in\Delta_b$ have $H_b\cdot\delta = 0$. Writing $\delta = \sum a_iC_i$ over @{term:def:irreducible-closed-subset/irreducible} curves with $a_i>0$ gives $0 = \sum a_i(C_i\cdot H_b)$ with every term non-negative, so each $C_i$ is @{term:def:orthogonal-complement/orthogonal} to $H_b$ and hence, by (2), equal to $D_b$; then $\delta = m\alpha_b$ and $-2 = -2m^2$ forces $m = 1$. So $\delta = \alpha_b$.
$H_b$ is @{term:def:nef-cone/nef}, so it lies in the closure of $\Amp(\widehat X_b)$, and every @{term:def:ample-line-bundle/ample-class} is positive on $\alpha_b$, the class of an effective curve. So the chamber $\mathfrak c_b$, which contains $\Amp(\widehat X_b)$, has $H_b$ in its closure and lies on the side $x\cdot\alpha_b>0$.
:::

::: {.proposition #prop:chamber-pinned title="When the walls do not accumulate at $H$, the labels determine the chamber"}

In the situation of @lem:face-at-H, suppose that there is a convex open neighbourhood $U$ of $H_b$ in the @{term:def:closed-cone/cone} $\mathcal C_b\definedas\mathcal C_{\widehat X_b}$ of @def:coble-kahler-chamber, that meets no @{term:not:coxeter-polytope-faces} $\delta^\perp$ with $\delta\in\Delta_b\setminus\set{\alpha_b}$. Then $\mathfrak c_b$ is the only component of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ whose closure contains $H_b$ and which lies on the side $x\cdot\alpha_b>0$.
:::

::: {.proof}

On $U$ the only @{term:not:coxeter-polytope-faces} is $\alpha_b^\perp$, so $U\setminus\alpha_b^\perp$ is the disjoint union of the convex sets $U_+ = U\cap\set{x\cdot\alpha_b>0}$ and $U_- = U\cap\set{x\cdot\alpha_b<0}$. Each is connected and meets no @{term:not:coxeter-polytope-faces}, so each lies in a single component of the complement of the @{term:not:coxeter-polytope-faces/walls}.
Let $\mathfrak c$ be a component whose closure contains $H_b$ and which lies on the side $x\cdot\alpha_b>0$. Then $\mathfrak c$ meets $U$, and $\mathfrak c\cap U\subseteq U_+$. So $\mathfrak c$ meets $U_+$, and it is the component that contains $U_+$.
By @lem:face-at-H, part 4, $\mathfrak c_b$ is such a component, so $\mathfrak c = \mathfrak c_b$.
:::

::: {.theorem #thm:chamber-pinned-by-labels title="At a member whose Picard lattice is the invariant lattice the chamber is a function of the labels"}

Let $b$ be a one-node member of @prop:one-node-family with $\Pic(\widehat X_b) = S_{\Co,b}$, let $\Delta_b$ and $\mcc_b$ be as in @def:coble-kahler-chamber, and put $\mathcal C_b\definedas\mathcal C_{\widehat X_b}$ as in @prop:chamber-pinned. Then

1. $\Delta_b = \set{\delta\in S_{\Co,b} : \delta^2 = -2,\ H_b\cdot\delta>0}\cup\set{\alpha_b}$, and $\alpha_b$ is the only class of $\Delta_b$ @{term:def:orthogonal-complement/orthogonal} to $H_b$;
2. $\mcc_b = \set{x\in\mathcal C_b : x\cdot\delta>0 \ \text{for every}\ \delta\in\Delta_b}$;
3. every $\psi\in\Orth(S_{\Co,b})$ with $\psi H_b = H_b$ and $\psi\alpha_b = \alpha_b$ satisfies $\psi(\Delta_b) = \Delta_b$ and $\psi(\mcc_b) = \mcc_b$;

and consequently every $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ @{term:def:group-orbit/preserves} $\Delta_b$ and $\mcc_b$. Hence
$$Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc} = Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}.$$
:::

::: {.proof}

*The classes of square $-2$.*
Let $\delta\in S_{\Co,b}$ have $\delta^2 = -2$ and $H_b\cdot\delta>0$.
On a $K3$ surface Riemann–Roch gives $\chi(\delta) = 2+\tfrac12\delta^2 = 1$, and Serre duality gives $h^2(\delta) = h^0(-\delta)$, so $h^0(\delta)+h^0(-\delta) = 1+h^1(\delta)\ge1$; both cannot be positive, since effective divisors of classes $\delta$ and $-\delta$ would sum to an effective divisor linearly equivalent to $0$.
Exactly one of $\pm\delta$ is therefore effective, and it is $\delta$: were $-\delta$ effective, then $H_b\cdot(-\delta)\ge0$ because $H_b$ is @{term:def:nef-cone/nef} (@prop:tuple-of-the-construction, part 3), against $H_b\cdot\delta>0$.
So $\delta\in\Delta_b$, and conversely a class of $\Delta_b$ has square $-2$ and pairs nonnegatively with the @{term:def:nef-cone/nef-class} $H_b$.
If now $\delta\in\Delta_b$ has $H_b\cdot\delta = 0$, write $\delta = \sum_ia_iC_i$ over @{term:def:irreducible-closed-subset/irreducible} curves with $a_i>0$: then $0 = \sum_ia_i(H_b\cdot C_i)$ with every term nonnegative, so $H_b\cdot C_i = 0$ for every $i$ and $C_i\in\RR_{\ge0}\alpha_b$ by @lem:face-at-H, part 2, that is $C_i = k_i\alpha_b$ with $k_i$ a positive integer. An @{term:def:irreducible-closed-subset/irreducible} curve of negative square satisfies $C_i^2 = 2p_a-2\ge-2$ by @{term:not:divisor-adjunction/adjunction}, while $(k_i\alpha_b)^2 = -2k_i^2$, so $k_i = 1$ and $C_i = \alpha_b$; hence $\delta = m\alpha_b$ with $m$ a positive integer, and $-2 = \delta^2 = -2m^2$ forces $m = 1$, while $\alpha_b\in\Delta_b$ by @prop:tuple-of-the-construction, part 3.
This proves (1).

*The chamber.*
By @def:coble-kahler-chamber, $\mcc_b$ is the component of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ that contains $\Amp(\widehat X_b)$; a class of it pairs with a fixed $\delta\in\Delta_b$ with a sign that is constant on the connected set $\mcc_b$, and that sign is positive because $\Amp(\widehat X_b)\subseteq\mcc_b$ and an @{term:def:ample-line-bundle/ample-class} is positive on an effective class.
The set displayed in (2) is convex, contains an @{term:def:ample-line-bundle/ample-class} and meets no @{term:not:coxeter-polytope-faces}, so it lies in a single component, which is then $\mcc_b$.
This proves (2).

*The action.*
The @{term:not:coxeter-polytope-faces/walls} are the hyperplanes $\delta^\perp$ for $\delta$ of square $-2$, a set that every isometry of $S_{\Co,b}$ permutes, so $\psi$ carries components of the complement to components; and it @{term:def:group-orbit/preserves} $\mathcal C_b$, the component of the @{term:not:reflection-groups-sign-convention/positive-cone} containing $H_b$, because $\psi H_b = H_b$.
For $\delta$ in the first piece of (1) one has $(\psi\delta)^2 = -2$ and $H_b\cdot\psi\delta = \psi^{-1}H_b\cdot\delta = H_b\cdot\delta>0$, so $\psi\delta$ lies in that piece; and $\psi\alpha_b = \alpha_b$.
Hence $\psi(\Delta_b)\subseteq\Delta_b$, and applying the same to $\psi^{-1}$ turns this into equality.
Then, by (2),
$$\psi(\mcc_b) = \set{x\in\mathcal C_b : (\psi^{-1}x)\cdot\delta>0 \ \text{for all}\ \delta\in\Delta_b} = \set{x\in\mathcal C_b : x\cdot\psi\delta>0 \ \text{for all}\ \delta\in\Delta_b} = \mcc_b.$$
This proves (3).

For the last assertion: an isometry of $\lkt$ commuting with $I_\Co$ @{term:def:group-orbit/preserves} the $(+1)$-eigenspace of $I_\Co$, which is $S_{\Co,b}$, and hence also its @{term:def:orthogonal-complement/orthogonal-complement} $T_\Co$; fixing $H$ and $\alpha$ it induces $\psi\in\Orth(S_{\Co,b})$ with $\psi H_b = H_b$ and $\psi\alpha_b = \alpha_b$, so (3) applies, and the two centralizers agree because the second condition is then redundant.
:::

::: {.remark #rmk:chamber-pinned-scope title="Picard lattices and effective chambers"}

When $\Pic(\widehat X_b)=S_{\Co,b}$, the @{term:def:effective-irreducible-root/effective-root} set is determined by the labels: it consists of the roots pairing positively with $H_b$, together with $\alpha_b$.

At a member whose Picard @{term:def:lattice/lattice} is larger than $S_{\Co,b}$ the extra classes are not functions of the labels, and they cut the chamber. For $\delta\in\Pic(\widehat X_b)\cap T_\Co$ effective of square $-2$ the @{term:def:reflection-in-a-vector/reflection} $s_\delta$ fixes $H_b$ and $\alpha_b$ and @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions}, since $I_\Co$ and $I_{\mathrm{dP}}$ both act on $\delta\in T_\Co$ by $-1$; it acts trivially on $A_{T_\Co}$, so the pair $(\id_{S_\Co},s_\delta)$ is an element of $Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ (@thm:automorphism-lifting-criterion); and it negates the effective class $\delta$, whose sign is constant and positive on $\mcc_b$, so it @{term:def:group-orbit/preserves} neither $\Delta_b$ nor $\mcc_b$. But no such $\delta$ exists at a member of the construction: by @thm:B24, no @{term:def:period-map/period} of the construction lies on a @{term:not:coxeter-polytope-faces} $\delta^\perp$ of a class of square $-2$ in $T_\Co$, that is $\Pic(\widehat X_b)\cap T_\Co$ contains no class of square $-2$ at any member. The extra classes of the members with larger Picard @{term:def:lattice/lattice} are therefore not of that shape — at the member of @thm:chamber-clause-fails they are the two $H_b$-degree-one components $C_\pm$ of a ruling @{term:def:base-scheme/fibre}, of square $-2$ but with $C_++C_-$ the @{term:def:base-scheme/fibre} class in $S_{\Co,b}$, and $C_+-C_-$ of square $-8$ — and @thm:chamber-subscript-is-a-condition gives a @{term:def:reflection-in-a-vector/reflection} in a class of $T_\Co$ that is *not* algebraic at the member, applied to a class of the member's own Picard @{term:def:lattice/lattice}.
The equality of centralizers in @thm:chamber-pinned-by-labels is therefore a statement about the members whose Picard @{term:def:lattice/lattice} is exactly the @{term:def:invariant_coinvariant_lattices/invariant-lattice}, which exist by @prop:one-node-period-image, part 3; at a member with a larger one the chamber subscript is a genuine condition, and @thm:chamber-subscript-is-a-condition is the element that witnesses it.

:::

::: {.theorem #thm:effective-roots-are-the-h-positive-ones title="At every member the effective classes of square $-2$ are the member's $H$-positive ones, with $\alpha_b$"}

In the situation of @prop:one-node-family, at every member $b$ of the construction,
$$\Delta_b = \set{\gamma\in\Pic(\widehat X_b) : \gamma^2 = -2,\ H_b\cdot\gamma>0}\cup\set{\alpha_b},$$
and $\alpha_b$ is the only class of $\Delta_b$ @{term:def:orthogonal-complement/orthogonal} to $H_b$.

So @thm:chamber-pinned-by-labels, part 1, holds at every member once $S_{\Co,b}$ is replaced by the member's own Picard @{term:def:lattice/lattice}, and the member's arrangement is a function of $H_b$ and $\Pic(\widehat X_b)$ alone.
:::

::: {.proof}

Let $\gamma\in\Pic(\widehat X_b)$ have $\gamma^2 = -2$. If the effective sign of $\pm\gamma$ is $\gamma$ then $H_b\cdot\gamma\ge0$ because $H_b$ is @{term:def:nef-cone/nef} (@prop:tuple-of-the-construction, part 3) and $\gamma$ is a nonnegative combination of effective curves; and if $H_b\cdot\gamma = 0$ then $\gamma = \alpha_b$ by @lem:face-at-H, part 4.

Conversely, let $h\definedas H_b\cdot\gamma>0$. Riemann--Roch gives $h^0(\gamma)+h^0(-\gamma) = 1+h^1(\gamma)\ge1$, and $H_b\cdot(-\gamma) = -h<0$ with $H_b$ @{term:def:nef-cone/nef} excludes $h^0(-\gamma)>0$; so $h^0(\gamma)>0$ and $\gamma$ is effective. This is the argument @thm:chamber-clause-fails runs on its $H$-degree-one classes, and it does not use the @{term:def:degree-line-bundle-curve/degree} beyond its sign.
:::

::: {.theorem #thm:chamber-subscript-is-a-condition title="A label-preserving isometry that moves the chamber"}

Let $b$ be the member of @thm:chamber-clause-fails, with the two $H_b$-degree-one components $C_+,C_-$ of its ruling @{term:def:base-scheme/fibre}, of square $-2$, of sum $C_++C_-\in S_{\Co,b}$, and let $v\definedas C_+-\widehat\iota_{\Co,b}C_+$ be the class of square $-4$ in $T_{\Co,b}\intersect\Pic(\widehat X_b)$ of @thm:direct-period-meets-minus-four (@rmk:chamber-pinned-scope). Then there is a class $\delta\in T_\Co$ of square $-2$ with $v\cdot\delta\neq0$, and for such a class
$$g\definedas s_\delta\;\in\;Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha},\qquad
g\;\notin\;Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}.$$
The restriction $g|_{T_\Co}$ is the identity modulo $2T_\Co$, so it lies in $\ker\rho_{T_\Co}$. The full chamber-preserving restriction @{term:def:codomain-of-a-map/image} is computed in @thm:chamber-subscript-image.

:::

::: {.proof}

*The class $\delta$ exists.* The classes of square $-2$ of $T_\Co$ span $T_\Co\tensor\QQ$, so a nonzero vector of $T_\Co$ pairs nontrivially with one of them, and $v^2 = -4$ makes $v$ nonzero. For the span: write $B\cong\latI_{2,9}$ with $T_\Co = B(2)$ and $B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle$ (@prop:tco-as-twist); the vectors $c_j$ and $u_i + c_1 + c_2$ have square $-1$ in $B$, hence $-2$ in $T_\Co$, and a vector @{term:def:orthogonal-complement/orthogonal} to all of them is @{term:def:orthogonal-complement/orthogonal} to the $c_j$, hence lies in $\langle u_1,u_2\rangle\otimes\QQ$, and @{term:def:orthogonal-complement/orthogonal} to $u_1+c_1+c_2$ and to $u_2+c_1+c_2$, hence @{term:def:orthogonal-complement/orthogonal} to $u_1$ and $u_2$, hence zero.

*$g$ fixes the labels.* The class $\delta$ lies in $T_\Co$, so $s_\delta$ is the identity on $S_\Co$ and, $H$ and $\alpha$ lying in $S_\Co$, fixes both; and $I_\Co$ and $I_{\mathrm{dP}}$ act on $T_\Co$ by $-\id$ (@prop:coble-transcendental, and the action of $I_{\mathrm{dP}}$ computed in @prop:direct-eq-heegner), so both commute with $s_\delta$ and both leave $S_\Co$ invariant, so $g$ @{term:def:commutative-diagram/commutes} with both.

*Discriminant action.* Every pairing in $T_\Co=B(2)$ is @{term:def:even-lattice/even}. Thus for $x\in T_\Co$, $s_\delta(x)-x=(x\cdot\delta)\delta\in2T_\Co$, so $s_\delta|_{T_\Co}\equiv\id\pmod{2T_\Co}$. Since $T_\Co^\vee=\tfrac12T_\Co$, its discriminant action is trivial.

*The class $v$.* $\widehat\iota_{\Co,b}$ covers $\tau$, which carries the ruling @{term:def:base-scheme/fibre} over $x=1$ to the one over $x=-1$ (@thm:direct-period-meets-minus-four, proof), so $C_+$ and $\widehat\iota_{\Co,b}C_+$ lie in disjoint @{term:def:base-scheme/fibres}; $v$ is anti-invariant, hence in $T_\Co$, and $C_++\widehat\iota_{\Co,b}C_+$ is invariant, hence in $S_{\Co,b}$. The class $C_+-C_-$ is not anti-invariant, since $\widehat\iota_{\Co,b}$ does not carry the @{term:def:base-scheme/fibre} over $x=1$ to itself, and it does not lie in $T_\Co$.

*$g$ moves the arrangement.* Write $m\definedas C_+\cdot\delta = \tfrac12 v\cdot\delta$, which is nonzero because $C_++\widehat\iota_{\Co,b}C_+$ lies in $S_{\Co,b}$ and $\delta\perp S_\Co$. Then
$$g(C_+) = C_+ + (C_+\cdot\delta)\,\delta = C_+ + m\delta,$$
again of square $-2$; and it is not a class of $\widehat X_b$: if $C_+ + m\delta$ were algebraic at the member, then $m\delta\in\Pic(\widehat X_b)$ with $m\neq0$, and $\Pic(\widehat X_b)$ being @{term:def:saturation/primitive} in $\lkt$ this would put $\delta$ in it, whereas no @{term:def:period-map/period} of the construction lies on a @{term:not:coxeter-polytope-faces} of a class of square $-2$ in $T_\Co$ (@thm:B24, part 1, @thm:direct-period-misses-root-walls). So $g(C_+)$ is not algebraic at $b$, hence not effective, and $g\Delta_b\neq\Delta_b$.

*$g$ moves the chamber.* Both $\mathfrak c_b$ and $g\mathfrak c_b$ contain $A_b$, since $A = 2H-\alpha$ lies in $S_\Co$, is fixed by $g$ and is @{term:def:ample-line-bundle}. If the two chambers were equal, $g$ would carry each @{term:def:facet-maximal-face/facet} of $\mathfrak c_b$ to a @{term:def:facet-maximal-face/facet}, and the @{term:def:facet-maximal-face/facets} lie in the @{term:not:coxeter-polytope-faces/walls} $\gamma^\perp$ for $\gamma\in\Delta_b$ with the sign fixed by $A$-positivity (@def:coble-kahler-chamber); so $g$ would permute the classes of $\Delta_b$, contradicting the previous paragraph. Hence $g\mathfrak c_b\neq\mathfrak c_b$, that is $g\notin Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}$.
:::

::: {.lemma #lem:known-part-of-the-picard-lattice-at-the-test-member title="A sublattice of $\Pic(\widehat X_{b_\star})$"}

At the member $b_\star$ of @thm:direct-period-meets-minus-four, let $D_{1,\pm}$ be the two components of the ruling @{term:def:base-scheme/fibre} over $x=1$, $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}D_{1,\pm}$ those over $x=-1$, $f\definedas\widehat\pi^*h_1$ the @{term:def:base-scheme/fibre} class, and $v\definedas D_{1,+}-D_{-1,+}$. Then

1. $D_{1,+}+D_{1,-} = D_{-1,+}+D_{-1,-} = f$, $D_{\pm1,\pm}^2=-2$, and $s_0\definedas D_{1,+}+D_{-1,+}\in S_{\Co,b}$;
2. $v\in T_\Co$ has $v^2=-4$, is @{term:def:saturation/primitive}, and has @{term:def:lattice-divisibility/divisibility} $2$ in $T_\Co$;
3. the @{term:def:lattice/lattice} $M\definedas S_{\Co,b}+\ZZ D_{1,+}$ spanned by $S_{\Co,b}$ and the four components is the index-two @{term:def:overlattice} of $S_{\Co,b}\perp\langle v\rangle$ glued by $D_{1,+}=\tfrac12(s_0+v)$, of @{term:def:rank-of-free-module/rank} $12$, @{term:def:signature} $(1,11)$ and $\abs{\det M}=2^{11}$;
4. $M\subseteq\Pic(\widehat X_{b_\star})$ and $T_{\Co,b_\star}\subseteq v^{\perp T_\Co}$, a @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $10$, @{term:def:signature} $(2,8)$ and $\abs{\det}=2^{11}$; so $\rho(\widehat X_{b_\star})\ge12$.

The difference $C_+-C_-$ of the two components over one @{term:def:base-scheme/fibre} is not in $T_\Co$: it is $2D_{1,+}-f$, and its @{term:def:codomain-of-a-map/image} $2D_{-1,+}-f$ is a different class.
:::

::: {.proof}

(1) @thm:direct-period-meets-minus-four and its proof give the components, their squares and $D_{1,+}\cdot D_{1,-}=2$. $\widehat\iota_{\Co,b_\star}$ covers $\tau$, which @{term:def:group-orbit/preserves} the ruling $h_1$, so $f$ is invariant; $s_0$ is invariant because $\widehat\iota_{\Co,b_\star}$ is an @{term:def:endomorphism-monoid/involution} exchanging $D_{1,+}$ and $D_{-1,+}$, and $S_{\Co,b}$ is the @{term:def:invariant_coinvariant_lattices/invariant-lattice}.

(2) $v$ is anti-invariant, so $v\in T_\Co$; $v^2=-4$ and primitivity are @thm:direct-period-meets-minus-four. $T_\Co = B(2)$ with $B$ unimodular (@prop:tco-as-twist), so $v\cdot T_\Co = 2(v'\cdot B)$ for $v=v'$ read in $B$, and $v'$ is @{term:def:saturation/primitive} in $B$, so $v'\cdot B=\ZZ$ and the @{term:def:lattice-divisibility/divisibility} is $2$.

(3) $D_{1,-}=f-D_{1,+}$ and $D_{-1,\pm}$ lie in $S_{\Co,b}+\ZZ D_{1,+}$, and $2D_{1,+}=s_0+v$. $D_{1,+}\notin S_{\Co,b}\perp\langle v\rangle$, since $v\cdot D_{1,+} = -2$ and $\tfrac{v\cdot D_{1,+}}{v^2}=\tfrac12$. So the @{term:def:index} is $2$ and $\abs{\det M}=2^{11}\cdot4/4=2^{11}$, with $\abs{\det S_{\Co,b}}=2^{11}$ (@prop:coble-invariant-lattice).

(4) The components are curves, so $M\subseteq\Pic$; the @{term:not:k3-automorphism-data/transcendental-lattice} is @{term:def:orthogonal-complement/orthogonal} to $v$ and lies in $T_\Co$. $\abs{\det v^{\perp T_\Co}} = \abs{\det T_\Co}\cdot\abs{v^2}/\divisibility(v)^2 = 2^{11}\cdot4/4$.
:::

::: {.lemma #lem:chamber-condition-is-period-condition title="The chamber condition is a linear condition on the period"}

In the situation of @thm:chamber-subscript-is-a-condition, let $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$, let $\omega_b$ be a holomorphic $2$-form on $\widehat X_b$, and put $N_b=\Pic(\widehat X_b)$. For an effective class $\gamma$ of square $-2$, $g\gamma$ is effective if and only if $g^{-1}\omega_b\perp\gamma$. For the actual chamber in $N_b\otimes\RR$ one has the stronger [equivalence]{.other-sense}
$$
g\mathfrak c_b=\mathfrak c_b
\quad\Longleftrightarrow\quad gN_b=N_b
\quad\Longleftrightarrow\quad g^{-1}\omega_b\perp N_b.
$$
:::

::: {.proof}

An @{term:def:effective-irreducible-root/effective-root} $\gamma$ has nonnegative $H_b$-degree. If the @{term:def:degree-line-bundle-curve/degree} is positive and $g\gamma$ is algebraic, Riemann--Roch on the @{term:def:k3-surface/k3-surface} makes one of $\pm g\gamma$ effective, and nefness of $H_b$ excludes the negative sign. Algebraicity is equivalent to $(\omega_b,g\gamma)=(g^{-1}\omega_b,\gamma)=0$. If the @{term:def:degree-line-bundle-curve/degree} is zero then $\gamma=\alpha_b$ by @lem:face-at-H, part 4, and the root label is fixed.

The chamber is nonempty and open in the real Picard space, so an isometry preserving it @{term:def:group-orbit/preserves} that space and hence its intersection with the integral K3 @{term:def:lattice/lattice}, namely $N_b$. Conversely if $gN_b=N_b$ then both $g$ and $g^{-1}$ preserve @{term:def:effective-irreducible-root/effective-roots} by the preceding argument, and $gH_b=H_b$ keeps the positive component fixed; therefore the chamber is preserved. Finally the integral $(1,1)$ criterion identifies $N_b=\omega_b^\perp\cap\lkt$; orthogonality of $g^{-1}\omega_b$ to $N_b$ implies $gN_b\subseteq N_b$. Both sublattices are @{term:def:saturation/primitive} of the same @{term:def:rank-of-free-module/rank}, hence equal. The converse is immediate. Orthogonality to the span of @{term:def:effective-irreducible-root/effective-roots} alone would suffice only if it forced preservation of the Picard space.
:::

::: {.corollary #cor:chamber-preserved-by-picard-stabilizer title="The chamber stabilizer is exactly the Picard stabilizer"}

In the situation of @lem:chamber-condition-is-period-condition, the chamber @{term:def:group-orbit/stabilizer} in the four-label centralizer is exactly the @{term:def:group-orbit/stabilizer} of the member's Picard @{term:def:lattice/lattice}. The finite discriminant @{term:def:codomain-of-a-map/image} in $P$ and the full restriction @{term:def:codomain-of-a-map/image} in $\Orth^+(T_\Co)$ are different questions: @thm:chamber-subscript-image gives a missing restriction [even]{.other-sense} in the @{term:def:discriminant-rep/discriminant-kernel}.
:::

::: {.proof}
This is the preceding [equivalence]{.other-sense}.
:::

## The monodromy of the one-node construction

::: {.corollary #cor:construction-monodromy title="The monodromy of the one-node construction lies in the stabilizer of its lattice labels"}

In the situation of @prop:one-node-family the @{term:def:transport-and-monodromy/monodromy-representation} of $R^2\widehat\pi_*\ZZ$ on $H^2(\widehat X_b,\ZZ)$ lands, after a marking, in the @{term:def:group-orbit/stabilizer} in $\Orth(\lkt)$ of the quadruple $(S_\Co,S_{\mathrm{dP}},H,\alpha)$, that is in the @{term:def:group/group} of isometries that commute with both @{term:def:endomorphism-monoid/involutions} and fix $H$ and $\alpha$.
:::

::: {.proof}

Monodromy is @{term:def:transport-and-monodromy/parallel-transport} (@rmk:calculus-flat-analytic) along @{term:def:based-loop/loops} (@def:loops-suspension), which by @thm:one-node-transport @{term:def:group-orbit/preserves} each of the four pieces.
:::

::: {.corollary #cor:d1-minus-two-half title="The excluded $(-2)$ mirrors"}

In the situation of @prop:one-node-family, every Heegner divisor $\delta^\perp$ with $\delta\in T_\Co$ of square $-2$ lies in the complement of the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}. Thus every such @{term:not:hyperbolic-polytope-setting/mirror}, and hence every $\Gamma^{\mathrm{dir}}_{\Co,2}$-orbit of these @{term:not:hyperbolic-polytope-setting/mirrors}, is excluded.
:::

::: {.proof}

That the @{term:def:codomain-of-a-map/image} meets no such @{term:not:coxeter-polytope-faces} is @thm:B24, part 1, whose statement is exactly that no @{term:def:period-map/period} of the construction lies on $\delta^\perp$ for $\delta$ of square $-2$.
A @{term:not:coxeter-polytope-faces} disjoint from the @{term:def:codomain-of-a-map/image} is a subset of the complement, which is the discriminant; and since this holds for every class of square $-2$, for every @{term:def:group-orbit/orbit} of @{term:not:coxeter-polytope-faces/walls} at least one member — in fact every member — lies in the discriminant.
:::

::: {.proposition #prop:monodromy-contains-root-reflections title="Meridians for the normalized one-node family"}

Use the coefficient normalization at the fixed corner $q\ne p$ in @prop:one-node-family. Let $r\ne p$ be a fixed corner, and let $f_0$ be an invariant section with @{term:def:nodal-curve/ordinary-nodes} precisely at $p,r$, smooth elsewhere and nonzero at the other two corners. Choose the corner monomial $m_r$ with value $1$ at $r$ and $0$ at the other corners, and put $f_s=f_0+s m_r$. For a sufficiently small disc, $[f_s]\in B$ when $s\ne0$. Let $\delta$ be the @{term:def:coble-marked-root/vanishing-class} of the additional node, transported to the reference @{term:def:stalk/fibre}; then $\delta\in T_\Co$ and $\delta^2=-2$.

The positive meridian $s\mapsto s e^{2\pi i\theta}$ has transport
$$
\begin{cases}
-s_\delta & \text{on }T_\Co,\quad r=q,\\
s_\delta & \text{on }T_\Co,\quad r\ne q
\end{cases}
$$
for the normalized family of @prop:one-node-family.
:::

::: {.proof}

The two-node invariant sections exist by @prop:node-count-invariant. The corner monomial @{term:def:group-orbit/preserves} the node at $p$, and smooths the node at $r$ with a nonzero first-order smoothing parameter. Smoothness elsewhere and nondegeneracy at $p$ persist after shrinking the disc.

First use the unnormalized equations $z^2=f_s$ and resolve the persistent node at $p$. The central @{term:def:base-scheme/fibre} has one remaining $A_1$ singularity, at $r$. Its vanishing @{term:def:path-connectedness/sphere} has square $-2$, and the Picard--Lefschetz formula gives transport $s_\delta:x\mapsto x+(x,\delta)\delta$ [@Huy16, author's draft, Chapter 7, §5.4, proof of Proposition 5.5]. In local Morse coordinates, $\iota_\Co$ negates all three coordinates of the vanishing @{term:def:path-connectedness/sphere}. Its restriction to that @{term:def:path-connectedness/sphere} is the antipodal map of $S^2$, of [degree]{.other-sense} $-1$. Thus $\iota_\Co^*\delta=-\delta$, so $\delta\in T_\Co$.

If $r=q$, then $f_s(q)=s$, and the normalized family has equation $z'^2=f_s/s$. Over the double cover on which $\sqrt s$ is single-valued, the @{term:def:isomorphism-of-objects/isomorphism} to the unnormalized family is $z=\sqrt s\,z'$. After one meridian, this @{term:def:isomorphism-of-objects/isomorphism} changes by $\iota_{\mathrm{dP}}$. Since $\iota_{\mathrm{dP}}$ acts as $-\id$ on $T_\Co$, the normalized transport is $-s_\delta$. If $r\ne q$, then $f_s(q)=f_0(q)\ne0$ is constant. Its square root gives an @{term:def:isomorphism-of-objects/isomorphism} over the entire disc, so the transport remains $s_\delta$.
:::

::: {.question #qst:one-node-integral-reflection-monodromy title="Which integral reflections occur in the one-node family's monodromy?"}

For the specified coefficient-normalized family over $B$ in @prop:one-node-family, let $\Gamma_B$ be the @{term:def:codomain-of-a-map/image} of $\pi_1(B,b)$ on $T_\Co$. Is
$$
W(T_\Co)=\langle s_\delta:\delta\in T_\Co,\ \delta^2=-2\rangle
\subseteq\Gamma_B?
$$
For each integral root $\delta$, does a @{term:def:based-loop} of this same family have transport $s_\delta$? Determine the @{term:def:codomain-of-a-map/image} $\Gamma_B\subseteq\Gamma_{\rm lab}$ and whether it contains $-\id_{T_\Co}$. The meridian at the normalization corner in @prop:monodromy-contains-root-reflections gives $-s_\delta$; its @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} alone does not determine either of these integral membership questions.
:::

::: {.theorem #thm:d1-minus-four-half title="The $(-4)$ mirrors met by the period image"}

Let $L\definedas\set{c\in A_{T_\Co} : q_{T_\Co}(c) = 1}$, the level set of @rmk:coble-discriminant-levels, which has $496$ classes, and let $B\subseteq L$ be the $121$ classes that @thm:B24, part 2 carries there and whose @{term:not:coxeter-polytope-faces/walls} the @{term:def:codomain-of-a-map/image} misses.
Then $B\neq L$, and both $B$ and $L\setminus B$ are [stable]{.other-sense} under $\Gamma_{\mathrm{lab}}$ and every memberwise subgroup $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$. They are unions of $P$-orbits (@def:group-orbit). For each class in $L\setminus B$, the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} meets its @{term:not:coxeter-polytope-faces}. In particular, the excluded-wall classes do not meet every $P$-orbit in $L$.
:::

::: {.proof}

*The size.* $|L| = 496$ is the level count of @rmk:coble-discriminant-levels, reproduced from the Gram matrix of $T_\Co = \langle 2\rangle\perp U(2)\perp E_8(2)$ by the record `computations/reports/coble_663-d1-level-orbits.py` and its transcript.
$|B| = 121$ is @thm:B24, part 2.

*The stability.* Use $A=2H-\alpha$, $L_0=I_{1,10}$ and $K=A^{\perp L_0}$ from @thm:B24. The set is
$$
B=\{\gamma_\Co([a/2]):a\in K,\ a^2_{L_0}=-2\}.
$$
Every element of $\Gamma_{\mathrm{lab}}$ has an ambient lift preserving $S_\Co$ and fixing $H,\alpha$, hence fixing $A$. Its action on $S_\Co=L_0(2)$ @{term:def:group-orbit/preserves} $K$ and its roots. Compatibility with the gluing anti-isometry $\gamma_\Co$ therefore @{term:def:group-orbit/preserves} $B$. Since $\rho_{T_\Co}(\Gamma_{\mathrm{lab}})=P$ by @thm:B25, the set $B$ is $P$-stable. Every memberwise direct @{term:def:group/group} is a subgroup of $\Gamma_{\mathrm{lab}}$, so it @{term:def:group-orbit/preserves} $B$ as well.

*The consequence.* Since $121<496$, the $P$-stable complement $L\setminus B$ is nonempty. By @thm:B24, part 2, the missed @{term:not:coxeter-polytope-faces/walls} are exactly those with classes in $B$. Each $P$-orbit in the complement therefore consists of @{term:not:coxeter-polytope-faces} classes met by the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and contains no excluded-wall class.
:::

::: {.corollary #cor:d1-concrete-witness title="An exhibited class of the level set whose wall the image meets"}

Let $v$ be the class of @thm:direct-period-meets-minus-four — a @{term:def:saturation/primitive} class of square $-4$ in $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$, whose @{term:def:period-map/period} lies on $v^\perp$ — and let $L$ and $B$ be as in @thm:d1-minus-four-half. Then

1. the class $[v/2]$ lies in $L$;
2. $[v/2]\notin B$, and its @{term:def:group-orbit/orbit} under $P = \gamma_\Co P_{S_\En}\gamma_\Co^{-1}$ lies in $L\setminus B$;
3. every class of that @{term:def:group-orbit/orbit} has its @{term:not:coxeter-polytope-faces} met by the @{term:def:codomain-of-a-map/image}.

Thus $L\setminus B$ contains the whole $P$-orbit of $[v/2]$.
:::

::: {.proof}

(1) $v^2 = -4$ gives $q_{T_\Co}([v/2]) = v^2/4 = -1\equiv1\pmod 2$, so $[v/2]$ lies at the level $1$ (@prop:coble-transcendental for the normalization of $q$).

(2) The @{term:def:period-map/period} of $b_\star$ lies on $v^\perp$ (@thm:direct-period-meets-minus-four), so $v^\perp$ is met by the @{term:def:codomain-of-a-map/image}; but the @{term:not:coxeter-polytope-faces/walls} the @{term:def:codomain-of-a-map/image} misses are exactly the @{term:not:coxeter-polytope-faces/walls} of the classes of $B$ (@thm:B24, part 2, as @thm:d1-minus-four-half uses it). So $[v/2]\notin B$, and $B$ being [stable]{.other-sense} under $P$ (@thm:d1-minus-four-half), the @{term:def:group-orbit/orbit} of $[v/2]$ misses $B$ too.

(3) is the argument of @thm:d1-minus-four-half: a class of $L\setminus B$ has a @{term:not:coxeter-polytope-faces} the @{term:def:codomain-of-a-map/image} meets.
:::

The $P$-orbits on $L$ have sizes $240,135,120,1$ (`computations/reports/coble_663-d1-level-orbits.py`). Since $B$ is invariant and has cardinality $121$, it is the union of the two smallest @{term:def:group-orbit/orbits}: $121=120+1$ is the only subset sum of these four @{term:def:group-orbit/orbit} sizes with that value. The geometric witness in @cor:d1-concrete-witness is the class $[v/2]\in L\setminus B$ from @thm:direct-period-meets-minus-four.

## The del Pezzo invariant lattice and the del Pezzo slots

::: {.proposition #prop:det-saturation-del-pezzo title="The del Pezzo invariant lattice is the flat lattice, index one"}

Let the branch curve $B$ have at most one node, at a $\tau$-fixed point $p$ and with @{term:def:polarization/nondegenerate} quadratic part there, and be otherwise smooth.

1. If $B$ has one node, let $\widehat X_b$ be the resolved @{term:def:k3-surface/k3-surface} of @prop:del-pezzo-type-on-the-resolution, the double cover of $\widehat Y = \Bl_p(\PP^1\times\PP^1)$ branched along the smooth @{term:def:strict-transform/proper-transform} $\widetilde B$, with $e_b = \widehat\pi^*h_1$, $f_b = \widehat\pi^*h_2$ the ruling @{term:def:pullback-square/pullbacks} and $D_b = \widehat\pi^*e$ the exceptional $(-2)$-curve. Then
$$S_{\mathrm{dP},b}=H^2(\widehat X_b,\ZZ)^{\widehat\iota_{\mathrm{dP}}=+1}
=\Lambda\definedas\langle e_b,f_b,[D_b]\rangle\cong U(2)\perp\langle-2\rangle,\qquad \det S_{\mathrm{dP},b} = 8,$$
and the index-$2$ @{term:def:overlattice} $U\perp\langle-2\rangle$ (determinant $2$) does not occur. In particular every $I_{\mathrm{dP}}$-invariant class pairs evenly with each ruling class.
2. If $B$ is smooth, then $S_{\mathrm{dP}} = \pi^*H^2(Y,\ZZ)\cong U(2)$.
:::

::: {.proof}

Write $L\definedas H^2(\widehat X_b,\ZZ)$ and $S\definedas S_{\mathrm{dP},b}$, and prove (1); the proof of (2) is the same with $\widehat Y$ replaced by $Y$ and $D_b$ omitted.

Step 1 (@{term:def:index} bound). $S$ is @{term:def:even-bilinear-form/even} and @{term:def:saturation/primitive} in $L$. Since $\widehat\pi$ is finite @{term:def:flat-morphism/flat} of @{term:def:degree-of-finite-morphism/degree} $2$, the transfer formula $\widehat\pi^*\widehat\pi_* = 1+\widehat\iota_{\mathrm{dP}}^*$ sends $x\in S$ to $2x = \widehat\pi^*\widehat\pi_*x\in\widehat\pi^*H^2(\widehat Y,\ZZ) = \Lambda$. So $2S\subseteq\Lambda\subseteq S$, the two @{term:def:lattice/lattices} have equal @{term:def:rank-of-free-module/rank}, and $[S:\Lambda]^2$ divides $\det\Lambda = 8$; hence $[S:\Lambda]\in\set{1,2}$.

Step 2 (what @{term:def:index} $2$ would impose). Suppose $[S:\Lambda]=2$. Pick $z\in S\setminus\Lambda$ and write $2z=ae_b+bf_b+cD_b$ with $a,b,c\in\ZZ$. Then $z^2=ab-\tfrac{c^2}2$. Integrality of $z^2$ forces $c$ [even]{.other-sense}, and evenness of $S$ forces $ab$ [even]{.other-sense}. If $a$ and $b$ are both [even]{.other-sense} then $z\in\Lambda$, contrary to the choice. Hence exactly one of $a,b$ is [odd]{.other-sense}, and exactly one of $e_b/2,f_b/2$ lies in $S$; in particular $e_b\in2L$ or $f_b\in2L$.

*Step 3 (no ruling line lies in $B$).* Let $M$ be a line of either ruling of $Y$, and suppose $B = M+B'$. Then $M\cdot B' = 4$, and every point of $M\cap B'$ is a singular point of $B$. The point $p$ is an @{term:def:nodal-curve}, so if $p\in M$ then $M$ and $B'$ are the two branches of $B$ at $p$ and meet there with intersection multiplicity $1$. So $M\cap B'$ contains a point other than $p$, and $B$ has a second singular point, a contradiction.

Step 4 (each @{term:def:base-scheme/fibre} is a reduced divisor). The @{term:def:linear-system-divisors/linear-system} $|e_b|$ is base-point [free]{.other-sense}, because $e_b=\widehat\pi^*h_1$ and $|\OO_Y(1,0)|$ is base-point [free]{.other-sense}; let $\varphi\colon\widehat X_b\to\PP^1$ be the fibration it defines. Its @{term:def:base-scheme/fibres} are $\widehat\pi^*M'$ for the members $M'$ of $|h_1|$ on $\widehat Y$. These are reduced divisors: the @{term:def:strict-transform/proper-transforms} of the lines of the first ruling not through $p$ and, for the line $M_p$ through $p$, the divisor $\widetilde M_p+e$. No component of them lies in $\widetilde B$: a @{term:def:strict-transform/proper-transform} of a line does not by Step 3, and $e$ does not because $e\cdot\widetilde B = 2$. So $\widehat\pi$ is étale over the generic point of each component, and $\widehat\pi^*M'$ is reduced. So every component of every @{term:def:base-scheme/fibre} of $\varphi$ has multiplicity $1$.

Step 5 (the ruling classes are @{term:def:saturation/primitive} in $L$). Suppose $e_b = 2\eta$ with $\eta\in L$; then $\eta\in\mathrm{NS}(\widehat X_b)$, since $e_b$ is of type $(1,1)$. Then $\eta^2=0$, $\eta\cdot e_b=0$ and $\eta\cdot f_b=1$. Since $(-\eta)\cdot f_b=-1<0$ and $f_b$ is @{term:def:nef-cone/nef}, $h^0(-\eta)=0$; Riemann–Roch on the @{term:def:k3-surface/k3-surface} then gives $h^0(\eta)\ge2$, so let $E\in|\eta|$. Each component of $E$ lies in a @{term:def:base-scheme/fibre} of $\varphi$, because $\eta\cdot e_b=0$ and $e_b$ is @{term:def:nef-cone/nef}. @{term:def:group/initial-group} the components by @{term:def:base-scheme/fibre}, $E=\sum_v E_v$ with disjoint supports. Then $\sum_vE_v^2 = E^2 = 0$ and each $E_v^2\le0$ by Zariski's lemma, so each $E_v^2 = 0$, and Zariski's lemma gives $E_v=q_vF_v$ with $q_v\in\QQ_{\ge0}$. By Step 4 every coefficient of $F_v$ is $1$, so $q_v\in\ZZ_{\ge0}$. But then
$$1=\eta\cdot f_b=\sum_v q_v\,(e_b\cdot f_b)=2\sum_v q_v,$$
which is impossible. Hence $e_b$ is @{term:def:saturation/primitive} in $L$, and the same argument with the rulings exchanged shows that $f_b$ is @{term:def:saturation/primitive}.

*Conclusion.* By Step 5 neither $e_b/2$ nor $f_b/2$ lies in $L$, so by Step 2 the @{term:def:index} is not $2$, and $[S:\Lambda]=1$ by Step 1.
:::

::: {.proposition #prop:node-count-invariant title="The number of $\tau$-fixed nodes is an invariant of the tuple"}

Let $f,f'$ be $\tau$-invariant sections of $\OO_Y(4,4)$ whose branch curves have exactly $k$, respectively $k'$, @{term:def:nodal-curve/ordinary-nodes} at $\tau$-fixed points and are otherwise smooth with @{term:def:polarization/nondegenerate} quadratic part at those points, and let $\mathfrak L,\mathfrak L'$ be the tuples @prop:tuple-of-the-construction attaches to them. Then $\mathfrak L$ and $\mathfrak L'$ are conjugate in $\Orth(\lkt)$ only if $k = k'$. Both $k = 1$ and $k = 2$ occur.
:::

::: {.proof}

A conjugation preserving the labels carries $I_{\mathrm{dP}}$ to $I'_{\mathrm{dP}}$, and conjugate @{term:def:endomorphism-monoid/involutions} have isometric @{term:def:invariant_coinvariant_lattices/invariant-lattices}, of @{term:def:rank-of-free-module/ranks} $k+2$ and $k'+2$ by @prop:tuple-of-the-construction; hence $k = k'$.

For the occurrence: the value of a $\tau$-invariant section at the $\tau$-fixed point $([1:0],[1:0])$ is the coefficient of $x_0^4y_0^4$, and correspondingly $x_0^4y_1^4$, $x_1^4y_0^4$, $x_1^4y_1^4$ at the other three fixed points. These four monomials are independent, and every other invariant monomial vanishes at all four points, so the conditions $f(p) = 0$ at chosen fixed points and $f\neq0$ at the others are independent hyperplane conditions in the $\bP^{12}$ of @sec-invariant-system. By @lem:node-condition the general member of each stratum has an @{term:def:nodal-curve} at each chosen fixed point; degeneracy of the quadratic part there and nodes elsewhere are proper @{term:def:closed-subset/closed} conditions, so the general member has neither. Taking one, respectively two, chosen points gives $k = 1$ and $k = 2$.
:::

::: {.proposition #prop:rank-two-slot-boundary title="The rank-two del Pezzo slot"}

In the notation of @prop:no-rank-one-automorphism let $\rank(S\cap S') = 2$.
Then $S\cap S' = S'$, so $S'\subseteq S$; taking @{term:def:descent-class/isotropic-classes} $a_1,a_2$ of $S'\cong U(2)$ with $a_1\cdot a_2 = 2$, one has $H = \pm(a_1+a_2)$, and $\alpha = p(a_1-a_2)+\beta$ with $\beta\perp S'$ and $p\in\bQ$ satisfies:
1. $\beta\in S\otimes\bQ\cap H^{\perp}$, which is @{term:def:definiteness/negative-definite}, so $\beta^2\le0$; and $\beta^2 = -2+4p^2$, so $p^2\le\tfrac12$; since $\alpha\cdot a_1 = -2p\in\bZ$, this leaves $\alpha\cdot a_1\in\set{-1,0,1}$.
2. $\iota'(\alpha) = -\alpha$ exactly when $\alpha\cdot a_1 = 0$, and in that case no automorphism of $\widetilde X$ induces $\iota'$.
3. In the marking of @prop:coble-cover-marking, $S' = \langle f^*F_1,f^*F_2\rangle$ and $\alpha\cdot f^*F_1 = \alpha\cdot f^*F_2 = 0$, so no automorphism of $X$ induces the rank-two slot.
:::

::: {.proof}

$\rank(S\cap S') = 2 = \rank S'$ and $S\cap S'$ is @{term:def:saturation/saturated} in $S'$, so the two coincide and $S' = \langle a_1,a_2\rangle$ with $a_i$ @{term:def:isotropic-subspace/isotropic} and $a_1\cdot a_2 = 2$. Writing $H = ma_1+na_2$ gives $H^2 = 4mn = 4$, so $(m,n) = \pm(1,1)$.
Decompose $\alpha$ over $\bQ$ as $\alpha = (pa_1+qa_2)+\beta$ with $\beta\perp S'$; then $\alpha\cdot H = 2(p+q) = 0$, so $q = -p$ and the $S'$-component of $\alpha$ is $p(a_1-a_2)$, of square $-4p^2$; the cross terms with $\beta$ vanish, so $\beta^2 = \alpha^2+4p^2 = -2+4p^2$.
$\beta$ lies in $S\otimes\bQ$ and is @{term:def:orthogonal-complement/orthogonal} to $H$, so $\beta^2\le0$ by the proof of @prop:no-rank-one-automorphism, giving $p^2\le\tfrac12$; and $\alpha\cdot a_1 = -2p$ is an integer because both classes lie in the @{term:def:lattice/lattice}, leaving $\alpha\cdot a_1\in\set{-1,0,1}$.
Since $\iota'$ is $\id$ on $S'$ and $-\id$ on $S'^{\perp}$, $\iota'(\alpha) = p(a_1-a_2)-\beta$, which equals $-\alpha$ exactly when $p = 0$, that is exactly when $\alpha\cdot a_1 = 0$. The effectivity argument of @prop:no-rank-one-automorphism then shows that no automorphism induces $\iota'$.
(3) By @lem:rank-two-slot-unique, $S' = \langle f^*F_1,f^*F_2\rangle$. In the @{term:def:based-module} of @prop:coble-cover-marking, $\alpha\cdot f^*F_1 = (3e_0-\Sum_{i\le10}e_i)\cdot(3e_0-\Sum_{i\le9}e_i) = 18-18 = 0$, and the same computation gives $\alpha\cdot f^*F_2 = 0$. So part 2 applies, as @cor:no-del-pezzo-involution-coble-cover also shows.
:::

::: {.proposition #prop:rank-one-slot-hodge-locus title="The periods at which the rank-one slot is a Hodge isometry"}

Let $t$, $b$ and $J$ be as in @prop:rank-one-slot. Let $X$ be a @{term:def:k3-surface/k3-surface} with a marking $H^2(X,\ZZ)\iso\lkt$ under which $S_\Co\subseteq\Pic(X)$, and let $\omega$ span $H^{2,0}(X)$.
Then $2t\in T_\Co$ and $(2t)^2 = -4$, and $J$ is a @{term:not:k3-automorphism-data/hodge-isometry} of $H^2(X,\ZZ)$ if and only if $\omega\cdot 2t = 0$, that is, if and only if $2t\in\Pic(X)$.
The @{term:def:orthogonal-complement/orthogonal-complement} $(2t)^{\perp T_\Co}$ has @{term:def:rank-of-free-module/rank} $10$ and @{term:def:signature} $(2,8)$.
:::

::: {.proof}

By @prop:rank-one-slot, part 2, and its proof, $t\in T_\Co^{\#} = \tfrac12T_\Co$ and $t^2 = -1$; so $2t\in T_\Co$ and $(2t)^2 = -4$.
$J$ is a @{term:not:k3-automorphism-data/hodge-isometry} exactly when $J\omega\in\CC\omega$. Since $J$ is an @{term:def:endomorphism-monoid/involution}, the scalar is $\pm1$.
The scalar $+1$ is impossible: then $\omega$ and $\bar\omega$ lie in the $(+1)$-eigenspace $\langle H,b\rangle\otimes\CC$, so the @{term:def:definiteness/positive-definite} real $2$-plane spanned by $\operatorname{Re}\omega$ and $\operatorname{Im}\omega$ lies in $\langle H,b\rangle\otimes\RR$, which has @{term:def:signature} $(1,1)$.
The scalar $-1$ holds exactly when $\omega\perp\langle H,b\rangle$. Since $H\in S_\Co\subseteq\Pic(X)$, $\omega\cdot H = 0$, and so $\omega\cdot b = \omega\cdot(\tfrac12H+t) = \omega\cdot t$. Hence $J$ is a @{term:not:k3-automorphism-data/hodge-isometry} exactly when $\omega\cdot 2t = 0$, and by the Lefschetz theorem on $(1,1)$-classes an integral class @{term:def:orthogonal-complement/orthogonal} to $\omega$ lies in $\Pic(X)$.
$T_\Co$ has @{term:def:signature} $(2,9)$ and $2t$ has negative square, so its @{term:def:orthogonal-complement/orthogonal-complement} in $T_\Co$ is @{term:def:polarization/nondegenerate} of @{term:def:rank-of-free-module/rank} $10$ and @{term:def:signature} $(2,8)$.
:::
