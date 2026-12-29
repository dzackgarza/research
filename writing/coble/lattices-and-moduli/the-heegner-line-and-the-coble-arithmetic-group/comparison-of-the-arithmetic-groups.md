# Stable, Heegner and centralizer groups {#sec-gamma-co-comparison}

The @{term:conv:stable-subgroup/stable} @{term:def:group/group} is
$$
\widetilde\Orth^+(T_\Co) \definedas \Orth^+(T_\Co)^* = \Orth^+(T_\Co)\intersect\discriminantkernel{T_\Co}.
$$

::: {.proposition #prop:gamma-co-in-heegner-group title="The stable group inside the Heegner group"}

Let $\delta\in\ten$ be the $(-2)$ vector of @lem:coble-heegner-vector, so that $\delta^{\perp\ten} = T_\Co$, the sublattice $\ZZ\delta\oplus T_\Co$ has @{term:def:index} $2$ in $\ten$, and the gluing class is $\tfrac12\zeta\in A_{T_\Co}$; let $\gent$ be the degree-$2$ Enriques @{term:def:group/group} of @prop:gamma-en-two-gluing.
Put
$$
\Gamma^{\mathrm{Hdg}}_\Co
\definedas
\theset{\;
\varphi\in\Orth^+(T_\Co)
\;\middle|\;
\exists\, g\in\Stab_{\gent}(\ZZ\delta)\ \text{with}\ \restrictionof{g}{T_\Co} = \varphi
\;}
,
$$
the part of the @{term:def:codomain-of-a-map/image} of @def:gamma-co-en that lies in $\Orth^+(T_\Co)$.
Then

1. $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma^{\mathrm{Hdg}}_\Co$, by $\varphi\mapsto\varphi\oplus\id_{\ZZ\delta}$;
2. $\widetilde\Orth^+(T_\Co) = \ker\qty{\Gamma^{\mathrm{Hdg}}_\Co\too\Orth(A_{T_\Co}, q_{T_\Co})}$, so $\widetilde\Orth^+(T_\Co)$ is normal in $\Gamma^{\mathrm{Hdg}}_\Co$ and
   $$
   [\Gamma^{\mathrm{Hdg}}_\Co : \widetilde\Orth^+(T_\Co)]
   = \abs{\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co}}
   \leq \abs{W(E_8)} = 696\,729\,600
   ;
   $$
3. $\Gamma^{\mathrm{Hdg}}_\Co = \widetilde\Orth^+(T_\Co)$ if and only if every element of $\gent$ that @{term:def:group-orbit/preserves} the Heegner line acts trivially on the discriminant form of $T_\Co$.
:::

::: {.proof}

(1) Let $\varphi\in\widetilde\Orth^+(T_\Co)$.
The isometry $g_T \definedas \varphi\oplus\id_{\ZZ\delta}$ of $\ZZ\delta\oplus T_\Co$ acts as the identity on $A_{\ZZ\delta}\oplus A_{T_\Co}$: on the second summand because $\varphi\in\ker\rho_{T_\Co}$, and on the first because $A_{\ZZ\delta}\cong\ZZ/2\ZZ$ has trivial @{term:def:endomorphism-monoid/automorphism-group}.
It therefore @{term:def:group-orbit/preserves} the gluing subgroup $\generators{(\tfrac12\delta, \tfrac12\zeta)}$ of @lem:coble-heegner-vector, and by @cor:liftable-automorphisms it extends over the @{term:def:overlattice} $\ten$ while fixing $\ZZ\delta$ pointwise.
The extension acts trivially on $A_{\ten} = H^{\perp}/H$, since that is a subquotient of the @{term:def:metric-dual/discriminant-group} on which $g_T$ is the identity.
In the description of @prop:gamma-en-two-gluing take $g_S = \id_{S_\En}$: it fixes $h$, and $\bar g_T\circ\gamma = \gamma = \gamma\circ\bar g_S$ because $\bar g_T = \id$.
Hence $g_T\in\gent$ by that proposition, and $g_T(\delta) = \delta$, so $g_T\in\Stab_{\gent}(\ZZ\delta)$ and its restriction to $T_\Co$ is $\varphi$.

(2) An element of $\Gamma^{\mathrm{Hdg}}_\Co$ is an isometry of $T_\Co$, so its @{term:def:codomain-of-a-map/image} under $\rho_{T_\Co}$ is defined without a choice of lift, and by (1) the @{term:def:kernel-cokernel} is $\Orth^+(T_\Co)\intersect\ker\rho_{T_\Co} = \widetilde\Orth^+(T_\Co)$.
The @{term:def:index} equals the order of the @{term:def:codomain-of-a-map/image} by the first @{term:def:isomorphism-of-objects/isomorphism} theorem.

For the bound, the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\ZZ\delta)$ is a subgroup of that of $\gent$.
Restricting $g\in\gent$ to $T_\Co$ gives an isometry with the same discriminant action on the common factor: by @prop:coble-discriminant-group every isometry of $q_{T_\Co}$ fixes the class $\tfrac12\zeta$ and respects the @{term:def:orthogonal-sum/orthogonal} decomposition $A_{T_\Co} = \ZZ\tfrac12\zeta\perp A^0$ with $A^0\cong A_{E_{10}(2)}$, so the @{term:def:discriminant-rep/discriminant-representation} factors through the @{term:def:isomorphism-of-objects/isomorphism} $\Orth(A_{T_\Co},q_{T_\Co})\iso\Orth(A^0, q_{T_\Co}|_{A^0})$; under it $A^0 = A_{U(2)}\oplus A_{E_8(2)} = A_{\ten}$ with the same form, which is the identification of $A_{\ten}$ with $H^{\perp}/H$ used in @thm:normalization. On $A_{\ten}$ the @{term:def:codomain-of-a-map/image} of $\gent$ is the $\gamma$-transport of the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(S_\En)}(h)$ described in @prop:gamma-en-two-gluing.
That @{term:def:codomain-of-a-map/image} is a quotient of $\Stab_{\Orth(S_\En)}(h)$, which by @prop:polarization-stabilizer-enriques is isomorphic to $\theset{\pm1}\times W(E_8)$ of order $2\abs{W(E_8)}$ and whose reduction to the @{term:def:metric-dual/discriminant-group} has $\id_U\oplus(-\id_{E_8})$ in its @{term:def:kernel-cokernel} by the last claim of that proposition; so the @{term:def:codomain-of-a-map/image} has order at most $\abs{W(E_8)}$, and the same bound holds for $\rho_{T_\Co}(\Gamma^{\mathrm{Hdg}}_\Co)$.

(3) By (2), the @{term:def:index} is one exactly when the @{term:def:codomain-of-a-map/image} is trivial.
:::

::: {.proposition #prop:gamma-co-in-theta-centralizer title="The stable group inside the Coble centralizer"}

Let $S_\Co\injects\lkt$ be the @{term:def:primitive-embedding} of @prop:coble-invariant-lattice, with complement $T_\Co$ and gluing anti-isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$, and let $\theta_\Co\in\Orth(\lkt)$ be the sign @{term:def:endomorphism-monoid/involution} of @prop:theta-co-exists, whose eigenspaces are $T_\Co$ and $S_\Co$.
Let $\tilde h_\Co\in S_\Co$ be the @{term:def:pullback-square} of the degree-$2$ Coble @{term:def:numerical-polarization/polarization} (@def:coble-polarization-classes), of square $4$, and put
$$
\Gamma^\theta_\Co
\definedas
\theset{\;
\varphi\in\Orth^+(T_\Co)
\;\middle|\;
\exists\, g\in Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab_{\Orth(\lkt)}(\tilde h_\Co)
\ \text{with}\ \restrictionof{g}{T_\Co} = \varphi
\;}
,
$$
the part of the @{term:def:codomain-of-a-map/image} of that intersection that lies in $\Orth^+(T_\Co)$.
Then $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma^\theta_\Co$, $\widetilde\Orth^+(T_\Co) = \ker\qty{\Gamma^\theta_\Co\too\Orth(A_{T_\Co},q_{T_\Co})}$, and $[\Gamma^\theta_\Co : \widetilde\Orth^+(T_\Co)] = \abs{\rho_{T_\Co}(\Gamma^\theta_\Co)}$.
:::

::: {.proof}

By @prop:theta-co-exists an isometry of $\lkt$ @{term:def:commutative-diagram/commutes} with $\theta_\Co$ exactly when it @{term:def:group-orbit/preserves} both eigenspaces, and by @thm:automorphism-lifting-criterion a pair $(g_S, g_T)\in\Orth(S_\Co)\times\Orth(T_\Co)$ that @{term:def:group-orbit/preserves} both extends over the @{term:def:overlattice} $\lkt$ of $S_\Co\oplus T_\Co$ exactly when $\bar g_T\circ\gamma_\Co = \gamma_\Co\circ\bar g_S$.
So $Z_{\Orth(\lkt)}(\theta_\Co)$ is the set of such pairs.

For $\varphi\in\widetilde\Orth^+(T_\Co)$ the pair $(\id_{S_\Co}, \varphi)$ satisfies the condition, since $\bar\varphi = \id$; and $\id_{S_\Co}$ fixes $\tilde h_\Co$.
So $\varphi$ lies in $\Gamma^\theta_\Co$, which is the inclusion.
An element of $\Gamma^\theta_\Co$ is an isometry of $T_\Co$, so its discriminant @{term:def:codomain-of-a-map/image} is defined without a choice of lift, and the @{term:def:kernel-cokernel} is $\Orth^+(T_\Co)\intersect\ker\rho_{T_\Co} = \widetilde\Orth^+(T_\Co)$; the @{term:def:index} is the order of the @{term:def:codomain-of-a-map/image}.
:::

::: {.lemma #lem:gamma-co-is-tilde-o-plus title="The stable group is $\widetilde\Orth^+(T_\Co)$"}

With $\Orth^+(L)\definedas\Theta_\bR(L)$ of @def:lattice-spinor-kernels and $\widetilde\Orth^+(L)$ the @{term:def:pullback-square} of $\widetilde\Orth(L)=\ker\rho_L$ along the inclusion $\Orth^+(L)\injects\Orth(L)$,
$$
\widetilde\Orth^+(T_\Co)=\Orth^+(T_\Co)\cap\ker\rho_{T_\Co}.
$$
:::

::: {.proof}

The left side is $\Orth^+(T_\Co)\intersect\ker\rho_{T_\Co}$ by the definition of $\widetilde\Orth^+(T_\Co)$ above, and the right side is the same intersection by the definition of a @{term:def:pullback-square} along an inclusion: the @{term:def:pullback-square} of $\ker\rho_L$ along $\Orth^+(L)\injects\Orth(L)$ is the set of those $g\in\Orth^+(L)$ whose @{term:def:codomain-of-a-map/image} lies in $\ker\rho_L$.
:::

::: {.proposition #prop:gamma-co-two-definitions title="Discriminant images of the Heegner and centralizer groups"}

Let $\Gamma^{\mathrm{Hdg}}_\Co$ and $\Gamma^\theta_\Co$ be the @{term:def:group/groups} of @prop:gamma-co-in-heegner-group and @prop:gamma-co-in-theta-centralizer.
Then:

1. $\Gamma^{\mathrm{Hdg}}_\Co = \widetilde\Orth^+(T_\Co)$ if and only if $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = 1$, and $\Gamma^\theta_\Co = \widetilde\Orth^+(T_\Co)$ if and only if $\rho_{T_\Co}\qty{\Gamma^\theta_\Co} = 1$;
2. both $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co}$ and $\rho_{T_\Co}\qty{\Gamma^\theta_\Co}$ are subgroups of the finite @{term:def:group/group} $\Orth(A_{T_\Co}, q_{T_\Co})$, of order $46\,998\,591\,897\,600$ by @prop:coble-discriminant-group;
3. $\rho_{T_\Co}\qty{\Gamma^\theta_\Co}\neq1$ exactly when some $g\in Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab_{\Orth(\lkt)}(\tilde h_\Co)$ has $\restrictionof{g}{T_\Co}$ acting nontrivially on $A_{T_\Co}$, whether or not $\restrictionof{g}{T_\Co}$ lies in $\Orth^+(T_\Co)$.
:::

::: {.proof}

(1) is the second claim of each of the two propositions, which identifies $\widetilde\Orth^+(T_\Co)$ with the @{term:def:kernel-cokernel} of the respective finite @{term:def:codomain-of-a-map/image}, together with the first @{term:def:isomorphism-of-objects/isomorphism} theorem; a @{term:def:kernel-cokernel} is everything exactly when the @{term:def:codomain-of-a-map/image} is trivial.
(2) an isometry of $T_\Co$ has a discriminant @{term:def:codomain-of-a-map/image}, so each @{term:def:codomain-of-a-map/image} is a subgroup of the finite @{term:def:group/group} acting on $A_{T_\Co}$, and the order of that @{term:def:group/group} is the one @prop:coble-discriminant-group computes.
(3) unwinds the definition of $\Gamma^\theta_\Co$ as the set of restrictions of the elements of that intersection, so a nontrivial @{term:def:codomain-of-a-map/image} is a restriction acting nontrivially on $A_{T_\Co}$, and conversely.
The definition of $\Gamma^\theta_\Co$ also requires $\restrictionof{g}{T_\Co}\in\Orth^+(T_\Co)$, and this can be arranged. Let $w\in T_\Co$ have $w^2 = 2$ — $\zeta$ of the $\generators{2}$ summand, for instance — so that $s_w\in\ker\rho_{T_\Co}$ and $\spinornorm_\bR(s_w) = [-1]$ by @prop:gamma-co-reflective-set(2) and its proof.
The pair $(\id_{S_\Co}, s_w)$ satisfies the compatibility of @thm:automorphism-lifting-criterion because $\bar s_w = \id$, so it extends to an isometry $\hat h$ of $\lkt$ with $\hat h|_{S_\Co} = \id_{S_\Co}$ and $\hat h|_{T_\Co} = s_w$; then $g\hat h$ @{term:def:commutative-diagram/commutes} with $\theta_\Co$, fixes $\tilde h_\Co$, has restriction $\restrictionof{g}{T_\Co}s_w$ with the same discriminant action as $\restrictionof{g}{T_\Co}$, and spinor @{term:def:spinor-norm/norm} multiplied by $-1$.
So one of $\restrictionof{g}{T_\Co}$ and $\restrictionof{g}{T_\Co}s_w$ is in $\Orth^+(T_\Co)$, and it lies in $\Gamma^\theta_\Co$ with nontrivial @{term:def:codomain-of-a-map/image}.
:::

::: {.lemma #lem:polarization-stabilizer-discriminant-nontrivial title="The finite image of the polarization stabilizer is not trivial"}

Let $C = U\oplus E_8$ and $S_\En = C(2) = U(2)\oplus E_8(2)$ be the @{term:def:lattice/lattices} of @def:enriques-lattice, where $E_8$ is @{term:def:definiteness/negative-definite} in that definition's convention, and let $h = u_0+w_0$ be the degree-$2$ @{term:def:numerical-polarization/polarization} class of $S_\En$; put $v \definedas u_0-w_0$.
Then the @{term:def:reflection-in-a-vector/reflection} $s_v$ is an isometry of $S_\En$ fixing $h$, and it acts nontrivially on $A_{S_\En}$; consequently the subgroup $\rho_{S_\En}\qty{\Stab_{\Orth(S_\En)}(h)}$ whose order bounds the @{term:def:index} in @prop:gamma-co-in-heegner-group is not trivial.
:::

::: {.proof}

In $S_\En$ one has $u_0^2 = w_0^2 = 0$ and $b(u_0,w_0) = 2$, so $v^2 = -4$ and $\divisibility_{S_\En}(v) = 2$; the @{term:def:reflection-in-a-vector/reflection} is therefore the integral isometry $s_v(x) = x + \tfrac12 b(x,v)v$ of @def:spinor-norm.
It fixes $h$: $b(h,v) = b(u_0+w_0,\,u_0-w_0) = 0-2+2-0 = 0$, hence $s_v(h) = h$.

For the discriminant, the class of $u_0/2$ lies in $S_\En^*$, because $b_{S_\En} = 2\,b_C$ and $u_0, y\in C$ give $b_{S_\En}(u_0/2, y) = b_C(u_0,y)\in\ZZ$ for every $y\in S_\En$.
Then $b(u_0/2, v) = \tfrac12\qty{b(u_0,u_0) - b(u_0,w_0)} = -1$, so
$$
s_v\qty{\tfrac12 u_0} = \tfrac12 u_0 - \tfrac12 v = \tfrac12 w_0
,$$
and $\tfrac12 w_0 - \tfrac12 u_0 = \tfrac12(w_0-u_0)$ has coordinates $(-\tfrac12, \tfrac12, 0,\dots,0)$ in the @{term:def:based-module} $u_0, w_0$ together with a @{term:def:based-module} of $E_8(2)$, so it is not in $S_\En$.
Hence $\rho_{S_\En}(s_v)\neq\id$ while $s_v(h) = h$, which is the claim.
:::

::: {.proposition #prop:gamma-co-heegner-strict title="The Heegner description is strictly larger, by exactly $\abs{W(E_8)}$"}

The inclusion $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma^{\mathrm{Hdg}}_\Co$ of @prop:gamma-co-in-heegner-group is [strict]{.other-sense}, and
$$
\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} \;=\; G_\Co \definedas \rho_{S_\En}\qty{\Stab_{\Orth(S_\En)}(h)},
\qquad
[\Gamma^{\mathrm{Hdg}}_\Co:\widetilde\Orth^+(T_\Co)] \;=\; \abs{G_\Co} \;=\; \abs{W(E_8)} \;=\; 696\,729\,600
,$$
the two finite @{term:def:codomain-of-a-map/images} being identified through the gluing anti-isometry $\gamma$.
:::

::: {.proof}

Let $s_v$ be the @{term:def:reflection-in-a-vector/reflection} of @lem:polarization-stabilizer-discriminant-nontrivial, so $v = u_0-w_0\in S_\En$, $s_v(h) = h$ and $\rho_{S_\En}(s_v)\neq\id$; put $c \definedas \gamma\,\rho_{S_\En}(s_v)\,\gamma^{-1}\in\Orth(q_{\ten})$, which is nontrivial.

*Surjectivity.*
$T_\Co$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\rho_{T_\Co}\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is onto (@thm:two-elementary-surjectivity).
By @prop:coble-discriminant-group every isometry of $q_{T_\Co}$ fixes the class $\zeta/2$ and respects the decomposition $A_{T_\Co} = \ZZ(\zeta/2)\perp A^0$, so the @{term:def:permutation-representation/representation} (@def:discriminant-rep) factors through $\Orth(q_{T_\Co})\iso\Orth(q_{T_\Co}|_{A^0})$, and $A^0$ is identified with $A_{\ten}$ as in the proof of @prop:gamma-co-in-heegner-group.
Choose $\varphi\in\Orth(T_\Co)$ whose class is the one matching $c$ under that identification.

*Extension.*
$\varphi$ fixes $\zeta/2$, so $\varphi\oplus\id_{\ZZ\delta}$ @{term:def:group-orbit/preserves} the gluing subgroup $\generators{(\delta/2,\,\zeta/2)}$ of @lem:coble-heegner-vector and by @cor:liftable-automorphisms extends over the index-two @{term:def:overlattice} $\ten$ to an isometry $g$ with $g(\delta) = \delta$ and $\restrictionof{g}{T_\Co} = \varphi$.

*Membership in $\gent$.*
By that extension the class of $g$ in $\Orth(q_{\ten})$ is the class of $\varphi$ on $A^0$, that is $c = \gamma\rho_{S_\En}(s_v)\gamma^{-1}$; so $\bar g_T\circ\gamma = \gamma\circ\bar g_S$ with $g_S = s_v$, and $s_v(h) = h$.
By @prop:gamma-en-two-gluing this is exactly the condition for $g\in\gent$, and $g(\delta) = \delta$, so $g\in\Stab_{\gent}(\ZZ\delta)$ with nontrivial $\rho_{T_\Co}(\restrictionof{g}{T_\Co})$.

*The component condition.*
If $\varphi\notin\Orth^+(T_\Co)$, use the proof of @prop:gamma-co-two-definitions(3): $s_\zeta\in\ker\rho_{T_\Co}$ has $\spinornorm_\bR(s_\zeta) = [-1]$, so $(\id_{S_\En}, s_\zeta)$ glues and extends to an isometry $h'$ of $\ten$ with $h'(\delta) = \delta$, $\restrictionof{h'}{T_\Co} = s_\zeta$ and trivial class; hence $h'\in\gent$ with partner $\id_{S_\En}$, and $gh'\in\Stab_{\gent}(\ZZ\delta)$ has restriction $\varphi s_\zeta\in\Orth^+(T_\Co)$ with the same nontrivial class.

So $\Gamma^{\mathrm{Hdg}}_\Co$ contains an element of $\Orth^+(T_\Co)$ acting nontrivially on $A_{T_\Co}$, which by @prop:gamma-co-two-definitions(1) makes the inclusion [strict]{.other-sense}.

*The other inclusion, hence equality.*
Nothing above used anything about $s_v$ except that it lies in $\Stab_{\Orth(S_\En)}(h)$, so the construction applies to every element of that @{term:def:group-orbit/stabilizer} and gives $\gamma\,G_\Co\,\gamma^{-1}\subseteq\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co}$.
Conversely $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co}\subseteq\gamma\,G_\Co\,\gamma^{-1}$: that is the containment in the proof of @prop:gamma-co-in-heegner-group(2), where the @{term:def:codomain-of-a-map/image} of $\gent$ in $\Orth(q_{\ten})$ is identified with the $\gamma$-transport of the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(S_\En)}(h)$ (@prop:gamma-en-two-gluing) and $\Gamma^{\mathrm{Hdg}}_\Co$ is the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\ZZ\delta)\iscontainedin\gent$ under restriction.
So the two @{term:def:codomain-of-a-map/images} are equal, and by @prop:gamma-co-in-heegner-group(2) the @{term:def:index} is their common order.

*The order of $G_\Co$.*
By @prop:polarization-stabilizer-enriques, $\Stab_{\Orth(S_\En)}(h)\iso\Orth(h^{\perp C}) = \Orth\qty{\generators{-2}\oplus E_8} = \theset{\pm1}\times W(E_8)$, of order $2\abs{W(E_8)}$; the first factor is the @{term:def:reflection-in-a-vector/reflection} $s_{u_0-w_0}$ in the $\generators{-2}$ direction $u_0-w_0$ of $h^{\perp C}$, and the second is $W(E_8)$ acting on $E_8$.
In the coordinates of $C$ — the module of $S_\En = C(2)$ — an isometry acts on $A_{S_\En} = C/2C$ by its reduction modulo $2$ (@prop:twisted-unimodular-discriminant), each factor acting trivially on the other's summand.
The two factors behave differently there: $s_{u_0-w_0}$ acts nontrivially, since it moves the class of $u_0/2$ (@lem:polarization-stabilizer-discriminant-nontrivial), whereas the element $\id_U\oplus(-\id_{E_8})$, which is the @{term:def:codomain-of-a-map/image} of $-\id_{E_8} = w_0\in W(E_8)$ and not of $s_{u_0-w_0}$, is trivial modulo $2$.
The $W(E_8)$ factor meets the @{term:def:kernel-cokernel} in $\theset{\pm\id_{E_8}}$, the @{term:def:kernel-cokernel} of the reduction $W(E_8)\to\Orth(E_8/2E_8)$ (@lem:weyl-E8-mod-two).
Hence the @{term:def:kernel-cokernel} of $\Stab_{\Orth(S_\En)}(h)\to\Orth(A_{S_\En})$ is $\theset{1,\ \id_U\oplus(-\id_{E_8})}$, of order $2$, and
$$
\abs{G_\Co} = \frac{2\abs{W(E_8)}}{2} = \abs{W(E_8)} = 696\,729\,600
.$$
:::

## The $\theta$-description: the Coble-side gluing statement {#sec-theta-gluing}

::: {.proposition #prop:theta-co-gluing title="The image of the $\theta$-description is the transported $S_\Co$-stabilizer"}

Let $S_\Co\injects\lkt$ be the @{term:def:primitive-embedding} of @prop:coble-invariant-lattice with complement $T_\Co$ and gluing anti-isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$, and let $\Gamma^\theta_\Co$ be the @{term:def:group/group} of @prop:gamma-co-in-theta-centralizer.
Then
$$
\rho_{T_\Co}\qty{\Gamma^\theta_\Co}
=
\gamma_\Co\,\rho_{S_\Co}\qty{\Stab_{\Orth(S_\Co)}(\tilde h_\Co)}\,\gamma_\Co^{-1}
\qquad\text{in}\qquad \Orth(A_{T_\Co}, q_{T_\Co}),
$$
and consequently
$$
\Gamma^\theta_\Co = \widetilde\Orth^+(T_\Co) \iff \rho_{S_\Co}\qty{\Stab_{\Orth(S_\Co)}(\tilde h_\Co)} = 1,
\qquad
[\Gamma^\theta_\Co : \widetilde\Orth^+(T_\Co)] = \abs{\rho_{S_\Co}\qty{\Stab_{\Orth(S_\Co)}(\tilde h_\Co)}}.
$$
:::

::: {.proof}

*One inclusion.*
Let $\varphi\in\Gamma^\theta_\Co$, so $\varphi = \restrictionof{g}{T_\Co}$ for some $g\in Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab_{\Orth(\lkt)}(\tilde h_\Co)$.
By @prop:theta-co-exists $g$ @{term:def:group-orbit/preserves} both eigenspaces, so $g = \psi\oplus\varphi$ with $\psi = \restrictionof{g}{S_\Co}\in\Orth(S_\Co)$; it fixes $\tilde h_\Co\in S_\Co$, so $\psi\in\Stab_{\Orth(S_\Co)}(\tilde h_\Co)$.
By @thm:automorphism-lifting-criterion the pair $(\psi,\varphi)$ glues, that is $\bar\varphi\circ\gamma_\Co = \gamma_\Co\circ\bar\psi$, which is the statement $\rho_{T_\Co}(\varphi) = \gamma_\Co\rho_{S_\Co}(\psi)\gamma_\Co^{-1}$.

*The other inclusion.*
Let $\psi\in\Stab_{\Orth(S_\Co)}(\tilde h_\Co)$ and put $c \definedas \gamma_\Co\bar\psi\gamma_\Co^{-1}\in\Orth(q_{T_\Co})$.
$T_\Co$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\rho_{T_\Co}$ is onto (@thm:two-elementary-surjectivity) and there is $\varphi_0\in\Orth(T_\Co)$ with $\rho_{T_\Co}(\varphi_0) = c$; then the pair $(\psi,\varphi_0)$ satisfies the compatibility of @thm:automorphism-lifting-criterion, so it extends to an isometry $g\in\Orth(\lkt)$ preserving both eigenspaces, that is commuting with $\theta_\Co$ (@prop:theta-co-exists), and fixing $\tilde h_\Co$ because $\psi$ does.
If $\varphi_0\in\Orth^+(T_\Co)$ then $\varphi_0\in\Gamma^\theta_\Co$ and $c$ is its @{term:def:codomain-of-a-map/image}.
If not, let $\hat h\in\Orth(\lkt)$ be the extension of $(\id_{S_\Co}, s_\zeta)$ given by @prop:gamma-co-two-definitions(3); it also @{term:def:commutative-diagram/commutes} with $\theta_\Co$ and fixes $\tilde h_\Co$, and $g\hat h$ has restriction $\varphi_0 s_\zeta\in\Orth^+(T_\Co)$ with the same @{term:def:lattice-discriminant-class/discriminant-class}, because $\rho_{T_\Co}(s_\zeta) = \id$.
So $c\in\rho_{T_\Co}(\Gamma^\theta_\Co)$ either way, and the two @{term:def:codomain-of-a-map/images} are equal.
The two corollaries are @prop:gamma-co-two-definitions(1) and the first @{term:def:isomorphism-of-objects/isomorphism} theorem.
:::

::: {.lemma #lem:coble-stabilizer-discriminant-nontrivial title="The $\tilde h_\Co$-stabilizer of $S_\Co$ has nontrivial discriminant image"}

Let $C = \Pic(S)\cong\latI_{1,10}$, and let $h_\Co = F_1+F_2\in C$, with $F_i^2 = 0$ and $F_1\cdot F_2 = 1$, be the degree-$2$ @{term:def:numerical-polarization} of @def:coble-polarization-classes. Write
$$
C \;\iso\; \generators{K}\oplus U\oplus E_8,
\qquad K^2 = -1,
$$
with $K = K_S$, $U = \generators{F_1,F_2}$ the @{term:def:hyperbolic-plane} and $E_8$ the negative-definite @{term:def:lattice/lattice} of @thm:E8-characterization.
This decomposition holds: $\generators{K_S}$ [splits]{.other-sense} (@def:hyperbolic-plane) $C$ with complement $K_S^\perp$, @{term:def:even-lattice/even} and unimodular of @{term:def:signature} $(1,9)$ (@prop:canonical-perp-is-e10); $U\iscontainedin K_S^\perp$ because $F_1,F_2\in K_S^\perp$, and $U$ is unimodular, so it [splits]{.other-sense} $K_S^\perp$ (@prop:unimodular-splits); the complement of $U$ in $K_S^\perp$ is @{term:def:even-lattice/even}, unimodular and @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} $8$, hence isometric to $E_8$ (@thm:E8-characterization).
The @{term:def:pullback-square} $f^*$ identifies $C(2)$ with $S_\Co = f^*\Pic(S)$, and $\tilde h_\Co = f^*h_\Co$ has $\tilde h_\Co^2 = 2\cdot2 = 4$.
Put $u\definedas f^*F_1$ and $w\definedas f^*F_2$, so that $u^2 = w^2 = 0$, $u\cdot w = 2$ and $u+w = \tilde h_\Co$, and put $v \definedas u-w = f^*(F_1-F_2)$.
Then $v^2 = -4$, $v$ is @{term:def:saturation/primitive}, $b(\tilde h_\Co, v) = 0$, and the @{term:def:reflection-in-a-vector/reflection} $s_v$ is an isometry of $S_\Co$ fixing $\tilde h_\Co$ with $\rho_{S_\Co}(s_v)\neq\id$.
Consequently $\rho_{S_\Co}\qty{\Stab_{\Orth(S_\Co)}(\tilde h_\Co)}\neq1$.
:::

::: {.proof}

$v^2 = u^2 - 2\,u\cdot w + w^2 = 0-4+0 = -4$, and $b(\tilde h_\Co, v) = u^2 - u\cdot w + w\cdot u - w^2 = 0$, so $s_v(\tilde h_\Co) = \tilde h_\Co$ as soon as $s_v$ is an isometry.

*Primitivity.*
Suppose $v = kx$ with $k\geq2$ and $x$ integral. Then $-4 = v^2 = k^2x^2$, so $k^2\mid 4$ and $x^2 = -4/k^2$; the only integer value left is $k = 2$, giving $x^2 = -1$, and an @{term:def:even-lattice} has no vector of square $-1$.
So $v$ is @{term:def:saturation/primitive}.

*Integrality.*
$S_\Co = C(2)$ with $C$ unimodular, so $b_{S_\Co} = 2\,b_C$ and $b_{S_\Co}(v,S_\Co) = 2\ZZ$: every @{term:def:saturation/primitive-vector} of a @{term:def:form-twist} $C(2)$ has @{term:def:lattice-divisibility/divisibility} $2$.
Hence $s_v(x) = x + \tfrac12 b(x,v)v = x + b_C(x,v)v$ is an isometry of $S_\Co$.

Nontrivial @{term:def:lattice-discriminant-class/discriminant-class}.
$C$ is unimodular and $v$ @{term:def:saturation/primitive}, so the functional $b_C(\cdot,v)$ is unimodular and some $x\in S_\Co$ has $b_C(x,v) = 1$; for that $x$,
$$
s_v(x) - x = v \notin 2S_\Co
,$$
since $v$ is @{term:def:saturation/primitive}.
Under $A_{S_\Co} = S_\Co/2S_\Co$ — the identification of @prop:twisted-unimodular-discriminant — reduction modulo $2$ is the discriminant action, so $\rho_{S_\Co}(s_v)\neq\id$.
:::

::: {.corollary #cor:theta-co-strict title="The $\theta$-description is strictly larger"}

$\widetilde\Orth^+(T_\Co)\subsetneq\Gamma^\theta_\Co$, with $[\Gamma^\theta_\Co:\widetilde\Orth^+(T_\Co)] = \abs{\rho_{S_\Co}(\Stab_{\Orth(S_\Co)}(\tilde h_\Co))}$, which @prop:theta-co-index evaluates as $\abs{W(E_8)} = 696\,729\,600$.
:::

::: {.proof}

Immediate from @prop:theta-co-gluing and @lem:coble-stabilizer-discriminant-nontrivial: the @{term:def:codomain-of-a-map/image} there is nontrivial, and it is a subgroup of $\Orth(A_{T_\Co},q_{T_\Co})$ of @prop:coble-discriminant-group.
:::

::: {.proposition #prop:theta-co-index title="The index of the $\theta$-description"}

$[\Gamma^\theta_\Co:\widetilde\Orth^+(T_\Co)] = \abs{W(E_8)} = 696\,729\,600$, the same number as the Heegner @{term:def:index} of @prop:gamma-co-heegner-strict.
:::

::: {.proof}

By @prop:theta-co-gluing the @{term:def:index} is $\abs{\rho_{S_\Co}(\Stab_{\Orth(S_\Co)}(\tilde h_\Co))}$. Write $C = \generators{K}\oplus U\oplus E_8$ with $K^2 = -1$ and $h = h_\Co = F_1+F_2$, as in @lem:coble-stabilizer-discriminant-nontrivial. Through $f^*\colon C(2)\iso S_\Co$ one has $\Orth(S_\Co) = \Orth(C)$, and the @{term:def:group-orbit/stabilizer} of $\tilde h_\Co = f^*h$ corresponds to the @{term:def:group-orbit/stabilizer} of $h$; below, $v = F_1-F_2\in C$.

*The shape of $h^{\perp C}$.*
$h^{\perp C} = \generators{K}\oplus\generators{v}\oplus E_8$ with $K^2 = -1$, $v = F_1-F_2$ of square $-2$ and the $E_8$ form; it is @{term:def:definiteness/negative-definite} and has determinant
$$
\det(h^{\perp C}) = \det(C)\cdot\frac{[C:\ZZ h\oplus h^{\perp C}]^2}{\det(\ZZ h)} = 1\cdot\frac{4}{2} = 2,
$$
since $\det(\ZZ h) = 2$ and the @{term:def:index} is $2$.
Its @{term:def:root-system-base/root-system} — the vectors of square $-2$ — is exactly $\theset{\pm v}$ together with the $240$ roots of $E_8$: a vector $x = aK + bv + e$ has
$$
x^2 = -a^2 - 2b^2 + e^2 = -2,
$$
which solves as $e^2 = a^2 + 2b^2 - 2$; since $e^2 \in 2\ZZ_{\leq0}$ we need $a^2 + 2b^2 \leq 2$, and the cases are $a = 0$, $b = 0$ giving $e^2 = -2$ with $e$ a root of $E_8$; $a = 0$, $b = \pm1$ giving $e = 0$; $a = \pm1$, $b = 0$ giving the [odd]{.other-sense} value $e^2 = -1$; and $a = \pm1$, $b = \pm1$ giving the positive value $e^2 = 1$. The last two do not occur.

The @{term:def:group-orbit/stabilizer}.
The restriction $\Stab_{\Orth(C)}(h)\to\Orth(h^{\perp C})$ is an @{term:def:isomorphism-of-objects/isomorphism}: an isometry of $h^{\perp C}$ acts trivially on $A_{h^{\perp C}} = \ZZ/2\ZZ$, whose @{term:def:endomorphism-monoid/automorphism-group} is trivial, so the pair $(\id_h,\varphi)$ @{term:def:group-orbit/preserves} the glue subgroup of $\ZZ h\oplus h^{\perp C}$ in $C$ and extends by @thm:automorphism-lifting-criterion with $u = \id$.
On $h^{\perp C}$, an isometry permutes roots, and by the count above the roots are the disjoint union of $\theset{\pm v}$ and the @{term:def:root-system-base/root-system} of $E_8$; the two components have different @{term:def:rank-of-free-module/ranks}, so an isometry @{term:def:group-orbit/preserves} each, hence @{term:def:group-orbit/preserves} $\generators{v}$ and also its @{term:def:orthogonal-complement/orthogonal-complement} $\generators{K}\oplus E_8$, in which the roots span $E_8$. It therefore @{term:def:group-orbit/preserves} $E_8$ and fixes $\generators{K}$, which is the @{term:def:orthogonal-complement/orthogonal-complement} of $\generators{v}\oplus E_8$.
Hence
$$
\Stab_{\Orth(S_\Co)}(\tilde h_\Co) \;\iso\; \theset{\pm1}_K\times\langle s_v\rangle\times \Orth(E_8), \qquad \abs{\cdot} = 2\cdot2\cdot\abs{W(E_8)} = 4\abs{W(E_8)},
$$
using $\Orth(E_8) = W(E_8)$, since $-\id = w_0$ lies in $W(E_8)$.

The @{term:def:codomain-of-a-map/image}.
By @prop:twisted-unimodular-discriminant, $\rho_{S_\Co}(g) = \id$ exactly for $g\equiv\id\bmod 2$ on $C/2C$.
Of the three factors: $1$ and $s_K$ are trivial there, because $s_K(x) = x + 2b(x,K)K$ when $K^2 = -1$; $-\id_{E_8}$ is trivial because $-1\equiv1\bmod2$; $s_v$ is not, because $s_v(F_1) = F_1 + b(F_1,v)v = F_1 - v = F_2$ and $F_2 - F_1 = -v$ is not in $2C$, $v$ being @{term:def:saturation/primitive}; and $W(E_8)$ meets the @{term:def:kernel-cokernel} in $\theset{\pm1}$, that being the @{term:def:kernel-cokernel} of $W(E_8)\to\Orth(E_8/2E_8)$ ([@CCN+85], as in @prop:gamma-co-heegner-strict).
So the @{term:def:kernel-cokernel} has order $2\cdot2 = 4$ and
$$
\abs{\rho_{S_\Co}(\Stab_{\Orth(S_\Co)}(\tilde h_\Co))} = \frac{4\abs{W(E_8)}}{4} = \abs{W(E_8)} = 696\,729\,600
.$$
:::

## The congruence comparison {#sec-congruence-comparison}

::: {.definition #def:congruence-group title="The congruence group and block-compatibility" defines="$P$; congruence group; gamma-cong-co-2|$\Gamma^{\mathrm{cong}}_{\Co,2}$; block-compatible"}

Let
$$
P \definedas \Orth(q_{U(2)})\times\Orth(q_{E_8(2)}) \leq \Orth(A_{T_\Co}, q_{T_\Co}),
$$
made a subgroup of $\Orth(A_{T_\Co},q_{T_\Co})$ by the identity on $\ZZ\tfrac12\zeta$, which every isometry of $q_{T_\Co}$ fixes (@prop:coble-discriminant-group).
The @{term:def:congruence-group/congruence-group} is $\Gamma^{\mathrm{cong}}_{\Co,2}\definedas\rho_{T_\Co}^{-1}(P)\leq\Orth(T_\Co)$.
The gluing $\gamma$ of @prop:gamma-en-two-gluing, respectively $\gamma_\Co$ of @prop:theta-co-exists, is @{term:def:congruence-group/block-compatible} if it maps the $U(2)$ block $A_{U(2)}$ of its @{term:def:codomain-of-a-map/source} onto the $U(2)$ block $A_{U(2)}$ of $A_{T_\Co}$.
:::

::: {.lemma #lem:coble-discriminant-blocks title="The $U(2)$ block of the Coble discriminant forms"}

Let $A^0 = A_{U(2)}\perp A_{E_8(2)}$, of order $1024$, with the @{term:def:discquad} $q$ of $U(2)\oplus E_8(2)$ or of its negative.
Let $A$ be either $A^0$ or a @{term:def:polarization/nondegenerate} finite quadratic form $\ZZ k\perp A^0$ with $k$ of order $2$; these are the shapes of $A_{S_\En}$, and of $A_{S_\Co}$ with $k = [K/2]$ and $A_{T_\Co}$ with $k = [\zeta/2]$.
Then:

1. the only $\Orth(q_{E_8(2)})$-invariant subgroups of $A_{E_8(2)}$ are $0$ and $A_{E_8(2)}$, and $A_{U(2)}$ is the only subgroup of $A^0$ of order $4$ invariant under $\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$;
2. the @{term:def:group-orbit/orbits} of $\Orth(q_{A^0})$ on $A^0$ are $\set{0}$, the $527$ nonzero classes with $q = 0$, and the $496$ classes with $q = 1$;
3. if $A = \ZZ k\perp A^0$, every isometry of $q_A$ fixes $k$, restriction to $A^0$ is an @{term:def:isomorphism-of-objects/isomorphism} $\Orth(q_A)\iso\Orth(q_{A^0})$, and the @{term:def:group-orbit/orbits} of $\Orth(q_A)$ on $A$ are the @{term:def:group-orbit/orbits} of (2) and their translates by $k$, of sizes $1, 1, 527, 527, 496, 496$;
4. $\Stab_{\Orth(q_A)}\qty{A_{U(2)}} = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$, and some $g\in\Orth(q_A)$ has $g(A_{U(2)})\neq A_{U(2)}$; so if an anti-isometry $\gamma$ with @{term:def:codomain-of-a-map/source} $A$ is @{term:def:congruence-group/block-compatible}, then $\gamma\circ g$ is not;
5. if $A'$ is a second form of the shapes above with the same two summands $A_{U(2)}$, $A_{E_8(2)}$ — as $A_{S_\En}$ and $A_{T_\En}$ are — then there is an anti-isometry $A\too A'$ with $\gamma(A_{U(2)}) = A_{U(2)}$, and one without that property.
:::

::: {.proof}

Write $H = A_{U(2)}$ and $E = A_{E_8(2)} = E_8/2E_8$.
On $A^0$ the form $q$ takes values in $\ZZ/2\ZZ$, so $(A^0,q)$ is a quadratic space over $\bF_2$; its bilinear form is @{term:def:polarization/nondegenerate} because $A^0$ is an @{term:def:orthogonal-sum/orthogonal} summand of a @{term:def:polarization/nondegenerate} discriminant form, so Witt's extension theorem applies to it and to $E$.
On $H$ the three nonzero classes $[e'/2]$, $[f'/2]$ and $[(e'+f')/2]$, for a standard @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} (@def:based-module) $e',f'$ of $U(2)$ with $e'\cdot f' = 2$, have the values $q = \tfrac14(e')^2 = 0$, $\tfrac14(f')^2 = 0$ and $\tfrac14(e'+f')^2 = 1$; on $E$ the $120$ classes of value $1$ are the @{term:def:codomain-of-a-map/images} of the $240$ roots of $E_8$, and the other $135$ nonzero classes have value $0$.

(1) Let $W\leq E$ be a nonzero $\Orth(q_E)$-invariant subgroup and $x\in W$ nonzero. By Witt's extension theorem $\Orth(q_E)$ is transitive on the nonzero classes of each value of $q$, so $W$ contains every nonzero class of value $q(x)$. If $q(x) = 1$, these are the @{term:def:codomain-of-a-map/images} of the roots, which span $E$. If $q(x) = 0$, then $W$ has at least $136 > 128 = \tfrac12\abs{E}$ elements. In both cases $W = E$.
Let $W\leq A^0$ be a subgroup of order $4$ invariant under $\Orth(q_H)\times\Orth(q_E)$. Its projection to $E$ along $H$ is $\Orth(q_E)$-invariant of order at most $4 < 256$, hence $0$. So $W\leq H$, and $W = H$.

(2) For $h\in H$ and $e\in E$ one has $q(h+e) = q(h)+q(e)$. So $3\cdot136+1\cdot120 = 528$ classes of $A^0$ have value $0$, the zero class included, and $3\cdot120+1\cdot136 = 496$ have value $1$. By Witt's extension theorem the nonzero classes of one value form one @{term:def:group-orbit/orbit}.

(3) Since $k\perp A^0$ and $b_A$ is @{term:def:polarization/nondegenerate}, $b(k,k) = \tfrac12$. For $x = \epsilon k+a$ with $a\in A^0$ one has $b(a,a)\equiv q(a)\equiv0\pmod 1$, so $b(x,x) = \tfrac\epsilon2 = b(x,k)$. If $c\in A$ also satisfies $b(x,x) = b(x,c)$ for every $x$, then $c-k$ is @{term:def:orthogonal-complement/orthogonal} to $A$, so $c = k$. An isometry @{term:def:group-orbit/preserves} $b$, so it fixes $k$ and @{term:def:group-orbit/preserves} $k^\perp = A^0$; conversely every isometry of $q_{A^0}$ extends by $k\mapsto k$. The @{term:def:group-orbit/orbits} follow from (2), because $q(k+a) = q(k)+q(a)$.

(4) An isometry that @{term:def:group-orbit/preserves} $H$ fixes $k$ by (3) when $A = \ZZ k\perp A^0$, so it @{term:def:group-orbit/preserves} $A^0$ and hence $H^\perp\intersect A^0 = E$; this gives the @{term:def:group-orbit/stabilizer}. The class of value $1$ in $H$ and the @{term:def:codomain-of-a-map/image} $r\in E$ of a root lie in one @{term:def:group-orbit/orbit} by (2) and (3), so some $g$ maps the first to $r\notin H$, and $g(H)\neq H$. If $\gamma(H) = H$, then $\gamma(g(H))\neq\gamma(H) = H$.

(5) The map that is the identity on each of the two summands is an isometry $A\too A'$ carrying $H$ to $H$, and both $q_A$ and $q_{A'}$ take values in $\tfrac12\ZZ/\ZZ$, where $q = -q$; so that map is an anti-isometry, and composing it with the $g$ of (4) gives one that moves the block.
:::

::: {.lemma #lem:overgroups-of-gamma-co title="Overgroups of the stable group in $\Orth^+(T_\Co)$"}

Let $G$ be a @{term:def:group/group} with $\widetilde\Orth^+(T_\Co)\leq G\leq\Orth^+(T_\Co)$. Then
$$
G = \rho_{T_\Co}^{-1}\qty{\rho_{T_\Co}(G)}\intersect\Orth^+(T_\Co)
\qquad\text{and}\qquad
[G:\widetilde\Orth^+(T_\Co)] = \abs{\rho_{T_\Co}(G)}.
$$
:::

::: {.proof}

$\widetilde\Orth^+(T_\Co) = \Orth^+(T_\Co)\intersect\ker\rho_{T_\Co}$ (@sec-gamma-co-comparison), so the @{term:def:kernel-cokernel} of $\rho_{T_\Co}$ on $G$ is $\widetilde\Orth^+(T_\Co)$, which gives the @{term:def:index}.
The left side is contained in the right side. Let $x$ be in the right side, and choose $y\in G$ with $\rho_{T_\Co}(y) = \rho_{T_\Co}(x)$. Then $y^{-1}x\in\Orth^+(T_\Co)\intersect\ker\rho_{T_\Co} = \widetilde\Orth^+(T_\Co)\leq G$, so $x\in G$.
:::

::: {.proposition #prop:gamma-cong-eq-heegner title="The Heegner description and the congruence description"}

Let $\Gamma^{\mathrm{Hdg}}_\Co$ and $\Gamma^\theta_\Co$ be the @{term:def:group/groups} of @prop:gamma-co-in-heegner-group and @prop:gamma-co-in-theta-centralizer, and put $P_{S_\En}\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})\leq\Orth(A_{S_\En},q_{S_\En})$ and $P_{S_\Co}\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})\leq\Orth(A_{S_\Co},q_{S_\Co})$.
Then

1. $\abs{\Orth(q_{U(2)})} = 2$ and $\abs{\Orth(q_{E_8(2)})} = \tfrac12\abs{W(E_8)} = 348\,364\,800$, so
   $$
   \abs{P} = 2\cdot 348\,364\,800 = 696\,729\,600 = \abs{W(E_8)}
   ;$$
2. $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = \gamma P_{S_\En}\gamma^{-1} = \Stab_{\Orth(q_{T_\Co})}\qty{\gamma(A_{U(2)})}$, of order $\abs{W(E_8)}$, and it equals $P$ if and only if $\gamma$ is @{term:def:congruence-group/block-compatible};
3. $\rho_{T_\Co}\qty{\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)} = P$, so $[\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co):\widetilde\Orth^+(T_\Co)] = \abs{W(E_8)}$ and $[\Gamma^{\mathrm{cong}}_{\Co,2}:\widetilde\Orth^+(T_\Co)] = 2\abs{W(E_8)} = 1\,393\,459\,200$; and $\Gamma^{\mathrm{Hdg}}_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ if and only if $\gamma$ is @{term:def:congruence-group/block-compatible};
4. $\rho_{T_\Co}\qty{\Gamma^\theta_\Co} = \gamma_\Co P_{S_\Co}\gamma_\Co^{-1} = \Stab_{\Orth(q_{T_\Co})}\qty{\gamma_\Co(A_{U(2)})}$, of order $\abs{W(E_8)}$, and $\Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ if and only if $\gamma_\Co$ is @{term:def:congruence-group/block-compatible}.
:::

::: {.proof}

(1) $q_{U(2)}$ takes the values $0,0,0,1$ on the four classes of $A_{U(2)}$: the three nonzero classes are $[e'/2]$, $[f'/2]$ and $[(e'+f')/2]$, with squares $0$, $0$ and $1$, and every pair of distinct nonzero classes has $b = \tfrac12$ in $\QQ/\ZZ$.
An isometry must therefore fix the class of value $1$ and may or may not swap the other two, and both maps preserve $b$; so $\abs{\Orth(q_{U(2)})} = 2$.
For $A_{E_8(2)} = E_8/2E_8$, the isometry @{term:def:group/group} is $\operatorname{GO}^+_8(2)$, the @{term:def:codomain-of-a-map/image} of the reduction of $W(E_8)$, of order $\tfrac12\abs{W(E_8)} = 348\,364\,800$ (@lem:weyl-E8-mod-two).
Hence $\abs{P} = 2\cdot 348\,364\,800 = 696\,729\,600 = \abs{W(E_8)}$.

(2) $S_\En = U(2)\oplus E_8(2)$, so $A_{S_\En} = A_{U(2)}\perp A_{E_8(2)}$.
The @{term:def:reflection-in-a-vector/reflection} $s_{u_0-w_0}$ and the eight @{term:def:reflection-in-a-vector/reflections} in simple roots of $E_8(2)$, which by @prop:gamma-co-heegner-strict generate $\Stab_{\Orth(S_\En)}(h)$, preserve that splitting: $s_{u_0-w_0}$ acts on the $U(2)$ summand and fixes $E_8(2)$ pointwise, and the eight root @{term:def:reflection-in-a-vector/reflections} fix $U(2)$ pointwise.
So $\rho_{S_\En}\qty{\Stab_{\Orth(S_\En)}(h)}\leq P_{S_\En}$; both have order $\abs{W(E_8)}$, by @prop:gamma-co-heegner-strict and by (1), so they are equal, and by @prop:gamma-co-heegner-strict
$$
\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = \gamma\,\rho_{S_\En}\qty{\Stab_{\Orth(S_\En)}(h)}\,\gamma^{-1} = \gamma P_{S_\En}\gamma^{-1}.
$$
By @lem:coble-discriminant-blocks(4), $P_{S_\En}$ is the @{term:def:group-orbit/stabilizer} of $A_{U(2)}$ in $\Orth(q_{S_\En})$ and $P$ is the @{term:def:group-orbit/stabilizer} of $A_{U(2)}$ in $\Orth(q_{T_\Co})$, so $\gamma P_{S_\En}\gamma^{-1}$ is the @{term:def:group-orbit/stabilizer} of $\gamma(A_{U(2)})$.
If $\gamma$ is @{term:def:congruence-group/block-compatible}, this is $P$. Conversely, if $\gamma P_{S_\En}\gamma^{-1} = P$, then $\gamma(A_{U(2)})$ is a $P$-invariant subgroup of $A^0$ of order $4$, so it is $A_{U(2)}$ by @lem:coble-discriminant-blocks(1).

(3) $T_\Co$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\rho_{T_\Co}$ is onto (@thm:two-elementary-surjectivity), and $\rho_{T_\Co}(\Gamma^{\mathrm{cong}}_{\Co,2}) = P$.
The @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ has $\zeta^2 = 2$, so $\rho_{T_\Co}(s_\zeta) = \id$ — $s_\zeta(x^*) - x^* = -\beta(x^*,\zeta)\zeta$ with $\beta(x^*,\zeta)\in\ZZ$ — while $\spinornorm_\bR(s_\zeta) = [-1]$ (the component step of @prop:gamma-co-heegner-strict).
$\Orth^+(T_\Co)$ is the @{term:def:kernel-cokernel} of $\spinornorm_\bR$, so for $x\in\Gamma^{\mathrm{cong}}_{\Co,2}$ one of $x$ and $xs_\zeta$ lies in $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, with the same @{term:def:codomain-of-a-map/image} under $\rho_{T_\Co}$.
Hence $\rho_{T_\Co}\qty{\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)} = P$, and the first @{term:def:index} is $\abs{P}$ by @lem:overgroups-of-gamma-co. The same element gives $[\ker\rho_{T_\Co}:\widetilde\Orth^+(T_\Co)] = 2$, so
$$
\bqty{\Gamma^{\mathrm{cong}}_{\Co,2}:\widetilde\Orth^+(T_\Co)} = 2\abs{P} = 1\,393\,459\,200
.$$
$\Gamma^{\mathrm{Hdg}}_\Co$ lies in $\Orth^+(T_\Co)$ and contains $\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-in-heegner-group). By @lem:overgroups-of-gamma-co, $\Gamma^{\mathrm{Hdg}}_\Co = \rho_{T_\Co}^{-1}\qty{\rho_{T_\Co}(\Gamma^{\mathrm{Hdg}}_\Co)}\intersect\Orth^+(T_\Co)$, while $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co) = \rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co)$ has @{term:def:codomain-of-a-map/image} $P$. So the two @{term:def:group/groups} are equal if and only if $\rho_{T_\Co}(\Gamma^{\mathrm{Hdg}}_\Co) = P$, that is, by (2), if and only if $\gamma$ is @{term:def:congruence-group/block-compatible}.

(4) The first equality is @prop:theta-co-gluing. That $\rho_{S_\Co}(\Stab_{\Orth(S_\Co)}(\tilde h_\Co)) = P_{S_\Co}$ is the computation of @prop:theta-co-index: the @{term:def:group-orbit/stabilizer} is $\theset{\pm1}_K\times\langle s_v\rangle\times\Orth(E_8)$, its factors act in $K$, in $U$ and in $E_8$ respectively, its @{term:def:codomain-of-a-map/image} @{term:def:group-orbit/preserves} the three blocks of $A_{S_\Co} = C/2C$ and has order $\abs{W(E_8)} = \abs{P_{S_\Co}}$ by (1), so it is $P_{S_\Co}$.
The anti-isometry $\gamma_\Co$ maps $[K/2]$ to $[\zeta/2]$, because these are the classes characterized in @lem:coble-discriminant-blocks(3), so it maps the summand $A^0$ of $A_{S_\Co}$ onto that of $A_{T_\Co}$.
By @lem:coble-discriminant-blocks(4), $\gamma_\Co P_{S_\Co}\gamma_\Co^{-1}$ is the @{term:def:group-orbit/stabilizer} of $\gamma_\Co(A_{U(2)})$, and it is $P$ if and only if $\gamma_\Co$ is @{term:def:congruence-group/block-compatible}, by the argument of (2).
$\Gamma^\theta_\Co$ lies in $\Orth^+(T_\Co)$ and contains $\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-in-theta-centralizer), so by @lem:overgroups-of-gamma-co and (3), $\Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ if and only if $\rho_{T_\Co}(\Gamma^\theta_\Co) = P$.
:::

::: {.remark #rmk:block-condition-satisfiability title="Dependence of block compatibility on the gluing"}

By @lem:coble-discriminant-blocks(5) a @{term:def:congruence-group/block-compatible} anti-isometry $A_{S_\En}\too A_{T_\En}$ exists, and by (4) one that moves the block exists as well; so the hypothesis of @prop:gamma-cong-eq-heegner(2) is a condition on the chosen gluing, neither vacuous nor automatic.
The three $\Orth(q_{S_\En})$-orbits on $A_{S_\En}$ have sizes $1$, $496$ and $527$, and meet the $U(2)$ block in $1$, $1$ and $2$ classes. In the coordinates of `computations/reports/coble_a20-enriques-gluing-block.py`, the classes $[0]+[1]$ and $[2]+[4]+[7]+[9]$ lie respectively inside and outside the block, but both have value $1$ and belong to the @{term:def:group-orbit/orbit} of size $496$.
There also exists an anti-isometry $A_{S_\En}\to A_{T_\En}(-1)$ carrying the four-element $U(2)$ block into neither @{term:def:codomain-of-a-map/target} block; an explicit example is given in part (b) of `computations/reports/coble_a20-enriques-gluing-block.py`, with its discriminant-form and block-image calculations in `computations/reports/coble_a20-enriques-gluing-block-run.txt`.
The pair of discriminant forms does not select a @{term:def:congruence-group/block-compatible} anti-isometry. The gluing induced by a marked embedding $S_\En\injects\lkt$ is part of the labelled-embedding datum of @rmk:coble-rigidity.
For the @{term:def:primitive-embedding/primitive-embeddings} and marked classes of @prop:coble-enriques-ambient-isometry, both induced gluing anti-isometries are @{term:def:congruence-group/block-compatible} (@prop:coble-block-compatibility).
:::

::: {.proposition #prop:coble-block-compatibility title="Both marked gluings are block-compatible"}

The gluing anti-isometries $\gamma$ of @prop:gamma-en-two-gluing and $\gamma_\Co$ of @prop:theta-co-exists are @{term:def:congruence-group/block-compatible} in the sense of @def:congruence-group.
Precisely, in the model of @prop:coble-enriques-ambient-isometry with
$$
S_\En = \Delta(U_2,U_3)\oplus\Delta(E_{8,1},E_{8,2}),\quad S_\Co = S_\En\oplus\ZZ\alpha,
$$
$$
T_\En = U_1\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),\quad T_\Co = \langle\zeta\rangle\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),
$$
where $\zeta = e_0+e_1$ has $\zeta^2 = 2$:

1. each of $\gamma\colon A_{S_\En}\iso A_{T_\En}$ and $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ carries the $U(2)$ block of its @{term:def:codomain-of-a-map/source} onto the $U(2)$ block $\Delta^-(U_2,U_3)$ of its @{term:def:codomain-of-a-map/target}, and the $E_8(2)$ block onto the $E_8(2)$ block $\Delta^-(E_{8,1},E_{8,2})$ of its @{term:def:codomain-of-a-map/target};
2. the restriction to the two blocks is a bijection there: every one of the $1024$ classes of the two blocks has exactly one @{term:def:codomain-of-a-map/image}, and the eight generators of the $E_8(2)$ block are carried to eight distinct classes of the @{term:def:codomain-of-a-map/target} block;
3. $\gamma_\Co$ carries the remaining square-$2$ direction $[\alpha/2]$ to $[\zeta/2]$, which is $[\overline{K_S/2}]\mapsto[\bar\zeta/2]$ of @lem:coble-discriminant-blocks(3) under $\alpha = -f^*K_S$.
:::

::: {.proof}

The block @{term:def:codomain-of-a-map/images} are computed in `computations/reports/coble_a21-ambient-extension.py`, part 6.

*The gluing graph.* Let $x\in S^*$ represent a class of $A_S$ and $y\in T^*$ a class of $A_T$, with $S,T$ one of the two complementary pairs. By Nikulin's gluing theorem (@thm:nikulin-gluing) the class $\gamma(x)$ is the unique class of $A_T$ [represented]{.other-sense} by a $y$ with $x+y\in\lkt$; in the standard @{term:def:based-module} of $\lkt$ used by @prop:coble-enriques-ambient-isometry that membership is the integrality of the coordinate vector $x+y$. So the search over the @{term:def:codomain-of-a-map/target} block — four classes for $U(2)$, $256$ for $E_8(2)$, built as the classes of $u/2$ for $u$ running over the block vectors — is exhaustive. That each representative $u/2$ is a @{term:def:lattice-discriminant-class} is checked by the pairing test $u\cdot S\subseteq 2\ZZ$; the classes are the ones of @lem:coble-discriminant-blocks, the $U(2)$ block being the del Pezzo slot and the $E_8(2)$ block being $\Delta(E_{8,1},E_{8,2})$.

*The Coble side.* The three nonzero classes of the $U(2)$ block of $A_{S_\Co}$ land on the three nonzero classes of the $U(2)$ block of $A_{T_\Co}$; the eight generators of the $E_8(2)$ block land on the classes of the eight @{term:def:codomain-of-a-map/target} block generators, one each; all $255$ nonzero classes of the block have exactly one @{term:def:codomain-of-a-map/image} inside it; and $[\alpha/2]$ lands on $[\zeta/2]$. Hence $\gamma_\Co(A_{U(2)}) = A_{U(2)}$ and $\gamma_\Co$ @{term:def:group-orbit/preserves} the $E_8(2)$ block.

*The Enriques side.* The same three statements hold with $A_{S_\En}$ and $A_{T_\En}$ in place of $A_{S_\Co}$ and $A_{T_\Co}$, so $\gamma(A_{U(2)}) = A_{U(2)}$ as well.
:::

::: {.corollary #cor:gamma-hdg-is-congruence title="The Heegner and $\theta$ descriptions coincide with the congruence one"}

By @prop:coble-block-compatibility the hypotheses of the three [equivalences]{.other-sense} in @prop:gamma-cong-eq-heegner hold, so
$$
\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = P = \rho_{T_\Co}\qty{\Gamma^\theta_\Co},
\qquad
\Gamma^{\mathrm{Hdg}}_\Co = \Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co).
$$
:::

::: {.proof}

Items (2), (3) and (4) of @prop:gamma-cong-eq-heegner each state the corresponding assertion as an [equivalence]{.other-sense} with block-compatibility of $\gamma$, respectively of $\gamma_\Co$; @prop:coble-block-compatibility supplies both hypotheses, so each conclusion holds.

:::

::: {.theorem #thm:gamma-co-2-comparison title="The comparison with the Enriques group at the Heegner vector"}

Let $\delta$ and $\zeta$ be the vectors of @lem:coble-heegner-vector, $\gent$ the degree-$2$ Enriques @{term:def:group/group} of @prop:gamma-en-two-gluing, $R_{\gent}$ the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\ZZ\delta)$ in $\Orth(\delta^{\perp\ten}) = \Orth(T_\Co)$ (@def:gamma-co-groups, @def:gamma-co-en), and $\Gamma^{\mathrm{cong}}_{\Co,2} = \rho_{T_\Co}^{-1}(P)$ the @{term:def:congruence-group/congruence-group} of @def:congruence-group. Then:

1. $R_{\gent} = \Gamma^{\mathrm{cong}}_{\Co,2}$: the Enriques description at $\delta$ and the congruence description give the same subgroup of $\Orth(T_\Co)$. The @{term:def:codomain-of-a-map/image} of the $\theta$-centralizer $Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab_{\Orth(\lkt)}(\tilde h_\Co)$ in $\Orth(T_\Co)$ is the same @{term:def:group/group} again, while @prop:gamma-co-in-theta-centralizer additionally requires $\varphi\in\Orth^+(T_\Co)$. With that condition the three descriptions give $\Gamma^{\mathrm{Hdg}}_\Co = \Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ (@cor:gamma-hdg-is-congruence).

2. The two descriptions differ by one coset: $[R_{\gent}:\Gamma^\theta_\Co] = 2$, that is $R_{\gent} = \Gamma^\theta_\Co\sqcup s_\zeta\Gamma^\theta_\Co$, and the nontrivial class is that of the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$, whose $\zeta^2 = 2$ gives it trivial discriminant action and spinor @{term:def:spinor-norm/norm} $-1$ (@prop:gamma-cong-eq-heegner(3), @prop:gamma-co-reflective-set(2)).

3. The indices are
$$
\widetilde\Orth^+(T_\Co)\subseteq\Gamma^\theta_\Co\subseteq R_{\gent} = \Gamma^{\mathrm{cong}}_{\Co,2},
\qquad
[\Gamma^\theta_\Co:\widetilde\Orth^+(T_\Co)] = \abs{W(E_8)},
\qquad
[R_{\gent}:\widetilde\Orth^+(T_\Co)] = 2\abs{W(E_8)} = 1\,393\,459\,200,
$$
and the @{term:def:index} in the whole @{term:def:lattice-isometries}, which @prop:gamma-co-images(3) states as the @{term:def:index} of the subgroup $P$ of $\Orth(q_{T_\Co})$, is
$$
[\Orth(T_\Co):R_{\gent}] = [\Orth(q_{T_\Co}):P] = 67\,456
,
$$
it is the number of decompositions of $A^0 = [\overline{\zeta/2}]^{\perp}$ into a two-dimensional summand isometric to $A_{U(2)}$ and an eight-dimensional one isometric to $A_{E_8(2)}$.

4. For the universal @{term:def:group/groups} of the cover stacks $\mathcal K^{\mathrm{an}}$ and $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ (@def:gamma-co-groups(1), (5)), @thm:gamma-co-is-the-stack-monodromy gives $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)\subset\Gamma_\Co=\Orth^+(T_\Co)$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} forgetful map $F_{\Co,2}\to\fco$ is finite of generic @{term:def:degree-of-finite-morphism/degree} $67\,456$. The map from the @{term:conv:stable-subgroup/stable} positive quotient to $F_{\Co,2}$ has @{term:def:degree-of-finite-morphism/degree} $\abs{W(E_8)}=696\,729\,600$; by @cor:coble-invariant-marking-monodromy that @{term:conv:stable-subgroup/stable} @{term:def:group/group} is the @{term:def:codomain-of-a-map/image} of the moduli stack with an isometry of its invariant integral cohomology local system to the constant $M_0$, not the unmarked one.

5. In the marking of @thm:theta-co-coordinates, $\delta = e_0-e_1$ and $\zeta = e_0+e_1$; the span $\generators{\delta,\zeta}$ has @{term:def:index} $2$ in $U_1$, and $\delta^{\perp\ten} = T_\Co$; $s_\zeta$ is the @{term:def:reflection-in-a-vector/reflection} in $e_0+e_1$, an integral isometry of $\lkt$ fixing $S_\Co$ pointwise, hence lying in $Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab(\tilde h_\Co)$, and it acts trivially on $A_{T_\Co}$ and on $A_{T_\En}$, so it lies in $\ker\rho_{T_\En}\subseteq\gent$ and fixes the line $\ZZ\delta$.
:::

::: {.proof}

The @{term:def:congruence-group/congruence-group} and the vector @{term:def:group-orbit/stabilizer}. @prop:gamma-co-images(3) computes the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of the *vector* $\delta$, whose elements are the $\varphi\oplus\id$ with $\varphi\oplus\id\in\gent$: it is $\bar\rho^{-1}(P)$, for the @{term:def:group-orbit/stabilizer} $P$ of the decomposition $[h/2]^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$, which @lem:coble-discriminant-blocks(4) identifies with $\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$, the $P$ of @def:congruence-group. So $\rho_{T_\Co}^{-1}(P) = \Gamma^{\mathrm{cong}}_{\Co,2}$ is contained in $R_{\gent}$ as @def:gamma-co-en defines it, over the line.

The line @{term:def:group-orbit/stabilizer} adds nothing. Let $g\in\Stab_{\gent}(\ZZ\delta)$ and $\varphi = g|_{T_\Co}$. The discriminant action of $\varphi$ is the action of $g$ read on $A^0\subset A_{T_\Co}$ through the identification $A^0 = A_{\ten}$ of @thm:normalization — the computation of the proof of @prop:gamma-cong-eq-heegner(2), and nothing in it uses whether $g$ fixes $\delta$ or negates it — and that action lies in $M = \rho_{\ten}(\gent)$, which is $P$ under the identification. So $\bar\rho(\varphi)\in P$, that is $\varphi\in\Gamma^{\mathrm{cong}}_{\Co,2}$, and the two @{term:def:group/groups} coincide.

The $\theta$-side gives the same @{term:def:group/group}. Let $g\in Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab(\tilde h_\Co)$. By @prop:theta-co-exists $g$ @{term:def:group-orbit/preserves} the two eigenspaces $S_\Co$ and $T_\Co$, so it is a pair $(g_S,g_T)$ with $g_T\in\Orth(T_\Co)$, and by @thm:automorphism-lifting-criterion the compatibility of the pair with the gluing is $\bar g_T\gamma_\Co = \gamma_\Co\bar g_S$; hence $\bar g_T\in\gamma_\Co P_{S_\Co}\gamma_\Co^{-1}$. Conversely let $\varphi\in\Orth(T_\Co)$ have $\bar\rho(\varphi)\in P$. Then $\bar\gamma_\Co^{-1}\bar\rho(\varphi)\bar\gamma_\Co$ lies in $P_{S_\Co}$, so by @prop:theta-co-index it is $\bar\varphi_S$ for some $\varphi_S\in\Stab_{\Orth(S_\Co)}(\tilde h_\Co)$; the pair $(\varphi_S,\varphi)$ satisfies the compatibility, and @thm:automorphism-lifting-criterion extends it to an isometry $g$ of $\lkt$ with $g|_{S_\Co} = \varphi_S$ and $g|_{T_\Co} = \varphi$, which @{term:def:commutative-diagram/commutes} with $\theta_\Co$ and fixes $\tilde h_\Co$. So the @{term:def:codomain-of-a-map/image} is $\{\varphi : \bar\rho(\varphi)\in\gamma_\Co P_{S_\Co}\gamma_\Co^{-1}\}$, and by @prop:coble-block-compatibility with @prop:gamma-cong-eq-heegner(4) that is $\rho_{T_\Co}^{-1}(P)$.

**One coset.** By @prop:gamma-cong-eq-heegner(3), for $x\in\Gamma^{\mathrm{cong}}_{\Co,2}$ one of $x$ and $xs_\zeta$ lies in $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the two have the same @{term:def:codomain-of-a-map/image} under $\rho_{T_\Co}$; and $s_\zeta$ does not lie in $\Orth^+(T_\Co)$, because a @{term:def:reflection-in-a-vector/reflection} in a vector of square $2$ has spinor @{term:def:spinor-norm/norm} $-1$ (@prop:gamma-co-reflective-set(2)). So the quotient has two elements, and one of them is the class of $s_\zeta$.

**The indices.** $\widetilde\Orth^+(T_\Co)\subseteq\Gamma^\theta_\Co$ is @prop:gamma-co-in-heegner-group(1); $[\Gamma^\theta_\Co:\widetilde\Orth^+(T_\Co)] = \abs{W(E_8)}$ and $[R_{\gent}:\widetilde\Orth^+(T_\Co)] = 2\abs{W(E_8)}$ are @prop:gamma-cong-eq-heegner(3), and the second is the product of the first with the @{term:def:index} $2$ of the previous paragraph. For $[\Orth(T_\Co):R_{\gent}]$: $\rho_{T_\Co}$ is onto (@thm:two-elementary-surjectivity), so the @{term:def:index} is $[\Orth(q_{T_\Co}):P]$, and a coset decomposition of $\Orth(q_{T_\Co})$ by the @{term:def:group-orbit/stabilizer} of the decomposition matches the decompositions $A^0 = W\perp W^{\perp}$ with $W\cong A_{U(2)}$ and $W^{\perp}\cong A_{E_8(2)}$ (Witt's extension theorem, applied as in the proof of @prop:gamma-cong-eq-heegner(1)). The number of those decompositions is counted in `computations/reports/coble_a13-heegner-comparison-run.txt`: $67\,456$ for the $2^{10}$ elements of $A^0$, and the same file checks it against $\abs{\Orth(q_{T_\Co})}/\abs{P} = 46\,998\,591\,897\,600/696\,729\,600$.

**The quotient map.** All three subgroups contain $-\id$, and the generic @{term:def:group-orbit/stabilizer} on the @{term:def:hsd-period-domain/period-domain} of each is precisely $\{\pm\id\}$. Indeed the @{term:def:kernel-cokernel} of the full @{term:def:projective-action} is $\{\pm\id\}$ and for each other @{term:def:group/group} element its fixed points form a proper @{term:def:closed-analytic-subset/analytic-subset}, so a general point avoids the countable union. The generic @{term:def:base-scheme/fibre} of a quotient map for these subgroup inclusions therefore has cardinality the subgroup @{term:def:index}; the finite-index inclusions of @{term:def:arithmetic-group/arithmetic-groups} give finite maps. The actual inclusions are
$$
\widetilde\Orth^+(T_\Co)\subset\Gamma_{\Co,2}\subset\Gamma_\Co=\Orth^+(T_\Co).
$$
Their indices are respectively $696\,729\,600$ and $67\,456$: the first is part (3); the second follows from the @{term:def:index} of $R_{\gent}$ in $\Orth(T_\Co)$, since a component-reversing isometry lies in $R_{\gent}$ and both positive subgroups have @{term:def:index} two.

**The coordinates.** Everything in part 5 is a computation in the marking of @thm:theta-co-coordinates, recorded in the same transcript: the Gram matrix $\begin{pmatrix}-2&0\\0&2\end{pmatrix}$ of $\delta,\zeta$ and its determinant $-4$, the identity $\delta^{\perp\ten} = T_\Co$, the integrality of $s_\zeta$ and its being an @{term:def:endomorphism-monoid/involution} preserving the form, its fixing the eleven $S_\Co$-basis vectors and its commutation with $\theta_\Co$, the triviality of its action on $A_{T_\Co}$ and on $A_{T_\En}$ tested against the @{term:def:metric-dual/dual} @{term:def:based-module/bases} of those two @{term:def:metric-dual/discriminant-groups}, and its fixing $\delta$. Membership in $\gent$ follows from $\bar\rho_{T_\En}(s_\zeta) = 1$ and $\gent = \rho_{T_\En}^{-1}(M)$ (@prop:sterk-group-identification(2)).
:::

::: {.theorem #thm:diagram-roots-coordinates title="The polarization classes and the $(18,0,0)_1$ diagram in the standard basis"}

In the marking of @thm:theta-co-coordinates:

1. The two @{term:def:numerical-polarization/polarization} classes are one vector: $\tilde h_\Co = h_\En = H = e_2+e_3+e_4+e_5$, of square $4$, and $\theta_\Co(H) = -H$ while $I_\Co(H) = H$; $\tilde h_\Co = h_\En$ holds in every marking, both being the class $H$ of @prop:coble-cover-marking and @prop:coble-enriques-ambient-isometry(3).
2. The @{term:def:lattice/lattice} $\bar T_{\mathrm{dP}} = U\oplus E_8^2 = (18,0,0)_1$ of the $0$-cusp to which the Coble $0$-cusp maps (@lem:cusp_map_dP) has two copies in this marking, $$W = U_2\oplus E_{8,1}\oplus E_{8,2}\quad\text{and}\quad W' = U_3\oplus E_{8,1}\oplus E_{8,2},$$ each spanned by eighteen standard @{term:def:based-module} vectors, @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $18$, determinant $-1$ and @{term:def:signature} $(1,17)$, that is $U\oplus E_8^2 = (18,0,0)_1$, the unique @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of that @{term:def:signature}; $\theta_\Co$ carries $W$ to $W'$, and $H$ lies in neither.
3. The nineteen roots of the @{term:def:coxeter-diagram} of $(18,0,0)_1$ in $W$, in the standard @{term:def:based-module}, are $$w_1,\dots,w_7 = \alpha_1,\alpha_3,\alpha_4,\alpha_5,\alpha_6,\alpha_7,\alpha_8,\qquad w_8 = \omega_8+e_2,\qquad w_9 = e_3-e_2,\qquad w_{10} = \tilde\omega_8+e_2,$$ $$w_{11},\dots,w_{17} = \tilde\alpha_8,\tilde\alpha_7,\tilde\alpha_6,\tilde\alpha_5,\tilde\alpha_4,\tilde\alpha_3,\tilde\alpha_1,\qquad w_{18} = \alpha_2,\qquad w_{19} = \tilde\alpha_2,$$ where $\alpha_i = e_{5+i}$ are the Bourbaki simple roots of $E_{8,1}$, $\tilde\alpha_i = e_{13+i}$ those of $E_{8,2}$, and $\omega_8$, $\tilde\omega_8$ the @{term:def:coroot-weight/fundamental-weights} @{term:def:metric-dual/dual} to $\alpha_8$, $\tilde\alpha_8$. Every one has square $-2$, and their Gram matrix is the diagram's: a tree on nineteen nodes all of whose bonds --- in Bourbaki's word for the @{term:def:coxeter-diagram-edge/edges} of a @{term:def:coxeter-diagram/coxeter-graph} (see [@Bou08, Ch. VI §4]) --- are of label $3$, its two $E_8$ branches being the $\alpha$-chains with $\alpha_2$ hanging off $\alpha_4$, joined through the @{term:def:free-category/path} $w_8-w_9-w_{10}$.
4. $I_\Co = -\theta_\Co$ carries these nineteen roots to the nineteen roots of the same diagram in $W'$, node $k$ to node $18-k$ for $k\le 8$, $w_{18}$ to $w'_{19}$ and $w_{19}$ to $w'_{18}$. In particular $I_\Co(w_9)=w'_9=e_5-e_4\neq w_9$. The induced node correspondence has only the fixed *node label* $9$: it is an @{term:def:endomorphism-monoid/involution} of the diagram exchanging its two $E_8$ branches, namely the @{term:def:reflection-in-a-vector/reflection} $J\colon\alpha_k\mapsto\alpha_{20-k}$ of [@AEGS25, Lemma 3.9] read across the two copies. Fixedness of this label is not fixedness of the vector $w_9$ in $\lkt$. The @{term:def:folded-root/folded-roots} for $J$ are $w_k+w_{18-k}$ for $k\le 8$, $w_9$ and $w_{18}+w_{19}$, with @{term:not:lattice-basic-invariants/norms} $(-4^{\times 8},-2,-4)$, the entries of the folded diagram of cusp $2$ in [@AEGS25, Fig. 7]. These are @{term:def:group-orbit/orbit} sums for $J$ inside the cusp diagram; the notation does not assert that they are fixed vectors of $I_\Co$ in $\lkt$.
5. The @{term:def:numerical-polarization/polarization} meets exactly two of the nineteen roots: $H\cdot w = 0$ for the sixteen $E_8$-roots and $H\cdot w_8 = H\cdot w_{10} = 1$, and the same holds for the copy in $W'$; the Heegner vector $\delta = e_0-e_1$ is @{term:def:orthogonal-complement/orthogonal} to all nineteen roots of both copies.
:::

::: {.proof}

Every value below is in `computations/reports/coble_a13-diagram-roots-run.txt`.

The two @{term:def:numerical-polarization/polarization} classes. $\tilde h_\Co = H$ is @prop:coble-cover-marking, $H = h$ is @prop:coble-enriques-ambient-isometry(3), and $\theta_\Co(H) = -H$ because $H\in S_\Co$ is the $(-1)$-eigenspace of $\theta_\Co$ (@prop:theta-co-exists); $I_\Co = -\theta_\Co$ is $+\id$ there, so $I_\Co(H) = H$. Both classes belong to the tuple $(S_\Co,T_\Co,H)$, which @thm:theta-co-coordinates determines up to $\Orth(\lkt)$, so their equality is a statement about the tuple and not about this marking.

**The two copies.** The spans are direct sums of standard @{term:def:based-module} blocks, so their invariants are read off: @{term:def:rank-of-free-module/rank} $2+8+8 = 18$, Gram matrix with [diagonal]{.other-sense} $0,0,-2^{\times 16}$, determinant $-1$, and @{term:def:signature} $(1,17)$, which is $(18,0,0)_1$ (@def:gamma-co-groups names the @{term:def:lattice/lattice}; the invariants $(18,0,0)_1$ determine it, its @{term:def:signature} being @{term:def:definiteness/indefinite}). The action of $\theta_\Co$ on the standard [basis]{.other-sense} of @thm:theta-co-coordinates sends $e_2\mapsto-e_4$, $e_3\mapsto-e_5$ and $e_{6+k}\leftrightarrow -e_{14+k}$, so it carries $W$ to $W'$; and $H$ has the component $e_4$ outside $W$ and $e_2$ outside $W'$, so it lies in neither.

**The roots.** The table is the transcription of the root table of @sec-root-vectors-and-folded-sterk-diagrams into this marking: $U_2 = \generators{e_2,e_3}$ with $e = e_2$, $f = e_3$, and the two $E_8$ summands with $\alpha_i = e_{5+i}$, $\tilde\alpha_i = e_{13+i}$. The record checks that all nineteen squares are $-2$, that the off-diagonal entries of the Gram matrix lie in $\{0,1\}$, that they give a connected tree on nineteen nodes with eighteen bonds, that the nineteen roots have @{term:def:rank-of-free-module/rank} $18$ and so generate $W$, and that the two eight-node blocks are $-\mathrm{Cartan}(E_8)$ in the orders $\alpha_1,\alpha_3,\alpha_4,\alpha_5,\alpha_6,\alpha_7,\alpha_8,\alpha_2$ and $\tilde\alpha_8,\dots,\tilde\alpha_1,\tilde\alpha_2$.

The @{term:def:folding-bc}. The record computes $I_\Co(w_k)$ for the nineteen roots and finds the node pairing displayed in part 4, verifies that it is a bijection of order two preserving the Gram matrix, that its only fixed node label is $9$ and that it exchanges the two $E_8$ branches. It also evaluates directly $I_\Co(w_9)=w'_9=e_5-e_4\neq w_9$ and $(w_9\pm w'_9)^2=-4$. Thus $w_9$ is not fixed by the vector-level covering @{term:def:endomorphism-monoid/involution}, and neither $w_9+w'_9$ nor $w_9-w'_9$ is a $(-2)$-root. The node correspondence is the @{term:def:reflection-in-a-vector/reflection} of [@AEGS25, Lemma 3.9], whose fixed sublattice is $U\oplus E_8(2)$ and whose folded diagram is the cusp-$2$ diagram of their Fig. 7. The @{term:def:folded-root/folded-roots} are @{term:def:group-orbit/orbit} sums for that cusp @{term:def:endomorphism-monoid/involution} $J$, not asserted fixed vectors of $I_\Co$ in $\lkt$; the @{term:not:lattice-basic-invariants/norms} printed in the record, $(-4^{\times8},-2,-4)$, are the entries of that diagram's nodes.

**The pairings.** $H\cdot\alpha_i = H\cdot\tilde\alpha_i = 0$ because $H$ has no component in either $E_8$; $H\cdot(\omega_8+e_2) = H\cdot e_2 = 1$ because $\omega_8$ lies in $E_{8,1}$, which is @{term:def:orthogonal-complement/orthogonal} to $H$, and $H\cdot e_2 = 1$; likewise for $\tilde\omega_8+e_2$; and $H\cdot(e_3-e_2) = 1-1 = 0$. The Heegner vector lies in $U_1$, which is @{term:def:orthogonal-complement/orthogonal} to $W$ and to $W'$.
:::

::: {.theorem #thm:chain-matrices title="The chain $T_\Co\injects\ten\injects\tdp\injects\lkt$ in the standard basis"}

In the marking of @thm:theta-co-coordinates, write $\Delta^\pm$ for the diagonal (@def:diagonal-morphism) and antidiagonal copies of a summand of a doubled sum and put
$$
T_\Co = \generators{e_0+e_1}\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),
\qquad
T_\En = U_1\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),
$$
$$
T_{\mathrm{dP}} = U_1\oplus\Delta^-(U_2,U_3)\oplus E_{8,1}\oplus E_{8,2},
\qquad
\lkt = U_1\oplus U_2\oplus U_3\oplus E_{8,1}\oplus E_{8,2}.
$$
Then:

1. $T_\Co = \ker(\theta_\Co-\id)$, the $(+1)$-eigenspace of @thm:theta-co-coordinates; $T_\En = \ker(I_\En+\id)$ and $T_{\mathrm{dP}} = \ker(I_{\mathrm{dP}}+\id)$, while $S_{\mathrm{dP}}\definedas\ker(I_{\mathrm{dP}}-\id)$ is $\Delta(U_2,U_3)\cong U(2)$, with $I_\En$ and $I_{\mathrm{dP}}$ the @{term:def:endomorphism-monoid/involutions} of [@AEGS25, Def. 2.3].
2. The three inclusions of @lem:sequence_of_embeddings are @{term:def:saturation/primitive}, and in the @{term:def:based-module/bases} displayed above they are the block matrices
$$
M_{\Co\En} = \begin{pmatrix}1&0\\ 1&0\\ 0&I_{10}\end{pmatrix},
\qquad
M_{\En\mathrm{dP}} = \begin{pmatrix}I_2&0&0\\ 0&I_2&0\\ 0&0&I_8\\ 0&0&-I_8\end{pmatrix},
\qquad
M_{\mathrm{dP}\lkt} =
\begin{pmatrix}
I_2&0&0&0\\
0&I_2&0&0\\
0&-I_2&0&0\\
0&0&I_8&0\\
0&0&0&I_8
\end{pmatrix},
$$
of shapes $12\times11$, $20\times12$ and $22\times20$. The blocks are those of the summands $(U_1,\ \Delta^-(U_2,U_3),\ E_{8,1},\ E_{8,2})$: in $M_{\Co\En}$ the row blocks have sizes $1,1,10$ and the column blocks $1,10$; in $M_{\En\mathrm{dP}}$ they are $2,2,8,8$ and $2,2,8$; in $M_{\mathrm{dP}\lkt}$ they are $2,2,2,8,8$ and $2,2,8,8$.
3. $M_{\mathrm{dP}\lkt}\,M_{\En\mathrm{dP}}\,M_{\Co\En}$ is the coordinate matrix of $T_\Co$ in the standard @{term:def:based-module}. The first inclusion $M_{\Co\En}$ is the map $\eta$ of @lem:primitive_embedding_eta, $h\mapsto\tilde e+\tilde f = e_0+e_1$ and the identity on $E_{10}(2) = \Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2})$; and the composite equals the map $(h,x,y)\mapsto(\tilde e+\tilde f,\,x,\,(y,y))$ of @lem:sequence_of_embeddings after the isometry $\sigma$ of $\lkt$ that is the identity on $U_1,U_2,U_3$ and $-\id$ on $E_{8,2}$.
4. The four members have the invariants

| member | @{term:def:rank-of-free-module/rank} | determinant | @{term:def:signature} | Smith normal form |
|:---|:---|:---|:---|:---|
| $T_\Co$ | $11$ | $-2048$ | $(2,9)$ | $2^{11}$ |
| $T_\En$ | $12$ | $1024$ | $(2,10)$ | $1^2,\,2^{10}$ |
| $T_{\mathrm{dP}}$ | $20$ | $4$ | $(2,18)$ | $1^{18},\,2^{2}$ |
| $\lkt$ | $22$ | $-1$ | $(3,19)$ | $1^{22}$ |

and their types are $T_\Co\cong\generators{2}\oplus U(2)\oplus E_8(2)$, $T_\En\cong U\oplus U(2)\oplus E_8(2)$, $T_{\mathrm{dP}}\cong U\oplus U(2)\oplus E_8^2$.

5. The Smith normal form of each inclusion matrix is trivial, which is the primitivity the two lemmas invoke, and the @{term:def:kernel-cokernel/cokernels} $\ten/T_\Co$, $\tdp/\ten$, $\lkt/\tdp$ have @{term:def:rank-of-free-module/ranks} $1$, $8$, $2$.

The corresponding plane equations are given in @thm:coble-explicit-sextic.
:::

::: {.proof}

Every value and every entry below is in `computations/reports/coble_a13-chain-matrices-run.txt`.

**The eigenspaces.** $\theta_\Co$ is $-\id$ on $S_\Co$ and $+\id$ on $T_\Co$ (@thm:theta-co-coordinates), and $T_\Co$ as displayed has $\beta = e_0+e_1$ with $\beta^2 = 2$ and the ten antidiagonal vectors, each an eigenvector of $\theta_\Co$ with eigenvalue $+1$; since both spaces have @{term:def:rank-of-free-module/rank} $11$, the displayed @{term:def:based-module} is the eigenspace. $I_\En$ acts on $U_1$ as $-\id$, on $\Delta^\pm(U_2,U_3)$ and $\Delta^\pm(E_8)$ by the sign of the diagonal, hence $\ker(I_\En+\id) = U_1\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2})$ of @{term:def:rank-of-free-module/rank} $12$, which is $T_\En$; and $I_{\mathrm{dP}}$ negates $U_1$, swaps $U_2$ and $U_3$, and negates both $E_8$ summands, so its $(-1)$-eigenspace is $U_1\oplus\Delta^-(U_2,U_3)\oplus E_8^2$ and its $(+1)$-eigenspace is $\Delta(U_2,U_3)$, of @{term:def:rank-of-free-module/ranks} $20$ and $2$.

**The containments and the matrices.** Each displayed @{term:def:based-module} is a set of standard @{term:def:based-module} vectors or of differences of two, so containments are read off term by term, and in the displayed @{term:def:based-module/bases} the coordinate matrices are the block matrices of part 2: the first column of $M_{\Co\En}$ is $\beta = e_0+e_1$ in the @{term:def:based-module} $(e_0,e_1)$ of $U_1$ and the remaining ten columns are the identity, since the two @{term:def:lattice/lattices} share the $E_{10}(2)$ summand; $M_{\En\mathrm{dP}}$ is the identity on $U_1\oplus\Delta^-(U_2,U_3)$ and sends the antidiagonal vector $e_{6+k}-e_{14+k}$ to $e_{6+k}-e_{14+k}$, that is to minus the $k$-th vector of the $E_{8,2}$ block of $T_{\mathrm{dP}}$; and $M_{\mathrm{dP}\lkt}$ writes each of the twenty @{term:def:based-module} vectors in the standard @{term:def:based-module}, the two antidiagonal ones as $e_2-e_4$, $e_3-e_5$.

**The composite.** Multiplying the three block matrices gives the coordinate matrix of $T_\Co$ in the standard @{term:def:based-module}, which the record checks against the direct construction. The first inclusion $M_{\Co\En}$ being $\eta$ is immediate from its block form. For the last statement: $\sigma$ is an isometry of $\lkt$ (it negates a whole $E_8$ summand and fixes the rest), it @{term:def:group-orbit/preserves} $T_{\mathrm{dP}}$, and it carries the composite's @{term:def:codomain-of-a-map/images} to $\beta$, to $e_2-e_4$ and $e_3-e_5$, and to $e_{6+k}+e_{14+k}$ for $k = 0,\dots,7$ — that is to $\tilde e+\tilde f = e_0+e_1$, to $x$, and to $(y,y)$.

**Primitivity.** The @{term:def:kernel-cokernel/cokernels} can be identified directly. In $T_\En=U_1\oplus E_{10}(2)$, the map $(a,b,z)\mapsto a-b$ is onto $\ZZ$ and has @{term:def:kernel-cokernel} $T_\Co$. In $T_{\mathrm{dP}}=U_1\oplus\Delta^-U\oplus E_8\oplus E_8$, the map $(u,v,x,y)\mapsto x+y$ is onto $E_8$ and has @{term:def:kernel-cokernel} $T_\En$. In $\lkt=U_1\oplus U_2\oplus U_3\oplus E_8\oplus E_8$, the map $(u,v,w,x,y)\mapsto v+w$ is onto $U$ and has @{term:def:kernel-cokernel} $T_{\mathrm{dP}}$. Thus the three @{term:def:kernel-cokernel/cokernels} are @{term:def:free-module/free} of @{term:def:rank-of-free-module/ranks} $1,8,2$, respectively, proving primitivity.

**The invariants.** The Gram matrices of the four displayed @{term:def:based-module/bases} are computed in the record; the determinants and @{term:def:signature/signatures} are those of the @{term:def:orthogonal-sum/orthogonal-sums} the displays name, and the decompositions $\generators{2}\oplus U(2)\oplus E_8(2)$, $U\oplus U(2)\oplus E_8(2)$, $U\oplus U(2)\oplus E_8^2$ are the displays themselves. The Smith normal forms are those of the Gram matrices: $2^{11}$ for $T_\Co$, $1^2,2^{10}$ for $T_\En$, $1^{18},2^2$ for $T_{\mathrm{dP}}$, and $1^{22}$ for the unimodular $\lkt$.
:::

## The four-label group and the chamber-preserving group

::: {.theorem #thm:reflected-pair-integral-gluing title="Integral comparison of the actual one-node labels with the reflected AEGS pair"}

Let $b$ be any one-node member of @prop:tuple-of-the-construction. In the AEGS marking of $\lkt=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$, take $\alpha=a-b'$ and $\beta=a+b'$ for a standard @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} $(a,b')$ of $U_1$. Write $J_\Co=s_\alpha I_\En$ and $J_{\mathrm{dP}}=s_\alpha I_{\mathrm{dP}}$ with the two operators of [@AEGS25, Def. 2.3, p. 586]. There exists an integral marking of the actual resolved cover intertwining $(I_{\Co,b},I_{\mathrm{dP},b})$ with $(J_\Co,J_{\mathrm{dP}})$, carrying $H_b$ to $h$ and the @{term:def:effective-irreducible-root/effective-root} $\alpha_b$ to $\alpha$. The unreflected smooth pair cannot be conjugate to the actual pair. After restricting the four-label centralizer to the chosen @{term:def:hsd-period-domain/period} component, its restriction @{term:def:codomain-of-a-map/image} is exactly the Heegner @{term:def:codomain-of-a-map/image} in $\Orth^+(T_\Co)$. No memberwise chamber condition is imposed in this equality.
:::

::: {.proof}

The AEGS formulas give $I_\En(v,u,u',e,e')=(-v,u',u,e',e)$ and $I_{\mathrm{dP}}(v,u,u',e,e')=(-v,u',u,-e,-e')$. Hence the common reflected model has
$$
S=\Delta U(2)\perp\Delta E_8(2)\perp\ZZ\alpha,\quad
S_{\mathrm{dP}}=\Delta U(2)\perp\ZZ\alpha,\quad
T=\ZZ\beta\perp\Delta^- U(2)\perp\Delta^-E_8(2).
$$
Here $\Delta U(2)$ denotes the diagonal copy of the unscaled $U$ in $U_2\perp U_3$, with its induced form (similarly for the other diagonal and antidiagonal copies). Both reflected @{term:def:endomorphism-monoid/involutions} fix $\alpha$; the unreflected pair has invariant @{term:def:rank-of-free-module/ranks} $10,2$ while the actual one-node pair has invariant @{term:def:rank-of-free-module/ranks} $11,3$.

On the actual member, $S_b\cong\latI_{1,10}(2)$ (@lem:one-node-picard-rank) and $S_{\mathrm{dP},b}=\ZZ e_b+\ZZ f_b+\ZZ\alpha_b\cong U(2)\perp\langle-2\rangle$ (@prop:det-saturation-del-pezzo). The quotient $p:\widehat X_b\to W_b=\widehat X_b/I_{\Co,b}$ is smooth since the fixed locus consists of the exceptional smooth rational curve, with local action a @{term:def:reflection-in-a-vector/reflection} transverse to that curve. The double cover formula, with branch half-line bundle $L$ on $W_b$, gives $p^*L=\OO_{\widehat X_b}(\alpha_b)$ and $p^*(K_{W_b}+L)=K_{\widehat X_b}=0$. Thus $p^*K_{W_b}=-\alpha_b$ in cohomology. Transfer identifies the rational cohomology of the quotient with the invariant rational cohomology, of @{term:def:rank-of-free-module/rank} $11$; the @{term:def:free-module/free} integral intersection @{term:def:lattice/lattice} of the smooth compact oriented surface $W_b$ is unimodular by Poincare duality. Its @{term:def:pullback-square}, with form multiplied by two, has determinant of absolute value $2^{11}$, equal to that of $S_b$, and is contained in $S_b$, so is all of $S_b$. The @{term:def:canonical-bundle/canonical-class} is @{term:def:characteristic-of-field/characteristic} by the Wu formula. It follows that $\alpha_b$ is @{term:def:characteristic-of-field/characteristic} for the halved integral form on $S_b$. In that halved form $e_b,f_b$ span a unimodular $U$, and $\alpha_b$ is an @{term:def:orthogonal-complement/orthogonal} unit of square $-1$, so their @{term:def:orthogonal-complement/orthogonal-complement} is @{term:def:even-lattice/even} unimodular @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} eight, hence $E_8$ (uniqueness of the @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:rank-of-free-module/rank} eight). Therefore there is an isometry $\psi:S_b\to S$ taking the two specified ruling classes to the diagonal @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis}, and $\alpha_b$ to $\alpha$. In particular it takes $H_b=e_b+f_b$ to $h$ and the actual rank-three del Pezzo @{term:def:invariant_coinvariant_lattices/invariant-lattice} to the model's rank-three del Pezzo @{term:def:invariant_coinvariant_lattices/invariant-lattice}.

To extend integrally, let $\gamma_b:A_{S_b}\to A_{T_b}$ and $\gamma:A_S\to A_T$ be the actual anti-isometries of the primitive-complement gluings in the two unimodular K3 @{term:def:lattice/lattices}. The ambient @{term:def:overlattice/overlattices} are precisely the @{term:def:codomain-of-a-map/inverse-images} of their graphs in the respective @{term:def:metric-dual/dual} direct sums [@Nik80, Prop. 1.6.1, pp. 111--112]. Both complements have @{term:def:signature} $(2,9)$ and the same $2$-elementary discriminant form (opposite that of the isometric @{term:def:invariant_coinvariant_lattices/invariant-lattices}); by [@Nik80, Thm. 3.6.2, p. 144] take an isometry $\varphi_0:T_b\to T$. The automorphism $\bar\varphi_0^{-1}\gamma\bar\psi\gamma_b^{-1}$ of $A_{T_b}$ @{term:def:form-categories/preserves} the @{term:def:discquad}, and lifts to $\chi\in\Orth(T_b)$ by [@Nik80, Thm. 3.6.3, pp. 144--145], since $T_b$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary. Set $\varphi=\varphi_0\chi$. Now $\bar\varphi\gamma_b=\gamma\bar\psi$, so $\psi\perp\varphi$ maps the entire actual gluing graph onto the model graph. It extends integrally to the K3 @{term:def:lattice/lattices}. It conjugates both @{term:def:endomorphism-monoid/involutions} because it carries their respective fixed rational subspaces to the fixed rational subspaces (an @{term:def:orthogonal-complement/orthogonal} @{term:def:endomorphism-monoid/involution} is determined by this subspace). For the plane-model @{term:def:numerical-polarization/polarization} $\tilde h_\Co$ of @prop:coble-cover-marking, the two ruling classes $F_1,F_2$ give the very same labelled @{term:def:orthogonal-sum/orthogonal} decomposition by @prop:coble-enriques-polarized-match. Apply the same graph-gluing argument to identify that labelled @{term:def:lattice/lattice} with the actual one-node model: the plane-model $H=\tilde h_\Co$ goes to $h$ and the ramification class goes to $\alpha$ (compose with the model root @{term:def:reflection-in-a-vector/reflection} if the opposite sign convention for $\delta$ was chosen). The rank-two operator of @prop:coble-cover-marking corresponds to the unreflected del Pezzo operator, and its composition with the ramification @{term:def:reflection-in-a-vector/reflection} corresponds to the actual rank-three geometric operator.

In this marking an ambient four-label isometry fixing $\alpha$ @{term:def:commutative-diagram/commutes} with $s_\alpha$ and therefore with the unreflected operators as well. Conversely any lift of an element of the AEGS Heegner @{term:def:group-orbit/stabilizer} @{term:def:commutative-diagram/commutes} with $I_\En$ and fixes $h$ by Def. 2.6; it @{term:def:group-orbit/preserves} the line $\ZZ\alpha$, and after composing with $s_\alpha$ if necessary fixes $\alpha$ without changing its restriction to $T$. On $S_\En=U(2)\perp E_8(2)$ the only @{term:def:isotropic-subspace/isotropic-vectors} pairing $2$ with $h$ are the two diagonal @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors: writing such a vector as $xe+yf+r$ gives $x+y=1$ and $4xy+r^2=0$, so $xy=x(1-x)\le0$ and $r^2\le0$ force $r=0$, $x=0$ or $1$. Thus the lift @{term:def:group-orbit/preserves} the diagonal $U(2)$, hence @{term:def:commutative-diagram/commutes} with $I_{\mathrm{dP}}$, whose invariant rational subspace is precisely this plane. It also @{term:def:commutative-diagram/commutes} with both reflected @{term:def:endomorphism-monoid/involutions}. This proves equality of the four-label restriction @{term:def:codomain-of-a-map/image} with the Heegner @{term:def:codomain-of-a-map/image}. At a member with $N_b=S_b$ the chamber is automatic.
:::

At the split-fibre member, the chamber-preserving @{term:def:codomain-of-a-map/image} is a proper subgroup (@thm:chamber-subscript-image).


::: {.proposition #prop:direct-eq-heegner title="The four-label group and the generic chamber-preserving group equal the Heegner group"}

Let $\Gamma_{\mathrm{lab}}$ be the restriction @{term:def:codomain-of-a-map/image} of the subgroup of $Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ preserving the chosen component $D^+_{T_\Co}$, and let $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ be the @{term:def:group/group} of @def:heegner-stabilizer-image.
Then
$$
\Gamma_{\mathrm{lab}} = \Gamma^{\mathrm{Hdg}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co).
$$
The memberwise chamber-preserving @{term:def:group/group} of @def:labeled-centralizer-image satisfies
$$
\Gamma^{\mathrm{dir}}_{\Co,2}(b)\subseteq\Gamma_{\mathrm{lab}}.
$$
If $\Pic(\widehat X_b)=S_{\Co,b}$, then $\Gamma^{\mathrm{dir}}_{\Co,2}(b)=\Gamma_{\mathrm{lab}}$. At the split-fibre member of @thm:chamber-subscript-image the inclusion is [strict]{.other-sense}.
:::

::: {.proof}

*The $S$-side of the centralizer.*
The decomposition of @prop:coble-enriques-ambient-isometry gives:

1. $\alpha^{\perp}\cap S_\Co = S_\En$, since $S_\Co=S_\En\oplus\ZZ\alpha$;
2. $I_{\mathrm{dP}}$ acts on $S_\Co$ by $+1$ on the slot $\Delta(U_2,U_3)$, by $-1$ on $\Delta(E_{8,1},E_{8,2})$ and by $-1$ on $\ZZ\alpha$ for the unreflected operator (by $+1$ for the actual reflected operator), and by $-\id$ on $T_\Co$.

So an isometry of $\lkt$ commuting with $I_\Co$ and $I_{\mathrm{dP}}$ is a pair preserving $S_\Co$ and $T_\Co$ and, inside $S_\Co$, the three pieces; if it fixes $\alpha$ it @{term:def:group-orbit/preserves} $\alpha^{\perp}\cap S_\Co = S_\En$, and restriction to $S_\En$ is @{term:def:injective-map/injective} because an isometry acting trivially on $S_\En$ and on $\alpha$ is the identity.
Conversely every $\psi\in\Stab_{\Orth(S_\En)}(h)$ extends by $\id$ on $\ZZ\alpha$, fixes the three pieces, and hence @{term:def:commutative-diagram/commutes} with $I_{\mathrm{dP}}$ and fixes $H = h$ and $\alpha$.
Therefore
$$
\{\,\psi \mid (\psi,\varphi)\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}\,\} = \Stab_{\Orth(S_\En)}(h),
$$
whose discriminant @{term:def:codomain-of-a-map/image} is $P_{S_\En}$ of order $\abs{W(E_8)}$ (@prop:gamma-co-heegner-strict).

The @{term:def:codomain-of-a-map/image} in $\Orth(A_{T_\Co})$.
The glue condition is $\bar\varphi\gamma_\Co=\gamma_\Co\bar\psi$ (@thm:automorphism-lifting-criterion). A lift with negative component sign can be multiplied by $(\id_{S_\Co},s_\zeta)$, where $\zeta^2=2$ is the vector of @prop:gamma-co-reflective-set(2). This pair glues because $s_\zeta$ is discriminant-trivial, fixes $H,\alpha$, and @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions}, which act as $-\id$ on $T_\Co$. It reverses the @{term:def:hsd-period-domain/period} component without changing the discriminant action. Hence the component-preserving centralizer has the same discriminant @{term:def:codomain-of-a-map/image} as the unrestricted one, and
$$
\rho_{T_\Co}\qty{\Gamma_{\mathrm{lab}}}
= \gamma_\Co P_{S_\En}\gamma_\Co^{-1}
= \Stab_{\Orth(q_{T_\Co})}\qty{\gamma_\Co(A_{U(2)})}
= P,
$$
the second equality by @lem:coble-discriminant-blocks(4) and the third by @prop:coble-block-compatibility.

The @{term:def:kernel-cokernel} and the sign.
For $\varphi\in\widetilde\Orth^+(T_\Co)$ the pair $(\id_{S_\Co},\varphi)$ acts trivially on both discriminant forms, so it glues; it fixes $H$ and $\alpha$ and @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions}, since $I_{\mathrm{dP}}$ is $-\id$ on $T_\Co$ by fact 2.
Hence $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\mathrm{lab}}$, and the same inclusion holds for $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ (@prop:gamma-co-in-heegner-group).
An element of $\Orth^+(T_\Co)$ whose discriminant action lies in $P$ therefore differs from one of $\Gamma_{\mathrm{lab}}$ by an element of $\widetilde\Orth^+(T_\Co)$, so
$$
\Gamma_{\mathrm{lab}} = \rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co) = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co),
$$
and by @cor:gamma-hdg-is-congruence that is $\Gamma^{\mathrm{Hdg}}_{\Co,2}$.

*The chamber.*

At a one-node member with $\Pic(\widehat X_b)=S_{\Co,b}$, the chamber is determined by $H_b$ and $\alpha_b$ (@thm:chamber-pinned-by-labels). Thus
$$Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc} = Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}.$$
The equality also holds after intersecting both centralizers with the chosen-component subgroup, giving $\Gamma^{\mathrm{dir}}_{\Co,2}(b)=\Gamma_{\mathrm{lab}}$. At any member the chamber @{term:def:group-orbit/stabilizer} is a subgroup of the four-label centralizer, which gives the asserted inclusion; its strictness at the split-fibre member is @thm:chamber-subscript-image. For a member with larger Picard @{term:def:lattice/lattice}, an element preserving its @{term:def:period-map/period} @{term:def:group-orbit/preserves} its chamber by @lem:chamber-preserved-on-period.
:::

::: {.remark #rmk:root-arrangement-answered title="The root arrangement"}

Every $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ @{term:def:group-orbit/preserves} the $(-2)$-root arrangement $\Delta_b$ of the tuple and its chamber, at a member whose Picard @{term:def:lattice/lattice} is the @{term:def:invariant_coinvariant_lattices/invariant-lattice}: there $\Delta_b$ is the set of classes of square $-2$ pairing positively with $H_b$, together with $\alpha_b$, and the chamber is the set of classes of $\mathcal C_b$ positive on all of $\Delta_b$, so both are functions of the two labels (@thm:chamber-pinned-by-labels).

For an algebraic class of square $-2$, exactly one sign is effective. Its positive pairing with $H_b$ determines that sign; the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $H_b$ is $\alpha_b$ (@thm:chamber-pinned-by-labels). Elements acting trivially on $S_{\Co,b}$ fix its @{term:not:reflection-groups-sign-convention/positive-cone} pointwise.

When the Picard @{term:def:lattice/lattice} is larger, its additional algebraic roots can cut the chamber more finely. At the split-fibre member, @thm:chamber-subscript-is-a-condition exhibits a label-preserving isometry moving the chamber, and @thm:chamber-subscript-image computes the resulting proper restriction @{term:def:codomain-of-a-map/image}. The period-preserving subgroup still @{term:def:group-orbit/preserves} the chamber at every member (@lem:chamber-preserved-on-period).
:::

::: {.lemma #lem:chamber-preserved-on-period title="The chamber is preserved by the part of the centralizer that preserves the member's period"}

In the situation of @prop:one-node-family, let $b$ be a member, let $\psi\colon H^2(\widehat X_b,\ZZ)\iso\lkt$ be a marking, and let $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ satisfy $g\psi(\omega_b)\in\CC\psi(\omega_b)$ for a holomorphic $2$-form $\omega_b$ on $\widehat X_b$.
Then $\psi^{-1}g\psi$ @{term:def:group-orbit/preserves} the chamber $\mathfrak c_b$ and the arrangement $\Delta_b$ of @def:coble-kahler-chamber.

Thus the period-preserving four-label centralizer equals its chamber-preserving subgroup at every member, including those with larger Picard @{term:def:lattice/lattice}.
:::

::: {.proof}

Put $\gamma\definedas\psi^{-1}g\psi$, an isometry of $H^2(\widehat X_b,\ZZ)$; the hypothesis says it carries $\omega_b$ to a multiple of itself, so it is a @{term:not:k3-automorphism-data/hodge-isometry}.
It fixes $H_b$ and $\alpha_b$ because $g$ fixes $H$ and $\alpha$, hence it fixes $A_b = 2H_b-\alpha_b$, and $A_b$ is @{term:def:ample-line-bundle} on every member of the construction (@lem:chamber-from-marked-period).
A @{term:not:k3-automorphism-data/hodge-isometry} carrying an @{term:def:ample-line-bundle/ample-class} to an @{term:def:ample-line-bundle/ample-class} is the @{term:def:pullback-square} of an automorphism: that is the form of the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] used in @lem:chamber-from-marked-period, applied here with the two @{term:def:ample-line-bundle/ample-classes} equal.
So $\gamma = \varphi^*$ for some $\varphi\in\Aut(\widehat X_b)$, and an automorphism @{term:def:group-orbit/preserves} the effective classes: $\gamma\Delta_b = \Delta_b$, and $\gamma$ permutes the @{term:not:coxeter-polytope-faces/walls} $\delta^\perp$, $\delta\in\Delta_b$, of $\mathfrak c_b$.
Since $\gamma A_b = A_b$ and $A_b$ is @{term:def:ample-line-bundle}, $\mathfrak c_b$ and $\gamma\mathfrak c_b$ are both components of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ containing the @{term:def:ample-line-bundle/ample-class} $A_b$; components are disjoint, so they are equal.
:::

::: {.theorem #thm:divisibility-of-the-difference-class title="If the Picard rank is twelve, the known part is the whole Picard lattice"}

In the notation of @lem:known-part-of-the-picard-lattice-at-the-test-member, if $\rho(\widehat X_{b_\star})=12$ then $\Pic(\widehat X_{b_\star})=M$ and $T_{\Co,b_\star}=v^{\perp T_\Co}$.
:::

::: {.proof}
With $\rho=12$ both inclusions of @lem:known-part-of-the-picard-lattice-at-the-test-member, part 4, are of finite @{term:def:index}, say $j=[\Pic:M]$ and $k=[v^{\perp T_\Co}:T_{\Co,b_\star}]$. $\Pic$ and $T_{\Co,b_\star}$ are mutual @{term:def:orthogonal-complement/orthogonal-complements} in the unimodular $\lkt$, so $\abs{\det\Pic}=\abs{\det T_{\Co,b_\star}}$, that is $2^{11}/j^2 = 2^{11}k^2$, and $j=k=1$.
:::

::: {.remark #rmk:dichotomy-not-decided-by-the-root-exclusion title="The Picard rank of the split-fibre member"}

The @{term:def:endomorphism-monoid/involution} $\widehat\iota_{\Co,b_\star}$ carries the ruling @{term:def:base-scheme/fibre} over $x=1$ to that over $x=-1$, so $C_+-C_-$ is not the anti-invariant difference class. The known class is $v$ of @thm:direct-period-meets-minus-four, of @{term:def:lattice-divisibility/divisibility} determined in @thm:divisibility-of-the-difference-class. It gives $\rho\ge12$; the precise Picard number of this member remains to be determined. At a prime of good reduction, a Frobenius calculation with no eigenvalue $p\zeta$ on the ten-dimensional complement of the known algebraic anti-invariant class would give $\rho=12$.

Those counts were run at $p=11,13,17,19,23$, $n\le5$ (`computations/reports/coble_766_a20_picard_number.py`, with `coble_766_a20_counts.gp`; transcript `coble_766_a20_picard_number-run.txt`). They give $\rho\le13$, not $\rho=12$. These primes are of good reduction (the branch curve is smooth on $\PP^1\times\PP^1$ over $\overline{\FF}_p$ away from an @{term:def:nodal-curve} at $(0,0)$). The traces of $F^n$ and of $F^n\circ\widehat\iota_{\Co,b_\star}$ on $H^2$ come from the counts of the member and of its @{term:def:form-twist} by $\widehat\iota_{\Co,b_\star}$, the lift $z\mapsto-z$ over $\tau$ being the one whose invariant part has every trace in $p^n\ZZ$, as $S_{\Co,b}$ requires; on the anti-invariant $11$-dimensional part, $v$ is defined over $\QQ$ and contributes the eigenvalue $p$. On the complement $v^\perp$ the normalized [characteristic]{.other-sense} polynomial $Q$ of $F/p$ has @{term:def:degree-of-polynomial/degree} $10$ and satisfies $Q(t)=\pm t^{10}Q(1/t)$; Newton's identities [@vL07, Lemma 2.4, arXiv v2 p. 4] give its coefficients up to $t^5$.

- At $p=17$ and $p=23$ the coefficient of $t^5$ is nonzero, so the sign is $+1$, and $Q=(t-1)^2(t+1)^2Q_6$: the bound there is $16$.
- At $p=11,13,19$ the coefficient of $t^5$ is $0$. With the sign $+1$, $Q$ has no cyclotomic factor and $\rho\le12$ [@vL07, Prop. 2.2 and Cor. 2.3, arXiv v2 p. 3]. With the sign $-1$, $Q=(t-1)(t+1)Q_8$, the bound is $14$, and by the Artin--Tate formula over $\FF_{p^2}$ the class of $\disc\NS(\widehat X_{b_\star,\overline{\FF}_p})$ in $\QQ^*/\QQ^{*2}$ is that of $R(p)R(-p)$, $R(t)=p^8Q_8(t/p)$, the Brauer @{term:def:group/group} of an [elliptic]{.other-sense} surface having square order: $7$ at $p=11$, $6$ at $p=13$, $870$ at $p=19$.

So $\rho\le13$: if the sign is $+1$ at $11$ or at $19$, $\rho=12$; if it is $-1$ at both, the two bounds are $14$ and the discriminants differ by a non-square, so $\rho\le13$ [@vL07, Remark 2, arXiv v2 p. 6]. The argument uses Artin--Tate for [ordinary]{.other-sense} reductions in @{term:def:characteristic-of-field/characteristic} $p\ge5$, as cited there. At $11$ and $19$ the reductions are [ordinary]{.other-sense} because the traces $52$ and $110$ of $F$ on $H^2$ are respectively coprime to $11$ and $19$. What is open is $\rho=12$ against $\rho=13$. No tested prime gives the bound $12$, which is what an [odd]{.other-sense} geometric Picard number forces at every prime. The curves $x=A(y)/B(y)$, $\deg A,\deg B\le2$, whose preimage [splits]{.other-sense} (`computations/reports/coble_766_a20_curve_search.py`) exist over $\FF_{11}$ (one $\tau$-pair) and $\FF_{17}$ (two), and none over $\FF_{13}$; no curve $y=A(x)/B(x)$ of that @{term:def:degree-line-bundle-curve/degree} and no $(1,1)$-curve [splits]{.other-sense} over $\FF_{11}$. Of these, only one $\tau$-pair at $17$ lifts to $\ZZ_{17}$ (`coble_766_a20_curve_lift.py`), so it comes from a curve $C$ over $\overline\QQ$; its class $w=C_+-\widehat\iota_{\Co,b_\star}C_+$ has $w^2=-4$ and $w\cdot v=4$ (`coble_766_a20_curve_class.py`), so $w+v$ is anti-invariant, algebraic and of square $0$, hence $0$, the anti-invariant part of $\NS$ being @{term:def:definiteness/negative-definite}. So $w=-v$, and this curve adds no class.
:::

::: {.theorem #thm:chamber-subscript-image title="The full chamber-preserving image is strictly smaller at the split-fibre member"}

Use the actual chamber of @def:labeled-centralizer-image, in the real Picard space of the member. At the one-node member $b_\star$ of @thm:direct-period-meets-minus-four, the restriction @{term:def:codomain-of-a-map/image} of the chamber-preserving four-label centralizer in $\Orth^+(T_\Co)$ is a proper subgroup of the Heegner @{term:def:codomain-of-a-map/image}. More generally, after the labelled identification of @thm:reflected-pair-integral-gluing, its @{term:def:codomain-of-a-map/image} at a one-node member $b$ is
$$
\Gamma^{\mathrm{dir}}_{\Co,2}(b)=
\Gamma^{\mathrm{Hdg}}_{\Co,2}\intersect
\Stab_{\Orth^+(T_\Co)}(\Pic(\widehat X_b)\intersect T_\Co).
$$
In particular the full Heegner @{term:def:codomain-of-a-map/image} is larger than the chamber-preserving @{term:def:codomain-of-a-map/image} at $b_\star$.
:::

::: {.proof}

Write $N_b=\Pic(\widehat X_b)$ and $V_b=N_b\intersect T_\Co$. An isometry preserving the actual chamber @{term:def:group-orbit/preserves} $N_b\otimes\RR$, since the chamber is open and nonempty in this space. The Picard @{term:def:lattice/lattice} is @{term:def:saturation/primitive} in $\lkt$ by the integral $(1,1)$ criterion, so $N_b=(N_b\otimes\RR)\intersect\lkt$ and such an isometry @{term:def:group-orbit/preserves} $N_b$. Every four-label lift @{term:def:group-orbit/preserves} $S_\Co$ and $T_\Co$, and $N_b\otimes\QQ=S_\Co\otimes\QQ\perp V_b\otimes\QQ$ because $S_\Co\subset N_b$ and the @{term:def:endomorphism-monoid/involution} @{term:def:group-orbit/preserves} $N_b$. Consequently a four-label lift @{term:def:group-orbit/preserves} $N_b$ if and only if its restriction to $T_\Co$ @{term:def:group-orbit/preserves} $V_b$ (use primitivity of $N_b$ and of $V_b$ in $T_\Co$). Conversely, a four-label lift preserving $N_b$ @{term:def:group-orbit/preserves} the @{term:def:effective-irreducible-root/effective-roots}: for any root $\gamma$ with $H\cdot\gamma>0$, Riemann--Roch and nefness give effectivity; the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $H$ is $\alpha$ by @lem:face-at-H, part 4. The lift fixes $H$ and $\alpha$, and hence @{term:def:group-orbit/preserves} the positive chamber containing the @{term:def:ample-cone}. This proves the displayed subgroup formula, using the four-label @{term:def:codomain-of-a-map/image} in @thm:reflected-pair-integral-gluing.

For strictness take the actual integral algebraic class $v=D_{1,+}-\widehat\iota_{\Co,b_\star}D_{1,+}$, where the two curves are on the disjoint [split]{.other-sense} @{term:def:injective-map/fibres} over $1,-1$; it belongs to $V_{b_\star}$ and has square $-4$ (@thm:direct-period-meets-minus-four and @lem:known-part-of-the-picard-lattice-at-the-test-member). The roots of square $-2$ of $T_\Co$ span $T_\Co\otimes\QQ$: in $B=\latI_{2,9}$ they include the nine negative coordinate vectors $c_j$ and the two vectors $u_i+c_1+c_2$, where the $u_i$ are positive unit vectors. Thus some root $\delta\in T_\Co$ has $(v,\delta)\ne0$. No such root is algebraic on $\widehat X_{b_\star}$: otherwise one of $\pm\delta$ is effective by Riemann--Roch, and being perpendicular to $H$ must be $\alpha$, impossible since $\alpha\in S_\Co$. This uses the actual @{term:def:cells/morphism} defined by $H$, the resolution followed by the finite double cover of $Y$; it contracts only the exceptional curve.

The integral @{term:def:reflection-in-a-vector/reflection} $s_\delta(x)=x+(x,\delta)\delta$ fixes $S_\Co$ pointwise. Its restriction to $T_\Co$ acts trivially on $A_{T_\Co}$ since $T_\Co=B(2)$ and $s_\delta\equiv1\bmod 2T_\Co$ there. Hence the pair $(1,s_\delta|_{T_\Co})$ @{term:def:group-orbit/preserves} the actual graph of the gluing anti-isometry and extends to $\lkt$ (indeed the displayed integral @{term:def:reflection-in-a-vector/reflection} is that extension). It is in $\Orth^+(T_\Co)$ since it fixes a positive two-plane in $\delta^\perp$ pointwise. In the Enriques marking it fixes $S_\En$ and $\alpha$, @{term:def:commutative-diagram/commutes} with $I_\En$ and fixes $h$, so is in the @{term:def:codomain-of-a-map/image} of the Heegner @{term:def:group-orbit/stabilizer} in [@AEGS25, Def. 2.6, p. 587]. But $s_\delta v=v+(v,\delta)\delta$ is not algebraic: if it were, primitivity of the Picard @{term:def:lattice/lattice} would imply $\delta\in N_{b_\star}$. No lift whatsoever of this particular restriction can preserve the chamber, because every such lift acts on $v$ by this very formula. Thus the full restriction @{term:def:codomain-of-a-map/image} is proper [even]{.other-sense} if its finite discriminant @{term:def:codomain-of-a-map/image} is all of $P$.
:::
