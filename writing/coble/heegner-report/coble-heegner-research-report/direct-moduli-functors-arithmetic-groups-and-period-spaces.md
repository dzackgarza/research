# Direct moduli functors, arithmetic groups, and period spaces {#sec-moduli-groups}

## The resolved-cover moduli problem {#sec-cover-moduli}

The surface @{term:def:globular-boundary/target} is the functor of @def:coble-surface-family, with the chosen degree-two variant of @def:coble-family-degree-two where stated. The auxiliary construction retains a K3 cover, a second @{term:def:endomorphism-monoid/involution} and a contraction on the one-node open locus over locally Noetherian @{term:def:calculus-integrable/complex-schemes}. Its [comparison]{.other-sense} with the surface functor is @prob:cover-singular-equivalence.

::: {.definition #def:resolved-coble-cover-tuple title="Coble K3 covers with a second involution and a contraction" defines="$\mathfrak R_2$"}
Consider the groupoid over $B$ whose objects consist of an object $(q:X\to S,h_S)$ of $\mathcal K_2(B)$, a second @{term:def:endomorphism-monoid/involution} $j\in\operatorname{Aut}_B(X)$, and a @{term:def:projective-variety/projective} contraction $c:X\to X^\sharp$ over $B$ with the following properties. Write $\iota=\iota_{\Co}$ for the cover @{term:def:endomorphism-monoid/involution}, $E$ for its ramification divisor and $h=q^*h_S$.

1. $X\to B$ is a smooth proper K3 family. The @{term:def:endomorphism-monoid/involutions} $j$ and $\iota$ commute, $j^*$ is $-1$ on each @{term:def:base-scheme/fibre}'s holomorphic two-form, and $j^*h=h$. The divisorial fixed locus $R_X$ of $j$ is a relative effective Cartier divisor @{term:def:flat-morphism/flat} over $B$.
2. $X^\sharp\to B$ is @{term:def:flat-morphism/flat} and @{term:def:projective-variety/projective}. On every @{term:def:base-scheme/geometric-fibre}, $c$ is the contraction of $E$ to one $A_1$ point and is an @{term:def:isomorphism-of-objects/isomorphism} elsewhere.
3. The @{term:def:cells/morphism} $c$ is equivariant for both @{term:def:endomorphism-monoid/involutions}, and $h$ is the @{term:def:pullback-of-divisor/pullback} of a @{term:def:ample-line-bundle/relatively-ample} class in $\operatorname{Pic}_{X^\sharp/B}(B)$.
4. The induced @{term:def:endomorphism-monoid/involution} on $S=X/\langle\iota\rangle$ @{term:def:group-orbit/preserves} $h_S$ and its branch divisor.

Arrows are Cartesian @{term:def:isomorphism-of-objects/isomorphisms} of the families commuting with $q$, $c$, $\iota$ and $j$ and carrying $h_S$ and the indicated divisors to their counterparts. @{term:def:pullback-of-divisor/initial-pullback} gives the functor on @{term:def:base-scheme/bases}. A relative Picard class is the chosen @{term:def:numerical-polarization/polarization} datum; a representing line bundle is additional data. Let @{term:def:resolved-coble-cover-tuple} denote the fppf stackification of this groupoid.
:::

The symbols $\iota_{\mathrm{dP}}$ and $\mch$ denote $j$ and $h$. A marked object's chamber $\mcc$ is the @{term:def:codomain-of-a-map/image} of its @{term:def:ample-cone} under that marking; its closure is the marked @{term:def:nef-cone}. Extra markings are defined in @def:coble-marking-change-group. Forgetting $j$, $c$ and a marking gives maps to the corresponding cover problem. The @{term:def:base-scheme/fibres} of the map forgetting $j,c$ are described in @prop:enriched-forgetful-two-fibres and @thm:larger-fppf-comparison; the @{term:def:codomain-of-a-map/images} of the further forgetful maps remain to be determined. An integral @{term:def:lattice-involutions-k3} need not be induced by an automorphism of a given surface (@cor:no-del-pezzo-involution-coble-cover).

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

Let $Y=(X\xrightarrow q S,\iota,h_S)$ be a complex object of $\mathcal K_2^{\mathrm{an}}$ with @{term:def:period-map/period} in $O$ of @thm:B24. Let $T(Y)$ be the set of pairs $(j,c)$ making $Y$ a one-node invariant $(4,4)$ tuple, with contraction @{term:def:codomain-of-a-map/targets} identified by their unique compatible @{term:def:isomorphism-of-objects/isomorphisms}. Write $h=q^*h_S$ and $\alpha=[\Fix(\iota)]$. Then:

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
:::

::: {.proof}
For (1), choose a line bundle $\mathfrak a$ representing the @{term:def:ample-line-bundle/ample-class} on $X^\sharp$ with $L=c^*\mathfrak a$ representing $h$. The contraction is proper and birational onto a normal surface with one @{term:def:ordinary-double-point}, so $c_*\OO_X=\OO_{X^\sharp}$. The projection formula gives
$$
H^0(X,L^m)=H^0(X^\sharp,\mathfrak a^m),\qquad
X^\sharp=\Proj_{\bC}\bigoplus_{m\ge0}H^0(X,L^m).
$$
An @{term:def:isomorphism-of-objects/isomorphism} $\sigma_X^*L\simeq L$ induces a graded automorphism of this section ring and hence $\sigma^\sharp$. Changing that @{term:def:isomorphism-of-objects/isomorphism} by a scalar rescales @{term:def:degree-of-finite-morphism/degree} $m$ by its $m$-th power and acts trivially on $\Proj$. The construction is therefore independent of that choice, @{term:def:commutative-diagram/commutes} with composition and satisfies $c\sigma_X=\sigma^\sharp c$. Conjugation transports both @{term:def:endomorphism-monoid/involutions}, their fixed divisors and the @{term:def:ample-line-bundle} @{term:def:pullback-of-divisor/pullback} relation, giving the action.

For (2), @thm:B24 supplies a marked tuple at the given @{term:def:period-map/period}. Its underlying polarized cover is isomorphic to $Y$ by @thm:coble-degree-two-torelli, so $T(Y)$ is nonempty. Any two such tuples have @{term:def:period-map/periods} in the same $\Gamma_{\Co,2}$-orbit. By @thm:B25 and @thm:gamma-co-is-the-stack-monodromy the element relating the @{term:def:period-map/periods} lifts to an ambient isometry preserving the four labels. Change one marking by that isometry. The two marked tuples now have the same @{term:def:period-map/period} and the same @{term:def:ample-line-bundle/ample-class} $2h-\alpha$, so @lem:chamber-from-marked-period identifies them. On the common underlying object this is an automorphism carrying one enhancement to the other.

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

Here $T(Y)$ counts only the presented one-node enhancements. In the larger groupoid of @def:resolved-coble-cover-tuple there can be a second enhancement of the same $Y$ with a different quotient, as in @thm:presentation-fails-on-complex-points.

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
is @{term:def:ample-line-bundle/relatively-ample}. The relation $qc=g$ gives $h=c^*h_{\mathcal X}$, and $h_{\mathcal X}$ is @{term:def:ample-line-bundle/relatively-ample}.
5. For every @{term:def:base-scheme/base-change} $T\to V^\circ$,
$$
g_{T*}\OO_{\widehat{\mathcal X}_T}=\OO_{Y\times T}\oplus L_T^{-1}
$$
as algebras, and the pulled-back $c_T$ is the Stein contraction. The covers, contractions, relative Cartier divisors and classes in (1)--(4) commute with this @{term:def:base-scheme/base-change}. In particular $R_T$ is the pulled-back ramification divisor and $\pi_T^{-1}(\widetilde{\mathcal B}_T)=2R_T$.
6. The construction is $\widetilde G$-equivariant. An element $(g,t)$ carries the equation $f$ to $t^2(g\cdot f)$, acts on the cover algebra through the [canonical]{.other-sense} lift and the scalar $t$, and permutes the four pieces according to $g(p_i)$. A single piece carries the action of its point @{term:def:group-orbit/stabilizer}.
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

For (3), the Coble quotient and its relative class satisfy the defining family conditions by @cor:presented-universal-quotient. @{term:def:pullback-of-divisor/initial-pullback} on relative Picard classes is @{term:def:injective-map/injective} (@prop:coble-relative-picard-cohomology(1)). Indeed a class $a$ in its @{term:def:kernel-cokernel} satisfies $2a=0$ by the @{term:not:lattice-basic-invariants} for the @{term:def:finite-locally-free-module/finite-locally-free} double cover. On every @{term:def:base-scheme/geometric-fibre} $S_b$, rationality makes $\Pic(S_b)$ @{term:def:torsion-free-module/torsion-free}, so $a_b=0$. The relative Picard space is unramified because its tangent spaces are $H^1(S_b,\OO_{S_b})=0$; the equalizer of $a$ with its zero section is therefore open and contains every geometric point, hence is the whole @{term:def:base-scheme/base}. This also applies after @{term:def:base-scheme/base-change}. A compatible @{term:def:isomorphism-of-objects/isomorphism} preserving $h$ consequently @{term:def:group-orbit/preserves} $h_S$. Conversely an @{term:def:isomorphism-of-objects/isomorphism} of the resolved-cover tuples intertwines $j$ and the intrinsic contraction, and therefore induces the same quotient automorphism $g$ used in the proof of (1); it @{term:def:group-orbit/preserves} $R,E,h,\alpha,A$. This identifies the two automorphism sheaves. At a complex point @prop:second-involution-fibre identifies the tuple automorphisms with those of the underlying polarized cover and proves uniqueness.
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
5. *Essential surjectivity is therefore false already on complex points.* By (2)--(4), $\mathcal P\to\mathfrak F_{\mathrm{all}}$ is not essentially surjective.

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

*5.* The two enhancements in (4) have nonisomorphic quotients by the second @{term:def:endomorphism-monoid/involution}. An @{term:def:isomorphism-of-objects/isomorphism} of tuples would descend to an @{term:def:isomorphism-of-objects/isomorphism} of those quotients. Thus the additional enhancement is outside the @{term:def:replete-subcategory/essential-image}.
:::

The clopen component described by @thm:larger-fppf-comparison is the presented locus. The reconstruction in @thm:B24 and uniqueness in @prop:second-involution-fibre concern that locus. The additional enhancement therefore prevents the presentation from being an atlas for $\mathfrak F_{\mathrm{all}}$.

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

## Comparison with the presented locus

::: {.lemma #lem:literal-tuple-underlying-presentation title="Underlying presentations of arbitrary retained enhancements"}

Let $Y=(q:X\to S,\iota,h_S)$ be a complex object of $\mathcal K_2^{\mathrm{an}}$, and suppose that $j$ and $c$ exist satisfying every clause of @def:resolved-coble-cover-tuple, with no condition that $j$ be the presenting @{term:def:endomorphism-monoid/involution} or $j\ne\iota$. Then $Y$ is isomorphic, as a polarized Coble cover, to the underlying object of an actual one-node invariant $(4,4)$ presentation. In particular its @{term:def:period-map/period} lies in $O$.

:::

::: {.proof}
Write $E=\Fix(\iota)$, $h=q^*h_S$, and choose a line $H$ representing $h$. The allowed contraction gives $h=c^*A$ with $A$ @{term:def:ample-line-bundle}, so $H$ is @{term:def:nef-cone/nef} and big, $H\cdot E=0$, and every @{term:def:irreducible-closed-subset/irreducible} curve $D$ with $H\cdot D=0$ is contained in $E$. Throughout this proof $D^2$ is [even]{.other-sense}, by @{term:not:divisor-adjunction/adjunction} on the @{term:def:k3-surface/k3-surface}. No condition on $j$ is used below; only this permitted contraction and the Coble cover are needed.

**1. Cohomology and base-point freeness.** Big-and-nef vanishing and Riemann--Roch on a @{term:def:k3-surface/k3-surface} (see [@Huy16, Chapter 2, Proposition 3.1 and Remark 3.3]) give, for $n>0$,
$$
H^i(X,nH)=0\quad(i>0),\qquad h^0(X,nH)=2+2n^2.
$$
Trace splitting for $q$ identifies the invariant part with $H^0(S,nh_S)$. It is a direct summand, so its higher cohomology also vanishes. Rationality of $S$, $h_S^2=2$, $K_S h_S=0$, and Riemann--Roch give
$$
h^0(V_n^+)=h^0(V_n^-)=1+n^2,\qquad V_n=H^0(X,nH).
$$
In particular $h^0(H)=4$. If $|H|$ were not base-point [free]{.other-sense}, Saint-Donat's fixed-part theorem [@Huy16, Chapter 2, Corollary 3.15(ii)] would give $H=mF+\Gamma$, with $F$ a smooth [elliptic]{.other-sense} pencil @{term:def:base-scheme/fibre}, $\Gamma\cong\PP^1$ the unique fixed rational component, $m\ge2$, and $m+1=h^0(H)=4$. Hence $m=3$, $F\Gamma=1$, and $H\Gamma=1$. The @{term:def:endomorphism-monoid/involution} $\iota$ @{term:def:group-orbit/preserves} $\Gamma$ but cannot fix it pointwise: its only fixed curve is $E$, and $H\Gamma=1\ne0=H\cdot E$. Thus $q|_\Gamma$ has generic @{term:def:degree-of-finite-morphism/degree} two, and the projection formula for the actual [pullback]{.other-sense} $H=q^*h_S$ makes $H\Gamma$ @{term:def:even-lattice/even}, a contradiction. Therefore $|H|$ is base-point [free]{.other-sense}.

2. The @{term:def:codomain-of-a-map/image} is a smooth quadric and a double cover. The [complete]{.other-sense} system gives $\varphi:X\to\PP^3$. Its @{term:def:codomain-of-a-map/image} is integral and @{term:def:polarization/nondegenerate}. In the notation of step 1, multiplication on the invariant part maps a rank-six @{term:def:codomain-of-a-map/source} to $V_2^+$ of dimension five, so there is a nonzero invariant quadratic equation containing that @{term:def:codomain-of-a-map/image}. The nondegeneracy and integrality force the @{term:def:codomain-of-a-map/image} to be the whole quadric $Q$, and the @{term:def:degree-line-bundle-curve/degree} formula gives
$$
4=H^2=\deg(\varphi)\,\deg(Q).
$$
Consequently $\varphi$ has generic @{term:def:degree-of-finite-morphism/degree} two.

Suppose $Q$ were a @{term:def:closed-cone/cone}. A tangent plane along a ruling has intersection $2\ell$ with $Q$ away from the vertex. Since $E$ is the only $H$-null curve, its @{term:def:pullback-of-divisor/pullback} would have the form $H=2D+mE$ in $\Pic(X)$ for an integral divisor $D$ and an integer $m$. From $H\cdot E=0$ and $E^2=-2$ one obtains $DE=m$, and hence
$$
4=H^2=4D^2+2m^2.
$$
The right side is $0$ or $2\pmod8$ because $D^2$ is [even]{.other-sense}, a contradiction. Therefore $Q$ is smooth, $Q\cong\PP^1\times\PP^1$. The positive-dimensional @{term:def:base-scheme/fibres} of $\varphi$ are exactly the curves null for $H$, hence only $E$.

Let $X\to W\to Q$ be the Stein factorization [@stacks-03GY]. Then $W$ is normal, $\varphi$ factors as $X\xrightarrow{c_0}W\xrightarrow{\pi}Q$ with $c_{0*}\OO_X=\OO_W$, and $W$ has precisely the singularities of the section-ring contraction of a big-and-nef K3 class [@Huy16, Chapter 2, Remark 3.4]. Since only the single $(-2)$-curve $E$ is contracted, $W$ has exactly one $A_1$ point and is smooth elsewhere. The trivializing two-form on $X$ descends off that point and extends across the normal Gorenstein surface, so $\omega_W\simeq\OO_W$. Finally $\pi$ is finite of @{term:def:degree-of-finite-morphism/degree} two and @{term:def:flat-morphism/flat} by miracle flatness [@stacks-00R4]: its @{term:def:codomain-of-a-map/source} local rings are Cohen--Macaulay, those of $Q$ are [regular]{.other-sense}, and finiteness gives the dimension equality. Thus
$$
\pi_*\OO_W=\OO_Q\oplus M^{-1},\qquad z^2=f
$$
for a line $M$ and a section $f$. The double-cover @{term:def:canonical-bundle/canonical} formula gives $\omega_W=\pi^*(\omega_Q\otimes M)$. Since $\Pic(Q)$ is @{term:def:torsion-free-module/torsion-free} and $\omega_W\simeq\OO_W$, $M=\omega_Q^{-1}=\OO_Q(2,2)$. The section $f$ has bidegree $(4,4)$, with exactly the @{term:def:nodal-curve} corresponding to the $A_1$ point of $W$ and no other singularity. The original $X$ is its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, unique up to unique @{term:def:isomorphism-of-objects/isomorphism}; $c_0$ is the standard contraction and its trace deck is the presenting del Pezzo @{term:def:endomorphism-monoid/involution}.

3. The @{term:def:endomorphism-monoid/involution} and the node have the standard form. The Coble deck acts on the [complete]{.other-sense} system and on $Q$. Step 1 gives each of its eigenspaces on $V_1$ dimension two, so its fixed locus in $\PP^3$ consists only of the projectivizations of those two subspaces. The invariant quadratic equation is block diagonal between them, and both binary blocks are @{term:def:polarization/nondegenerate}. Hence each line meets $Q$ in two distinct points, giving four fixed corners and no fixed ruling or ruling-exchange graph on $Q$.

It follows that $\iota$ @{term:def:group-orbit/preserves} both rulings and is conjugate on $Q$ to $\tau(x,y)=(-x,-y)$. If $\epsilon$ is its sheet multiplier on the covering line, then the two-form $dx\wedge dy/z$ changes by $\det(\tau)/\epsilon$. Since the given Coble @{term:def:endomorphism-monoid/involution} is antisymplectic and $\det(\tau)=1$, $\epsilon=-1$; this is precisely the negative Coble lift. The unique $A_1$ node is fixed by $\iota$, hence is one of the four corners. The other corners avoid $f$: vanishing there would make the invariant equation have no linear term and would give a second singular point of the double cover. This is exactly the invariant one-node $(4,4)$ presentation of the actual construction, with the same $H$ and branch data. The unique compatible @{term:def:isomorphism-of-objects/isomorphism} of contracted @{term:def:codomain-of-a-map/targets} identifies the original $(q,h_S)$ with that of this presentation; the retained arbitrary $j$ is not used in this identification. Its @{term:def:period-map/period} is consequently in $O$ by the forward direction of @thm:direct-projective-essential-image(1).

:::

::: {.proposition #prop:enriched-forgetful-two-fibres title="The 2-fibres of the enriched forgetful map"}

Work over locally Noetherian @{term:def:calculus-integrable/complex-schemes}, and let
$$
F:\mathfrak R_2\longrightarrow\mathcal K_2,\qquad (q:X\to S,h_S,j,c)\longmapsto(q:X\to S,h_S),
$$
be the map of @def:resolved-coble-cover-tuple forgetting the second @{term:def:endomorphism-monoid/involution} and the contraction, with the conventions of @def:coble-family-degree-two for its @{term:def:codomain-of-a-map/target}. Over $\bC$ it is @{term:def:permutation-representation/faithful}, and its @{term:def:replete-subcategory/essential-image} on geometric points and @{term:def:isomorphism-of-objects/isomorphism} classes consists of the objects of $\mathcal K_2^{\mathrm{an}}$ whose @{term:def:period-map/period} lies in $O$ (@thm:direct-projective-essential-image(1) for the forward inclusion and @lem:literal-tuple-underlying-presentation for the converse).

1. *The presented component of the 2-fibre at a complex point.* Let $Y\in\mathcal K_2^{\mathrm{an}}(\Spec\bC)$ have @{term:def:period-map/period} in $O$. Let $F^{-1}_{\mathrm{pres}}(Y)$ be the full subgroupoid of $F^{-1}(Y)$ on the presented one-node enhancements. By @prop:second-involution-fibre it is the connected groupoid with object set $T(Y)$, and at $b\in T(Y)$ its @{term:def:endomorphism-monoid/automorphism-group} is $\im(\Aut(b)\to\Aut(Y))$, so it is equivalent to the classifying groupoid of that @{term:def:group/group}; the [comparison]{.other-sense} $\Aut_{\mathfrak R_2}(b)\to\Aut_{\mathcal K_2}(Y)$ is @{term:def:injective-map/injective} with that @{term:def:codomain-of-a-map/image}, of @{term:def:index} $\abs{T(Y)}$ within the presented subset. This describes only that component: @thm:presentation-fails-on-complex-points produces a second enhancement from a nonpresented second @{term:def:endomorphism-monoid/involution}, with a different $j$-quotient, so the full @{term:def:base-scheme/fibre} $F^{-1}(Y)$ need not be connected.
2. *Fullness only within the presented component.* On that component, surjectivity of the [comparison]{.other-sense} on @{term:def:isomorphism-of-objects/isomorphism} sheaves at $Y$ holds exactly when $T(Y)$ is a singleton, that is exactly when $\Aut(Y)=\im(\Aut(b)\to\Aut(Y))$ for a presented $b$; an automorphism outside that @{term:def:codomain-of-a-map/image} carries $(j,c)$ to a different presented pair and supplies no arrow of $\mathfrak R_2$ at $b$. This @{term:def:index} is therefore a genuine defect of fullness only for the presented subset; it is not a count of all enrichments and yields no formula for the @{term:def:group-orbit/stabilizers} or connected components of the fuller @{term:def:base-scheme/fibre}.
3. Nonempty iff the @{term:def:period-map/period} is in $O$, not connectedness. At a geometric point $b$, the full @{term:def:fiber-over-point/fibre} category $F^{-1}(Y_b)$ is nonempty exactly when the @{term:def:period-map/period} lies in $O$ and empty otherwise, by the forward inclusion of @thm:direct-projective-essential-image(1) and the converse in @lem:literal-tuple-underlying-presentation. Unlike the presented component in (1), the full @{term:def:base-scheme/fibre} need not be connected, and @thm:presentation-fails-on-complex-points supplies two nonisomorphic enhancements of a single such $Y$. An object of $\mathfrak R_2$ over $Y$ is a section over $B$ of the stack of all pairs $(j,c)$ satisfying @def:resolved-coble-cover-tuple, and its @{term:def:fiber-over-point/fibre} category at $b$ is that full category. @thm:larger-fppf-comparison proves that every family of this locus has such a section and identifies the full finite-unramified enhancement @{term:def:scheme-as-lrs/scheme}. For a specified underlying @{term:def:isomorphism-of-objects/isomorphism} $\varphi:Y\to Y'$, a lift is a section of the enriched Isom sheaf at $(\xi,\xi')$, that is a @{term:def:cells/morphism} $\xi\to\xi'$ over $\varphi$; it exists exactly when transport by $\varphi$ carries $\xi$ to $\xi'$ and is then unique. Item (2) records how the narrower presented component sits inside this [complete]{.other-sense} answer.
4. The further forgetful maps to $\mathcal C_2$ and $\mathcal V_2$, the [comparison]{.other-sense} with all double covers of $Y\times S$ carrying a $\tau$-lift, and the excluded-wall questions remain @prob:cover-singular-equivalence, @prob:B21 and @rmk:direct-coverage-scope.
:::

::: {.proof}
*1.* By @prop:second-involution-fibre, the presented labelled enhancements are nonempty and connected on the @{term:def:period-map/period} open $O$, with the stated @{term:def:group-orbit/stabilizer} and @{term:def:index} within that set. But that proposition does not classify other enhancements of the broader tuple definition, and the accepted explicit $k$-enrichment in @thm:presentation-fails-on-complex-points has a nonisomorphic quotient, so it forms a distinct [complete]{.other-sense} object of $F^{-1}(Y)$. Hence the component assertion, the band and the @{term:def:index} are restricted precisely as in the statement.

*2.* For $b$ in the presented component, the [comparison]{.other-sense} on @{term:def:isomorphism-of-objects/isomorphism} sheaves at $Y$ is the inclusion $\Aut_{\mathfrak R_2}(b)\to\Aut_{\mathcal K_2}(Y)$ with @{term:def:codomain-of-a-map/image} the stabiliser of $(j,c)$ in $\Aut(Y)$, by @prop:second-involution-fibre(3). That @{term:def:codomain-of-a-map/image} is all of $\Aut(Y)$ exactly when $\Aut(Y)$ fixes $(j,c)$, which is what the singleton criterion means. No conclusion about the @{term:def:endomorphism-monoid/automorphism-groups} or indices of other @{term:def:base-scheme/fibre} components follows.

*3.* By @def:resolved-coble-cover-tuple an object of $\mathfrak R_2$ over $Y$ is any pair $(j,c)$ on the @{term:def:base-scheme/fibres} of $Y$ satisfying the four items, so $F^{-1}(Y_b)$ is the category of all those enhancements, not just presented ones. By the forward inclusion of @thm:direct-projective-essential-image(1) and the converse in @lem:literal-tuple-underlying-presentation, it is nonempty exactly for @{term:def:period-map/period} in $O$ and empty otherwise. This does not give connectedness, since the accepted counterexample has two different second-involution quotients that cannot be identified by any complete-tuple @{term:def:isomorphism-of-objects/isomorphism}. The remaining section and Isom assertions are the definitions of those sheaves, not an assertion that $T(Y)$ exhausts their objects.

:::

::: {.proposition #prop:enriched-essential-image-sections title="The essential image and descent of sections"}

Keep $F:\mathfrak R_2\to\mathcal K_2$ of @prop:enriched-forgetful-two-fibres, and for $Y\in\mathcal K_2(B)$ over a locally Noetherian complex @{term:def:base-scheme/base} $B$ let $\mathcal J_Y$ be the stack in groupoids over $B$ whose objects over $B'\to B$ are the pairs $(j,c)$ on the @{term:def:base-scheme/fibres} of $Y_{B'}$ with the four properties of @def:resolved-coble-cover-tuple, natural in $B'$, so that its @{term:def:fiber-over-point/fibre} category $\mathcal J_Y(B')$ is the @{term:def:fiber-over-point/fibre} category of $F$ over $Y_{B'}$. Then:

1. The @{term:def:replete-subcategory/essential-image} is exactly the objects carrying a section. An object of $\mathfrak R_2$ over $Y$ is by definition an element of $\mathcal J_Y(B)$, so $Y$ lies in the @{term:def:replete-subcategory/essential-image} of $F$ if and only if $\mathcal J_Y$ has a section over $B$, and the objects of $\mathfrak R_2$ over $Y$ are exactly those sections.
2. The necessary condition and the @{term:def:hsd-period-domain/period} locus. A section restricts to a section at every geometric point, so a necessary condition is that every @{term:def:base-scheme/geometric-fibre} of $Y$ have @{term:def:period-map/period} in $O$: outside that locus every @{term:def:fiber-over-point/fibre} category is empty, by @prop:enriched-forgetful-two-fibres(1), with @thm:direct-projective-essential-image(1) for the forward inclusion and @lem:literal-tuple-underlying-presentation for the converse. Hence the @{term:def:replete-subcategory/essential-image} is contained in the objects all of whose @{term:def:base-scheme/geometric-fibres} have @{term:def:period-map/period} in $O$, and no object with a @{term:def:base-scheme/fibre} of @{term:def:period-map/period} outside $O$ lies in it.
3. *The criterion: local existence plus descent of the object (nonempty, not connected).* Let $B'\to B$ be an fppf cover and $\xi'$ an object of $\mathfrak R_2$ over $Y_{B'}$. It descends to an object over $Y$ exactly when it carries a descent datum: an @{term:def:isomorphism-of-objects/isomorphism} $\varphi:\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ over $Y_{B'\times_BB'}$ with the cocycle on the triple product; this is a section of the Isom sheaf of those two objects, not another object of $\mathcal J_Y$. The @{term:def:isomorphism-of-objects/isomorphism} classes are then those of the descended object. In particular nonemptiness of the geometric categories in (2) supplies no connectedness of the [complete]{.other-sense} enhancement set; the full finite-unramified classification and the @{term:def:group-orbit/stabilizers} of every component are @thm:larger-fppf-comparison.
4. Point and constant @{term:def:base-scheme/bases}. For $B=\Spec\bC$, membership in the @{term:def:replete-subcategory/essential-image} is equivalent to the @{term:def:period-map/period} lying in $O$ (@thm:direct-projective-essential-image(1) and @lem:literal-tuple-underlying-presentation). For a constant family $Y=Y_0\times B$, a section exists over $B$ if and only if one exists over $\Spec\bC$, by restriction to a point and @{term:def:pullback-square} along $B\to\Spec\bC$. Thus $\mathcal J_Y$ is nonempty exactly when the @{term:def:period-map/period} of $Y_0$ lies in $O$. Sections over $B$ need not be constant.
5. For every family with @{term:def:base-scheme/geometric-fibres} in the actual presentation locus, @thm:larger-fppf-comparison constructs fppf-local presentations and a [canonical]{.other-sense} global presenting enhancement. Its finite-unramified enhancement @{term:def:scheme-as-lrs/scheme} supplies the local objects and effective descent without a flatness assumption. Consequently the general-base @{term:def:replete-subcategory/essential-image} is exactly this locus, and all induced 2-fibres are determined. Flatness of the full enhancement @{term:def:scheme-as-lrs/scheme} is false in general; only the [canonical]{.other-sense} component is clopen and isomorphic to the @{term:def:base-scheme/base}.
:::

::: {.proof}
*1.* An object of $\mathfrak R_2$ over $Y$ is an object of $\mathfrak R_2(B)$ whose underlying object of $\mathcal K_2(B)$ is $Y$; unwinding @def:resolved-coble-cover-tuple that is exactly a section of $\mathcal J_Y$, and conversely. This is the definition of the @{term:def:replete-subcategory/essential-image}.

*2.* Restriction of a section along $\Spec\bC\to B$ gives an object of the @{term:def:fiber-over-point/fibre} category at that geometric point, so a section forces every @{term:def:fiber-over-point/fibre} category to be nonempty; by @prop:enriched-forgetful-two-fibres(1), @thm:direct-projective-essential-image(1) for the forward inclusion, and @lem:literal-tuple-underlying-presentation for the converse, that happens exactly when the @{term:def:period-map/period} of the @{term:def:base-scheme/fibre} lies in $O$.

*3.* is the same effectivity statement as before, for the full stack: $\mathfrak R_2$ is an fppf stack by @def:resolved-coble-cover-tuple, so a descent datum on an object is effective, with the datum being an @{term:def:isomorphism-of-objects/isomorphism} $\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ over $Y_{B'\times_BB'}$ carrying the cocycle. The descent is an @{term:def:equivalence-of-objects} of categories and so fixes the @{term:def:isomorphism-of-objects/isomorphism} classes. What is new is only the qualification that the geometric nonempty @{term:def:injective-map/fibre} in (2) is not a connectedness assertion: @thm:presentation-fails-on-complex-points produces components with different quotients.

*4.* (a) is @thm:direct-projective-essential-image(1) for the forward inclusion and @lem:literal-tuple-underlying-presentation for the converse. For (b), a section over $B$ restricts along any point of $B$ to a section over $\Spec\bC$, and conversely an object over $\Spec\bC$ pulls back along $B\to\Spec\bC$ to one over $B$ with underlying object $Y_0\times B$; the two operations exhibit the @{term:def:equivalence-of-objects} of nonemptiness. Nothing is asserted about sections over $B$ being pulled back from the point, so the @{term:def:base-scheme/fibre} over the constant family is not compared with $F^{-1}(Y_0)$.

:::

::: {.proposition #prop:enriched-two-fibres-over-a-base title="The 2-fibre over a base with a section"}

Keep $F:\mathfrak R_2\to\mathcal K_2$ and the stacks $\mathcal J_Y$ over a locally Noetherian complex @{term:def:base-scheme/base} $B$ of @prop:enriched-essential-image-sections. Then:

1. Automorphism sheaf of a section, with the @{term:def:index} only in the presented component. Let $\xi\in\mathfrak R_2(B)$ have underlying object $Y\in\mathcal K_2(B)$. Its automorphism sheaf $\underline{\mathrm{Aut}}(\xi)$ is a sheaf of @{term:def:group/groups} on $B$ whose @{term:def:base-scheme/geometric-fibre} at $b$ is $\im(\Aut(\xi_b)\to\Aut(Y_b))$, with $\xi_b$ the restriction of $\xi$ to $b$; the [comparison]{.other-sense} $\underline{\mathrm{Aut}}(\xi)\to\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ is @{term:def:injective-map/injective} with those @{term:def:base-scheme/fibres}. For a *presented one-node* enhancement, that @{term:def:codomain-of-a-map/image} is the @{term:def:group-orbit/stabilizer} of $(j,c)$ in $\Aut(Y_b)$. Hence its @{term:def:index} is the @{term:def:index} of that subgroup,
$$[\Aut(Y_b):\im(\Aut(\xi_b)\to\Aut(Y_b))]=\abs{T(Y_b)},\qquad \cardinality{\im(\Aut(\xi_b)\to\Aut(Y_b))}={|\Aut(Y_b)|\over\abs{T(Y_b)}}.$$
This is an @{term:def:index} of a subgroup of the underlying @{term:def:endomorphism-monoid/automorphism-group}, not an @{term:def:index} in the set of enhancements. All enhancements, including nonpresented ones, are classified by @thm:larger-fppf-comparison; their automorphism sheaves are the centralizers of their retained @{term:def:endomorphism-monoid/involutions} in the underlying automorphism sheaves.
*2.* For any groupoid and two of its objects the Isom sheaf is empty or a torsor under the automorphism sheaf of either object, by composing with a section; the criterion for @{term:def:isomorphism-of-objects/isomorphism} is the definition. On the presented component the @{term:def:base-scheme/fibre} subgroup order is $\cardinality{\im(\Aut(\xi_b)\to\Aut(Y_b))}={|\Aut(Y_b)|/|T(Y_b)|}$, obtained by passing from an @{term:def:group-orbit/orbit} count to a @{term:def:group-orbit/stabilizer} count; the @{term:def:index} of that subgroup is $\abs{T(Y_b)}$, not a separate cardinality symbol for the set of all enhancements (which is not being classified here).
3. *The presented locus.* Let $X\to B$ be the resolved presented family over an open piece of $V^\circ$ of @thm:presented-universal-family, with @{term:def:endomorphism-monoid/involutions} $\iota,j$, contraction $c$, class $h$ and categorical quotient $q:X\to S=X/\langle\iota\rangle$. An object of $\mathfrak R_2$ with these data requires a class $h_S$ with $q^*h_S=h$, by @def:resolved-coble-cover-tuple. Conversely, suppose (i) $S\to B$ is a Coble family in the sense of @def:coble-surface-family, smooth, proper and of @{term:def:finite-presentation-of-morphism} with the required relative [canonical]{.other-sense} conditions; (ii) $q$ is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two; and (iii) $h_S\in\mathrm{Pic}_{S/B}(B)$ satisfies $q^*h_S=h$, is @{term:def:nef-cone/nef} on each @{term:def:base-scheme/geometric-fibre}, and has $h_b^2=2$ and $h_b\cdot K_{S_b}=0$. Then $Y=(S\to B,q,\iota,h_S)\in\mathcal K_2(B)$ and $(Y,j,c)\in\mathfrak R_2(B)$, by @def:coble-family-degree-two and @thm:presented-universal-family(3)--(4). All three conditions hold on each reduced presented open @{term:def:base-scheme/base}: @prop:presented-quotient-family gives the @{term:def:finite-locally-free-module/finite-locally-free} cover and the smooth proper @{term:def:finite-presentation-of-morphism/finitely-presented} quotient with its fibrewise [canonical]{.other-sense} conditions; @prop:quotient-family-projectivity gives projectivity; @prop:relative-class-descends gives $h_S$ and its invariants; and @prop:af-cohomology gives the conditions on $A_f$ through @thm:coble-relative-branch-fitting-locus. Over a general @{term:def:base-scheme/base}, $\mathcal C$ and $\mathcal C^{\mathrm{fib}}$ differ and the Fitting ideal need not vanish.
4. The larger general-base [comparison]{.other-sense} is @thm:larger-fppf-comparison. The excluded-wall and further forgetful [comparisons]{.other-sense} of @rmk:direct-coverage-scope remain open.
:::

::: {.proof}
*1.* In the presented component, injectivity holds because an automorphism of a tuple is determined by its automorphism of $Y$. On each geometric point its @{term:def:codomain-of-a-map/image} is $\im(\Aut(\xi_b)\to\Aut(Y_b))$ by @prop:second-involution-fibre(3), the @{term:def:group-orbit/stabilizer} of $(j,c)$ in $\Aut(Y)$. The orbit-stabiliser computation at that point gives
$$[\Aut(Y_b):\im(\Aut(\xi_b)\to\Aut(Y_b))]=\abs{T(Y_b)},\qquad \cardinality{\im(\Aut(\xi_b)\to\Aut(Y_b))}={|\Aut(Y_b)|\over\abs{T(Y_b)}}.$$
Here $[\Aut(Y_b):\im]$ is the @{term:def:index} of a subgroup, not a cardinality ratio in the enhancement set. Nonpresented enhancements are excluded no less here: there is no claim that their @{term:def:group-orbit/stabilizers} satisfy these displays. For the explicit obstruction, $\sigma(x,y,z)=(y,x,z)$ @{term:def:group-orbit/preserves} the @{term:def:form-axioms/symmetric} underlying quadratic cover, while $\sigma k\sigma^{-1}(x,y,z)=(x,-y,z)\ne k=(-x,y,z)$, although $|T(Y)|=1$ by @prop:second-involution-fibre(3). So this $\sigma$ does not lift to the $k$-tuple, and a full-lifting or full-index consequence does not follow.

*2.* For any groupoid and two of its objects the Isom sheaf is empty or a torsor under the automorphism sheaf of either object, by composing with a section; the criterion for @{term:def:isomorphism-of-objects/isomorphism} is the definition. On the presented component the @{term:def:base-scheme/fibre} subgroup order is $\cardinality{\im(\Aut(\xi_b)\to\Aut(Y_b))}={|\Aut(Y_b)|/|T(Y_b)|}$, obtained by passing from an @{term:def:group-orbit/orbit} count to a @{term:def:group-orbit/stabilizer} count; the @{term:def:index} of that subgroup is $\abs{T(Y_b)}$, not a separate cardinality symbol for the set of all enhancements (which is not being classified here).

*3.* By @def:coble-family-degree-two an object of $\mathcal K_2(B)$ is $(f,\pi,\iota,h)$ with $f:S\to B$ a Coble family and $h$ a relative degree-two class, so the definitions require the surface family to satisfy the conditions of @def:coble-surface-family and the cover to be @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two; a categorical quotient of the constructed family supplies neither. That gives the two directions: every object of $\mathfrak R_2$ whose underlying surface family is $X$ carries a class $h_S$ with $q^*h_S=h$, because its $h$ is $q^*h_S$ by @def:resolved-coble-cover-tuple; and conversely, under (i)--(iii) of the statement, the tuple data of items 3 and 4 of @thm:presented-universal-family satisfy items 1--4 of @def:resolved-coble-cover-tuple. The hypotheses are all available on each reduced presented open @{term:def:base-scheme/base}: @prop:presented-quotient-family gives that $q$ is @{term:def:finite-locally-free-module/finite-locally-free} and that the quotient family is @{term:def:flat-morphism/flat}, smooth, proper and of @{term:def:finite-presentation-of-morphism}, @prop:quotient-family-projectivity its projectivity, @prop:relative-class-descends the relative class $h_S$, and @prop:af-cohomology the conditions on $A_f$.

:::

::: {.notation #not:double-cover-norm title="The norm of a line bundle on a double cover" defines="norm of a line bundle; norm; nm|$\Nm_q$"}

Let $q:X\to S$ be a @{term:def:finite-locally-free-module/finite-locally-free} double cover in @{term:def:characteristic-of-field/characteristic} zero with deck @{term:def:endomorphism-monoid/involution} $\iota$. For a line bundle $L$ put
$$
\Nm_q(L)=\det(q_*L)\otimes\det(q_*\OO_X)^{-1}.
$$
This @{term:not:double-cover-norm/norm} satisfies
$$
q^*\Nm_q(L)\simeq L\otimes\iota^*L,\qquad
\Nm_q(q^*D)\simeq D^{\otimes2}.
$$
Indeed, locally on $S$ choose a generator of $L$ over the cover algebra. Such a generator exists over the semilocal algebra at each point and extends to a neighbourhood. In a presentation $z^2=d$ the determinant of multiplication by a transition unit $a+bz$ is $a^2-db^2=(a+bz)(a-bz)$. For units from $S$ this is squaring.
:::

::: {.proposition #prop:presented-quotient-family title="The quotient family of the presented construction and its degree-two cover"}

Let $X\to B$ be the resolved presented family over an open piece of $V^\circ$ of @thm:presented-universal-family, with its Coble @{term:def:endomorphism-monoid/involution} $\iota=\iota_\Co$, its del Pezzo @{term:def:endomorphism-monoid/involution} $j$, its contraction $c$, its class $h$, and put $E=\Fix(\iota)$ and $q:X\to S=X/\langle\iota\rangle$. Then:

1. The cover is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two. $E\to B$ is a conic bundle, hence smooth with geometrically connected @{term:def:base-scheme/fibres}, by @thm:presented-universal-family(2). At a point of $E$ the @{term:def:endomorphism-monoid/involution} acts by $+1$ on the tangent space of $E$, by $-1$ on the normal line, and trivially on $B$, so in suitable étale coordinates over $B$ it is $(u,y,t)\mapsto(-u,y,t)$ with $E=\{u=0\}$, and $q$ is there $(u,y,t)\mapsto(u^2,y,t)$; off $E$ the action is @{term:def:free-group-action/free} and $q$ is étale. Hence $q$ is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two.
2. *The quotient family.* $S\to B$ is @{term:def:flat-morphism/flat}, $\OO_S$ being locally the invariants of $\OO_X$ under $\tfrac12(1+\iota)$, an $\OO_B$-module direct summand of a @{term:def:flat-morphism/flat} module; smooth, by the local model of (1) along $E$ and by the étaleness of $q$ off $E$; proper, $X\to B$ being proper and $X\to S$ finite surjective; and of @{term:def:finite-presentation-of-morphism}, being of finite type over a locally Noetherian @{term:def:base-scheme/base}.
3. *The fibrewise [canonical]{.other-sense} conditions.* On each @{term:def:base-scheme/fibre} $q^*K_{S_b}=\OO(-E_b)$, because $K_{X_b}=\OO$ and $q$ is ramified along $E_b$; hence $|-K_{S_b}|=\emptyset$, a nonzero section pulling back to one of $\OO(-E_b)$, which has none. Moreover $q^*(-2K_{S_b})=2E_b$, so $-2K_{S_b}$ is the branch divisor of $q$, namely $q(E_b)$, and $\iota$ fixes $E_b$ pointwise, $q$ is @{term:def:injective-map/injective} there and $E_b\cong\PP^1$, so $q(E_b)$ is a smooth connected rational curve. That $S_b$ is a [nonsingular]{.other-sense} @{term:def:projective-variety/projective} rational surface with $|-2K_{S_b}|$ consisting of that single curve, of self-intersection $-4$, and that $X_b\to S_b$ is the double cover branched along it, is @lem:d0-coble-stack-in-involution-stack(2): the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of $\iota_b$ is $S_\Co$, of invariants $(11,11,1)$, so $(X_b,\iota_b)$ is an object of the stack $\mathfrak{Inv}$ that the lemma requires. The two computations above agree with it, $(2E_b)^2/2=-4$.
4. The @{term:def:base-scheme/fibre} class. $h_b$ is $\iota$-invariant, since $h$ is pulled back from $Y$ along $\pi c$ and $\iota$ induces $\tau$ there, and it is @{term:def:nef-cone/nef}, being the @{term:def:pullback-of-divisor/pullback} of a @{term:def:ample-line-bundle/relatively-ample} class under the birational contraction. The @{term:not:double-cover-norm/norm} identity $q^*\Nm(h_b)=h_b^{\otimes2}$ puts $2[h_b]$ in the @{term:def:codomain-of-a-map/image} of $q^*$ and makes the obstruction to $q^*h_{S,b}=h_b$ a $2$-torsion obstruction. It does not prove that this obstruction vanishes: an index-two subgroup of a [free]{.other-sense} @{term:def:group/group} has quotient $\ZZ/2$, so freeness of $\Pic(X_b)$ does not suffice. If $h_{S,b}$ exists, then $h_{S,b}^2=h_b^2/2=2$; it is @{term:def:nef-cone/nef} by finite-surjective descent, big by its positive square, and not @{term:def:ample-line-bundle} since $h_b\cdot E_b=0$ with $E_b$ effective. Moreover
$$
2h_{S,b}\cdot K_{S_b}=q^*h_{S,b}\cdot q^*K_{S_b}
=h_b\cdot(-E_b)=0
$$
by @thm:presented-universal-family(4). These are the nefness and numerical conditions of @def:coble-family-degree-two.
:::

::: {.proof}
*1.* The action of $\iota$ on the tangent space at a point of $E$ fixes the tangent space of the smooth curve $E$ pointwise and acts on the normal line by an eigenvalue $\lambda$ with $\lambda^2=1$ and $\lambda\ne1$, so $\lambda=-1$; it acts trivially on the @{term:def:base-scheme/base} because it is a $B$-automorphism. Choosing $u$ a local equation of $E$ with $\iota^*u=-u$ and $y$ a coordinate along $E$ gives the displayed form, and then $\OO_S=\OO_B[u^2,y]$ locally, so $q$ is @{term:def:finite-locally-free-module/finite-locally-free} of the stated @{term:def:finite-locally-free-module/rank}. Off $E$ the @{term:def:endomorphism-monoid/involution} is @{term:def:free-group-action/free}, and the quotient by this @{term:def:free-group-action/free-action} of the constant @{term:def:group/group} of order two is étale.

*2.* The equality $\OO_S=(q_*\OO_X)^\iota$ exhibits $\OO_S$ as a direct summand of $q_*\OO_X$ by averaging. On an affine open of $S$ above an affine open of $B$ the @{term:def:codomain-of-a-map/inverse-image} is affine and @{term:def:flat-morphism/flat} over $B$, hence so is the summand. Smoothness is the local model of (1) along $E$, and off $E$ follows from $X\to B$ smooth and $X\to S$ étale surjective. Properness: for every $B'\to B$ the map $X_{B'}\to S_{B'}$ is finite surjective, so for a @{term:def:closed-subset/closed} $Z\subset S_{B'}$ the @{term:def:codomain-of-a-map/image} of $Z$ in $B'$ equals that of its preimage in $X_{B'}$ and is @{term:def:closed-subset/closed}; the diagonal of $S$ over $B$ is @{term:def:closed-subset/closed} since its preimage under $q\times q$ is the union of the diagonal and the graph of $\iota$ on the separated family $X$, and $q\times q$ is finite surjective. @{term:def:finite-presentation-of-morphism/initial-finite-presentation} is finite type over a locally Noetherian @{term:def:base-scheme/base}.

*3.* On $X_b$ the ramification formula for $q_b$ gives $q_b^*K_{S_b}=\OO(-E_b)$ because $\omega_{X_b}$ is trivial, and pulling back a nonzero section of $-K_{S_b}$ would give one of $\OO(-E_b)$, none of which exists since $E_b$ is a nonzero effective divisor. For the second, $q^*(-2K_{S_b})=2E_b=q^*B$ for the branch divisor $B$, and $q^*$ is @{term:def:injective-map/injective} on Picard @{term:def:group/groups} because $\Pic(S_b)$ is @{term:def:torsion-free-module/torsion-free} and $\Nm\circ q^*$ is squaring; hence $-2K_{S_b}=B=q(E_b)$, smooth, connected and rational as computed. The remaining assertions of the statement --- that $S_b$ is a [nonsingular]{.other-sense} @{term:def:projective-variety/projective} rational surface, that $|-2K_{S_b}|$ is this single curve, of self-intersection $-4$, and that $X_b\to S_b$ is the double cover branched along it --- are @lem:d0-coble-stack-in-involution-stack(2) applied to $(X_b,\iota_b)$, whose @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$ has invariants $(11,11,1)$; the self-intersection agrees with the computation $(2E_b)^2/2=-4$.

*4.* Nefness of $h_b$: $h=c^*h_{\mathcal X}$ with $h_{\mathcal X}$ @{term:def:ample-line-bundle/relatively-ample} by @thm:presented-universal-family(4), and a @{term:def:pullback-of-divisor/pullback} of a @{term:def:nef-cone/nef-class} is @{term:def:nef-cone/nef}. The @{term:not:double-cover-norm/norm} identity $q^*\Nm(L)=L^{\otimes2}$ for an invariant $L$ shows only that $2[h_b]$ lies in the @{term:def:codomain-of-a-map/image} of $q^*$, so the class of $[h_b]$ in the @{term:def:kernel-cokernel/cokernel} is killed by $2$. Indeed an index-two subgroup of a [free]{.other-sense} @{term:def:group/group} has a $\ZZ/2$ quotient, so freeness of $\Pic(X_b)$ does not make the @{term:def:kernel-cokernel/cokernel} vanish. The consequences recorded in the statement are conditional on it: $h_{S,b}^2=h_b^2/2=2$ by the degree-two projection formula; nefness descends along the finite surjective $q$; ampleness would make $h_b$ @{term:def:ample-line-bundle} and contradict $h_b\cdot E_b=0$ with $E_b$ effective; bigness is nefness with positive square; and $2h_{S,b}\cdot K_{S_b}=q^*h_{S,b}\cdot q^*K_{S_b}=h_b\cdot(-E_b)=0$ by $q^*K_{S_b}=\OO(-E_b)$ and @thm:presented-universal-family(4).

:::

::: {.proposition #prop:quotient-family-projectivity title="Projectivity of the quotient family"}

Keep $f:X\to B$, $\iota$, $E=\Fix(\iota)$ and $q:X\to S=X/\langle\iota\rangle$ of @prop:presented-quotient-family. Then $S\to B$ is @{term:def:projective-morphism-of-schemes/projective}, so there are a @{term:def:finite-locally-free-module/locally-free} $\OO_B$-module $\mathcal E$ of finite @{term:def:finite-locally-free-module/rank} and a @{term:def:closed-subset/closed} $B$-immersion $S\hookrightarrow\PP_B(\mathcal E)$.

1. A linearized @{term:def:ample-line-bundle/relatively-ample} bundle. By @thm:presented-universal-family(4) the class $A=2h-\alpha$ equals $\widehat\pi^*(-K_{\widetilde Y})$ and is @{term:def:ample-line-bundle/relatively-ample}, so $\mathcal M:=\widehat\pi^*(-K_{\widetilde Y})$ is a @{term:def:ample-line-bundle/relatively-ample} line bundle on $X$. It carries an $\iota$-linearization: $\iota$ @{term:def:group-orbit/preserves} the centre $\Sigma$ and the exceptional divisor $\mathcal E$, hence acts on the blow-up $\widetilde Y$ and on $-K_{\widetilde Y}$ through the @{term:def:canonical-bundle/canonical} linearization of the @{term:def:canonical-bundle}.
2. *The fixed-locus action.* At a point $x\in E$ the action of $\iota$ on a @{term:def:base-scheme/fibre} is a sign $\epsilon$, so on $\mathcal M^{\otimes 2n}$ it is $+1$ for every $n\ge1$. On [odd]{.other-sense} powers it is $\epsilon$; if $\epsilon=-1$, every invariant section vanishes at $x$.
3. *The two sheaves.* Put $\mathcal P=\mathcal M^{\otimes N}$ and $\mathcal N=\mathcal M^{\otimes 2N}$, so that $\mathcal N=\mathcal P^{\otimes2}$. For $N\gg0$ and $\mathcal S$ equal to either, $f_*\mathcal S$ is @{term:def:finite-locally-free-module/locally-free} of finite @{term:def:finite-locally-free-module/rank} with @{term:def:base-scheme/base-change} (cohomology and @{term:def:base-scheme/base-change} after Serre vanishing on the @{term:def:base-scheme/geometric-fibres}), its sections restrict surjectively to every subscheme of @{term:def:module-of-finite-length/length} at most four in a @{term:def:base-scheme/geometric-fibre}, and $(f_*\mathcal S)^\iota$ is a direct summand of $f_*\mathcal S$ through the $\OO_B$-linear Reynolds projection $\frac12(1+\iota)$, hence @{term:def:finite-locally-free-module/locally-free} of finite @{term:def:finite-locally-free-module/rank}.
4. *Invariant sections.* Two constructions give invariant sections of $\mathcal N$:
   - *products*: for $t\in\Gamma(\mathcal P)=H^0(X,\mathcal M^{\otimes N})$, the invariant product $t\cdot\iota^*t$ lies in $H^0(X,\mathcal P^{\otimes2})=H^0(X,\mathcal N)$. Products of a section of $\mathcal N$ and its translate instead lie in $\mathcal N^{\otimes2}$;
   - *sums at the fixed locus*: for $s\in\Gamma(\mathcal N)$ the sum $s+\iota^*s$ lies in $\Gamma(\mathcal N)$ and is invariant.
5. Invariant sections generate $\mathcal N$ and separate both distinct @{term:def:group-orbit/orbits} and tangent directions on the quotient. More precisely, $\mathcal N$ descends to a line bundle $\bar{\mathcal N}$ on $S$, and the invariant sections in each @{term:def:base-scheme/geometric-fibre} restrict onto the sections of $\bar{\mathcal N}$ on every subscheme of @{term:def:module-of-finite-length/length} at most two.
6. The resulting map $S\to\PP_B(V)$ for $V=(f_*\mathcal N)^\iota$ is a @{term:def:closed-subscheme/closed-immersion}.
:::

::: {.proof}
*1.* Relative ampleness is @thm:presented-universal-family(4). For the linearization: $\iota$ acts on the blow-up because it @{term:def:group-orbit/preserves} $\Sigma$ and $\mathcal E$, and on $-K_{\widetilde Y}$ because it acts on the @{term:def:canonical-bundle} through the @{term:def:canonical-bundle/canonical} linearization of a @{term:def:canonical-bundle} under an automorphism.

*2.* At a fixed point the linear automorphism of the @{term:def:base-scheme/fibre} squares to the identity, so its eigenvalue is $\pm1$ and its $2n$-th power is $+1$.

*3.* $f$ is proper and of @{term:def:finite-presentation-of-morphism} and $\mathcal S$ is @{term:def:ample-line-bundle/relatively-ample}; by Serre vanishing on the @{term:def:base-scheme/geometric-fibres} the higher direct [images]{.other-sense} vanish after twisting and cohomology and @{term:def:base-scheme/base-change} makes $f_*\mathcal S$ @{term:def:finite-locally-free-module/locally-free} with @{term:def:base-scheme/base-change}. Since $\iota$ is a $B$-automorphism, $\frac12(1+\iota)$ is an idempotent $\OO_B$-linear endomorphism of $f_*\mathcal S$, so its @{term:def:codomain-of-a-map/image} is a direct summand, hence @{term:def:finite-locally-free-module/locally-free}. For the separation assertion take a power $\mathcal M^r$ giving a relative embedding. In any geometric @{term:def:base-scheme/fibre}, choose a hyperplane missing the support of a finite subscheme $D$ of @{term:def:module-of-finite-length/length} $m\le4$. On the complementary affine chart its coordinate algebra is generated by the affine coordinates. Their polynomials of @{term:def:degree-of-polynomial/degrees} at most $j$ span an increasing sequence of subspaces starting in dimension one. Equality at successive stages forces stability under all coordinate multiplications, so the sequence has reached the full algebra by $j=m-1$. Homogenizing gives surjectivity on $D$ for $\mathcal M^{3r}$. For larger powers with globally generated remaining factor, multiply by a section of that factor nonzero on all of the support. This proves the assertion for both powers, uniformly in $D$.

*4.* The linearization identifies $\iota^*\mathcal P$ with $\mathcal P$, so $t\cdot\iota^*t$ is a section of $\mathcal P^{\otimes2}=\mathcal N$; similarly $s+\iota^*s$ is a section of $\mathcal N$. Both are invariant:
$$
\iota^*(t\cdot\iota^*t)=\iota^*t\cdot t,\qquad
\iota^*(s+\iota^*s)=\iota^*s+s.
$$
For $t\in\Gamma(\mathcal N)$, the product instead lies in $\Gamma(\mathcal N^{\otimes2})$.

*5.* Apply @prop:relative-class-descends(2) to the linearization of $\mathcal N$ in (2). For a subscheme $D$ of @{term:def:module-of-finite-length/length} at most two in $S_b$, $q_b^{-1}D$ has @{term:def:module-of-finite-length/length} at most four by @prop:presented-quotient-family(1). Any prescribed section on $D$ pulls back to an invariant section there. By (3) it extends to a section $s$ on $X_b$. Averaging gives $(s+\iota^*s)/2$ with the same restriction. Since $q$ is faithfully @{term:def:flat-morphism/flat}, the section downstairs has the prescribed restriction. Taking $D$ to be one point gives generation, and two distinct points give separation of @{term:def:group-orbit/orbits}. A length-two tangent vector tests the differential on $S_b$ including at ramification. In the coordinates of @prop:presented-quotient-family(1), the normal parameter downstairs is $u^2$, so it is essential to allow higher jets upstairs.

*6.* The invariant direct summand of (3) is compatible with @{term:def:base-scheme/base-change}. Thus its @{term:def:relative-evaluation/evaluation} generates $\bar{\mathcal N}$ over $B$ by Nakayama's lemma. The associated $B$-map is @{term:def:injective-map/injective} on geometric points and unramified by the tangent test in (5). It is universally @{term:def:injective-map/injective}, so its diagonal, an open immersion surjective on points, is an @{term:def:isomorphism-of-objects/isomorphism}. This gives a monomorphism. Properness follows from @prop:presented-quotient-family(2) and separatedness of $\PP_B(V)$ over $B$. A proper monomorphism is a @{term:def:closed-subscheme/closed-immersion}.
:::

::: {.proposition #prop:relative-class-descends title="The relative degree-two class on the Coble quotient"}

Keep $X\to B$, $\iota$, $E=\Fix(\iota)$, $q:X\to S=X/\langle\iota\rangle$ of @prop:presented-quotient-family, and the class $h$ of @thm:presented-universal-family(2), [represented]{.other-sense} by the line bundle $\mathcal L=(\sigma\pi)^*\OO_Y(1,1)$. Then:

1. *A linearization with trivial action at the fixed locus.* $\mathcal L$ carries an $\iota$-linearization. Indeed $\sigma\pi$ is $\iota$-equivariant for $\tau$ on $Y$, and $\OO_Y(1,1)$ carries a $\tau$-linearization, whose @{term:def:pullback-of-divisor/pullback} is one for $\mathcal L$. At a point $x\in E$ the action on the @{term:def:base-scheme/fibre} $\mathcal L|_x$ is a sign $\epsilon(x)$, constant over each connected component of $B$ because the conic bundle has connected @{term:def:base-scheme/fibres}. If $\epsilon=-1$, tensor with the trivial line carrying the sign character. This makes the action trivial along $E$.
2. *Descent.* A line bundle on $X$ with an $\iota$-linearization acting trivially at every fixed point descends along $q$.
3. *The class and its invariants.* Its class $h_S\in\operatorname{Pic}_{S/B}(B)$ satisfies $q^*h_S=h$, and then $h_S^2=h^2/2=2$; $h_S$ is @{term:def:nef-cone/nef}, $q^*$ of it being @{term:def:nef-cone/nef}; $h_S$ is not @{term:def:ample-line-bundle}, since $h_b\cdot E_b=0$ by @thm:presented-universal-family(4) while $E_b$ is effective and $q^*$ of an @{term:def:ample-line-bundle/ample-class} is @{term:def:ample-line-bundle}; and $h_S\cdot K_{S_b}=0$, because $2h_S\cdot K_{S_b}=q^*h_S\cdot q^*K_{S_b}=h_b\cdot(-E_b)=0$ with $q^*K_{S_b}=\OO(-E_b)$.
4. The @{term:not:double-cover-norm/norm} obstruction. The identity $q^*\Nm(\mathcal L)=\mathcal L^{\otimes2}$ puts $2[h]$ in the @{term:def:codomain-of-a-map/image} of $q^*$ and leaves a $2$-torsion ambiguity. Part (2) resolves this ambiguity by descending the line bundle itself.
:::

::: {.proof}
*1.* The equivariant map $g=\sigma\pi$ lifts the $\tau$-action to $g^*\OO_Y(1,1)$ using the two factors of $Y$. The sign on the fixed curve is locally constant since $2$ is a unit. On each connected piece it is constant because the conic bundle has connected @{term:def:base-scheme/fibres}. If necessary, multiply the linearization by the nontrivial character of $\langle\iota\rangle$. This changes only the action.

*2.* For such a linearized line bundle $L$ put $D=(q_*L)^\iota$. The averaging projection makes $D$ a direct summand compatible with arbitrary @{term:def:base-scheme/base-change}. Away from the branch curve the two points above a geometric point are exchanged, so invariant sections on that pair form one line and generate $L$ there. At a branch point the local algebra of the geometric @{term:def:base-scheme/fibre} is $k[u]/(u^2)$ with $u\mapsto-u$. Average a generator of the line over this algebra. Its residue is unchanged by the sign condition, so it is still a generator. The invariant elements are now exactly the scalar multiples of this generator. Thus $D$ is @{term:def:finite-locally-free-module/locally-free} of @{term:def:finite-locally-free-module/rank} one and the natural map $q^*D\to L$ is an @{term:def:isomorphism-of-objects/isomorphism}, as can be checked on geometric @{term:def:base-scheme/fibres}.

*3.* $q^*h_S=h$ by construction; the degree-two projection formula gives $h_S^2=h^2/2$, and $h^2=4$ by @thm:presented-universal-family(4). Nefness descends along the finite surjective $q$. Ampleness would make $h_b=q^*h_{S,b}$ @{term:def:ample-line-bundle}, contradicting $h_b\cdot E_b=0$ for the effective curve $E_b$. The [canonical]{.other-sense} computation is that of @prop:presented-quotient-family(4), using $q^*K_{S_b}=\OO(-E_b)$.

*4.* By @not:double-cover-norm one has $q^*\Nm(\mathcal L)=\mathcal L\otimes\iota^*\mathcal L$. Since $\iota^*\mathcal L\simeq\mathcal L$, this identity supplies the square of the desired class. The invariant generator in (2) descends $\mathcal L$ itself.

:::

::: {.proposition #prop:af-cohomology title="Anti-bicanonical cohomology and the evaluation divisor"}

Keep $S\to B$ of @prop:presented-quotient-family with $f:S\to B$ @{term:def:projective-morphism-of-schemes/projective} by @prop:quotient-family-projectivity, $q:X\to S$, $E=\Fix(\iota)$ and $C_b=q(E_b)$ the branch curve of @lem:d0-coble-stack-in-involution-stack(2). Then:

1. On the presented parameter space $\omega_{S/B}^{-2}\simeq\OO_S(C)$ for the branch divisor $C$. The @{term:def:isomorphism-of-objects/isomorphism} here concerns the underlying line bundles.
2. On each @{term:def:base-scheme/geometric-fibre}, $h^0(\omega^{-2}_{S_b})=1$, because $|-2K_{S_b}|=\{C_b\}$ by @lem:d0-coble-stack-in-involution-stack(2).
3. The first cohomology of a @{term:def:base-scheme/fibre} does not vanish. $C_b\cong\PP^1$ with $C_b^2=-4$. The sequence
$$
0\to\OO_{S_b}\to\OO_{S_b}(C_b)\to\OO_{C_b}(C_b)\to0
$$
gives $\chi(\OO_{S_b}(C_b))=1+\chi(\OO_{\PP^1}(-4))=-2$. Moreover $h^2(\OO_{S_b}(C_b))=h^0(3K_{S_b})=0$, since $q_b^*(3K_{S_b})=\OO(-3E_b)$ has no nonzero section. Hence
$$
h^1\qty{S_b,\omega^{-2}_{S_b}}=3
$$
on every @{term:def:base-scheme/geometric-fibre}.
4. *Relative cohomology.* The fibrewise conditions of (1)--(3) give $f\in\mathcal C^{\mathrm{fib}}(B)$: $S\to B$ is smooth, proper, @{term:def:finite-presentation-of-morphism/finitely-presented} and @{term:def:projective-variety/projective} with rational @{term:def:base-scheme/geometric-fibres}, $|-K_{S_b}|=\emptyset$ and $|-2K_{S_b}|=\{C_b\}$. The @{term:def:base-scheme/fibre} cohomology is $(1,3,0)$, [represented]{.other-sense} locally by a rank-$(1,3)$ complex with differential with @{term:def:nilpotency-index/nilpotent} entries. Since $B$ is reduced, the differential vanishes. Thus @thm:coble-relative-branch-fitting-locus gives $f\in\mathcal C(B)$: $A_f=f_*\omega_{S/B}^{-2}$ is [invertible]{.other-sense}, @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, and its @{term:def:relative-evaluation/evaluation} has a zero divisor smooth with geometrically connected @{term:def:base-scheme/fibres}. This applies despite $h^1=3$.
5. The @{term:def:relative-evaluation} and its zero divisor. The @{term:def:relative-evaluation/evaluation} $f^*A_f\to\omega_{S/B}^{-2}$ corresponds to a section of $\omega_{S/B}^{-2}\otimes f^*A_f^{-1}$ whose zero divisor is $C$. It therefore fails to be an @{term:def:isomorphism-of-objects/isomorphism} exactly along $C$. By @lem:d0-coble-stack-in-involution-stack(2), each $C_b$ is a smooth connected rational curve of self-intersection $-4$. The zero divisor is smooth with geometrically connected @{term:def:base-scheme/fibres} over $B$, as in @thm:coble-relative-branch-fitting-locus for $f\in\mathcal C(B)$.
6. The class $h_S$ of @prop:relative-class-descends has square two, zero intersection with the relative @{term:def:canonical-bundle/canonical-class}, and K3 @{term:def:pullback-square} of square four.
:::

::: {.proof}
*1.* On this parameter space @thm:presented-universal-family(2) gives $L'=\sigma^*L(-\mathcal E)$ with $L=\omega_Y^{-1}$. The blow-up formula therefore gives $\omega_{\widetilde W/B}\otimes L'\simeq\OO_{\widetilde W}$. The double-cover formula gives $\omega_{X/B}\simeq\OO_X$. Applying the ramification formula to $q$ yields $q^*\omega_{S/B}=\OO_X(-E)$, hence
$$
q^*\omega_{S/B}^{-2}\simeq\OO_X(2E)\simeq q^*\OO_S(C).
$$
To see injectivity of $q^*$, trivialize $q^*D$ for a line bundle $D$ on $S$. In this trivialization the natural action is given by a unit on $X$. Every such unit comes from $B$ since the smooth proper K3 family has geometrically connected @{term:def:base-scheme/fibres} and $(f q)_*\OO_X=\OO_B$. On $E$ the unit is one, and $E\to B$ is faithfully @{term:def:flat-morphism/flat}. Thus the trivialization is equivariant and taking invariants gives $D\simeq\OO_S$. This proves (1).

*2.* is the statement of @lem:d0-coble-stack-in-involution-stack(2) that the anti-bicanonical system consists of the single curve $C_b$.

*3.* The sequence is that of the effective Cartier divisor $C$; $\OO_C(C)=\OO_{\PP^1}(C^2)=\OO_{\PP^1}(-4)$ and $\chi(\OO_{\PP^1}(-4))=1-4=-3$, while $\chi(\OO_S)=1$ because $S_b$ is a rational surface. For $h^2$: $h^2(\OO_S(C))=h^0(K_S-C)=h^0(3K_S)$ because $K_S=-C/2$, and $q^*(3K_S)=\OO(-3E)$, which has no nonzero section: a nonzero section of $3K_S$ would pull back to one of $\OO(-3E)$, i.e. an effective divisor $D$ on $X_b$ with $D+3E_b$ effective and principal, hence equal to zero, forcing $E_b=0$. With $h^0=1$ and $h^2=0$, $\chi=-2$ gives $h^1=3$.

*4.* The @{term:def:base-scheme/fibre} cohomology is $(1,3,0)$, so the rank-$(1,3)$ complex has differential with @{term:def:nilpotency-index/nilpotent} entries. The differential vanishes on the reduced @{term:def:base-scheme/base}. The fitting theorem @thm:coble-relative-branch-fitting-locus therefore gives $f\in\mathcal C(B)$, with the stated @{term:def:base-scheme/base-change} and @{term:def:relative-evaluation/evaluation} divisor.

*5.* The @{term:def:relative-evaluation/evaluation} $f^*f_*\omega^{-2}\to\omega^{-2}$ is the map @{term:def:adjunction/adjoint} to the identity of $f_*\omega^{-2}$; as a @{term:def:cells/morphism} of @{term:def:finite-locally-free-module/invertible} sheaves it is multiplication by a global section of $\omega^{-2}\otimes f^*A_f^{-1}$, and this section vanishes precisely where the @{term:def:relative-evaluation/evaluation} is not an @{term:def:isomorphism-of-objects/isomorphism}. Under (1) the defining section of $C$ generates $A_f$ on every @{term:def:base-scheme/fibre} by (2). By (4) it therefore generates $A_f$ locally on $B$. In this trivialization the @{term:def:relative-evaluation} is multiplication by the defining section itself, proving equality of the zero divisors.

*6.* These are the projection formula and the ramification calculation of @prop:relative-class-descends(3).
:::

::: {.corollary #cor:presented-universal-quotient title="The universal quotient and its degree-two class"}

The Coble quotient of @thm:presented-universal-family over each $V_i^\circ$ is a @{term:def:projective-variety/projective} Coble family, its cover is @{term:def:finite-locally-free-module/finite-locally-free} of @{term:def:degree-of-finite-morphism/degree} two, and it carries a relative class $h_S$ with $q_\Co^*h_S=h$, $h_S^2=2$ and $h_S\cdot K_S=0$. These assertions remain true after arbitrary @{term:def:base-scheme/base-change}.
:::

::: {.proof}
Apply @prop:presented-quotient-family to the resolved cover. Projectivity follows from @prop:quotient-family-projectivity and the relative Coble conditions from @prop:af-cohomology. The linearization and descent in @prop:relative-class-descends give $h_S$ and its stated pairings. Taking invariants @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change} by averaging, and the branch divisor and its cohomological conditions are compatible with that operation by @prop:af-cohomology(4)--(5).
:::

The @{term:def:replete-subcategory/essential-image} and 2-fibres are separate questions.

::: {.theorem #thm:larger-fppf-comparison title="The larger fppf comparison on the one-node locus"}

All @{term:def:base-scheme/bases} are locally Noetherian @{term:def:scheme-as-lrs/schemes} over $\mathbf C$.  Denote by
$\mathcal K_2^{\mathrm{node}}$ the full substack of $\mathcal K_2$ whose objects
have every @{term:def:base-scheme/geometric-fibre} isomorphic, as a polarized Coble cover, to an actual
one-node invariant $(4,4)$ presentation.  No assertion is made on excluded @{term:not:coxeter-polytope-faces/walls}.

**Convention about the word “second”.**  The literal four clauses of
`def:resolved-coble-cover-tuple` do not say $j\ne\iota$.  Thus the literal answer
includes $j=\iota$; indeed its fixed divisor is $E$, it @{term:def:commutative-diagram/commutes} with itself, and
its induced @{term:def:endomorphism-monoid/involution} on $S$ is the identity.  Below $\mathsf A=P$ always includes
the label $\tau$ giving $\iota$.  If “second” is intended as an additional axiom
$j\ne\iota$, delete exactly the $\tau$-summand from $\mathsf A$ and subtract one
from each displayed @{term:def:injective-map/fibre} count.  Nothing else changes.

For every $Y\in\mathcal K_2^{\mathrm{node}}(B)$:

1. $Y$ has an actual presentation fppf locally.  Its presenting @{term:def:endomorphism-monoid/involution} $j_0$
   and contraction $c_0$ are [canonical]{.other-sense} over $B$ and commute with all parameter
   @{term:def:base-scheme/base-changes} and all @{term:def:isomorphism-of-objects/isomorphisms} of the underlying objects.  Every underlying
   arrow lifts to $(j_0,c_0)$.
2. The framed enhancement functor is @{term:def:classifying-object/represented} by a finite unramified
   $B$-scheme $J_Y$.  It has a [canonical]{.other-sense} global section $j_0$, which is open and
   @{term:def:closed-subset/closed}.  It need not be @{term:def:flat-morphism/flat}.  The normalized-atlas model, all arrow lifts,
   and all enhanced automorphism sheaves are given in Sections 2--4.
3. The @{term:def:replete-subcategory/essential-image} of $F$ over $B$ is exactly
   $\mathcal K_2^{\mathrm{node}}(B)$.  On this locus the presented quotient is
   the [canonical]{.other-sense} clopen component, not an atlas of all enhancements.

The proof does not identify two different notions: the framed 2-fibre is a
setoid, whereas the @{term:def:endomorphism-monoid/automorphism-group} of an enhanced tuple is the centralizer of
its retained @{term:def:endomorphism-monoid/involution} in the underlying @{term:def:endomorphism-monoid/automorphism-group}.
:::

::: {.proof}
*1. [Canonical]{.other-sense} algebraic presentation.*

1.1 The @{term:def:complete-linear-system} gives a smooth relative quadric.

Put $p:X\to B$, $L=q^*L_{h_S}$ with the branch-normalized representative, and
$V_n=p_*L^n$.  On an actual presented @{term:def:base-scheme/geometric-fibre} write
$c_b:X_b\to\bar X_b$ for the $A_1$ resolution and
$\pi_b:\bar X_b\to Q_b=\mathbf P^1\times\mathbf P^1$ for the double cover.  Its
algebra is $\mathcal O\oplus\mathcal O(-2,-2)$ and
$Rc_{b*}\mathcal O_{X_b}=\mathcal O_{\bar X_b}$.  Hence, for $n>0$,
$$H^i(X_b,L_b^n)=H^i(Q_b,\mathcal O(n,n))\oplus
 H^i(Q_b,\mathcal O(n-2,n-2))=0\quad(i>0),$$
and $h^0=2n^2+2$.  Proper @{term:def:flat-morphism/flat} @{term:def:polarization/perfect} cohomology and @{term:def:base-scheme/base-change} ([@stacks-0CTM]) therefore makes
$V_n$ @{term:def:finite-locally-free-module/locally-free}, with arbitrary parameter @{term:def:base-scheme/base-change}.  The same assertion in
@{term:def:degree-line-bundle-curve/degree} zero uses $p_*\mathcal O_X=\mathcal O_B$.

Trace splitting for $q$ identifies the $+1$ eigenspace with
$H^0(S_b,L_{h_S,b}^n)$.  Its higher cohomology vanishes by the direct-summand
argument, and Riemann--Roch on the rational @{term:def:base-scheme/fibre} gives $h^0=1+n^2$.  Since 2 is
[invertible]{.other-sense}, the two idempotents commute with @{term:def:base-scheme/base-change} and
$$\operatorname{rk}V_1^+=\operatorname{rk}V_1^-=2,\qquad
\operatorname{rk}V_2^+=\operatorname{rk}V_2^-=5.$$

Let $\mu:\operatorname{Sym}^2V_1\to V_2$ be multiplication.  Its plus and minus
@{term:def:codomain-of-a-map/sources} have @{term:def:rank-of-free-module/ranks} $6$ and $4$.  On each presented @{term:def:base-scheme/fibre} $\mu^+$ is surjective,
with @{term:def:kernel-cokernel} the Segre determinant, and $\mu^-$ is @{term:def:injective-map/injective}.  Over a local @{term:def:base-scheme/base},
fibrewise [maximal]{.other-sense} @{term:def:rank-of-free-module/rank} makes a [maximal]{.other-sense} minor a unit.  Thus globally $\mu^+$ is a
surjection with [invertible]{.other-sense} @{term:def:kernel-cokernel} $K$, and $\mu^-$ is a locally @{term:def:split-short-exact-sequence/split} injection
with [invertible]{.other-sense} @{term:def:kernel-cokernel/cokernel}.  These @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} commute with @{term:def:base-scheme/base-change};
this is stronger than a constant-rank assertion for the unsplit matrix.

@{term:def:relative-evaluation/initial-evaluation} $p^*V_1\to L$ is surjective by fibrewise generation and Nakayama.  It
defines $m:X\to\mathbf P_B(V_1)$, and $m$ factors through the smooth relative
quadric $Q\subset\mathbf P_B(V_1)$ cut out by $K$.  The @{term:def:base-scheme/fibre} $m_b$ is the given
resolved double-cover map.

*1.2 The fixed section, blowup, and trace deck.*

The branch normalization gives $L|_E\simeq\mathcal O_E$, and
$p_{E*}\mathcal O_E=\mathcal O_B$ universally.  Restriction defines a surjection
$V_1\to\mathcal O_B$, hence a section $a:B\to Q$ with $m|_E=a\,p_E$.  It is fixed
by the @{term:def:endomorphism-monoid/involution} $\tau$ induced by $\iota$.

Let $J\subset\mathcal O_Q$ be the ideal of $a(B)$.  The section equality gives
$J\mathcal O_X\subset\mathcal O_X(-E)$.  On a presented @{term:def:base-scheme/fibre} the two [ordinary]{.other-sense}
blowup charts have $(x,y)=(r,ru)$ or $(ru,r)$, and in them the @{term:def:pullback-of-divisor/pullback} of
$(x,y)$ is $(r)$.  These charts cover the exceptional conic.  Nakayama on the
coherent @{term:def:kernel-cokernel/cokernel} therefore proves the @{term:def:scheme-as-lrs/scheme} identity
$$J\mathcal O_X=\mathcal O_X(-E).$$
The blowup universal property ([@stacks-085U]) now gives a unique factorization
$$X\xrightarrow{\widehat\pi}\widehat Q=\operatorname{Bl}_{a(B)}Q
 \xrightarrow{\beta}Q,\qquad \widehat\pi^{-1}(e)=E$$
scheme-theoretically.  Blowing up a section of a smooth relative surface @{term:def:relative-evaluation/commutes}
with @{term:def:base-scheme/base-change} and is smooth over $B$.

The map $\widehat\pi$ is proper and quasi-finite, hence finite ([@stacks-0A4X]).  Both families
are $B$-flat and every @{term:def:base-scheme/geometric-fibre} of $\widehat\pi$ is the standard finite
@{term:def:flat-morphism/flat} double cover, so the fibral flatness criterion ([@stacks-039D; @stacks-0416]) makes it @{term:def:finite-locally-free-module/finite-locally-free}
of @{term:def:finite-locally-free-module/rank} two.  Its trace decomposition and the map $z\mapsto-z$ on the trace-zero
line define a [canonical]{.other-sense} deck @{term:def:endomorphism-monoid/involution} $j_0$ on $X$.  Functoriality of trace
proves $j_0\iota=\iota j_0$, and $j_0$ @{term:def:group-orbit/preserves} $L$.  Its fixed @{term:def:scheme-as-lrs/scheme} is the
branch divisor, a smooth relative effective Cartier divisor, and on every @{term:def:base-scheme/fibre}
$j_0$ is the antisymplectic presenting deck.

For clause (4), commutation with $\iota$ makes the induced @{term:def:endomorphism-monoid/involution} on $S$
preserve the intrinsic branch.  To prove preservation of $h_S$ over @{term:def:nilpotency-index/nilpotents},
let $M$ be the normalized line representing
$\bar j_0^{\,*}h_S-h_S$.  Then $q^*M\simeq\mathcal O_X$, so the @{term:not:lattice-basic-invariants} gives
$M^2\simeq\mathcal O_S$.  Torsion-freeness on the rational @{term:def:base-scheme/geometric-fibres}
gives $M_b\simeq\mathcal O_{S_b}$.  @{term:def:polarization/initial-perfect} cohomology and @{term:def:relative-evaluation/evaluation} therefore
identify $M$ with the @{term:def:pullback-of-divisor/pullback} of its degree-zero direct [image]{.other-sense}, a [base]{.other-sense} line.
Thus the relative class is zero and $\bar j_0^{\,*}(h_S)=h_S$.

The section algebra $R=\bigoplus_{n\ge0}V_n$ is generated in @{term:def:degree-of-finite-morphism/degrees} 1 and 2:
this generation holds on the presented @{term:def:base-scheme/fibres} and hence globally by Nakayama.
Its second Veronese is generated in @{term:def:graded-object/degree} one.  Degree-zero chart localizations
are graded direct summands of $B$-flat localizations, so
$$\bar X=\operatorname{Proj}_B R$$
is @{term:def:flat-morphism/flat} and @{term:def:projective-variety/projective} and @{term:def:relative-evaluation/commutes} with parameter @{term:def:base-scheme/base-change}.  The degree-one
charts cover and $\mathcal O_{\bar X}(1)$ is [invertible]{.other-sense} and @{term:def:ample-line-bundle/relatively-ample}.
@{term:def:relative-evaluation/initial-evaluation} gives $c_0:X\to\bar X$ with $L=c_0^*\mathcal O(1)$.  Both @{term:def:endomorphism-monoid/involutions}
act on $R$ and descend.  This is the prescribed contraction on every @{term:def:base-scheme/fibre}.

*1.3 [Exact]{.other-sense} branch incidence and the actual presentation.*

Degree-one sections also define $\pi:\bar X\to Q$ with $m=\pi c_0$.  The same
proper/quasi-finite and fibral-flatness arguments ([@stacks-0A4X; @stacks-039D; @stacks-0416]) make $\pi$ @{term:def:finite-locally-free-module/finite-locally-free}
of @{term:def:finite-locally-free-module/rank} two.  To compare the descended $j_0$ with the trace deck [even]{.other-sense} over a
nonreduced @{term:def:base-scheme/base}, write its local action on a trace-zero generator as
$g(z)=a+bz$.  Involutivity and $z^2=f$ give $b^2=1$, $a(1+b)=0$ and $2ab=0$.
Since $b=-1$ on every @{term:def:base-scheme/geometric-fibre}, $b+1$ times the unit $b-1$ is zero,
so $b=-1$; then $2ab=0$ gives $a=0$.  Hence $g$ is exactly the trace deck.

Restriction of $R$ to $E$ is surjective in @{term:def:degree-line-bundle-curve/degree} one and defines a section
$b:B\to\bar X$ through which $c_0|_E$ factors.  It is $\iota$-fixed.  The fixed
@{term:def:scheme-as-lrs/scheme} $\bar X^\iota$ is proper and quasi-finite over $B$, hence finite.  On
every @{term:def:base-scheme/geometric-fibre} its reduced fixed-point calculation at the node gives one
reduced point and no other point: in local coordinates the fixed ideal is
$(2x,2y,2z)=(x,y,z)$.  The augmentation defined by $b$ [splits]{.other-sense} the finite
algebra, and the @{term:def:kernel-cokernel} has zero @{term:def:base-scheme/geometric-fibres}, hence vanishes by Nakayama.
Consequently $\bar X^\iota=b(B)$ scheme-theoretically, not just topologically.

Fppf locally, [split]{.other-sense} the @{term:def:polarization/nondegenerate} quadratic on the two rank-two eigenbundles,
obtaining $Q=\mathbf P^1\times\mathbf P^1$ with
$\tau(x,y)=(-x,-y)$ and $a=(0,0)$.  The trace-zero line of $\pi$ differs from
$\mathcal O(-2,-2)$ by a [base]{.other-sense} line: after twisting by $\mathcal O(2,2)$ it is
fibrewise trivial, so cohomology and @{term:def:relative-evaluation/evaluation} identify it with a [base]{.other-sense} line.
Trivialize that line.  The ratio of the given lift with the [canonical]{.other-sense}
anticanonical lift is a @{term:def:base-scheme/base} unit $u$ with $u^2=1$ and residue $-1$ everywhere.
Since $u-1$ is then a unit and $(u-1)(u+1)=0$, $u=-1$ exactly.  The equation is
therefore an invariant $(4,4)$ section $f$ with the Coble lift
$(x,y,z)\mapsto(-x,-y,-z)$.

Because $j_0$ @{term:def:group-orbit/preserves} $c_0(E)$, $b$ is a section of the fixed @{term:def:scheme-as-lrs/scheme} of the
trace deck.  Locally that fixed @{term:def:scheme-as-lrs/scheme} is $\operatorname{Spec}R[z]/(z^2-f,z)$,
which is also $\operatorname{Spec}R/(f)$.  Thus $b$ forces $f(a)=0$ in the
[base]{.other-sense} ring, including on nonreduced [bases]{.other-sense}.  Nondegeneracy of the quadratic jet
at $a$ and smoothness away from $a$ are the open conditions on the actual
node-incidence hyperplane.  By the definition of $V^\circ$, these are exactly
its incidence and open conditions, so $f$ is a $V^\circ$-point and the accepted
universal presented family applies; this is not merely a geometric-fibre @{term:def:nodal-k3-surface/nodal}
cover.

Finally compare $X$ with the standard resolved double cover.  The raw @{term:def:base-scheme/fibre-product} $\bar X\times_Q\widehat Q$ must not be identified with $X$ directly: in
local equations it is $z^2=r^2\widehat f$, whereas $X$ has $v^2=\widehat f$ and
$z=rv$, so it is generally nonnormal along $e$.  To prove [divisibility]{.other-sense} by $e$,
note that the negative [canonical]{.other-sense} lift proved above makes $\iota$ act by $-1$ on
$a^*N$.  The fixed-subscheme ideal therefore contains twice the trace-zero
coordinate, hence that coordinate itself.  Since $\bar X^\iota=b(B)$, the
coordinate lies in the ideal of $b$.  Its @{term:def:pullback-square} vanishes on
$E=\widehat\pi^{-1}(e)$; as it is $j_0$-anti-invariant and $e$ is invariant, it
belongs to $e\widehat N$.  Thus the map of trace-zero lines factors through
$\widehat N(-e)$, and its [twist]{.other-sense} gives
$\widehat N\leftarrow\beta^*N(e)$.  This is an @{term:def:isomorphism-of-objects/isomorphism} on each @{term:def:base-scheme/fibre} and
away from $e$, hence globally by Nakayama.  Cancelling the square of the
relative Cartier equation identifies the multiplication section with $f/e^2$.
Consequently $\widehat\pi_*\mathcal O_X$ is exactly the normalized @{term:def:pullback-of-divisor/pullback}
algebra $\mathcal O\oplus\beta^*N(e)$, and the original $X$, both @{term:def:endomorphism-monoid/involutions},
and $c_0$ are the standard resolved presentation (the map to the raw @{term:def:base-scheme/fibre-product} being its normalization).

Every step was intrinsic to $(Y,L,E)$ and commuted with @{term:def:base-scheme/base-change}.  An
@{term:def:isomorphism-of-objects/isomorphism} of underlying objects induces an @{term:def:isomorphism-of-objects/isomorphism} of these constructions;
conjugation @{term:def:group-orbit/preserves} a unique rank-two trace deck.  This proves canonicity and
all underlying arrow lifts for $(j_0,c_0)$.

*2. A finite normalized atlas and all enhancements.*

First remove the contraction from the choice problem.  By the accepted
`thm:all-isomorphism-target(1)`, every allowed contraction and every compatible
contraction arrow is uniquely recovered from the section algebra of $h$.  Thus an
enhancement is determined by $j$, and an underlying arrow is compatible with the
contractions as soon as it intertwines the retained @{term:def:endomorphism-monoid/involutions}.

*2.1 Normalization.*

Use the actual presentation from Section 1.  Move its unique node to
$(0,0)$, and use the opposite corner to normalize the covering line and the two
sheets.  The corner coefficients $a_{40},a_{04},a_{44}$ are units: vanishing at
any other fixed corner would be another singular point of the invariant branch.
After replacing $f$ by $\lambda f(sx,ty)$, the normalization equations are
$$\lambda=\frac{a_{44}}{a_{40}a_{04}},\qquad
s^4=\frac{a_{04}}{a_{44}},\qquad t^4=\frac{a_{40}}{a_{44}}.$$
These choices exist etale locally, including over nonreduced @{term:def:base-scheme/bases}.  Hence every
object lies fppf locally in
$$W=\Bqty{x^4+y^4+x^4y^4+\sum_{(i,j)\in I}b_{ij}x^iy^j},
\quad I=\{02,11,13,20,22,24,31,33,42\},$$
subject to the open ordinary-node-at-zero and smooth-elsewhere conditions.

The residual coordinate freedom is exactly
$P=\mu_4^2\rtimes C_2$, where $\tau=(-1,-1)$ acts trivially on $W$.  Choosing
the other sheet over the opposite corner contributes a central $\mu_2$.
Uniqueness of the normalization gives the cocycle, and effective fppf descent of
the cover algebras gives the converse construction.  Since $j_0$ is preserved
by every underlying arrow, the accepted presented-arrow calculation identifies
all arrows, not only complex @{term:def:group-orbit/stabilizers}.  The resulting fppf model of the
underlying polarized-cover locus is
$$[W/(P\times\mu_2)].$$
At $f$, write $P_f=\{r\in P:r\cdot f=f\}$, with equality as sections on the
entire test @{term:def:base-scheme/base}.  The underlying @{term:def:endomorphism-monoid/automorphism-group} at a geometric point is
$P_f\times\mu_2$.

*2.2 The finite equalizer formula.*

For $g\in P$, let $W^g$ be the scheme-theoretic equalizer of $g$ and the identity
on $W$.  A sheet lift is $(x,y,z)\mapsto(g(x,y),\epsilon z)$.  On
$dx\wedge dy/z$ its scalar is $\det(g)/\epsilon$, so antisymplecticity forces
$$\epsilon_g=-\det(g).$$
For diagonal square-one elements $\det(g)=st$; for an exchange
$(x,y)\mapsto(sy,tx)$, square-one forces $st=1$ and $\det(g)=-st=-1$.  Thus the
sheet sign is unique [even]{.other-sense} over a nonreduced @{term:def:base-scheme/base}: two signs differ by a unit
$u$ with $u^2=1$ and the same sign on all @{term:def:base-scheme/geometric-fibres}, so the same
unit-residue argument as above makes them equal.

Put
$$\mathsf A=\{g\in P:g^2=1\}$$
(or delete $\tau$ under the $j\ne\iota$ convention), and
$$\boxed{J_W=\coprod_{g\in\mathsf A}W^g.}$$
On $W^g$, $(g,\epsilon_g)$ is the required @{term:def:endomorphism-monoid/involution}.  It @{term:def:commutative-diagram/commutes} with
$\iota=(\tau,-1)$ and @{term:def:group-orbit/preserves} $h$ because it acts on the @{term:def:complete-linear-system}.  Its fixed divisor has the required relative Cartier and flatness
properties: if $g=1$ it is the smooth covering branch; if $g=\tau$ it is $E$;
in the remaining cases $\det g=-1$ and $Q^g$ is a smooth fixed curve.  To rule
out an additional isolated component at the resolved node, note that in the
last case the tangent action has a rank-two $+1$ eigenspace and a rank-one
$-1$ eigenspace.  The @{term:def:polarization/nondegenerate} invariant quadratic form has no mixed term
in this eigenbasis, so the $-1$ eigenvector does not lie on the exceptional
tangent [cone]{.other-sense}.  The fixed points on that [cone]{.other-sense} are therefore the intersection
with the $+1$ plane, exactly the points on the @{term:def:strict-transform/strict} fixed curves.  The cases
$g=1,\tau$ give respectively the @{term:def:strict-transform/strict} branch and the whole exceptional conic.
Thus there is no hidden isolated component; tame fixed-locus linearization ([@GD11, Exposé XII, Corollaire 9.8]) and
the fibrewise Cartier criterion ([@stacks-062Y]) then give the relative smooth divisor.  The
induced @{term:def:endomorphism-monoid/involution} on $S$ @{term:def:group-orbit/preserves} the branch since it @{term:def:commutative-diagram/commutes} with $\iota$, and it
@{term:def:group-orbit/preserves} $h_S$ by injectivity of $q^*$ on relative Picard classes.  The unique
[canonical]{.other-sense} contraction is equivariant.

Conversely, any allowed $j$ @{term:def:group-orbit/preserves} $h$, hence acts on the @{term:def:complete-linear-system}, the [canonical]{.other-sense} contraction, and the normalized presentation.  Commuting
with $\iota$ makes it an underlying polarized-cover automorphism.  On this atlas
it is therefore exactly one $(g,\epsilon)$ above.  Its two defining conditions
are precisely $g^2=1$ and $\epsilon=-\det g$.  Thus $J_W$ is the [complete]{.other-sense} model,
with no additional contraction quotient.

An atlas arrow $(r,u)$ sends the label $g$ to $rgr^{-1}$ and sends $W^g$
isomorphically to $W^{rgr^{-1}}$; $u$ acts trivially on labels.  These maps are
the descent data.  Each $W^g\to W$ is a @{term:def:closed-subscheme/closed-immersion}, so $J_W\to W$ is finite
unramified.  Affine descent is effective for this finite cover, and finiteness
and unramifiedness descend.  Effective descent of the @{term:def:endomorphism-monoid/involution} and [canonical]{.other-sense}
contraction identifies the resulting $B$-scheme $J_Y$ with the [complete]{.other-sense} framed
enhancement functor.  The label $1$ is fixed by conjugation, so its summand
$W^1=W$ descends to a [canonical]{.other-sense} section $B\to J_Y$, namely $(j_0,c_0)$.

3. [Exact]{.other-sense} 2-fibres, arrow lifts, and @{term:def:group-orbit/stabilizers}.

A framed enhancement of $Y_T$ has no nontrivial automorphism over
$\operatorname{id}_{Y_T}$: after transport by its frame such an arrow would be
the identity on the underlying object and would force the retained @{term:def:endomorphism-monoid/involution}
to equal itself.  Two framed enhancements have an arrow over the identity
exactly when their transported data agree, and then uniquely.  Hence the framed
2-fibre is precisely the setoid $J_Y(T)$.

Let $\xi_a$ be the enhancement labelled by $a$ on a normalized chart.  An
underlying arrow $\varphi=(r,u):Y_f\to Y_{f'}$ lifts to an arrow
$\xi_a\to\xi_{a'}$ if and only if
$$\boxed{a'=r a r^{-1}}$$
(the sheet signs then agree automatically).  The lift for the specified
$\varphi$ is unique, and contraction compatibility is automatic.  In terms of
Isom sheaves, the forgetful map is the inclusion of exactly this
conjugation-transport subsheaf.  At $a=1$ every underlying arrow lifts.

The automorphism sheaf of the enhanced tuple, rather than of its framed
@{term:def:base-scheme/fibre} object, is
$$\underline{\operatorname{Aut}}(\xi_a)=
\{ \varphi\in\underline{\operatorname{Aut}}(Y):
   \varphi\,j_a\,\varphi^{-1}=j_a\}.$$
On the atlas its $T$-sections are
$$\{(r,u)\in P(T)\times\mu_2(T):
  r\cdot f=f\ \text{on }T,\quad rar^{-1}=a\}.$$
At a complex point this is simply
$$C_{P_f}(a)\times\mu_2.$$
It is a @{term:def:closed-subset/closed} subgroup sheaf of the underlying automorphism sheaf.  It is all
of $P_f\times\mu_2$ at $a=1$ and at $a=\tau$, but can be strictly smaller at an
extra enhancement.  The groupoid obtained by allowing all changes of frame is
therefore $\mathsf A_f//P_f$, with these centralizers; replacing this by the
full framed set $\mathsf A_f$ would lose the @{term:def:group-orbit/stabilizer} information.

For the @{term:def:injective-map/fibre} count, let $D=P_f\cap\mu_4^2$.  Nondegeneracy of the quadratic
jet gives $b_{11}\ne0$ or $b_{20}b_{02}\ne0$.  In the first case $st=1$ on $D$,
so $D$ is $\langle\tau\rangle\cong C_2$ or
$\langle(i,-i)\rangle\cong C_4$; in the second $s^2=t^2=1$, so $D$ is $C_2$ or
$C_2^2$.  An exchange coset has @{term:def:index} at most two.  Its square and conjugation
action leave exactly the possibilities $C_2,C_2^2,C_4,D_8$ (order 8): an
exchange over $D=C_4$ inverts its generator, while the independent-sign case
has commuting independent signs.  Hence the framed counts, including $\iota$,
are respectively
$$2,\quad 4,\quad 2,\quad 6,$$
because these @{term:def:group/groups} have $2,4,2,6$ square-one elements.  Delete one under the
$j\ne\iota$ convention.  The @{term:def:group-orbit/orbit} @{term:def:index} at $a$ is $[P_f:C_{P_f}(a)]$, not the
size of the full framed @{term:def:base-scheme/fibre}.

4. @{term:def:replete-subcategory/initial-essential-image}, nonflatness, and the clopen component.

The [canonical]{.other-sense} section constructed above has no residual descent obstruction.
Hence every $Y\in\mathcal K_2^{\mathrm{node}}(B)$ lies in the @{term:def:replete-subcategory/essential-image}.
Conversely, if an enhancement exists over $B$, @lem:literal-tuple-underlying-presentation puts its @{term:def:base-scheme/geometric-fibres} in the actual presentation locus, and the forward inclusion of @thm:direct-projective-essential-image(1) puts their @{term:def:period-map/periods} in $O$.  This proves the [exact]{.other-sense} arbitrary-base
@{term:def:replete-subcategory/essential-image} in the theorem.

To see that flatness of the whole choice @{term:def:scheme-as-lrs/scheme} is false, take a Zariski
neighbourhood of $0$ in the $t$-line and
$$f_t=x^2+y^2+x^4+y^4+x^4y^4+txy.$$
The quadratic jet is @{term:def:polarization/nondegenerate} for $t^2\ne4$, and shrinking makes the
smooth-elsewhere open condition hold throughout.  For $g=(-1,1)$,
$$f_t\circ g-f_t=-2txy.$$
Thus the $g$-label summand of $J_Y$ in this one-parameter family is exactly
$\operatorname{Spec}\mathbf C[t]/(t)$.  It is not @{term:def:flat-morphism/flat}: multiplication by $t$
is @{term:def:injective-map/injective} on
$\mathbf C[t]$ but zero on $\mathbf C[t]/(t)$.  After @{term:def:pullback-square} to
$\mathbf C[\varepsilon]/(\varepsilon^2)$ this component has @{term:def:base-scheme/fibre} ring $\mathbf C$,
so this special @{term:def:endomorphism-monoid/involution} does not lift to the displayed first-order family,
although $j_0$ does.

The direct finite computation in `atlas_compute.py` checks that the central
@{term:def:group-orbit/stabilizer} has eight elements and is $D_8$, with six square-one labels, while
for $t\ne0$ the residual @{term:def:group-orbit/stabilizer} is
$\{1,\tau,r,\tau r\}\cong C_2^2$, with four square-one labels.  Here $r$ swaps
$x$ and $y$.  The two independent-sign labels are cut out by $(t)$; the labels
$1,\tau,r,\tau r$ survive over the whole line.  This also checks the nonpresentation
example: $k=(-x,y,z)$ is one of the independent-sign labels.  Its quotient has
$K^2=0$, against $8$ for the presented quotient by the already accepted explicit
calculation, so it cannot belong to the presented component on any nonempty
fppf cover.

Finally, $J_Y\to B$ is finite, hence separated, and unramified.  The [canonical]{.other-sense}
section is therefore an open-and-closed immersion by Stacks Proposition 41.6.1 [@stacks-024T]: sections of unramified maps are open immersions and sections of
separated maps are @{term:def:closed-subscheme/closed-immersions}.  Its @{term:def:codomain-of-a-map/image} is exactly the [canonical]{.other-sense}
presenting enhancement.  Universality over every $Y$ identifies the presented
quotient with this clopen component on the one-node locus.  This statement does
not require flatness of $J_Y$, does not make the presented map an atlas of all
tuples, and does not assert anything on the excluded-wall @{term:def:codomain-of-a-map/target}.
:::

::: {.proposition #prop:marked-tuple-algebraizes title="Algebraization over a finite étale marking cover"}

Let $B$ be a @{term:def:scheme-as-lrs/scheme} of finite type over $\CC$, let $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ with $h=q^*h_S$, and let $B'\to B$ be a finite étale cover trivializing the @{term:def:lattice/lattice} local system, with marked @{term:def:period-map/periods} in $O$. Then the analytic tuple over $B'^{\mathrm{an}}$ supplied by @thm:B24 and @thm:B25 is the analytification of an algebraic tuple over $B'$ satisfying the four clauses of @def:resolved-coble-cover-tuple, with algebraic [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} over $B'\times_BB'$ satisfying the cocycle, hence descends to a tuple over $Y$.

1. *The automorphism functor.* Let $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ be the functor on $B'$-schemes of pairs $(g_S,g_X)$ with $q g_X=g_Sq$, $g_X\iota=\iota g_X$, $g_X^2=\mathrm{id}$, $g_X^*h=h$, $g_S^*h_S=h_S$, acting by $-1$ on the two-form of every @{term:def:base-scheme/geometric-fibre}, and with $\Fix(g_X)$ a relative effective Cartier divisor. It is the @{term:def:closed-subset/closed} subfunctor of $\underline{\mathrm{Isom}}_{B'}(X,X)\times_{B'}\underline{\mathrm{Isom}}_{B'}(S,S)$ cut out by those conditions. Here $X\to B'$ and $S\to B'$ are the @{term:def:flat-morphism/flat}, proper families of @{term:def:finite-presentation-of-morphism} of algebraic spaces of @def:coble-surface-family and @def:resolved-coble-cover-tuple, so $\underline{\mathrm{Mor}}_{B'}(X,X)$ is an algebraic space @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} over $B'$ by [@stacks-0DPL], its structure @{term:def:cells/morphism} is separated and @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} by [@stacks-0DPM] and [@stacks-0DPN], and $\underline{\mathrm{Isom}}_{B'}(X,X)$ is an open subspace of it because $X\to B'$ is proper, by [@stacks-0DPP]; the same three statements with $S$ in place of $X$. No projectivity of either family is assumed for this. The equations $qg_X=g_Sq$, $g_X\iota=\iota g_X$ and $g_X^2=\mathrm{id}$ are equalities of @{term:def:cells/morphisms} into the separated $X$ and $S$; the two-form sign is @{term:def:closed-subset/closed} by item 3 of the proof; and $g_S^*h_S=h_S$, which is equivalent to $g_X^*h=h$ because $q^*$ is @{term:def:injective-map/injective} on relative Picard classes, is the preimage of the zero section under $g\mapsto g^*h-h$ into the relative Picard space $\mathrm{Pic}_{X/B'}$: that space is an algebraic space by [@stacks-0D2C], separated over $B'$ by [@stacks-0DNJ] because the @{term:def:base-scheme/geometric-fibres} $X_b$ are integral, and its zero section is a @{term:def:closed-subscheme/closed-immersion} by [@stacks-03KP]. This condition is a @{term:def:closed-subset/closed} subfunctor [stable]{.other-sense} under arbitrary @{term:def:base-scheme/base-change}. Once the conditions hold, $\Fix(g_X)$ is automatically a relative effective Cartier divisor by item 5.
2. *The marked null locus and its contraction.* By @thm:coble-branch-normalized-picard the relative class $h_S$ of $Y$ has a [canonical]{.other-sense} representative $L_{h_S}$, unique up to a unique rigidified @{term:def:isomorphism-of-objects/isomorphism}, commuting with arbitrary @{term:def:base-scheme/base-change} and with @{term:def:isomorphism-of-objects/isomorphisms} of families; pull it back to $L:=q^*L_{h_S}$, a line bundle representing $h$.

   The null locus of $h$ is exactly $E=\Fix(\iota)$: clauses 2 and 3 of @def:resolved-coble-cover-tuple, on the given analytic tuple, give a contraction which is an @{term:def:isomorphism-of-objects/isomorphism} off $E_b$ and a @{term:def:ample-line-bundle/relatively-ample} class $A^{\mathrm{an}}$ with $h^{\mathrm{an}}=(c^{\mathrm{an}})^*A^{\mathrm{an}}$, so $h\cdot D=A^{\mathrm{an}}\cdot c^{\mathrm{an}}_*D>0$ for a curve $D\not\subset E$, while $h\cdot E=0$. This is a property of the marked tuple and not of $Y$ alone: for a bare object of $\mathcal K_2$ the relative class is null also on the additional $h$-null ADE configurations of @def:coble-contracted-polarized-family, which is why the one-node locus is the only one carrying tuples.

   Apply the construction of the first step of the proof of @thm:coble-relative-degree-two-contraction, which gives the intrinsic relative section ring together with its @{term:def:base-scheme/base-change} and its projectivity, to the K3 family $X$ and the representative $L$: $H^i(X_b,L_b^m)=0$ for $i>0$ and $m>0$ on a K3 @{term:def:base-scheme/fibre}, so $f_*L^m$ is @{term:def:finite-locally-free-module/locally-free} and @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change} by [@stacks-0D4E], the basepoint-free theorem gives relative generation of two consecutive powers, and $X^\sharp=\Proj_{B'}\bigoplus_{m\ge0}f_*L^m$, with section-ring @{term:def:cells/morphism} $c:X\to X^\sharp$, is @{term:def:flat-morphism/flat} and @{term:def:projective-morphism-of-schemes/projective} over $B'$, with $c_*\OO_X=\OO_{X^\sharp}$ universally, $L=c^*\OO_{X^\sharp}(1)$ and $A:=\OO_{X^\sharp}(1)$ @{term:def:ample-line-bundle/relatively-ample}. This is the Proj of a quasi-coherent graded $\OO_{B'}$-algebra, hence a @{term:def:scheme-as-lrs/scheme}, and on an fppf chart over which $X$ and $S$ are @{term:def:projective-morphism-of-schemes/projective} @{term:def:scheme-as-lrs/schemes} it is the [ordinary]{.other-sense} @{term:def:scheme-as-lrs/scheme} Proj of [@stacks-01NJ, §27.14].

   On a @{term:def:base-scheme/geometric-fibre} this is the Stein contraction of the null locus of $h_b$, which is $E_b$: the contraction of the single $(-2)$-curve $E_b$ to one $A_1$ point, and an @{term:def:isomorphism-of-objects/isomorphism} elsewhere. Because the null locus is $E_b$ alone, this is the $E$-only marked contraction; it is not the branch-side contraction $S\to Z=\Proj_B\bigoplus f_*L_{h_S}^m$ of @thm:coble-relative-degree-two-contraction, which contracts the branch and the additional $h$-null ADE trees and is a different @{term:def:cells/morphism}. Together with $c_*\OO_X=\OO_{X^\sharp}$, those @{term:def:base-scheme/fibre} descriptions determine $c$: a proper surjective @{term:def:cells/morphism} with these @{term:def:base-scheme/fibres} and this direct [image]{.other-sense} is a categorical contraction, so $c$ is unique up to unique @{term:def:isomorphism-of-objects/isomorphism}, it @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}, and it is equivariant for $j$ and for $\iota$, both of which preserve $h$ and hence $E$. The functor $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ is unramified over $B'$ by the @{term:def:base-scheme/fibre} criterion [@stacks-02GF] and the vanishing of $H^0(X_b,T_{X_b})$ for a @{term:def:k3-surface/k3-surface}.
3. *The section is algebraic.* Write $\widetilde B\to B'$ for an fppf cover over which $X$ and $S$ admit projective-scheme presentations; such a cover exists by @def:involution-stack, whose objects are exactly the smooth proper finite-presentation algebraic spaces admitting them fppf locally, and neither the finite étale marking cover $B'\to B$ nor a finite étale cover in general makes a proper algebraic space a @{term:def:scheme-as-lrs/scheme} or a @{term:def:projective-morphism-of-schemes/projective} @{term:def:scheme-as-lrs/scheme}; over the same cover $S=X/\langle\iota\rangle$ is @{term:def:projective-morphism-of-schemes/projective} too, being the quotient of a @{term:def:projective-morphism-of-schemes/projective} family by a finite @{term:def:group/group}, as in the proof of @lem:involution-stack(2). On $\widetilde B$ the families are @{term:def:projective-morphism-of-schemes/projective} @{term:def:scheme-as-lrs/schemes} over a locally Noetherian @{term:def:scheme-as-lrs/scheme}, so the relative $\mathrm{Isom}$ functor is a @{term:def:scheme-as-lrs/scheme}: the Hom @{term:def:scheme-as-lrs/scheme} exists by [@FGI14, Nitsure, Chapter 5, *Construction of Hilbert and Quot Schemes*, Theorem 5.23], whose hypotheses are met there (noetherian @{term:def:base-scheme/base}, @{term:def:codomain-of-a-map/source} @{term:def:projective-variety/projective} and @{term:def:flat-morphism/flat}, @{term:def:codomain-of-a-map/target} quasi-projective), and $\mathrm{Isom}$ is an open subscheme of it by [@stacks-0DPP]. *On the chart.* The analytic tuple over $B'^{\mathrm{an}}$ restricts to a family of fully marked one-node cover tuples over $\widetilde B^{\mathrm{an}}$, and the analytification of $(X_{\widetilde B},\iota,h)$ is another such family with the same marked @{term:def:period-map/period-map} into $O$; since $O$ is the fine space of fully marked one-node cover tuples by @thm:B24, the two are isomorphic, by a unique @{term:def:isomorphism-of-objects/isomorphism} $\varphi$. Hence $\varphi j\varphi^{-1}$ is an admissible automorphism of the analytification of the @{term:def:scheme-as-lrs/scheme} $X_{\widetilde B}$, i.e. an analytic section of $I_{\widetilde B}\to\widetilde B$, a separated unramified @{term:def:cells/morphism} of @{term:def:scheme-as-lrs/schemes} by (1) and (2). By [@stacks-024T] a section of such a @{term:def:cells/morphism} is an open and @{term:def:closed-subscheme/closed-immersion}, so it identifies $\widetilde B^{\mathrm{an}}$ with a clopen subspace of $I_{\widetilde B}^{\mathrm{an}}$; connected components of a $\CC$-scheme locally of finite type and of its analytification form the same partition, by [@Gro63a, Exposé XII, Proposition 2.4 and Corollaire 2.6], so that subspace is $C^{\mathrm{an}}$ for a clopen subscheme $C\subset I_{\widetilde B}$; and $C\to\widetilde B$ is an @{term:def:isomorphism-of-objects/isomorphism} because its analytification is one, by [@Gro63a, Exposé XII, Proposition 3.1(ix)]. Thus over the chart $j$ is the analytification of an admissible algebraic automorphism $g$ of $X_{\widetilde B}$.

   *Descent.* On $V=\widetilde B\times_{B'}\widetilde B$ the two projections give different chart points. The @{term:def:pullback-square/pullbacks} of $g$ agree because $\varphi$ descends to $B'^{\mathrm{an}}$: the two @{term:def:pullback-square/pullbacks} of $\varphi$ to $\widetilde B^{\mathrm{an}}\times_{B'^{\mathrm{an}}}\widetilde B^{\mathrm{an}}$, the analytification of the @{term:def:scheme-as-lrs/scheme} $V$, are @{term:def:isomorphism-of-objects/isomorphisms} between the same pair of fully marked families with the same classifying map into $O$, hence are equal by the uniqueness in the fine-moduli property of @thm:B24. So $\varphi$ descends, and over $B'^{\mathrm{an}}$ the analytic tuple is identified with the analytification of the algebraic one; in particular at a $\CC$-point $v$ of $V$, with chart points $u_1,u_2$, the two automorphisms $(g_1)_v,(g_2)_v$ of the @{term:def:base-scheme/fibre} @{term:def:scheme-as-lrs/scheme} $X_v$ have the same analytification, because both are the restriction of that single analytic automorphism. They are therefore equal: their equalizer is a @{term:def:closed-subscheme} of the reduced $\CC$-scheme $X_v$ which contains every $\CC$-point, and $\CC$-points are dense in a @{term:def:scheme-as-lrs/scheme} locally of finite type over the @{term:def:algebraically-closed-field} $\CC$, so a reduced such @{term:def:scheme-as-lrs/scheme} has no @{term:def:nilpotency-index/nilpotent} thickening to accommodate and the equalizer is all of $X_v$.

   *Rigidity.* Let $T$ be locally of finite type over $\CC$, let $p:J\to T$ be a separated @{term:def:cells/morphism} of algebraic spaces with $\Omega^1_{J/T}=0$, and let $s_1,s_2:T\to J$ be sections agreeing at every $\CC$-point of $T$. Then $s_1=s_2$. Indeed the equalizer of $s_1,s_2$ is the @{term:def:base-scheme/fibre-product} of $T$ with itself over $J\times_TJ$ along the diagonal of $p$, hence a @{term:def:closed-subset/closed} subspace because $p$ is separated; it contains every $\CC$-point, so on the reduction it is all of $T_{\mathrm{red}}$, since $\CC$-points are dense in a @{term:def:scheme-as-lrs/scheme} locally of finite type over $\CC$ and a reduced @{term:def:scheme-as-lrs/scheme} has no @{term:def:nilpotency-index/nilpotents}; and $\Omega^1_{J/T}=0$ is the lifting property of an unramified @{term:def:cells/morphism}, which gives uniqueness of extensions across each @{term:def:nilpotency-index/nilpotent} thickening, so going up the finite filtration by powers of the ideal sheaf of $T_{\mathrm{red}}$ gives $s_1=s_2$ on all of $T$. This also applies to embedded components, without a finiteness hypothesis on the @{term:def:base-scheme/fibres}.

   On $V$ it gives $g_1=g_2$, since $(g_1)_v=(g_2)_v$ at every $\CC$-point $v$ as just shown and $\Omega^1_{I_V/V}=0$ because $\Omega^1_{I/B'}$ vanishes by (2). On the triple product $W=\widetilde B\times_{B'}\widetilde B\times_{B'}\widetilde B$ it gives the cocycle: the two composites of the algebraized [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} are sections of the relative $\mathrm{Isom}$ space over $W$, which is separated and has vanishing relative differentials by the same argument, and they agree at every $\CC$-point of $W$ because their analytifications are the analytic cocycle there; so they agree on $W$, @{term:def:nilpotency-index/nilpotent} thickenings included. Then fppf descent for @{term:def:cells/morphisms} of algebraic spaces gives an admissible algebraic automorphism $j$ of $X$ over $B'$. The conditions $j^2=\mathrm{id}$, $j\iota=\iota j$ and $qj=\bar jq$ then hold algebraically, and the two-form sign and $\Fix(j)$ are dealt with in (3) and (5) of the proof.
4. *Both equivariances, and the analytic contraction.* Since $j$ @{term:def:commutative-diagram/commutes} with $\iota$ it @{term:def:group-orbit/preserves} $E$, so it descends through $c$ to $\bar j$ on $X^\sharp$ with $cj=\bar jc$, and $\iota$'s equivariance holds for the same reason; $h=c^*A$ with $A$ @{term:def:ample-line-bundle/relatively-ample}. The analytic contraction of clause 2 and the algebraic one of (2) have the same @{term:def:base-scheme/fibres} and both have structure-sheaf direct [image]{.other-sense} the structure sheaf of the @{term:def:codomain-of-a-map/target}, the analytic statement in the derived form $Rc^{\mathrm{an}}_*\OO_X\cong\OO$ holding universally by the flat-family and derived-Nakayama argument of step 4 of the proof of @thm:coble-relative-degree-two-contraction; each is therefore a categorical contraction, so they coincide.
5. *The fixed locus and clause 4.* By [@GD11, Exposé XII, Corollaire 9.8] the fixed @{term:def:scheme-as-lrs/scheme} of a constant @{term:def:group/group} of order [invertible]{.other-sense} on the @{term:def:base-scheme/base}, acting on a smooth @{term:def:scheme-as-lrs/scheme} over the @{term:def:base-scheme/base}, is smooth: applied on the chart to $\langle j\rangle\cong\ZZ/2$ acting on the smooth $\widetilde B$-scheme $X_{\widetilde B}$, $\Fix(j_{\widetilde B})$ is smooth over $\widetilde B$, and at a fixed point $j$ is diagonalisable with eigenvalues $\pm1$ and $j^*$ is $-1$ on the two-form, so $\det=-1$ there, the eigenvalues are $(1,-1)$ and $\Fix(j_{\widetilde B})$ has relative dimension one. A smooth @{term:def:closed-subscheme/closed-immersion} of relative codimension one is a relative effective Cartier divisor, @{term:def:flat-morphism/flat} over $\widetilde B$. Since $\Fix(j)$ is the equalizer of $j$ and the identity, its formation @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} and $\Fix(j)_{\widetilde B}=\Fix(j_{\widetilde B})$; invertibility of its ideal sheaf descends along the fppf cover by [@stacks-04W8], and flatness over the @{term:def:base-scheme/base} is fpqc local by [@stacks-02L2]. So $\Fix(j)$ is a relative effective Cartier divisor @{term:def:flat-morphism/flat} over $B'$. Clause 4 follows: the induced $\bar j$ on $S$ @{term:def:group-orbit/preserves} $h_S$ because $j^*h=h$ and $q^*$ is @{term:def:injective-map/injective} on Picard classes, and it @{term:def:group-orbit/preserves} the branch divisor because the branch divisor is the @{term:def:codomain-of-a-map/image} of the intrinsic ramification divisor of the double cover, which $j$ @{term:def:group-orbit/preserves} as it @{term:def:commutative-diagram/commutes} with $\iota$.
6. The [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} and descent. Over $B'\times_BB'$ the two @{term:def:pullback-square/pullbacks} of the analytic tuple are fully marked tuples with the same marked @{term:def:period-map/period}, hence are isomorphic, and by faithfulness of automorphisms on cohomology the @{term:def:isomorphism-of-objects/isomorphism} is unique. The [comparison]{.other-sense} $\mathrm{Isom}$ functor between the two @{term:def:pullback-square} tuples, with $(j,c)$-compatibility part of the data, is an algebraic space @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} and separated over $B'\times_BB'$ by [@stacks-0DPL], [@stacks-0DPM] and [@stacks-0DPP], and on the chart it is a @{term:def:scheme-as-lrs/scheme} by the same [@FGI14, Nitsure, Chapter 5, *Construction of Hilbert and Quot Schemes*, Theorem 5.23], so the argument of (3) applies to it verbatim and makes the unique [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} algebraic; it is unramified because the tangent space at an @{term:def:isomorphism-of-objects/isomorphism} $g:X_1\to X_2$ is $H^0(X_1,g^*T_{X_2})=H^0(X_1,T_{X_1})=0$. The analytic [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} satisfy the cocycle over the triple product $W$, and once $\varphi$ has descended, the two algebraic composites are sections of the relative $\mathrm{Isom}$ space over $W$ whose analytifications are that analytic cocycle, so they agree at every $\CC$-point of $W$; the rigidity lemma of (3), applied on the @{term:def:scheme-as-lrs/scheme} $W$, then gives the algebraic cocycle, including on @{term:def:nilpotency-index/nilpotent} thickenings. Then finite étale descent gives the tuple over $Y$, and $Y$ lies in the enriched @{term:def:replete-subcategory/essential-image} of @prop:enriched-essential-image-sections.
:::

::: {.proof}
Items (1) and (2) are consequences of @thm:all-isomorphism-target(1), (4) and the [canonical]{.other-sense} algebraic construction in @thm:larger-fppf-comparison(1). The branch-normalized representative is supplied by @thm:coble-branch-normalized-picard. The section-ring formula, its @{term:def:base-scheme/base-change}, the unique compatible contraction and both equivariances are exactly the intrinsic formulas proved there; they do not depend on the marking. The unramifiedness assertion is the tangent computation $H^0(X_b,T_{X_b})=0$ for a @{term:def:k3-surface/k3-surface}, with contraction of the nonvanishing @{term:def:calculus-symplectic/symplectic-form} identifying $T_{X_b}$ with $\Omega^1_{X_b}$.

For (3)--(6), restrict the [canonical]{.other-sense} algebraic presenting enhancement of @thm:larger-fppf-comparison to $B'$. The analytic tuple supplied by @thm:B24 and @thm:B25 and this algebraic tuple have isomorphic underlying polarized covers. The [canonical]{.other-sense} complete-linear-system, blowup, section-ring and trace-deck constructions identify the retained @{term:def:endomorphism-monoid/involution} and contraction, so their [comparison]{.other-sense} is algebraic and its analytification is the [comparison]{.other-sense} supplied by the marked theorems.

On $B'\times_BB'$, naturality of these constructions gives unique algebraic [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} over the [canonical]{.other-sense} underlying descent data. Their cocycle holds by uniqueness, including on nonreduced @{term:def:base-scheme/bases}. Effective fppf descent for the [complete]{.other-sense} tuple @{term:def:codomain-of-a-map/target} (@thm:all-isomorphism-target(3)) therefore gives a tuple over $Y$. The [comparison]{.other-sense} over any parameter @{term:def:base-scheme/base-change} is the same [canonical]{.other-sense} one. This replaces the earlier independent analytic algebraization route with the stronger intrinsic algebraic theorem; the finite étale marking is needed only to state the analytic [comparison]{.other-sense}, not to construct or descend the algebraic presentation.

:::

::: {.theorem #thm:unmarked-essential-image-and-two-fibres title="The essential image and 2-fibres under descent"}

Let $B$ be a @{term:def:scheme-as-lrs/scheme} of finite type over $\CC$, let $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ with $h=q^*h_S$ whose @{term:def:base-scheme/geometric-fibres} have @{term:def:period-map/period} in $O$, let $B'\to B$ be a finite étale cover trivializing the @{term:def:lattice/lattice} local system with marked @{term:def:period-map/periods} in $O$, and let $F:\mathfrak R_2\to\mathcal K_2$ forget the second @{term:def:endomorphism-monoid/involution} and the contraction. Then:

1. The @{term:def:replete-subcategory/essential-image}. $Y$ lies in the @{term:def:replete-subcategory/essential-image} of $F$: the algebraic tuple $\xi$ of @prop:marked-tuple-algebraizes descends from $B'$ to $B$ and satisfies @def:resolved-coble-cover-tuple with underlying object $Y$. The full 2-fibre need not be a singleton, and @thm:presentation-fails-on-complex-points gives at least two nonisomorphic enhancements of one such $Y$, so it need not be connected either.
2. The 2-fibre and @{term:def:base-scheme/base-change}. Since $\mathfrak R_2$ is an fppf stack by @def:resolved-coble-cover-tuple, restriction along $B'\to B$ identifies $F^{-1}(Y)$ with the groupoid of pairs $(\xi',\varphi)$ where $\xi'$ is an object of $F^{-1}(Y_{B'})$ and $\varphi:\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ is a descent datum whose underlying @{term:def:isomorphism-of-objects/isomorphism} is the [canonical]{.other-sense} one on $Y_{B'\times_BB'}$ and which satisfies the cocycle on $B'\times_BB'\times_BB'$. Objects, arrows and Isom sheaves are formed by [pullback]{.other-sense} and equalizer, so $F^{-1}(Y_1)=F^{-1}(Y)\times_{B}B_1$ for every $B_1\to B$ and the computation @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}. The set of @{term:def:isomorphism-of-objects/isomorphism} classes of objects of $F^{-1}(Y)$ is the set of @{term:def:isomorphism-of-objects/isomorphism} classes of such $\varphi$-fixed lifts; the arrows are all @{term:def:isomorphism-of-objects/isomorphisms} of lifts, since they lie over $\mathrm{id}_Y$.
3. *Automorphism and Isom sheaves.* Write $p:B'\to B$, $r:B''=B'\times_BB'\to B$ and $p_1,p_2:B''\to B'$ for the two projections, and let $\varphi_i:p_1^*\xi'_i\to p_2^*\xi'_i$ be the descent data of two lifts. Then $p_*\underline{\mathrm{Isom}}_{B'}(\xi'_1,\xi'_2)\rightrightarrows r_*\underline{\mathrm{Isom}}_{B''}(p_1^*\xi'_1,p_2^*\xi'_2)$, with the two maps $\alpha\mapsto p_2^*\alpha\circ\varphi_1$ and $\alpha\mapsto\varphi_2\circ p_1^*\alpha$, and $\underline{\mathrm{Isom}}(\xi_1,\xi_2)$ is their equalizer; it is a sheaf on $B$, empty or a torsor under $\underline{\mathrm{Aut}}(\xi_1)$. For one object, $\underline{\mathrm{Aut}}(\xi)$ is the equalizer of the same two maps in the case $\xi_1=\xi_2=\xi'$, $\varphi_1=\varphi_2=\varphi$, and it is $\underline{\mathrm{Aut}}_{F^{-1}(Y)}(\xi)$. Conjugation by $\varphi$ compares the two @{term:def:pullback-square/pullbacks} of an automorphism over $B'$; it is not an endomorphism of $\underline{\mathrm{Aut}}(\xi')$ over $B'$, and it is not what the equalizer is formed of. The map $\underline{\mathrm{Aut}}(\xi)\to\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ is @{term:def:injective-map/injective}, with @{term:def:codomain-of-a-map/image} the centralizer of the retained @{term:def:endomorphism-monoid/involution} in the underlying automorphism sheaf. @thm:larger-fppf-comparison gives this condition on every @{term:def:base-scheme/base} and for every enhancement. For a presented one-node enhancement its @{term:def:base-scheme/fibre} at a point $b$ has @{term:def:index} $\abs{T(Y_b)}$ among presented enhancements; this is not a count or @{term:def:index} of the full enhancement set. The full 2-fibre retains its groupoid and inertia, including components other than the presented one.
4. Fibrewise @{term:def:isomorphism-of-objects/isomorphisms} without a section. The complex-point computation of @prop:enriched-forgetful-two-fibres(2) gives the @{term:def:fiber-over-point/fibre} groupoid and the $\abs{T(Y_b)}$-index only for the presented component, whereas (2) requires object sections and descent of the full data. Over $S=\Spec\CC[u,u^{-1}]$, with $f$ a generic invariant branch section, the deck-marked covers $z^2=f$ and $z^2=uf$ are not isomorphic: an @{term:def:isomorphism-of-objects/isomorphism} would require a unit whose square is $u$, and the units are $au^m$. They become isomorphic at every geometric point, where $u$ is a square. In addition, @thm:presentation-fails-on-complex-points gives nonisomorphic enhancements on one object whose second-involution quotients have @{term:def:canonical-bundle/canonical} squares $0$ and $8$, so the broader @{term:def:base-scheme/fibre} is not necessarily connected. Nonemptiness at geometric points, or connectivity of the presented component alone, is weaker than a global section or a classification of every enhancement.
5. The descent data retain $j,c,h_S$, both equivariances and the fixed divisor. The [complete]{.other-sense} enhancement classification, @{term:def:group-orbit/stabilizers} and larger fppf [comparison]{.other-sense} are @thm:larger-fppf-comparison. The excluded-wall models and off-locus enhancement theory remain separate questions.
:::

::: {.proof}
*1.* By @prop:marked-tuple-algebraizes, the finite étale marking cover and marked @{term:def:period-map/periods} in $O$ give an algebraic tuple over $B'$ satisfying the four clauses, with [comparison]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms} satisfying the cocycle. It descends to an object of $\mathfrak R_2(B)$ whose @{term:def:codomain-of-a-map/image} under $F$ is $Y$.

*2.* Restriction of an object of $\mathfrak R_2(B)$ to $B'$ gives an object of $F^{-1}(Y_{B'})$ with a descent datum whose underlying @{term:def:isomorphism-of-objects/isomorphism} is that of $Y$, so there is a functor to the stated groupoid. In the other direction an object of the groupoid has, by effectivity of fppf descent for the stack $\mathfrak R_2$, a descended object of $\mathfrak R_2(B)$, and its @{term:def:codomain-of-a-map/image} under $F$ is the descent of $Y_{B'}$ with the [canonical]{.other-sense} datum, that is $Y$; the two functors are inverse because descent is. Arrows correspond because an arrow of the groupoid covers the identity of $Y_{B'}$ on the underlying objects, hence descends to an arrow over $\mathrm{id}_Y$, and conversely. @{term:def:base-scheme/initial-base-change} is the commutativity of @{term:def:pullback-square} with the @{term:def:base-scheme/fibre-product} $B'\times_BB'$ and with equalizers.

*3.* An arrow $\xi_1\to\xi_2$ over $B$ is an arrow $\alpha:\xi'_1\to\xi'_2$ over $B'$ whose two @{term:def:pullback-square/pullbacks} $p_1^*\alpha,p_2^*\alpha$ are carried to each other by the descent data, that is $p_2^*\alpha\circ\varphi_1=\varphi_2\circ p_1^*\alpha$; the two sides are sections of $r_*\underline{\mathrm{Isom}}_{B''}(p_1^*\xi'_1,p_2^*\xi'_2)$ over the same @{term:def:base-scheme/base}, so the condition is exactly the equalizer displayed in the statement, and it is a sheaf because it is an equalizer of sheaves on $B$. For one object the same condition on $\alpha$ and its @{term:def:pullback-square/pullbacks} is what it means for the automorphism to descend, and the automorphisms so obtained are a sheaf of @{term:def:group/groups}. A nonempty sheaf of torsors under a sheaf of @{term:def:group/groups} is a torsor, the action being simply transitive after any trivialization. Injectivity of $\underline{\mathrm{Aut}}(\xi)\to\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ holds because an automorphism of the tuple is an automorphism of $Y$ carrying $j$, $c$ and $h_S$ to themselves, so it is determined by its @{term:def:codomain-of-a-map/image}; the @{term:def:base-scheme/fibre} description and the @{term:def:index} are @prop:enriched-two-fibres-over-a-base(1). An equalizer of two subsheaves of an arbitrary sheaf of @{term:def:group/groups} on a general @{term:def:base-scheme/base} need not be locally constant, so a global @{term:def:index} formula does not follow. The count is only the presented subset's, not the full @{term:def:base-scheme/fibre}'s @{term:def:index} or @{term:def:group-orbit/stabilizer} set.


*4.* An @{term:def:isomorphism-of-objects/isomorphism} of the two covers over $S$ covering $\mathrm{id}_S$ is an @{term:def:isomorphism-of-objects/isomorphism} of the algebras $\OO[z]/(z^2-uf)\to\OO[z]/(z^2-f)$ over $\OO=\CC[u,u^{-1}]$: it sends $z$ to $a+bz$ and must carry the relation $z^2=uf$ of the [source]{.other-sense} to the relation $z^2=f$ of the @{term:def:codomain-of-a-map/target}, so $a^2+b^2f=uf$ and $2ab=0$; $b=0$ gives $a^2=uf$ and $a=0$ gives $b^2=u$, and neither is possible, the first because $f$ is not of the form $a^2u^{-1}$ for a unit $a$ and the second because the units of $\CC[u,u^{-1}]$ are the $au^m$ with $m\in\ZZ$ and $u$ has [odd]{.other-sense} [exponent]{.other-sense}. Over any @{term:def:algebraically-closed-field} containing the residue field at a geometric point, $u$ is a square, so the two become isomorphic there. This is an Isom sheaf empty over $S$ and nonempty at every geometric point of $S$.

:::

## The singular-pair moduli problem {#sec-singular-moduli}

::: {.definition #def:coble-contracted-polarized-family title="Contracted Coble surfaces with an ample relative class" defines="$\mathcal V_2$; v-2-one|$\mathcal V_2^{\mathrm{one}}$"}

Over locally Noetherian @{term:def:calculus-integrable/complex-schemes}, let @{term:def:coble-contracted-polarized-family} be the fppf stackification of the following groupoid. An object over $B$ is $(g:Z\to B,a^\sharp)$, where $g$ is @{term:def:flat-morphism/flat} and @{term:def:projective-variety/projective} with normal rational @{term:def:base-scheme/geometric-fibres}. Each @{term:def:base-scheme/fibre} has exactly one singularity of type $\frac14(1,1)$, may have additional Du Val singularities, and is smooth elsewhere. Require the relative reflexive [canonical]{.other-sense} powers to be @{term:def:flat-morphism/flat} over $B$ and to commute with arbitrary @{term:def:base-scheme/base-change}, require $\omega_{Z/B}^{[2]}$ to be [invertible]{.other-sense}, and require $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ for every geometric $b$. The datum
$$
a^\sharp\in\operatorname{Pic}_{Z/B}(B)
$$
is @{term:def:ample-line-bundle/relatively-ample}, in the sense of @def:coble-ample-family, and has square two on every @{term:def:base-scheme/geometric-fibre}. Arrows are Cartesian @{term:def:isomorphism-of-objects/isomorphisms} preserving the relative Picard class; @{term:def:pullback-of-divisor/pullback} is @{term:def:base-scheme/base-change}.

The subfunctor $\mathcal V_2^{\mathrm{one}}$ permits no additional Du Val singularities. Neither functor retains an @{term:def:endomorphism-monoid/involution}, a fixed-locus divisor, a [canonical]{.other-sense} cover, a simultaneous resolution, a marking, a line-bundle representative, or a trivialization of $\omega^{[2]}$.
:::

::: {.definition #def:singular-coble-pair-tuple title="Polarized log Enriques pairs with an involution" defines="$\mathfrak S_2$"}
Consider the groupoid over $B$ whose objects are $(g:V^\sharp\to B,h^\sharp,\tau,R^\sharp)$ with the following properties.

1. The polarized family $(g,h^\sharp)$ is an object of $\mathcal V_2^{\mathrm{one}}$ of @def:coble-contracted-polarized-family.
2. In particular $h^\sharp$ is a @{term:def:ample-line-bundle/relatively-ample} relative Picard section of square two. It need not have a chosen representative on the total space.
3. The element $\tau\in\operatorname{Aut}_B(V^\sharp)$ is an @{term:def:endomorphism-monoid/involution} preserving $h^\sharp$. Its divisorial fixed locus $R^\sharp$ is a relative effective $\mathbb Q$-Cartier divisor, @{term:def:flat-morphism/flat} over $B$, @{term:def:ample-line-bundle/relatively-ample}, with $(R_b^\sharp)^2=8$.
4. For a fixed sufficiently small rational $\epsilon>0$, the pair $(V^\sharp,\epsilon R^\sharp)$ is a family of KSBA @{term:def:ksba-compactification/stable-pairs}: the @{term:def:base-scheme/geometric-fibres} are klt and $K_{V^\sharp/B}+\epsilon R^\sharp$ is @{term:def:ample-line-bundle/relatively-ample}, with the reflexive log-canonical powers satisfying the Kollár base-change condition.

Arrows are Cartesian @{term:def:isomorphism-of-objects/isomorphisms} preserving the class, @{term:def:endomorphism-monoid/involution} and divisor. Let @{term:def:singular-coble-pair-tuple} denote the fppf stackification. A global [canonical]{.other-sense} cover, its deck automorphism, a simultaneous resolution, a marking and a trivialization of $\omega^{[2]}$ are not part of this datum.

Forgetting $\tau$ and $R^\sharp$ defines $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$. Its @{term:def:codomain-of-a-map/image} and @{term:def:base-scheme/fibres} are part of @prob:cover-singular-equivalence; their existence and recovery from the bare polarized surface are part of that problem.
:::

::: {.definition #def:coble-resolution-correspondence title="The smooth and contracted polarization correspondence" defines="$\mathfrak{Res}_2$"}

Let @{term:def:coble-resolution-correspondence} be the fppf stackification of the groupoid whose objects over $B$ are $(S,h)\in\mathcal C_2(B)$, $(Z,a^\sharp)\in\mathcal V_2(B)$, and a @{term:def:projective-variety/projective} $B$-morphism $\mu:S\to Z$ whose @{term:def:base-scheme/geometric-fibres} are @{term:def:minimal-resolution-of-surface-singularity/minimal-resolutions} and for which $h=\mu^*a^\sharp$ in $\operatorname{Pic}_{S/B}(B)$. Arrows are pairs of @{term:def:isomorphism-of-objects/isomorphisms} preserving both relative classes and commuting with $\mu$; @{term:def:pullback-square} is Cartesian @{term:def:base-scheme/base-change}. Forgetting one side gives
$$
\mathcal C_2\longleftarrow\mathfrak{Res}_2\longrightarrow\mathcal V_2.
$$
Here $\mu$ contracts the entire noncrepant anti-bicanonical boundary; any other contracted configurations are crepant ADE configurations, retained separately by @thm:coble-log-enriques-resolution. The global relation $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ remains essential [even]{.other-sense} after the local singularity types are imposed.
:::

@thm:coble-relative-degree-two-contraction proves that the projection to $\mathcal C_2$ is an @{term:def:equivalence-of-objects} and that the projection to $\mathcal V_2$ is an @{term:def:equivalence-of-objects} on geometric-point groupoids. The relative simultaneous-resolution question for the latter remains @qst:coble-relative-degree-two-polarization and @prob:cover-singular-equivalence.

::: {.theorem #thm:coble-relative-degree-two-contraction title="The degree-two contraction and the resolution correspondence"}
Over locally Noetherian @{term:def:calculus-integrable/complex-schemes} the left projection
$$
\mathfrak{Res}_2\longrightarrow\mathcal C_2
$$
of @def:coble-resolution-correspondence is an @{term:def:equivalence-of-objects}, compatible with arbitrary @{term:def:base-scheme/base-change} and @{term:def:isomorphism-of-objects/isomorphism} sheaves. The contraction is
$$
S\longrightarrow Z=\operatorname{Proj}_B\bigoplus_{m\ge0}f_*L_h^m,
$$
using the representative of @thm:coble-branch-normalized-picard; its descended $\OO_Z(1)$ is a @{term:def:ample-line-bundle/relatively-ample} line of square two, with @{term:def:pullback-of-divisor/pullback} $L_h$. It contracts the entire branch and exactly the additional $h$-null ADE configurations. The @{term:def:codomain-of-a-map/target} satisfies the relative reflexive-canonical-power conditions of $\mathcal V_2$.

The right projection $\mathfrak{Res}_2\to\mathcal V_2$ is an @{term:def:equivalence-of-objects} on groupoids over @{term:def:algebraically-closed-field/algebraically-closed} complex fields. Over general @{term:def:base-scheme/bases} its @{term:def:replete-subcategory/essential-image} is the polarized families admitting the specified simultaneous @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}, and its @{term:def:base-scheme/fibres} retain that resolution data.
:::

::: {.proof}

**1. Relative section ring and descent of the degree-one line.** Use the branch-normalized representative of @thm:coble-branch-normalized-picard; the following construction and verification may be made fppf locally on the locally Noetherian complex @{term:def:base-scheme/base} $B$, with a smooth @{term:not:coble-ten-point-blowup/k3-double-cover} $p:X\to S$. Write $f:S\to B$. The @{term:def:base-scheme/geometric-fibres} of $S$ are rational, and $p_b^*L_b$ is @{term:def:nef-cone/nef} and big on the smooth K3. Kawamata–Viehweg vanishing for $m p_b^*L_b$, $m>0$, and the trace summand $\mathcal O_{S_b}\subset (p_b)_*\mathcal O_{X_b}$ give $H^i(S_b,L_b^m)=0$ for $i>0$; rationality gives the same for $m=0$. Thus $f_*L^m$ is @{term:def:finite-locally-free-module/locally-free} and @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, including nonreduced @{term:def:base-scheme/bases}, by @{term:def:polarization/perfect} cohomology and @{term:def:base-scheme/base-change} ([@stacks-0D4E, Lemma 36.32.4], together with the derived @{term:def:base-scheme/fibre} test for the vanishing of the positive cohomology). Riemann–Roch gives its @{term:def:rank-of-free-module/rank} $1+m^2$.

On a @{term:def:base-scheme/geometric-fibre} the pair $(S_b,C_b/2)$ is klt (smooth surface and smooth boundary of coefficient $1/2$), and $K_{S_b}+C_b/2\sim_{\mathbb Q}0$. Since $L_b$ is @{term:def:nef-cone/nef} and big, the basepoint-free theorem applies to this pair: [@KM98, Theorem 3.3, p. 75] asserts generation for every sufficiently large integer. In particular choose consecutive $n,n+1>0$ generated on a given @{term:def:base-scheme/fibre}. By the preceding @{term:def:base-scheme/base-change}, Nakayama and properness (the @{term:def:codomain-of-a-map/image} of each @{term:def:relative-evaluation/evaluation} @{term:def:kernel-cokernel/cokernel}'s support is @{term:def:closed-subset/closed}), both powers are relatively generated near that @{term:def:base-point-linear-system/base-point}.

Set
$$
A=\bigoplus_{m\ge0}f_*L^m,\qquad Z=\operatorname{Proj}_B A,\qquad \mu:S\to Z.
$$
The algebra is locally [finitely generated]{.other-sense}: a generated power $L^n$ defines a proper @{term:def:cells/morphism} to a @{term:def:projective-morphism-of-schemes}, and the residue-class graded modules $\bigoplus_{k\ge0}f_*L^{kn+j}$ for $0\le j<n$ are finite over its polynomial coordinate algebra by the coherent direct [images]{.other-sense} of $L^j$ and Serre's theorem for @{term:def:projective-morphism-of-schemes}. The standard section-ring @{term:def:cells/morphism} is [@stacks-01NJ, §27.14]. Formation of Proj @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}; each degree-zero localization is a filtered @{term:def:limit/colimit} of @{term:def:flat-morphism/flat} graded pieces, so $Z\to B$ is @{term:def:flat-morphism/flat}. On each @{term:def:base-scheme/geometric-fibre} this is the normal birational Stein contraction: the ring of a semiample line is the section ring of the @{term:def:ample-line-bundle} line on its Stein @{term:def:codomain-of-a-map/target} by projection formula, and bigness gives birationality. Hence $\mu$ is surjective, also after @{term:def:base-scheme/base-change}.

The opens $D_+(s)$ for sections $s$ of @{term:def:degree-of-finite-morphism/degree} $n$ cover $Z$ by surjectivity and generation; the analogous degree-$n+1$ opens cover it as well. On their common refinements both $s$ and $t$ (of @{term:def:degree-of-polynomial/degree} $n+1$) are [invertible]{.other-sense} homogeneous elements, so $t/s$ is a unit of @{term:def:degree-of-polynomial/degree} one in the graded localization. Consequently $\mathcal O_Z(1)$ is an @{term:def:finite-locally-free-module/invertible-sheaf}, and the natural [comparison]{.other-sense} identifies $\mu^*\mathcal O_Z(1)\simeq L$, not just a power thereof. A sufficiently divisible positive power is @{term:def:ample-line-bundle/relatively-ample} by Proj, so the line itself is @{term:def:ample-line-bundle/relatively-ample}. Its square on every @{term:def:base-scheme/fibre} is two.

Moreover $\mu_*\mathcal O_S=\mathcal O_Z$ universally: on each standard open this is precisely the localization identity of [@stacks-01PW, Lemma 28.18.2], applied to the section ring after the specified @{term:def:base-scheme/base-change}. It follows by projection formula that [pullback]{.other-sense} of line bundles from $Z$ is @{term:def:faithful-functor/fully-faithful}. Twisting $L$ by a line from $B$ [twists]{.other-sense} each graded piece by its corresponding power, leaves Proj unchanged canonically, and [twists]{.other-sense} $\mathcal O_Z(1)$ by that [base]{.other-sense} line. Thus the construction is intrinsic to the relative Picard section. On the one-boundary @{term:def:codomain-of-a-map/source} the representative exists canonically by @thm:coble-branch-normalized-picard. The two $\mathbb G_m$-gerbes of actual representatives of $h$ and $a^\sharp$ are equivalent: locally the constructed line is a preimage and any two representatives differ fppf locally by @{term:def:base-scheme/base} @{term:def:pullback-of-divisor/pullbacks}, while the Hom [comparison]{.other-sense} follows from universal $\mu_*\mathcal O_S=\mathcal O_Z$. In particular the obstruction to a global line-bundle representative is exactly the same on the two sides; both obstructions vanish on this @{term:def:codomain-of-a-map/image}, and contraction introduces no new Cartier-index or Brauer obstruction.

**2. [Exact]{.other-sense} exceptional configurations.** Fix a @{term:def:base-scheme/geometric-fibre} and an @{term:def:irreducible-closed-subset/irreducible} null curve $D\ne C$. The Hodge [index]{.other-sense} theorem gives $D^2<0$. As $K_S=-C/2$ numerically, $K_SD\le0$, and @{term:not:divisor-adjunction/adjunction} forces either $D^2=-2,\ K_SD=0$, or $D^2=-1,\ K_SD=-1$, with $D$ smooth rational in either case. The latter is impossible: $(D-K_S)^2=0$, $h(D-K_S)=0$ and $K_S^2=-1$, so Hodge [index]{.other-sense} forces $D-K_S=0$ numerically, contradicting the negative @{term:def:ample-line-bundle} pairing of $K_S$. All the other null curves are thus disjoint from $C$ and are $(-2)$-curves. The negative-definite exceptional matrix (for the birational surface contraction) makes their connected configurations ADE: two vertices cannot intersect twice, and the graph has positive-definite simply-laced @{term:def:cartan-matrix}. The lone boundary $C$ has square $-4$, so its contraction is $1/4(1,1)$; the additional trees contract to rational double points. These conclusions follow from the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} classification, or from the K3 cover construction below. No $(-1)$-curve is contracted, hence $\mu_b$ is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}. Thus the contraction lies in $\mathcal V_2$.

3. The relative canonical-power condition, including at moving ADE @{term:not:coxeter-polytope-faces/walls}. Locally take the actual smooth double cover $p:X\to S$. Repeat the section-ring construction with $p^*L$, using K3 vanishing in positive @{term:def:degree-line-bundle-curve/degrees} (and universal $H^0(\mathcal O_X)=\mathcal O_B$ in @{term:def:degree-line-bundle-curve/degree} zero). The resulting @{term:def:flat-morphism/flat} @{term:def:projective-variety/projective} $W\to B$ has normal K3 @{term:def:base-scheme/fibres} with only rational double points: the null curves upstairs are the ramification $(-2)$-curve and two disjoint copies of each downstairs ADE tree, because the cover is étale along those trees and an étale double cover of a tree of @{term:def:projective-morphism-of-schemes/projective} lines is [split]{.other-sense}. Its @{term:def:base-scheme/fibre} contractions are crepant. The degree-one descent argument applies here too, using BPF for the smooth K3. The invariant section ring is exactly $A$ by projection formula and the degree-two Reynolds projector. The finite graded invariant-ring quotient therefore gives $q:W\to Z$, commuting with arbitrary @{term:def:base-scheme/base-change}. For instance on invariant principal Proj charts the map is the finite affine invariant-ring quotient, and such charts cover by taking products of translates of nonvanishing sections (after a common [degree]{.other-sense} and choosing a section nonzero at each point of the finite @{term:def:group-orbit/orbit}).

$W/B$ is Gorenstein, $Z/B$ is Cohen–Macaulay (all @{term:def:base-scheme/geometric-fibres} have the indicated singularities); use relative duality, [@stacks-0C0Z, Lemma 48.23.3; @stacks-0C08, Lemma 48.25.10]. The [invertible]{.other-sense} relative dualizing sheaf of $W/B$ is $w^*\lambda$, where $w:W\to B$ and $\lambda=w_*\omega_{W/B}$ is a line: each @{term:def:base-scheme/fibre} has trivial dualizing line and $H^1(\omega)=0$, so cohomology and @{term:def:base-scheme/base-change} plus fibrewise @{term:def:relative-evaluation/evaluation} give this assertion [even]{.other-sense} on @{term:def:nilpotency-index/nilpotents}. Deck acts on $\lambda$ by $-1$ (on the dense smooth cover it negates the two-form); the identity holds over nonreduced @{term:def:base-scheme/bases} since an @{term:def:endomorphism-monoid/involution} on a line is a unit squaring to one and 2 is [invertible]{.other-sense}.

Write $q_*\mathcal O_W=\mathcal O_Z\oplus M$, the positive and negative summands. Both summands are $B$-flat and commute with @{term:def:base-scheme/base-change}. Put $j:U\hookrightarrow Z$ for the relative smooth locus. Over $U$ the cover is an étale double torsor and $\restrictionof{M}{U}$ is its order-two associated line. The [canonical]{.other-sense} descent of the negative two-form gives $\omega_{U/B}\simeq \restrictionof{M}{U}\otimes g^*\lambda$. Both sides extend uniquely across the relative finite singular set. In detail, $M$ has depth two on the @{term:def:base-scheme/geometric-fibres} at the omitted points: a local system of parameters on the downstairs normal surface is also a system of parameters in the finite upstairs Cohen–Macaulay semilocal algebra; it is a [regular]{.other-sense} sequence there and hence on the direct summands. The relative dualizing module is also fibrewise [maximal]{.other-sense} Cohen–Macaulay. For a base-flat module, the depth formula [@stacks-0338, Lemma 10.163.1] gives depth at least two on the total space at these points, also after each locally Noetherian @{term:def:base-scheme/base-change}. The depth-two Hartogs criterion identifies each module with the pushforward of its restriction to $U$. The same applies to $\mathcal O_Z$. Therefore double @{term:def:dualizable-object/duals} of tensor powers are the unique extensions of the corresponding line powers on $U$: indeed $\mathcal O_Z=j_*\mathcal O_U$ implies by Hom @{term:def:adjunction} that double @{term:def:dualizable-object/duals} of any sheaf locally [invertible]{.other-sense} on $U$ are $j_*$ of that line. We obtain
$$
\omega_{Z/B}^{[m]}\ \simeq\
g^*\lambda^{\otimes m}\otimes
\begin{cases}\mathcal O_Z&m\text{ even},\\ M&m\text{ odd}.\end{cases}
$$
This proves flatness and the required base-change identities for all the reflexive powers. In particular $\omega_{Z/B}^{[2]}\simeq g^*\lambda^2$ is [invertible]{.other-sense} and its geometric restrictions are trivial. The local @{term:def:index-of-log-del-pezzo-surface/index} at the singularity of type $1/4(1,1)$ is exactly two. Since these properties are local in the fppf topology, the verification is independent of the chosen cover and line representative.

4. Uniqueness on families and the @{term:def:codomain-of-a-map/image} on geometric objects. For any object of the stipulated $\mathfrak{Res}_2$ above $(S,h)$, write its @{term:def:cells/morphism} as $\nu:S\to Z'$. The @{term:def:base-scheme/fibre} @{term:def:cells/morphisms} are @{term:def:minimal-resolution-of-surface-singularity/minimal-resolutions} of quotient (hence rational) singularities, so $R\nu_{b*}\mathcal O_{S_b}=\mathcal O_{Z'_b}$. This gives the same assertion relatively and after @{term:def:base-scheme/base-change}: both families are @{term:def:flat-morphism/flat} over $B$, so the derived @{term:def:base-scheme/base-change} to a @{term:def:base-scheme/fibre} for this square is Tor-independent (or compute with a finite affine Čech complex on the @{term:def:codomain-of-a-map/inverse-image} of an affine in $Z'$, with terms @{term:def:flat-morphism/flat} over $B$). The @{term:def:closed-cone/cone} of the unit is bounded coherent by properness; derived Nakayama on its highest nonzero cohomology shows it vanishes. The same proof applies after @{term:def:base-scheme/base-change}. Choose local representatives of the classes with $L=\nu^*L'$, absorbing a @{term:def:base-scheme/base} [twist]{.other-sense} if necessary. Projection formula identifies their section rings, and relative ampleness recovers $Z'$ as the Proj of its full section ring. This identifies $\nu$ uniquely with the constructed contraction, functorially on @{term:def:isomorphism-of-objects/isomorphism} sheaves. Thus the left projection $\mathfrak{Res}_2\to\mathcal C_2$ is an @{term:def:equivalence-of-objects}, including on automorphisms.

Conversely over an @{term:def:algebraically-closed-field/algebraically-closed} complex field, every object of $\mathcal V_2$ has a unique @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}. The singularity of type $1/4(1,1)$ contributes the unique exceptional $(-4)$-curve $C$; the ADE part is crepant. @{term:not:divisor-adjunction/initial-adjunction} gives @{term:def:discrepancy} $-1/2$ at $C$, and the imposed global second-canonical triviality gives $2K_S+C\sim0$. Negativity and reducedness give $\lvert -2K_S\rvert=\{C\}$ and $\lvert -K_S\rvert=\varnothing$, as in @thm:coble-log-enriques-resolution. The resolution is rational. The @{term:def:pullback-of-divisor/pullback} of its @{term:def:ample-line-bundle} line is @{term:def:nef-cone/nef}, square two, and perpendicular to $K_S$. Uniqueness of @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} lifts every geometric @{term:def:isomorphism-of-objects/isomorphism}, so the right projection is an @{term:def:equivalence-of-objects} on geometric-point groupoids, with the same statement on the sole-null-curve locus for $\mathcal V_2^{\rm one}$.

:::

::: {.problem #prob:cover-singular-equivalence title="The resolved-cover and contracted-pair comparison in families"}

Research: [research#797](https://github.com/dzackgarza/research/issues/797), [research#666](https://github.com/dzackgarza/research/issues/666).

Construct the contraction-and-quotient map on the locus of $\mathfrak R_2$ whose quotient has the properties of $\mathfrak S_2$. Determine its @{term:def:replete-subcategory/essential-image}, prove the required relative contraction and canonical-cover statements, and identify the inverse construction with its precise gerbe and simultaneous-resolution data. In particular, determine whether deck rigidification of this locus is equivalent to $\mathfrak S_2$, or what additional data and locus restrictions are necessary. The [comparison]{.other-sense} must respect arbitrary @{term:def:base-scheme/base-change} and @{term:def:isomorphism-of-objects/isomorphism} sheaves, including @{term:def:group-orbit/stabilizers}.

Then compare these functors with $\mathcal C_2$ and $\mathcal K_2$: characterize exactly when the auxiliary @{term:def:endomorphism-monoid/involution} and contraction exist, and determine their forgetting maps. A raw @{term:def:equivalence-of-objects} that forgets the cover's deck subgroup cannot be @{term:def:faithful-functor/fully-faithful}, since that nontrivial automorphism maps to the identity; @prop:coble-cover-root-gerbe gives the corresponding rigidification for the smooth branch-pair problem.

For the bare @{term:def:codomain-of-a-map/target}, use the relative contraction and Cartier descent of @thm:coble-relative-degree-two-contraction. Determine the @{term:def:replete-subcategory/essential-image} and @{term:def:base-scheme/fibres} of $\mathfrak{Res}_2\to\mathcal V_2$ over arbitrary @{term:def:base-scheme/bases}: characterize simultaneous resolutions, the necessary @{term:def:base-scheme/base-changes} and Weyl data, and their @{term:def:isomorphism-of-objects/isomorphism} sheaves. Determine separately the @{term:def:codomain-of-a-map/image} and @{term:def:base-scheme/fibres} of $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$: when do the auxiliary @{term:def:endomorphism-monoid/involution} and fixed divisor exist, and when can they be recovered from $(Z,a^\sharp)$? Compare the one-node locus with the wider $\mathcal V_2$ admitting additional Du Val points, and determine their geometric @{term:def:period-map/period} @{term:def:codomain-of-a-map/images}.
:::

## Arithmetic groups and universal monodromy {#sec-four-groups}

Fix an embedded root $\alpha\in T_{\mathrm{En}}$ and put $T_{\Co}=\alpha^\perp$.

::: {.definition #def:unpolarized-centralizer-image title="The image of the unpolarized centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co}^{\mathrm{dir}}$"}
Dropping the degree-$4$ @{term:def:numerical-polarization/polarization} and the del Pezzo @{term:def:endomorphism-monoid/involution} from the [labeled]{.other-sense} datum gives the @{term:def:codomain-of-a-map/image} @{term:def:unpolarized-centralizer-image} defined by

$$
\Gamma_{\Co}^{\mathrm{dir}}
 :=\im\qty{
 Z_{O(L_{K3})}(I_{\Co})_{\alpha,\mcc}
 \too O(T_{\Co})
 }\cap O^+(T_{\Co}).
$$

The chamber in this displayed @{term:def:group/group} belongs to a specified marked member. The universal @{term:def:group/group} $\Gamma_\Co$ is the monodromy of the anti-invariant integral VHS on the universal K3 family over the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. That theorem realizes the full ambient restriction @{term:def:codomain-of-a-map/image} by @{term:def:path-connectedness/paths} of marked families.

The labelled plane-presentation @{term:def:group/group} $\Gamma_\Co(B)$ is defined in @def:coble-family-unpolarized(3) and lies in $\widetilde\Orth^+(T_\Co)$; its specified integral lift has the central-sign question @qst:gamma-co-sign-is-realised. The integral anti-invariant VHS does not descend to the surface stack (@prop:coble-cover-vhs-rigidification).
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

The @{term:def:group-orbit/stabilizer} of the root line induces the @{term:def:group/group} @{term:def:heegner-stabilizer-image} on the perpendicular @{term:def:lattice/lattice}.
$$
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\qty{
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O(T_{\Co})
  }\cap O^+(T_{\Co}).
$$
:::

This @{term:def:codomain-of-a-map/image} is the natural @{term:def:group/group} of a fixed normalized Heegner component once the Enriques construction has been fixed.

::: {.definition #def:labeled-centralizer-image title="The image of the labeled centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{dir}}$"}

The @{term:def:group/group} @{term:def:labeled-centralizer-image} is the restriction @{term:def:codomain-of-a-map/image} preserving the labels and the chosen @{term:def:hsd-period-domain/period} component.
$$
\Gamma_{\Co,2}^{\mathrm{dir}}
 :=\im\qty{
 Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha,\mcc}
 \too O(T_{\Co})
 }\cap O^+(T_{\Co}).
$$
:::

::: {.remark #rmk:labeled-centralizer-chamber title="The chamber in the datum of the labeled centralizer"}

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard @{term:def:lattice/lattice} is the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ @{term:def:group-orbit/preserves} it and the @{term:def:group/group} above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard @{term:def:lattice/lattice} is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's @{term:def:period-map/period}, which preserve its chamber at every member (@lem:chamber-preserved-on-period). Thus this @{term:def:group/group} depends on the member, and @thm:chamber-subscript-image proves that it changes the full @{term:def:codomain-of-a-map/image} at $b_\star$: the restriction @{term:def:codomain-of-a-map/image} is the Heegner @{term:def:group/group} intersected with the @{term:def:group-orbit/stabilizer} of $\Pic(\widehat X_b)\cap T_\Co$.
:::

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; gamma-co-2-geom|$\Gamma_{\Co,2}^{\mathrm{geom}}$; geometric monodromy groups"}
Let $\mathfrak R_2^{\mathrm{node}}$ be the full analytic substack of $\mathfrak R_2$ whose geometric objects are the one-node Horikawa cover tuples of @prop:one-node-family and @prop:tuple-of-the-construction, with the labelled conjugacy type of @thm:reflected-pair-integral-gluing and a chosen @{term:def:hsd-period-domain/period} component. Its arrows are all @{term:def:isomorphism-of-objects/isomorphisms} of those tuples, not only changes of plane coordinates. It retains the actual cover, both @{term:def:endomorphism-monoid/involutions}, the relative Picard class and the contraction.

Define @{term:def:geometric-monodromy/gamma-co-2-geom} to be the @{term:def:codomain-of-a-map/image} of the fundamental @{term:def:group/group} of this analytic stack on the universal anti-invariant integral local system $\mathbf T$. A [base]{.other-sense} object and marking identify the @{term:def:codomain-of-a-map/image} with a subgroup of $\Orth(T_\Co)$, determined up to conjugacy. This is universal monodromy for this specified auxiliary cover-tuple problem. It is distinct by definition from the @{term:def:codomain-of-a-map/image} of a particular parameter family, from a member's chamber @{term:def:group-orbit/stabilizer}, and from the universal @{term:def:codomain-of-a-map/image} on the intrinsic $\mathcal K_2$ before their [comparisons]{.other-sense} are proved.
:::

The local marked families and connectedness needed to compare choices of marked object are proved in @thm:B25.

Finally, the degree-$2$ marking gives an @{term:def:orthogonal-sum/orthogonal} decomposition $A_{T_{\mathrm{En}}} \cong A_{U(2)}\perp A_{E_8(2)}$, and hence the finite subgroup $P:=O(q_{U(2)})\cross O(q_{E_8(2)})$.

Using the [characteristic]{.other-sense} class $\eta/2$ to identify the remaining finite quadratic space with the Enriques discriminant space, discriminant gluing suggests the congruence subgroup

$$
\Gamma_{\Co,2}^{\mathrm{cong}}
 :=\rho_{T_{\Co}}^{-1}(P).
$$

::: {.problem #prob:group-identification title="Arithmetic comparisons and their geometric consequences"}

Research: [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666).

The universal @{term:def:codomain-of-a-map/image} of @def:geometric-monodromy, the chamber-preserving @{term:def:codomain-of-a-map/image} of @def:labeled-centralizer-image, the Heegner @{term:def:codomain-of-a-map/image} of @def:heegner-stabilizer-image and the preceding @{term:def:congruence-group/congruence-group} have different definitions. Their established [comparison]{.other-sense} on the one-node cover-tuple stack is
$$
\Gamma_{\Co,2}^{\mathrm{geom}}
 =\Gamma_{\mathrm{lab}}
 =\Gamma_{\Co,2}^{\mathrm{Hdg}}
 =\Gamma_{\Co,2}^{\mathrm{cong}}\cap\Orth^+(T_{\Co}),
$$
where $\Gamma_{\mathrm{lab}}$ is the four-label restriction @{term:def:codomain-of-a-map/image} of @thm:B25. The universal geometric equality is @thm:B25; the labelled embedding and discriminant-gluing equalities are @thm:reflected-pair-integral-gluing and @cor:gamma-hdg-is-congruence.

Write $\Gamma_{\Co,2}^{\mathrm{dir}}(b)$ for the chamber-preserving @{term:def:group/group} of @def:labeled-centralizer-image at a specified marked member $b$. It equals the Heegner @{term:def:group/group} when $\Pic(\widehat X_b)=S_{\Co,b}$ (@prop:direct-eq-heegner), but is strictly smaller at the member of @thm:chamber-subscript-image. The full @{term:def:congruence-group/congruence-group} also contains the component-reversing $s_\zeta$-coset.

Under the forgetful, contraction and quotient constructions of @prob:cover-singular-equivalence, determine the @{term:def:replete-subcategory/essential-images}, allowed marking changes and induced @{term:def:period-map/period-maps} for $\mathfrak R_2^{\mathrm{node}}$, $\mathcal K_2$, $\mathcal C_2$, $\mathcal V_2$ and $\mathfrak S_2$. Compare the universal integral local systems on the cover stacks, their @{term:def:projective-variety/projective} systems after deck rigidification, and the resulting stack and coarse @{term:def:period-map/period-maps}. Prove their compatibility with the Enriques restriction in @prob:comparison-theorem.

With $\alpha=\delta$ of @lem:coble-heegner-vector, the Heegner @{term:def:group/group} here is the positive restriction @{term:def:group/group} of @prop:gamma-co-in-heegner-group. Its discriminant @{term:def:codomain-of-a-map/image} and @{term:def:index} over $\widetilde\Orth^+(T_{\Co})$ are computed in @prop:gamma-cong-eq-heegner.
:::

## A lattice-theoretic stabilizer sequence {#sec-stabilizer-sequence}

Let $L_0=\bZ\alpha\oplus T_{\Co}$.

The @{term:def:lattice/lattice} $T_{\mathrm{En}}$ is an index-$2$ @{term:def:overlattice} of $L_0$, obtained by adjoining $(\alpha+\eta)/2$.
The gluing subgroup in $A_{\bZ\alpha}\oplus A_{T_{\Co}}$ is generated by

$$
\qty{\frac\alpha2,\frac\eta2}.
$$

The class $\eta/2$ is the @{term:def:characteristic-of-field/characteristic} element of the discriminant form of $T_{\Co}\cong I_{2,9}(2)$ and is fixed by every isometry.

::: {.lemma #lem:full-stabilizer title="full orthogonal stabilizer"}
Restriction gives an @{term:def:exact-pair}

$$
1\too\langle w_\alpha\rangle
\too
\Stab_{O^+(T_{\mathrm{En}})}(\bZ\alpha)
\too
O^+(T_{\Co})
\too1.
$$
:::

::: {.proof}

The @{term:def:exact-pair} is the one relating the two @{term:def:lattice-isometries/orthogonal-groups} through the index-$2$ @{term:def:overlattice}: $T_{\En}$ contains $\bZ\alpha\oplus T_{\Co}$ as an @{term:def:overlattice} of @{term:def:index} $2$, with $T_{\Co}=\alpha^{\perp}_{T_{\En}}$, so restriction of an isometry of $T_{\En}$ preserving $\bZ\alpha$ gives one of $T_{\Co}$.

*Surjectivity.*
An isometry $g\in O^+(T_{\Co})$ @{term:def:form-categories/preserves} the discriminant form $q_{T_{\Co}}$, since $A_{T_{\Co}}$ is computed from $T_{\Co}$ alone.
To extend it must also fix the gluing class $[\eta/2]$, and it does: by @prop:coble-discriminant-group the @{term:def:discriminant-rep/discriminant-representation} of $\Orth(T_{\Co})$ factors through the @{term:def:isomorphism-of-objects/isomorphism} $\Orth(A_{T_{\Co}}, q_{T_{\Co}})\iso\Orth(A^0, q_{T_{\Co}}|_{A^0})$, where $A^0$ is the index-$2$ subgroup carrying the classes of integral $q$-value, and injectivity of that restriction together with the orthogonality of the decomposition $A_{T_{\Co}} = \ZZ\overline{h}\perp A^0$ forces the @{term:def:codomain-of-a-map/image} of $\overline{h} = [\eta/2]$ to be $\overline{h}$ itself.
The classes of $q$-value $\tfrac12$ modulo $\ZZ$ form the coset $\overline{h} + A^0$, of order $2^{10}$, so the value of $q$ alone does not determine $\overline{h}$.
So $g$ @{term:def:group-orbit/preserves} the gluing subgroup $H$ of @thm:nikulin-gluing determined by the @{term:def:saturation/primitive} vector $\eta$, and hence extends to the @{term:def:overlattice}: by the gluing criterion, isometries of the two summands preserving $H$ glue to an isometry of the @{term:def:overlattice}.
The two choices of sign of the action on the line $\ZZ\alpha$ are the two extensions, and both lie in $O^+(T_{\En})$ because $\alpha$ is negative and the positive plane is untouched.

The @{term:def:kernel-cokernel}.
The @{term:def:kernel-cokernel} of the restriction is the subgroup of $\Stab_{O^+(T_{\En})}(\bZ\alpha)$ acting trivially on $\alpha^{\perp}$.
Such an isometry @{term:def:group-orbit/preserves} the line $\bZ\alpha$ and the whole of $T_{\Co}$, and acts trivially there; it therefore acts by a scalar on the rank-one complement $\bZ\alpha$, and being an isometry with $\alpha^2=-2$ the only scalars are $\pm1$.
The scalar $+1$ is the identity, and the scalar $-1$ is the @{term:def:reflection-in-a-vector/reflection} $w_\alpha$ in the root $\alpha$.
So the @{term:def:kernel-cokernel} is $\langle w_\alpha\rangle$, of order $2$.
:::

## Period domains {#sec-coble-period-domains}

Define $\bD_{\Co}:=\bD(T_{\Co})$.

The unpolarized Hodge quotient is naturally

$$
\mcf_{\Co}^{\mathrm{Hdg}}
 :=O^+(T_{\Co})\backslash\bD_{\Co}.
$$

For the fixed one-node cover-tuple stack of @thm:B25, write
$$
\Gamma_{\mathrm{lab}}=\Gamma^{\mathrm{lab}}_{\Co,2}
 :=\Gamma^{\mathrm{geom}}_{\Co,2}
 =\Gamma^{\mathrm{Hdg}}_{\Co,2}
 =\Gamma^{\mathrm{cong}}_{\Co,2}\cap O^+(T_\Co),
\qquad
F^{\mathrm{lab,arith}}_{\Co,2}:=\Gamma_{\mathrm{lab}}\backslash\bD_\Co.
$$
The chamber-preserving @{term:def:group/group} $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$ of @def:labeled-centralizer-image depends on a member and cannot serve as its global denominator.

The classical Coble @{term:def:period-map/period} theorem [@DK13, Proposition 3.2] and the degree-two cover-tuple @{term:def:codomain-of-a-map/image} concern specified open loci. The [comparisons]{.other-sense} with the intrinsic surface, added-structure, @{term:def:ample-line-bundle}, coarse and contracted moduli functors are @prob:cover-singular-equivalence and @prob:period-diagram.

## Period quotients {#sec-period-diagram}

The fixed embedded @{term:def:hsd-period-domain/period-domains} have inclusions

$$
\bD(T_{\Co})
 \subset\bD(T_{\mathrm{En}})
 \subset\bD(T_{\mathrm{dP}}).
$$

The desired quotient diagram is

\begin{tikzcd}[column sep=large,row sep=large]
\mcf_{\Co,2}
  \arrow[r]
  \arrow[d]
& \mcf_{\mathrm{En},2}
  \arrow[r]
  \arrow[d]
& \mcf_{(2,2,0)}
  \arrow[r]
& \mcf_4\\
\mcf_{\Co}
  \arrow[r]
& \mcf_{\mathrm{En}}.
\end{tikzcd}

To construct each arrow, one must prove that the relevant @{term:def:group/group} acts through a compatible subgroup of a common $O(L_{K3})$, and one must identify the @{term:def:codomain-of-a-map/image} @{term:def:group/group}.
The direct arrow to $\mcf_{(2,2,0)}$ must also be shown to factor through the Enriques Heegner component.

::: {.problem #prob:period-diagram title="Commuting period diagram"}

Research: [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666).

Construct the displayed quotient diagram from the common labelled embedding chain, and prove that the direct Coble construction factors through the normalized $(-2)$-Heegner divisor in $\mcf_{\mathrm{En},2}$.
:::
