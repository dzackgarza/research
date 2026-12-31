# Marked Coble covers and the period map {#sec-marked-coble-period}

::: {.definition #def:marked-coble-cover title="Marked Coble covers" defines="marked Coble cover; marked-coble-covers|marked Coble covers"}
A @{term:def:marked-coble-cover} is a triple $(X,\iota,\varphi)$ with $X$ a $K3$ surface, $\iota$ a nonsymplectic @{term:def:endomorphism-monoid/involution} whose quotient is a @{term:def:coble-surface} of @def:coble-moduli-functor, and $\varphi\colon H^2(X,\bZ)\isoto\lkt$ an isometry with
$$
\varphi\circ\iota^*\circ\varphi^{-1} = \rho,
$$
where $\rho\in\Orth(\lkt)$ is $+\id$ on $S_\Co = \generators{2}\oplus\generators{-2}^{\oplus10}$ and $-\id$ on $T_\Co$; this is the notion of @rmk:marked-coble-covers-after-huybrechts, whose $\rho$ is written $I_\Co$ below.
:::

::: {.example #ex:marked-classical-coble-cover title="The classical marked Coble cover"}
For the classical Coble cover of [@DK13, §3], that is for the double cover $X\to S$ of the blowup $S$ of $\PP^2$ at the ten nodes of an @{term:def:irreducible-closed-subset/irreducible} plane sextic branched along the @{term:def:strict-transform/proper-transform} of the sextic, the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $H^2(X,\bZ)^\iota$ is $S_\Co$, spanned by the classes $e_0 = f^*H$ and $e_i = f^*E_i$ of the @{term:def:pullback-of-divisor/pullbacks} of a line and of the $i$-th exceptional curve, and its @{term:def:orthogonal-complement/orthogonal-complement} is $T_\Co$, with $\iota$ acting by $+\id$ on $S_\Co$ and by $-\id$ on $T_\Co$ (@prop:coble-cover-marking).
   The eleven classes are those of pairwise @{term:def:orthogonal-complement/orthogonal} divisors of squares $2,-2,\dots,-2$ [@DK13, §3], hence of type $(1,1)$; a holomorphic $2$-form is @{term:def:orthogonal-complement/orthogonal} to $H^{1,1}(X)$, so $H^{2,0}(X)\subseteq T_\Co\tensor_\bZ\bC$.
:::

::: {.definition #def:marked-coble-cover-period title="Period of a marked Coble cover" defines="period of a marked Coble cover; period|period; periods"}
The @{term:def:marked-coble-cover-period/period} of $(X,\iota,\varphi)$ is the point $\varphi_\bC(H^{2,0}(X))$ of the @{term:def:hsd-period-domain/period-domain} $\bD(T_\Co)$ of @def:type-iv-period-domain, the value of the @{term:def:period-map/period-map} $\mathcal P_\Co$ of @rmk:marked-coble-covers-after-huybrechts.
:::

::: {.definition #def:marked-coble-cover-isomorphism title="Isomorphisms of marked Coble covers" defines="isomorphism of marked Coble covers; isomorphism|isomorphism; isomorphisms"}
An @{term:def:marked-coble-cover-isomorphism/isomorphism} of @{term:def:marked-coble-cover/marked-coble-covers} $(X,\iota,\varphi)\to(X',\iota',\varphi')$ is a biholomorphic map $f\colon X\to X'$ with $f\circ\iota\circ f^{-1} = \iota'$ and $\varphi\circ f^* = \varphi'$.
:::

By @ex:marked-classical-coble-cover and @prop:coble-cover-marking the @{term:def:lattice/lattice} $S_\Co\perp T_\Co$ has finite @{term:def:index} in $\lkt$, its gluing subgroup is the graph of the anti-isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ with $q_{T_\Co}\circ\gamma_\Co = -q_{S_\Co}$, and both @{term:def:metric-dual/discriminant-groups} are $2$-elementary of order $2^{11}$ (@prop:theta-co-exists, @prop:coble-period-domain(2)).
An isometry of $S_\Co$ acting trivially on $A_{S_\Co}$ therefore extends to $\lkt$ as $+\id$ on $T_\Co$, and an isometry of $T_\Co$ acting trivially on $A_{T_\Co}$ extends as $+\id$ on $S_\Co$ (@thm:automorphism-lifting-criterion).
In particular, $-\id_{S_\Co}$ extends to $\theta_\Co$ because $A_{S_\Co}$ is $2$-elementary (@prop:theta-co-exists).

::: {.proposition #prop:marked-coble-period-not-injective title="The period does not determine a marked Coble cover"}

There are @{term:def:marked-coble-cover/marked-coble-covers} $(X,\iota,\varphi)$ and $(X,\iota,\varphi')$ on one Coble cover, with
$$
\varphi'([E_0]) = -\varphi([E_0]),\qquad \varphi'([E_i]) = \varphi([E_i]) \quad (i = 1,\dots,10),
$$
and with $\varphi'_\bC(H^{2,0}(X)) = \varphi_\bC(H^{2,0}(X))$ as points of $\bD(T_\Co)$, that are not isomorphic in the sense of @def:marked-coble-cover-isomorphism.

:::

::: {.proof proves="prop:marked-coble-period-not-injective"}

*The isometry.*
Let $(X,\iota,\varphi)$ be a @{term:def:marked-coble-cover} of the classical kind, @ex:marked-classical-coble-cover, and put $c\definedas\varphi([E_0])\in S_\Co$, a class of square $2$.
Let $s_c\in\Orth(S_\Co)$ be the @{term:def:reflection-in-a-vector/reflection} in $c$.
For $x\in S_\Co^\#$ one has $s_c(x) = x-(x,c)c$, and $(x,c)\in\bZ$, so $s_c(x)\in x+S_\Co$: the @{term:def:reflection-in-a-vector/reflection} acts trivially on $A_{S_\Co}$.
Hence $s_c\perp\id_{T_\Co}$ @{term:def:group-orbit/preserves} the gluing subgroup, and it extends to an isometry $g\in\Orth(\lkt)$ with $\restrictionof{g}{S_\Co} = s_c$ and $\restrictionof{g}{T_\Co} = \id_{T_\Co}$ (@thm:automorphism-lifting-criterion).
The isometry $g$ @{term:def:group-orbit/preserves} each of the two summands $S_\Co$ and $T_\Co$, so it @{term:def:commutative-diagram/commutes} with $I_\Co$, which is $+\id$ on the first and $-\id$ on the second.

*The second marking.*
Put $\varphi'\definedas g\circ\varphi$.
It is an isometry $H^2(X,\bZ)\isoto\lkt$, and it conjugates $\iota^*$ to $g\circ I_\Co\circ g^{-1} = I_\Co$.
Its @{term:def:marked-coble-cover-period/period} is $\varphi'_\bC(\omega_X) = g_\bC(\varphi_\bC(\omega_X)) = \varphi_\bC(\omega_X)$ for a holomorphic $2$-form $\omega_X$, because $g$ is the identity on $T_\Co\tensor_\bZ\bC$ and $\varphi_\bC(\omega_X)$ lies there by @ex:marked-classical-coble-cover.
On the eleven classes, $\varphi'([E_0]) = s_c(c) = -c = -\varphi([E_0])$, while $\varphi'([E_i]) = \varphi([E_i])$ for $i\ge1$, because $(e_i,c) = 0$: the classes $e_0,\dots,e_{10}$ are pairwise @{term:def:orthogonal-complement/orthogonal} (see [@DK13, §3, double cover and classes $e_i$ preceding Proposition 3.2]).
In particular $\varphi'\neq\varphi$.

No @{term:def:isomorphism-of-objects/isomorphism}.
Let $f\colon X\to X$ be biholomorphic with $f\circ\iota\circ f^{-1} = \iota$ and $\varphi\circ f^* = \varphi'$.
Then $\varphi\circ f^* = g\circ\varphi$, so $f^* = \varphi^{-1}\circ g\circ\varphi = G$, an @{term:def:endomorphism-monoid/involution} of $H^2(X,\bZ)$ acting as the @{term:def:reflection-in-a-vector/reflection} in the class $[E_0]$ on $\varphi^{-1}(S_\Co)$ and as the identity on $\varphi^{-1}(T_\Co)$.
The class $[E_0]$ is that of the curve $E_0 = f^{-1}(\tilde L)$, where $\tilde L$ is the @{term:def:strict-transform/proper-transform} of a line meeting $C$ in six points away from its nodes [@DK13, §3, double cover and classes $e_i$ preceding Proposition 3.2]: the double cover restricted to $\tilde L\cong\PP^1$ is branched at the six points of $\tilde L\intersect\tilde C$, since $\tilde C\cdot H = 6$, so $E_0$ is a smooth connected curve of genus $2$, of square $2$.
Let $A$ be an @{term:def:ample-line-bundle/ample-class} on $X$.
An @{term:def:ample-line-bundle/ample-class} pairs positively with every curve of a @{term:def:smooth-projective-surface} (see [@Huy16, Ch. 8, §1, Theorem 1.2]), hence with every nonzero effective divisor, which is a sum of curves; applied to the @{term:def:ample-line-bundle/ample-class} $f^*(A)$ this gives $f^*(A)\cdot[E_0]>0$.
On the other hand $f^*(A)\cdot[E_0] = A\cdot f_*([E_0]) = A\cdot G^{-1}([E_0]) = -A\cdot[E_0]<0$, since $G([E_0]) = -[E_0]$ and $G^{-1} = G$.
This is a contradiction, so no such $f$ exists.

:::

::: {.remark #rmk:marked-coble-period-scope title="Invariant classes and chambers"}

1. The two marked covers differ by the @{term:def:reflection-in-a-vector/reflection} in $c = \varphi([E_0])$, because $c$ lies in $S_\Co$ and the @{term:def:reflection-in-a-vector/reflection} acts trivially on $T_\Co$.
   The failure is the standard one for marked $K3$ surfaces, whose @{term:def:period-map/period-map} is generically and not globally @{term:def:injective-map/injective} (see [@Huy16, Ch. 7, §2, Prop. 2.2; Ch. 7, §5, Cor. 5.1]); what a Coble cover adds is the eleven classes, and the counterexample moves the class of $E_0$, the only one of the eleven of positive square.
2. The @{term:def:reflection-in-a-vector/reflection} $s_c$ reverses the sign of the pairing with $c$, so it exchanges the two components of the @{term:not:reflection-groups-sign-convention/positive-cone} of $\Pic(X)\tensor\RR$ and cannot preserve the chamber of $X$.
   The two marked covers therefore have different chambers. Equal @{term:def:marked-coble-cover-period/periods} and equal full Kähler chambers imply a unique marked @{term:def:marked-coble-cover-isomorphism/isomorphism} (@lem:pseudo-ample-injectivity-from-the-chamber); equality of invariant chambers alone does not suffice (@thm:coble-chamber-stack-presentations(3)).

:::

## Periods of marked covers

::: {.theorem #thm:coble-period-surjectivity title="Every period off $Z$ is the period of a marked Coble cover"}
Fix a @{term:def:primitive-embedding} $M\oplus T_\Co\subset\lkt$ with $M=\generators{2}\oplus\generators{-2}^{\oplus10}$ and $T_\Co=M^{\perp\lkt}$ (@prop:coble-period-domain), and put
$$\sigma\definedas\id_M\oplus(-\id_{T_\Co})\in\Orth(\lkt),\qquad
\Omega\definedas\theset{[\omega]\in\PP(T_\Co\tensor\CC)\ :\ \omega^2=0,\ \omega\cdot\bar\omega>0},\qquad
Z_\Omega\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(\delta^{\perp}\intersect\Omega),$$
with $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$.

Let $\pi\in\Omega\sm Z_\Omega$. Then there are a $\mathrm{K3}$ surface $X$, a marking $\varphi\colon H^2(X,\ZZ)\iso\lkt$ with $\varphi_\CC\qty(H^{2,0}(X))=\pi$, and an @{term:def:endomorphism-monoid/involution} $\iota$ of $X$ with $\iota^*=\varphi^{-1}\sigma\varphi$, such that:

1. $\iota$ is nonsymplectic, and $\Fix(\iota)$ is one smooth rational curve $R$.
2. $S\definedas X/\iota$ is a [nonsingular]{.other-sense} @{term:def:projective-variety/projective} rational surface. The quotient map $p\colon X\to S$ is the double cover branched along $C\definedas p(R)$, a smooth rational curve with $C^2=-4$, and $K_S^2=-1$.
3. $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{C}$. So $S$ is a @{term:def:coble-surface} in the sense of [@DK13, §3, definition of Coble surfaces following Proposition 3.1] whose anti-bicanonical system is a single smooth curve, and $(S,\ p,\ \iota)$ is an object of $\mcM_\Co$ over a point (@def:coble-moduli-functor).

Moreover:

4. *(Which markings.)* Let $(X,\varphi)$ be any marked $\mathrm{K3}$ surface with @{term:def:period-map/period} $\pi\in\Omega\sm Z_\Omega$, and let $\mathcal K_X$ be its Kähler @{term:def:closed-cone/cone}. Then $\varphi^{-1}\sigma\varphi$ is induced by an automorphism of $X$ if and only if $\varphi(\mathcal K_X)\intersect\qty(M\tensor\RR)\neq\emptyset$. For every such $(X,\varphi)$ the conclusions 1--3 hold.
5. *(Necessity.)* If $(X,\iota)$ is a $\mathrm{K3}$ surface with an @{term:def:endomorphism-monoid/involution} and $\varphi$ is a marking with $\iota^*=\varphi^{-1}\sigma\varphi$, then the @{term:def:period-map/period} $\varphi_\CC\qty(H^{2,0}(X))$ lies in $\Omega\sm Z_\Omega$.

So the set of @{term:def:period-map/periods} of @{term:def:marked-coble-cover/marked-coble-covers} is exactly $\Omega\sm Z_\Omega$.
:::

::: {.proof proves="thm:coble-period-surjectivity"}
The @{term:def:endomorphism-monoid/involution} of the @{term:def:lattice/lattice}. The @{term:def:group/group} $\lkt/(M\oplus T_\Co)$ is a subgroup of $A_M\oplus A_{T_\Co}$, and both summands are $2$-elementary, so $\id_M\oplus(-\id_{T_\Co})$ acts on $A_M\oplus A_{T_\Co}$ as the identity and @{term:def:group-orbit/preserves} $\lkt$. This is the @{term:def:endomorphism-monoid/involution} of [@AN06, §2.3] and [@AE22, §2A].

Step 1: a [marked surface]{.other-sense} with @{term:def:period-map/period} $\pi$ and a prescribed chamber. The point $\pi$ lies in the @{term:def:hsd-period-domain/period-domain} of $\lkt$, so by the surjectivity of the @{term:def:period-map/period-map} (see [@Huy16, Theorem 7.4.1]) there is a marked $\mathrm{K3}$ surface $(X,\varphi_0)$ with @{term:def:period-map/period} $\pi$. Put
$$N_\pi\definedas\pi^{\perp}\intersect\lkt,\qquad V_\pi\definedas\pi^{\perp}\intersect\qty(\lkt\tensor\RR),\qquad \Delta_\pi\definedas\theset{\delta\in N_\pi:\delta^2=-2}.$$
Then $\varphi_0(\operatorname{NS}(X))=N_\pi$ by the Lefschetz $(1,1)$-theorem [@AEH24, §2A], $\varphi_0\qty(H^{1,1}(X,\RR))=V_\pi$, and $V_\pi$ has @{term:def:signature} $(1,19)$ [@AEH24, §2B]. The set of vectors of positive square in $V_\pi$ has two components $P_\pi$ and $-P_\pi$. A *chamber* is a connected component of $\qty(P_\pi\sqcup-P_\pi)\sm\bigcup_{\delta\in\Delta_\pi}\delta^{\perp}$ [@AEH24, §2B, (1)].

The @{term:def:codomain-of-a-map/image} $\varphi_0(\mathcal K_X)$ is a chamber. Indeed, let $\mathcal C_X\subset H^{1,1}(X,\RR)$ be the @{term:not:reflection-groups-sign-convention/positive-cone}. For a class $\delta\in\operatorname{NS}(X)$ with $\delta^2=-2$, one of $\pm\delta$ is effective by the Riemann--Roch theorem [@AN06, §2.3], so a Kähler class is nonzero on $\delta$; hence $\mathcal K_X$, which is connected, lies in one connected component $\mathcal C_0$ of $\mathcal C_X\sm\bigcup\delta^{\perp}$. For a smooth rational curve $E\subset X$ the class $[E]$ has square $-2$, so $\alpha\mapsto\alpha\cdot E$ has no zero on $\mathcal C_0$; it is positive on $\mathcal K_X\subseteq\mathcal C_0$, hence positive on $\mathcal C_0$. By the description of the Kähler @{term:def:closed-cone/cone} (see [@Huy16, Theorem 8.5.2]), $\mathcal C_0\subseteq\mathcal K_X$. So $\mathcal K_X=\mathcal C_0$.

Let $\mathcal C$ be any chamber. The @{term:def:weyl-group} $W_X$, generated by the @{term:def:reflection-in-a-vector/reflections} in the classes of square $-2$ of $\operatorname{NS}(X)$, acts simply transitively on the set of chambers of $\mathcal C_X$ [@Huy16, Proposition 8.5.5], and $-\id$ exchanges $\mathcal C_X$ and $-\mathcal C_X$. So there are $w\in W_X$ and $\epsilon\in\theset{\pm1}$ with $\epsilon\,\varphi_0\qty(w(\mathcal K_X))=\mathcal C$. Put $\varphi\definedas\epsilon\,\varphi_0\circ w$. It is a marking of $X$ with $\varphi(\mathcal K_X)=\mathcal C$. Its @{term:def:period-map/period} is $\pi$: each @{term:def:reflection-in-a-vector/reflection} of $W_X$ is the identity on $H^{2,0}(X)$ [@Huy16, §8.5.2], and $\epsilon$ acts trivially on $\PP(\lkt\tensor\CC)$.

*Step 2: a chamber that meets $M\tensor\RR$.* The space $M\tensor\RR$ lies in $V_\pi$, because $M\perp T_\Co$ and $\pi\in\PP(T_\Co\tensor\CC)$; it has @{term:def:signature} $(1,10)$, so its set $P^M$ of vectors of positive square is open and nonempty in it. Let $\delta\in\Delta_\pi$. If $M\tensor\RR\subseteq\delta^{\perp}$, then $\delta\in M^{\perp\lkt}=T_\Co$, so $\delta\in\Delta(T_\Co)$ and $\delta\perp\pi$, that is $\pi\in Z_\Omega$, which is excluded. Hence $\delta^{\perp}\intersect\qty(M\tensor\RR)$ is a proper linear subspace of $M\tensor\RR$ for every $\delta\in\Delta_\pi$. The set $\Delta_\pi$ is countable, and a countable union of proper linear subspaces has empty interior. So there is $h\in P^M$ with $h\cdot\delta\neq0$ for all $\delta\in\Delta_\pi$, and $h$ lies in exactly one chamber $\mathcal C_h$.

This step uses only that no element of $\Delta_\pi$ lies in $T_\Co$. An element of $\Delta_\pi$ outside $M\cup T_\Co$ is allowed: its hyperplane meets $M\tensor\RR$ in a proper subspace and subdivides the chambers, and it does not obstruct the argument.

Step 3: $\sigma$ is induced by an @{term:def:endomorphism-monoid/involution}. By step 1 take $\varphi$ with $\varphi(\mathcal K_X)=\mathcal C_h$, and put $\sigma_X\definedas\varphi^{-1}\sigma\varphi$. It is a @{term:not:k3-automorphism-data/hodge-isometry} of $H^2(X,\ZZ)$, because $\sigma$ acts on $T_\Co\tensor\CC$ as $-1$ and so fixes the point $\pi$. The class $\kappa\definedas\varphi^{-1}(h)$ is a Kähler class, and $\sigma_X(\kappa)=\kappa$ because $h\in M\tensor\RR$. So $\sigma_X(\mathcal K_X)\intersect\mathcal K_X\neq\emptyset$, and by the global Torelli theorem [@Huy16, Theorem 7.5.3] there is a unique automorphism $\iota$ of $X$ with $\iota^*=\sigma_X$. Then $(\iota^2)^*=\id$, so $\iota^2=\id$ [@Huy16, Proposition 15.2.1], and $\iota\neq\id$. It acts on $H^{2,0}(X)$ as $-1$, so it is nonsymplectic.

*Step 4: the fixed locus.* The @{term:def:invariant_coinvariant_lattices/invariant-lattice} $H^2(X,\ZZ)^{\iota}=\varphi^{-1}(M)$ has @{term:def:rank-of-free-module/rank} $r=11$ and @{term:def:metric-dual/discriminant-group} $(\ZZ/2)^{11}$, so $a=11$. Since $(r,a)$ is neither $(10,8)$ nor $(10,10)$, the fixed locus is $C_g+E_1+\dots+E_k$, a disjoint union of a @{term:def:regular-scheme/nonsingular} curve of genus $g=(22-r-a)/2$ and $k=(r-a)/2$ [nonsingular]{.other-sense} rational curves [@AN06, §2.3; @AE22, §2A, (1)]. Here $g=0$ and $k=0$: the fixed locus is one smooth rational curve $R$. This is 1.

*Step 5: the quotient.* The pair $\qty(S=X/\iota,\ C=p(R))$ is a right DPN pair [@AN06, §2.1]: $S$ is a @{term:def:smooth-projective-surface/nonsingular-projective-surface} with $q(S)=0$, and $C\in\abs{-2K_S}$ is [nonsingular]{.other-sense} [@AN06, Definition 2.1]; since $C\neq\emptyset$, $S$ is rational [@AN06, §2.1]; and $p$ is a double cover branched along $C$, given by a line bundle $L^{-1}$ on $S$ with $L^{-2}\cong\OO_S(C)$ and $p^*L^{-1}\sim R$ [@AN06, §2.1]. The Picard @{term:def:group/group} of a rational surface has no @{term:def:torsion-module/torsion}, so $L^{-1}=-K_S$: $p$ is the double cover branched along $C$ defined by $-K_S$, and $p^*(-K_S)\sim R$. The map $p$ restricts to an @{term:def:isomorphism-of-objects/isomorphism} $R\to C$, so $C$ is a smooth rational curve. From $p^*C=2R$, $(p^*C)^2=2C^2$ and $R^2=-2$ one gets $C^2=-4$, and $C\sim-2K_S$ gives $K_S^2=-1$. This is 2.

*Step 6: the anti-canonical systems.* @{term:def:pullback-of-divisor/initial-pullback} of sections is an injection $H^0\qty(S,\OO_S(C))\injects H^0\qty(X,\OO_X(2R))$. Let $D\in\abs{2R}$. Then $D\cdot R=-4<0$, so $R$ is a component of $D$; and $(D-R)\cdot R=-2<0$, so $R$ is a component of $D-R$; then $D-2R$ is effective and linearly equivalent to $0$, so $D=2R$. Hence $h^0\qty(X,\OO_X(2R))=1$, so $h^0\qty(S,\OO_S(-2K_S))=1$ and $\abs{-2K_S}=\theset{C}$. If $D'\in\abs{-K_S}$, then $2D'\in\abs{-2K_S}$, so $2D'=C$; this is impossible because $C$ is reduced. Hence $\abs{-K_S}=\emptyset$. So $S$ is a [nonsingular]{.other-sense} @{term:def:projective-variety/projective} rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}\neq\emptyset$, which is the definition of a @{term:def:coble-surface} (see [@DK13, §3, definition of Coble surfaces following Proposition 3.1]), and $\abs{-2K_S}$ is the single smooth curve $C$. The triple $(S,p,\iota)$ meets the three clauses of @def:coble-moduli-functor over a point: $p$ is the double cover branched along $C$ defined by $-K_S$, and $\iota$ is its covering @{term:def:endomorphism-monoid/involution}. This is 3.

*Proof of 4.* If $\varphi(\mathcal K_X)$ contains a point $h\in M\tensor\RR$, then step 3 applies to this $\varphi$ and gives $\iota$; steps 4--6 use only $\iota^*=\varphi^{-1}\sigma\varphi$. Conversely, let $\varphi^{-1}\sigma\varphi=\iota^*$ for an automorphism $\iota$, and let $\kappa\in\mathcal K_X$. An automorphism @{term:def:group-orbit/preserves} the Kähler @{term:def:closed-cone/cone}, which is convex, so $\kappa+\iota^*\kappa\in\mathcal K_X$; this class is $\iota^*$-invariant, so $\varphi(\kappa+\iota^*\kappa)$ is $\sigma$-invariant and lies in $M\tensor\RR$.

*Proof of 5.* Let $\delta\in\Delta(T_\Co)$ be @{term:def:orthogonal-complement/orthogonal} to the @{term:def:period-map/period}. Then $\varphi^{-1}(\delta)\in\operatorname{NS}(X)$ has square $-2$, so one of $\pm\varphi^{-1}(\delta)$ is effective, and $\iota^*$ maps it to its negative. An automorphism maps effective classes to effective classes, and a nonzero class and its negative are not both effective, because a Kähler class is positive on every effective class. So no such $\delta$ exists [@AN06, §2.3].
:::

::: {.proposition #prop:the-coble-locus-in-the-period-domain title="The smooth Coble period locus"}
Let $\bD=\bD(T_\Co)^+$, let $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$, and let
$$Z\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(H_\delta\intersect\bD),\qquad H_\delta=\theset{\pi\in\bD:\delta\perp\pi}.$$
Then:

1. $Z$ is a @{term:def:closed-analytic-subset} of $\bD$, locally finite: every compact $K\subset\bD$ meets $H_\delta$ for only finitely many $\delta\in\Delta(T_\Co)$.
2. For $\pi\in\bD\sm Z$ the [marked surface]{.other-sense} $X_\pi$ is a labelled Coble cover.
3. For $\pi\in Z$ the [marked surface]{.other-sense} $X_\pi$ is *not* a Coble cover: the class $\delta$ is algebraic of type $(1,1)$ on $X_\pi$ and $\sigma=\id_M\oplus(-\id_{T_\Co})$ acts on it as $-1$, so $\sigma$ is not an automorphism.
4. The @{term:def:period-map/periods} realized by Coble covers are exactly $\bD\sm Z$, an open connected subset. The D2a @{term:def:base-scheme/base} $B$ removes a strictly larger arrangement (@rmk:two-arrangements-two-bases).
:::

::: {.proof proves="prop:the-coble-locus-in-the-period-domain"}
1. *Local finiteness.* Let $K\subset\bD$ be compact. A @{term:def:period-map/period} in $K$ is a positive $2$-plane, and the family of these is bounded; choose $\pi_0\in\bD$ and let $\beta$ be the @{term:def:definiteness/positive-definite} form $\beta(x)=-(x,x)_{\pi_0^{\perp}}+(x,x)_{\pi_0}$ on $T_\Co\otimes\RR$. On the compact $K$ the forms $\beta_\pi$ obtained by replacing $\pi_0$ by $\pi$ are uniformly equivalent to $\beta$: there is $c>0$ with $c^{-1}\beta\le\beta_\pi\le c\beta$ for all $\pi\in K$. If $\delta\perp\pi$ then $\delta\in\pi^{\perp}$, so $\beta_\pi(\delta)=-|\delta|^2$ and the uniform [equivalence]{.other-sense} gives $\beta(\delta)\le c\,\beta_\pi(\delta)=c\abs{\delta}^2$. Since $\Delta(T_\Co)$ is discrete in $T_\Co\otimes\RR$ and $\beta$ is @{term:def:definiteness/positive-definite}, the set of $\delta$ with $\beta(\delta)$ bounded is finite. So only finitely many hyperplanes meet $K$, and $Z$ is @{term:def:closed-subset/closed} and analytic.
2. This is @thm:coble-period-surjectivity: for $\pi\notin Z$ a marking with @{term:def:period-map/period} $\pi$ exists for which $\sigma$ is induced by an @{term:def:endomorphism-monoid/involution}, its fixed locus is one smooth rational curve, and the quotient is a @{term:def:coble-surface} whose anti-bicanonical system is a single smooth curve, with $X$ as its double cover. The marking is one whose Kähler chamber meets $M\tensor\RR$ (@thm:coble-period-surjectivity(4)); a $(-2)$-class of $\pi^{\perp}$ need not lie in $M$, and the proof does not use that. Here *labelled* means that the surface carries the isometry $\restrictionof{\varphi^{-1}}{M}$ of $M$ onto its @{term:def:invariant_coinvariant_lattices/invariant-lattice}; the theorem does not show that the ten classes $e_1,\dots,e_{10}$ are the classes of exceptional curves of a plane model (@rmk:coble-period-surjectivity-sources).
3. If $\pi\in H_\delta$ then $\delta\in(\pi^{\perp}\intersect T_\Co)$ is of type $(1,1)$, hence algebraic on $X_\pi$; $\sigma$ acts on it as $-1$. An automorphism of a $\mathrm{K3}$ surface @{term:def:group-orbit/preserves} the effective @{term:def:closed-cone/cone}, but $\delta$ and $-\delta$ cannot both be effective for $\delta^2=-2$, so a $\sigma$ realising the isometry would send an effective class to an anti-effective one, which no automorphism does. So $\sigma$ is not an automorphism and $X_\pi$ is not a Coble cover.
4. The locus follows from (2) and (3). For connectedness, cover a @{term:def:path-connectedness} between two of its points in $\bD$ by a finite chain of coordinate balls, choosing transition points outside $Z$ in the successive overlaps. In each ball the complex line through two consecutive points meets the proper @{term:def:closed-analytic-subset/analytic-subset} $Z$ in a discrete set, since the line contains a point outside $Z$. A segment with small detours around these points lies in the complement. Concatenation gives a @{term:def:path-connectedness} in $\bD\setminus Z$.
:::

This connectedness argument also applies in @thm:gamma-co-is-full.

The arrangement is countable and locally finite, hence @{term:def:closed-subset/closed} analytic. Its complement is therefore open. The arrangement $\calH_T$ in [@YZZ25, Theorem 3.4] is compared with $Z$ in @rmk:two-arrangements-two-bases.

So $\Omega$ is the set $\Omega_{T_\Co}$ of @def:type-iv-period-domain, with both components, and the $Z$ of @prop:the-coble-locus-in-the-period-domain is $Z_\Omega\intersect\bD(T_\Co)^+$.

::: {.remark #rmk:coble-period-surjectivity-sources title="Sources for period surjectivity"}
For a finite-order isometry $\rho$ of $\lkt$, [@AEH24, Lemma 2.6] identifies a $\rho$-marking by the conditions $x\in\mathbb D_\rho\sm\Delta_\rho$ and existence of an @{term:def:ample-line-bundle/ample-class} in the @{term:def:invariant_coinvariant_lattices/invariant-lattice}. Its proof constructs, at each such @{term:def:period-map/period}, a chamber meeting that @{term:def:lattice/lattice}. For $\rho=\sigma$, these are $\Omega$ and $Z_\Omega$; [@AN06, §2.3] gives the same involution-lifting criterion when the @{term:def:orthogonal-complement/orthogonal-complement} of the @{term:def:invariant_coinvariant_lattices/invariant-lattice} in the Picard @{term:def:lattice/lattice} contains no $(-2)$-class. The proof above gives this construction from the stated results of [@Huy16]. The fixed locus and rational quotient for $(r,a,\delta)=(11,11,1)$ are given in [@AN06, §§2.1, 2.3] and [@AE22, §2A].

The classical moduli space is an open subset of $\mathcal D(N)/\Orth(N)$ by [@DK13, Proposition 3.2, printed p. 513]; that paper restricts to blow-ups of ten distinct nodes and does not identify the open subset. Every surface here admits a plane model with ten double-point centres (@thm:coble-smooth-antibicanonical-is-a-plane-blowup), which are ten distinct nodes precisely on the classical open dense substack (@thm:coble-classical-substack-is-open-dense-and-proper).

The @{term:def:base-scheme/fibre} of the full marked @{term:def:period-map/period-map} consists of the Kähler chambers meeting $M_\RR$ and need not be a point. The chamber statement is the corrected one of [@AEH24, Lemma 2.6]; [@AEH24, Remark 2.10] identifies the defect in [@Dol96, Theorem 3.1].
:::

::: {.remark #rmk:two-arrangements-two-bases title="The smooth-cover and plane-model arrangements"}


$Z$ is the union of the hyperplanes of the $(-2)$-vectors of $T_\Co$ (@prop:the-coble-locus-in-the-period-domain). Its complement is the set of @{term:def:period-map/periods} realised by some Coble cover, because the criterion for the marking's @{term:def:endomorphism-monoid/involution} to be an automorphism is that no $(-2)$-class of $T_\Co$ become algebraic.
The D2a arrangement $\calH_T$ is strictly larger. Its components arise from the classes $\gamma$ with $\gamma^2\in\set{-2,-4,-6,-8}$ in @lem:d2-arrangement-classes, and a family member [degenerates]{.other-sense} along these divisors (@lem:d2-vanishing-reflections(2)). The @{term:def:base-scheme/base} $B$ is the labelled moduli space of @lem:d2a-family-is-yzz, with classifying map of @lem:d2a-period-map. Its arrangement is defined by that family.

Thus the D2a family gives a proper open locus among smooth Coble covers: it removes $\calH_T$, whereas smooth covers have @{term:def:period-map/periods} in $\bD\sm Z$.

For a compact set of positive @{term:def:period-map/period} planes, the negative forms on their @{term:def:orthogonal-complement/orthogonal-complements} have a uniform positive lower bound relative to a fixed @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}. A vector $\delta$ with $\delta^2=-2$ @{term:def:orthogonal-complement/orthogonal} to one of these planes therefore has uniformly bounded @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}. Only finitely many integral vectors satisfy that bound, proving local finiteness of $Z$, as in @prop:the-coble-locus-in-the-period-domain.
:::

## Markings and stabilizers

::: {.lemma #lem:period-stabiliser-finite title="The stabiliser of a period point in the orthogonal group of the lattice is finite"}

Let $T$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$ and $P\subset T\tensor\RR$ a @{term:def:definiteness/positive-definite} $2$-plane (a point of $\bD(T)$). Then
$$
\Stab_{\Orth(T)}(P)=\theset{g\in\Orth(T)\mid g(P)=P}
$$
is finite.
:::

::: {.proof proves="lem:period-stabiliser-finite"}

An isometry of $T$ acts on $T\tensor\RR$ preserving the form, and $\Orth(T)$ is a discrete subgroup of the Lie @{term:def:real-lie-group/group} $\Orth(T\tensor\RR)$: a neighbourhood of the identity in the latter contains no non-identity @{term:def:lattice/lattice} isometry, because such an isometry would move some @{term:def:lattice/lattice} vector by less than its [length]{.other-sense}. An element of the stabiliser @{term:def:group-orbit/preserves} $P$ and therefore its @{term:def:orthogonal-complement/orthogonal-complement} $P^{\perp T\tensor\RR}$, which is @{term:def:definiteness/negative-definite} of dimension $n$; so the stabiliser maps to the compact @{term:def:group/group} $\Orth(P)\times\Orth(P^{\perp})$, injectively, because an isometry fixing $P$ and $P^{\perp}$ pointwise is the identity. The matrices in this compact @{term:def:group/group} have bounded entries in an integral @{term:def:based-module}, so its integral subgroup is finite.
:::

Write $\mcM^{\varphi}_\Co$ for the groupoid whose objects are the @{term:def:marked-coble-cover/marked-coble-covers} of @def:marked-coble-cover and whose @{term:def:cells/morphisms} are the @{term:def:marked-coble-cover-isomorphism/isomorphisms} of @def:marked-coble-cover-isomorphism.

::: {.lemma #lem:phi-marked-objects-and-automorphisms title="A $\varphi$-marked Coble cover: the involution is determined by the marking, and every object is rigid"}

Let $(X,\iota,\varphi)$ be a @{term:def:marked-coble-cover} of @def:marked-coble-cover and let
$$\Gamma_\rho\definedas\theset{\gamma\in\Orth(\lkt)\mid\gamma\rho\gamma^{-1}=\rho}$$
be the centraliser of $\rho$ in $\Orth(\lkt)$. Then:

1. The @{term:def:endomorphism-monoid/involution} is determined by the marking. $\iota^*=\varphi^{-1}\circ\rho\circ\varphi$, and this is the only @{term:def:endomorphism-monoid/involution} of $X$ with that action on $H^2(X,\bZ)$: if $\iota_1^*=\iota_2^*$ then $(\iota_2^{-1}\iota_1)^*=\id$, so $\iota_2^{-1}\iota_1=\id$ [@PS24, Lemma 19.2.4].
2. The @{term:def:endomorphism-monoid/involution} is not an automorphism of the marked object. $\iota$ is a nontrivial automorphism of $X$, and it fails the marking condition of @def:marked-coble-cover-isomorphism: $\varphi\circ\iota^*=\rho\circ\varphi\neq\varphi$, since $\rho=-\id$ on $T_\Co$ and $T_\Co\neq0$. So the isotropy of a $\varphi$-marked object does not contain $\iota$, in contrast with that of a labelled object, whose isotropy contains $\theset{\id,\iota}$ (@rmk:coble-labelled-versus-unlabelled(1)).
3. *Rigidity.* $\Aut(X,\iota,\varphi)=\theset{\id}$: an automorphism $f$ with $\varphi\circ f^*=\varphi$ has $f^*=\id$ because $\varphi$ is an @{term:def:isomorphism-of-objects/isomorphism}, and then $f=\id$ [@PS24, Lemma 19.2.4]. Two @{term:def:isomorphism-of-objects/isomorphisms} between the same pair of objects coincide whenever both exist, $g^{-1}f$ being an automorphism of the @{term:def:globular-boundary}. So $\mcM^{\varphi}_\Co$ is a discrete groupoid: every set of @{term:def:cells/morphisms} between two objects is empty or a singleton.
4. The markings of one cover, and the @{term:def:marked-coble-cover-period/period}. For a fixed $(X,\iota)$ the markings $\varphi$ with $\varphi\iota^*\varphi^{-1}=\rho$ form a torsor under $\Gamma_\rho$, acting by $\varphi\mapsto\gamma\circ\varphi$. Since $\rho$ is $+\id$ on $S_\Co$ and $-\id$ on $T_\Co$, an element of $\Gamma_\rho$ @{term:def:group-orbit/preserves} each summand, $\gamma=\gamma_S\perp\gamma_T$, and the pairs occurring are those with $\gamma_T\circ\gamma_\Co=\gamma_\Co\circ\gamma_S$ for the gluing isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ of the paragraph above. The @{term:def:marked-coble-cover-period/period} of $\gamma\circ\varphi$ is
$$\qty(\gamma\circ\varphi)_\bC\qty(H^{2,0}(X))=\gamma_{\bC}\qty(\pi)=\gamma_{T,\bC}(\pi),\qquad \pi\definedas\varphi_\bC\qty(H^{2,0}(X)),$$
because $\pi\subseteq T_\Co\tensor\bC$: $\iota$ is nonsymplectic, so $\iota^*\omega=-\omega$ for a holomorphic $2$-form, and $-\omega$ lies in the $(-1)$-eigenspace of $\iota^*$, which $\varphi_\bC$ carries to the $(-1)$-eigenspace of $\rho$ (@def:marked-coble-cover). So the @{term:def:marked-coble-cover-period/period} depends on the marking only through $\gamma_T$, and two markings of one surface $(X,\iota)$ have the same @{term:def:period-map/period} exactly when they differ by an element of $\Gamma_\rho$ whose $T_\Co$-component lies in $\Stab_{\Orth(T_\Co)}(\pi)$, a finite @{term:def:group/group} (@lem:period-stabiliser-finite).
:::

::: {.proof proves="lem:phi-marked-objects-and-automorphisms"}

1. is the defining equation of @def:marked-coble-cover read for $\iota^*$, and the uniqueness the cited injection.
2. is $\varphi\circ\iota^*\circ\varphi^{-1}=\rho$ rearranged, with $\rho\neq\id$ on $T_\Co$ by @prop:coble-period-domain(2).
3. is the computation displayed, with the injection $g\mapsto g^*$ of [@PS24, Lemma 19.2.4] applied twice: once to $f$ and once to a quotient $g^{-1}f$ of two @{term:def:isomorphism-of-objects/isomorphisms} with the same @{term:def:codomain-of-a-map/source}.
4. $(\gamma\circ\varphi)\iota^*(\gamma\circ\varphi)^{-1}=\gamma\rho\gamma^{-1}=\rho$ shows that $\Gamma_\rho$ acts on markings, and $\gamma\circ\varphi=\varphi$ gives $\gamma=\id$, so the action is @{term:def:free-group-action/free}; for two markings of one $(X,\iota)$ the element $\gamma=\varphi'\circ\varphi^{-1}$ satisfies $\gamma\rho\gamma^{-1}=\rho$, so the action is transitive. The projection $\gamma\mapsto(\gamma_S,\gamma_T)$ is @{term:def:injective-map/injective} because $\gamma$ @{term:def:group-orbit/preserves} each eigenspace @{term:def:lattice/lattice} of $\rho$ and $S_\Co\oplus T_\Co$ spans $\lkt$ rationally; an isometry of $\lkt$ preserving both summands is the same thing as a pair of isometries of $S_\Co$ and $T_\Co$ preserving the gluing subgroup $h$ of @def:gluing-datum-of-a-pair, which is the graph of an isometry $A_{S_\Co}\iso A_{T_\Co}(-1)$ — the graph of $\gamma_\Co$ in the display above — that is the condition displayed. The @{term:def:marked-coble-cover-period/period} computation is $\gamma\circ\varphi$ applied to a holomorphic form, and $\gamma_\bC(\pi)=\gamma_{T,\bC}(\pi)$ because $\pi$ lies in the second summand. The last sentence is that computation together with $\Stab_{\Orth(T_\Co)}(\pi)$ being finite (@lem:period-stabiliser-finite, whose hypothesis holds at the @{term:def:signature} $(2,9)$ of $T_\Co$, @prop:coble-period-domain(2)) intersected with the @{term:def:codomain-of-a-map/image} of $\Gamma_\rho$.

:::

::: {.proposition #prop:phi-marked-is-not-the-period-domain title="The period map of the $\varphi$-marked Coble covers is essentially surjective and faithful, and not full: it is not an equivalence onto the period domain"}

Let $\bD\definedas\bD(T_\Co)^+$, let $Z$ be the $(-2)$-arrangement of @prop:the-coble-locus-in-the-period-domain and $U\definedas\bD\sm Z$, and let
$$\mathcal P_\Co\colon\mcM^{\varphi}_\Co\too U,\qquad (X,\iota,\varphi)\longmapsto\varphi_\bC\qty(H^{2,0}(X)),$$
be the @{term:def:period-map/period-map} of @def:marked-coble-cover-period. Then:

1. *It is essentially surjective.* For $\pi\in U$ there are $X$, an isometry $\varphi\colon H^2(X,\bZ)\isoto\lkt$ with $\varphi_\bC\qty(H^{2,0}(X))=\pi$, and an @{term:def:endomorphism-monoid/involution} $\iota$ with $\iota^*=\varphi^{-1}\rho\varphi$ whose fixed locus is one smooth rational curve and whose quotient is a @{term:def:coble-surface} of @def:coble-moduli-functor (@thm:coble-period-surjectivity). So $(X,\iota,\varphi)$ is an object of $\mcM^{\varphi}_\Co$ with @{term:def:marked-coble-cover-period/period} $\pi$.
2. It is @{term:def:faithful-functor/faithful}. Both sides have at most one @{term:def:cells/morphism} between two objects: on the @{term:def:codomain-of-a-map/target} $U$ is a set, and on the @{term:def:codomain-of-a-map/source} this is @lem:phi-marked-objects-and-automorphisms(3).
3. *It is not full.* By @prop:marked-coble-period-not-injective there are two objects with the same @{term:def:marked-coble-cover-period/period} and no @{term:def:isomorphism-of-objects/isomorphism} between them, while the @{term:def:codomain-of-a-map/target} has the identity of that @{term:def:marked-coble-cover-period/period} as its only endomorphism.
4. It is not an @{term:def:equivalence-of-objects}: a @{term:def:marked-coble-cover} is not determined up to @{term:def:marked-coble-cover-isomorphism/isomorphism} by its @{term:def:marked-coble-cover-period/period}, and the @{term:def:period-map/period-map} is not an @{term:def:equivalence-of-objects} onto the @{term:def:hsd-period-domain/period-domain} minus the arrangement. The counterexample is the pair of @prop:marked-coble-period-not-injective; in the notation of @lem:phi-marked-objects-and-automorphisms(4) its two markings differ by $s_{\varphi([E_0])}\perp\id_{T_\Co}\in\Gamma_\rho$, whose $T_\Co$-component is the identity, so the two lie in one $\Gamma_\rho$-orbit and have the same @{term:def:marked-coble-cover-period/period}, and no @{term:def:isomorphism-of-objects/isomorphism} exists.
:::

::: {.proof proves="prop:phi-marked-is-not-the-period-domain"}

1. is @thm:coble-period-surjectivity with $\sigma=\rho$ (@def:marked-coble-cover), its clauses (1)--(3) being exactly the remaining conditions of @def:marked-coble-cover on the quotient, and $\varphi_\CC\qty(H^{2,0}(X))=\pi$ the definition of the @{term:def:marked-coble-cover-period/period}.
2. is @lem:phi-marked-objects-and-automorphisms(3) on the @{term:def:codomain-of-a-map/source} and the discreteness of a set on the @{term:def:codomain-of-a-map/target}.
3. is @prop:marked-coble-period-not-injective: its two objects have equal @{term:def:marked-coble-cover-period/periods} by its own display, and are not isomorphic in the sense of @def:marked-coble-cover-isomorphism, which is the notion of @{term:def:cells/morphism} of the @{term:def:globular-boundary}; a functor that is an @{term:def:equivalence-of-objects} is full, and fullness at that pair would produce such an @{term:def:isomorphism-of-objects/isomorphism}.
4. An @{term:def:equivalence-of-objects} is full, @{term:def:faithful-functor/faithful} and essentially surjective; (1)--(3) give the first two and deny the third.

:::

::: {.remark #rmk:phi-marked-what-is-decided title="Periods, chambers, and labelled covers"}

1. The @{term:def:period-map/period-map} $\mathcal P_\Co\colon\mcM^{\varphi}_\Co\to\bD(T_\Co)^+\sm Z$ is essentially surjective and @{term:def:faithful-functor/faithful}, and not full (@prop:phi-marked-is-not-the-period-domain).
   The @{term:def:marked-coble-cover-period/period} @{term:def:landing-factorization/lands-in} the full @{term:def:hsd-period-domain/period-domain} $\Omega$ of both components (@thm:coble-period-surjectivity(5)), of which $\bD(T_\Co)^+$ is one; the counterexample's two objects have one and the same @{term:def:period-map/period-point}, so the choice of component does not enter the refutation.
2. A groupoid whose @{term:def:endomorphism-monoid/automorphism-groups} are all trivial is equivalent to its set of @{term:def:isomorphism-of-objects/isomorphism} classes, the inclusion of a skeleton being an @{term:def:equivalence-of-objects}, so an @{term:def:equivalence-of-objects} of bare groupoids between $\mcM^{\varphi}_\Co$ and the points of $U$ would assert only that two sets have the same cardinality. The analytic functor over complex spaces is @{term:def:classifying-object/represented} by the fine marked space $M_\rho$ of @rmk:marked-coble-covers-after-huybrechts.
3. Full Kähler chambers determine marked covers with a given @{term:def:marked-coble-cover-period/period}; invariant chambers alone do not (@rmk:marked-coble-period-scope).
4. The eleven-class-labelled stack $\mcM^{\mathrm{lab}}_\Co$ is a different object, whose isotropy contains $\theset{\id,\iota}$ at every object where a $\varphi$-marked object has isotropy $\theset{\id}$ (@lem:phi-marked-objects-and-automorphisms(2)--(3)). The unmarked @{term:def:period-map/period-map} is treated in @prop:no-identification-with-the-period-domain(3).
:::

::: {.theorem #thm:coble-torelli-for-pairs title="Torelli for the pair, and the period map of the Coble stack on the whole Coble locus"}

Let $(X,\iota)$ and $(X',\iota')$ be the $\mathrm{K3}$ double covers of two @{term:def:coble-surface/coble-surfaces}, with $\iota,\iota'$ the covering @{term:def:endomorphism-monoid/involutions}, $S_\Co\subseteq\Pic(X)$ and $S_\Co\subseteq\Pic(X')$ the @{term:def:invariant_coinvariant_lattices/invariant-lattices}, and $T_\Co=S_\Co^{\perp\lkt}$ (@prop:coble-period-domain). Suppose their @{term:def:period-map/periods} in $F_S=(\bD_S-\Delta)/\Gamma_\rho$ coincide, that is there is a @{term:not:k3-automorphism-data/hodge-isometry} $\varphi\colon H^2(X,\ZZ)\iso H^2(X',\ZZ)$ with $\varphi\iota=\iota'\varphi$.

1. There is an element $u$ of the @{term:def:group/group} $W(-2)(\Pic(X'))$ generated by the @{term:def:reflection-in-a-vector/reflections} in the $(-2)$-classes of $\Pic(X')$, commuting with $\iota'$, and an @{term:def:isomorphism-of-objects/isomorphism} of pairs $f\colon(X',\iota')\iso(X,\iota)$ with $f^*=u\varphi$ — after replacing $\varphi$ by $-\varphi$, which represents the same @{term:def:period-map/period}. In particular two @{term:def:coble-surface/coble-surfaces} whose @{term:def:period-map/periods} coincide are isomorphic.
2. Hence $\mcM_\Co\to F_S$ is bijective on @{term:def:isomorphism-of-objects/isomorphism} classes over $\CC$ on the @{term:def:codomain-of-a-map/image} of $\bD(T_\Co)\sm Z$, with no hypothesis on $\Pic$. That @{term:def:codomain-of-a-map/image} is all of $F_S$: the @{term:def:period-map/periods} realised by some Coble cover are exactly $\bD(T_\Co)\sm Z$ (@prop:the-coble-locus-in-the-period-domain(4)), and $F_S$ is the quotient of that set by $\Gamma_\rho$, the two components of $\Omega_{T_\Co}$ having one quotient by @lem:period-quotient-full-domain because the restriction of $\Gamma_\rho$ contains the @{term:def:reflection-in-a-vector/reflection} in the positive square-two vector of $T_\Co$ (see @prop:gamma-co-reflective-set(2)), extended by the identity on $M$ through the discriminant gluing. It exchanges the two @{term:def:hsd-period-domain/period} components; $-\id$ fixes each [projective]{.other-sense} @{term:def:period-map/period} and does not exchange them. Thus $F_S$ is the full separated @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}.
:::

::: {.proof proves="thm:coble-torelli-for-pairs"}

1. *The element $u$.* A @{term:def:coble-surface} is @{term:def:projective-variety/projective} (@def:coble-family-unpolarized), so $X$ and $X'$ are @{term:def:projective-variety/projective} $\mathrm{K3}$ surfaces. A class $\xi\in\Pic(X)$ of square $-2$ has $\varphi(\xi)\in\Pic(X')$ of square $-2$, so $\varphi$ carries the @{term:def:reflection-in-a-vector/reflection} hyperplanes of $\Pic(X)\tensor\RR$ onto those of $\Pic(X')\tensor\RR$, hence @{term:def:weyl-chamber/weyl-chambers} onto @{term:def:weyl-chamber/weyl-chambers}, a @{term:def:weyl-chamber} being "A connected component of the complement of the union of all @{term:def:reflection-in-a-vector/reflection} hyperplanes in $C_{V_{\mathbb R}}$" [@PS24, §17.2]. The @{term:def:ample-cone} is one: [@PS24, Proposition 19.1.3(2)] says "If $X$ is @{term:def:projective-variety/projective}, the closure of the @{term:def:ample-cone} is a @{term:def:fundamental-domain} for the action of the @{term:def:weyl-group} $\mathsf W^-(X)$ on the intersection of the @{term:not:reflection-groups-sign-convention/positive-cone} with $\mathsf{NS}(X)\otimes\mathbb R$", and [@PS24, Proposition 17.2.5(3)] says "$\mathsf W(L)$ acts simply transitively on root @{term:def:root-system-base/bases} and on @{term:def:weyl-chamber/weyl-chambers}". So there is a unique $u\in W(-2)(\Pic(X'))$ carrying the @{term:def:ample-cone} of $X$ onto that of $X'$; the uniqueness is the "simply", and [@PS24, proof of Corollary 19.2.3] states it in this form: "For a unique element $w\in\mathsf W^-(X)$, $\pm w\circ\gamma(\kappa)\in\mathsf C_X^{\mathrm{Kah}}$".
   The component of the @{term:not:reflection-groups-sign-convention/positive-cone}. That presupposes that $\varphi$ of the @{term:def:ample-cone} of $X$ and the @{term:def:ample-cone} of $X'$ lie in one component of the @{term:not:reflection-groups-sign-convention/positive-cone} of $\Pic(X')\tensor\RR$, and this is @{term:def:free-module/free}: $-\id\in\Gamma_\rho$, since $\rho(-\id)=(-\id)\rho$, and $-\id$ acts trivially on $\bD_S$, so $-\varphi$ is a @{term:not:k3-automorphism-data/hodge-isometry} commuting with the @{term:def:endomorphism-monoid/involutions} and representing the same @{term:def:period-map/period} — [@PS24, §19.2] records that "two markings $\varphi,\varphi'$ give the same @{term:def:period-map/period-point} in case the markings are opposite, i.e., $\varphi'=-\varphi$". Nor does a @{term:def:reflection-in-a-vector/reflection} reach the other component: [@PS24, §19.1] records that "The @{term:def:group/group} $\mathsf W^-(X)$ acts on $H^{1,1}_{\mathbb R}(X)$ and by (16.3) it @{term:def:group-orbit/preserves} the @{term:not:reflection-groups-sign-convention/positive-cone}". So, replacing $\varphi$ by $-\varphi$ if necessary, the two @{term:def:ample-cone/ample-cones} lie in one component and $u$ exists.
   It is fixed by the @{term:def:endomorphism-monoid/involution}. Conjugation by $\iota'$ @{term:def:group-orbit/preserves} $W(-2)(\Pic(X'))$, since $s_{\iota'(\xi)}=\iota' s_\xi\iota'$ and $\iota'(\xi)^2=\xi^2$; and, writing $\mathcal A_X$ and $\mathcal A_{X'}$ for the @{term:def:ample-cone/ample-cones},
$$(\iota' u\iota')\varphi(\mathcal A_X)=\iota' u(\iota'\varphi(\mathcal A_X))=\iota' u(\varphi\iota(\mathcal A_X))=\iota' u\varphi(\mathcal A_X)=\iota'\mathcal A_{X'}=\mathcal A_{X'},$$
using $\iota'\varphi=\varphi\iota$, that an automorphism @{term:def:group-orbit/preserves} the @{term:def:ample-cone}, and $u\varphi(\mathcal A_X)=\mathcal A_{X'}$. By uniqueness $\iota' u\iota'=u$: the element $u$ @{term:def:commutative-diagram/commutes} with $\iota'$, and then $u\varphi$ @{term:def:commutative-diagram/commutes} with $\iota$ and $\iota'$.
   The @{term:def:isomorphism-of-objects/isomorphism} of pairs. $u\varphi$ sends an @{term:def:ample-line-bundle/ample-class} of $X$ to an @{term:def:ample-line-bundle/ample-class} of $X'$. [@PS24, Theorem 19.2.2] states: "Let $X$ be a $\mathrm K3$ surface and $\gamma$ an isometry of $H^2(X,\mathbb Z)$. Then there exists a unique automorphism of $X$ inducing $\gamma$ if and only if the following conditions hold simultaneously: the complexification $\gamma_{\mathbb C}$ of $\gamma$ @{term:def:group-orbit/preserves} the Hodge decomposition, or, equivalently, $\gamma_{\mathbb C}$ @{term:def:group-orbit/preserves} the line spanned by the holomorphic $2$-form; $\gamma_{\mathbb R}$ @{term:def:group-orbit/preserves} the Kähler @{term:def:closed-cone/cone}, or equivalently (by Proposition 19.1.3), sends some Kähler class to a Kähler class." To apply it to two surfaces take an @{term:def:isomorphism-of-objects/isomorphism} $f_0\colon X'\iso X$ — one exists, since a marking $\alpha$ of $X$ and the marking $\alpha\circ(u\varphi)^{-1}$ of $X'$ have the same @{term:def:period-map/period-point} and [@PS24, Theorem 19.2.1(1)] says "Two $\mathrm K3$-surfaces are isomorphic if and only if there are markings such that the corresponding @{term:def:period-map/period-points} are the same" — and put $\gamma\definedas u\varphi\circ(f_0^*)^{-1}\in\Orth(H^2(X',\ZZ))$. Both conditions hold for $\gamma$: it @{term:def:group-orbit/preserves} the Hodge decomposition, $\varphi$ and $u$ being Hodge isometries, and it sends an @{term:def:ample-line-bundle/ample-class} of $X'$ to an @{term:def:ample-line-bundle/ample-class} of $X'$, hence some Kähler class to a Kähler class, [@PS24, §19.1] recording that "If $X$ is @{term:def:projective-variety/projective}, the @{term:def:ample-line-bundle/ample-classes} belong to the Kähler @{term:def:closed-cone/cone}". So $\gamma=g^*$ for a unique $g\in\Aut(X')$, and $f\definedas f_0\circ g\colon X'\iso X$ has $f^*=u\varphi$. As $(u\varphi)\iota=\iota'(u\varphi)$, the @{term:def:isomorphism-of-objects/isomorphism} $f$ carries $\iota'$ to $\iota$: it is an @{term:def:isomorphism-of-objects/isomorphism} of pairs.

2. By 1, two covers with @{term:def:period-map/periods} in one $\Gamma_\rho$-orbit are isomorphic as pairs at every @{term:def:period-map/period} of the Coble locus, and conversely an @{term:def:isomorphism-of-objects/isomorphism} of pairs $\psi$ has $\psi^*$ a @{term:not:k3-automorphism-data/hodge-isometry} commuting with the @{term:def:endomorphism-monoid/involutions}, so the two @{term:def:period-map/periods} coincide. The @{term:def:period-map/periods} of Coble covers fill exactly $\bD(T_\Co)\sm Z$ (@prop:the-coble-locus-in-the-period-domain(4)), whose @{term:def:codomain-of-a-map/image} in $F_S$ is the Coble locus.
:::

The distinction between the separated @{term:def:hsd-period-domain/period} quotient and the nonseparated coarse quotient of the analytic stack is made precise in @thm:coble-chamber-stack-presentations(4).

::: {.theorem #thm:coble-isom-sheaf-representable title="The analytic isomorphism sheaf of two Coble families is representable"}

Let $\xi=(S\to T,\ \pi\colon X\to S,\ \iota)$ and $\eta=(S'\to T,\ \pi'\colon X'\to S',\ \iota')$ be objects of $\mcM_\Co$ over a complex space $T$ (@def:coble-moduli-functor). Then the sheaf $\operatorname{Isom}(\xi,\eta)$, whose value on an open $U\subseteq T$ is the set of @{term:def:isomorphism-of-objects/isomorphisms} $\xi|_U\iso\eta|_U$, is @{term:def:representable-morphism/representable} by a complex space over $T$. Locally on $T$ it is a countable disjoint union of @{term:def:locally-closed-subset/locally-closed} analytic agreement loci. This is an analytic representability statement, not representability of an algebraic-space diagonal.
:::

::: {.proof proves="thm:coble-isom-sheaf-representable"}

1. *Reduction to the covers.* An @{term:def:isomorphism-of-objects/isomorphism} $\xi\iso\eta$ over $T$ is a pair $(f,g)$ with $f\colon S\iso S'$ and $g\colon X\iso X'$ @{term:def:isomorphism-of-objects/isomorphisms} over $T$, $\pi'g=f\pi$ and $g\iota=\iota'g$; and $g$ determines $f$, as the map induced on the quotients. Thus $\operatorname{Isom}(\xi,\eta)$ is the sheaf $\operatorname{Isom}_\iota(X,X')$ of $\iota$-equivariant @{term:def:isomorphism-of-objects/isomorphisms}, and it suffices to represent that sheaf.

2. *The agreement loci on a trivializing open.* Take an open $T_a\subseteq T$ on which the two cohomology local systems are trivial, and choose global $\rho$-markings
$$\alpha_a\colon R^2(X/T_a)_*\underline\ZZ\iso\underline\Lambda,\qquad \beta_a\colon R^2(X'/T_a)_*\underline\ZZ\iso\underline\Lambda,$$
so that $\alpha_a\iota^*\alpha_a^{-1}=\rho=\beta_a(\iota')^*\beta_a^{-1}$. Such choices exist by trivializing at one @{term:def:base-scheme/fibre} and using constancy of the @{term:def:endomorphism-monoid/involution} on the local system. Put
$$\Gamma_\rho=\theset{\gamma\in\Orth(\Lambda)\mid \gamma\rho=\rho\gamma}.$$
For each $\psi\in\Gamma_\rho$, $\psi\alpha_a$ is again a $\rho$-marking of $X|_{T_a}$. Let
$$h_{a,\psi}\colon T_a\to M_\rho,\qquad k_a\colon T_a\to M_\rho$$
be the classifying maps of $(X,\psi\alpha_a)$ and $(X',\beta_a)$ into the fine moduli space $M_\rho$ of [@AEH24, Definition 2.2 and Lemma 2.7]. Define $E_{a,\psi}=\operatorname{Eq}(h_{a,\psi},k_a)$. It is the @{term:def:codomain-of-a-map/inverse-image} of the diagonal of $M_\rho$, hence a @{term:def:locally-closed-subset/locally-closed}, not @{term:def:closed-subset/closed} in general, analytic subspace of $T_a$; non-Hausdorffness of $M_\rho$ does not make the diagonal @{term:def:closed-subset/closed}. Put $I_a=\coprod_{\psi\in\Gamma_\rho}E_{a,\psi}$, with its natural map to $T_a$.

3. *Sections over an arbitrary open $U\subseteq T_a$.* A section $s\colon U\to I_a$ determines the clopen pieces $U_\psi=s^{-1}(E_{a,\psi})$. On $U_\psi$ it gives $h_{a,\psi}=k_a$; the universal property of $M_\rho$ gives a unique @{term:def:isomorphism-of-objects/isomorphism} $g_\psi\colon X|_{U_\psi}\iso X'|_{U_\psi}$ with $(\psi\alpha_a)g_\psi^*=\beta_a$. Both markings conjugate the @{term:def:endomorphism-monoid/involutions} to $\rho$, so $g_\psi$ is equivariant and induces an @{term:def:isomorphism-of-objects/isomorphism} of the quotient Coble objects. These @{term:def:isomorphism-of-objects/isomorphisms} agree on overlaps and therefore glue to one equivariant @{term:def:isomorphism-of-objects/isomorphism} $g$ over $U$. Conversely, an equivariant $g$ determines an automorphism $\beta_a(g^*)^{-1}\alpha_a^{-1}$ of the constant sheaf $\underline\Lambda$ on $U$, hence a locally constant, not necessarily globally constant, element $\psi$ of $\Gamma_\rho$. Put $U_\psi=\theset{u\in U\mid\psi_u=\psi}$ for each $\psi\in\Gamma_\rho$. These are disjoint clopen pieces covering $U$; on $U_\psi$ the relation $(\psi\alpha_a)g^*=\beta_a$ gives exactly the equality of classifying maps $h_{a,\psi}=k_a$, hence a map $U_\psi\to E_{a,\psi}$. Together they form $s\colon U\to I_a$. These constructions are inverse and natural in $U$:
$$\operatorname{Hom}_{T_a}(U,I_a)\cong\operatorname{Isom}_\iota(X|_U,X'|_U).$$
Thus $I_a$ represents the restricted sheaf. The set $\Gamma_\rho$ is countable, so $I_a$ is a countable disjoint union.

4. *Local-on-$T$ descent and gluing.* Choose such opens $T_a$ covering $T$. On $T_{ab}=T_a\cap T_b$, both $I_a|_{T_{ab}}$ and $I_b|_{T_{ab}}$ represent the same restriction of $\operatorname{Isom}_\iota(X,X')$. Yoneda therefore gives a [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} $\theta_{ab}\colon I_a|_{T_{ab}}\iso I_b|_{T_{ab}}$ over $T_{ab}$, characterized by the section bijections of 3. The cocycle identity $\theta_{bc}\theta_{ab}=\theta_{ac}$ holds on triple overlaps because it holds on sections over every open there. Gluing the complex spaces $I_a$ and their projections gives one complex space $I\to T$; its sections over every open $U\subseteq T$ are the $\iota$-equivariant @{term:def:isomorphism-of-objects/isomorphisms} over $U$, so $I$ represents $\operatorname{Isom}(\xi,\eta)$.

5. *No restriction of the locus.* The trivializations in 2 are choices on an open cover of $T$, not conditions on either object. Every object of the wider functor, including the non-classical Coble objects, admits local $\rho$-markings by @thm:coble-period-surjectivity(4)--(5). The proof therefore covers all of $\mcM_\Co$. It constructs only the analytic diagonal above.
:::

::: {.theorem #thm:coble-atlas title="The fine analytic marked moduli and its smooth presentation"}

Let $N_\Co=M_\rho$ be the fine moduli space of @{term:def:marked-coble-cover/marked-coble-covers} of @rmk:marked-coble-covers-after-huybrechts, and let $\pi_N\colon N_\Co\to\mcM_\Co$ forget the marking. Then:

1. $N_\Co$ is a non-Hausdorff complex manifold and its universal $\rho$-marked $\mathrm{K3}$ family has a global @{term:def:endomorphism-monoid/involution} and a universal quotient family of Coble covers, over arbitrary complex-space @{term:def:base-scheme/bases};
2. $\pi_N$ is @{term:def:representable-morphism/representable} in the analytic category, and for an object $\xi$ over a complex space $T$ the @{term:def:base-scheme/base-change} $N_\Co\times_{\mcM_\Co}T\to T$ is the sheaf of $\rho$-markings of $\xi$, a locally constant $\Gamma_\rho$-torsor and hence a covering; consequently $\pi_N$ is smooth and essentially surjective;
3. these are analytic presentation statements. The algebraicity and Deligne--Mumford property of the algebraic cover stack $\mathcal K$ are proved separately by @prop:coble-cover-stackification-algebraic and @prop:coble-cover-stackification-dm, with the [comparison]{.other-sense} of algebraic functors in @rmk:coble-moduli-functor-five-clauses(3)--(4). The analytic atlas in (2) is not a @{term:def:scheme-as-lrs/scheme} atlas for that algebraic statement.
:::

::: {.proof proves="thm:coble-atlas"}

1. This is @rmk:marked-coble-covers-after-huybrechts: [@AEH24, Definition 2.2 and Lemma 2.7] supplies the fine $\rho$-marked family, and the relative quotient construction there identifies it with the @{term:def:classifying-object/universal-family} of the whole Coble functor.

2. For every open $U\subseteq T$, a point of the fibre-product sheaf is a pair $(h,\alpha)$ with $h\colon U\to N_\Co$ and $\alpha\colon h^*\xi_N\iso\xi|_U$, where $\xi_N$ is the universal Coble object and $\varphi_N$ its universal marking. Transport gives the $\rho$-marking $\alpha_*(h^*\varphi_N)$ of $\xi|_U$. Conversely, a $\rho$-marking of $\xi|_U$ gives a classifying map $h$ and, by the fine universal property, a unique $\alpha$. Hence
$$(N_\Co\times_{\mcM_\Co}T)(U)\cong\theset{\text{$\rho$-markings of $\xi|_U$}},$$
an @{term:def:isomorphism-of-objects/isomorphism} of sheaves. On an open $T_0$ where the cohomology local system is trivial, one marking $\varphi_0$ exists; every other marking is $\gamma\varphi_0$ for a unique section $\gamma$ of the constant sheaf $\underline{\Gamma_\rho}$, so the sheaf of markings is a $\underline{\Gamma_\rho}$-torsor. It is @{term:def:classifying-object/represented} by $\Gamma_\rho\times T_0\to T_0$, with $\Gamma_\rho$ discrete: sections over a disconnected open have locally constant, possibly different, values on different components. Thus the @{term:def:base-scheme/base-change} is a covering. Every @{term:def:base-scheme/fibre} admits a marking by @thm:coble-period-surjectivity(4), so the covering is surjective. A surjective local analytic @{term:def:isomorphism-of-objects/isomorphism} is smooth and essentially surjective.

3. @thm:coble-isom-sheaf-representable represents the analytic Isom sheaf by a complex space, and $N_\Co$ is a complex manifold. The algebraic-space diagonal and smooth @{term:def:scheme-as-lrs/scheme} atlas required by [@stacks-026O] are constructed in @prop:coble-cover-stackification-algebraic; @prop:coble-cover-stackification-dm proves that diagonal unramified. The analytic construction in (1)--(2) includes both classical and non-classical objects.
:::
