# The classical Coble substack and the plane-model groupoid {#sec-coble-classical-substack}

::: {.proposition #prop:coble-stack-as-quotient title="The classical Coble substack as the quotient of $\bar B$ by the plane-model groupoid"}

Let $\mcM^{\mathrm{cl}}_\Co$ be the full substack of $\mcM_\Co$ on the classical objects of @def:coble-family-unpolarized. Let $\varphi$ be the @{term:def:cells/morphism} forgetting the unlabelled plane presentation. Then $\varphi\colon\bar B\to\mcM_\Co$ is smooth, and its restriction to $\mcM^{\mathrm{cl}}_\Co$ is a smooth cover. Consequently
$$
\mcM^{\mathrm{cl}}_\Co\ \cong\ \qty[\bar B/R],\qquad R=\bar B\times_{\mcM^{\mathrm{cl}}_\Co}\bar B,
$$
where the groupoid $R\rightrightarrows\bar B$ is the *plane-model groupoid*: its objects over $Y$ are pairs of plane presentations of one family of @{term:def:coble-surface/coble-surfaces}, its @{term:def:cells/morphisms} the @{term:def:isomorphism-of-objects/isomorphisms} of such pairs, and the two maps to $\bar B$ are the two projections.
:::

::: {.proof}

*Smoothness.* At $b=(Z;p_1,\dots,p_{10})\in V$ the $\PGL_3$-stabilizer is trivial (@lem:d2-plane-sextic-freeness(2)). Grivaux's configuration space $\mathfrak S_{10}$ of ordered, possibly infinitely near, ten-tuples carries the family $\mathfrak X_{10}$ of blowups, and $\mathfrak X_{10}$ is a [complete]{.other-sense} deformation at every point of the locus $\mathfrak S_{10}^{\dagger}$ where $\PGL_3$ acts freely [@Gri18, Prop. 3.1]. Thus every deformation of the surface $S_b$ is locally the @{term:def:pullback-square} of $\mathfrak X_{10}$ along a map to $\mathfrak S_{10}$ through the configuration $(p_1,\dots,p_{10})$. After shrinking the @{term:def:base-scheme/base}, that map factors through the locus of ten distinct points.

Now let a family of $\mcM_\Co$ restrict at a point to $S_b$, and take the local map supplied by completeness. On every @{term:def:base-scheme/fibre} the blowup @{term:def:canonical-bundle/canonical} formula gives $-2K=6H-2\sum_iE_i$ (@prop:canonical-class-of-blowup), so the anti-bicanonical divisor is the @{term:def:strict-transform/proper-transform} of a plane sextic having multiplicity at least two at the ten blown-up points. Its ten Hessians are nonzero at the centre, hence remain nonzero nearby; smoothness away from those points and irreducibility of the @{term:def:strict-transform/proper-transform} likewise hold because the relative anti-bicanonical curve is a single smooth curve. The nearby @{term:def:base-scheme/fibres} therefore give points of $V$, with the ten blown-up points as ordered nodes. Pulling back @lem:d2-unpolarised-family(2) recovers the surface, and its [canonical]{.other-sense} anti-bicanonical double cover and @{term:def:endomorphism-monoid/involution} recover the rest of the object. This local lifting of every object and of its square-zero deformation diagrams is exactly the versality criterion for smoothness of the classifying @{term:def:cells/morphism}. Every geometric point of the classical substack has a presentation by definition, and the local deformation lifting just proved yields such a presentation after a @{term:def:base-scheme/base-change} along a smooth cover. Thus the restriction is a smooth cover.

*The quotient.* A stack is the quotient of any smooth cover by its Čech groupoid; applied to $\varphi\colon\bar B\to\mcM^{\mathrm{cl}}_\Co$ this gives the display with $R$ the @{term:def:base-scheme/fibre-product}. Effective descent identifies a family with compatible descent data on a smooth cover, and the descent @{term:def:isomorphism-of-objects/isomorphisms} are exactly the arrows in the indicated groupoid.
:::

::: {.remark #rmk:coble-automorphisms-infinite title="Automorphism groups and the diagonal of the Coble stack"}



1. @{term:def:unnodal-coble-point-set/initial-unnodal} objects: infinite. [@CD12, Theorem 3.5]: "Let $X$ be an @{term:def:unnodal-coble-point-set/unnodal-coble-surface}. Then $\mathrm{Aut}(X)^*$ contains the subgroup of $W_X$ which is isomorphic to $W_{10}(2):=\theset{w\in W_{10}: w(v)-v\in 2\mathbb{E}_{10}\ \text{for all } v\in\Pic(X)}$ under the natural identification of $W_X$ with $W_{10}$." Here a @{term:def:coble-surface} is one with $K_X^2=-1$ and $\abs{-2K_X}$ an @{term:def:irreducible-closed-subset/irreducible} curve [@CD12, §3], which holds for every object of $\mcM_\Co$ (@thm:coble-smooth-antibicanonical-is-a-plane-blowup(1)). [@CD12, Remark 3.6]: $W_{10}(2)$ is normal in $W_{10}$ with finite quotient $O^+(10,\bF_2)$; [@CD12, Remark 3.11]: "for a general @{term:def:coble-surface} in moduli sense, the @{term:def:group/group} of automorphisms is isomorphic to $W_{10}(2)$." Independently of [@CD12], @lem:coble-automorphism-group-is-infinite gives an element of infinite order in the @{term:def:codomain-of-a-map/image} of $\Aut(S)$ in $\Orth(\Pic(S))$ at every @{term:def:unnodal-coble-point-set/unnodal} classical $S$. Such objects exist over $\CC$, and every nonempty open substack of $\mcM_\Co$ contains one: by @thm:coble-classical-substack-is-open-dense-and-proper(3) the objects with $\Pic(X)^-=0$ are dense in the local family through any object, and by @thm:coble-classical-substack-is-open-dense-and-proper(1) such an object lies outside $\mcN\union\mcT$, so it has no $(-2)$-curve and is classical.
2. Some @{term:def:nodal-curve/nodal} objects: finite. By @lem:kondo-exhibited-graph-finiteness, the [complete]{.other-sense} graphs $\Gamma_{\mathrm I}$ of [@Kon21, Example 4.1, Example 4.3] and $\Gamma_{\mathrm{II}}$ of [@Kon21, Example 4.5] are finite non-degenerate graphs of $(-2)$-vectors in the signature-$(1,9)$ Coble--Mukai @{term:def:lattice/lattice}, have no $m$-tuple lines with $m\ge3$, and have every connected @{term:def:elliptic-subdiagram/parabolic-subdiagram} contained as a component in one of @{term:def:rank-of-free-module/rank} $8$. Vinberg's criterion [@Kon21, Theorem 2.3] hence makes $W(\Gamma)$ of finite @{term:def:index}; since $W(\Gamma)\subseteq W(S)$, [@Kon21, Proposition 3.5] makes $\Aut(S)$ finite, after which Proposition 3.7 proves completeness. The classification [@Kon21, Theorem 1.1] states: "@{term:def:coble-surface/coble-surfaces} with finite @{term:def:endomorphism-monoid/automorphism-group} in @{term:def:characteristic-of-field/characteristic} $p\neq2$ are classified as in the following Table 2. Each type is unique." The rows of [@Kon21, Table 2] with $p$ "any" are type I with $n=1$ and $\Aut(S)=\mathrm{D}_8$, type I with $n=2$ and $\mathrm{D}_8$, and type II with $n=1$ and $S_4$, $n$ being the number of @{term:def:coble-boundary-component/boundary-components}. For $n=1$ a @{term:def:coble-surface} in the sense of [@Kon21, §1] is a rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{B_1}$, $B_1$ a [nonsingular]{.other-sense} rational curve, so it satisfies the @{term:def:base-scheme/fibre} condition of @def:coble-surface-family, and it exists over $\CC$ ([@Kon21, Example 4.3, Proposition 4.4] for type I, "$\mathrm{Aut}(S)$ isomorphic to the dihedral @{term:def:group/group} $\mathrm{D}_8$ of order 8"; [@Kon21, Example 4.5, Proposition 4.6] for type II, "$\mathrm{Aut}(S)\cong S_4$"). So these two surfaces are objects of $\mcM_\Co$ over $\CC$ with finite @{term:def:endomorphism-monoid/automorphism-group}. Both are @{term:def:nodal-curve/nodal}: for $n=1$ all twelve vertices of their @{term:def:nodal-curve/dual-graphs} are $(-2)$-curves [@Kon21, §6, cases (1) and (2)]. The type I surface is not classical: its @{term:def:nodal-curve/dual-graph} contains a @{term:def:elliptic-subdiagram/parabolic-subdiagram} $\tilde E_8$ of $(-2)$-curves [@Kon21, §6, case (1)], hence an $E_8$-configuration, and @prop:coble-e8-configuration-excludes-ten-distinct-centres applies. Whether the type II surface is classical is not settled here.
3. *The established stack properties and the obstruction to separation.* The algebraic cover stack $\mathcal K$ and surface stack $\mathcal C$ are Deligne--Mumford, smooth of dimension nine and of finite type over $\CC$ by @rmk:coble-moduli-functor-five-clauses(3)--(4). The cover-retaining model over $\Spec\ZZ[1/2]$ has these properties by @prop:coble-cover-stackification-algebraic, @prop:coble-cover-stackification-dm and @thm:coble-stackification-smooth-finite-type. Here Deligne--Mumford means that the diagonal is unramified, equivalently that an étale @{term:def:scheme-as-lrs/scheme} atlas exists [@stacks-03YO; @stacks-04YW; @stacks-06N3]; it does not impose quasi-compactness of the diagonal.

   At an @{term:def:unnodal-coble-point-set/unnodal} complex object the automorphism algebraic space is infinite and discrete. For the cover this is proved in @prop:coble-cover-stackification-dm using $H^0(X,T_X)=0$ and the lifting of surface automorphisms; for the surface it follows by quotienting the finite deck subgroup. This automorphism space is the @{term:def:base-scheme/base-change} of the diagonal along the pair consisting of that object twice. An infinite discrete algebraic space over $\CC$ is not quasi-compact, so neither diagonal is quasi-compact. The same argument applies to every nonempty open substack, since (1) places an @{term:def:unnodal-coble-point-set/unnodal} object in it. These stacks are therefore neither quasi-separated nor separated [@stacks-04YW, (3)--(4)].

   The example $B\ZZ$ explains why this obstruction does not contradict the proved Deligne--Mumford and finite-type properties. The constant @{term:def:group-object/group} @{term:def:scheme-as-lrs/scheme} $\ZZ_\CC$ is étale and @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation}; its classifying stack is algebraic [@stacks-06PL], with the étale atlas $\Spec\CC\to B\ZZ$. This stack is quasi-compact and locally of finite type, hence of finite type, although its diagonal has the non-quasi-compact @{term:def:base-scheme/fibre} $\ZZ_\CC$.


:::

::: {.remark #rmk:coble-labelled-versus-unlabelled title="Four distinct marking and polarization problems"}
1. Full cohomological marking of a cover retains the chamber and the @{term:def:endomorphism-monoid/involution}; its fine analytic space is $N_\Co=M_\rho$ of @thm:coble-atlas. It has no automorphisms preserving the full marking.
2. Marking only the @{term:def:saturation/primitive} @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M$ is a different problem. Its actual quotient is by the subgroup fixing $M$ pointwise, acting on the marked space, not necessarily on a @{term:def:hsd-period-domain/period-domain} alone. The deck automorphism fixes $M$ and acts as $-\id_T$. An invariant-marked family need not have a @{term:def:nodal-curve/nodal} plane presentation. See @thm:coble-chamber-stack-presentations and @prop:coble-quotient-presentation.
3. A choice of a @{term:def:nodal-curve/nodal} plane model with its ordered nodes fixes eleven actual classes. The chosen family over the effective parameter space $B$ is not its universal moduli stack: the cover-retaining groupoid has at least the deck automorphism, whereas a point of the space $B$ has trivial @{term:def:endomorphism-monoid/automorphism-group}. Forgetting plane data is not [representable]{.other-sense} by a finite cover of the unmarked stack (@thm:coble-finite-stack-cover-obstruction). The @{term:def:nodal-curve/nodal} plane presentations are treated in @thm:gamma-co-is-stable.
4. Forgetting all auxiliary marking but retaining the @{term:def:endomorphism-monoid/involution} gives the actual stack $\mcM_\Co$; retaining only the numerical degree-two class gives the distinct stack $\mcM_{\Co,2}$. Their monodromies are respectively $\Orth^+(T)$ and $R_{\gent}\cap\Orth^+(T)$ (@thm:gamma-co-is-the-stack-monodromy). Neither @{term:def:group/group} gives the inertia of the respective stack by taking just the @{term:def:group-orbit/stabilizer} of a @{term:def:period-map/period-point} (@thm:coble-chamber-stack-presentations). Infinite inertia on the @{term:def:unnodal-coble-point-set/unnodal} locus gives a non-quasi-compact diagonal for the algebraic stackification; it is nevertheless Deligne--Mumford in the sense proved in @prop:coble-cover-stackification-dm.
:::

::: {.theorem #thm:coble-classical-substack-is-open-dense-and-proper title="The classical substack is open, dense and proper"}

Let $S$ be an object of $\mcM_\Co$ over $\CC$, with cover $\pi\colon X\to S$, @{term:def:endomorphism-monoid/involution} $\iota$ and anti-bicanonical curve $C$, and put $\Pic(X)^-\definedas\theset{x\in\Pic(X)\st\iota^*x=-x}$. Let $\mcN$ be the class of objects that contain a $(-2)$-curve, $\mcT$ the class of objects that contain a $(-1)$-curve meeting $C$ in one point, and $\mcH$ the class of objects for which $\Pic(X)^-$ contains a class of square $-4$ or $-6$.

1. $\mcN\union\mcT\subseteq\mcH$, and for $S\notin\mcN\union\mcT$ every birational @{term:def:cells/morphism} $S\to\PP^2$ is the blow-up of the ten @{term:def:nodal-curve/ordinary-nodes}, at ten distinct points, of an @{term:def:irreducible-closed-subset/irreducible} sextic. So
$$\mcM_\Co\sm\mcH\ \subseteq\ \mcM_\Co\sm(\mcN\union\mcT)\ \subseteq\ \mcM^{\mathrm{cl}}_\Co ,$$
and an object with $\Pic(X)^-=0$ is classical in each of its plane presentations.
2. *Open.* In every family of objects of $\mcM_\Co$ the classical @{term:def:base-scheme/fibres} form an open subset of the @{term:def:base-scheme/base}.
3. *Dense.* Every object $S_0$ is the @{term:def:base-scheme/fibre} over $0$ of a holomorphic family of objects of $\mcM_\Co$ over a neighbourhood $U$ of $0$ in $\CC^9$ whose @{term:def:period-map/period-map} is an open embedding $U\to\Omega_{T_\Co}$ (@def:type-iv-period-domain). In $U$ the @{term:def:base-scheme/fibres} in $\mcH$ form a locally finite union of proper @{term:def:closed-subset/closed} analytic hypersurfaces, and the @{term:def:base-scheme/fibres} with $\Pic(X)^-=0$ are dense. So the classical @{term:def:base-scheme/fibres} form an open dense subset of $U$.
4. *Proper.* The object $S_{Z_8}$ of @ex:coble-sextics-with-an-a15-point is not classical, and neither is $S_{Z_{64}}$.

Consequently $\mcM^{\mathrm{cl}}_\Co$ is an open dense substack of $\mcM_\Co$ and $\mcM^{\mathrm{cl}}_\Co\neq\mcM_\Co$. Every object of $\mcM_\Co$ is a limit of classical objects, so $\mcM_\Co$ has no connected or @{term:def:irreducible-closed-subset/irreducible} component other than the closure of $\mcM^{\mathrm{cl}}_\Co$, and $\mcM_\Co$ is connected because $\mcM^{\mathrm{cl}}_\Co$ is connected by @lem:d2-incidence-connected(3).
:::

::: {.proof}

*1.* A $(-2)$-curve $N\subset S$ is disjoint from $C$ (@lem:coble-negative-curves), so $\pi^{-1}(N)=N^+\sqcup N^-$ with $\iota(N^+)=N^-$, and $\delta\definedas[N^+]-[N^-]\in\Pic(X)^-$ has $\delta^2=-2-2-0=-4$. If a $(-1)$-curve $E$ meets $C$ in one point, then $\pi^{-1}(E)=E'\union E''$ with $E',E''$ two $(-2)$-curves meeting in one point (@lem:coble-double-point-of-the-sextic(2)); $\iota$ acts on $\pi^{-1}(E)$ as the covering @{term:def:endomorphism-monoid/involution} of $\pi^{-1}(E)\to E$, which exchanges $E'$ and $E''$, so $\delta\definedas[E']-[E'']\in\Pic(X)^-$ has $\delta^2=-2-2-2=-6$. Hence $\mcN\union\mcT\subseteq\mcH$. Let $S\notin\mcN\union\mcT$ and let $\pi_0\colon S\to\PP^2$ be a birational @{term:def:cells/morphism}; one exists by @thm:coble-smooth-antibicanonical-is-a-plane-blowup(2). Its centres are distinct points of $\PP^2$, by the second statement of @lem:coble-negative-curves; so its ten exceptional curves are $(-1)$-curves, each meets $C$ in two distinct points because $S\notin\mcT$, and $\pi_0(C)$ has ten @{term:def:nodal-curve/ordinary-nodes} and no other singular point (@lem:coble-double-point-of-the-sextic(3), @thm:coble-smooth-antibicanonical-is-a-plane-blowup(3)).

*2.* Let a family of $\mcM_\Co$ have a classical @{term:def:base-scheme/fibre} $S_b=\Bl_{p_1,\dots,p_{10}}\PP^2$. The $\PGL_3$-stabilizer of $(p_1,\dots,p_{10})$ is trivial (@lem:d2-plane-sextic-freeness(2)), so the family of blow-ups of $\PP^2$ over the configuration space of ordered, possibly infinitely near, ten-tuples is a [complete]{.other-sense} deformation of $S_b$ [@Gri18, Prop. 3.1]: near $b$ the family of surfaces is its @{term:def:pullback-square} along a map to that configuration space. Ten distinct points form an open subset of it, so on the nearby @{term:def:base-scheme/fibres} the ten centres are distinct; the anti-bicanonical curve is the @{term:def:strict-transform} of a sextic with a double point at each centre, and the ten Hessians, nonzero at $b$, stay nonzero. This is the argument of the proof of @prop:coble-stack-as-quotient.

*3.* Let $\mathcal X\to\operatorname{Def}(X_0)$ be the universal deformation of the cover $X_0$ of $S_0$; its @{term:def:base-scheme/base} is smooth of dimension $20$ [@Huy16, Ch. 6, Cor. 2.7], and its @{term:def:period-map/period-map} $\mathcal P\colon\operatorname{Def}(X_0)\to D\subset\PP\qty(H^2(X_0,\CC))$ is a local @{term:def:isomorphism-of-objects/isomorphism} (see [@Huy16, Ch. 6, Prop. 2.8]). The automorphism $\iota_0$ acts on $\mathcal X\to\operatorname{Def}(X_0)$ [@Huy16, Ch. 6, Rem. 2.6], and $\mathcal P$ intertwines its action on the @{term:def:base-scheme/base} with $\iota_0^*$ on $D$. The fixed locus of $\iota_0^*$ on $\PP\qty(H^2(X_0,\CC))$ is $\PP(M_\CC)\sqcup\PP\qty((T_\Co)_\CC)$, and $\mathcal P(0)=H^{2,0}(X_0)\in\PP\qty((T_\Co)_\CC)$. The fixed locus $U\subset\operatorname{Def}(X_0)$ of the holomorphic @{term:def:endomorphism-monoid/involution} $\iota_0$ is a complex submanifold. Its tangent space is the $(+1)$-eigenspace of $d\iota_0$; since $\mathcal P$ is $\iota_0$-equivariant and $d\mathcal P_0$ is an @{term:def:isomorphism-of-objects/isomorphism}, $d\mathcal P_0$ identifies this tangent space with the tangent space of $D\intersect\PP\qty((T_\Co)_\CC)=\Omega_{T_\Co}$. The latter has dimension $9$, so $d(\mathcal P|_U)_0$ is an @{term:def:isomorphism-of-objects/isomorphism}, and after shrinking, $\mathcal P|_U$ maps $U$ isomorphically onto an open subset of $\Omega_{T_\Co}$. Over $U$ the action of $\iota_0$ is an @{term:def:endomorphism-monoid/involution} $\iota_u$ of each @{term:def:base-scheme/fibre} $X_u$, with $\iota_u^*=\iota_0^*=\id_M\oplus(-\id_{T_\Co})$ under the transport of $H^2$. By @thm:coble-period-surjectivity(4), applied to $X_u$ with the marking by transport and the automorphism $\iota_u$, the conclusions (1)--(3) of that theorem hold: $\Fix(\iota_u)$ is one smooth rational curve and $S_u\definedas X_u/\iota_u$ is an object of $\mcM_\Co$ over $\CC$. The relative quotient construction of @rmk:marked-coble-covers-after-huybrechts makes these quotients, their double covers and their @{term:def:endomorphism-monoid/involutions} a family of objects of @def:coble-moduli-functor over $U$.

A class $\ell\in H^2(X_0,\ZZ)$ is of type $(1,1)$ on $X_u$ if and only if $\mathcal P(u)\in\ell^{\perp}$ [@Huy16, Ch. 6, §2.4], so $\Pic(X_u)^-=T_\Co\intersect\mathcal P(u)^{\perp}$. Hence the @{term:def:base-scheme/fibres} in $\mcH$ are those with $\mathcal P(u)\in\delta^{\perp}$ for some $\delta\in T_\Co$ with $\delta^2\in\theset{-4,-6}$. Each $\delta^{\perp}\intersect\Omega_{T_\Co}$ is a proper @{term:def:closed-subset/closed} analytic hypersurface, the quadric $\omega^2=0$ of $\PP\qty((T_\Co)_\CC)$ being @{term:def:irreducible-closed-subset/irreducible} and not contained in a hyperplane, and the union is locally finite by the argument of @prop:the-coble-locus-in-the-period-domain(1), which uses only that the squares of the classes are bounded. The @{term:def:base-scheme/fibres} with $\Pic(X_u)^-\neq0$ lie on the countably many hypersurfaces $\ell^{\perp}$, $0\neq\ell\in T_\Co$, whose complement is dense by the Baire category theorem. The last sentence is 1 and 2.

*4.* By @ex:coble-sextics-with-an-a15-point both surfaces contain eight $(-2)$-curves with @{term:def:nodal-curve/dual-graph} $E_8$; apply @prop:coble-e8-configuration-excludes-ten-distinct-centres.

*The consequences.* Openness is 2. For density and for the limits, 3 gives for every object $S_0$ a family through $S_0$ whose classical @{term:def:base-scheme/fibres} are dense. In particular $S_0$ is joined to a classical object by a @{term:def:path-connectedness} in $U$; @lem:d2-incidence-connected(3) makes the classical locus @{term:not:paths-of-a-groupoid-quotient/unhyphenated}, so $\mcM_\Co$ is @{term:not:paths-of-a-groupoid-quotient/unhyphenated}. Moreover @lem:d2-incidence-connected(3) makes the classical locus @{term:def:irreducible-closed-subset/irreducible} as well. Its closure is therefore @{term:def:irreducible-closed-subset/irreducible}. Density makes that closure all of $\mcM_\Co$, so there is no further connected or @{term:def:irreducible-closed-subset/irreducible} component.
:::

::: {.remark #rmk:coble-widened-family-source-scope title="Dolgachev--Zhang §6 and the one-boundary locus"}


1. *The smooth one-boundary case.* In the notation of @thm:coble-smooth-antibicanonical-is-a-plane-blowup, $C$ is reduced, so $S$ is of $\mathrm{K3}$-type by [@DZ99, Definition 6.1], and @lem:dz-k3-type-double-cover records the normal $\mathrm{K3}$ double cover of [@DZ99, Lemma 6.2]; here that cover is smooth. Moreover $C$ is a single smooth $(-4)$-curve, so $S$ is @{term:def:terminal-coble-surface/terminal} by the converse in [@DZ99, Proposition 6.4(2)]. [@DZ99, Theorem 6.3] excludes @{term:def:coble-elliptic-rational-type/rational-type}, and [@DZ99, Theorem 4.3] makes an elliptic-type @{term:def:coble-surface} basic. The resulting ten double-point centres can be infinitely near (@thm:coble-smooth-antibicanonical-is-a-plane-blowup).
2. *The elliptic-type hypotheses.* [@DZ99, Theorem 6.5] is a fibre-type criterion for $\mathrm{K3}$-type, and [@DZ99, Theorem 6.6] constructs a non-minimal rational Jacobian [elliptic]{.other-sense} double cover in a non-$\mathrm{K3}$-type case, not a $\mathrm{K3}$ cover. [@DZ99, Theorem 6.7] assumes over $\CC$ an [elliptic]{.other-sense}, @{term:def:terminal-coble-surface/terminal}, $\mathrm{K3}$-type surface which is general in the further sense that every divisor class on its $\mathrm{K3}$ cover is invariant under the covering @{term:def:endomorphism-monoid/involution}; its conclusion is finiteness of the $\Aut(S)$-orbits of negative rational curves. The non-classical objects established here do not satisfy that generality hypothesis: each has a nonzero anti-invariant divisor class coming from a $(-2)$-curve (part 1 of the proof of @thm:coble-classical-substack-is-open-dense-and-proper).
3. *A nonreduced example.* In [@DZ99, Example 6.10] the unique anti-bicanonical divisor is
   $$R_1+R_2+R_3+R_4+2R_5,$$
   which is non-reduced, although the anti-bicanonical system is nonempty. Its $I_0^*$ @{term:def:base-scheme/fibre} also places it on the non-$\mathrm{K3}$-type side of [@DZ99, Theorem 6.5]. Thus its infinitely many automorphism-orbits of $(-1)$-curves do not produce an object of @def:coble-moduli-functor. An empty system is already excluded by the definition of a @{term:def:coble-surface}; a reduced but non-smooth member can be of $\mathrm{K3}$-type but fails the smoothness hypothesis here; and a system whose only member is non-reduced fails both that hypothesis and, by [@DZ99, Definition 6.1], the $\mathrm{K3}$-type hypothesis.
4. Every admitted surface has a plane model with ten double-point blow-ups, allowing infinitely near centres (@thm:coble-smooth-antibicanonical-is-a-plane-blowup, @prop:coble-plane-models-are-double-point-sextics). The examples $S_{Z_8}$ and $S_{Z_{64}}$ have no presentation by ten distinct @{term:def:nodal-curve/ordinary-nodes} (@ex:coble-sextics-with-an-a15-point, @prop:coble-e8-configuration-excludes-ten-distinct-centres). The classical substack is open, dense, connected and proper (@thm:coble-classical-substack-is-open-dense-and-proper). Openness uses @lem:d2-plane-sextic-freeness(2) and [@Gri18, Proposition 3.1]; density uses fixed-involution deformations and Noether--Lefschetz hypersurfaces; connectedness and irreducibility use smoothness of $U_{6,0}$ and @{term:def:form-axioms/symmetric} monodromy on its nodes [@HM98, Theorem (1.49)(1), §6.E and (6.45)]. Thus the nonclassical locus adds no connected or @{term:def:irreducible-closed-subset/irreducible} component.
5. The universal monodromy on the @{term:def:invariant_coinvariant_lattices/invariant-lattice} is $W(E_{10})$ by @cor:coble-monodromy-on-m-of-the-whole-stack; the chart and descent required there are supplied by the marked-family presentation. On the anti-invariant @{term:def:lattice/lattice} it is $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy.
:::

## The plane-model map

The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/stabilizer} is treated in @lem:the-special-isotropy-locus-is-proper. Strong Torelli determines the @{term:def:endomorphism-monoid/automorphism-group} of a cover from its Kähler chamber. The action of that @{term:def:group/group} on $T$ can have a nontrivial @{term:def:kernel-cokernel} (@thm:coble-chamber-stack-presentations).

::: {.lemma #lem:the-special-isotropy-locus-is-proper title="The special projective period stabilizer locus is proper closed analytic"}
For $G=\Orth^+(T_\Co)$ or its @{term:conv:stable-subgroup/stable} positive subgroup acting on $D^+$, the locus
$$
Z_{\mathrm{sp}}=\bigcup_{g\in G\setminus\{\pm\id\}}\operatorname{Fix}(g)
$$
of @{term:def:period-map/periods} whose @{term:def:group-orbit/stabilizer} exceeds the scalar sign is a proper @{term:def:closed-analytic-subset} of positive codimension.
:::

::: {.proof}
The fixed locus of each nonscalar element is proper analytic: the @{term:def:irreducible-closed-subset/irreducible} @{term:def:hsd-period-domain/period} quadric spans $T_\CC$, and cannot be contained in a finite union of proper eigenspaces. The integral @{term:def:lattice-isometries} acts properly discontinuously, since the [domain]{.other-sense} is the homogeneous space of oriented positive two-planes with compact @{term:def:group-orbit/stabilizers}; compact subsets meet only finitely many fixed loci. The union is locally finite, hence @{term:def:closed-subset/closed} analytic and proper.
:::

::: {.proposition #prop:coble-plane-model-comparison title="The map from $\bar B$ to $\mcM_\Co$: the classical substack in its essential image, not full, not injective"}

Let $\bar B=[B/S_{10}]$ be the @{term:not:d2-plane-sextic-base/unlabelled-base} of @def:coble-family-unpolarized(2) and let $\varphi\colon\bar B\to\mcM_\Co$ send a labelled ten-nodal sextic to the @{term:def:coble-surface} it defines with its @{term:not:coble-ten-point-blowup/k3-double-cover} (@def:coble-moduli-functor).

1. $\varphi$ has the classical substack in its @{term:def:replete-subcategory/essential-image} locally on the @{term:def:base-scheme/base}: every @{term:def:base-scheme/geometric-fibre} of an object of $\mcM^{\mathrm{cl}}_\Co$ of @prop:coble-stack-as-quotient is of that form (@lem:d2-unpolarised-family(1)), and the ten nodes determine the sextic in a fixed plane (@rmk:d2-what-is-open(2)). The classical substack is the @{term:def:replete-subcategory/essential-image} locally on the @{term:def:base-scheme/base}.
2. $\varphi$ is not full: at every @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextic whose @{term:def:coble-surface} is @{term:def:unnodal-coble-point-set/unnodal}, and at every one at which eight of the nodes are the centres of a @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $1$, there is an automorphism of the associated @{term:def:coble-surface} induced by no projectivity, namely the Bertini @{term:def:endomorphism-monoid/involution} of those eight nodes [@Pie26, Prop. 59] (@lem:coble-automorphism-group-is-infinite(0)), whose action sends the line class to $17H-6\tsum_{i\le8}E_i$, a class of square $1$ with $H\cdot\sigma^*H=17$. @{term:def:unnodal-coble-point-set/initial-unnodal} ten-nodal sextics exist (@rmk:coble-automorphisms-infinite(1)).
3. $\varphi$ is not @{term:def:injective-map/injective} on @{term:def:isomorphism-of-objects/isomorphism} classes. At a sufficiently general point of $V$, the quadratic Cremona transformation centred at three nodes gives another presentation with line class $A=2H-E_1-E_2-E_3$ and exceptional classes $H-E_1-E_2$, $H-E_1-E_3$, $H-E_2-E_3$, $E_4,\dots,E_{10}$ (@lem:cremona-second-plane-model-general). The resulting sextic is again @{term:def:irreducible-closed-subset/irreducible} with ten @{term:def:nodal-curve/ordinary-nodes}. These two plane presentations are inequivalent when the [projective]{.other-sense} @{term:def:period-map/period} @{term:def:group-orbit/stabilizer} of the cover is trivial; no automorphism of $S$ can carry $H$ to $A$ at such a point.
4. Hence, on the classical substack, $\mcM^{\mathrm{cl}}_\Co$ is the quotient of $\bar B$ by the plane-model @{term:def:equivalence-of-objects}, the groupoid of @{term:def:isomorphism-of-objects/isomorphisms} of covers with possibly different plane presentations, and the [comparison]{.other-sense} functor is not an @{term:def:equivalence-of-objects}.
:::

::: {.proof}

(1) The objects of the classical substack have, by the classical condition together with the plane model that defines the substack, @{term:def:base-scheme/geometric-fibres} of the form $\Bl_{p_1,\dots,p_{10}}\PP^2$, which are the @{term:def:base-scheme/fibres} of @lem:d2-unpolarised-family(1); the ten points are the nodes of the unique member of $\abs{-2K_S}$, by the Bézout count inside @lem:d2-unpolarised-family(1) (two distinct sextics through them with multiplicity two would meet in $36<40$), so the sextic is recovered from the surface and a plane model. This is the assertion of @rmk:d2-what-is-open(2), which the count settles.

(2) [@Pie26, Prop. 59] states that the Bertini @{term:def:endomorphism-monoid/involution} associated with eight of the ten double points of a reduced sextic fixes the remaining two, hence lifts to $S=\Bl_{10}\PP^2$; the Bertini @{term:def:endomorphism-monoid/involution} is that of a @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $1$ [@Pie26, §1.4.3], so the eight points are its centres, which holds for every eight of the nodes when $S$ is @{term:def:unnodal-coble-point-set/unnodal} (@lem:coble-automorphism-group-is-infinite(0)). Write $Y=\Bl_8\PP^2$ for the blowup at the eight, so that $K_Y=K_S-E_9-E_{10}$ and $\sigma^*(E_i)=-2K_Y-E_i$ for $i\le8$ while $\sigma^*(E_9+E_{10})=E_9+E_{10}$; then, from $H=\tfrac13\qty(\tsum_{i\le10}E_i-K_S)$,
$$\sigma^*(H)=\tfrac13\qty(\tsum_{i\le8}(-2K_Y-E_i)+E_9+E_{10}-K_S)=17H-6\tsum_{i\le8}E_i,$$
of square $17^2-36\cdot8=1$. Since $H\cdot\sigma^*H=17\neq1=H^2$, the class $H$ is not preserved. An automorphism induced by a projectivity @{term:def:group-orbit/preserves} $H$, because $H$ is the @{term:def:pullback-of-divisor/pullback} of $\OO_{\PP^2}(1)$; so $\sigma$ is induced by none, and $\operatorname{Aut}(S)$ strictly contains the projectivity stabiliser of $Z$ at every ten-nodal $Z$ at which such a $\sigma$ is defined, in particular at every one whose @{term:def:coble-surface} is @{term:def:unnodal-coble-point-set/unnodal}.

(3) At one general point the geometric realization is @lem:cremona-second-plane-model-general: the three line classes and the seven unchanged exceptional classes are actual pairwise disjoint smooth $(-1)$-curves, their contraction gives $S$ a plane model with line class $A$, and the transformed branch sextic has exactly ten @{term:def:nodal-curve/ordinary-double-points}. The numerical companion `computations/reports/coble_797-plane-models.py`, recorded in `computations/reports/coble_797-plane-models-run.txt`, checks $A^2=1$, $A\cdot G_k=0$, $A\cdot(-2K_S)=6$ and $3A-\tsum_kG_k=-K_S$ over $\ZZ$. Choose such a point outside the proper special-period-stabilizer locus of @lem:the-special-isotropy-locus-is-proper; the presentation family dominates the classical @{term:def:hsd-period-domain/period} locus, so this is compatible with the nonempty open condition of @lem:cremona-second-plane-model-general. Every automorphism $g$ of $S$ lifts to the K3 cover. Its action on $T_\Co$ is then $\pm\id$, hence trivial on the $2$-elementary @{term:def:metric-dual/discriminant-group}. Unimodular gluing makes its action on the discriminant of $M=\pi^*\Pic(S)\cong\Pic(S)(2)$ trivial as well. Since $\Pic(S)$ is unimodular, that discriminant is $\Pic(S)/2\Pic(S)$; thus $g^*$ is the identity modulo two. But
$$
A-H=H-E_1-E_2-E_3\notin2\Pic(S).
$$
A projectivity identifying the two plane sextics would lift to an automorphism of their common blow-up carrying one line class to the other, which is impossible. This proves noninjectivity on @{term:def:isomorphism-of-objects/isomorphism} classes, including after forgetting node labels. See also [@CD12, Remark 3.11].

(4) follows from @prop:coble-stack-as-quotient; non-fullness in (2) rules out @{term:def:equivalence-of-objects}.
:::

::: {.proposition #prop:d2a-family-is-universal-nowhere title="The D2a family is universal over no open substack of $\mcM_\Co$"}

Let $\varphi\colon\bar B=[B/S_{10}]\to\mcM_\Co$ be the classifying @{term:def:cells/morphism} of the family of @def:coble-family-unpolarized(2), $\bar B$ the @{term:not:d2-plane-sextic-base/unlabelled-base}, and let $\psi\colon B\to\mcM_\Co$ be the classifying @{term:def:cells/morphism} of the same family over the labelled @{term:def:base-scheme/base} $B$ of @def:coble-family-unpolarized(3), so that $\psi$ is the composite of $B\to\bar B$ with $\varphi$.

A family over a @{term:def:base-scheme/base} is *universal over an open substack* $W$ when its classifying @{term:def:cells/morphism} is an @{term:def:equivalence-of-objects} onto $W$. This concerns the groupoid of @def:coble-moduli-functor. The effective presentation spaces, their distinct $\mu_3$-gerbes, and the stacks additionally retaining a K3 cover are distinguished in @not:d2-plane-sextic-base and @lem:d2a-moduli-stack; a chosen family on one of those @{term:def:base-scheme/bases} is not by that fact universal.

Then:

1. there is no open substack of $\mcM_\Co$ over which the family of @def:coble-family-unpolarized(2) is universal: $\varphi$ is not an @{term:def:equivalence-of-objects} onto an open substack;
2. the same for the family over the labelled @{term:def:base-scheme/base}: $\psi$ is not an @{term:def:equivalence-of-objects} onto an open substack;
3. consequently $\Gamma_\Co(B)$ is not, by universality, the @{term:def:transport-and-monodromy/monodromy-group} of an open substack of $\mcM_\Co$. No statement is made here about $\Gamma_\Co$.
:::

::: {.proof}

Suppose $\varphi$ is an @{term:def:equivalence-of-objects} onto an open substack $W$. Then $W$ is the @{term:def:replete-subcategory/essential-image} of $\varphi$, so $W$ is nonempty whenever the @{term:def:replete-subcategory/essential-image} is, and it is: at every @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextic $b$ the object of @lem:d2-unpolarised-family(1) is a @{term:def:coble-surface} in the @{term:def:replete-subcategory/essential-image} (@prop:coble-plane-model-comparison(1)). So $W$ contains the class of every classical @{term:def:coble-surface}, in particular of an @{term:def:unnodal-coble-point-set/unnodal} one $S_b$, $b$ an @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextic (@rmk:coble-automorphisms-infinite(1)). An @{term:def:equivalence-of-objects} of stacks induces a bijection on the @{term:def:endomorphism-monoid/automorphism-group} of corresponding objects; but at such a $b$ there is an automorphism of $S_b$, the Bertini @{term:def:endomorphism-monoid/involution} of any eight of the ten nodes, induced by no projectivity, hence by no automorphism of the object of $\bar B$ over it, so $\varphi$ is not full there (@prop:coble-plane-model-comparison(2)). This contradicts the bijection, so no such $W$ exists, which is (1).

(2) follows because $\psi$ is $\varphi$ composed with $B\to\bar B$: an automorphism of $S_b$ outside the @{term:def:codomain-of-a-map/image} of $\Aut_{\bar B}(b)$ is outside the @{term:def:codomain-of-a-map/image} of $\Aut_B(b)$, $\Aut_B(b)$ mapping into $\Aut_{\bar B}(b)$, so $\psi$ is not full at the same ten-nodal sextics either.

(3) is (1) together with the definition of universality stated above: the @{term:def:transport-and-monodromy/monodromy-group} of a family equals that of the open substack over which it is universal, and here there is none.
:::

::: {.lemma #lem:d2a-moduli-stack title="The plane-presentation quotient"}

The effective space $B$ classifies labelled plane presentations of ten-nodal sextics; its stack quotient $\bar B=[B/S_{10}]$ classifies unlabelled plane presentations. The stack of such objects with the actual K3 cover retained is a $\mu_2$-gerbe over the effective presentation, trivialized by the family of @lem:d2-unpolarised-family. In particular neither effective presentation is the actual unpolarized stack of Coble covers.
:::

::: {.proof}
A plane presentation of the quotient with its nodes and the branch curve is equivalent to the plane sextic and its nodes: blowing up and contracting the marked exceptional curves are inverse constructions locally in families. The projective-frame charts of @lem:d2-plane-sextic-freeness show that the labelled quotient is a space. For fixed quotient and branch, two double covers differ locally by an @{term:def:isomorphism-of-objects/isomorphism} of their square-root line bundles carrying their multiplication sections to one another; the two choices of such @{term:def:isomorphism-of-objects/isomorphism} differ by the deck sign. In families their [discrepancy]{.other-sense} is a square root of the trivial line with its squared trivialization, i.e. a $\mu_2$-torsor on the @{term:def:base-scheme/base}, since the rational @{term:def:base-scheme/fibres} have no nontrivial two-torsion line bundles and fibrewise trivial line bundles are pulled back locally from the @{term:def:base-scheme/base} (proper-flat @{term:def:base-scheme/base-change} for $H^0$ and @{term:def:relative-evaluation/evaluation}, as in @rmk:marked-coble-covers-after-huybrechts). This identifies the cover-retaining presentation stack with the product of the effective presentation and $B\mu_2$ once the specified global cover is chosen. The global classifier of the unmarked Coble objects is not this presentation; the precise failures of that [comparison]{.other-sense} are @prop:coble-plane-model-comparison.
:::

## The GIT construction

::: {.proposition #prop:coble-moduli-git title="The GIT space of labelled plane presentations"}

1. Let $U\subset(\PP^2)^{10}$ be the locus of ordered ten-tuples that are the @{term:def:nodal-curve/ordinary-nodes} of an @{term:def:irreducible-closed-subset/irreducible} sextic, as in @not:d2-plane-sextic-base. Its geometric quotient $B_{\mathrm{pts}}=U/\PGL_3$ is a @{term:def:locally-closed-subset/locally-closed} [subvariety]{.other-sense} of the equal-weight GIT quotient. It classifies labelled plane presentations. The map forgetting the plane presentation to the intrinsic classical moduli space of @not:coble-classical-moduli-space is a different quotient.
2. A general point of $(\PP^2)^{10}$ has trivial @{term:def:group-orbit/stabilizer} in $\PGL_3$, so its $\PGL_3$-orbit has dimension $\dim\PGL_3 = 3^2-1 = 8$ and codimension
$$
\dim (\PP^2)^{10} - \dim \PGL_3 = 2\cdot 10 - 8 = 12
.
$$
3. The set of ten nodes of an @{term:def:irreducible-closed-subset/irreducible} plane sextic is subject to three conditions and contains nine absolute constants [@Cob19, §2, (10)].

:::

::: {.proof}

For (1), a line contains at most three of the nodes: each node contributes at least two to its intersection with the @{term:def:irreducible-closed-subset/irreducible} sextic. No two nodes coincide. The point-configuration stability criterion [@DO88, Chapter II, Theorem 1] therefore holds strictly: a point contains fewer than $10/3$ entries and a line fewer than $20/3$. On the [stable]{.other-sense} locus the GIT quotient is geometric [@DO88, Chapter II, Proposition 1]. The invariant @{term:def:locally-closed-subset/locally-closed} locus $U$ descends to a @{term:def:locally-closed-subset/locally-closed} locus of this quotient; this can be checked on the principal $\PGL_3$-bundle of ordered frames used in @lem:d2-plane-sextic-freeness. Its points retain the plane presentation. The additional forgetful map and its failure of injectivity are @prop:coble-plane-model-comparison.

For (2), a general $10$-tuple contains four points $q_1, \ldots, q_4$, no three of them on a line.
Choose coordinates with $q_1 = [1:0:0]$, $q_2 = [0:1:0]$, $q_3 = [0:0:1]$ and $q_4 = [1:1:1]$.
A matrix $g\in\GL_3$ that fixes the lines spanned by the first three standard @{term:def:based-module} vectors is diagonal.
If $g$ also fixes the line spanned by $(1,1,1)$, its diagonal entries are equal, so $g$ is a scalar and its class in $\PGL_3$ is the identity.
So the @{term:def:group-orbit/stabilizer} is trivial, and the @{term:def:group-orbit/orbit} map $\PGL_3\to(\PP^2)^{10}$ has @{term:def:codomain-of-a-map/image} of dimension $\dim\PGL_3$.

:::

For the classical quotient of @not:coble-classical-moduli-space, the identification of geometric points with surface @{term:def:isomorphism-of-objects/isomorphism} classes is proved in @lem:d2a-coble-moduli-quotient.

::: {.lemma #lem:d2a-coble-moduli-quotient title="The classical Coble moduli space as a period quotient"}

The locus $D_{\mathrm{cl}}^{\mathrm{un}}$ is open, and the classical surface @{term:def:isomorphism-of-objects/isomorphism} classes are parametrized by
$$
M_\Co=D_{\mathrm{cl}}^{\mathrm{un}}/\Orth^+(T_\Co)
\subset D_{T_\Co}^+/\Orth^+(T_\Co)
\cong\Omega_{T_\Co}/\Orth(T_\Co).
$$
This is the intrinsic period-space assertion of [@DK13, Proposition 3.2].
:::

::: {.proof}

Apply [@DK13, Proposition 3.2] to $N=\generators{2}\oplus E(2)=T_\Co$, with the [source]{.other-sense}'s classical restriction immediately preceding the proposition. The passage from its full type-IV @{term:def:hsd-period-domain/domain} to a chosen component is @lem:period-quotient-full-domain. Openness also follows from the openness of the classical substack (@thm:coble-classical-substack-is-open-dense-and-proper(2)) and the local @{term:def:hsd-period-domain/period} charts of @thm:coble-atlas.

The fixed @{term:def:lattice/lattice} in this statement is the @{term:def:orthogonal-complement/orthogonal-complement} $N=M^\perp$ of the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M$ in K3 cohomology. The Hodge space $H^{2,0}(X)$ is a complex line in $N_\CC$; its real and imaginary parts span the oriented positive real two-plane defining the @{term:def:period-map/period}. The actual @{term:not:k3-automorphism-data/transcendental-lattice} is $\Pic(X)^\perp\subseteq N$, with equality on the locus $\Pic(X)=M$. Extra algebraic classes can make this inclusion [strict]{.other-sense}. The period-space statement concerns the fixed @{term:def:lattice/lattice} $N$ throughout.

The distinction also separates the GIT description from the intrinsic @{term:def:period-map/period} description [@DK13, §3, discussion of Coble surfaces following Proposition 3.1, and Proposition 3.2]. Ordered configurations modulo projectivities retain a plane presentation. The [comparison]{.other-sense} with surface @{term:def:isomorphism-of-objects/isomorphism} classes forgets that presentation and has additional identifications (@prop:coble-plane-model-comparison).
:::

## The surface and its automorphisms

::: {.notation #not:coble-polarizing-setting title="The surface, its K3 cover and the level-two group" defines="$\bar C$; s-co|$S_\Co$; e-0|$e_0$; lambda|$\Lambda$; x-a|$x_A$; c-lambda|$\mathcal C_\Lambda$; level-two group; gamma-2|$\Gamma_2$"}

In this section $S = \Bl_{p_1,\dots,p_{10}}\PP^2$, the classes $H, E_1,\dots,E_{10}$ and the @{term:not:coble-ten-point-blowup/k3-double-cover} $f\colon X\to S$ are as in @not:coble-ten-point-blowup, where $p_1,\dots,p_{10}$ are the nodes of an @{term:def:irreducible-closed-subset/irreducible} rational plane sextic $B$ [@DK13, §3, arXiv v1 p. 5].
The curve $C\iscontainedin S$ is the @{term:def:strict-transform/proper-transform} of $B$. It is the only member of $\abs{-2K_S}$, it is a smooth rational curve, and $C = -2K_S$ in $\Pic(S)$, so $C^2 = -4$ (@lem:coble-boundary-self-intersection, @prop:canonical-perp-is-e10).
The @{term:def:endomorphism-monoid/involution} $\sigma$ is the covering @{term:def:endomorphism-monoid/involution} of $f$, and $\bar C\definedas f^{-1}(C)$ is its fixed curve, a $(-2)$-curve with $f^*C = 2\bar C$ (@prop:coble-k3-cover).
The @{term:def:lattice/lattice} $S_\Co\definedas f^*\Pic(S)$ is the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $H^2(X,\ZZ)^{\sigma}$, it is isometric to $\latI_{1,10}(2)$, and $T_\Co$ is its @{term:def:orthogonal-complement/orthogonal-complement} in $H^2(X,\ZZ)$ (@prop:coble-invariant-lattice; [@DK13, (3.7), arXiv v1 p. 5]).
Put $e_0\definedas f^*H$.

Put $\Lambda\definedas K_S^{\perp}\iscontainedin\Pic(S)$.
Then $\Pic(S) = \ZZ K_S\perp\Lambda$ and $\Lambda\cong E_{10}$ (@prop:canonical-perp-is-e10 and its proof).
For an @{term:def:ample-line-bundle/ample-class} $A$ on $S$ put $x_A\definedas A+(A\cdot K_S)K_S$. Then $x_A\cdot K_S = 0$ and $x_A^2 = A^2+(A\cdot K_S)^2>0$, because $K_S^2=-1$.
Let $\mathcal C_\Lambda$ be the connected component of $\theset{x\in\Lambda\tensor\RR\st x^2>0}$ that contains the classes $x_A$. The @{term:def:ample-cone} of $S$ is connected, so there is one such component.
The @{term:not:coble-polarizing-setting/level-two-group} of $\Lambda$ is
$$
\Gamma_2\definedas\theset{g\in\Orth(\Lambda)\st g(\mathcal C_\Lambda)=\mathcal C_\Lambda,\ g(x)-x\in 2\Lambda\ \text{for all } x\in\Lambda}.
$$
:::

::: {.definition #def:picard-general-coble title="Picard-general Coble surface" defines="Picard-general"}

The surface $S$ of @not:coble-polarizing-setting is @{term:def:picard-general-coble} if $\Pic(X) = f^*\Pic(S)$.
:::

@{term:def:picard-general-coble} surfaces exist, and their @{term:def:period-map/periods} are dense.
The @{term:def:period-map/periods} of the surfaces $X$ fill an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ [@DK13, Prop. 3.2, arXiv v1 p. 5].
The @{term:def:lattice/lattice} $S_\Co$ is @{term:def:saturation/primitive}, so $\Pic(X)\neq S_\Co$ exactly when the @{term:def:period-map/period} of $X$ is @{term:def:orthogonal-complement/orthogonal} to a nonzero vector of $T_\Co$, and the @{term:def:period-map/periods} with that property form a countable union of proper @{term:def:closed-analytic-subset/closed-analytic-subsets} of $\bD(T_\Co)$.

::: {.lemma #lem:coble-k3-negative-curves title="Curves of negative square on the K3 cover, and the classes orthogonal to the canonical class"}

Let $S$ be @{term:def:picard-general-coble}.

1. An @{term:def:irreducible-closed-subset/irreducible} curve $D\iscontainedin X$ with $D^2<0$ is $\bar C$ or $f^*E$ for a $(-1)$-curve $E\iscontainedin S$.
2. For every $(-1)$-curve $E\iscontainedin S$ and every $x\in\mathcal C_\Lambda$ one has $x\cdot E>0$.
3. For every $x\in\mathcal C_\Lambda$ the class $f^*x$ is @{term:def:nef-cone/nef} with $(f^*x)^2>0$, and $\bar C$ is the only @{term:def:irreducible-closed-subset/irreducible} curve $D$ with $f^*x\cdot D = 0$.
4. $S$ has no $(-2)$-curve.
:::

::: {.proof}

(1) By @{term:not:divisor-adjunction/adjunction} on the @{term:def:k3-surface/k3-surface} $X$, $D^2 = 2p_a(D)-2\ge-2$, so $D$ is a $(-2)$-curve.
Its class lies in $\Pic(X) = f^*\Pic(S)$, on which $\sigma$ acts trivially, so $\sigma(D)$ and $D$ have the same class, $D\cdot\sigma(D) = D^2<0$, and $\sigma(D) = D$.
If $\sigma$ is the identity on $D$ then $D$ lies in the fixed locus of $\sigma$, and $D=\bar C$.
Otherwise put $E\definedas f(D)$. Then $f^{-1}(E) = D\cup\sigma(D) = D$, and $f$ is unramified at the generic point of $D$, so $f^*E = D$ and $2E^2 = (f^*E)^2 = -2$, that is $E^2=-1$.
The curve $E$ is @{term:def:irreducible-closed-subset/irreducible} and is not $C$, so $K_S\cdot E = -\tfrac12 C\cdot E\le0$. @{term:not:divisor-adjunction/initial-adjunction} on $S$ gives $2p_a(E)-2 = -1+K_S\cdot E$, so $K_S\cdot E$ is [odd]{.other-sense} and at least $-1$; hence $K_S\cdot E=-1$ and $p_a(E)=0$. So $E$ is a $(-1)$-curve.

(2) Put $E'\definedas E-K_S$. Then $E'\cdot K_S = -1+1 = 0$, so $E'\in\Lambda$, and $E'^2 = -1+2-1 = 0$. The class $E'$ is not zero, because $E$ is effective and $K_S$ is not.
For $x\in\Lambda\tensor\RR$ one has $x\cdot E = x\cdot E'$.
The @{term:def:lattice/lattice} $\Lambda$ has @{term:def:signature} $(1,9)$, so no vector of positive square is @{term:def:orthogonal-complement/orthogonal} to a nonzero @{term:def:isotropic-subspace/isotropic-vector}: the form would be @{term:def:calculus-real-positivity} on their span, of dimension $2$, and that span would meet a @{term:def:definiteness/negative-definite} subspace of dimension $9$.
So $x\mapsto x\cdot E'$ has no zero on the connected set $\mathcal C_\Lambda$.
At $x_A$ its value is $A\cdot E+(A\cdot K_S)(K_S\cdot E) = A\cdot E+\tfrac12A\cdot C>0$.

(3) One has $f^*x\cdot\bar C = x\cdot C = -2x\cdot K_S = 0$ and $f^*x\cdot f^*E = 2x\cdot E>0$ by (2), and $(f^*x)^2 = 2x^2>0$.
The class $f^*A$ is @{term:def:ample-line-bundle} and $f^*x_A\cdot f^*A = 2(A^2+(A\cdot K_S)^2)>0$, so $f^*x_A$ lies in the component $\mathcal C_S$ of the @{term:not:reflection-groups-sign-convention/positive-cone} of $\Pic(X)\tensor\RR$ that contains the @{term:def:ample-cone} (@lem:k3-positive-cone-component); $f^*\mathcal C_\Lambda$ is connected, so it lies in $\mathcal C_S$.
A class of $\mathcal C_S$ that is nonnegative on every $(-2)$-curve is @{term:def:nef-cone/nef} (see [@AE22, §4D, arXiv v2 p. 17]), and by (1) the $(-2)$-curves are $\bar C$ and the curves $f^*E$. So $f^*x$ is @{term:def:nef-cone/nef}.
If $D$ is @{term:def:irreducible-closed-subset/irreducible} with $f^*x\cdot D=0$, then $D^2<0$ by the Hodge [index]{.other-sense} theorem, and by (1) and the two @{term:def:intersection-number-divisor-curve/intersection-numbers} $D=\bar C$.

(4) Let $G\iscontainedin S$ be a $(-2)$-curve. Then $G\neq C$ and $K_S\cdot G = 0$, so $G\cdot C = 0$ and $f$ is unramified over $G\cong\PP^1$. So $f^{-1}(G)$ is a disjoint union of two curves that $\sigma$ exchanges, each of square $-2$. By the proof of (1) every @{term:def:irreducible-closed-subset/irreducible} curve of negative square on $X$ is preserved by $\sigma$, which is a contradiction.
:::

::: {.lemma #lem:coble-hodge-isometries title="The Hodge isometries of the transcendental lattice"}

Let $S$ be @{term:def:picard-general-coble}. Then the @{term:def:group/group} $G_X$ of Hodge isometries of $T_X = T_\Co$ (@not:k3-automorphism-data) is $\theset{\pm\id}$, and $\sigma_*$ acts on $T_X$ as $-\id$.
:::

::: {.proof}

Let $g\in G_X$ and let $\omega$ span $H^{2,0}(X)$.
The isometry $g$ @{term:def:group-orbit/preserves} the real plane $(H^{2,0}\oplus H^{0,2})\intersect(T_X\tensor\RR)$, on which the form is @{term:def:definiteness/positive-definite}, and its @{term:def:orthogonal-complement/orthogonal-complement} in $T_X\tensor\RR$, on which the form is @{term:def:definiteness/negative-definite}. So $g$ lies in a compact @{term:def:group/group} and in the discrete @{term:def:group/group} $\Orth(T_X)$, and has finite order.
Let $g\omega = \zeta\omega$, with $\zeta$ a @{term:def:primitive-root-of-unity/primitive} $m$-th root of unity, and let $K\iscontainedin T_X\tensor\QQ$ be the @{term:def:kernel-cokernel} of $\Phi_m(g)$, for $\Phi_m$ the $m$-th cyclotomic polynomial.
Eigenvectors of an isometry for the eigenvalues $\mu,\mu'$ are @{term:def:orthogonal-complement/orthogonal} unless $\mu\mu'=1$, so the sum $K'$ of the @{term:def:kernel-cokernel/kernels} of the other cyclotomic factors is @{term:def:orthogonal-complement/orthogonal} to $K$ and to $\omega$.
The integral classes of $K'$ are then of type $(1,1)$, so they lie in $\Pic(X)\intersect T_X = 0$.
Hence $K = T_X\tensor\QQ$, the [characteristic]{.other-sense} polynomial of $g$ is a power of $\Phi_m$, and $\varphi(m)$ divides $\rank T_X = 11$.
Since $\varphi(m)$ is [even]{.other-sense} for $m>2$, this gives $m\in\theset{1,2}$ and $g=\pm\id$.

The @{term:def:endomorphism-monoid/involution} $\sigma_*$ has @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$ (@prop:coble-invariant-lattice), which meets $T_X$ in $0$. So $\sigma_*$ has no nonzero fixed vector in $T_X$, and it is $-\id$ there.
:::

::: {.proposition #prop:coble-automorphisms title="The automorphism groups of a Picard-general Coble surface and of its K3 cover"}

Let $S$ be @{term:def:picard-general-coble}, and identify $\Pic(X)$ with $\Pic(S)(2) = (\ZZ K_S\perp\Lambda)(2)$ through $f^*$.

1. The map $\varphi\mapsto\varphi_*|_{\Pic(X)}$ has @{term:def:kernel-cokernel} $\theset{\id,\sigma}$, and its @{term:def:codomain-of-a-map/image} is the @{term:def:group/group} $A_1 = P_S\intersect\widetilde\Orth(\Pic(X))$ of @cor:k3-aut-projection-kernels. So $\Aut(X)\cong A_1\times\generators{\sigma}$.
2. $A_1 = \theset{\id_{\ZZ K_S}\perp g\st g\in\Gamma_2}$.
3. Every automorphism of $X$ @{term:def:commutative-diagram/commutes} with $\sigma$, and $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong\Gamma_2$. The @{term:def:group/group} $\Aut(S)$ fixes $K_S$ and acts on $\Lambda$ through $\Gamma_2$.
4. $\Gamma_2$ has finite @{term:def:index} in $\Orth(\Lambda)$.
:::

::: {.proof}

For the @{term:def:unnodal-coble-point-set/unnodal-coble-surfaces} the inclusion $\Aut(S)\supseteq W_{10}(2)$, with $W_{10}(2)$ the subgroup of the @{term:def:weyl-group} of $E_{10}$ that acts trivially on $E_{10}/2E_{10}$, is [@CD12, Thm. 3.5, arXiv v2 p. 20], and the equality for a general surface is stated in [@CD12, Remark after the proof of Thm. 3.5, arXiv v2 p. 24].


(1) By @thm:k3-aut-fibre-product, $\varphi\mapsto(\varphi_*|_{\Pic(X)},\varphi_*|_{T_X})$ is an @{term:def:isomorphism-of-objects/isomorphism} from $\Aut(X)$ onto the @{term:def:base-scheme/fibre-product} $P_S\times_QG_X$.
By @lem:coble-hodge-isometries, $G_X=\theset{\pm\id}$. The @{term:def:group/group} $A_{T_X}$ is $2$-elementary, so $-\id$ acts trivially on it and $b(\pm\id)=1$.
The @{term:def:base-scheme/fibre-product} is therefore $\ker a\times\theset{\pm\id} = A_1\times\theset{\pm\id}$, and $\sigma$ is the element $(\id,-\id)$ by @lem:coble-hodge-isometries.

(2) *The inclusion $\supseteq$.* Let $g'\in\Gamma_2$ and $g\definedas\id_{\ZZ K_S}\perp g'$.
The @{term:def:metric-dual/dual-lattice} of $\Pic(X) = \Pic(S)(2)$ is $\tfrac12\Pic(X)$, so $A_{\Pic(X)}\cong\Pic(S)/2\Pic(S)$, and $g$ acts trivially on it. So $g\in\widetilde\Orth(\Pic(X))$.
It remains to show that $g$ @{term:def:group-orbit/preserves} $\Amp(X)$.
Let $\Delta$ be the set of classes of square $-2$ in $\Pic(X)$. A *chamber* is a connected component of the complement in $\mathcal C_S$ of the hyperplanes $\delta^{\perp}$, $\delta\in\Delta$, and $\Amp(X)$ is a chamber (@cons:chamber-cone).
For $\delta\in\Delta$, Riemann--Roch on the @{term:def:k3-surface/k3-surface} gives $\chi(\OO_X(\delta))=2+\delta^2/2=1$; Serre duality implies $h^0(\delta)+h^0(-\delta)\ge1$. Both signs cannot be effective because an @{term:def:ample-line-bundle/ample-class} pairs strictly positively with any nonzero effective divisor. Thus exactly one sign is effective.

Let $x\in\mathcal C_\Lambda$ and $p\definedas f^*x$.
By @lem:coble-k3-negative-curves(3), $p$ is @{term:def:nef-cone/nef} of positive square and $\bar C$ is the only @{term:def:irreducible-closed-subset/irreducible} curve @{term:def:orthogonal-complement/orthogonal} to $p$. If an @{term:def:effective-irreducible-root/effective-root} $\delta\in\Delta$ satisfies $\delta\cdot p=0$, take any effective representative $D=\sum_i m_iD_i$, with distinct @{term:def:irreducible-closed-subset/irreducible} curves $D_i$ and positive integer multiplicities $m_i$. Nefness gives $p\cdot D_i\ge0$ for all $i$, and $\sum_i m_i(p\cdot D_i)=0$ forces each summand to vanish. The Hodge [index]{.other-sense} theorem gives $D_i^2<0$ because $p^2>0$ and the class of each $D_i$ is nonzero (it pairs positively with an @{term:def:ample-line-bundle/ample-class}). @lem:coble-k3-negative-curves(3) then forces every $D_i$ to be $\bar C$. Thus $D=m\bar C$, and $-2=D^2=-2m^2$ gives $m=1$. Thus $\bar C$ is the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $p$.
Only finitely many classes of $\Delta$ are @{term:def:orthogonal-complement/orthogonal} to a point of a compact neighbourhood $V$ of $p$ in $\mathcal C_S$: for $y\in V$ the form $N_y(v)\definedas 2(v\cdot y)^2/y^2-v^2$ is @{term:def:definiteness/positive-definite} and depends continuously on $y$, and a class $\delta\in\Delta$ with $\delta\cdot y=0$ has $N_y(\delta)=2$, so these classes lie in a bounded subset of the @{term:def:lattice/lattice}.
So $p$ has a convex open neighbourhood $U_p\iscontainedin\mathcal C_S$ that meets no hyperplane $\delta^{\perp}$, $\delta\in\Delta$, other than $\bar C^{\perp}$.
The half $U_p^+\definedas\theset{y\in U_p\st y\cdot\bar C>0}$ is convex and meets no hyperplane, so it lies in one chamber. For an @{term:def:ample-line-bundle/ample-class} $A'$ and small $t>0$ the class $p+tA'$ is @{term:def:ample-line-bundle} and lies in $U_p^+$. So $U_p^+\iscontainedin\Amp(X)$.

The class $p'\definedas g(p) = f^*(g'x)$ is of the same kind, because $g'x\in\mathcal C_\Lambda$. So $g$ @{term:def:group-orbit/preserves} $\mathcal C_S$, it permutes the classes of $\Delta$, and it permutes the chambers.
Since $g$ fixes the class $\bar C = -f^*K_S$, the set $g(U_p^+)$ consists of classes that are positive on $\bar C$, and it contains points of $U_{p'}$; so it meets $U_{p'}^+\iscontainedin\Amp(X)$.
The chamber $g(\Amp(X))$ contains $g(U_p^+)$, so it meets $\Amp(X)$, and $g(\Amp(X))=\Amp(X)$, that is $g\in P_S$.

*The inclusion $\iscontainedin$.* Let $s\in A_1$, and let $\varphi\in\Aut(X)$ be the automorphism with $\varphi_* = s\perp\id_{T_X}$.
Then $\varphi_*$ @{term:def:commutative-diagram/commutes} with $\sigma_*$, so $\varphi$ @{term:def:commutative-diagram/commutes} with $\sigma$ by (1), and $\varphi$ @{term:def:group-orbit/preserves} the fixed curve $\bar C$.
So $s$ fixes $f^*K_S = -\bar C$, and $s = \id_{\ZZ K_S}\perp s'$ with $s'\in\Orth(\Lambda)$.
The @{term:def:group/group} $P_S$ @{term:def:group-orbit/preserves} $\mathcal C_S$ (@lem:k3-positive-cone-component), and $f^*\mathcal C_\Lambda$ is the set of classes of $\mathcal C_S$ @{term:def:orthogonal-complement/orthogonal} to $\bar C$; so $s'(\mathcal C_\Lambda)=\mathcal C_\Lambda$.
Since $s$ acts trivially on $\Pic(S)/2\Pic(S)$ and $\Lambda$ is a direct summand of $\Pic(S)$, $s'$ acts trivially on $\Lambda/2\Lambda$. So $s'\in\Gamma_2$.

(3) By (1) the element $\sigma_*$ is central, and $\varphi\mapsto\varphi_*$ is @{term:def:injective-map/injective}, so every $\varphi\in\Aut(X)$ @{term:def:commutative-diagram/commutes} with $\sigma$ and descends to $S = X/\sigma$. An automorphism of $X$ over $S$ is $\id$ or $\sigma$.
An automorphism $\psi$ of $S$ @{term:def:group-orbit/preserves} $C$, the only member of $\abs{-2K_S}$. The cover $f$ is defined by the line bundle $\OO_S(-K_S)$ and a section of its square with zero locus $C$ (@prop:coble-k3-cover), and $\psi$ carries these data to themselves up to a scalar on the section; so $\psi$ lifts to $X$.
Hence $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong A_1$, and the action on $\Pic(S)$ is the one in (2), because $f^*\psi_* = \varphi_*f^*$ for a lift $\varphi$ of $\psi$.

(4) The @{term:def:kernel-cokernel} of $\Orth(\Lambda)\to\mathrm{GL}(\Lambda/2\Lambda)$ has finite @{term:def:index}, and the subgroup of $\Orth(\Lambda)$ that @{term:def:group-orbit/preserves} $\mathcal C_\Lambda$ has @{term:def:index} $2$. $\Gamma_2$ is their intersection.
:::

::: {.proposition #prop:coble-moved-minus-two-class title="The Picard-general periods, and a $(-2)$-class that the covering involution moves"}

Let $\bD=\bD(T_\Co)$, let $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$ and $Z=\bigcup_{\delta\in\Delta(T_\Co)}\qty(H_\delta\intersect\bD)$ be the arrangement of @prop:the-coble-locus-in-the-period-domain, let $\mch_{-2d}$ be the $(-2d)$-Heegner divisor of @def:heegner-divisor, and let $(X_\pi,\iota)$ be the @{term:def:marked-coble-cover} of @prop:the-coble-locus-in-the-period-domain(2), its cohomology read as $\lkt$ through its marking, with $S_\Co\subseteq\Pic(X_\pi)$ the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of @prop:coble-period-domain(1) and $T_\Co=S_\Co^{\perp\lkt}$ its @{term:def:orthogonal-complement/orthogonal-complement} (@prop:coble-period-domain(2)).

1. For $\pi\in\bD\sm Z$, $\Pic(X_\pi)=S_\Co$ if and only if $\pi\notin\bigcup_{d\ge1}\mch_{-2d}$. That union is countable, each $\mch_{-2d}$ is a proper @{term:def:closed-analytic-subset} of $\bD$, its complement is dense in $\bD$, and it contains $Z=\mch_{-2}$ properly.
2. Let $\delta\in T_\Co$ have $\delta^2=-4$, and let $\pi\in H_\delta\cap\bD$ lie on no $H_\epsilon$ with $\epsilon\in T_\Co\setminus\QQ\delta$. Such @{term:def:period-map/periods} form a dense subset of $H_\delta\cap\bD$. Let $e_0\in S_\Co$ be the class of square $2$ of @prop:coble-period-domain(1). Then $\pi\in\bD\setminus Z$, and $e_0+\delta$ is a $(-2)$-class of $\Pic(X_\pi)$ with $\iota(e_0+\delta)=e_0-\delta\ne e_0+\delta$.
:::

::: {.proof}

1. An @{term:def:orthogonal-complement/orthogonal} class of $T_\Co$ is what enlarges $\Pic$. The classes $e_0,\dots,e_{10}$ of @prop:coble-period-domain(1) "span a sublattice of $\Pic(X)$ isometric to $S_\Co$", and they "span $M$ primitively in $\lkt$" (proof of @lem:d2a-coble-moduli-quotient), so $S_\Co$ is @{term:def:saturation/primitive} in $\lkt$ and $\lkt\tensor\QQ=S_\Co\tensor\QQ\oplus T_\Co\tensor\QQ$. The $(1,1)$-classes are the integral classes @{term:def:orthogonal-complement/orthogonal} to the @{term:def:period-map/period} ([@Huy16, Ch. 6, §2.4], in the form @thm:coble-classical-substack-is-open-dense-and-proper uses: "A class $\ell\in H^2(X_0,\ZZ)$ is of type $(1,1)$ on $X_u$ if and only if $\mathcal P(u)\in\ell^{\perp}$"), and $\pi\subseteq T_\Co\tensor\CC$, so a class $m+t$ with $m\in S_\Co\tensor\QQ$ and $t\in T_\Co\tensor\QQ$ is @{term:def:orthogonal-complement/orthogonal} to $\pi$ exactly when $t$ is. Hence if $\Pic(X_\pi)\neq S_\Co$ there is $v\in\Pic(X_\pi)\sm S_\Co$, its second component $t\in T_\Co\tensor\QQ$ is nonzero and @{term:def:orthogonal-complement/orthogonal} to $\pi$, and $t=\delta/n$ for some such $\delta\in T_\Co$; conversely such a $\delta$ lies in $\Pic(X_\pi)$ and not in $S_\Co$.
   *Its square is negative.* If $\delta^2>0$ then $\pi\oplus\RR\delta$ is @{term:def:definiteness/positive-definite} of dimension $3$, and $T_\Co\tensor\RR$ has @{term:def:maximal-positive-definite-subspace/positive-index} $2$ (it has @{term:def:signature} $(2,9)$, @prop:coble-transcendental). If $\delta^2=0$, then $\delta$ lies in no @{term:def:definiteness/positive-definite} subspace of dimension $2$: taking a @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pair} $\delta,\eta$ with $\delta\cdot\eta=1$, one has $T_\Co\tensor\RR=\langle\delta,\eta\rangle\oplus W$ with $W$ of @{term:def:signature} $(1,8)$, and $\delta^{\perp}=W\oplus\RR\delta$, so $\pi\subseteq\delta^{\perp}$ would meet $\RR\delta$ trivially and project to a @{term:def:definiteness/positive-definite} $2$-plane of $W$. So $\delta^2=-2d$ with $d\ge1$, that is $\pi\in\mch_{-2d}$, which is the union "$\Union_{\delta\in N,\ \delta^2=-2d}\theset{[\omega]\in\bD(N)\suchthat\omega\cdot\delta=0}$" of @def:heegner-divisor.
   *The Heegner union.* For a compact set $K\subset\bD$, regard each @{term:def:period-map/period} as an oriented positive two-plane $P$. On $P^\perp$ the negative of the quadratic form is @{term:def:definiteness/positive-definite}. Compactness gives a constant $c_K>0$ such that $-(v,v)\ge c_K\lVert v\rVert^2$ whenever $P\in K$ and $v\perp P$, for a fixed @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}. Thus a vector of square $-2d$ whose hyperplane meets $K$ has bounded @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}, and only finitely many @{term:def:lattice/lattice} vectors qualify. This proves local finiteness of the fixed-square hyperplanes, as in @prop:the-coble-locus-in-the-period-domain(1). Each $\mch_{-2d}$ is therefore @{term:def:closed-subset/closed} analytic, and it is proper by the Baire theorem since its individual hyperplanes are proper. The total union is countable and has dense complement. It contains $Z=\mch_{-2}$. For an @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} $e,f$ of the $U(2)$ summand, $\delta=e-f$ has square $-4$; part 2 gives @{term:def:period-map/periods} in $H_\delta$ outside $Z$, proving [strict]{.other-sense} containment.

2. The space $H_\delta\cap\bD$ is nonempty of type-IV @{term:def:signature} $(2,8)$. For every $\epsilon\notin\QQ\delta$, its intersection with $H_\epsilon$ is a proper @{term:def:closed-analytic-subset}. The complement of these countably many subsets is dense by the Baire theorem. No vector of square $-2$ is rationally proportional to $\delta$, since its proportionality factor would have rational square $1/2$. Hence every @{term:def:period-map/period} in that complement avoids $Z$ and gives a @{term:def:marked-coble-cover} by @prop:the-coble-locus-in-the-period-domain(2), with $\delta\in\Pic(X_\pi)$ by part 1. Scalar multiples define the same hyperplane: $H_{n\delta}=H_\delta$ for $n\ne0$. Consequently such a @{term:def:period-map/period} still lies in $\mch_{-4n^2}$ for every positive integer $n$.
   *The class.* $e_0\cdot\delta=0$ because $S_\Co\perp T_\Co$, so $\xi\definedas e_0+\delta$ is an integral class @{term:def:orthogonal-complement/orthogonal} to $\pi$ with $\xi^2=2-4=-2$: it is a $(-2)$-class of $\Pic(X_\pi)$. The @{term:def:endomorphism-monoid/involution} acts on $\Pic(X_\pi)$ as $\id$ on $S_\Co$ and as $-\id$ on $\Pic(X_\pi)\intersect T_\Co$ (@cons:coble-involution, @prop:coble-transcendental), so $\iota(\xi)=e_0-\delta\neq e_0+\delta=\xi$ because $\delta\neq0$.
:::

## Inertia and period stabilizers

The @{term:def:group-orbit/stabilizer} of a point of $U$ in $\Orth(T_\Co)$ is finite (@lem:period-stabiliser-finite), whereas the @{term:def:endomorphism-monoid/automorphism-group} of an @{term:def:unnodal-coble-point-set/unnodal} classical Coble cover is infinite (@lem:coble-automorphism-group-is-infinite(3)). An @{term:def:equivalence-of-objects} of stacks would identify these @{term:def:group/groups}. For the eleven-class-labelled stack, the deck @{term:def:endomorphism-monoid/involution} instead supplies nontrivial inertia at every object; it does not preserve a full K3 marking (@def:marked-coble-cover).

::: {.lemma #lem:automorphism-group-under-an-equivalence title="An equivalence of categories carries an automorphism group isomorphically onto the automorphism group of the image"}

Let $F\colon\mca\to\mcb$ be an @{term:def:equivalence-of-objects} of categories, that is a functor admitting a quasi-inverse $G$ [@stacks-001J, Definition 4.2.17], and let $x$ be an object of $\mca$. Then
$$F\colon\Aut_{\mca}(x)\too\Aut_{\mcb}(Fx),\qquad f\longmapsto F(f),$$
is an @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:endomorphism-monoid/automorphism-groups} of @def:endomorphism-monoid.
:::

::: {.proof}

Let $\eta\colon\id_\mca\isoto G\circ F$ and $\epsilon\colon F\circ G\isoto\id_\mcb$ be natural @{term:def:isomorphism-of-objects/isomorphisms}, which exist by [@stacks-001J, Definition 4.2.17]. Since $F$ is a functor, $F(\id_x)=\id_{Fx}$ and $F(f\circ g)=F(f)\circ F(g)$, so $f\mapsto F(f)$ is a homomorphism of the @{term:def:semigroup-monoid/monoids} $\Hom(x,x)\to\Hom(Fx,Fx)$, and it carries units to units, hence restricts to the @{term:def:group/groups} $\Aut$ of @def:endomorphism-monoid.

*Injectivity.* Let $f\colon x\to x$ with $F(f)=\id_{Fx}$. Then $GF(f)=\id_{GFx}$, and naturality of $\eta$ at $f$ reads $GF(f)\circ\eta_x=\eta_x\circ f$; so $\eta_x\circ f=\eta_x$, and $f=\id_x$ because $\eta_x$ is an @{term:def:isomorphism-of-objects/isomorphism}.

*Surjectivity.* Let $h\colon Fx\to Fx$ be an automorphism and put $f\definedas\eta_x^{-1}\circ G(h)\circ\eta_x$, an automorphism of $x$. Then
$$F(f)=F(\eta_x)^{-1}\circ FG(h)\circ F(\eta_x).$$
Put $\sigma\definedas\epsilon_{Fx}\circ F(\eta_x)\in\Aut_{\mcb}(Fx)$. Cancelling $F(\eta_x)$ and using naturality of $\epsilon$ at $h$, which reads $\epsilon_{Fx}\circ FG(h)=h\circ\epsilon_{Fx}$, gives
$$\sigma\circ F(f)\circ\sigma^{-1}=\epsilon_{Fx}\circ FG(h)\circ\epsilon_{Fx}^{-1}=h.$$
So $F(f)=\sigma^{-1}\circ h\circ\sigma$, and as $h$ runs over $\Aut_{\mcb}(Fx)$ so does $\sigma^{-1}\circ h\circ\sigma$. Hence the @{term:def:codomain-of-a-map/image} of $\Aut_{\mca}(x)$ is all of $\Aut_{\mcb}(Fx)$, and $F$ is a bijection there.

:::

::: {.proposition #prop:no-identification-with-the-period-domain title="Inertia obstructs period-domain presentations"}

Let $\bD\definedas\bD(T_\Co)^+$ be the @{term:def:hsd-period-domain/period-domain} of @def:type-iv-period-domain, let $Z$ be the $(-2)$-arrangement of @prop:the-coble-locus-in-the-period-domain and put $U\definedas\bD\sm Z$. Let $\mcM^{\mathrm{lab}}_\Co$ be the marked stack of @rmk:coble-labelled-versus-unlabelled and $\mcM_\Co$ the stack of @def:coble-moduli-functor. Then:

1. *Automorphisms in a quotient of $U$ are finite, and those of $U$ are trivial.* Let $G\iscontainedin\Orth(T_\Co)$ be a subgroup and let $[U/G]$ be the quotient stack of [@Noo05, Definition 3.3]. For a point $\tilde x\in U$ the @{term:def:endomorphism-monoid/automorphism-group} of the object $(\tilde x)$ of $[U/G]$ over a point is the stabiliser
$$G_{\tilde x}=\theset{g\in G\mid g\tilde x=\tilde x}$$
of @def:group-orbit, which is contained in $\Stab_{\Orth(T_\Co)}(\tilde x)$ and is therefore finite (@lem:period-stabiliser-finite). For $G=1$ the statement reads: the stack @{term:def:classifying-object/represented} by the space $U$ has trivial @{term:def:endomorphism-monoid/automorphism-group} at every object.

2. *The eleven-class-labelled stack is not $U$.* $\mcM^{\mathrm{lab}}_\Co$ is not equivalent to the stack @{term:def:classifying-object/represented} by $U$. "The covering @{term:def:endomorphism-monoid/involution} $\iota$ is a nontrivial automorphism of every labelled object" (@rmk:coble-labelled-versus-unlabelled(2)), so the @{term:def:endomorphism-monoid/automorphism-group} of every object of $\mcM^{\mathrm{lab}}_\Co$ contains $\theset{\id,\iota}\cong\ZZ/2$, whereas by (1) every object of the stack @{term:def:classifying-object/represented} by $U$ has @{term:def:endomorphism-monoid/automorphism-group} $\theset{\id}$; an @{term:def:equivalence-of-objects} would identify the two (@lem:automorphism-group-under-an-equivalence). This clause is a statement about the objects of $\mcM^{\mathrm{lab}}_\Co$, whose marking is the eleven classes, and it is not a statement about the $\varphi$-marked covers of @def:marked-coble-cover; see @rmk:what-the-marked-isotropy-is(3).

3. *The unmarked stack is not a quotient of $U$ by isometries.* For no subgroup $G\iscontainedin\Orth(T_\Co)$ is $\mcM_\Co$ equivalent to $[U/G]$; in particular this fails for $G=\widetilde\Orth^+(T_\Co)$ of @def:gamma-co-groups(3). Let $S_0$ be an @{term:def:unnodal-coble-point-set/unnodal} classical @{term:def:coble-surface} over $\CC$, the blow-up of $\PP^2$ at the ten nodes of an @{term:def:irreducible-closed-subset/irreducible} sextic with no $(-2)$-curve, with its $\mathrm{K3}$ double cover and covering @{term:def:endomorphism-monoid/involution}. It is an object of $\mcM_\Co$ over a point (@def:coble-moduli-functor, @lem:d2-unpolarised-family(1)), and one exists (@rmk:coble-automorphisms-infinite(1)). Its @{term:def:endomorphism-monoid/automorphism-group} in $\mcM_\Co$ is infinite: $\Aut(S_0)$ is infinite by @lem:coble-automorphism-group-is-infinite(3), and by [@CD12, Theorem 3.5], whose hypothesis is "Let $X$ be an @{term:def:unnodal-coble-point-set/unnodal-coble-surface}" and whose conclusion is that $\mathrm{Aut}(X)^*$ contains $W_{10}(2)$; and the @{term:def:endomorphism-monoid/automorphism-group} of the object surjects onto $\Aut(S_0)$ (@rmk:d2-involution-moduli-of-ae22). By (1) every object of $[U/G]$ over a point has finite @{term:def:endomorphism-monoid/automorphism-group}. An @{term:def:equivalence-of-objects} would identify the two by @lem:automorphism-group-under-an-equivalence.

:::

::: {.proof}

1. By @lem:action-groupoid-fibre-product the quotient stack $[U/G]$ is presented by the action groupoid, whose objects over a space $W$ are the continuous maps $W\to U$ and whose @{term:def:cells/morphisms} $x\to y$ are the pairs $(g,x)$ with $g\colon W\to G$ locally constant and $y=gx$. Over a point $W=\mathrm{pt}$ the objects are the points $\tilde x\in U$ and the endomorphisms of $\tilde x$ are the pairs $(g,\tilde x)$ with $g\tilde x=\tilde x$, that is the elements of $G_{\tilde x}$; composition is multiplication in $G$, so $\Aut(\tilde x)=G_{\tilde x}$ (@def:endomorphism-monoid). Since $G\iscontainedin\Orth(T_\Co)$ and $\tilde x$ is a @{term:def:definiteness/positive-definite} $2$-plane in $T_\Co\tensor\RR$ (@def:type-iv-period-domain), $G_{\tilde x}\iscontainedin\Stab_{\Orth(T_\Co)}(\tilde x)$ is finite (@lem:period-stabiliser-finite); and $\bD(T_\Co)$ is of @{term:def:signature} $(2,9)$ (@prop:coble-period-domain(2)), so that lemma applies to it. For $G=1$ the @{term:def:group/group} $G_{\tilde x}$ is trivial.

2. This is (1) with $G=1$ and @rmk:coble-labelled-versus-unlabelled(1), whose clause counts $\iota$ as an automorphism of the labelled object because a labelling records the eleven classes and $\iota$ @{term:def:group-orbit/preserves} each of them, and @lem:automorphism-group-under-an-equivalence, applied to the @{term:def:equivalence-of-objects} of the two stacks restricted to their @{term:def:fiber-over-point/fibre} categories over a point. The marking used is the eleven classes of $\mcM^{\mathrm{lab}}_\Co$; on a $\varphi$-marked cover of @def:marked-coble-cover the @{term:def:endomorphism-monoid/involution} is not an automorphism, $\varphi\circ\iota^*\circ\varphi^{-1}=\rho\neq\id$ (@def:marked-coble-cover), so nothing here decides a stack built on that marking.

3. *The witness is an object.* By @thm:coble-classical-substack-is-open-dense-and-proper(3) there are objects $S_0$ of $\mcM_\Co$ over $\CC$ with $\Pic(X)^-=0$, and by @thm:coble-classical-substack-is-open-dense-and-proper(1) such an $S_0$ lies outside $\mcN\union\mcT$: it has no $(-2)$-curve, and every birational @{term:def:cells/morphism} $S_0\to\PP^2$ is the blow-up of the ten @{term:def:nodal-curve/ordinary-nodes} of an @{term:def:irreducible-closed-subset/irreducible} sextic. So $S_0$ is @{term:def:unnodal-coble-point-set/unnodal} and classical, and it is the object of @lem:d2-unpolarised-family(1) at that sextic. Its @{term:def:endomorphism-monoid/automorphism-group} is infinite. @lem:coble-automorphism-group-is-infinite(3) applies to it, and so does [@CD12, Theorem 3.5], a @{term:def:coble-surface} there being one with $K^2=-1$ and $\abs{-2K}$ an @{term:def:irreducible-closed-subset/irreducible} curve [@CD12, §3, opening definition before §3.1], which @thm:coble-smooth-antibicanonical-is-a-plane-blowup(1) gives. The @{term:def:endomorphism-monoid/automorphism-group} of the object maps onto $\Aut(S_0)$, with @{term:def:kernel-cokernel} $\theset{\id,\iota}$ (@rmk:d2-involution-moduli-of-ae22), so it is infinite. In $[U/G]$ every @{term:def:endomorphism-monoid/automorphism-group} over a point is finite by (1). @lem:automorphism-group-under-an-equivalence then excludes an @{term:def:equivalence-of-objects}, for every subgroup $G$ of $\Orth(T_\Co)$, and $\widetilde\Orth^+(T_\Co)$ is one.

:::

::: {.remark #rmk:what-the-marked-isotropy-is title="Markings, coarse periods and inertia"}

1. The invariant-marked problem has finite nontrivial inertia, including the deck @{term:def:endomorphism-monoid/involution} (@rmk:coble-labelled-versus-unlabelled(1)). On the @{term:def:picard-general-coble} locus with trivial [projective]{.other-sense} @{term:def:period-map/period} @{term:def:group-orbit/stabilizer}, the inertia is exactly the deck sign by @thm:gamma-co-labelled-equality. This does not imply an @{term:def:equivalence-of-objects} of stacks over a larger @{term:def:hsd-period-domain/period} locus; @thm:coble-chamber-stack-presentations(3) gives a chamber obstruction [even]{.other-sense} with the invariant marking retained. Full K3 markings, in contrast, have trivial inertia by cohomological faithfulness [@AE25, Theorem 3.4].

2. Coarse @{term:def:period-map/periods}. A coarse period-space identification forgets @{term:def:endomorphism-monoid/automorphism-groups}. It therefore does not imply either stack @{term:def:equivalence-of-objects} excluded by @prop:no-identification-with-the-period-domain. The integral central sign of the specified family over $B$ remains the question @qst:gamma-co-sign-is-realised.

3. *Markings.* The eleven-class marking consists of the eleven classes $e_0,\dots,e_{10}$ of @rmk:coble-labelled-versus-unlabelled, which are part of the objects of $\mcM^{\mathrm{lab}}_\Co$. A full marking is the isometry $\varphi\colon H^2(X,\bZ)\isoto\lkt$ of @def:marked-coble-cover, and $\iota$ does not preserve it: $\varphi\circ\iota^*\circ\varphi^{-1}=\rho\neq\id$ (@def:marked-coble-cover), so $\iota$ is not an automorphism of a $\varphi$-marked cover and the argument of clause (2) does not apply to that datum.
:::

::: {.remark #rmk:universal-object-of-the-coble-stack title="The universal object and its forgetful maps"}



1. *The universal object over the stack.* A moduli stack in groupoids carries the object given by its identity @{term:def:cells/morphism}, the tautological family over itself; so $\mcM_\Co$ and $\mcM^{\partial}_\En$ each carry a universal object, and this part is formal.
2. Presentation and @{term:def:permutation-representation/representation}. The family of @lem:d2-unpolarised-family(2) over $V$ descends to $B$ and $\bar B$. Its classifying map to the classical stack is smooth and surjective by @prop:coble-stack-as-quotient. The stack is recovered from this family together with its full plane-model Čech groupoid, not from the @{term:def:base-scheme/base} alone. In particular $\bar B$ is itself a quotient stack; a @{term:def:scheme-as-lrs/scheme} atlas of it gives a @{term:def:scheme-as-lrs/scheme} presentation of the classical cover stack. The @{term:def:codomain-of-a-map/image} is the classical open dense substack and omits $S_{Z_8}$ (@thm:coble-classical-substack-is-open-dense-and-proper), although every object of the wider functor has a plane model with possibly infinitely near double points (@thm:coble-smooth-antibicanonical-is-a-plane-blowup). No @{term:def:scheme-as-lrs/scheme} or algebraic space represents the cover groupoid on any nonempty open substack: at every geometric object the nonidentity deck @{term:def:endomorphism-monoid/involution} is an automorphism, while the groupoid @{term:def:classifying-object/represented} by a @{term:def:scheme-as-lrs/scheme} or algebraic space has only identity automorphisms. An @{term:def:equivalence-of-objects} would preserve these @{term:def:endomorphism-monoid/automorphism-groups}, a contradiction. The intrinsic classical @{term:def:hsd-period-domain/period} space $M_\Co$ of @not:coble-classical-moduli-space instead classifies @{term:def:isomorphism-of-objects/isomorphism} classes; its coarse-space role does not assert that it represents this groupoid or admits descent of the universal cover.
3. *The Enriques locus.* The free-involution stack is the canonical-cover gerbe constructed in @lem:enriques-partial-compactification-stack, and has the actual universal K3 cover and quotient. The unpolarized Enriques stack has its tautological surface family but retaining a chosen cover changes its inertia. The @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient stack is a different analytic moduli problem.
:::

::: {.remark #rmk:coble-enriques-not-a-map title="The one-node Enriques boundary"}

The Coble--Enriques [comparison]{.other-sense} is a boundary construction [@DK13, §§1, 3]. A smooth Coble cover has an @{term:def:endomorphism-monoid/involution} with a fixed rational curve; a smooth Enriques cover has a fixed-point-free @{term:def:endomorphism-monoid/involution}. @{term:def:base-scheme/initial-base-change} [preserves]{.other-sense} these fixed-locus types. Contracting the Coble fixed curve gives the @{term:def:nodal-k3-surface/nodal} cover on the boundary of @thm:coble-equivariant-one-node-boundary.

The forgetful map $\mcM_\Co\to\mathfrak{Inv}$ identifies Coble covers with the stated smooth-involution locus (@lem:d0-coble-stack-in-involution-stack). Their [comparison]{.other-sense} with Enriques covers is the @{term:def:equivalence-of-objects} with the one-node boundary and its smoothing in @thm:coble-equivariant-one-node-boundary.
:::
