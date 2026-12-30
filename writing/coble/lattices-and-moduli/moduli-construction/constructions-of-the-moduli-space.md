# Constructions of the moduli space {#sec-moduli-construction}

$$
\begin{aligned}
\fen &= \bD(\ten)/\Gamma_\En &
\fentwo &= \bD(\ten)/\gent \\
F^K_{\En} &= \bD(\ten)/\Gamma^K_{\En} \\
\fco &= \bD(T_\Co) / \Gamma_\Co &
F_{\Co, 2} &= \bD(T_\Co)/\Gamma_{\Co, 2}
\end{aligned}
$$

where

$$
\begin{aligned}
\gent &= \rho_{\ten}^{-1}\qty{\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})} \iscontainedin \Orth(\ten) \\
\Gamma_\En &= \widetilde\Orth^+(\ten) = \Orth^+(\ten)^* = \Orth^+(\ten)\intersect\discriminantkernel{\ten}, \qquad \Gamma^K_{\En} = \Orth(\ten) \\
\Gamma_\Co &= \text{the monodromy group of the VHS on the universal family over } \mcM_\Co \\
\Gamma_{\Co, 2} &= \text{the monodromy group of the universal degree-$2$ Coble cover family} \\
R_{\gent} &= \text{the image of } \Stab_{\gent}(\delta) \text{ in } \Orth(\delta^{\perp\ten}) = \Orth(T_\Co), \quad \delta^2 = -2 \\
F_{\Nod} &= \bD(T_\Nod)/\Orth^+(T_\Nod)^*
\end{aligned}
$$

These $F$'s are @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotients. The notation $\mcM_\Co$ in their monodromy definitions means the analytic cover stack $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor; the degree-two @{term:def:group/group} uses $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ of @def:coble-family-degree-two. Their objects retain the double cover and its deck @{term:def:endomorphism-monoid/involution}, and the superscript $\mathrm{cl}$ requires a classical plane presentation without choosing one. The forgetful maps to the intrinsic surface stacks $\mathcal C^{\mathrm{an}}$ and $\mathcal C_2^{\mathrm{an},\mathrm{cl}}$ are the deck $\mu_2$-gerbes of @lem:coble-moduli-functor-stack and @prop:coble-relative-picard-cohomology.

Here $\rho_{\ten}$ is the @{term:def:discriminant-rep/discriminant-representation}; the displayed factors preserve the two indicated discriminant summands (@def:gamma-co-groups; @prop:sterk-group-identification). The notation $\tdp$ means the $(-1)$-eigenlattice of $I_\dP$ [@AEGS25, Def. 2.3], and $\eta\colon T_\Co\injects\ten$ is the embedding of @lem:primitive_embedding_eta. The intersection notation $\Orth(\ten)\cap\Orth(\tdp)$ in the cited @{term:def:period-map/period} construction denotes the common ambient K3 isometries through their restriction @{term:def:codomain-of-a-map/image}; the two abstract @{term:def:lattice-isometries/orthogonal-groups} are not being embedded canonically in $\Orth(\lkt)$.
The quotient $F^K_{\En} = \bD(\ten)/\Gamma^K_{\En}$, with $\Gamma^K_{\En} = \Orth(\ten)$ the @{term:def:group/group} $\Gamma_{\mathrm{Enr}}$ of [@AEGS25, Def. 2.6], has two $0$-cusps $(10,10,0)_1$, $(10,8,0)_1$ and two $1$-cusps $(8,8,0)_0$, $(8,6,0)_0$ [@AEGS25, §3.2, Fig. 3]. The quotient $\fentwo = \bD(\ten)/\gent$, with $\gent = \Gamma^K_{\En}\intersect\Gamma_{\dP}$, has five $0$-cusps [@AEGS25, §3]. Throughout, $\Gamma_\En$ denotes the @{term:conv:stable-subgroup/stable} @{term:def:group/group} $\widetilde\Orth^+(\ten)$, also written $\Orth^+(\ten)^*$ (@def:gamma-co-groups, @sec-heegner-line, @thm:normalization, @def:gamma-co-en).
The @{term:def:group/group} $\Gamma_\Co$ is the @{term:def:transport-and-monodromy/monodromy-group} of the VHS on the @{term:def:classifying-object/universal-family} over the moduli stack $\mcM_\Co$ (@def:coble-moduli-functor, @def:gamma-co-groups(1)), and $\fco = \bD(T_\Co)/\Gamma_\Co$; the @{term:def:base-scheme/base} $B=V/\PGL_3$ of @def:coble-family-unpolarized carries a family whose @{term:def:transport-and-monodromy/monodromy-group} is $\Gamma_\Co(B)$ (@def:gamma-co-groups(1)), and the @{term:def:cells/morphism} $B\to\mcM_\Co$ it induces carries $B$ into the open classical substack, is not full and is not @{term:def:injective-map/injective} on @{term:def:isomorphism-of-objects/isomorphism} classes, so it is not an @{term:def:equivalence-of-objects} (@prop:coble-plane-model-comparison(1)--(3)); by @prop:d2a-family-is-universal-nowhere it is universal over no open substack of $\mcM_\Co$.

The objects and local systems are those of @sec-coble-families-d2. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient for the polarized @{term:def:group/group} is the normalization of the corresponding Heegner divisor, not the @{term:def:base-scheme/base} of every degree-two family (@lem:d2-degree-two-base).
The universal cover-stack monodromy is $\Gamma_\Co=\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The labelled presentation has @{term:def:group/group} $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$, and the unlabelled presentation has @{term:def:group/group} $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, with relative @{term:def:index} $10!$ (@thm:gamma-co-sextic-group). Neither presentation realizes the whole universal @{term:def:codomain-of-a-map/image}. The equality of the labelled @{term:def:group/group} with the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} remains a separate question (@qst:gamma-co-sign-is-realised).
The @{term:def:group/group} $\Gamma_{\Co,2}$ of the classical degree-two cover stack $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ is $R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The full restricted Enriques @{term:def:group/group} $R_{\gent}=\bar\rho^{-1}(P)$ also contains a component-reversing @{term:def:reflection-in-a-vector/reflection} (@thm:coble-monodromy-versus-enriques(2)), so it is twice as large.
The @{term:conv:stable-subgroup} $\widetilde\Orth^+(T_\Co)$ is the @{term:def:kernel-cokernel} of the action on $A_{T_\Co}$ of each of the @{term:def:group/groups} $\Gamma^{\mathrm{Hdg}}_\Co$ and $\Gamma^\theta_\Co$ of @sec-gamma-co-comparison, and both inclusions are [strict]{.other-sense}, of @{term:def:index} $\abs{W(E_8)} = 696\,729\,600$ (@prop:gamma-co-heegner-strict, @prop:theta-co-index).

::: {#rmk:coble-arithmetic-group-description .remark title="The group $\Gamma_{\Co,2}$, explicitly"}
The actual monodromy is $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)=\bar\rho^{-1}(P)\cap\Orth^+(T_\Co)$, of @{term:def:index} $134\,912$ in the full @{term:def:lattice-isometries} and $67\,456$ in its positive subgroup. See @thm:gamma-co-is-the-stack-monodromy and @thm:coble-monodromy-versus-enriques.
:::

\begin{tikzcd}[column sep=large, row sep=large]
F_{\mathrm{Co},2}
  \arrow[r]
  \arrow[d] &
F_{\mathrm{En},2}
  \arrow[r]
  \arrow[d] &
F_{(2,2,0)}
  \arrow[r, hook] &
F_4 \\
F_{\mathrm{Co}}
  \arrow[r] &
F^K_{\mathrm{En}}
\end{tikzcd}

The tower relates the degree-two @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients $F_{\Co,2}$ and $\fentwo$, the full Coble and Enriques @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients $\fco$ and $F^K_\En$, and the degree-$(2,2,0)$ K3 quotient $\fttz\injects F_4$. The lower-right term is $F^K_\En=\bD(\ten)/\Orth^+(\ten)$, using @def:type-iv-period-domain. The inclusion $\gent\cap\Orth^+(\ten)\subseteq\Orth^+(\ten)$ gives the displayed Enriques forgetful map. The stable-group quotient $\fen$ instead maps to $\fentwo$, because $\widetilde\Orth^+(\ten)\subseteq\gent\cap\Orth^+(\ten)$ by @prop:sterk-group-identification(2); it is not the @{term:def:codomain-of-a-map/target} of this forgetful map.
The Coble forgetful @{term:def:hsd-arithmetic-subgroup/arithmetic} map is $F_{\Co,2}\to F_\Co$, in this direction: the actual @{term:def:group/group} inclusion is $R_{\gent}\cap\Orth^+(T_\Co)\subset\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. Its finite generic @{term:def:degree-of-finite-morphism/degree} is $67\,456$, since the common central @{term:def:projective-action/projective} @{term:def:kernel-cokernel} $\{\pm\id\}$ belongs to both @{term:def:group/groups}. The inverse-direction quotient map induced by the identity of the @{term:def:codomain-of-a-map/domain} does not exist. This is a statement about @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients; the forgetful @{term:def:cells/morphism} of the actual smooth moduli stacks need not be identified with the whole finite map.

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

## The Horikawa model

::: {.proposition #prop:horikawa-model title="The Horikawa model"}

Let $Y = \PP^1\times\PP^1$ with the @{term:def:endomorphism-monoid/involution} $\tau(x,y) = (-x,-y)$, and let $B\in\abs{-2K_Y}$ be a $\tau$-invariant divisor with at worst ADE singularities that does not pass through the four points with $x, y\in\theset{0,\infty}$ fixed by $\tau$.

1. The double cover $\pi\colon X\to Y$ branched in $B$ is a K3 model with at worst rational double points and a del Pezzo @{term:def:endomorphism-monoid/involution} $\idp$ such that $Y = X/\idp$. The @{term:def:endomorphism-monoid/involution} $\tau$ lifts to a fixed-point-free @{term:def:endomorphism-monoid/involution} $\ien$ of $X$ that @{term:def:commutative-diagram/commutes} with $\idp$, and the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of $Z = X/\ien$ is an @{term:def:enriques-surface} (see [@AEGS25, §2.1]).
2. Certain mildly singular $\tau$-invariant equations $f(x,y)$ of bidegree $(4,4)$ that vanish at a torus-fixed point give singular Coble models as $\ZZ/2$ quotients of @{term:def:nodal-k3-surface/nodal-k3-surfaces} (see [@AEGS25, §2.1; @Hor77]).
3. There is a unique $(-2)$-vector $\alpha\in\ten$ modulo $\Orth(\ten)$. The @{term:def:codomain-of-a-map/image} $\Delta$ of the @{term:not:hyperbolic-polytope-setting/mirror} $\alpha^\perp$ in $\bD(\ten)/\Orth(\ten)$ generically parametrizes quotients of @{term:def:nodal-k3-surface/nodal-k3-surfaces} by an @{term:def:endomorphism-monoid/involution} that fixes a node. These are rational Coble models with a $\tfrac14(1,1)$ singularity [@AEGS25, §2.3].
:::

::: {.proof}
The branch has class $-2K_Y$ and avoids the fixed points.
The argument of @prop:k3-cover-p1xp1-involutions gives the two commuting sign changes and excludes fixed points of $\ien$.
At an ADE point of the branch the double cover has a rational double point.
Its crepant resolution still has trivial @{term:def:canonical-bundle} and irregularity zero.
The branch singularities occur in pairs interchanged by $\tau$, so the lifted action is @{term:def:free-group-action/free} on the resolution too.
Its smooth quotient is Enriques.

Now let the branch have an @{term:def:nodal-curve} at one fixed point and be smooth elsewhere, avoiding the remaining three corners as in [@AEGS25, §2.1].
In local coordinates its double cover is an $A_1$ singularity, with $\ien$ negating the two [base]{.other-sense} coordinates and the covering coordinate.
On the quadratic @{term:def:closed-cone/cone} $ab=c^2$ this is induced via $(a,b,c)=(u^2,v^2,uv)$ by $(u,v)\mapsto(iu,iv)$.
The quotient therefore has type $\tfrac14(1,1)$.
Resolving the node upstairs gives an @{term:def:endomorphism-monoid/involution} fixing the exceptional conic pointwise.
Its quotient is smooth, with branch curve of square $-4$.
The double-cover formula gives the anti-bicanonical class, and the quotient is the Coble model of [@AEGS25, §2.3].
The @{term:cons:lefschetz-periods} has square $-2$.
Transitivity from @prop:enriques-period-domain identifies the @{term:def:codomain-of-a-map/images} of its @{term:not:hyperbolic-polytope-setting/mirrors}, giving a single divisor.
:::

## Period domains

The K3 cover gives the @{term:def:period-map/period-map} to the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of the nine-dimensional type-IV @{term:def:hsd-period-domain/domain} of $T_\Co$.
Let $\lkt = U^3 \oplus E_8^2$ be the [canonical]{.other-sense} K3 @{term:def:lattice/lattice}.

::: {.definition #def:type-iv-period-domain title="Type IV period domain and its arithmetic quotients" defines="$\Omega_T$; b-d-t|$\bD(T)$; b-d-t-gamma|$\bD(T)/\Gamma$; orth-plus-t-star|$\Orth^+(T)^*$"}

Let $T$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$ with $n\geq1$, and let @{term:def:type-iv-period-domain} be the set of @def:period-component-character.
It has two connected components.
Fix one of them and call it $\bD(T)$.
By @prop:period-spinor-character, the @{term:def:group/group} $\Orth^+(T)$ of @def:lattice-spinor-kernels is the @{term:def:group-orbit/stabilizer} of $\bD(T)$ in $\Orth(T)$.
For a subgroup $\Gamma\iscontainedin\Orth(T)$, write
$$
\bD(T)/\Gamma\definedas\bD(T)/\qty{\Gamma\intersect\Orth^+(T)},
\qquad
\Orth^+(T)^*\definedas\Orth^+(T)\intersect\discriminantkernel{T}.
$$
:::

::: {.lemma #lem:period-quotient-full-domain title="Quotients of the full period domain"}

In the notation of @def:type-iv-period-domain, let $\Gamma\iscontainedin\Orth(T)$ contain an element that exchanges the two components of $\Omega_T$.
Put $\Gamma^+=\Gamma\cap\Orth^+(T)$. The inclusion $\bD(T)\injects\Omega_T$ induces the quotient identification
$$
\bD(T)/\Gamma^+\iso\Omega_T/\Gamma.
$$
In particular $\Orth^+(T)$ has @{term:def:index} two in $\Orth(T)$.
:::

::: {.proof}

Let $g\in\Gamma$ exchange the two components.
Every $\Gamma$-orbit in $\Omega_T$ meets $\bD(T)$: a point of the other component is mapped into $\bD(T)$ by $g$.
Let $x,y\in\bD(T)$ and $\gamma\in\Gamma$ with $\gamma x=y$.
The isometry $\gamma$ is a homeomorphism of $\Omega_T$, so it maps the component $\bD(T)$ of $x$ onto the component of $y$, which is $\bD(T)$.
Hence $\gamma\in\Gamma^+$, and the map of @{term:def:group-orbit/orbit} sets is @{term:def:injective-map/injective}. More precisely the action groupoid of $\Gamma^+$ on $\bD(T)$ is the full subgroupoid of the $\Gamma$-action groupoid on $\Omega_T$ meeting every @{term:def:group-orbit/orbit}, so it induces the same quotient and an @{term:def:equivalence-of-objects} of quotient stacks.
The last statement is the case $\Gamma=\Orth(T)$: the component character $\Orth(T)\to\theset{\pm1}$ of @def:period-component-character is surjective, and its @{term:def:kernel-cokernel} is $\Orth^+(T)$.
:::

If $T$ has an @{term:def:orthogonal-sum/orthogonal} summand $U$, then $\Gamma$ contains such an element as soon as it contains $\sigma_U\definedas(-\id_U)\oplus\id_{U^{\perp T}}$.
Indeed $-\id_U=s_{e+f}\circ s_{e-f}$ for a @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} $e,f$ of $U$, the vector $e+f$ is positive and $e-f$ is negative, so $\sigma_U$ is the product of one @{term:def:reflection-in-a-vector/reflection} in a positive vector and one in a negative vector, and @prop:period-spinor-character gives it component character $-1$.
The isometry $\sigma_U$ acts trivially on $A_T$, so it lies in $\discriminantkernel{T}$.

For any primitively embedded @{term:def:lattice/lattice} $S\injects \lkt$, letting $T \definedas S^{\perp \lkt}$, there is a Hodge-theoretic description of the coarse moduli space $F_S$ of $S$-polarized @{term:def:k3-surface/k3-surfaces} given by
$$
F_S \definedas \bD(T)/\Orth^+(T)^*
.
$$

::: {.proposition #prop:type-iv-dimension title="Dimension of a type IV domain"}

Let $T$ be a @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $r$ and @{term:def:signature} $(2, r-2)$.
Then the type IV @{term:def:hsd-period-domain/domain} $\bD(T)$ has complex dimension $r - 2$.
:::

::: {.proof}

The complexification $T_\CC$ has dimension $r$, so $\PP(T_\CC)$ has dimension $r-1$.
The equation $v^2 = 0$ is a single @{term:def:polarization/nondegenerate} quadratic equation and cuts out a smooth quadric hypersurface of dimension $r-2$ inside $\PP(T_\CC)$.
The condition $v\bar v > 0$ is open, so it selects an open subset of that quadric, and $\bD(T)$ is one of its connected components.
:::

::: {.corollary #cor:m-polarized-k3-dimension title="Dimension of $M$-polarized K3 moduli"}

Let $M\injects\lkt$ be a @{term:def:primitive-embedding/primitive} embedding of a @{term:def:lattice/lattice} of @{term:def:signature} $(1, \rank(M) - 1)$ with @{term:def:orthogonal-complement/orthogonal-complement} $T = M^{\perp\lkt}$.
Then
$$
\dim_\CC \bD(T) = \rank(T) - 2 = 20 - \rank(M)
.
$$
For the Coble @{term:def:lattice/lattices} $\rank(S_\Co) = 11$, so $\dim_\CC \bD(T_\Co) = 9$.
:::

::: {.proof}

The K3 @{term:def:lattice/lattice} has @{term:def:rank-of-free-module/rank} $22$ and @{term:def:signature} $(3,19)$. The embedding is @{term:def:primitive-embedding/primitive}, which gives a splitting over $\mathbb{Q}$ and not over $\mathbb{Z}$: $M$ and $T$ span $\lkt\otimes\QQ$ orthogonally, so their @{term:def:rank-of-free-module/ranks} and @{term:def:signature/signatures} add, while $M\oplus T$ has @{term:def:index} $|\det M| = |\det T|$ in $\lkt$ and the integral statement is the gluing $A_M\cong A_T$ rather than a direct sum. @{term:def:orthogonal-sum/initial-orthogonal} decomposition over $\mathbb{Z}$ needs the embedded form to be @{term:def:polarization/perfect} (@thm:orthogonal-decomposition), which $M = S_\Co$ is not: its determinant is $2^{11}$.
@{term:def:rank-of-free-module/initial-ranks} add, so $\rank(T)=22-\rank(M)$.
@{term:def:signature/initial-signatures} add too, by @def:signature applied to the @{term:def:orthogonal-sum} of the two real forms, so if $M$ has @{term:def:signature} $(1,\rank(M)-1)$ then $T$ has @{term:def:signature} $(3-1,\,19-(\rank(M)-1))=(2,\,20-\rank(M))$.
The first @{term:def:index} is $2$, so $T$ is of type IV in the sense of @prop:type-iv-dimension, whose dimension for a type IV @{term:def:lattice/lattice} of @{term:def:signature} $(2,m)$ is $m$; with $m=20-\rank(M)$ that is the displayed dimension.
For $M=S_\Co$ of @{term:def:rank-of-free-module/rank} $11$ the complement has @{term:def:signature} $(2,9)$, giving $\dim_\CC \bD(T_\Co)=9$.
:::

::: {.definition #def:heegner-divisor title="Heegner divisor" defines="$(-2d)$-Heegner divisor; mch-2d|$\mch_{-2d}$"}

Let $N$ be an @{term:def:even-lattice} of @{term:def:signature} $(2, m)$, and let $\bD(N)$ be its @{term:def:hsd-period-domain/period-domain} (@def:type-iv-period-domain).
For $d\in\ZZ$, the @{term:def:heegner-divisor} of $\bD(N)$ is
$$
\mch_{-2d} \definedas \Union_{\delta\in N,\ \delta^2 = -2d} \theset{[\omega]\in\bD(N) \suchthat \omega\cdot\delta = 0}
$$
[@DK13, (3.2)].
:::

::: {.proposition #prop:enriques-nodal-coble-heegner title="Enriques, nodal Enriques and Coble surfaces in the Enriques period domain"}

Let $\ten = U\oplus E_{10}(2)$ be the @{term:def:orthogonal-complement/orthogonal-complement} in $\lkt$ of the @{term:def:pullback-square} $E_{10}(2)$ of the numerical @{term:def:lattice/lattice} of an @{term:def:enriques-surface} to its K3 cover.
The @{term:def:group/group} $\Orth(\ten)$ is the @{term:def:group/group} $\Gamma^K_\En$ of the opening display, and it contains the @{term:def:group/group} $\Orth^+(\ten)^*$ of $\fen$.

1. The @{term:def:period-map/period-point} of the K3 cover of an @{term:def:enriques-surface} does not lie in $\mch_{-2}$.
   The quotient $\bD(\ten)/\Orth(\ten)$ is a normal @{term:def:projective-variety/quasi-projective-variety} of dimension $10$, and $\qty{\bD(\ten)\sm\mch_{-2}}/\Orth(\ten)$ is the moduli space $\mcm_\En$ of @{term:def:enriques-surface/enriques-surfaces} (see [@DK13, §3]).
2. Namikawa (1985, Thm. 2.15 and Prop. 6.2), as recalled in [Gritsenko--Hulek, §3, p. 8](https://arxiv.org/pdf/1502.02723#page=8), distinguishes two $\Orth(\ten)$-orbits of $(-4)$-vectors in $\ten$ by @{term:def:lattice-divisibility/divisibility}.
   The @{term:def:two-elementary-isotropic-types/even} @{term:def:group-orbit/orbit} consists of the vectors $\delta$ of @{term:def:lattice-divisibility/divisibility} two with $\delta^{\perp\ten}\cong T_\Nod = U\oplus\generators{4}\oplus E_8(2)$; let $\mch^{\mathrm{nod}}_{-4}\iscontainedin\mch_{-4}$ be the union of their hyperplanes.
   The divisor $\mcm^{\mathrm{nod}}_\En \definedas \qty{\mch^{\mathrm{nod}}_{-4}\sm\mch_{-2}}/\Orth(\ten)$ parametrizes @{term:def:nodal-enriques-surface/nodal} @{term:def:enriques-surface/enriques-surfaces} by Namikawa's Prop. 6.2.
   The quotient $\bD(T_\Nod)/\Orth(T_\Nod)$ is a @{term:def:projective-variety/quasi-projective-variety} of dimension $9$, and $\mcm^{\mathrm{nod}}_\En$ is birationally isomorphic to it [@DK13, §3, Prop. 3.1].
   The @{term:def:two-elementary-isotropic-types/odd} @{term:def:group-orbit/orbit} has @{term:def:lattice-divisibility/divisibility} one and complement $U(2)\oplus\generators{4}\oplus E_8(2)$; it does not describe the unigonal degree-two quadric-cone presentation. The latter lies over the @{term:def:two-elementary-isotropic-types/even} @{term:def:group-orbit/orbit}, on the polarization-null arrangement of Gritsenko--Hulek, §3, eqs. (9)--(11) and Remark 3.3. This corrects the @{term:def:group-orbit/orbit} identification in [@AEGS25, §2.3, after Def. 2.7]; the [exact]{.other-sense} cone-family monodromy and stable-limit [comparison]{.other-sense} remain separate questions.
3. The quotient $\mch_{-2}/\Orth(\ten)$ is birationally isomorphic to the moduli space $\mcm_\Co$ of @{term:def:coble-surface/coble-surfaces} (@prop:coble-moduli-heegner-divisor).
:::

::: {.proof}
The @{term:def:period-map/period} description and exclusion of the root @{term:not:hyperbolic-polytope-setting/mirrors} are @prop:enriques-period-domain.
The dimension is $12-2$ by @prop:type-iv-dimension, and Baily--Borel gives normality and quasi-projectivity.
The two @{term:def:group-orbit/orbits} and the @{term:def:nodal-curve/nodal} criterion are [@Nam85, Theorem 2.15 and Proposition 6.2].
For the @{term:def:two-elementary-isotropic-types/even} @{term:def:group-orbit/orbit} take $e-f$ in the $U(2)$ summand, with $e\cdot f=2$.
The perpendicular generator $e+f$ has square four and the original $U$ remains.
For the @{term:def:two-elementary-isotropic-types/odd} @{term:def:group-orbit/orbit} take $u-2v$ in $U$ with $u\cdot v=1$.
Its perpendicular generator $u+2v$ has square four and $U(2)$ remains.
This verifies the two complements and gives dimension $11-2$ for the @{term:def:two-elementary-isotropic-types/even} @{term:not:hyperbolic-polytope-setting/mirror} quotient.
The birational identification is [@DK13, Proposition 3.1].

For the @{term:def:closed-cone/cone} model, the two disjoint lifts $C_1,C_2$ of the exceptional section are exchanged.
Their difference has square $-4$ and pairs with every anti-invariant class $t$ by $2(C_1,t)$.
It is @{term:def:saturation/primitive} by evenness, and the @{term:def:metric-dual/discriminant-group} has @{term:def:exponent-of-abelian-group/exponent} two, so the @{term:def:lattice-divisibility/divisibility} is exactly two.
The contracted curves are perpendicular to the @{term:def:numerical-polarization/polarization}.
This places that model on the indicated @{term:def:two-elementary-isotropic-types/even} arrangement.
The remaining divisor is identified in @prop:coble-moduli-heegner-divisor.
:::

The distinction between the two arrangements is developed further in @prop:coble-and-unigonal-heegner-divisors.

::: {#fig-period-domain-hyperplanes .figure}
\input{tikz/fig_type_iv_hsd.tex}

The @{term:def:hsd-period-domain/period-domain} $D_{\ten}$ together with the hyperplanes $v_i^{\perp\ten}$ cut out by vectors $v_i$ of fixed negative @{term:not:lattice-basic-invariants}.
The quotient by $\Orth(\ten)$ of the union $\mch_{-2}$ of the hyperplanes of the vectors of @{term:not:lattice-basic-invariants} $-2$ is birationally isomorphic to $\mcm_\Co$ (@prop:coble-moduli-heegner-divisor).
:::

::: {.proposition #prop:coble-period-domain title="The period domain of Coble surfaces"}

Let $C\iscontainedin\PP^2$ be an @{term:def:irreducible-closed-subset/irreducible} plane sextic with ten nodes $p_1, \ldots, p_{10}$, let $S$ be the blowup of $\PP^2$ at $p_1, \ldots, p_{10}$, and let $X$ be the double cover of $S$ branched along the @{term:def:strict-transform/proper-transform} of $C$.
Let $E_0$ be the @{term:def:pullback-of-divisor/pullback} to $X$ of a line in $\PP^2$, and let $E_1, \ldots, E_{10}$ be the @{term:def:codomain-of-a-map/inverse-images} in $X$ of the exceptional curves over $p_1, \ldots, p_{10}$.

1. $X$ is a @{term:def:k3-surface/k3-surface}, and the classes $e_0, e_1, \ldots, e_{10}$ of $E_0, E_1, \ldots, E_{10}$ span a sublattice of $\Pic(X)$ isometric to
$$
S_\Co \definedas \generators{2}\oplus \generators{-2}^{10} = \latI_{1, 10}(2) = (11, 11, 1)_1 \cong \generators{-2} \oplus E_{10}(2)
.
$$
The @{term:def:lattice/lattice} $S_\Co$ is $2$-elementary of @{term:def:signature} $(1, 10)$ with $A_{S_\Co}\cong(\bZ/2\bZ)^{11}$ [@DK13, §3].
2. The @{term:def:orthogonal-complement/orthogonal-complement} of this sublattice in $H^2(X,\ZZ)\cong\lkt$ is a $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(2, 9)$ with discriminant form $-q_{S_\Co}$ [@DK13, §3; @Nik80, Cor. 1.6.2]. Its @{term:def:isomorphism-of-objects/isomorphism} class is determined by $-q_{S_\Co}$ [@DK13, §3; @Nik80, Thm. 3.6.2], so
$$
T_\Co \definedas S_\Co^{\perp \lkt} = (11, 11, 1)_2 \cong \generators{2} \oplus E_{10}(2)
.
$$
:::

::: {.proof}
The @{term:def:strict-transform/proper-transform} of the sextic is a smooth rational member of $\abs{-2K_S}$.
There is no cubic through the ten nodes by Bézout, and the negative square of the @{term:def:strict-transform} makes it the unique anti-bicanonical member.
Thus @prop:coble-canonical-cover gives the @{term:def:k3-surface/k3-surface}.
@{term:def:pullback-of-divisor/initial-pullback} doubles the diagonal intersection matrix of the line and the ten exceptional classes, so the @{term:def:metric-dual/discriminant-group} and @{term:def:signature} follow immediately.
Before scaling, the @{term:def:characteristic-vector} $K_S$ has square $-1$ and @{term:def:lattice-split/splits} off with @{term:def:even-lattice/even} unimodular complement $E_{10}$.

The invariant integral @{term:def:lattice/lattice} of this @{term:def:endomorphism-monoid/involution} is @{term:def:saturation/primitive}.
It is algebraic since the holomorphic two-form is anti-invariant.
Its one fixed rational curve gives $r=a=11$ by @prop:nikulin-fixed-locus.
It contains $S_\Co$ of the same @{term:def:rank-of-free-module/rank} and discriminant order, so equality holds.
Its perpendicular thus has opposite discriminant form by [@Nik80, Corollary 1.6.2].
The @{term:def:signature} is $(2,9)$ and the parity invariant is one.
The @{term:def:definiteness/indefinite} $2$-elementary classification [@Nik80, Theorem 3.6.2] identifies it with $\generators{2}\oplus E_{10}(2)$, which has exactly these invariants.
:::

::: {.notation #not:coble-classical-moduli-space title="The intrinsic classical Coble period space" defines="$M_\Co$; mcm-co|$\mcm_\Co$; d-cl-un|$D_{\mathrm{cl}}^{\mathrm{un}}$"}

Let $D_{\mathrm{cl}}^{\mathrm{un}}\subset D_{T_\Co}^+$ be the @{term:def:period-map/periods} of K3 covers whose quotient surface admits a plane model with ten distinct @{term:def:nodal-curve/ordinary-nodes}. Use @{term:not:coble-classical-moduli-space} and @{term:not:coble-classical-moduli-space/mcm-co} for the same classical quotient
$$
M_\Co=\mcm_\Co=D_{\mathrm{cl}}^{\mathrm{un}}/\Orth^+(T_\Co).
$$
This is the classical Coble moduli variety of [@DK13, Proposition 3.2], with its identification of geometric points with surface @{term:def:isomorphism-of-objects/isomorphism} classes supplied by @lem:d2a-coble-moduli-quotient. A plane presentation and a labelling of its exceptional curves are not retained.
:::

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

The GIT sentence at the beginning of [@DK13, §3] and its later intrinsic @{term:def:period-map/period} statement require this distinction: ordered configurations modulo projectivities retain a plane presentation. The [comparison]{.other-sense} with surface @{term:def:isomorphism-of-objects/isomorphism} classes forgets that presentation and has additional identifications (@prop:coble-plane-model-comparison).
:::

::: {.remark #rmk:coble-orthogonal-quotient title="The orthogonal quotient of the Coble period domain"}

The quotient $D_{T_\Co}^+/\Orth^+(T_\Co)$ is a normal @{term:def:projective-variety/quasi-projective-variety} of dimension $9$, and the intrinsic classical moduli space $\mcm_\Co$ of @not:coble-classical-moduli-space is isomorphic to an open subset of it (@lem:d2a-coble-moduli-quotient).
:::

::: {.proposition #prop:coble-moduli-heegner-divisor title="The Coble moduli space as a Heegner divisor"}

The @{term:def:lattice/lattice} $T_\Co\cong\generators{2}\oplus E_{10}(2)$ is isometric to the @{term:def:orthogonal-complement/orthogonal-complement} of a $(-2)$-vector in $\ten = U\oplus E_{10}(2)$.
The quotient of the $(-2)$-Heegner divisor $\mch_{-2}$ in $\bD(\ten)$ by $\Orth(\ten)$ is birationally isomorphic to $\mcm_\Co$ [@DK13, §3].
:::

::: {.proof}
Write $u,v$ for @{term:def:isotropic-subspace/isotropic} generators of $U$ with $u\cdot v=1$.
Then $\alpha=u-v$ has square $-2$ and its perpendicular is $\ZZ(u+v)\perp E_{10}(2)$.
This is $T_\Co$ by @prop:coble-period-domain.
By @prop:enriques-period-domain the @{term:not:hyperbolic-polytope-setting/mirrors} form one @{term:def:group-orbit/orbit}.
The @{term:def:lattice/lattice} $\ten$ is obtained from $\ZZ\alpha\perp T_\Co$ by adjoining $(\alpha+u+v)/2$.
In $T_\Co$ with the form divided by two, $u+v$ is a @{term:def:characteristic-vector} and its residue modulo two is unique by unimodularity.
Every isometry of $T_\Co$ therefore @{term:def:group-orbit/preserves} the gluing and extends fixing $\alpha$.
Away from intersections of distinct @{term:not:hyperbolic-polytope-setting/mirrors} the quotient thus agrees with the corresponding open part of the @{term:def:lattice-isometries/orthogonal} quotient of $T_\Co$.
By [@DK13, Proposition 3.2] the classical moduli space is open in this latter quotient, giving the birational identification.
:::

::: {.theorem #thm:coble-moduli-rational title="Rationality of the Coble moduli space"}

Let $\mcm'_{5,\cusp}$ be the moduli space of plane quintics $C$ with a cusp $p$ such that the tangent line $L$ of $C$ at $p$ is tangent to $C$ at a @{term:def:regular-scheme/nonsingular} point $q$ of $C$.
Then $\mcm_\Co$ is birationally isomorphic to $\mcm'_{5,\cusp}$ [@DK13, §4, Thm. 6.3], and $\mcm_\Co$ is a rational variety [@DK13, Thm. 6.4].
:::

::: {.proof}
Adjoining the tangent at the cusp gives the branch sextic of the double-plane construction.
The additional tangency at a smooth point is exactly Case 1 of [@DK13, §4 before Theorem 4.1].
The @{term:def:period-map/period} [comparison]{.other-sense} for that case in [@DK13, Theorem 6.3] identifies its moduli space birationally with $\mcm_\Co$.
Since [@DK13, Theorem 4.1] gives a rational nine-dimensional variety for Case 1, the same holds for $\mcm_\Co$.
:::

## The sextic moduli construction

::: {.notation #not:sextic-singular-type title="Moduli of sextics of a fixed singular type" defines="$\mcv_T$; mcm-t|$\mcm_T$; wh-x|$\wh X$; x|$X$; h|$H$; l|$L$; delta|$\Delta$; p|$P$; q|$Q$; singular type; singular types"}

For an ADE root @{term:def:lattice/lattice} $R$, a @{term:not:sextic-singular-type/singular-type} $T$ is a chosen @{term:def:irreducible-closed-subset/irreducible} component of the stratum of reduced sextics whose singularities have root @{term:def:lattice/lattice} $R$, as in [@YZZ25, Introduction and §2.1]. Write $\mcv_T$ for the corresponding sextic forms, so $\PP\mcv_T$ is that component, and
$$
\mcm_T \definedas \PP\mcv_T \modmod \SL_3
$$
for the moduli space of such curves, the quotient being taken in the sense of geometric invariant theory [@YZZ25 §2.1].
Let $\wh X$ be the double cover of $\PP^2$ branched along $Z$, let $X$ be its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} --- a @{term:def:k3-surface/k3-surface} --- and let $H\in\Pic(X)$ be the @{term:def:pullback-of-divisor/pullback} of the line class, so $H^2 = 2$.
The exceptional curves of $X\to\wh X$ span a copy $L\iscontainedin\Pic(X)$ of the root @{term:def:lattice/lattice} $R$, with the exceptional classes as a @{term:def:root-system-base/base} $\Delta$.
Write $P$ for the @{term:def:saturation/primitive} hull of $\generators H\oplus L$ in $H^2(X;\ZZ)$ and $Q \definedas P^{\perp H^2(X;\ZZ)}$, of @{term:def:signature/signatures} $(1,\rank R)$ and $(2, 19 - \rank R)$ [@YZZ25 §2.3].
For a general member of $\mcv_T$ one has $\Pic(X) = P$ [@YZZ25 §3.3].

For $R=A_1^{\oplus10}$, let $T_{\mathrm{irr}}$ denote the type with integral rational branch sextic. Throughout the one-boundary Coble @{term:def:period-map/period} and GIT constructions the older symbols $\Gamma_{10A_1}$, $\Sigma_{10A_1}$ and $\mathcal H_{10A_1}^*$ mean the @{term:def:group/group}, stratum and arrangement for this specified $T_{\mathrm{irr}}$.
:::

::: {.proposition #prop:coble-is-the-ten-nodal-sextic-type title="The Coble lattices belong to the integral ten-nodal sextic component"}

Let $Z$ have @{term:not:sextic-singular-type/singular-type} $T_{\mathrm{irr}}$ with root @{term:def:lattice/lattice} $10A_1$, so that $Z$ is rational by @lem:rational_sextic_ten_nodes, and $X$ is the K3 cover of the @{term:def:coble-surface} $S = X/\iota$.
Then
$$
P = \generators{H}\oplus A_1^{\oplus 10} \cong \latI_{1,10}(2) = S_\Co,
\qquad
Q = P^{\perp\lkt} = T_\Co
.
$$
In particular $\dim D(Q) = 9$.
:::

::: {.proof}

The quotient of the @{term:def:saturation/primitive} hull $P$ by $\generators H\oplus L$ is $(\ZZ/2)^{l'-1}$, where $l'$ is the number of @{term:def:irreducible-closed-subset/irreducible} components of $Z$ [@YZZ25 §5.3]; for an @{term:def:irreducible-closed-subset/irreducible} sextic $l' = 1$, so no @{term:def:saturation} occurs and $P = \generators H\oplus L$.
With $H^2 = 2$ and $L = A_1^{\oplus 10} = \generators{-2}^{\oplus 10}$ this is $\generators 2\oplus\generators{-2}^{\oplus 10} = \latI_{1,10}(2)$, which is $S_\Co$ by @prop:coble-invariant-lattice.
Taking @{term:def:orthogonal-complement/orthogonal-complements} in $\lkt$ gives $Q = T_\Co$, and the polarized-K3 dimension corollary (@cor:m-polarized-k3-dimension) gives the dimension.
:::

::: {.theorem #thm:five-ten-nodal-sextic-types title="The five components of the ten-node sextic stratum"}
Over $\CC$, the reduced sextics with exactly ten @{term:def:nodal-curve/ordinary-nodes} and no other singularities have exactly five @{term:not:sextic-singular-type/singular-types}. They are distinguished by component-degree partitions $6$, $5+1$, $4+2$, $3+3$, and $4+1+1$, with the internal node counts and genera below. Each component has dimension seventeen. Only the first is $T_{\mathrm{irr}}$.
:::

::: {.proof}
Let $\Sigma_{10}\subset\mathbb P^{27}$ be the locus of reduced plane sextics with exactly ten @{term:def:nodal-curve/ordinary-nodes} and no other singularities. Write $Z=\bigcup_{i=1}^l Z_i$ for the distinct @{term:def:irreducible-closed-subset/irreducible} components, $d_i=\deg Z_i$, and $\delta_i$ for their self-nodes. Every intersection between distinct components is transverse, no three components meet at a point, and no intersection is a self-node of a component (otherwise the total curve would not have an @{term:def:nodal-curve}). Bézout and the genus formula therefore give

$$
\sum_i d_i=6,\qquad
\sum_i\delta_i+\sum_{i<j}d_i d_j=10,\qquad
0\le\delta_i\le(d_i-1)(d_i-2)/2.
$$

The only partitions of 6 with $\sum_{i<j}d_id_j\le10$ are $6,5+1,4+2,3+3,4+1+1$. Indeed a largest part at most 3 gives at least 11 crossings except for $3+3$; the partitions with largest part 4 or greater are precisely those listed. The node equation determines the internal counts uniquely, up to exchanging the two cubics.

| Component @{term:def:degree-of-plane-pencil/degrees} | Self-node counts | Intersection nodes | Genera of normalized components |
| --- | --- | ---: | --- |
| $6$ | $10$ | 0 | $0$ |
| $5+1$ | $5,0$ | 5 | $1,0$ |
| $4+2$ | $2,0$ | 8 | $1,0$ |
| $3+3$ | $1,0$ | 9 | $0,1$ |
| $4+1+1$ | $1,0,0$ | 9 | $2,0,0$ |

Each row is realized and gives exactly one @{term:def:irreducible-closed-subset/irreducible} component, as follows. For every $d_i,\delta_i$ in the table, the @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} Severi variety is nonempty, @{term:def:irreducible-closed-subset/irreducible}, and has dimension $\binom{d_i+2}{2}-1-\delta_i$. For an independent modern reference with the full nonemptiness bound, see [@CHT23, Proposition 6.3, pp. 36–37, and Theorem 7.1, p. 40]. Their decorated @{term:def:irreducible-closed-subset/irreducible} loci are nonempty for $0\le\delta_i\le p_a(d_i)$, and the general curve is @{term:def:nodal-enriques-surface/nodal}; the exactly-nodal locus is open in the decorated locus and its finite-fiber @{term:def:codomain-of-a-map/image} is the stated Severi variety. Lines and smooth conics are simply the corresponding open @{term:def:linear-system-divisors/linear-systems}.

Take the product of these varieties and restrict to the nonempty open locus of transverse pairwise intersections, avoiding the finitely many self-nodes and all triple intersections. Such general position exists by general @{term:def:projective-variety/projective} translates: the action on $\mathbb P^2$ is transitive, so general translates meet transversely along smooth loci and avoid the specified finite sets; then the next component can avoid all previous intersection points. Multiplication of the component equations maps this product to the indicated row of $\Sigma_{10}$. Its @{term:def:base-scheme/fibers} are finite by unique factorization, including when @{term:def:degree-of-plane-pencil/degrees} repeat. The @{term:def:codomain-of-a-map/image} is constructible and @{term:def:irreducible-closed-subset/irreducible}, and its dimension is

$$
\sum_i\qty{\frac{d_i(d_i+3)}2-\delta_i}
=\frac{6^2+3\cdot6}{2}-10=17.
$$

By YZZ, Introduction and §2.1, every component of $\Sigma_{10}$ has dimension 17. The closure within $\Sigma_{10}$ of each row is consequently a component. Different rows cannot be dense in the same @{term:def:irreducible-closed-subset/irreducible} component: disjoint dense constructible subsets of an @{term:def:irreducible-closed-subset/irreducible} Noetherian space would contain intersecting nonempty opens. The finite union of the five rows exhausts $\Sigma_{10}$, so there are exactly five components. In fact equisingular deformation [preserves]{.other-sense} the component @{term:def:degree-of-plane-pencil/degrees} and internal genera, by simultaneous normalization of a @{term:def:nodal-curve/nodal} equisingular family.

Only the first row is the rational @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} Severi locus. The numerical equality in @cor:ten-nodal-sextic-dimension is valid for every row, but equality of the loci, @{term:def:saturation/primitive} @{term:def:lattice/lattices}, or @{term:def:period-map/period} @{term:def:group/groups} does not follow from that equality.


:::

::: {.proposition #prop:ten-nodal-sextic-marked-glue title="Primitive hull and node-permutation stabilizer for each ten-nodal type"}
For the five types of @thm:five-ten-nodal-sextic-types the @{term:def:saturation/primitive} hull $P$ of $B=\ZZ H\oplus A_1^{\oplus10}$ has $P/B\simeq(\ZZ/2)^{l-1}$ generated by the ramification words specified below. Its discriminant @{term:def:coble-discriminant-forms/length} is respectively $11,9,9,9,7$, with $\delta=1$ in all five cases. Its [exact]{.other-sense} @{term:def:group/group} fixing $H$ and preserving the set of ten effective node roots is respectively
$$\mathfrak S_{10},\quad\mathfrak S_5\times\mathfrak S_5,\quad\mathfrak S_8\times\mathfrak S_2,\quad\mathfrak S_9,\quad(\mathfrak S_4\times\mathfrak S_4)\rtimes C_2.$$
These are marked @{term:def:lattice/lattice} @{term:def:group-orbit/stabilizers}, not a new geometric monodromy assertion. Only the first type has $P=S_\Co$ and $P^\perp=T_\Co$.
:::

::: {.proof}
Let $H$ be the @{term:def:pullback-of-divisor/pullback} of the line class on the resolved double sextic, and $r_j$, $1\le j\le10$, the effective exceptional roots above the nodes. Put

$$
B=\mathbb ZH\perp\bigoplus_{j=1}^{10}\mathbb Zr_j
 \simeq I_{1,10}(2),\qquad P=\operatorname{Sat}_{H^2(X,\mathbb Z)}B.
$$

Here $H^2=2,\ r_j^2=-2$. In the @{term:def:nodal-curve/nodal} case the covering @{term:def:endomorphism-monoid/involution} fixes $B$ pointwise; by [@YZZ25, v2, Corollary 5.4, Lemmas 5.6--5.7 and Proposition 5.9], $P/B\cong(\mathbb Z/2)^{l-1}$, generated by the classes of the ramification components. See also the original @{term:def:nodal-curve/nodal} result [@YZ23, Proposition 3.4]. This is a statement about the @{term:def:saturation/primitive} hull, not an assumption that every surface has generic Picard @{term:def:rank-of-free-module/rank}.

Here is the explicit embedded glue. Blow up the ten nodes of $\mathbb P^2$; the branch components are their disjoint smooth @{term:def:strict-transform/proper-transforms}. For $Z_i$, the [pullback]{.other-sense} of its @{term:def:strict-transform/proper-transform} is twice its ramification component class. Its class in $A_B=B^\vee/B\cong\mathbb F_2^{11}$, in the coordinates $H/2,r_1/2,\ldots,r_{10}/2$, is

$$
w_i=(d_i\bmod2,\ {\bf1}_{I_i}),
$$

where $I_i$ consists of the intersection nodes of $Z_i$ with the other components. The self-node multiplicity two drops out modulo $B$; the intersection-node multiplicity one contributes its coordinate. Signs likewise do not matter modulo $B$. Thus $G=P/B=\langle w_i\rangle$, and their sum is zero. The finite quadratic form on $A_B$ is $(a-\operatorname{wt}(x))/2\bmod2\mathbb Z$ for binary coordinates $(a,x)$. Directly, $A_P=G^\perp/G$ (pairing with $P$ is equivalent to annihilating $G$ in $A_B$). Each row has at least one self-node, which is outside every glue-word support; its class $r_j/2$ belongs to $G^\perp$ and has square $-1/2\bmod2\mathbb Z$. Hence the discriminant parity is 1 in every row, and the [length]{.other-sense} is $11-2(l-1)$. The @{term:def:orthogonal-complement/orthogonal-complement} $Q=P^\perp$ has the opposite finite quadratic form by unimodular @{term:def:saturation/primitive} gluing.

More precisely, writing $\Delta=\{r_1,\dots,r_{10}\}$, the finite @{term:def:group/group} $O(P,H,\Delta)$ of isometries fixing $H$ and preserving $\Delta$ as a set is exactly the @{term:def:group-orbit/stabilizer} of $G$ under the node permutations $S_{10}$. An isometry in this @{term:def:group/group} is determined on $P_\mathbb Q=B_\mathbb Q$; conversely a permutation extends to $P$ iff it @{term:def:group-orbit/preserves} $G$, because $P$ is its full @{term:def:codomain-of-a-map/inverse-image} in $B^\vee$.

| @{term:def:degree-of-plane-pencil/initial-degrees} | $[P:B]$ | $\cardinality{A_P}=\cardinality{A_Q}$ | $O(P,H,\Delta)$ |
| --- | ---: | ---: | --- |
| $6$ | 1 | $2^{11}$ | $S_{10}$ |
| $5+1$ | 2 | $2^9$ | $S_5\times S_5$ |
| $4+2$ | 2 | $2^9$ | $S_8\times S_2$ |
| $3+3$ | 2 | $2^9$ | $S_9$ |
| $4+1+1$ | 4 | $2^7$ | $(S_4\times S_4)\rtimes C_2$ |

In each two-component case there is a single nonzero glue word, with intersection support of size 5, 8, or 9. Its @{term:def:group-orbit/stabilizer} is precisely the product of [symmetric]{.other-sense} @{term:def:group/groups} on the support and its complement. In the last case, the two line words have $H$-coordinate one, each with five node coordinates; their supports share the unique line–line node and otherwise are disjoint four-element sets (the two line–quartic intersections). Their sum is the [even]{.other-sense} $H$-coordinate quartic word. An allowed permutation fixes or interchanges the two line words, so it fixes the line–line node and the sole quartic self-node, and independently permutes the two four-element sets with the option of exchanging them. This proves the final @{term:def:group/group}. These are the marked @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/stabilizers} on $P$.


:::

For $R=A_1^{\oplus10}$ there are five distinct types (@thm:five-ten-nodal-sextic-types). Here $T_{\mathrm{irr}}$ denotes the type with integral rational branch sextic. The other four have the distinct marked @{term:def:saturation/primitive} hulls of @prop:ten-nodal-sextic-marked-glue.

::: {.proposition #prop:sextic-cover-involution-on-root-lattice title="The covering involution on the root lattice"}

In the setting of @not:sextic-singular-type, let $\iota$ be the covering @{term:def:endomorphism-monoid/involution} of $X$, let $p\colon X\to S = X/\iota$ be the quotient map, and let $f\colon S\to\PP^2$ be the sequence of blowups in the [canonical]{.other-sense} resolution of the branch curve, so the reduced branch divisor of $p$ is smooth.
Then $H^2(S,\ZZ)\cong\generators{f^*h}\oplus\Lambda_S$, where $h$ is the class of a line and $\Lambda_S$ is the @{term:def:lattice/lattice} that arises from the blowup $f$ [@YZZ25, §5.2].
Let $L^\iota$ be the sublattice of $L$ fixed by $\iota$.

1. $\iota = -w_0(L)$ as automorphisms of $L$, where $w_0(L)$ is the longest element of $W(L)$ with respect to $\Delta$ [@YZZ25, §5.2].
2. The map $p^*\colon H^2(S,\ZZ)(2)\to H^2(X,\ZZ)$ is an @{term:def:injective-map/injective} @{term:def:cells/morphism} of @{term:def:lattice/lattices} that maps $f^*h$ to $H$, and it induces a finite-index extension $\Lambda_S(2)\injects L^\iota$ [@YZZ25, §5.3].
3. $L^\iota/\Lambda_S(2)\cong(\ZZ/2)^m$, where $m$ is the number of exceptional curves of $S$ that lie in the branch locus of $p$ [@YZZ25, §5.3].
4. If $Z$ has only singularities of types $A_1$, $D_{2n}$ with $n\geq 2$, $E_7$ and $E_8$, then $L^\iota = L$. If $Z$ has only singularities of type $A_1$, then $\Lambda_S(2)\cong L$ as @{term:def:lattice/lattices} (see [@YZZ25, §5.3]).
:::

::: {.proof}
The blowup decomposition for cohomology adds the classes of the total exceptional transforms orthogonally to $f^*h$.
For the degree-two map $p$, push-pull gives $p_*p^*=2$ and the projection formula doubles the intersection form.
Thus $p^*$ is an isometric embedding after scaling, with $p^*f^*h=H$.
Its @{term:def:codomain-of-a-map/image} has finite @{term:def:index} in the @{term:def:invariant_coinvariant_lattices/invariant-lattice} by [@YZZ25, Lemma 5.1].
On the exceptional @{term:def:root-system-base/root-system} the diagram @{term:def:endomorphism-monoid/involution} is the opposition @{term:def:endomorphism-monoid/involution} by [@YZZ25, Proposition 5.2], giving $-w_0(L)$.
Removing the line summand leaves the extension in [@YZZ25, Lemma 5.3], with one independent order-two generator for each exceptional branch component.
In the listed types the longest element acts by $-1$, so all of $L$ is fixed.
For nodes a single blowup separates the branches and the exceptional curve has [even]{.other-sense} multiplicity in the total transform.
Thus $m=0$ and the extension is an equality [@YZZ25, Corollary 5.4].
:::

::: {.theorem #thm:occult-period-map-sextics title="The occult period map and its image"}

Let $\Gamma_T$ be the @{term:def:codomain-of-a-map/image} of
$$
\Orth\qty{H^2(X;\ZZ),\, \Delta,\, H} \too \Orth(Q)
,
$$
restricted to the subgroup preserving a chosen component $D(Q)$; it is [arithmetic]{.other-sense} of finite @{term:def:index} in $\Orth(Q)$, and contains every isometry of $Q$ acting trivially on $A_Q$ [@YZZ25 §3.1].
The occult @{term:def:period-map/period-map}
$$
\per_T\colon \mcm_T \too \Gamma_T\backslash D(Q)
$$
is an algebraic open embedding with @{term:def:codomain-of-a-map/image} $\Gamma_T\backslash\qty{D(Q) - \mch_T}$, where $\mch_T$ is the arrangement of hyperplanes $r^{\perp Q}$ for roots $r$ @{term:def:orthogonal-complement/orthogonal} to $H$ and not lying in $L$.
When the sextics of type $T$ have only nodes, $\per_T$ is moreover an @{term:def:isomorphism-of-objects/isomorphism} of orbifolds onto $P\Gamma_T\backslash(D(Q) - \mch_T)$ [@YZZ25 §1, §3.2, §3.3, §6.2].
:::

::: {.proof}

This is [@YZZ25, Prop. 3.2, Thms. 3.3, 3.4 and 4.11, Prop. 6.6].
:::

::: {.theorem #thm:git-equals-looijenga title="The GIT compactification is a Looijenga compactification"}

Let $\Lambda_1 \definedas H^{\perp\lkt}$, of @{term:def:signature} $(2,19)$ with $A_{\Lambda_1}\cong\ZZ/2$, and let $\Gamma_1$ be the @{term:def:arithmetic-group} (@def:group) of the degree-$2$ K3 moduli space $\Gamma_1\backslash D(\Lambda_1)$.
The roots of $\Lambda_1$ fall into two $\Gamma_1$-orbits, of @{term:def:lattice-divisibility/divisibility} $1$ and $2$, cutting out arrangements $\mch_\Delta$ and $\mch_\infty$; the roots of $L$ all have @{term:def:lattice-divisibility/divisibility} $1$, so they contribute to $\mch_\Delta$ only [@YZZ25 §4.1, §4.2].
Set
$$
\mch^{*}_T \definedas \mch_\infty \intersect D(Q) \iscontainedin \mch_T
.
$$
Then $\per_T$ extends to an @{term:def:isomorphism-of-objects/isomorphism}
$$
\wh{\mcm}_T \;\cong\; \overline{\Gamma_T\backslash D(Q)}^{\,\mch^{*}_T}
$$
between the GIT compactification of $\mcm_T$ and the @{term:def:looijenga-compactification} of @def:looijenga-compactification applied to $\Gamma_T\backslash(D(Q) - \mch^{*}_T)$, compatibly with the corresponding statement of Shah and Looijenga for the whole space of sextics, $\overline{\mcm}\cong\overline{\Gamma_1\backslash D(\Lambda_1)}^{\,\mch_\infty}$ [@Sha80; @Loo02]; the two vertical maps of the resulting square are normalizations onto their @{term:def:codomain-of-a-map/images} (see [@YZZ25 §4.2]).
:::

::: {.proof}

This is [@YZZ25, Thm. 4.1, Lem. 4.8 and Thm. 4.11].
:::

::: {.proposition #prop:sextic-group-as-normalizer title="The arithmetic group as a normalizer"}

Let $\Gamma_W$ be the normalizer of the @{term:def:weyl-group} (@def:group) $W = W(L)$ in the @{term:def:group/group} $\Gamma_1$ of @thm:git-equals-looijenga, transported to $H^2(X;\ZZ)$ by a marking.
Then $\Gamma_T$ is the restriction $\Gamma_W|_Q$ of $\Gamma_W$ to $Q$ [@YZZ25, §4.2].
For $T=T_{\mathrm{irr}}$, $L=\bigoplus_{i=1}^{10}\ZZ\alpha_i$ with $\alpha_i^2 = -2$, and $W(L)$ is generated by the @{term:def:reflection-in-a-vector/reflections} $s_{\alpha_i}$, each of which acts by $-1$ on $\ZZ\alpha_i$ and fixes the other summands, so
$$
W(L) = \theset{\pm 1}^{10},
\qquad
\Gamma_{10A_1} = \Gamma_W|_{Q},
\qquad
\Gamma_W = N_{\Gamma_1}\qty{\theset{\pm1}^{10}}
.
$$
:::

::: {.proof}
The @{term:def:reflection/reflection-group} fixes $Q$ pointwise, and its roots span the exceptional subspace.
Preserving this fixed space is equivalent inside $\Gamma_1$ to normalizing $W$ by [@YZZ25, Lemma 4.3].
The restriction to the fixed space is precisely the @{term:def:hsd-arithmetic-subgroup/arithmetic} action on the @{term:def:hsd-period-domain/period-domain} (see [@YZZ25, Lemma 4.5]).
For ten nodes the simple roots are pairwise @{term:def:orthogonal-complement/orthogonal}.
The @{term:def:reflection-in-a-vector/reflection} in each changes just its own sign and fixes $H$ and $Q$, so the ten commuting @{term:def:reflection-in-a-vector/reflections} generate all independent sign changes.
Substituting this @{term:def:group/group} gives the stated normalizer.
:::

::: {.lemma #lem:ten-a1-permutation-forces-strictness title="A permutation of the ten classes puts $\Gamma_{10A_1}$ outside the discriminant kernel"}

Let $\Lambda_1 = H^{\perp\lkt}$ with $A_{\Lambda_1}\cong\ZZ/2$ (@thm:git-equals-looijenga), let $P\definedas\generators{r_1,\dots,r_{10}}\cong A_1^{\oplus 10}$ be the span of the ten classes $r_i$ with $r_i^2 = -2$, and let $Q\definedas P^{\perp\Lambda_1}$ be the @{term:def:lattice/lattice} $T_\Co$ of @thm:occult-period-map-sextics [@YZZ25, §3.1]. Then $\abs{A_P} = 2^{10}$, $\abs{A_Q} = 2^{11}$ and
$$[\Lambda_1 : P\oplus Q]^2 = \frac{\abs{A_P}\abs{A_Q}}{\abs{A_{\Lambda_1}}} = 2^{20},$$
so the gluing subgroup $H_0 = \Lambda_1/(P\oplus Q)\leq A_P\oplus A_Q$ has order $2^{10} = \abs{A_P}$ and, its projection to $A_P$ being @{term:def:injective-map/injective} (see [@Nik80, Prop. 1.5.1]), it projects isomorphically onto $A_P$.
If some $g\in\Gamma_W$ acts nontrivially on $A_P$ --- in particular if its signed permutation of the ten classes is not a diagonal change of signs, so that it carries $r_i$ to $\pm r_j$ with $i\neq j$ --- then $\Gamma_{10A_1}\not\subseteq\discriminantkernel{T_\Co}$, and the inclusion $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{10A_1}$ is [strict]{.other-sense}.
:::

::: {.proof}

Let $g\in\Gamma_W$ be such an element, with $\psi\definedas\restrictionof{g}{P}$, $\varphi\definedas\restrictionof{g}{Q}$ and class actions $\bar\psi$, $\bar\varphi$; here $g(P) = P$ because $\Gamma_W$ normalizes $W(L)$, whose generators determine the classes $r_i$ up to sign (@prop:sextic-group-as-normalizer). The isometry $g$ @{term:def:group-orbit/preserves} $P\oplus Q$ and $\Lambda_1$, hence @{term:def:group-orbit/preserves} $H_0$, which projects isomorphically onto $A_P$: put $\gamma\definedas p_Qp_P^{-1}$, so that $H_0$ is the graph of $\gamma$ over $A_P$. For $x\in A_P$ the class $(x,\gamma x)$ lies in $H_0$, hence so does $(\bar\psi x,\bar\varphi\gamma x)$, and a graph meets the @{term:def:base-scheme/fibre} over $\bar\psi x$ in one point: $\bar\varphi\gamma x = \gamma\bar\psi x$. If $\bar\psi\neq\id$ then $\bar\varphi$ is not the identity on $\gamma(A_P)$, hence $\varphi\notin\discriminantkernel{Q} = \discriminantkernel{T_\Co}$. Since $\Gamma_{10A_1} = \Gamma_W|_Q$ (@prop:sextic-group-as-normalizer), it contains this $\varphi$; and $\widetilde\Orth^+(T_\Co)\subseteq\discriminantkernel{T_\Co}$ by its definition (@def:gamma-co-groups). Finally $\bar\psi[r_i/2] = [\pm r_j/2]\neq[r_i/2]$ for $i\neq j$, because $r_j\mp r_i$ has a coordinate equal to $1$ and so is not in $2P$.
:::

::: {.remark #rmk:coble-moduli-functor title="Plane presentations and intrinsic Coble moduli"}

The [source]{.other-sense} gives both quotients, in the same section. For @{term:def:lattice/lattice} polarized @{term:def:k3-surface/k3-surfaces} --- @{term:def:isomorphism-of-objects/isomorphism} classes of pairs $(X,j)$ with $j\colon M\injects\operatorname{Pic}(X)$ a @{term:def:primitive-embedding} --- the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient described by the [source]{.other-sense} is
$$\mcm_{\mathrm{K3},M} = \mathcal D(N)/\Orth(N)^*, \qquad \Orth(N)^* = \ker\qty{\Orth(N)\too\Orth(A_N)},$$
with $N = M^{\perp L_{\mathrm{K3}}}$ [@DK13, §3]; for the pair $M = \generators{2}\oplus\generators{-2}^{\oplus 10}$, $N = T_\Co$ of [@DK13, (3.6)] this is $\bD(T_\Co)/\discriminantkernel{T_\Co}$, the quotient by the @{term:def:discriminant-rep/discriminant-kernel}. For *unpolarized* @{term:def:coble-surface/coble-surfaces} the same [source]{.other-sense} gives $\mcm_\Co$ as an open subset of $\bD(N)/\Orth(N)$ [@DK13, Prop. 3.2], the quotient by the full @{term:def:lattice-isometries}.

The corrected marked @{term:def:ample-line-bundle} theory is [@AE25, Theorem 4.7 and Corollary 4.8], with a fixed very irrational @{term:def:ample-line-bundle/ample-class} in the @{term:def:invariant_coinvariant_lattices/invariant-lattice}; for the unpolarized @{term:def:endomorphism-monoid/involution} problem the actual marked space and its quotient are [@AEH24, Definition 2.2, Lemmas 2.7--2.8 and Theorem 2.10]. The discriminant condition for an ambient K3 isometry preserving $M$ is equality of the two discriminant actions under the gluing anti-isometry. Both actions are trivial when $M$ is fixed pointwise. Accordingly @cor:coble-invariant-marking-monodromy gives the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} for the invariant-marked stack on the specified component, whereas @thm:gamma-co-is-the-stack-monodromy gives $\Gamma_\Co=\Orth^+(T_\Co)$ for the actual unmarked stack. The restriction to the @{term:def:ksba-compactification/stable} Enriques @{term:def:arithmetic-group} in @prop:gamma-co-images(1) does not lift the full unmarked Coble monodromy. The [comparison]{.other-sense} of @{term:def:lattice/lattice} systems on stacks is @thm:coble-vhs-marking-cover.
:::

::: {.question #qst:sextic-group-comparison title="The presentation bases and the remaining resultant-family sign"}


Research: [research#663](https://github.com/dzackgarza/research/issues/663).

$\fco$ is the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of $D(T_\Co)$ by $\Gamma_\Co=\Orth^+(T_\Co)$ (@def:gamma-co-groups and @thm:gamma-co-is-the-stack-monodromy). On the effective labelled plane @{term:def:base-scheme/base} $B=V/\PGL_3$ the specified family's @{term:def:codomain-of-a-map/image} $\Gamma_\Co(B)$ is contained in the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group}, a proper subgroup of $\Gamma_\Co$. By @thm:gamma-co-is-stable(2), its @{term:def:index} in the @{term:conv:stable-subgroup/stable} @{term:def:group/group} is one or two; the remaining question is the central sign for this particular integral lift (@qst:gamma-co-sign-is-realised). The cusp counts for the @{term:conv:stable-subgroup/stable} quotient are therefore not counts for the universal unmarked @{term:def:group/group}.
The @{term:not:d2-plane-sextic-base/unlabelled-base} $\bar B$ has $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, and
$$\widetilde\Orth^+(T_\Co)\;\iscontainedin\;\Gamma_{10A_1}\;\iscontainedin\;\Orth^+(T_\Co)$$
with both inclusions [strict]{.other-sense} (@lem:ten-a1-permutation-forces-strictness and the @{term:def:index} $12\,951\,552>1$ of @thm:gamma-co-sextic-group(3)); the @{term:def:index} of $\Gamma_\Co(B)$ in $\Gamma_\Co(\bar B)$ is $10!$ (@lem:gamma-co-labelled-index), the @{term:def:index} of $\Gamma_{10A_1}$ in $\Orth^+(T_\Co)$ is $12\,951\,552$ (@thm:gamma-co-sextic-group(3)), and that of $\Gamma_\Co(B)$ in $\Gamma_{10A_1}$ is $10!$ times the open @{term:def:index} $[\widetilde\Orth^+(T_\Co):\Gamma_\Co(B)]$, which is @qst:gamma-co-sign-is-realised.
The ten nodes determine the sextic in a fixed plane by Bézout. The actual plane-model forgetful functor is not full and is not @{term:def:injective-map/injective} on @{term:def:isomorphism-of-objects/isomorphism} classes, by the explicit Bertini and Cremona [comparisons]{.other-sense} in @prop:coble-plane-model-comparison. Thus plane presentations and intrinsic surfaces are already proved to be different moduli objects. The @{term:def:hsd-arithmetic-subgroup/arithmetic} model $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ of $\Gamma_{\Co,2}$ is a different @{term:def:group/group} (@thm:coble-monodromy-versus-enriques).
The actual polarized @{term:def:group/group} contains the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} and equals $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. It is not contained in the plane-presentation bound $\Gamma_{10A_1}$ (@prop:coble-monodromy-equality-false). The particular labelled polarized family has monodromy $\Gamma_\Co(B)$ and maps to the actual stack, so its @{term:def:codomain-of-a-map/image} is contained in the actual @{term:def:group/group}.

For the specified resultant-square-root family over $B$, the equality of integral @{term:def:codomain-of-a-map/images} is equivalent to realization of the central sign $-\id$ (@qst:gamma-co-sign-is-realised).
:::

::: {.proposition #prop:sextic-root-lattice-counts title="Root lattices of plane sextics"}

The root @{term:def:lattice/lattices} $R$ that arise from a @{term:not:sextic-singular-type/singular-type} of plane sextic with simple singularities have been classified [@Ura88; @Yan96].
The [maximal]{.other-sense} @{term:def:rank-of-free-module/rank} of such an $R$ is $19$, and the number of such $R$ of @{term:def:rank-of-free-module/rank} $19$, $18$, $17$, $16$ is $519$, $987$, $975$, $782$ respectively [@YZZ25, §1; @Yan96, Thm. 2.1].
:::

::: {.proof}
On the resolved double plane the exceptional @{term:def:lattice/lattice} is @{term:def:definiteness/negative-definite} and perpendicular to the positive @{term:def:pullback-of-divisor/pullback} of a line.
A @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface} has Picard @{term:def:rank-of-free-module/rank} at most twenty, so the @{term:def:rank-of-free-module/rank} is at most nineteen.
Apply the realizability criterion for ADE graphs in [@Yan96, Theorem 2.1].
The enumeration recalled in the introduction of Yang, Zhang and Zhang counts the resulting root @{term:def:lattice/lattices}, independently of the number of equisingular components with that @{term:def:lattice/lattice}.
Its four highest @{term:def:rank-of-free-module/ranks} give the stated numbers, and the nonempty rank-nineteen list attains the bound.
:::
