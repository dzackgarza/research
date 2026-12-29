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

::: {.proof}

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
On the eleven classes, $\varphi'([E_0]) = s_c(c) = -c = -\varphi([E_0])$, while $\varphi'([E_i]) = \varphi([E_i])$ for $i\ge1$, because $(e_i,c) = 0$: the classes $e_0,\dots,e_{10}$ are pairwise @{term:def:orthogonal-complement/orthogonal} (see [@DK13, §3]).
In particular $\varphi'\neq\varphi$.

No @{term:def:isomorphism-of-objects/isomorphism}.
Let $f\colon X\to X$ be biholomorphic with $f\circ\iota\circ f^{-1} = \iota$ and $\varphi\circ f^* = \varphi'$.
Then $\varphi\circ f^* = g\circ\varphi$, so $f^* = \varphi^{-1}\circ g\circ\varphi = G$, an @{term:def:endomorphism-monoid/involution} of $H^2(X,\bZ)$ acting as the @{term:def:reflection-in-a-vector/reflection} in the class $[E_0]$ on $\varphi^{-1}(S_\Co)$ and as the identity on $\varphi^{-1}(T_\Co)$.
The class $[E_0]$ is that of the curve $E_0 = f^{-1}(\tilde L)$, where $\tilde L$ is the @{term:def:strict-transform/proper-transform} of a line meeting $C$ in six points away from its nodes [@DK13, §3]: the double cover restricted to $\tilde L\cong\PP^1$ is branched at the six points of $\tilde L\intersect\tilde C$, since $\tilde C\cdot H = 6$, so $E_0$ is a smooth connected curve of genus $2$, of square $2$.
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

::: {.proof}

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

::: {.proof}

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
