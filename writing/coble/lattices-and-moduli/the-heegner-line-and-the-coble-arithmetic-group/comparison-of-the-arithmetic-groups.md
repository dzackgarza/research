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

::: {.proof proves="prop:gamma-co-in-heegner-group"}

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

::: {.proof proves="prop:gamma-co-in-theta-centralizer"}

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

::: {.proof proves="lem:gamma-co-is-tilde-o-plus"}

The left side is $\Orth^+(T_\Co)\intersect\ker\rho_{T_\Co}$ by the definition of $\widetilde\Orth^+(T_\Co)$ above, and the right side is the same intersection by the definition of a @{term:def:pullback-square} along an inclusion: the @{term:def:pullback-square} of $\ker\rho_L$ along $\Orth^+(L)\injects\Orth(L)$ is the set of those $g\in\Orth^+(L)$ whose @{term:def:codomain-of-a-map/image} lies in $\ker\rho_L$.
:::

::: {.proposition #prop:gamma-co-two-definitions title="Discriminant images of the Heegner and centralizer groups"}

Let $\Gamma^{\mathrm{Hdg}}_\Co$ and $\Gamma^\theta_\Co$ be the @{term:def:group/groups} of @prop:gamma-co-in-heegner-group and @prop:gamma-co-in-theta-centralizer.
Then:

1. $\Gamma^{\mathrm{Hdg}}_\Co = \widetilde\Orth^+(T_\Co)$ if and only if $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = 1$, and $\Gamma^\theta_\Co = \widetilde\Orth^+(T_\Co)$ if and only if $\rho_{T_\Co}\qty{\Gamma^\theta_\Co} = 1$;
2. both $\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co}$ and $\rho_{T_\Co}\qty{\Gamma^\theta_\Co}$ are subgroups of the finite @{term:def:group/group} $\Orth(A_{T_\Co}, q_{T_\Co})$, of order $46\,998\,591\,897\,600$ by @prop:coble-discriminant-group;
3. $\rho_{T_\Co}\qty{\Gamma^\theta_\Co}\neq1$ exactly when some $g\in Z_{\Orth(\lkt)}(\theta_\Co)\intersect\Stab_{\Orth(\lkt)}(\tilde h_\Co)$ has $\restrictionof{g}{T_\Co}$ acting nontrivially on $A_{T_\Co}$, whether or not $\restrictionof{g}{T_\Co}$ lies in $\Orth^+(T_\Co)$.
:::

::: {.proof proves="prop:gamma-co-two-definitions"}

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

::: {.proof proves="lem:polarization-stabilizer-discriminant-nontrivial"}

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

::: {.proof proves="prop:gamma-co-heegner-strict"}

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

::: {.proof proves="prop:theta-co-gluing"}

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

::: {.proof proves="lem:coble-stabilizer-discriminant-nontrivial"}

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

::: {.proof proves="cor:theta-co-strict"}

Immediate from @prop:theta-co-gluing and @lem:coble-stabilizer-discriminant-nontrivial: the @{term:def:codomain-of-a-map/image} there is nontrivial, and it is a subgroup of $\Orth(A_{T_\Co},q_{T_\Co})$ of @prop:coble-discriminant-group.
:::

::: {.proposition #prop:theta-co-index title="The index of the $\theta$-description"}

$[\Gamma^\theta_\Co:\widetilde\Orth^+(T_\Co)] = \abs{W(E_8)} = 696\,729\,600$, the same number as the Heegner @{term:def:index} of @prop:gamma-co-heegner-strict.
:::

::: {.proof proves="prop:theta-co-index"}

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
Of the three factors: $1$ and $s_K$ are trivial there, because $s_K(x) = x + 2b(x,K)K$ when $K^2 = -1$; $-\id_{E_8}$ is trivial because $-1\equiv1\bmod2$; $s_v$ is not, because $s_v(F_1) = F_1 + b(F_1,v)v = F_1 - v = F_2$ and $F_2 - F_1 = -v$ is not in $2C$, $v$ being @{term:def:saturation/primitive}; and $W(E_8)$ meets the @{term:def:kernel-cokernel} in $\theset{\pm1}$, that being the @{term:def:kernel-cokernel} of $W(E_8)\to\Orth(E_8/2E_8)$ by @lem:weyl-E8-mod-two (see also @prop:gamma-co-heegner-strict and [@CCN+85, Tables 2 and 6] for the orders).
So the @{term:def:kernel-cokernel} has order $2\cdot2 = 4$ and
$$
\abs{\rho_{S_\Co}(\Stab_{\Orth(S_\Co)}(\tilde h_\Co))} = \frac{4\abs{W(E_8)}}{4} = \abs{W(E_8)} = 696\,729\,600
.$$
:::

## The congruence comparison {#sec-congruence-comparison}

::: {.lemma #lem:overgroups-of-gamma-co title="Overgroups of the stable group in $\Orth^+(T_\Co)$"}

Let $G$ be a @{term:def:group/group} with $\widetilde\Orth^+(T_\Co)\leq G\leq\Orth^+(T_\Co)$. Then
$$
G = \rho_{T_\Co}^{-1}\qty{\rho_{T_\Co}(G)}\intersect\Orth^+(T_\Co)
\qquad\text{and}\qquad
[G:\widetilde\Orth^+(T_\Co)] = \abs{\rho_{T_\Co}(G)}.
$$
:::

::: {.proof proves="lem:overgroups-of-gamma-co"}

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

::: {.proof proves="prop:gamma-cong-eq-heegner"}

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

::: {.corollary #cor:gamma-hdg-is-congruence title="The Heegner and $\theta$ descriptions coincide with the congruence one"}

By @prop:coble-block-compatibility the hypotheses of the three [equivalences]{.other-sense} in @prop:gamma-cong-eq-heegner hold, so
$$
\rho_{T_\Co}\qty{\Gamma^{\mathrm{Hdg}}_\Co} = P = \rho_{T_\Co}\qty{\Gamma^\theta_\Co},
\qquad
\Gamma^{\mathrm{Hdg}}_\Co = \Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co).
$$
:::

::: {.proof proves="cor:gamma-hdg-is-congruence"}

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

::: {.proof proves="thm:gamma-co-2-comparison"}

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
4. $I_\Co = -\theta_\Co$ carries these nineteen roots to the nineteen roots of the same diagram in $W'$, node $k$ to node $18-k$ for $k\le 8$, $w_{18}$ to $w'_{19}$ and $w_{19}$ to $w'_{18}$. In particular $I_\Co(w_9)=w'_9=e_5-e_4\neq w_9$. The induced node correspondence has only the fixed *node label* $9$: it is an @{term:def:endomorphism-monoid/involution} of the diagram exchanging its two $E_8$ branches, namely the @{term:def:reflection-in-a-vector/reflection} $J\colon\alpha_k\mapsto\alpha_{20-k}$ of [@AEGS25, Lemma 3.9, printed p. 594] read across the two copies. Fixedness of this label is not fixedness of the vector $w_9$ in $\lkt$. The @{term:def:folded-root/folded-roots} for $J$ are $w_k+w_{18-k}$ for $k\le 8$, $w_9$ and $w_{18}+w_{19}$, with @{term:not:lattice-basic-invariants/norms} $(-4^{\times 8},-2,-4)$, the entries of the folded diagram of cusp $2$ in [@AEGS25, Fig. 7]. These are @{term:def:group-orbit/orbit} sums for $J$ inside the cusp diagram; the notation does not assert that they are fixed vectors of $I_\Co$ in $\lkt$.
5. The @{term:def:numerical-polarization/polarization} meets exactly two of the nineteen roots: $H\cdot w = 0$ for the sixteen $E_8$-roots and $H\cdot w_8 = H\cdot w_{10} = 1$, and the same holds for the copy in $W'$; the Heegner vector $\delta = e_0-e_1$ is @{term:def:orthogonal-complement/orthogonal} to all nineteen roots of both copies.
:::

::: {.proof proves="thm:diagram-roots-coordinates"}

Every value below is in `computations/reports/coble_a13-diagram-roots-run.txt`.

The two @{term:def:numerical-polarization/polarization} classes. $\tilde h_\Co = H$ is @prop:coble-cover-marking, $H = h$ is @prop:coble-enriques-ambient-isometry(3), and $\theta_\Co(H) = -H$ because $H\in S_\Co$ is the $(-1)$-eigenspace of $\theta_\Co$ (@prop:theta-co-exists); $I_\Co = -\theta_\Co$ is $+\id$ there, so $I_\Co(H) = H$. Both classes belong to the tuple $(S_\Co,T_\Co,H)$, which @thm:theta-co-coordinates determines up to $\Orth(\lkt)$, so their equality is a statement about the tuple and not about this marking.

**The two copies.** The spans are direct sums of standard @{term:def:based-module} blocks, so their invariants are read off: @{term:def:rank-of-free-module/rank} $2+8+8 = 18$, Gram matrix with [diagonal]{.other-sense} $0,0,-2^{\times 16}$, determinant $-1$, and @{term:def:signature} $(1,17)$, which is $(18,0,0)_1$ (@def:gamma-co-groups names the @{term:def:lattice/lattice}; the invariants $(18,0,0)_1$ determine it, its @{term:def:signature} being @{term:def:definiteness/indefinite}). The action of $\theta_\Co$ on the standard [basis]{.other-sense} of @thm:theta-co-coordinates sends $e_2\mapsto-e_4$, $e_3\mapsto-e_5$ and $e_{6+k}\leftrightarrow -e_{14+k}$, so it carries $W$ to $W'$; and $H$ has the component $e_4$ outside $W$ and $e_2$ outside $W'$, so it lies in neither.

**The roots.** The table is the transcription of the root table of @sec-root-vectors-and-folded-sterk-diagrams into this marking: $U_2 = \generators{e_2,e_3}$ with $e = e_2$, $f = e_3$, and the two $E_8$ summands with $\alpha_i = e_{5+i}$, $\tilde\alpha_i = e_{13+i}$. The record checks that all nineteen squares are $-2$, that the off-diagonal entries of the Gram matrix lie in $\{0,1\}$, that they give a connected tree on nineteen nodes with eighteen bonds, that the nineteen roots have @{term:def:rank-of-free-module/rank} $18$ and so generate $W$, and that the two eight-node blocks are $-\mathrm{Cartan}(E_8)$ in the orders $\alpha_1,\alpha_3,\alpha_4,\alpha_5,\alpha_6,\alpha_7,\alpha_8,\alpha_2$ and $\tilde\alpha_8,\dots,\tilde\alpha_1,\tilde\alpha_2$.

The @{term:def:folding-bc}. The record computes $I_\Co(w_k)$ for the nineteen roots and finds the node pairing displayed in part 4, verifies that it is a bijection of order two preserving the Gram matrix, that its only fixed node label is $9$ and that it exchanges the two $E_8$ branches. It also evaluates directly $I_\Co(w_9)=w'_9=e_5-e_4\neq w_9$ and $(w_9\pm w'_9)^2=-4$. Thus $w_9$ is not fixed by the vector-level covering @{term:def:endomorphism-monoid/involution}, and neither $w_9+w'_9$ nor $w_9-w'_9$ is a $(-2)$-root. The node correspondence is the @{term:def:reflection-in-a-vector/reflection} of [@AEGS25, Lemma 3.9, printed p. 594], whose fixed sublattice is $U\oplus E_8(2)$ and whose folded diagram is the cusp-$2$ diagram of their Fig. 7. The @{term:def:folded-root/folded-roots} are @{term:def:group-orbit/orbit} sums for that cusp @{term:def:endomorphism-monoid/involution} $J$, not asserted fixed vectors of $I_\Co$ in $\lkt$; the @{term:not:lattice-basic-invariants/norms} printed in the record, $(-4^{\times8},-2,-4)$, are the entries of that diagram's nodes.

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

1. $T_\Co = \ker(\theta_\Co-\id)$, the $(+1)$-eigenspace of @thm:theta-co-coordinates; $T_\En = \ker(I_\En+\id)$ and $T_{\mathrm{dP}} = \ker(I_{\mathrm{dP}}+\id)$, while $S_{\mathrm{dP}}\definedas\ker(I_{\mathrm{dP}}-\id)$ is $\Delta(U_2,U_3)\cong U(2)$, with $I_\En$ and $I_{\mathrm{dP}}$ the @{term:def:endomorphism-monoid/involutions} of [@AEGS25, Def. 2.3, printed p. 586].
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

::: {.proof proves="thm:chain-matrices"}

Every value and every entry below is in `computations/reports/coble_a13-chain-matrices-run.txt`.

**The eigenspaces.** $\theta_\Co$ is $-\id$ on $S_\Co$ and $+\id$ on $T_\Co$ (@thm:theta-co-coordinates), and $T_\Co$ as displayed has $\beta = e_0+e_1$ with $\beta^2 = 2$ and the ten antidiagonal vectors, each an eigenvector of $\theta_\Co$ with eigenvalue $+1$; since both spaces have @{term:def:rank-of-free-module/rank} $11$, the displayed @{term:def:based-module} is the eigenspace. $I_\En$ acts on $U_1$ as $-\id$, on $\Delta^\pm(U_2,U_3)$ and $\Delta^\pm(E_8)$ by the sign of the diagonal, hence $\ker(I_\En+\id) = U_1\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2})$ of @{term:def:rank-of-free-module/rank} $12$, which is $T_\En$; and $I_{\mathrm{dP}}$ negates $U_1$, swaps $U_2$ and $U_3$, and negates both $E_8$ summands, so its $(-1)$-eigenspace is $U_1\oplus\Delta^-(U_2,U_3)\oplus E_8^2$ and its $(+1)$-eigenspace is $\Delta(U_2,U_3)$, of @{term:def:rank-of-free-module/ranks} $20$ and $2$.

**The containments and the matrices.** Each displayed @{term:def:based-module} is a set of standard @{term:def:based-module} vectors or of differences of two, so containments are read off term by term, and in the displayed @{term:def:based-module/bases} the coordinate matrices are the block matrices of part 2: the first column of $M_{\Co\En}$ is $\beta = e_0+e_1$ in the @{term:def:based-module} $(e_0,e_1)$ of $U_1$ and the remaining ten columns are the identity, since the two @{term:def:lattice/lattices} share the $E_{10}(2)$ summand; $M_{\En\mathrm{dP}}$ is the identity on $U_1\oplus\Delta^-(U_2,U_3)$ and sends the antidiagonal vector $e_{6+k}-e_{14+k}$ to $e_{6+k}-e_{14+k}$, that is to minus the $k$-th vector of the $E_{8,2}$ block of $T_{\mathrm{dP}}$; and $M_{\mathrm{dP}\lkt}$ writes each of the twenty @{term:def:based-module} vectors in the standard @{term:def:based-module}, the two antidiagonal ones as $e_2-e_4$, $e_3-e_5$.

**The composite.** Multiplying the three block matrices gives the coordinate matrix of $T_\Co$ in the standard @{term:def:based-module}, which the record checks against the direct construction. The first inclusion $M_{\Co\En}$ being $\eta$ is immediate from its block form. For the last statement: $\sigma$ is an isometry of $\lkt$ (it negates a whole $E_8$ summand and fixes the rest), it @{term:def:group-orbit/preserves} $T_{\mathrm{dP}}$, and it carries the composite's @{term:def:codomain-of-a-map/images} to $\beta$, to $e_2-e_4$ and $e_3-e_5$, and to $e_{6+k}+e_{14+k}$ for $k = 0,\dots,7$ — that is to $\tilde e+\tilde f = e_0+e_1$, to $x$, and to $(y,y)$.

**Primitivity.** The @{term:def:kernel-cokernel/cokernels} can be identified directly. In $T_\En=U_1\oplus E_{10}(2)$, the map $(a,b,z)\mapsto a-b$ is onto $\ZZ$ and has @{term:def:kernel-cokernel} $T_\Co$. In $T_{\mathrm{dP}}=U_1\oplus\Delta^-U\oplus E_8\oplus E_8$, the map $(u,v,x,y)\mapsto x+y$ is onto $E_8$ and has @{term:def:kernel-cokernel} $T_\En$. In $\lkt=U_1\oplus U_2\oplus U_3\oplus E_8\oplus E_8$, the map $(u,v,w,x,y)\mapsto v+w$ is onto $U$ and has @{term:def:kernel-cokernel} $T_{\mathrm{dP}}$. Thus the three @{term:def:kernel-cokernel/cokernels} are @{term:def:free-module/free} of @{term:def:rank-of-free-module/ranks} $1,8,2$, respectively, proving primitivity.

**The invariants.** The Gram matrices of the four displayed @{term:def:based-module/bases} are computed in the record; the determinants and @{term:def:signature/signatures} are those of the @{term:def:orthogonal-sum/orthogonal-sums} the displays name, and the decompositions $\generators{2}\oplus U(2)\oplus E_8(2)$, $U\oplus U(2)\oplus E_8(2)$, $U\oplus U(2)\oplus E_8^2$ are the displays themselves. The Smith normal forms are those of the Gram matrices: $2^{11}$ for $T_\Co$, $1^2,2^{10}$ for $T_\En$, $1^{18},2^2$ for $T_{\mathrm{dP}}$, and $1^{22}$ for the unimodular $\lkt$.
:::

## Finite orbits and the Heegner root

::: {.theorem #thm:coble-heegner-finite-orbits title="The finite image and its isotropic orbits"}

With the notation of @prop:polarization-stabilizer-enriques and @lem:coble-heegner-vector:

1. the @{term:def:codomain-of-a-map/image} of the integral @{term:def:group-orbit/stabilizer} in the @{term:def:metric-dual/discriminant-group},
   $$
   G \definedas \im\qty{\Stab_{\Orth(\sen)}(h)\to\Orth(A_{\sen}, q_{\sen})}
   ,
   $$
   has order $\abs{W(E_8)} = 696\,729\,600$, and is generated by the @{term:def:codomain-of-a-map/images} of the swap of the two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors $u_0, w_0$ of the $U$ summand of $C$, which fixes $h$, and of the @{term:def:reflection-in-a-vector/reflections} in the simple roots of the $E_8$ summand;

2. the corresponding @{term:def:group/group} $G_\Co\leq\Orth(A_{T_\Co}, q_{T_\Co})$, obtained by transporting $G$ along $\gamma$ and restricting to the Coble Heegner complement $\delta^{\perp\ten} = T_\Co$, has order $\abs{W(E_8)}$ and acts on the $528$ @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ with @{term:def:group-orbit/orbit} [lengths]{.other-sense}
   $$
   [\,1,\ 2,\ 120,\ 135,\ 270\,]
   ;$$

3. let $c\in A_{T_\Co}$ be the class of the transported @{term:def:numerical-polarization/polarization}, the @{term:def:codomain-of-a-map/image} of the class $[h/2]\in A_{\sen}$ under $\gamma$; the finite @{term:def:group-orbit/stabilizer} $H\definedas\Stab_{\Orth(q_{T_\Co})}(c)$ has order $94\,755\,225\,600$, contains $G_\Co$ with @{term:def:index} $136$, and acts on the same $528$ @{term:def:descent-class/isotropic-classes} with @{term:def:group-orbit/orbit} [lengths]{.other-sense} $[\,1,\ 255,\ 272\,]$.
:::

::: {.proof proves="thm:coble-heegner-finite-orbits"}

Let $A^0\subset A_{T_\Co}$ be the index-$2$ subgroup of @prop:coble-discriminant-group, identified with $A_{\ten}$ as in the proof of @prop:gamma-co-in-heegner-group.
An @{term:def:descent-class/isotropic-class} has $q_{T_\Co} = 0\in\ZZ/2\ZZ$, so it lies in $A^0$, and restriction to $A^0$ is an @{term:def:isomorphism-of-objects/isomorphism} $\Orth(q_{T_\Co})\iso\Orth(q_{T_\Co}|_{A^0})$ by @prop:coble-discriminant-group.
The forms $q_{\sen}$ and $q_{T_\Co}|_{A^0}$ take values in $\ZZ/2\ZZ$, where $-1 = 1$, so the anti-isometry $\gamma\colon A_{\sen}\iso A^0$ is an isometry.
Conjugation by $\gamma$ therefore carries $G$ to $G_\Co$, the @{term:def:group-orbit/stabilizer} of $[h/2]$ to $H$, and the @{term:def:descent-class/isotropic-classes} of $A_{\sen}$ to those of $A_{T_\Co}$.
So all three items may be computed on $A_{\sen} = A_{U(2)}\perp A_{E_8(2)}$, and since $\gamma$ is a bijection, $\abs{G_\Co} = \abs{G}$.

(1) By @prop:polarization-stabilizer-enriques, $\Stab_{\Orth(\sen)}(h) = \theset{\pm1}\times W(E_8)$.
The first factor is generated by the @{term:def:reflection-in-a-vector/reflection} $s_{u_0-w_0}$, which in $C$ sends $u_0$ to $u_0 + \qty{u_0\cdot(u_0-w_0)}(u_0-w_0) = w_0$ and so is the swap $u_0\leftrightarrow w_0$; the second is generated by the @{term:def:reflection-in-a-vector/reflections} in the simple roots of $E_8$.
So the @{term:def:codomain-of-a-map/images} of these isometries generate $G$, and $\abs{G} = \abs{W(E_8)}$ is the last step of the proof of @prop:gamma-co-heegner-strict.
Each of these isometries @{term:def:group-orbit/preserves} the splitting $A_{\sen} = A_{U(2)}\perp A_{E_8(2)}$, so $G\leq P\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$; by @prop:gamma-cong-eq-heegner(1), $\abs{P} = \abs{W(E_8)} = \abs{G}$, hence $G = P$.

(2) By the proof of @prop:gamma-cong-eq-heegner(1), $q_{U(2)}$ takes the values $0, 0, 1$ on the nonzero classes $[u_0/2]$, $[w_0/2]$, $[h/2]$, and $\Orth(q_{U(2)})$ has the @{term:def:group-orbit/orbits} $\theset{0}$, $\theset{[h/2]}$ and $\theset{[u_0/2], [w_0/2]}$.
By the proof of @prop:coble-q-fibers, $q_{E_8(2)}$ is a @{term:def:polarization/nondegenerate} quadratic form of plus type on the $8$-dimensional $\bF_2$-space $E_8/2E_8$ with $136$ zeros, so it has $135$ nonzero singular vectors and $256 - 136 = 120$ [nonsingular]{.other-sense} vectors.
Witt's extension theorem, applied as in the proof of @thm:coble-isotropic-class-orbits, makes $\Orth(q_{E_8(2)})$ transitive on each of these two sets; its @{term:def:group-orbit/orbits} are $\theset{0}$, the $135$ nonzero singular vectors and the $120$ [nonsingular]{.other-sense} vectors.
The @{term:def:group-orbit/orbits} of the product $P$ on $A_{U(2)}\perp A_{E_8(2)}$ are the products of these @{term:def:group-orbit/orbits}, and a class $(a,y)$ is @{term:def:isotropic-subspace/isotropic} exactly when $q_{U(2)}(a) = q_{E_8(2)}(y)$.
The @{term:def:isotropic-subspace/isotropic} @{term:def:group-orbit/orbits} are therefore

| $a$ | $y$ | @{term:def:group-orbit/orbit} [length]{.other-sense} |
| --- | --- | --- |
| $0$ | $0$ | $1$ |
| $[u_0/2]$ or $[w_0/2]$ | $0$ | $2$ |
| $[h/2]$ | [nonsingular]{.other-sense} | $120$ |
| $0$ | nonzero singular | $135$ |
| $[u_0/2]$ or $[w_0/2]$ | nonzero singular | $2\cdot 135 = 270$ |

and their [lengths]{.other-sense} sum to $528$, the number of @{term:def:descent-class/isotropic-classes} in @prop:coble-q-fibers.

(3) $G$ fixes $[h/2]$, since it is the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of $h$, so $G_\Co\leq H$.
The class $c$ has $q_{T_\Co}(c) = -q_{\sen}([h/2]) = -1 = 1$ in $\ZZ/2\ZZ$.
The classes of $A_{T_\Co}$ with $q_{T_\Co} = 1$ lie in $A^0$ and are the $496$ classes of the @{term:def:injective-map/fiber} $\inverseof{Q}(2)$ of @prop:coble-q-fibers.
The form $q_{T_\Co}|_{A^0}\cong q_{E_{10}(2)}$ is @{term:def:polarization/nondegenerate}, so by Witt's extension theorem $\Orth(q_{T_\Co})$ is transitive on these $496$ classes, and by @prop:coble-discriminant-group
$$
\abs{H} = \frac{46\,998\,591\,897\,600}{496} = 94\,755\,225\,600,
\qquad
[H:G_\Co] = \frac{94\,755\,225\,600}{696\,729\,600} = 136
.$$
For the @{term:def:group-orbit/orbits}, work in $A_{\sen}$ with $c = [h/2]$.
A nonzero @{term:def:descent-class/isotropic-class} $x$ is not $[h/2]$, because $q([h/2]) = 1$, so $x$ and $[h/2]$ span a plane, whose quadratic form is fixed by $q(x) = 0$, $q([h/2]) = 1$ and the value $b(x, [h/2])\in\theset{0,\tfrac12}$.
By Witt's extension theorem, two nonzero @{term:def:descent-class/isotropic-classes} with the same value of $b(x,[h/2])$ are exchanged by an isometry fixing $[h/2]$, so the nonzero @{term:def:descent-class/isotropic-classes} form at most two $H$-orbits, indexed by that value.
For $x = (a,y)$ one has $b(x,[h/2]) = b(a,[h/2])$, which is $0$ for $a\in\theset{0,[h/2]}$ and $\tfrac12$ for $a\in\theset{[u_0/2],[w_0/2]}$, because distinct nonzero classes of $A_{U(2)}$ pair to $\tfrac12$.
By the table in (2), the first value occurs on $135 + 120 = 255$ classes and the second on $2 + 270 = 272$ classes, so the $H$-orbits have [lengths]{.other-sense} $1$, $255$ and $272$.
:::

::: {.corollary #cor:coble-heegner-orbit-refinement title="Refinement of the two orbit decompositions"}

In the notation of @thm:coble-heegner-finite-orbits, the $H$-orbit of [length]{.other-sense} $255$ is the union of the $G_\Co$-orbits of [lengths]{.other-sense} $135$ and $120$, and the $H$-orbit of [length]{.other-sense} $272$ is the union of those of [lengths]{.other-sense} $2$ and $270$.
For an @{term:def:descent-class/isotropic-class} $x$ whose $G_\Co$-orbit has [length]{.other-sense} $n$ and whose $H$-orbit has [length]{.other-sense} $m$,
$$
[\Stab_H(x):\Stab_{G_\Co}(x)] = \frac{136\,n}{m},
$$
which is $1$ for $n = 2$, $135$ for $n = 270$, $72$ for $n = 135$ and $64$ for $n = 120$.
:::

::: {.proof proves="cor:coble-heegner-orbit-refinement"}

The first claim is the last step of the proof of @thm:coble-heegner-finite-orbits(3).
For the indices, $\abs{\Stab_H(x)} = \abs{H}/m$ and $\abs{\Stab_{G_\Co}(x)} = \abs{G_\Co}/n$, and $\abs{H}/\abs{G_\Co} = 136$.
The four values are $136\cdot 2/272 = 1$, $136\cdot 270/272 = 135$, $136\cdot 135/255 = 72$ and $136\cdot 120/255 = 64$.
:::

::: {.proposition #prop:gamma-en-two-index title="The index of $\gent$"}

With $\rho$, $K$ and $M$ as in @prop:sterk-group-identification,
$$
[\Orth(\ten) : \gent] \;=\; [\Orth(A_{\ten},q_{\ten}) : M] \;=\; 2^7\cdot 17\cdot 31 \;=\; 67\,456 .
$$
:::

::: {.proof proves="prop:gamma-en-two-index"}

By @prop:sterk-group-identification, $\gent = \rho^{-1}(M)$ and $\rho$ is surjective, so $\rho$ induces a bijection $\Orth(\ten)/\gent\to\Orth(A_{\ten},q_{\ten})/M$.
Because $U$ is unimodular, $A_{\ten} = A_{E_{10}(2)}$, so $\abs{\Orth(A_{\ten},q_{\ten})} = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31$ by @prop:coble-discriminant-group.
By @prop:gamma-en-two-gluing, $M = \rho(\gent)$ is the $\gamma$-transport of the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(\sen)}(h)$ in $\Orth(q_{\sen})$, which has order $\abs{W(E_8)} = 2^{14}\cdot3^5\cdot5^2\cdot7$ by @thm:coble-heegner-finite-orbits(1).
The quotient of the two orders is $2^7\cdot17\cdot31$.
This is the @{term:def:index} computed in [@Ste91, Rem. 2.12, printed p. 8].
:::

::: {.theorem #thm:coble-root-orbit-uniqueness-published title="The $(-2)$ vectors of $\ten$ are one $\gent$-orbit"}

Let $\delta = u-w\in\ten$ be the Heegner vector of @lem:coble-heegner-vector.

1. The set $R_- \definedas \theset{\alpha\in\ten \st \alpha^2 = -2}$ is one $\gent$-orbit of $\ten$, namely the @{term:def:group-orbit/orbit} of $\delta$.
2. The Coble roots are the $(-2)$ vectors of $\ten$, and they are one $\gent$-orbit.

The statement is [@Ste91, 2.10 and the sentence after it], proved at [@Ste91, 3.6] on [@Ste91, 3.3], for Sterk's @{term:def:group/group} $\Gamma$; that @{term:def:group/group} is $\gent$ (@prop:sterk-group-identification(1)), so the statement transfers to $\gent$.
Sterk compares this with full-group transitivity [@Nam85, Theorem 2.13]. Part (1) also implies @thm:coble-heegner-line-unique.
:::

::: {.proof proves="thm:coble-root-orbit-uniqueness-published"}

Sterk's root set, @{term:def:group/group} and vectors agree with those in (1)--(2), as follows.

(i) @{term:def:lattice/initial-lattice} and signs. By [@Ste91, 1.3] the K3 @{term:def:lattice/lattice} is $L = \mathbf H^{\oplus 3}\oplus E_8(-1)^{\oplus 2}$ with the @{term:def:enriques-surface/enriques-involution} $I\colon (m,m',h)\mapsto (m',m,-h)$, and its anti-invariant @{term:def:lattice/lattice} is
$$
L_- = \theset{(m,-m,h) \st m\in M,\ h\in\mathbf H} \cong \mathbf H\oplus M(2) = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)
$$
for $M = \mathbf H\oplus E_8(-1)$, of @{term:def:signature} $(2,10)$ [@Ste91, 1.3, 1.4].
That is $\ten = U\oplus U(2)\oplus E_8(2)$ summand by summand, with the same signs: $\mathbf H = U$, and $E_8(-2)$ is the negative-definite $E_8$ with its form doubled, which is $E_8(2)$ for the $E_8$ of @def:enriques-lattice, @{term:def:definiteness/negative-definite} as that definition says and as [@AEGS25, §2.3] repeats, where the same @{term:def:lattice/lattice} is written $T_\En = (12,10,0)_2$.
$R_-$ is the set of $(-2)$ vectors of $\ten$ and the class of vectors in @qst:coble_root_orbit_uniqueness is the same class on both sides.

(ii) @{term:def:group/initial-group}. Sterk's $\Gamma$ is the @{term:def:codomain-of-a-map/image} in $\Orth(L_-)$ of
$$
\theset{g\in\Orth(L) \st g\circ I = I\circ g,\quad g(e+f, e+f, 0) = (e+f, e+f, 0)},
$$
where $e+f\in L_+ = M(2)$ has square $4$ [@Ste91, §2, definition preceding Proposition 2.7], and [@Ste91, Prop. 2.7, printed p. 6] characterises it as the set of isometries whose discriminant action @{term:def:group-orbit/preserves} the two summands $\tfrac12\mathbf H(2)/\mathbf H(2)$ and $\tfrac12 E_8(-2)/E_8(-2)$ of $L_-^*/L_-$.
Read on $\ten$ these are the definition of $\gent$ [@AEGS25, Def. 2.6, printed p. 587] and its description by the summands $A_{U(2)}$ and $A_{E_8(2)}$ of $A_{\ten}$, which is @prop:sterk-group-identification(1), (2).
The @{term:def:index} of $\Gamma$ in $\Orth(\ten)$ is $2^7\cdot17\cdot31=67\,456$ [@Ste91, Remark 2.12, printed p. 8] (@prop:gamma-en-two-index).

**(iii) The class of vectors.** A $(-2)$ vector is @{term:def:saturation/primitive}: if $\alpha = k\beta$ with $\abs{k}\geq 2$, then $\alpha^2 = k^2\beta^2$ is divisible by $4$, the @{term:def:lattice/lattice} being @{term:def:even-bilinear-form/even}.
Hence the set in (2) is a subset of $R_-$ that contains $\delta$ (@lem:coble-heegner-vector) and is $\gent$-invariant, since an isometry carries $\alpha^{\perp\ten}$ to an isometric @{term:def:lattice/lattice}; so it equals $R_-$ as soon as $R_-$ is one @{term:def:group-orbit/orbit}, and (2) follows from (1).

**Integral discriminant-kernel transitivity.** Apply @thm:stable-roots-of-doubled-unimodular-summand to $L_-=U\perp E(2)$ with $E=U\perp E_8$ @{term:def:even-lattice/even} unimodular of @{term:def:signature} $(1,9)$. This gives $\delta^{\perp L_-}\cong I_{2,9}(2)$, and transitivity on the actual vectors of square $-2$ under $\ker\rho_{L_-}$. Since $\gent$ is the discriminant preimage of the block @{term:def:group-orbit/stabilizer}, it contains this @{term:def:kernel-cokernel}. This proves (1) and hence (2). Sterk's conclusion thus follows also from Allcock's Lemma 1 (arXiv:math/9905166, manuscript p. 2) and Nikulin's Theorem 3.6.3 (printed pp. 144--145).
:::

::: {.remark #rmk:coble-root-orbit-uniqueness-conventions title="Lattice, group and period-domain conventions"}


The sign: the set is $\theset{x \st x^2 = -2}$ and not $\theset{x \st x^2 = 2}$, on $L_- = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)$, which is $\ten$ with the signs of @def:enriques-lattice and of [@AEGS25, §2.3].
The @{term:def:group/group}: Sterk's $\Gamma$ is $\gent$, of @{term:def:index} $67\,456$ in $\Orth(\ten)$.
The vectors: they are vectors of the @{term:def:lattice/lattice} and not lines, and not classes modulo $\ten$, so (1) is the statement @thm:coble-heegner-line-unique gives only after projectivising.

Sterk's $\Omega_-$ is the union of the two components of the @{term:def:hsd-period-domain/period-domain}, and $\Gamma$ contains the isometry $-\id_{\mathbf H}\oplus\id$ interchanging them [@Ste91, Rem. 2.9, printed pp. 7--8], whereas $\bD(\ten)$ is one component (AEGS 2025, Def. 2.5).
That element is $\sigma_U = -\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}$, which acts trivially on $A_{\ten}$ because $U$ is unimodular, so it lies in $\ker\rho\subseteq\gent$ (@prop:sterk-group-identification(2)) and the two descriptions of the @{term:def:group/group} agree on it.
The @{term:def:group-orbit/orbit} statement is about the action on the @{term:def:lattice/lattice}, so it is unaffected by which of the two quotients of the @{term:def:hsd-period-domain/period-domain} one forms.
:::
