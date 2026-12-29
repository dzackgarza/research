# Direct Coble geometry from invariant $(4,4)$ curves {#sec-projective-coble}

## The invariant linear system {#sec-invariant-system}

The vector space $H^0\qty{Y,\mathcal O_Y(4,4)}^\tau$ has @{term:def:based-module} the monomials whose two affine [exponents]{.other-sense} have [even]{.other-sense} sum.
It has dimension $13$, so its projectivization is $\bP^{12}$.

Fix a $\tau$-fixed point $p\in Y$.
Choose local coordinates $(x,y)$ centered at $p$.
An invariant local equation has the form

$$
f(x,y)
 =a_{00}+a_{20}x^2+a_{11}xy+a_{02}y^2
  +\text{terms of degree at least }4.
$$

There are no linear terms.

::: {.lemma #lem:node-condition title="node condition"}
The curve $B=(f=0)$ has an @{term:def:nodal-curve} at $p$ if and only if $a_{00}=0$ and $a_{11}^2-4a_{20}a_{02}\ne0$.
:::

::: {.proof}
The first condition says that $p\in B$.
Invariance kills the linear part.
The second condition says that the quadratic tangent [cone]{.other-sense} is @{term:def:polarization/nondegenerate}.
This is the analytic criterion for an [ordinary]{.other-sense} plane node.
:::

## Toric interpretation {#sec-coble-toric-model}

Let $Q$ be the square polytope of $\mathcal O_Y(4,4)$.
The quotient $W=Y/\tau$ is the toric surface defined by the same rational polygon but with character @{term:def:toric-lattice} $\bZ^2_{\mathrm{ev}} =\{(a,b)\in\bZ^2:a+b\in2\bZ\}$.

The invariant monomials are precisely the @{term:def:lattice/lattice} points of $Q$ in this @{term:def:even-lattice/even} sublattice.
If $P$ is the pyramid over $Q$ with apex corresponding to $z^2$, the K3 hypersurface is defined in the toric threefold $V_P$.
The quotient by the sign @{term:def:endomorphism-monoid/involution} uses the character @{term:def:toric-lattice}

$$
\bZ^3_{\mathrm{ev}}
 =\{(a,b,c)\in\bZ^3:a+b+c\in2\bZ\}.
$$

Passing through a chosen torus-fixed point is the vanishing of the coefficient of the corresponding vertex monomial.
The nondegeneracy of the quadratic part is the local node condition of @lem:node-condition.

## The nodal K3 cover and the Coble quotient {#sec-cover-quotient}

Let $X^\sharp=\{z^2=f(x,y)\}\too Y$.

Then $X^\sharp$ has an $A_1$-singularity over $p$.
The @{term:def:endomorphism-monoid/involutions}

$$
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
\qquad
\iota_{\Co}(x,y,z)=(-x,-y,-z)
$$

commute.
The first is the del Pezzo deck @{term:def:endomorphism-monoid/involution}.
The second fixes the $A_1$-point.

::: {.proposition #prop:local-quarter title="local Coble quotient"}
The quotient $X^\sharp/\iota_{\Co}$ has a singularity of type $\frac{1}{4}(1,1)$ at the @{term:def:codomain-of-a-map/image} of the node.
:::

::: {.proof}

The node of the branch curve lifts to an $A_1$ singularity of the double cover, so
$$
X^\sharp_{\mathrm{an}}\cong\{xy-z^2=0\}\subseteq\bC^3
$$
at the preimage of the node.
The map $\bA^2_{u,v}\to\{xy-z^2=0\}$, $(u,v)\mapsto(u^2,v^2,uv)$, is surjective with @{term:def:injective-map/fibres} the @{term:def:group-orbit/orbits} of $(u,v)\mapsto(-u,-v)$, so $\{xy-z^2=0\}\cong\bA^2_{u,v}/\{\pm1\}$.

The @{term:def:endomorphism-monoid/involution} $\iota_{\Co}$ acts by $(x,y,z)\mapsto(-x,-y,-z)$ on the node $\{xy=z^2\}$.
Its two lifts to $\bA^2_{u,v}$ are $(u,v)\mapsto(iu,iv)$ and $(u,v)\mapsto(-iu,-iv)$. They differ by the @{term:def:kernel-cokernel} $\{\pm1\}$, and both send $(u^2,v^2,uv)$ to $(-u^2,-v^2,-uv)$.

Composing the two quotients gives $\bA^2/\mu_4$ acting by $(u,v)\mapsto(\zeta u,\zeta v)$ for $\zeta^4=1$, which is the [cyclic]{.other-sense} quotient singularity $\frac14(1,1)$.
So the quotient has a $\frac14(1,1)$ point at the @{term:def:codomain-of-a-map/image} of the node, and that is the only singular point arising from the node because the action is @{term:def:free-group-action/free} away from the origin of $\bA^2$.
:::

## Equivariant smoothing {#sec-equivariant-smoothing}

Start with an invariant branch curve whose only singularity is an @{term:def:nodal-curve} at $p$ and which avoids the other three fixed points. Vary the coefficient $a_{00}$ in a one-parameter family near $0$.
For $a_{00}\ne0$, the branch curve avoids the fixed point $p$, the K3 cover is smooth near the corresponding @{term:def:base-scheme/fiber}, and the @{term:def:endomorphism-monoid/involution} $\iota_{\Co}$ has no fixed point over $p$.
If the branch curve avoids all four $\tau$-fixed points, then the same fixed-point calculation shows that $\iota_{\Co}$ is fixed-point [free]{.other-sense}.
Its quotient is an @{term:def:enriques-surface}.

::: {.proposition #prop:explicit-smoothing title="explicit Coble-to-Enriques smoothing"}
The invariant $(4,4)$ family obtained by varying $a_{00}$ gives an explicit equivariant smoothing of the @{term:def:singular-coble} to Enriques quotients.
:::

::: {.proof}

By @prop:local-quarter the singular quotient is $\bA^2/\mu_4$ of type $\frac14(1,1)$ at the @{term:def:codomain-of-a-map/image} of the node, and the smoothing is the family obtained by restoring the constant term killed there.
The @{term:def:polarization/nondegenerate} quadratic part gives a smoothing of the node when $a_{00}\ne0$ is sufficiently small. Smoothness away from $p$ and avoidance of the other three fixed points are open conditions, so after shrinking the parameter neighbourhood the branch curve is smooth and avoids all four fixed points for every nonzero parameter. The K3 cover $X$ is then smooth and $\iota_{\Co}$ acts freely. For the étale quotient $\pi:X\to S$, the identity $\pi^*K_S=K_X\sim0$ and the @{term:not:lattice-basic-invariants} give $2K_S\sim0$. Trace [splits]{.other-sense} $H^1(S,\OO_S)$ into $H^1(X,\OO_X)=0$, so $q(S)=0$. Moreover $H^0(S,K_S)=H^0(X,K_X)^{\iota_\Co}=0$, since the @{term:def:endomorphism-monoid/involution} is nonsymplectic. Thus $K_S\not\sim0$, and $S$ is Enriques.
The double-cover algebra is @{term:def:finite-locally-free-module/locally-free} of @{term:def:finite-locally-free-module/rank} two over the fixed smooth quotient surface, hence @{term:def:flat-morphism/flat} over the parameter disc. The @{term:def:endomorphism-monoid/involution} acts over that disc. Its invariant algebra is a direct summand by the Reynolds operator $\frac12(1+\iota_{\Co})$, so the quotient family is @{term:def:flat-morphism/flat} as well. Its central @{term:def:base-scheme/fibre} is the singular quotient of @prop:local-quarter and its nonzero @{term:def:base-scheme/fibres} are the Enriques quotients just identified.
:::

## Dimension and coverage {#sec-projective-coverage}

The @{term:def:projective-action/projective} invariant @{term:def:linear-system-divisors/linear-system} has dimension $12$.
Imposing $a_{00}=0$ gives a hyperplane, and the connected centralizer of $\tau$ in $\Aut(Y)$ has dimension $2$.
Thus the expected moduli dimension is $12-1-2=9$.
This dimension is a necessary constraint; the @{term:def:replete-subcategory/essential-image} also depends on the [exact]{.other-sense} @{term:def:period-map/period} loci and automorphism data.

The finite symmetry @{term:def:group/group} permutes the four fixed points.

::: {.lemma #lem:direct-presented-quotient title="The presented cover stack and its deck rigidification"}

Let $Y=\PP^1\times\PP^1$, $\tau(x,y)=(-x,-y)$, $G=C_{\Aut(Y)}(\tau)$ and $L=\OO_Y(2,2)=\omega_Y^{-1}$, with its @{term:def:canonical-bundle/canonical} linearization. For each $\tau$-fixed point $p$, take the open subset of the hyperplane of invariant $(4,4)$ sections vanishing at $p$ whose members have an @{term:def:nodal-curve} at $p$ and are smooth elsewhere. Let $U$ be the disjoint union of these four @{term:def:projective-variety/projective} loci and $V^\circ$ its affine @{term:def:closed-cone/cone}. Set
$$
\widetilde G=G\times\GG_m,\qquad (g,t)\cdot f=t^2(g\cdot f).
$$
Then:

1. The substitution of $t$ times the lift of $g$ for the cover coordinate carries $z^2=f$ to $z^2=t^2(g\cdot f)$. The projection $\widetilde G\to G$ has @{term:def:kernel-cokernel} $\{1\}\times\GG_m$, while the isogeny $(g,t)\mapsto(g,t^2)$ to $G\times\GG_m$ has @{term:def:kernel-cokernel} $\langle(1,-1)\rangle\cong\mu_2$. This @{term:def:kernel-cokernel} acts on the double cover by its deck @{term:def:endomorphism-monoid/involution}.
2. Over a @{term:def:calculus-integrable/complex-scheme} $T$, an @{term:def:isomorphism-of-objects/isomorphism} between the presented covers of $f,f'\in V^\circ(T)$ that covers $g\in G(T)$ and intertwines their deck @{term:def:endomorphism-monoid/involutions} is given by a unique pair $(g,t)$ satisfying $f'=t^2(g\cdot f)$. Thus its arrow sheaf is
$$
\{(g,t)\in\widetilde G_T:f'=t^2(g\cdot f)\}.
$$
The vertical arrows satisfy $f'=t^2f$; at one fixed equation they are the deck @{term:def:group/group}. Both $g$ and $t$ vary over the @{term:def:base-scheme/base}.
3. The groupoid of sections $f\in V^\circ(T)$, their cover algebras $\OO_{Y_T}\oplus L_T^{-1}$ with multiplication given by $f$, and these covering arrows has fppf stackification $[V^\circ/\widetilde G]$.
4. The induced @{term:def:cells/morphism}
$$
[V^\circ/\widetilde G]\longrightarrow[V^\circ/(G\times\GG_m)]=[U/G]
$$
is a $\mu_2$-gerbe. Consequently $[U/G]$ is the deck rigidification of the presented cover stack.
5. In coordinates with the node at $(0,0)$, write $f=\sum a_{ij}x^iy^j$. On the nonempty open subset where $a_{20}a_{11}a_{02}a_{40}a_{04}\ne0$ and $a_{40}a_{02}^2/(a_{04}a_{20}^2)\notin\{1,-1\}$, the @{term:def:projective-action/projective} @{term:def:group-orbit/stabilizer} in $G$ is $\langle\tau\rangle$. The inertia @{term:def:group/groups} of $[U/G]$ and $[V^\circ/\widetilde G]$ there are respectively $\mu_2$ and $(\ZZ/2)^2$.
:::

::: {.proof}
The cover algebra has [even]{.other-sense} summand $\OO_{Y_T}$ and [odd]{.other-sense} summand $L_T^{-1}$. An @{term:def:isomorphism-of-objects/isomorphism} over $g$ restricts to $g^*$ on the [even]{.other-sense} summand. The @{term:def:canonical-bundle/canonical} linearization identifies the two [odd]{.other-sense} lines, so its [odd]{.other-sense} component differs from that lift by a unit on $Y\times T$. Since the projection $Y\times T\to T$ has structure-sheaf direct [image]{.other-sense} $\OO_T$ universally, that unit belongs to $\Gamma(T,\OO_T^\times)$. Compatibility with multiplication gives precisely the relation in (2), in the action convention of (1). The action groupoid and its stackification give (3). The @{term:def:kernel-cokernel} of the isogeny acts trivially on $V^\circ$, while $V^\circ\to U$ is the scalar $\GG_m$-torsor; this proves (4), with the root-gerbe description of @prop:coble-cover-root-gerbe.

For (5), an element of $C_{\operatorname{PGL}_2}([-1])$ has the form $z\mapsto sz$ or $z\mapsto s/z$. A @{term:def:group-orbit/stabilizer} of $[f]$ fixes its unique node. Hence, after placing the node at $(0,0)$, neither component can be an inversion. Without exchanging the factors, [comparison]{.other-sense} of the coefficients at $(2,0),(1,1),(0,2),(4,0),(0,4)$ gives
$$
s^2=st=t^2=s^4=t^4=\lambda,
$$
where $\lambda$ is the @{term:def:projective-action/projective} scalar. Therefore $s=t=\pm1$ and $\lambda=1$. With the factors exchanged, write the map as $(x,y)\mapsto(ay,bx)$. The same [comparisons]{.other-sense} give $\lambda=ab$, $\lambda^2=a^2b^2=a^4b^4$, hence $\lambda^2=1$, and elimination gives
$$
\frac{a_{40}a_{02}^2}{a_{04}a_{20}^2}=\lambda.
$$
The stated inequality excludes this case. Its conditions define a nonempty open subset of the @{term:def:irreducible-closed-subset/irreducible} one-node hyperplane locus, so the @{term:def:group-orbit/stabilizers} have the stated generic values.

The dependence on the @{term:def:base-scheme/base} is visible over $T=\Spec\bC[u,u^{-1}]$. The automorphism $(x,y)\mapsto(ux,y)$ belongs to $G(T)$. For a fixed equation $f$ in the open set of (5), the covers $z^2=f$ and $z^2=uf$ become isomorphic after adjoining $\sqrt u$. An @{term:def:isomorphism-of-objects/isomorphism} over $T$ would give $uf=t^2(g\cdot f)$, forcing $g$ to take values in the constant @{term:def:group-orbit/stabilizer} $\langle\tau\rangle$. Since $T$ is connected and $\tau\cdot f=f$, this gives $t^2=u$, impossible in $\bC[u,u^{-1}]^\times$. Thus their Isom sheaf is locally nonempty but has no section over $T$.
:::

::: {.lemma #lem:ten-a1-negative-four-mirrors title="At most $45$ square-$(-4)$ discriminant classes occur among the mirrors of the classical arrangement"}

In the notation of @lem:d2-arrangement-classes let $\mathcal C_{10A_1}\subset A_{T_\Co}$ be the set of classes $[v/2]$ of those @{term:def:saturation/primitive} $v\in T_\Co$ of square $-4$ for which $v^\perp\cap D^+$ is one of the @{term:not:hyperbolic-polytope-setting/mirrors} of the nodal-sextic arrangement $\mathcal H_{10A_1}$. Then
$$
\abs{\mathcal C_{10A_1}}\le 45=\binom{10}{2}.
$$
:::

::: {.proof}

A square-$(-4)$ @{term:not:hyperbolic-polytope-setting/mirror} of $\mathcal H_{10A_1}$ is cut by a projected root $\gamma$ of square $-4$ (@lem:d2-arrangement-classes), and $\gamma^2=-8+2\sum_in_i^2$ with $\lambda=\sum_in_i\ell_i$. So $\sum_in_i^2=2$, which forces $n_i\in\{\pm1\}$ at exactly two distinct indices and $n_k=0$ elsewhere.

The gluing identifies $[\lambda/2]\in A_M$ with $[\gamma/2]\in A_Q$ under the fixed anti-isometry, so it is enough to count the classes $[\lambda/2]$. Now $M=\langle H\rangle\perp L$ with $H^2=2$ and $L=A_1^{\oplus10}$ spanned by the $\ell_i$ of square $-2$, so $[H/2],[\ell_1/2],\dots,[\ell_{10}/2]$ is an $\mathbb F_2$-basis of $A_M\cong(\ZZ/2)^{11}$. In this @{term:def:group/group} $[-x]=[x]$, so
$$
[\lambda/2]=[\ell_i/2]+[\ell_j/2]
$$
for the two indices at which $n_i\ne0$, independently of their signs. Distinct two-element subsets give sums of distinct @{term:def:based-module} vectors, so there are exactly $\binom{10}{2}=45$ such classes.

Finally a square-$(-4)$ hyperplane of the arrangement is cut by a @{term:def:saturation/primitive-vector}: if the projected root is $\gamma=mv$ with $v$ @{term:def:saturation/primitive}, then $v^2\in2\ZZ$ and $m^2v^2=-4$ force $m=1$ and $v^2=-4$, and $[v/2]=[\gamma/2]$ is one of the $45$ classes. The bound concerns @{term:def:lattice-discriminant-class/discriminant-classes}. A class can be [represented]{.other-sense} by nonproportional @{term:def:saturation/primitive-vectors} of square $-4$, which cut different hyperplanes. For example in $T_\Co=I_{2,9}(2)$ the vectors $v=e_3+e_4$ and $v'=e_3-e_4$ are @{term:def:saturation/primitive} of square $-4$ with $[v/2]=[v'/2]$, since $v-v'=2e_4$, and they are not proportional.
:::

::: {.theorem #thm:direct-projective-essential-image title="The geometric essential image of the one-node presentation"}

Work over $\bC$. Let $O\subset D^+$ be the marked one-node @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} of @thm:B24 and put
$$
H=\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}}.
$$
Let $F$ forget the auxiliary @{term:def:endomorphism-monoid/involution} and contraction from the groupoid of resolved one-node invariant $(4,4)$ tuples, retaining the degree-two Coble cover $(q:X\to S,\iota,h_S)$ in $\mathcal K_2^{\mathrm{an}}$. Then:

1. $F$ is @{term:def:faithful-functor/faithful} and its @{term:def:replete-subcategory/essential-image} consists exactly of the complex objects with @{term:def:period-map/period} in $O$. In the @{term:def:hsd-period-domain/period} quotient of @thm:coble-degree-two-torelli its @{term:def:codomain-of-a-map/image} is $O/H$, a proper subset of $(D^+\setminus Z_T)/H$ by @thm:one-node-44-wider-coverage-fails.
2. $F$ is @{term:def:injective-map/injective} on @{term:def:isomorphism-of-objects/isomorphism} classes: two one-node tuples whose @{term:def:period-map/periods} belong to the same $H$-orbit are isomorphic.
3. The map $\Aut(b)\to\Aut(F(b))$ is an @{term:def:isomorphism-of-objects/isomorphism}. Both @{term:def:group/groups} contain $\{1,\iota,j,\iota j\}\cong(\ZZ/2)^2$; the uniqueness of the one-node enhancement and the automorphism [comparison]{.other-sense} are @prop:second-involution-fibre.
4. The @{term:def:codomain-of-a-map/image} in $\mathcal C_2^{\mathrm{an}}$ consists exactly of the complex polarized @{term:def:coble-surface/coble-surfaces} whose K3 cover has @{term:def:period-map/period} in $O$.
:::

::: {.proof}
Theorem @thm:B24 identifies the marked @{term:def:period-map/periods} of one-node tuples with $O$, and @lem:b25-O-connected gives its $H$-invariance. Forgetting $j,c$ changes neither the K3 @{term:def:period-map/period} nor its anti-invariant @{term:def:lattice/lattice}. Conversely, for an object $Y$ of @{term:def:period-map/period} $x\in O$, choose a one-node tuple $b$ of that @{term:def:period-map/period} by @thm:B24. The @{term:def:period-map/period} bijection of @thm:coble-degree-two-torelli, applied on the wider smooth polarized locus of @lem:d2-degree-two-base(2), identifies $Y$ with $F(b)$. An arrow of tuples is determined by its underlying cover @{term:def:isomorphism-of-objects/isomorphism}, which proves faithfulness.

If two tuples have @{term:def:period-map/periods} $x$ and $hx$, choose an ambient four-label isometry restricting to $h^{-1}$ on $T_\Co$. Re-mark the second tuple by this isometry. Its marked @{term:def:period-map/period} becomes $x$, and its labels remain $(I_\Co,I_{\mathrm{dP}},H,\alpha)$. The marked-period injectivity in @thm:B25 and @lem:chamber-from-marked-period gives the tuple @{term:def:isomorphism-of-objects/isomorphism}; its @{term:def:ample-line-bundle/ample-class} is $A=2H-\alpha$.

The automorphism assertion follows from @prop:second-involution-fibre, and the four indicated automorphisms are @thm:sign-is-isotropy. Finally every @{term:def:coble-surface} in $\mathcal C$ is rational by @def:coble-surface-family, so its Picard @{term:def:group/group} is @{term:def:torsion-free-module/torsion-free}. The square root of its intrinsic branch line is unique up to @{term:def:isomorphism-of-objects/isomorphism}, and so is the double cover (@prop:coble-cover-root-gerbe). All cover objects above a fixed polarized surface therefore have the same K3 @{term:def:period-map/period}, proving (4).
:::

::: {.proposition #prop:second-involution-fibre title="Uniqueness of the one-node auxiliary involution and contraction"}

Let $Y=(X\xrightarrow q S,\iota,h_S)$ be a complex object of $\mathcal K_2^{\mathrm{an}}$ with @{term:def:period-map/period} in $O$. Let $T(Y)$ be the set of pairs $(j,c)$ making $Y$ a one-node invariant $(4,4)$ tuple, with contraction @{term:def:codomain-of-a-map/targets} identified by their unique compatible @{term:def:isomorphism-of-objects/isomorphisms}. Write $h=q^*h_S$ and $\alpha=[\Fix(\iota)]$. Then:

1. Every $\sigma=(\sigma_S,\sigma_X)\in\Aut(Y)$ induces a unique automorphism $\sigma^\sharp$ of the contraction @{term:def:codomain-of-a-map/target} with $c\sigma_X=\sigma^\sharp c$. The formula
$$
\sigma\cdot(j,c)=(\sigma_Xj\sigma_X^{-1},\ \sigma^\sharp c\sigma_X^{-1})
$$
defines an action on $T(Y)$.
2. $T(Y)$ is nonempty and is a single @{term:def:group-orbit/orbit} under this action.
3. Every automorphism of $Y$ @{term:def:group-orbit/preserves} $j$ and the contraction. Thus $\Aut(b)\to\Aut(Y)$ is an @{term:def:isomorphism-of-objects/isomorphism} for the corresponding one-node tuple $b$, and
$$
\abs{T(Y)}=[\Aut(Y):\im(\Aut(b)\to\Aut(Y))]=1.
$$
4. For the one-node invariant $(4,4)$ enhancements defining $T(Y)$, the cover @{term:def:endomorphism-monoid/involution} and the labels $h,\alpha$ determine the auxiliary @{term:def:endomorphism-monoid/involution} cohomologically.

5. This notation is not the set of all enrichments of $Y$ admitted by @def:resolved-coble-cover-tuple: it is the set of those one-node invariant $(4,4)$ enhancements whose labelled type is the presented one. @thm:presentation-fails-on-complex-points supplies a valid enhancement with a different $j$-quotient, so that wider set is strictly larger than $T(Y)$ and cannot be used as if it counted all possible enrichments.
:::

::: {.proof}
For (1), choose a line bundle $\mathfrak a$ representing the @{term:def:ample-line-bundle/ample-class} on $X^\sharp$ with $L=c^*\mathfrak a$ representing $h$. The contraction is proper and birational onto a normal surface with one @{term:def:ordinary-double-point}, so $c_*\OO_X=\OO_{X^\sharp}$. The projection formula gives
$$
H^0(X,L^m)=H^0(X^\sharp,\mathfrak a^m),\qquad
X^\sharp=\Proj_{\bC}\bigoplus_{m\ge0}H^0(X,L^m).
$$
An @{term:def:isomorphism-of-objects/isomorphism} $\sigma_X^*L\simeq L$ induces a graded automorphism of this section ring and hence $\sigma^\sharp$. Changing that @{term:def:isomorphism-of-objects/isomorphism} by a scalar rescales @{term:def:degree-of-finite-morphism/degree} $m$ by its $m$-th power and acts trivially on $\Proj$. The construction is therefore independent of that choice, @{term:def:commutative-diagram/commutes} with composition and satisfies $c\sigma_X=\sigma^\sharp c$. Conjugation transports both @{term:def:endomorphism-monoid/involutions}, their fixed divisors and the @{term:def:ample-line-bundle} @{term:def:pullback-of-divisor/pullback} relation, giving the action. Nonemptiness and transitivity in (2) follow from the geometric @{term:def:replete-subcategory/essential-image} and the injectivity on @{term:def:isomorphism-of-objects/isomorphism} classes in @thm:direct-projective-essential-image(1)--(2).

Use the integral model of @thm:reflected-pair-integral-gluing. Its @{term:def:invariant_coinvariant_lattices/invariant-lattice} and labels are
$$
S_\Co=U(2)\perp E_8(2)\perp\ZZ\alpha,\qquad
H=e+f,\quad (e,f)=2,\quad\alpha^2=-2,
$$
and the $+1$-eigenspace of the actual reflected $I_{\mathrm{dP}}$ is $\QQ e+\QQ f+\QQ\alpha$. Let $g\in\Orth(L_{K3})$ commute with $I_\Co$ and fix $H,\alpha$. It @{term:def:group-orbit/preserves} $S_\Co$ and $\alpha^\perp\cap S_\Co=U(2)\perp E_8(2)$. An @{term:def:isotropic-subspace/isotropic-vector} $v=xe+yf+r$ of this latter @{term:def:lattice/lattice} satisfying $(v,H)=2$ obeys
$$
x+y=1,\qquad 4xy+r^2=0.
$$
Here $xy=x(1-x)\le0$ for $x\in\ZZ$, and $r^2\le0$ with equality only at $r=0$. Hence $r=0$ and $\{x,y\}=\{0,1\}$. The vectors $e,f$ are consequently determined as an unordered pair by $H$ in $\alpha^\perp\cap S_\Co$. Thus $g$ @{term:def:group-orbit/preserves} the $+1$-eigenspace of $I_{\mathrm{dP}}$ and its @{term:def:orthogonal-complement/orthogonal-complement}, and @{term:def:commutative-diagram/commutes} with that @{term:def:endomorphism-monoid/involution}.

The action of $\sigma\in\Aut(Y)$ on $H^2(X,\ZZ)$ has precisely these properties: it @{term:def:group-orbit/preserves} the cover @{term:def:endomorphism-monoid/involution}, $h$, and the intrinsic ramification class $\alpha$. Therefore $\sigma_Xj\sigma_X^{-1}$ and $j$ have the same cohomological action. K3 automorphisms act faithfully on $H^2$ [@Huy16, Chapter 15, Proposition 2.1], so $\sigma_Xj\sigma_X^{-1}=j$. Part (1) supplies the compatible automorphism of the contraction. The @{term:def:group-orbit/stabilizer} of $(j,c)$ is therefore all of $\Aut(Y)$, which proves (3) and (4).
:::

::: {.corollary #cor:direct-classical-coverage-fails title="The classical periods omitted by the one-node presentation"}

Keep $O,H,F$ of @thm:direct-projective-essential-image. Let $D_{\mathrm{cl}}\subset D^+$ be the classical @{term:def:hsd-period-domain/period} locus and write $A_{\mathrm{sext}}=D^+\setminus\mathcal H_{10A_1}$ for the nodal-sextic locus of @lem:d2-degree-two-base. Then:

1. The classical objects in the @{term:def:replete-subcategory/essential-image} have @{term:def:period-map/periods} $(D_{\mathrm{cl}}\cap O)/H$, a nonempty open dense subset of $D_{\mathrm{cl}}/H$.
2. Choose a @{term:def:saturation/primitive} $v\in T_\Co$ with $v^2=-4$ and $[v/2]\in\mathcal B\setminus\mathcal C_{10A_1}$. Such a vector exists because $\abs{\mathcal B}=121>45\ge\abs{\mathcal C_{10A_1}}$, and every class in $\mathcal B$ has such a representative (@thm:B24). For $W_v=v^\perp\cap D^+$ one has $W_v\cap O=\varnothing$, while $W_v\cap A_{\mathrm{sext}}$ is open dense in $W_v$ and lies in $D_{\mathrm{cl}}$.
3. The classical degree-two Coble objects with @{term:def:period-map/periods} in $W_v\cap A_{\mathrm{sext}}$ admit no one-node invariant $(4,4)$ presentation.
4. The obstruction is an integral root @{term:def:orthogonal-complement/orthogonal} to the intrinsic class $A=2h-\alpha$. In the gluing notation of @thm:B24, choose $a\in A^{\perp L_0}$ with $a^2_{L_0}=-2$ and $\gamma([a/2])=[v/2]$. Then
$$
r=\frac{a+v}{2}\in L_{K3},\qquad r^2=-2,\qquad (A,r)=0.
$$
At a @{term:def:period-map/period} in $W_v$, $r$ is algebraic. One of $r,-r$ is effective, whereas $A$ is @{term:def:ample-line-bundle} on every one-node model.
5. A @{term:def:projective-variety/projective} construction covering these omitted objects must supply the auxiliary @{term:def:endomorphism-monoid/involution}, its quotient and branch divisor, the @{term:def:numerical-polarization/polarization} and the contraction, together with their family and Isom [comparisons]{.other-sense}. The multiple-corner invariant $(4,4)$ models in @qst:fixed-incidence-branch-singularities and @qst:quadric-sextic-exceptional-curves are candidates for this problem (research#675); coverage of $W_v\cap A_{\mathrm{sext}}$ and its @{term:def:base-scheme/fibres} remain part of research#665.
:::

::: {.proof}
The geometric @{term:def:replete-subcategory/essential-image} and the @{term:def:period-map/period} bijection of @thm:coble-degree-two-torelli give (1). Both $O$ and $D_{\mathrm{cl}}$ are dense open in $D^+$, the latter containing $A_{\mathrm{sext}}$, so their intersection is nonempty and dense.

For (2), $O$ excludes every @{term:not:hyperbolic-polytope-setting/mirror} with half-class in $\mathcal B$. A @{term:not:hyperbolic-polytope-setting/mirror} $W_v$ contained in the locally finite arrangement $\mathcal H_{10A_1}$ would coincide with one of its @{term:not:hyperbolic-polytope-setting/mirrors}: a locally finite union of proper hyperplane sections cannot cover an open subset of $W_v$. Equality would put $[v/2]$ in $\mathcal C_{10A_1}$, contrary to its choice. The arrangement therefore cuts a locally finite union of proper @{term:def:closed-analytic-subset/analytic-subsets} in $W_v$, whose complement $W_v\cap A_{\mathrm{sext}}$ is open dense. The cardinality bound is @lem:ten-a1-negative-four-mirrors.

For (3), the @{term:def:period-map/period} bijection supplies a classical object at each such @{term:def:period-map/period}. An @{term:def:isomorphism-of-objects/isomorphism} to the underlying object of a one-node tuple would place its @{term:def:period-map/period} in the $H$-invariant set $O$, contradicting (2).

For (4), $S=L_0(2)$, so $a^2_S=-4$. The defining anti-isometry $\gamma:A_S\to A_T$ identifies $[a/2]$ with $[v/2]$; the @{term:def:saturation/primitive} unimodular gluing therefore makes $r=(a+v)/2$ integral. Orthogonality of $S$ and $T$ gives $r^2=(-4-4)/4=-2$ and $(A,r)=0$. Since $a\in S$ is of type $(1,1)$ and $v$ is of type $(1,1)$ at a @{term:def:period-map/period} in $W_v$, so is $r$. K3 Riemann--Roch and Serre duality give $h^0(r)+h^0(-r)\ge\chi(\OO(r))=1$ [@Huy16, Chapter 2, Section 1]. Thus one sign is an effective nonzero divisor, contradicting ampleness of $A=\widehat\pi^*(-K_{\widehat Y})$ on a one-node model (@prop:one-node-period-image). Both $h$ and $\alpha$ belong to the underlying object, so this obstruction survives re-marking.
:::

::: {.theorem #thm:presented-universal-family title="The universal one-node family and its relative divisors"}

Keep $Y,\tau,L,G$ of @lem:direct-presented-quotient and write $V^\circ=\coprod_{i=1}^4V_i^\circ$, where the equation has its unique node at the fixed point $p_i$ on the $i$-th piece. Then:

1. The @{term:def:relative-evaluation/evaluation} section $f^{\mathrm{univ}}(y,s)=s(y)$ of $L^2$ on $W=Y\times V^\circ$ is $\tau$-invariant. Its zero @{term:def:scheme-as-lrs/scheme} $\mathcal B$ is a @{term:def:flat-morphism/flat} relative effective Cartier divisor, with an @{term:def:nodal-curve} at $p_i$ and smooth elsewhere on every @{term:def:base-scheme/fibre} over $V_i^\circ$.
2. The node locus
$$
\Sigma=\coprod_i(\{p_i\}\times V_i^\circ)
$$
is a smooth section of $W\to V^\circ$, of codimension two. Blow it up:
$$
\sigma:\widetilde W=\Bl_\Sigma W\longrightarrow W,
$$
with exceptional divisor $\mathcal E$. The @{term:def:strict-transform} $\widetilde{\mathcal B}=\sigma^*\mathcal B-2\mathcal E$ is a smooth proper relative curve of genus $8$. Put $L'=\sigma^*L(-\mathcal E)$. The double cover
$$
\pi:\widehat{\mathcal X}=\Spec_{\widetilde W}(\OO\oplus(L')^{-1})\longrightarrow\widetilde W
$$
branched on $\widetilde{\mathcal B}$ is a smooth proper K3 family. For $g=\sigma\pi$ its Stein factorization is
$$
\widehat{\mathcal X}\xrightarrow{c}\mathcal X\xrightarrow{q}W,
\qquad \mathcal X=\Spec_W(\OO\oplus L^{-1}),
$$
with multiplication given by $f^{\mathrm{univ}}$. The contraction $c$ has $c_*\OO_{\widehat{\mathcal X}}=\OO_{\mathcal X}$ and contracts exactly $E=\pi^{-1}(\mathcal E)$. This is a smooth conic bundle over $V^\circ$, with $E_s^2=-2$. Set $h=g^*[\OO_Y(1,1)]$ and $h_{\mathcal X}=q^*[\OO_Y(1,1)]$.
3. The family $\mathcal X\to V^\circ$ is @{term:def:flat-morphism/flat} and @{term:def:projective-variety/projective}, with one $A_1$ point in each @{term:def:base-scheme/fibre}. The deck @{term:def:endomorphism-monoid/involution} $j=\iota_{\mathrm{dP}}$ and the lift $\iota=\iota_\Co$ commute and act by $-1$ on the relative holomorphic two-form. Their fixed divisors on $\widehat{\mathcal X}$ are respectively $R$ and $E$, where
$$
\pi^{-1}(\widetilde{\mathcal B})=2R,
\qquad R\xrightarrow{\sim}\widetilde{\mathcal B},
\qquad R^2=14,\quad R\cdot E=2.
$$
4. With $\alpha=[E]$, one has $h^2=4$, $\alpha^2=-2$, $h\cdot\alpha=0$, and
$$
A=2h-\alpha=[R]=\pi^*[-K_{\widetilde Y}]
$$
is @{term:def:ample-line-bundle/relatively-ample}. The relation $qc=g$ gives $h=c^*h_{\mathcal X}$, and $h_{\mathcal X}$ is @{term:def:ample-line-bundle/relatively-ample}. The degree-two class on the Coble quotient is supplied by @prop:relative-class-descends.
5. For every @{term:def:base-scheme/base-change} $T\to V^\circ$,
$$
g_{T*}\OO_{\widehat{\mathcal X}_T}=\OO_{Y\times T}\oplus L_T^{-1}
$$
as algebras, and the pulled-back $c_T$ is the Stein contraction. The covers, contractions, relative Cartier divisors and classes in (1)--(4) commute with this @{term:def:base-scheme/base-change}. In particular $R_T$ is the pulled-back ramification divisor and $\pi_T^{-1}(\widetilde{\mathcal B}_T)=2R_T$.
6. The construction is $\widetilde G$-equivariant. An element $(g,t)$ carries the equation $f$ to $t^2(g\cdot f)$, acts on the cover algebra through the [canonical]{.other-sense} lift and the scalar $t$, and permutes the four pieces according to $g(p_i)$. A single piece carries the action of its point @{term:def:group-orbit/stabilizer}.
7. The Coble quotient over each $V_i^\circ$ is a @{term:def:projective-variety/projective} Coble family, its cover is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two, and it carries a relative class $h_S$ with $q_\Co^*h_S=h$, $h_S^2=2$ and $h_S\cdot K_S=0$. These assertions are @prop:presented-quotient-family, @prop:quotient-family-projectivity, @prop:relative-class-descends and @prop:af-cohomology, and remain true after @{term:def:pullback-of-divisor/pullback}.
:::

::: {.proof}
Each @{term:def:base-scheme/fibre} section $f_s$ is nonzero on the integral surface $Y$. Its zero @{term:def:scheme-as-lrs/scheme} is therefore Cartier, and the fibrewise Cartier criterion on the @{term:def:flat-morphism/flat} family $W\to V^\circ$ gives (1). The node condition makes its quadratic term in the two coordinates normal to $\Sigma$ @{term:def:polarization/nondegenerate}. Thus its order along $\Sigma$ is exactly two. On $V_i^\circ$, the blow-up is $(\Bl_{p_i}Y)\times V_i^\circ$; it separates the two branches of the node. The @{term:def:strict-transform} is smooth over the @{term:def:base-scheme/base} and has genus $(4-1)(4-1)-1=8$.

The section $\sigma^*f^{\mathrm{univ}}$ divided by the square of the exceptional equation defines the double cover with root line $L'=\sigma^*L(-\mathcal E)$. In particular its [odd]{.other-sense} eigensheaf is explicitly
$$
\mathcal N'=(L')^{-1}=\sigma^*L^{-1}(\mathcal E).
$$
The relative @{term:def:canonical-bundle/canonical} formula for the blow-up gives $L'=\omega_{\widetilde W/V^\circ}^{-1}$. The double-cover @{term:def:canonical-bundle/canonical} formula then gives $\omega_{\widehat{\mathcal X}/V^\circ}\simeq\OO$. On a @{term:def:base-scheme/fibre}, $\pi_*\OO=\OO\oplus\omega_{\widetilde Y}$, so rationality of $\widetilde Y$ and Serre duality give $H^1(\widehat X_s,\OO)=0$. The cover is smooth because its branch divisor is smooth, hence its @{term:def:base-scheme/fibres} are @{term:def:k3-surface/k3-surfaces}.

On the $i$-th piece, write $\beta:\Bl_{p_i}Y\to Y$. Proper birationality and normality give $\beta_*\OO=\OO_Y$. For any @{term:def:calculus-integrable/complex-scheme} $T$, the projection $Y\times T\to Y$ is @{term:def:flat-morphism/flat}, so @{term:def:flat-morphism/flat} @{term:def:base-scheme/base-change} (see [@stacks-02KH]) gives $\sigma_{T*}\OO=\OO_{Y\times T}$. The exceptional sequence
$$
0\longrightarrow\OO\longrightarrow\OO(\mathcal E_T)
\longrightarrow\OO_{\mathcal E_T}(\mathcal E_T)\longrightarrow0
$$
has last term $\OO_{\PP^1_T}(-1)$ on each piece. Its direct [image]{.other-sense} and first higher direct [image]{.other-sense} vanish. Hence $\sigma_{T*}\OO(\mathcal E_T)=\OO_{Y\times T}$. The projection formula and the explicit $\mathcal N'$ give
$$
g_{T*}\OO
 =\sigma_{T*}(\OO\oplus\sigma_T^*L_T^{-1}(\mathcal E_T))
 =\OO_{Y\times T}\oplus L_T^{-1}.
$$
The multiplication is $f_T^{\mathrm{univ}}$, by construction of $L'$ and the divided branch section. Equivalently it agrees off the node section, and restriction there is @{term:def:injective-map/injective}: in its local product coordinates the node ideal is $(x,y)$ and $x$ remains a nonzerodivisor after every complex @{term:def:base-scheme/base-change}. This proves the algebra identity [even]{.other-sense} for nonreduced $T$, and its relative spectrum gives the claimed Stein factorization. On the complement of $E$ it is an @{term:def:isomorphism-of-objects/isomorphism}. Each $E_s$ is the double cover of the exceptional $\PP^1$ branched at its two distinct intersections with $\widetilde{\mathcal B}_s$; hence $E\to V^\circ$ is a smooth conic bundle and $E_s^2=2(-1)=-2$.

The singular double cover is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two over $W$, hence @{term:def:flat-morphism/flat} and @{term:def:projective-morphism-of-schemes/projective} over $V^\circ$. The @{term:def:nodal-curve} of its branch gives an $A_1$ singularity. Locally at that node, the two lifts are
$$
j(x,y,z)=(x,y,-z),\qquad
\iota(x,y,z)=(-x,-y,-z).
$$
They commute and negate $dx\wedge dy/z$. In the resolution chart $y=xv$, $z=xw$, the second lift is $(x,v,w)\mapsto(-x,v,w)$. Its fixed @{term:def:scheme-as-lrs/scheme} is therefore $E=\{x=0\}$, with normal eigenvalue $-1$, after arbitrary @{term:def:base-scheme/base-change}. At the other three fixed corners the branch value is nonzero, and $z\mapsto-z$ has no fixed point. The fixed @{term:def:scheme-as-lrs/scheme} of $j$ is the ramification divisor $R$, with $\pi^{-1}(\widetilde{\mathcal B})=2R$.

@{term:def:intersection-number-divisor-curve/initial-intersection-numbers} under the finite double cover give
$$
h^2=4,\quad \alpha^2=-2,\quad h\cdot\alpha=0,
\qquad [R]=2h-\alpha,\quad R^2=14,\quad R\cdot E=2.
$$
Since $\widetilde Y=\Bl_p(\PP^1\times\PP^1)$ is del Pezzo of @{term:def:degree-of-del-pezzo-surface/degree} seven, $-K_{\widetilde Y}$ is @{term:def:ample-line-bundle} and its finite @{term:def:pullback-of-divisor/pullback} is $A$. The identities defining $h,h_{\mathcal X}$ give the remaining assertions of (4).

Finally, $g\in G$ permutes the node sections and acts on their blow-up; its [canonical]{.other-sense} lift to $L$ and multiplication of the cover coordinate by $t$ carry the cover equation to $t^2(g\cdot f)$. On the [odd]{.other-sense} eigensheaf the corresponding @{term:def:pullback-square} is $s\mapsto t^{-1}(g^{-1})^*s$. These maps respect multiplication and compose according to the @{term:def:group/group} law, proving (6).
:::

::: {.theorem #thm:presented-family-representability title="The presented quotient stack and its total families"}

Let $\mathcal P=[V^\circ/\widetilde G]$ and let $\mathfrak F_{\mathrm{cov}}$ be the fppf stackification of the presented families with their covering arrows $(g,t)$ of @lem:direct-presented-quotient. The family construction defines $\Phi:\mathcal P\to\mathfrak F_{\mathrm{cov}}$. Let $\mathfrak X$ and $\widehat{\mathfrak X}$ be its descended singular and resolved total families. Then:

1. The @{term:def:cells/morphism} $q:V^\circ\to\mathcal P$ is a smooth surjective atlas with
$$
V^\circ\times_{\mathcal P}V^\circ\simeq\widetilde G\times V^\circ.
$$
The $\widetilde G$-equivariant families of @thm:presented-universal-family descend along this groupoid.
2. For $f,f'\in V^\circ(T)$,
$$
\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')
 =\{(g,t)\in\widetilde G(T'):f'_{T'}=t^2(g\cdot f_{T'})\}
$$
for every $T'\to T$. In particular $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$.
3. The covering arrows act faithfully on the [complete]{.other-sense} presented tuple over every complex @{term:def:base-scheme/base}.
4. $\Phi$ is an @{term:def:equivalence-of-objects} $\mathcal P\simeq\mathfrak F_{\mathrm{cov}}$, and this stack is algebraic.
5. For every $T\to\mathfrak F_{\mathrm{cov}}$, its @{term:def:base-scheme/base-change} $T\times_{\mathfrak F_{\mathrm{cov}}}\mathcal P\to T$ is an @{term:def:equivalence-of-objects}. Thus $\Phi$ is @{term:def:representable-morphism/representable} by algebraic spaces.
6. The relative inertia of $\Phi$ is trivial. In contrast, the automorphisms of $(f,f,\id)$ in $\mathcal P\times_{\mathfrak F_{\mathrm{cov}}}\mathcal P$ are the diagonal copy of $\mathrm{Stab}_{\widetilde G}(f)$, generically $(\ZZ/2)^2$.
7. The @{term:def:cells/morphisms} $\mathfrak X\to\mathcal P$ and $\widehat{\mathfrak X}\to\mathcal P$ are @{term:def:representable-morphism/representable} by algebraic spaces. They carry the descended @{term:def:ample-line-bundle/relatively-ample} linearized lines $q^*L$ and $\OO(R)$, respectively.
8. The [comparison]{.other-sense} with all tuple @{term:def:isomorphism-of-objects/isomorphisms} on presented objects is @thm:presented-tuple-automorphism-sheaf, and it remains full on that locus. The general tuple @{term:def:codomain-of-a-map/target} is $\mathfrak F_{\mathrm{all}}$ of @thm:all-isomorphism-target. Essential surjectivity of the presented map to that @{term:def:codomain-of-a-map/target} is false on complex points by @thm:presentation-fails-on-complex-points. On the actual one-node locus @thm:larger-fppf-comparison identifies its @{term:def:codomain-of-a-map/image} with the [canonical]{.other-sense} clopen component, but this does not make it an atlas of the full @{term:def:codomain-of-a-map/target}. The excluded @{term:def:period-map/periods} and off-locus enhancement theory remain with @prob:B21 and @rmk:direct-coverage-scope.
:::

::: {.proof}
The quotient groupoid is $(V^\circ,\widetilde G\times V^\circ)$ with @{term:def:globular-boundary} the projection and @{term:def:globular-boundary/target} the action. Its arrow sheaves are those of (2). The @{term:def:group/group} $\widetilde G$ is smooth over $\bC$, so the @{term:def:codomain-of-a-map/source} and @{term:def:codomain-of-a-map/target} are smooth: the @{term:def:codomain-of-a-map/target} is the projection composed with $(g,x)\mapsto(g,gx)$. The quotient-stack theorem [@stacks-06FI] gives (1) and (4), and equivariant descent gives the total families. The definition of $\mathfrak F_{\mathrm{cov}}$ uses this same action groupoid, so $\Phi$ is the asserted @{term:def:equivalence-of-objects} and (5) follows by @{term:def:base-scheme/base-change}.

For (3), suppose a stabilizing pair $(g,t)$ acts trivially on a presented tuple over $T$. Its singular cover $\mathcal X_T\to Y\times T$ is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:finite-locally-free-module/rank} two and hence faithfully @{term:def:flat-morphism/flat}. Compatibility with this map forces $g=1$. On its [odd]{.other-sense} [invertible]{.other-sense} summand the action is multiplication by $t^{-1}$, so $t=1$. This argument is [stable]{.other-sense} under every @{term:def:base-scheme/base-change}. In the @{term:def:base-scheme/fibre} over a specified object of $\mathfrak F_{\mathrm{cov}}$, automorphisms are the @{term:def:kernel-cokernel} just computed. In the self-fibre-product, an automorphism is a pair $(u_1,u_2)$ with $\Phi(u_1)=\Phi(u_2)$, hence $u_1=u_2$; this proves (6).

For a $\widetilde G$-equivariant @{term:def:scheme-as-lrs/scheme} family $\mathcal Z\to V^\circ$, the quotient $[\mathcal Z/\widetilde G]$ is algebraic by the same groupoid theorem, and its @{term:def:pullback-square} to the atlas is $\mathcal Z$. Representability by algebraic spaces descends along the @{term:def:flat-morphism/flat} surjective atlas [@stacks-04ZP], giving (7). The lines $q^*L$ and $\OO(R)$ have their linearizations from @thm:presented-universal-family(6), and are @{term:def:ample-line-bundle/relatively-ample} by its construction; their equivariant descent gives the stated lines.
:::

::: {.theorem #thm:presented-tuple-automorphism-sheaf title="Isomorphisms and automorphisms of the presented tuples"}

For $f\in V^\circ(T)$ let $B_f$ consist of the branch divisor, singular double cover, resolution, contraction, @{term:def:endomorphism-monoid/involutions} $\iota,j$, divisors $R,E$ and classes $h,\alpha,A$ of @thm:presented-universal-family, together with the Coble quotient $q_\Co:\widehat{\mathcal X}_f\to S_f$. An @{term:def:isomorphism-of-objects/isomorphism} $B_f\to B_{f'}$ is an @{term:def:isomorphism-of-objects/isomorphism} of these families compatible with the contraction and Coble quotient, intertwining $\iota,j$ and carrying the indicated divisors and classes to their counterparts. It induces an @{term:def:isomorphism-of-objects/isomorphism} of the del Pezzo quotient and hence of its contracted $Y$; these @{term:def:base-scheme/base} @{term:def:isomorphism-of-objects/isomorphisms} are part of the @{term:def:commutative-diagram/commutative-diagrams}. Let $\mathfrak F_{\mathrm{pres}}$ be this groupoid with all its @{term:def:isomorphism-of-objects/isomorphisms}. Then:

1. The natural [comparison]{.other-sense}
$$
\underline{\mathrm{Isom}}_{\mathcal P}(f,f')
 \longrightarrow
\underline{\mathrm{Isom}}_{\mathfrak F_{\mathrm{pres}}}(B_f,B_{f'})
$$
is an @{term:def:isomorphism-of-objects/isomorphism} of fppf sheaves over $T$.
2. Consequently $\underline{\mathrm{Aut}}_{\mathfrak F_{\mathrm{pres}}}(B_f)=\mathrm{Stab}_{\widetilde G}(f)$. At the geometric points of @lem:direct-presented-quotient(5) this is the Klein four @{term:def:group/group}, with
$$
(1,-1)\longmapsto j,\qquad
(\tau,-1)\longmapsto\iota,\qquad
(\tau,1)\longmapsto j\iota.
$$
3. The class $h_S$ of @prop:relative-class-descends makes the presented data a resolved-cover tuple $b$ over its polarized Coble cover $Y$. Its automorphism sheaf equals that of $B_f$: preserving $h$ @{term:def:group-orbit/preserves} $h_S$, and the quotient and contraction maps recover the presented arrows. At complex points,
$$
\Aut(Y)=\Aut(b)=\mathrm{Stab}_{\widetilde G}(f),\qquad \abs{T(Y)}=1.
$$
4. Comparing the entire @{term:def:codomain-of-a-map/target} $\mathfrak F_{\mathrm{all}}$ with the presented locus now has a [definite]{.other-sense} answer: the map is not an atlas of that @{term:def:codomain-of-a-map/target} because presentation fails on complex points by @thm:presentation-fails-on-complex-points. Its restriction to the presented one-node locus is the clopen component identified by @thm:larger-fppf-comparison. The uniqueness in (3) is only for the labelled one-node enhancement and does not exhaust the enrichments of @def:resolved-coble-cover-tuple. Further excluded @{term:def:period-map/periods} and off-locus enhancement theory remain the problems of @prob:B21 and @rmk:direct-coverage-scope.
:::

::: {.proof}
Let an @{term:def:isomorphism-of-objects/isomorphism} have components $\sigma_X$ on the resolution, $\sigma^\sharp$ on the singular cover and $\sigma_S$ on the Coble quotient. Since $\sigma^\sharp$ intertwines $j$, it descends to an automorphism $g$ of $Y\times T$. Intertwining $\iota$ gives $g\tau=\tau g$, so $g\in G(T)$. The [even]{.other-sense} and [odd]{.other-sense} summands of the singular cover algebra are intrinsic to $j$. The eigensheaf calculation in @lem:direct-presented-quotient(2) therefore supplies a unique $t\in\Gamma(T,\OO_T^\times)$ with $f'=t^2(g\cdot f)$, and $\sigma^\sharp$ is the corresponding covering arrow.

The lifted [canonical]{.other-sense} arrow and $\sigma_X$ agree off $E_T$, where the contraction is an @{term:def:isomorphism-of-objects/isomorphism}. The divisor $E_T$ is effective Cartier, being the finite @{term:def:flat-morphism/flat} @{term:def:pullback-of-divisor/pullback} of $\mathcal E_T$. Its complement is schematically dense, also over nonreduced $T$; the @{term:def:globular-boundary/target} is separated. Thus the two resolved arrows agree. Their quotient arrows agree after the @{term:def:finite-locally-free-module/finite-locally-free} surjection $q_\Co$ and hence agree on $S_f$. Conversely every $(g,t)$ induces such an @{term:def:isomorphism-of-objects/isomorphism} by @thm:presented-universal-family(6). The construction is compatible with all @{term:def:base-scheme/base-changes}, proving (1).

Taking $f=f'$ proves (2). The [canonical]{.other-sense} lift of $\tau$ to $L=\omega_Y^{-1}$ has local sign $+1$, while the Coble lift is $(x,y,z)\mapsto(-x,-y,-z)$, giving the three displayed identifications.

For (3), the Coble quotient and its relative class satisfy the defining family conditions by @thm:presented-universal-family(7). @{term:def:pullback-of-divisor/initial-pullback} on relative Picard classes is @{term:def:injective-map/injective} (@prop:coble-relative-picard-cohomology(1)). Indeed a class $a$ in its @{term:def:kernel-cokernel} satisfies $2a=0$ by the @{term:not:lattice-basic-invariants} for the @{term:def:finite-locally-free-module/finite-locally-free} double cover. On every @{term:def:base-scheme/geometric-fibre} $S_b$, rationality makes $\Pic(S_b)$ @{term:def:torsion-free-module/torsion-free}, so $a_b=0$. The relative Picard space is unramified because its tangent spaces are $H^1(S_b,\OO_{S_b})=0$; the equalizer of $a$ with its zero section is therefore open and contains every geometric point, hence is the whole @{term:def:base-scheme/base}. This also applies after @{term:def:base-scheme/base-change}. A compatible @{term:def:isomorphism-of-objects/isomorphism} preserving $h$ consequently @{term:def:group-orbit/preserves} $h_S$. Conversely an @{term:def:isomorphism-of-objects/isomorphism} of the resolved-cover tuples intertwines $j$ and the intrinsic contraction, and therefore induces the same quotient automorphism $g$ used in the proof of (1); it @{term:def:group-orbit/preserves} $R,E,h,\alpha,A$. This identifies the two automorphism sheaves. At a complex point @prop:second-involution-fibre identifies the tuple automorphisms with those of the underlying polarized cover and proves uniqueness.
:::

::: {.theorem #thm:all-isomorphism-target title="Descent and diagonal of the full tuple target"}

Let $\mathfrak F_{\mathrm{all}}$ be the groupoid of @def:resolved-coble-cover-tuple over locally Noetherian @{term:def:calculus-integrable/complex-schemes}, with all tuple @{term:def:isomorphism-of-objects/isomorphisms} as arrows. Its objects retain the degree-two Coble cover $q:X\to S$, the @{term:def:endomorphism-monoid/involutions} $\iota,j$, the @{term:def:projective-variety/projective} contraction $c:X\to X^\sharp$ and the relative class $h_S$. Arrows intertwine $q,c,\iota,j$ and carry $h_S$ and the fixed divisors to their counterparts. Then:

1. The contraction is determined by the smaller datum $(q,\iota,j,h_S)$. With $f:X\to B$, $h=q^*h_S$ and $L=q^*L_{h_S}$, where $L_{h_S}$ is the branch-normalized representative of @thm:coble-branch-normalized-picard, it is
$$
X^\sharp=\Proj_B\bigoplus_{m\ge0}f_*L^m.
$$
There is a @{term:def:ample-line-bundle/relatively-ample} line $\mathfrak a$ on $X^\sharp$ with $L=c^*\mathfrak a$, and $c_*\OO_X=\OO_{X^\sharp}$ universally. Every @{term:def:isomorphism-of-objects/isomorphism} of the smaller data extends uniquely to the contraction.
2. On presented objects, all tuple arrows are the covering arrows computed in @thm:presented-tuple-automorphism-sheaf. Thus the presented construction defines a @{term:def:faithful-functor/fully-faithful} @{term:def:cells/morphism} to $\mathfrak F_{\mathrm{all}}$ on its presented locus.
3. [Complete]{.other-sense} tuples and their arrows have effective fppf descent. Consequently this groupoid is an fppf stack, agreeing with its stackification.
4. Its Isom sheaves and its diagonal are @{term:def:representable-morphism/representable} by algebraic spaces.
5. The general presentation problem, decided for the [canonical]{.other-sense} candidate. @thm:presentation-fails-on-complex-points shows that $\mathcal P=[V^\circ/\widetilde G]\to\mathfrak F_{\mathrm{all}}$ is not essentially surjective on complex points: there is an explicit second-involution enrichment whose quotient @{term:def:canonical-bundle/canonical} square is $0$, against $8$ for every presented del Pezzo quotient. On the actual one-node locus, @thm:larger-fppf-comparison identifies its @{term:def:codomain-of-a-map/image} with the [canonical]{.other-sense} clopen component; this still cannot be an atlas of the whole @{term:def:codomain-of-a-map/target}. Any full algebraicity claim requires a different atlas or additional off-locus analysis, not merely a smoothness argument.
6. On the complex one-node invariant $(4,4)$ locus, the map forgetting $j,c$ @{term:def:group-orbit/preserves} the full @{term:def:endomorphism-monoid/automorphism-groups} and has a unique enhancement over each object of @{term:def:period-map/period} in $O$ (@prop:second-involution-fibre). This uniqueness is confined to the labelled one-node enhancements that enter $T(Y)$; it is not an assertion about every enrichment admitted by @def:resolved-coble-cover-tuple. @thm:presentation-fails-on-complex-points exhibits an additional enhancement satisfying the broader definition but not the presented type.
:::

::: {.proof}
For (1), the tuple conditions give $h=c^*A$ for a @{term:def:ample-line-bundle/relatively-ample} class on the @{term:def:flat-morphism/flat} @{term:def:projective-variety/projective} @{term:def:codomain-of-a-map/target}, and the @{term:def:base-scheme/geometric-fibres} of $c$ are resolutions of a single $A_1$ point. On these @{term:def:base-scheme/fibres} $Rc_*\OO=\OO$: the exceptional curve is the $(-2)$-curve of a rational double point. The proper derived base-change and derived Nakayama argument in step 4 of the proof of @thm:coble-relative-degree-two-contraction applies to these @{term:def:flat-morphism/flat} families and gives $Rc_*\OO=\OO$ universally. Fppf locally on $B$, represent $A$ by an @{term:def:ample-line-bundle} line and absorb a @{term:def:base-scheme/base} [twist]{.other-sense} so that its @{term:def:pullback-of-divisor/pullback} is the [canonical]{.other-sense} $L=q^*L_{h_S}$. The projection formula makes $c_*L$ that line locally, hence an @{term:def:finite-locally-free-module/invertible-sheaf} $\mathfrak a$ globally; its @{term:def:relative-evaluation/evaluation} pulls back to $L$. Its relative ampleness is fppf local. Therefore
$$
f_*L^m=(X^\sharp\to B)_*\mathfrak a^m
$$
for all $m$, and the full section ring of the @{term:def:ample-line-bundle/relatively-ample} $\mathfrak a$ recovers $X^\sharp$. This proves the displayed construction and its uniqueness. The [canonical]{.other-sense} representative @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} and family @{term:def:isomorphism-of-objects/isomorphisms}, so the construction does too. The construction depends only on the tuple data over $B$.

Part (2) is the Isom [comparison]{.other-sense} of @thm:presented-tuple-automorphism-sheaf, including its identification of the descended relative class. For (3), let $B'\to B$ be an fppf cover and let $\xi'$ carry a [comparison]{.other-sense} over $B'\times_B B'$ satisfying the cocycle over $B'\times_B B'\times_B B'$. The underlying algebraic spaces, @{term:def:cells/morphisms}, smoothness, properness and @{term:def:finite-presentation-of-morphism} descend [@stacks-0D1G]. The cover $q$ remains @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two, an fppf-local property of a @{term:def:cells/morphism}. Its @{term:def:base-scheme/geometric-fibres} retain the K3 and rational-surface conditions, the empty anti-canonical system, and the unique smooth connected anti-bicanonical branch curve. Thus the descended surface family lies in $\mathcal C^{\mathrm{fib}}(B)$.

The relative condition defining $\mathcal C$ descends through @thm:coble-relative-branch-fitting-locus. Its ideal
$$
\mathcal I_f=\operatorname{Fitt}_2(R^1f_*\omega_{S/B}^{-2})
$$
@{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}, and $f_T\in\mathcal C(T)$ exactly when $\mathcal I_f\OO_T=0$. It vanishes after the faithfully @{term:def:flat-morphism/flat} cover, so it vanishes on $B$. Consequently $A_f=f_*\omega_{S/B}^{-2}$ is [invertible]{.other-sense} and @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, with the required smooth connected @{term:def:relative-evaluation/evaluation} divisor. The class $h_S$ descends through the fppf Picard sheaf [@stacks-0D24], its numerical conditions hold on @{term:def:base-scheme/geometric-fibres}, and its [canonical]{.other-sense} representative descends by @thm:coble-branch-normalized-picard. The @{term:def:endomorphism-monoid/involutions}, their equations, commutation and two-form signs descend with the @{term:def:cells/morphisms}. Their fixed @{term:def:scheme-as-lrs/schemes} commute with @{term:def:base-scheme/base-change}; invertibility of the fixed-divisor ideals and flatness descend [@stacks-04W8; @stacks-02L2]. Finally the contraction descends by (1), with its flatness, projectivity and specified @{term:def:base-scheme/geometric-fibres}. Arrows descend by full faithfulness of descent for @{term:def:cells/morphisms} and their defining equations.

For (4), the ambient space
$$
I=\underline{\mathrm{Isom}}_B(X_1,X_2)
 \times_B\underline{\mathrm{Isom}}_B(S_1,S_2)
$$
is an algebraic space @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} and separated over $B$ [@stacks-0DPL; @stacks-0DPM; @stacks-0DPP]. The tuple Isom sheaf is cut out by
$$
q_2\sigma_X=\sigma_Sq_1,\qquad
\sigma_X\iota_1=\iota_2\sigma_X,\qquad
\sigma_Xj_1=j_2\sigma_X,\qquad
\sigma_S^*h_{S,2}=h_{S,1}.
$$
The first three are @{term:def:closed-subset/closed} equalities in relative @{term:def:cells/morphism} spaces with separated @{term:def:codomain-of-a-map/targets}. For the last, the Coble family has $\OO_T\simeq f_{T*}\OO_{S_T}$ universally, by rationality of its @{term:def:base-scheme/geometric-fibres} and cohomology and @{term:def:base-scheme/base-change}. Its relative Picard functor is therefore an algebraic space [@stacks-0D2C]. Its geometrically integral @{term:def:base-scheme/fibres} imply separatedness [@stacks-0DNJ], so its zero section is @{term:def:closed-subset/closed} (see [@stacks-03KP]). The class condition is the @{term:def:codomain-of-a-map/inverse-image} of that zero section under $(\sigma_X,\sigma_S)\mapsto\sigma_S^*h_{S,2}-h_{S,1}$. The resulting @{term:def:closed-subset/closed} subspace of $I$ is the tuple Isom space. Compatibility with the contraction follows from (1), and the fixed divisors are determined by the intertwined @{term:def:endomorphism-monoid/involutions}. The diagonal has these Isom spaces as its @{term:def:base-scheme/base-changes}.
:::

::: {.theorem #thm:atlas-inputs-for-the-presented-locus title="Presented tuples and the atlas problem"}

Let $\mathcal P=[V^\circ/\widetilde G]\to\mathfrak F_{\mathrm{all}}$ be the @{term:def:cells/morphism} of @thm:presented-family-representability and @thm:all-isomorphism-target. Then:

1. @{term:def:isomorphism-of-objects/initial-isomorphisms} of presented tuples. For presented packages $B_f,B_{f'}$, the arrow map
$$
\underline{\mathrm{Isom}}_{\mathcal P}(f,f')\longrightarrow\underline{\mathrm{Isom}}_{\mathfrak F_{\mathrm{all}}}(B_f,B_{f'})
$$
is an @{term:def:isomorphism-of-objects/isomorphism}. In particular,
$$
\underline{\mathrm{Aut}}_{\mathfrak F_{\mathrm{all}}}(B_f)=\mathrm{Stab}_{\widetilde G}(f).
$$
2. *Full faithfulness.* The @{term:def:cells/morphism} $\mathcal P\to\mathfrak F_{\mathrm{all}}$ is @{term:def:faithful-functor/fully-faithful} on all @{term:def:base-scheme/bases}. Its @{term:def:codomain-of-a-map/image} is the @{term:def:subcategory} of $\mathfrak F_{\mathrm{all}}$ on the presented objects.
3. *The clopen component on the one-node locus.* By @thm:larger-fppf-comparison, the full framed enhancement @{term:def:scheme-as-lrs/scheme} on this locus is finite unramified and the [canonical]{.other-sense} presenting section is open and @{term:def:closed-subset/closed}. Consequently the restriction of $\mathcal P\to\mathfrak F_{\mathrm{all}}$ to this locus presents the [canonical]{.other-sense} clopen component, with no flatness hypothesis. It is an atlas of that component only; being an atlas of the whole @{term:def:codomain-of-a-map/target} would additionally require every object of $\mathfrak F_{\mathrm{all}}$ to be presented.
4. *The presentation question is decided negatively on complex points.* @thm:presentation-fails-on-complex-points exhibits a genuine object of @def:resolved-coble-cover-tuple, with a retained @{term:def:endomorphism-monoid/involution} $k$, whose quotient has @{term:def:canonical-bundle/canonical} square $0$, whereas every presented del Pezzo quotient has @{term:def:canonical-bundle/canonical} square $8$. An @{term:def:isomorphism-of-objects/isomorphism} of [complete]{.other-sense} tuples would identify these invariants, so none exists on any nonempty fppf cover; hence $\mathcal P$ is not essentially surjective. On the presented locus itself, @thm:larger-fppf-comparison supplies the [complete]{.other-sense} algebraic reconstruction and proves the clopen-component assertion of (3), but smoothness or open presentation cannot turn this into an atlas of $\mathfrak F_{\mathrm{all}}$: the failure is an explicit geometric nonisomorphism, not missing generation.
5. The intrinsic @{term:def:codomain-of-a-map/target} and the meaning of $T(Y)$. The accepted marked transfer and the unmarked @{term:def:replete-subcategory/essential-image} are not used to infer (4): they are statements about the enriched and unmarked @{term:def:codomain-of-a-map/targets} and about marking covers, not about arbitrary enhancement. The wider relative and @{term:def:hsd-arithmetic-subgroup/arithmetic} [comparisons]{.other-sense} remain those of @prob:B21 and @rmk:direct-coverage-scope, especially the excluded @{term:not:coxeter-polytope-faces/walls}, while the atlas of the presented subcategory is a different problem from an atlas of the whole @{term:def:codomain-of-a-map/target}. Moreover $T(Y)$ in @prop:second-involution-fibre is the set of presented one-node enhancements, not the set of all enrichments of $Y$ satisfying @def:resolved-coble-cover-tuple; the last set genuinely contains additional objects, for example the counterexample of (4).
:::

::: {.proof}
*1.* Let $B$ be locally Noetherian over $\CC$, let $p:S\to B$ be the @{term:def:coble-surface} family and $q:X\to S$ the @{term:def:finite-locally-free-module/finite-locally-free} degree-two cover with deck @{term:def:endomorphism-monoid/involution} $\iota$, whose @{term:def:base-scheme/geometric-fibres} $S_b$ are smooth rational surfaces and geometrically connected. Then $q^*:\mathrm{Pic}_{S/B}\to\mathrm{Pic}_{X/B}$ is @{term:def:injective-map/injective}.

Let $a\in\mathrm{Pic}_{S/B}(B)$ with $q^*a=0$. Passing to an fppf cover $T\to B$ we may suppose that $a_T$ is [represented]{.other-sense} by a line bundle $M$ on $S_T$, with @{term:def:base-scheme/base} projection $p_T:S_T\to T$ and cover $q_T:X_T\to S_T$, and that $q_T^*M\cong q_T^*p_T^*N$ for a line bundle $N$ on $T$, this being what $q^*a_T=0$ means in the relative Picard @{term:def:group/group} of $X_T/T$. Put $\varepsilon=M\otimes p_T^*N^{-1}$, a line bundle on $S_T$; then $q_T^*\varepsilon\cong\OO_{X_T}$, so applying the @{term:not:lattice-basic-invariants} of the @{term:def:finite-locally-free-module/finite-locally-free} degree-two cover $q_T:X_T\to S_T$ gives $\varepsilon^{\otimes2}\cong\mathrm{Nm}_{q_T}(q_T^*\varepsilon)\cong\OO_{S_T}$.

The associated $\OO_{S_T}$-algebra $A=\OO_{S_T}\oplus\varepsilon$, with the multiplication $\varepsilon\otimes\varepsilon\to\OO_{S_T}$ given by that @{term:def:isomorphism-of-objects/isomorphism}, is finite étale of @{term:def:degree-of-finite-morphism/degree} two over $S_T$; its Stein factorisation over $T$ is $\Spec p_{T*}A$, a finite étale $\OO_T$-algebra of @{term:def:degree-of-finite-morphism/degree} two, because $p_{T*}\OO_{S_T}=\OO_T$ for the smooth proper family with geometrically connected @{term:def:base-scheme/fibres}.

On every @{term:def:base-scheme/geometric-fibre} $S_b$ the @{term:def:group/group} $\mathrm{Pic}(S_b)$ is @{term:def:torsion-free-module/torsion-free} --- $S_b$ is a smooth rational surface, so $H^1(S_b,\OO)=H^2(S_b,\OO)=0$ and the exponential sequence identifies $\mathrm{Pic}(S_b)$ with the [free]{.other-sense} @{term:def:group/group} $H^2(S_b,\ZZ)$ --- hence $\varepsilon_b\cong\OO$ and $A_b\cong k_b\times k_b$, so the Stein algebra is [split]{.other-sense} at every geometric point of $T$.

A finite étale algebra of @{term:def:degree-of-finite-morphism/degree} two that is [split]{.other-sense} at every geometric point becomes [split]{.other-sense}, hence acquires its idempotent, after an étale cover $T'\to T$; over $T'$ therefore $A\cong\OO\oplus\OO$ and $\varepsilon\cong\OO$, so $M\cong p_T^*N$ and $a_{T'}=0$.

A section of the fppf sheaf $\mathrm{Pic}_{S/B}$ that vanishes after an fppf @{term:def:base-scheme/base-change} is zero, so $a=0$. The @{term:not:lattice-basic-invariants} identity alone gives only $\ker q^*\subseteq\mathrm{Pic}_{S/B}[2]$, and it is the fibrewise torsion-freeness together with the Stein and splitting construction above that removes the two-torsion.

Let $\sigma:B_f\to B_{f'}$ be an @{term:def:isomorphism-of-objects/isomorphism} of presented packages. @thm:presented-tuple-automorphism-sheaf(1) identifies the @{term:def:isomorphism-of-objects/isomorphism} sheaf of presented packages with that of $\mathcal P$, so $\sigma$ is a covering arrow $(g,t)\in\widetilde G$, and its equation $t^2(g\cdot f)=f$ is what makes it an automorphism of the package; the class $h=c^*\OO_{X^\sharp}(1)$ is computed from the contraction and $A$, both of which are determined by the package by @thm:all-isomorphism-target(1), so $\sigma_X^*h_2=h_1$. Applying $q^*$ and using $q^*h_{S,i}=h_i$ gives $q^*(\sigma_S^*h_{S,2})=\sigma_X^*q^*h_{S,2}=\sigma_X^*h_2=h_1=q^*h_{S,1}$, so $\sigma_S^*h_{S,2}=h_{S,1}$ by the relative injectivity of $q^*$. An @{term:def:isomorphism-of-objects/isomorphism} of packages that also carries $h_S$ is an @{term:def:isomorphism-of-objects/isomorphism} of [complete]{.other-sense} tuples, and conversely; hence the arrow map is bijective. The automorphism statement is the case $f=f'$.

*2.* Full faithfulness on every @{term:def:base-scheme/base} is (1) applied after @{term:def:base-scheme/base-change}, which is legitimate because the two Isom sheaves and $q^*$ all commute with @{term:def:base-scheme/base-change}.

*3.* A @{term:def:faithful-functor/fully-faithful} @{term:def:cells/morphism} is a monomorphism by definition of full faithfulness on @{term:def:fiber-over-point/fibre} categories over every @{term:def:base-scheme/base}. For a quotient $[U/G]$, the @{term:def:base-scheme/fibre-product} of its presentation with itself is $G\times U$. Over each object of the presented locus, @thm:larger-fppf-comparison identifies the full framed enhancement @{term:def:scheme-as-lrs/scheme} and its natural presenting section. That @{term:def:scheme-as-lrs/scheme} is finite unramified, hence separated, so the section is open and @{term:def:closed-subset/closed} by [@stacks-024T]. Its formation @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} and with every underlying arrow. The universal property of stackification therefore identifies the restriction of $\mathcal P$ with the [canonical]{.other-sense} clopen component on this locus. Essential surjectivity to an atlas of the whole @{term:def:codomain-of-a-map/target} would still require every enhancement to be presented.

*4.* The nonpresentation assertion is @thm:presentation-fails-on-complex-points: its two quotient @{term:def:canonical-bundle/canonical} squares are unequal on every nonempty @{term:def:base-scheme/base}. Independently, @thm:larger-fppf-comparison supplies the [complete]{.other-sense} linear-system reconstruction, its relative quadric and finite double cover, the [exact]{.other-sense} fixed-section incidence and the normalized branch equation on every locally Noetherian @{term:def:base-scheme/base} in the actual one-node locus. No residual generation or reduced-base hypothesis remains in that argument.
:::

::: {.theorem #thm:presentation-fails-on-complex-points title="Essential surjectivity of the presented quotient is false on complex points"}

Work over $\CC$, on $W=\PP^1_x\times\PP^1_y$, with $L=\OO_W(2,2)$ and the invariant section
$$
f=x^2+y^2+x^4+y^4+x^4y^4\in H^0(W,L^2).
$$
Let $X^\sharp\to W$ be the double cover with equation $z^2=f$, let $c:X\to X^\sharp$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, let $\iota$ be the Coble deck @{term:def:endomorphism-monoid/involution} $(x,y,z)\mapsto(-x,-y,-z)$, and let $Y=(q:X\to S,\iota,h_S)$ be the underlying polarized cover of the presented member. Retain the second @{term:def:endomorphism-monoid/involution} only as data, replacing it by
$$k(x,y,z)=(-x,y,z).$$
Then:

1. *The branch belongs to the displayed one-node family.* The branch $B=\{f=0\}$ has exactly one singular point, $(0,0)$, which is an @{term:def:nodal-curve}; the other three sign-fixed corners, $(\infty,0),(0,\infty),(\infty,\infty)$, are off $B$.
2. *$(Y,k,c)$ is a genuine object of @def:resolved-coble-cover-tuple.* The @{term:def:endomorphism-monoid/involution} $k$ @{term:def:commutative-diagram/commutes} with $\iota$, is antisymplectic, @{term:def:group-orbit/preserves} both classes $h=c^*A$ and $h_S$, has a nonempty smooth divisorial fixed locus, descends through the same equivariant $A_1$ contraction, and induces on $S$ an action preserving $h_S$ and the branch hence all four clauses hold.
3. The quotient has a different @{term:def:canonical-bundle/canonical-class}. Write $Q=\PP^1_u\times\PP^1_y$ with $u=x^2$. Then
$$Z_k:=X^\sharp/\langle k\rangle\simeq\Spec_Q\qty{\OO_Q\oplus\OO_Q(-1,-2)},$$
where the associated section is $\ell=u+y^2+u^2+y^4+u^2y^4$, whose zero locus is smooth. Consequently $K_{Z_k}=\pi^*\OO_Q(-1,0)$ for $\pi:Z_k\to Q$, and
$$K_{Z_k}^2=0.$$
4. *No presentation exists, on any nonempty fppf cover either.* Every presented del Pezzo quotient is $\PP^1\times\PP^1$, with $K_Y=-B/2$ and $K_Y^2=8$. An @{term:def:isomorphism-of-objects/isomorphism} of [complete]{.other-sense} tuples would identify this quotient @{term:def:canonical-bundle/canonical} square, hence $(Y,k,c)$ cannot be isomorphic to any presented tuple. The obstruction persists after every nonempty fppf @{term:def:base-scheme/base-change}, since its computation @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}.
5. *Essential surjectivity is therefore false already on complex points.* By (2)--(4), $\mathcal P\to\mathfrak F_{\mathrm{all}}$ is not essentially surjective. @thm:larger-fppf-comparison identifies its @{term:def:codomain-of-a-map/image} on the presented locus with the [canonical]{.other-sense} clopen component, but this can never be an atlas of $\mathfrak F_{\mathrm{all}}$. This does not contradict @thm:B24 or @prop:second-involution-fibre: $T(Y)$ there denotes only the presented one-node enhancement, not every enhancement admitted by @def:resolved-coble-cover-tuple, and the marked transfer chooses or compares presented objects rather than arbitrary enrichments.

:::

::: {.proof}
*1. The node and its boundary charts.* With $f_x=2x(1+2x^2+2x^2y^4)$ and $f_y=2y(1+2y^2+2x^4y^2)$, $(0,0)$ is a common zero of $f,f_x,f_y$, and $f_{xx}(0,0)=f_{yy}(0,0)=2$, $f_{xy}(0,0)=0$: the local equation starts $x^2+y^2$ with nonzero quadratic Hessian, hence is an @{term:def:nodal-curve} of $B$, and $z^2=f$ is an [ordinary]{.other-sense} $A_1$ double point there. If $x=0\neq y$, then $f_y=0$ forces $y^2=-1/2$ while $f(0,y)=y^2+y^4=-1/4\ne0$; the argument for $y=0\neq x$ is identical. If $xy\ne0$, put $a=x^2,b=y^2$ to get
$$a(1+b^2)=b(1+a^2)=-{1\over2},\qquad (a-b)(1-ab)=0.$$
When $ab=1$, necessarily $a+b=-1/2$, and then
$$f=a+b+a^2+b^2+a^2b^2=(a+b)+(a^2+b^2)+1=-{5\over4}\ne0.$$
When $a=b$, necessarily $a^3+a=-1/2$ and then $f=a(a+3/2)$, which is nonzero, because $a=0$ is excluded and $a=-3/2$ does not satisfy $a^3+a=-1/2$. This proves the only singularity in the chart. Set $v=x^{-1}$, $w=y^{-1}$: the normalized equations are
$$\begin{aligned}v^4f(v^{-1},y)&=1+y^4+v^2+v^4(y^2+y^4),\\w^4f(x,w^{-1})&=1+x^4+w^2+w^4(x^2+x^4),\\v^4w^4f(v^{-1},w^{-1})&=1+v^4+w^4+v^2w^4+v^4w^2.\end{aligned}$$
and at $v=0$ or $w=0$ these become $1+y^4$ or $1+x^4$, with simple zeros by the nonzero fourth derivative. Both at once are away from the branch, since $v^4w^4f(v^{-1},w^{-1})=1+v^4+w^4+v^2w^4+v^4w^2$ takes value $1$ at $(0,0)$. The other sign-fixed corners are therefore off the branch.

*2. The tuple and all its clauses.* The original presented member is the family with $q:X\to S$, deck @{term:def:endomorphism-monoid/involution} $\iota$, the relative class $h$ from @thm:presented-universal-family, and $h_S$ from @prop:relative-class-descends. In particular $h^2=4$, $h_S^2=h^2/2=2$, $h_S\cdot K_{S_b}=0$, and the class $h$ is the @{term:def:pullback-of-divisor/pullback} of $\OO_W(1,1)$ up to the [canonical]{.other-sense} @{term:def:base-scheme/base} [twist]{.other-sense}. The new map $k$ is an @{term:def:endomorphism-monoid/involution} of $X^\sharp$ preserving $f$, and it @{term:def:commutative-diagram/commutes} with $\iota$ because both composites equal $(x,-y,-z)$. Since $k$ @{term:def:commutative-diagram/commutes} with $\iota$ it @{term:def:group-orbit/preserves} $E=\Fix(\iota)$ and so descends through $c$; the same equivariant $A_1$ contraction and the same class $h=c^*A$ apply. On the presented model $h=(\pi c)^*\OO_W(1,1)$, possibly after the [canonical]{.other-sense} @{term:def:base-scheme/base} [twist]{.other-sense}, and $k$ pulls this line bundle back to an isomorphic one, so $k^*h=h$. Injectivity of $c^*$ on relative Picard classes, from the projection formula and $c_*\OO_X=\OO_{X^\sharp}$, then gives $k^*A=A$; and injectivity of $q^*$ gives preservation of $h_S$. On $W$ the locus $x=0$, and likewise $x=\infty$, is a smooth embedded fixed curve of $(x,y)\mapsto(-x,y)$, so the resolved fixed divisor is nonempty. It is a smooth relative effective Cartier divisor away from finitely many points, with the @{term:def:ordinary-double-point} resolved on $X$; at a generic fixed point the diagonalisable action has tangent eigenvalues $(1,-1)$, whose determinant is $-1$, so $k$ is antisymplectic. In particular it is not only an @{term:def:endomorphism-monoid/involution} with isolated fixed points. The Coble branch is the intrinsic ramification divisor of $q$, preserved because $k\iota=\iota k$, so clause 4 holds too. This proves $(Y,k,c)$ is an object of @def:resolved-coble-cover-tuple, independently of the presented del Pezzo @{term:def:endomorphism-monoid/involution}.

*3. The quotient algebra.* Put $u=x^2$ and $Q=\PP^1_u\times\PP^1_y$, and write $F=u+y^2+u^2+y^4+u^2y^4$. As an $\OO_Q$-module
$$\OO_Q[x,z]/\qty{x^2-u,z^2-F}
 =\OO_Q[z]/(z^2-F)\ \oplus\ x\,\OO_Q[z]/(z^2-F),$$
and $k$ acts by $+1$ on the first summand and $-1$ on the second. Hence the invariant algebra is $\OO_Q[z]/(z^2-F)$, and it is exactly the algebra $\OO_Q\oplus\OO_Q(-1,-2)$ whose covering line $L=\OO_Q(1,2)$ satisfies $L^2=\OO_Q(2,4)$. Thus the quotient has the displayed $\Spec_Q$ model. The branch $F$ is smooth: at $(0,0)$ one has $F_u=1+2u+2uy^4=1$; at $y=0$ one has $F=u(1+u)$, with roots $0,-1$ and derivative $F_u=1+2u=\pm1$; and if $y\ne0$, $F_y=2y(1+2y^2+2u^2y^2)=0$ and $F_u=0$ force $u(1+y^4)=-1/2$ and $y^2(1+u^2)=-1/2$, to which the same two-case analysis of (1) applies, again giving $F=-5/4$ or $a(a+3/2)$, never zero. For $v=u^{-1}$ and $w=y^{-1}$ the normalized equations are
$$\begin{aligned}v^2F(v^{-1},y)&=1+y^4+v+v^2(y^2+y^4),\\w^4F(u,w^{-1})&=1+u^2+w^2+w^4(u+u^2),\\v^2w^4F(v^{-1},w^{-1})&=1+v^2+w^4+vw^4+v^2w^2.\end{aligned}$$
At $v=0$ these reduce to $1+y^4$, at $w=0$ to $1+u^2$, all with simple zeros by the nonzero fourth derivatives, and at both infinities the normalized form of $v^2w^4F$ is $1+vw^4+v^2w^2+v^2+w^4$, with value $1$ at $(0,0)$. By the double-cover @{term:def:canonical-bundle/canonical} formula,
$$K_{Z_k}=\pi^*(K_Q\otimes L)=\pi^*\OO_Q(-1,0),$$
and $\OO_Q(-1,0)$ has zero self-intersection, hence $K_{Z_k}^2=0$.

*4. Why that is a counterexample.* In the presented model the del Pezzo quotient is $\PP^1\times\PP^1$, with $K_Y=-B/2$ a degree-eight del Pezzo, hence $K_Y^2=8$. Complete-tuple @{term:def:isomorphism-of-objects/isomorphisms} preserve $X^\sharp$, $c$ and the retained @{term:def:endomorphism-monoid/involution}, so they induce @{term:def:isomorphism-of-objects/isomorphisms} of the quotient by that @{term:def:endomorphism-monoid/involution} and preserve $K^2$; here $0\ne8$. The fourth power in the algebra and the normalization computations above are unchanged by any @{term:def:base-scheme/base-change}, so no fppf cover repairs it.
 Over one and the same underlying polarized cover $Y$ there are therefore at least two nonisomorphic [complete]{.other-sense} enhancements -- the presented del Pezzo enhancement and this $k$-enhancement -- with different retained-involution quotients. So the full @{term:def:base-scheme/fibre} $F^{-1}(Y)$ is not necessarily connected, [even]{.other-sense} before one uses nonisomorphism to fail essential surjectivity.

*5. Scope.* The accepted transfer produces a presented tuple and its descent but does not assert every enhancement carries it; @thm:B24 reconstructs the labelled one-node presentation on the @{term:def:period-map/period} open $O$, not arbitrary tuples with a second @{term:def:endomorphism-monoid/involution}. $T(Y)$ of @prop:second-involution-fibre is consequently that presented enhancement, while $(Y,k,c)$ is an additional enrichment admitted by @def:resolved-coble-cover-tuple without entering the presented @{term:def:codomain-of-a-map/image}.
:::

::: {.remark #rmk:direct-coverage-scope title="The direct image and relative comparisons"}

The presented cover stack is $[V^\circ/\widetilde G]$, with deck rigidification $[U/G]$ and generic inertia of orders four and two respectively. The @{term:def:period-map/period} [comparison]{.other-sense} uses the common @{term:def:group/group} $H=\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)=\Gamma_{\mathrm{lab}}$ and the inclusions
$$
(D_{\mathrm{cl}}\cap O)/H\subseteq O/H
 \subseteq(D^+\setminus Z_T)/H\subseteq D^+/H.
$$
The direct [image]{.other-sense} is $O/H$; @cor:direct-classical-coverage-fails supplies omitted classical objects. The full quotient $D^+/H$ normalizes the @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner divisor (@lem:d2-degree-two-base).

The one-node enhancement is unique on complex objects by @prop:second-involution-fibre. Over a finite type complex @{term:def:base-scheme/base} admitting a finite étale lattice-marking cover with @{term:def:period-map/periods} in $O$, @prop:marked-tuple-algebraizes constructs its compatible algebraic family and descent. The corresponding descent and Isom equalizers are @thm:unmarked-essential-image-and-two-fibres. Without any marking hypothesis, @thm:larger-fppf-comparison constructs the [canonical]{.other-sense} algebraic presentation over every locally Noetherian @{term:def:base-scheme/base}, identifies the full finite-unramified enhancement @{term:def:scheme-as-lrs/scheme}, its automorphism sheaves and the @{term:def:replete-subcategory/essential-image}, and proves the clopen-component assertion of @thm:atlas-inputs-for-the-presented-locus(3). The remaining broader problems are excluded-wall models, off-locus enhancement theory, further forgetful [comparisons]{.other-sense} and any atlas for the whole of $\mathfrak F_{\mathrm{all}}$ (@prob:B21).

The [comparison]{.other-sense} with all double covers carrying a $\tau$-lift also requires the covering line, the lift and their fppf transitions. For a double cover with branch $C$, the [odd]{.other-sense} eigensheaf $\mathcal M$ has multiplication $\mathcal M^{\otimes2}\to\OO$ and $\mathcal M^{\otimes2}\simeq\OO(-C)$. The relative presentation problem identifies this data, including its @{term:def:base-scheme/base} [twists]{.other-sense} and descent, with the fixed $L^{-1}$ presentation on charts. The further forgetful maps to polarized surfaces and contracted pairs are @prob:cover-singular-equivalence. A @{term:def:projective-variety/projective} construction covering the excluded square-$(-4)$ @{term:def:period-map/periods}, with its divisors and relative [comparisons]{.other-sense}, remains the problem of @cor:direct-classical-coverage-fails(5).
:::

::: {.remark #rmk:nonpresentation-scope title="The boundary of the presented image is actual, not merely unproved"}

@thm:presentation-fails-on-complex-points gives a second @{term:def:endomorphism-monoid/involution} $k$ whose quotient has $K_{Z_k}^2=0$, while the presented del Pezzo quotients have @{term:def:canonical-bundle/canonical} square $8$. Therefore $\mathcal P=[V^\circ/\widetilde G]$ cannot cover $\mathfrak F_{\mathrm{all}}$ [even]{.other-sense} on complex points. On the presented one-node locus, @thm:larger-fppf-comparison identifies its @{term:def:codomain-of-a-map/image} with the [canonical]{.other-sense} clopen component, but this cannot be an atlas of the full @{term:def:codomain-of-a-map/target}. Moreover, over one $Y$ there are at least two non-isomorphic enhancements whose quotient @{term:def:canonical-bundle/canonical} squares differ ($0$ and $8$), so the full @{term:def:base-scheme/fibre} of enhancements of $Y$ need not be connected. The same larger [comparison]{.other-sense} gives the [complete]{.other-sense} finite-unramified classification and centralizer sheaves of all those enhancements; it does not infer connectedness or identify the full @{term:def:base-scheme/fibre} with $T(Y)$. For clarity, $T(Y)$ in @prop:second-involution-fibre is the set of the presented one-node enhancements only and is not the set of all enrichments of $Y$ admitted by @def:resolved-coble-cover-tuple. The excluded square-$(-4)$ @{term:not:coxeter-polytope-faces/walls} and off-locus enhancement theory remain independent subsequent obligations.
:::

::: {.theorem #thm:one-node-44-wider-coverage-fails title="The one-node $(4,4)$ presentation does not cover the wider smooth locus"}
Work over $\bC$. Let
$$
Z_T=\bigcup_{\substack{\delta\in T_\Co\\\delta^2=-2}}
  (\delta^\perp\cap D^+),\qquad
\Gamma=R_{\mathrm{gent}}\cap\Orth^+(T_\Co),
$$
and let $\mathcal P_{\mathrm{dir}}\subset D^+$ be the @{term:def:period-map/periods} of full integral markings of resolved one-node invariant $(4,4)$ tuples that carry the four labels to the standard model. Write $F$ for the forgetful construction from these tuples to their objects in the wider smooth nef-degree-two cover stack $\mathcal K_2^{\mathrm{an}}$ of @lem:d2-degree-two-base. There is a @{term:def:saturation/primitive-vector} $t\in T_\Co$ with $t^2=-4$ such that $W_t=t^\perp\cap D^+$ has the following properties.

1. $\mathcal P_{\mathrm{dir}}\cap W_t=\varnothing$.
2. $W_t\setminus Z_T$ is dense and open in $W_t$. Every $\Gamma$-orbit in it is the @{term:def:period-map/period} of an actual object of $\mathcal K_2^{\mathrm{an}}$, and none of those objects is isomorphic, as a polarized Coble cover, to the underlying object of a one-node $(4,4)$ tuple.
3. Consequently $F$ is not essentially surjective, and the direct one-node @{term:def:period-map/period-map} is not onto $(D^+\setminus Z_T)/\Gamma$. In particular, the forgetful [comparison]{.other-sense} cannot be an @{term:def:equivalence-of-objects} with the whole wider smooth stack or use its whole smooth @{term:def:period-map/period} open.
4. There is a nonempty Zariski-open subset $U$ of the relevant @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} component such that every intrinsic smooth polarized object with @{term:def:period-map/period} in $U$ is isomorphic to the underlying object of a one-node $(4,4)$ tuple. This is a pointwise assertion about @{term:def:isomorphism-of-objects/isomorphism} classes.
:::

::: {.proof}
- **<1>1.** Construct an integral mixed root. Use the standard marked gluing of @prop:coble-enriques-ambient-isometry and @prop:coble-block-compatibility. In the $U(2)$ summand of $S_\Co$, let $e,f$ be @{term:def:isotropic-subspace/isotropic} with $e\cdot f=2$, and let $e',f'$ be such a @{term:def:based-module} in the $U(2)$ summand of $T_\Co$. Put
  $$
  H=e+f,\qquad s=e-f,\qquad t=e'-f',\qquad A=2H-\alpha.
  $$
  Here $\alpha$ is the additional $(-2)$-summand of $S_\Co$, @{term:def:orthogonal-complement/orthogonal} to the displayed $U(2)$. Thus $H^2=4$, $s^2=t^2=-4$, $t$ is @{term:def:saturation/primitive}, and $H\cdot s=H\cdot t=\alpha\cdot s=\alpha\cdot t=0$. Each $U(2)$ discriminant block has exactly one class of quadratic value $1$ in $\bQ/2\bZ$: on the @{term:def:codomain-of-a-map/source} it is $[s/2]=[H/2]$, and on the anti-invariant side it is $[t/2]=[(e'+f')/2]$. The @{term:def:congruence-group/block-compatible} anti-isometry therefore identifies these two classes, so
  $$
  r:=\frac{s+t}{2}\in L_{K3},\qquad r^2=-2,\qquad
  H\cdot r=\alpha\cdot r=A\cdot r=0.
  $$
  Since $s$ is @{term:def:orthogonal-complement/orthogonal} to every anti-invariant @{term:def:period-map/period}, $r^\perp\cap D^+=W_t$. The [exact]{.other-sense} block computation is `research/669-coble-projective-coverage/checks/d7_compute.py`, with its transcript `d7_compute.out`; the displayed orthogonality to the additional $(-2)$-summand then gives $A\cdot r=0$.

- **<1>2.** Exclude every direct @{term:def:period-map/period} from $W_t$. On a one-node model @prop:one-node-period-image identifies
  $$
  A=2H-\alpha=\widehat\pi^*(-K_{\widehat Y}),
  $$
  where $\widehat\pi$ is finite and $\widehat Y$ is the degree-seven del Pezzo obtained by blowing up $\bP^1\times\bP^1$ at the node. Hence $A$ is @{term:def:ample-line-bundle}. If $x\in\mathcal P_{\mathrm{dir}}\cap W_t$, then $r$ is @{term:def:orthogonal-complement/orthogonal} to $x$ and is algebraic on the corresponding marked @{term:def:k3-surface/k3-surface}. Riemann--Roch gives
  $$
  h^0(r)+h^0(-r)=h^1(r)+\frac{r^2}{2}+2\ge1,
  $$
  so one of $r,-r$ is effective. Its intersection with the @{term:def:ample-line-bundle/ample-class} $A$ would be positive, contradicting $A\cdot r=0$.

- **<1>3.** Realize the missing wider smooth objects. For any $(-2)$-root $\delta\in T_\Co$, equality $\delta^\perp\cap W_t=W_t$ would imply $\delta\in\bQ t\cap T_\Co=\bZ t$, impossible because $\delta^2=-2$ while $t^2=-4$. Thus every intersection $\delta^\perp\cap W_t$ is a proper @{term:def:closed-analytic-subset} of $W_t$. Local finiteness and the Baire theorem make $W_t\setminus Z_T$ dense and open. @lem:d2-degree-two-base(2) realizes every $\Gamma$-orbit in it by an actual wider smooth polarized Coble cover with the prescribed integral ramification and numerical-polarization labels. The realization uses [@AEH24, Lemma 2.7(1)] with avoidance of $Z_T$ and an invariant @{term:def:ample-line-bundle/ample-class}.

  The common @{term:def:group/group} is the full four-label restriction @{term:def:codomain-of-a-map/image}, with no memberwise chamber condition. @prop:coble-cong-point-stabilizer(1) identifies $R_{\mathrm{gent}}$ with $\Gamma^{\mathrm{cong}}_{\Co,2}$; @thm:B25 then identifies $\Gamma$ with the restriction @{term:def:codomain-of-a-map/image} of the ambient isometries preserving the four labels, so re-marking a direct tuple by such an isometry leaves its @{term:def:period-map/period} in $\mathcal P_{\mathrm{dir}}$. The @{term:def:period-map/period} [comparison]{.other-sense} uses this $\Gamma$-invariance of $\mathcal P_{\mathrm{dir}}$. If an object realized over $x\in W_t\setminus Z_T$ were isomorphic to $F(b)$, its @{term:def:period-map/period} @{term:def:group-orbit/orbit} would belong to $\mathcal P_{\mathrm{dir}}/\Gamma$. Choosing the representative of that same @{term:def:group-orbit/orbit} over $x$ would then put $x$ in $\mathcal P_{\mathrm{dir}}\cap W_t$, contrary to <1>2. This proves (2), and (3) follows immediately.

- **<1>4.** @prop:one-node-period-image(2) supplies a nonempty Zariski-open subset of the direct @{term:def:hsd-period-domain/period} component. Every direct @{term:def:period-map/period} avoids $Z_T$ by the same effective-root argument used in @thm:coble-period-surjectivity. If an intrinsic smooth polarized object has @{term:def:period-map/period} in that open subset, choose a direct tuple with the same @{term:def:period-map/period} after the common-group identification. @thm:coble-degree-two-torelli applies to these two actual nef-degree-two covers and gives the stated @{term:def:isomorphism-of-objects/isomorphism} respecting the covers and numerical classes. This proves (4).
:::

::: {.remark #rmk:one-node-44-wider-coverage-scope title="The two coverage obstructions"}
The @{term:not:coxeter-polytope-faces} $W_t$ above supplies omitted objects in the wider smooth locus. The classical obstruction of @cor:direct-classical-coverage-fails uses a @{term:not:coxeter-polytope-faces} $W_v$ whose half-class avoids the nodal-sextic arrangement classes. The incidence of the particular $W_t$ with the classical locus, and @{term:def:projective-variety/projective} models for the omitted objects, are the remaining coverage questions of @prob:B21 and @rmk:direct-coverage-scope.
:::

## Computations {#sec-computational-record}

### Explicit invariant branch curve {#sec-explicit-curve}

::: {.example #ex:one-node-branch-curve title="an invariant $(4,4)$ curve with one node"}
On the affine chart $x_0=y_0=1$ of $Y$, let

$$
\begin{aligned}
f(x,y)={}&29x^4y^4+23x^4y^2+19x^4
 +17x^3y^3+13x^3y\\
&+11x^2y^4+7x^2y^2+x^2
 +5xy^3+xy+3y^4+2y^2.
\end{aligned}
$$

Each monomial of $f$ has [exponents]{.other-sense} at most $4$ in each variable and [even]{.other-sense} total @{term:def:degree-line-bundle-curve/degree}, so $f$ is a $\tau$-invariant section of $\mathcal O_Y(4,4)$.
The constant term of $f$ is $0$, and its quadratic part $x^2+xy+2y^2$ has discriminant $1-8=-7\ne0$.
So by @lem:node-condition the curve $B=(f=0)$ has an @{term:def:nodal-curve} at the $\tau$-fixed point $p=(0,0)$.

On the chart $(x,y)$ the ideal $(f,\partial_xf,\partial_yf)$ has reduced lexicographic Gröbner [basis]{.other-sense} $\{x,y\}$.
On each of the other three standard affine charts of $Y=\bP^1\times\bP^1$, the ideal of the dehomogenized equation and its two partial derivatives has Gröbner [basis]{.other-sense} $\{1\}$.
So $p$ is the only singular point of $B$.

Smoothness away from $p$ is a Zariski-open condition on the @{term:def:irreducible-closed-subset/irreducible} @{term:def:linear-system-divisors/linear-system} of invariant curves through $p$, and $B$ satisfies it.
So a general invariant curve with an @{term:def:nodal-curve} at $p$ is smooth away from $p$.
:::
