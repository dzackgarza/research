# Degree-two quasi-polarized Coble families {#sec-coble-family-d2b}

::: {.lemma #lem:d2-degree-two-polarization title="The degree-$2$ Coble class and the polarization vector in the Enriques lattice"}

Let $S=\Bl_{p_1,\dots,p_{10}}\PP^2$ be a classical @{term:def:coble-surface}, $f\colon X\to S$ its @{term:not:coble-ten-point-blowup/k3-double-cover} with deck @{term:def:endomorphism-monoid/involution} $\iota'$, and $S_\Co\definedas f^*\Pic(S)\cong M$ and $K_S^{\perp}\cong E_{10}$ (@prop:canonical-perp-is-e10).

1. $f^*\colon\Pic(S)\to H^2(X)$ doubles the form, $f^*(x)\cdot f^*(y)=2\,x\cdot y$; its @{term:def:codomain-of-a-map/image} is $S_\Co$; and $f^*(K_S^{\perp})$ is the @{term:def:orthogonal-complement/orthogonal-complement} of $f^*K_S$ in $S_\Co$, of @{term:def:rank-of-free-module/rank} $10$, isometric to $U(2)\oplus E_8(2)$.
2. Let $h_\Co\in K_S^{\perp}$ be a degree-$2$ @{term:def:numerical-polarization} of @def:coble-polarization-classes, $h_\Co=F_1+F_2$ with $F_i^2=0$ and $F_1\cdot F_2=1$. Then $\tilde h\definedas f^*h_\Co$ has $\tilde h^2=4$, $\tilde h=f^*F_1+f^*F_2$ with $(f^*F_i)^2=0$ and $f^*F_1\cdot f^*F_2=2$, and $f^*$ identifies the sublattice $\generators{F_1,F_2}\cong U$ with $\generators{f^*F_1,f^*F_2}\cong U(2)$.
3. Consequently $\tilde h$ is the @{term:def:polarization-vector} $h=e+f$ of [@AEGS25, Def. 2.5], $e,f$ the @{term:def:based-module} of $U(2)$ with $e^2=f^2=0$ and $e\cdot f=2$: the degree-$2$ @{term:def:numerical-polarization} $h_\Co$ of the @{term:def:coble-surface} and the degree-$2$ @{term:def:polarization-vector} that [@AEGS25, Def. 2.5] fixes are the same vector of $S_\Co$, namely $f^*(h_\Co)$.
4. No automorphism $g$ of $X$ with $g\circ\iota'=\iota'\circ g$ has $H^2(X)^g=f^*(K_S^{\perp})$: the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\En$ is not the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of an effective @{term:def:endomorphism-monoid/involution} of $X$ commuting with $\iota'$, so the two degree-$2$ structures are compared through $f^*$ and not through a second @{term:def:endomorphism-monoid/involution} of the same K3.
:::

::: {.proof}

(1) For a divisor class $x$ on $S$, $f^*(x)\cdot f^*(y)=2\,x\cdot y$ by the projection formula and $\deg f=2$. The @{term:def:codomain-of-a-map/image} is $S_\Co\cong M$ by [@DK13, §3], where the classes $e_0,\dots,e_{10}$ of $f^*H,f^*E_1,\dots,f^*E_{10}$ generate it. By the projection formula and the integral identification $f^*\Pic(S)=S_\Co$, the @{term:def:codomain-of-a-map/image} $f^*(K_S^{\perp})$ equals $(f^*K_S)^\perp\cap S_\Co$ integrally. The hyperplane class $H$ is not perpendicular to $K_S$ (their pairing is $-3$), so replacing $f^*K_S$ here by $e_0=f^*H$ would be incorrect. Its isometry class is that of $K_S^{\perp}(2)\cong E_{10}(2)=U(2)\oplus E_8(2)$ (@prop:canonical-perp-is-e10).
(2) is the computation of (1) applied to $F_1,F_2$: $F_i^2=0$ gives $(f^*F_i)^2=0$, and $F_1\cdot F_2=1$ gives $f^*F_1\cdot f^*F_2=2$; $h_\Co^2=(F_1+F_2)^2=2$ gives $\tilde h^2=4$.
(3) In $U(2)$ with @{term:def:based-module} $e,f$ one has $e^2=f^2=0$, $e\cdot f=2$ and $(e+f)^2=4$, which is (2) under the isometry $\generators{f^*F_1,f^*F_2}\cong U(2)$; the vector $h=e+f\in U(2)=S_{\dP}\subset S_\En$ is the one [@AEGS25, Def. 2.5] fixes as the @{term:def:numerical-polarization/polarization} in both of its @{term:def:period-map/period} problems, and $S_\En=U(2)\oplus E_8(2)$ is the @{term:def:lattice/lattice} of (1).
(4) Put $M\definedas H^2(X)^{\iota'}=f^*H^2(S)$, of @{term:def:rank-of-free-module/rank} $11$. The class $[R]$ of the ramification curve $R\subset X$ of $f$ is $f^*(-K_S)$: indeed $f^*C_b=2R$ with $C_b=-2K_{S_b}$ (@lem:d2-unpolarised-family(1)), so $R=f^*(-K_S)$, $R^2=2(-K_S)^2=-2$, and $R\cdot f^*(K_S^{\perp})=2(-K_S)\cdot K_S^{\perp}=0$. Since $K_S^2=-1$, the integral @{term:def:lattice-split} $\Pic(S)=\ZZ K_S\perp K_S^\perp$ pulls back to $M=\ZZ[R]\perp f^*(K_S^\perp)$. An automorphism $g$ with $g\circ\iota'=\iota'\circ g$ @{term:def:group-orbit/preserves} $M=H^2(X)^{\iota'}$, and $H^2(X)^g=f^*(K_S^{\perp})$ forces $g^*=-1$ on the @{term:def:orthogonal-complement/orthogonal-complement} of $f^*(K_S^{\perp})$ in $M$, that is $g^*[R]=-[R]$. Since $g^*[R]=-[R]$, also $(g^*)^{-1}[R]=-[R]$. Preservation of the intersection pairing therefore gives, for the @{term:def:nef-cone/nef} and big class $e_0=f^*H$, $(g^*e_0)\cdot R=e_0\cdot((g^*)^{-1}R)=e_0\cdot(-R)=-2\,H\cdot(-K_S)=-6<0$, while $R$ is an effective curve; so $g^*e_0$ is not @{term:def:nef-cone/nef}, and $g^*$ cannot be induced by an automorphism, which carries the @{term:def:nef-cone} to itself.
:::

::: {.convention #conv:degenerate-degree-two title="Degeneracy of a degree-two class" defines="degenerate degree-two class; degenerate"}

In the degree-two decomposition $h=2F+R$ with $F^2=0$ and $R$ a $(-2)$-curve we call $h$ @{term:conv:degenerate-degree-two/degenerate}, following the terminology of [@DK13, §7].
:::

::: {.lemma #lem:d2b-polarization-is-a-class title="Degree-two classes and isotropic decompositions"}

1. Let $X$ be an @{term:def:enriques-surface} and $h\in E\definedas\Num(X)\isoto U\oplus E_8$ a @{term:def:nef-cone/nef-class} with $h^2=2$. Then $h=F_1+F_2$ with $F_1,F_2$ @{term:def:nef-cone/nef}, $F_i^2=0$, $F_1\cdot F_2=1$, or $h=2F_1+R$ with $F_1^2=0$ and $R$ a $(-2)$-curve [@CD89, Cor. 4.5.1], quoted in [@DK13, §7], where $h$ is called *non-degenerate* in the first case and @{term:conv:degenerate-degree-two/degenerate} otherwise.
2. In the @{term:conv:degenerate-degree-two/degenerate} case $F_1\cdot R=1$ and $h\cdot R=0$. In particular $h$ is not @{term:def:ample-line-bundle}, and $X$ carries a $(-2)$-curve.
3. The dichotomy is stated for @{term:def:enriques-surface/enriques-surfaces}, and for @{term:def:coble-surface/coble-surfaces} the [source]{.other-sense} treats only the @{term:def:unnodal-coble-point-set/unnodal} case, where by (2) the @{term:conv:degenerate-degree-two/degenerate} alternative cannot occur [@DK13, §8]. The degree-$2$ quasi-polarized Coble datum is a @{term:def:nef-cone/nef-class} $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$ (@def:coble-polarization-classes, and @def:coble-family-degree-two).
4. The @{term:conv:degenerate-degree-two/degenerate} locus of the @{term:def:base-scheme/base} of @def:coble-family-unpolarized is not empty: at a point whose sextic has three collinear nodes, the @{term:def:strict-transform/proper-transform} of the line through them is a $(-2)$-curve with class $R=H-E_1-E_2-E_3\in K_S^{\perp}$ (@lem:d2-s10-not-free).
:::

::: {.proof}

(1) is the cited dichotomy, in the form in which [@DK13, §7] states it.

(2) By (1) $h=2F_1+R$ with $F_1^2=0$ and $R^2=-2$, so
$$h^2=4F_1\cdot R+R^2=4F_1\cdot R-2=2,\qquad h\cdot R=2F_1\cdot R+R^2=2F_1\cdot R-2,$$
hence $F_1\cdot R=1$ and $h\cdot R=0$. Since $R$ is effective and @{term:def:orthogonal-complement/orthogonal} to $h$, the class $h$ is not @{term:def:ample-line-bundle}.

(3) The dichotomy in (1) is [@CD89, Corollary 4.5.1] for @{term:def:enriques-surface/enriques-surfaces}. The Coble construction of [@DK13, §8] assumes that $S$ has no $(-2)$-curve, which excludes the @{term:conv:degenerate-degree-two/degenerate} alternative by (2).

(4) Let $p_1,p_2,p_3$ be collinear nodes and $L$ the line they span. The sextic $Z$ is @{term:def:irreducible-closed-subset/irreducible} of @{term:def:degree-of-plane-pencil/degree} six, so $L$ is not a component of $Z$. Its @{term:def:strict-transform/proper-transform} is a curve $R\subset S$ with class $H-E_1-E_2-E_3$; then $R^2=1-3=-2$ and $R\cdot K_S=-3+3=0$. The sextic of @lem:d2-s10-not-free has exactly three nodes on the line $z=0$. Choose $i\in\{1,2,3\}$ and put $F_i=3H-\sum_{j\ne i}E_j$. By @lem:d2b-family-over-the-labelled-base(1), $F_i$ is @{term:def:nef-cone/nef}, $F_i^2=0$, and $F_i\cdot K_S=0$. Since $F_i\cdot R=3-2=1$, the class $h=2F_i+R$ lies in $K_S^\perp$ and satisfies $h^2=2$ and $h\cdot R=0$. For every @{term:def:irreducible-closed-subset/irreducible} curve $C\ne R$, both $F_i\cdot C$ and $R\cdot C$ are nonnegative, so $h$ is @{term:def:nef-cone/nef}. It is @{term:def:saturation/primitive} because its square is $2$. Thus $(S,h)$ is a @{term:conv:degenerate-degree-two/degenerate} degree-two quasi-polarized @{term:def:coble-surface}.
:::

Does this dichotomy extend to [nodal]{.other-sense} @{term:def:coble-surface/coble-surfaces}?

::: {.remark #rmk:d2b-decomposition-locus title="Where the degree-$2$ class decomposes"}

On the locus of @def:coble-family-degree-two where $h_{\Co,y}$ is @{term:def:polarization/nondegenerate} it @{term:def:lattice-split/splits} as $F_1+F_2$ with $F_i$ @{term:def:nef-cone/nef} and $F_i^2=0$, and then $\tilde h_y=f^*F_1+f^*F_2$ is the vector $h=e+f$ of [@AEGS25, Def. 2.5] (@lem:d2-degree-two-polarization(3), @lem:d2b-polarization-is-a-class(2)); on the @{term:def:definiteness} locus it does not (@lem:d2b-polarization-is-a-class(3)), and that case is part of that moduli problem.
:::

::: {.definition #def:coble-family-degree-two title="Degree-two quasi-polarized surface and cover families" defines="degree-$2$ quasi-polarized Coble surface; c-2|$\mathcal C_2$; k-2|$\mathcal K_2$; delta-2|$\Delta_2$"}

For $f:S\to B$ in $\mathcal C(B)$, a relative degree-two class is a section
$$
h\in\operatorname{Pic}_{S/B}(B)
$$
of the relative Picard fppf sheaf [@stacks-0D24] such that every geometric-fibre class is as in @def:coble-polarization-classes, so
$$
h_b\text{ is nef},\qquad h_b^2=2,\qquad h_b\cdot K_{S_b}=0.
$$
The groupoid $\mathcal C_2(B)$ has objects $(f,h)$ and arrows @{term:def:isomorphism-of-objects/isomorphisms} of surface families pulling back the @{term:def:codomain-of-a-map/target} relative Picard section to the @{term:def:codomain-of-a-map/source} section. Its cover version $\mathcal K_2(B)$ has objects $(f,\pi,\iota,h)$ with $(f,\pi,\iota)\in\mathcal K(B)$ and the same condition on $h$; arrows also commute with $\pi,\iota$. @{term:def:pullback-square/initial-pullback} in both groupoids is Cartesian @{term:def:base-scheme/base-change} with @{term:def:pullback-square} of the relative Picard section. In the analytic versions use the holomorphic relative Picard sheaf.

The superscript $\mathrm{cl}$ restricts either groupoid to @{term:def:base-scheme/fibres} admitting a plane presentation by ten distinct nodes, without choosing such a presentation. The existing D2b stack is
$\mcM_{\Co,2}=\mathcal K_2^{\mathrm{an},\mathrm{cl}}$.
Its forgetful @{term:def:cells/morphism} is
$$
q_2:\mathcal K_2^{\mathrm{an},\mathrm{cl}}
\longrightarrow\mathcal C_2^{\mathrm{an},\mathrm{cl}},
\qquad (f,\pi,\iota,h)\longmapsto(f,h).
$$
The K3 relative Picard class used in the @{term:def:period-map/period} calculation is $\tilde h=\pi^*h$. Write @{term:def:coble-family-degree-two/delta-2} for the @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner divisor $\mch_{-2}/\gent\subseteq\fentwo$, including all its @{term:def:hsd-period-domain/period} points.
:::

The normalization of this divisor is described in @lem:d2-degree-two-base(1).

::: {.definition #def:coble-ample-family title="Ample polarized Coble families" defines="ample polarized Coble family; c-d-amp|$\mathcal C_d^{\mathrm{amp}}$; ample polarized Coble families"}

Fix an integer $d>0$ and use the @{term:def:base-scheme/bases} of @def:coble-surface-family. The groupoid of @{term:def:coble-ample-family/ample-polarized-coble-families} over $B$ is $\mathcal C_d^{\mathrm{amp}}(B)$. Its objects are $(f:S\to B,a)$ with $f\in\mathcal C(B)$ and
$$
a\in\operatorname{Pic}_{S/B}(B),\qquad a_b^2=d
$$
on every @{term:def:base-scheme/geometric-fibre}, such that $a$ is @{term:def:ample-line-bundle/relatively-ample}: fppf locally on $B$ it has a @{term:def:ample-line-bundle/relatively-ample} line-bundle representative. Arrows are @{term:def:isomorphism-of-objects/isomorphisms} of surface families pulling back the @{term:def:codomain-of-a-map/target} class to the @{term:def:codomain-of-a-map/source} class, and @{term:def:pullback-square} is Cartesian @{term:def:base-scheme/base-change}. This uses the relative Picard sheaf of [@stacks-0D24] and the relative ampleness condition of [@stacks-0D3D].

The line-bundle version $\mathcal C_d^{\mathrm{amp},\mathrm{lb}}$ retains a @{term:def:ample-line-bundle/relatively-ample} line bundle $A$ on $S$; an arrow includes a chosen @{term:def:isomorphism-of-objects/isomorphism} between the @{term:def:globular-boundary} line bundle and the @{term:def:pullback-of-divisor/pullback} of the @{term:def:codomain-of-a-map/target} line bundle. Forgetting $A$ to its relative class gives a @{term:def:cells/morphism} to $\mathcal C_d^{\mathrm{amp}}$. The corresponding cover problem is the @{term:def:base-scheme/fibre-product} $\mathcal C_d^{\mathrm{amp}}\times_{\mathcal C}\mathcal K$. Define $(\mathcal C^{\mathrm{fib}})_d^{\mathrm{amp}}$ by the same class and arrow conditions over the wider fibrewise functor of @rmk:coble-relative-branch-locus.

These are [ordinary]{.other-sense} @{term:def:ample-line-bundle} polarized problems on the stated one-boundary surface locus. They are distinct from $\mathcal C_2$: its class is not @{term:def:ample-line-bundle} by @prop:coble-relative-picard-cohomology(3). Their [comparison]{.other-sense}, with both classes retained where needed, is @qst:coble-ample-quasipolarized-comparison.
:::

::: {.proposition #prop:coble-relative-picard-cohomology title="Relative classes, integral transport, and line-bundle descent"}

Let $f:S\to B$ be a family in $\mathcal C$.

1. On an analytic chart the first Chern class induces an @{term:def:isomorphism-of-objects/isomorphism} of sheaves
   $$
   c_1:\operatorname{Pic}^{\mathrm{an}}_{S/B}
   \xrightarrow{\ \sim\ }R^2f_*\underline{\ZZ}.
   $$
   On a @{term:def:base-scheme/geometric-fibre} $\Pic(S_b)\cong\Num(S_b)$, and the Picard @{term:def:group/group} is @{term:def:torsion-free-module/torsion-free}. For a cover in $\mathcal K_2$, the @{term:def:pullback-of-divisor/pullback} $\tilde h$ is the uniquely corresponding section of the invariant K3 cohomology system, with $\tilde h_b^2=4$ and $\tilde h_b\perp\pi^*K_{S_b}$. Thus the relative-Picard definition of D2b is equivalent on analytic families, including its arrows, to the cohomological description of its class.
2. The stack of line bundles representing a fixed $h\in\operatorname{Pic}_{S/B}(B)$ is a $\mathbb G_m$-gerbe over $B$. Its class $o(h)\in H^2_{\mathrm{fppf}}(B,\mathbb G_m)$ is the obstruction to a representative on all of $S$. The relevant @{term:def:exact-pair} is
   $$
   0\longrightarrow\Pic(B)\xrightarrow{f^*}\Pic(S)
   \longrightarrow\operatorname{Pic}_{S/B}(B)
   \xrightarrow{o}H^2_{\mathrm{fppf}}(B,\mathbb G_m)
   \xrightarrow{f^*}H^2_{\mathrm{fppf}}(S,\mathbb G_m).
   $$
   The analogous statement holds analytically. For the specified intrinsic one-boundary family every $o(h)$ vanishes: @thm:coble-branch-normalized-picard supplies a [canonical]{.other-sense} representative rigidified along the intrinsic branch. The unrigidified line-bundle stack still has scalar inertia $\mathbb G_m$ and is the product of the relative-class stack with $B\mathbb G_m$; its branch-rigidified version is equivalent to the relative-class problem.
3. Every class in @def:coble-family-degree-two is big and @{term:def:nef-cone/nef}, satisfies $h_b\cdot C_b=0$, and is not @{term:def:ample-line-bundle} on the smooth surface. The map $q_2$ is a $\mu_2$-gerbe defined by square roots of the same line bundle $A_f^{-1}$ as $q$.
:::

::: {.proof}

For (1), rationality gives $H^1(S_b,\OO_{S_b})=H^2(S_b,\OO_{S_b})=0$; proper cohomology and @{term:def:base-scheme/base-change} therefore give $R^1f_*\OO_S=R^2f_*\OO_S=0$. The relative exponential sequence
$\underline{\ZZ}\to\OO_S\to\OO_S^\times$
identifies $R^1f_*\OO_S^\times$, the analytic relative Picard sheaf, with $R^2f_*\underline{\ZZ}$. The construction is natural for @{term:def:base-scheme/base-change} and @{term:def:isomorphism-of-objects/isomorphisms}. On a rational surface a sequence of point blowups identifies $\Pic(S_b)$ with its unimodular integral intersection @{term:def:lattice/lattice}, so a numerically trivial class is zero. @{term:def:pullback-of-divisor/initial-pullback} is @{term:def:injective-map/injective} because $\pi_*\pi^*=2$ and $\Pic(S_b)$ is @{term:def:torsion-free-module/torsion-free}. Its @{term:def:codomain-of-a-map/image} in the @{term:def:invariant_coinvariant_lattices/invariant-lattice} has @{term:def:rank-of-free-module/rank} eleven and determinant $2^{11}$: $\Pic(S_b)$ is unimodular and the pairing is multiplied by two. The @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the cover has the same @{term:def:rank-of-free-module/rank} and determinant, since its type is $(11,11,1)$ (@prop:coble-period-domain(1)--(2)). The @{term:def:index} is therefore one. @{term:def:intersection-number-divisor-curve/initial-intersection-numbers} multiply by two. The naturality and injectivity of @{term:def:pullback-of-divisor/pullback} identify the arrows preserving $h$ with those preserving $\tilde h$.

For (2), the relative Picard sheaf is the fppf sheafification of the relative line-bundle classes [@stacks-0D24]. Thus $h$ has local representatives, any two of which are locally isomorphic after tensoring by a [base]{.other-sense} line bundle. Since $f_*\OO_S=\OO_B$ universally, the automorphisms of a representative over the fixed surface are $\mathbb G_m$ on the @{term:def:base-scheme/base}. This is the Picard-stack gerbe [@stacks-0DMD]. Its @{term:def:descent-class} is $o(h)$, and its vanishing is equivalent to a global representative. The displayed sequence is the low-degree Leray sequence for $\mathbb G_m$ [@stacks-0732], using $f_*\mathbb G_m=\mathbb G_m$. It also shows that two global representatives differ by a @{term:def:pullback-of-divisor/pullback} from $\Pic(B)$. Quotienting line-bundle @{term:def:isomorphism-of-objects/isomorphisms} by their scalar automorphisms and sheafifying gives exactly the relative Picard section and its stated surface-isomorphism arrows.

For (3), $C_b=-2K_{S_b}$ gives $h_b\cdot C_b=0$. An @{term:def:ample-line-bundle} divisor has positive intersection with every curve, so $h_b$ is not @{term:def:ample-line-bundle}. It is big: for $m\gg0$, $H^0(S_b,K_{S_b}-mh_b)=0$ by intersection with an @{term:def:ample-line-bundle} divisor, while Riemann--Roch gives
$\chi(S_b,mh_b)=1+m^2$; hence $h^0(S_b,mh_b)\geq1+m^2$.
The condition $h_b\cdot K_{S_b}=0$ is the one used by the degree-two construction of [@DK13, §8]; it is also necessary for a class pulled back from a contraction of $C_b$, by the projection formula. Finally fixing $h$ changes neither the covers of $f$ nor their deck automorphisms, so the root-gerbe description of @lem:coble-moduli-functor-stack applies to $q_2$.
:::

In particular the splitting of @thm:coble-branch-normalized-picard annihilates the obstruction map of @prop:coble-relative-picard-cohomology(2).

::: {.theorem #thm:coble-branch-normalized-picard title="The intrinsic branch canonically rigidifies every relative Picard class"}
Let $f:S\to B$ be an object of $\mathcal C(B)$, with intrinsic branch $i:C\hookrightarrow S$ and $p=f\circ i$. For every $a\in\operatorname{Pic}_{S/B}(B)$ there is a representative $L_a$ equipped with
$$
i^*L_a\xrightarrow{\sim}\omega_{C/B}^{\otimes k},
\qquad k_b=K_{S_b}\cdot a_b.
$$
The [exponent]{.other-sense} is locally constant; interpret it on each connected component. The pair is unique up to a unique @{term:def:isomorphism-of-objects/isomorphism} preserving this rigidification, @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change} and @{term:def:isomorphism-of-objects/isomorphisms} of families, and is multiplicative in $a$. Thus every obstruction to lifting a relative Picard section to a line bundle on $S$ is zero, and
$$
\Pic(S)\simeq\Pic(B)\oplus\operatorname{Pic}_{S/B}(B)
$$
functorially. For $a=h$ in $\mathcal C_2$ the branch rigidification is a trivialization. For an [ordinary]{.other-sense} @{term:def:ample-line-bundle/ample-class} the representative is @{term:def:ample-line-bundle/relatively-ample}. The unrigidified line-bundle refinements are the corresponding relative-class stacks times $B\mathbb G_m$.
:::

::: {.proof}
The intrinsic branch is a smooth proper genus-zero curve over $B$ and $C_b\sim-2K_{S_b}$. Therefore $\deg(i_b^*a_b)=-2K_{S_b}a_b=-2k_b$, equal to the @{term:def:degree-line-bundle-curve/degree} of $\omega_{C_b}^{k_b}$. Local constancy follows from Euler [characteristic]{.other-sense} on a proper @{term:def:flat-morphism/flat} curve, using local line representatives.

Choose an fppf-local representative $L$ of $a$ and put
$$
M=i^*L\otimes\omega_{C/B}^{-k},\qquad N=p_*M.
$$
Every @{term:def:base-scheme/geometric-fibre} of $M$ is trivial on $\PP^1$. Proper @{term:def:flat-morphism/flat} @{term:def:polarization/perfect} cohomology and @{term:def:base-scheme/base-change} (Stacks Project, Lemma 75.25.4, Tag 0CTM [@stacks-0CTM]) make $Rp_*M$ @{term:def:polarization/perfect} and compatible with derived @{term:def:base-scheme/base-change}. Its geometric derived @{term:def:base-scheme/fibres} are one-dimensional in @{term:def:degree-line-bundle-curve/degree} zero and zero otherwise; cancellation of [invertible]{.other-sense} differential blocks makes it a line in @{term:def:degree-line-bundle-curve/degree} zero locally. Hence $N$ is [invertible]{.other-sense} and @{term:def:relative-evaluation/evaluation} $p^*N\to M$ is an @{term:def:isomorphism-of-objects/isomorphism}, including after arbitrary @{term:def:base-scheme/base-change}. The same reasoning gives $p_*\OO_C=\OO_B$ and $f_*\OO_S=\OO_B$ universally, the latter using rational surface @{term:def:base-scheme/fibres}.

Replace $L$ by $L\otimes f^*N^{-1}$. @{term:def:relative-evaluation/initial-evaluation} gives its [canonical]{.other-sense} branch rigidification. On overlaps, two normalized representatives are locally isomorphic because they represent the same fppf Picard section (Stacks Project, Section 108.9, Tag 0DMD [@stacks-0DMD]). A local @{term:def:isomorphism-of-objects/isomorphism} can be uniquely corrected to preserve the branch rigidifications: its [discrepancy]{.other-sense} is a unit on $C$, hence a unique @{term:def:base-scheme/base} unit and therefore a unique unit on $S$. These unique corrected arrows satisfy the cocycle. Effective fppf descent of @{term:def:finite-locally-free-module/invertible} sheaves gives the global normalized representative. Uniqueness gives base-change compatibility and all tensor coherence.

Every other representative is uniquely the normalized one tensored by a [base]{.other-sense} line; recover that line as $p_*(i^*L\otimes\omega_{C/B}^{-k})$. This proves the direct sum and product-stack assertions, including arrows. Relative ampleness is unchanged by a @{term:def:base-scheme/base} [twist]{.other-sense} and is fppf local. The proof also works for the @{term:def:hsd-arithmetic-subgroup/arithmetic} branch-pair functor wherever the same smooth genus-zero branch, anti-bicanonical relation and rational-fibre hypotheses hold.
:::

::: {.lemma #lem:d2-degree-two-base title="The precise polarized period image and the arithmetic normalization of the Heegner divisor"}

Let $D^+$ be a @{term:def:hsd-period-domain/period} component of $T=T_\Co$, $Z_T$ its arrangement of @{term:not:hyperbolic-polytope-setting/mirrors} of roots of square $-2$, $G=\Orth^+(T)$, and $H=R_{\gent}\cap G$. Use the compatible markings of @thm:gamma-co-is-the-stack-monodromy, with ramification label $\alpha\in M=S_\Co$ and @{term:def:numerical-polarization} @{term:def:pullback-of-divisor/pullback} $h_M\in\alpha^\perp\cap M$, of squares $-2$ and $4$ respectively. Let $A=D^+\setminus\mathcal H_{10A_1}$ be the nodal-sextic @{term:def:hsd-period-domain/period} locus of @thm:gamma-co-is-stable, in a plane frame compatible with this marking, and put
$$
D_{\mathrm{cl}}=\bigcup_{g\in G}gA .
$$
Then:

1. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient $D^+/H$ is the normalization of the full Heegner divisor $\Delta_2$ in $F_{\En,2}$.
2. For the wider smooth @{term:def:coble-moduli-functor} of @def:coble-moduli-functor, adding the same @{term:def:nef-cone/nef} numerical class as in D2b, the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} in $D^+/H$ is exactly $(D^+\setminus Z_T)/H$. For the classical D2b of @def:coble-family-degree-two, the [exact]{.other-sense} @{term:def:codomain-of-a-map/image} is $D_{\mathrm{cl}}/H$. In particular $D_{\mathrm{cl}}\subset D^+\setminus Z_T$, and the union defining it is a finite union of translates of the open sextic locus. In both assertions every point of the stated locus is realized by an actual polarized cover with these two integral labels.
3. The monodromy of actual D2b is $H$ by @thm:gamma-co-is-the-stack-monodromy.
4. $\Delta_2$ is @{term:def:irreducible-closed-subset/irreducible}. There is a point of $\Delta_2$ with no lift from [even]{.other-sense} the wider smooth polarized Coble stack.

:::

::: {.proof}

The finite @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization is @thm:normalization, applied to the @{term:def:primitive-embedding} $T=\delta^{\perp T_{\En}}$, using the actual restricted @{term:def:group-orbit/stabilizer} of @prop:gamma-co-images(3). A component-reversing isometry in the @{term:def:discriminant-rep/discriminant-kernel} identifies the two-component quotient with $D^+/H$ by @thm:coble-monodromy-versus-enriques(2). The [domain]{.other-sense} is @{term:def:irreducible-closed-subset/irreducible}, so its quotient and finite @{term:def:codomain-of-a-map/image} are @{term:def:irreducible-closed-subset/irreducible}. The @{term:def:group/group} assertion is @thm:gamma-co-is-the-stack-monodromy.

Realizing the two labels at an arbitrary smooth @{term:def:period-map/period}. Fix one @{term:def:picard-general-coble} polarized classical object with the normalized labels $\alpha,h_M$, and write $C_0$ for its @{term:def:ample-line-bundle} chamber in $M_\RR$. As proved in @thm:gamma-co-is-the-stack-monodromy, $h_M$ is in the closure of $C_0$, and the marked objects over the @{term:def:picard-general-coble} @{term:def:hsd-period-domain/period} locus with invariant chamber $C_0$ have ramification class $\alpha$. Here the latter assertion uses actual marked families: the fixed curve class is locally constant, and the fixed-chamber section over the @{term:def:path-connectedness/path-connected} @{term:def:picard-general-coble} locus is continuous. The chosen [base]{.other-sense} object fixes that class.

Take any $x\in D^+\setminus Z_T$ (not necessarily @{term:def:picard-general-coble}), and let $N_x=\Lambda\cap x^\perp$ be its integral algebraic @{term:def:lattice/lattice}. The real $(1,1)$ space has @{term:def:signature} $(1,19)$ and contains $M_\RR$. There is no square-minus-two vector of $N_x$ @{term:def:orthogonal-complement/orthogonal} to all of $M$: such a vector would be in the excluded arrangement of $T$. The root @{term:not:hyperbolic-polytope-setting/mirrors} of $N_x$ are locally finite in the @{term:not:reflection-groups-sign-convention/positive-cone} of the real $(1,1)$ space. Indeed, on a compact neighborhood of a positive vector, the @{term:def:orthogonal-complement/orthogonal-complements} of the positive directions are @{term:def:definiteness/negative-definite} with a uniform bound on the @{term:def:euclidean-structure/euclidean} [norm]{.other-sense} of vectors of square $-2$. Only finitely many integral vectors can satisfy that bound. Choose a small ball about the positive vector $h_M$ so that the only root @{term:not:hyperbolic-polytope-setting/mirrors} meeting the ball are those containing $h_M$. Since $h_M\in\overline{C_0}$, the ball meets the open @{term:def:closed-cone/cone} $C_0$ in $M_\RR$. Every one of the finitely many remaining @{term:not:hyperbolic-polytope-setting/mirrors} cuts a proper subspace of $M_\RR$. Choose a rational point $a$ in this intersection outside those subspaces. Then $a$ lies in a chamber $C_x$ of the full $(1,1)$ @{term:not:reflection-groups-sign-convention/positive-cone} and the segment from $a$ towards $h_M$ avoids all @{term:not:hyperbolic-polytope-setting/mirrors} except possibly at its endpoint: the @{term:not:hyperbolic-polytope-setting/mirrors} in the ball contain $h_M$, and none contains $a$. Thus $h_M\in\overline{C_x}$. Scaling $a$ by a positive integer gives an invariant integral class in that same chamber.

The marked @{term:def:period-map/period} and this chamber give an actual K3 with the @{term:def:endomorphism-monoid/involution}, by Alexeev--Engel--Han, “Compact moduli of @{term:def:k3-surface/k3-surfaces} with a nonsymplectic automorphism”, [Lemmas 2.7--2.8, manuscript pp. 5--6](https://hanchangho.github.io/Papers/nonsympK3.pdf) ([@AEH24]), whose hypotheses are exactly the excluded anti-invariant roots and the existence of this invariant @{term:def:ample-line-bundle/ample-class}. The quotient is a smooth @{term:def:coble-surface} by @thm:coble-period-surjectivity, and $h_M$ is @{term:def:nef-cone/nef}. The marked local family around this point, shrinking about the chosen @{term:def:ample-line-bundle/ample-class}, contains @{term:def:picard-general-coble} @{term:def:period-map/periods} with the same invariant chamber $C_0$ (the class $a$ stays @{term:def:ample-line-bundle}). The ramification class is locally constant on this family and equals $\alpha$ on its @{term:def:picard-general-coble} members, hence equals $\alpha$ at $x$. The integral equality $\Pic(S)(2)=M$ through @{term:def:pullback-of-divisor/pullback} follows from the @{term:def:rank-of-free-module/rank} and determinant argument of @thm:gamma-co-is-the-stack-monodromy. Therefore $h_M$ descends integrally to a @{term:def:nef-cone/nef-class} on the quotient (by the projection formula against curves), has square two there, and is perpendicular to its @{term:def:canonical-bundle/canonical-class}. Necessity of avoiding $Z_T$ follows from @thm:coble-period-surjectivity(5), or directly from the effective-root argument of AEH Lemma 2.7(1): the covering @{term:def:endomorphism-monoid/involution} would send an effective algebraic root to its negative.

*The classical locus.* In the compatible plane frame the effective sextic @{term:def:period-map/period} theorem in [@YZZ25, Theorem 3.4, Propositions 6.5 and 6.6], used with the actual family in @thm:gamma-co-is-stable, gives precisely the marked @{term:def:hsd-period-domain/period} locus $A$ for the @{term:def:nodal-curve/nodal} type $10A_1$. The union of its $G$-translates is the @{term:def:hsd-period-domain/period} locus of classical unmarked Coble covers. In fact any classical cover admits the @{term:def:nodal-curve/nodal} plane presentation, and any two markings of its invariant and anti-invariant @{term:def:lattice/lattices} differ by an ambient centralizer isometry, with restriction to $T$ in $G$ after choosing the @{term:def:hsd-period-domain/period} component. Conversely each $g\in G$ extends to an ambient centralizer isometry by discriminant gluing and Nikulin surjectivity, as in @thm:gamma-co-is-the-stack-monodromy, so $gx$ for $x\in A$ is realized by re-marking an actual classical cover. The plane frame is a marking of the same @{term:def:saturation/primitive} @{term:def:invariant_coinvariant_lattices/invariant-lattice}, not an extra label of the D2b object. The locus $A$ is invariant under $\Gamma_{10A_1}$, which has finite @{term:def:index} in $G$ by @thm:gamma-co-sextic-group(3), so only finitely many translates are required. Now for $x\in D_{\mathrm{cl}}$, the cover constructed with $h_M$ in its @{term:def:nef-cone} is isomorphic as an unpolarized pair to the classical cover having that @{term:def:period-map/period}, by @thm:coble-torelli-for-pairs (the chamber [comparison]{.other-sense} @{term:def:commutative-diagram/commutes} with the @{term:def:endomorphism-monoid/involutions}). Hence its quotient is classical, and it is an object of the original D2b. Every such polarized point has local quasi-polarized families: the @{term:def:ample-line-bundle/ample-class} and compact-segment root bound in @thm:gamma-co-is-the-stack-monodromy preserve nefness of $h_M$ in sufficiently small marked charts, and the classical condition is open.

*A point with no smooth Coble lift.* Consider the Heegner divisor in the full @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of [@AEGS25, Definition 2.7, p. 587]. In $T_{\En}=U\perp U(2)\perp E_8(2)$ write $e,f$ for the @{term:def:based-module} of $U$ and $e',f'$ for that of $U(2)$, and use the marking $\delta=e-f$ of @def:gamma-co-groups. Set
$$
r=e+f+e'-f'.
$$
Then $\delta^2=r^2=-2$ and $(\delta,r)=0$, since $(e+f)^2=2$ and $(e'-f')^2=-4$. Their span $A_0=\ZZ\delta\oplus\ZZ r$ is @{term:def:saturation/primitive}: projection to the second and third coordinate places has determinant $-1$ (the first two coordinate places have determinant $2$), so an integral complementary projection [splits]{.other-sense}. It is @{term:def:definiteness/negative-definite} of type $A_1^2$, and $A_0^\perp\otimes\RR$ has @{term:def:signature} $(2,8)$.

Choose a @{term:def:period-map/period} $x$ in this perpendicular with $T_{\En}\cap x^\perp=A_0$. Such a @{term:def:period-map/period} exists: for every integral vector not in the rational span of $A_0$ its perpendicular in the type IV @{term:def:hsd-period-domain/domain} of $A_0^\perp$ is a proper @{term:def:closed-analytic-subset/analytic-subset} (the [domain]{.other-sense} spans the complexified @{term:def:polarization/nondegenerate} perpendicular); a countable union of these cannot cover the [domain]{.other-sense}, by the Baire theorem. Primitivity gives the asserted integral equality. The only square-minus-two vectors of $A_0$ are $\pm\delta,\pm r$, by the Gram matrix $-2I_2$. The point $y=[x]$ in the full Enriques @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient is in $\Delta_2$, since $x\perp\delta$.

Suppose a smooth polarized Coble cover had @{term:def:period-map/period} mapping to $y$. In its normalized $T=\delta^\perp$ marking, its @{term:def:period-map/period} $z$ would equal $gx$ for some $g\in\gent$ (taking both components if necessary). Hence $g^{-1}\delta$ is one of the four roots of $A_0$. There is another square-minus-two vector $v\in A_0$ perpendicular to it: take $r$ for $g^{-1}\delta=\pm\delta$ and $\delta$ for $g^{-1}\delta=\pm r$. Then $gv\in T$ has square $-2$ and is perpendicular to $z$. By necessity of avoiding $Z_T$ no smooth Coble cover with this @{term:def:period-map/period} exists. This excludes *every* preimage branch over $y$, not just the one with the initially chosen $\delta$. Therefore $y$ is the required counterexample to surjectivity onto the full $\Delta_2$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization in (1) remains valid; the failure is the proposed moduli interpretation of all its points, not a failure of that finite @{term:def:hsd-arithmetic-subgroup/arithmetic} map.
:::

::: {.theorem #thm:coble-degree-two-torelli title="Torelli for actual nef degree-two Coble pairs on their exact period locus"}

With the marking and the actual @{term:def:group/groups} of @lem:d2-degree-two-base, the @{term:def:period-map/period-map} gives a bijection on @{term:def:isomorphism-of-objects/isomorphism} classes of complex objects of the classical D2b problem with $D_{\mathrm{cl}}/H$, and of the wider smooth polarized problem with $(D^+\setminus Z_T)/H$. The map to $\Delta_2$ is the composite of this @{term:def:period-map/period-map} with the @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization map, and its @{term:def:codomain-of-a-map/image} is proper by @lem:d2-degree-two-base(4).

:::

::: {.proof}
The precise surjectivity assertions onto the two stated loci are @lem:d2-degree-two-base(2). Normalize both marked pairs using the ramification and @{term:def:numerical-polarization} labels $\alpha,h_M$, as in @thm:gamma-co-is-the-stack-monodromy. This normalization is integral by the @{term:def:lattice-split} by the @{term:def:canonical-bundle/canonical-class}, the norm-two @{term:def:group-orbit/orbit} theorem in $E_{10}$, and unimodular gluing. If their @{term:def:period-map/periods} coincide modulo $H$, an isometry in $H$ lifts to an ambient isometry preserving $M,\alpha,h_M$ by the two-label computation of that theorem. Thus there is a @{term:not:k3-automorphism-data/hodge-isometry} $\varphi:H^2(X,\ZZ)\to H^2(X',\ZZ)$ intertwining the covering @{term:def:endomorphism-monoid/involutions} and carrying the first pulled-back @{term:def:nef-cone/nef-class} to the second, denoted $h'$. The two relevant Kähler chambers lie in the same positive component because the positive-square vector $h'$ belongs to the closure of both (of the transported first chamber and the second chamber).

There is a unique Weyl element $w$ in the @{term:def:group/group} generated by the algebraic square-minus-two @{term:def:reflection-in-a-vector/reflections} of $X'$ carrying the transported chamber to the Kähler chamber of $X'$; see the chamber theorem and [source]{.other-sense} locators in @thm:coble-torelli-for-pairs. Both chambers are invariant under the second @{term:def:endomorphism-monoid/involution}, so conjugation by that @{term:def:endomorphism-monoid/involution} fixes $w$ by uniqueness. The closures of the chambers are @{term:def:fundamental-domain/fundamental-domains} for the Weyl action on the @{term:not:reflection-groups-sign-convention/positive-cone}, hence two vectors of the @{term:def:closed-subset/closed} Kähler chamber in the same Weyl @{term:def:group-orbit/orbit} are equal. Both $h'$ and $w h'$ are in this @{term:def:closed-subset/closed} chamber, the latter because $h'$ is also in the transported first chamber's closure. Thus $wh'=h'$. Strong Torelli applied to $w\varphi$ gives an actual @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:k3-surface/k3-surfaces}, respecting the @{term:def:endomorphism-monoid/involutions} and the @{term:def:numerical-polarization} (faithfulness of cohomology for the @{term:def:endomorphism-monoid/involutions}), hence an @{term:def:isomorphism-of-objects/isomorphism} of their quotient Coble pairs respecting their @{term:def:nef-cone/nef-classes}. Conversely an @{term:def:isomorphism-of-objects/isomorphism} of polarized covers @{term:def:group-orbit/preserves} the two labels and the oriented @{term:def:period-map/periods}, so the two marked @{term:def:period-map/periods} differ by an element of $H$ by the same integral @{term:def:group-orbit/stabilizer} calculation. This proves injectivity on all actual objects, including special Picard @{term:def:lattice/lattices}, not just a @{term:def:picard-general-coble} open.
:::

::: {.lemma #lem:d2b-forgets-to-d2a title="Forgetting the numerical polarization preserves the anti-invariant local system"}
For a connected @{term:def:base-scheme/base} $Y$ and a D2b object of @def:coble-family-degree-two:

1. Forgetting $\tilde h$ gives a D2a object over $Y$, with the identical local system $\bT$. The @{term:def:transport-and-monodromy/monodromy-representation} on $Y$ is unchanged.
2. The resulting family classifies to the classical cover-retaining stack. Its monodromy @{term:def:group-orbit/preserves} the @{term:def:hsd-period-domain/period} component.
3. The universal degree-two monodromy is $H=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient has the same monodromy @{term:def:codomain-of-a-map/image}.
4. The forgetful @{term:def:cells/morphism} of actual stacks and their @{term:def:period-map/period-maps} are compatible with the quotient maps.

:::

::: {.proof}
The cover and @{term:def:endomorphism-monoid/involution} have not changed in (1), and their anti-invariant local system is constructed functorially from relative cohomology. The definition of a stack classifying these families gives the actual forgetful map, proving (2); the oriented Hodge two-plane proves the component assertion. The plane-presentation stack $\bar B$ carries additional data (@prop:coble-plane-model-comparison). The two equalities and the construction by actual stack @{term:not:paths-of-a-groupoid-quotient/paths} are @thm:gamma-co-is-the-stack-monodromy. Equivariance of the @{term:def:period-map/period-maps} gives (4).
:::

::: {.remark #rmk:d2b-base-and-group title="The base and the group of D2b"}
The actual polarized stack forgets to the cover-retaining classical stack. In compatible markings its monodromy is $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The @{term:def:hsd-period-domain/period} quotient is the @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization of $\Delta_2$.
:::

::: {.lemma #lem:d2b-family-over-the-labelled-base title="A family of degree-$2$ quasi-polarized Coble surfaces over the base $B=V/\PGL_3$"}

Let $b=(Z;p_1,\dots,p_{10})\in V$ and, for each label $i$, let $C_i\subset\PP^2$ be a cubic through the nine nodes other than $p_i$. Write $H,E_k$ for the line and exceptional classes on $S_b$ and $\pi:X_b\to S_b$ for the K3 cover. Set
$$
F_i=3H-\sum_{k\ne i}E_k\in\Pic(S_b),
\qquad
\pi^*F_i=3\varepsilon_0-\sum_{k\ne i}\varepsilon_k\in\bM_b
$$
in the notation of @lem:d2-local-system(2).

1. $F_i^2=0$ and $F_i\cdot K_S=0$; $F_i$ is @{term:def:nef-cone/nef}.
2. For $i\neq j$ the class $h_{ij}\definedas F_i+F_j$ is @{term:def:saturation/primitive}, @{term:def:nef-cone/nef}, of square $2$, and lies in $K_S^{\perp}$; hence $(S_b,h_{ij})$ is a degree-$2$ quasi-polarized @{term:def:coble-surface} in the sense of @def:coble-polarization-classes.
3. The $F_i$ define relative Picard sections. The classes $\tilde h_{ij}=\pi^*h_{ij}$ are @{term:def:transport-and-monodromy/flat-sections} of $\bM$ of square four. Adjoining $h_{ij}$ to the cover family of @lem:d2-unpolarised-family gives an object of @def:coble-family-degree-two over $V$ descending to $B=V/\PGL_3$.
:::

::: {.proof}

(1) A cubic through the nine given points exists since the vector space of ternary cubics has dimension ten. Cantat--Dolgachev [@CD12, Prop. 3.1 and proof, pp. 875–876] prove that blowing down a $(-1)$-curve on a @{term:def:coble-surface} with @{term:def:irreducible-closed-subset/irreducible} anti-bicanonical curve gives an index-two Halphen surface, using the disjoint-divisor argument; see @lem:coble_halphen_blowdown. We apply their argument in the labelled plane model. Blow up only the nine nodes other than $p_i$, writing
$$
Y_i=\Bl_{\{p_j:j\neq i\}}\PP^2,\qquad f_i=3H-\sum_{j\neq i}E_j=-K_{Y_i},\qquad f_i^2=0 .
$$
The @{term:def:strict-transform/strict-transforms} $Z'_i$ and $C'_i$ of $Z$ and $C_i$ have classes $2f_i$ and $f_i$. They have no common component: $Z$ is @{term:def:irreducible-closed-subset/irreducible}, so every component of $C_i$ meets it properly. Bézout and the double points of $Z$ give
$$
18=Z\cdot C_i
\geq 2\sum_{j\neq i}\mult_{p_j}(C_i)+2\mult_{p_i}(C_i)
\geq 18 .
$$
Equality holds throughout. Thus $C_i$ is smooth at each of the nine nodes, $p_i\notin C_i$, and there are no further plane intersections or residual tangencies. Consequently $Z'_i$ and $2C'_i$ are distinct effective members of $|2f_i|$ with disjoint supports: their intersection product is $Z'_i\cdot(2C'_i)=4f_i^2=0$, whereas effective divisors without a common component have nonnegative local intersection multiplicities. Their defining sections therefore generate a @{term:def:base-point-free-linear-system/base-point-free} pencil on $Y_i$. This is the index-two Halphen pencil identified for the classical Coble sextic in [@DZ99, §5.1]. Pulling it back to $S=\Bl_{p_i}Y_i$ gives a @{term:def:base-point-free-linear-system/base-point-free} pencil on $S$, so $f_i$, and hence its @{term:def:pullback-of-divisor/pullback} $F_i$, is @{term:def:nef-cone/nef} on every @{term:def:base-scheme/fibre}, without assuming $C_i$ @{term:def:irreducible-closed-subset/irreducible}. Finally $F_i^2=0$ and $F_i\cdot K_S=0$.

(2) $F_i\cdot F_j=9-8=1$ for $i\neq j$, so $h_{ij}^2=0+2\cdot1+0=2$, and $h_{ij}\cdot K_S=0+0=0$. The coefficients at $E_i$ and $E_j$ are both $-1$, so it is @{term:def:saturation/primitive}. The sum of two @{term:def:nef-cone/nef-classes} is @{term:def:nef-cone/nef}. This is the condition in @def:coble-polarization-classes.

(3) The line and exceptional classes on the blow-up are invariant under the coordinate changes, so they descend as relative Picard sections on $B$ by @lem:d2-unpolarised-family(3). The eleven classes in @lem:d2-local-system(2) are their @{term:def:pullback-of-divisor/pullbacks}. Their displayed integral combinations give the asserted @{term:def:transport-and-monodromy/flat-sections}, with $(\pi^*h_{ij})^2=2h_{ij}^2=4$.
:::

::: {.corollary #cor:d2b-labelled-period-image title="Transport and periods of the labelled degree-two family"}

For the family of @lem:d2b-family-over-the-labelled-base write $H=R_{\gent}\cap\Orth^+(T_\Co)$.

1. Its @{term:def:transport-and-monodromy/monodromy-group} is $\Gamma_\Co(B)$ and is contained in $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$.
2. The @{term:def:period-map/period-map} of this family @{term:def:landing-factorization/lands-in} $D^+/\Gamma_{\Co,2}$ with $\Gamma_{\Co,2}=H$ and has open @{term:def:codomain-of-a-map/image}.
:::

::: {.proof}

(1) The @{term:def:numerical-polarization} does not change the anti-invariant local system. The family defines a @{term:def:cells/morphism} to the actual polarized stack, so the @{term:def:codomain-of-a-map/image} inclusion also follows by @{term:def:pullback-of-local-system/pullback} of that local system. The @{term:conv:stable-subgroup/stable} containment is @thm:gamma-co-is-stable(1), and the second containment is @thm:gamma-co-is-the-stack-monodromy.

(2) The marked @{term:def:period-map/period} of this family is that of its underlying unpolarized family. Its local lifts have open @{term:def:codomain-of-a-map/image} by @lem:d2a-period-map(3), and its transport lies in $H$ by (1). Quotienting these local @{term:def:codomain-of-a-map/images} by $H$ therefore gives an open @{term:def:codomain-of-a-map/image} in $D^+/H$. The smooth classical locus in this @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization is $D_{\mathrm{cl}}/H$ by @lem:d2-degree-two-base.
:::

::: {.lemma #lem:d2b-degree-two-family-carries-the-sign title="An equation-marked degree-two family realizes the sign"}

Let $\widehat V$ consist of a labelled ten-nodal sextic with a nonzero defining polynomial. On it take the double cover with the multiplication section given by that polynomial and the @{term:def:numerical-polarization} $\tilde h_{ij}$ of @lem:d2b-family-over-the-labelled-base(3). Then the monodromy of its $T_\Co$ local system is the full @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} and in particular contains $-\id$.
:::

::: {.proof}
The scalar-coordinate @{term:def:based-loop} of @prop:sign-is-a-loop-of-the-labelled-base acts as the deck sign. Forgetting the @{term:def:numerical-polarization} leaves the local system unchanged by @lem:d2b-forgets-to-d2a(1). The full @{term:def:codomain-of-a-map/image} on $\widehat V$ is proved in that proposition. The actual D2b stack contains this family and retains its covering @{term:def:endomorphism-monoid/involution}; its sign is also proved independently in @lem:d2b-sign-is-in-gamma-co-2.
:::

::: {.lemma #lem:d2b-sign-is-in-gamma-co-2 title="$-\id_{T_\Co}$ lies in $\Gamma_{\Co,2}$"}

Let $\Gamma_{\Co,2}$ be the universal anti-invariant @{term:def:transport-and-monodromy/monodromy-group} on $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ of @def:gamma-co-groups(5), with the relative Picard datum of @def:coble-family-degree-two. Then
$$
-\id_{T_\Co}\in\Gamma_{\Co,2}.
$$
:::

::: {.proof}

The covering @{term:def:endomorphism-monoid/involution} is an automorphism of every object. For an object $(\mcs\xrightarrow fY,\mcx\xrightarrow\pi\mcs,\iota,h)$ of $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$, the pair $(\id_\mcs,\iota)$ is an automorphism: $\pi\iota=\pi$, it @{term:def:commutative-diagram/commutes} with $\iota$, and it @{term:def:group-orbit/preserves} $h\in\operatorname{Pic}_{\mcs/Y}(Y)$ and $\tilde h=\pi^*h$. It is nonidentity, since the double cover has a nonempty ramification curve mapping isomorphically to its branch curve and its deck @{term:def:endomorphism-monoid/involution} is nontrivial. The deck automorphism acts identically on the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M$, so it also remains an automorphism when only $M$ is marked (@rmk:coble-labelled-versus-unlabelled(2)). It does not preserve a full cohomology marking, because its anti-invariant action is $-\id$, by @lem:d2-local-system(2)–(3). Thus the full-marking space of clause (1) therefore has no such inertia. The effective plane-presentation space and the cover-retaining $\mu_2$-gerbe above it are the distinct objects of @lem:d2a-moduli-stack.

*Its action on $T_\Co$ is $-\id$.* By @lem:d2-local-system(2)--(3) the local system $\bM$ has @{term:def:stalk/fibre} $M=f^*H^2(S)$, spanned by the classes of $f^*H,f^*E_1,\dots,f^*E_{10}$ and @{term:def:saturation/primitive} in $H^2(X,\ZZ)$, and $\bT=\bM^{\perp\bV}$ has @{term:def:base-scheme/fibre} $T_\Co=M^{\perp}$. By @prop:coble-cover-marking, restated as @ex:marked-classical-coble-cover, the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $H^2(X,\ZZ)^\iota$ is $M$ and $\iota$ acts on $T_\Co$ by $-\id$; explicitly, for $x\in T_\Co$ and $y\in M$ one has $\iota x\cdot y=x\cdot\iota y=0$, so $\iota x\in T_\Co$, and then $x+\iota x\in H^2(X,\ZZ)^\iota\cap T_\Co=M\cap M^\perp=0$.

The automorphism is a @{term:def:based-loop}, and the @{term:def:based-loop} acts as $-\id$. An automorphism of an object of a stack is an element of the inertia @{term:def:group/group} at that point, and the inertia @{term:def:group/group} of a topological stack maps to its fundamental @{term:def:group/group}: over the constant @{term:def:path-connectedness} at the point, with the automorphism as the endpoint identification, it gives the @{term:def:based-loop} $\omega_x(\gamma)$ of [@Noo05, Definition 17.2], whose action on a covering of stacks is computed in [@Noo05, §18.2, the paragraph before Lemma 18.14] as composition with $\gamma$; the @{term:def:transport-and-monodromy/monodromy-representation} of a local system on a topological stack is $\rho\colon\pi_1(X,x)\to\Aut(T)$ of @thm:monodromy-exact-sequence. A local system on a stack is a functor on its fundamental groupoid, so its @{term:def:transport-and-monodromy/monodromy-representation} assigns to this @{term:def:based-loop} the action of $\gamma$ on the @{term:def:base-scheme/fibre} (@def:geometric-monodromy, where the orbifold @{term:def:transport-and-monodromy/monodromy-group} is defined on the fundamental groupoid; the same principle is used in the proof of @thm:sign-is-isotropy, and @rmk:d2-marked-moduli-and-the-sign records the resulting gerbe structure for the @{term:def:marked-coble-cover/marked-coble-covers}). The same contribution is recorded for the local system of @{term:def:invariant_coinvariant_lattices/invariant-lattices} at @lem:coble-invariant-lattice-in-families(4), where an automorphism of an object acts on the @{term:def:base-scheme/fibre} and the @{term:def:transport-and-monodromy/monodromy-group} of the system on the stack contains its @{term:def:codomain-of-a-map/image}. With $\gamma=\iota$ that action is $-\id$ on $T_\Co$, so the @{term:def:codomain-of-a-map/image} of this @{term:def:based-loop} in $\Gamma_{\Co,2}$ is $-\id$.
:::

::: {.remark #rmk:d2b-sign-is-a-loop-of-a-family title="The loop is realised by a family over $\CC^*$"}

The inertia @{term:not:paths-of-a-groupoid-quotient/loop} of @lem:d2b-sign-is-in-gamma-co-2 is also the monodromy of a @{term:not:paths-of-a-groupoid-quotient/loop} of the @{term:def:base-scheme/base} of an object of @def:coble-family-degree-two. Let $S$ be a @{term:def:coble-surface} of @def:coble-moduli-functor, $\mcC\in\abs{-2K_S}$ its branch curve, $s$ a section of $\OO(-2K_S)$ with $\mcC=\theset{s=0}$, and $h$ a degree-$2$ @{term:def:numerical-polarization} of $S$ (@def:coble-polarization-classes), which exists for the classical members (@lem:d2b-family-over-the-labelled-base(2)). The double cover of $S$ branched along $\mcC$ is $\Spec_{\OO_S}\qty(\OO_S\oplus\OO_S(K_S))$ with the square of the second summand given by $s$ (@def:coble-moduli-functor, [@EV92, §3, Chapter I]). On $S\times\CC^*$ let $\mcx$ be the relative spectrum of the $\OO_{S\times\CC^*}$-algebra $\OO\oplus\OO(K_S)$ whose multiplication on the second summand is $t\,s$; then $\mcx\to S\times\CC^*$ is a @{term:def:flat-morphism/flat} @{term:def:projective-morphism-of-schemes/projective} family of $\mathrm{K3}$ covers branched along $\mcC\times\CC^*$, with covering @{term:def:endomorphism-monoid/involution} $\iota$, and with the constant section $\tilde h$ it is an object of @def:coble-family-degree-two over $\CC^*$. Over $t=u^2$ the @{term:def:base-scheme/fibre} is identified with the @{term:def:base-scheme/fibre} at $t=1$ by scaling the second summand by $u$, so the family is isotrivial, and a generator of $\pi_1(\CC^*)$ replaces $u$ by $-u$: its monodromy is the deck @{term:def:endomorphism-monoid/involution} $\iota$ of the @{term:def:base-scheme/fibre}, that is $-\id$ on $T_\Co$ (@prop:coble-cover-marking). The @{term:def:local-system-of-lattices} of this family is the @{term:def:pullback-of-local-system/pullback} of $\bT$ along the classifying map of the family to the moduli stack, so this @{term:not:paths-of-a-groupoid-quotient/loop} also has @{term:def:codomain-of-a-map/image} $-\id$ in $\Gamma_{\Co,2}$.
:::

::: {.proposition #prop:d2b-base-covers-delta title="The arithmetic degree-two period quotient is the normalization of the Heegner divisor"}
Put $H=R_{\gent}\cap\Orth^+(T_\Co)$. For the actual D2b stack of @def:coble-family-degree-two:

1. $\Gamma_{\Co,2}=H$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} map $D^+/\Gamma_{\Co,2}\to D^+/H$ is an @{term:def:isomorphism-of-objects/isomorphism} (also of the corresponding @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient stacks). Its @{term:def:index} and generic @{term:def:degree-of-finite-morphism/degree} are one.
2. There are no two distinct $\Gamma_{\Co,2}$-orbits in a single $H$-orbit.
3. $D^+/H$ is the @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization of $\Delta_2$, by @thm:normalization and @prop:gamma-co-images(3). The [exact]{.other-sense} actual classical @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} in the @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization is $D_{\mathrm{cl}}/H$ by @lem:d2-degree-two-base(2), with the wider smooth @{term:def:codomain-of-a-map/image} $(D^+\setminus Z_T)/H$. The point of $\Delta_2$ in @lem:d2-degree-two-base(4) has no smooth preimage on any branch.
:::

::: {.proof}
The @{term:def:group/group} equality is @thm:gamma-co-is-the-stack-monodromy, and the [exact]{.other-sense} @{term:def:codomain-of-a-map/image} and the counterexample are @lem:d2-degree-two-base(2), (4). A positive-square @{term:def:reflection-in-a-vector/reflection} in the @{term:def:discriminant-rep/discriminant-kernel} exchanges the two components and belongs to $R_{\gent}$ by @thm:coble-monodromy-versus-enriques(2), so the two-component @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient by $R_{\gent}$ is the single-component quotient by $H$. Equality of the subgroups proves (1)--(2). In particular $-\id_T\in\Gamma_{\Co,2}$, also independently proved by @lem:d2b-sign-is-in-gamma-co-2. For a finite-index $G\subseteq H$, the generic @{term:def:degree-of-finite-morphism/degree} of the @{term:def:hsd-arithmetic-subgroup/arithmetic} map $D^+/G\to D^+/H$ is $[H:G\{\pm\id\}]$, since the generic @{term:def:group-orbit/stabilizer} in $H$ is $\{\pm\id\}$. Thus it is $[H:G]$ when $-\id\in G$, and half that @{term:def:index} otherwise. For the actual @{term:def:group/group} $G=H$ the first case gives [degree]{.other-sense} one.
:::

::: {.proposition #prop:d2b-index-exact title="The degree-two index for the actual stack"}
In the notation of @def:gamma-co-groups,
$$
[R_{\gent}:\Gamma_{\Co,2}]=2,\qquad
[\Gamma_{\Co,2}:\widetilde\Orth^+(T_\Co)]=696\,729\,600,\qquad
[R_{\gent}:\widetilde\Orth^+(T_\Co)]=1\,393\,459\,200.
$$
The @{term:def:group/group} $\Gamma_{\Co,2}$ contains the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group}, and its discriminant @{term:def:codomain-of-a-map/image} is $P$.
:::

::: {.proof}
The actual equality with $R_{\gent}\cap\Orth^+(T_\Co)$ is @thm:gamma-co-is-the-stack-monodromy. By @prop:gamma-co-images(3), the full @{term:def:group/group} is the preimage of $P$, of order $696\,729\,600$. The positive-square @{term:def:reflection-in-a-vector/reflection} in the @{term:def:discriminant-rep/discriminant-kernel} supplies the other component coset (@thm:coble-monodromy-versus-enriques(2)), so restriction to the component-preserving subgroup leaves the discriminant @{term:def:codomain-of-a-map/image} unchanged. The indices follow by the @{term:def:group/group} @{term:def:isomorphism-of-objects/isomorphism} theorem.
:::

::: {.remark #rmk:d2-degree-two-vs-DK13 title="The moduli space $\mcm_\Co(2)$ of Dolgachev--Kondo"}

[@DK13, §8] assumes that $S$ is @{term:def:unnodal-coble-point-set/unnodal} and considers only the @{term:def:polarization/nondegenerate} degree-$2$ @{term:def:numerical-polarization/polarization} $h=[F_1+F_2]$: here $F_1,F_2$ are @{term:def:nef-cone/nef}, $F_i^2=0$ and $F_1\cdot F_2=1$. It writes $\mcm_\Co(2)$ for the resulting coarse moduli space, and its rational forgetful map $\Phi'\colon\mcm_\Co(2)\dashrightarrow\mcm_\Co$ has @{term:def:numerical-polarization/degree} $2^7\cdot17\cdot31$ [@DK13, §8]. The moduli problem in @def:coble-family-degree-two also permits [nodal]{.other-sense} @{term:def:coble-surface/coble-surfaces} and @{term:def:definiteness} @{term:def:nef-cone/nef-classes}.

By @lem:d2-degree-two-polarization the @{term:def:pullback-of-divisor/pullback} of $h_\Co=F_1+F_2$ has square $4$ and type $\Gamma_{\tilde h}=R_{\gent}$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient $D^+/H$ is the normalization of $\Delta_2$ by @lem:d2-degree-two-base(1), while @thm:coble-degree-two-torelli gives the [exact]{.other-sense} classical @{term:def:codomain-of-a-map/image} $D_{\mathrm{cl}}/H$ of the wider D2b problem. DK13's @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} is the further restriction of $D_{\mathrm{cl}}/H$ to @{term:def:unnodal-coble-point-set/unnodal-coble-surfaces} with this @{term:def:polarization/nondegenerate} @{term:def:numerical-polarization/polarization}.

The @{term:def:numerical-polarization/degree} of $\Phi'$ coincides with the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:index} $[\Orth(T_\Co):R_{\gent}]=67\,456$ of @prop:coble-degree-two-space(2). For the actual classical forgetful problem, @prop:coble-polarized-actual-period-loci gives the same generic @{term:def:degree-of-finite-morphism/degree}.
:::

::: {.remark #rmk:degree-two-two-meanings title="The meanings of degree $2$"}

1. The Coble @{term:def:numerical-polarization/polarization}. That of @def:coble-family-degree-two and of @def:coble-polarization-classes: a @{term:def:nef-cone/nef-class} $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$. The @{term:def:unnodal-coble-point-set/unnodal} @{term:def:polarization/nondegenerate} locus, with $h_\Co=F_1+F_2$, $F_i^2=0$ and $F_1\cdot F_2=1$, is the problem of [@DK13, §8]. For $H=R_{\gent}\cap\Orth^+(T_\Co)$, the normalization of the full Heegner divisor is the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient $D^+/H$; the [exact]{.other-sense} classical @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} is $D_{\mathrm{cl}}/H$, and the wider smooth @{term:def:codomain-of-a-map/image} is $(D^+\setminus Z_T)/H$ (@lem:d2-degree-two-base(1)--(3)).
2. *The Enriques-lattice class.* The @{term:def:pullback-of-divisor/pullback} $\tilde h=f^*h_\Co$ lies in the sublattice $f^*(K_S^\perp)\cong U(2)\oplus E_8(2)$ and has square $4$. After the integral normalization of @thm:gamma-co-is-the-stack-monodromy, it is the vector $h=e+f$ fixed in the abstract @{term:def:enriques-lattice} by [@AEGS25, Definitions 2.5--2.6]. For a @{term:def:polarization/nondegenerate} decomposition this identification is explicit in @lem:d2-degree-two-polarization(2)--(3). In the singular Enriques boundary construction this is the limiting @{term:def:numerical-polarization} label (@cor:coble-one-node-boundary-degree-two). The @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient $D^+/H$ maps finitely onto $\Delta_2$, with the actual classical and wider smooth @{term:def:period-map/period} @{term:def:codomain-of-a-map/images} specified in (1).
3. *The plane model.* The @{term:def:numerical-polarization/degree} is $H^2=2$ of the @{term:not:coble-ten-point-blowup/k3-double-cover} $X\to\PP^2$ itself, that is the statement that $X$ is a double plane whose branch sextic is $Z$ and whose Coble quotient is $S=\Bl_{10}\PP^2$ (@prop:coble-period-domain(1), @prop:coble-is-the-ten-nodal-sextic-type). Every classical @{term:def:coble-surface} has such a model, so this is the whole plane-presentation @{term:def:base-scheme/base} $B$.

The realization in (2) is in the singular boundary family of @thm:coble-equivariant-one-node-boundary. On the smooth Coble K3 cover, @lem:d2-degree-two-polarization(4) rules out a commuting automorphism whose @{term:def:invariant_coinvariant_lattices/invariant-lattice} is $f^*(K_S^\perp)$.
:::

::: {.remark #rmk:d2-what-is-open title="Presentation bases and period loci"}

1. The intrinsic @{term:def:hsd-period-domain/period} space and presentation families. The coarse variety $M_\Co$ of @not:coble-classical-moduli-space is distinct from $B_{\mathrm{pts}}=U/\PGL_3\cong B$. The latter carries the specified family of @lem:d2-unpolarised-family. The universal cover family on $\mathcal K^{\mathrm{an}}$ cannot descend to $M_\Co$: deck inertia would have to act trivially on a @{term:def:pullback-square} from a space, whereas it acts by $-\id$ on $T_\Co$. The actual plane-presentation @{term:def:codomain-of-a-map/images} and the universal @{term:def:codomain-of-a-map/image} are compared in @thm:gamma-co-is-stable and @thm:gamma-co-is-the-stack-monodromy.
2. The [comparison]{.other-sense} of the @{term:def:base-scheme/bases}. The map $B\to\bar B$ is the principal $S_{10}$-bundle of stacks of @lem:d2-labelling-cover; its coarse-space map is not a covering. The coarse space of $\bar B$ is $V/(\PGL_3\times S_{10})$. The map $B\to B_{\mathrm{pts}}$ forgets the sextic and is an @{term:def:isomorphism-of-objects/isomorphism} (@prop:coble-node-configuration-presentation). The map $\bar B\to M_\Co$ forgets the plane presentation of the blown-up surface; it has additional identifications, including those proved in @prop:coble-plane-model-comparison(3). The @{term:def:base-scheme/base} $B=V/\PGL_3$ has @{term:def:group/group} $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ and the unlabelled one $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, with $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ and $[\Gamma_{10A_1}:\widetilde\Orth^+(T_\Co)]=10!$ (@thm:gamma-co-is-stable(1), @lem:gamma-co-labelled-index, @thm:gamma-co-sextic-group(3)--(4)); both inclusions are open as equalities, at @qst:gamma-co-sign-is-realised.
3. @{term:def:ample-line-bundle/initial-ample} and @{term:def:nef-cone/nef-classes}. The degree-two @{term:def:numerical-polarization} on an @{term:def:enriques-surface} in [@AEGS25, §1] is @{term:def:ample-line-bundle}. The Coble class $h$ in @def:coble-family-degree-two satisfies $h\cdot C=-2h\cdot K_S=0$, so it is @{term:def:nef-cone/nef} and big but never @{term:def:ample-line-bundle} on the smooth surface (@prop:coble-relative-picard-cohomology(3)). Its degree-two problem also includes @{term:def:definiteness} @{term:def:nef-cone/nef-classes}, as in [@DK13, §7]; Sterk defines an almost @{term:def:numerical-polarization/polarization} of @{term:def:numerical-polarization/degree} two to be a @{term:def:nef-cone/nef} line bundle of self-intersection two on an @{term:def:enriques-surface} (see [@Ste91, §2]).
:::
