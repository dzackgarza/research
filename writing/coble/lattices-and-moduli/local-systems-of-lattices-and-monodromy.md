# Local systems of lattices and monodromy {#sec-local-systems-of-lattices}

Let $B$ be an arcwise connected, locally simply connected space. We study the monodromy of a @{term:def:local-system-of-lattices} on $B$.

## Local systems on a free quotient {#sec-local-systems-of-a-free-quotient}

In this section $U$ is a connected and locally simply connected topological space, the standing hypothesis on $B$ of this chapter, hence locally @{term:def:path-connectedness/path-connected} and semilocally $1$-connected; $G$ is a discrete @{term:def:group/group} acting freely and properly discontinuously on $U$, by which we mean that every point of $U$ has a neighbourhood whose translates are pairwise disjoint; $X\definedas U/G$; and $\pi\colon U\to X$ is the quotient map.
Then $\pi$ is a covering map with @{term:def:fiber-over-point/fibre} $G$: for such a neighbourhood $W$ of $u$ the restriction of $\pi$ to $W$ is @{term:def:injective-map/injective} with open @{term:def:codomain-of-a-map/image}, and $\pi^{-1}\pi(W)$ is the disjoint union of the translates of $W$.
$X$ is @{term:def:path-connectedness/path-connected}, being the @{term:def:codomain-of-a-map/image} of the @{term:def:path-connectedness/path-connected} space $U$, and an automorphism of the covering $\pi$ carries $u'\in U$ to $g(u')u'$ for a unique $g(u')\in G$, the function $u'\mapsto g(u')$ being locally constant, hence constant as $U$ is connected; so the @{term:def:endomorphism-monoid/automorphism-group} of $\pi$ is $G$ acting on $U$.
Local systems of @{term:def:lattice/lattices} on $X$, their transport and their @{term:def:transport-and-monodromy/monodromy-representation} are those of @def:local-system-of-lattices, @def:transport-and-monodromy and @prop:local-system-of-lattices-monodromy, and the @{term:def:transport-and-monodromy/monodromy-group} of one is the @{term:def:codomain-of-a-map/image} of its @{term:def:transport-and-monodromy/monodromy-representation}, the reading of @def:gamma-co-groups(1).

::: {.lemma #lem:monodromy-of-a-descended-local-system title="The monodromy of a local system on a free quotient that descends the constant system on $U$"}

Fix $u\in U$, put $x\definedas\pi(u)$, and let $\pi_*\colon\pi_1(U,u)\to\pi_1(X,x)$ be the map induced by the covering.

1. Let $\psi$ send a @{term:def:based-loop} $\gamma$ at $x$ to the unique $g\in G$ for which the lift $s$ of $\gamma$ with $s(0)=u$ has $s(1)=gu$; the lift exists and is unique (Noohi, Definition 18.13 and Lemma 18.12), and freeness makes $g$ unique.
   For the product convention of @def:transport-and-monodromy, in which $\gamma\delta$ is $\delta$ followed by $\gamma$, the lift of $\gamma\delta$ from $u$ is the lift of $\delta$ followed by the translate by $\psi(\delta)$ of the lift of $\gamma$, so
$$\psi(\gamma\delta)=\psi(\delta)\psi(\gamma).$$
   Thus $\psi$ is an anti-homomorphism and $\psi^{-1}\colon\gamma\mapsto\psi(\gamma)^{-1}$ is a homomorphism; it is onto, because $U$ is @{term:def:path-connectedness/path-connected}, and its @{term:def:kernel-cokernel} is $\pi_*\pi_1(U,u)$, because $\psi(\gamma)=1$ exactly when $\gamma$ lifts to a @{term:def:based-loop} at $u$ (Noohi, Lemma 18.14, (ii) $\Leftrightarrow$ (iii)), so that with $\pi_*$ @{term:def:injective-map/injective} (Noohi, Proposition 18.15)
$$1\longrightarrow\pi_1(U,u)\longrightarrow\pi_1(X,x)\longrightarrow G\longrightarrow1$$
   is @{term:def:exact-pair/exact}.

2. Let $\bL$ be a @{term:def:local-system-of-lattices} on $X$ with @{term:def:stalk/stalk} $\Lambda\definedas\bL_x$, @{term:def:transport-and-monodromy/monodromy-representation} $\rho\colon\pi_1(X,x)\to\Orth(\Lambda)$ (@def:transport-and-monodromy), and @{term:def:pullback-of-local-system/pullback} $\pi^{-1}\bL$ to $U$.
   Then $\pi^{-1}\bL$ is constant if and only if $\rho$ kills $\pi_*\pi_1(U,u)$.
   If $\tau\colon\underline\Lambda_U\iso\pi^{-1}\bL$ is a trivialisation with $\tau_u=\id_\Lambda$, then every @{term:def:based-loop} $\gamma$ at $x$ and every lift $s$ of $\gamma$ with $s(0)=u$ satisfy
$$\rho(\gamma)=\tau_{s(1)}\tau_u^{-1},$$
   and the @{term:def:transport-and-monodromy/monodromy-group} of $\bL$ is
$$\rho(\pi_1(X,x))=\theset{\tau_{gu}\tau_u^{-1}\st g\in G}.$$

3. Suppose that the set of (2) is $\varphi(G)$ for a homomorphism $\varphi\colon G\to\Orth(\Lambda)$; for the descent of the constant system $\underline\Lambda_U$ with the equivariant structure $g\cdot(u,\lambda)\definedas(gu,\varphi(g)\lambda)$, trivialised at $w\in U$ by $\tau_w(\lambda)\definedas[w,\lambda]$ and normalised at $u$ by $\tau_u=\id_\Lambda$, the identifications are $\tau_{gu}\tau_u^{-1}=\varphi(g)^{-1}$, so that $\rho(\gamma)=\varphi(\psi(\gamma))^{-1}=\varphi(\psi^{-1}(\gamma))$ for the transport of @def:transport-and-monodromy and the @{term:def:transport-and-monodromy/monodromy-group} is $\varphi(G)=\theset{\varphi(g)^{-1}\st g\in G}$.
   Then the @{term:def:transport-and-monodromy/monodromy-group} of $\bL$ is $\varphi(G)\cong G/\ker\varphi$, and it is $G$ itself, as a subgroup of $\Orth(\Lambda)$, exactly when $\ker\varphi=1$ — in particular for a subgroup $G\iscontainedin\Orth(\Lambda)$ and its defining action $g\cdot(u,\lambda)=(gu,g\lambda)$.
:::

::: {.proof proves="lem:monodromy-of-a-descended-local-system"}

For (1), let $\gamma$ be a @{term:def:based-loop} at $x$ and let $s$ be its lift with $s(0)=u$ (Noohi, Definition 18.13 for existence, Lemma 18.12 for uniqueness), so that $\psi(\gamma)=g$ means $s(1)=gu$; freeness makes $g$ unique and Lemma 18.12 makes $\psi(\gamma)$ depend only on the class of $\gamma$.
Let $\delta$ be another @{term:def:based-loop} at $x$, with lift $s'$ from $u$ ending at $h u$, $h=\psi(\delta)$; the lift of the composite $\gamma\delta$ from $u$ is $s'$ followed by the translate by $h$ of $s$, which ends at $h g u$. Hence $\psi(\gamma\delta)=hg=\psi(\delta)\psi(\gamma)$, and $\psi^{-1}$, the map $\gamma\mapsto\psi(\gamma)^{-1}$, is a homomorphism.
It is onto: $u$ and $gu$ are joined by a @{term:def:path-connectedness} of $U$, whose @{term:def:codomain-of-a-map/image} is a @{term:def:based-loop} at $x$ lifted by that @{term:def:path-connectedness}.
Its @{term:def:kernel-cokernel} is $\pi_*\pi_1(U,u)$: $\psi(\gamma)=1$ exactly when the lift of $\gamma$ from $u$ is a @{term:def:based-loop} at $u$, which by Noohi's Lemma 18.14 ((ii) $\Leftrightarrow$ (iii)) is exactly $\gamma\in\pi_*\pi_1(U,u)$; injectivity of $\pi_*$ is Noohi's Proposition 18.15.

For (2), the transport of $\pi^{-1}\bL$ along a @{term:def:path-connectedness} $s$ of $U$ is the transport of $\bL$ along $\pi\circ s$, by @def:transport-and-monodromy, since $(\pi\circ s)^{-1}\bL=s^{-1}\pi^{-1}\bL$; so $\rho\circ\pi_*$ is the @{term:def:transport-and-monodromy/monodromy-representation} of $\pi^{-1}\bL$.
If $\pi^{-1}\bL$ is constant, its transport along every @{term:def:based-loop} of $U$ is the identity and $\rho$ kills $\pi_*\pi_1(U,u)$; conversely, if $\rho$ kills $\pi_*\pi_1(U,u)$, then $\pi^{-1}\bL$ has trivial monodromy and is constant by [@Voi07, Corollary 3.10 and Remark 3.11] — the hypotheses there, $U$ arcwise connected and locally simply connected, are those of this section — and [@Voi07, Remark 3.12] supplies the case of local systems of $\ZZ$-modules.
Along the lift $s$ the sheaf $\pi^{-1}\bL$ is the constant sheaf $\underline\Lambda_{[0,1]}$ in the trivialisation $\tau$, whose transport is the identity, so the transport along $\gamma$, referred to the two ends through $\tau_{s(0)}=\id_\Lambda$ and $\tau_{s(1)}$, is $\tau_{s(1)}\tau_u^{-1}$.
Every $w\in U$ with $\pi(w)=x$ is the endpoint of a @{term:def:path-connectedness} $s$ from $u$, whose @{term:def:codomain-of-a-map/image} is a @{term:def:based-loop} at $x$, so every $\tau_w\tau_u^{-1}$ occurs as a value of $\rho$, and the points over $x$ are the points $gu$; this gives the displayed description of the @{term:def:transport-and-monodromy/monodromy-group}.

For (3), let the trivialisation of $\pi^{-1}\bL$ be $\tau_w(\lambda)=[w,\lambda]$ for $w\in U$ and $\lambda\in\Lambda$, normalised at $u$ by $\tau_u=\id_\Lambda$. Then
$$\tau_u^{-1}\tau_{gu}(\lambda)=\tau_u^{-1}[gu,\lambda]=\tau_u^{-1}[u,\varphi(g)^{-1}\lambda]=\varphi(g)^{-1}\lambda,$$
because $g\cdot(u,\varphi(g)^{-1}\lambda)=(gu,\lambda)$, so $\tau_{gu}\tau_u^{-1}=\varphi(g)^{-1}$; by (2) the transport is therefore
$$\rho(\gamma)=\tau_{s(1)}\tau_u^{-1}=\varphi(\psi(\gamma))^{-1}=\varphi(\psi^{-1}(\gamma)),$$
a homomorphism because $\psi^{-1}$ is one. Hence the set of (2) is $\varphi(G)=\theset{\varphi(g)^{-1}\st g\in G}$, as this clause assumes, and the @{term:def:transport-and-monodromy/monodromy-group} is $\varphi(G)\cong G/\ker\varphi$ by the first @{term:def:isomorphism-of-objects/isomorphism} theorem for $\varphi$; $\varphi$ has trivial @{term:def:kernel-cokernel} exactly when it is the inclusion of a subgroup $G\subseteq\Orth(\Lambda)$ in its defining action.
:::

::: {.corollary #cor:monodromy-of-the-descended-local-system title="The descended local system $(U\times\Lambda)/G$ on a free quotient has monodromy group $G$"}

Let $G\iscontainedin\Orth(\Lambda)$ be a subgroup acting freely and properly discontinuously on $U$, let $\bL$ be the descent to $X=U/G$ of the constant system $\underline\Lambda_U$ with the equivariant structure $g\cdot(u,\lambda)\definedas(gu,g\lambda)$, and let $\rho$ be its @{term:def:transport-and-monodromy/monodromy-representation}.
Then $\rho(\pi_1(X,x))=G$.
:::

::: {.proof proves="cor:monodromy-of-the-descended-local-system"}

This is @lem:monodromy-of-a-descended-local-system(3) with $\varphi$ the inclusion $G\iscontainedin\Orth(\Lambda)$, whose @{term:def:kernel-cokernel} is trivial.
:::

::: {.remark #rmk:descent-datum-of-a-quotient-stack title="The constant system on $U$ alone does not determine the monodromy group"}

The phrase "the local system on $X$ that descends the constant system on $U$" names a local system only together with its equivariant structure, and by @lem:monodromy-of-a-descended-local-system(3) its @{term:def:transport-and-monodromy/monodromy-group} is $G$ only when that structure is @{term:def:permutation-representation/faithful}.
Take $U=\CC$, let $G=\ZZ$ act by translations, and take the trivial equivariant structure $g\cdot(u,\lambda)=(gu,\lambda)$ on $\underline\Lambda_U$.
Then $X$ is the space $\CC/\ZZ$; the descended system is the constant local system on it, and its @{term:def:transport-and-monodromy/monodromy-group} is trivial rather than $\ZZ$, which is @lem:monodromy-of-a-descended-local-system(3) with $\varphi$ the trivial homomorphism.

:::

::: {.remark #rmk:monodromy-of-the-coble-lattice title="Application to the universal Coble local system"}
The free-quotient corollary does not apply to the @{term:def:coble-moduli-functor} $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor. The @{term:def:endomorphism-monoid/involution} moduli has a fine space of full K3 markings with its Kähler chambers, by [@AEH24, Definition 2.2 and Lemma 2.8]; its quotient by changes of marking is @thm:coble-chamber-stack-presentations. By @thm:coble-vhs-marking-cover the universal integral anti-invariant local system on this cover stack is the @{term:def:pullback-of-local-system/pullback} of the tautological one on the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient stack, and its monodromy-kernel covering is the quotient of the full marked space by the @{term:def:kernel-cokernel} of restriction to $T_\Co$. It retains nontrivial fundamental @{term:def:group/group}. The marked-path theorem @thm:gamma-co-is-the-stack-monodromy yields $\Gamma_\Co=\Orth^+(T_\Co)$ and the polarized @{term:def:codomain-of-a-map/image} $R_{\gent}\cap\Orth^+(T_\Co)$ for the universal cover families of @def:gamma-co-groups(1) and @def:gamma-co-groups(5), without equating the moduli and @{term:def:period-map/period} stacks.
:::

## The sheaves of orientation classes {#sec-orientation-sheaf}

In this section $(\bL,\beta)$ is a @{term:def:local-system-of-lattices} on $B$ whose @{term:def:stalk/stalks} are @{term:def:form-axioms/symmetric} and @{term:def:polarization/nondegenerate}.

::: {.definition #def:orientation-sheaf title="Sheaves of orientation classes of a local system of lattices" defines="$\operatorname{Or}^+_b$; sheaf of orientation classes of maximal positive-definite subspaces; or-plus-b-l|$\operatorname{Or}^+_{\bL}$; or-b-l|$\operatorname{Or}^-_{\bL}$"}

For $b\in B$, let $\operatorname{Or}^+_b$ be the two-element set of @{term:def:orientation-classes/positive-orientation-classes} of $\bL_b\tensor\RR$ (@def:orientation-classes).
By @prop:local-system-of-lattices-monodromy, the transport along a @{term:def:path-connectedness} $\gamma$ induces a bijection $\gamma^*\colon\operatorname{Or}^+_{\gamma(0)}\to\operatorname{Or}^+_{\gamma(1)}$.
The @{term:def:orientation-sheaf/sheaf-of-orientation-classes-of-maximal-positive-definite-subspaces} $\operatorname{Or}^+_{\bL}$ is the sheaf of sets on $B$ with
$$
\Gamma\qty{O,\operatorname{Or}^+_{\bL}}
\definedas
\theset{(o_b)_{b\in O}\st o_b\in\operatorname{Or}^+_b,\ \gamma^*o_{\gamma(0)}=o_{\gamma(1)}\text{ for every path }\gamma\text{ in }O}.
$$
The sheaf $\operatorname{Or}^-_{\bL}$ of @{term:def:free-module-orientation/orientation} classes of @{term:def:maximal-positive-definite-subspace/maximal} negative-definite subspaces (@def:negative-index) is $\operatorname{Or}^+$ of $(\bL,-\beta)$.
:::

::: {.proposition #prop:orientation-sheaf-section title="Monodromy lies in $\Orth^+$ exactly when $\operatorname{Or}^+_{\bL}$ has a global section"}

The following are equivalent.

1. $\rho\qty{\pi_1(B,s)}\iscontainedin\Orth^+(\bL_s)$.
2. The sheaf $\operatorname{Or}^+_{\bL}$ has a global section.

When they hold, $\operatorname{Or}^+_{\bL}$ has exactly two global sections.
The same statements hold for $\Orth^+(\bL_s(-1))$ and $\operatorname{Or}^-_{\bL}$.
:::

::: {.proof proves="prop:orientation-sheaf-section"}

Since $B$ is arcwise connected, a global section $(o_b)$ is determined by $o_s$, through $o_b=\gamma^*o_s$ for any @{term:def:path-connectedness} $\gamma$ from $s$ to $b$.
A class $o_s\in\operatorname{Or}^+_s$ extends to a global section exactly when $\gamma^*o_s$ depends only on the endpoint of $\gamma$, that is, when every @{term:def:based-loop} $\gamma$ at $s$ has $\gamma^*o_s=o_s$.
The transport along a @{term:def:based-loop} of class $\gamma$ is $\rho(\gamma)\in\Orth(\bL_s)$, and it fixes $o_s$ exactly when $\rho(\gamma)\in\Orth^+(\bL_s)$, by @prop:spinor-norm-orientation-classes (4).
The condition does not depend on which of the two classes $o_s$ is chosen.
The sheaf $\operatorname{Or}^-_{\bL}$ is $\operatorname{Or}^+$ of $(\bL,-\beta)$, whose @{term:def:stalk/stalk} at $s$ is the @{term:def:form-twist} $\bL_s(-1)$ of @def:form-twist.
:::

::: {.example #ex:monodromy-outside-orth-plus title="A local system of lattices with no global orientation class"}

Let $B=\CC^\times$, let $c\in\pi_1(B,1)\cong\ZZ$ be the class of the @{term:def:based-loop} $\theta\mapsto e^{2\pi i\theta}$, which generates this @{term:def:group/group}, and let $U$ be the @{term:def:hyperbolic-plane}.
By @prop:local-system-of-lattices-monodromy (3) there is a @{term:def:local-system-of-lattices} $(\bL,\beta)$ on $B$ with @{term:def:stalk/stalk} $U$ and $\rho(c)=-\id_U$.
Both $U$ and $U(-1)$ have @{term:def:signature} $(1,1)$, so $-\id_U$ lies in neither $\Orth^+(U)$ nor $\Orth^+(U(-1))$ by @lem:minus-identity-spinor-norm.
Neither $\operatorname{Or}^+_{\bL}$ nor $\operatorname{Or}^-_{\bL}$ has a global section (@prop:orientation-sheaf-section).
:::

## Period domains and their components {#sec-period-domain-components}

Fix $k$, a $\ZZ$-lattice $(L,Q)$ as in @def:polarized-integral-vhs, and @{term:def:polarized-integral-vhs/hodge-numbers} $h^{p,q}$.
The @{term:def:hsd-period-domain/period-domain} $D$ is the set of Hodge structures of weight $k$ on $L$ polarized by $Q$ with these @{term:def:polarized-integral-vhs/hodge-numbers}.
Put
$$
G_\RR\definedas\Aut(L_\RR,Q),
\qquad
G_\ZZ\definedas\Aut(L,Q)\iscontainedin G_\RR,
$$
and for $F\in D$ let $V_F\iscontainedin G_\RR$ be the @{term:def:group-orbit/stabilizer} of $F$ for the action $g\cdot F^\bullet\definedas g_\CC F^\bullet$.

::: {.theorem #thm:period-domain-homogeneous title="The period domain is a homogeneous complex manifold"}

1. The set $D$ is a complex manifold, and $G_\RR$ acts transitively on it [@Sch73, §3].
2. For every $F\in D$ the @{term:def:group/group} $V_F$ is compact, and $G_\ZZ$ is a discrete subgroup of $G_\RR$ [@Sch73, §3, (3.7), (3.8)].
3. Every $g\in V_F$ @{term:def:group-orbit/preserves} each subspace $H^{p,q}_F=F^p\cap\overline{F^q}$ of $L_\CC$.
:::

::: {.proof proves="thm:period-domain-homogeneous"}

Statements (1) and (2) are cited.
For (3), $g_\CC$ @{term:def:commutative-diagram/commutes} with complex conjugation and $g_\CC F^p=F^p$ for all $p$, so $g_\CC\overline{F^q}=\overline{F^q}$.
:::

::: {.theorem #thm:period-domain-component-stabilizer title="The stabilizer of a component of an even-weight period domain"}

Let $k=2m$, let $\epsilon=(-1)^{m+1}$, and let $D^+$ be a connected component of $D$.

1. If $h^{m,m}>0$, then
$$
\Stab_{G_\RR}(D^+)=\Theta_\RR(L_\RR,\epsilon Q).
$$
2. If $h^{m,m}=0$, then
$$
\Stab_{G_\RR}(D^+)=G_\RR^\circ.
$$
:::

::: {.proof proves="thm:period-domain-component-stabilizer"}

By @prop:spinor-norm-orientation-classes (1) for $(L_\RR,\pm\epsilon Q)$, the @{term:def:group/group} $\Theta_\RR(L_\RR,\pm\epsilon Q)$ is the subgroup of $G_\RR$ of isometries that preserve the @{term:def:orientation-classes/positive-orientation-classes} of $(L_\RR,\pm\epsilon Q)$.
By @prop:spinor-norm-orientation-classes (2) and @lem:spinor-determinant-identity-component,
$$
\Theta_\RR(L_\RR,\epsilon Q)\cap\Theta_\RR(L_\RR,-\epsilon Q)=\SO(L_\RR)\cap\Theta_\RR(L_\RR,Q)=G_\RR^\circ.
$$ {#eq-identity-component-two-spinor-kernels}

The subspaces $F^p$ and $\overline{F^q}$ depend continuously on $F\in D$, and their intersection $H^{p,q}_F$ has constant dimension, so it depends continuously on $F$; so do $W^{\mathrm{odd}}_F$ and $W^{\mathrm{ev}}_F$.
By @lem:hodge-real-pieces (3), $W^{\mathrm{odd}}_F$ is isomorphic to the complex vector space $\bigoplus_{j\text{ odd}}H^{m+j,m-j}_F$; let $o^{\mathrm{odd}}_F$ be the resulting complex @{term:def:free-module-orientation/orientation}.
By @lem:hodge-real-pieces (2), the pair $\qty{W^{\mathrm{odd}}_F,o^{\mathrm{odd}}_F}$ is a point of the space $\widetilde\Gr^+(L_\RR,\epsilon Q)$ of @sec-orientation-classes, and
$$
\Psi\colon D\too\widetilde\Gr^+(L_\RR,\epsilon Q),
\qquad
F\longmapsto\qty{W^{\mathrm{odd}}_F,o^{\mathrm{odd}}_F}
$$
is continuous.
It is $G_\RR$-equivariant, because $g\in G_\RR$ maps $H^{p,q}_F$ complex-linearly onto $H^{p,q}_{gF}$.

Let $g\in\Stab_{G_\RR}(D^+)$.
The connected set $\Psi(D^+)$ lies in one @{term:def:orientation-classes/orientation} class, and $g$ maps $\Psi(D^+)$ to itself, so $g$ fixes that class, and $g\in\Theta_\RR(L_\RR,\epsilon Q)$.
If $h^{m,m}=0$, then $W^{\mathrm{ev}}_F=\bigoplus_{j>0\text{ even}}R_j$ carries a complex @{term:def:orientation-classes/orientation} in the same way, and the same argument for $(L_\RR,-\epsilon Q)$ gives $g\in\Theta_\RR(L_\RR,-\epsilon Q)$; by @eq-identity-component-two-spinor-kernels, $g\in G_\RR^\circ$.
This proves the inclusions $\iscontainedin$.

For the reverse inclusions, fix $F\in D^+$.
The connected @{term:def:group/group} $G_\RR^\circ$ maps $D^+$ to itself, and $V_F$ fixes the point $F$ and permutes the components of $D$, so
$$
G_\RR^\circ\cdot V_F\iscontainedin\Stab_{G_\RR}(D^+).
$$
This proves (2).
For (1), let $g\in\Theta_\RR(L_\RR,\epsilon Q)$.
If $g\in\Theta_\RR(L_\RR,-\epsilon Q)$, then $g\in G_\RR^\circ$ by @eq-identity-component-two-spinor-kernels.
Otherwise choose $0\neq w\in R_0$.
By @lem:hodge-real-pieces, $Q(w,w)$ has sign $-\epsilon$ and $w$ is @{term:def:orthogonal-complement/orthogonal} to $H^{p,q}_F$ for $(p,q)\neq(m,m)$.
The @{term:def:reflection-in-a-vector/reflection} $s_w$ therefore fixes those subspaces pointwise and @{term:def:group-orbit/preserves} $H^{m,m}_F$, so $s_w\in V_F$.
By @def:spinor-norm, the real spinor @{term:not:lattice-basic-invariants} (@def:spinor-norm) of $s_w$ is $[-\epsilon Q(w,w)/2]=+1$ for the form $\epsilon Q$ and $[\epsilon Q(w,w)/2]=-1$ for the form $-\epsilon Q$.
Both $g$ and $s_w$ lie in $\Theta_\RR(L_\RR,\epsilon Q)$ and neither lies in $\Theta_\RR(L_\RR,-\epsilon Q)$, and the real spinor @{term:def:spinor-norm/norm} is a @{term:def:group/group} @{term:def:cells/morphism} for each form, so $gs_w$ lies in both $\Theta_\RR(L_\RR,\epsilon Q)$ and $\Theta_\RR(L_\RR,-\epsilon Q)$.
Hence $gs_w\in G_\RR^\circ$ by @eq-identity-component-two-spinor-kernels, and $g\in G_\RR^\circ\cdot V_F$.
:::

Let $(\bL,Q,F^\bullet)$ be a polarized integral variation of Hodge structure of weight $k$ on a connected complex manifold $B$, let $s\in B$, and let $D$ be the @{term:def:hsd-period-domain/period-domain} of $(\bL_s,Q_s)$ for the @{term:def:polarized-integral-vhs/hodge-numbers} of $F^\bullet_s$.
Let $\pi\colon\widetilde B\to B$ be the universal cover and choose $\tilde s\in\widetilde B$ over $s$.
The @{term:def:group/group} $\pi_1(B,s)$ acts on $\widetilde B$ by the deck transformations used in the proof of @prop:local-system-of-lattices-monodromy (3).

::: {.proposition #prop:lifted-period-map title="The lifted period map"}

1. The sheaf $\pi^{-1}\bL$ is constant, and the restriction $\Gamma\qty{\widetilde B,\pi^{-1}\bL}\to\bL_s$ to the @{term:def:stalk/stalk} at $\tilde s$ is an @{term:def:isomorphism-of-objects/isomorphism} (see [@Voi07, proof of Corollary 3.10]).
2. For $\tilde t\in\widetilde B$, let $\widetilde\Phi(\tilde t)$ be the @{term:def:codomain-of-a-map/image} of the filtration $F^\bullet_{\pi(\tilde t)}$ under the @{term:def:isomorphism-of-objects/isomorphism} $\bL_{\pi(\tilde t)}\iso\bL_s$ of (1). Then $\widetilde\Phi(\tilde t)\in D$ and $\widetilde\Phi(\tilde s)=F^\bullet_s$.
3. The map $\widetilde\Phi\colon\widetilde B\to D$ satisfies
$$
\widetilde\Phi(\gamma\tilde t)=\rho(\gamma)\,\widetilde\Phi(\tilde t)
\qquad\text{for }\tilde t\in\widetilde B,\ \gamma\in\pi_1(B,s)
$$ {#eq-period-map-equivariance}
[@Sch73, (3.24)].
4. The map $\widetilde\Phi$ is holomorphic [@Sch73, Theorem 3.27].
:::

::: {.proof proves="prop:lifted-period-map"}

Statements (1), (3) and (4) are cited.
For (2), the @{term:def:isomorphism-of-objects/isomorphism} of (1) is an isometry for $Q$, because $Q$ is a @{term:def:cells/morphism} of sheaves, so it carries a Hodge structure (@def:polarized-integral-vhs) polarized by $Q_{\pi(\tilde t)}$ to one polarized by $Q_s$.
The @{term:def:polarized-integral-vhs/hodge-numbers} of $F^\bullet_b$ are the @{term:def:finite-locally-free-module/ranks} of the bundles $F^p$ and their conjugates, which are constant on the connected manifold $B$.
:::

::: {.corollary #cor:vhs-monodromy-stabilizes-component title="Monodromy stabilizes the component of the period domain"}

Put $L\definedas\bL_s$, and let $D^+$ be the connected component of $D$ that contains $F^\bullet_s$.
Then
$$
\rho\qty{\pi_1(B,s)}\iscontainedin\Stab_{G_\ZZ}(D^+).
$$
The subgroup $\Stab_{G_\ZZ}(D^+)$ of $G_\ZZ$ is the following, with $\epsilon=(-1)^{m+1}$ and $L(\epsilon)$ the @{term:def:form-twist} of @def:form-twist.

| weight | @{term:def:polarized-integral-vhs/hodge-numbers} | $\Stab_{G_\ZZ}(D^+)$ |
| --- | --- | --- |
| $k=2m$ | $h^{m,m}>0$ | $\Orth^+(L(\epsilon))$: $\Orth^+(L)$ for $m$ [odd]{.other-sense}, $\Orth^+(L(-1))$ for $m$ [even]{.other-sense} |
| $k=2m$ | $h^{m,m}=0$ | $\SO^+(L)$ |
| $k$ [odd]{.other-sense} | any | $\Sp(L)$ |

For $k$ [odd]{.other-sense} the [domain]{.other-sense} $D$ is connected, so $D^+=D$.
:::

::: {.proof proves="cor:vhs-monodromy-stabilizes-component"}

The @{term:def:codomain-of-a-map/image} $\widetilde\Phi(\widetilde B)$ is connected and contains $F^\bullet_s$, so it lies in $D^+$.
For $\gamma\in\pi_1(B,s)$, @eq-period-map-equivariance shows that $\rho(\gamma)$ maps a point of $D^+$ to a point of $D^+$.
The homeomorphism $\rho(\gamma)$ of $D$ permutes the components, so $\rho(\gamma)D^+=D^+$.
For $k$ [even]{.other-sense}, the table is @thm:period-domain-component-stabilizer intersected with $G_\ZZ$.
If $h^{m,m}>0$, then $G_\ZZ=\Orth(L(\epsilon))$ and $G_\ZZ\cap\Theta_\RR(L_\RR,\epsilon Q)=\Orth^+(L(\epsilon))$ by @def:lattice-spinor-kernels.
If $h^{m,m}=0$, then $G_\RR^\circ=\SO(L_\RR)\cap\Theta_\RR(L_\RR,Q)$ by @lem:spinor-determinant-identity-component, so $G_\ZZ\cap G_\RR^\circ=\SO^+(L)$ by @def:lattice-spinor-kernels and @conv:spinor-positive-subgroup.
For $k$ [odd]{.other-sense}, the form $Q$ is @{term:def:alternating-form/alternating} and $G_\RR=\Sp(L_\RR)$ is the @{term:def:group/group} of real points of a simply connected semisimple algebraic @{term:def:group-object/group} (see [@Mil17, Example 23.61]), so it is connected [@Mil17, Theorem 25.54].
It acts transitively on $D$, so $D$ is connected, and $\Stab_{G_\ZZ}(D)=G_\ZZ=\Sp(L)$.
:::

::: {.lemma #lem:weight-two-positive-subspace title="The subspace $W^{\mathrm{odd}}_F$ in weight $2$"}

Let $k=2$ and $F\in D$.
Then $\epsilon=+1$, and
$$
W^{\mathrm{odd}}_F
=\qty{H^{2,0}_F\oplus H^{0,2}_F}\cap L_\RR
=\theset{v+\bar v\st v\in H^{2,0}_F}
$$
is a subspace of $L_\RR$ of real dimension $2h^{2,0}$ on which $Q$ is @{term:def:definiteness/positive-definite}.
:::

::: {.proof proves="lem:weight-two-positive-subspace"}

Here $m=1$, so $\epsilon=(-1)^{m+1}=+1$, and $R_j=0$ for $j\ge2$, so $W^{\mathrm{odd}}_F=R_1$.
By @lem:hodge-real-pieces (3) and its proof, $v\mapsto v+\bar v$ is an @{term:def:isomorphism-of-objects/isomorphism} of real vector spaces $H^{2,0}_F\to R_1$, and $H^{2,0}_F$ has real dimension $2h^{2,0}$.
By @lem:hodge-real-pieces (1), $(-1)^{m+1}Q=Q$ is @{term:def:definiteness/positive-definite} on $R_1$.
:::

::: {.example #ex:weight-zero-vhs title="A weight-zero variation with monodromy outside $\Orth^+(L)$"}

Let $B=\CC^\times$ and $c\in\pi_1(B,1)$ be as in @ex:monodromy-outside-orth-plus, and let $(\bL,Q)$ be the @{term:def:local-system-of-lattices} on $B$ with @{term:def:stalk/stalk} $(\ZZ,xy)$ and $\rho(c)=-1$ (@prop:local-system-of-lattices-monodromy).
With $F^0=\bL\tensor\OO_B$ and $F^1=0$, the triple $(\bL,Q,F^\bullet)$ is a polarized integral variation of Hodge structure of weight $0$ with $h^{0,0}=1$.
Here $m=0$ and $\epsilon=-1$.
Put $L\definedas(\ZZ,xy)$.
The monodromy $-1$ is the @{term:def:reflection-in-a-vector/reflection} $s_1$ in the vector $1$ of square $1$, so its real spinor @{term:def:spinor-norm/norm} is $[-\tfrac12]=-1$ for $L$ and $[\tfrac12]=+1$ for $L(-1)$ (@def:spinor-norm).
The @{term:def:transport-and-monodromy/monodromy-group} therefore lies in $\Orth^+(L(\epsilon))=\Orth^+(L(-1))$, as @cor:vhs-monodromy-stabilizes-component requires, and not in $\Orth^+(L)$.
:::

## Cohomology of families {#sec-cohomology-of-families-monodromy}

Let $f\colon\mcx\to B$ be a proper holomorphic submersion of complex manifolds with $B$ connected and with @{term:def:fiber-over-point/fibres} $X_b$ of dimension $n$, and let $\omega\in H^2(\mcx,\ZZ)$ be a class whose restriction to every @{term:def:fiber-over-point/fibre} is a Kähler class.
For $0\le k\le2n$ put
$$
\bV^k\definedas R^kf_*\underline{\ZZ}_{\mcx}/\text{torsion},
$$
and let $L_\omega\colon\bV^k\to\bV^{k+2}$ be the cup product with $\omega$.
For $k\le n$ put
$$
\bV^k_{\mathrm{prim}}\definedas\ker\qty{L_\omega^{n-k+1}\colon\bV^k\too\bV^{2n-k+2}}
$$
and
$$
Q(\alpha,\beta)\definedas\int_{X_b}\omega^{n-k}\cupprod\alpha\cupprod\beta
\qquad\text{for }\alpha,\beta\in\bV^k_b.
$$

::: {.proposition #prop:primitive-cohomology-vhs title="Primitive cohomology of a polarized family"}

1. $(\bV^k,Q)$ is a @{term:def:local-system-of-lattices} on $B$, and $L_\omega$ is a @{term:def:cells/morphism} of local systems.
2. $\qty{\bV^k_{\mathrm{prim}},Q}$ with the Hodge filtration of the @{term:def:fiber-over-point/fibres} is a polarized integral variation of Hodge structure (@def:polarized-integral-vhs) of weight $k$.
:::

::: {.proof proves="prop:primitive-cohomology-vhs"}

The local system $R^kf_*\underline\ZZ$ carries the cup product, and the @{term:def:transport-and-monodromy/monodromy-representation} is compatible with it [@Voi07, §3.1.2]; the class $\omega|_{X_b}$ is locally constant, so $L_\omega$ and $Q$ are compatible with the local identifications of the @{term:def:stalk/stalks} (see [@Voi07a, §10.1.3]).
This proves (1).

For (2), put $\mathcal H^j\definedas\bV^j\tensor_\ZZ\OO_B$, with its @{term:def:calculus-flat} $\nabla$.
The Hodge filtrations of the @{term:def:fiber-over-point/fibres} form a filtration of $\mathcal H^j$ by holomorphic subbundles $F^p\mathcal H^j$ with $\nabla F^p\mathcal H^j\iscontainedin F^{p-1}\mathcal H^j\tensor\Omega_B$ [@Voi07a, Theorem 10.3].
The operator $L_\omega^{n-k+1}$ is a @{term:def:flat-morphism} $\mathcal H^k\to\mathcal H^{2n-k+2}$ that maps $F^p\mathcal H^k$ to $F^{p+n-k+1}\mathcal H^{2n-k+2}$, because $\omega|_{X_b}$ has type $(1,1)$.
On each @{term:def:base-scheme/fibre} the Lefschetz decomposition is a decomposition of Hodge structures [@Voi07a, §6.2.3, §7.1.2], so the @{term:def:kernel-cokernel} of $L_\omega^{n-k+1}$ on $F^pH^k(X_b,\CC)$ is $F^p\cap H^k(X_b,\CC)_{\mathrm{prim}}$, and its dimension is a sum of @{term:def:saturation/primitive} @{term:def:polarized-integral-vhs/hodge-numbers}.
The @{term:def:polarized-integral-vhs/hodge-numbers} of the @{term:def:fiber-over-point/fibres} are locally constant [@Voi07a, Proposition 9.20], and so are the @{term:def:saturation/primitive} @{term:def:polarized-integral-vhs/hodge-numbers}, which are differences of @{term:def:polarized-integral-vhs/hodge-numbers} by the Lefschetz decomposition.
A @{term:def:cells/morphism} of holomorphic vector bundles of constant @{term:def:finite-locally-free-module/rank} has a holomorphic subbundle as @{term:def:kernel-cokernel}, so
$$
F^p\mathcal H^k_{\mathrm{prim}}\definedas F^p\mathcal H^k\cap\qty{\bV^k_{\mathrm{prim}}\tensor_\ZZ\OO_B}
$$
is a holomorphic subbundle of $\bV^k_{\mathrm{prim}}\tensor_\ZZ\OO_B$.
The @{term:def:calculus-connection} $\nabla$ @{term:def:group-orbit/preserves} the @{term:def:calculus-horizontal-section/flat} subbundle $\bV^k_{\mathrm{prim}}\tensor_\ZZ\OO_B$, so condition (2) of @def:polarized-integral-vhs for $F^\bullet\mathcal H^k_{\mathrm{prim}}$ follows from the inclusion $\nabla F^p\mathcal H^k\iscontainedin F^{p-1}\mathcal H^k\tensor\Omega_B$.
Condition (1) is the pair of Hodge--Riemann bilinear relations for the @{term:def:primitive-cohomology} of each @{term:def:fiber-over-point/fibre} (see [@Voi07a, Theorem 6.32, §7.1.2]).
:::

::: {.corollary #cor:middle-cohomology-monodromy title="Monodromy of even-dimensional middle cohomology"}

Let $n=2m$, so that $Q$ is the intersection form on $\bV^n$, and let $\rho$ be the @{term:def:transport-and-monodromy/monodromy-representation} of $\bV^n$ at $s\in B$.

1. The restriction of $\rho$ to $\bV^n_{\mathrm{prim},s}$ takes values in $\Orth^+\qty{\bV^n_{\mathrm{prim},s}(\epsilon)}$ with $\epsilon=(-1)^{m+1}$, and in $\SO^+\qty{\bV^n_{\mathrm{prim},s}}$ if the Hodge number $h^{m,m}$ of $\bV^n_{\mathrm{prim}}$ is zero.
2. If $n=2$, then $\rho$ takes values in $\Orth^+\qty{H^2(X_s,\ZZ)/\text{torsion}}$.
:::

::: {.proof proves="cor:middle-cohomology-monodromy"}

Statement (1) is @cor:vhs-monodromy-stabilizes-component for the variation of @prop:primitive-cohomology-vhs.

For (2), put $\kappa\definedas\omega|_{X_s}$.
Then $Q(\kappa,\kappa)=\int_{X_s}\omega^2>0$, the class $\kappa$ is fixed by $\rho$, and $\bV^2_{\mathrm{prim},s}=\kappa^\perp$.
Each $\rho(\gamma)$ is therefore $\id_{\RR\kappa}\oplus g$ on $\RR\kappa\perp\qty{\kappa^\perp}_\RR$, with $g$ the monodromy of the @{term:def:primitive-cohomology/primitive} part.
By (1) with $m=1$ and $\epsilon=+1$, the real spinor @{term:not:lattice-basic-invariants} (@def:spinor-norm) of $g$ is $+1$, and so is that of $\id_{\RR\kappa}$.
By @prop:spinor-norm-orientation-classes (3), the real spinor @{term:def:spinor-norm/norm} of $\rho(\gamma)$ is $+1$, so $\rho(\gamma)\in\Orth^+\qty{H^2(X_s,\ZZ)/\text{torsion}}$ by @def:lattice-spinor-kernels.
:::

::: {.example #ex:picard-lefschetz-orientation title="Picard--Lefschetz reflections"}

Let $f\colon X\to\Delta$ be a Lefschetz degeneration with $X$ smooth of dimension $2m+1$, let $t\in\Delta^*$, and let $T$ be the monodromy of the class of the positively oriented @{term:def:based-loop}, which generates the @{term:def:group/group} $\pi_1(\Delta^*,t)$, on $H^{2m}(X_t,\ZZ)$ with its intersection form $\langle\ ,\ \rangle$.
Let $\delta$ be the class of a vanishing @{term:def:path-connectedness/sphere}.
The Picard--Lefschetz formula is
$$
T(\alpha)=\alpha+\epsilon_{2m+1}\langle\alpha,\delta\rangle\delta,
\qquad
\epsilon_{2m+1}=-(-1)^m,
\qquad
\langle\delta,\delta\rangle=2(-1)^m
$$
[@Voi07, Theorem 3.16, Remark 3.18, Remark 3.21]; here $\epsilon_{2m+1}$ is the sign of [@Voi07, Theorem 3.16] for the dimension $2m+1$ of $X$.
Hence $T$ is the @{term:def:reflection-in-a-vector/reflection} $s_\delta$.
Put $L\definedas H^{2m}(X_t,\ZZ)$ and $\epsilon\definedas(-1)^{m+1}$.
By @def:spinor-norm, the real spinor @{term:def:spinor-norm/norm} of $T$ is
$$
\qty[-\tfrac12\langle\delta,\delta\rangle]=\qty[(-1)^{m+1}]=\epsilon
$$
for $L$, and it is $\epsilon\cdot\epsilon=+1$ for $L(\epsilon)$ and $-1$ for $L(-\epsilon)$.
Thus $T\in\Orth^+(L(\epsilon))$ and $T\notin\Orth^+(L(-\epsilon))$.

A generic pencil of hyperplane sections of a smooth @{term:def:projective-variety} $Y\iscontainedin\PP^N$ of dimension $2m+1$ is a Lefschetz pencil [@Voi07, Corollary 2.10], and near each of its critical values it is a Lefschetz degeneration whose @{term:def:coble-marked-root/vanishing-class} is @{term:def:saturation/primitive} (see [@Voi07, Corollary 2.25, Lemma 2.26]).
Such a $T$ is therefore a monodromy operator of the variation $\bV^{2m}_{\mathrm{prim}}$ of @prop:primitive-cohomology-vhs over the set of [regular]{.other-sense} values of the pencil.
For $m$ [even]{.other-sense}, $\epsilon=-1$ and $T\notin\Orth^+(L)$, so the conclusion of @cor:middle-cohomology-monodromy (2) fails for $n=2m\ge4$ with $m$ [even]{.other-sense}.
:::

## Monodromy that fixes a primitive sublattice {#sec-monodromy-fixing-sublattice}

In this section $\Lambda$ is a @{term:def:polarization/nondegenerate} $\ZZ$-lattice with form $\beta$, also written $\beta$ on $\Lambda_\QQ$, and $\iota\colon S\injects\Lambda$ is a @{term:def:primitive-embedding/primitive-embedding} of a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}.
The @{term:def:lattice/lattice} $S$ is identified with $\iota(S)$, and
$$
T\definedas S^{\perp\Lambda}.
$$
The metric @{term:def:metric-dual/duals} $S^\#\iscontainedin S_\QQ$ and $T^\#\iscontainedin T_\QQ$ are those of @def:metric-dual, and $\rho_T\colon\Orth(T)\to\Orth(A_T)$ is the @{term:def:discriminant-rep/discriminant-representation} with @{term:def:kernel-cokernel} $\widetilde\Orth(T)$ (@def:discriminant-rep).

::: {.lemma #lem:components-in-a-primitive-splitting title="The components of an element of $\Lambda$ along $S$ and $T$"}

1. $\Lambda_\QQ=S_\QQ\perp T_\QQ$, the @{term:def:lattice/lattice} $T$ is @{term:def:polarization/nondegenerate}, $T=\Lambda\cap T_\QQ$ and $S=T^{\perp\Lambda}$.
2. For $x\in\Lambda$, write $x=x_S+x_T$ with $x_S\in S_\QQ$ and $x_T\in T_\QQ$. Then $x_S\in S^\#$ and $x_T\in T^\#$.
3. If $\Lambda$ is unimodular (@def:unimodular), the map $\Lambda\to T^\#$, $x\mapsto x_T$, is surjective.
:::

::: {.proof proves="lem:components-in-a-primitive-splitting"}

For (1), $S$ is @{term:def:polarization/nondegenerate}, so $\Lambda_\QQ=S_\QQ\perp S_\QQ^\perp$.
Every element of $S_\QQ^\perp$ has a nonzero integer multiple in $\Lambda\cap S_\QQ^\perp=T$, so $S_\QQ^\perp=T_\QQ$; this gives the decomposition and $T=\Lambda\cap T_\QQ$.
The form on $\Lambda_\QQ$ is @{term:def:polarization/nondegenerate} and is the @{term:def:orthogonal-sum} of its restrictions to $S_\QQ$ and $T_\QQ$, so its restriction to $T_\QQ$ is @{term:def:polarization/nondegenerate}.
Finally $T^{\perp\Lambda}=\Lambda\cap T_\QQ^\perp=\Lambda\cap S_\QQ$, and $\Lambda\cap S_\QQ=S$ because $\Lambda/S$ is @{term:def:torsion-free-module/torsion-free}.

For (2), let $t\in T$.
Then $\beta(x_T,t)=\beta(x,t)\in\ZZ$, so $x_T\in T^\#$, and in the same way $x_S\in S^\#$.

For (3), let $y\in T^\#$.
By (1) the module $\Lambda/T$ is @{term:def:torsion-free-module/torsion-free}; it is @{term:def:module-subcategories}, hence @{term:def:free-module/free}, and $T$ is a direct summand of the module $\Lambda$.
The linear form $\beta(y,-)\colon T\to\ZZ$ therefore extends to a linear form $\lambda\colon\Lambda\to\ZZ$.
Since $\Lambda$ is unimodular, $\lambda=\beta(x,-)$ for some $x\in\Lambda$.
Then $\beta(x_T-y,t)=0$ for every $t\in T$, and $T$ is @{term:def:polarization/nondegenerate}, so $x_T=y$.
:::

::: {.definition #def:pointwise-stabilizer-of-sublattice title="Pointwise stabilizer of a sublattice" defines="pointwise stabilizer; fix-orth-lambda-s|$\Fix_{\Orth(\Lambda)}(S)$"}

The @{term:def:pointwise-stabilizer-of-sublattice} of $S$ in $\Orth(\Lambda)$ is the subgroup
$$
\Fix_{\Orth(\Lambda)}(S)\definedas\theset{g\in\Orth(\Lambda)\st g\circ\iota=\iota}.
$$
:::

::: {.lemma #lem:restriction-from-pointwise-stabilizer title="Restriction from the pointwise stabilizer to $T$"}

Every $g\in\Fix_{\Orth(\Lambda)}(S)$ satisfies $g(T)=T$, and
$$
\operatorname{res}_T\colon\Fix_{\Orth(\Lambda)}(S)\too\Orth(T),
\qquad
g\longmapsto g|_T,
$$
is an @{term:def:injective-map/injective} @{term:def:group/group} @{term:def:cells/morphism}.
:::

::: {.proof proves="lem:restriction-from-pointwise-stabilizer"}

Let $g\in\Fix_{\Orth(\Lambda)}(S)$ and $t\in T$.
For $x\in S$, $\beta(g(t),x)=\beta(g(t),g(x))=\beta(t,x)=0$, so $g(T)\iscontainedin T$; the same holds for $g^{-1}$, so $g(T)=T$ and $g|_T\in\Orth(T)$.
Restriction is compatible with composition.
An element $g$ with $g|_S=\id_S$ and $g|_T=\id_T$ is the identity on $S_\QQ+T_\QQ$, which is $\Lambda_\QQ$ by @lem:components-in-a-primitive-splitting (1).
:::

::: {.theorem #thm:pointwise-stabilizer-is-discriminant-kernel title="For unimodular $\Lambda$, the pointwise stabilizer of $S$ is $\widetilde\Orth(T)$"}

Let $\Lambda$ be unimodular.
The @{term:def:codomain-of-a-map/image} of the @{term:def:cells/morphism} $\operatorname{res}_T$ of @lem:restriction-from-pointwise-stabilizer is $\widetilde\Orth(T)$:
$$
\operatorname{res}_T\colon\Fix_{\Orth(\Lambda)}(S)\iso\widetilde\Orth(T).
$$
:::

::: {.proof proves="thm:pointwise-stabilizer-is-discriminant-kernel"}

Let $g\in\Fix_{\Orth(\Lambda)}(S)$ and $y\in T^\#$.
By @lem:components-in-a-primitive-splitting (3) there is $x\in\Lambda$ with $x_T=y$.
The isometry $g_\QQ$ is the identity on $S_\QQ$, so $g_\QQ(x)=x_S+g_\QQ(y)$ and
$$
g_\QQ(y)-y=g(x)-x\in\Lambda\cap T_\QQ=T.
$$
Hence $\rho_T\qty{\operatorname{res}_T(g)}=\id_{A_T}$, that is, $\operatorname{res}_T(g)\in\widetilde\Orth(T)$.

Let $b\in\widetilde\Orth(T)$ and put $g\definedas\id_{S_\QQ}\oplus b_\QQ\in\Orth(\Lambda_\QQ)$.
For $x\in\Lambda$,
$$
g(x)=x+\qty{b_\QQ(x_T)-x_T},
$$
and $b_\QQ(x_T)-x_T\in T$ because $x_T\in T^\#$ by @lem:components-in-a-primitive-splitting (2) and $\rho_T(b)=\id_{A_T}$.
Hence $g(\Lambda)\iscontainedin\Lambda$.
The same argument for $b^{-1}$ gives $g^{-1}(\Lambda)\iscontainedin\Lambda$, so $g$ restricts to an element of $\Fix_{\Orth(\Lambda)}(S)$ with $\operatorname{res}_T(g)=b$.
Injectivity is @lem:restriction-from-pointwise-stabilizer.
:::

::: {.proposition #prop:pointwise-stabilizer-gluing-stabilizer title="The image of $\operatorname{res}_T$ for a nondegenerate $\Lambda$"}

Let $h\colon(H,0)\injects A_{T\perp S}$ be the @{term:def:gluing-datum-of-a-pair} of @def:gluing-datum-of-a-pair for $M=T$, $N=S$ and $L=\Lambda$.
The @{term:def:codomain-of-a-map/image} of $\operatorname{res}_T$ is the @{term:def:group/group} $\Stab_{\Orth(T)}(h)$ of @cor:liftable-automorphisms for $\Gamma=\Orth(T)$, and
$$
\widetilde\Orth(T)\iscontainedin\Stab_{\Orth(T)}(h)\iscontainedin\Orth(T).
$$
:::

::: {.proof proves="prop:pointwise-stabilizer-gluing-stabilizer"}

The inclusions $T\injects\Lambda$ and $S\injects\Lambda$ are @{term:def:primitive-embedding/primitive} with $S=T^{\perp\Lambda}$ by @lem:components-in-a-primitive-splitting (1), so @def:gluing-datum-of-a-pair applies.
By @cor:liftable-automorphisms, the elements of $\Stab_{\Orth(T)}(h)$ are exactly the isometries of $T$ that extend to an isometry of $\Lambda$ fixing $S$ pointwise, that is, the elements of the @{term:def:codomain-of-a-map/image} of $\operatorname{res}_T$; the same corollary gives the two inclusions.
:::

::: {.remark #rmk:pointwise-stabilizer-mechanism title="Unimodularity and the pointwise stabilizer"}

In the proof of @thm:pointwise-stabilizer-is-discriminant-kernel, an element $y\in T^\#$ is the component $x_T$ of an element $x\in\Lambda$, the isometry $g$ fixes the other component $x_S$, and $g_\QQ(y)-y$ is the difference $g(x)-x$ of two elements of $\Lambda$.
Unimodularity enters only through @lem:components-in-a-primitive-splitting (3).
No hypothesis of the theorem concerns the isometry class of $S$.
:::

::: {.proposition #prop:monodromy-fixing-sublattice title="Monodromy on the orthogonal complement of a sublattice of flat classes"}

Let $(\bL,\beta)$ be a @{term:def:local-system-of-lattices} on $B$ with @{term:def:form-axioms/symmetric} @{term:def:stalk/stalks}, let $s\in B$, and let $\rho$ be its @{term:def:transport-and-monodromy/monodromy-representation}.
Suppose that the @{term:def:stalk/stalk} $\Lambda\definedas\bL_s$ is unimodular, that $S\iscontainedin\Lambda$ is a @{term:def:saturation/primitive} @{term:def:polarization/nondegenerate} sublattice with $T\definedas S^{\perp\Lambda}$, and that every element of $S$ is the value at $s$ of a global section of $\bL$.

1. $\rho\qty{\pi_1(B,s)}\iscontainedin\Fix_{\Orth(\Lambda)}(S)$.
2. The @{term:def:permutation-representation/representation} (@def:transport-and-monodromy) $\operatorname{res}_T\circ\rho$ on $T$ takes values in $\widetilde\Orth(T)$.
3. If $\rho$ takes values in $\Orth^+(\Lambda)$, then $\operatorname{res}_T\circ\rho$ takes values in
$$
\widetilde\Orth^+(T).
$$
:::

::: {.proof proves="prop:monodromy-fixing-sublattice"}

For (1), let $x\in S$, let $e$ be a global section of $\bL$ with $e(s)=x$, and let $\gamma$ be a @{term:def:based-loop} at $s$.
The @{term:def:pullback-square} of $e$ is a section of $\gamma^{-1}\bL$ over $[0,1]$ with value $x$ at both endpoints, so $\gamma^*x=x$ by @def:transport-and-monodromy.
The transport $\gamma^*=\rho(\gamma)$ is an isometry of $\Lambda$ by @prop:local-system-of-lattices-monodromy (1).
Statement (2) follows from (1) and @thm:pointwise-stabilizer-is-discriminant-kernel.

For (3), let $g\in\rho\qty{\pi_1(B,s)}$.
By (1), $g_\RR=\id_{S_\RR}\oplus\operatorname{res}_T(g)_\RR$ on $\Lambda_\RR=S_\RR\perp T_\RR$, so $\spinornorm_\RR(g)=\spinornorm_\RR\qty{\operatorname{res}_T(g)}$ by @prop:spinor-norm-orientation-classes (3).
By hypothesis $g\in\Orth^+(\Lambda)$, so $\spinornorm_\RR(g)=+1$, and then $\operatorname{res}_T(g)\in\Orth^+(T)$ by @def:lattice-spinor-kernels.
With (2), $\operatorname{res}_T(g)\in\widetilde\Orth^+(T)$ by @conv:spinor-positive-subgroup.
:::

::: {.corollary #cor:lattice-polarized-k3-monodromy title="Monodromy of a family of K3 surfaces on the complement of a sublattice of flat classes"}

In @cor:middle-cohomology-monodromy let $n=2$, let the @{term:def:base-scheme/fibres} be @{term:def:k3-surface/k3-surfaces}, and let $\eta_s\colon H^2(X_s,\ZZ)\iso\lkt$ be an isometry.
Let $S\iscontainedin\lkt$ be a @{term:def:saturation/primitive} @{term:def:polarization/nondegenerate} sublattice with $T\definedas S^{\perp\lkt}$, and suppose that every element of $\eta_s^{-1}(S)$ is the value at $s$ of a global section of $R^2f_*\underline\ZZ_{\mcx}$.
Then the @{term:def:permutation-representation/representation} (@def:transport-and-monodromy) $\gamma\mapsto\eta_s\,\rho(\gamma)\,\eta_s^{-1}$ @{term:def:group-orbit/preserves} $T$, and its restriction to $T$ takes values in
$$
\widetilde\Orth^+(T).
$$
:::

::: {.proof proves="cor:lattice-polarized-k3-monodromy"}

The @{term:def:lattice/lattice} $\lkt$ is unimodular (@prop:k3-lattice).
The @{term:def:group/group} $H^2(X_s,\ZZ)$ is @{term:def:torsion-free-module/torsion-free} (@prop:k3-lattice), so $\rho$ takes values in $\Orth^+\qty{H^2(X_s,\ZZ)}$ by @cor:middle-cohomology-monodromy (2).
The isometry $\eta_s$ conjugates $\Orth^+\qty{H^2(X_s,\ZZ)}$ onto $\Orth^+(\lkt)$ (@def:lattice-spinor-kernels), so the @{term:def:permutation-representation/representation} $\gamma\mapsto\eta_s\,\rho(\gamma)\,\eta_s^{-1}$ takes values in $\Orth^+(\lkt)$.
The sheaf $R^2f_*\underline\ZZ_{\mcx}$ with the cup product is a @{term:def:local-system-of-lattices} with @{term:def:form-axioms/symmetric} @{term:def:stalk/stalks} by @prop:primitive-cohomology-vhs (1).
Apply @prop:monodromy-fixing-sublattice (3) to it, with the identification $\eta_s$ of its @{term:def:stalk/stalk} at $s$ with $\lkt$.
:::

::: {.example #ex:lattice-polarized-k3-monodromy-groups title="The group $\widetilde\Orth^+(T)$ for three sublattices"}

In @cor:lattice-polarized-k3-monodromy, a line bundle $\mcl$ on $\mcx$ has a class $c_1(\mcl)\in H^2(\mcx,\ZZ)$, and the @{term:def:codomain-of-a-map/image} of $c_1(\mcl)$ under $H^2(\mcx,\ZZ)\to\Gamma\qty{B,R^2f_*\underline\ZZ_{\mcx}}$ is a global section with value $c_1(\mcl|_{X_s})$ at $s$.

1. For $S=\ZZ h$ with $h$ the vector of @def:degree-2d-k3-period-data, the @{term:def:lattice/lattice} $T$ is $\lkttd$, and the @{term:def:group/group} is $\widetilde\Orth^+(\lkttd)$.
   It is a subgroup of $\Orth^+(\lkttd)$, the @{term:def:group/group} in which @prop:polarized-k3-monodromy-positive places the monodromy.
2. If $S$ is unimodular, then $A_T=0$ by the isometry $A_T\iso A_S(-1)$ of @cor:lifting-unimodular, which applies because $S=T^{\perp\lkt}$ (@lem:components-in-a-primitive-splitting (1)), and $\widetilde\Orth(T)=\Orth(T)$, so the @{term:def:group/group} is $\Orth^+(T)$.
3. For a @{term:def:saturation/primitive-sublattice} $S$ isometric to $E_{10}(2)$, for the @{term:def:lattice/lattice} $E_{10}$ of @def:enriques-lattice, the @{term:def:lattice/lattice} $S$ is @{term:def:polarization/nondegenerate} because $E_{10}$ is, and the @{term:def:group/group} is again $\widetilde\Orth^+(T)$: the restricted monodromy acts as the identity on $A_T$, which is isometric to $A_S(-1)$ by @cor:lifting-unimodular.

For $T$ of @{term:def:signature} $(2,n)$ with $n\ge1$, the @{term:def:group/group} $\widetilde\Orth^+(T)$ is the @{term:def:group/group} $\Orth^+(T)^*$ of @def:type-iv-period-domain, in which $\discriminantkernel{T}$ denotes $\widetilde\Orth(T)$.
:::

## Monodromy and automorphisms of Hodge structures {#sec-monodromy-hodge-automorphisms}

Let $(\bL,Q,F^\bullet)$, $s$, $D$ and $\widetilde\Phi$ be as in @sec-period-domain-components.
For $F\in D$, an *automorphism of the polarized Hodge structure* $F$ is an element $g\in G_\ZZ$ with $gF^p=F^p$ for all $p$; these form the @{term:def:group/group} $G_\ZZ\cap V_F$.

::: {.proposition #prop:k3-primitive-hodge-automorphisms title="Automorphisms of the primitive Hodge structure of a polarized K3 surface"}

Let $X$ be a @{term:def:k3-surface/k3-surface}, let $h\in H^2(X,\ZZ)$ be a @{term:def:saturation/primitive} @{term:def:ample-line-bundle/ample-class} with $h^2=2d$, and let $G_h$ be the @{term:def:group/group} of Hodge isometries of $H^2(X,\ZZ)$ (@sec-k3-automorphisms) that fix $h$.
Give $h^\perp$ the Hodge structure (@def:polarized-integral-vhs) with $(p,q)$-part $H^{p,q}(X)\cap h^\perp_\CC$.

1. Restriction to $h^\perp$ is an @{term:def:injective-map/injective} @{term:def:group/group} @{term:def:cells/morphism} from $G_h$ to the @{term:def:group/group} of isometries of $h^\perp$ that preserve this Hodge structure.
2. The isometry $-\id_{h^\perp}$ @{term:def:group-orbit/preserves} this Hodge structure, and it is the restriction of an element of $G_h$ exactly when $d=1$.
:::

::: {.proof proves="prop:k3-primitive-hodge-automorphisms"}

An element $g\in G_h$ @{term:def:group-orbit/preserves} $h^\perp$ and each $H^{p,q}(X)$, so its restriction [preserves]{.other-sense} each $H^{p,q}(X)\cap h^\perp_\CC$.
Since $h^2\neq0$, $H^2(X,\QQ)=\QQ h\perp h^\perp_\QQ$, so $g$ is determined by $g(h)=h$ and $g|_{h^\perp}$.
This proves (1).

The map $-\id_{h^\perp}$ is an isometry that @{term:def:group-orbit/preserves} every subspace of $h^\perp_\CC$.
Let $g$ be an isometry of $H^2(X,\ZZ)$ with $g(h)=h$ and $g|_{h^\perp}=-\id$.
For $x\in H^2(X,\ZZ)$ the vector $2dx-(x,h)h$ lies in $h^\perp$, so
$$
2d\,g(x)=(x,h)h-\qty{2dx-(x,h)h},
\qquad
d\,g(x)=(x,h)h-dx.
$$
Hence $(x,h)h\in d\,H^2(X,\ZZ)$, and $d$ divides $(x,h)$ because $h$ is @{term:def:saturation/primitive}.
The @{term:def:lattice/lattice} $H^2(X,\ZZ)$ is unimodular (@prop:k3-lattice) and $h$ is @{term:def:saturation/primitive}, so $(x,h)=1$ for some $x$; hence $d=1$.
Conversely, if $d=1$ then $g(x)\definedas(x,h)h-x$ is the negative of the @{term:def:reflection-in-a-vector/reflection} $s_h$, so it is an isometry of $H^2(X,\ZZ)$; it fixes $h$, and it is $-\id$ on $h^\perp$.
It maps $H^{2,0}(X)\iscontainedin h^\perp_\CC$ to itself, so it is a @{term:not:k3-automorphism-data/hodge-isometry}.
:::

::: {.proposition #prop:monodromy-hodge-automorphism title="When a monodromy operator is an automorphism of the Hodge structure"}

1. For every $F\in D$, the @{term:def:group/group} $G_\ZZ\cap V_F$ is finite.
2. For $\gamma\in\pi_1(B,s)$ and $\tilde t\in\widetilde B$, the isometry $\rho(\gamma)$ is an automorphism of the polarized Hodge structure (@def:polarized-integral-vhs) $\widetilde\Phi(\tilde t)$ exactly when
$$
\widetilde\Phi(\gamma\tilde t)=\widetilde\Phi(\tilde t).
$$
3. If $\rho(\gamma)$ has infinite order, then it is not an automorphism of $\widetilde\Phi(\tilde t)$ for any $\tilde t\in\widetilde B$.
:::

::: {.proof proves="prop:monodromy-hodge-automorphism"}

The @{term:def:group/group} $G_\ZZ\cap V_F$ is a discrete subgroup of the compact @{term:def:group/group} $V_F$, so it is finite.
Statement (2) is @eq-period-map-equivariance, and (3) follows from (1) and (2).
:::

::: {.example #ex:picard-lefschetz-not-hodge title="Picard--Lefschetz operators"}

Let $(X_t)_{t\in\PP^1}$ be a Lefschetz pencil of hyperplane sections of a smooth @{term:def:projective-variety} $Y\iscontainedin\PP^N$, let $T$ be the monodromy operator around a critical value on the @{term:def:primitive-cohomology/primitive} middle cohomology of the @{term:def:fiber-over-point/fibres}, and let $\delta$ be the @{term:def:coble-marked-root/vanishing-class}, which is @{term:def:saturation/primitive} (see [@Voi07, Corollary 2.25, Lemma 2.26]).

If the @{term:def:fiber-over-point/fibres} have [odd]{.other-sense} dimension and $\delta$ is not @{term:def:torsion-module/torsion}, then $T$ has infinite order [@Voi07, Corollary 3.17].
By @prop:monodromy-hodge-automorphism, $T$ is not an automorphism of the @{term:def:primitive-cohomology/primitive} Hodge structure of any @{term:def:fiber-over-point/fibre}.

If the @{term:def:fiber-over-point/fibres} have [even]{.other-sense} dimension $2m$, the operator $T=s_\delta$ of @ex:picard-lefschetz-orientation has order $2$ and its $(-1)$-eigenspace is $\CC\delta$.
It is an automorphism of the Hodge structure $\widetilde\Phi(\tilde t)$ exactly when $\delta\in H^{m,m}$ for that Hodge structure: a one-dimensional sub-Hodge structure of weight $2m$ has type $(m,m)$, and conversely $s_\delta$ @{term:def:group-orbit/preserves} each $H^{p,q}$ when $\delta\in H^{m,m}$, as in the proof of @thm:period-domain-component-stabilizer.
:::

## Global constraints on the monodromy group {#sec-global-monodromy-constraints}

In this section $B$ is a connected complex manifold that is a Zariski-open subset of a compact complex analytic space.

::: {.example #ex:quasi-projective-base title="Quasi-projective bases"}

A smooth connected @{term:def:projective-variety/quasi-projective-variety} $B$ is a Zariski-open subset of its closure $\overline B$ in a @{term:def:projective-morphism-of-schemes}, and $\overline B$ is a compact complex analytic space.
:::

Let $(\bL,Q,F^\bullet)$ be a polarized integral variation of Hodge structure of weight $k$ on $B$, with @{term:def:transport-and-monodromy/monodromy-representation} $\rho$ on $L\definedas\bL_s$, and for a field $K\in\theset{\QQ,\CC}$ write
$$
L_K^\rho\definedas\theset{v\in L_K\st\rho(\gamma)v=v\text{ for all }\gamma\in\pi_1(B,s)}
$$
for the space of invariants.

::: {.lemma #lem:flat-sections-invariants title="Flat global sections are the invariants"}

1. @{term:def:dualizable-object/initial-evaluation} at $s$ is a bijection from the set of @{term:def:flat-morphism/flat} global sections of $\bL\tensor\CC$ onto $L_\CC^\rho$.
2. $L_\CC^\rho=L_\QQ^\rho\tensor_\QQ\CC$.
:::

::: {.proof proves="lem:flat-sections-invariants"}

A @{term:def:flat-morphism/flat} global section $e$ of $\bL\tensor\CC$ is a global section of the local system $\bL\tensor_\ZZ\underline\CC_B$.
For a @{term:def:path-connectedness} $\gamma$ from $s$ to $b$, the @{term:def:pullback-square} of $e$ is a section of $\gamma^{-1}\qty{\bL\tensor\underline\CC}$ over $[0,1]$, so $e(b)=\gamma^*e(s)$.
Hence $e$ is determined by $e(s)$, and $e(s)$ is fixed by the transport along every @{term:def:based-loop} at $s$.
Conversely, for $v\in L_\CC^\rho$ the vector $\gamma^*v\in\bL_b\tensor\CC$ does not depend on the @{term:def:path-connectedness} $\gamma$ from $s$ to $b$, and $b\mapsto\gamma^*v$ is a global section, because on a simply connected open set on which $\bL$ is constant the transport is the identification of the @{term:def:stalk/stalks}.
This proves (1).

For (2), choose a set $\Sigma$ of @{term:def:group/group} generators of $\pi_1(B,s)$.
The space $L_\QQ^\rho$ is the @{term:def:kernel-cokernel} of the $\QQ$-linear map $L_\QQ\to\prod_{\gamma\in\Sigma}L_\QQ$ with components $\rho(\gamma)-\id$, and $L_\CC^\rho$ is the @{term:def:kernel-cokernel} of its complexification.
The functor $-\tensor_\QQ\CC$ is @{term:def:exact-complex/exact}, and the intersection of the @{term:def:kernel-cokernel/kernels} of a family of linear maps on the finite-dimensional space $L_\QQ$ is the intersection of finitely many of them.
:::

::: {.theorem #thm:fixed-part title="Theorem of the fixed part"}

Let $e$ be a @{term:def:flat-morphism/flat} global section of $\bL\tensor\CC$.

1. The Hodge components $e^{p,q}$ of $e$ are @{term:def:flat-morphism/flat} global sections [@Sch73, Theorem (7.22)].
2. If $e(b)$ has type $(p,q)$ at one point $b\in B$, then it has type $(p,q)$ at every point [@Sch73, Corollary (7.23)].
:::

::: {.proof proves="thm:fixed-part"}
Apply [@Sch73, Theorem (7.22)] to the given polarized variation on $B$.
The required embedding of $B$ as a Zariski-open subset of a compact analytic space is the hypothesis of this section.
Thus the projections of $e$ to all the Hodge summands are @{term:def:flat-morphism/flat}.
If $e(b)$ has type $(p,q)$, the projections of the other types vanish at $b$.
A @{term:def:transport-and-monodromy/flat-section} on a connected [base]{.other-sense} is determined by its value at one point, so they vanish everywhere.
:::

::: {.corollary #cor:invariants-sub-hodge-structure title="The invariants are a constant sub-Hodge structure"}

1. For every $\tilde t\in\widetilde B$, the subspace $L_\QQ^\rho\iscontainedin L_\QQ$ is a sub-Hodge structure (@def:polarized-integral-vhs) of $\widetilde\Phi(\tilde t)$, and the induced Hodge structure on $L_\QQ^\rho$ is independent of $\tilde t$.
2. The restriction of $Q$ to $L_\QQ^\rho$ is @{term:def:polarization/nondegenerate}, and
$$
L_\QQ=L_\QQ^\rho\perp\qty{L_\QQ^\rho}^\perp
$$
is a decomposition into $\pi_1(B,s)$-stable sub-Hodge structures of $\widetilde\Phi(\tilde t)$ for every $\tilde t$.
:::

::: {.proof proves="cor:invariants-sub-hodge-structure"}

Let $v\in L_\CC^\rho$ and let $e$ be the @{term:def:flat-morphism/flat} global section with $e(s)=v$.
By @thm:fixed-part (1) each $e^{p,q}$ is @{term:def:flat-morphism/flat}, so its @{term:def:pullback-square} to $\widetilde B$ is a constant vector $v^{p,q}\in L_\CC^\rho$, and $v^{p,q}$ is the $(p,q)$-component of $v$ for the Hodge structure $\widetilde\Phi(\tilde t)$, for every $\tilde t$.
Hence $L_\CC^\rho=\bigoplus_{p+q=k}\qty{L_\CC^\rho\cap H^{p,q}_{\widetilde\Phi(\tilde t)}}$, and the summands do not depend on $\tilde t$.
This proves (1).

For (2), let $W\iscontainedin L_\QQ$ be a sub-Hodge structure of a Hodge structure $F$ polarized by $Q$, and put $W^{p,q}\definedas W_\CC\cap H^{p,q}_F$.
By @def:polarized-integral-vhs the @{term:def:ring-with-involution/hermitian} form $(v,w)\mapsto Q(v,\bar w)$ is @{term:def:definiteness/definite} on each $H^{p,q}_F$, and $H^{p,q}_F$ and $H^{r,s}_F$ are @{term:def:orthogonal-complement/orthogonal} for it when $(p,q)\neq(r,s)$.
It is therefore @{term:def:polarization/nondegenerate} on $W_\CC=\bigoplus W^{p,q}$, so $Q$ is @{term:def:polarization/nondegenerate} on $W$, and $W^\perp$ is a sub-Hodge structure with $L_\QQ=W\perp W^\perp$.
Apply this to $W=L_\QQ^\rho$; the complement is $\pi_1(B,s)$-stable because $\rho$ takes values in $\Aut(L,Q)$.
:::

::: {.theorem #thm:global-invariant-cycles title="Global invariant cycle theorem"}

Let $f\colon\mcx\to B$ be a smooth @{term:def:projective-morphism-of-schemes/projective-morphism} of smooth @{term:def:projective-variety/quasi-projective-varieties}, let $s\in B$, and let $\overline{\mcx}$ be a smooth @{term:def:projective-variety/projective} compactification of $\mcx$.

1. The space $H^k(X_s,\QQ)^\rho$ of monodromy invariants is the @{term:def:codomain-of-a-map/image} of the restriction map $H^k\qty{\overline{\mcx},\QQ}\to H^k(X_s,\QQ)$ [@Voi07, Proposition 4.23, Theorem 4.24 and its proof].
2. The space $H^k(X_s,\QQ)^\rho$ is a sub-Hodge structure (@def:polarized-integral-vhs) of $H^k(X_s,\QQ)$ [@Voi07, Proposition 3.14, Corollary 4.25].
:::

::: {.proof proves="thm:global-invariant-cycles"}
The Leray [edge]{.other-sense} map takes a class on $\mcx$ to the @{term:def:transport-and-monodromy/flat-section} of $R^kf_*\QQ$ given by its @{term:def:fiber-over-point/fibre} restrictions.
For a smooth @{term:def:projective-morphism-of-schemes/projective-morphism} this map is onto by degeneration of the Leray spectral sequence [@Voi07, Proposition 4.23].
[Evaluation]{.other-sense} at $s$ identifies its @{term:def:codomain-of-a-map/target} with the monodromy invariants by @lem:flat-sections-invariants.
The compactification step of [@Voi07, Theorem 4.24] identifies the @{term:def:codomain-of-a-map/image} on the @{term:def:fiber-over-point/fibre} with the @{term:def:codomain-of-a-map/image} from $\overline{\mcx}$.
The inclusion $X_s\to\overline{\mcx}$ is a @{term:def:cells/morphism} of smooth @{term:def:projective-variety/projective} varieties.
Its @{term:def:pullback-square} respects the Hodge decompositions, so its rational @{term:def:codomain-of-a-map/image} is a sub-Hodge structure.
:::

::: {.theorem #thm:monodromy-semisimple title="Deligne's semisimplicity theorem"}

The @{term:def:permutation-representation/representation} (@def:transport-and-monodromy) $\rho$ of $\pi_1(B,s)$ on $L_\CC$ is completely reducible [@Sch73, Theorem (7.25)].
:::

::: {.proof proves="thm:monodromy-semisimple"}
The given integral variation complexifies to a polarizable complex local system on $B$.
The compact analytic ambient space for $B$ ensures the [base]{.other-sense} hypothesis of Deligne's theorem in [@Sch73, Theorem (7.25)].
It gives a direct sum decomposition into @{term:def:irreducible-closed-subset/irreducible} local systems.
Taking the @{term:def:stalk/fibre} at $s$ takes each summand to an [irreducible]{.other-sense} @{term:def:permutation-representation/representation}, since invariant subspaces extend by transport to sub-local systems.
This is the required [complete]{.other-sense} reducibility.
:::

::: {.example #ex:unipotent-monodromy-not-global title="No unipotent global monodromy group"}

Let $T\in\Aut(L,Q)$ be unipotent with $T\neq\id$.
The @{term:def:group/cyclic} @{term:def:group/group} generated by $T$ is not the @{term:def:transport-and-monodromy/monodromy-group} of a polarized integral variation of Hodge structure on a [base]{.other-sense} $B$ as above: the subspace $\ker(T-\id)\iscontainedin L_\CC$ is [stable]{.other-sense}, nonzero and proper, and it has no [stable]{.other-sense} complement, because $T$ would act on a complement with no fixed vector, whereas a unipotent operator on a nonzero space fixes a nonzero vector.
For @{term:def:fiber-over-point/fibres} of [odd]{.other-sense} dimension, the operator $T\neq\id$ of @ex:picard-lefschetz-not-hodge is unipotent: $\langle\delta,\delta\rangle=0$, so $(T-\id)^2=0$.
It is the monodromy operator of a variation on the punctured disc $\Delta^*$, which does not satisfy the hypothesis on $B$.
The set of [regular]{.other-sense} values of the pencil does satisfy it, so by @thm:monodromy-semisimple the @{term:def:transport-and-monodromy/monodromy-group} of the pencil is not generated by $T$.
:::

### The Mumford--Tate group of a very general fibre {#sec-mumford-tate-monodromy}

Let $V$ be a rational vector space with a polarizable Hodge structure, and let $h\colon\CC^\times\to\GL(V_\RR)$ be the @{term:def:permutation-representation/representation} in which $z$ acts on $V^{p,q}$ by $z^p\bar z^q$ [@Huy16, Ch. 3, Remark 1.8].
The Mumford--Tate @{term:def:group/group} $\MT(V)$ is the smallest algebraic subgroup of $\GL(V)$ over $\QQ$ whose @{term:def:group/group} of real points contains $h(\CC^\times)$ [@Huy16, Ch. 3, §3.4].

::: {.proposition #prop:mumford-tate-sub-hodge-structures title="The Mumford--Tate group and sub-Hodge structures"}

A rational subspace of a tensor space $\bigoplus_iV^{\tensor n_i}\tensor(V^*)^{\tensor m_i}$ is a sub-Hodge structure (@def:polarized-integral-vhs) exactly when $\MT(V)$ @{term:def:group-orbit/preserves} it [@Huy16, Ch. 3, §3.4].
:::

::: {.proof proves="prop:mumford-tate-sub-hodge-structures"}
Let $W$ be the rational subspace in question.
The real action of $h$ complexifies on each tensor space with joint character spaces the $(p,q)$ summands.
Thus $W$ is a sub-Hodge structure precisely when $h(\CC^\times)$ @{term:def:group-orbit/preserves} $W_\RR$.
The @{term:def:group-orbit/stabilizer} of $W$ in $\GL(V)$ for this tensor action is a @{term:def:closed-subset/closed} algebraic subgroup defined over $\QQ$.
If it contains the @{term:def:codomain-of-a-map/image} of $h$ on real points, it contains $\MT(V)$ by minimality.
The converse follows from $h(\CC^\times)\subseteq\MT(V)(\RR)$.
:::

::: {.definition #def:algebraic-monodromy-group title="Algebraic monodromy group" defines="algebraic monodromy group"}

For a family of polarized @{term:def:k3-surface/k3-surfaces} $f\colon\mcx\to S$ over a smooth connected complex algebraic variety $S$, with @{term:def:transport-and-monodromy/monodromy-representation} $\rho\colon\pi_1(S,t)\to\Orth\qty{H^2(X_t,\QQ)}$, the @{term:def:algebraic-monodromy-group} is the Zariski closure of $\rho\qty{\pi_1(S,t)}$ in $\Orth\qty{H^2(X_t,\QQ)}$ [@Huy16, Ch. 6, §4.3, before Corollary 4.7].
:::

::: {.theorem #thm:mumford-tate-contains-monodromy title="The Mumford--Tate group contains the algebraic monodromy group up to finite index"}

Let $f\colon\mcx\to S$ be a family of polarized @{term:def:k3-surface/k3-surfaces} over a smooth connected complex algebraic variety.
There is a countable union $S'\subsetneq S$ of proper @{term:def:closed-subset/closed} subvarieties such that for $t\in S\sm S'$ the @{term:def:group/group} $\MT\qty{H^2(X_t,\QQ)}$ is constant and contains a subgroup of finite @{term:def:index} of the @{term:def:algebraic-monodromy-group} (@def:algebraic-monodromy-group); it contains the identity component of the @{term:def:algebraic-monodromy-group} (see [@Huy16, Ch. 6, Theorem 4.9]).
:::

::: {.proof proves="thm:mumford-tate-contains-monodromy"}
The smooth polarized family gives the variation $R^2 f_*\QQ$ to which [@Huy16, Chapter 6, Theorem 4.9] applies.
The exceptional sets in its proof are the proper Hodge loci for the tensor powers.
There are countably many of them, and their complement is nonempty since $S$ is a connected smooth complex variety.
On that complement the Hodge tensors are constant under local @{term:def:flat-morphism/flat} identification, hence so is their Mumford--Tate @{term:def:group/group}.
The theorem places a finite-index subgroup of the @{term:def:algebraic-monodromy-group} in this @{term:def:group/group}.
Taking the Zariski closure of that subgroup still gives a subgroup of the Mumford--Tate @{term:def:group/group}.
Its finitely many cosets are @{term:def:closed-subset/closed} and open in the @{term:def:algebraic-monodromy-group}, so the coset of the identity contains the entire identity component.
:::

::: {.corollary #cor:finite-index-monodromy-hodge-tensors title="Monodromy at a very general fibre of a family of polarized K3 surfaces"}

In @thm:mumford-tate-contains-monodromy let $t\in S\sm S'$, put $V\definedas H^2(X_t,\QQ)$ and $\Gamma\definedas\rho\qty{\pi_1(S,t)}$, and let
$$
\Gamma'\definedas\Gamma\cap\MT(V)(\QQ).
$$

1. The subgroup $\Gamma'$ has finite @{term:def:index} in $\Gamma$.
2. Every element of $\Gamma'$ @{term:def:group-orbit/preserves} every sub-Hodge structure (@def:polarized-integral-vhs) of every tensor space $\bigoplus_iV^{\tensor n_i}\tensor(V^*)^{\tensor m_i}$.
3. The set of $g\in\Gamma$ with $g_\CC H^{2,0}(X_t)=H^{2,0}(X_t)$ is a finite subgroup of $\Gamma$; it contains no element of infinite order.
:::

::: {.proof proves="cor:finite-index-monodromy-hodge-tensors"}

Let $M$ be the @{term:def:algebraic-monodromy-group} (@def:algebraic-monodromy-group) and let $H\iscontainedin M\cap\MT(V)$ be an algebraic subgroup of finite @{term:def:index} in $M$, which exists by @thm:mumford-tate-contains-monodromy.
The map $\Gamma/\qty{\Gamma\cap H(\QQ)}\to M(\overline\QQ)/H(\overline\QQ)$ is @{term:def:injective-map/injective} and its @{term:def:codomain-of-a-map/target} is finite, so $\Gamma\cap H(\QQ)$ has finite @{term:def:index} in $\Gamma$; it is contained in $\Gamma'$.
This proves (1), and (2) is @prop:mumford-tate-sub-hodge-structures.

For (3), let $h\in H^2(X_t,\ZZ)$ be the class of the @{term:def:numerical-polarization/polarization}.
It is the value of a @{term:def:transport-and-monodromy/flat-section}, so every $g\in\Gamma$ is an isometry of $H^2(X_t,\ZZ)$ with $g(h)=h$, and $g$ is determined by its restriction to $h^\perp$.
An isometry $g$ of $H^2(X_t,\ZZ)$ with $g_\CC H^{2,0}(X_t)=H^{2,0}(X_t)$ @{term:def:group-orbit/preserves} $H^{0,2}(X_t)=\overline{H^{2,0}(X_t)}$ and $H^{1,1}(X_t)=\qty{H^{2,0}(X_t)\oplus H^{0,2}(X_t)}^\perp$.
The restrictions to $h^\perp$ of the elements $g$ in (3) therefore lie in the @{term:def:group/group} $G_\ZZ\cap V_F$ for the polarized Hodge structure $F$ on $h^\perp$, which is finite by @prop:monodromy-hodge-automorphism (1).
:::

## Period groups and monodromy applications

::: {.definition #def:vhs-monodromy title="Monodromy of a lattice-valued variation" defines="monodromy of a lattice-valued variation; m-v|$m_{\mathbb V}$; gamma-mathbb-v|$\Gamma_{\mathbb V}$"}

Let $\mathbb V_{\mathbb Z}$ be a polarized integral variation of Hodge structure (@def:polarized-integral-vhs) of weight two on a connected complex manifold $B$, with a @{term:def:based-loop/base-point} $b$ and an isometry $\mathbb V_{\mathbb Z,b}\simeq L$. Its @{term:def:transport-and-monodromy/parallel-transport} (@rmk:calculus-flat-analytic) defines the @{term:def:transport-and-monodromy/monodromy-representation} @{term:def:vhs-monodromy/m-v} and its @{term:def:codomain-of-a-map/image} @{term:def:vhs-monodromy/gamma-mathbb-v} by
$$
m_{\mathbb V}\colon\pi_1(B,b)\longrightarrow O(L),\qquad
\Gamma_{\mathbb V}=\operatorname{im}m_{\mathbb V}.
$$
For a moduli stack, use its orbifold fundamental @{term:def:group/group}. A different isometry of the @{term:def:stalk/stalk} at $b$ conjugates $\Gamma_{\mathbb V}$ in $O(L)$.
:::

For a weight-two variation of K3 type, with @{term:def:polarized-integral-vhs/hodge-numbers} $(1,n,1)$ and the type-IV sign convention, the @{term:def:period-map/period-map} from the connected universal cover of $B$ @{term:def:landing-factorization/lands-in} one component of $\Omega_L$. Equivariance implies $\Gamma_{\mathbb V}\subseteq O_{\mathrm{sp}}^+(L)$. If the induced discriminant local system is constant, then $\rho_L\circ m_{\mathbb V}=1$, and consequently
$$
\Gamma_{\mathbb V}\subseteq\widetilde O_{\mathrm{sp}}^+(L).
$$

### Lattice-polarized K3 periods

Fix a @{term:def:primitive-embedding} $P\hookrightarrow\Lambda_{\mathrm{K3}}$ of an @{term:def:even-lattice} of @{term:def:signature} $(1,t)$, where $\Lambda_{\mathrm{K3}}$ is the @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(3,19)$. Put $T=P^\perp$. The @{term:def:group/group} of changes of marking fixing the @{term:def:numerical-polarization/polarization} pointwise is
$$
\Gamma(P)=\{\gamma\in O(\Lambda_{\mathrm{K3}}):\gamma|_P=1\}.
$$
Restriction to $T$ is @{term:def:injective-map/injective}. Its @{term:def:codomain-of-a-map/image} $\Gamma_P$ is
$$
\Gamma_P=\ker\qty{O(T)\to O(A_T,q_{A_T})}=\widetilde O(T),
\qquad
\operatorname{Stab}_{\Gamma_P}(\Omega_T^+)=\widetilde O_{\mathrm{sp}}^+(T).
$$
The first equality is [@Dol96, Proposition 3.3]; the second follows by intersecting with the period-component @{term:def:group-orbit/stabilizer}. Dolgachev's Corollary 3.2 rests on Theorem 3.1, whose assertion about the @{term:def:period-map/period} @{term:def:injective-map/fibres} is false for the original @{term:def:ample-line-bundle} and pseudo-ample definitions (see [@AE25, Remarks 4.3, 4.10, 4.24]). In particular the @{term:def:ample-line-bundle} condition of @def:lattice-polarization-k3, namely that the chosen @{term:def:weyl-chamber} contain some @{term:def:ample-line-bundle/ample-class}, does not in general determine a unique [marked surface]{.other-sense} from its @{term:def:period-map/period}, [even]{.other-sense} after excluding the root hyperplanes of $T$. The corrected quasipolarized problem, for a fixed @{term:def:very-irrational-vector}, is @prop:quotient-stack-of-periods; the theorem below treats both @{term:def:lattice-polarization-k3/ample} problems.

Fix an open @{term:def:weyl-chamber} $C=C(P)^+$ in a component of the @{term:not:reflection-groups-sign-convention/positive-cone} of $P_{\mathbb R}$ as in @def:lattice-polarization-k3. For a @{term:def:hsd-period-domain/period} $z\in\Omega_T$ put $N_z=\Lambda_{\mathrm{K3}}\cap z^\perp$. For $w\in T_{\mathbb Q}$ of negative square let $H_w=\{z\in\Omega_T:(z,w)=0\}$, and set
$$
B=\Omega_T\setminus\bigcup_{\substack{r\in T\\r^2=-2}}H_r.
$$
A marking of a $P$-polarized surface is an isometry of its integral second cohomology with $\Lambda_{\mathrm{K3}}$ identifying the specified embedding of $P$ with the fixed embedding.

::: {.theorem #thm:k3-ample-period-chamber-gluing title="Ample lattice-polarized K3 period spaces"}

Let $\mathcal F_C$ denote the analytic moduli stack of pairs $(X,j)$ of the fixed @{term:def:primitive-embedding} type satisfying $j(C\cap P)\cap\operatorname{Amp}(X)\ne\varnothing$, and let $\mathcal F_h$ be the analogous stack for a fixed @term:def:very-irrational-vector $h\in C$ with $j_{\mathbb R}(h)$ @{term:def:ample-line-bundle}.

1. The marked @{term:def:period-map/period-map} for $\mathcal F_h$ is an @{term:def:isomorphism-of-objects/isomorphism} onto $B$, and $\mathcal F_h\simeq[B/\Gamma_P]$.
2. Choose a @term:def:very-irrational-vector $h_i$ in each @term:def:small-cone-k3 of $C$. The marked space $Y_C$ for $\mathcal F_C$ is obtained by gluing copies $B_i=B$ along the identity on the open subsets
$$
B_{ij}=B\setminus
\bigcup_{\substack{\beta\in\Lambda_{\mathrm{K3}},\ \beta^2=-2\\
(\beta,h_i)(\beta,h_j)<0,\ \beta_T^2<0}}
H_{\beta_T},
$$
where $\beta_T$ denotes rational @{term:def:orthogonal-complement/orthogonal} projection to $T$. Its @{term:def:period-map/period-map} $Y_C\to B$ is locally an @{term:def:isomorphism-of-objects/isomorphism}, and $\mathcal F_C\simeq[Y_C/\Gamma_P]$.
3. At $z\notin B$ the @{term:def:lattice-polarization-k3/ample} @{term:def:fiber-over-point/fiber} is empty. At $z\in B$ the marked @{term:def:fiber-over-point/fiber} is the set of connected components of
$$
C\setminus\bigcup_{\substack{\beta\in N_z\\\beta^2=-2}}\beta^\perp .
$$
The same set parametrizes geometric @{term:def:isomorphism-of-objects/isomorphism} classes of pointwise $P$-labelled pairs over the [arithmetic]{.other-sense} @{term:def:hsd-period-domain/period} class of $z$.
4. Every @{term:def:cells/morphism} from $Y_C$ to a separated complex analytic space factors uniquely through $Y_C\to B$. The analogous assertion for its coarse analytic quotient holds with @{term:def:codomain-of-a-map/target} $\Gamma_P\backslash B$. If a @{term:def:fiber-over-point/fiber} of $Y_C\to B$ has more than one point, $Y_C$ is nonseparated.

For the fixed-vector problem on one component $B^+=B\cap\Omega_T^+$ the quotient is $[B^+/\widetilde O_{\mathrm{sp}}^+(T)]$. This presents the entire fixed-vector stack if $\Gamma_P$ exchanges the two @{term:def:hsd-period-domain/period} components; otherwise the two component quotients are separate. The same component convention applies to $Y_C$.
:::

::: {.proof proves="thm:k3-ample-period-chamber-gluing"}

Since $P$ contains a positive vector, a marked @{term:def:k3-surface/k3-surface} with @{term:def:hsd-period-domain/period} in $\Omega_T$ is @{term:def:projective-variety/projective} and has @{term:def:definiteness/hyperbolic} @{term:not:k3-automorphism-data/neron-severi-lattice} $N_z$. An algebraic root perpendicular to $P$ is effective up to sign and precludes ampleness of any class in $P_{\mathbb R}$. In its absence, each full open root chamber of $N_z$ in the positive component containing $C$ that meets $C$ determines a marked @{term:def:isomorphism-of-objects/isomorphism} class, by @{term:def:hsd-period-domain/period} surjectivity and the strong Torelli theorem with its Weyl-chamber description [@AE25, Theorems 3.4, 3.12 and Corollary 3.13]. The intersections of full chambers with $C$ are convex and relatively open; each nonempty intersection contains an integral positive class after rescaling a rational vector. They are exactly the components in (3): every root has constant sign on a component, and different full chambers have different root signs. A change of marking in $\Gamma(P)$ fixes every vector of $C$ and therefore @{term:def:group-orbit/preserves} each intersection with $C$ under transport. In particular its @{term:def:hsd-period-domain/period} @{term:def:group-orbit/stabilizer} cannot identify distinct components. This proves (3) for geometric points, without taking a quotient by $O(P)$.

For fixed very irrational $h$ the marked quasipolarized space is smooth, with an étale @{term:def:period-map/period-map} whose @{term:def:fiber-over-point/fiber} is a torsor under the @{term:def:weyl-group} of the transverse algebraic roots. Its @{term:def:lattice-polarization-k3/ample} locus is isomorphic to $B$ [@AE25, Theorem 4.7 and Corollary 4.8]. The change-of-marking quotient gives (1) [@AE25, Theorem 4.22; @BBV25, Theorems 5.5–5.6]. The restriction to the @{term:def:lattice-polarization-k3/ample} locus is essential: the quasipolarized stack is the quotient of the marked quasipolarized space, not in general the quotient of $\Omega_T$.

The small-cone decomposition is locally finite and the @{term:def:lattice-polarization-k3/ample} condition is constant within a @{term:def:small-cone-k3} for a fixed surface of the prescribed embedding type [@AE25, Propositions 4.14 and 4.17]. Thus the condition for $h_i$ is equivalent to ampleness of any one integral class in that @{term:def:small-cone-k3}, an open condition on families. Every full chamber meeting $C$ contains a @{term:def:small-cone-k3}, since its intersection with $C$ is open, the small-cone [walls]{.other-sense} are locally finite, and each @{term:def:small-cone-k3} is disjoint from every eligible root @{term:not:hyperbolic-polytope-setting/mirror}. The fixed-vector charts therefore cover the functor in (2).

At a @{term:def:hsd-period-domain/period} of $B$, the chambers containing $h_i$ and $h_j$ coincide precisely when no algebraic root separates the two vectors. Roots in $P$ cannot separate them, and no algebraic root is perpendicular to $P$. A separating algebraic root has nonzero projections $\beta_P\in P^\vee$ and $\beta_T\in T^\vee$, each of negative square, since the first projection is perpendicular to a positive vector of $C$ and the second to the @{term:def:hsd-period-domain/period}'s positive two-plane. Conversely a root in the union defining $B_{ij}$ is algebraic on $H_{\beta_T}$ and separates $h_i$ and $h_j$. No endpoint is on a root @{term:not:hyperbolic-polytope-setting/mirror} by very irrationality and the definition of $B$. This proves the overlap formula.

The union in that formula is locally finite. The separating projection $\beta_P$ has $-2<\beta_P^2<0$ and is perpendicular to some point of the compact segment joining $h_i$ and $h_j$ in the @{term:not:reflection-groups-sign-convention/positive-cone}. Negative definiteness on the perpendicular spaces, uniformly over the segment, bounds its @{term:def:euclidean-structure/euclidean} @{term:not:lattice-basic-invariants}. For $\beta_T$, whose square also lies in $(-2,0)$, the same argument over any compact family of positive two-planes in $\Omega_T$ bounds its @{term:def:euclidean-structure/euclidean} @{term:not:lattice-basic-invariants} when its hyperplane meets that family. Both @{term:def:metric-dual/dual-lattices} are discrete, so only finitely many pairs of projections contribute on a compact subset. Every such hyperplane is proper, hence $B_{ij}$ is open dense in $B$.

The charts represent the corresponding marked open subfunctors, and the universal marked families agree on their overlaps by the fine marked moduli property [@AE25, Theorem 4.7]. Their unique marked @{term:def:isomorphism-of-objects/isomorphisms} satisfy the cocycle condition. Gluing therefore represents the entire marked functor. The action of $\Gamma(P)$ fixes the @{term:def:lattice-polarization-k3/polarization} @{term:def:lattice/lattice} pointwise, so each chart is invariant and the action on each chart is its restriction action on $B$. Forgetting the full marking gives the quotient in (2). Restriction to a @{term:def:hsd-period-domain/period} component gives the stated @{term:def:group-orbit/stabilizer} and component convention.

If two distinct points lie over $z$, their chart neighborhoods meet over the dense intersection $B_{ij}$ and cannot be separated. A map to a separated analytic space restricts to maps from the copies of $B$ agreeing on the dense open overlaps. These restrictions agree everywhere by separatedness and reducedness, so they define the unique map from $B$. For the coarse quotient the common restriction is $\Gamma_P$-invariant and descends to the analytic quotient. This proves (4).
:::

For @{term:def:rank-of-free-module/rank} one there is only one positive ray in the chosen positive component, and every positive vector lies in the same @{term:def:small-cone-k3}. Thus the two @{term:def:lattice-polarization-k3/ample} predicates have the same @{term:def:hsd-period-domain/period} presentation in @{term:def:rank-of-free-module/rank} one. In higher @{term:def:rank-of-free-module/rank} they can differ [even]{.other-sense} over the open root complement [@AE25, Remarks 4.3, 4.10 and 4.24]. The following calculations determine the chamber @{term:def:fiber-over-point/fibers} in explicit embedding types.

::: {.proposition #prop:un-ample-period-fibers title="Ample period fibers for $U(n)$"}

For $n\geq2$, fix a @{term:def:primitive-embedding} $P=U(n)\hookrightarrow\Lambda_{\mathrm{K3}}$ with @{term:def:based-module} $e,f$, $e^2=f^2=0$, $(e,f)=n$, and take $C=\{xe+yf:x,y>0\}$. Let $\gamma:A_P\to A_T$ be the discriminant anti-isometry of unimodular gluing, so $\Lambda_{\mathrm{K3}}\subset P^\vee\oplus T^\vee$ is defined by the graph of $\gamma$.
For $z\in B$, set
$$
S_z=\Bqty{\frac vu:
\begin{array}{l}
u,v\in\mathbb Z_{>0},\ uv<n,\ \exists w\in T^\vee\cap z^\perp,\\
w^2=-2+\frac{2uv}{n},\quad
[w]=\gamma\bqty{\frac{-ve+uf}{n}}
\end{array}}.
$$
The @{term:def:fiber-over-point/fiber} of $\mathcal F_C$ over the [arithmetic]{.other-sense} @{term:def:hsd-period-domain/period} class of $z$ has exactly $1+|S_z|$ geometric @{term:def:isomorphism-of-objects/isomorphism} classes, and
$$
1+|S_z|\leq 1+\sum_{m=1}^{n-1}2^{\omega(m)},
$$
where $\omega(m)$ counts distinct prime divisors. The @{term:def:fiber-over-point/fiber} outside $B$ is empty.
:::

::: {.proof proves="prop:un-ample-period-fibers"}

The @{term:def:lattice/lattice} $P$ has no roots because its squares are multiples of $2n$. For a root $\beta\in N_z$ whose hyperplane meets $C$, change its sign so that $u=(\beta,e)>0$ and $v=-(\beta,f)>0$. Write its @{term:def:orthogonal-complement/orthogonal} projections as
$$
\begin{aligned}
p&=\frac{-ve+uf}{n}, & p^2&=-\frac{2uv}{n},\\
w&=\beta-p, & w^2&=-2+\frac{2uv}{n}.
\end{aligned}
$$
Primitivity and the absence of roots in $P$ imply $w\ne0$. Since $N_{z,\mathbb R}\cap T_{\mathbb R}$ is @{term:def:definiteness/negative-definite}, $uv<n$ (cf. [@AE25, Example 4.12]). The discriminant-graph condition is precisely integrality of $p+w$ in the unimodular @{term:def:overlattice}. Conversely a pair $p,w$ satisfying these conditions yields an algebraic root with [wall]{.other-sense} $x/y=v/u$. Projectivizing $C$ thus gives the positive interval cut by the distinct slopes in $S_z$. The count follows from @thm:k3-ample-period-chamber-gluing(3). Each eligible slope has a unique coprime pair of positive numerator and denominator with product $m<n$. The number of coprime ordered factorizations of $m$ is $2^{\omega(m)}$, obtained by assigning each prime power of $m$ to exactly one factor.
:::

::: {.example #ex:u2-ample-period-two-point title="Two ample $U(2)$-polarizations with the same period"}

In $\Lambda_{\mathrm{K3}}=U^{\oplus3}\oplus E_8(-1)^{\oplus2}$ with @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} $e_i,f_i$, embed $U(2)$ by $e=e_1+e_2$, $f=f_1+f_2$. Set $\delta=e_1-f_1$ and $N=\langle e,f,\delta\rangle$. In this @{term:def:based-module}
$$
\operatorname{Gram}(N)=
\begin{pmatrix}0&2&-1\\2&0&1\\-1&1&-2\end{pmatrix},
\qquad
\det N=4,\qquad
N\cap T=\mathbb Z(2\delta-e+f).
$$
The last generator has square $-4$. Both $P$ and $N$ are @{term:def:saturation/primitive}: the coefficients of a rational combination $ae+bf+c\delta$ in the first two @{term:def:hyperbolic-plane/hyperbolic-planes} are $(a+c,b-c,a,b)$, and integrality forces $a,b,c$ to be integers. The projection of $\delta$ to $P_{\mathbb Q}$ has square $-1$ and its transverse projection also has square $-1$, so $N$ has @{term:def:signature} $(1,2)$.

Choose a very general @{term:def:hsd-period-domain/period} of $\Omega_{N^\perp}$. The @{term:def:hsd-period-domain/domain} is nonempty by @{term:def:signature} $(2,17)$, and outside the countably many proper extra algebraic hyperplanes, primitivity gives $N_z=N$. @{term:def:hsd-period-domain/initial-period} surjectivity realizes this @{term:def:lattice/lattice} as the @{term:not:k3-automorphism-data/neron-severi-lattice}\ [@AE25, Theorem 3.12]. There are no transverse roots. By @prop:un-ample-period-fibers only the pair $u=v=1$ is eligible, and $\delta$ gives the [wall]{.other-sense} $x=y$. The @{term:def:fiber-over-point/fiber} therefore has exactly two points, [even]{.other-sense} after quotienting by the pointwise marking @{term:def:group-orbit/stabilizer}.

In fact for this embedding, put $w_0=\delta-(e-f)/2\in T^\vee$, so $w_0^2=-1$ and $2w_0\in T$. Over $B$ the two-point @{term:def:fiber-over-point/fibers} occur exactly on
$$
B\cap\bigcup_{\substack{w\in T^\vee,\ w^2=-1\\[w]=[w_0]\in A_T}}H_w .
$$
Every root normalized as in @prop:un-ample-period-fibers has $P$-projection $(-e+f)/2$; subtracting $-\delta$ shows that its transverse projection is congruent to $-w_0$ modulo $T$. Conversely $(-e+f)/2+w$ for any such $w$ differs from $-\delta$ by a vector of $T$, and has square $-2$. Since $[w_0]=[-w_0]$, this is precisely the discriminant-class condition. Off the indicated union the @{term:def:fiber-over-point/fiber} has one point.
:::

::: {.proposition #prop:un-ample-wall-realization title="Realizing wall slopes for $U(n)$"}

For $n\geq2$, fix the @{term:def:primitive-embedding} $P=U(n)$ defined by $e=e_1$ and $f=nf_1+e_2$. Every slope $v/u$ with $u,v\in\mathbb Z_{>0}$ coprime and $uv<n$ occurs on $B$.

More precisely, put $\delta=uf_1-vf_2+e_3-f_3$, $N=P+\mathbb Z\delta$ and $w=\delta-(-ve+uf)/n$. At a very general @{term:def:hsd-period-domain/period} of $\Omega_{N^\perp}$, the set of slopes is
$$
\Bqty{\frac{v'}{u'}:
\begin{array}{l}
c\in\mathbb Z,\quad 0<c^2(n-uv)<n,\quad 1\leq u',v'<n,\\
u'\equiv cu\pmod n,\quad v'\equiv cv\pmod n,\quad
u'v'=n-c^2(n-uv)
\end{array}}.
$$
:::

::: {.proof proves="prop:un-ample-wall-realization"}

The coefficients at $e_3,e_2,e_1$ recover in that order the coefficients of $\delta,f,e$ in any rational combination, proving primitivity of $P$ and $N$. We have
$$
\begin{aligned}
\delta^2&=-2, &(\delta,e)&=u, &(\delta,f)&=-v,\\
w^2&=-2(n-uv)/n,\qquad&
N\cap T&=\mathbb Z(nw), &(nw)^2&=-2n(n-uv).
\end{aligned}
$$
Indeed $Ae+Bf+c\delta\in T$ is equivalent to $nB=-cu$ and $nA=cv$, which force $n\mid c$ by coprimality of $u,v$. Since $(nw)^2\leq-4$, there are no transverse roots at a very general @{term:def:hsd-period-domain/period} with $N_z=N$, obtained as in @ex:u2-ample-period-two-point since $N$ has @{term:def:signature} $(1,2)$. The root $\delta$ realizes the prescribed slope.

Normalize the sign of any root $Ae+Bf+c\delta$ meeting $C$ as in @prop:un-ample-period-fibers. Its pairings are $u'=nB+cu>0$ and $v'=-nA+cv>0$, and its transverse projection is $cw$. Substituting into the square identity gives
$$
-\frac{2u'v'}{n}-\frac{2c^2(n-uv)}{n}=-2.
$$
Thus $0<c^2(n-uv)<n$ and $1\leq u',v'<n$. For each such $c$ there is at most one candidate pair in that range, determined by the two residues. Conversely the congruences recover integral $A,B$ and the product identity guarantees a root. Counting distinct ratios gives the [exact]{.other-sense} set of slopes at this @{term:def:hsd-period-domain/period}.
:::

::: {.example #ex:u7-ample-period-three-point title="Three ample pairs on a single Heegner hyperplane"}

Use @prop:un-ample-wall-realization with $n=7,u=2,v=3$. Then
$$
\operatorname{Gram}(N)=
\begin{pmatrix}0&7&2\\7&0&-3\\2&-3&-2\end{pmatrix},
\quad
\det N=14,\quad
N\cap T=\mathbb Z(7w),\quad (7w)^2=-14 .
$$
Only $c=\pm1,\pm2$ are eligible. For $c=1,-1,2,-2$ the candidate pairs $(u',v')$ are respectively $(2,3),(5,4),(4,6),(3,1)$. The product condition $u'v'=7-c^2$ leaves $(2,3)$ and $(3,1)$, corresponding to the roots $\delta$ and $-e+f-2\delta$. The [walls]{.other-sense} have slopes $3/2$ and $1/3$; their transverse projections $w$ and $-2w$ define the same @{term:def:hsd-period-domain/period} hyperplane. Thus at a very general point of $H_w$ the @{term:def:fiber-over-point/fiber} has exactly three geometric @{term:def:isomorphism-of-objects/isomorphism} classes of @{term:def:lattice-polarization-k3/ample} $U(7)$-labelled @{term:def:k3-surface/k3-surfaces}. The number of distinct @{term:def:hsd-period-domain/period} hyperplanes alone does not determine the @{term:def:fiber-over-point/fiber} cardinality.
:::

::: {.example #ex:anisotropic-ample-period-infinite title="An infinite ample fiber and a Pell equation"}

In the same K3 @{term:def:lattice/lattice} take
$$
\begin{aligned}
u&=e_1+2f_1,& v&=e_2-4f_2,& \delta&=2f_2+e_3-f_3,\\
P&=\langle u,v\rangle,& N&=\langle u,v,\delta\rangle .
\end{aligned}
$$
The Gram matrices and determinant are
$$
\operatorname{Gram}(P)=\operatorname{diag}(4,-8),\qquad
\operatorname{Gram}(N)=
\begin{pmatrix}4&0&0\\0&-8&2\\0&2&-2\end{pmatrix},
\qquad \det N=48.
$$
The coefficients at $e_1,e_2,e_3$ show that $P$ and $N$ are @{term:def:saturation/primitive}. Put $w=\delta+v/4\in T^\vee$. Then $w^2=-3/2$ and the orthogonality equations give
$$
N\cap T=\mathbb Z(4w)=\mathbb Z(4\delta+v),\qquad (4w)^2=-24 .
$$
The positive component $C=\{xu+yv:x>0,\ |y|<x/\sqrt2\}$ is a full @{term:def:weyl-chamber}, since $P$ has no roots. At a very general @{term:def:hsd-period-domain/period} of $\Omega_{N^\perp}$ we have $N_z=N$ as in @ex:u2-ample-period-two-point, since $N$ has @{term:def:signature} $(1,2)$. In particular the @{term:def:hsd-period-domain/period} is in $B$.

A root $\beta=au+bv+c\delta$ meeting $C$ has negative $P$-projection, whose square is $-2+3c^2/2$. Therefore $c=\pm1$ (the value $c=0$ is excluded by rootlessness of $P$). Change sign to take $c=1$. The root-square identity and [wall]{.other-sense} equation become
$$
\begin{aligned}
a^2&=2b^2-b,\\
t^2-8a^2&=1,\quad t=4b-1\equiv-1\pmod4,\\
y/x&=2a/t.
\end{aligned}
$$
Conversely every such Pell solution gives a root with negative $P$-projection, hence a [wall]{.other-sense} in $C$.

The Pell generator theorem is classical [@IR98, §17.5]; see also the formal statement [`Pell.IsFundamental.eq_zpow_or_neg_zpow`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Pell.html#Pell.IsFundamental.eq_zpow_or_neg_zpow). The following is a direct proof for this particular [arithmetic]{.other-sense} equation, not a formal verification of the geometric argument. Write $\varepsilon=3+\sqrt8$. The norm-one elements $t+a\sqrt8$ are exactly $\pm\varepsilon^k$ for $k\in\mathbb Z$: if $\alpha=t+a\sqrt8>0$ has [norm]{.other-sense} one, multiply it by a suitable integral power of $\varepsilon$ to obtain $\eta=p+q\sqrt8$ with $1\leq\eta<\varepsilon$. Then $p=(\eta+\eta^{-1})/2\in[1,3)$ is integral. The value $p=2$ is impossible since it would give $8q^2=3$, and $p=1$ forces $q=0$. Negative norm-one elements follow by multiplication by $-1$. Each solution has [odd]{.other-sense} $t$, so exactly one common sign of its two coefficients gives $t\equiv-1\pmod4$. The [wall]{.other-sense} slopes are consequently
$$
r_k=\frac{1}{\sqrt2}
\frac{\varepsilon^k-\varepsilon^{-k}}{\varepsilon^k+\varepsilon^{-k}},
\qquad k\in\mathbb Z .
$$
They are strictly increasing with limits $-1/\sqrt2$ and $1/\sqrt2$ at the two ends. The restricted root arrangement therefore has precisely the [projective]{.other-sense} chamber intervals $(r_k,r_{k+1})$. By @thm:k3-ample-period-chamber-gluing(3), the @{term:def:lattice-polarization-k3/ample} @{term:def:fiber-over-point/fiber} at this very general @{term:def:hsd-period-domain/period} consists of countably infinitely many geometric @{term:def:isomorphism-of-objects/isomorphism} classes, indexed by $\mathbb Z$. At every @{term:def:hsd-period-domain/period} of $H_w\cap B$ the displayed roots are still algebraic, so the @{term:def:fiber-over-point/fiber} is infinite there as well, though additional roots can subdivide the intervals. Infinite small-cone decompositions and infinite @{term:def:fiber-over-point/fibers} for the large-chamber @{term:def:lattice-polarization-k3/ample} predicate are discussed in [@AE25, Example 4.13, Proposition 4.14 and Remark 4.24].
:::

::: {.corollary #cor:k3-large-chamber-not-quasicompact title="Failure of quasi-compactness for the large-chamber ample moduli"}

For the anisotropic $P$ and $C$ of @ex:anisotropic-ample-period-infinite, the algebraic moduli stack of @{term:def:saturation/primitive} $P$-polarizations satisfying the @{term:def:lattice-polarization-k3/ample} predicate of @def:lattice-polarization-k3 over $\mathbb C$ is not quasi-compact, [even]{.other-sense} on the fixed embedding-type locus. Its coarse algebraic space is not quasi-compact either.
:::

::: {.proof proves="cor:k3-large-chamber-not-quasicompact"}

For the choice of allowed @{term:def:ample-line-bundle/ample-classes} $C$, the algebraic moduli stack is locally of finite type and quasi-separated, with finite inertia; its @{term:def:saturation/primitive} locus is open [@BBV25, Lemma 2.10, Theorem 2.11 and Proposition 2.12]. It has the Zariski open cover by the conditions $j(h)$ @{term:def:lattice-polarization-k3/ample} for $h\in C\cap P$. Each of these opens contains at most one point of the infinite @{term:def:fiber-over-point/fiber} in @ex:anisotropic-ample-period-infinite, since $h$ either lies on a [wall]{.other-sense} or belongs to one of its chamber intervals. Consequently no finite subfamily covers the stack, or its fixed embedding-type locus. The coarse @{term:def:cells/morphism} induces a homeomorphism on underlying topological spaces [@BBV25, §2.4], yielding the same conclusion for the coarse space. In particular these spaces need not be of finite type over $\mathbb C$.
:::
