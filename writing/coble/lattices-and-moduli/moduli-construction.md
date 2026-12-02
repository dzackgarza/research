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
\gent &= \rho_{\ten}^{-1}\bigl(\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})\bigr) \iscontainedin \Orth(\ten) \\
\Gamma_\En &= \widetilde\Orth^+(\ten) = \Orth^+(\ten)^* = \Orth^+(\ten)\intersect\discriminantkernel{\ten}, \qquad \Gamma^K_{\En} = \Orth(\ten) \\
\Gamma_\Co &= \text{the monodromy group of the VHS on the universal family over } \mcM_\Co \\
\Gamma_{\Co, 2} &= \text{the monodromy group of the universal degree-$2$ Coble cover family} \\
R_{\gent} &= \text{the image of } \Stab_{\gent}(\delta) \text{ in } \Orth(\delta^{\perp\ten}) = \Orth(T_\Co), \quad \delta^2 = -2 \\
F_{\Nod} &= \bD(T_\Nod)/\Orth^+(T_\Nod)^*
\end{aligned}
$$

These $F$'s are arithmetic period quotients. The notation $\mcM_\Co$ in their monodromy definitions means the analytic cover stack $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor; the degree-two group uses $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ of @def:coble-family-degree-two. Their objects retain the double cover and its deck involution, and the superscript $\mathrm{cl}$ requires a classical plane presentation without choosing one. The forgetful maps to the intrinsic surface stacks $\mathcal C^{\mathrm{an}}$ and $\mathcal C_2^{\mathrm{an},\mathrm{cl}}$ are the deck $\mu_2$-gerbes of @lem:coble-moduli-functor-stack and @prop:coble-relative-picard-cohomology.

Here $\rho_{\ten}$ is the discriminant representation; the displayed factors preserve the two indicated discriminant summands (@def:gamma-co-groups; @prop:sterk-group-identification). The notation $\tdp$ means the $(-1)$-eigenlattice of $I_\dP$ [@AEGS25, Def. 2.3], and $\eta\colon T_\Co\injects\ten$ is the embedding of @lem:primitive_embedding_eta. The intersection notation $\Orth(\ten)\cap\Orth(\tdp)$ in the cited period construction denotes the common ambient K3 isometries through their restriction image; the two abstract orthogonal groups are not being embedded canonically in $\Orth(\lkt)$.
The quotient $F^K_{\En} = \bD(\ten)/\Gamma^K_{\En}$, with $\Gamma^K_{\En} = \Orth(\ten)$ the group $\Gamma_{\mathrm{Enr}}$ of [@AEGS25, Def. 2.6], has two $0$-cusps $(10,10,0)_1$, $(10,8,0)_1$ and two $1$-cusps $(8,8,0)_0$, $(8,6,0)_0$ [@AEGS25, §3.2, Fig. 3]. The quotient $\fentwo = \bD(\ten)/\gent$, with $\gent = \Gamma^K_{\En}\intersect\Gamma_{\dP}$, has five $0$-cusps [@AEGS25, §3]. Throughout, $\Gamma_\En$ denotes the stable group $\widetilde\Orth^+(\ten)$, also written $\Orth^+(\ten)^*$ (@def:gamma-co-groups, @sec-heegner-line, @thm:normalization, @def:gamma-co-en).
The group $\Gamma_\Co$ is the monodromy group of the VHS on the universal family over the moduli stack $\mcM_\Co$ (@def:coble-moduli-functor, @def:gamma-co-groups(1)), and $\fco = \bD(T_\Co)/\Gamma_\Co$; the base $B=V/\PGL_3$ of @def:coble-family-unpolarized carries a family whose monodromy group is $\Gamma_\Co(B)$ (@def:gamma-co-groups(1)), and the morphism $B\to\mcM_\Co$ it induces carries $B$ into the open classical substack, is not full and is not injective on isomorphism classes, so it is not an equivalence (@prop:coble-plane-model-comparison(1)--(3)); by @prop:d2a-family-is-universal-nowhere it is universal over no open substack of $\mcM_\Co$.

The objects and actual local systems are those of @sec-coble-families-d2. The arithmetic period quotient for the polarized group is the normalization of the corresponding Heegner divisor, not the base of every degree-two family (@lem:d2-degree-two-base).
The universal cover-stack monodromy is $\Gamma_\Co=\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The labelled presentation has group $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$, and the unlabelled presentation has group $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, with relative index $10!$ (@thm:gamma-co-sextic-group). Neither presentation realizes the whole universal image. The equality of the labelled group with the stable positive group remains a separate question (@qst:gamma-co-sign-is-realised).
The group $\Gamma_{\Co,2}$ of the classical degree-two cover stack $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ is $R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The full restricted Enriques group $R_{\gent}=\bar\rho^{-1}(P)$ also contains a component-reversing reflection (@thm:coble-monodromy-versus-enriques(2)), so it is twice as large.
The stable subgroup $\widetilde\Orth^+(T_\Co)$ is the kernel of the action on $A_{T_\Co}$ of each of the groups $\Gamma^{\mathrm{Hdg}}_\Co$ and $\Gamma^\theta_\Co$ of @sec-gamma-co-comparison, and both inclusions are strict, of index $\abs{W(E_8)} = 696\,729\,600$ (@prop:gamma-co-heegner-strict, @prop:theta-co-index).

::: {#rmk:coble-arithmetic-group-description .remark title="The group $\Gamma_{\Co,2}$, explicitly"}
The actual monodromy is $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)=\bar\rho^{-1}(P)\cap\Orth^+(T_\Co)$, of index $134\,912$ in the full orthogonal group and $67\,456$ in its positive subgroup. See @thm:gamma-co-is-the-stack-monodromy and @thm:coble-monodromy-versus-enriques. The component condition cannot be dropped.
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

The tower relates the degree-two arithmetic quotients $F_{\Co,2}$ and $\fentwo$, the full Coble and Enriques arithmetic quotients $\fco$ and $F^K_\En$, and the degree-$(2,2,0)$ K3 quotient $\fttz\injects F_4$. The lower-right term is $F^K_\En=\bD(\ten)/\Orth^+(\ten)$, using @def:type-iv-period-domain. The inclusion $\gent\cap\Orth^+(\ten)\subseteq\Orth^+(\ten)$ gives the displayed Enriques forgetful map. The stable-group quotient $\fen$ instead maps to $\fentwo$, because $\widetilde\Orth^+(\ten)\subseteq\gent\cap\Orth^+(\ten)$ by @prop:sterk-group-identification(2); it is not the target of this forgetful map.
The Coble forgetful arithmetic map is $F_{\Co,2}\to F_\Co$, in this direction: the actual group inclusion is $R_{\gent}\cap\Orth^+(T_\Co)\subset\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. Its finite generic degree is $67\,456$, since the common central projective kernel $\{\pm\id\}$ belongs to both groups. The inverse-direction quotient map induced by the identity of the domain does not exist. This is a statement about arithmetic quotients; the forgetful morphism of the actual smooth moduli stacks need not be identified with the whole finite map.

## The GIT construction

::: {.proposition #prop:coble-moduli-git title="The GIT space of labelled plane presentations"}

1. Let $U\subset(\PP^2)^{10}$ be the locus of ordered ten-tuples that are the ordinary nodes of an irreducible sextic, as in @not:d2-plane-sextic-base. Its geometric quotient $B_{\mathrm{pts}}=U/\PGL_3$ is a locally closed subvariety of the equal-weight GIT quotient. It classifies labelled plane presentations. The map forgetting the plane presentation to the intrinsic classical moduli space of @not:coble-classical-moduli-space is a different quotient.
2. A general point of $(\PP^2)^{10}$ has trivial stabilizer (@def:group-orbit) in $\PGL_3$, so its $\PGL_3$-orbit has dimension $\dim\PGL_3 = 3^2-1 = 8$ and codimension
$$
\dim (\PP^2)^{10} - \dim \PGL_3 = 2\cdot 10 - 8 = 12
.
$$
3. The set of ten nodes of an irreducible plane sextic is subject to three conditions and contains nine absolute constants [@Cob19, §2, (10)].

:::

::: {.proof}

For (1), a line contains at most three of the nodes: each node contributes at least two to its intersection with the irreducible sextic. No two nodes coincide. The point-configuration stability criterion [@DO88, Chapter II, Theorem 1] therefore holds strictly: a point contains fewer than $10/3$ entries and a line fewer than $20/3$. On the stable locus the GIT quotient is geometric [@DO88, Chapter II, Proposition 1]. The invariant locally closed locus $U$ descends to a locally closed locus of this quotient; this can be checked on the principal $\PGL_3$-bundle of ordered frames used in @lem:d2-plane-sextic-freeness. Its points retain the plane presentation. The additional forgetful map and its failure of injectivity are @prop:coble-plane-model-comparison.

For (2), a general $10$-tuple contains four points $q_1, \ldots, q_4$, no three of them on a line.
Choose coordinates with $q_1 = [1:0:0]$, $q_2 = [0:1:0]$, $q_3 = [0:0:1]$ and $q_4 = [1:1:1]$.
A matrix $g\in\GL_3$ that fixes the lines spanned by the first three standard basis (@def:based-module) vectors is diagonal.
If $g$ also fixes the line spanned by $(1,1,1)$, its diagonal entries are equal, so $g$ is a scalar and its class in $\PGL_3$ is the identity.
So the stabilizer is trivial, and the orbit (@def:group-orbit) map $\PGL_3\to(\PP^2)^{10}$ has image of dimension $\dim\PGL_3$.

:::

## The Horikawa model

::: {.proposition #prop:horikawa-model title="The Horikawa model"}

Let $Y = \PP^1\times\PP^1$ with the involution $\tau(x,y) = (-x,-y)$, and let $B\in\abs{-2K_Y}$ be a $\tau$-invariant divisor with at worst ADE singularities that does not pass through the four points with $x, y\in\theset{0,\infty}$ fixed by $\tau$.

1. The double cover $\pi\colon X\to Y$ branched in $B$ is a K3 surface with a del Pezzo involution $\idp$ such that $Y = X/\idp$. The involution $\tau$ lifts to a basepoint-free involution $\ien$ of $X$ that commutes (@def:commutative-diagram) with $\idp$, and $Z = X/\ien$ is an Enriques surface (@def:enriques-surface) [@AEGS25, §2.1].
2. Certain mildly singular $\tau$-invariant equations $f(x,y)$ of bidegree $(4,4)$ that vanish at a torus-fixed point correspond to Coble surfaces (@def:coble-surface), which are $\ZZ/2$ quotients of nodal K3 surfaces (@def:nodal-k3-surface) [@AEGS25, §2.1; @Hor77].
3. There is a unique $(-2)$-vector $\alpha\in\ten$ modulo $\Orth(\ten)$. The divisor $\Delta = \alpha^\perp\iscontainedin\bD(\ten)/\Orth(\ten)$ parametrizes quotients of nodal K3 surfaces by an involution that fixes a node. These are rational Coble surfaces with a $\tfrac14(1,1)$ singularity [@AEGS25, §2.3].

:::

## Period domains

By passing to the K3 cover, one can embed $\fco$ into an arithmetic quotient of a 9-dimensional Hermitian symmetric domain of type $\rm{IV}$.
Let $\lkt = U^3 \oplus E_8^2$ be the canonical K3 lattice.

::: {.definition #def:type-iv-period-domain title="Type IV period domain and its arithmetic quotients" defines="$\Omega_T$; $\bD(T)$; $\bD(T)/\Gamma$; $\Orth^+(T)^*$"}

Let $T$ be a lattice of signature (@def:signature) $(2,n)$ with $n\geq1$, and let $\Omega_T$ be the set of @def:period-component-character.
It has two connected components.
Fix one of them and call it $\bD(T)$.
By @prop:period-spinor-character, the group (@def:group) $\Orth^+(T)$ of @def:lattice-spinor-kernels is the stabilizer (@def:group-orbit) of $\bD(T)$ in $\Orth(T)$.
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
In particular $\Orth^+(T)$ has index (@def:index) two in $\Orth(T)$.
:::

::: {.proof}

Let $g\in\Gamma$ exchange the two components.
Every $\Gamma$-orbit in $\Omega_T$ meets $\bD(T)$: a point of the other component is mapped into $\bD(T)$ by $g$.
Let $x,y\in\bD(T)$ and $\gamma\in\Gamma$ with $\gamma x=y$.
The isometry $\gamma$ is a homeomorphism of $\Omega_T$, so it maps the component $\bD(T)$ of $x$ onto the component of $y$, which is $\bD(T)$.
Hence $\gamma\in\Gamma^+$, and the map of orbit (@def:group-orbit) sets is injective (@def:injective-map). More precisely the action groupoid of $\Gamma^+$ on $\bD(T)$ is the full subgroupoid of the $\Gamma$-action groupoid on $\Omega_T$ meeting every orbit, so it induces the same quotient and an equivalence of quotient stacks.
The last statement is the case $\Gamma=\Orth(T)$: the component character $\Orth(T)\to\theset{\pm1}$ of @def:period-component-character is surjective, and its kernel (@def:kernel-cokernel) is $\Orth^+(T)$.
:::

If $T$ has an orthogonal summand $U$, then $\Gamma$ contains such an element as soon as it contains $\sigma_U\definedas(-\id_U)\oplus\id_{U^{\perp T}}$.
Indeed $-\id_U=s_{e+f}\circ s_{e-f}$ for a hyperbolic basis $e,f$ of $U$, the vector $e+f$ is positive and $e-f$ is negative, so $\sigma_U$ is the product of one reflection in a positive vector and one in a negative vector, and @prop:period-spinor-character gives it component character $-1$.
The isometry $\sigma_U$ acts trivially on $A_T$, so it lies in $\discriminantkernel{T}$.

For any primitively embedded lattice $S\injects \lkt$, letting $T \definedas S^{\perp \lkt}$, there is a Hodge-theoretic description of the coarse moduli space $F_S$ of $S$-polarized K3 surfaces given by
$$
F_S \definedas \bD(T)/\Orth^+(T)^*
.
$$

::: {.proposition #prop:type-iv-dimension title="Dimension of a type IV domain"}

Let $T$ be a lattice of rank $r$ and signature (@def:signature) $(2, r-2)$.
Then the type IV domain $\bD(T)$ has complex dimension $r - 2$.
:::

::: {.proof}

The complexification $T_\CC$ has dimension $r$, so $\PP(T_\CC)$ has dimension $r-1$.
The equation $v^2 = 0$ is a single nondegenerate quadratic equation and cuts out a smooth quadric hypersurface of dimension $r-2$ inside $\PP(T_\CC)$.
The condition $v\bar v > 0$ is open, so it selects an open subset of that quadric, and $\bD(T)$ is one of its connected components.
:::

::: {.corollary #cor:m-polarized-k3-dimension title="Dimension of $M$-polarized K3 moduli"}

Let $M\injects\lkt$ be a primitive (@def:primitive-embedding) embedding of a lattice of signature $(1, \rank(M) - 1)$ with orthogonal complement $T = M^{\perp\lkt}$.
Then
$$
\dim_\CC \bD(T) = \rank(T) - 2 = 20 - \rank(M)
.
$$
For the Coble lattices $\rank(S_\Co) = 11$, so $\dim_\CC \bD(T_\Co) = 9$.
:::

::: {.proof}

The K3 lattice has rank $22$ and signature $(3,19)$. The embedding is primitive, which gives a splitting over $\mathbb{Q}$ and not over $\mathbb{Z}$: $M$ and $T$ span $\lkt\otimes\QQ$ orthogonally, so their ranks and signatures add, while $M\oplus T$ has index (@def:index) $|\det M| = |\det T|$ in $\lkt$ and the integral statement is the gluing $A_M\cong A_T$ rather than a direct sum. Orthogonal decomposition over $\mathbb{Z}$ needs the embedded form to be perfect (@def:polarization) (@thm:orthogonal-decomposition), which $M = S_\Co$ is not: its determinant is $2^{11}$.
Ranks add, so $\rank(T)=22-\rank(M)$.
Signatures add too, by @def:signature applied to the orthogonal sum (@def:orthogonal-sum) of the two real forms, so if $M$ has signature $(1,\rank(M)-1)$ then $T$ has signature $(3-1,\,19-(\rank(M)-1))=(2,\,20-\rank(M))$.
The first index is $2$, so $T$ is of type IV in the sense of @prop:type-iv-dimension, whose dimension for a type IV lattice of signature $(2,m)$ is $m$; with $m=20-\rank(M)$ that is the displayed dimension.
For $M=S_\Co$ of rank $11$ the complement has signature $(2,9)$, giving $\dim_\CC \bD(T_\Co)=9$.
:::

::: {.definition #def:heegner-divisor title="Heegner divisor" defines="$(-2d)$-Heegner divisor; $\mch_{-2d}$"}

Let $N$ be an even lattice (@def:even-lattice) of signature (@def:signature) $(2, m)$, and let $\bD(N)$ be its period domain (@def:type-iv-period-domain).
For $d\in\ZZ$, the *$(-2d)$-Heegner divisor* of $\bD(N)$ is
$$
\mch_{-2d} \definedas \Union_{\delta\in N,\ \delta^2 = -2d} \theset{[\omega]\in\bD(N) \suchthat \omega\cdot\delta = 0}
$$
[@DK13, (3.2)].
:::

::: {.proposition #prop:enriques-nodal-coble-heegner title="Enriques, nodal Enriques and Coble surfaces in the Enriques period domain"}

Let $\ten = U\oplus E_{10}(2)$ be the orthogonal complement in $\lkt$ of the pullback $E_{10}(2)$ of the numerical lattice of an Enriques surface (@def:enriques-surface) to its K3 cover.
The group (@def:group) $\Orth(\ten)$ is the group $\Gamma^K_\En$ of the opening display, and it contains the group $\Orth^+(\ten)^*$ of $\fen$.

1. The period point of the K3 cover of an Enriques surface does not lie in $\mch_{-2}$.
   The quotient $\bD(\ten)/\Orth(\ten)$ is a normal quasi-projective variety (@def:projective-variety) of dimension $10$, and $\qty{\bD(\ten)\sm\mch_{-2}}/\Orth(\ten)$ is the moduli space $\mcm_\En$ of Enriques surfaces [@DK13, §3].
2. There are two $\Orth(\ten)$-orbits of $(-4)$-vectors in $\ten$ [@AEGS25, §2.3].
   One orbit (@def:group-orbit) consists of the vectors $\delta$ with $\delta^{\perp\ten}\cong T_\Nod = U\oplus\generators{4}\oplus E_8(2)$; let $\mch^{\mathrm{nod}}_{-4}\iscontainedin\mch_{-4}$ be the union of their hyperplanes.
   The divisor $\mcm^{\mathrm{nod}}_\En \definedas \qty{\mch^{\mathrm{nod}}_{-4}\sm\mch_{-2}}/\Orth(\ten)$ parametrizes nodal (@def:nodal-enriques-surface) Enriques surfaces [@AEGS25, §2.3].
   The quotient $\bD(T_\Nod)/\Orth(T_\Nod)$ is a quasi-projective variety of dimension $9$, and $\mcm^{\mathrm{nod}}_\En$ is birationally isomorphic to it [@DK13, §3, Prop. 3.1].
   The other orbit gives the divisor of unigonal Enriques surfaces (@prop:coble-and-unigonal-heegner-divisors).
3. The quotient $\mch_{-2}/\Orth(\ten)$ is birationally isomorphic to the moduli space $\mcm_\Co$ of Coble surfaces (@def:coble-surface) (@prop:coble-moduli-heegner-divisor).

:::

::: {#fig-period-domain-hyperplanes .figure}
\input{tikz/fig_type_iv_hsd.tex}

The period domain $D_{\ten}$ together with the hyperplanes $v_i^{\perp\ten}$ cut out by vectors $v_i$ of fixed negative norm.
The quotient by $\Orth(\ten)$ of the union $\mch_{-2}$ of the hyperplanes of the vectors of norm $-2$ is birationally isomorphic to $\mcm_\Co$ (@prop:coble-moduli-heegner-divisor).
:::

::: {.proposition #prop:coble-period-domain title="The period domain of Coble surfaces"}

Let $C\iscontainedin\PP^2$ be an irreducible plane sextic with ten nodes $p_1, \ldots, p_{10}$, let $S$ be the blowup of $\PP^2$ at $p_1, \ldots, p_{10}$, and let $X$ be the double cover of $S$ branched along the proper transform (@def:strict-transform) of $C$.
Let $E_0$ be the pullback to $X$ of a line in $\PP^2$, and let $E_1, \ldots, E_{10}$ be the inverse images in $X$ of the exceptional curves over $p_1, \ldots, p_{10}$.

1. $X$ is a K3 surface, and the classes $e_0, e_1, \ldots, e_{10}$ of $E_0, E_1, \ldots, E_{10}$ span a sublattice of $\Pic(X)$ isometric to
$$
S_\Co \definedas \generators{2}\oplus \generators{-2}^{10} = \latI_{1, 10}(2) = (11, 11, 1)_1 \cong \generators{-2} \oplus E_{10}(2)
.
$$
The lattice $S_\Co$ is $2$-elementary of signature $(1, 10)$ with $A_{S_\Co}\cong(\bZ/2\bZ)^{11}$ [@DK13, §3].
2. The orthogonal complement of this sublattice in $H^2(X,\ZZ)\cong\lkt$ is a $2$-elementary lattice of signature $(2, 9)$ with discriminant form $-q_{S_\Co}$ [@DK13, §3; @Nik80, Cor. 1.6.2]. Its isomorphism (@def:isomorphism-of-objects) class is determined by $-q_{S_\Co}$ [@DK13, §3; @Nik80, Thm. 3.6.2], so
$$
T_\Co \definedas S_\Co^{\perp \lkt} = (11, 11, 1)_2 \cong \generators{2} \oplus E_{10}(2)
.
$$

:::

::: {.notation #not:coble-classical-moduli-space title="The intrinsic classical Coble period space" defines="$M_\Co$; $\mcm_\Co$; $D_{\mathrm{cl}}^{\mathrm{un}}$"}

Let $D_{\mathrm{cl}}^{\mathrm{un}}\subset D_{T_\Co}^+$ be the periods of K3 covers whose quotient surface admits a plane model with ten distinct ordinary nodes. Write
$$
M_\Co=\mcm_\Co=D_{\mathrm{cl}}^{\mathrm{un}}/\Orth^+(T_\Co).
$$
This is the classical Coble moduli variety of [@DK13, Proposition 3.2], with its identification of geometric points with surface isomorphism classes supplied by the following lemma. A plane presentation and a labelling of its exceptional curves are not retained. The notation does not assert a universal surface or cover family over this variety.
:::

::: {.lemma #lem:d2a-coble-moduli-quotient title="The classical Coble moduli space as a period quotient"}

The locus $D_{\mathrm{cl}}^{\mathrm{un}}$ is open, and the classical surface isomorphism classes are parametrized by
$$
M_\Co=D_{\mathrm{cl}}^{\mathrm{un}}/\Orth^+(T_\Co)
\subset D_{T_\Co}^+/\Orth^+(T_\Co)
\cong\Omega_{T_\Co}/\Orth(T_\Co).
$$
This is the intrinsic period-space assertion of [@DK13, Proposition 3.2]. It does not identify $M_\Co$ with the ordered-configuration quotient $B_{\mathrm{pts}}$ of @prop:coble-moduli-git.
:::

::: {.proof}

Apply [@DK13, Proposition 3.2] to $N=\generators{2}\oplus E(2)=T_\Co$, with the source's classical restriction immediately preceding the proposition. The passage from its full type-IV domain to a chosen component is @lem:period-quotient-full-domain. Openness also follows from the openness of the classical substack (@thm:coble-classical-substack-is-open-dense-and-proper(2)) and the local period charts of @thm:coble-atlas.

The fixed lattice in this statement is the orthogonal complement $N=M^\perp$ of the invariant lattice $M$ in K3 cohomology. The Hodge space $H^{2,0}(X)$ is a complex line in $N_\CC$; its real and imaginary parts span the oriented positive real two-plane defining the period. The actual transcendental lattice is $\Pic(X)^\perp\subseteq N$, with equality on the locus $\Pic(X)=M$. Extra algebraic classes can make this inclusion strict. The period-space statement concerns the fixed lattice $N$ throughout.

The GIT sentence at the beginning of [@DK13, §3] and its later intrinsic period statement require this distinction: ordered configurations modulo projectivities retain a plane presentation. The comparison with surface isomorphism classes forgets that presentation and has additional identifications (@prop:coble-plane-model-comparison).
:::

::: {.remark #rmk:coble-orthogonal-quotient title="The orthogonal quotient of the Coble period domain"}

The quotient $D_{T_\Co}^+/\Orth^+(T_\Co)$ is a normal quasi-projective variety (@def:projective-variety) of dimension $9$, and the intrinsic classical moduli space $\mcm_\Co$ of @not:coble-classical-moduli-space is isomorphic to an open subset of it (@lem:d2a-coble-moduli-quotient).
:::

::: {.proposition #prop:coble-moduli-heegner-divisor title="The Coble moduli space as a Heegner divisor"}

The lattice $T_\Co\cong\generators{2}\oplus E_{10}(2)$ is isometric to the orthogonal complement of a $(-2)$-vector in $\ten = U\oplus E_{10}(2)$.
The quotient of the $(-2)$-Heegner divisor $\mch_{-2}$ in $\bD(\ten)$ by $\Orth(\ten)$ is birationally isomorphic to $\mcm_\Co$ [@DK13, §3].

:::

::: {.theorem #thm:coble-moduli-rational title="Rationality of the Coble moduli space"}

Let $\mcm'_{5,\cusp}$ be the moduli space of plane quintics $C$ with a cusp $p$ such that the tangent line $L$ of $C$ at $p$ is tangent to $C$ at a nonsingular point $q$ of $C$.
Then $\mcm_\Co$ is birationally isomorphic to $\mcm'_{5,\cusp}$ [@DK13, §4, Thm. 6.3], and $\mcm_\Co$ is a rational variety [@DK13, Thm. 6.4].

:::

## The sextic moduli construction

::: {.notation #not:sextic-singular-type title="Moduli of sextics of a fixed singular type" defines="$\mcv_T$; $\mcm_T$; $\wh X$; $X$; $H$; $L$; $\Delta$; $P$; $Q$"}

For an ADE root lattice $R$, a **singular type** $T$ is a chosen irreducible component of the stratum of reduced sextics whose singularities have root lattice $R$, as in [@YZZ25, Introduction and §2.1]. Write $\mcv_T$ for the corresponding sextic forms, so $\PP\mcv_T$ is that component, and
$$
\mcm_T \definedas \PP\mcv_T \modmod \SL_3
$$
for the moduli space of such curves, the quotient being taken in the sense of geometric invariant theory [@YZZ25 §2.1].
Let $\wh X$ be the double cover of $\PP^2$ branched along $Z$, let $X$ be its minimal resolution (@def:minimal-resolution-of-surface-singularity) --- a K3 surface --- and let $H\in\Pic(X)$ be the pullback of the line class, so $H^2 = 2$.
The exceptional curves of $X\to\wh X$ span a copy $L\iscontainedin\Pic(X)$ of the root lattice $R$, with the exceptional classes as a base (@def:root-system-base) $\Delta$.
Write $P$ for the primitive (@def:primitive-embedding) hull of $\generators H\oplus L$ in $H^2(X;\ZZ)$ and $Q \definedas P^{\perp H^2(X;\ZZ)}$, of signatures (@def:signature) $(1,\rank R)$ and $(2, 19 - \rank R)$ [@YZZ25 §2.3].
For a general member of $\mcv_T$ one has $\Pic(X) = P$ [@YZZ25 §3.3].

For $R=A_1^{\oplus10}$ there are five distinct types (@thm:five-ten-nodal-sextic-types). Let $T_{\mathrm{irr}}$ denote the type with integral rational branch sextic. Throughout the one-boundary Coble period and GIT constructions the older symbols $\Gamma_{10A_1}$, $\Sigma_{10A_1}$ and $\mathcal H_{10A_1}^*$ mean the group, stratum and arrangement for this specified $T_{\mathrm{irr}}$, not for the union of all five types. The other four have the distinct marked primitive hulls of @prop:ten-nodal-sextic-marked-glue.
:::

::: {.proposition #prop:coble-is-the-ten-nodal-sextic-type title="The Coble lattices belong to the integral ten-nodal sextic component"}

Let $Z$ have singular type $T_{\mathrm{irr}}$ with root lattice $10A_1$, so that $Z$ is rational by @lem:rational_sextic_ten_nodes, and $X$ is the K3 cover of the Coble surface (@def:coble-surface) $S = X/\iota$.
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

The quotient of the primitive hull $P$ by $\generators H\oplus L$ is $(\ZZ/2)^{l'-1}$, where $l'$ is the number of irreducible components of $Z$ [@YZZ25 §5.3]; for an irreducible sextic $l' = 1$, so no saturation occurs and $P = \generators H\oplus L$.
With $H^2 = 2$ and $L = A_1^{\oplus 10} = \generators{-2}^{\oplus 10}$ this is $\generators 2\oplus\generators{-2}^{\oplus 10} = \latI_{1,10}(2)$, which is $S_\Co$ by @prop:coble-invariant-lattice.
Taking orthogonal complements in $\lkt$ gives $Q = T_\Co$, and the polarized-K3 dimension corollary (@cor:m-polarized-k3-dimension) gives the dimension.
:::

::: {.theorem #thm:five-ten-nodal-sextic-types title="The five components of the ten-node sextic stratum"}
Over $\CC$, the reduced sextics with exactly ten ordinary nodes and no other singularities have exactly five singular types. They are distinguished by component-degree partitions $6$, $5+1$, $4+2$, $3+3$, and $4+1+1$, with the internal node counts and genera below. Each component has dimension seventeen. Only the first is $T_{\mathrm{irr}}$.
:::

::: {.proof}
Let \(\Sigma_{10}\subset\mathbb P^{27}\) be the locus of reduced plane sextics with exactly ten ordinary nodes and no other singularities. Write \(Z=\bigcup_{i=1}^l Z_i\) for the distinct irreducible components, \(d_i=\deg Z_i\), and \(\delta_i\) for their self-nodes. Every intersection between distinct components is transverse, no three components meet at a point, and no intersection is a self-node of a component (otherwise the total curve would not have an ordinary node). Bézout and the genus formula therefore give

\[
\sum_i d_i=6,\qquad
\sum_i\delta_i+\sum_{i<j}d_i d_j=10,\qquad
0\le\delta_i\le(d_i-1)(d_i-2)/2.
\]

The only partitions of 6 with \(\sum_{i<j}d_id_j\le10\) are \(6,5+1,4+2,3+3,4+1+1\). Indeed a largest part at most 3 gives at least 11 crossings except for \(3+3\); the partitions with largest part 4 or greater are precisely those listed. The node equation determines the internal counts uniquely, up to exchanging the two cubics.

| Component degrees | Self-node counts | Intersection nodes | Genera of normalized components |
| --- | --- | ---: | --- |
| \(6\) | \(10\) | 0 | \(0\) |
| \(5+1\) | \(5,0\) | 5 | \(1,0\) |
| \(4+2\) | \(2,0\) | 8 | \(1,0\) |
| \(3+3\) | \(1,0\) | 9 | \(0,1\) |
| \(4+1+1\) | \(1,0,0\) | 9 | \(2,0,0\) |

Each row is realized and gives exactly one irreducible component, as follows. For every \(d_i,\delta_i\) in the table, the irreducible nodal Severi variety is nonempty, irreducible, and has dimension \(\binom{d_i+2}{2}-1-\delta_i\). For an independent modern reference with the full nonemptiness bound, see Christ–He–Tyomkin, [*On the Severi problem in arbitrary characteristic*, Publ. Math. IHÉS 137 (2023), Proposition 6.3, pp. 36–37, and Theorem 7.1, p. 40](https://www.numdam.org/item/10.1007/s10240-022-00135-x.pdf#page=40). Their decorated irreducible loci are nonempty for \(0\le\delta_i\le p_a(d_i)\), and the general curve is nodal; the exactly-nodal locus is open in the decorated locus and its finite-fiber image is the stated Severi variety. Lines and smooth conics are simply the corresponding open linear systems.

Take the product of these varieties and restrict to the nonempty open locus of transverse pairwise intersections, avoiding the finitely many self-nodes and all triple intersections. Such general position exists by general projective translates: the action on \(\mathbb P^2\) is transitive, so general translates meet transversely along smooth loci and avoid the specified finite sets; then the next component can avoid all previous intersection points. Multiplication of the component equations maps this product to the indicated row of \(\Sigma_{10}\). Its fibers are finite by unique factorization, including when degrees repeat. The image is constructible and irreducible, and its dimension is

\[
\sum_i\left(\frac{d_i(d_i+3)}2-\delta_i\right)
=\frac{6^2+3\cdot6}{2}-10=17.
\]

By YZZ, Introduction and §2.1, every component of \(\Sigma_{10}\) has dimension 17. The closure within \(\Sigma_{10}\) of each row is consequently a component. Different rows cannot be dense in the same irreducible component: disjoint dense constructible subsets of an irreducible Noetherian space would contain intersecting nonempty opens. The finite union of the five rows exhausts \(\Sigma_{10}\), so there are exactly five components. In fact equisingular deformation preserves the component degrees and internal genera, by simultaneous normalization of a nodal equisingular family; the dimension argument already establishes the component count without needing that additional fact.

Only the first row is the rational irreducible nodal Severi locus. The numerical equality in @cor:ten-nodal-sextic-dimension is valid for every row, but equality of the loci, primitive lattices, or period groups does not follow from that equality.


:::

::: {.proposition #prop:ten-nodal-sextic-marked-glue title="Primitive hull and node-permutation stabilizer for each ten-nodal type"}
For the five types of @thm:five-ten-nodal-sextic-types the primitive hull $P$ of $B=\ZZ H\oplus A_1^{\oplus10}$ has $P/B\simeq(\ZZ/2)^{l-1}$ generated by the ramification words specified below. Its discriminant length is respectively $11,9,9,9,7$, with $\delta=1$ in all five cases. Its exact group fixing $H$ and preserving the set of ten effective node roots is respectively
$$\mathfrak S_{10},\quad\mathfrak S_5\times\mathfrak S_5,\quad\mathfrak S_8\times\mathfrak S_2,\quad\mathfrak S_9,\quad(\mathfrak S_4\times\mathfrak S_4)\rtimes C_2.$$
These are marked lattice stabilizers, not a new geometric monodromy assertion. Only the first type has $P=S_\Co$ and $P^\perp=T_\Co$.
:::

::: {.proof}
Let \(H\) be the pullback of the line class on the resolved double sextic, and \(r_j\), \(1\le j\le10\), the effective exceptional roots above the nodes. Put

\[
B=\mathbb ZH\perp\bigoplus_{j=1}^{10}\mathbb Zr_j
 \simeq I_{1,10}(2),\qquad P=\operatorname{Sat}_{H^2(X,\mathbb Z)}B.
\]

Here \(H^2=2,\ r_j^2=-2\). In the nodal case the covering involution fixes \(B\) pointwise; by [@YZZ25, v2, Corollary 5.4, Lemmas 5.6--5.7 and Proposition 5.9], \(P/B\cong(\mathbb Z/2)^{l-1}\), generated by the classes of the ramification components. See also the original nodal result [@YZ23, Proposition 3.4]. This is a statement about the primitive hull, not an assumption that every surface has generic Picard rank.

Here is the explicit embedded glue. Blow up the ten nodes of \(\mathbb P^2\); the branch components are their disjoint smooth proper transforms. For \(Z_i\), the pullback of its proper transform is twice its ramification component class. Its class in \(A_B=B^\vee/B\cong\mathbb F_2^{11}\), in the coordinates \(H/2,r_1/2,\ldots,r_{10}/2\), is

\[
w_i=(d_i\bmod2,\ {\bf1}_{I_i}),
\]

where \(I_i\) consists of the intersection nodes of \(Z_i\) with the other components. The self-node multiplicity two drops out modulo \(B\); the intersection-node multiplicity one contributes its coordinate. Signs likewise do not matter modulo \(B\). Thus \(G=P/B=\langle w_i\rangle\), and their sum is zero. The finite quadratic form on \(A_B\) is \((a-\operatorname{wt}(x))/2\bmod2\mathbb Z\) for binary coordinates \((a,x)\). Directly, \(A_P=G^\perp/G\) (pairing with \(P\) is equivalent to annihilating \(G\) in \(A_B\)). Each row has at least one self-node, which is outside every glue-word support; its class \(r_j/2\) belongs to \(G^\perp\) and has square \(-1/2\bmod2\mathbb Z\). Hence the discriminant parity is 1 in every row, and the length is \(11-2(l-1)\). The orthogonal complement \(Q=P^\perp\) has the opposite finite quadratic form by unimodular primitive gluing.

More precisely, writing \(\Delta=\{r_1,\dots,r_{10}\}\), the finite group \(O(P,H,\Delta)\) of isometries fixing \(H\) and preserving \(\Delta\) as a set is **exactly the stabilizer of \(G\) under the node permutations \(S_{10}\)**. An isometry in this group is determined on \(P_\mathbb Q=B_\mathbb Q\); conversely a permutation extends to \(P\) iff it preserves \(G\), because \(P\) is its full inverse image in \(B^\vee\).

| Degrees | \([P:B]\) | \(|A_P|=|A_Q|\) | \(O(P,H,\Delta)\) |
| --- | ---: | ---: | --- |
| \(6\) | 1 | \(2^{11}\) | \(S_{10}\) |
| \(5+1\) | 2 | \(2^9\) | \(S_5\times S_5\) |
| \(4+2\) | 2 | \(2^9\) | \(S_8\times S_2\) |
| \(3+3\) | 2 | \(2^9\) | \(S_9\) |
| \(4+1+1\) | 4 | \(2^7\) | \((S_4\times S_4)\rtimes C_2\) |

In each two-component case there is a single nonzero glue word, with intersection support of size 5, 8, or 9. Its stabilizer is precisely the product of symmetric groups on the support and its complement. In the last case, the two line words have \(H\)-coordinate one, each with five node coordinates; their supports share the unique line–line node and otherwise are disjoint four-element sets (the two line–quartic intersections). Their sum is the even \(H\)-coordinate quartic word. An allowed permutation fixes or interchanges the two line words, so it fixes the line–line node and the sole quartic self-node, and independently permutes the two four-element sets with the option of exchanging them. This proves the final group. These are exact marked arithmetic stabilizers on \(P\), not an assertion about geometric monodromy or about surjectivity of arbitrary restriction maps from the whole K3 lattice.


:::

::: {.proposition #prop:sextic-cover-involution-on-root-lattice title="The covering involution on the root lattice"}

In the setting of @not:sextic-singular-type, let $\iota$ be the covering involution of $X$, let $p\colon X\to S = X/\iota$ be the quotient map, and let $f\colon S\to\PP^2$ be the minimal blowup such that the strict transform (@def:strict-transform) of $Z$ is smooth.
Then $H^2(S,\ZZ)\cong\generators{f^*h}\oplus\Lambda_S$, where $h$ is the class of a line and $\Lambda_S$ is the lattice that arises from the blowup $f$ [@YZZ25, §5.2].
Let $L^\iota$ be the sublattice of $L$ fixed by $\iota$.

1. $\iota = -w_0(L)$ as automorphisms of $L$, where $w_0(L)$ is the longest element of $W(L)$ with respect to $\Delta$ [@YZZ25, §5.2].
2. The map $p^*\colon H^2(S,\ZZ)(2)\to H^2(X,\ZZ)$ is an injective (@def:injective-map) morphism of lattices that maps $f^*h$ to $H$, and it induces a finite-index extension $\Lambda_S(2)\injects L^\iota$ [@YZZ25, §5.3].
3. $L^\iota/\Lambda_S(2)\cong(\ZZ/2)^m$, where $m$ is the number of exceptional curves of $S$ that lie in the branch locus of $p$ [@YZZ25, §5.3].
4. If $Z$ has only singularities of types $A_1$, $D_{2n}$ with $n\geq 2$, $E_7$ and $E_8$, then $L^\iota = L$. If $Z$ has only singularities of type $A_1$, then $\Lambda_S(2)\cong L$ as lattices [@YZZ25, §5.3].

:::

::: {.theorem #thm:occult-period-map-sextics title="The occult period map and its image"}

Let $\Gamma_T$ be the image of
$$
\Orth\bigl(H^2(X;\ZZ),\, \Delta,\, H\bigr) \too \Orth(Q)
,
$$
restricted to the subgroup preserving a chosen component $D(Q)$; it is arithmetic of finite index (@def:index) in $\Orth(Q)$, and contains every isometry of $Q$ acting trivially on $A_Q$ [@YZZ25 §3.1].
The **occult period map (@def:period-map)**
$$
\per_T\colon \mcm_T \too \Gamma_T\backslash D(Q)
$$
is an algebraic open embedding with image $\Gamma_T\backslash\bigl(D(Q) - \mch_T\bigr)$, where $\mch_T$ is the arrangement of hyperplanes $r^{\perp Q}$ for roots $r$ orthogonal to $H$ and not lying in $L$.
When $T$ is a nodal (@def:nodal-enriques-surface) type, $\per_T$ is moreover an isomorphism of orbifolds onto $P\Gamma_T\backslash(D(Q) - \mch_T)$ [@YZZ25 §1, §3.2, §3.3, §6.2].
:::

::: {.proof}

This is [@YZZ25, Prop. 3.2, Thms. 3.3, 3.4 and 4.11, Prop. 6.6].
:::

::: {.theorem #thm:git-equals-looijenga title="The GIT compactification is a Looijenga compactification"}

Let $\Lambda_1 \definedas H^{\perp\lkt}$, of signature (@def:signature) $(2,19)$ with $A_{\Lambda_1}\cong\ZZ/2$, and let $\Gamma_1$ be the arithmetic group (@def:arithmetic-group) (@def:group) of the degree-$2$ K3 moduli space $\Gamma_1\backslash D(\Lambda_1)$.
The roots of $\Lambda_1$ fall into two $\Gamma_1$-orbits, of divisibility (@def:lattice-divisibility) $1$ and $2$, cutting out arrangements $\mch_\Delta$ and $\mch_\infty$; the roots of $L$ all have divisibility $1$, so they contribute to $\mch_\Delta$ only [@YZZ25 §4.1, §4.2].
Set
$$
\mch^{*}_T \definedas \mch_\infty \intersect D(Q) \iscontainedin \mch_T
.
$$
Then $\per_T$ extends to an isomorphism (@def:isomorphism-of-objects)
$$
\wh{\mcm}_T \;\cong\; \overline{\Gamma_T\backslash D(Q)}^{\,\mch^{*}_T}
$$
between the GIT compactification of $\mcm_T$ and the Looijenga compactification of @def:looijenga-compactification applied to $\Gamma_T\backslash(D(Q) - \mch^{*}_T)$, compatibly with the corresponding statement of Shah and Looijenga for the whole space of sextics, $\overline{\mcm}\cong\overline{\Gamma_1\backslash D(\Lambda_1)}^{\,\mch_\infty}$ [@Sha80; @Loo02]; the two vertical maps of the resulting square are normalizations onto their images [@YZZ25 §4.2].
:::

::: {.proof}

This is [@YZZ25, Thm. 4.1, Lem. 4.8 and Thm. 4.11].
:::

::: {.proposition #prop:sextic-group-as-normalizer title="The arithmetic group as a normalizer"}

Let $\Gamma_W$ be the normalizer of the Weyl group (@def:weyl-group) (@def:group) $W = W(L)$ in the group $\Gamma_1$ of @thm:git-equals-looijenga, transported to $H^2(X;\ZZ)$ by a marking.
Then $\Gamma_T$ is the restriction $\Gamma_W|_Q$ of $\Gamma_W$ to $Q$ [@YZZ25, §4.2].
For $T=T_{\mathrm{irr}}$, $L=\bigoplus_{i=1}^{10}\ZZ\alpha_i$ with $\alpha_i^2 = -2$, and $W(L)$ is generated by the reflections $s_{\alpha_i}$, each of which acts by $-1$ on $\ZZ\alpha_i$ and fixes the other summands, so
$$
W(L) = \theset{\pm 1}^{10},
\qquad
\Gamma_{10A_1} = \Gamma_W|_{Q},
\qquad
\Gamma_W = N_{\Gamma_1}\bigl(\theset{\pm1}^{10}\bigr)
.
$$

:::

::: {.lemma #lem:ten-a1-permutation-forces-strictness title="A permutation of the ten classes puts $\Gamma_{10A_1}$ outside the discriminant kernel"}

Let $\Lambda_1 = H^{\perp\lkt}$ with $A_{\Lambda_1}\cong\ZZ/2$ (@thm:git-equals-looijenga), let $P\definedas\generators{r_1,\dots,r_{10}}\cong A_1^{\oplus 10}$ be the span of the ten classes $r_i$ with $r_i^2 = -2$, and let $Q\definedas P^{\perp\Lambda_1}$ be the lattice $T_\Co$ of @thm:occult-period-map-sextics [@YZZ25, §3.1]. Then $\abs{A_P} = 2^{10}$, $\abs{A_Q} = 2^{11}$ and
$$[\Lambda_1 : P\oplus Q]^2 = \frac{\abs{A_P}\abs{A_Q}}{\abs{A_{\Lambda_1}}} = 2^{20},$$
so the gluing subgroup $H_0 = \Lambda_1/(P\oplus Q)\leq A_P\oplus A_Q$ has order $2^{10} = \abs{A_P}$ and, its projection to $A_P$ being injective (@def:injective-map) [@Nik80, Prop. 1.5.1], it projects isomorphically onto $A_P$.
If some $g\in\Gamma_W$ acts nontrivially on $A_P$ --- in particular if its signed permutation of the ten classes is not a diagonal change of signs, so that it carries $r_i$ to $\pm r_j$ with $i\neq j$ --- then $\Gamma_{10A_1}\not\subseteq\discriminantkernel{T_\Co}$, and the inclusion $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{10A_1}$ is strict.
:::

::: {.proof}

Let $g\in\Gamma_W$ be such an element, with $\psi\definedas\restrictionof{g}{P}$, $\varphi\definedas\restrictionof{g}{Q}$ and class actions $\bar\psi$, $\bar\varphi$; here $g(P) = P$ because $\Gamma_W$ normalizes $W(L)$, whose generators determine the classes $r_i$ up to sign (@prop:sextic-group-as-normalizer). The isometry $g$ preserves $P\oplus Q$ and $\Lambda_1$, hence preserves $H_0$, which projects isomorphically onto $A_P$: put $\gamma\definedas p_Qp_P^{-1}$, so that $H_0$ is the graph of $\gamma$ over $A_P$. For $x\in A_P$ the class $(x,\gamma x)$ lies in $H_0$, hence so does $(\bar\psi x,\bar\varphi\gamma x)$, and a graph meets the fibre over $\bar\psi x$ in one point: $\bar\varphi\gamma x = \gamma\bar\psi x$. If $\bar\psi\neq\id$ then $\bar\varphi$ is not the identity on $\gamma(A_P)$, hence $\varphi\notin\discriminantkernel{Q} = \discriminantkernel{T_\Co}$. Since $\Gamma_{10A_1} = \Gamma_W|_Q$ (@prop:sextic-group-as-normalizer), it contains this $\varphi$; and $\widetilde\Orth^+(T_\Co)\subseteq\discriminantkernel{T_\Co}$ by its definition (@def:gamma-co-groups). Finally $\bar\psi[r_i/2] = [\pm r_j/2]\neq[r_i/2]$ for $i\neq j$, because $r_j\mp r_i$ has a coordinate equal to $1$ and so is not in $2P$.
:::

::: {.remark #rmk:coble-moduli-functor title="Two quotients in the source, and which one $\Gamma_\Co$ is the monodromy of"}

The source gives both quotients, in the same section. For lattice polarized K3 surfaces --- isomorphism classes of pairs $(X,j)$ with $j\colon M\injects\operatorname{Pic}(X)$ a primitive embedding --- the arithmetic period quotient described by the source is
$$\mcm_{\mathrm{K3},M} = \mathcal D(N)/\Orth(N)^*, \qquad \Orth(N)^* = \ker\bigl(\Orth(N)\too\Orth(A_N)\bigr),$$
with $N = M^{\perp L_{\mathrm{K3}}}$ [@DK13, §3]; for the pair $M = \generators{2}\oplus\generators{-2}^{\oplus 10}$, $N = T_\Co$ of [@DK13, (3.6)] this is $\bD(T_\Co)/\discriminantkernel{T_\Co}$, the quotient by the discriminant kernel. For *unpolarized* Coble surfaces the same source gives $\mcm_\Co$ as an open subset of $\bD(N)/\Orth(N)$ [@DK13, Prop. 3.2], the quotient by the full orthogonal group.

The displayed quotients concern different moduli data, and neither computes transport merely by describing isomorphism classes. The corrected marked ample theory is [@AE25, Theorem 4.7 and Corollary 4.8], with a fixed very irrational ample class in the invariant lattice; for the unpolarized involution problem the actual marked space and its quotient are [@AEH24, Definition 2.2, Lemmas 2.7--2.8 and Theorem 2.10]. The discriminant condition for an ambient K3 isometry preserving $M$ is equality of the two discriminant actions under the gluing anti-isometry, not triviality of either action separately. Triviality follows when $M$ is fixed pointwise. Accordingly @cor:coble-invariant-marking-monodromy gives the stable positive group for the invariant-marked stack on the specified component, whereas @thm:gamma-co-is-the-stack-monodromy gives $\Gamma_\Co=\Orth^+(T_\Co)$ for the actual unmarked stack. The restriction to the *stable* Enriques arithmetic group in @prop:gamma-co-images(1) does not lift the full unmarked Coble monodromy. The actual comparison of lattice systems on stacks is @thm:coble-vhs-marking-cover.
:::

::: {.question #qst:sextic-group-comparison title="The presentation bases and the remaining resultant-family sign"}

$\fco$ is the arithmetic quotient of $D(T_\Co)$ by $\Gamma_\Co=\Orth^+(T_\Co)$ (@def:gamma-co-groups and @thm:gamma-co-is-the-stack-monodromy). On the effective labelled plane base $B=V/\PGL_3$ the specified family's image $\Gamma_\Co(B)$ is contained in the stable positive group, a proper subgroup of $\Gamma_\Co$. By @thm:gamma-co-is-stable(2), its index in the stable group is one or two; the remaining question is the central sign for this particular integral lift (@qst:gamma-co-sign-is-realised). The cusp counts for the stable quotient are therefore not counts for the universal unmarked group.
The unlabelled base $\bar B$ has $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, and
$$\widetilde\Orth^+(T_\Co)\;\iscontainedin\;\Gamma_{10A_1}\;\iscontainedin\;\Orth^+(T_\Co)$$
with both inclusions strict (@lem:ten-a1-permutation-forces-strictness and the index $12\,951\,552>1$ of @thm:gamma-co-sextic-group(3)); the index of $\Gamma_\Co(B)$ in $\Gamma_\Co(\bar B)$ is $10!$ (@lem:gamma-co-labelled-index), the index of $\Gamma_{10A_1}$ in $\Orth^+(T_\Co)$ is $12\,951\,552$ (@thm:gamma-co-sextic-group(3)), and that of $\Gamma_\Co(B)$ in $\Gamma_{10A_1}$ is $10!$ times the open index $[\widetilde\Orth^+(T_\Co):\Gamma_\Co(B)]$, which is @qst:gamma-co-sign-is-realised.
The ten nodes determine the sextic in a fixed plane by Bézout. The actual plane-model forgetful functor is not full and is not injective on isomorphism classes, by the explicit Bertini and Cremona comparisons in @prop:coble-plane-model-comparison. Thus plane presentations and intrinsic surfaces are already proved to be different moduli objects. The arithmetic model $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ of $\Gamma_{\Co,2}$ is a different group (@thm:coble-monodromy-versus-enriques).
The actual polarized group contains the stable positive group and equals $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. It is not contained in the plane-presentation bound $\Gamma_{10A_1}$ (@prop:coble-monodromy-equality-false). The particular labelled polarized family has monodromy $\Gamma_\Co(B)$ and maps to the actual stack, so its image is contained in the actual group.

The remaining unknown in this question is exactly the index-one-or-two central-sign question for the specified resultant-square-root family $B$, owned by research#663. The equation-marked family and the universal cover stacks have their separately proved images; replacing $B$ by either of them changes the question.
:::

::: {.proposition #prop:sextic-root-lattice-counts title="Root lattices of plane sextics"}

The root lattices $R$ that arise from a singular type of plane sextic with simple singularities have been classified [@Ura88; @Yan96].
The maximal rank of such an $R$ is $19$, and the number of such $R$ of rank $19$, $18$, $17$, $16$ is $519$, $987$, $975$, $782$ respectively [@YZZ25, §1; @Yan96, Thm. 2.1].

:::

## The two Coble families and their bases {#sec-coble-families-d2}

Statements D2a and D2b of research#786 ask for the two families whose variations of Hodge structure define $\Gamma_\Co$ and $\Gamma_{\Co,2}$: for each, a base, its fibres, and the local system of lattices with fibre $T_\Co = \generators{2}\oplus E(2)$ of [@DK13, (3.6)].
The actual bases defining the two groups are the cover-retaining moduli stacks of @thm:coble-chamber-stack-presentations. The explicit plane families constructed below map to these stacks and pull back their universal VHS (@lem:d2-unpolarised-family, @lem:d2-local-system). Their effective presentation groups need not be the universal groups. The classical period map of [@DK13, Prop. 3.2] is compared in @lem:d2a-period-map, and the degree-two period map has image in the normalization of $\Delta_2$ as specified in @lem:d2-degree-two-base, not an identification of its base with the entire divisor. The actual universal groups and VHS are computed in @thm:gamma-co-is-the-stack-monodromy and @thm:coble-vhs-marking-cover.
@rmk:d2-what-is-open records what no source read supplies, and @rmk:d2-corrections what this section changes.

::: {.notation #not:d2-plane-sextic-base title="The plane-sextic base and its quotients" defines="$V$; $B$; $\bar B$; unlabelled base; $U$; $B_{\mathrm{pts}}$"}

Let $\abs{\OO_{\PP^2}(6)}$ be the linear system of plane sextics and put
$$
V\definedas\theset{(Z;p_1,\dots,p_{10})\in\abs{\OO_{\PP^2}(6)}\times(\PP^2)^{10}\ \st\ p_1,\dots,p_{10}\ \text{are distinct},\ Z\ \text{is irreducible},\ \operatorname{Sing}Z=\{p_1,\dots,p_{10}\}\ \text{and each } p_i\ \text{is an ordinary double point}} .
$$
This is a locally closed (@def:locally-closed-subset) analytic subset (@def:closed-analytic-subset) of a product of projective spaces (@def:projective-morphism-of-schemes): irreducibility is open, and so is the conjunction "the $p_i$ are distinct ordinary double points (@def:ordinary-double-point) and there is no other singular point", the last because ordinary double points persist under small deformation of $Z$ (the equations $Z=\partial_xZ=\partial_yZ=0$ have invertible Jacobian, the Hessian, at an ordinary double point).
The effective group (@def:group) is $\PGL_3=\SL_3/\mu_3$: the scalars $\mu_3$ are the kernel (@def:kernel-cokernel) of $\SL_3\to\PGL_3$ and act trivially on both factors, so $\SL_3$ acts through $\PGL_3$ and $V/\SL_3=V/\PGL_3$; freeness is a statement about $\PGL_3$. The action of $\PGL_3$ on $V$ is free, and the $\SL_3$-stabilizer of every point of $V$ is $\mu_3$: the fixed points of a non-identity projectivity lie in the union of a line and a point, a line carries at most three nodes of $Z$, and no non-identity projectivity fixes all ten nodes (proved below). $S_{10}$ acts on the second factor and commutes (@def:commutative-diagram) with $\PGL_3$.
Write
$$B\definedas V/\PGL_3,\qquad \bar B\definedas[V/(\PGL_3\times S_{10})]=[B/S_{10}]$$
so that $B$ is a complex analytic space and $V\to B$ is a principal $\PGL_3$-bundle (proved below), while $\bar B$ is the quotient stack of $B$ by the finite group $S_{10}$, whose coarse space is $V/(\SL_3\times S_{10})$; $B\to\bar B$ is the quotient by $S_{10}$. The quotient $[V/(\SL_3\times S_{10})]$ is instead a $\mu_3$-gerbe over the effective quotient $\bar B$, not isomorphic to it: the kernel $\mu_3$ acts trivially on $V$. Likewise $[V/\SL_3]\to B$ is a $\mu_3$-gerbe. The family constructed below descends through the effective projective group, and the pulled-back family on the non-effective presentation has trivial $\mu_3$-action on its cohomology. The two conventions for the presentation therefore yield the same monodromy image when using that family.
Let $U\subset(\PP^2)^{10}$ be the locus of ordered node configurations, with the locally closed structure described in @prop:coble-node-configuration-presentation, and put
$B_{\mathrm{pts}}=U/\PGL_3$.
The map $V\to U$ forgets the sextic; it induces $B\cong B_{\mathrm{pts}}$ by that proposition. Both spaces retain the labelled plane model. Forgetting the plane model instead gives the classifying map $B\to\mathcal C^{\mathrm{an}}$ of the blown-up surface family; its period map lands in the intrinsic classical variety $M_\Co$ of @not:coble-classical-moduli-space. The same comparison from $\bar B$ forgets an unlabelled plane presentation.
:::

::: {.proposition #prop:coble-node-configuration-presentation title="The ordered nodes recover the sextic, not its intrinsic moduli class"}

The projection $V\to U$ is a $\PGL_3\times S_{10}$-equivariant isomorphism. Consequently $B\cong B_{\mathrm{pts}}$, and the family of @lem:d2-unpolarised-family transports to $B_{\mathrm{pts}}$. The maps from these presentation spaces to the intrinsic surface moduli retain the extra identifications of @prop:coble-plane-model-comparison.
:::

::: {.proof}

Over the configuration space of ten distinct ordered plane points, evaluate the first jets of sextic forms:
$$
H^0(\PP^2,\OO(6))\otimes\OO
\longrightarrow
\bigoplus_{i=1}^{10}J^1\OO(6)|_{p_i}.
$$
Its fibre kernel consists of sextics singular at all ten points. On $U$ this kernel has dimension one. Indeed it contains the irreducible sextic $Z$; an independent sextic in the kernel would meet $Z$ with multiplicity at least four at each node, contradicting Bézout's $36<40$ unless it contained $Z$, in which case it would be a scalar multiple. The evaluation map therefore has constant rank $27$ on this locus.

The rank-$27$ locus is locally closed, and its kernel is an invertible subbundle, commuting with base change. Restrict to the open locus where the resulting sextic is irreducible and has precisely the prescribed ten ordinary nodes; this gives the structure on $U$. Projectivizing the kernel recovers the unique sextic in families, so it is an inverse to $V\to U$. The construction is equivariant under changes of projective coordinates and permutations of the nodes. Passing to the geometric quotients proves $B\cong B_{\mathrm{pts}}$. No step forgets a plane model of the blow-up.
:::


$V$ is path connected, so $B$, $U$ and $B_{\mathrm{pts}}$ are path connected (@lem:d2-incidence-connected).


::: {.lemma #lem:d2-plane-sextic-freeness title="The fixed locus of a projectivity, and the principal bundle $V\to B$"}

Let $V$ and $B=V/\PGL_3$ be as in @not:d2-plane-sextic-base.

1. The fixed points of a non-identity projectivity of $\PP^2$ lie in the union of a line and a point.
2. Every line carries at most three nodes of $Z$, and no non-identity projectivity fixes all ten nodes; hence $\PGL_3$ acts freely on $V$, and the $\SL_3$-stabilizer of every point of $V$ is $\mu_3$.
3. Every point of $V$ has four nodes with no three collinear; for the four-element subsets $I$ of the labels the charts $S_I\to B$ of the proof make $B$ a complex analytic space and $V\to B$ a principal $\PGL_3$-bundle.
:::

::: {.proof}

(1) A projectivity of $\PP^2$ has at most three eigenvalues. With three distinct eigenvalues its fixed points are the three eigenvectors; with two, they are the projectivized eigenspace of the repeated eigenvalue, a point or a line, together with the eigenvector of the other eigenvalue; with one, it is $\lambda(\id+N)$ with $N$ nilpotent, and the fixed points are the projectivized kernel (@def:kernel-cokernel) of $N$, a point or a line. In every case the fixed locus lies in $L\cup\theset{P}$ for a line $L$ and a point $P$.

(2) If four nodes lay on a line $L$, then $Z\cdot L\ge4\cdot2=8>6=\deg Z$, so $L$ is a component of $Z$ by Bézout, against the irreducibility of $Z$; hence a line carries at most three nodes. By (1) a non-identity projectivity fixes at most three nodes on $L$ and at most one at $P$, so at most four of the ten and never all ten; hence the $\PGL_3$-stabilizer of a point of $V$ is trivial. The kernel of $\SL_3\to\PGL_3$ is $\mu_3$ and acts trivially, so the $\SL_3$-stabilizer is $\mu_3$.

(3) Three non-collinear nodes exist, since at most three lie on a line. For three non-collinear nodes $A,B,C$ the lines $AB$, $AC$, $BC$ carry at most three nodes each and contain $A,B,C$ twice each, so at most $3+3+3-3=6$ nodes lie on them and a fourth node $D$ lies outside; then $A,B,C,D$ have no three collinear. For a four-element subset $I$ of the labels let $V_I\subset V$ be the open set of configurations whose $I$-indexed nodes have no three collinear, fix a projective frame $q_1,\dots,q_4$, and let $S_I\subset V_I$ be the closed subset (@def:closed-subset) of configurations whose $I$-indexed nodes are $q_1,\dots,q_4$. The map $\PGL_3\times S_I\to V_I$, $(g,s)\mapsto g\cdot s$, is a bijection: a configuration $v\in V_I$ has a unique projectivity $g_v$ carrying its $I$-indexed nodes to $q_1,\dots,q_4$, because a projectivity is determined by the images of four points with no three collinear, and $v=g_v^{-1}(g_vv)$ with $g_vv\in S_I$. It is a homeomorphism because $v\mapsto g_v$ is given by solving a linear system whose determinant is nonzero on $V_I$. The composites $S_I\to V_I\to B$ are therefore charts; they cover $B$ by the first paragraph, and their transition maps are restrictions of the $\PGL_3$-action, hence analytic. So $B$ is a complex analytic space and $V\to B$ is a principal $\PGL_3$-bundle.
:::

::: {.lemma #lem:d2-incidence-connected title="The labelled ten-nodal sextics and their presentation quotients are connected"}

In the notation of @not:d2-plane-sextic-base, let
$$
q\colon V\too\Sigma,\qquad(Z;p_1,\dots,p_{10})\longmapsto Z,
$$
be the map that forgets the labels, onto its image $\Sigma\subset\abs{\OO_{\PP^2}(6)}$. Then:

1. $\Sigma$ is the set of reduced and irreducible plane sextics of geometric genus $0$ whose only singular points are nodes, the locus $U_{6,0}$ of [@HM98, Definition (1.48)]. The group $S_{10}$ acts freely on $V$ by permuting the labels, the fibres of $q$ are its orbits, and $q$ is a covering map.
2. $V$ is path connected (@def:path-connectedness). Equivalently, $\Sigma$ is path connected and the monodromy group of the covering $q$ at a sextic $Z_0\in\Sigma$, a group of permutations of the ten nodes of $Z_0$, is the full symmetric group.
3. $B=V/\PGL_3$, $U$ and $B_{\mathrm{pts}}=U/\PGL_3$ are path connected and their closures are irreducible, and the stack $\bar B=[B/S_{10}]$ is connected.
:::

::: {.proof}

1. *The image and the fibres.* The sextic $Z$ of a point of $V$ is irreducible, hence reduced, its singular points are ten ordinary double points (@def:ordinary-double-point), and its geometric genus is $0$ (@lem:rational_sextic_ten_nodes). Conversely, a reduced and irreducible sextic of geometric genus $0$ with only nodes has exactly ten nodes by the same lemma, and each ordering of them is a point of $V$ over it. Two points of $V$ over one sextic differ by a permutation of the labels, and a permutation that fixes a point of $V$ is the identity, the ten nodes being distinct.

*The covering.* Let $Z_0\in\Sigma$ have the nodes $p^0_1,\dots,p^0_{10}$. For each $i$ take affine coordinates $(x,y)$ of $\PP^2$ at $p^0_i$ and, for $Z$ near $Z_0$, an equation $F_Z(x,y)$ of $Z$ whose coefficients are analytic functions of $Z$. The Jacobian matrix in $(x,y)$ of the map $(Z,x,y)\mapsto(\partial_xF_Z,\partial_yF_Z)$ at $(Z_0,p^0_i)$ is the Hessian of $F_{Z_0}$ at $p^0_i$, which is invertible. By the implicit function theorem there are a neighbourhood $N_i$ of $Z_0$ in $\abs{\OO_{\PP^2}(6)}$, an open neighbourhood $D_i$ of $p^0_i$ and an analytic map $\pi_i\colon N_i\to D_i$ such that, for $Z\in N_i$, the point $\pi_i(Z)$ is the only point of $D_i$ at which $\partial_xF_Z=\partial_yF_Z=0$; take the $D_i$ pairwise disjoint. The set of pairs $(Z,p)$ with $p\in\Sing Z$ is closed in $\abs{\OO_{\PP^2}(6)}\times\PP^2$, and $\PP^2\sm\bigcup_iD_i$ is compact, so there is a neighbourhood $N\subset\bigcap_iN_i$ of $Z_0$ such that $\Sing Z\subset\bigcup_iD_i$ for all $Z\in N$. A sextic $Z\in\Sigma\intersect N$ has ten singular points, all of them in $\bigcup_iD_i$ and at most one of them in each $D_i$, namely $\pi_i(Z)$; so $\Sing Z=\theset{\pi_1(Z),\dots,\pi_{10}(Z)}$. Hence
$$
q^{-1}(\Sigma\intersect N)=\bigsqcup_{\sigma\in S_{10}}\theset{\qty(Z;\pi_{\sigma(1)}(Z),\dots,\pi_{\sigma(10)}(Z))\st Z\in\Sigma\intersect N},
$$
each of the $10!$ sets on the right is open in $q^{-1}(\Sigma\intersect N)$, being cut out by the conditions $p_j\in D_{\sigma(j)}$, and $q$ maps it homeomorphically onto $\Sigma\intersect N$, with the continuous inverse $Z\mapsto\qty(Z;\pi_{\sigma(1)}(Z),\dots,\pi_{\sigma(10)}(Z))$. So $q$ is a covering map.

2. *The equivalence.* Fix $v_0=(Z_0;p^0_1,\dots,p^0_{10})\in V$. By (1) a loop $\gamma$ of $\Sigma$ at $Z_0$ lifts to a path of $V$ from $v_0$ to $\sigma_\gamma v_0$ for exactly one $\sigma_\gamma\in S_{10}$. The permutation of the nodes of $Z_0$ along $\gamma$ determines $\sigma_\gamma$ and is determined by it, so the monodromy group is the full symmetric group if and only if every $\sigma\in S_{10}$ is a $\sigma_\gamma$. If $V$ is path connected, then so is its image $\Sigma$, and a path of $V$ from $v_0$ to $\sigma v_0$ projects to a loop $\gamma$ with $\sigma_\gamma=\sigma$. Conversely, let $\Sigma$ be path connected and let every $\sigma$ be a $\sigma_\gamma$. For $v\in V$, a path of $\Sigma$ from $q(v)$ to $Z_0$ lifts to a path of $V$ from $v$ to a point $\sigma v_0$ of the fibre over $Z_0$, and the lift of a loop $\gamma$ with $\sigma_\gamma=\sigma$ joins $v_0$ to $\sigma v_0$.

*The statement.* In [@HM98, §6.E, *Initial reductions*], $V_{d,g}$ is the variety of irreducible nodal plane curves of degree $d$ and geometric genus $g$, and $m=\binom{d-1}{2}$; so $\Sigma=V_{6,0}$ and $m=10$. The statement of [@HM98, §6.E, the paragraph that precedes the uniform position principle (6.45)] is: for every two curves $C_0$ and $C_1$ of $V_{d,0}$ and every bijection between their nodes there is a family $\theset{C_t}$ of nodal curves of $V_{d,0}$ that joins $C_0$ to $C_1$, in which the nodes trace arcs $p_1(t),\dots,p_m(t)$ that induce that bijection; that is, the monodromy in the family $V_{d,0}$ acts on the nodes of $C_0$ as the full symmetric group on $m$ letters. The monodromy assertion is established in the passage just cited. Let $v_0=(C_0;p_1,\dots,p_{10})$ and $v_1=(C_1;p'_1,\dots,p'_{10})$ be two points of $V$, and take the family for the bijection $p_i\mapsto p'_i$. Then $t\mapsto(C_t;p_1(t),\dots,p_{10}(t))$ is a path of $V$ from $v_0$ to $v_1$.

*The proof in the source.* A rational nodal curve of degree $d$ is the projection of the rational normal curve $X\subset\PP^d$ from a subspace $\Lambda\cong\PP^{d-3}$, and its nodes correspond to the points in which $\Lambda$ meets the chordal variety of $X$. The uniform position principle [@HM98, (6.45)] states that, for a nondegenerate irreducible variety of dimension $k$ and degree $d$ in $\PP^n$, the monodromy acts as the full symmetric group on its $d$ points of intersection with a subspace $\Lambda\cong\PP^{n-k}$, as $\Lambda$ varies over the subspaces transverse to the variety. For a curve and its hyperplane sections this is the lemma in the second proof of the general position theorem of [@ACGH85, Chapter III, §1].

3. Smoothness of $\Sigma$ is [@HM98, Theorem (1.49)(1)], so $V$ is a complex manifold because $q$ is a covering. It is connected by 2, and a connected complex manifold is irreducible. The spaces $B$, $U$ and $B_{\mathrm{pts}}$ are continuous quotient images of $V$, so they are irreducible; the same quotient images are path connected because $V$ is path connected. Finally $\bar B=[B/S_{10}]$ has the path connected space $B$ as a smooth cover, so it is connected.
:::


::: {.proposition #prop:d2a-family-is-universal-nowhere title="The D2a family is universal over no open substack of $\mcM_\Co$"}

Let $\varphi\colon\bar B=[B/S_{10}]\to\mcM_\Co$ be the classifying morphism of the family of @def:coble-family-unpolarized(2), $\bar B$ the unlabelled base, and let $\psi\colon B\to\mcM_\Co$ be the classifying morphism of the same family over the labelled base $B$ of @def:coble-family-unpolarized(3), so that $\psi$ is the composite of $B\to\bar B$ with $\varphi$.

A family over a base is *universal over an open substack* $W$ when its classifying morphism is an equivalence onto $W$. This concerns the groupoid of @def:coble-moduli-functor. The effective presentation spaces, their distinct $\mu_3$-gerbes, and the stacks additionally retaining a K3 cover are distinguished in @not:d2-plane-sextic-base and @lem:d2a-moduli-stack; a chosen family on one of those bases is not by that fact universal.

Then:

1. there is no open substack of $\mcM_\Co$ over which the family of @def:coble-family-unpolarized(2) is universal: $\varphi$ is not an equivalence onto an open substack;
2. the same for the family over the labelled base: $\psi$ is not an equivalence onto an open substack;
3. consequently $\Gamma_\Co(B)$ is not, by universality, the monodromy group of an open substack of $\mcM_\Co$. No statement is made here about $\Gamma_\Co$.
:::

::: {.proof}

Suppose $\varphi$ is an equivalence onto an open substack $W$. Then $W$ is the essential image of $\varphi$, so $W$ is nonempty whenever the essential image is, and it is: at every irreducible ten-nodal sextic $b$ the object of @lem:d2-unpolarised-family(1) is a Coble surface in the essential image (@prop:coble-plane-model-comparison(1)). So $W$ contains the class of every classical Coble surface, in particular of an unnodal one $S_b$, $b$ an irreducible ten-nodal sextic (@rmk:coble-automorphisms-infinite(1)). An equivalence of stacks induces a bijection on the automorphism group of corresponding objects; but at such a $b$ there is an automorphism of $S_b$, the Bertini involution of any eight of the ten nodes, induced by no projectivity, hence by no automorphism of the object of $\bar B$ over it, so $\varphi$ is not full there (@prop:coble-plane-model-comparison(2)). This contradicts the bijection, so no such $W$ exists, which is (1).

(2) follows because $\psi$ is $\varphi$ composed with $B\to\bar B$: an automorphism of $S_b$ outside the image of $\Aut_{\bar B}(b)$ is outside the image of $\Aut_B(b)$, $\Aut_B(b)$ mapping into $\Aut_{\bar B}(b)$, so $\psi$ is not full at the same ten-nodal sextics either.

(3) is (1) together with the definition of universality stated above: the monodromy group of a family equals that of the open substack over which it is universal, and here there is none.
:::

::: {.lemma #lem:d2-s10-not-free title="The $S_{10}$-action on the base $B=V/\PGL_3$ is not free"}

The action of $S_{10}$ on $B=V/\PGL_3$ is not free. The sextic
$$
G=4x^6-12x^5y-12x^5z-3x^4y^2+30x^4yz+13x^4z^2+26x^3y^3-12x^3y^2z-26x^3yz^2-6x^3z^3-3x^2y^4-12x^2y^3z+39x^2y^2z^2+9x^2yz^3+x^2z^4-12xy^5+30xy^4z-26xy^3z^2+9xy^2z^3-xyz^4+4y^6-12y^5z+13y^4z^2-6y^3z^3+y^2z^4
$$
is irreducible and has exactly the ten ordinary double points (@def:ordinary-double-point)
$$
[0:0:1],\ [1:0:1],\ [0:1:1],\ [-1:-1:1],\ [1:0:2],\ [0:1:2],\ [-1:-1:2],\ [1:2:0],\ [-2:-1:0],\ [1:-1:0],
$$
and it is invariant under the projectivity $R$ of order $3$ with matrix
$$
R=\begin{pmatrix}0&-1&0\\1&-1&0\\0&0&1\end{pmatrix},
$$
which permutes the ten points by the cycle $(A\,B\,C)(A'\,B'\,C')(X\,Y\,Z)$ and fixes $[0:0:1]$. Hence the class in $B$ of the labelled sextic is fixed by that $3$-cycle of $S_{10}$, and $S_{10}$ does not act freely on $B$; in particular the map of coarse spaces $B\to V/(\SL_3\times S_{10})$ is not a covering.
:::

::: {.proof}

The ten points are the vertices $A=[1:0:1]$, $B=[0:1:1]$, $C=[-1:-1:1]$ and $A'=[1:0:2]$, $B'=[0:1:2]$, $C'=[-1:-1:2]$ of two triangles in perspective from the centre $[0:0:1]$, together with the intersections $X=BC\intersect B'C'$, $Y=CA\intersect C'A'$, $Z=AB\intersect A'B'$ of corresponding sides. The projectivity $R$ cycles $A,B,C$ and $A',B',C'$ and fixes the centre, so it permutes the ten points. The thirty conditions that the sextic have a double point at each of the ten points form a $30\times28$ matrix over $\QQ$; the computation `computations/reports/coble_787-s10-symmetric-sextic.py`, recorded in `computations/reports/coble_787-s10-symmetric-sextic-run.txt`, verifies in exact (@def:exact-complex) rational arithmetic that the ten points are distinct, that the matrix has rank $27$, that its one-dimensional kernel (@def:kernel-cokernel) is spanned by $G$, that $G$ is irreducible over $\QQ$, that each of the ten points is an ordinary double point (the $2\times2$ Hessian of a dehomogenized equation is nonsingular there), and that $G\circ R=G$. An irreducible plane sextic has arithmetic genus $10$, and ten ordinary double points account for all of it, so $G$ has no further singular point and the ten points are its nodes. Since $G$ is invariant, $R$ carries the labelled sextic to the relabelling of its nodes by the cycle $(A\,B\,C)(A'\,B'\,C')(X\,Y\,Z)\neq e$, so that permutation fixes the class of the labelled sextic in $B$.
:::

::: {.remark #rmk:s10-free-on-B title="Freeness of $S_{10}$ on the base $B=V/\PGL_3$, and why the index does not need it"}

The action of $S_{10}$ on $B$ is not free (@lem:d2-s10-not-free): a labelled ten-nodal sextic $(Z;p_1,\dots,p_{10})$ together with a projectivity $g$ with $gZ=Z$ and $gp_i=p_{\sigma(i)}$ for some $\sigma\neq e$ is a fixed point, and one is exhibited there. The index $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]$ is nevertheless $10!$, because $\bar B$ is read as the quotient stack $[B/S_{10}]$: @lem:d2-labelling-cover gives the principal $S_{10}$-bundle of stacks $B\to[B/S_{10}]$ and the exact sequence, and @lem:gamma-co-labelled-index computes the index from it, with the faithfulness of the label action on $A_M$. This is an index of the presentation groups, not the index of the labelled group in the universal group. Indeed $\Gamma_\Co=\Orth^+(T_\Co)$, whereas $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy and @thm:gamma-co-is-stable). No freeness of the $S_{10}$-action on $B$ is used, and the coarse map $B\to V/(\SL_3\times S_{10})$ is not asserted to be a covering.
:::

::: {.remark #rmk:d2-involution-moduli-of-ae22 title="The moduli of $\mathrm{K3}$ surfaces with a nonsymplectic involution of type $(11,11,1)$, and the coarse space of the Coble problem"}

Research#797 asks for the moduli functor of Coble surfaces, its stack property, its Deligne--Mumford property and its coarse space. This remark records what the sources give for the last two, in the language of the involution rather than of the sextic, and states the comparison; the functor itself and the universality of the family over $B$ are separate deliverables.

*The dictionary.* A Coble surface $S$ with its $\mathrm{K3}$ double cover is the same datum as a $\mathrm{K3}$ surface $X$ with a nonsymplectic involution $\iota$ whose quotient $X/\iota$ has $\abs{-K}=\emptyset$ and $\abs{-2K}\neq\emptyset$; the involution is part of the data and $S=X/\iota$ is recovered from it (@lem:d2-unpolarised-family(1)--(2)). The invariant lattice is $S_\Co=M=\generators{2}\oplus\generators{-2}^{\oplus10}$, of $2$-elementary type $(11,11,1)$ (@prop:coble-period-domain(1)--(2)); the anti-invariant lattice is $T_\Co=(11,11,1)_2$ (@prop:coble-period-domain(2)), which is the $T$ of the involution. The coparity $\delta$ is that of [@AE22, Def. 2.3].

*The moduli of the involution.* For the integral involution $\rho$ with invariant lattice $M$ of type $(11,11,1)$, use the full markings $\varphi\colon H^2(X,\ZZ)\iso\Lambda_{\mathrm{K3}}$ satisfying $\varphi\iota^*=\rho\varphi$. By [@AEH24, Definition 2.2 and Lemmas 2.7--2.8], these form the fine analytic marked space $M_\rho$ with a universal family and a period map locally an isomorphism onto $D(T_\Co)\setminus Z_T$, where $Z_T$ consists of the mirrors of the anti-invariant roots. Theorem 2.10 of that source uses the centralizer
$$
\Gamma_\rho=\theset{\gamma\in\Orth(\Lambda_{\mathrm{K3}})\mid\gamma\rho=\rho\gamma}.
$$
Its quotient of the marked space is the actual involution moduli; the separated period quotient is $(D(T_\Co)\setminus Z_T)/\Gamma_\rho$. The restriction image on $T_\Co$ is the full orthogonal group by Nikulin's surjectivity and unimodular gluing, as proved in @thm:gamma-co-is-the-stack-monodromy.

*Consequence for Coble surfaces.* The source's hypotheses apply to the type with one smooth rational fixed curve; no hypothesis about a fixed curve of genus at least two from its later compactification theory is used. The relative quotient identifies this moduli problem with the actual analytic cover-retaining stack (@thm:coble-chamber-stack-presentations(1)). [@DK13, Prop. 3.2] concerns classical Coble surfaces and their coarse period map, not a universal family or the entire type-$(11,11,1)$ problem. The classical locus is proper in the latter. The period quotient of the full problem is the separated space of @thm:coble-chamber-stack-presentations(4); the actual stack retains its inertia. The monodromy calculation uses marked paths and their endpoint isomorphisms, not a coarse-space identification.

*A convention to check in the source.* [@AE22, §2C] defines $\Delta$ as the union of $\delta^{\perp}\cap D_S$ over the $(-2)$-vectors $\delta$ of $S$. A period point lies in $T\otimes\CC$, and $T=S^{\perp}$, so every such hyperplane contains $D_S$ and $\Delta$ would be all of $D_S$; the locus that must be removed is the one cut by the $(-2)$-vectors of $T$, which is what the application of the same section at [@AE22, §5C] uses ($0$-cusps are the $\Orth(T)$-orbits of isotropic lines in $T$). The citation is recorded here for the construction of $F_S$ and of $\Gamma_\rho$, both of which are independent of that sentence, and the discriminant is taken from the $(-2)$-vectors of $T$, as in @lem:d2-vanishing-reflections(2).

*Deligne--Mumford.* Use the surface and cover functors $\mathcal C$ and $\mathcal K$ of @def:coble-surface-family and @def:coble-moduli-functor, and the analytic cover stack $\mcM_\Co=\mathcal K^{\mathrm{an}}$. The branch divisor is recovered from a surface family by @prop:coble-relative-branch-equivalence; the cover functor additionally retains the actual double cover. The algebraic properties and their transfer to the surface stack are established in @rmk:coble-moduli-functor-five-clauses(3)--(4); the following inertia calculation explains their separation properties.

First, *the stabiliser of a geometric point is an extension of $\operatorname{Aut}(S_b)$ by $\theset{\id,\iota_b}$.* An automorphism of the object is a pair $(g,\tilde g)$ of automorphisms of $S_b$ and of $X_b$ with $\pi_b\tilde g=g\pi_b$ and $\tilde g\iota_b=\iota_b\tilde g$. Every $g\in\operatorname{Aut}(S_b)$ lifts, and its lifts are exactly $\tilde g$ and $\tilde g\iota_b$ (@lem:coble-invariant-lattice-in-families(4)); and $(\id_{S_b},\iota_b)$ is an automorphism of the object, since $\pi_b\iota_b=\pi_b$ and $\iota_b$ commutes with itself. So the stabiliser sits in an exact sequence $1\to\theset{\id,\iota_b}\to\operatorname{Aut}(\text{object})\to\operatorname{Aut}(S_b)\to1$: it is never trivial, it is finite exactly when $\operatorname{Aut}(S_b)$ is, and the stack is not an algebraic space, an algebraic space having trivial automorphism groups at its points.

Second, *the ampleness argument for finiteness is unavailable.* The standard argument — the automorphisms fixing an ample class have finite image on integral cohomology (the stabilizer of the resulting positive three-plane is compact), and faithfulness on $H^2$ gives finiteness — needs an ample class, and there is none that the automorphisms preserve: the class $H=f^*\OO_{\PP^2}(1)$ is nef and **not** ample, since $H\cdot\ell_i=0$ for the ten nonzero $(-2)$-curves $\ell_i=f^*E_i$ (@lem:d2-arrangement-classes(2)), and $\sigma_I^*(H)=17H-6\sum_{i\in I}E_i\neq H$ (@prop:coble-plane-model-comparison(2)). An earlier form of this paragraph concluded finiteness, and Deligne--Mumford-ness, from the ampleness of $H$; that step is withdrawn.

Third, *the automorphism groups are infinite at some objects and finite at others.* At an unnodal classical member, @lem:coble-automorphism-group-is-infinite exhibits two Bertini involutions whose product has infinite order in $\Orth(\Pic(S_b))$, so $\operatorname{Aut}(S_b)$ is infinite there. Such members exist, and every nonempty open substack contains one (@rmk:coble-automorphisms-infinite(1)). At the Coble surfaces of types I and II of [@Kon21, Theorem 1.1, Table 2], $\operatorname{Aut}(S_b)$ is finite (@rmk:coble-automorphisms-infinite(2)). Algebraicity, the Deligne--Mumford property, smoothness of dimension nine and finite type are established for the algebraic cover stack $\mathcal K$ and surface stack $\mathcal C$ in @rmk:coble-moduli-functor-five-clauses(3)--(4). Their diagonals, and the diagonals of their nonempty open substacks, are not quasi-compact, by the infinite discrete inertia just exhibited (@rmk:coble-automorphisms-infinite(3)). Thus they are neither quasi-separated nor separated. This is compatible with the unramified-diagonal definition of Deligne--Mumford used by [@stacks-03YO; @stacks-04YW; @stacks-06N3]. The earlier arguments from an ample plane class, from finiteness of all automorphism groups, or from a quasi-compactness requirement in that definition do not apply.

:::

::: {.remark #rmk:coble-moduli-functor-five-clauses title="The five clauses for the surface and cover stacks"}

Here $\mcM_\Co=\mathcal K^{\mathrm{an}}$ is the analytic cover stack. The algebraic functors $\mathcal C$ and $\mathcal K$ of @def:coble-surface-family and @def:coble-moduli-functor are defined on locally Noetherian complex schemes. The mixed-characteristic cover model is the stackification $\mathcal C^{\#}$ over $S_0=\Spec\ZZ[1/2]$; its historical notation retains the cover, as specified in @prop:coble-cover-fppf-stackification.

1. **Objects and morphisms.** The intrinsic surface and branch-pair functors are equivalent by @prop:coble-relative-branch-equivalence. The cover functor retains a finite locally free double cover and its deck involution, with the arrows of @def:coble-moduli-functor. The separate projective canonical-line prestack over $S_0$ is $\mathcal K^{\mathrm{pre}}$ of @def:coble-moduli-functor-z.
2. **Descent and universal families.** @lem:coble-moduli-functor-stack proves that $\mathcal C$ and $\mathcal K$ are fppf stacks and that their analytic versions are stacks, with $q:\mathcal K\to\mathcal C$ the deck $\mu_2$-gerbe and $\mathcal C$ its rigidification. The surface and cover families are the universal families of these moduli problems; over $S_0$ they are constructed in @prop:coble-cover-fppf-stackification. The canonical-line prestack $\mathcal K^{\mathrm{pre}}$ fails effective descent by @prop:coble-fppf-original-cover-descent-fails. Projectivity of the descended surface family remains @qst:coble-projective-return.
3. **Algebraicity and its transfer.** @prop:coble-cover-stackification-algebraic proves that $\mathcal C^{\#}$ is algebraic over $S_0$. The last paragraph of @lem:coble-moduli-functor-stack identifies
   $\mathcal K\simeq\mathcal C^{\#}\times_{S_0}\Spec\CC$
   on the stated complex bases, so $\mathcal K$ is algebraic. The diagonal of $\mathcal C$ is represented by the isomorphism spaces of its proper flat finitely presented surface families [@stacks-0D1F]. After base change by any $B\to\mathcal C$, the gerbe $\mathcal K_B\to B$ is locally $B\mu_2\to B$, hence smooth and surjective of relative dimension zero. Composing a smooth scheme atlas of $\mathcal K$ with $q$ therefore gives a representable smooth surjective atlas of $\mathcal C$. Thus $\mathcal C$ and $\mathcal C^{\mathrm{br}}$ are algebraic as well. The existing $S_0$ model of the cover stack is $\mathcal C^{\#}$; the notation $\mathcal C,\mathcal K$ here retains the complex bases of their definitions.
4. **Deligne--Mumford, smoothness, finite type and separation.** @prop:coble-cover-stackification-dm proves that $\mathcal C^{\#}$ has unramified diagonal over $S_0$, and @thm:coble-stackification-smooth-finite-type proves that it is smooth of relative dimension nine and of finite type. These properties pass to $\mathcal K$ over $\CC$. They also pass to $\mathcal C\simeq\mathcal C^{\mathrm{br}}$: after choosing two covers, the map from their isomorphism sheaf to the surface-isomorphism sheaf is a finite étale $\mu_2$-torsor, so unramifiedness descends; smoothness and local finite presentation descend along $q$, with relative dimension zero; quasi-compactness follows from the surjection $|\mathcal K|\to|\mathcal C|$. Hence these surface stacks are Deligne--Mumford, smooth of dimension nine and of finite type. The infinite surface-automorphism example in @prop:coble-cover-stackification-dm proves that their diagonals, as well as the cover-stack diagonal, are not quasi-compact; these stacks are neither quasi-separated nor separated. These unpolarized results do not establish global boundedness of the stacks with a chosen degree-two numerical quasi-polarization in @cor:coble-one-node-boundary-degree-two.
5. **Separated analytic period quotient and integral question.** Set $D_0=D(T_\Co)\setminus Z_T$, with the anti-invariant root arrangement as in @thm:coble-period-surjectivity. The actual analytic quotient by full markings is $[M_\rho/\Gamma_\rho]$, and the map to $D_0/\Orth(T_\Co)$ is bijective on complex isomorphism classes by @thm:coble-torelli-for-pairs. It is initial among morphisms to complex spaces: given such a morphism, restrict it to the fine marked space. By [@AEH24, Lemmas 2.7--2.8], the period map is surjective onto $D_0$ and locally an analytic isomorphism. On two local inverse period charts the restricted morphisms agree at every common period by Torelli for pairs; the overlaps are reduced manifolds, so the holomorphic maps agree. They glue to a holomorphic map on $D_0$, invariant under the restriction image $\Orth(T_\Co)$ by equivariance. The local quotients by finite period stabilizers descend this map to $D_0/\Orth(T_\Co)$, uniquely. For families over arbitrary (also nonreduced) complex spaces the marking torsor is locally trivial and the family is pulled back from the fine space; equality of morphisms there gives equality on these local charts and hence on the family. This proves the universal property for morphisms to complex spaces without assuming that the period map is an equivalence of stacks; it does not identify a possibly nonseparated coarse algebraic space with its separated quotient ([@AEH24, Remark 2.11]). The same proof applies to the classical locus by restriction to its open, saturated marked subspace. The coarse period description in [@DK13, Prop. 3.2] concerns the classical locus, not all of $D_0$. The algebraic model and its finite-type property are established in clauses 3--4. The comparison of its analytification with the specified analytic functor on arbitrary complex-space bases, and the construction of a coarse algebraic space over $\ZZ[1/2]$, require their own arguments. Infinite inertia prevents applying the finite-inertia coarse-space theorem, but does not itself refute the existence of a coarse space.
:::

::: {.theorem #thm:coble-torelli-for-pairs title="Torelli for the pair, and the period map of the Coble stack on the whole Coble locus"}

Let $(X,\iota)$ and $(X',\iota')$ be the $\mathrm{K3}$ double covers of two Coble surfaces, with $\iota,\iota'$ the covering involutions, $S_\Co\subseteq\Pic(X)$ and $S_\Co\subseteq\Pic(X')$ the invariant lattices, and $T_\Co=S_\Co^{\perp\lkt}$ (@prop:coble-period-domain). Suppose their periods in $F_S=(\bD_S-\Delta)/\Gamma_\rho$ coincide, that is there is a Hodge isometry $\varphi\colon H^2(X,\ZZ)\iso H^2(X',\ZZ)$ with $\varphi\iota=\iota'\varphi$.

1. There is an element $u$ of the group $W(-2)(\Pic(X'))$ generated by the reflections in the $(-2)$-classes of $\Pic(X')$, commuting with $\iota'$, and an isomorphism of pairs $f\colon(X',\iota')\iso(X,\iota)$ with $f^*=u\varphi$ — after replacing $\varphi$ by $-\varphi$, which represents the same period. In particular two Coble surfaces whose periods coincide are isomorphic.
2. Hence $\mcM_\Co\to F_S$ is bijective on isomorphism classes over $\CC$ on the image of $\bD(T_\Co)\sm Z$, with no hypothesis on $\Pic$. That image is all of $F_S$: the periods realised by some Coble cover are exactly $\bD(T_\Co)\sm Z$ (@prop:the-coble-locus-in-the-period-domain(4)), and $F_S$ is the quotient of that set by $\Gamma_\rho$, the two components of $\Omega_{T_\Co}$ having one quotient by @lem:period-quotient-full-domain because the restriction of $\Gamma_\rho$ contains the reflection in the positive square-two vector of $T_\Co$ (see @prop:gamma-co-reflective-set(2)), extended by the identity on $M$ through the discriminant gluing. It exchanges the two period components; $-\id$ fixes each projective period and does not exchange them. Thus $F_S$ is the full separated period image; the nonseparated coarse quotient of the actual analytic stack and its separated period quotient must be distinguished, as in @thm:coble-chamber-stack-presentations(4).
:::

::: {.proof}

1. *The element $u$.* A Coble surface is projective (@def:coble-family-unpolarized), so $X$ and $X'$ are projective $\mathrm{K3}$ surfaces. A class $\xi\in\Pic(X)$ of square $-2$ has $\varphi(\xi)\in\Pic(X')$ of square $-2$, so $\varphi$ carries the reflection hyperplanes of $\Pic(X)\tensor\RR$ onto those of $\Pic(X')\tensor\RR$, hence Weyl chambers onto Weyl chambers, a Weyl chamber being "A connected component of the complement of the union of all reflection hyperplanes in $C_{V_{\mathbb R}}$" [@PS24, §17.2]. The ample cone is one: [@PS24, Proposition 19.1.3(2)] says "If $X$ is projective, the closure of the ample cone is a fundamental domain for the action of the Weyl group $\mathsf W^-(X)$ on the intersection of the positive cone with $\mathsf{NS}(X)\otimes\mathbb R$", and [@PS24, Proposition 17.2.5(3)] says "$\mathsf W(L)$ acts simply transitively on root bases and on Weyl chambers". So there is a unique $u\in W(-2)(\Pic(X'))$ carrying the ample cone of $X$ onto that of $X'$; the uniqueness is the "simply", and [@PS24, proof of Corollary 19.2.3] states it in this form: "For a unique element $w\in\mathsf W^-(X)$, $\pm w\circ\gamma(\kappa)\in\mathsf C_X^{\mathrm{Kah}}$".
   *The component of the positive cone.* That presupposes that $\varphi$ of the ample cone of $X$ and the ample cone of $X'$ lie in one component of the positive cone of $\Pic(X')\tensor\RR$, and this is free: $-\id\in\Gamma_\rho$, since $\rho(-\id)=(-\id)\rho$, and $-\id$ acts trivially on $\bD_S$, so $-\varphi$ is a Hodge isometry commuting with the involutions and representing the same period — [@PS24, §19.2] records that "two markings $\varphi,\varphi'$ give the same period point in case the markings are opposite, i.e., $\varphi'=-\varphi$". Nor does a reflection reach the other component: [@PS24, §19.1] records that "The group $\mathsf W^-(X)$ acts on $H^{1,1}_{\mathbb R}(X)$ and by (16.3) it preserves the positive cone". So, replacing $\varphi$ by $-\varphi$ if necessary, the two ample cones lie in one component and $u$ exists.
   *It is fixed by the involution.* Conjugation by $\iota'$ preserves $W(-2)(\Pic(X'))$, since $s_{\iota'(\xi)}=\iota' s_\xi\iota'$ and $\iota'(\xi)^2=\xi^2$; and, writing $\mathcal A_X$ and $\mathcal A_{X'}$ for the ample cones,
$$(\iota' u\iota')\varphi(\mathcal A_X)=\iota' u(\iota'\varphi(\mathcal A_X))=\iota' u(\varphi\iota(\mathcal A_X))=\iota' u\varphi(\mathcal A_X)=\iota'\mathcal A_{X'}=\mathcal A_{X'},$$
using $\iota'\varphi=\varphi\iota$, that an automorphism preserves the ample cone, and $u\varphi(\mathcal A_X)=\mathcal A_{X'}$. By uniqueness $\iota' u\iota'=u$: the element $u$ commutes with $\iota'$, and then $u\varphi$ commutes with $\iota$ and $\iota'$.
   *The isomorphism of pairs.* $u\varphi$ sends an ample class of $X$ to an ample class of $X'$. [@PS24, Theorem 19.2.2] states: "Let $X$ be a $\mathrm K3$ surface and $\gamma$ an isometry of $H^2(X,\mathbb Z)$. Then there exists a unique automorphism of $X$ inducing $\gamma$ if and only if the following conditions hold simultaneously: the complexification $\gamma_{\mathbb C}$ of $\gamma$ preserves the Hodge decomposition, or, equivalently, $\gamma_{\mathbb C}$ preserves the line spanned by the holomorphic $2$-form; $\gamma_{\mathbb R}$ preserves the Kähler cone, or equivalently (by Proposition 19.1.3), sends some Kähler class to a Kähler class." To apply it to two surfaces take an isomorphism $f_0\colon X'\iso X$ — one exists, since a marking $\alpha$ of $X$ and the marking $\alpha\circ(u\varphi)^{-1}$ of $X'$ have the same period point and [@PS24, Theorem 19.2.1(1)] says "Two $\mathrm K3$-surfaces are isomorphic if and only if there are markings such that the corresponding period points are the same" — and put $\gamma\definedas u\varphi\circ(f_0^*)^{-1}\in\Orth(H^2(X',\ZZ))$. Both conditions hold for $\gamma$: it preserves the Hodge decomposition, $\varphi$ and $u$ being Hodge isometries, and it sends an ample class of $X'$ to an ample class of $X'$, hence some Kähler class to a Kähler class, [@PS24, §19.1] recording that "If $X$ is projective, the ample classes belong to the Kähler cone". So $\gamma=g^*$ for a unique $g\in\Aut(X')$, and $f\definedas f_0\circ g\colon X'\iso X$ has $f^*=u\varphi$. As $(u\varphi)\iota=\iota'(u\varphi)$, the isomorphism $f$ carries $\iota'$ to $\iota$: it is an isomorphism of pairs.

2. By 1, two covers with periods in one $\Gamma_\rho$-orbit are isomorphic as pairs at every period of the Coble locus, and conversely an isomorphism of pairs $\psi$ has $\psi^*$ a Hodge isometry commuting with the involutions, so the two periods coincide. The periods of Coble covers fill exactly $\bD(T_\Co)\sm Z$ (@prop:the-coble-locus-in-the-period-domain(4)), whose image in $F_S$ is the Coble locus.
:::

::: {.theorem #thm:coble-isom-sheaf-representable title="The analytic isomorphism sheaf of two Coble families is representable"}

Let $\xi=(S\to T,\ \pi\colon X\to S,\ \iota)$ and $\eta=(S'\to T,\ \pi'\colon X'\to S',\ \iota')$ be objects of $\mcM_\Co$ over a complex space $T$ (@def:coble-moduli-functor). Then the sheaf $\operatorname{Isom}(\xi,\eta)$, whose value on an open $U\subseteq T$ is the set of isomorphisms $\xi|_U\iso\eta|_U$, is representable by a complex space over $T$. Locally on $T$ it is a countable disjoint union of locally closed analytic agreement loci. This is an analytic representability statement, not representability of an algebraic-space diagonal.
:::

::: {.proof}

1. *Reduction to the covers.* An isomorphism $\xi\iso\eta$ over $T$ is a pair $(f,g)$ with $f\colon S\iso S'$ and $g\colon X\iso X'$ isomorphisms over $T$, $\pi'g=f\pi$ and $g\iota=\iota'g$; and $g$ determines $f$, as the map induced on the quotients. Thus $\operatorname{Isom}(\xi,\eta)$ is the sheaf $\operatorname{Isom}_\iota(X,X')$ of $\iota$-equivariant isomorphisms, and it suffices to represent that sheaf.

2. *The agreement loci on a trivializing open.* Take an open $T_a\subseteq T$ on which the two cohomology local systems are trivial, and choose global $\rho$-markings
$$\alpha_a\colon R^2(X/T_a)_*\underline\ZZ\iso\underline\Lambda,\qquad \beta_a\colon R^2(X'/T_a)_*\underline\ZZ\iso\underline\Lambda,$$
so that $\alpha_a\iota^*\alpha_a^{-1}=\rho=\beta_a(\iota')^*\beta_a^{-1}$. Such choices exist by trivializing at one fibre and using constancy of the involution on the local system. Put
$$\Gamma_\rho=\theset{\gamma\in\Orth(\Lambda)\mid \gamma\rho=\rho\gamma}.$$
For each $\psi\in\Gamma_\rho$, $\psi\alpha_a$ is again a $\rho$-marking of $X|_{T_a}$. Let
$$h_{a,\psi}\colon T_a\to M_\rho,\qquad k_a\colon T_a\to M_\rho$$
be the classifying maps of $(X,\psi\alpha_a)$ and $(X',\beta_a)$ into the fine moduli space $M_\rho$ of [@AEH24, Definition 2.2 and Lemma 2.7]. Define $E_{a,\psi}=\operatorname{Eq}(h_{a,\psi},k_a)$. It is the inverse image of the diagonal of $M_\rho$, hence a **locally closed**, not closed in general, analytic subspace of $T_a$; non-Hausdorffness of $M_\rho$ does not make the diagonal closed. Put $I_a=\coprod_{\psi\in\Gamma_\rho}E_{a,\psi}$, with its natural map to $T_a$.

3. *The sheaf comparison holds on sections over every open $U\subseteq T_a$, including disconnected $U$.* A section $s\colon U\to I_a$ determines the clopen pieces $U_\psi=s^{-1}(E_{a,\psi})$. On $U_\psi$ it gives $h_{a,\psi}=k_a$; the universal property of $M_\rho$ gives a unique isomorphism $g_\psi\colon X|_{U_\psi}\iso X'|_{U_\psi}$ with $\beta_a g_\psi^*=\psi\alpha_a$. Both markings conjugate the involutions to $\rho$, so $g_\psi$ is equivariant and induces an isomorphism of the quotient Coble objects. These isomorphisms agree on overlaps and therefore glue to one equivariant isomorphism $g$ over $U$. Conversely, an equivariant $g$ determines an automorphism $\beta_a g^*\alpha_a^{-1}$ of the constant sheaf $\underline\Lambda$ on $U$, hence a **locally constant**, not necessarily globally constant, element $\psi$ of $\Gamma_\rho$. Put $U_\psi=\theset{u\in U\mid\psi_u=\psi}$ for each $\psi\in\Gamma_\rho$. These are disjoint clopen pieces covering $U$; on $U_\psi$ the relation $\beta_a g^*=\psi\alpha_a$ gives exactly the equality of classifying maps $h_{a,\psi}=k_a$, hence a map $U_\psi\to E_{a,\psi}$. Together they form $s\colon U\to I_a$. These constructions are inverse and natural in $U$:
$$\operatorname{Hom}_{T_a}(U,I_a)\cong\operatorname{Isom}_\iota(X|_U,X'|_U).$$
Thus $I_a$ represents the restricted sheaf. The set $\Gamma_\rho$ is countable, so $I_a$ is the required countable disjoint union; no pointwise-only comparison, connectedness hypothesis, or constancy of a section over all of $U$ is being used.

4. *Local-on-$T$ descent and gluing.* Choose such opens $T_a$ covering $T$. On $T_{ab}=T_a\cap T_b$, both $I_a|_{T_{ab}}$ and $I_b|_{T_{ab}}$ represent the same restriction of $\operatorname{Isom}_\iota(X,X')$. Yoneda therefore gives a **canonical** isomorphism $\theta_{ab}\colon I_a|_{T_{ab}}\iso I_b|_{T_{ab}}$ over $T_{ab}$, characterized by the section bijections of 3. The cocycle identity $\theta_{bc}\theta_{ab}=\theta_{ac}$ holds on triple overlaps because it holds on sections over every open there. Gluing the complex spaces $I_a$ and their projections gives one complex space $I\to T$; its sections over every open $U\subseteq T$ are the $\iota$-equivariant isomorphisms over $U$, so $I$ represents $\operatorname{Isom}(\xi,\eta)$.

5. *No restriction of the locus.* The trivializations in 2 are choices on an open cover of $T$, not conditions on either object. Every object of the wider functor, including the non-classical Coble objects, admits local $\rho$-markings by @thm:coble-period-surjectivity(4)--(5). The proof therefore covers all of $\mcM_\Co$. It constructs only the analytic diagonal above.
:::

::: {.theorem #thm:coble-atlas title="The fine analytic marked moduli and its smooth presentation"}

Let $N_\Co=M_\rho$ be the fine moduli space of marked Coble covers of @rmk:marked-coble-covers-after-huybrechts, and let $\pi_N\colon N_\Co\to\mcM_\Co$ forget the marking. Then:

1. $N_\Co$ is a non-Hausdorff complex manifold and its universal $\rho$-marked $\mathrm{K3}$ family has a global involution and a universal quotient family of Coble covers, over arbitrary complex-space bases;
2. $\pi_N$ is representable in the analytic category, and for an object $\xi$ over a complex space $T$ the base change $N_\Co\times_{\mcM_\Co}T\to T$ is the sheaf of $\rho$-markings of $\xi$, a locally constant $\Gamma_\rho$-torsor and hence a covering; consequently $\pi_N$ is smooth and essentially surjective;
3. these are analytic presentation statements. The algebraicity and Deligne--Mumford property of the algebraic cover stack $\mathcal K$ are proved separately by @prop:coble-cover-stackification-algebraic and @prop:coble-cover-stackification-dm, with the comparison of algebraic functors in @rmk:coble-moduli-functor-five-clauses(3)--(4). The analytic atlas in (2) is not a scheme atlas for that algebraic statement.
:::

::: {.proof}

1. This is @rmk:marked-coble-covers-after-huybrechts: [@AEH24, Definition 2.2 and Lemma 2.7] supplies the fine $\rho$-marked family, and the relative quotient construction there identifies it with the universal family of the whole Coble functor, not just of the classical subfamily.

2. For every open $U\subseteq T$, a point of the fibre-product sheaf is a pair $(h,\alpha)$ with $h\colon U\to N_\Co$ and $\alpha\colon h^*\xi_N\iso\xi|_U$, where $\xi_N$ is the universal Coble object and $\varphi_N$ its universal marking. Transport gives the $\rho$-marking $\alpha_*(h^*\varphi_N)$ of $\xi|_U$. Conversely, a $\rho$-marking of $\xi|_U$ gives a classifying map $h$ and, by the fine universal property, a unique $\alpha$. Hence
$$(N_\Co\times_{\mcM_\Co}T)(U)\cong\theset{\text{$\rho$-markings of $\xi|_U$}},$$
an isomorphism of sheaves, not merely a calculation at points. On an open $T_0$ where the cohomology local system is trivial, one marking $\varphi_0$ exists; every other marking is $\gamma\varphi_0$ for a unique section $\gamma$ of the **constant sheaf** $\underline{\Gamma_\rho}$, so the sheaf of markings is a $\underline{\Gamma_\rho}$-torsor. It is represented by $\Gamma_\rho\times T_0\to T_0$, with $\Gamma_\rho$ discrete: sections over a disconnected open have locally constant, possibly different, values on different components. Thus the base change is a covering. Every fibre admits a marking by @thm:coble-period-surjectivity(4), so the covering is surjective. A surjective local analytic isomorphism is smooth and essentially surjective. This argument uses no connectedness hypothesis on section bases.

3. @thm:coble-isom-sheaf-representable represents the analytic Isom sheaf by a complex space, and $N_\Co$ is a complex manifold. The algebraic-space diagonal and smooth scheme atlas required by [@stacks-026O] are constructed in @prop:coble-cover-stackification-algebraic; @prop:coble-cover-stackification-dm proves that diagonal unramified. Neither algebraic conclusion is inferred from the analytic chart construction. The analytic construction in (1)--(2) includes both classical and non-classical objects.
:::

::: {.proposition #prop:coble-moved-minus-two-class title="The Picard-general periods, and a $(-2)$-class that the covering involution moves"}

Let $\bD=\bD(T_\Co)$, let $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$ and $Z=\bigcup_{\delta\in\Delta(T_\Co)}\qty(H_\delta\intersect\bD)$ be the arrangement of @prop:the-coble-locus-in-the-period-domain, let $\mch_{-2d}$ be the $(-2d)$-Heegner divisor of @def:heegner-divisor, and let $(X_\pi,\iota)$ be the marked Coble cover of @prop:the-coble-locus-in-the-period-domain(2), its cohomology read as $\lkt$ through its marking, with $S_\Co\subseteq\Pic(X_\pi)$ the invariant lattice of @prop:coble-period-domain(1) and $T_\Co=S_\Co^{\perp\lkt}$ its orthogonal complement (@prop:coble-period-domain(2)).

1. For $\pi\in\bD\sm Z$, $\Pic(X_\pi)=S_\Co$ if and only if $\pi\notin\bigcup_{d\ge1}\mch_{-2d}$. That union is countable, each $\mch_{-2d}$ is a proper closed analytic subset of $\bD$, its complement is dense in $\bD$, and it contains $Z=\mch_{-2}$ properly.
2. Let $\delta\in T_\Co$ have $\delta^2=-4$, let $\pi\in H_\delta\intersect\bD$ lie in no $\mch_{-2d}$ with $d\ge1$ and $d\neq2$, and let $e_0\in S_\Co$ be the class of square $2$ of @prop:coble-period-domain(1). Then $\pi\in\bD\sm Z$, and $e_0+\delta$ is a $(-2)$-class of $\Pic(X_\pi)$ that $\iota$ does not fix: $\iota(e_0+\delta)=e_0-\delta$.
:::

::: {.proof}

1. *An orthogonal class of $T_\Co$ is what enlarges $\Pic$.* The classes $e_0,\dots,e_{10}$ of @prop:coble-period-domain(1) "span a sublattice of $\Pic(X)$ isometric to $S_\Co$", and they "span $M$ primitively in $\lkt$" (proof of @lem:d2a-coble-moduli-quotient), so $S_\Co$ is primitive in $\lkt$ and $\lkt\tensor\QQ=S_\Co\tensor\QQ\oplus T_\Co\tensor\QQ$. The $(1,1)$-classes are the integral classes orthogonal to the period ([@Huy16, Ch. 6, §2.4], in the form @thm:coble-classical-substack-is-open-dense-and-proper uses: "A class $\ell\in H^2(X_0,\ZZ)$ is of type $(1,1)$ on $X_u$ if and only if $\mathcal P(u)\in\ell^{\perp}$"), and $\pi\subseteq T_\Co\tensor\CC$, so a class $m+t$ with $m\in S_\Co\tensor\QQ$ and $t\in T_\Co\tensor\QQ$ is orthogonal to $\pi$ exactly when $t$ is. Hence if $\Pic(X_\pi)\neq S_\Co$ there is $v\in\Pic(X_\pi)\sm S_\Co$, its second component $t\in T_\Co\tensor\QQ$ is nonzero and orthogonal to $\pi$, and $t=\delta/n$ for some such $\delta\in T_\Co$; conversely such a $\delta$ lies in $\Pic(X_\pi)$ and not in $S_\Co$.
   *Its square is negative.* If $\delta^2>0$ then $\pi\oplus\RR\delta$ is positive definite of dimension $3$, and $T_\Co\tensor\RR$ has positive index $2$ (it has signature $(2,9)$, @prop:coble-transcendental). If $\delta^2=0$, then $\delta$ lies in no positive definite subspace of dimension $2$: taking a hyperbolic pair $\delta,\eta$ with $\delta\cdot\eta=1$, one has $T_\Co\tensor\RR=\langle\delta,\eta\rangle\oplus W$ with $W$ of signature $(1,8)$, and $\delta^{\perp}=W\oplus\RR\delta$, so $\pi\subseteq\delta^{\perp}$ would meet $\RR\delta$ trivially and project to a positive definite $2$-plane of $W$. So $\delta^2=-2d$ with $d\ge1$, that is $\pi\in\mch_{-2d}$, which is the union "$\Union_{\delta\in N,\ \delta^2=-2d}\theset{[\omega]\in\bD(N)\suchthat\omega\cdot\delta=0}$" of @def:heegner-divisor.
   *The union is countable and proper, its complement is dense, and it is not the arrangement $Z$.* It is countable because $T_\Co$ is, and the $\delta$ of a fixed square $-2d$ are finite, the lattice being discrete and that level set bounded, so $\mch_{-2d}$ is a finite union of the closed hyperplanes $H_\delta$ and is a proper closed analytic subset; a countable union of proper closed analytic subsets of $\bD$ has dense complement, $\bD$ being a Baire space. The argument that makes $Z$ closed (@prop:the-coble-locus-in-the-period-domain(1), whose clause says "$Z$ is a closed analytic subset of $\bD$, locally finite: every compact $K\subset\bD$ meets $H_\delta$ for only finitely many $\delta\in\Delta(T_\Co)$") does *not* apply to this union, and no closedness is claimed for it: the period whose positive $2$-plane is spanned by a class $h$ of square $2$ in $\generators{2}$ and by $e+f$ — any positive definite $2$-plane is the real span of a null vector and its conjugate — is orthogonal to the whole summand $E_8(2)$, hence lies in $\mch_{-2d}$ for every $d$ for which $E_8(2)$ has a vector of square $-2d$, that is for infinitely many $d$. The union contains $\mch_{-2}=Z$, and properly: @prop:coble-transcendental gives "$T_\Co:=\alpha^\perp_{T_{\mathrm{En}}}\cong\langle2\rangle\oplus U(2)\oplus E_8(2)$", so with $e,f$ the isotropic basis of the $U(2)$ summand, $e^2=f^2=0$ and $e\cdot f=2$, the class $\delta=e-f$ has $\delta^2=-4$; then $\mch_{-4}$ is nonempty, and by 2 below $\mch_{-4}$ is not contained in the union of the other $\mch_{-2d}$.

2. Since $\delta^2=-4<0$, the orthogonal complement $\delta^{\perp T_\Co}$ is a lattice of rank $10$ and signature $(2,8)$, and $H_\delta\intersect\bD$ is one of the two components of its period domain: a nonempty complex manifold, hence a Baire space. For $\epsilon\in T_\Co$ with $\epsilon^2=-2$ one has $\epsilon\notin\QQ\delta$, so $H_\epsilon\neq H_\delta$ and $H_\epsilon\intersect H_\delta$ is a proper closed analytic subset of $H_\delta$; the countably many of them form a meagre union, so some $\pi\in H_\delta\intersect\bD$ lies outside all of them, that is $\pi\in\mch_{-4}$ and $\pi\notin\mch_{-2d}$ for every $d\ge1$, $d\neq2$. Then $\pi\notin Z$, so $X_\pi$ is a labelled Coble cover, @prop:the-coble-locus-in-the-period-domain(2) being "For $\pi\in\bD\sm Z$ the marked surface (@def:flower-pot-degeneration) $X_\pi$ is a labelled Coble cover"; and $\delta\in\Pic(X_\pi)$ by 1.
   *The class.* $e_0\cdot\delta=0$ because $S_\Co\perp T_\Co$, so $\xi\definedas e_0+\delta$ is an integral class orthogonal to $\pi$ with $\xi^2=2-4=-2$: it is a $(-2)$-class of $\Pic(X_\pi)$. The involution acts on $\Pic(X_\pi)$ as $\id$ on $S_\Co$ and as $-\id$ on $\Pic(X_\pi)\intersect T_\Co$ (@cons:coble-involution, @prop:coble-transcendental), so $\iota(\xi)=e_0-\delta\neq e_0+\delta=\xi$ because $\delta\neq0$.
:::

## The moduli functor of Coble surfaces {#sec-coble-moduli-functor}

@def:coble-family-unpolarized describes a class of families and then chooses a parameter space; it states no functor and no property of that parameter space as a moduli object. This section states the functor and proves the one property of it that needs no comparison with $B$.

::: {.definition #def:involution-stack title="The K3 involution stack with one rational fixed curve" defines="stack of surfaces with involution"}

Over $S_0=\Spec\ZZ[1/2]$, first consider the original projective-scheme groupoid of pairs $(X\to Y,\iota)$ with $X$ a smooth projective family of K3 surfaces and $\iota$ an involution over $Y$ whose geometric fixed scheme is a single smooth rational curve. Morphisms are equivariant Cartesian isomorphisms. Its fppf stackification $\mathfrak{Inv}$ consists of the same pairs with $X$ a smooth proper algebraic space of finite presentation over $Y$, admitting projective-scheme presentations fppf locally on $Y$. The geometric fixed-curve condition is unchanged.

Over $\CC$ the condition is equivalent to a nonsymplectic involution of invariant integral cohomology type $(11,11,1)$ by the fixed-locus formulas in @thm:coble-period-surjectivity. In positive characteristic use the stated geometric condition, not an integral Betti lattice attached to a geometric fibre in characteristic $p$. The free-involution locus is a different type and is not part of $\mathfrak{Inv}$.
:::

::: {.lemma #lem:sym-cotangent-birational title="$\mathrm{Sym}^m$ of the cotangent sheaf has no sections on a rational surface"}

Let $S$ be a smooth projective rational surface and $m\geq1$. Then $H^0\qty(S,\operatorname{Sym}^m\Omega^1_S)=0$.

:::

::: {.proof}

*On $\PP^2$.* The Euler sequence $0\to\Omega^1\to\OO(-1)^{\oplus3}\to\OO\to0$ embeds $\Omega^1$ in $\OO(-1)^{\oplus3}$, hence $\operatorname{Sym}^m\Omega^1$ in $\operatorname{Sym}^m\qty(\OO(-1)^{\oplus3})\cong\OO(-m)^{\oplus N}$, whose sections vanish for $m\geq1$. So $H^0\qty(\PP^2,\operatorname{Sym}^m\Omega^1)=0$.

*Invariance under a blow-up.* Let $\pi\colon S'\to S$ be the blow-up at a point with exceptional curve $E$. Since $\pi$ is an isomorphism (@def:isomorphism-of-objects) over $S\sm\theset{p}$, a section of $\operatorname{Sym}^m\Omega^1_{S'}$ restricts to a section over $S\sm\theset{p}$; conversely a section $\omega$ over $S\sm\theset{p}$ pulls back to $\pi^*\omega$, which is a section of $\operatorname{Sym}^m\Omega^1$ on $S'\sm E$ and extends across $E$ because $\omega$ extends across $p$, $S$ being smooth there. Both directions are inverse on sections, so
$$H^0\qty(S',\operatorname{Sym}^m\Omega^1_{S'})\cong H^0\qty(S\sm\theset{p},\operatorname{Sym}^m\Omega^1_S)=H^0\qty(S,\operatorname{Sym}^m\Omega^1_S),$$
the last equality because $S$ is smooth and a section over a dense open set of a vector bundle extends uniquely.

*The Hirzebruch surfaces.* Let $F_n$ be the ruled surface $\PP\qty(\OO_{\PP^1}\oplus\OO_{\PP^1}(n))$ over $\PP^1$ with $n\neq1$, with cotangent sequence
$$0\too f^*\Omega^1_{\PP^1}\too\Omega^1_{F_n}\too\Omega^1_{F_n/\PP^1}\too0 .$$
A surjection onto a sheaf with no sections says nothing about the source (@def:globular-boundary), so the argument goes through the **filtration** of $\operatorname{Sym}^m\Omega^1_{F_n}$ induced by this extension: its graded pieces are
$$\operatorname{Sym}^k\qty(f^*\Omega^1_{\PP^1})\tensor\operatorname{Sym}^{m-k}\qty(\Omega^1_{F_n/\PP^1}),\qquad k=0,1,\dots,m .$$
On a fibre $F\cong\PP^1$ one has $f^*\Omega^1_{\PP^1}|_F=\OO$ and $\Omega^1_{F_n/\PP^1}|_F=\Omega^1_F=\OO(-2)$, so the $k$-th piece restricts to $\OO(-2(m-k))$:

- for $k<m$ this has negative degree (@def:graded-object), so a section of the piece restricts to $0$ on **every** fibre, hence vanishes at every point of $F_n$ and is zero;
- for $k=m$ the piece is $f^*\OO_{\PP^1}(-2m)$, and $H^0\qty(F_n,f^*\OO(-2m))=H^0\qty(\PP^1,\OO(-2m))=0$.

The graded pieces of the filtration therefore have no sections, and $H^0$ of an extension with both ends section-free is zero, so by induction along the filtration $H^0\qty(F_n,\operatorname{Sym}^m\Omega^1)=0$.

*A rational surface.* Every minimal rational surface is $\PP^2$ or a Hirzebruch surface $F_n$ with $n\neq1$ [@Bea96, Chapter III, the classification of minimal rational surfaces], and every rational surface is obtained from one of them by a sequence of blow-ups. The invariance under blow-ups above and the two computations give $H^0\qty(S,\operatorname{Sym}^m\Omega^1_S)=0$.
:::

::: {.remark #rmk:marked-coble-covers-after-huybrechts title="The fine analytic moduli of all marked Coble covers"}

Let $\pi$ denote the period map from the full marked K3 space to its period domain. A $\rho$-marked family has an automorphism over the base and a global integral marking conjugating its cohomological action to $\rho$ [@AEH24, Definition 2.2]. By [@AEH24, Lemma 2.8], its fine moduli space $M_\rho$ is open in $\pi^{-1}(\mathbb D_\rho\setminus\Delta_\rho)$, with the induced analytic structure. Since the full marked period map is locally an analytic isomorphism, its restriction to that preimage is locally an isomorphism onto $\mathbb D_\rho\setminus\Delta_\rho$. Thus $M_\rho$ is a possibly non-Hausdorff complex manifold with a universal family $(\mathcal X_\rho,\sigma_\rho,\varphi_\rho)$. For the Coble involution below its dimension is nine; it is not an open subset of the twenty-dimensional full marked K3 space.

*The Coble involution.* Take $\rho=\id_M\oplus(-\id_{T_\Co})$, with $M=\generators{2}\oplus\generators{-2}^{\oplus10}$. In the notation of [@AEH24, Definitions 2.3--2.5], $L^G=M$, $T_\rho=T_\Co$, $\mathbb D_\rho=\Omega$ and $\Delta_\rho=Z_\Omega$. A **marked Coble cover** is a family of objects of @def:coble-moduli-functor with a global $\rho$-marking. Set $N_\Co=M_\rho$. The period map is
$$\mathcal P_\Co\colon N_\Co\too\mathbb D_\rho\sm\Delta_\rho,\qquad (X,\iota,\varphi)\longmapsto\varphi\qty(H^{2,0}(X)).$$

*Why every object of $M_\rho$ has a Coble quotient.* The fixed invariant lattice has $(r,a,\delta)=(11,11,1)$. Steps 4--6 of the proof of @thm:coble-period-surjectivity give, for **every** fibre of the universal family, $\Fix(\iota_b)=R_b$ one smooth rational curve, $S_b=X_b/\iota_b$ smooth projective rational, $C_b$ the branch curve, and $\abs{-2K_{S_b}}=\{C_b\}$ with $C_b$ smooth connected. Steps 4--6 use only the lattice type and the involution, not a classical ten-nodal plane presentation. Conversely every marked object of the wider Coble functor is a $\rho$-marked family in the sense of [@AEH24, Definition 2.2].

*The relative quotient, explicitly.* Let $X\to B$ be a $\rho$-marked family and let $q:X\to S=X/\iota$ be its analytic quotient. The Reynolds decomposition is
$$
q_*\OO_X=\OO_S\oplus\mathcal A,\qquad
\mathcal A=\frac{1-\iota}{2}q_*\OO_X.
$$
It is compatible with arbitrary base change. The invariant summand is flat over $B$; the proper quotient $g:S\to B$ therefore is flat, and it is smooth because each fibre is smooth by the preceding paragraph. Since both families are flat over $B$ and the fibre maps are flat double covers of smooth surfaces, the local criterion of flatness makes $q$ finite locally free of rank two. Its branch divisor $C$ is relative effective Cartier and smooth with geometrically connected fibres. Thus $(S,C)$ is a branch pair of @def:coble-branch-pair, and @prop:coble-relative-branch-equivalence places $S\to B$ in $\mathcal C^{\mathrm{an}}$.

Set $L=\mathcal A^{-1}$. The multiplication identifies $L^{\otimes2}$ with $\OO_S(C)$, and the ramification formula is
$\omega_{X/B}=q^*(\omega_{S/B}\otimes L)$.
Fibrewise $L_b=\omega_{S_b}^{-1}$. Proper cohomology and base change applied to the fibrewise trivial line $L\otimes\omega_{S/B}$ give
$$
L\cong\omega_{S/B}^{-1}\otimes g^*M,\qquad
M^{\otimes2}\cong A_g^{-1}.
$$
After locally trivializing $M$ the cover has an original canonical-line presentation; globally its square root is retained as part of $q$. This is an object of $\mathcal K^{\mathrm{an}}$ with its marking, naturally in $B$ and compatible with base change.

Consequently the fine universal property is the sheaf-level equivalence
$$\operatorname{Hom}(B,N_\Co)\cong\theset{\text{marked Coble covers over $B$}}/\!\iso,$$
for every complex space $B$, not only at closed points, and includes classical and non-classical objects. The period map is étale by restriction of the full marked period map to the open subset $M_\rho\subset\pi^{-1}(\Omega\setminus Z_\Omega)$ just described [@AEH24, §2B and Lemma 2.8]; it is surjective by @thm:coble-period-surjectivity. The algebraic presentation and universal monodromy are proved separately in @prop:coble-cover-stackification-algebraic and @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.remark #rmk:stacks-line-by-line title="Each stack in the chain: its base, its properties, and the source of each"}

The functor of @def:coble-moduli-functor-z is modelled on the groupoid formulation of Huybrechts, *Lectures on K3 Surfaces*, Ch. 5, §1, where the functor $M_d$ of degree-$2d$ polarized K3 surfaces is a category fibred in groupoids over $(\mathbf{Sch}/S)$. The lines below give, for each stack the programme uses, its base, each property, and the proof or the numbered statement. The literature record is `computations/reports/797-unmarked-moduli-literature.md`.

1. **$M_d$, degree-$2d$ polarized K3.** Base: a general $S$, and `Spec ℂ` for the coarse variety. Properties: separated **Deligne--Mumford of finite type** (Huybrechts, Ch. 5, **Theorem 5.1.3**); smooth over $\ZZ[1/2d]$ (Ch. 5, **Remark 5.4.11**). The quasi-polarized functor $M'_d$ of the same section is **not separated** (Ch. 5, §1).
2. **Marked K3 surfaces, unpolarized.** Base: $\CC$. A fine moduli space $N$, **smooth, non-Hausdorff, 20-dimensional**, with a universal family and an étale period map (Huybrechts, Ch. 6, §3.3; Kondo, *K3 Surfaces*, **Definition 6.8** and **Remark 6.10**; Alexeev--Engel, *On lattice-polarized K3 surfaces*, arXiv:2505.22557v4, **Theorem 3.11**: "a fine moduli space of marked analytic K3 surfaces, a non-separated, smooth complex analytic space of dimension 20 ... admitting a universal family"). Hausdorff reduction: Ch. 7, **Proposition 2.1**. The unmarked object is not a stack in any source read: it is the **set** $\Orth(\Lambda)\backslash N$, and the period map between quotients is a bijection (Huybrechts, Ch. 6, **Remark 3.6(iii)**) while $\Omega/\Orth(L)$ "does not have the structure of a complex analytic space" (Kondo, **Remark 6.7**). **No unpolarized unmarked moduli functor is defined in Huybrechts, Kondo, Liedtke or Alexeev--Engel.** An earlier version of this line drew from that the stronger claim that no algebraic moduli stack of unpolarized $\mathrm{K3}$ surfaces of finite type exists; that is withdrawn, the absence being one of definitions in the sources read and not of such a stack.
3. **Lattice-polarized K3, and the same with $\mathrm{ADE}$ singularities.** Base: $\CC$. Marked $(\Lambda,h)$-quasi-polarized functors: Alexeev--Engel, **Definition 4.6**; unmarked quasi-polarized stack $F^q_{\Lambda,\sigma}$: **Definition 4.21**; the marked space $M_{\Lambda,h}$ "non-separated, smooth complex analytic of dimension $20-\rank\Lambda$": **Theorem 4.7**; $F^q_{\Lambda,\sigma}=\qty[M_{\Lambda,\sigma}:\Gamma]$ with $\Gamma$ the changes of marking fixing $\Lambda$ pointwise: **Theorem 4.22**. The **lattice-polarized stack with $\mathrm{ADE}$ singularities** is the separated Deligne--Mumford stack $\qty[\bD_\Lambda:{}_W\Gamma]$ with coarse space $\bD_\Lambda/\Gamma$: **Theorem 5.5** ("the moduli stack $\mathcal{F}_{\Lambda,h}$ is isomorphic to the separated DM stack $[\bD_\Lambda:{}_W\Gamma]$"), properly discontinuous and Baily--Borel by **Remark 4.23**.
4. **Enriques, unpolarized.** Base: `Spec ℤ`. $\mcM_{\mathrm{Enriques}}$ is **a stack whose diagonal is not quasi-compact**, i.e. not quasi-separated (Liedtke, arXiv:1007.0787, Introduction and **Remark 5.3**: "the automorphism group of a generic Enriques surface is infinite and discrete ... although M_Enriques is a stack, its diagonal will not be quasi-compact"). Over $\ZZ[1/2]$ the algebraic-space family stack is algebraic, Deligne--Mumford, smooth of relative dimension ten and finite type by the proof in @lem:enriques-partial-compactification-stack, using Proposition 5.4 and Theorem 5.6; it is not quasi-separated. Kondo **Remark 9.27(iii)**: "no algebraic construction of this space is known"; quasi-affine by Borcherds (**Remark 9.27(iv)**).
5. **Enriques, Cossec--Verra polarized.** Base: `Spec ℤ`. $M_{CV,\mathrm{smooth}}$ is a **quasi-separated Artin stack of finite type**, Deligne--Mumford over $\ZZ[1/2]$ (Liedtke, **Corollary 5.2**); the ample version is **Theorem 4.12**.
6. **Coble moduli over $\ZZ[1/2]$.** The original functor of @def:coble-moduli-functor-z is a prestack, not a stack, by @prop:coble-fppf-original-cover-descent-fails. Its stackification $\mathcal C^{\#}$ retains the actual surface, double cover and deck involution and has universal families (@prop:coble-cover-fppf-stackification). It is algebraic and Deligne--Mumford over $\ZZ[1/2]$, but not quasi-separated or separated (@prop:coble-cover-stackification-algebraic, @prop:coble-cover-stackification-dm). Finite type and smooth relative dimension nine follow from @thm:coble-stackification-smooth-finite-type. The original global canonical-line return is false. The analytic marked quotient is @thm:coble-chamber-stack-presentations; an algebraic coarse space over the mixed-characteristic base does not follow from that analytic calculation. The analytic classical plane-model presentation, which is not the whole class, is discussed in @prop:coble-stack-as-quotient and @thm:coble-classical-substack-is-open-dense-and-proper.
7. **The involution stack** @def:involution-stack and **the smooth involution union** @def:enriques-partial-compactification. Base $\ZZ[1/2]$; their effective fppf stackifications are algebraic, Deligne--Mumford, smooth and of finite type but not quasi-separated by @lem:involution-stack and @lem:enriques-partial-compactification-stack. The union is not a boundary compactification. The actual partial boundary is the singular-or-smooth cover stack of @thm:coble-equivariant-one-node-boundary, smooth Deligne--Mumford and finite type over the same base, with the Coble stackification as a relative Cartier divisor. The integral limiting VHS comparison is over $\CC$ by @thm:coble-boundary-integral-vhs.
8. **The marked analytic problems.** Base $\CC$. The full marked space and the actual cover-retaining quotients retain the Kähler chamber as in @thm:coble-chamber-stack-presentations. A marking of the invariant lattice alone is not a full K3 marking. The ample invariant-polarized period quotient is a different problem with the corrected ample-vector convention; its identification is not the identification of either actual cover-retaining quotient with the arithmetic period stack.
:::

::: {.proposition #prop:coble-stack-smooth-connected title="Smoothness, connectedness, and the distinction between the surface and cover deformation problems"}
1. For the intrinsic algebraic stackification the relative smoothness and dimension nine over $\ZZ[1/2]$ are @thm:coble-stackification-smooth-finite-type. The obstruction sheaf is the logarithmic tangent sheaf of the branch pair, identified with the invariant pushforward of the K3 tangent sheaf. For the analytic functor its local charts are the actual marked K3 involution charts of @thm:coble-atlas.
2. Over $\CC$ the classical locus is open dense and connected and the full actual cover-retaining stack is connected. This is the path construction in @thm:gamma-co-is-the-stack-monodromy and the exact period image of @lem:d2-degree-two-base. No plane presentation for every smooth Coble surface is required.
3. The full moduli stack has infinite inertia on the unnodal locus. In particular the locus of extra automorphisms cannot be described only by fixed loci of noncentral isometries of $T$: an automorphism acting identically on $T$ is already invisible there. The exact generic degree-two example is @thm:coble-chamber-stack-presentations(2). No constant rank for a sublattice spanned by the effective curves of every plane presentation follows; total transforms have the standard diagonal Gram matrix also for infinitely near centres, but the total transforms need not be irreducible or disjoint curves.
:::

::: {.lemma #lem:involution-stack title="Effective descent and the inverse quotient construction in odd characteristic"}

1. The stackification $\mathfrak{Inv}$ of @def:involution-stack is an fppf stack with the stated objects and arrows.
2. The cover-retaining stackification $\mathcal C^{\#}$ of @prop:coble-cover-fppf-stackification is equivalent to $\mathfrak{Inv}$ over $S_0$. The two functors are forgetting $S$ and taking $S=X/\langle\iota\rangle$.
3. In particular $\mathfrak{Inv}$ is a smooth Deligne--Mumford stack of relative dimension nine and finite type over $S_0$, not quasi-separated, by @thm:coble-stackification-smooth-finite-type and @prop:coble-cover-stackification-dm. This is not a claim that globally projective schemes satisfy effective descent without stackification.

:::

::: {.proof}

(1) Apply [@stacks-0D1G] to smooth proper algebraic-space families of finite presentation. Smoothness and the geometric fibre conditions descend. The involution descends by full faithfulness of fppf descent, and the identity $\iota^2=1$ is checked after the covering. The condition of admitting a projective-scheme presentation fppf locally is itself local and invariant under isomorphism. The original groupoid embeds fully faithfully and every object of the stack is locally in its image, which is the stackification property.

(2) First check the quotient over an algebraically closed field $k$ of characteristic different from two. The quotient of the projective $X$ by the finite group exists, is projective, and is smooth. One can construct it by invariant affine opens, or by the invariant homogeneous coordinate ring of an equivariant projective embedding (replace an ample line bundle $A$ by a sufficiently high power of $A\otimes\iota^*A$ with its permutation linearization). At a fixed point of the smooth fixed curve $R$, choose regular parameters $y,z$ with $y$ invariant and $z$ anti-invariant: averaging lifts of eigenvectors of the cotangent representation gives such parameters, since the group order is invertible and the fixed locus is smooth of dimension one. The completed quotient ring is $k[[y,z^2]]$. Away from the fixed curve the map is an étale torsor. Thus $\pi:X\to S$ is a finite flat double cover, and $\pi_*\OO_X=\OO_S\oplus L^{-1}$, with $L^2=\OO_S(C)$ for $C=\pi(R)$ smooth and $\pi^*C=2R$. Adjunction on $X$ gives $R^2=-2$, so $C^2=-4$. The canonical formula gives $\pi^*(\omega_S\otimes L)=\OO_X$, so taking norms gives $(\omega_S\otimes L)^2=\OO_S$.

The involution acts by $-1$ on $H^0(X,\omega_X)$, because its action at a fixed point has determinant $-1$ and the canonical form is nowhere vanishing. By duality it acts by $-1$ on $H^2(X,\OO_X)$. The invariant direct summand therefore gives $h^1(\OO_S)=h^2(\OO_S)=0$. The class $2K_S$ is linearly equivalent to $-C$ by the norm identity, so $H^0(2K_S)=0$ by positivity of intersection with an ample divisor. Zariski's form of Castelnuovo's criterion, used in @prop:coble-cover-stackification-algebraic, shows $S$ is rational. Its Picard group is torsion-free: a minimal rational surface has a free Picard group, and each point blow-up adds a free exceptional summand. Hence $L=\omega_S^{-1}$. The irreducible negative curve $C$ is the unique effective divisor linearly equivalent to it (any such divisor must contain $C$ by negative intersection, and the residual linearly trivial effective divisor is zero). If $-K_S$ were effective, doubling an effective representative would contradict the reducedness and uniqueness of $C$. This proves that $S$ is precisely a Coble surface with a single smooth anti-bicanonical curve, in every allowed characteristic.

For families the construction is local on the base. For a projective presentation the finite quotient exists: over affine Noetherian bases use the equivariant embedding as above, with invariant homogeneous affine opens covering the quotient, the inclusion of invariants finite by the orbit-polynomial identity and finite generation. The finite presentation case over general bases is obtained by descending the projective family, involution and linearized ample bundle to a finitely generated coefficient ring and base changing. Invariants commute with arbitrary base change by the Reynolds projector $(1+\iota)/2$, so the quotients and their finite maps glue and commute with pullback, even on nonreduced bases. In the invariant affine charts the quotient ring is a direct summand of a base-flat ring, so is base-flat; the computed smooth geometric fibres and finite presentation give smoothness. The finite map is flat because its geometric fibre maps are flat between smooth surfaces of the same dimension and both families are flat over the base (fibrewise criterion of flatness). Thus the cover algebra again splits into its unit and an invertible anti-invariant summand. The local double-cover equation and its fibre equations give a smooth relative Cartier branch divisor. If $f:S\to Y$ is the quotient family, $L\otimes\omega_{S/Y}$ is trivial on every geometric fibre. On projective local presentations $Rf_*\OO_S=\OO_Y$ and the fibre cohomology of $L\otimes\omega_{S/Y}$ is one-dimensional in degree zero and zero in higher degrees, by rationality. Cohomology and base change therefore give an invertible sheaf $J=f_*(L\otimes\omega_{S/Y})$, with evaluation $f^*J\xrightarrow{\sim}L\otimes\omega_{S/Y}$ (check on fibres). Trivialize $J$ locally: the result is the original canonical-line cover presentation, with its multiplication, not just the fibre quotient. Descent gives the object of $\mathcal C^{\#}$ globally. Conversely the original cover construction has fixed curve $R$ with $\pi|_R$ an isomorphism onto $C$, and its K3 property was checked in @prop:coble-cover-stackification-dm; these conditions persist under fppf descent. Invariant affine quotients recover $S$ canonically. An equivariant isomorphism of covers descends to a unique isomorphism of their quotients, so the functors are inverse on morphisms too. In particular the deck involution is not lost by the comparison.

(3) follows from (2) and the cited algebraic stack results.

:::

::: {.lemma #lem:d0-coble-stack-in-involution-stack title="The Coble stack inside the moduli of $\mathrm{K3}$ surfaces with a nonsymplectic involution of type $(11,11,1)$"}

Let $\mcM_\Co$ be the functor of @def:coble-moduli-functor, a stack by @lem:coble-moduli-functor-stack, and let $\mathfrak{Inv}$ be the moduli of $\mathrm{K3}$ surfaces with a nonsymplectic involution of invariant lattice of type $(11,11,1)$ in the sense of [@AE22, §2A] and [@AE22, §2C]. Then:

1. The assignment $(S\xrightarrow{f}Y,\ X\xrightarrow{\pi}S,\ \iota)\longmapsto(X\xrightarrow{f\pi}Y,\ \iota)$ is a fully faithful morphism $\mcM_\Co\to\mathfrak{Inv}$.
2. Over $\CC$ the morphism is essentially surjective, so it is an equivalence on the groupoids of objects over a point; its extension to the relative odd-characteristic stackifications, including descent data, is @lem:involution-stack(2). For every object $(X,\iota)$ of $\mathfrak{Inv}$ over $\CC$: (i) $\Fix(\iota)$ is one smooth rational curve $R$, so the quotient $X/\iota$ is rational rather than Enriques; (ii) $S\definedas X/\iota$ is a nonsingular projective rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{C}$, where $C$ is the image of $R$, a smooth rational curve of self-intersection $-4$, and $X\to S$ is the double cover branched along $C$; so $(S,\ X\to S,\ \iota)$ is an object of $\mcM_\Co$ over $\CC$; (iii) $S$ is a blow-up of $\PP^2$ at ten points, infinitely near ones allowed, which are the double points, the infinitely near ones included, of an irreducible rational plane sextic $Z$, and $C$ is the strict transform of $Z$. The surface $S$ has a presentation (iii) by ten distinct points of $\PP^2$ that are ordinary nodes of $Z$ exactly when the object is classical; the classical objects form an open dense substack of $\mcM_\Co$, and the objects $S_{Z_8}$ and $S_{Z_{64}}$ are not classical (@thm:coble-classical-substack-is-open-dense-and-proper). Over a base $Y$, an object $(\mcx\to Y,\iota)$ of $\mathfrak{Inv}$ lies in the essential image exactly when $\qty(\mcx/\iota\to Y,\ \mcx\to\mcx/\iota,\ \iota)$ is an object of $\mcM_\Co$ over $Y$; its geometric fibres are objects of $\mcM_\Co$ over $\CC$ by (i)--(ii).
3. On that image the monodromy representation is the explicit composite
$$\rho\colon\pi_1(\mcM_\Co,s)\too\Gamma_\rho\longrightarrow\Orth(T_\Co),\qquad \Gamma_\rho=\theset{\gamma\in\Orth(\Lambda_{\mathrm{K3}})\mid\gamma\rho=\rho\gamma},$$
whose first map is given by the $\rho$-markings, a $\Gamma_\rho$-torsor over each surface [@AE22, §2C], and whose second is the restriction to $T_\Co=S^{\perp}$.
:::

::: {.proof}

1. As before: $S=X/\iota$ and $\iota$ is recovered from $(X,\iota)$, and $\pi$ is determined by $\iota$, so the functor is injective on objects up to unique isomorphism and bijective on morphism sets.

2. *From $\mcM_\Co$ to $\mathfrak{Inv}$.* Let $(S\to Y,X\to S,\iota)$ be an object of $\mcM_\Co$. Each geometric fibre $S_b$ is a Coble surface with $\abs{-2K_{S_b}}=\theset{C_b}$ one connected smooth curve, and $X_b$ is the double cover branched along $C_b$, a $\mathrm{K3}$ surface (@def:coble-moduli-functor). The involution $\iota_b$ fixes the preimage of $C_b$ pointwise; its differential at a point of that curve has the eigenvalues $1$ and $-1$, so $\iota_b$ acts on $H^{2,0}(X_b)$ by $-1$ and is nonsymplectic. Its invariant lattice is of type $(11,11,1)$ (@lem:coble-invariant-lattice-in-families(1)). So $(X\to Y,\iota)$ is an object of $\mathfrak{Inv}$.

*From $\mathfrak{Inv}$ to $\mcM_\Co$, over $\CC$.* Let $(X,\iota)$ be an object of $\mathfrak{Inv}$ over $\CC$. Its invariant lattice has rank $11$ and discriminant group $(\ZZ/2)^{11}$, and steps 4--6 of the proof of @thm:coble-period-surjectivity use nothing else about $\iota$. Step 4 gives (i) [@AN06, §2.3; @AE22, §2A, (1)]. Steps 5 and 6 give (ii): $S=X/\iota$ is a nonsingular projective rational surface, $X\to S$ is the double cover branched along the image $C$ of $R$, a smooth rational curve with $C^2=-4$, $\abs{-K_S}=\emptyset$, $\abs{-2K_S}=\theset{C}$, and $\iota$ is the covering involution. So $(S,X\to S,\iota)$ is an object of $\mcM_\Co$ over $\CC$ (@def:coble-moduli-functor), and it maps to $(X,\iota)$. For (iii), @thm:coble-smooth-antibicanonical-is-a-plane-blowup(2)--(3) gives a birational morphism $S\to\PP^2$ with ten centres and with $Z$ the image of $C$, and @prop:coble-plane-models-are-double-point-sextics(1) gives that the centres are the singular points of $Z$ and of its successive strict transforms and that each of them is a double point. Over a base $Y$, a preimage of $(\mcx\to Y,\iota)$ is isomorphic to $\qty(\mcx/\iota\to Y,\ \mcx\to\mcx/\iota,\ \iota)$ by the proof of 1; this is the last sentence of the clause.

3. $\bT$ has fibre $T_\Co$ (@lem:d2-local-system) and its transport is the action of isometries on $T_\Co$ (@prop:local-system-of-lattices-monodromy); the markings give a $\Gamma_\rho$-torsor [@AE22, §2C], so a loop acts by an element of $\Gamma_\rho$ and on $T_\Co$ by its restriction. That the ambient group is $\Orth(T_\Co)$ and not $\widetilde\Orth^+(T_\Co)$ is @rmk:d2-involution-moduli-of-ae22.

*The classical objects.* A presentation (iii) by ten distinct nodes is a further condition on the object and does not follow from (i) and (ii). It holds for the classical objects, whose fibre data are those of @lem:d2-unpolarised-family(1), and these form an open dense substack. It fails for $S_{Z_8}$ and $S_{Z_{64}}$, each of which contains eight $(-2)$-curves with dual graph $E_8$ (@ex:coble-sextics-with-an-a15-point, @prop:coble-e8-configuration-excludes-ten-distinct-centres). An object for which it fails has a class of square $-4$ or $-6$ in $\Pic(X)^-$; in the period coordinates this condition cuts out a locally finite union of hypersurfaces (@thm:coble-classical-substack-is-open-dense-and-proper(1), (3)).
:::


::: {.definition #def:coble-surface-family title="Families of smooth Coble surfaces with one boundary curve" defines="smooth one-boundary Coble family; $\mathcal C$"}

On locally Noetherian complex schemes, let $\mathcal C(B)$ be the groupoid of smooth proper finitely presented families of algebraic spaces $f:S\to B$ with projective rational geometric fibres $S_b$ satisfying
$\abs{-K_{S_b}}=\emptyset$ and $\abs{-2K_{S_b}}=\{C_b\}$ for a smooth connected curve $C_b$, subject to the following relative conditions:
$$
A_f=f_*\omega_{S/B}^{-2}
$$
is invertible, its formation commutes with arbitrary base change, and the evaluation map
$$
f^*A_f\longrightarrow\omega_{S/B}^{-2}
$$
has a zero divisor smooth with geometrically connected fibres over $B$. An object is called a @term:def:coble-surface-family. Its arrows are isomorphisms of families; pullback is Cartesian base change. No cover, equation of the branch divisor, trivialization of $A_f$, or plane model is part of the object.

The complex analytic functor $\mathcal C^{\mathrm{an}}$ is defined by the same conditions for proper smooth maps of complex spaces and holomorphic line bundles. The general Coble-surface condition of [@DZ99, Introduction] does not require a unique smooth connected anti-bicanonical curve; the one-boundary condition here specifies the locus used for the lattice of type $(11,11,1)$.
:::

::: {.definition #def:coble-branch-pair title="Families of smooth Coble branch pairs" defines="Coble branch pair; plural|Coble branch pairs; $\mathcal C^{\mathrm{br}}$"}

Over the same bases, $\mathcal C^{\mathrm{br}}(B)$ is the groupoid of pairs $(f:S\to B,C)$ in which $f$ is smooth, proper and finitely presented with projective rational geometric fibres, and $C\subset S$ is a relative effective Cartier divisor smooth with geometrically connected fibres over $B$, such that
$$
\abs{-K_{S_b}}=\emptyset,\qquad \abs{-2K_{S_b}}=\{C_b\}
$$
for every geometric point $b$. An arrow is an isomorphism of families carrying one divisor to the other; pullback is Cartesian base change. These objects are @term:def:coble-branch-pair/plural. The analytic version uses complex spaces.
:::

::: {.proposition #prop:coble-relative-branch-equivalence title="The relative anti-bicanonical divisor is intrinsic"}

Forgetting the divisor induces an equivalence
$$
\mathcal C^{\mathrm{br}}\longrightarrow\mathcal C.
$$
Its inverse sends $f$ to the zero divisor of $f^*A_f\to\omega_{S/B}^{-2}$. Both functors commute with arbitrary base change. If $(S,C)$ is a branch pair and
$J=f_*(\omega_{S/B}^{\otimes2}(C))$, then
$$
f^*J\cong\omega_{S/B}^{\otimes2}(C),\qquad
A_f\cong J^{-1},\qquad
\OO_S(C)\cong\omega_{S/B}^{-2}\otimes f^*J.
$$
The same assertions hold for the analytic functors.
:::

::: {.proof}

On every geometric fibre $C_b\cong\PP^1$ and $C_b^2=-4$ by @thm:coble-smooth-antibicanonical-is-a-plane-blowup(1). Since the fibres of $f$ are rational, $H^i(S_b,\OO_{S_b})=0$ for $i>0$. The line bundle $\omega_{S/B}^{\otimes2}(C)$ is fibrewise trivial; proper cohomology and base change therefore make $J$ invertible, compatible with arbitrary base change, and identify its evaluation with an isomorphism
$f^*J\cong\omega_{S/B}^{\otimes2}(C)$. The same argument gives $f_*\OO_S=\OO_B$ universally. These conclusions apply over nonreduced bases: the higher fibre cohomology vanishes, so the degree-zero direct image is locally free and base-change compatible [@stacks-0CTM].

Writing $p:C\to B$, the fibre of $\OO_C(C)$ has degree $-4$ on $\PP^1$. Thus $p_*\OO_C(C)=0$ after every base change. Pushing forward
$$
0\longrightarrow\OO_S\longrightarrow\OO_S(C)
\longrightarrow\OO_C(C)\longrightarrow0
$$
gives $f_*\OO_S(C)=\OO_B$ universally. The projection formula applied to
$\omega_{S/B}^{-2}\cong\OO_S(C)\otimes f^*J^{-1}$
now gives $A_f\cong J^{-1}$, including its arbitrary-base-change property. Under these isomorphisms evaluation is the canonical section cutting out $C$, tensored with $f^*J^{-1}$. Consequently forgetting $C$ lands in $\mathcal C$ and its evaluation construction recovers $C$ scheme-theoretically. Conversely the divisor obtained from an object of $\mathcal C$ has the required fibres by base change. Isomorphisms preserve evaluation, so these two constructions are inverse on arrows as well as objects. Proper analytic cohomology and base change give the identical proof for complex spaces.
:::

::: {.definition #def:coble-moduli-functor title="The stack of K3 covers of smooth Coble surfaces" defines="Coble cover stack; $\mathcal K$"}

For a base $B$ as in @def:coble-surface-family, the @term:def:coble-moduli-functor $\mathcal K(B)$ has objects
$$
(S\xrightarrow f B,\ X\xrightarrow\pi S,\ \iota),
$$
where $f\in\mathcal C(B)$, $\pi$ is a finite locally free double cover branched along the divisor of @prop:coble-relative-branch-equivalence, and $\iota$ is its deck involution. Equivalently the cover is specified by an invertible sheaf $L$ on $S$, an isomorphism
$L^{\otimes2}\cong\OO_S(C)$, and the algebra
$\pi_*\OO_X=\OO_S\oplus L^{-1}$ whose multiplication is the canonical section of $\OO_S(C)$; $\iota$ acts by $1$ and $-1$ on the two summands. Arrows are pairs of isomorphisms of $S$ and $X$ over $B$ commuting with $\pi$ and $\iota$; pullback is Cartesian base change.

Write $q:\mathcal K\to\mathcal C$ for forgetting the cover. The analytic version is $\mathcal K^{\mathrm{an}}$. In the existing complex-analytic cover calculations the notation $\mcM_\Co$ denotes $\mathcal K^{\mathrm{an}}$; it never denotes the surface stack $\mathcal C^{\mathrm{an}}$.
:::

::: {.lemma #lem:coble-moduli-functor-stack title="Descent for surfaces and their K3 covers"}

The groupoids $\mathcal C$ and $\mathcal K$ are fppf stacks, and their analytic versions are stacks for the étale and analytic topologies. The fibres of the universal cover over $\mathcal K$ are K3 surfaces. For a family $f\in\mathcal C(B)$, the fibre of $q$ over $f$ is the square-root gerbe
$$
\sqrt[2]{A_f^{-1}/B}.
$$
Rigidification of $\mathcal K$ by the deck subgroup $\mu_2$ is equivalent to $\mathcal C$. The same statements hold analytically.
:::

::: {.proof}

Proper finitely presented algebraic spaces, invertible sheaves, their maps and their effective Cartier divisors have effective fppf descent. The relative conditions in the two definitions are preserved and detected after faithfully flat base change; in particular the evaluation construction of @prop:coble-relative-branch-equivalence descends. A double cover descends by descending its rank-two algebra, eigensheaves and multiplication. These statements prove the fppf stack assertions; gluing complex spaces and holomorphic line bundles proves the analytic assertions.

On a geometric fibre, torsion-freeness of $\Pic(S_b)$ gives $L_b\cong\omega_{S_b}^{-1}$. The branch is smooth, the double-cover canonical-bundle formula gives $\omega_{X_b}\cong\OO_{X_b}$, and
$H^1(X_b,\OO_{X_b})=H^1(S_b,\OO_{S_b})\oplus H^1(S_b,\omega_{S_b})=0$.
Hence $X_b$ is K3, as in @prop:double-cover-is-k3. Finally @prop:coble-cover-root-gerbe identifies the fibre of the forgetful map with $\sqrt[2]{J/B}$; @prop:coble-relative-branch-equivalence identifies $J$ with $A_f^{-1}$. The proof uses only line-bundle descent and proper cohomology and base change, both available for algebraic spaces [@stacks-0CTM]. Deck rigidification and the analytic assertions follow from that explicit description.

This also identifies the algebraic cover category with the stackification of its projective canonical-line presentations. Indeed, $Rf_*\OO_S=\OO_B$ universally by rationality and proper base change. For an affine square-zero extension of bases with ideal $I$, the obstruction to extending a line bundle lies in $H^2(S,f^*I)$ [@stacks-0DNM], which vanishes by the projection formula and $Rf_*\OO_S=\OO_B$. Thus the relative Picard stack, algebraic and locally of finite presentation [@stacks-0DM9], is smooth. Its relatively ample locus is open [@stacks-0D3D] and surjective over $B$, because every geometric fibre is projective. An atlas of this locus supplies an fppf cover of $B$ on which $f$ has a relatively ample line bundle and is projective. The root-gerbe calculation writes the cover line as $L=\omega_{S/B}^{-1}\otimes f^*M$ with $M^2\cong A_f^{-1}$; trivializing $M$ gives the original canonical-line cover presentation. Hence no additional global choice of an ample class or of an anticanonical equation has been introduced.
:::

::: {.definition #def:coble-moduli-functor-z title="The canonical-line cover prestack over $\ZZ[1/2]$" defines="Coble moduli functor over Z"}

Let $S_0=\Spec\ZZ[1/2]$. On the category of $S_0$-schemes of finite presentation (@def:finite-presentation) the functor
$$
\mathcal K^{\mathrm{pre}}\colon\qty(\mathbf{Sch}_{/S_0})^{\mathrm{op}}\too\mathfrak{Grpd}
$$
assigns to $Y$ the groupoid of triples $\qty{\mcs\xrightarrow{f}Y,\ \mcx\xrightarrow{\pi}\mcs,\ \iota}$ in which

1. $f$ is flat and projective of finite presentation, and each geometric fibre is a Coble surface in the sense of [@DZ99, Introduction] — nonsingular, projective, rational, $\abs{-K}=\emptyset$, $\abs{-2K}\neq\emptyset$ — *with $\abs{-2K}$ a single smooth connected curve* $\mcC$;
2. $\pi$ is the cyclic double cover branched along $-2K_{\mcs/Y}$: with $\omega_{\mcs/Y}=\det\Omega^1_{\mcs/Y}$, there is a section $s\in H^0\qty(\mcs,\omega_{\mcs/Y}^{-2})$ whose zero locus restricts to the branch curve $\mcC$ on every geometric fibre, and
   $$\pi_*\OO_\mcx=\OO_\mcs\oplus\omega_{\mcs/Y}$$
   as $\OO_\mcs$-modules, with the multiplication on $\omega_{\mcs/Y}^{\otimes2}$ given by $s\colon\omega_{\mcs/Y}^{\otimes2}\to\OO_\mcs$. The section defines the multiplication on the second summand; associativity follows from the local algebra $\OO_{\mcs}[t]/(t^2-s)$ in a trivialization of $\omega_{\mcs/Y}$.
3. $\iota$ is the deck involution, acting by $+1$ on $\OO_\mcs$ and by $-1$ on $\omega_{\mcs/Y}$;

with morphisms the Cartesian squares over $Y$ commuting with $\pi$ and $\iota$, and pullback the fibre product. Base change of relative differentials identifies the displayed eigensheaves and the multiplication by $s$ in such a Cartesian square [@stacks-05ZC]. The number $N=2$ is the only one needed: the node condition is defined over $\ZZ$, the ordinary-double-point condition is the nonvanishing of the Hessian determinant, and the divisor $-2K_{\mcs/Y}$ is defined by the relative canonical sheaf.
:::

::: {.remark #rmk:coble-class-smooth-antinbicanonical title="Which Coble surfaces the functor admits, and the question whether this is the classical class"}

@def:coble-moduli-functor and @def:coble-moduli-functor-z admit the Coble surfaces of [@DZ99, Introduction] **with $\abs{-2K}$ a single smooth curve** — the $n=1$ members of $F_{\Co,n}$ (@prop:coble-k3-cover), which are the owner's object, and exactly those whose double cover is a $\mathrm{K3}$ surface with invariant lattice $M$ of type $(11,11,1)$ [@DK13, §3].

*Departure, and the repair it forced.* An earlier form of these two definitions asked only that $\abs{-2K}$ *contain* a smooth member, and that is false as a description of one lattice: [@DZ99, §6, Proposition 6.4(2)] gives Coble surfaces whose unique anti-bicanonical divisor is smooth but is a disjoint union of $(-4)$-curves, so a smooth divisor with $n>1$ components satisfies the weaker condition and has $\chi(\operatorname{Fix}\iota)=2n$. Since $C^2=-4n=4K_S^2$, one has $K_S^2=-n$ and the invariant rank is $b_2(S)=10-K_S^2=10+n$; the fixed-locus formula for $n=1$ gives the different type $(11,11,1)$ [@DK13, §3], so it is not an object of @def:involution-stack. The condition is therefore a single smooth curve, not a smooth member, and the earlier statement that every object of the functor is labellable was proved only for the $n=1$ case it silently assumed.

This class is not the classical class $\Bl_{p_1,\dots,p_{10}}\PP^2$ of ten distinct nodes. Its objects are the blow-ups of the ten double points of the irreducible rational sextics whose singular points are double points (@thm:coble-smooth-antibicanonical-is-a-plane-blowup, @prop:coble-plane-models-are-double-point-sextics); a double point can be a cusp and centres can be infinitely near (@ex:coble-sextics-with-an-a15-point); and some objects have no plane presentation by ten distinct nodes (@prop:coble-e8-configuration-excludes-ten-distinct-centres). The classical objects form an open dense substack, so the widening adds no component to $\mcM_\Co$ (@thm:coble-classical-substack-is-open-dense-and-proper).
:::

::: {.theorem #thm:coble-smooth-antibicanonical-is-a-plane-blowup title="A Coble surface with a single smooth anti-bicanonical curve is a blow-up of the plane at ten double points of an irreducible sextic"}

Let $S$ be a Coble surface in the sense of [@DZ99, Introduction] — a nonsingular projective rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}\neq\emptyset$ — and suppose that $\abs{-2K_S}=\theset{C}$ consists of one connected smooth curve $C$. Then:

1. $C$ is rational, $C^2=-4$, $K_S^2=-1$, and $S$ is minimal as a Coble surface in the sense of [@DZ99, §1.1].
2. $S$ is *basic* in the sense of [@DZ99, §4.1]: it admits a birational morphism onto $\PP^2$, and so is a blow-up $\Bl_{p_1,\dots,p_{10}}\PP^2$ at ten points, each $p_i$ a point of the blow-up at $p_1,\dots,p_{i-1}$, so that a centre can be infinitely near to an earlier one. With $H$ the pullback of $\OO_{\PP^2}(1)$ and $E_1,\dots,E_{10}$ the total transforms in $S$ of the exceptional curves of the ten centres, $\Pic(S)=\ZZ H\oplus\bigoplus_i\ZZ E_i$ with $H^2=1$, $E_i^2=-1$ and all other products zero, $-K_S=3H-\tsum_iE_i$ and $C=-2K_S=6H-2\tsum_iE_i$.
3. The image $Z\definedas\pi(C)\subset\PP^2$ of $C$ is an irreducible plane sextic; the map $C\to Z$ is the normalisation; every singular point of $Z$ is the image of one of the ten centres, and $Z$ has multiplicity $2$ there. In particular $\delta(Z)=\pa(Z)-\pa(C)=10$, so the singular points of $Z$ are the whole of its arithmetic genus.
4. Suppose the ten $p_i$ are distinct points of $\PP^2$. Then $Z$ has exactly ten double points, each of $\delta=1$, and each is an ordinary node or an ordinary cusp; the node occurs exactly when $C$ meets $E_i$ in two distinct points and the cusp exactly when it meets it in one point of multiplicity two (@lem:coble-double-point-of-the-sextic). In the plane model of [@DZ99, §5.1] the ten points are distinct as soon as the nine base points of the Halphen pencil are, which is the case of the classical class (@rmk:which-coble-surfaces-have-a-plane-model).
:::

::: {.proof}

*1.* By hypothesis $C\equiv-2K_S$. Since $S$ is rational, [@DZ99, Lemma 1.2(1)] computes the arithmetic genus of a divisor as $\pa(D)=h^0(D+K_S)$, so $\pa(C)=h^0(-K_S)=0$ because $\abs{-K_S}=\emptyset$; a smooth connected curve of arithmetic genus $0$ is $\PP^1$. Adjunction on $S$ then gives $-2=2\pa(C)-2=C^2+K_S\cdot C=4K_S^2-2K_S^2$, that is $K_S^2=-1$ and $C^2=4K_S^2=-4$. For minimality, a nontrivial birational morphism of $S$ onto another Coble surface $S'$ presents $S$ as the blow-up of $S'$ at $k\geq1$ points, so $K_S^2=K_{S'}^2-k$, which with $K_{S'}^2\leq-1$ for every Coble surface [@DZ99, §1.1] contradicts $K_S^2=-1$; that is the statement of [@DZ99, §1.1] that a Coble surface with $K^2=-1$ is minimal.

*2.* By [@DZ99, Lemma 1.10] a Coble surface admits a blow-down, so $S$ carries a $(-1)$-curve $E$; let $\pi\colon S\to Y$ be the blow-down of $E$. Since $S$ is minimal in the sense of clause 1, [@DZ99, Corollary 1.6] gives $\pa(D+2E)=1$ for every $D\in\abs{-2K_S}$; in particular $\pa(C+2E)=1$.

*3.* Write $C_Y\definedas\pi(C)$. Since $-2K_S=\pi^*(-2K_Y)-2E$, equivalently $-2K_S+2E=\pi^*(-2K_Y)$, we have $\pi_*C=C_Y\in\abs{-2K_Y}$, and $C_Y$ is reduced: $\pi$ is an isomorphism away from $E$, and $C$ is reduced. By [@DZ99, Lemma 1.5(1)] $\pa(C+2E)=h^0(-K_Y)$, so $h^0(-K_Y)=1$ and $\abs{-K_Y}=\theset{D_0}$ for an effective divisor $D_0\neq0$. Then $2D_0\in\abs{-2K_Y}$ as well, and $2D_0\neq C_Y$ because $C_Y$ is reduced and $2D_0$ is not; hence $h^0(-2K_Y)\geq2$. Pullback along $\pi$ is an isomorphism on sections, so $h^0(-2K_S+2E)=h^0(-2K_Y)\geq2$, and the decomposition $\abs{-2K_S+2E}=M+P$ of [@DZ99, §2.1], with $M$ the mobile part, has $M\neq0$.

*4.* By [@DZ99, Lemma 1.2(1)] a subdivisor has no larger arithmetic genus, so $\pa(M)\leq\pa(M+P)=\pa(C+2E)=1$, and $\pa(M)\in\theset{0,1}$; these are the two values by which [@DZ99, §2.1] defines the elliptic and the rational type with respect to $E$. If $\pa(M)=0$ then $S$ is of rational type with respect to $E$, and [@DZ99, Theorem 6.3] says that such a surface is never of $\mathrm{K3}$-type; but $C$ is a reduced member of $\abs{-2K_S}$, so $S$ *is* of $\mathrm{K3}$-type [@DZ99, Definition 6.1; @lem:dz-k3-type-double-cover]. Hence $\pa(M)=1$: $S$ is of elliptic type with respect to $E$, and [@DZ99, Theorem 4.3] gives that $S$ is basic, that is, admits a birational morphism onto $\PP^2$ [@DZ99, §4.1; @thm:coble-elliptic-type-classification, last sentence].

*5.* Such a morphism $\pi\colon S\to\PP^2$ is a composition of $k$ blow-ups at points: the $i$-th centre $p_i$ is a point of the surface $S_{i-1}$ obtained from $S_0=\PP^2$ by blowing up $p_1,\dots,p_{i-1}$, and it can lie on an earlier exceptional curve. Let $E_i\subset S$ be the total transform of the exceptional curve of $p_i$. Then $\Pic(S)=\ZZ H\oplus\bigoplus_i\ZZ E_i$ with $H^2=1$, $E_i^2=-1$ and all other products zero, $K_S=\pi^*K_{\PP^2}+\tsum_{i=1}^kE_i=-3H+\tsum_iE_i$ (@prop:canonical-class-of-blowup at each blow-up), and $9-k=K_S^2=-1$, that is $k=10$. Then $C=-2K_S=6H-2\tsum_{i=1}^{10}E_i$, so $C\cdot E_i=2$ and $C\cdot H=6$. The image $Z=\pi(C)$ has degree $C\cdot H=6$; it is irreducible because $C$ is; $C\to Z$ is an isomorphism away from the images in $\PP^2$ of the ten centres because $\pi$ is, and there $Z$ is smooth because $C$ is. Let $C_{i-1}\subset S_{i-1}$ be the image of $C$, so that $C_0=Z$. The blow-up at $p_i$ subtracts $\mult_{p_i}C_{i-1}$ times the exceptional curve from the total transform of $C_{i-1}$, so $[C]=6H-\tsum_i\qty(\mult_{p_i}C_{i-1})E_i$, and comparison with $[C]=6H-2\tsum_iE_i$ gives $\mult_{p_i}C_{i-1}=2$ for every $i$; for a centre $p_i$ that is a point of $\PP^2$ this is $\mult_{p_i}Z=2$. Since $C$ is smooth and proper, $C\to Z$ is the normalisation: it factors through the normalisation $\widetilde Z\to Z$, and the factor $C\to\widetilde Z$ is a birational morphism of smooth projective curves and so an isomorphism. So the geometric genus of $Z$ is that of $C$, which is $\pa(C)=0$. A plane sextic has $\pa(Z)=10$, so $\delta(Z)=\pa(Z)-\pa(C)=10$. When the ten centres are distinct points of $\PP^2$, $\Sing Z=\theset{p_1,\dots,p_{10}}$ and $\delta(Z)=\tsum_i\delta(Z,p_i)$ with each term $\geq1$, so $\delta(Z,p_i)=1$ for every $i$; with $\mult_{p_i}Z=2$ what is left is read off at @lem:coble-double-point-of-the-sextic. That is clause 4. (A centre lying on the exceptional curve of an earlier one makes that image a double point with an infinitely near double point over it; this occurs, @ex:coble-sextics-with-an-a15-point.)
:::

::: {.lemma #lem:coble-double-point-of-the-sextic title="A double point of the sextic is a node exactly when the preimage of its exceptional curve is a smooth $(-2)$-curve"}

Let $S$ be a smooth complex projective surface, let $C\in|-2K_S|$ be smooth, let $\pi\colon X\to S$ be the double cover branched along $C$, and let $E\subset S$ be a $(-1)$-curve with $C\cdot E=2$. Write $Z$ for the image of $C$ under the blow-down of $E$. Then:

1. $C\cap E$ consists of two distinct points if and only if the preimage $\pi^{-1}(E)\subset X$ is a smooth rational curve, of square $-2$.
2. If $C\cap E$ is one point, of multiplicity two, then $\pi^{-1}(E)$ is the union of two rational curves of square $-2$ meeting in one point.
3. Hence the double point of $Z$ over $E$ is an ordinary node in case 1 and an ordinary cusp in case 2.
:::

::: {.proof}

The pullback $\pi^*E$ has square $2E^2=-2$. Its restriction as a double cover of $E\cong\PP^1$ is given by a section of a degree-two line bundle, with zero divisor $C|_E$. Two simple zeros give a smooth connected double cover of genus zero by Riemann–Hurwitz. One double zero gives a square section over $\CC$, and hence two copies of $\PP^1$ meeting transversely at the unique zero: locally the equation of the restriction is $w^2=y^2u(y)$ with $u(0)\neq0$. Since $K_X=\pi^*(K_S+C/2)$ is numerically trivial, adjunction gives square $-2$ for each smooth rational component.

The multiplicity of $Z$ at the blow-down point is $C\cdot E=2$, by the formula for the total transform under a point blow-up. Two distinct points of intersection, necessarily transverse, give two smooth branches with different tangent lines, hence an ordinary node. At a double intersection take blow-up coordinates $(x,y)$ with $E=\{x=0\}$ and blow-down $(x,y)\mapsto(x,xy)$. Smoothness and intersection multiplicity two give $x=y^2u(y)$ along $C$, with $u(0)\ne0$. The image has a parametrization with orders two and three, so is analytically an ordinary cusp: after reparametrizing to make the first coordinate $t^2$, subtract the even part of the second coordinate and divide its odd part by its invertible even factor to obtain $t^3$.
:::

::: {.lemma #lem:coble-negative-curves title="The irreducible curves of negative square"}

Let $S$ be as in @thm:coble-smooth-antibicanonical-is-a-plane-blowup. An irreducible curve $D\subset S$ with $D^2<0$ is $C$, or a $(-1)$-curve with $D\cdot C=2$, or a $(-2)$-curve with $D\intersect C=\emptyset$ [@CD12, Lemma 2.1(2)]. If $\pi\colon S\to\PP^2$ is a birational morphism and a centre $p_j$ of $\pi$ lies on the strict transform of the exceptional curve of an earlier centre $p_i$, then the strict transform in $S$ of the exceptional curve of $p_i$ is a $(-2)$-curve.
:::

::: {.proof}

Let $D\neq C$. Then $D\cdot C\geq0$, so $D\cdot K_S\leq0$, and $2\pa(D)-2=D^2+D\cdot K_S<0$ gives $\pa(D)=0$ and $D^2+D\cdot K_S=-2$. So $D$ is a smooth rational curve with $(D^2,D\cdot K_S)$ equal to $(-1,-1)$ or $(-2,0)$, and $D\cdot C=-2D\cdot K_S$ is $2$ or $0$. The strict transform $R$ of the exceptional curve of $p_i$ is a smooth rational curve with $R^2\leq-2$, and $R\neq C$ because $\pi$ contracts $R$ and does not contract $C$.
:::

::: {.proposition #prop:coble-plane-models-are-double-point-sextics title="The plane models are the irreducible rational sextics whose singular points are double points"}

1. Let $S$ be as in @thm:coble-smooth-antibicanonical-is-a-plane-blowup, and let $\pi\colon S\to\PP^2$ be a birational morphism with centres $p_1,\dots,p_{10}$, the point $p_i$ lying on the surface $S_{i-1}$ obtained from $S_0=\PP^2$ by blowing up $p_1,\dots,p_{i-1}$. Let $C_i\subset S_i$ be the image of $C$, so that $C_0=Z=\pi(C)$. Then $\mult_{p_i}C_{i-1}=2$ for every $i$, and $p_1,\dots,p_{10}$ are all the singular points of $C_0,\dots,C_9$. So every singular point of $Z$ is a double point all of whose infinitely near singular points are double points, that is, a singularity of type $A_k$, and $\tsum_{x\in\Sing Z}\delta(Z,x)=10$.
2. Let $Z\subset\PP^2$ be an irreducible rational sextic whose singular points, the infinitely near ones included, are double points, and let $S_Z\to\PP^2$ be the composite of the blow-ups at the singular points of $Z$ and of its successive strict transforms. Then $S_Z$ is a blow-up of $\PP^2$ at ten points, the strict transform $C$ of $Z$ is a smooth rational curve, $\abs{-2K_{S_Z}}=\theset{C}$ and $\abs{-K_{S_Z}}=\emptyset$. So $S_Z$, with the double cover branched along $C$ and its involution, is an object of $\mcM_\Co$ over $\CC$ (@def:coble-moduli-functor).
:::

::: {.proof}

*1.* Let $E_i\subset S$ be the total transform of the exceptional curve of $p_i$ and $m_i\definedas\mult_{p_i}C_{i-1}$. Each blow-up subtracts $m_i$ times the exceptional curve from the total transform of $C_{i-1}$, so $[C]=6H-\tsum_im_iE_i$ in $\Pic(S)=\ZZ H\oplus\bigoplus_i\ZZ E_i$. By @thm:coble-smooth-antibicanonical-is-a-plane-blowup(2), whose step *5* uses only that $\pi$ is a birational morphism onto $\PP^2$, $[C]=6H-2\tsum_iE_i$; hence $m_i=2$. A singular point of some $C_i$ that is not a later centre has a neighbourhood mapped isomorphically from $S$, and $C$ is smooth; so every singular point of every $C_i$ is a centre. The count is @thm:coble-smooth-antibicanonical-is-a-plane-blowup(3).

*2.* A blow-up at a double point of a reduced curve lowers its $\delta$-invariant by $1$, and $\delta(Z)=\pa(Z)-0=10$ because $Z$ is a rational sextic. So the process ends after ten blow-ups, with $C$ smooth, and $[C]=6H-2\tsum_{i=1}^{10}E_i=-2K_{S_Z}$ (@prop:canonical-class-of-blowup). Then $C^2=36-40=-4$, and an irreducible curve of negative square is the only effective divisor in its class, so $\abs{-2K_{S_Z}}=\theset{C}$. If $D\in\abs{-K_{S_Z}}$ then $2D=C$, and $C$ is reduced; so $\abs{-K_{S_Z}}=\emptyset$. The surface $S_Z$ is nonsingular, projective and rational, so it is a Coble surface [@DZ99, Introduction] with $\abs{-2K}$ one connected smooth curve; the cover is that of @def:coble-moduli-functor, and it is a $\mathrm{K3}$ surface because $C$ is smooth (@lem:dz-k3-type-double-cover).
:::

::: {.example #ex:coble-sextics-with-an-a15-point title="Two sextics with an $A_{15}$ point: infinitely near centres, and a cusp"}

Put $w_1=y^2z-x^3-3xz^2+4z^3$ and $w_2=y^2z-x^3+15xz^2-22z^3$, and let
$$
Z_8\colon\ w_1^2+8z^3\qty(w_1+6(x-z)z^2)=0,\qquad
Z_{64}\colon\ w_2^2+64z^3\qty(w_2-3(x-2z)z^2)=0 .
$$
Both are irreducible rational sextics. The singular points of $Z_8$ are $o=(0:1:0)$, of type $A_{15}$, and the ordinary nodes $(1:0:1)$ and $(0:0:1)$. The singular points of $Z_{64}$ are $o$, of type $A_{15}$, the ordinary node $(2:0:1)$ and the ordinary cusp $(-3:0:1)$. By @prop:coble-plane-models-are-double-point-sextics(2) the surfaces $S_{Z_8}$ and $S_{Z_{64}}$ are objects of $\mcM_\Co$ over $\CC$. Eight of the ten centres of each are $o=p^{(1)}$ and points $p^{(2)},\dots,p^{(8)}$ with $p^{(i+1)}$ on the exceptional curve of $p^{(i)}$ and on the strict transform of no earlier one; and the exceptional curve of $S_{Z_{64}}$ over $(-3:0:1)$ meets $C$ in one point, with multiplicity $2$ (@lem:coble-double-point-of-the-sextic(2)--(3)).

On each of the two surfaces let $R_i$, $1\leq i\leq7$, be the strict transform of the exceptional curve of $p^{(i)}$, and $L$ the strict transform of the line $z=0$. Their classes are $[R_i]=E_i-E_{i+1}$ and $[L]=H-E_1-E_2-E_3$, they are $(-2)$-curves, and their only nonzero intersection numbers are $R_i\cdot R_{i+1}=1$ and $L\cdot R_3=1$: the dual graph is the Dynkin diagram $E_8$.

*Verification.* In the chart $z=1$ write $w=y^2-p(x)$, with $p=x^3+3x-4$ and $(x_0,c,t)=(1,6,8)$ for $Z_8$, and $p=x^3-15x+22$ and $(x_0,c,t)=(2,-3,64)$ for $Z_{64}$. In both cases $p(x_0)=0$, $c=p'(x_0)$, and the equation is $w^2+t\qty(w+c(x-x_0))=0$. On the curve $x=x_0-w(w+t)/(tc)$, so $(x,y)\mapsto(w,y)$ is an isomorphism of the affine curve onto $\theset{y^2=P(w)}$ with $P(w)=w+p\qty(x_0-w(w+t)/(tc))$, and expansion gives
$$
P_8(w)=-48^{-3}\,w^2(w-4)^2\qty(w^2+32w+288),\qquad
P_{64}(w)=192^{-3}\,w^2(w+40)^3(w+72).
$$
Neither polynomial is a square, so each affine curve is irreducible, and it is birational to a conic, $u^2=-48^{-3}(w^2+32w+288)$ and $u^2=192^{-3}(w+40)(w+72)$, hence rational. Its singular points are the multiple roots of $P$: for $Z_8$ the nodes $w=0$ and $w=4$, which are $(x,y)=(1,0)$ and $(0,0)$; for $Z_{64}$ the node $w=0$, which is $(2,0)$, and the cusp $w=-40$, where $P$ has a triple root, which is $(-3,0)$. Each curve meets the line $z=0$ only at $o$, where the equation restricts to $x^6$, so $z=0$ is not a component; together with irreducibility of the affine curve, this proves that the projective sextic is irreducible. In the chart $y=1$ its term of lowest degree at $o$ is $z^2$, so $o$ is a double point. An irreducible rational sextic has $\tsum\delta=10$, so $\delta(o)=8$, and $o$ has two branches, the two points at infinity of the conic; a double point with two branches and $\delta=8$ is $A_{15}$. An $A_{15}$ point $\eta^2=\xi^{16}$ is resolved by eight blow-ups, the strict transform after $i<8$ of them having an $A_{15-2i}$ point at the origin of the chart $\eta=\xi^i\eta_i$, which lies on the last exceptional curve $\theset{\xi=0}$ and not on the strict transform of the one before; that is the statement on $p^{(1)},\dots,p^{(8)}$, and it gives $[R_i]=E_i-E_{i+1}$. The line $z=0$ meets $Z$ at $o$ with multiplicity $6$ and nowhere else. A blow-up at a point of multiplicity $1$ on the line and $2$ on the curve lowers their intersection number by $2$, and the strict transform of $Z$ meets the exceptional curve of $p^{(i)}$ only at $p^{(i+1)}$; so the strict transforms of the line pass through $p^{(1)},p^{(2)},p^{(3)}$, and after the third blow-up they do not meet the strict transform of $Z$, hence not $p^{(4)}$. So $[L]=H-E_1-E_2-E_3$. The intersection numbers follow from $H^2=1$, $E_i^2=-1$.

The Singular run `computations/reports/coble_807-nonclassical-sextics.sing`, recorded in `computations/reports/coble_807-nonclassical-sextics-run.txt`, computes the same data independently: genus $0$, one absolute factor, restriction $x^6$ to the line, and the normal forms $A_{15},A_1,A_1$ for $Z_8$ and $A_{15},A_1,A_2$ for $Z_{64}$.
:::

::: {.lemma #lem:e8-classes-of-roots-modulo-two title="Modulo $2E_8$, every class of square $\equiv2\pmod 4$ contains a root"}

Let $d\in E_8$ with $d^2\equiv2\pmod4$. Then $d=\alpha+2y$ with $\alpha\in E_8$ a root and $y\in E_8$.
:::

::: {.proof}

The form $\bar q_{E_8}$ of @lem:even-unimodular-mod-two-form has $136$ zeros on the $256$ classes of $E_8/2E_8$, so it takes the value $1$ on $120$ classes, and $d$ lies in one of them. A root $\alpha$ has $\bar q_{E_8}(\alpha)=1$. If two roots $\alpha\neq\beta$ are congruent modulo $2E_8$, then $(\alpha-\beta)^2\leq-8$, a nonzero element of $2E_8$ having square at most $-8$, so $\alpha\cdot\beta=-2-\tfrac12(\alpha-\beta)^2\geq2$ and $\beta=-\alpha$ by the Cauchy--Schwarz inequality. So the $240$ roots (@ex:E8-roots) fill $120$ classes, which are all the classes on which $\bar q_{E_8}=1$.
:::

::: {.proposition #prop:coble-e8-configuration-excludes-ten-distinct-centres title="A Coble surface with an $E_8$-configuration of $(-2)$-curves is not a blow-up of ten distinct points"}

Let $S$ be as in @thm:coble-smooth-antibicanonical-is-a-plane-blowup, and suppose that $S$ contains $(-2)$-curves $N_1,\dots,N_8$ whose dual graph is the Dynkin diagram $E_8$. Then $S$ contains no ten pairwise disjoint $(-1)$-curves. In particular no birational morphism $S\to\PP^2$ has ten distinct centres, and $S$ is not classical.
:::

::: {.proof}

*The lattice.* The Gram matrix of the classes $[N_k]$ is the negative of the Cartan matrix of $E_8$, of determinant $1$; so they span an even negative-definite unimodular sublattice $\Lambda\subset\Pic(S)$ of rank $8$, which is $E_8$ (@thm:E8-characterization); so $\Pic(S)=\Lambda\oplus\Lambda^{\perp}$ with $\Lambda^{\perp}$ of rank $3$, and $K_S\in\Lambda^{\perp}$ because $N_k\cdot K_S=0$ (@lem:coble-negative-curves).

*The lift to the cover.* Let $\pi\colon X\to S$ be the double cover branched along $C$, with involution $\iota$. Each $N_k$ is disjoint from $C$ (@lem:coble-negative-curves) and isomorphic to $\PP^1$, so $\pi^{-1}(N_k)$ is the disjoint union of two curves mapped isomorphically to $N_k$ and exchanged by $\iota$. The dual graph is a tree, so the two curves can be named $N_k^+,N_k^-$ with $N_k^+\cdot N_l^+=N_k\cdot N_l$ and $N_k^+\cdot N_l^-=0$ for all $k,l$. For $\lambda=\tsum_ka_k[N_k]\in\Lambda$ put $\lambda^+\definedas\tsum_ka_k[N_k^+]\in\Pic(X)$. Then, for $\lambda,\lambda'\in\Lambda$ and $x\in\Pic(S)$,
$$
\lambda^+\cdot\lambda'^+=\lambda\cdot\lambda',\qquad \lambda^++\iota^*\lambda^+=\pi^*\lambda,\qquad \lambda^+\cdot\pi^*x=\lambda\cdot x,
$$
the last because $\pi^*x\cdot N_k^+=\pi^*x\cdot N_k^-$ and their sum is $\pi^*x\cdot\pi^*N_k=2\,x\cdot N_k$.

*Two congruent classes.* Suppose $E_1,\dots,E_{10}$ are pairwise disjoint $(-1)$-curves, and write $[E_i]=\lambda_i+\mu_i$ with $\lambda_i\in\Lambda$, $\mu_i\in\Lambda^{\perp}$. The map $x\mapsto x\cdot K_S\bmod2$ is a linear form on $\Lambda^{\perp}/2\Lambda^{\perp}\cong\bF_2^3$, and it takes the value $1$ on every $\mu_i$, because $\mu_i\cdot K_S=E_i\cdot K_S=-1$. Its fibre over $1$ has four elements, so there are $i\neq j$ and $\nu\in\Lambda^{\perp}$ with $\mu_i-\mu_j=2\nu$. Put $d\definedas\lambda_i-\lambda_j$. Then $-2=\qty([E_i]-[E_j])^2=d^2+4\nu^2$, so $d^2\equiv2\pmod4$, and by @lem:e8-classes-of-roots-modulo-two $d=\alpha+2y$ with $\alpha$ a root of $\Lambda$ and $y\in\Lambda$. With $x\definedas y+\nu$,
$$
[E_i]-[E_j]=\alpha+2x,\qquad -2=\alpha^2+4\,\alpha\cdot x+4x^2,\quad\text{so}\quad \alpha\cdot x+x^2=0 .
$$

*A class of square $-2$.* Put $\Gamma\definedas\alpha^++\pi^*x\in\Pic(X)$. Then
$$
\Gamma+\iota^*\Gamma=\pi^*\alpha+2\pi^*x=\pi^*\qty([E_i]-[E_j]),\qquad \Gamma^2=\alpha^2+2\,\alpha\cdot x+2x^2=-2 .
$$
By the Riemann--Roch formula $\chi(X,\OO(\Gamma))=\tfrac12\Gamma^2+2=1$ [@Huy16, Ch. 1, (2.5)] and Serre duality, $\Gamma$ or $-\Gamma$ is effective. Exchanging $i$ and $j$ replaces $(\alpha,x,\Gamma)$ by $(-\alpha,-x,-\Gamma)$, so let $\Gamma$ be the class of an effective divisor $G$. Then $\pi^*E_j+G+\iota^*G$ is an effective divisor linearly equivalent to $\pi^*E_i$. Push forward by $\pi$: this sends $\operatorname{div}(g)$ to the divisor of the norm of $g$, and $\pi_*\pi^*=2$ on divisors, so $2E_j+2\pi_*G$ is linearly equivalent to $2E_i$, and $E_j+\pi_*G$ to $E_i$ because $\Pic(S)$ is torsion free. The curve $E_i$ is irreducible of negative square, hence the only effective divisor in its class; so $E_j+\pi_*G=E_i$ as divisors, which is false for two distinct prime divisors $E_i,E_j$.

*The plane models.* The exceptional curves of a birational morphism $S\to\PP^2$ with ten distinct centres are ten pairwise disjoint $(-1)$-curves, and a classical $S$ has such a morphism.
:::

::: {.theorem #thm:coble-classical-substack-is-open-dense-and-proper title="The classical substack is open and dense in $\mcM_\Co$, and it is not all of $\mcM_\Co$"}

Let $S$ be an object of $\mcM_\Co$ over $\CC$, with cover $\pi\colon X\to S$, involution $\iota$ and anti-bicanonical curve $C$, and put $\Pic(X)^-\definedas\theset{x\in\Pic(X)\st\iota^*x=-x}$. Let $\mcN$ be the class of objects that contain a $(-2)$-curve, $\mcT$ the class of objects that contain a $(-1)$-curve meeting $C$ in one point, and $\mcH$ the class of objects for which $\Pic(X)^-$ contains a class of square $-4$ or $-6$.

1. $\mcN\union\mcT\subseteq\mcH$, and for $S\notin\mcN\union\mcT$ every birational morphism $S\to\PP^2$ is the blow-up of the ten ordinary nodes, at ten distinct points, of an irreducible sextic. So
$$\mcM_\Co\sm\mcH\ \subseteq\ \mcM_\Co\sm(\mcN\union\mcT)\ \subseteq\ \mcM^{\mathrm{cl}}_\Co ,$$
and an object with $\Pic(X)^-=0$ is classical in each of its plane presentations.
2. *Open.* In every family of objects of $\mcM_\Co$ the classical fibres form an open subset of the base.
3. *Dense.* Every object $S_0$ is the fibre over $0$ of a holomorphic family of objects of $\mcM_\Co$ over a neighbourhood $U$ of $0$ in $\CC^9$ whose period map is an open embedding $U\to\Omega_{T_\Co}$ (@def:type-iv-period-domain). In $U$ the fibres in $\mcH$ form a locally finite union of proper closed analytic hypersurfaces, and the fibres with $\Pic(X)^-=0$ are dense. So the classical fibres form an open dense subset of $U$.
4. *Proper.* The object $S_{Z_8}$ of @ex:coble-sextics-with-an-a15-point is not classical, and neither is $S_{Z_{64}}$.

Consequently $\mcM^{\mathrm{cl}}_\Co$ is an open dense substack of $\mcM_\Co$ and $\mcM^{\mathrm{cl}}_\Co\neq\mcM_\Co$. Every object of $\mcM_\Co$ is a limit of classical objects, so $\mcM_\Co$ has no connected or irreducible component other than the closure of $\mcM^{\mathrm{cl}}_\Co$, and $\mcM_\Co$ is connected because $\mcM^{\mathrm{cl}}_\Co$ is (@prop:coble-stack-smooth-connected(2)).
:::

::: {.proof}

*1.* A $(-2)$-curve $N\subset S$ is disjoint from $C$ (@lem:coble-negative-curves), so $\pi^{-1}(N)=N^+\sqcup N^-$ with $\iota(N^+)=N^-$, and $\delta\definedas[N^+]-[N^-]\in\Pic(X)^-$ has $\delta^2=-2-2-0=-4$. If a $(-1)$-curve $E$ meets $C$ in one point, then $\pi^{-1}(E)=E'\union E''$ with $E',E''$ two $(-2)$-curves meeting in one point (@lem:coble-double-point-of-the-sextic(2)); $\iota$ acts on $\pi^{-1}(E)$ as the covering involution of $\pi^{-1}(E)\to E$, which exchanges $E'$ and $E''$, so $\delta\definedas[E']-[E'']\in\Pic(X)^-$ has $\delta^2=-2-2-2=-6$. Hence $\mcN\union\mcT\subseteq\mcH$. Let $S\notin\mcN\union\mcT$ and let $\pi_0\colon S\to\PP^2$ be a birational morphism; one exists by @thm:coble-smooth-antibicanonical-is-a-plane-blowup(2). Its centres are distinct points of $\PP^2$, by the second statement of @lem:coble-negative-curves; so its ten exceptional curves are $(-1)$-curves, each meets $C$ in two distinct points because $S\notin\mcT$, and $\pi_0(C)$ has ten ordinary nodes and no other singular point (@lem:coble-double-point-of-the-sextic(3), @thm:coble-smooth-antibicanonical-is-a-plane-blowup(3)).

*2.* Let a family of $\mcM_\Co$ have a classical fibre $S_b=\Bl_{p_1,\dots,p_{10}}\PP^2$. The $\PGL_3$-stabilizer of $(p_1,\dots,p_{10})$ is trivial (@lem:d2-plane-sextic-freeness(2)), so the family of blow-ups of $\PP^2$ over the configuration space of ordered, possibly infinitely near, ten-tuples is a complete deformation of $S_b$ [@Gri18, Prop. 3.1]: near $b$ the family of surfaces is its pullback along a map to that configuration space. Ten distinct points form an open subset of it, so on the nearby fibres the ten centres are distinct; the anti-bicanonical curve is the strict transform of a sextic with a double point at each centre, and the ten Hessians, nonzero at $b$, stay nonzero. This is the argument of the proof of @prop:coble-stack-as-quotient.

*3.* Let $\mathcal X\to\operatorname{Def}(X_0)$ be the universal deformation of the cover $X_0$ of $S_0$; its base is smooth of dimension $20$ [@Huy16, Ch. 6, Cor. 2.7], and its period map $\mathcal P\colon\operatorname{Def}(X_0)\to D\subset\PP\qty(H^2(X_0,\CC))$ is a local isomorphism [@Huy16, Ch. 6, Prop. 2.8]. The automorphism $\iota_0$ acts on $\mathcal X\to\operatorname{Def}(X_0)$ [@Huy16, Ch. 6, Rem. 2.6], and $\mathcal P$ intertwines its action on the base with $\iota_0^*$ on $D$. The fixed locus of $\iota_0^*$ on $\PP\qty(H^2(X_0,\CC))$ is $\PP(M_\CC)\sqcup\PP\qty((T_\Co)_\CC)$, and $\mathcal P(0)=H^{2,0}(X_0)\in\PP\qty((T_\Co)_\CC)$. The fixed locus $U\subset\operatorname{Def}(X_0)$ of the holomorphic involution $\iota_0$ is a complex submanifold. Its tangent space is the $(+1)$-eigenspace of $d\iota_0$; since $\mathcal P$ is $\iota_0$-equivariant and $d\mathcal P_0$ is an isomorphism, $d\mathcal P_0$ identifies this tangent space with the tangent space of $D\intersect\PP\qty((T_\Co)_\CC)=\Omega_{T_\Co}$. The latter has dimension $9$, so $d(\mathcal P|_U)_0$ is an isomorphism, and after shrinking, $\mathcal P|_U$ maps $U$ isomorphically onto an open subset of $\Omega_{T_\Co}$. Over $U$ the action of $\iota_0$ is an involution $\iota_u$ of each fibre $X_u$, with $\iota_u^*=\iota_0^*=\id_M\oplus(-\id_{T_\Co})$ under the transport of $H^2$. By @thm:coble-period-surjectivity(4), applied to $X_u$ with the marking by transport and the automorphism $\iota_u$, the conclusions (1)--(3) of that theorem hold: $\Fix(\iota_u)$ is one smooth rational curve and $S_u\definedas X_u/\iota_u$ is an object of $\mcM_\Co$ over $\CC$. The relative quotient construction of @rmk:marked-coble-covers-after-huybrechts makes these quotients, their double covers and their involutions a family of objects of @def:coble-moduli-functor over $U$.

A class $\ell\in H^2(X_0,\ZZ)$ is of type $(1,1)$ on $X_u$ if and only if $\mathcal P(u)\in\ell^{\perp}$ [@Huy16, Ch. 6, §2.4], so $\Pic(X_u)^-=T_\Co\intersect\mathcal P(u)^{\perp}$. Hence the fibres in $\mcH$ are those with $\mathcal P(u)\in\delta^{\perp}$ for some $\delta\in T_\Co$ with $\delta^2\in\theset{-4,-6}$. Each $\delta^{\perp}\intersect\Omega_{T_\Co}$ is a proper closed analytic hypersurface, the quadric $\omega^2=0$ of $\PP\qty((T_\Co)_\CC)$ being irreducible and not contained in a hyperplane, and the union is locally finite by the argument of @prop:the-coble-locus-in-the-period-domain(1), which uses only that the squares of the classes are bounded. The fibres with $\Pic(X_u)^-\neq0$ lie on the countably many hypersurfaces $\ell^{\perp}$, $0\neq\ell\in T_\Co$, whose complement is dense by the Baire category theorem. The last sentence is 1 and 2.

*4.* By @ex:coble-sextics-with-an-a15-point both surfaces contain eight $(-2)$-curves with dual graph $E_8$; apply @prop:coble-e8-configuration-excludes-ten-distinct-centres.

*The consequences.* Openness is 2. For density and for the limits, 3 gives for every object $S_0$ a family through $S_0$ whose classical fibres are dense. In particular $S_0$ is joined to a classical object by a path in $U$; @lem:d2-incidence-connected(3) makes the classical locus path connected, so $\mcM_\Co$ is path connected. Moreover @lem:d2-incidence-connected(3) makes the classical locus irreducible as well. Its closure is therefore irreducible. Density makes that closure all of $\mcM_\Co$, so there is no further connected or irreducible component.
:::

::: {.remark #rmk:coble-widened-family-source-scope title="Dolgachev--Zhang §6 and the decision for the whole widened family"}
The source hypotheses, the answer to research#807, and the remaining monodromy question are distinct.

1. *The smooth-member hypothesis is the reduced, $\mathrm{K3}$-type case.* In the notation of @thm:coble-smooth-antibicanonical-is-a-plane-blowup, $C$ is reduced, so $S$ is of $\mathrm{K3}$-type by [@DZ99, Definition 6.1], and @lem:dz-k3-type-double-cover records the normal $\mathrm{K3}$ double cover of [@DZ99, Lemma 6.2]; here that cover is smooth. Moreover $C$ is a single smooth $(-4)$-curve, so $S$ is terminal by the converse in [@DZ99, Proposition 6.4(2)]. [@DZ99, Theorem 6.3] excludes rational type, and [@DZ99, Theorem 4.3] makes an elliptic-type Coble surface basic. This is the exact reduction behind @thm:coble-smooth-antibicanonical-is-a-plane-blowup; it does not make the ten centres distinct or their double points ordinary nodes.
2. *What §6.5--§6.7 do and do not decide.* [@DZ99, Theorem 6.5] is a fibre-type criterion for $\mathrm{K3}$-type, and [@DZ99, Theorem 6.6] constructs a non-minimal rational Jacobian elliptic double cover in a non-$\mathrm{K3}$-type case, not a $\mathrm{K3}$ cover. [@DZ99, Theorem 6.7] assumes over $\CC$ an elliptic, terminal, $\mathrm{K3}$-type surface which is general in the further sense that every divisor class on its $\mathrm{K3}$ cover is invariant under the covering involution; its conclusion is finiteness of the $\Aut(S)$-orbits of negative rational curves. It is not a plane-model or connected-component theorem. The non-classical objects established here do not satisfy that generality hypothesis: each has a nonzero anti-invariant divisor class coming from a $(-2)$-curve (part 1 of the proof of @thm:coble-classical-substack-is-open-dense-and-proper).
3. *The later example is outside the question, for a stated reason.* In [@DZ99, Example 6.10] the unique anti-bicanonical divisor is
   $$R_1+R_2+R_3+R_4+2R_5,$$
   which is non-reduced, although the anti-bicanonical system is nonempty. Its $I_0^*$ fibre also places it on the non-$\mathrm{K3}$-type side of [@DZ99, Theorem 6.5]. Thus its infinitely many automorphism-orbits of $(-1)$-curves do not produce an object of @def:coble-moduli-functor. The distinctions matter: an empty system is already excluded by the definition of a Coble surface; a reduced but non-smooth member can be of $\mathrm{K3}$-type but fails the smoothness hypothesis here; and a system whose only member is non-reduced fails both that hypothesis and, by [@DZ99, Definition 6.1], the $\mathrm{K3}$-type hypothesis.
4. *The decision.* @thm:coble-smooth-antibicanonical-is-a-plane-blowup and @prop:coble-plane-models-are-double-point-sextics describe every admitted surface by ten double-point blow-ups, infinitely near centres included. @ex:coble-sextics-with-an-a15-point and @prop:coble-e8-configuration-excludes-ten-distinct-centres then prove that $S_{Z_8}$ and $S_{Z_{64}}$ are admitted but have no presentation as the blow-up of $\PP^2$ at ten distinct ordinary nodes of an irreducible sextic. On the other hand @thm:coble-classical-substack-is-open-dense-and-proper proves that the classical objects form an open, dense, connected substack strictly smaller than $\mcM_\Co$: openness uses the stabilizer-freeness of @lem:d2-plane-sextic-freeness(2) and the complete deformation of [@Gri18, Proposition 3.1], density uses the fixed-involution deformation and the Noether--Lefschetz hypersurfaces, and connectedness and irreducibility of the classical locus use smoothness of $U_{6,0}$ and the full symmetric monodromy on its nodes [@HM98, Theorem (1.49)(1); @HM98, §6.E, *Initial reductions*; @HM98, (6.45)]. So **non-classical objects exist, but they form no further connected or irreducible component**. The issue's all-classical-or-new-component dichotomy is therefore false; $\mcM_\Co$ is not identified with its classical quotient.
5. *Monodromy.* Since there is no additional component, there is no additional component whose monodromy remains to be determined. Independently, @cor:coble-monodromy-on-m-of-the-whole-stack(1) computes the aggregate generated by transports in families and isomorphisms of objects on the **invariant** lattice to be $W(E_{10})$ without identifying it with universal-stack monodromy. Its stack-local-system conclusion is explicitly conditional on its chart hypothesis (A). Nothing here determines $\Gamma_\Co$ on the **anti-invariant** lattice or substitutes a plane-model automorphism group for the monodromy of the cover-retaining stack.
:::

::: {.lemma #lem:coble-canonical-class-and-ample-component-in-families title="Transport in a family of Coble covers carries the canonical class to the canonical class and the ample component to the ample component"}

For an object $(S,\ \pi\colon X\to S,\ \iota)$ of $\mcM_\Co$ over $\CC$ put
$$M_S\definedas H^2(X,\ZZ)^{\iota},\qquad \kappa_S\definedas\pi^*K_S\in M_S,\qquad P_S\definedas\theset{x\in M_S\tensor\RR\st x^2>0},$$
and let $C_S$ be the connected component of $P_S$ that contains the classes $\pi^*a$, $a$ an ample class of $S$.

1. *The ample component.* $M_S$ has signature $(1,10)$ (@lem:coble-invariant-lattice-in-families(1)), so $P_S$ has two connected components. The classes of the $\iota$-invariant Kähler forms of $X$ lie in one of them, and it contains every $\pi^*a$; so $C_S$ is well defined, and it is the component that contains the classes of the $\iota$-invariant Kähler forms.
2. *Frames.* Let $\pi_0\colon S\to\PP^2$ be a birational morphism, $H$ the pullback of a line and $E_1,\dots,E_{10}$ the total transforms of the exceptional curves of its ten centres (@thm:coble-smooth-antibicanonical-is-a-plane-blowup(2)). Then $e_0\definedas\pi^*H$, $e_i\definedas\pi^*E_i$ is a basis of $M_S$ with Gram matrix $\diag(2,-2,\dots,-2)$, $\kappa_S=-3e_0+\tsum_ie_i$, and $e_0\in C_S$. So the frame is an isometry of $M_S$ with $M=\generators{e_0,\dots,e_{10}}$ that carries $\kappa_S$ to $K=-3e_0+\tsum_ie_i$ and $C_S$ to the component of the positive cone of $M$ that contains $e_0$. It identifies the group
$$G_S\definedas\theset{g\in\Orth(M_S)\st g\kappa_S=\kappa_S,\ g\,C_S=C_S}$$
with $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$, and restriction to $K^{\perp M}$ maps that group isomorphically onto $\Orth^+\qty(K^{\perp M})=W(E_{10})$.
3. *Isomorphisms.* An isomorphism of objects $(S,X,\iota)\to(S',X',\iota')$ over $\CC$ induces an isometry $M_S\to M_{S'}$ that carries $\kappa_S$ to $\kappa_{S'}$ and $C_S$ to $C_{S'}$.
4. *Families.* Let $\qty{f\colon\mcs\to Y,\ \pi\colon\mcx\to\mcs,\ \iota}$ be an object of $\mcM_\Co$ over an arcwise connected, locally simply connected complex space $Y$, and let $\bM$ be its local system of invariant lattices (@lem:coble-invariant-lattice-in-families(1)), with fibre $\bM_y=M_{\mcs_y}$. The transport of $\bM$ along a path from $y$ to $y'$ carries $\kappa_{\mcs_y}$ to $\kappa_{\mcs_{y'}}$ and $C_{\mcs_y}$ to $C_{\mcs_{y'}}$. Hence the monodromy group of $\bM$ on $Y$ at $y$ is contained in $G_{\mcs_y}$, which every plane frame of $\mcs_y$ identifies with $W(E_{10})$.
:::

::: {.proof}

*1.* The surface $X$ is projective, because $\pi$ is finite and $S$ is projective; so $X$ has Kähler forms, and for a Kähler form $\omega$ the form $\tfrac12(\omega+\iota^*\omega)$ is Kähler and $\iota$-invariant. The class of an $\iota$-invariant Kähler form is an $\iota^*$-invariant real class of positive square, so it lies in $P_S$, the space $M_S\tensor\RR$ being the $\iota^*$-invariant part of $H^2(X,\RR)$. These classes form a convex set, so they lie in one component of $P_S$. For an ample class $a$ of $S$ the class $\pi^*a$ is ample, because $\pi$ is finite; so it is the class of a Kähler form $\omega$, and of the $\iota$-invariant Kähler form $\tfrac12(\omega+\iota^*\omega)$, because $\iota^*\pi^*a=\pi^*a$.

*2.* The classes $H,E_1,\dots,E_{10}$ are a basis of $\Pic(S)=H^2(S,\ZZ)$ with $H^2=1$, $E_i^2=-1$ and all other products zero, and $K_S=-3H+\tsum_iE_i$ (@thm:coble-smooth-antibicanonical-is-a-plane-blowup(2) and step *5* of its proof). The map $\pi^*\colon H^2(S,\ZZ)\to M_S$ is injective and multiplies the form by $2$ (@lem:coble-invariant-lattice-in-families(1)), so $e_0,\dots,e_{10}$ have Gram matrix $\diag(2,-2,\dots,-2)$, of determinant $2^{11}$, and they span a sublattice of finite index $d$ in $M_S$. The lattice $M_S$ is isometric to $M$ (@lem:coble-invariant-lattice-in-families(1), @lem:every-object-of-the-functor-is-labellable), of determinant $2^{11}$; from $2^{11}=d^2\cdot2^{11}$ one gets $d=1$. Then $\kappa_S=\pi^*K_S=-3e_0+\tsum_ie_i$. For an ample class $a$ of $S$ one has $e_0\cdot\pi^*a=2\,H\cdot a>0$, because $H$ is the class of a nonzero effective divisor; and $e_0^2=2>0$. In a lattice of signature $(1,10)$ a vector of positive square has positive product with the vectors of exactly one component of the positive cone, its own (the fact used at @lem:transport-order-on-the-classical-coble-stack(4)); so $e_0$ lies in the component of $\pi^*a$, which is $C_S$. An isometry of $M$ preserves the component of $e_0$ exactly when it lies in $\Orth^+(M)$ (@prop:spinor-plus-cone-components), which is the identification of $G_S$. Restriction to $K^{\perp M}$ is injective on $\Stab_{\Orth(M)}(K)$, one has $M=K^{\perp M}\oplus\ZZ K$, and an element of $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$ restricts to an element of $\Orth^+\qty(K^{\perp M})$ (@lem:transport-order-on-the-classical-coble-stack(5)). Conversely an element of $\Orth^+\qty(K^{\perp M})$ extends by the identity on $\ZZ K$ to an isometry of $M$ that fixes $K$; it preserves the component of the positive cone of $K^{\perp M}$ that lies in the component of $e_0$, so it preserves the component of $e_0$. The equality $\Orth^+\qty(K^{\perp M})=W(E_{10})$ is $K^{\perp M}\cong E_{10}(2)$ (@lem:transport-order-on-the-classical-coble-stack(5)) with [@Dol07, (5.12)], as in the paragraph *The orthochronous part of the stabilizer* of the proof of @thm:coble-monodromy-on-m-classical. These are statements about the lattice $M$ and use no local system.

*3.* An isomorphism of objects is a pair of isomorphisms $g\colon S\to S'$ and $\tilde g\colon X\to X'$ with $\pi'\tilde g=g\pi$ and $\tilde g\iota=\iota'\tilde g$ (@def:coble-moduli-functor). The isometry $\tilde g_*=(\tilde g^*)^{-1}$ of $H^2(X,\ZZ)$ with $H^2(X',\ZZ)$ commutes with the involutions, so it maps $M_S$ onto $M_{S'}$. It satisfies $\tilde g_*\pi^*=\pi'^*g_*$, and $g_*K_S=K_{S'}$, so $\tilde g_*\kappa_S=\kappa_{S'}$. For an ample class $a$ of $S$ the class $g_*a$ is ample on $S'$, so $\tilde g_*\pi^*a=\pi'^*g_*a\in C_{S'}$; an isometry carries a component of $P_S$ onto a component of $P_{S'}$, so $\tilde g_*C_S=C_{S'}$.

*4.* *The canonical class.* The morphism $f$ is flat with nonsingular fibres, hence smooth, and the relative canonical sheaf is a line bundle on $\mcs$ whose first Chern class in $H^2(\mcs,\ZZ)$ restricts to $K_{\mcs_y}$ on every fibre. A class in $H^2(\mcs,\ZZ)$ defines a section of $R^2f_*\underline\ZZ$ whose values are its restrictions to the fibres; so $y\mapsto\pi^*K_{\mcs_y}$ is a section of $\bM$, and transport carries the value of a section at one end of a path to its value at the other (@def:transport-and-monodromy).

*The ample component: what is to be proved.* It is enough to prove:

($\ast$) every $y_0\in Y$ has a simply connected open neighbourhood $O$ such that, for every $y\in O$, the transport $T$ of $\bM$ along a path of $O$ from $y_0$ to $y$ carries $C_{\mcs_{y_0}}$ to $C_{\mcs_y}$.

Indeed, for $y,y'\in O$ the transport along a path of $O$ from $y$ to $y'$ is then the composite of the inverse of the transport from $y_0$ to $y$ with the transport from $y_0$ to $y'$ (@prop:transport-homotopy-invariant), so it carries $C_{\mcs_y}$ to $C_{\mcs_{y'}}$; and by the Lebesgue number lemma a path of $Y$ is a concatenation of finitely many paths, each inside one such $O$, whose transports compose (@prop:transport-homotopy-invariant(2)).

*A family over a complex manifold.* Let $g\colon\mathcal Z\to D$ be a proper holomorphic submersion of complex manifolds with fibres $Z_d$ of complex dimension $2$, let $d_0\in D$, and let $\omega_0$ be a Kähler form on $Z_{d_0}$. Then $d_0$ has a simply connected open neighbourhood $D'$ such that, for every $d\in D'$ and every Kähler form $\omega_d$ on $Z_d$, every class
$$s\,T[\omega_0]+(1-s)[\omega_d]\in H^2(Z_d,\RR),\qquad 0\leq s\leq1,$$
has positive square, where $T$ is the transport of $R^2g_*\underline\RR$ along a path of $D'$ from $d_0$ to $d$. For the proof, $Z_{d_0}$ is a compact submanifold of $\mathcal Z$, so it has an open neighbourhood $W$ with a smooth retraction $r\colon W\to Z_{d_0}$, a tubular neighbourhood. The form $\Omega\definedas r^*\omega_0$ is a closed real $2$-form on $W$ with $\Omega|_{Z_{d_0}}=\omega_0$. Let $J$ be the complex structure of $\mathcal Z$ and $V\definedas\ker(dg)$ the bundle of tangent vectors of the fibres, which $J$ preserves. The function $v\mapsto\Omega(v,Jv)$ is continuous on $V|_W$, and it is positive on the nonzero vectors of $V|_{Z_{d_0}}$ because $\omega_0$ is a Kähler form. Fix a Riemannian metric on $\mathcal Z$ and a compact neighbourhood $N$ of $d_0$. The unit vectors of $V$ over $g^{-1}(N)$ form a compact set, because $g$ is proper; those that lie over a point outside $W$, or on which $\Omega(v,Jv)\leq0$, form a closed subset of it, whose image in $D$ is compact and does not contain $d_0$. So there is a simply connected open neighbourhood $D'$ of $d_0$, a ball of a chart, with $g^{-1}(D')\subseteq W$ and $\Omega(v,Jv)>0$ for every nonzero $v\in V$ over $g^{-1}(D')$. Let $d\in D'$, put $\Omega_d\definedas\Omega|_{Z_d}$, and let $\omega_d$ be a Kähler form on $Z_d$. For $0\leq s\leq1$ the form $\theta_s\definedas s\,\Omega_d+(1-s)\,\omega_d$ is closed and satisfies $\theta_s(v,Jv)>0$ for every nonzero tangent vector $v$ of $Z_d$. So $\theta_s$ is nondegenerate, and $\theta_s\wedge\theta_s$ is a nowhere vanishing $4$-form that depends continuously on $s$. It is positive for the orientation of the complex structure at $s=0$, where it is the square of a Kähler form; so it is positive for every $s$, and $[\theta_s]^2=\int_{Z_d}\theta_s\wedge\theta_s>0$. Finally the class of $\Omega$ on $g^{-1}(D')$ defines a section of $R^2g_*\underline\RR$ over $D'$ whose value at $d$ is $[\Omega_d]$ and whose value at $d_0$ is $[\omega_0]$; so $[\Omega_d]=T[\omega_0]$ (@def:transport-and-monodromy), and $[\theta_s]=s\,T[\omega_0]+(1-s)[\omega_d]$.

*Proof of ($\ast$).* Let $y_0\in Y$ and $X_0\definedas\mcx_{y_0}$. The morphism $\mcx\to Y$ is flat and proper with fibres $\mathrm{K3}$ surfaces, so near $y_0$ it is a deformation of $X_0$. Let $g\colon\mathcal Z\to\operatorname{Def}(X_0)$ be the universal deformation of $X_0$; its base is smooth [@Huy16, Ch. 6, Cor. 2.7], so, after shrinking the base, $g$ is a proper holomorphic submersion of complex manifolds with fibres $\mathrm{K3}$ surfaces. By the universal property there are an open neighbourhood $O_1$ of $y_0$ and a holomorphic map $h\colon O_1\to\operatorname{Def}(X_0)$ with $h(y_0)=0$ such that $\mcx|_{O_1}$ is the pullback of $\mathcal Z$ along $h$. Then the fibre of $\mcx$ over $y$ is $Z_{h(y)}$, the local system $R^2(f\pi)_*\underline\RR$ on $O_1$ is the pullback of $R^2g_*\underline\RR$ along $h$, and its transport along a path $\alpha$ of $O_1$ is the transport of $R^2g_*\underline\RR$ along $h\circ\alpha$ (the argument of @lem:coble-family-base-change). Let $\omega_0$ be an $\iota_{y_0}$-invariant Kähler form on $X_0$, let $D'$ be the neighbourhood of $0$ that the preceding paragraph gives for $g$, $d_0=0$ and $\omega_0$, and let $O\subseteq h^{-1}(D')$ be a simply connected open neighbourhood of $y_0$, which exists because $Y$ is locally simply connected. Let $y\in O$, let $T$ be the transport along a path of $O$ from $y_0$ to $y$, and let $\omega_y$ be an $\iota_y$-invariant Kähler form on $\mcx_y$. By the preceding paragraph the classes $s\,T[\omega_0]+(1-s)[\omega_y]$, $0\leq s\leq1$, have positive square. The involution $\iota$ acts on the local system $R^2(f\pi)_*\underline\ZZ$ (@lem:coble-invariant-lattice-in-families(1)), so $\iota^*$ commutes with transport, and $T[\omega_0]$ is $\iota_y^*$-invariant because $[\omega_0]$ is $\iota_{y_0}^*$-invariant; and $[\omega_y]$ is $\iota_y^*$-invariant. So these classes form a segment in $P_{\mcs_y}$, and $T[\omega_0]$ lies in the component of $[\omega_y]$, which is $C_{\mcs_y}$ by 1. Since $[\omega_0]\in C_{\mcs_{y_0}}$ by 1, and the isometry $T$ carries a component of $P_{\mcs_{y_0}}$ onto a component of $P_{\mcs_y}$, one gets $T\,C_{\mcs_{y_0}}=C_{\mcs_y}$.

*The monodromy group.* The transport along a loop at $y$ is an isometry of $\bM_y$ that fixes $\kappa_{\mcs_y}$ and $C_{\mcs_y}$; this is the definition of $G_{\mcs_y}$, and the identification with $W(E_{10})$ is 2.
:::

::: {.corollary #cor:coble-monodromy-on-m-of-the-whole-stack title="On $\mcM_\Co$ the transports of the invariant lattice generate $W(E_{10})$; this is the monodromy group of the stack conditional on a chart"}

Use the notation of @lem:coble-canonical-class-and-ample-component-in-families. Let $x$ be a classical object over $\CC$, the fibre over a point $s\in B$ of the family of @lem:d2-unpolarised-family(3), and identify $M_x$ with $M=\generators{e_0,\dots,e_{10}}$ by the plane frame at $s$, as in @thm:coble-monodromy-on-m-classical; put $K=-3e_0+\tsum_ie_i$. Let $\mathcal T_x\subseteq\Orth(M_x)$ be the set of the composites
$$M_x=M_{x_0}\too M_{x_1}\too\cdots\too M_{x_n}=M_x$$
of isometries of the following two kinds, between the invariant lattices of objects $x_0,\dots,x_n$ of $\mcM_\Co$ over $\CC$: the transport, along a path of the base, of the system $\bM$ of a family of objects of $\mcM_\Co$ over an arcwise connected, locally simply connected complex space (@lem:coble-invariant-lattice-in-families(1)); and the isometry induced by an isomorphism of objects over $\CC$. The set $\mathcal T_x$ is a subgroup of $\Orth(M_x)$: the inverse of a transport is the transport along the reversed path, and the inverse of the isometry of an isomorphism is the isometry of the inverse isomorphism.

1. *Families and isomorphisms, without a stack.* $\mathcal T_x=G_x$, and the plane frame identifies it with
$$\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)\cong\Orth^+\qty(K^{\perp M})=W(E_{10}) .$$
The transports of the family over $B$ and the isomorphisms between its fibres already generate this group. In particular the monodromy group on the invariant lattice of every family of objects of $\mcM_\Co$ over an arcwise connected, locally simply connected complex space, classical or not, is contained in $W(E_{10})$. This clause uses no local system on a stack and no descent.

For the actual analytic stack $\mcM_\Co$ use the following chart property (A), supplied by the fine marked presentation.

(A) Take $X$ to be a disjoint union of small period chart neighborhoods in the fine space $N_\Co$ of @thm:coble-atlas. Their maps to $[N_\Co/\Gamma_\rho]$ give a surjective étale chart by @thm:coble-chamber-stack-presentations(1), with locally biholomorphic arrow maps. These neighborhoods can be chosen simply connected. Thus @not:paths-of-a-groupoid-quotient and @lem:g-paths-exhaust-the-fundamental-groupoid apply, and $\pi_1(\mcM_\Co,x)$ is defined.

The descent formerly called hypothesis (D) is supplied by @thm:quotient-local-system-descent(1). Indeed, with $R=X\times_{\mcM_\Co}X$, the system $\bM_p$ on $X$ and the isometries induced by isomorphisms of families form an $R$-equivariant local system: the comparison along a $2$-morphism is the isometry induced by the underlying isomorphism, and its cocycle condition is functoriality on invariant lattices. Descent gives one local system of lattices $\bM$ on $\mcM_\Co$. For $f\colon Y\to\mcM_\Co$, the pullback groupoid $R_f=Y\times_{\mcM_\Co}R$ has one system obtained by pulling back $\bM_p$ from $X$, and base naturality in @thm:quotient-local-system-descent(1) identifies the descent of that system with $f^*\bM$; that system is exactly $\bM_f$, so $f^*\bM=\bM_f$ by the canonical comparison. So, in the notation of @not:paths-of-a-groupoid-quotient, the transport of $\bM$ along $[f\alpha]$, for a path $\alpha$ of $Y$, is the transport of $\bM_f$ along $\alpha$, because both are the transport of the same system on $Y$ after pullback along $\alpha$; and the transport of $\bM$ along $[\rho]$ is the isometry induced by $\rho$, because $\rho$ is already an arrow of $R$, and the action of its image under the groupoid comparison is the $R$-action of $\bM_p$.

The chart property is analytic; it uses neither an algebraic scheme atlas over $\ZZ[1/2]$ nor identification with a period quotient.

2. *The stack.* The monodromy group of $\bM$ on $\mcM_\Co$ at $x$ is $\mathcal T_x$:
$$\operatorname{Mon}_{\mcM_\Co}(\bM)=W(E_{10}) .$$
This is the group that @thm:coble-monodromy-on-m-classical computes on the classical substack.
3. $\mcM_\Co\sm\mcH$ is an open substack contained in $\mcM^{\mathrm{cl}}_\Co$ whose complement is, in the period coordinates of @thm:coble-classical-substack-is-open-dense-and-proper(3), a locally finite union of proper closed analytic hypersurfaces. So @prop:the-generic-locus-sees-the-whole-group applies to it, and $\pi_1\qty(\mcM^{\mathrm{cl}}_\Co)\to\pi_1\qty(\mcM_\Co)$ is onto for this analytic stack.
:::

::: {.proof}

*1.* Each step of a composite carries the class $\kappa$ and the component $C$ of its source to those of its target (@lem:coble-canonical-class-and-ample-component-in-families(3)--(4)); so the composite fixes $\kappa_x$ and $C_x$, that is $\mathcal T_x\subseteq G_x$, and the plane frame identifies $G_x$ with the displayed groups (@lem:coble-canonical-class-and-ample-component-in-families(2)). For the other inclusion let $r=(g,\tilde g)\colon b\to b'$ be a point of the groupoid $R_B$, an isomorphism between the fibres over $b$ and $b'$ of the family over $B$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(1)). The base $B$ is path connected (@lem:d2-incidence-connected(3)), and the transport of the system $\bM$ of the family over $B$ along every path of $B$ is the identity in the global frame $\varepsilon_0,\dots,\varepsilon_{10}$ (@lem:coble-invariant-lattice-in-families(2)). So the composite of the transport along a path of $B$ from $s$ to $b$, the isometry of $r$, and the transport along a path of $B$ from $b'$ to $s$ is, in that frame, the matrix $m(r)$ of @lem:transport-order-on-the-classical-coble-stack, and $m(r)\in\mathcal T_x$. The reflections $s_{\delta_1},\dots,s_{\delta_9}$ are the matrices $m(r)$ of the relabelling arrows of the transpositions $(i\ i+1)$, and $s_{\delta_c}$ is, up to a relabelling, the matrix $m(r)$ of the arrow that the quadratic Cremona transformation of three nodes defines at a general point of $B$ (@lem:cremona-second-plane-model-general, @lem:coble-image-on-m-is-the-weyl-group(2)); the ten reflections generate $W(E_{10})$ (@lem:coble-image-on-m-is-the-weyl-group(1)--(2)). This is the paragraph *Lower bound* of the proof of @thm:coble-monodromy-on-m-classical, which computes with the matrices of isomorphisms of surfaces. Hence $W(E_{10})\subseteq\mathcal T_x$. The statement on the families is @lem:coble-canonical-class-and-ample-component-in-families(4).

*2.* By (A) the chart $p$ is an epimorphism, so there are a point $a\in X$ and an identification of $x$ with $p(a)$, and by @lem:g-paths-exhaust-the-fundamental-groupoid(1) every element of $\pi_1(\mcM_\Co,x)$ is a product of that identification, of classes $[p\alpha]$ of paths $\alpha$ of $X$, of classes $[\rho]$ of identifications of objects over $\CC$, and of the inverse of that identification. A path of $X$ lies in one path component of $X$, which is an arcwise connected, locally simply connected complex space. By @thm:quotient-local-system-descent(1), the transport of $\bM$ along the loop is a composite of transports of the system $\bM_p$ of the family $p$ along paths and of isometries induced by isomorphisms of objects: it is an element of $\mathcal T_x$. Conversely, let $P\colon B\to\mcM_\Co$ be the family over $B$ and $r\colon b\to b'$ a point of $R_B$. Naturality of the descended system makes the composite displayed in the proof of 1 the transport of $\bM$ along the loop $[Pc_b]\,[r]\,[Pc_{b'}]^{-1}$ of $\mcM_\Co$ at $x$, for paths $c_b$, $c_{b'}$ of $B$ from $s$ to $b$ and to $b'$. So the monodromy group contains every $m(r)$, and with 1 it is $\mathcal T_x=W(E_{10})$.

*3.* The inclusion is @thm:coble-classical-substack-is-open-dense-and-proper(1) and the description of the complement is (3) there; a loop of $\mcM_\Co$ that is moved into $\mcM_\Co\sm\mcH$ lies in $\mcM^{\mathrm{cl}}_\Co$.
:::

::: {.lemma #lem:coble-fppf-cover-data title="Quasi-coherent descent of the cover algebra, and the canonical-summand obstruction"}
Let $Y$ be a scheme of finite presentation over $S_0$, let $u\colon Y'\to Y$ be an fppf cover, and let $\xi'=(S'\xrightarrow{f'}Y',\ \pi'\colon X'\to S',\ \iota')$ be an object of @def:coble-moduli-functor-z over $Y'$ equipped with a descent datum for $u$. Let $f\colon S\to Y$ be the flat, proper, finitely presented algebraic space descended from $S'\to Y'$ by Stacks Lemma 99.13.3 [@stacks-0D1G], and write $a\colon S'\to S$ for the resulting fppf cover. Then:

1. $\pi'_*\OO_{X'}$ and $\iota'$ descend effectively and fully faithfully to a quasi-coherent $\OO_S$-algebra $\mcB$ with an algebra involution $\tau$. Moreover $\mcB=\OO_S\oplus N$ with $N=\im(1-\tau)$ invertible, $\tau$ acts by $+1$ on $\OO_S$ and by $-1$ on $N$, and multiplication restricts to $m\colon N^{\otimes2}\to\OO_S$. Thus $\pi\colon X=\Spec_{\OO_S}\mcB\to S$ is finite locally free of rank $2$, and its base change by $a$, with $\tau$ and $m$, is the original cover with its deck involution and branch multiplication.
2. The base change of $m$ is the original branch section, so every geometric fibre of $X\to S\to Y$ has the same Coble branch curve and $\mathrm{K3}$ double cover as the corresponding fibre of $\xi'$. If $S\to Y$ is projective, then $X\to Y$ is projective.
3. If there is an isomorphism of quasi-coherent descent data between $N$, with the descent datum induced by $\tau$, and $\omega_{S/Y}$, with its canonical descent datum, then $m$ becomes a global section $s$ of $\omega_{S/Y}^{-2}$ and the triple $(S/Y,\pi,\tau)$ returns to @def:coble-moduli-functor-z with the required comparison. The original cover-groupoid cocycle does not by itself supply this identification: @prop:coble-fppf-original-cover-descent-fails gives a counterexample.
:::

::: {.proof}

*1. Descent of the algebra.* The cover $a$ is an fpqc covering of algebraic spaces [@stacks-0DFQ]. The original cover-groupoid descent datum gives a quasi-coherent descent datum on $\mcA'=\pi'_*\OO_{X'}$, and its multiplication, unit and deck involution are morphisms compatible with that datum. Stacks Proposition 74.4.1 is effective and fully faithful for quasi-coherent sheaves on algebraic spaces [@stacks-04W8], so these maps descend to $\mcB$, $\mu$, $\eta$ and $\tau$. The algebra identities, the involution identity and $\tau^2=\id$ hold after the faithfully flat base change $a$, hence hold on $S$.

*2. The intrinsic eigen-decomposition and relative spectrum.* Since $2$ is invertible, the projectors $(1\pm\tau)/2$ give $\mcB=\mcB^+\oplus N$ with $N=\im(1-\tau)$. Base change identifies $\mcB^+$ with $\OO_{S'}$ and $N$ with $\omega_{S'/Y'}$, so $N$ is invertible and the unit map $\OO_S\to\mcB^+$ is an isomorphism. Multiplication maps $N\tensor N$ to $\mcB^+=\OO_S$ because a product of two anti-invariants is invariant. Relative $\Spec$ is compatible with arbitrary base change [@stacks-081V]. Thus $\pi\colon X=\Spec_{\OO_S}\mcB\to S$ has base change $X'\to S'$, with its original structure morphism and deck involution; it is finite locally free because this property is fpqc-local [@stacks-042C], and its rank is $2$ by that base change. Compatibility of descent for the multiplication identifies $a^*m$ with the original branch multiplication.

*3. Fibres and the extra canonical-summand input.* Formation of the zero scheme of $m$ commutes with base change, and every geometric point of $Y$ lifts through $u$ after a field extension, proving the fibre assertion. If $S\to Y$ is projective, then $X\to Y$ is projective because $X\to S$ is finite. Finally, base change of differentials gives the canonical identification $a^*\omega_{S/Y}\cong\omega_{S'/Y'}$ [@stacks-05ZC]. With the additional isomorphism of descent data in clause 3, $\mcB$ becomes $\OO_S\oplus\omega_{S/Y}$ as a descended sheaf and $m$ becomes a section of $\omega_{S/Y}^{-2}$, so the original object conditions and comparison follow from steps 1--2. That additional premise is not the canonical base-change identification alone: a cover-groupoid isomorphism preserves the intrinsic anti-invariant eigensheaf, but it need not identify that sheaf through the canonical identification of relative differentials. The next proposition shows that the distinction is effective.
:::

::: {.proposition #prop:coble-fppf-original-cover-descent-fails title="An original projective descent datum whose cover returns with a twisted anti-invariant line"}
There are a scheme $Y$ of finite presentation over $S_0$, a finite étale cover $Y'\to Y$, an object $\xi'$ of @def:coble-moduli-functor-z over $Y'$ with a descent datum, and a descent-compatible relatively ample line bundle on its surface such that the surface and line descend effectively and projectively, but no object of @def:coble-moduli-functor-z over $Y$ realizes the cover descent datum. Quasi-coherent descent instead returns a finite projective cover whose anti-invariant line is $\omega_{S/Y}\tensor q^*L$ for a nontrivial two-torsion line bundle $L$ on $Y$, with every geometric fibre the required K3 cover.
:::

::: {.proof}
Start with an admissible classical Coble surface $\Sigma_\CC$ over $\CC$, obtained by blowing up the ten distinct nodes of an irreducible rational plane sextic, and its branch section $\sigma_\CC$ (@lem:d2-unpolarised-family(1)--(2)). The site in @def:coble-moduli-functor-z requires bases of finite presentation over $S_0$, so a field finitely generated over $\QQ$ is not a sufficient base. We construct the example over a finitely generated $\ZZ[1/2]$-subalgebra $R\subset\CC$ instead.

Choose such an $R$ containing coordinates of the ten points, enlarging it and inverting finitely many nonzero elements so that they are disjoint sections of $\PP^2_R$. Let $\Sigma$ be their blowup. It is projective and smooth over $R$ ([@stacks-0FUT]); its formation commutes with arbitrary base change here, since near each section the blowup has the two affine charts of the coordinate ideal $(u,v)$, with equations $v=ut$ and $u=vt'$. Hence each geometric fibre is a blowup of the plane at ten distinct points and is rational. By [@stacks-01ZM], applied to the directed system of finitely generated subalgebras of $\CC$, the section $\sigma_\CC$ of $\omega_{\Sigma_\CC/\CC}^{-2}$ descends to a section $\sigma$ of $\omega_{\Sigma/R}^{-2}$ after enlarging $R$: the total space of this line bundle and the section morphism are of finite presentation, and the section identity descends by part (3). Formation of the relative canonical line commutes with base change because $\Sigma/R$ is smooth. Write $C=V(\sigma)$. Its complex fibre is a nonempty smooth connected curve; after further enlargement of $R$, $C\to\Spec R$ is smooth, surjective and of relative dimension one by [@stacks-081C] and [@stacks-0EY2], applied to the finitely presented zero scheme. It is proper as a closed subscheme of $\Sigma$.

By upper semicontinuity ([@stacks-0BDN]), applied to the proper flat finite-presentation morphisms $\Sigma/R$ and $C/R$ and the line bundles $\omega^{-1},\omega^{-2},\OO_C$, we may localize $R$ further at a nonzero element so that each geometric fibre has $h^0(-K)=0$, $h^0(-2K)\leq1$ and $h^0(\OO_C)\leq1$. The complex fibre has the requisite dimensions, so these open loci contain the generic point of the domain $R$. Since the zero locus in every surface fibre has dimension one, the section there is nonzero, giving $h^0(-2K)=1$; and since the branch fibre is nonempty and smooth, $h^0(\OO_C)=1$ implies geometric connectedness. Thus all geometric fibres of $\Sigma/R$ satisfy precisely the original Coble and branch conditions, not merely the generic fibre. Choose a relatively ample line bundle $H$ on this projective family. The cyclic cover on each geometric fibre is the prescribed double cover; it is a K3 surface, since the branch is smooth and $2$ is invertible, the canonical formula gives trivial canonical bundle, and $H^1(\OO_\Sigma) = H^1(\omega_\Sigma)=0$ on the rational surface.

Let $E/R$ be the elliptic curve defined by the smooth projective Weierstrass equation $y^2=x(x-1)(x+1)$ (its discriminant is a power of $2$ up to sign), let $O$ be its origin and let $T=(0,0)$. Both are disjoint sections and Cartier divisors. Put $L=\OO_E(T-O)$. The relative rational function $x$ has divisor $2T-2O$: near $T$, $x=y^2/(x^2-1)$ and the denominator is a unit, and near $O$, in the coordinates $u=x/y$, $v=1/y$, one has $v(1+uv)=u^3$ and $x=(1+uv)/u^2$. Away from $T,O$ it is a unit. Thus there is a trivialization $\lambda\colon L^{\otimes2}\cong\OO_E$. After base change to $\CC$, $L$ is nontrivial: a function with divisor $T-O$ would give an isomorphism from the genus-one curve $E_\CC$ to $\PP^1$. Since $R$ is of finite type over the noetherian ring $\ZZ[1/2]$, it is of finite presentation, and $E$, and any finite étale cover of $E$, are of finite presentation over $S_0$.

Let $q\colon S=\Sigma\times_RE\to E$, put $\omega=\omega_{S/E}$, and define
$$N=\omega\tensor q^*L,\qquad \mcB=\OO_S\oplus N,$$
with multiplication on $N^{\otimes2}$ given by
$$N^{\otimes2}\cong\omega^{\otimes2}\tensor q^*L^{\otimes2}
\xrightarrow{q^*\lambda}\omega^{\otimes2}\xrightarrow{\sigma}\OO_S.$$
Its deck involution $\tau$ acts by $+1$ on $\OO_S$ and by $-1$ on $N$. This is a finite locally free rank-two algebra whose branch zero scheme is still $V(\sigma)$. On each geometric fibre, $q^*L$ is trivial, so the fibre is the original K3 double cover. Since $S\to E$ is projective and $X=\Spec_{\OO_S}\mcB\to S$ is finite, $X\to E$ is projective.

Let $t\colon E'\to E$ be the torsor of normalized square roots of $(L,\lambda)$. Locally two normalized square roots differ by $\pm1$, so $t$ is a finite étale $\mu_2$-torsor and hence an fppf cover. The canonical normalized frame on $E'$ trivializes $t^*L$ compatibly with $\lambda$ and gives an algebra isomorphism
$$t^*\mcB\cong\OO_{S_{E'}}\oplus\omega_{S_{E'}/E'},$$
with multiplication $\sigma$ and the original deck involution. The right side, with the constant surface $S_{E'}$, is therefore an original object $\xi'$ over $E'$.

On $E''=E'\times_EE'$, the two normalized frames differ by the $\mu_2$-action. The induced comparison of original objects is the identity on the surface and unit summand and is that sign on the anti-invariant summand: it is the identity on the diagonal component and the deck involution on the nontrivial torsor component. Thus it is a morphism of @def:coble-moduli-functor-z and satisfies the cocycle condition. The surface cocycle is the identity, and the pullback of $H$ to $S_{E'}$ is relatively ample with its ordinary compatible constant descent datum. Those constant surface and line data descend to $S/E$ and the corresponding relatively ample line. Quasi-coherent descent of the cover datum returns $\mcB$ and $\tau$, because their base change and comparison are precisely the ones just constructed.

It remains to rule out return to the original groupoid. Such a return would require $N\cong\omega$, because the deck projector recovers the anti-invariant summand intrinsically; equivalently $q^*L\cong\OO_S$. For the base-changed smooth projective family with geometrically connected fibres, $q_*\OO_S=\OO_E$ by [@stacks-0E0L], so the projection formula would give
$$L\cong q_*q^*L\cong q_*\OO_S\cong\OO_E,$$
a contradiction after base change to $\CC$. A different original object over $E$ cannot avoid this obstruction: algebraic-space descent identifies its surface with $S$ compatibly with the surface cocycle, and fully faithful quasi-coherent descent [@stacks-04W8] then identifies its descended cover algebra and involution with $(\mcB,\tau)$. Thus no original object over $E$ realizes the datum, although the surface, a relatively ample line, the branch zero scheme and all geometric-fibre conditions descend.
:::

::: {.lemma #lem:coble-fppf-invariant-polarization title="Projectivity from a descent-invariant relatively ample line bundle, with the separate canonical-cover input"}
Let $Y$ be a scheme of finite presentation over $S_0=\Spec\ZZ[1/2]$, let $u\colon Y'\to Y$ be an fppf cover, and let $\xi'=(S'\xrightarrow{f'}Y',\ \pi'\colon X'\to S',\ \iota')$ be an object of @def:coble-moduli-functor-z over $Y'$ equipped with a descent datum for $u$. Suppose given an invertible sheaf $L'$ on $S'$, relatively ample for $S'/Y'$, together with a line-bundle descent datum $\beta\colon p_1^*L'\iso p_2^*L'$ over $Y''=Y'\times_YY'$ satisfying the cocycle condition and compatible with the descent datum of $\xi'$. Then:

1. the descended morphism $f\colon S\to Y$ is projective, and $L'$ descends to an $f$-relatively ample invertible sheaf $L$ on $S$;
2. @lem:coble-fppf-cover-data(1)--(2) supplies the descended rank-two cover algebra, involution and multiplication section, with all required geometric fibres;
3. if, in addition, the anti-invariant line $N$ and the relative canonical sheaf $\omega_{S/Y}$ are identified as descent data as in @lem:coble-fppf-cover-data(3), then the cover is the original relative $(-K)$-double cover, its deck involution recovers $\iota'$, and its section of $\omega_{S/Y}^{-2}$ recovers the original branch section. Without this additional identification, projectivity of the descended surface does not imply effective descent in the original groupoid (@prop:coble-fppf-original-cover-descent-fails).
:::

::: {.proof}

*1. Algebraic-space descent and its exact hypotheses.* Stacks Lemma 99.13.3 states that the category of flat, proper, finitely presented algebraic spaces is a stack in groupoids over $\mathit{Sch}_{fppf}$ [@stacks-0D1G]. Its objects are morphisms $S\to Y$ of algebraic spaces which are flat, proper and of finite presentation; a scheme is an algebraic space; and $S'\to Y'$ has all three properties by @def:coble-moduli-functor-z. Thus the object part of the stack axiom gives an algebraic space $S\to Y$, flat, proper and of finite presentation, with $S_{Y'}\iso S'$ and with the descended isomorphism cocycle. Alternatively Stacks Lemma 80.11.3(2) states directly that a finite-type fppf descent datum for algebraic spaces is effective [@stacks-0ADV]; its finite-type hypothesis holds because finite presentation implies finite type, and its part (2), unlike part (1), imposes no countability condition on the cover. Neither statement asserts that $S$ is a scheme or that $S\to Y$ is projective.

*2. Descent of the line bundle.* After the algebraic-space base change, $S'=S\times_Y Y'\to S$ is fppf; it is therefore an fpqc covering of algebraic spaces [@stacks-0DFQ]. Stacks Proposition 74.4.1 states that every descent datum for quasi-coherent sheaves relative to an fpqc covering of algebraic spaces is effective and that the descent functor is fully faithful [@stacks-04W8]. The sheaf $L'$ and the cocycle $\beta$ are a descent datum, so they descend to a quasi-coherent sheaf $L$ on $S$, uniquely up to unique isomorphism. Invertibility is fpqc-local, so $L$ is invertible. This corrects the former citation of the scheme-only Proposition 35.5.2 at a point where $S$ had not yet been shown to be a scheme.

*3. Ampleness is fpqc-local, and it makes $S$ a scheme.* Stacks Lemma 74.13.1 states, for a morphism $X\to Y$ of algebraic spaces, an invertible sheaf $\mathcal L$ on $X$, and an fpqc covering $\{Y_i\to Y\}$, that $\mathcal L$ is ample on $X/Y$ if and only if every pullback is ample on $X_i/Y_i$ [@stacks-0D3C]. Here the cover is the one-member cover $u$, and the pullback of $L$ is $L'$, which is relatively ample by hypothesis. Hence $L$ is ample on $S/Y$. Stacks Lemma 71.14.6 records the equivalent characterizations of relative ampleness: in particular, if $L$ is ample on $S/Y$, then for every scheme $Z$ and morphism $Z\to Y$, the base change $S_Z$ is a scheme and $L_Z$ is ample on $S_Z/Z$ [@stacks-0D36]. Taking $Z=Y$ and the identity morphism shows that $S$ is a scheme and that $L$ is ample on $S$.

*4. From relatively ample to projective.* The descended $f\colon S\to Y$ remains proper and of finite presentation, hence is of finite type. Stacks Definition 29.41.1 says a morphism of schemes is quasi-projective if it is of finite type and carries a relatively ample invertible sheaf [@stacks-01VW]. Thus $f$ is quasi-projective. The base $Y$ is quasi-compact and quasi-separated because it is of finite presentation over the affine scheme $S_0$. Stacks Lemma 29.44.13 states over a quasi-compact and quasi-separated base that a morphism is projective if and only if it is quasi-projective and proper [@stacks-0BCL]. Therefore $f\colon S\to Y$ is projective. This proves clause 1.

*5. The cover.* @lem:coble-fppf-cover-data(1)--(2) applies without $L'$ or projectivity and gives the rank-two algebra, involution, multiplication section and geometric-fibre conclusions of clause 2. Under the additional identification of $N$ with $\omega_{S/Y}$ as descent data, clause 3 of that lemma identifies the multiplication with a section of $\omega_{S/Y}^{-2}$ and gives the original cover and comparison. Projectivity by itself supplies no such identification; the counterexample of @prop:coble-fppf-original-cover-descent-fails has the relatively ample line assumed here.
:::

::: {.proposition #prop:anti-bicanonical-is-not-a-polarization title="The anti-bicanonical line bundle is not a polarization"}
Let $S$ be a Coble surface in the class of @def:coble-moduli-functor-z, with anti-bicanonical curve $C\in|-2K_S|$. Then:
$$(-K_S)^2=K_S^2=-1<0,\qquad (-2K_S)^2=C^2=-4<0.$$
Consequently neither the anticanonical nor the anti-bicanonical invertible sheaf, nor any nonzero integral tensor power $\OO_S(-mK_S)$, is ample.
:::

::: {.proof}
By @thm:coble-smooth-antibicanonical-is-a-plane-blowup(1), $K_S^2=-1$ and $C^2=-4$; by definition $C\equiv-2K_S$. If $\OO_S(-mK_S)$ were ample for $m\neq0$, the Nakai--Moishezon criterion on the smooth projective surface $S$ would give $(-mK_S)^2=m^2K_S^2=-m^2>0$, a contradiction. For $m=0$ the sheaf is $\OO_S$, which is not ample because $S$ is a positive-dimensional proper scheme; the two displayed cases are $m=2$ and $m=1$. Thus the anti-bicanonical data do not by themselves supply the relatively ample sheaf required in @lem:coble-fppf-invariant-polarization.
:::

::: {.question #qst:coble-projective-return title="Projectivity of the descended surface family, independent of the cover-descent obstruction"}
Let $Y$ be a scheme of finite presentation over $\ZZ[1/2]$, let $Y'\to Y$ be an fppf cover, and let $\xi'=(S'\xrightarrow{f'}Y',\pi',\iota')$ be an object of the **original flat projective Coble-cover functor** @def:coble-moduli-functor-z over $Y'$, equipped with a descent datum for $Y'\to Y$. Let $S\to Y$ be the descended flat, proper, finite-presentation algebraic space supplied by Stacks Lemma 99.13.3 [@stacks-0D1G], with its descended structure morphism and descent cocycle.

The exact hypotheses are these: $Y,Y'$ and the fppf morphism are arbitrary within @def:coble-moduli-functor-z; the object $\xi'$ is flat projective over $Y'$ with every geometric fibre a Coble surface whose $|-2K|$ is one connected smooth curve; and the descent datum is in the original groupoid, including $\pi'$ and $\iota'$. The statement concerns only the underlying surface:

> The descended proper flat algebraic space $S$ is a scheme, and $S\to Y$ is **projective over $Y$**.

No invariant polarization is added to the object, and no choice of ample line bundle is part of the descent datum. Projectivity of the descended surface family is **not proved on the page**. No theorem read in the sources implies it for an arbitrary fppf descent datum. The source-checked routes stop at the same place: Stacks Lemma 99.13.3 and Lemma 80.11.3(2) return only an algebraic space [@stacks-0D1G; @stacks-0ADV]; Stacks Lemma 74.13.1 and Lemma 71.14.6 require a relatively ample invertible sheaf and then prove the scheme/projective conclusions [@stacks-0D3C; @stacks-0D36]; and Stacks 110.67.1 and 110.68.1 show that projectivity is not local on the base and projective-scheme descent data need not be effective in schemes [@stacks-08J0; @stacks-08KE]. The relative-dimension-two scheme criteria read are statements over a field, not a projectivity theorem for a proper flat family over an arbitrary $Y$. In particular the statement is not implied by algebraic-space effectivity [@stacks-0D1G; @stacks-0ADV], and the anti-bicanonical sheaf cannot supply it: $(-K_S)^2=-1$ and $(-2K_S)^2=-4$ (@prop:anti-bicanonical-is-not-a-polarization). @lem:coble-fppf-invariant-polarization proves the surface part when a descent-compatible relatively ample line bundle is separately supplied. @prop:coble-fppf-original-cover-descent-fails shows that this descent of the surface does not solve the independent canonical-cover obstruction.
:::

::: {.remark #rmk:fppf-refinement-does-not-supply-the-return title="Why finite-locally-free refinement and Lemma 39.25.3 do not close the gap"}
One may refine an fppf cover by Zariski covers and finite locally free morphisms: Stacks Lemma 37.48.2 produces $Y=\bigcup U_j$, surjective finite locally free $W_j\to U_j$, open covers $W_j=\bigcup_kW_{j,k}$, and surjective finite locally free $T_{j,k}\to W_{j,k}$ whose induced cover of $Y$ refines $Y'\to Y$ [@stacks-05WN]. This does not produce one surjective finite locally free morphism $Y'\to Y$. Stacks Lemma 39.25.3, on the other hand, requires a surjective finite locally free $X\to Y$ and a scheme $V$ over $X$ such that $V\to X$ is projective, quasi-projective, or carries one of the listed ample sheaves; it then makes the descent datum effective as a scheme [@stacks-0CCJ]. Its conclusion contains no relative ample sheaf or relative projective embedding. Applied on the first finite-locally-free level in the refinement, it returns an intermediate family whose projectivity is precisely what has not been proved; the second level therefore does not satisfy its projective or ample hypothesis. Identifying the intermediate family as projective is the same projectivity assertion as @qst:coble-projective-return, not a consequence of the refinement.
:::

::: {.lemma #lem:coble-moduli-functor-fppf title="The fppf sheaf, surface effectivity, and failure of original cover descent"}

Let $\mathcal K^{\mathrm{pre}}$ be the original projective-scheme functor of @def:coble-moduli-functor-z over $S_0$.

1. For two objects over an $S_0$-scheme $Y$, $\operatorname{Isom}$ is a sheaf for fppf: morphisms and the compatibility equations descend by comparing their restrictions on the fppf cover and its two projections.
2. Underlying-surface effectivity holds in the larger category of flat, proper, finitely presented **algebraic spaces**, by Stacks Lemma 99.13.3 [@stacks-0D1G] and the finite-type case of Stacks Lemma 80.11.3(2) [@stacks-0ADV]. @lem:coble-fppf-cover-data then descends the cover to a finite locally free rank-two algebra with an involution and a multiplication section, but its anti-invariant line need not be canonical. @prop:coble-fppf-original-cover-descent-fails refutes effective object descent in the original projective-scheme groupoid, even when the surface and a compatible relatively ample line descend. Thus $\mathcal K^{\mathrm{pre}}$ is not an fppf stack. Whether the descended surface family is a scheme projective over its base remains open independently (@qst:coble-projective-return).
3. The anti-bicanonical sheaf cannot supply a polarization: @prop:anti-bicanonical-is-not-a-polarization proves that its fibre self-intersection is negative. Nor do base-change stability, geometric-fibre projectivity, or the analytic fine-moduli theorem imply that the descended surface family is a scheme projective over its base; the counterexamples of Stacks 08J0 and 08KE show why the first two shortcuts fail.
:::

::: {.proof}

1. Sections of the underlying scheme-morphism sheaves have the usual equalizer description, and compatibility with the covers and involutions is preserved by pullback. This proves the morphism-sheaf assertion without any projectivity descent.

2. The exact hypotheses of both algebraic-space statements are checked in @lem:coble-fppf-invariant-polarization(1): the original $S'\to Y'$ is flat, proper and finitely presented, hence finite type, and the cover is a single fppf morphism. Their conclusion is an algebraic space. @lem:coble-fppf-cover-data applies quasi-coherent descent to the cover algebra and proves only the rank-two, involution, multiplication and geometric-fibre conclusions it states. @prop:coble-fppf-original-cover-descent-fails constructs the original descent datum for which no original object returns. The surface in that example is projective and has a descended relatively ample line, so neither @qst:coble-projective-return nor @lem:coble-fppf-invariant-polarization can repair the cover obstruction. Return to the original groupoid requires the additional descent-compatible identification of the anti-invariant line with $\omega_{S/Y}$ stated in @lem:coble-fppf-cover-data(3).

3. The old proof asserted effectivity from SGA 1, Exposé VIII and then checked only fibre properties. That omits whether the descended surface family is a scheme projective over its base. Stacks Lemma 110.67.1 gives a proper morphism which is Zariski-locally projective but not projective [@stacks-08J0, Lemma 110.67.1], and Stacks Lemma 110.68.1 gives an étale cover with a descent datum of projective schemes which is not effective in the category of schemes [@stacks-08KE, Lemma 110.68.1], although its comment records effectiveness as algebraic spaces. Thus neither base-change stability nor projectivity of the geometric fibres proves this projectivity. Nor does the analytic fine-moduli theorem: it proves a smooth analytic presentation, not an algebraic scheme atlas. The site-theoretic refinement and the finite-locally-free descent theorem likewise stop short, as @rmk:fppf-refinement-does-not-supply-the-return records.
:::

::: {.proposition #prop:coble-cover-fppf-stackification title="The intrinsic cover-retaining stackification and its universal families"}

Let $\mathcal K^{\mathrm{pre}}$ be the groupoid of @def:coble-moduli-functor-z on the fppf site of schemes of finite presentation over $S_0=\Spec\ZZ[1/2]$. The notation $\mathcal C^{\mathrm{pre}}=\mathcal K^{\mathrm{pre}}$ and $\mathcal C^\#$ in the following mixed-characteristic descent statements is retained for this cover prestack and its stackification. Neither denotes the surface stack $\mathcal C$ of @def:coble-surface-family. Its fppf stackification has the following concrete description, with no rigidification of the deck involution.

Over $Y$ an object is a triple $(S\xrightarrow fY, X\xrightarrow\pi S,\tau)$ of algebraic spaces, with $f$ flat, proper and of finite presentation, $\pi$ finite locally free of rank two, and $\tau$ an involution over $S$, for which there is an fppf covering $\{Y_i\to Y\}$ in the given site such that each pulled-back triple is isomorphic to an object of $\mathcal C^{\mathrm{pre}}(Y_i)$. Morphisms are exactly the Cartesian morphisms of these diagrams commuting with the involutions, as for the original groupoid. Equivalently, one can specify the rank-two algebra $\mathcal B=\OO_S\oplus N$ with its deck eigenspace decomposition and multiplication $N^{\otimes2}\to\OO_S$, requiring the *local presentations of the whole triple*, not merely the geometric fibre condition. Denote this fibred groupoid by $\mathcal C^{\#}$.

Then $\mathcal C^{\#}$ is an fppf stack, the inclusion $\mathcal C^{\mathrm{pre}}\to\mathcal C^{\#}$ is fully faithful and exhibits the latter as its stackification, and it carries universal surface and cover families, with the universal deck involution. These families are representable by algebraic spaces after base change by a scheme of the given site. The assertion is about effective descent and the universal objects on the stackification; it does not assert that the stackification has an algebraic atlas, that all its surfaces are projective schemes over their entire bases, or that its period quotient has been identified.

:::

::: {.proof}

*The ambient stack.* Consider first all triples with $f$ flat proper of finite presentation, $\pi$ finite locally free of rank two and $\tau^2=1$, without the local-presentation condition. For an fppf descent datum, [@stacks-0D1G] descends the underlying surface $S$, with its comparison isomorphisms. The pulled-back surface covers form an fppf cover of the descended algebraic space. Their rank-two algebras and all structure morphisms (unit, multiplication, involution) descend by [@stacks-04W8]. Algebra identities and the involution identity hold after pullback and thus hold on the descended algebra, by full faithfulness. Local freeness and rank two descend faithfully flat locally. Relative spectrum gives $X\to S$, finite locally free of rank two, with the comparison isomorphisms and involution. Morphisms descend by the same full faithfulness, together with descent of the surface isomorphisms. Hence the ambient fibred groupoid is a stack.

*The specified local substack.* The condition defining $\mathcal C^{\#}$ is invariant under isomorphism, stable under arbitrary base change in the site, and local on the base for the fppf topology: if it holds after a covering, compose that covering with the covers exhibiting the local presentations. Therefore the full subcategory of the ambient stack cut out by this condition is itself a stack. Every object is locally an original cover triple, so it retains the actual cyclic cover, its branch and deck morphism; effective descent has not replaced it by a family of underlying surfaces.

*The universal property.* The original groupoid embeds fully faithfully because the two categories use the same morphisms of triples, including the deck automorphisms. Its morphism presheaves are already sheaves by @lem:coble-moduli-functor-fppf(1). Thus the inclusion identifies them with their sheafifications. Every object of $\mathcal C^{\#}$ is locally in its essential image by construction. These are exactly the two characterizing conditions of [@stacks-02ZN], so $\mathcal C^{\#}$ is the fppf stackification of the original groupoid. In particular it is determined by the original local objects and morphisms, not by a new choice of global anti-invariant trivialization.

*The universal families.* Define the surface over $\mathcal C^{\#}$ by the fibred category whose objects over $Y$ are pairs $(\xi,s)$ with $\xi=(S,X,\tau)$ an object over $Y$ and $s:Y\to S$ a section of $f$. A morphism is an original morphism of $\xi$ carrying the indicated section to the pulled-back section. The analogous category using a section of $X\to Y$ is the universal cover, and composition with $\pi$ gives its map to the universal surface. Applying $\tau$ to the chosen section defines the universal deck involution. For a morphism $Y\to\mathcal C^{\#}$ represented by a triple $\xi$, the base changes of these universal objects are respectively $S$ and $X$ over $Y$: over $Z\to Y$, the objects with the specified identification to the pullback of $\xi$ are exactly the sections of $S_Z$ and $X_Z$, with no residual morphisms over that fixed identification. This proves representability of these families by algebraic spaces on the given site, and the base change property proves their universality. They descend the actual original local universal triples; the deck inertia is retained.

:::

In particular the twisted algebra of @prop:coble-fppf-original-cover-descent-fails is an object: its normalized-frame torsor gives precisely such a local presentation.


::: {.proposition #prop:coble-cover-stackification-algebraic title="Algebraicity of the cover-retaining stackification"}

The stackification $\mathcal C^{\#}$ of @prop:coble-cover-fppf-stackification is the restriction to schemes of finite presentation over $S_0=\Spec\ZZ[1/2]$ of an algebraic stack over $S_0$. More precisely, extend the same original-object and local-presentation definitions to the big fppf site of all $S_0$-schemes. The resulting stack has a smooth surjective presentation by an algebraic stack of relatively polarized surfaces together with a branch section, where the choice of polarization and the identification of the anti-invariant line with the canonical line are auxiliary atlas data, not structure on the target. No geometric surface, cover, or deck automorphism is discarded.

:::

::: {.proof}

*The big-site extension.* The ambient descent argument and the characterization by locally original presentations of @prop:coble-cover-fppf-stackification work unchanged on the big site: all morphisms of families and covers have the finite presentation, flatness and properness hypotheses there, independently of the finiteness of the base over $S_0$. Over a base of finite presentation over $S_0$, an fppf covering on the big site can be refined by affine opens of its sources over affine opens of the base. These sources are locally of finite presentation over the noetherian base, and the chosen affine opens are of finite type and hence finite presentation over $S_0$. Thus this extension restricts to the same $\mathcal C^{\#}$ on the original site.

*The parameter stack with auxiliary data.* Let $\mathcal U$ have objects $(f:S\to Y,H,s)$ with $f$ smooth proper of relative dimension two, with geometrically connected rational fibres, $H$ a relatively ample invertible sheaf, and $s:\omega_{S/Y}^{\otimes2}\to\OO_S$ a section whose zero scheme restricts to the unique smooth connected nonempty member of $|-2K|$ on each geometric fibre; require $h^0(-K)=0$. The surface is a scheme, since it carries a relatively ample line bundle over the base. Morphisms carry $H$ by an invertible-sheaf isomorphism and carry $s$ by the canonical pullback of relative differentials. This auxiliary stack does *not* assert that every object of the target admits these extra choices globally.

First the stack of flat proper finitely presented polarized schemes is algebraic by [@stacks-0D4X]. Over it take the smooth geometrically connected surface locus: smoothness and fibre dimension are open conditions here (the non-smooth locus and the union of the other relative dimensions have closed image by properness, after restriction to the smooth locus); geometrical connectedness is open and closed for smooth proper families. On a scheme chart of this locus, both $\omega^{\otimes2}$ and $\OO_S$ are finitely presented modules, the latter is flat over the base and has proper support. Consequently the relative functor of homomorphisms $\omega^{\otimes2}\to\OO_S$ is affine of finite presentation over that chart, by [@stacks-08K6]. It represents precisely the choice of $s$, even over a nonreduced base. The functors and the canonical lines commute with base change, so these relative affine spaces define a representable algebraic morphism to the polarized stack.

On a geometric fibre $F$, the conditions $h^1(F,\OO_F)=0$ and $h^0(F,2K_F)=0$ are equivalent to rationality by Zariski's Castelnuovo criterion in arbitrary characteristic [@Zar58, pp. 303–315]. Indeed a nonzero section of $K_F$ would square to a nonzero section of $2K_F$; Serre duality gives $h^2(F,\OO_F)=0$ and hence $p_a(F)=0$. Conversely a smooth projective rational surface has the two vanishings. By upper semicontinuity ([@stacks-0D1X]), these conditions, as well as $h^0(F,-K_F)=0$ and $h^0(F,-2K_F)\leq1$, are open on the charts: all the sheaves involved are invertible or the structure sheaf on a flat proper finitely presented family.

On the affine section space let $D=V(s)\subset S$ denote the universal zero scheme. On $D$ the relative differential of a local defining function for $s$ defines a section of the restriction of $\Omega^1_{S/Y}\otimes\omega_{S/Y}^{-2}$, independent of the local trivialization. Its zero locus is closed in $D$ and has closed image in the base by properness. Remove that image. At every remaining point of $D$, the relative differential is nonzero on the geometric fibre; [@stacks-057C] shows that $D$ is locally an effective Cartier divisor smooth of relative dimension one. Conversely any admissible smooth branch curve has nonzero relative differential everywhere (the ambient fibre is a smooth surface). The resulting smooth proper morphism $D\to Y$ has open image, on which the fibres are nonempty. On that open impose $h^0(D_y,\OO_{D_y})\leq1$, again by Lemma 75.26.2, now for the smooth proper curve family. Smooth nonempty proper geometric fibres are geometrically connected exactly when this dimension is one. A section identically zero on a fibre is excluded by the differential condition, so on this locus $h^0(F,-2K_F)=1$. These are precisely the original fibre and branch requirements, not just numerical conditions on the branch class. They are invariant under base change, and exhibit $\mathcal U$ as an open substack of the relative affine section stack over the smooth connected surface locus of the polarized stack. In particular $\mathcal U$ is algebraic.

*The comparison morphism.* Send $(S,H,s)$ to the triple with cover algebra $\OO_S\oplus\omega_{S/Y}$ and multiplication $s$, and forget $H$. This gives a morphism $p:\mathcal U\to\mathcal C^{\#}$: locally on the base the relatively ample invertible sheaf gives a projective morphism, so the triple admits the required original presentations. For an object $\xi=(S,X,\tau)$ of $\mathcal C^{\#}$ over a scheme $Y$, write $\pi_*\OO_X=\OO_S\oplus N$ by the intrinsic deck projectors. Pullback of $\mathcal U$ by $Y\xrightarrow{\xi}\mathcal C^{\#}$ is exactly the product over $Y$ of
$$\mathcal P\!ic^{\rm amp}_{S/Y}\times_Y\operatorname{Isom}_{S/Y}(\omega_{S/Y},N).$$
Indeed a point of this two-fibre product consists of a relatively ample $H$, an identification of the surface and cover with $\xi$, and an identification of the canonical line with the intrinsic anti-invariant line. The last identification transports the actual multiplication of $N$ to the section $s$; it is not an additional independently variable equation. Conversely these two choices construct the lifted object and its required identification. Morphisms after fixing that identification are exactly morphisms of $H$ respecting the chosen line identification, proving the displayed equivalence of groupoids, including the scalar automorphisms of $H$.

The relative Picard stack is algebraic by [@stacks-0D04] and locally of finite presentation by [@stacks-0DMB], since $S/Y$ is flat, proper and finitely presented. The relatively ample locus is open in the Picard stack by [@stacks-0D3D]; its morphism to the stack of flat proper finitely presented algebraic spaces is algebraic by [@stacks-0D41].

*Smoothness of the ample Picard stack.* This requires more than algebraicity or the openness of ampleness. Let $T\hookrightarrow T'$ be a square-zero thickening of affine schemes over $Y$, with ideal $I$ regarded as a quasi-coherent module on $T$. Put $S_T=S\times_Y T$, and let $f_T:S_T\to T$ be its structure map. Each geometric fibre of $f_T$ is smooth projective rational, since the original presentations exist fppf locally. Thus its structure-sheaf cohomology is the ground field in degree zero and zero in all positive degrees. By [@stacks-0CTM], $Rf_{T,*}\OO_{S_T}$ is perfect and commutes with arbitrary base change, since $f_T$ is proper, flat and finitely presented. [@stacks-0E6A] makes it a line bundle in degree zero everywhere; the unit map from $\OO_T$ is an isomorphism on each fibre and hence an isomorphism. Flatness and the derived projection formula [@stacks-08IN], applicable to this quasi-compact quasi-separated morphism of algebraic spaces, give
$$Rf_{T,*}(f_T^*I)\cong I\otimes^{\mathbf L}Rf_{T,*}\OO_{S_T}\cong I.$$
Consequently $H^2(S_T,f_T^*I)=H^2(T,I)=0$. On the small étale site, identified across the nilpotent thickening, the exact sequence of units
$$1\to f_T^*I\xrightarrow{a\mapsto1+a}\OO_{S_{T'}}^\times\to\OO_{S_T}^\times\to1$$
uses the square-zero condition and flatness of $S_{T'}\to T'$. Its cohomology sequence shows that every line bundle on $S_T$ lifts to $S_{T'}$. If the first bundle is relatively ample, the lift is relatively ample too: the ample open of Lemma 74.13.2 contains all points of $T'$, since the geometric fibres are unchanged. This gives formal smoothness on objects of $\mathcal P\!ic^{\rm amp}_{S/Y}\to Y$. Together with local finite presentation from Lemma 108.8.2, [@stacks-0DP0] gives smoothness. It is surjective, because every original local projective presentation has a relatively ample line bundle.

The isomorphism sheaf of the two lines is a torsor under $\mathbf G_{m,Y}$: local nonemptiness is part of the local-original-presentation definition, and automorphisms of either invertible sheaf on the surface are units on the surface. The identity $f_*\OO_S=\OO_Y$ holds universally, since this is fppf local and on the projective scheme presentations follows from [@stacks-0E0L], whose flat proper finite-presentation and geometrically connected reduced-fibre hypotheses hold. Therefore the units are precisely the base units. The torsor is represented by the complement of the zero section of an invertible sheaf on $Y$, by faithfully flat descent of invertible sheaves. In particular it is smooth and surjective. The displayed two-fibre product proves that $p$ is algebraic, smooth and surjective on all scheme base changes.

*Diagonal and algebraic presentation.* Given two triples over $Y$, first take the algebraic space of their surface isomorphisms, by [@stacks-0D1F], applicable to the two flat proper finitely presented algebraic spaces. Over this space pull back the two anti-invariant lines to the same surface. Their isomorphisms are represented by an algebraic space by [@stacks-08K9]. The equality of the two multiplication maps after transport of one by the line isomorphism is an equalizer of maps into the relative affine Hom space of Proposition 99.3.10; it is thus represented by a closed subspace of the line-isomorphism space. Such an isomorphism, with the unit summand fixed, is exactly an isomorphism of the cyclic cover algebras commuting with the deck involutions. Relative Spec gives the corresponding cover isomorphism. This constructs the Isom algebraic space for the original triples and proves the representability of the diagonal of $\mathcal C^{\#}$.

Now take any smooth surjective scheme atlas $V\to\mathcal U$. Its composite $V\to\mathcal C^{\#}$ is representable by algebraic spaces by the diagonal just proved. After arbitrary scheme base change it is a composite of smooth surjective morphisms: the first is the base change of $V\to\mathcal U$, and the second is the product of the two smooth surjective algebraic stacks identified above. Consequently $V\to\mathcal C^{\#}$ is smooth surjective. The effective descent already proved, representable diagonal and this atlas are precisely [@stacks-026O]. This is the polarized-atlas method of Remark 99.15.13 (0D5C), with the degree-two surface cohomology obstruction explicitly shown to vanish; it does not apply the theorem about curves to a surface.

The construction does not restore effective descent to $\mathcal C^{\mathrm{pre}}$ (the counterexample is unchanged), nor by itself establish finite-type boundedness or the geometric period identification; boundedness is proved separately in @thm:coble-stackification-smooth-finite-type. Its algebraic stack retains the actual cover and deck, and its universal families are those of @prop:coble-cover-fppf-stackification. The Deligne--Mumford and separation properties of this stackification are determined next.

:::

::: {.proposition #prop:coble-cover-stackification-dm title="The cover-retaining stackification is Deligne--Mumford but not quasi-separated"}
Over $S_0=\Spec\ZZ[1/2]$, the big-site algebraic stack $\mathcal C^{\#}$ of @prop:coble-cover-stackification-algebraic has unramified diagonal. It is therefore Deligne--Mumford in the sense of the Stacks Project. Its diagonal is not quasi-compact, and in particular it is neither quasi-separated nor separated. These are assertions about the actual cover-retaining stackification, not the original non-stack $\mathcal C^{\mathrm{pre}}$, and they do not assert a period-domain quotient presentation.
:::

::: {.proof}
Let $k$ be an algebraically closed field of characteristic different from two and $\xi=(S,X,\tau)$ a geometric point. An fppf local original presentation restricts to one over $k$: a nonempty scheme locally of finite presentation over $k$ has a $k$-point. In particular $S$ is a smooth projective rational surface and $X\to S$ is a double cover with smooth nonempty anti-bicanonical branch. In local coordinates its equation is $z^2=s$; away from the branch it is étale and on the branch $ds$ is nonzero. Hence $X$ is smooth. The canonical formula gives $\omega_X\cong\OO_X$, and the cover algebra $\OO_S\oplus\omega_S$ gives
$$H^1(X,\OO_X)=H^1(S,\OO_S)\oplus H^1(S,\omega_S)=0,$$
using rationality and Serre duality. Also $H^0(X,\OO_X)=k$, since $H^0(S,\omega_S)=0$. The cover is finite over projective $S$, so $X$ is a connected projective K3 surface. For the canonical formula see @prop:coble-fppf-original-cover-descent-fails and the cyclic cover construction of @lem:d2-unpolarised-family(2).

Consider the group algebraic space $G=\operatorname{Aut}(\xi)$ over $k$. It is locally of finite type by Stacks Lemmas 101.3.1--2, since $\mathcal C^{\#}$ is algebraic. Any element of its tangent space at the identity is an automorphism of the constant triple over $k[\epsilon]/(\epsilon^2)$ restricting to the identity on the closed fibre. On $X$ it is determined by a global derivation $\OO_X\to\OO_X$, that is, by a section of $T_X$. This section vanishes: Rudakov and Shafarevich, *Inseparable morphisms of algebraic surfaces*, Izv. Akad. Nauk SSSR Ser. Mat. **40** (1976), §6, Theorem 7 (English translation, Math. USSR-Izv. **10**, p. 1235), proves the vanishing for K3 surfaces in positive characteristic; in characteristic zero the trivial canonical bundle identifies $T_X$ with $\Omega_X^1$ and Hodge theory gives the vanishing over $\CC$, hence over any algebraically closed field of characteristic zero by spreading out and extension of scalars. See also [@Huy16, Ch. 9, Theorem 5.1], stated over arbitrary fields. The induced automorphism of $S$ must then be the identity, since $X\to S$ is faithfully flat and the two maps from $S$ agree after composing with it. Thus the tangent space of $G$ at the identity is zero.

For a locally finite type algebraic space over a field, zero tangent space at a rational point implies vanishing of the cotangent sheaf there by Nakayama's lemma on an étale scheme chart. [@stacks-04GA] gives unramifiedness there, and [@stacks-0DSI] gives unramifiedness of the group over $k$ by translation. As this holds for every geometric point, [@stacks-0DSN] proves that the entire stack is in its Deligne--Mumford locus.

Over $\CC$ choose an unnodal classical Coble surface, as in @rmk:coble-automorphisms-infinite(1). Its automorphism group contains infinitely many elements ([@CD12, Theorem 3.5], or @lem:coble-automorphism-group-is-infinite). Each automorphism preserves the unique branch divisor and acts on the one-dimensional space of anti-bicanonical sections by a nonzero scalar. Its natural action on the canonical line, adjusted by a square root of the scalar or its inverse according to the direction of the isomorphism, therefore induces a cover-algebra isomorphism commuting with the deck involution. Hence $G(\CC)$ surjects onto this infinite group. An unramified algebraic space over an algebraically closed field is étale over that field (flatness over a field and local finite presentation), and its underlying space is discrete, as is seen from its étale scheme charts. A quasi-compact such space has finitely many points. Thus this $G$ is not quasi-compact. It is a base change of the diagonal of $\mathcal C^{\#}$, so the diagonal is not quasi-compact. Quasi-separatedness and separatedness both require a quasi-compact diagonal. No finiteness of the automorphism groups was assumed in proving unramifiedness.
:::


::: {.theorem #thm:coble-stackification-smooth-finite-type title="Boundedness and smoothness of the actual algebraic Coble stack"}

The intrinsic cover-retaining stackification $\mathcal C^{\#}$ over $S_0=\Spec\ZZ[1/2]$ of @prop:coble-cover-fppf-stackification is smooth of relative dimension nine and of finite type over $S_0$. It is Deligne--Mumford but not quasi-separated, and in particular is not of finite presentation in the convention requiring a quasi-separated structure morphism. Its geometric fibres include all smooth rational Coble surfaces with a single smooth connected anti-bicanonical member, without a distinct-node hypothesis.

:::

::: {.proof}

**Local finite presentation.** In @prop:coble-cover-stackification-algebraic the stack of polarized schemes is limit preserving by [@stacks-0D1L], and is algebraic by Theorem 99.14.15 there. Hence it is locally of finite presentation by [@stacks-0CMY] (equivalently, the characterization of locally finitely presented morphisms by preservation of limits). The section space used in that proof is affine of finite presentation by Proposition 99.3.10 (08K6); the branch and fibre conditions are open, as proved there. Thus the auxiliary stack $\mathcal U$ is locally of finite presentation over $S_0$. A smooth scheme atlas of $\mathcal U$ composed with its smooth surjection to $\mathcal C^{\#}$ gives a smooth scheme atlas locally of finite presentation over $S_0$. Definition 101.27.1 (06Q2) gives local finite presentation of $\mathcal C^{\#}\to S_0$.

**A finite type parameter space covering all geometric objects.** Let $k$ be algebraically closed of characteristic different from two and let $(S,X\to S,\iota)$ be a geometric object. Its branch is an irreducible smooth curve $C\in|-2K_S|$, with $|-K_S|=\emptyset$. Serre duality on the rational surface and the sequence of $C$ give
$$
H^1(C,\OO_C)\cong H^2(S,\OO_S(-C))\cong H^0(S,\OO_S(-K_S))^*=0 .
$$
Here $H^1(S,\OO_S)=H^2(S,\OO_S)=0$. Thus $C\cong\PP^1$, and adjunction yields $K_S^2=-1$ and $C^2=-4$.

By [Cossec--Dolgachev--Liedtke, *Enriques Surfaces I*, April 19, 2024, Theorem 1.1.3 and Remark 1.1.4(2)--(3), printed p. 201](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf), the smooth projective rational surface $S$ admits a birational morphism, a sequence of contractions of exceptional curves, to a minimal rational surface. The ruled case is a projective bundle over a rational curve, hence over $\PP^1_k$; splitting its rank-two vector bundle gives $\mathbb F_n=\PP(\OO\oplus\OO(n))$ for $n\ge0$. Minimality excludes $n=1$ since its negative section is an exceptional curve. The other case is $\PP^2_k$. The branch curve cannot be contracted: the pushforward of its divisor class is the anti-bicanonical class of the minimal model, which is nonzero (it has positive intersection with a general line or ruling fibre). In the ruled case write $B$ for the negative section and $F$ for a fibre, with $B^2=-n$, $B\cdot F=1$, $F^2=0$. The canonical formula $K=-2B-(n+2)F$ follows by adjunction on $B,F$. The integral image $C_0$ of the branch curve has class $4B+(2n+4)F$, so $C_0\ne B$ by its fibre degree. Distinct irreducible curves have nonnegative intersection, and consequently
$$0\le C_0\cdot B=4-2n.$$
Thus $n\le2$. The only minimal models needed are $\PP^2,\mathbb F_0,\mathbb F_2$. Since a point blow-up decreases the canonical square by one, the required numbers of blow-ups are respectively ten, nine and nine. This bound does not require the characteristic-zero plane-sextic classification or assert that a chosen plane presentation exists in positive characteristic.

For each of those three starting smooth projective surfaces over $S_0$, construct recursively the scheme of ordered blow-up centres. If $Y_i\to B_i$ is the universal surface after $i$ blow-ups, put $B_{i+1}=Y_i$, and blow up $Y_i\times_{B_i}B_{i+1}$ along the graph of its tautological section. This is a smooth projective surface family over $B_{i+1}$: étale locally the blow-up is the blow-up of a relative affine plane at the origin, covered by two smooth affine charts. In particular the construction includes centres on earlier exceptional curves. All $B_i$ and $Y_i$ are of finite type over $S_0$. Over each final $B_i$ take the relative affine Hom scheme of sections of $\omega^{-2}$, as in the proof of @prop:coble-cover-stackification-algebraic, and its open subscheme where the zero divisor is smooth, nonempty, connected and unique and where $h^0(-K)=0$. These are exactly the open conditions proved in that proposition. The resulting scheme $V$ (the finite disjoint union of the three resulting parameter schemes) is of finite type and carries actual cyclic cover families. Every geometric object is represented at a geometric point of $V$: choose a contraction sequence and a canonical-line presentation over the algebraically closed field; its actual multiplication is a section parametrized there. Hence $|V|\to|\mathcal C^{\#}|$ is surjective. By [@stacks-04YC], the stack is quasi-compact. Since $S_0$ is affine, this also gives quasi-compactness over it by the usual base-change criterion for algebraic stacks (Lemma 101.7.6, 050X applied to the map from $V$). Combined with the local finite presentation already proved, this establishes finite type in the sense of a quasi-compact locally finite type morphism. It does not imply a quasi-compact diagonal; the infinite inertia proof of @prop:coble-cover-stackification-dm applies unchanged.

**The obstruction group of the branch pair.** For a smooth pair $(S,C)$ in an object write $\Theta_S(-\log C)$ for the sheaf of relative derivations of $\OO_S$ preserving the ideal of $C$. It is locally free: in relative smooth coordinates $(t,y)$ with $C=(t)$, it is generated by $t\partial_t,\partial_y$. For the double cover $z^2=t$ there is a canonical isomorphism
$$
\Theta_S(-\log C)\cong (\pi_*\Theta_X)^{\iota}.
$$
Indeed an invariant derivation on the cover has $D(z)=z a(t,y)$ and $D(y)=b(t,y)$, so $D(t)=2t a(t,y)$; conversely division by $2$ lifts each logarithmic derivation uniquely. Away from the branch this is the usual étale descent of derivations. These local constructions are inverse, and uniqueness glues them also in relative étale coordinates. Because $\pi$ is finite and the invariant projector splits in characteristic different from two, on every geometric fibre
$$
H^j(S,\Theta_S(-\log C))\cong H^j(X,\Theta_X)^{\iota}.
$$
Both $H^0(X,\Theta_X)$ and $H^2(X,\Theta_X)$ vanish. The first is the vector-field theorem used in @prop:coble-cover-stackification-dm; for the second, Serre duality gives $H^2(X,\Theta_X)=H^0(X,\Omega_X^1\otimes\omega_X)^*$, and triviality of the canonical bundle identifies $\Omega_X^1$ with $\Theta_X$. This works on each geometric fibre in every allowed characteristic. In particular it is the deformation sheaf of the branch pair, not the bare surface's tangent sheaf, that has vanishing obstruction.

**Infinitesimal lifting, with the actual double cover.** Let $T\hookrightarrow T'$ be a square-zero extension of affine schemes over $S_0$ with ideal $I$, and an object of $\mathcal C^{\#}$ over $T$. Étale locally on $T$ it has an original presentation and a relatively ample line bundle: use the smooth surjection $\mathcal U\to\mathcal C^{\#}$ in @prop:coble-cover-stackification-algebraic. Étale covers lift across nilpotent thickenings, so work on these corresponding affine opens of $T'$. Thus $S\to T$ is a smooth projective scheme and the branch $C$ is a smooth relative Cartier divisor with $\OO_S(C)\cong\omega_{S/T}^{-2}$ and a specified cover multiplication.

Put $\mathcal F=\Theta_{S/T}(-\log C)$. It is a vector bundle. By [@stacks-0CTM], $Rf_*\mathcal F$ is perfect and commutes with arbitrary base change. Its geometric fibre cohomology is concentrated in degree one by the preceding vanishing and relative dimension two. Locally a perfect complex with that fibre property is a vector bundle in degree one: over each local ring split off invertible entries in the differentials of a bounded finite free presentation; the remaining minimal complex has zero differentials over the residue field and so only degree one is nonzero. This proves the assertion locally, also before passing to residue fields. The flat derived projection formula gives $H^2(S,\mathcal F\otimes f^*I)=0$, since the derived pushforward is that degree-one bundle tensored with $I$ and $T$ is affine.

Here is the precise gluing meaning of the obstruction vanishing. Cover $S$ by affine coordinate charts of the smooth pair (locally étale over relative affine space, taking one coordinate as an equation of $C$ wherever the branch is present). Lift those étale charts over $T'$ using invariance of the étale site under nilpotent thickenings. The lifts of the pair are locally isomorphic on overlaps inducing the identity on reduction: in étale coordinates lift the two functions, lifting a local equation of the lifted divisor as the first function at points of the branch, then use formal étaleness. Differences of these isomorphisms are precisely derivations preserving the divisor, with coefficients in $f^*I$, because $I^2=0$. The same local construction away from the divisor uses the ordinary tangent sheaf. The pair is separated over an affine base, so the finite affine intersections are affine; the $H^1$ of this quasi-coherent sheaf on them is zero, and the local isomorphisms can be glued on each double overlap. The discrepancy on triple overlaps is a Čech 2-cocycle of $\mathcal F\otimes f^*I$. Its cohomology class vanishes by the preceding paragraph; subtract a 1-cochain to make the isomorphisms a cocycle. Gluing gives a lifted smooth pair $(S',C')$ over $T'$. Properness of both morphisms follows by invariance of properness under the square-zero thickening ([@stacks-0BPJ]); every fibre is unchanged. This calculation constructs the lift, rather than inferring effectiveness of the original moduli functor from a fibre obstruction group.

The cover also lifts. As in @prop:coble-cover-stackification-algebraic, $Rf_*\OO_S=\OO_T$ universally. The square-zero unit sequence and projection formula give $H^1(S,f^*I)=H^2(S,f^*I)=0$. Hence restriction $\Pic(S')\to\Pic(S)$ is bijective. Lift the relatively ample line bundle; it remains ample because the fibres are unchanged. Thus $S'\to T'$ is projective locally on the base. The line $\OO_{S'}(C')\otimes\omega_{S'/T'}^{2}$ restricts to the trivial line with its specified isomorphism on $S$, so it is trivial on $S'$; adjust a trivialization to extend the specified one using the surjectivity of units from the same exact sequence ($H^1(f^*I)=0$). The canonical section of $C'$ now gives a lift of the prescribed multiplication on $\omega^{\otimes2}$. The relative rank-two algebra and its involution produce the required lifted triple. This is a lift in the intrinsic stackification, locally in the original canonical-line groupoid; it does not assert a global canonical-line return for the descent datum of @prop:coble-fppf-original-cover-descent-fails.

We have verified the infinitesimal lifting criterion on objects, étale locally on the test base, with arbitrary square-zero affine thickenings. The locally finitely presented algebraic stack is smooth by [@stacks-0DP0].

**Dimension.** At a geometric point the same affine lifting calculation identifies first-order deformations of the pair with $H^1(\Theta_S(-\log C))$; infinitesimal automorphisms are $H^0$ of that sheaf. Lifting the branch multiplication introduces no additional tangent parameter modulo isomorphism: $H^1(\OO_S)=0$, and changing its trivialization by a unit congruent to one is absorbed by scaling the anti-invariant line by the unique square root congruent to one, since $2$ is invertible. The normal-sheaf sequence
$$
0\to\Theta_S(-\log C)\to\Theta_S\to\OO_C(C)\to0
$$
and surface Riemann--Roch give $\chi(\Theta_S)=2K_S^2-10\chi(\OO_S)=-12$, using $c_2=12\chi(\OO_S)-K_S^2$. Also $\chi(\OO_C(C))=1+C^2=-3$, since $C\cong\PP^1$. Hence $\chi(\Theta_S(-\log C))=-9$. Its zeroth and second cohomology vanish as above, so the tangent dimension is nine at every geometric point. This computes the relative dimension of the smooth Deligne--Mumford stack.

:::

::: {.definition #def:enriques-partial-compactification title="The union of the two smooth K3 involution types" defines="Enriques partial compactification"}
On $S_0=\Spec\ZZ[1/2]$-schemes, the original projective-scheme groupoid has pairs $(X\to Y,\iota)$ of smooth projective K3 families with involution satisfying one of these alternatives on each geometric fibre:

1. the involution is fixed-point-free;
2. the fixed scheme is one smooth rational curve.

Write $\mcM^{\partial}_\En$ for its fppf stackification, retaining the equivariant isomorphisms. The two types are complementary open and closed loci in smooth families by @prop:coble-enriques-maps-and-the-vhs(4); despite the notation this is not a compactification connecting the two smooth types. The actual one-node partial boundary compactification connecting them is constructed in @thm:coble-equivariant-one-node-boundary; it uses singular K3 fibres.
:::

::: {.lemma #lem:enriques-partial-compactification-stack title="The smooth involution union and the canonical-cover gerbe"}
The stack $\mcM^{\partial}_\En$ is the disjoint union of $\mathfrak{Inv}\simeq\mathcal C^{\#}$ and the stack $\mathcal E^{\rm cov}$ of fixed-point-free K3 involutions. Over $S_0$ the quotient functor from $\mathcal E^{\rm cov}$ to the algebraic-space stack $\mathcal E$ of smooth Enriques families is a $\mu_2$-gerbe, not an equivalence. The unpolarized stack $\mathcal E$ is algebraic, Deligne--Mumford, smooth of relative dimension ten and finite type, but not quasi-separated. The same assertions hold for $\mathcal E^{\rm cov}$, so $\mcM^{\partial}_\En$ is algebraic, Deligne--Mumford, smooth and finite type (with the two stated relative dimensions), not quasi-separated.

:::

::: {.proof}
The description by locally projective proper algebraic spaces follows from effective descent just as in @lem:involution-stack(1); the complementary open-and-closed conditions follow from @prop:coble-enriques-maps-and-the-vhs(4). For the free locus the quotient is a finite étale double cover. Over a geometric point $X\to S$, the Euler characteristic divides by two, so $\chi(\OO_S)=1$, and $H^1(\OO_S)=0$ by the invariant summand. Thus $H^2(\OO_S)=0$. Since $\pi^*\omega_S=\omega_X\cong\OO_X$, the norm gives $\omega_S^2=\OO_S$ and $\omega_S$ is nontrivial by $H^2(\OO_S)=0$. This is a smooth Enriques surface in odd characteristic. If $\pi_*\OO_X=\OO_S\oplus N$, then $N^2=\OO_S$ and $H^0(\omega_S\otimes N)$ is one-dimensional by projection formula and $H^0(\omega_X)=k$. A torsion line bundle with a nonzero section on a projective variety is trivial, hence $N=\omega_S$. Conversely the nontrivial canonical torsion line with a choice of its square trivialization gives the connected étale K3 cover, with $\omega_X$ trivial and $H^1(\OO_X)=0$ by the double-cover formula and duality.

Over a family $f:S\to Y$ of smooth Enriques surfaces in odd characteristic, $Rf_*\OO_S=\OO_Y$ by cohomology and base change and $h^1=h^2=0$. The same argument for the fibrewise trivial $\omega_{S/Y}^2$ gives a line bundle $J=f_*\omega_{S/Y}^2$ and $\omega_{S/Y}^2=f^*J$. Any relative étale K3 cover has anti-invariant summand $N$ restricting to the canonical line; evaluation of $f_*(N\otimes\omega_{S/Y}^{-1})$ therefore gives $N=\omega_{S/Y}\otimes f^*A$ for a base line bundle $A$. The multiplication is an isomorphism $N^2\cong\OO_S$, or equivalently $A^2\cong J^{-1}$ because $f_*\OO_S=\OO_Y$. Thus the covers are the gerbe of square roots of $J^{-1}$, fppf locally nonempty and locally isomorphic, and its relative automorphisms are exactly $\mu_2$. This constructs the cover in families without selecting a global square-root trivialization. The required local projectivity follows from existence of an ample bundle on each projective geometric Enriques fibre and the smoothness of the relative Picard stack when $H^2(\OO)=0$: over affine square-zero extensions the unit sequence and projection formula kill the obstruction $H^2(f^*I)$ as in @prop:coble-cover-stackification-algebraic. The relatively ample locus is open (Stacks Project, Lemma 74.13.2, Tag 0D3D), hence a smooth surjection gives local projective presentations. Finite covers of them are locally projective as well.

For the algebraic properties of $\mathcal E$, use the moduli problem of algebraic-space families in [@Lie13, §5.1], with smooth proper families of finite presentation. Isomorphisms and objects have effective descent by Stacks Project, Lemma 99.13.3. The diagonal is representable by algebraic spaces by Lemma 99.13.2. Every geometric Enriques surface admits a Cossec--Verra polarization by Liedtke, Proposition 3.4, printed p. 14. His Corollary 5.2 and Proposition 5.4 (printed p. 28) give a finite-type Deligne--Mumford stack of smooth Cossec--Verra-polarized objects and a representable smooth forgetful map over $S_0$ (every odd-characteristic Enriques surface is classical); the relative dimension is zero, by discreteness of polarization classes and the vanishing of $H^1(\OO)$, equivalently the relative Picard calculation of Proposition 5.4. These representability and smoothness statements apply on finite-presentation bases, with extension to arbitrary bases by finite-presentation approximation. The map is surjective by Proposition 3.4, hence étale-surjective. Composing an étale scheme atlas with it exhibits $\mathcal E$ as Deligne--Mumford in the convention not requiring quasi-separatedness. Theorem 5.6 (printed p. 29) and this étale surjection give smoothness and dimension ten. Quasi-compactness follows from the surjection from the finite-type polarized stack by Stacks Project, Lemmas 100.6.2(5) and 101.7.6. The non-quasi-compact diagonal follows from the infinite discrete automorphism group of a generic complex Enriques surface (Liedtke, Remark 5.3). This supplies the algebraic-stack argument for the unpolarized stack, rather than citing the conditional discussion in Remark 5.7 as a theorem.

Étale locally on $\mathcal E$ the canonical-cover gerbe is the product with $B\mu_2$, a smooth finite-type Deligne--Mumford stack of dimension zero with a finite étale atlas. These local descriptions give smoothness and the asserted relative dimension and Deligne--Mumford property over $S_0$ for $\mathcal E^{\rm cov}$, and its morphism to $\mathcal E$ is of finite type. At every geometric point of the base each automorphism of an Enriques surface lifts to the cover (its action preserves the canonical class, with a scalar adjusted by a square root to preserve the multiplication), so the infinite inertia also persists in $\mathcal E^{\rm cov}$. The two components of the union have the indicated universal families: the tautological equivariant K3 families and their constructed quotient families. The quotient family over $\mathcal E$ alone is tautological but a chosen canonical cover over it would amount to a section of the gerbe.
:::

::: {.proposition #prop:coble-is-the-boundary-divisor title="The arithmetic boundary divisor versus the smooth involution union"}
1. The smooth stack union of @def:enriques-partial-compactification has two open-and-closed parts, the canonical-cover gerbe over smooth Enriques families and the actual Coble-cover stack. The latter is not a divisor in the former.
2. Over $\CC$ the smooth Enriques period image is the complement of the root arrangement in the appropriate arithmetic quotient of $\bD(\ten)$ [@DK13, §3]. The arithmetic root embedding gives the Heegner divisor whose normalization is the corresponding restricted-arithmetic quotient as in @thm:normalization. The actual Coble period image is the smooth open of that normalization, for the group specified in @lem:d2-degree-two-base and @prop:coble-enriques-maps-and-the-vhs. The geometric divisor is instead $\mathcal D\subset\mathcal P$ of @thm:coble-equivariant-one-node-boundary, whose universal families are compared in @thm:coble-boundary-integral-vhs.
3. The class of the fixed curve in a smooth Coble cover satisfies $R=\pi^*(-K_S)$, $R^2=-2$ and $\pi^*C=2R$. It is invariant under the deck involution. It is perpendicular to $\pi^*(K_S^\perp)$, not to the entire invariant lattice. The root-lattice arithmetic embedding into $\ten$ is the separate isometry construction @prop:gamma-co-images, not a specialization map of the universal smooth families.

:::

::: {.proof}
(1) is @lem:enriques-partial-compactification-stack and the open-and-closed fixed-locus argument in @prop:coble-enriques-maps-and-the-vhs(4). (2) is the stated arithmetic period description and normalization theorem, with the exact smooth image and the obstruction to a geometric family on the whole divisor given in @lem:d2-degree-two-base. For (3), the double-cover equation yields the pullback identity and the canonical-line construction identifies the ramification class. Its square is $2K_S^2=-2$. The pairing with the pullback of $K_S$ is $-2K_S^2=2$, so it cannot be perpendicular to the entire invariant lattice. This is why the arithmetic root embedding alone does not furnish a family of smooth Enriques involutions degenerating to this involution.
:::


### The actual one-node boundary of the Enriques cover stack

::: {.definition #def:enriques-one-node-cover-stack title="The equivariant one-node partial boundary" defines="stack of one-node Enriques covers"}

Over $S_0=\Spec\ZZ[1/2]$, let $\mathcal P$ be the groupoid of proper flat finitely presented families $Z\to Y$ of algebraic spaces, locally projective schemes for the fppf topology on $Y$, with an involution $j$. Each geometric fibre is an integral local-complete-intersection surface with trivial dualizing sheaf and $H^1(\OO)=0$. Require either a smooth K3 fibre on which $j$ is free, or a fibre with precisely one ordinary double point ($A_1$), on which the fixed scheme of $j$ is precisely that reduced point. Morphisms are equivariant isomorphisms, and base change is pullback. The boundary $\mathcal D\subset\mathcal P$ requires that the fixed scheme be a section over the base, not merely that every geometric fibre have a node. This is a distinct moduli problem from the smooth disjoint union of @def:enriques-partial-compactification.

:::

::: {.theorem #thm:coble-equivariant-one-node-boundary title="Equivariant contraction and resolution in families"}

The stack $\mathcal P$ is algebraic and Deligne--Mumford, smooth of relative dimension ten and of finite type over $S_0$. Its free open substack is $\mathcal E^{\rm cov}$ of @lem:enriques-partial-compactification-stack. The closed substack $\mathcal D$ is a smooth relative effective Cartier divisor, and there is a canonical equivalence
$$
\mathcal C^\#\ \simeq\ \mathcal D .
$$
The forward construction contracts the fixed rational curve in the K3 cover; the inverse blows up the fixed section, with its lifted involution, and takes the finite quotient of the resolved cover as in @lem:involution-stack. Both constructions commute with arbitrary base change, and are inverse on objects and arrows, without choosing a global polarization or discarding the deck automorphism. Every geometric point of $\mathcal D$ lies in the closure of the free open, and admits a transverse one-parameter equivariant smoothing over its algebraically closed residue field. The stack carries the tautological proper flat K3 family with involution, including its singular fibres. It is not quasi-separated and hence not separated.

:::

::: {.proof}

*Relative contraction.* Work first on a locally Noetherian projective chart of the base of an object of $\mathcal C^\#$. By @lem:involution-stack the cover $X$ is a smooth K3 family and its fixed scheme $R$ is a smooth relative rational curve, a Cartier divisor with fibre self-intersection $-2$. Choose a relatively ample invertible sheaf $A$, and write line bundles additively. Shrink the chart so that $d=A\cdot R>0$ is constant. Put $L=2A+dR$. On every fibre, $L\cdot R=0$, $L^2=4A^2+2d^2$, and $L\cdot C>0$ for every integral curve $C\ne R$. The divisor $L-R$ has positive intersection with every curve (including $R$, where the intersection is $2$), and square $4A^2+2d^2-2>0$. The Nakai--Moishezon criterion and the fibre criterion for relative ampleness therefore give relative ampleness of $L-R$.

For $m$ sufficiently large the sheaves $m(L-R)$ have no higher fibre cohomology and are relatively generated, by Serre vanishing and generation. The exact sequences
$$
0\to\OO_X(mL-(a+1)R)\to\OO_X(mL-aR)
 \to\OO_R(mL-aR)\to0\qquad(0\le a<m)
$$
have rightmost term of degree $2a$ on the rational curve. Descending induction from $a=m$ proves the vanishing of higher fibre cohomology for all these bundles and the surjectivity of restriction of sections of $mL$ to $R$. These arguments are uniform locally on the base, for all sufficiently large $m$, by relative Serre vanishing and cohomology and base change. Along $R$, the degree-zero line $\OO_R(mL)$ is the pullback of its direct image, a line on the base: the evaluation map is an isomorphism on geometric fibres and hence an isomorphism. Outside $R$, the sections of $m(L-R)$ multiplied by the $m$th power of the defining section of $R$ generate $mL$. Hence $mL$ is relatively generated everywhere.

Fix such an $m$, replacing $L$ by this multiple for the section-ring construction. If $f:X\to Y$, set
$$
Z=\operatorname{Proj}_Y\bigoplus_{n\ge0} f_*\OO_X(nmL),
 \qquad c:X\to Z .
$$
The graded ring is finitely generated: the morphism defined by the relatively generated bundle $mL$ to a projective bundle has coherent direct image of $\OO_X$, and its section module is finitely generated by the projection formula and Serre's theorem on section modules. All positive graded pieces are locally free and commute with arbitrary base change by the preceding vanishing, and degree zero is $\OO_Y$ by the K3 fibre cohomology and base change. (For the base-change statement one may use [@stacks-0CTM].) The resulting relative Proj is flat and of finite presentation: on a homogeneous localization its degree-zero ring is a direct summand of a localization of a base-flat graded ring. Formation of $Z$ and of $c$ commutes with all base changes. Moreover $c_*\OO_X=\OO_Z$ universally. Indeed on a principal Proj chart $D_+(s)$ the functions on its inverse image are the direct limit of sections with denominators powers of $s$; this follows by localization on a finite affine cover of $X$, or by taking the direct limit of the corresponding quasi-coherent sheaves on $X$. This ring is precisely the degree-zero localization of the section ring. The proper morphism $c$ is surjective, since this equality also excludes a nonempty open complement of its image.

The restriction of $c$ to $R$ factors through a section $\sigma:Y\to Z$, since the degree-zero restriction of the generated line comes from $Y$. The sections of $m(L-R)$ multiplied by the defining section of $mR$ separate every point outside $R$ from this section. Every contracted curve in a geometric fibre has zero intersection with $L$ and is therefore $R$ itself. Thus off $\sigma$ the map is proper and quasi-finite, hence finite, and the equality of structure-sheaf direct images makes it an isomorphism there. The geometric fibres of $Z$ are normal: their affine coordinate rings are rings of functions on open subsets of smooth integral surfaces, and are integrally closed in their common function field. The minimal resolution of each contracted point has exactly one smooth rational exceptional curve of square $-2$. The contraction criterion and classification of rational double points in [Cossec--Dolgachev--Liedtke, *Enriques Surfaces I*, Propositions 0.4.8--0.4.9 and Theorem 0.4.13](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf) identify the singularity as $A_1$; the resolution is crepant and the singularity is rational. Consequently $\omega_Z$ is trivial and $H^1(Z,\OO_Z)=0$ on each geometric fibre. Here only the one-curve $A_1$ case of the criterion is used, which is valid in every characteristic under consideration.

There is no dependence on the auxiliary $A$. A proper surjective contraction with these fibres and $c_*\OO_X=\OO_Z$ is a categorical contraction: any morphism from $X$ constant on its fibres factors uniquely, first on topological spaces (a proper surjection is a quotient map), and then on structure sheaves by the displayed equality. The local-ring condition can be checked at any point above a given point of the target. In particular two such contractions have a unique isomorphism commuting with the maps from $X$. This argument applies after base change, in particular to overlaps of projective charts. It descends the contraction as an algebraic space by [@stacks-0D1G], and proves functoriality for isomorphisms. The involution of $X$ induces a unique involution $j$ on $Z$, and $\sigma$ is fixed scheme-theoretically. Over a geometric point the action is free away from the node. In the blowup of an $A_1$ point the exceptional curve is the smooth conic of tangent directions. Its pointwise fixedness implies that the action on the three-dimensional tangent space at the node is scalar: an irreducible nondegenerate conic cannot lie in the union of the proper eigenspaces of a nonscalar involution. The scalar is $-1$, since an order-two automorphism acting identically on the tangent space is the identity on the completed local ring (average a system of generators of the maximal ideal, using $2$ invertible). Thus the fixed scheme at the node is reduced. This proves that the contracted fibre has the stipulated action.

*The relative local model and the inverse.* We give the deformation calculation at an arbitrary nodal geometric point, including nilpotent bases. After strict local base change and completion, write $B$ for the complete Noetherian local base ring, with separably closed residue field. The completed local algebra at the fixed node is
$$
B[[x,y,z]]/(xy-z^2-t),\qquad j(x,y,z)=(-x,-y,-z),\quad t\in B .
$$
To see this, lift the three tangent coordinates by the anti-invariant projector; they generate the completed algebra over $B$. Flatness over $B$ and the hypersurface presentation of the special fibre imply that the kernel is generated by one lift of its equation, by reduction and complete Nakayama. Average the generator to make the equation invariant. Its power series now has only even terms in the coordinates. Its quadratic part is nondegenerate modulo the maximal ideal of $B$. The formal Morse calculation removes successively the homogeneous terms of degree greater than two: the three linear derivatives of the quadratic form span the linear forms, so a homogeneous even term of degree $r$ is a sum of these derivatives times odd terms of degree $r-1$; subtract the latter in a coordinate change. The infinite composition converges in the variable-adic topology and commutes with $j$. The nondegenerate quadratic part is equivalent to $xy-z^2$ over the strictly Henselian complete ring (diagonalize and take square roots of units, using $2$ invertible). Its constant term gives $t$.

The relative singular scheme, defined by the Fitting ideal of relative differentials in this hypersurface, and the fixed scheme are both defined by $(x,y,z)$; each is $\Spec B/(t)$. Globally they agree, since the assertion holds on the smooth free locus and in the faithfully flat completions at the other geometric points. The fixed scheme is proper and quasi-finite, hence finite over the base. Its geometric fibres have length at most one. The unit map from $\OO_Y$ to its finite direct image is surjective by Nakayama, so the fixed scheme is a closed subscheme of $Y$. Its formation is by an equalizer and commutes with base change. For the contraction above the section $\sigma$ forces this closed subscheme to be all of $Y$. For a general family this description gives the closed subfunctor $\mathcal D$ by the vanishing of the defining ideal on $Y$; the condition includes the infinitesimal equation $t=0$, not just its vanishing at points.

For a family in $\mathcal D$, blow up the ideal $I$ of the fixed section. This blowup commutes with arbitrary base change: the quotients $\OO_Z/I^a$ are base-flat, as is seen in the completed model with $t=0$ from the graded pieces of the homogeneous cone algebra, each free over $B$ (reduce powers of $z$ using $z^2=xy$). Flatness descends from these completions. Thus formation of each $I^a$ as a submodule of $\OO_Z$ commutes with base change, and so does its Rees Proj. The blowup of the vertex in this model is the total space of the tautological line over the smooth conic; its two usual affine charts give the minimal resolution, with exceptional conic of square $-2$ in the geometric fibre. In particular the blowup is smooth over the base, by the local model and the criterion of flatness and smooth geometric fibres (flatness also follows on the blowup charts from the completed cone calculation). The lifted involution acts by the sign in the normal direction and fixes the exceptional conic pointwise. It is free elsewhere. The resolved fibres are smooth K3 surfaces by rationality and crepancy of $A_1$; the blowup is locally projective on the given projective charts. Apply @lem:involution-stack to the resolved family and its actual involution, to obtain the Coble quotient and cover with no global canonical-summand requirement.

For a contraction $c$ constructed above, $I\OO_X=\OO_X(-R)$: inclusion holds by restriction to $R$, and equality holds on geometric fibres by the one-curve minimal resolution of $A_1$, hence by Nakayama. The universal property of the blowup gives a map $X\to\operatorname{Bl}_I Z$. It is an isomorphism on geometric fibres. Both sides are proper flat finitely presented over $Y$; the map is proper quasi-finite, hence finite, and is an isomorphism since the map of finite structure-sheaf algebras is an isomorphism on fibres and both algebras are base-flat. Conversely the contraction of a resolved family is the original blowdown, by uniqueness of the categorical contraction. These canonical isomorphisms are natural, also for equivariant isomorphisms. This proves the claimed equivalence over locally Noetherian bases. On arbitrary bases the constructions are the same: locally descend the finitely presented projective families, group action, section and Cartier divisor to Noetherian rings by finite-presentation approximation, and restrict to the open locus of the stated fibre conditions as below. The flatness and base-change assertions on those charts prove independence of the approximation. Alternatively the constructions descend directly from these charts by fppf descent. Thus the equivalence is a family-level equivalence of stacks.

*Algebraic stack and its diagonal.* Descent of proper flat finitely presented algebraic spaces and their automorphisms is [@stacks-0D1G]; local projectivity is imposed as a local condition. The diagonal is representable and locally of finite presentation by the Isom construction of [@stacks-0D1F], imposing commutation with the involution by an equalizer. As a presentation use the stack of projective flat polarized schemes of [@stacks-0D4X], with a linearized involution: the isomorphism-space construction for the scheme and line, and the equations that the square of the action is the identity, give an algebraic auxiliary stack locally of finite presentation. Every locally projective equivariant family admits such a polarization locally, by replacing an ample line bundle $A$ by $A\otimes j^*A$ with its exchange linearization.

The fibre conditions defining the desired locus in this auxiliary stack are open. Here are the local checks. The integral lci surface condition is open for proper flat families near the specified fibres, by the openness of the geometrically integral and lci loci and properness. On the lci locus the relative dualizing sheaf is a line. Near the allowed fibres, $h^1(\OO)=0$, $\chi(\OO)=2$ and $h^0(\OO)=1$ give $h^0(\omega)=1$ by duality, so that evaluation of the direct image of $\omega$ is an isomorphism near a fibre where it is an isomorphism. The canonical sheaf is thus fibrewise trivial. A possible singular point has embedding dimension at most three near the stated fibres by upper semicontinuity of the dimension of relative differentials. At an allowed $A_1$ point the hypersurface Hessian is nondegenerate; the relative singular scheme has reduced fibre there, and is unramified near that point. Removing the image of the non-unramified locus by properness, it is proper quasi-finite and hence finite. The condition of fibre length at most one for this finite scheme is open. A singular lci surface point of embedding dimension three with reduced singular scheme is an ordinary double point by the Hessian criterion. The same properness argument for the fixed scheme makes it finite with fibre length at most one near each allowed fibre. Finally the action on the one-dimensional canonical space is $-1$: on a nodal object this follows by resolution from the normal sign along its fixed curve, and on a smooth free K3 by the Euler characteristic and invariant-cohomology calculation for its étale quotient. The sign is locally constant on the locus where the canonical direct image is a line. On a smooth fibre a fixed point of an antisymplectic tame involution has tangent eigenvalues $+1,-1$ (its determinant is $-1$), hence a positive-dimensional fixed locus by the same averaging of parameters, which contradicts finiteness. On a nodal fibre the unique singular point is fixed and is the only fixed point, reduced by the length bound. These checks prove the asserted openness, including near a nodal point which smooths.

The forgetful morphism from this auxiliary stack is algebraic, using the relative Picard stack [@stacks-0D04] and the relative isomorphism equations for linearizations. It is smooth surjective. For smoothness, work locally on an affine square-zero test base with ideal $J$. The invariant part of $Rf_*\OO_Z$ is $\OO_Y$ universally: on all geometric fibres $H^0=k$, $H^1=0$, and $H^2=k$ with involution $-1$ by duality. Cohomology and base change, the invariant projector and the projection formula therefore give vanishing of the invariant obstruction group $H^2(Z,f^*J)^j$. The ordinary line-bundle obstruction, from the square-zero units sequence, is invariant for a linearized line, hence zero. Lift the linearization using $H^1(Z,f^*J)=0$ (the base is affine and $H^1$ of the fibres vanishes). The square of a lifted linearization differs from the identity by an invariant unit congruent to $1$; correcting by its unique inverse square root congruent to $1$ makes the square the identity. Relative ampleness is unchanged by a nilpotent thickening. This is the infinitesimal lifting criterion for the auxiliary morphism. Consequently a smooth atlas of that algebraic auxiliary stack gives a smooth scheme atlas of $\mathcal P$, using representability of the diagonal. These arguments also justify finite-presentation approximation used above.

*Global equivariant smoothing.* Let $Z$ be a geometric nodal fibre and $c:X\to Z$ its resolution with exceptional curve $R$. We compute the global deformation obstruction, rather than infer global smoothing from the local equation. Put $F=T_X(-\log R)$, the locally free sheaf of derivations preserving the divisor ideal. Then
$$c_*F=T_Z,\qquad R^q c_*F=0\quad(q>0).$$
For the first equality, every derivation of the local $A_1$ algebra preserves the vertex ideal: differentiating its quadratic equation shows, in degree one, that the constant terms of the derivatives of $x,y,z$ are zero, since the Hessian is invertible. Such a derivation lifts to the blowup by its action on the Rees algebra and preserves the exceptional divisor. Conversely a log derivation descends by $c_*\OO_X=\OO_Z$. Both compositions are the identity off the exceptional curve and hence everywhere. For higher direct images, use the exact restriction sequence on $R$
$$0\to\OO_R\to F|_R\to T_R\to0.$$
It follows in local coordinates from the generators of log derivations $u\partial_u,\partial_v$ for $R=(u=0)$. The successive quotients of the restrictions to infinitesimal thickenings of $R$ are $F|_R\otimes\OO_R(2a)$, $a\ge0$, with $H^1=0$ and no higher cohomology. The pullback of the maximal ideal at the node is $\OO_X(-R)$, and the theorem on formal functions [@stacks-020C] applies to the proper map and coherent sheaf $F$. It gives the claimed vanishing.

By Serre duality on the K3 surface,
$$
H^2(X,F)^*=H^0(X,\Omega_X^1(\log R))=0.
$$
Indeed the residue exact sequence has kernel $\Omega_X^1$, whose global sections vanish (the K3 no-vector-fields theorem used in @prop:coble-cover-stackification-dm and the trivial canonical line). Its connecting map takes $1\in H^0(R,\OO_R)$ to the first Chern class of $\OO_X(R)$, as follows by taking logarithmic differentials of the local equations. Restriction to $R$ gives the first Chern class of $\OO_{\PP^1}(-2)$, which is nonzero in $H^1(\PP^1,\Omega_{\PP^1}^1)=k$ since $2$ is invertible (the Čech representative is $-2\,du/u$). Thus no global nonzero logarithmic differential exists. We have proved $H^2(Z,T_Z)=0$, and also $H^0(Z,T_Z)=0$ since $F\subset T_X$.

The cotangent complex of the lci surface $Z$ has amplitude $[-1,0]$. Its sheaf of first deformation groups is supported at the node and equals $k$ there, by the presentation as a hypersurface and its invertible Hessian. The local-to-global Ext spectral sequence now gives
$$
0\to H^1(T_Z)\to\operatorname{Ext}^1(L_{Z/k},\OO_Z)
 \to k\to0,\qquad
\operatorname{Ext}^2(L_{Z/k},\OO_Z)=0.
$$
The action on the local $k$ is trivial since the smoothing constant of the invariant quadratic equation is invariant. Taking invariant parts is exact over $k$ (average by $j$), so the map onto the local smoothing direction remains surjective. These are the deformation and obstruction groups of the actual singular surface by [@stacks-08UZ]. For a smooth free K3 fibre the same assertions of vanishing of zeroth and second groups follow from $H^0(T_X)=H^2(T_X)=0$, and there is no local singular term.

For clarity, the vanishing also gives the relative infinitesimal lifting property, not just an assertion about tangent vectors. On a projective chart of an affine test base, the relative cotangent complex is perfect and commutes with base change, since the family is flat and lci. The proper flat pushforward of its dual is perfect and commutes with derived base change ([@stacks-0CTM]); on every geometric fibre its cohomology is concentrated in degree one by the calculation above. Locally it is therefore a vector bundle in degree one. For a square-zero base ideal $J$, projection formula gives vanishing of relative Ext in degrees zero and two with coefficients $f^*J$. The obstruction to lifting the scheme is zero, and the isomorphism classes of lifts are an affine torsor under the relative first Ext group. The involution acts affinely on this torsor; average a lift and its image to obtain an invariant class. The lifting isomorphism is unique because the zeroth Ext vanishes, and its square is then the identity. A locally chosen linearized ample line lifts by the invariant obstruction calculation above, so the lift remains locally projective. This works étale locally on test bases (étale charts themselves lift across square-zero thickenings). Thus $\mathcal P$ is smooth by the infinitesimal criterion for algebraic stacks [@stacks-0DP0]. Vanishing of the zeroth group on fibres also makes the diagonal unramified, so $\mathcal P$ is Deligne--Mumford.

The closed substack $\mathcal D$ was defined by the fixed scheme being a section; its defining equation on the completed local chart is exactly the smoothing constant $t$. On an étale scheme atlas of $\mathcal P$, the surjection of invariant deformation groups onto the local $k$ shows that $dt$ is nonzero on a relative tangent direction at every boundary point. Together with smoothness of the atlas, this makes the boundary a smooth relative effective Cartier divisor: its completed ideal is generated by a parameter, and principality and the nonzerodivisor condition descend from completion. The boundary has relative dimension nine by its equivalence with $\mathcal C^\#$ and @thm:coble-stackification-smooth-finite-type, hence the ambient relative dimension there is ten. Away from it the dimension is ten by @lem:enriques-partial-compactification-stack. A transverse smooth curve in the smooth atlas over an algebraically closed residue field gives an actual one-parameter family with $t$ a uniformizer, generic fibre smooth and free, and the prescribed special singular equivariant fibre. This can be obtained by étale coordinates of the smooth scheme atlas in which the divisor is a coordinate hyperplane. In particular this is a global proper family; it is not a construction of a smooth equivariant family through both fixed-locus types, which @prop:coble-enriques-maps-and-the-vhs excludes.

The open and the closed pieces are quasi-compact by the cited finite-type results for $\mathcal E^{\rm cov}$ and $\mathcal C^\#$; their union exhausts the underlying topological space. With local finite presentation this proves finite type. The infinite inertia of the boundary objects excludes quasi-separatedness, by @prop:coble-cover-stackification-dm. The tautological family and its involution descend with the diagrams in the definition, and the finite quotient by $j$ exists locally using a linearized ample bundle and glues by uniqueness, with invariants commuting with base change since $2$ is invertible. The quotient is flat over the base because its local rings of invariants are direct summands of base-flat rings. On the boundary, the equivariant contraction induces a contraction $S=X/\langle\iota\rangle\to Z/\langle j\rangle$, commuting with the two finite quotient maps, contracting exactly the branch curve $C$ of square $-4$ and an isomorphism elsewhere. Its structure-sheaf direct image is the structure sheaf, by taking invariants of $c_*\OO_X=\OO_Z$. At the singular point over an algebraically closed field, write the $A_1$ algebra as $k[[a,b]]^{\{\pm1\}}$ with coordinates $a^2,b^2,ab$; the sign on these coordinates is induced by multiplication of $(a,b)$ by a primitive fourth root of unity. Its quotient is therefore $k[[a,b]]^{\mu_4}$ for the scalar action, the cyclic quotient singularity $\frac14(1,1)$. Thus the quotient family is a global proper flat family of Enriques surfaces degenerating to the contraction of the Coble branch curve. No claim about a KSBA compactification beyond this one-node partial boundary is needed. This completes the algebraic construction.

:::


::: {.theorem #thm:coble-boundary-integral-vhs title="The universal integral anti-invariant VHS on the one-node boundary"}

Write $P=\mathcal P_{\CC}^{\rm an}$, $D=\mathcal D_{\CC}^{\rm an}$, $U=P\sm D$, and $i:D\hookrightarrow P$, $j:U\hookrightarrow P$. These are the analytifications of the algebraic stacks of @thm:coble-equivariant-one-node-boundary. Their analytic objects are the corresponding locally projective proper complex-space families with involution, and $D$ is equivalent to the actual analytic cover-retaining Coble stack. Let $f:\mathcal Z\to P$ be the universal singular-or-smooth K3 family, with involution $\tau$, and let $\mathbb T_U=\ker(\tau^*+\id\mid R^2 f_{U,*}\ZZ)$ be the universal integral anti-invariant system of actual Enriques covers. There is a canonical isomorphism of integral lattice local systems on $D$
$$
\mathbb T_{\Co}\ \simeq\ i^{-1}j_*\mathbb T_U .
$$
The right side is the extension across a transverse, unramified smoothing on the universal stack, followed by restriction to the boundary. In a nearby integral marking, its fibre is exactly $\delta^{\perp T_\En}$, where $\delta$ is the vanishing root (defined up to sign). The Hodge filtration is the limit of the filtration on the smoothing, and this isomorphism is an isomorphism with the Coble VHS. It respects all arrows, in particular inertia, and pulls back as a comparison of local systems and Hodge filtrations to arbitrary analytic Coble-cover families. No equivalence with a period quotient stack is implied.

:::

::: {.proof}

*Analytic comparison of the objects.* A locally projective family of proper complex spaces with an involution is, locally on its analytic base, embedded in a relative projective space by a power of an ample line bundle with the exchange linearization. The analytic relative Hilbert functor of projective schemes over $\CC$ is represented by the analytification of the algebraic Hilbert scheme: [Simpson, *Moduli of representations of the fundamental group of a smooth projective variety I*, Proposition 5.3](https://www.numdam.org/item/PMIHES_1994__79__47_0.pdf), which is a comparison of the flat coherent-quotient functors over analytic bases, not just of closed points. Applied to the structure-sheaf quotient, this represents the embedded flat family; the equivariant isomorphism data are represented by the graph Hilbert functor on the product, with both projections isomorphisms, and the composition and involution equations are preserved by analytification. Conversely the algebraic charts give analytic families, so these local identifications and descent on both sides prove the equivalence on objects and arrows, including nonreduced complex bases. Choosing the ample bundle only on a chart is sufficient, because the isomorphism graphs concern the unpolarized families. Smooth surjective algebraic atlases analytify to locally split covers, and the isomorphism comparisons identify their descent data. For a smooth Coble cover as in @def:coble-moduli-functor, local projectivity follows from the relative ample line construction in @thm:gamma-co-is-the-stack-monodromy; the quotient identification of @lem:involution-stack works also analytically (finite invariants and the local double cover equation). The comparison therefore applies to the actual analytic Coble stack, not just to analytifications of globally algebraic families. The inverse contraction/resolution constructions also agree with their analytic versions: in projective local charts they are the relative section Proj and the blowup of the intrinsic fixed ideal; the latter agrees by the Rees algebra construction, and its canonical inverse is unique. These comparisons identify the universal families.

*Integral specialization on the boundary.* All the following sheaves and their maps can be formed on étale analytic scheme charts and descend by their naturality for isomorphisms and pullbacks. Denote the resolved family on $D$ by $c:\mathcal X_D\to\mathcal Z_D$ and its smooth structure morphism by $g$. On a central fibre the map collapses precisely $R\simeq\PP^1$. Topologically $Z=X/R$, because the proper surjection is an isomorphism off the contracted curve. The long exact sequence for the pair $(X,R)$ gives
$$
0\to H^2(Z,\ZZ)\xrightarrow{c^*} H^2(X,\ZZ)
 \xrightarrow{\mathrm{res}} H^2(R,\ZZ)=\ZZ .
$$
Here injectivity follows from $H^1(R,\ZZ)=0$, and the image is the integral orthogonal complement of $[R]$, since the restriction is evaluation on the fundamental class of $R$. The identification is integral, with no projector dividing by two. The involution on $X$ fixes $R$ pointwise, so every anti-invariant class is orthogonal to $[R]$. Taking the integral kernel of $\tau^*+\id$ in this exact image therefore gives precisely $\mathbb T_{\Co}$ on the resolved fibre. Proper base change for sheaves on locally compact spaces ([@stacks-09V6]) applies to these proper analytic families, so the pullback on cohomology is a map of the corresponding sheaves with these fibre maps. In particular the anti-invariant part of $R^2 f_{D,*}\ZZ$ is a local system: the map to the smooth proper resolved-family local system is an isomorphism onto its anti-invariant part on every stalk.

Now work on a sufficiently small analytic polydisc of an étale atlas of $P$, at a point of $D$, with $D=(t=0)$ for a transverse coordinate $t$. At its unique node the equivariant analytic local equation is $xy-z^2=t$ with the three coordinates anti-invariant. Indeed one can lift local analytic coordinates by averaging, eliminate redundant equations by the implicit-function theorem and average the single defining equation as in the relative algebra calculation. The nondegenerate Hessian gives the analytic Morse change of coordinates with parameters; the change can be chosen odd. Explicitly the even equation minus its constant term is $v^{\rm t}Q(v,t,b)v$, where $Q$ is an even analytic symmetric matrix in the three variables $v$ and $b$ denotes the other base coordinates. After a linear parameter-dependent normalization of $Q(0,t,b)$, an analytic matrix square root near the identity gives an odd coordinate change reducing the equation to its constant quadratic form. The constant parameter is a local boundary equation with nonzero differential by @thm:coble-equivariant-one-node-boundary, and can itself be used as $t$. Thus this calculation concerns analytic families, not just their formal completions.

Pass temporarily to the cover $t=-u^2$. The ordinary simultaneous resolution of $xy=(z-u)(z+u)$ is the blowup of $(x,z-u)$: on its two charts one has respectively $z-u=xv$, $y=v(xv+2u)$ and $x=(z-u)w$, $z+u=wy$. These charts are smooth over the $u,b$ base. The blowup is an isomorphism except at the central node, since the ideal is invertible at every other point. Gluing to the original family off a neighbourhood of the node therefore gives a proper smooth family over the small $u,b$ polydisc, with central fibre the minimal resolution $X$. This is a simultaneous resolution of the underlying family, not a smooth equivariant family: extending the involution over it would contradict @prop:coble-enriques-maps-and-the-vhs(4). We use it only to trivialize the full integral cohomology local system over the simply connected polydisc. Proper base change and pullback along the resolution yield, under this trivialization, the specialization inclusion $H^2(Z,\ZZ)\to H^2(X,\ZZ)$ above, transported to every nearby fibre.

The vanishing sphere of the quadratic equation has square $-2$, and Picard--Lefschetz transport about $t=0$ on the full nearby K3 lattice is
$$s_\delta(v)=v+(v,\delta)\delta$$
([SGA 7 II, Exposé XIV, Théorème 3.2.11](https://grothendiecksga.com/read/sga7/en/14-3-2.html), the ordinary nondegenerate quadratic singularity in even complex dimension two). The involution is antipodal on the real vanishing sphere, as is seen after a complex linear change to a sum of three squares and taking $t$ positive real; its action on that sphere has degree $-1$. Hence $\delta$ lies in the integral anti-invariant lattice. Every specialized class from $H^2(Z,\ZZ)$ pairs to zero with the sphere: its restriction to the local Milnor fibre comes from the contractible cone neighbourhood of the central node, or equivalently the vanishing sphere is collapsed by specialization. In the simultaneous-resolution marking this specialization image is $[R]^\perp$ by the pair sequence. It follows that $\delta=\pm[R]$ in that marking, since its square is $-2$ and $[R]$ is primitive. Primitivity here follows also directly from square $-2$ in the integral even K3 lattice. Consequently the integral image of specialization is exactly $\delta^\perp$ in the full nearby lattice; there is no index or torsion correction. Its cup product is the cup product on $[R]^\perp$, since the smooth resolution family transports the integral intersection form.

The stalk of $j_*\mathbb T_U$ at such a boundary point is the invariants of the meridional monodromy on the punctured polydisc. The reflection formula identifies it with the integral kernel of pairing with $\delta$ in $\mathbb T_U$. The adjunction map
$$
R^2 f_*\ZZ\longrightarrow j_* R^2 f_{U,*}\ZZ
$$
on the atlas is the specialization map just computed on its boundary stalks (after the quadratic base change it is the map to the smooth resolution local system). It is equivariant for the involution on the singular and smooth families. Restriction to $D$ and passage to the anti-invariant kernels therefore identify $i^{-1}j_*\mathbb T_U$ with the anti-invariant part of $R^2 f_{D,*}\ZZ$, already identified by $c^*$ with $\mathbb T_\Co$. Both maps are intrinsic sheaf maps, so their isomorphism descends on overlaps of the charts, including the stabilizer arrows of the stack. The construction neither chooses an orientation of the vanishing root nor requires a global simultaneous resolution. For the Hodge filtration, the smooth proper simultaneous resolution extends the full weight-two Hodge filtration across $u=0$. Its central filtration on the orthogonal complement of $[R]$ is the Coble filtration, since $[R]$ is algebraic and the anti-invariant holomorphic two-form is the K3 form of the resolved central fibre. The meridional reflection is the identity on the orthogonal subsystem, and the identification at $u=0$ is independent of the two local simultaneous resolutions by the intrinsic specialization map. Thus the limiting filtration on that subsystem is exactly the Coble Hodge filtration, compatibly with descent. This proves the comparison as integral VHS, with the pairing and all arrows retained.

There is a necessary qualification about base change of the expression $i^{-1}j_*$. It is the expression on the universal transverse boundary; direct image from an open immersion does not commute with arbitrary base change. For example after $t=u^2$ the meridional monodromy on the full nearby system is trivial, and its invariants then include the vanishing root. Restriction of the universal comparison to any family on the boundary is by pullback of the boundary local systems, not by forming an open direct image from the empty open of that family. For a ramified transverse smoothing the specialization image is still $\delta^\perp$ (as computed by simultaneous resolution), not the larger group of invariants of the ramified meridian. This is why the universal comparison must use the intrinsic contraction and specialization map. The algebraic contraction and resolution do commute with arbitrary base change by the preceding theorem; the integral VHS statement is over $\CC$, and does not assert the existence of an integral Betti local system over $S_0$.

:::


::: {.corollary #cor:coble-one-node-boundary-degree-two title="The numerical degree-two label on the one-node boundary"}

The construction of @thm:coble-equivariant-one-node-boundary admits a numerical degree-two refinement: add a section of the relative Picard sheaf of the singular-or-smooth K3 family which is invariant under the involution, nef on the geometric fibres and of square four. The resulting morphism of stacks to $\mathcal P$ is representable and étale (not asserted quasi-compact here). Its boundary is the Coble-cover problem with the numerical nef class $h\in K_S^\perp$, $h^2=2$, retained. On the classical locus over $\CC$ this is exactly @def:coble-family-degree-two, with no choice of an ample lift, a plane presentation or a decomposition into isotropic classes. The free locus consists of degree-two numerically nef-polarized Enriques covers, with the label taken modulo the canonical torsion line on the quotient. Each boundary object admits a transverse smoothing with its numerical label retained, and @thm:coble-boundary-integral-vhs pulls back to its universal anti-invariant VHS.

:::

::: {.proof}

For any scheme chart of $\mathcal P$, the structure sheaf of the universal family has direct image $\OO_Y$ universally, by the fibre cohomology and proper flat base change. The relative Picard functor is the fppf sheafification of line-bundle classes, represented by an algebraic space by [@stacks-0D24], and locally of finite presentation by the relative Picard stack construction. The fixed subsheaf under the involution is represented by the equalizer. It is étale over the base: for square-zero thickenings the ordinary line-bundle obstruction of an invariant class lies in the invariant part of $H^2(\OO)$ with the base ideal as coefficients, which vanishes by the eigenspace computation in @thm:coble-equivariant-one-node-boundary. The relative first cohomology vanishes as well, so the extension of the class is unique locally. These are computations for relative classes, not for bundles with a fixed trivialization; locally one represents the class by a line bundle and may choose a linearization as in the proof of that theorem. Thus existence and uniqueness descend and the fixed relative Picard functor is formally étale, hence étale.

The square and the choice of positive component (positive pairing with a relatively ample bundle) are locally constant conditions on the fixed relative Picard functor: the pairings follow from the fibrewise Euler characteristics of tensor products by surface Riemann--Roch, using the crepant rational resolution on a nodal fibre, or directly from the Hilbert polynomials. Nefness on the positive-square component is open here; we give the bound needed for this assertion, so no openness of nefness for arbitrary surface families is assumed. Work locally on a Noetherian projective chart with a relatively very ample bundle $A$ and the invariant line class $L$ represented by a line bundle. On a geometric fibre use its smooth K3 resolution when singular, and denote the pullbacks also by $A,L$. Write $s=A^2$, $q=L^2=4$, $a=L\cdot A>0$, and $L=(a/s)A+w$ with $w\perp A$. If an integral curve of the original fibre violates nefness, its strict transform $C$ satisfies $L\cdot C<0$, $d=A\cdot C>0$. The Hodge index theorem forces $C^2<0$: a nonnegative-square class with positive $A$-pairing is in the same closed positive cone as $L$ and pairs nonnegatively with it. Adjunction on the smooth K3 gives $C^2\ge-2$ and hence $C^2=-2$. Put $C=(d/s)A+v$. The negative-definite Cauchy--Schwarz inequality on $A^\perp$ gives
$$
a^2d^2/s^2<( -w^2)(2+d^2/s),
\qquad\text{hence}\qquad
q d^2<2s(-w^2).
$$
The upper bound depends only on locally constant intersection numbers. In the projective embedding by $A$ the violating integral curve thus has bounded degree, and bounded arithmetic genus: for an integral projective curve of degree $d$ a general plane projection is birational onto a plane curve of degree $d$ (or the curve already lies in a plane or line); the finite birational map and the normalization exact sequence give $0\le p_a\le(d-1)(d-2)/2$ for $d\ge2$, with $p_a=0$ for $d=1$. Thus only finitely many curve Hilbert polynomials occur. In each of the corresponding proper relative Hilbert schemes the locus of subschemes with negative $L$-degree is open and closed, since the degree is the difference of the Euler characteristics before and after twisting by $L$. Its image is closed. Such a subscheme, even if reducible or nonreduced, has an integral one-dimensional component of negative $L$-degree, by additivity on the associated one-cycle. Conversely every violating integral curve occurs in one of these images. Their union is the non-nef locus. This proves openness, including at the nodal fibres, and shows that the numerical refinement is an open subfunctor of the étale fixed Picard functor with the specified square. In particular it has the algebraic and Deligne--Mumford properties locally of finite presentation over $S_0$. The argument is local on the base and extends by finite-presentation approximation; it does not give a global boundedness theorem for these nef labels.

We verify the boundary identification on families. Write $c:X\to Z$ for contraction and $\pi:X\to S$ for the double cover. For any line bundle $M$ on $X$ of degree zero along the exceptional curve, $M$ descends uniquely to $Z$. For this, on the projective chart in the contraction proof, use $M+mL$ in place of $mL$ in the same successive exact sequences (here $L=2A+dR$ is the contracting bundle of that proof). The starting sheaf $M+m(L-R)$ is relatively generated and has higher cohomology zero for large $m$; its successive restrictions still have degrees $2a$. Hence $M+mL$ is generated and its restriction to $R$ is pulled back from the base. A section generating this bundle on a contracted fibre trivializes it on the inverse image of a neighbourhood of its image, by properness applied to its zero scheme. The transition functions descend by $c_*\OO_X=\OO_Z$; outside the contracted section there is already an isomorphism. Subtract a sufficiently divisible $mL$, which is pulled back from a line bundle on $Z$ by the section Proj construction. Uniqueness follows from the projection formula and $c_*\OO_X=\OO_Z$, and gives compatibility with base change and descent of relative classes. Conversely pullback of a line bundle on $Z$ has degree zero on $R$.

An invariant relative class on $X$ can be represented locally on the base by an invariant line with linearization: an isomorphism with its involutive pullback exists locally by the relative class condition, and the square is a unit from the base; an étale square root normalizes the square to one. Choose the sign of this linearization to make it trivial on the fibres of the line along the fixed curve $R$. The sign is constant on each connected rational fibre, hence locally constant on the base. Such a line descends along $\pi$: near a fixed point average a local generator to obtain an invariant generator (its value is nonzero because the stabilizer acts trivially on that fibre of the line); away from the fixed locus ordinary descent for the étale double cover applies. This is descent of a line bundle, not division of its Chern class by two. On the quotient the relative class is unique: if its pullback is trivial on a geometric fibre, the norm makes its square trivial, and the Picard group of the rational surface is torsion-free. In a family a class trivial on each fibre is a base line class by cohomology and base change and evaluation (or the unramified relative Picard functor of the rational family). Hence an invariant square-four class of $Z$ corresponds uniquely to a class $h$ on $S$ via $c^*$ and $\pi^*$. Since $\pi^*K_S=-[R]$, the degree-zero condition along $R$ gives $h\cdot K_S=0$, and the projection formula gives $(\pi^*h)^2=2h^2=4$. Nefness is equivalent under finite surjective pullback and the contraction, again by the projection formula on curves. Conversely a nef $h$ of square two perpendicular to $K_S$ pulls back to a degree-zero class on $R$ and so descends along $c$. All these maps are natural on equivariant isomorphisms and on base changes of relative classes. The numerical class on the rational family over a complex base is precisely the relative Picard class: $H^1(\OO_S)=H^2(\OO_S)=0$ identifies the relative Picard sheaf with the integral second-cohomology lattice by the exponential sequence and local base change; the local line-bundle realization can equivalently be compared to the algebraic relative Picard functor by the projective coherent-quotient comparison of Simpson, Proposition 5.3, cited in @thm:coble-boundary-integral-vhs. This gives the analytic degree-two identification, restricting to the classical locus stipulated in @def:coble-family-unpolarized.

On a free fibre the same linearization and descent argument applies without the fixed-locus sign condition, and the two signs differ by the canonical torsion line on the Enriques quotient. Thus the descended datum is its numerical polarization (the torsion line makes no difference to it), and the square again halves. The morphism of the numerical refinement to $\mathcal P$ being étale, the boundary remains a relative Cartier divisor and the transverse smoothing construction lifts with the numerical label. Finally the universal family of the refinement is the pullback of the family already constructed; the specialization and the integral kernels in @thm:coble-boundary-integral-vhs pull back as stated there. In particular the invariant numerical label does not alter the anti-invariant lattice system.

:::

::: {.remark #rmk:dm-route-through-ae22-fails title="The Deligne--Mumford property and the involution comparison"}
The analytic period construction of [@AE22, §2C] by itself supplies no algebraic Deligne--Mumford assertion. The actual algebraic proof is @prop:coble-cover-stackification-algebraic and @prop:coble-cover-stackification-dm, and @lem:involution-stack transports these properties across the relative equivalence. The infinite discrete stabilizer of an unnodal Coble surface does not contradict an unramified diagonal, but excludes a quasi-compact diagonal.
:::

::: {.proposition #prop:coble-stack-as-quotient title="The classical Coble substack as the quotient of $\bar B$ by the plane-model groupoid"}

Let $\mcM^{\mathrm{cl}}_\Co$ be the full substack of $\mcM_\Co$ on the classical objects of @def:coble-family-unpolarized. Let $\varphi$ be the morphism forgetting the unlabelled plane presentation. Then $\varphi\colon\bar B\to\mcM_\Co$ is smooth, and its restriction to $\mcM^{\mathrm{cl}}_\Co$ is a smooth cover. Consequently
$$
\mcM^{\mathrm{cl}}_\Co\ \cong\ \qty[\bar B\big/R],\qquad R=\bar B\times_{\mcM^{\mathrm{cl}}_\Co}\bar B,
$$
where the groupoid $R\rightrightarrows\bar B$ is the *plane-model groupoid*: its objects over $Y$ are pairs of plane presentations of one family of Coble surfaces, its morphisms the isomorphisms of such pairs, and the two maps to $\bar B$ are the two projections.
:::

::: {.proof}

*Smoothness.* At $b=(Z;p_1,\dots,p_{10})\in V$ the $\PGL_3$-stabilizer is trivial (@lem:d2-plane-sextic-freeness(2)). Grivaux's configuration space $\mathfrak S_{10}$ of ordered, possibly infinitely near, ten-tuples carries the family $\mathfrak X_{10}$ of blowups, and $\mathfrak X_{10}$ is a complete deformation at every point of the locus $\mathfrak S_{10}^{\dagger}$ where $\PGL_3$ acts freely [@Gri18, Prop. 3.1]. Thus every deformation of the surface $S_b$ is locally the pullback of $\mathfrak X_{10}$ along a map to $\mathfrak S_{10}$ through the configuration $(p_1,\dots,p_{10})$. After shrinking the base, that map factors through the locus of ten distinct points.

Now let a family of $\mcM_\Co$ restrict at a point to $S_b$, and take the local map supplied by completeness. On every fibre the blowup canonical formula gives $-2K=6H-2\sum_iE_i$ (@prop:canonical-class-of-blowup), so the anti-bicanonical divisor is the proper transform of a plane sextic having multiplicity at least two at the ten blown-up points. Its ten Hessians are nonzero at the centre, hence remain nonzero nearby; smoothness away from those points and irreducibility of the proper transform likewise hold because the relative anti-bicanonical curve is a single smooth curve. The nearby fibres therefore give points of $V$, with the ten blown-up points as ordered nodes. Pulling back @lem:d2-unpolarised-family(2) recovers the surface, and its canonical anti-bicanonical double cover and involution recover the rest of the object. This local lifting of every object and of its square-zero deformation diagrams is exactly the versality criterion for smoothness of the classifying morphism. Every geometric point of the classical substack has a presentation by definition, and the local deformation lifting just proved yields such a presentation after a base change along a smooth cover. Thus the restriction is a smooth cover. No general-position or unnodal hypothesis enters this argument.

*The quotient.* A stack is the quotient of any smooth cover by its Čech groupoid; applied to $\varphi\colon\bar B\to\mcM^{\mathrm{cl}}_\Co$ this gives the display with $R$ the fibre product. Effective descent identifies a family with compatible descent data on a smooth cover, and the descent isomorphisms are exactly the arrows in the indicated groupoid.
:::

::: {.remark #rmk:coble-automorphisms-infinite title="The automorphism groups of Coble surfaces: infinite at the unnodal objects, finite at some nodal ones, and what that decides about the stack"}

The finiteness input that @rmk:d2-involution-moduli-of-ae22 asked for fails at the unnodal objects and holds at some nodal ones, so the automorphism group is not one group along $\mcM_\Co$.

1. *Unnodal objects: infinite.* [@CD12, Theorem 3.5]: "Let $X$ be an unnodal Coble surface. Then $\mathrm{Aut}(X)^*$ contains the subgroup of $W_X$ which is isomorphic to $W_{10}(2):=\theset{w\in W_{10}: w(v)-v\in 2\mathbb{E}_{10}\ \text{for all } v\in\Pic(X)}$ under the natural identification of $W_X$ with $W_{10}$." Here a Coble surface is one with $K_X^2=-1$ and $\abs{-2K_X}$ an irreducible curve [@CD12, §3], which holds for every object of $\mcM_\Co$ (@thm:coble-smooth-antibicanonical-is-a-plane-blowup(1)). [@CD12, Remark 3.6]: $W_{10}(2)$ is normal in $W_{10}$ with finite quotient $O^+(10,\bF_2)$; [@CD12, Remark 3.11]: "for a general Coble surface in moduli sense, the group of automorphisms is isomorphic to $W_{10}(2)$." Independently of [@CD12], @lem:coble-automorphism-group-is-infinite gives an element of infinite order in the image of $\Aut(S)$ in $\Orth(\Pic(S))$ at every unnodal classical $S$. Such objects exist over $\CC$, and every nonempty open substack of $\mcM_\Co$ contains one: by @thm:coble-classical-substack-is-open-dense-and-proper(3) the objects with $\Pic(X)^-=0$ are dense in the local family through any object, and by @thm:coble-classical-substack-is-open-dense-and-proper(1) such an object lies outside $\mcN\union\mcT$, so it has no $(-2)$-curve and is classical.
2. *Some nodal objects: finite.* Finiteness is proved before any appeal to Table 2 by @lem:kondo-exhibited-graph-finiteness: the complete graphs $\Gamma_{\mathrm I}$ of [@Kon21, Example 4.1, Example 4.3] and $\Gamma_{\mathrm{II}}$ of [@Kon21, Example 4.5] are finite non-degenerate graphs of $(-2)$-vectors in the signature-$(1,9)$ Coble--Mukai lattice, have no $m$-tuple lines with $m\ge3$, and have every connected parabolic subdiagram contained as a component in one of rank $8$. Vinberg's criterion [@Kon21, Theorem 2.3] hence makes $W(\Gamma)$ of finite index; since $W(\Gamma)\subseteq W(S)$, [@Kon21, Proposition 3.5] makes $\Aut(S)$ finite, after which Proposition 3.7 proves completeness. Only with that proof in hand do I use [@Kon21, Theorem 1.1]: "Coble surfaces with finite automorphism group in characteristic $p\neq2$ are classified as in the following Table 2. Each type is unique." The rows of [@Kon21, Table 2] with $p$ "any" are type I with $n=1$ and $\Aut(S)=\mathrm{D}_8$, type I with $n=2$ and $\mathrm{D}_8$, and type II with $n=1$ and $S_4$, $n$ being the number of boundary components. For $n=1$ a Coble surface in the sense of [@Kon21, §1] is a rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{B_1}$, $B_1$ a nonsingular rational curve, so it satisfies the fibre condition of @def:coble-surface-family, and it exists over $\CC$ ([@Kon21, Example 4.3, Proposition 4.4] for type I, "$\mathrm{Aut}(S)$ isomorphic to the dihedral group $\mathrm{D}_8$ of order 8"; [@Kon21, Example 4.5, Proposition 4.6] for type II, "$\mathrm{Aut}(S)\cong S_4$"). So these two surfaces are objects of $\mcM_\Co$ over $\CC$ with finite automorphism group. Both are nodal: for $n=1$ all twelve vertices of their dual graphs are $(-2)$-curves [@Kon21, §6, cases (1) and (2)]. The type I surface is not classical: its dual graph contains a parabolic subdiagram $\tilde E_8$ of $(-2)$-curves [@Kon21, §6, case (1)], hence an $E_8$-configuration, and @prop:coble-e8-configuration-excludes-ten-distinct-centres applies. Whether the type II surface is classical is not settled here.
3. *The established stack properties and the obstruction to separation.* The algebraic cover stack $\mathcal K$ and surface stack $\mathcal C$ are Deligne--Mumford, smooth of dimension nine and of finite type over $\CC$ by @rmk:coble-moduli-functor-five-clauses(3)--(4). The cover-retaining model over $\Spec\ZZ[1/2]$ has these properties by @prop:coble-cover-stackification-algebraic, @prop:coble-cover-stackification-dm and @thm:coble-stackification-smooth-finite-type. Here Deligne--Mumford means that the diagonal is unramified, equivalently that an étale scheme atlas exists [@stacks-03YO; @stacks-04YW; @stacks-06N3]; it does not impose quasi-compactness of the diagonal.

   At an unnodal complex object the automorphism algebraic space is infinite and discrete. For the cover this is proved in @prop:coble-cover-stackification-dm using $H^0(X,T_X)=0$ and the lifting of surface automorphisms; for the surface it follows by quotienting the finite deck subgroup. This automorphism space is the base change of the diagonal along the pair consisting of that object twice. An infinite discrete algebraic space over $\CC$ is not quasi-compact, so neither diagonal is quasi-compact. The same argument applies to every nonempty open substack, since (1) places an unnodal object in it. These stacks are therefore neither quasi-separated nor separated [@stacks-04YW, (3)--(4)].

   The example $B\ZZ$ explains why this obstruction does not contradict the proved Deligne--Mumford and finite-type properties. The constant group scheme $\ZZ_\CC$ is étale and locally of finite presentation; its classifying stack is algebraic [@stacks-06PL], with the étale atlas $\Spec\CC\to B\ZZ$. This stack is quasi-compact and locally of finite type, hence of finite type, although its diagonal has the non-quasi-compact fibre $\ZZ_\CC$. Thus the former inference from infinite discrete inertia to failure of local finite type or of the Stacks Project Deligne--Mumford property was false.

4. *Departure.* (1) contradicts the expectation recorded in @rmk:d2-involution-moduli-of-ae22 that the subgroup of $\Orth(\Pic(S_b))$ generated by the $45$ Bertini involutions is finite, at the unnodal objects. An earlier form of this remark stated that the automorphism group is infinite at every object and is $W_{10}(2)$ for every Coble surface; [@CD12] states the first for unnodal surfaces and the second for a general one, and (2) gives objects at which both fail.
:::

::: {.remark #rmk:coble-labelled-versus-unlabelled title="Four distinct marking and polarization problems"}
1. Full cohomological marking of a cover retains the chamber and the involution; its fine analytic space is $N_\Co=M_\rho$ of @thm:coble-atlas. It has no automorphisms preserving the full marking.
2. Marking only the primitive invariant lattice $M$ is a different problem. Its actual quotient is by the subgroup fixing $M$ pointwise, acting on the **marked space**, not necessarily on a period domain alone. The deck automorphism fixes $M$ and acts as $-\id_T$. An invariant-marked family need not have a nodal plane presentation. See @thm:coble-chamber-stack-presentations and @prop:coble-quotient-presentation.
3. A choice of a nodal plane model with its ordered nodes fixes eleven actual classes. The chosen family over the effective parameter space $B$ is not its universal moduli stack: the cover-retaining groupoid has at least the deck automorphism, whereas a point of the space $B$ has trivial automorphism group. Forgetting plane data is not representable by a finite cover of the unmarked stack (@thm:coble-finite-stack-cover-obstruction). The nodal plane presentations are treated in @thm:gamma-co-is-stable.
4. Forgetting all auxiliary marking but retaining the involution gives the actual stack $\mcM_\Co$; retaining only the numerical degree-two class gives the distinct stack $\mcM_{\Co,2}$. Their monodromies are respectively $\Orth^+(T)$ and $R_{\gent}\cap\Orth^+(T)$ (@thm:gamma-co-is-the-stack-monodromy). Neither group gives the inertia of the respective stack by taking just the stabilizer of a period point (@thm:coble-chamber-stack-presentations). Infinite inertia on the unnodal locus gives a non-quasi-compact diagonal for the algebraic stackification; it is nevertheless Deligne--Mumford in the sense proved in @prop:coble-cover-stackification-dm.
:::

::: {.lemma #lem:period-stabiliser-finite title="The stabiliser of a period point in the orthogonal group of the lattice is finite"}

Let $T$ be a lattice of signature (@def:signature) $(2,n)$ and $P\subset T\tensor\RR$ a positive definite (@def:definiteness) $2$-plane (a point of $\bD(T)$). Then
$$
\Stab_{\Orth(T)}(P)=\theset{g\in\Orth(T)\mid g(P)=P}
$$
is finite.
:::

::: {.proof}

An isometry of $T$ acts on $T\tensor\RR$ preserving the form, and $\Orth(T)$ is a discrete subgroup of the Lie group (@def:group) $\Orth(T\tensor\RR)$: a neighbourhood of the identity in the latter contains no non-identity lattice isometry, because such an isometry would move some lattice vector by less than its length. An element of the stabiliser preserves $P$ and therefore its orthogonal complement $P^{\perp T\tensor\RR}$, which is negative definite (@def:definiteness) of dimension $n$; so the stabiliser maps to the compact group $\Orth(P)\times\Orth(P^{\perp})$, injectively, because an isometry fixing $P$ and $P^{\perp}$ pointwise is the identity. The matrices in this compact group have bounded entries in an integral basis, so its integral subgroup is finite. So it is finite.
:::

A statement that a moduli stack *is* the period domain, or a quotient of it by a group of isometries, is a statement about automorphism groups, and an equivalence of stacks would have to match the automorphism group of each object with that of its image. The two sides are computed on this page: every point of $U$ has a finite stabiliser in $\Orth(T_\Co)$ (@lem:period-stabiliser-finite), while an unnodal classical Coble surface has an infinite automorphism group (@lem:coble-automorphism-group-is-infinite(3)). One such surface, read as an object of $\mcM_\Co$, therefore refutes the unmarked statement of research#802. The eleven-class-labelled stack $\mcM^{\mathrm{lab}}_\Co$ of @rmk:coble-labelled-versus-unlabelled is a further object, and it is not the space $U$; that is a statement about the labelled stack alone and not about the $\varphi$-marked datum of @def:marked-coble-cover, which @rmk:what-the-marked-isotropy-is(3) leaves undecided.

::: {.lemma #lem:automorphism-group-under-an-equivalence title="An equivalence of categories carries an automorphism group isomorphically onto the automorphism group of the image"}

Let $F\colon\mca\to\mcb$ be an equivalence of categories, that is a functor admitting a quasi-inverse $G$ [@stacks-001J, Definition 4.2.17], and let $x$ be an object of $\mca$. Then
$$F\colon\Aut_{\mca}(x)\too\Aut_{\mcb}(Fx),\qquad f\longmapsto F(f),$$
is an isomorphism of the automorphism groups of @def:endomorphism-monoid.
:::

::: {.proof}

Let $\eta\colon\id_\mca\isoto G\circ F$ and $\epsilon\colon F\circ G\isoto\id_\mcb$ be natural isomorphisms, which exist by [@stacks-001J, Definition 4.2.17]. Since $F$ is a functor, $F(\id_x)=\id_{Fx}$ and $F(f\circ g)=F(f)\circ F(g)$, so $f\mapsto F(f)$ is a homomorphism of the monoids $\Hom(x,x)\to\Hom(Fx,Fx)$, and it carries units to units, hence restricts to the groups $\Aut$ of @def:endomorphism-monoid.

*Injectivity.* Let $f\colon x\to x$ with $F(f)=\id_{Fx}$. Then $GF(f)=\id_{GFx}$, and naturality of $\eta$ at $f$ reads $GF(f)\circ\eta_x=\eta_x\circ f$; so $\eta_x\circ f=\eta_x$, and $f=\id_x$ because $\eta_x$ is an isomorphism.

*Surjectivity.* Let $h\colon Fx\to Fx$ be an automorphism and put $f\definedas\eta_x^{-1}\circ G(h)\circ\eta_x$, an automorphism of $x$. Then
$$F(f)=F(\eta_x)^{-1}\circ FG(h)\circ F(\eta_x).$$
Put $\sigma\definedas\epsilon_{Fx}\circ F(\eta_x)\in\Aut_{\mcb}(Fx)$. Cancelling $F(\eta_x)$ and using naturality of $\epsilon$ at $h$, which reads $\epsilon_{Fx}\circ FG(h)=h\circ\epsilon_{Fx}$, gives
$$\sigma\circ F(f)\circ\sigma^{-1}=\epsilon_{Fx}\circ FG(h)\circ\epsilon_{Fx}^{-1}=h.$$
So $F(f)=\sigma^{-1}\circ h\circ\sigma$, and as $h$ runs over $\Aut_{\mcb}(Fx)$ so does $\sigma^{-1}\circ h\circ\sigma$. Hence the image of $\Aut_{\mca}(x)$ is all of $\Aut_{\mcb}(Fx)$, and $F$ is a bijection there.

:::

::: {.proposition #prop:no-identification-with-the-period-domain title="The unmarked Coble stack is not a quotient of the period domain by a group of isometries, and the eleven-class-labelled stack is not the period domain"}

Let $\bD\definedas\bD(T_\Co)^+$ be the period domain of @def:type-iv-period-domain, let $Z$ be the $(-2)$-arrangement of @prop:the-coble-locus-in-the-period-domain and put $U\definedas\bD\sm Z$. Let $\mcM^{\mathrm{lab}}_\Co$ be the marked stack of @rmk:coble-labelled-versus-unlabelled and $\mcM_\Co$ the stack of @def:coble-moduli-functor. Then:

1. *Automorphisms in a quotient of $U$ are finite, and those of $U$ are trivial.* Let $G\iscontainedin\Orth(T_\Co)$ be a subgroup and let $[U/G]$ be the quotient stack of [@Noo05, Definition 3.3]. For a point $\tilde x\in U$ the automorphism group (@def:endomorphism-monoid) of the object $(\tilde x)$ of $[U/G]$ over a point is the stabiliser
$$G_{\tilde x}=\theset{g\in G\mid g\tilde x=\tilde x}$$
of @def:group-orbit, which is contained in $\Stab_{\Orth(T_\Co)}(\tilde x)$ and is therefore **finite** (@lem:period-stabiliser-finite). For $G=1$ the statement reads: the stack represented by the space $U$ has trivial automorphism group at every object.

2. *The eleven-class-labelled stack is not $U$.* $\mcM^{\mathrm{lab}}_\Co$ is not equivalent to the stack represented by $U$. "The covering involution $\iota$ is a nontrivial automorphism of every labelled object" (@rmk:coble-labelled-versus-unlabelled(2)), so the automorphism group of every object of $\mcM^{\mathrm{lab}}_\Co$ contains $\theset{\id,\iota}\cong\ZZ/2$, whereas by (1) every object of the stack represented by $U$ has automorphism group $\theset{\id}$; an equivalence would identify the two (@lem:automorphism-group-under-an-equivalence). This clause is a statement about the objects of $\mcM^{\mathrm{lab}}_\Co$, whose marking is the eleven classes, and it is not a statement about the $\varphi$-marked covers of @def:marked-coble-cover; see @rmk:what-the-marked-isotropy-is(3).

3. *The unmarked stack is not a quotient of $U$ by isometries.* For **no** subgroup $G\iscontainedin\Orth(T_\Co)$ is $\mcM_\Co$ equivalent to $[U/G]$; in particular this fails for $G=\widetilde\Orth^+(T_\Co)$ of @def:gamma-co-groups(3), so no equivalence of the kind research#802 assumes exists at which the identification $G=\widetilde\Orth^+(T_\Co)$ could be read off. One object suffices, and the witness is an unnodal classical Coble surface $S_0$ over $\CC$, the blow-up of $\PP^2$ at the ten nodes of an irreducible sextic with no $(-2)$-curve, with its $\mathrm{K3}$ double cover and covering involution. It is an object of $\mcM_\Co$ over a point (@def:coble-moduli-functor, @lem:d2-unpolarised-family(1)), and one exists (@rmk:coble-automorphisms-infinite(1)). Its automorphism group in $\mcM_\Co$ is infinite: $\Aut(S_0)$ is infinite by @lem:coble-automorphism-group-is-infinite(3), and by [@CD12, Theorem 3.5], whose hypothesis is "Let $X$ be an unnodal Coble surface" and whose conclusion is that $\mathrm{Aut}(X)^*$ contains $W_{10}(2)$; and the automorphism group of the object surjects onto $\Aut(S_0)$ (@rmk:d2-involution-moduli-of-ae22). By (1) every object of $[U/G]$ over a point has finite automorphism group. An equivalence would identify the two by @lem:automorphism-group-under-an-equivalence.

:::

::: {.proof}

1. By @lem:action-groupoid-fibre-product the quotient stack $[U/G]$ is presented by the action groupoid, whose objects over a space $W$ are the continuous maps $W\to U$ and whose morphisms $x\to y$ are the pairs $(g,x)$ with $g\colon W\to G$ locally constant and $y=gx$. Over a point $W=\mathrm{pt}$ the objects are the points $\tilde x\in U$ and the endomorphisms of $\tilde x$ are the pairs $(g,\tilde x)$ with $g\tilde x=\tilde x$, that is the elements of $G_{\tilde x}$; composition is multiplication in $G$, so $\Aut(\tilde x)=G_{\tilde x}$ (@def:endomorphism-monoid). Since $G\iscontainedin\Orth(T_\Co)$ and $\tilde x$ is a positive definite $2$-plane in $T_\Co\tensor\RR$ (@def:type-iv-period-domain), $G_{\tilde x}\iscontainedin\Stab_{\Orth(T_\Co)}(\tilde x)$ is finite (@lem:period-stabiliser-finite); and $\bD(T_\Co)$ is of signature $(2,9)$ (@prop:coble-period-domain(2)), so that lemma applies to it. For $G=1$ the group $G_{\tilde x}$ is trivial.

2. This is (1) with $G=1$ and @rmk:coble-labelled-versus-unlabelled(1), whose clause counts $\iota$ as an automorphism of the labelled object because a labelling records the eleven classes and $\iota$ preserves each of them, and @lem:automorphism-group-under-an-equivalence, applied to the equivalence of the two stacks restricted to their fibre categories over a point. The marking used is the eleven classes of $\mcM^{\mathrm{lab}}_\Co$; on a $\varphi$-marked cover of @def:marked-coble-cover the involution is not an automorphism, $\varphi\circ\iota^*\circ\varphi^{-1}=\rho\neq\id$ (@def:marked-coble-cover), so nothing here decides a stack built on that marking.

3. *The witness is an object.* By @thm:coble-classical-substack-is-open-dense-and-proper(3) there are objects $S_0$ of $\mcM_\Co$ over $\CC$ with $\Pic(X)^-=0$, and by @thm:coble-classical-substack-is-open-dense-and-proper(1) such an $S_0$ lies outside $\mcN\union\mcT$: it has no $(-2)$-curve, and every birational morphism $S_0\to\PP^2$ is the blow-up of the ten ordinary nodes of an irreducible sextic. So $S_0$ is unnodal and classical, and it is the object of @lem:d2-unpolarised-family(1) at that sextic. *Its automorphism group is infinite.* @lem:coble-automorphism-group-is-infinite(3) applies to it, and so does [@CD12, Theorem 3.5], a Coble surface there being one with $K^2=-1$ and $\abs{-2K}$ an irreducible curve [@CD12, §3], which @thm:coble-smooth-antibicanonical-is-a-plane-blowup(1) gives. The automorphism group of the object maps onto $\Aut(S_0)$, with kernel $\theset{\id,\iota}$ (@rmk:d2-involution-moduli-of-ae22), so it is infinite. In $[U/G]$ every automorphism group over a point is finite by (1). @lem:automorphism-group-under-an-equivalence then excludes an equivalence, for every subgroup $G$ of $\Orth(T_\Co)$, and $\widetilde\Orth^+(T_\Co)$ is one. Only this one object is used; the automorphism groups of other objects of $\mcM_\Co$ can be finite (@rmk:coble-automorphisms-infinite(2)), which does not affect the argument.

:::

::: {.remark #rmk:what-the-marked-isotropy-is title="What the page does prove about the isotropy of the eleven-class-labelled stack, and the two statements that stand beside the refutation"}

1. The invariant-marked problem has finite nontrivial inertia, including the deck involution (@rmk:coble-labelled-versus-unlabelled(1)). On the Picard-general locus with trivial projective period stabilizer, the inertia is exactly the deck sign by @thm:gamma-co-labelled-equality. This does not imply an equivalence of stacks over a larger period locus; @thm:coble-chamber-stack-presentations(3) gives a chamber obstruction even with the invariant marking retained. Full K3 markings, in contrast, have trivial inertia by cohomological faithfulness [@AE25, Theorem 3.4].

2. *The coarse space is not the stack.* @rmk:d2-routes-for-the-equality records that "the identification of $H$ with $(\bD(T_\Co)-Z)/G$ for an explicit $G$ is *equivalent* to the equality", $H$ being the labelled base $B$ of @def:coble-family-unpolarized(3); that is a statement about the space $H$ and a quotient space, both of which have trivial automorphism groups as stacks, and it is neither implied by nor implies clauses (2)--(3) of @prop:no-identification-with-the-period-domain. Passing to a coarse space is not one of the two equivalences research#802 states, and it is not put in their place here.

3. *Which marking.* Two markings occur in the volume, and they are different data. The first is the eleven classes $e_0,\dots,e_{10}$ of @rmk:coble-labelled-versus-unlabelled, which are part of the objects of $\mcM^{\mathrm{lab}}_\Co$; clause (2) is a statement about those objects. The second is the isometry $\varphi\colon H^2(X,\bZ)\isoto\lkt$ of @def:marked-coble-cover, and $\iota$ does not preserve it: $\varphi\circ\iota^*\circ\varphi^{-1}=\rho\neq\id$ (@def:marked-coble-cover), so $\iota$ is not an automorphism of a $\varphi$-marked cover and the argument of clause (2) does not apply to that datum. No statement is made here about a stack built on it.
:::

::: {.lemma #lem:relabelling-discriminant-action title="A relabelling acts on $T_\Co$ by the conjugate of the permutation, and never trivially"}

Let $M=\generators{e_0,\dots,e_{10}}=\pi^*\Pic(S_b)\cong\generators{2}\oplus\generators{-2}^{\oplus10}$ be the span of the eleven classes of @lem:d2-local-system(2) and $T_\Co=M^{\perp\lkt}$ (@lem:d2-local-system(3), @prop:coble-period-domain(1)--(2)), and let $\gamma\colon A_M\isoto A_{T_\Co}(-1)$ be the gluing isometry of @lem:coble-discriminant-actions-conjugate. Let $\sigma$ be a permutation of $e_1,\dots,e_{10}$ fixing $e_0$, read as an isometry of $M$, and let $\Theta=\gamma\bar\rho_M(\mathfrak S_{10})\gamma^{-1}\le\Orth(q_{T_\Co})$ be the group of @prop:gamma-co-geometric-bound(2). Then:

1. $[L_{\mathrm{K3}}:M\oplus T_\Co]=2^{11}$, and no isometry of $L_{\mathrm{K3}}$ restricts to $\sigma$ on $M$ and to the identity on $T_\Co$ unless $\sigma=\id$: the pair $(\sigma,\id_{T_\Co})$ is an isometry of the proper sublattice $M\oplus T_\Co$ which fails the compatibility condition of @cor:lifting-unimodular.
2. $\sigma$ does extend to an isometry $g_\sigma\in\Orth(\lkt)$, and the class of $\restrictionof{g_\sigma}{T_\Co}$ in $\Orth(T_\Co)/\widetilde\Orth(T_\Co)$ does not depend on the extension. The resulting map
$$\mathfrak S_{10}\too\Orth(T_\Co)/\widetilde\Orth(T_\Co)\iso\Orth(q_{T_\Co}),\qquad \sigma\longmapsto \gamma\,\bar\rho_M(\sigma)\,\gamma^{-1}$$
is an injective homomorphism with image $\Theta$; so $\abs{\Theta}=10!=3\,628\,800$.
3. The relabelling arrows of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(1) act on $T_\Co$ by isometries whose images in $\Orth(q_{T_\Co})$ are exactly the elements of $\Theta$; the arrow $b\to\sigma b$ is marked by $\sigma$ or by $\sigma^{-1}$ according to the product convention of @def:transport-and-monodromy, which @lem:d2-label-lift(2) fixes, and the set of images is the subgroup $\Theta$ either way. Hence $\bar\rho\qty(\Gamma_\Co(\bar B))=\Theta$ and $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ (@lem:gamma-co-labelled-index).
:::

::: {.proof}

1. By @prop:coble-period-domain(1) $M\cong S_\Co$ is $2$-elementary of signature $(1,10)$ with $A_M\cong(\ZZ/2)^{11}$, and by @prop:coble-period-domain(2) $T_\Co=M^{\perp\lkt}$ is $2$-elementary of signature $(2,9)$ with discriminant form $-q_M$; in particular $\abs{A_M}=\abs{A_{T_\Co}}=2^{11}$. The index-discriminant relation of @cons:embedding-gluing-data, applied with $L=L_{\mathrm{K3}}$ unimodular and $S=M$ primitive in it (@lem:d2-local-system(2)), reads $\abs{\disc{T_\Co}}=\abs{\disc{L_{\mathrm{K3}}}}\,\cardinality{H_j}^2/\abs{\disc M}$, that is $[L_{\mathrm{K3}}:M\oplus T_\Co]^2=\abs{A_M}\abs{A_{T_\Co}}=2^{22}$; so the index is $2^{11}$ and $M\oplus T_\Co\subsetneq L_{\mathrm{K3}}$. The pair $(\sigma,\id_{T_\Co})$ is an isometry of $M\oplus T_\Co$, and by @cor:lifting-unimodular it extends to $L_{\mathrm{K3}}$ exactly when $\bar\rho_{T_\Co}(\id_{T_\Co})=\gamma\bar\rho_M(\sigma)\gamma^{-1}$, that is exactly when $\bar\rho_M(\sigma)=\id$. That fails for every $\sigma\neq\id$: choose $i$ with $\sigma(i)\neq i$; then $\bar\rho_M(\sigma)[e_i/2]=[e_{\sigma(i)}/2]\neq[e_i/2]$, because $e_{\sigma(i)}-e_i$ has a coordinate equal to $1$ in the basis $e_0,\dots,e_{10}$ and so does not lie in $2M$ (@lem:coble-discriminant-actions-conjugate). In particular the sum $\sigma\oplus\id_{T_\Co}$ is an isometry of the proper sublattice $M\oplus T_\Co$ and not of $L_{\mathrm{K3}}$.

2. *Existence and independence.* $L_{\mathrm{K3}}$ is even unimodular, $M$ is primitive in it, nondegenerate of signature $(1,10)$, and $T_\Co$ is indefinite and $2$-elementary, so @cor:twoelementary-complement-lifting applies: every element of $\Orth(M)$ extends to an element of $\Orth(\lkt)$ preserving $M$, and the exact sequence displayed there, $1\too\widetilde\Orth(T_\Co)\too\Stab_{\Orth(\lkt)}(M)\xrightarrow{\ \res_M\ }\Orth(M)\too1$, says that two extensions of $\sigma$ differ by an element of $\widetilde\Orth(T_\Co)$. Hence the class of $\restrictionof{g_\sigma}{T_\Co}$ modulo $\widetilde\Orth(T_\Co)$ is well defined. *The class.* For an extension $g_\sigma$ preserving $M$ and $T_\Co$, @lem:coble-discriminant-actions-conjugate gives $\bar\rho_{T_\Co}\qty(\restrictionof{g_\sigma}{T_\Co})=\gamma\bar\rho_M(\sigma)\gamma^{-1}$, and $\bar\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q_{T_\Co})$ is onto with kernel $\widetilde\Orth(T_\Co)$ (@thm:two-elementary-surjectivity), which identifies the quotient with $\Orth(q_{T_\Co})$ and shows the map to be well defined as displayed. It is a homomorphism because $\bar\rho_M$ is one and $\gamma$ is an isometry, and it is injective because $\bar\rho_M(\sigma)\neq\id$ for $\sigma\neq\id$ by the coordinate argument of 1. Its image is $\Theta$ by the definition of $\Theta$ in @prop:gamma-co-geometric-bound(2), so $\abs{\Theta}=\abs{\mathfrak S_{10}}=10!$.

3. *The relabelling arrow.* Let $\psi_b,\psi_{\sigma b}\colon H^2(X_b,\ZZ)\isoto\lkt$ be the labelled markings at $b$ and at its relabelling, each carrying the classes of $E_0,\dots,E_{10}$ to $e_0,\dots,e_{10}$. Both are markings of one surface: a point of $\bar B$ is a sextic with its ten nodes as a set (@not:d2-plane-sextic-base), $b$ and $\sigma b$ have the same Coble surface and the same double cover, the class of the pullback of a line is the value of a global section and so is carried to $e_0$ by both, and the two differ only in which of $E_1,\dots,E_{10}$ is called $E_i$ (@lem:d2-local-system(2), (4)). So $\psi_b^{-1}(M)=\psi_{\sigma b}^{-1}(M)$ is one sublattice of $H^2(X_b)$; the relabelling arrow $b\to\sigma b$ is the pair $(\id_{S_b},\id_{X_b})$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(1)), so its transport on $\bV$ is the identity on $H^2(X_b)$, and its matrix in the two labelled frames is the isometry $\psi_{\sigma b}\psi_b^{-1}$ of $\lkt$, which fixes $e_0$ and permutes $e_1,\dots,e_{10}$. That is an extension of a permutation in the sense of 2, so the images of the relabelling arrows in $\Orth(q_{T_\Co})$ are the elements of $\Theta$. Which of $\sigma$ and $\sigma^{-1}$ marks the arrow $b\to\sigma b$ depends on the convention of @lem:d2-label-lift(2), where the group element of a composite is the product in the order opposite to traversal (@def:transport-and-monodromy); the set of classes is $\Theta$ either way, $\Theta$ being a subgroup, and the inverse of $\gamma\bar\rho_M(\sigma)\gamma^{-1}$ is $\gamma\bar\rho_M(\sigma^{-1})\gamma^{-1}$. *The generation.* The relabelling arrows are points of $R_B$, and the subgroup of $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ that they generate together with $P_*\pi_1(B,s)$ is the image of $\pi_1(\bar B,[s])$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(3)); hence $\Theta\subseteq\bar\rho\qty(\Gamma_\Co(\bar B))$, and with $\bar\rho\qty(\Gamma_\Co(\bar B))\subseteq\Theta$ (@prop:gamma-co-geometric-bound(2)) the two are equal. The index is $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=\abs{\bar\rho\qty(\Gamma_\Co(\bar B))}$ (@lem:gamma-co-labelled-index(2)), that is $10!$.
:::

::: {.proposition #prop:gamma-co-from-the-labelled-stack title="The effective plane presentation, its relabellings and actual stack inertia"}
Let $B$ and $\bar B$ be the effective plane-presentation bases of @not:d2-plane-sextic-base, with the specified family of @lem:d2-unpolarised-family. These are not the stack of all invariant-marked covers of @rmk:coble-labelled-versus-unlabelled. The latter retains deck inertia and does not prescribe a nodal plane model.

1. The torsor $B\to\bar B=[B/S_{10}]$ gives the exact sequence
$$1\to\pi_1(B)\to\pi_1(\bar B)\to S_{10}\to1.$$
2. The labelled image is $\Gamma_\Co(B)\leq\widetilde\Orth^+(T_\Co)$, with index one or two, determined by the integral sign of this lift.
3. The discriminant image of $\Gamma_\Co(\bar B)$ is $\Theta=\gamma\bar\rho_M(S_{10})\gamma^{-1}$, where $\gamma$ is the unimodular gluing anti-isometry; $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$.
4. At every actual cover the image of its automorphism group on $T_\Co$ is finite. On the Picard-general locus with trivial projective period stabilizer this image is exactly $\{\pm\id_T\}$ and its discriminant action is trivial. More generally, a surface automorphism with action on $K_S^\perp$ in the level-two group acts trivially on $A_{T_\Co}$ for either lift.
5. The classical universal stack is the quotient by the full plane-model groupoid of @prop:coble-stack-as-quotient, not merely the quotient by node permutations. Its image is $\Gamma_\Co=\Orth^+(T_\Co)$; the effective unlabelled presentation has strictly smaller image. In particular the universal discriminant image cannot be obtained from the labelled monodromy and permutations alone.
:::

::: {.proof}
(1)--(3) are @lem:d2-label-lift, @thm:gamma-co-is-stable and @lem:relabelling-discriminant-action. A loop preserving the labels fixes the invariant lattice pointwise, and a permutation of those labels acts faithfully on its exponent-two discriminant group; this gives the index independently of the central sign. (4) follows since an automorphism preserves the Hodge plane and the stabilizer on $T_\Co$ is finite (@lem:period-stabiliser-finite). On the specified generic locus the only possible actions are the two scalar signs, and both occur by deck inertia. For the level-two assertion use the integral orthogonal decomposition $\Pic(S)=\ZZ K_S\perp K_S^\perp$ (since $K_S^2=-1$), and $M=\Pic(S)(2)$. Thus
$$A_M=\langle f^*K_S/2\rangle\perp (K_S^\perp/2K_S^\perp).$$
Every surface automorphism fixes $K_S$. The level-two condition makes its action on the second summand the identity; consequently it fixes all of $A_M$, and gluing gives trivial action on $A_T$. This applies to the subgroup $W_{10}(2)$ in the image of $\Aut(S)$ for unnodal Coble surfaces by [@CD12, Theorem 3.5]. The discriminant action of arbitrary special-object automorphisms need not be settled by that theorem. (5) follows from @thm:gamma-co-is-the-stack-monodromy on the classical locus and @thm:gamma-co-sextic-group(3), since the latter group has index $12\,951\,552$ in $\Orth^+(T_\Co)$. The generation by all the plane-model arrows (including isotropy) is @prop:pi1-of-the-plane-model-quotient. The equality of the classical and universal images follows from the marked paths, not from replacing all actual Coble surfaces by classical ones.
:::

::: {.remark #rmk:universal-object-of-the-coble-stack title="The universal object and its forgetful maps"}

Item 1 of research#797 asks for the universal family over the Coble stack, and item 2 for that over the partial compactification. Two different things are at stake.

1. *The universal object over the stack.* A moduli stack in groupoids carries the object given by its identity morphism, the tautological family over itself; so $\mcM_\Co$ and $\mcM^{\partial}_\En$ each carry a universal object, and this part is formal.
2. *Presentation and representation.* The family of @lem:d2-unpolarised-family(2) over $V$ descends to $B$ and $\bar B$. Its classifying map to the classical stack is smooth and surjective by @prop:coble-stack-as-quotient. The stack is recovered from this family together with its full plane-model Čech groupoid, not from the base alone. In particular $\bar B$ is itself a quotient stack; a scheme atlas of it gives a scheme presentation of the classical cover stack. The image is the classical open dense substack and omits $S_{Z_8}$ (@thm:coble-classical-substack-is-open-dense-and-proper), although every object of the wider functor has a plane model with possibly infinitely near double points (@thm:coble-smooth-antibicanonical-is-a-plane-blowup). No scheme or algebraic space represents the cover groupoid on any nonempty open substack: at every geometric object the nonidentity deck involution is an automorphism, while the groupoid represented by a scheme or algebraic space has only identity automorphisms. An equivalence would preserve these automorphism groups, a contradiction. The intrinsic classical period space $M_\Co$ of @not:coble-classical-moduli-space instead classifies isomorphism classes; its coarse-space role does not assert that it represents this groupoid or admits descent of the universal cover.
3. *The Enriques locus.* The free-involution stack is the canonical-cover gerbe constructed in @lem:enriques-partial-compactification-stack, and has the actual universal K3 cover and quotient. The unpolarized Enriques stack has its tautological surface family but retaining a chosen cover changes its inertia. The gerbe over it must not be replaced by the arithmetic quotient stack, which is a separate analytic construction.
:::

::: {.remark #rmk:coble-enriques-not-a-map title="There is no morphism from the Coble stack to the Enriques stack of smooth families"}

Item 2 of research#797 asks for a morphism $\text{Coble}\to\text{Enriques}$. Between the moduli of *smooth* families there is none, and the relation the sources give is a boundary one: the moduli space of Coble surfaces is identified with a **codimension-one component of the boundary** of the moduli space of Enriques surfaces [@DK13, §1]. The reason is in the objects: a Coble surface is the quotient $X/\iota$ of a K3 surface by an involution with a fixed curve, while an Enriques surface is the quotient by a fixed-point-free one; a family of the first kind does not become a family of the second by any map of bases, and the Coble locus is reached only in the limit in which the branch curve of $X/\iota$ is contracted — which is the degeneration [@DK13, §1] and [@DK13, §3] describe.

What does exist as a morphism of stacks is the map to the $\mathrm{K3}$-with-involution moduli, $\mcM_\Co\to\mathfrak{Inv}$, which is fully faithful onto an explicitly described image (@lem:d0-coble-stack-in-involution-stack). The comparison with Enriques goes through that stack and the involution $I_\En$ rather than through a map of bases, and it is the comparison this programme's item 2 asks for only after the reduction: the correct statement is that the Coble moduli is a boundary stratum of the Enriques moduli, not the source of a morphism between them.
:::

::: {.lemma #lem:cremona-second-plane-model-general title="A second plane model by quadratic Cremona on a nonempty open locus"}
There is a nonempty open subset $V^\circ\subset V$ of the base of @not:d2-plane-sextic-base such that for every $(Z;p_1,\dots,p_{10})\in V^\circ$, after relabelling the first three nodes, the following hold. The points $p_1,p_2,p_3$ are not collinear, no fourth node lies on a line $L_{ij}=\overline{p_ip_j}$ with $1\le i<j\le3$, and for every such line
$$
i(Z,L_{ij};p_i)=i(Z,L_{ij};p_j)=2,
$$
while its two remaining intersection points with $Z$ are simple, distinct, and disjoint from $p_1,p_2,p_3$.

For such a point put $S=\Bl_{p_1,\dots,p_{10}}\PP^2$ and let $q$ be the standard quadratic Cremona involution with fundamental points $p_1,p_2,p_3$. Then $q$ lifts to an isomorphism from $S$ to the blowup of $\PP^2$ at ten points, with line class and ten exceptional classes
$$
A=2H-E_1-E_2-E_3,\qquad
G_{12}=H-E_1-E_2,\quad G_{13}=H-E_1-E_3,\quad G_{23}=H-E_2-E_3,\quad G_k=E_k\ (4\le k\le10).
$$
The three $G_{ij}$ are the strict transforms of the $L_{ij}$, smooth disjoint $(-1)$-curves. The strict transform of $q(Z)$ is $-2K_S$, and $q(Z)$ is an irreducible sextic with exactly ten ordinary double points. In particular, $q$ gives a second plane presentation of the same classical Coble surface, and $3A-\tsum_{i<j}G_{ij}-\tsum_{k\ge4}G_k=-K_S$.
:::

::: {.proof}

*The nonempty good locus.* Collinearity is the vanishing of a determinant, tangency at a base node is failure of the join restriction to split off exactly a double factor there, and failure of the residual intersection to be reduced is vanishing of its discriminant. These are closed algebraic conditions on the integral parameter family of rational sextics, so their complement is open. The computation `computations/reports/coble_799-cremona-general-point.py`, recorded in `computations/reports/coble_799-cremona-general-point-run.txt`, exhibits an integral regular birational parametrization whose image after reduction modulo $101$ satisfies all their complements simultaneously. It computes a squarefree zero-dimensional Jacobian algebra of vector-space dimension $10$, hence ten geometric ordinary double points; the rational parametrization forces any further singularity to raise the total $\delta$-invariant above the arithmetic-genus deficit $10$, so there is none. At three actual nodes in the splitting field, it checks noncollinearity, excludes every other node on the three joins, and divides each join restriction twice by each endpoint before checking that its residual quadratic has nonzero discriminant. The special fibre therefore lies in the open good locus. These good conditions are open in the integral parameter family. Pulling that open locus back along the exhibited integral parametrization gives an open subset of the integral base containing the point of residue characteristic $101$, after inverting the denominators occurring in the record. Every nonempty open subset of an integral scheme contains its generic point. The generic characteristic-zero member therefore satisfies the same good conditions, so the good locus is nonempty in characteristic zero. No density or irreducibility statement for the base $B=V/\PGL_3$ is needed: $V^\circ$ is this nonempty open subset, and an arbitrary member of $V$ need not belong to it.

*The lifted isomorphism.* After a projective change of coordinates the map is $q([x:y:z])=[yz:xz:xy]$. The closure of its graph is the blowup at the three coordinate vertices, and the second projection contracts the strict transforms of the three coordinate lines: in each standard chart the graph equations are those of the blowup, and gluing the charts proves both assertions. Because no other $p_k$ lies on a fundamental line, blowing up those seven points as well gives the displayed lift to $S$, with $A$ the line class of the target and the ten $G$'s its exceptional curves. Each $G_{ij}$ is the strict transform of a line through two blown-up points, hence a smooth rational curve with $G_{ij}^2=1-1-1=-1$; two of them meet only above a fundamental point and their strict transforms are disjoint. For $k\ge4$, $G_k=E_k$ is disjoint from the three line curves. Thus all ten $G$'s are disjoint smooth $(-1)$-curves. Intersections with $A$ and expansion in the original frame give $A^2=1$, $A\cdot G=0$ for every $G$, and
$$3A-\tsum_{i<j}G_{ij}-\tsum_{k\ge4}G_k=3H-\tsum_{i=1}^{10}E_i=-K_S.$$

*Nodality of the image.* Let $C\subset S$ be the strict transform of $Z$, smooth because every singularity of $Z$ is an ordinary double point. For an old exceptional curve $E_i$, the two distinct tangent directions at the node give two simple points of $C\cap E_i$. For $G_{ij}$, Bézout and removal of the two base points give $C\cdot G_{ij}=2$; the general-position condition makes these two intersection points simple and distinct, and puts them away from every old exceptional curve. Blowing down the ten disjoint curves $G$ therefore gives ten distinct points. At each point the two simple intersections give two smooth branches whose tangent directions correspond to the two distinct points on the contracted exceptional curve, so the image has an ordinary double point. Away from the contracted curves the blowdown is an isomorphism and creates no further singularity. The image is irreducible because $C$ is, its degree is $A\cdot C=-2K_S\cdot A=6$, and the class calculation just displayed identifies $[C]$ with $-2K_S$ in both frames. This proves the second plane presentation.
:::

::: {.proposition #prop:coble-plane-model-comparison title="The map from $\bar B$ to $\mcM_\Co$: the classical substack in its essential image, not full, not injective"}

Let $\bar B=[B/S_{10}]$ be the unlabelled base of @def:coble-family-unpolarized(2) and let $\varphi\colon\bar B\to\mcM_\Co$ send a labelled ten-nodal sextic to the Coble surface it defines with its K3 double cover (@def:coble-moduli-functor).

1. $\varphi$ has the classical substack in its essential image locally on the base: every geometric fibre of an object of $\mcM^{\mathrm{cl}}_\Co$ of @prop:coble-stack-as-quotient is of that form (@lem:d2-unpolarised-family(1)), and the ten nodes determine the sextic in a fixed plane (@rmk:d2-what-is-open(2)). The classical substack is the essential image locally on the base.
2. $\varphi$ is not full: at every irreducible ten-nodal sextic whose Coble surface is unnodal, and at every one at which eight of the nodes are the centres of a del Pezzo surface of degree $1$, there is an automorphism of the associated Coble surface induced by no projectivity, namely the Bertini involution of those eight nodes [@Pie26, Prop. 59] (@lem:coble-automorphism-group-is-infinite(0)), whose action sends the line class to $17H-6\tsum_{i\le8}E_i$, a class of square $1$ with $H\cdot\sigma^*H=17$. Unnodal ten-nodal sextics exist (@rmk:coble-automorphisms-infinite(1)).
3. $\varphi$ is not injective on isomorphism classes. At a sufficiently general point of $V$, the quadratic Cremona transformation centred at three nodes gives another presentation with line class $A=2H-E_1-E_2-E_3$ and exceptional classes $H-E_1-E_2$, $H-E_1-E_3$, $H-E_2-E_3$, $E_4,\dots,E_{10}$ (@lem:cremona-second-plane-model-general). The resulting sextic is again irreducible with ten ordinary nodes. These two plane presentations are inequivalent when the projective period stabilizer of the cover is trivial; no automorphism of $S$ can carry $H$ to $A$ at such a point.
4. Hence, on the classical substack, $\mcM^{\mathrm{cl}}_\Co$ is the quotient of $\bar B$ by the *plane-model equivalence*, the groupoid of isomorphisms of covers with possibly different plane presentations, and the comparison functor is not an equivalence.
:::

::: {.proof}

(1) The objects of the classical substack have, by the classical condition together with the plane model that defines the substack, geometric fibres of the form $\Bl_{p_1,\dots,p_{10}}\PP^2$, which are the fibres of @lem:d2-unpolarised-family(1); the ten points are the nodes of the unique member of $\abs{-2K_S}$, by the Bézout count inside @lem:d2-unpolarised-family(1) (two distinct sextics through them with multiplicity two would meet in $36<40$), so the sextic is recovered from the surface and a plane model. This is the assertion of @rmk:d2-what-is-open(2), which the count settles.

(2) [@Pie26, Prop. 59] states that the Bertini involution associated with eight of the ten double points of a reduced sextic fixes the remaining two, hence lifts to $S=\Bl_{10}\PP^2$; the Bertini involution is that of a del Pezzo surface of degree $1$ [@Pie26, §1.4.3], so the eight points are its centres, which holds for every eight of the nodes when $S$ is unnodal (@lem:coble-automorphism-group-is-infinite(0)). Write $Y=\Bl_8\PP^2$ for the blowup at the eight, so that $K_Y=K_S-E_9-E_{10}$ and $\sigma^*(E_i)=-2K_Y-E_i$ for $i\le8$ while $\sigma^*(E_9+E_{10})=E_9+E_{10}$; then, from $H=\tfrac13\qty(\tsum_{i\le10}E_i-K_S)$,
$$\sigma^*(H)=\tfrac13\qty(\tsum_{i\le8}(-2K_Y-E_i)+E_9+E_{10}-K_S)=17H-6\tsum_{i\le8}E_i,$$
of square $17^2-36\cdot8=1$. Since $H\cdot\sigma^*H=17\neq1=H^2$, the class $H$ is not preserved. An automorphism induced by a projectivity preserves $H$, because $H$ is the pullback of $\OO_{\PP^2}(1)$; so $\sigma$ is induced by none, and $\operatorname{Aut}(S)$ strictly contains the projectivity stabiliser of $Z$ at every ten-nodal $Z$ at which such a $\sigma$ is defined, in particular at every one whose Coble surface is unnodal.

(3) At one general point the geometric realization is @lem:cremona-second-plane-model-general: the three line classes and the seven unchanged exceptional classes are actual pairwise disjoint smooth $(-1)$-curves, their contraction gives $S$ a plane model with line class $A$, and the transformed branch sextic has exactly ten ordinary double points. The numerical companion `computations/reports/coble_797-plane-models.py`, recorded in `computations/reports/coble_797-plane-models-run.txt`, checks $A^2=1$, $A\cdot G_k=0$, $A\cdot(-2K_S)=6$ and $3A-\tsum_kG_k=-K_S$ over $\ZZ$; those identities are not used as a substitute for the curve and singularity argument. Choose such a point outside the proper special-period-stabilizer locus of @lem:the-special-isotropy-locus-is-proper; the presentation family dominates the classical period locus, so this is compatible with the nonempty open condition of @lem:cremona-second-plane-model-general. Every automorphism $g$ of $S$ lifts to the K3 cover. Its action on $T_\Co$ is then $\pm\id$, hence trivial on the $2$-elementary discriminant group. Unimodular gluing makes its action on the discriminant of $M=\pi^*\Pic(S)\cong\Pic(S)(2)$ trivial as well. Since $\Pic(S)$ is unimodular, that discriminant is $\Pic(S)/2\Pic(S)$; thus $g^*$ is the identity modulo two. But
$$
A-H=H-E_1-E_2-E_3\notin2\Pic(S).
$$
A projectivity identifying the two plane sextics would lift to an automorphism of their common blow-up carrying one line class to the other, which is impossible. This proves noninjectivity on isomorphism classes, including after forgetting node labels. It is consistent with the general automorphism-group calculation in [@CD12, Remark 3.11]; the argument above supplies the required representation on $\Pic(S)/2$.

(4) follows from @prop:coble-stack-as-quotient; non-fullness in (2) rules out equivalence.
:::

::: {.lemma #lem:coble-automorphism-group-is-infinite title="The automorphism group of an unnodal ten-nodal Coble surface is infinite"}
Let $S=\Bl_{p_1,\dots,p_{10}}\PP^2$ be the surface of @lem:d2-unpolarised-family(1) at an irreducible ten-nodal sextic $Z$, with $\Pic(S)=\ZZ\generators{H,E_1,\dots,E_{10}}$ of squares $(1,-1,\dots,-1)$ and $K_S=-3H+\tsum_iE_i$, and suppose that $S$ is unnodal (@def:unnodal-coble-point-set): $S$ contains no smooth rational curve of self-intersection $-2$. For $I\subset\theset{1,\dots,10}$ with $\abs I=8$, let $\{a,b\}$ be its complement and $Y_I$ the blow-up of $\PP^2$ at the eight nodes $I$. Then:

0. $Y_I$ is a del Pezzo surface of degree $1$, so the Bertini involution $\sigma_I$ of $Y_I$, the deck involution of the double cover of the quadric cone given by $\abs{-2K_{Y_I}}$ [@Pie26, §1.4.3], is defined; it fixes $p_a$ and $p_b$ and lifts to an automorphism of $S$ [@Pie26, Proposition 59], induced by no projectivity (@prop:coble-plane-model-comparison(2)).

1. The action of $\sigma_I$ on $\Pic(S)$ is
$$\sigma_I^*(H)=17H-6\tsum_{i\in I}E_i,\qquad \sigma_I^*(E_i)=6H-3E_i-2\tsum_{j\in I,\ j\neq i}E_j\quad(i\in I),\qquad \sigma_I^*(E_a)=E_a,\quad \sigma_I^*(E_b)=E_b,$$
and each of the $45$ matrices is an isometry of $\Pic(S)$ and an involution.
2. For $I=\theset{1,\dots,8}$ and $J=\theset{1,2,3,4,5,6,9,10}$ the product $\sigma_I^*\sigma_J^*$ has characteristic polynomial
$$(t-1)^7(t+1)^2(t^2-14t+1),$$
whose quadratic factor is irreducible over $\QQ$ with roots $7\pm4\sqrt3$, neither of which is a root of unity; so $\sigma_I^*\sigma_J^*$ has infinite order.
3. Hence the image of $\operatorname{Aut}(S)$ in $\Orth(\Pic(S))$ is infinite, and $\operatorname{Aut}(S)$ is infinite.
:::

::: {.proof}

0. The eight nodes are distinct points of $\PP^2$, so $Y_I$ is a blow-up of $\PP^2$ at eight points and $K_{Y_I}^2=9-8=1$. Let $\rho\colon S\to Y_I$ be the blow-up of $p_a$ and $p_b$, so that $K_S=\rho^*K_{Y_I}+E_a+E_b$. Let $D\subset Y_I$ be an irreducible curve with multiplicities $m_a,m_b\ge0$ at $p_a,p_b$, and $D'=\rho^*D-m_aE_a-m_bE_b$ its strict transform. Then $K_S\cdot D'=K_{Y_I}\cdot D+m_a+m_b$, that is
$$-K_{Y_I}\cdot D=\tfrac12\,C\cdot D'+m_a+m_b,$$
with $C\in\abs{-2K_S}$ the strict transform of $Z$. If $D'=C$, then $D$ has class $6H-2\tsum_{i\in I}E_i$ and $-K_{Y_I}\cdot D=18-16=2$. If $D'\neq C$, then $C\cdot D'\ge0$, so $-K_{Y_I}\cdot D\ge0$, with equality only if $C\cdot D'=0$ and $m_a=m_b=0$. In that case $D'=\rho^*D$ is a curve with $K_{Y_I}\cdot D=0$; since $K_{Y_I}^2>0$, the Hodge index theorem gives $D^2<0$, and adjunction $D^2+K_{Y_I}\cdot D=2p_a(D)-2\ge-2$ gives $D^2=-2$ and $p_a(D)=0$, so $D'$ is a smooth rational curve on $S$ of self-intersection $-2$, which the unnodal hypothesis excludes. So $-K_{Y_I}\cdot D>0$ for every irreducible curve $D$, and $(-K_{Y_I})^2=1>0$; by the Nakai--Moishezon criterion $-K_{Y_I}$ is ample, and $Y_I$ is a del Pezzo surface of degree $1$. Its Bertini involution is then the deck involution of [@Pie26, §1.4.3], and [@Pie26, Proposition 59], whose hypothesis is that "there exists a reduced sextic curve $C$ nodal at the $p_i$'s", gives that it fixes $p_a$ and $p_b$ and lifts to $S$. Without the unnodal hypothesis the step fails at the first case: a $(-2)$-curve of $S$ missing $E_a$ and $E_b$ is the strict transform of a $(-2)$-curve of $Y_I$, on which $-K_{Y_I}$ has degree $0$, and $Y_I$ is then not a del Pezzo surface.
1. The image of $H$ is @prop:coble-plane-model-comparison(2), which cites [@Pie26, Prop. 59]. For the rest, [@CD12, Thm. 3.5 and its proof] display the involution $\tau$ of a Coble surface as $\tau^*=\id_U\oplus\qty(-\id_{E_8})$ on $K_S^{\perp}=\generators{f_a,f_b}\perp E_8$, the first summand being a hyperbolic plane $U$, where $f_j=E_j-K_S$ is the class of the cubic through the nine nodes other than $p_j$; that is, $\tau$ fixes $K_S$, $f_a$, $f_b$ and acts as $-1$ on their orthogonal complement $W$ in $K_S^{\perp}$. Write $x=x_\parallel+x_\perp$ in $\langle K_S,f_a,f_b\rangle\oplus W$ and use $K_S\cdot K_S=-1$, $K_S\cdot f_j=0$, $f_a\cdot f_b=1$, $E_i\cdot K_S=-1$, $E_i\cdot f_a=E_i\cdot f_b=1$: then $H=3K_S+3f_a+3f_b+u$ and $E_i=K_S+f_a+f_b+w$ with $u,w\in W$, and $\tau^*(x)=2x_\parallel-x$ gives
$$\tau^*(H)=17H-6\tsum_{i\in I}E_i,\qquad \tau^*(E_i)=2\qty(E_a+E_b-K_S)-E_i=6H-3E_i-2\tsum_{j\in I,\ j\neq i}E_j,$$
while $E_a=f_a+K_S$ and $E_b=f_b+K_S$ are fixed. That $\tau=\sigma_I$ is [@Pie26, Prop. 59], and the value on $H$ is the one proved independently in @prop:coble-plane-model-comparison(2), which is the check that this action is the action of the family and not only of the abstract lattice. The eigenspace condition is what pins the action: without it the exponents $(-3,-2,\dots,-2)$ on $I$ may be permuted by an involution of $I$, and that permutation is not the one realized.
2. Direct computation over $\ZZ$: `computations/reports/coble_797-bertini-infinite-order.py`, whose record is `computations/reports/coble_797-bertini-infinite-order-run.txt`. It checks all $45$ matrices for the isometry and involution conditions and for the $H$-image of @prop:coble-plane-model-comparison(2), and it computes the characteristic polynomial of the stated product. A matrix of finite order has a cyclotomic characteristic polynomial; $t^2-14t+1$ is irreducible over $\QQ$ with roots $7\pm4\sqrt3$, and a real root of unity is $\pm1$, where the factor takes the values $-12$ and $16$. So the product has infinite order.
3. The two involutions are automorphisms of $S$ by (0), so their product lies in the image of $\operatorname{Aut}(S)$ in $\Orth(\Pic(S))$, which is therefore infinite; the kernel of that map is irrelevant to the conclusion, and no injectivity is used. The computation of (1)--(2) is lattice-theoretic and does not vary with the sextic, and (0) is where the unnodal hypothesis enters: it is what makes the eight nodes of each $I$ the centres of a del Pezzo surface of degree $1$. The hypothesis cannot be dropped from the conclusion for objects of $\mcM_\Co$: the Coble surfaces of types I and II with one boundary component have finite automorphism groups $\mathrm{D}_8$ and $S_4$ [@Kon21, Theorem 1.1, Table 2] (@rmk:coble-automorphisms-infinite(2)); they are nodal, and the type I surface is not classical.
:::

::: {.proposition #prop:coble-family-over-c-star-with-infinite-monodromy-on-m title="A family of Coble covers over $\CC^\times$ whose invariant lattice has monodromy of infinite order"}

Let $S$, $\sigma_I$ and $\sigma_J$ be as in @lem:coble-automorphism-group-is-infinite(2), with $I=\theset{1,\dots,8}$ and $J=\theset{1,2,3,4,5,6,9,10}$: $S$ is an unnodal classical Coble surface, which exists (@rmk:coble-automorphisms-infinite(1)), and $\sigma_I$, $\sigma_J$ are its Bertini involutions (@lem:coble-automorphism-group-is-infinite(0)). Put $g\definedas\sigma_J\sigma_I\in\Aut(S)$, so that $g^*=\sigma_I^*\sigma_J^*$ on $\Pic(S)$. Let $C$ be the unique member of $\abs{-2K_S}$, $\pi\colon X\to S$ the double cover branched along $C$ and $\iota$ its covering involution (@lem:d2-unpolarised-family(1)). Let $\ZZ$ act on $S\times\CC$ by $n\cdot(p,z)=(g^np,z+n)$, put $\mcs\definedas(S\times\CC)/\ZZ$ and $\mcC\definedas(C\times\CC)/\ZZ$, and let $f\colon\mcs\to\CC^\times$ be induced by $(p,z)\mapsto e^{2\pi iz}$. Then:

1. $f$ is flat, proper and of finite presentation, every fibre of $f$ is $S$, $\mcC\in\abs{-2K_{\mcs/\CC^\times}}$, and $f$ with the relative double cover $\pi\colon\mcx\to\mcs$ branched along $\mcC$ and its covering involution $\iota$ is an object of $\mcM_\Co$ (@def:coble-moduli-functor) over $\CC^\times$. Since $\CC^\times$ is a connected complex manifold, hence an arcwise connected and locally simply connected complex space, this object is a family of Coble covers over a connected base in the sense of @lem:coble-invariant-lattice-in-families.
2. There is a lift $\psi\in\Aut(X)$ of $g$, with $\pi\psi=g\pi$ and $\psi\iota=\iota\psi$, such that $\mcx\cong(X\times\CC)/\ZZ$ over $\mcs$, compatibly with the involutions, for the action $n\cdot(x,z)=(\psi^nx,z+n)$. Every fibre of $\mcx\to\CC^\times$ is $X$ with the involution $\iota$.
3. Let $\gamma(t)=e^{2\pi it}$ for $t\in[0,1]$, a loop at $1$, and identify $\bM_1$ with $H^2(X,\ZZ)^\iota=\pi^*\Pic(S)$ (@prop:coble-invariant-lattice) by $x\mapsto[x,0]$. The transport (@def:transport-and-monodromy) of $\bM$ along $\gamma$ is $\psi^*$, whose matrix in the frame $e_0=\pi^*H$, $e_i=\pi^*E_i$ is the matrix of $g^*=\sigma_I^*\sigma_J^*$ on $\Pic(S)$ in the frame $H,E_1,\dots,E_{10}$. It has characteristic polynomial $(t-1)^7(t+1)^2(t^2-14t+1)$, it has infinite order, and $\psi^*e_0\neq e_0$. So the monodromy group of $\bM$ at $1$ is infinite.
4. Hence $\bM$ is not isomorphic over $\CC^\times$ to the constant system $\underline M$, by an isometry respecting the eleven classes or by any isomorphism, and its monodromy group is neither trivial nor finite. This refutes the statement of research#799 and both of its alternatives, for this family over the connected base $\CC^\times$. On a simply connected open subset of the base every local system is constant, so the local form of that statement holds for every family; what this family refutes is the global isomorphism, the triviality of the monodromy and its finiteness.
5. $f$ is not projective: $\mcs$ has no line bundle whose restriction to a fibre is ample. So the family is an object of @def:coble-moduli-functor, which asks for $f$ proper, and it is not an object of @def:coble-family-unpolarized, which asks for a flat projective family.
:::

::: {.proof}

1. The action is free and properly discontinuous, because it is so on the factor $\CC$, where it is the translation by $n$; so $\mcs$ is a complex manifold and $f$ is holomorphic. For an open disc $\Delta\subset\CC$ of radius less than $\tfrac12$, the map $z\mapsto e^{2\pi iz}$ carries $\Delta$ isomorphically onto an open subset of $\CC^\times$, and $(p,z)\mapsto[p,z]$ is an isomorphism of $S\times\Delta$ onto its preimage in $\mcs$. So locally on the base $f$ is the projection $S\times\Delta\to\Delta$: it is smooth, hence flat, it is proper because $S$ is compact, and it is of finite presentation; its fibres are $S$. By @lem:d2-unpolarised-family(1), $S$ is a Coble surface with $\abs{-2K_S}=\theset{C}$, and $C$ is the proper transform of the irreducible sextic, a smooth connected curve; so the fibre condition of @def:coble-surface-family holds. By @lem:coble-invariant-lattice-in-families(4), $g$ preserves $C$; more precisely $g^*$ acts on the line $H^0(S,\omega_S^{-2})=\CC s$, with $s$ a section whose divisor is $C$, by $g^*s=\lambda s$ for some $\lambda\in\CC^\times$. Choose $c\in\CC$ with $e^c=\lambda$. The section $e^{-cz}s$ of $\mathrm{pr}_S^*\omega_S^{-2}=\omega_{S\times\CC/\CC}^{-2}$ is invariant under the generator of the action, which pulls it back to $e^{-c(z+1)}g^*s=e^{-cz}s$. The quotient map $S\times\CC\to\mcs$ is a local isomorphism over the base, so $\omega_{S\times\CC/\CC}^{-2}$ with its natural action descends to $\omega_{\mcs/\CC^\times}^{-2}$, and $e^{-cz}s$ descends to a section of $\omega_{\mcs/\CC^\times}^{-2}$ whose divisor is $\mcC$, the function $e^{-cz}$ having no zeros. So $\mcC=2\mcD$ for $\mcD=-K_{\mcs/\CC^\times}$, and the relative double cover of @def:coble-moduli-functor, $\mcx=\Spec_{\OO_\mcs}\qty(\OO_\mcs\oplus\OO_\mcs(-\mcD))$ with the algebra structure given by that section, exists; it is the construction of @lem:coble-moduli-functor-stack(3) [@EV92, §3, Chapter I]. Its fibre over a point is the double cover of $S$ branched along $C$, that is $X$ with $\iota$.

2. Let $u\colon\CC\to\CC^\times$, $z\mapsto e^{2\pi iz}$. The map $(p,z)\mapsto([p,z],z)$ identifies $S\times\CC$ with $u^*\mcs$, and under it $u^*\mcx$ is $\Spec\qty(\OO\oplus\mathrm{pr}_S^*\omega_S)$ with the multiplication $b\cdot b'=bb'e^{-cz}s$ on the second summand, while $X\times\CC$ is the same sheaf of algebras with the multiplication $bb's$. The map $(a,b)\mapsto(a,e^{-cz/2}b)$ is an isomorphism of the first algebra onto the second, and it commutes with the involutions, which are $-1$ on the second summand. So $u^*\mcx\cong X\times\CC$ over $S\times\CC$, with the covering involution $\iota\times\id$. The deck transformation $z\mapsto z+1$ of $u$ acts on $u^*\mcx$ over the automorphism $(p,z)\mapsto(gp,z+1)$ of $S\times\CC$, commuting with the involution; on $X\times\CC$ it is $(x,z)\mapsto(\psi_zx,z+1)$ with $\pi\psi_z=g\pi$. By @lem:coble-invariant-lattice-in-families(4) the lifts of $g$ are exactly $\psi$ and $\psi\iota$ for one lift $\psi$, and they commute with $\iota$. The sets of $z$ with $\psi_z=\psi$ and with $\psi_z=\psi\iota$ are closed, because $\psi_z$ depends continuously on $z$; they are disjoint, because $\iota\neq\id$; and $\CC$ is connected. So $\psi_z$ is a constant lift, which we call $\psi$, and $\mcx=u^*\mcx/\ZZ\cong(X\times\CC)/\ZZ$ for the stated action.

3. For $z\in\CC$ let $j_z\colon X\to\mcx_{u(z)}$ be $x\mapsto[x,z]$, an isomorphism. Since $[x,z+1]=[\psi^{-1}x,z]$, $j_{z+1}=j_z\circ\psi^{-1}$. The map $X\times[0,1]\to\gamma^*\mcx$, $(x,t)\mapsto[x,t]$, trivializes the family over $[0,1]$; so the pullback of $R^2(f\pi)_*\underline\ZZ_\mcx$ along $\gamma$ is constant (@lem:local-system-on-interval), and its sections are the families $t\mapsto(j_t^*)^{-1}\alpha$ for $\alpha\in H^2(X,\ZZ)$. The transport carries the value at $0$ of a section to its value at $1$ (@def:transport-and-monodromy): if $j_0^*\kappa=\alpha$, then $\gamma^*\kappa=(j_1^*)^{-1}\alpha$, and $j_1^*=(\psi^{-1})^*j_0^*$ gives $j_0^*(\gamma^*\kappa)=\psi^*(j_0^*\kappa)$. So in the identification $j_0^*$ the transport is $\psi^*$, and it preserves $H^2(X,\ZZ)^\iota$ because $\psi\iota=\iota\psi$. By @lem:coble-invariant-lattice-in-families(4), $\psi^*\pi^*=\pi^*g^*$, and $\pi^*\colon\Pic(S)\to H^2(X,\ZZ)^\iota$ is an isomorphism of groups (@prop:coble-invariant-lattice); so the matrix of $\psi^*$ in the frame $e_0,\dots,e_{10}$ is that of $g^*=\sigma_I^*\sigma_J^*$ in the frame $H,E_1,\dots,E_{10}$. Its characteristic polynomial and its infinite order are @lem:coble-automorphism-group-is-infinite(2), whose record is `computations/reports/coble_797-bertini-infinite-order-run.txt`. If $\psi^*e_0=e_0$, then $g^*H=H$, and $g^*$ preserves $H^{\perp}=\generators{E_1,\dots,E_{10}}$, which is negative definite; $\Pic(S)=\ZZ H\oplus H^{\perp}$, and the isometry group of a definite lattice is finite, since an isometry permutes the finitely many vectors of each norm and a basis lies among them; so $g^*$ would have finite order, which it has not. The monodromy group contains the transport along $\gamma$, so it is infinite.

4. An isomorphism of local systems $\bM\iso\underline M$ over the connected base carries the transport along $\gamma$ to the transport of $\underline M$, which is the identity; so it would make $\psi^*$ the identity on $\bM_1$, against 3. An isomorphism respecting the eleven classes is in particular such an isomorphism. The monodromy group is not trivial and not finite by 3. On a simply connected open subset the monodromy representation is trivial, and a local system with trivial monodromy on a connected and locally simply connected space is constant [@Voi07, Corollary 3.10]; so the local form holds for every family.

5. Let $\mcl$ be a line bundle on $\mcs$ and $h$ the class of its restriction to the fibre $\mcs_1=S$, identified with $S$ by $p\mapsto[p,0]$. The class of $\mcl$ restricts on each fibre to a value of a global section of $R^2f_*\underline\ZZ_\mcs$, so $h$ is fixed by the transport along $\gamma$, and the computation of 3., with $g$ in place of $\psi$, shows that this transport is $g^*$. If $h$ were ample, then $h^2>0$, the complement $h^{\perp}$ in $\Pic(S)$ would be negative definite because $\Pic(S)$ has signature $(1,10)$, $g^*$ would preserve the sublattice $\ZZ h\oplus h^{\perp}$ of finite index, and $g^*$ would have finite order by the argument of 3., which it has not. So no line bundle on $\mcs$ is ample on a fibre, and $f$ is not projective.
:::

::: {.definition #def:coble-family-unpolarized title="D2a: plane-presentation families and their monodromy"}

The classical surface locus consists of the blow-ups of irreducible plane sextics with ten distinct ordinary nodes. This definition specifies the plane-presentation families used in D2a; the universal cover stack is $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor.

*The objects in the presentation families.* Over a complex space $Y$, the data are a smooth projective family $\mcs\to Y$ whose fibres admit such a plane presentation, together with its relative double cover $\pi:\mcx\to\mcs$ and deck involution $\iota$. This is an object of $\mathcal K^{\mathrm{an}}(Y)$; a morphism is a pair of family isomorphisms commuting with $\pi$ and $\iota$. A chosen plane presentation, including labelled nodes when required, is extra data on the bases below. The cover line satisfies $L^2\cong\OO_{\mcs}(\mcC)$ and need only be locally isomorphic to $\omega_{\mcs/Y}^{-1}$ after a base twist (@lem:coble-moduli-functor-stack). The families over $B$ and $\bar B$ are the particular global choices constructed in @lem:d2-unpolarised-family.
A Coble surface is rational, so $h^{2,0}=0$ on every fibre and the degree-$2$ Hodge structure of $\mcs$ is of type $(1,1)$ throughout; the variation of Hodge structure on which the monodromy acts is that of the K3 *covers*, which is the local system of the next item.

*The spaces and their maps.* The construction gives the same cover family over the labelled space $B\cong B_{\mathrm{pts}}$ and the unlabelled stack $\bar B$. Their maps to $M_\Co$ forget the plane presentation. The universal cover family on $\mathcal K^{\mathrm{an}}$ does not descend to $M_\Co$, because its deck inertia acts nontrivially on the cover and its integral cohomology (@prop:coble-cover-vhs-rigidification).

1. *The intrinsic classical period space.* $M_\Co$ is the variety of @not:coble-classical-moduli-space and [@DK13, Proposition 3.2]. It has no retained marking, plane model or cover. A monodromy calculation on a presentation family is a calculation on its specified base and classifying map.
2. *The unlabelled base.* the quotient stack $\bar B=[B/S_{10}]=[V/(\PGL_3\times S_{10})]$ of @not:d2-plane-sextic-base, whose coarse space is the space $V/(\SL_3\times S_{10})$ and whose points are irreducible ten-nodal sextics without names for the nodes, with monodromy group (@def:transport-and-monodromy) $\Gamma_\Co(\bar B)\supseteq\Gamma_\Co(B)$ (@lem:d2-local-system(4)).
3. *The base $B=V/\PGL_3$.* the space $B=V/\PGL_3$ of @not:d2-plane-sextic-base, whose points are sextics with the ten nodes named, up to projectivity. This is the base whose monodromy group is $\Gamma_\Co(B)=\rho(\pi_1(B,s))$.



*The local system of lattices* is the orthogonal complement of the invariant local system $\bM=(R^2f_*\underline{\ZZ}_{\mcx})^{\iota^*}$ in the integral K3 cohomology local system (equivalently the anti-invariant local system); on a plane presentation $\bM$ is the span of the eleven classes of @lem:d2-local-system. No plane frame is required globally on the universal stack. Its fibre is $T_\Co$, its rank is $11$, and its stalks (@def:stalk) have signature $(2,9)$.

*The groups.* The universal group $\Gamma_\Co$ and the period quotient $\fco$ are defined by @def:gamma-co-groups(1) on $\mathcal K^{\mathrm{an}}$. The two presentation groups $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ are its pullback monodromy images along the classifying morphisms of the specified families. Their labelled invariant-lattice transport is trivial. Equality of a presentation image with a universal image requires a comparison theorem; it is not part of this definition.
:::

::: {.lemma #lem:d2-unpolarised-family title="The genuine cover family over the labelled and unlabelled sextic presentations"}

Use the effective bases $V$, $B$ and $\bar B$ of @not:d2-plane-sextic-base.

1. Each labelled sextic has a rational Coble blow-up $S_b$, a single smooth branch curve $C_b$ in $|-2K_{S_b}|$ of square $-4$, and a smooth K3 double cover branched along it.
2. Let $q:\mathcal S_V\to V$ be the blow-up of the trivial plane bundle along the ten disjoint node sections, and let $\mathcal C_V$ be the strict transform of the universal sextic. Put $J_0=\mathcal O_V(1)$, the pullback of the hyperplane line bundle of the projective linear system of sextics. Then
$$
\mathcal O(\mathcal C_V)\cong\omega_{\mathcal S_V/V}^{-2}\otimes q^*J_0 .
$$
There is a specified algebraic square root $J$ of $J_0$, with an isomorphism $J^2\cong J_0$, equivariant under $\PGL_3$ and $S_{10}$. Thus the cyclic cover defined by the half-line bundle $\omega_{\mathcal S_V/V}^{-1}\otimes q^*J$ and the canonical branch section exists globally. It is smooth and projective over $V$.
3. This construction descends to $B$ and $\bar B$, keeping the covering involution. The eleven lattice classes of the pulled-back hyperplane and the exceptional divisors descend on $B$; on $\bar B$ the ten exceptional classes are permuted by $S_{10}$.
4. The constructed family is an object of the cover-retaining stackification of the Coble cover functor, and has the original strict anticanonical presentation locally on the base. It is not asserted that $J_0$ is trivial globally, or that the globally untwisted anticanonical-line prestack is a stack.

:::

::: {.proof}

(1) The absence of a cubic through the ten nodes follows from Bézout: its intersection multiplicities with the irreducible sextic would sum to at least $20$, whereas the product of degrees is $18$. A different sextic double at the ten nodes would similarly have intersection multiplicity at least $40>36$. Consequently $|-K_S|=\emptyset$ and $|-2K_S|=\{C\}$. The strict transform is smooth and rational, and $C^2=36-4\cdot10=-4$. The fibrewise double cover with half-line $-K_S$ is smooth. Its canonical bundle is trivial by the double-cover formula; its irregularity is zero since its structure sheaf pushes forward to $\mathcal O_S\oplus\omega_S$, and $S$ is rational. It is connected since it is branched, hence is a K3 surface.

(2) The ten sections are disjoint and the relative blow-up is smooth and projective. On the projective linear system the universal equation has bidegree $(6,1)$, not $(6,0)$. Removing its multiplicity two along each centre gives the claimed line-bundle equality by the relative canonical divisor formula for the blow-up. The formerly written equality with the square of $\omega^{-1}$ alone omitted $J_0$.

**Construction of the square root.** Let $d=6$, and let $Q$ be the space of a point of $V$ together with an isomorphism $\mathbb P^1\xrightarrow{\sim}C_b$ from a fixed projective line to the strict transform of the sextic. The strict transforms form a smooth proper family of genus zero curves: at each node the blow-up separates the two branches, and the fibrewise strict transform is smooth. The space $Q\to V$ is its normalization-frame torsor under $\PGL_2$. It is locally trivial in the étale (and analytic) topology: choose three distinct smooth points of a fibre, extend them to disjoint sections locally, and use the unique projective coordinates sending them to $0,1,\infty$. Equivalently $Q$ is the space of triples of homogeneous binary forms $f=(f_0,f_1,f_2)$ of degree $d$, up to a simultaneous scalar, without common zero and defining a birational parametrization of an irreducible ten-nodal sextic, together with the ordering of its nodes. These descriptions agree in families: a map from the smooth normalization is its normalization parametrization, and the blow-up along the labelled ordinary nodes is the relative normalization. Thus $Q$ carries the pullback of the tautological line from the projective space of triples of forms, denoted $\mathcal O_Q(1)$. A normalization parametrization has degree $d$, because the pullback of a line to the normalization has degree $d$. Its three binary forms are consequently a point of the specified coefficient projective space.

For clarity we prove the degree and equivariance of the implicit equation. On the open locus of basepoint-free birational triples write $\ell_1,\ell_2$ for two linear forms on the target three-dimensional vector space. The homogeneous resultant
$$
R_f(\ell_1,\ell_2)=\operatorname{Res}\bigl(\ell_1(f),\ell_2(f)\bigr)
$$
is homogeneous of degree $d$ in each $\ell_i$ and degree $2d$ in $f$, by the Sylvester determinant. For independent $\ell_1,\ell_2$ it vanishes exactly when their intersection belongs to the image curve. The locus of dependent pairs of covectors has codimension two; the irreducible inverse image of the image curve on the independent-pair locus is the zero locus of its irreducible implicit equation evaluated on $\ell_1\times\ell_2$. Irreducibility here follows because the map from independent pairs to their intersection point has irreducible fibres (ordered bases of the two-dimensional space of forms vanishing there), locally trivial on affine coordinate charts. The vanishing has multiplicity one at a general smooth point of the image: take a line $\ell_1$ meeting the curve in $d$ distinct smooth transverse points, at which the normalization is an isomorphism, and vary $\ell_2$ through just one such point. The resultant product formula in the $d$ simple roots of $\ell_1(f)$ then has exactly one linear factor vanishing simply. Hence
$$
R_f(\ell_1,\ell_2)=F_f(\ell_1\times\ell_2)
$$
for a unique nonzero homogeneous sextic polynomial $F_f$ (using a fixed volume form to identify the exterior product with a target vector). The bidegrees agree and no extra factor can have zero set supported on the codimension-two dependent locus. Here we take the indicated normalization of the scalar of the implicit equation.

The coefficients of $F_f$ are polynomials homogeneous of degree $2d$ in the coefficients of $f$: substitute the rows $(X_2,0,-X_0)$ and $(0,X_2,-X_1)$ into $R_f$. Their cross product is $X_2(X_0,X_1,X_2)$, so the result is $X_2^d F_f(X)$. The coefficients with $X_2$-degree less than $d$ vanish on the dense open basepoint-free birational locus and therefore vanish identically as polynomials; dividing gives homogeneous degree-$2d$ coefficients. They never vanish simultaneously on $Q$. This proves the line-bundle isomorphism
$$
(Q\to V)^*\mathcal O_V(1)\cong\mathcal O_Q(2d)=\mathcal O_Q(12).
$$

It is equivariant: binary resultants are invariant under simultaneous $\SL_2$ substitutions (factor the binary forms into linear factors and use the determinant product formula). For $g\in\SL_3$, the cross product of $g^t\ell_1,g^t\ell_2$ is $g^{-1}(\ell_1\times\ell_2)$ under the fixed volume form. Thus $F_{gf}(X)=F_f(g^{-1}X)$ with the very same scalar normalization. The coefficients do not involve the ordering of the nodes. On $\mathcal O_Q(d)=\mathcal O_Q(6)$ the central $\mu_2$ of $\SL_2$ acts trivially, since $d$ is even, and the central $\mu_3$ of $\SL_3$ acts trivially, since $3$ divides $d$. Thus this line and its squared isomorphism are equivariant for the projective groups. Descend $\mathcal O_Q(6)$ along the $\PGL_2$-torsor to obtain the promised line $J$ on $V$, with the descended squared isomorphism $J^2\cong J_0$. The construction commutes with relabelling and is $\PGL_3$-equivariant. No global choice of a square root of a polynomial coefficient is involved.

The line $L=\omega_{\mathcal S_V/V}^{-1}\otimes q^*J$ has $L^2\cong\mathcal O(\mathcal C_V)$. The algebra $\mathcal O\oplus L^{-1}$, with multiplication given by the branch section, defines the double cover. It is finite locally free of degree two, with smooth fibres by (1), so flat and smooth over $V$; it is projective by finiteness over the projective blow-up. The involution acts by negation on $L^{-1}$.

(3) The family, algebra and branch are equivariant under the effective groups by the preceding construction. Descent along the principal $\PGL_3$-bundle and then along the quotient-stack atlas $B\to[B/S_{10}]$ gives the asserted genuine families, not just descended periods. The plane hyperplane line itself can be used locally; its cohomology class is invariant under all projectivities, hence descends as a section of the cohomology local system. The exceptional divisors are globally labelled on $B$ and permuted on the unlabelled quotient.  Pullback along the non-effective $\SL_3$ presentation introduces a trivially acting $\mu_3$ and does not change the monodromy image.

(4) Locally trivializing $J$ supplies the original presentation with half-line $\omega^{-1}$, and the cover and multiplication are intrinsic global data. It does not assert global triviality of the base twist. Different choices of a square root with its squared isomorphism differ by a $\mu_2$-torsor on the base, and twisting changes the integral cohomology transport by the corresponding central deck sign. Consequently the integral monodromy of a chosen presentation has to name its cover family. The above construction is one specified such choice.

:::

This is precisely the local-object condition in @prop:coble-cover-stackification-algebraic and @lem:coble-moduli-functor-stack.


All assertions about the local system of @lem:d2-local-system now apply to these actual families.

::: {.lemma #lem:d2a-moduli-stack title="What the plane-presentation quotient classifies"}

The effective space $B$ classifies labelled plane presentations of ten-nodal sextics; its stack quotient $\bar B=[B/S_{10}]$ classifies unlabelled plane presentations. The stack of such objects with the actual K3 cover retained is a $\mu_2$-gerbe over the effective presentation, trivialized by the family of @lem:d2-unpolarised-family. In particular neither effective presentation is the actual unpolarized stack of Coble covers.
:::

::: {.proof}
A plane presentation of the quotient with its nodes and the branch curve is equivalent to the plane sextic and its nodes: blowing up and contracting the marked exceptional curves are inverse constructions locally in families. The projective-frame charts of @lem:d2-plane-sextic-freeness show that the labelled quotient is a space. For fixed quotient and branch, two double covers differ locally by an isomorphism of their square-root line bundles carrying their multiplication sections to one another; the two choices of such isomorphism differ by the deck sign. In families their discrepancy is a square root of the trivial line with its squared trivialization, i.e. a $\mu_2$-torsor on the base, since the rational fibres have no nontrivial two-torsion line bundles and fibrewise trivial line bundles are pulled back locally from the base (proper-flat base change for $H^0$ and evaluation, as in @rmk:marked-coble-covers-after-huybrechts). This identifies the cover-retaining presentation stack with the product of the effective presentation and $B\mu_2$ once the specified global cover is chosen. The global classifier of the unmarked Coble objects is not this presentation; the precise failures of that comparison are @prop:coble-plane-model-comparison.
:::
::: {.remark #rmk:d2a-family-over-the-bases title="The family and the local system over the bases of D2a"}

Over the base $B=V/\PGL_3$ and the unlabelled base of @def:coble-family-unpolarized the family is that of @lem:d2-unpolarised-family(3) and the local system is that of @lem:d2-local-system. The eleven classes are $\PGL_3$-equivariant global sections over $V$, so they descend to $B$ with this family.
The family over $B$ is the descent of @lem:d2-unpolarised-family(2) along the principal bundle $V\to B$ (@lem:d2-labelled-base-monodromy), and its local system is @lem:d2-local-system.

The fibres are the surfaces $S_b=\Bl_{p_1,\dots,p_{10}}\PP^2$ for $b=(Z;p_1,\dots,p_{10})$, with $C_b$ the proper transform (@def:strict-transform) of $Z$; then $[C_b]=-2K_{S_b}$, $C_b^2=-4$, and the double cover of $S_b$ branched along $C_b$ is a K3 surface $X_b$ with covering involution $\iota_b$ (@lem:d2-unpolarised-family(1)).
The labelling of the ten exceptional curves is not part of the objects: the base $B=V/\PGL_3$ is the space of sextics with their ten nodes *named* (@not:d2-plane-sextic-base), and the objects over the unlabelled base $\bar B$ are unlabelled (@lem:d2-labelling-cover).
By @lem:d2-labelled-base-monodromy the group $\Gamma_\Co(B)$ of the presentation is also $\rho\qty{\pi_1(V,s)}$; it is a proper subgroup of the actual universal image by @thm:gamma-co-is-the-stack-monodromy. It is a subgroup of $\Orth(T_\Co)$ because $\bT$ is a local system of lattices with fibre $T_\Co$ and transport along a path (@def:path-connectedness) is an isometry (@prop:local-system-of-lattices-monodromy).
:::

::: {.lemma #lem:coble-family-base-change title="Base change changes the monodromy group by a subgroup"}

Let $p\colon B'\to B$ be a continuous map of arcwise connected, locally simply connected spaces, let $(\bL,\beta)$ be a local system of lattices (@def:local-system-of-lattices) on $B$, and let $s'\in B'$ with $p(s')=s$.
Then the monodromy group (@def:transport-and-monodromy) of $p^{-1}\bL$ is $\rho\qty{p_*\pi_1(B',s')}$, the image in $\Aut(\bL_s,\beta_s)$ of the subgroup $p_*\pi_1(B',s')$ of $\pi_1(B,s)$.
In particular it is contained in the monodromy group (@def:transport-and-monodromy) of $\bL$, and if $p$ is a covering of finite degree (@def:graded-object) then it has finite index (@def:index) in it.
:::

::: {.proof}

The pullback $p^{-1}\bL$ has stalk (@def:stalk) $\bL_{p(s')}$ at $s'$, and transport along a path (@def:path-connectedness) $\gamma$ in $B'$ is transport along $p\circ\gamma$ in $B$: both are computed on sections over the interval, and $p$ carries a trivializing open set of $\bL$ to an open set on which $p^{-1}\bL$ is trivial.
So the monodromy representation of $p^{-1}\bL$ is $\rho\circ p_*$ (@def:transport-and-monodromy).
The remaining statements are those of the image of a subgroup under a group morphism, and, for a covering of finite degree, of the finite index of $\pi_1(B',s')$ in $\pi_1(B,s)$.
:::

::: {.lemma #lem:d2-local-system title="The local system of lattices, and its monodromy group"}

Let $\mcx\to\mcs\to B$ be the family of @lem:d2-unpolarised-family(3).

1. $\bV\definedas R^2f_*\underline{\ZZ}_\mcx$ modulo torsion is a local system of lattices with the cup product (@prop:primitive-cohomology-vhs(1)), of rank $22$ and signature $(3,19)$.
2. The classes $\varepsilon_0$ of $\mcH$, and $\varepsilon_1,\dots,\varepsilon_{10}$ of $\mcE_1,\dots,\mcE_{10}$, are values of global sections of $\bV$, and their span $\bM$ is a local system of lattices with fibre $M=\generators{2}\oplus\generators{-2}^{\oplus10}\cong S_\Co$, primitive (@def:primitive-embedding) in $\bV$ and of signature $(1,10)$ (@prop:coble-is-the-ten-nodal-sextic-type).
3. $\bT\definedas\bM^{\perp\bV}$ is a local system of lattices with fibre $T_\Co=M^{\perp\lkt}\cong\generators{2}\oplus E(2)$ (@prop:coble-period-domain(2), [@DK13, (3.6)]), of rank $11$ and signature $(2,9)$.
4. On $\bar B$ the same construction gives a local system of lattices $\bT_{\bar B}$ with fibre $T_\Co$ and monodromy group $\Gamma_\Co(\bar B)$, and $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)$ because $\bT_{\bar B}|_B=\bT$; the classes $\varepsilon_i$ are permuted by the elements of $S_{10}$ and fixed by no other generator. Both images are contained in the actual universal image by pullback along the classifying maps.
:::

::: {.proof}

(1) is [@prop:primitive-cohomology-vhs(1)], the fibres being K3 surfaces by @lem:d2-unpolarised-family(1). (2) Each $\mcE_i$ is a relative divisor, so its class is a global section of $\bV$; so is $\mcH$. The fibre of the span is spanned by the classes $e_0,\dots,e_{10}$ of [@DK13, §3], which is $M$ there, primitive in $L_{\mathrm{K3}}$ and of signature $(1,10)$; primitivity is an open condition on the fibre, so the span is primitive throughout (@prop:coble-is-the-ten-nodal-sextic-type). (3) is the orthogonal complement of (2) in (1). (4) The map of quotient stacks $B\to\bar B$ is a principal $S_{10}$-bundle of stacks (@lem:d2-labelling-cover), so $\pi_1(B)$ is a normal subgroup of $\pi_1(\bar B)$ with quotient $S_{10}$ (@lem:d2-label-lift(2)), the pullback $\bT_{\bar B}|_B$ is $\bT$, and the monodromy group of $\bT$ is the image of $p_*\pi_1(B)$ in that of $\bT_{\bar B}$ (@lem:coble-family-base-change); hence $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)$, and no statement is made about $\Gamma_\Co$ itself. The action of a permutation of the labels on the classes $\varepsilon_i$ is the permutation of the corresponding sections, and $\PGL_3$ acts trivially on the cohomology classes of the fibre.
:::


::: {.remark #rmk:d2-presentation-cover-choice title="The choice of a lift of the projective local system"}

Hereafter the symbols $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ for the particular genuine families refer to @lem:d2-unpolarised-family, with the resultant square root. On the effective bases the period map determines the projective group, not the sign of integral transport. The exact projective images are computed in @thm:gamma-co-is-stable and @thm:gamma-co-sextic-group. Passing to the equation-marked base $\widehat V$ realizes the full stable group, and passing to the cover-retaining plane-presentation gerbe realizes the deck sign. These are different bases. The former proof using all meridians as prescribed short-root reflections did not check the global square-root descent or its sign along those meridians and cannot be used to determine the sign on $B$. This correction does not affect the universal unmarked or numerical degree-two stack groups of @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.lemma #lem:d2-labelled-base-monodromy title="The family and the local system over the base $B=V/\PGL_3$"}

The family and the local system of @lem:d2-unpolarised-family(3) and @lem:d2-local-system descend to the base $B$ of the principal bundle of @lem:d2-plane-sextic-freeness(3), and the monodromy group (@def:transport-and-monodromy) of $\bT$ over $B$ is $\rho\qty{\pi_1(B,s)}=\rho\qty{\pi_1(V,s)}$, the group $\Gamma_\Co(B)$ of the presentation $B$ (@def:gamma-co-groups(1)). It is distinct from $\Gamma_\Co=\Orth^+(T_\Co)$, the actual universal image of @thm:gamma-co-is-the-stack-monodromy. The group is a subgroup of $\Orth(T_\Co)$ and lies in $\Orth^+(T_\Co)$ (@lem:monodromy-is-spinor-positive).
:::

::: {.proof}

The family and $\bT$ are $\PGL_3$-equivariant (@lem:d2-unpolarised-family(3)), so they descend to the base $B$ of the principal bundle $V\to B$. A loop of $B$ lifts to a path (@def:path-connectedness) of $V$ by local triviality and compactness of $[0,1]$; the lift ends at $gs$ for some $g\in\PGL_3$, and since $\PGL_3$ is connected a path from $e$ to $g$ turns it into a loop of $V$ over the given loop. Hence $\pi_1(V,s)\to\pi_1(B,[s])$ is surjective. The monodromy group (@def:transport-and-monodromy) of the descended system on $B$ is $\rho\qty{\pi_1(B,[s])}$, and its pullback to $V$ is $\bT$, so it equals $\rho\qty{\pi_1(V,s)}=\Gamma_\Co(B)$, which is the labelled-base monodromy group; no identification with $\Gamma_\Co$ of @def:gamma-co-groups(1) is used, that being research#797, item 6. Transport is an isometry (@prop:local-system-of-lattices-monodromy), so $\Gamma_\Co(B)\leq\Orth(T_\Co)$, and the monodromy of a family over a connected base lies in the component of the orthogonal group that preserves the period (@lem:monodromy-is-spinor-positive).
:::

::: {.theorem #thm:quotient-stack-fundamental-group title="The fundamental group and the monodromy of the quotient stack of a connected group"}

Let $G$ be a path-connected Lie group (@def:group) acting smoothly on a connected manifold $V$, let $p\colon V\to[V/G]$ be the quotient stack, $s\in V$ and $[s]$ its image. Then:

1. $p_*\colon\pi_1(V,s)\to\pi_1([V/G],[s])$ is onto, and its kernel (@def:kernel-cokernel) is the image of $\pi_1(G,e)\to\pi_1(V,s)$ under $g\mapsto g\cdot s$. Hence $\pi_1([V/G],[s])$ is $\pi_1(V,s)$ modulo the image of $\pi_1(G,e)$.
2. For a local system of abelian groups $\bL$ on $[V/G]$ and a loop $\gamma$ of $V$ at $s$, the transport of $\bL$ along the loop $p\circ\gamma$ of $[V/G]$ is the transport of the pullback $p^*\bL$ along $\gamma$ (@def:transport-and-monodromy); hence the monodromy group of $\bL$ is that of $p^*\bL$.

Nothing is assumed about a pair representation of the loops of $[V/G]$.
:::

::: {.proof}

(2) Transport along a path is computed on sections over the interval (@def:transport-and-monodromy), and a section of $p^*\bL$ over an interval of $V$ is a section of $\bL$ over its image in $[V/G]$; so the transport of $p^*\bL$ along $\gamma$ and that of $\bL$ along $p\circ\gamma$ are the same isomorphism of stalks (@def:stalk). The monodromy groups are the images of the respective representations, and the second is the first by what was just said.

*The covering correspondence.* $V$ is a connected manifold, hence connected, locally path-connected and semilocally simply connected (@def:path-connectedness), so the connected coverings of $V$ correspond to the subgroups of $\pi_1(V,s)$ ([@Hat02, Theorem 1.38]), and a local system of sets on $[V/G]$ is a $G$-equivariant local system on $V$ (@thm:quotient-local-system-descent(1)). Let $W\to V$ be the connected covering belonging to $H\leq\pi_1(V,s)$. The action $G\times V\to V$ lifts to $G\times W\to W$ exactly when the map $G\times W\to V$, $(g,w)\mapsto g\cdot\pi(w)$, lifts to $W$; the product $G\times W$ is connected, and the lifting criterion for coverings [@Hat02, Proposition 1.33] says that a lift exists exactly when the image of $\pi_1(G\times W)$ in $\pi_1(V,s)$ lies in $H$. That image is generated by the images of the two factors, $K$ and $H$; so the action lifts exactly when $K\subseteq H$. The connected coverings of $[V/G]$ are therefore the subgroups of $\pi_1(V,s)$ that contain $K$, and not the subgroups normalised by $K$.

*The universal cover.* $\pi_1([V/G],[s])$ is defined by the loops of the stack ([@Noo05, Definition 17.5]); that it is the deck group of a universal covering is the Galois correspondence for coverings of a topological stack, [@Noo05, Theorem 18.19 and Corollary 18.20], the statement used at @thm:monodromy-exact-sequence. Its hypotheses are checked: $[V/G]$ is connected, $V$ being connected and $p$ onto, and it is locally path connected and semilocally $1$-connected in the sense of [@Noo05, Definition 18.2], the two conditions being local on the atlas, whose charts are the small contractible open sets of the manifold $V$. By [@Noo05, Corollary 18.20] the universal covering corresponds to the trivial subgroup of $\pi_1([V/G],[s])$; among the coverings just listed, the subgroups containing $K$, the one that is universal is $H=K$, every other one containing it. Its deck group is $\pi_1(V,s)/K$, by the centrality below, so $\pi_1([V/G],[s])=\pi_1(V,s)/K$, which is (1). *Check on the translation action.* For $G=S^1$ acting on $V=S^1$ by translations, the orbit map is onto $\pi_1$ and $K=\pi_1(V,s)$, so the dictionary lists only $H=\pi_1(V,s)$, with trivial deck group, and $\pi_1([V/S^1],[s])=1$, as it must be for the quotient of $G$ by its own translation action.

*$K$ is central.* Let $\gamma$ be a loop of $G$ at $e$ and $\alpha$ a loop of $V$ at $s$, and consider the map $S^1\times S^1\to V$, $(t,u)\mapsto\gamma(t)\cdot\alpha(u)$. Its restriction to the circle $u=0$ is the orbit loop $t\mapsto\gamma(t)\cdot s$, whose class is in $K$, and its restriction to $t=0$ is $\alpha$; the two commute (@def:commutative-diagram) in $\pi_1(V,s)$, because the two ways around the boundary of the square are homotopic through the map of the square. So every element of $K$ commutes with every loop of $V$, $K$ is central in $\pi_1(V,s)$, hence normal, and the quotient $\pi_1(V,s)/K$ of (1) is a group.
:::

::: {.lemma #lem:d2a-monodromy-of-the-stack title="The monodromy of the base $B=V/\PGL_3$ is the monodromy on $V$"}

Let $G$ be a path-connected Lie group acting smoothly on a connected manifold $V$, let $p\colon V\to[V/G]$ be the quotient stack, and let $\bL$ be a $G$-equivariant local system of lattices on $V$: a local system with isomorphisms (@def:isomorphism-of-objects) $\varphi_g(v)\colon\bL_v\to\bL_{gv}$ for $g\in G$ and $v\in V$, continuous in $(g,v)$, with $\varphi_e=\id$ and $\varphi_{gh}(v)=\varphi_g(hv)\circ\varphi_h(v)$. By @thm:quotient-local-system-descent(1), applied to the topological action groupoid, it descends to a local system $\bL_{[V/G]}$ on $[V/G]$ with its comparisons along the $2$-morphisms and their cocycle conditions, and whose pullback is $\bL$. Let $s\in V$ and identify $\bL_s$ with a lattice $T$.

1. The loops of $[V/G]$ at $[s]$ are the images of the loops of $V$ at $s$, by the surjectivity of $p_*$ (@thm:quotient-stack-fundamental-group(1)); no representation of them beyond that is used.
2. The monodromy group (@def:transport-and-monodromy) of $\bL_{[V/G]}$ on $[V/G]$ equals the image $\rho\qty{\pi_1(V,s)}\leq\Orth(T)$ of the monodromy representation of $\bL$ on $V$: transport along a loop of $[V/G]$ is transport of $\bL$ along a loop of $V$ (@thm:quotient-stack-fundamental-group(2)), and one of the two inclusions is the surjectivity of (1).
3. For $G=\PGL_3$ acting on $V$ as in @not:d2-plane-sextic-base and $\bL=\bT$ of @lem:d2-local-system, the equivariance of @lem:d2-unpolarised-family(3) gives $\Gamma_\Co(B)=\rho\qty{\pi_1(V,s)}$. The pullback of this chosen family to the $\mu_3$-gerbe $[V/\SL_3]\to B$ has the same image: the kernel acts trivially on its cohomology, and the connected-group calculation also applies to $\SL_3$. These are presentation images, strictly smaller than the universal $\Gamma_\Co$ by @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proof}

*Surjectivity, transport, and the two clauses.* Clause 1 is @thm:quotient-stack-fundamental-group(1): $p_*$ is onto. Clause 2 is its part (2): transport of $\bL_{[V/G]}$ along the image of a loop $\gamma$ of $V$ is transport of $p^*\bL_{[V/G]}=\bL$ along $\gamma$, so every monodromy operator of $\bL_{[V/G]}$ is one of $\bL$, and conversely by the surjectivity of clause 1.

*The groups and the space.* $\SL_3(\CC)$ is path connected: it is generated by the elementary matrices $E_{ij}(\lambda)=\id+\lambda e_{ij}$ by Gaussian elimination, and $t\mapsto E_{ij}(t\lambda)$ joins the identity to each generator. Its quotient $\PGL_3(\CC)$ is therefore path connected too. The space $V$ is a connected complex manifold: its forgetful map to the smooth ten-$A_1$ sextic stratum is a covering, and $V$ is path connected (@lem:d2-incidence-connected; [@YZZ25, §2.1]). The family and its eleven classes are $\PGL_3$-equivariant by @lem:d2-unpolarised-family(3), so (2) applies to this effective quotient. Pullback along $\SL_3\to\PGL_3$ gives the same calculation on the non-effective quotient, with trivial central $\mu_3$-action. This proves (3); the actual unmarked stack is the different quotient of @thm:coble-chamber-stack-presentations.

*The choices.* A path from $s$ to $s'$ conjugates $\rho\qty{\pi_1(V,s)}$ to $\rho\qty{\pi_1(V,s')}$, and another isometry $\bL_s\iso T$ conjugates the subgroup in $\Orth(T)$; so the group is well defined up to conjugacy, and is a subgroup of $\Orth(T_\Co)$ once the isometry of @def:coble-family-unpolarized is fixed.
:::

::: {.lemma #lem:coble-family-labelled-monodromy title="The labelled family has monodromy in $\widetilde\Orth^+ (T_\Co)$"}

On base 3 of @def:coble-family-unpolarized, the base $B=V/\PGL_3$, the monodromy group (@def:transport-and-monodromy) of $\bT$, that is $\Gamma_\Co(B)=\rho\qty{\pi_1(B,s)}$ (@def:gamma-co-groups(1)), is contained in $\widetilde\Orth^+(T_\Co)$. The inclusion is strict in the universal group, by @thm:gamma-co-is-the-stack-monodromy and @thm:gamma-co-sextic-group(3).
:::

::: {.proof}

The eleven classes of @lem:d2-local-system(2) are values at $s$ of global sections of $\bV$, and $\bM$ is their span, primitive (@def:primitive-embedding) and nondegenerate (@def:polarization) of signature $(1,10)$ (@lem:d2-local-system(2), @prop:coble-is-the-ten-nodal-sextic-type).
So @cor:lattice-polarized-k3-monodromy applies: the restriction of the monodromy to $T_\Co=\bM^{\perp\bV}$ takes values in $\widetilde\Orth^+(T)$.
That group is $\Orth^+(T_\Co)\intersect\discriminantkernel{T_\Co}$, which is $\widetilde\Orth^+(T_\Co)$ (@def:gamma-co-groups, @prop:gamma-co-images(1)).
:::

::: {.lemma #lem:d2-label-lift title="A path from $s$ to every $S_{10}$-translate, and the fundamental-group sequence"}

Let $B=V/\PGL_3$ be the base $B=V/\PGL_3$, a path connected complex analytic space on which $S_{10}$ acts (@not:d2-plane-sextic-base, @lem:d2-incidence-connected(3)), let $\bar B=[B/S_{10}]$ be the quotient stack, and let $s\in B$ map to $[s]\in\bar B$. Then:

1. For every $\sigma\in S_{10}$ there is a path (@def:path-connectedness) of $B$ from $s$ to $\sigma s$.
2. The assignment that sends an orbifold loop $(\sigma,\tilde\gamma)$ of $\bar B$ at $[s]$ to $\sigma^{-1}$ is a surjective homomorphism $\pi_1(\bar B,[s])\to S_{10}$ whose kernel is the image of $\pi_1(B,s)$; equivalently, the assignment to the pair of its group element $\sigma$ is a surjective anti-homomorphism for the product convention of @def:transport-and-monodromy. In particular
$$1\too\pi_1(B,s)\too\pi_1(\bar B,[s])\too S_{10}\too1$$
is exact.
:::

::: {.proof}

1. $B$ is path connected (@lem:d2-incidence-connected(3)), so any two of its points are joined by a path; take the endpoints $s$ and $\sigma s$. This is the whole content of the clause, and it is not a formality: a *constant* path joins $s$ to $\sigma s$ only when $\sigma s=s$, so surjectivity in 2. cannot be read off the constant loop.

2. An orbifold loop of $\bar B$ at $[s]$ is a pair $(\sigma,\tilde\gamma)$ with $\tilde\gamma$ a path of $B$ from $s$ to $\sigma s$ --- this is the pair representation of @lem:orbifold-monodromy-of-a-nonfree-quotient, giving a $G$-loop of the action groupoid in the sense of [@BH99, Definition III.G.3.6] --- and such a pair exists for every $\sigma$ by 1. The class of $(\sigma,\tilde\gamma)$ depends only on $\sigma$ and on the homotopy class of $\tilde\gamma$ rel endpoints. For two loops $(\sigma,\tilde\gamma)$ and $(\sigma',\tilde\delta)$, the composite with the convention of @def:transport-and-monodromy, in which the left loop is traversed after the right, lifts from $s$ by $\tilde\delta$ followed by the $\sigma'$-translate of $\tilde\gamma$, and ends at $\sigma'\sigma s$; so the group element of the composite is $\sigma'\sigma$, the assignment to the pair of its group element is an anti-homomorphism, and $(\sigma,\tilde\gamma)\mapsto\sigma^{-1}$ is a homomorphism. It is onto by 1. A loop in its kernel has $\sigma=e$, so it is a pair $(e,\tilde\gamma)$ with $\tilde\gamma$ a loop of $B$ at $s$: the kernel is the image of $\pi_1(B,s)$. A loop of $B$ that becomes null-homotopic in $\bar B$ is null-homotopic in $B$, because $B\to\bar B$ is the quotient by the finite group $S_{10}$ and a null-homotopy of the image lifts at the loop. So $\pi_1(B,s)\to\pi_1(\bar B,[s])$ is injective (@def:injective-map) with that image, and the sequence is exact.
:::

::: {.lemma #lem:d2-labelling-cover title="The labels are a principal $S_{10}$-bundle of stacks"}

Let $B=V/\PGL_3$ and $\bar B=[B/S_{10}]=[V/(\PGL_3\times S_{10})]$ be the effective presentation bases of @not:d2-plane-sextic-base. Then the quotient map $p\colon B\to\bar B$ is a principal $S_{10}$-bundle in the category of stacks: the morphism
$$S_{10}\times B\too B\times_{\bar B}B,\qquad (\sigma,b)\longmapsto (b,\sigma b)$$
is an equivalence, and $p$ is finite étale of degree (@def:graded-object) $10!=3\,628\,800$.
Consequently the fundamental-group sequence of @lem:d2-label-lift(2) applies. The induced map of coarse spaces $V/\PGL_3\to V/(\PGL_3\times S_{10})$ is not asserted to be a covering; no freeness of the $S_{10}$-action on $B$ is used. The quotient $[V/(\SL_3\times S_{10})]$ is a different stack: its map to $\bar B$ is the $\mu_3$-gerbe of @not:d2-plane-sextic-base.
:::

::: {.proof}

*The fibre product.* The two actions commute, so $[B/S_{10}]\cong[V/(\PGL_3\times S_{10})]$, and it suffices to prove the statement for the quotient map $X\to[X/H]$ of a stack $X$ by a finite group $H$. An object of $X\times_{[X/H]}X$ over a test space $T$ is a pair $(x,x')$ of objects of $X(T)$ together with an isomorphism of their images in $[X/H](T)$; such an isomorphism is an $H$-arrow; an $H$-equivariant automorphism of the trivial $H$-torsor is right multiplication by an $h\in H$, so the arrow determines $h$, and $x'\cong hx$. So the fibre product is $H\times X$ and the displayed morphism is an equivalence; $X\to[X/H]$ is then a torsor under $H$, hence finite étale of degree $\abs{H}$.

*The exact sequence.* The fibre product above proves that $B\to[B/S_{10}]$ is a representable finite étale $S_{10}$-torsor, hence a covering of analytic stacks. Its path- and homotopy-lifting properties are those of this stack covering, not of the coarse quotient map. Together with the path connectedness of $B$, they give the exact sequence of @lem:d2-label-lift(2). Surjectivity onto $S_{10}$ uses the paths from $s$ to $\sigma s$ constructed in its clause (1).

*The coarse spaces and the central gerbe.* A projectivity $g$ with $gZ=Z$ and $gp_i=p_{\sigma(i)}$ identifies $(Z;p_1,\dots,p_{10})$ with its $\sigma$-translate in $V$. Its image in $B$ is therefore fixed by $\sigma$, and the corresponding point of $[B/S_{10}]$ has isotropy. This does not affect the stack torsor statement. Finally, the kernel of $\SL_3\times S_{10}\to\PGL_3\times S_{10}$ is the central subgroup $\mu_3$, acting trivially on $V$. Lifts of a target torsor exist locally, and their automorphisms over the fixed target are exactly $\mu_3$; hence the induced map of quotient stacks is a $\mu_3$-gerbe. The coarse quotients agree because the orbits agree, but the quotient stacks retain different inertia.
:::

::: {.lemma #lem:coble-invariant-lattice-in-families title="The invariant lattice of a family of Coble covers: the marking on the base $B=V/\PGL_3$, and the isotropy of the stack"}

Let $\qty{f\colon\mcs\to B,\ \pi\colon\mcx\to\mcs,\ \iota}$ be a family of Coble covers over a connected base, that is an object of the functor $\mcM_\Co$ of @def:coble-moduli-functor over $B$, with $B$ an arcwise connected and locally simply connected complex space, and put
$$
\bM_b \definedas H^2(\mcx_b,\ZZ)^{\iota_b} = \ker\qty(\iota_b^* - \id).
$$

1. $\bM$ is a local system of lattices (@def:local-system-of-lattices) of fibre $M=\generators{2}\oplus\generators{-2}^{\oplus10}$, of $2$-elementary type $(11,11,1)$, rank $11$ and signature $(1,10)$, primitive (@def:primitive-embedding) in $R^2(f\pi)_*\underline\ZZ_\mcx$. The pullback $\pi_b^*\colon H^2(\mcs_b,\ZZ)\to\bM_b$ is injective, is an isomorphism after $\tensor\QQ$, and satisfies $\pi_b^*\alpha\cdot\pi_b^*\beta=2(\alpha\cdot\beta)$; on the labelled family of @def:coble-family-unpolarized it is an isomorphism over $\ZZ$.
2. On the base $B=V/\PGL_3$ of @not:d2-plane-sextic-base the eleven classes $\varepsilon_0,\dots,\varepsilon_{10}$ of @lem:d2-local-system(2) are global sections of $\bM$ whose values span $\bM_b$ at every $b$; hence the transport along any path (@def:local-system-of-lattices) is the identity in that frame, $\bM$ is isomorphic to the constant system $\underline M$, and the eleven classes are a **marking of $M$ in families**. In particular the monodromy representation $\pi_1(B,s)\to\Aut(M)$ of $\bM$ is trivial. Since $\pi_1(B,s)$ is the kernel of $\pi_1(\bar B,[s])\to S_{10}$ (@lem:d2-label-lift(2)), that kernel acts trivially on $\bM$.
3. By @thm:quotient-local-system-descent, whose hypotheses hold for the finite group $S_{10}$ acting on the locally simply connected complex space $B$, $S_{10}$-equivariant local systems of lattices on $B$ are equivalent to local systems of lattices on $\bar B=[B/S_{10}]$, with pullback along $B\to\bar B$ inverse to descent, including the comparisons along $2$-morphisms and their cocycle conditions. On the plane-sextic quotient stack $\bar B$ the monodromy group of the descended system $\bM$ is exactly $S_{10}$, of order $10!=3\,628\,800$, acting by permutation of $\varepsilon_1,\dots,\varepsilon_{10}$ with $\varepsilon_0$ fixed; $\bM$ is there the constant $\underline M$ twisted by the finite étale $S_{10}$-torsor $p\colon B\to\bar B$ of @lem:d2-labelling-cover, and is not itself constant. This is a statement about $\bar B$ and **not** about $\mcM_\Co$: it sees neither the plane-model equivalences nor the automorphisms of a fibre.
4. On $\mcM_\Co$ the isotropy contributes, and at an unnodal member its contribution is infinite. An automorphism $g$ of $S_b$ fixes $K_{S_b}$, hence preserves the unique anti-bicanonical curve $C_b$, hence lifts to an automorphism $\tilde g$ of the cover commuting with $\iota_b$, unique up to $\iota_b$; and $\tilde g^*\pi_b^*=\pi_b^*g^*$. So in the frame $e_0=\pi^*H$, $e_i=\pi^*E_i$ the isotropy acts on $\bM_b$ by the action of $g^*$ on $\Pic(S_b)=\generators{H,E_1,\dots,E_{10}}$, read in the same coordinates. At an unnodal classical member, for the Bertini involution $\sigma_I$ of @lem:coble-automorphism-group-is-infinite(0)--(1), that is
$$
e_0\longmapsto 17e_0-6\tsum_{i\in I}e_i,\qquad e_i\longmapsto 6e_0-3e_i-2\tsum_{j\in I,\ j\neq i}e_j\ \ (i\in I),\qquad e_a, e_b\longmapsto e_a, e_b,
$$
and $\sigma_I^*\sigma_J^*$ has characteristic polynomial $(t-1)^7(t+1)^2(t^2-14t+1)$, of infinite order (@lem:coble-automorphism-group-is-infinite(2)); at such a member the image contains $W_{10}(2)$ ([@CD12, Theorem 3.5], whose hypothesis is that $S_b$ is unnodal; @rmk:coble-automorphisms-infinite(1)). The monodromy group of $\bM$ on the classical substack is generated by the contributions of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions: the image of $\pi_1(\bar B,[x])$, the loops attached to the plane-model arrows, and the isotropy. By (2) the kernel $\pi_1(B,s)$ of $\pi_1(\bar B,[s])\to S_{10}$ acts trivially, and by (3) the first contribution is exactly the relabelling group $S_{10}$; the effective contributions are therefore the relabellings of (3), the plane-model equivalences, and this image of the isotropy. The first and third of them already give a group that is **not** contained in $S_{10}$, the Bertini action on $M$ not being a permutation of the frame; hence $\bM$ is **not** the constant system on $\mcM_\Co$. At an unnodal classical member the image of $\Aut(S_b)$ in $\Aut(M)$ is **infinite**: the product $\sigma_I^*\sigma_J^*$ of two Bertini involutions displayed above has infinite order (@lem:coble-automorphism-group-is-infinite(2)), and it lies in that image because the Bertini involutions are automorphisms of $S_b$ at every such member (@lem:coble-automorphism-group-is-infinite(0)); there the image contains the whole subgroup $W_{10}(2)$ (@rmk:coble-automorphisms-infinite(1)). At the objects of [@Kon21, Table 2] it is finite (@rmk:coble-automorphisms-infinite(2)); one member with infinite image suffices for what follows, since the monodromy group of $\bM$ on $\mcM_\Co$ contains the image of the isotropy at each object. The period argument gives finiteness on the *other* summand and not on this one: an automorphism preserves the splitting $H^2(X_b,\ZZ)=M_b\oplus T_\Co$ of @lem:d2-local-system(2)--(3) and acts on $T_\Co$ through a map fixing the period $2$-plane $P=H^{2,0}(X_b)$, so its image in $\Orth(T_\Co)$ lies in $\Stab_{\Orth(T_\Co)}(P)$, finite by @lem:period-stabiliser-finite. That lemma is about a lattice of signature $(2,n)$ with $P$ positive definite, which is $T_\Co$ of signature $(2,9)$ and **not** $M$ of signature $(1,10)$. The plane-model contribution is not computed here, and no generation statement is made for the class of @def:coble-moduli-functor beyond that; on the classical substack the exact group is @thm:coble-monodromy-on-m-classical. The identification of the first contribution with $S_{10}$ and the resulting lower bound use @thm:quotient-local-system-descent through (3); the Bertini and isotropy computations are independent of that theorem.

*Departure, and the repair it forced.* An earlier form of this lemma concluded from (3) that $\operatorname{Mon}_{\mcM_\Co}(\bM)=S_{10}$ and that every family over a connected base has monodromy inside $S_{10}$, transferring (3) along the comparison $\bar B\to\mcM_\Co$. Both conclusions are withdrawn: the essential surjectivity of @prop:coble-plane-model-comparison(1) is proved only for the classical subfamily (@rmk:coble-class-smooth-antinbicanonical), so the smooth atlas of @prop:coble-stack-as-quotient gives no transfer to the whole widened stack, and (4) exhibits the isotropy as a contribution (3) does not see.
:::

::: {.proof}

(1) $\iota$ is an involution of the local system $R^2(f\pi)_*\underline\ZZ_\mcx$: the involution of each fibre, $\iota_b^2=\id_{\mcx_b}$ being a morphism of the family. A fixed sublattice of a free $\ZZ$-module under an involution is saturated (if $nx\in\ker(\iota^*-1)$ then $n(\iota^*-1)x=0$ and $\iota^*-1$ is a homomorphism of free modules, so $(\iota^*-1)x=0$), so $\bM$ is a primitive local subsystem, and it is a local system of lattices once its rank is constant and the restricted form is nondegenerate. For the fibre: $\iota_b$ has the single smooth rational curve $\pi_b^{-1}(C_b)$ as fixed locus, so $\chi(\Fix\iota_b)=2$ and Lefschetz gives $\trace(\iota_b^*\mid H^2)=0$, hence rank $11$ in each eigenspace; the $(+1)$-eigenspace is $\pi_b^*\Pic(\mcs_b)=S_\Co\cong M$ of type $(11,11,1)$ (@prop:coble-invariant-lattice), and that type is unique by @thm:two-elementary-classification, whose hypothesis that both signature entries be nonzero holds, the signature being $(1,10)$. Nondegeneracy: over $\QQ$ the two eigenspaces are orthogonal and the involution preserves the form, so each is nondegenerate, that of $\bM_b$ of signature $(1,10)$. For the pullback, $\pi_{b*}\pi_b^*=2\id$ gives injectivity, $\pi_{b*}\pi_b^*=\id+\iota_b^*$ gives $x=\tfrac12\pi_b^*\pi_{b*}x$ for $x$ fixed by $\iota_b^*$, and the projection formula gives $\pi_b^*\alpha\cdot\pi_b^*\beta=\deg(\pi_b)(\alpha\cdot\beta)=2(\alpha\cdot\beta)$; the integral statement on the labelled family is the basis computation of @prop:coble-invariant-lattice. (2) The sections are @lem:d2-local-system(2), and they descend from $V$ to $B$ because they are $\SL_3$-invariant (@rmk:d2a-family-over-the-bases); their values span the fibre by the same item. Transport along a path carries the value at one end of a section to its value at the other (@def:transport-and-monodromy), so in the frame they give every transport matrix is the identity; the monodromy representation is trivial, and a local system with trivial monodromy on a connected and locally simply connected base is constant [@Voi07, Corollary 3.10], as in @lem:sublocal-system-of-constant-sheaf. Since @lem:d2-label-lift(2) identifies $\pi_1(B,s)$ with the kernel of $\pi_1(\bar B,[s])\to S_{10}$, that kernel acts trivially on $\bM$. (3) @thm:quotient-local-system-descent supplies the descended system. By @lem:d2-labelling-cover the map $p\colon B\to\bar B$ is a principal $S_{10}$-bundle in the category of stacks and its pullback of $\bM$ is $\bM$, which (2) trivializes. An orbifold loop of $\bar B$ at $[s]$ is a pair $(\sigma,\tilde\gamma)$ with $\tilde\gamma$ a path of $B$ from $s$ to $\sigma s$, in the pair representation of @lem:orbifold-monodromy-of-a-nonfree-quotient used at @lem:d2-label-lift(2). The local system $\bM$ on $\bar B$ is the descent of the constant system $\underline M$ on $B$ with the $S_{10}$-equivariant structure of @lem:d2-unpolarised-family(3); let $\varphi_\sigma\in\Aut(M)$ be the action of $\sigma$ on the frame, so that $\sigma\mapsto\varphi_\sigma$ is the representation of the descent and $\varphi_\sigma(\varepsilon_i)=\varepsilon_{\sigma(i)}$, the inverse of the index convention $\mcE_i\mapsto\mcE_{\sigma^{-1}(i)}$ written there, which is an anti-homomorphism in $\sigma$ and so the inverse of the homomorphism of the descent. By @lem:orbifold-monodromy-of-a-nonfree-quotient(2) the transport along $(\sigma,\tilde\gamma)$ is $\varphi_\sigma^{-1}$, the permutation $\varepsilon_i\mapsto\varepsilon_{\sigma^{-1}(i)}$; for two loops $(\sigma,\tilde\gamma)$ and $(\tau,\tilde\delta)$ the group element of the composite is $\tau\sigma$ (@lem:d2-label-lift(2)) and $\varphi_{\tau\sigma}^{-1}=\varphi_\sigma^{-1}\varphi_\tau^{-1}$, so the transport is a homomorphism in the pair. The map $\pi_1(\bar B,[s])\to S_{10}$, $(\sigma,\tilde\gamma)\mapsto\sigma^{-1}$, is a surjective homomorphism (@lem:d2-label-lift(2)), so the monodromy group is exactly $S_{10}$, and $\sigma$ permutes $\varepsilon_1,\dots,\varepsilon_{10}$ while fixing $\varepsilon_0$ (@lem:d2-local-system(4)), so the system is not constant on $\bar B$. (4) The lifts: $g$ acts on $H^0(-2K)$ in one dimension, so $g^*C_b=C_b$ for the unique member $C_b$ of $\abs{-2K_{\mcs_b}}=\theset{C_b}$ (@def:coble-surface-family); the double cover is branched along $C_b$, so $g$ lifts, and two lifts differ by the deck transformation $\iota_b$. Then $\tilde g^*\pi_b^*=\pi_b^*g^*$ because both sides are the pullback of $g^*$ along $\pi_b$, and the displayed matrix is @lem:coble-automorphism-group-is-infinite(1) transported by $\pi_b^*$ into the frame $e_i=\pi_b^*E_i$, $e_0=\pi_b^*H$ of @prop:coble-invariant-lattice; the characteristic polynomial and the infinite order are @lem:coble-automorphism-group-is-infinite(2). That the system on $\mcM_\Co$, on which the isotropy acts, is the descent of the system of the family: an isomorphism of objects is an isomorphism of the covers commuting with the involutions, hence an isometry carrying $M_b$ to $M_{b'}$, which is the argument the volume uses for $\bT$ (@prop:gamma-co-on-the-coble-stack). Hence the monodromy group on $\mcM_\Co$ contains $S_{10}$ by (3); independently of (3) it contains the Bertini image of $\Aut(S_b)$ by the computation above, and that image is not a permutation of the frame. Its image on $M$ is **infinite**, the product $\sigma_I^*\sigma_J^*$ computed above having infinite order, and no finiteness on $M$ is used or available: what the period bounds is the action on the other summand, where the image fixes the period $2$-plane $P\subset T_\Co\tensor\RR$ and so lies in $\Stab_{\Orth(T_\Co)}(P)$, finite by @lem:period-stabiliser-finite, whose hypotheses --- signature $(2,9)$ and $P$ positive definite --- hold for $T_\Co$ and fail for $M$ of signature $(1,10)$. So the group is not contained in $S_{10}$, and a constant system has trivial isotropy action, so $\bM$ is not constant on $\mcM_\Co$.
:::

::: {.lemma #lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer title="The group acting on the invariant lattice: the canonical class is fixed, and the stabilizer of its class bounds it on both sides"}

Let $M=\generators{e_0,\dots,e_{10}}$ be the invariant lattice $\pi^*\Pic(S_b)=\generators{2}\oplus\generators{-2}^{\oplus10}$ of @prop:coble-invariant-lattice, and
$$
K \definedas -3e_0+\tsum_{i=1}^{10}e_i = \pi^*K_{S_b},\qquad K^2=2\cdot 9-2\cdot 10=-2,
$$
the class $\pi^*K_{S_b}=-[\Fix\iota_b]$ of @lem:d2-unpolarised-family(1), the negative of the fixed curve, of square $-2$. Let $G\subseteq\Orth(M)$ be the image of the group generated by the relabellings of the ten classes (@lem:d2-local-system(2)), the plane-model equivalences (@prop:coble-plane-model-comparison(4)) and $\Aut(S_b)$, which contains $W_{10}(2)$ when $S_b$ is unnodal ([@CD12, Theorem 3.5], whose hypothesis is that, and @rmk:coble-automorphisms-infinite(1)).

1. **Every generator fixes $K$.** The relabellings permute $e_1,\dots,e_{10}$ and fix $e_0$, so they fix $K$. An automorphism of $S_b$ preserves $K_{S_b}$, hence $K$; on the Bertini generator this reads, from the display of @lem:coble-automorphism-group-is-infinite(1),
$$
-3\qty(17H-6\tsum_{i\in I}E_i)+\tsum_{i\in I}\qty(6H-3E_i-2\tsum_{j\in I,\ j\neq i}E_j)+E_a+E_b=-3H+\tsum_{i=1}^{10}E_i=K_{S_b}.
$$
Every plane-model equivalence fixes $K$, and by an argument that does not inspect any particular one. A plane presentation of $S_b$ is a blowup presentation $S_b\cong\Bl_{p_1,\dots,p_{10}}\PP^2$, contributing the frame $H,E_1,\dots,E_{10}$ of $\Pic(S_b)$ of Gram matrix $\diag(1,-1,\dots,-1)$; two presentations give two frames of one lattice, and the plane-model equivalence between them is the change of basis carrying one frame to the other (@prop:coble-plane-model-comparison(4)). The canonical class is intrinsic to $S_b$, and in *each* frame the blowup formula gives it by the same combination,
$$
K_{S_b}=-3H+\tsum_{i=1}^{10}E_i=-3H'+\tsum_{i=1}^{10}E'_i,
$$
so the change of basis carries $K_{S_b}$ to itself, and hence carries $K=\pi^*K_{S_b}$ to itself in $M$. The quadratic Cremona involution of three nodes is the instance where the second frame is written out at @prop:coble-plane-model-comparison(3), and there the same identity reads
$$
-3\qty(2H-E_1-E_2-E_3)+(H-E_2-E_3)+(H-E_1-E_3)+(H-E_1-E_2)+\tsum_{i=4}^{10}E_i=-3H+\tsum_{i=1}^{10}E_i=K_{S_b}.
$$
2. **Upper bound.** Hence $G\subseteq\Stab_{\Orth(M)}(K)$. This is a proper subgroup of $\Orth(M)$, and of the stabilizer of the orientation class: the reflection $s_{e_1}\in\Orth(M)$ in the $(-2)$-class $e_1$ has $s_{e_1}(K)=K-2e_1\neq K$, since $K\cdot e_1=-2$ and $s_{e_1}(x)=x-2(x\cdot e_1)e_1/(e_1\cdot e_1)=x+(x\cdot e_1)e_1$, while it fixes $e_1^{\perp}\supseteq\RR e_0$, the positive line of the signature $(1,10)$ form, pointwise. So neither $\Orth(M)$ nor the subgroup fixing the orientation class is $G$: the image lies in the stabilizer of the $(-2)$-class $K$, a proper subgroup of both.
3. **Lower bound.** Let $S_b$ be unnodal and classical. Then $G$ contains the $45$ Bertini involutions of @prop:coble-plane-model-comparison(2), which are automorphisms of $S_b$ (@lem:coble-automorphism-group-is-infinite(0)), hence $G$ contains $\Aut(S_b)$'s subgroup $W_{10}(2)$, which by its definition is the subgroup of $W_{10}$ whose elements satisfy $w(v)-v\in 2K^{\perp}$ for every $v$ (@rmk:coble-automorphisms-infinite), so they fix $K$ and act trivially on $K^{\perp}/2K^{\perp}$, hence act trivially on $M/2M$. And $G$ is **not** contained in that subgroup: a transposition $\sigma$ of two of the ten labels sends the class of $\tfrac12e_1$ to that of $\tfrac12e_2$, and these differ because $e_2-e_1\notin 2M$, its $e_1$-coordinate being $1$. So the image is neither the stabilizer of $K$ alone nor a subgroup of the $2$-congruence kernel.
4. **The gap.** $G$ is therefore a subgroup of $\Stab_{\Orth(M)}(K)$ containing $W_{10}(2)$ and an element outside the $2$-congruence kernel. Its exact value is the index $\qty[\Stab_{\Orth(M)}(K):G]$, which is not determined here: restriction to $K^{\perp M}$, of rank $10$ and signature $(1,9)$, injects the stabilizer, and the index is at most $\qty[\Orth(K^{\perp}):W_{10}(2)]=\qty[\Orth(K^{\perp}):W_{10}]\cdot\qty[W_{10}:W_{10}(2)]$, whose second factor is at most $\abs{\Orth(q,F_2^{10})}$ by the level-$2$ definition and whose first is the finite-index statement for the reflection group of $K^{\perp}\cong E_{10}(2)$, which is not verified here.
:::

::: {.proof}

(1) is the three computations displayed in the statement: for the relabellings because $K=-3e_0+\sum e_i$ is symmetric in the $e_i$; for the automorphisms because $K_S$ is the canonical class, with the Bertini check carried out coordinatewise in $\Pic(S_b)=\generators{H,E_1,\dots,E_{10}}$ of squares $(1,-1,\dots,-1)$, where the eight summands contribute $6\cdot 8=48$ to the coefficient of $H$, $18-3-2\cdot 7=1$ to each of the eight $E_i$ with $i\in I$, and the two fixed classes stay; for the plane-model equivalences by the change of frame displayed in the statement: both frames are blowup frames of one surface, the canonical class is intrinsic, and the blowup formula expresses it by the same combination in each, so the change of basis fixes it; the displayed quadratic Cremona identity is the instance computed in the coordinates of @prop:coble-plane-model-comparison(3), where the second frame is $A,H-E_2-E_3,H-E_1-E_3,H-E_1-E_2,E_4,\dots,E_{10}$. (2) $s_{e_1}$ is the reflection in the $(-2)$-class $e_1$, the integral isometry $s_{e_1}(x)=x+(x\cdot e_1)e_1$ of $M$, with $s_{e_1}^2=\id$. It fixes $e_1^{\perp}$ pointwise, and $e_1^{\perp}$ contains $\RR e_0$ because $e_0\cdot e_1=0$ and $\RR e_0$ is the positive line of the form $\diag(2,-2,\dots,-2)$; it moves $K$ by the computation above. So the stabilizer of $K$ is strictly smaller than $\Orth(M)$ and than the subgroup fixing the positive line. (3) The definition of $W_{10}(2)$ quoted in @rmk:coble-automorphisms-infinite reads $W_{10}(2)=\theset{w\in W_{10}\st w(v)-v\in 2E_{10}\ \text{for all } v\in\Pic(X)}$, which is the subgroup acting trivially on $K^{\perp}/2K^{\perp}$, with $E_{10}=K^{\perp}$; the action on $M/2M$ is then trivial as well, $K$ being fixed; and $e_2-e_1\notin 2M$ because its coordinate on $e_1$ is $1$, which is odd. (4) An isometry of $M$ fixing $K$ is determined by its restriction to $K^{\perp}$ because $K$ is primitive, and $K^{\perp}$ has rank $10$ and signature $(1,9)$ since $M$ has signature $(1,10)$ and $K^2<0$.
:::

::: {.lemma #lem:coble-image-on-m-is-the-weyl-group title="The image of the relabellings, the plane-model equivalences and $\Aut(S_b)$ on $M$ is $W(E_{10})$, and the stabilizer exceeds it by the sign"}

Let $M=\generators{e_0,\dots,e_{10}}=\pi^*\Pic(S_b)=\generators{2}\oplus\generators{-2}^{\oplus10}$ (@prop:coble-invariant-lattice) and $K=\pi^*K_{S_b}=-[\Fix\iota_b]$, of square $-2$, as in @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer, and let $G\subseteq\Orth(M)$ be the image of the group generated by the relabellings of the ten classes, the plane-model equivalences and $\Aut(S_b)$, which contains $W_{10}(2)$ (@rmk:coble-automorphisms-infinite; [@CD12, Thm. 3.5] gives the containment, for unnodal members). Then
$$
G=W(E_{10})=\Orth^+\qty(K^{\perp M})\subseteq\Orth\qty(K^{\perp M})\cong\Orth(E_{10}),\qquad \qty[\Stab_{\Orth(M)}(K):G]\le2,
$$
with equality when the restriction $\Stab_{\Orth(M)}(K)\to\Orth(K^{\perp M})$ is onto.

1. *The ten classes are the simple system of $E_{10}$.* Put $\delta_i\definedas\pi^*(E_i-E_{i+1})$ for $i=1,\dots,9$ and $\delta_c\definedas\pi^*(H-E_1-E_2-E_3)$. Each lies in $K^{\perp M}$, because $K_{S_b}\cdot(E_i-E_{i+1})=-1+1=0$ and $K_{S_b}\cdot(H-E_1-E_2-E_3)=-3+3=0$, and each has square $2\cdot(-2)=-4$; the only nonzero pairings are
$$
\delta_i\cdot\delta_{i+1}=2\quad(1\le i\le8),\qquad \delta_c\cdot\delta_3=2 .
$$
So the rescaled Gram matrix $\tfrac12\qty(\delta\cdot\delta)$ is $-2I+\operatorname{Adj}(T_{2,3,7})$: a chain of nine with the tenth class joined to the third vertex, which is the diagram of $E_{10}$ (@not:coxeter-polytope-faces, @def:reflection-group).
2. *Their reflections lie in $G$.* For a class of square $-4$ the reflection is $s_\delta(x)=x-\tfrac{2(x\cdot\delta)}{(\delta\cdot\delta)}\delta=x+\tfrac12(x\cdot\delta)\delta$, integral on $M$ because every $x\cdot\delta_i$ is even. The reflection in $\delta_i$ is the transposition of the labels $i,i+1$: $s_{\delta_i}(e_i)=e_{i+1}$, $s_{\delta_i}(e_{i+1})=e_i$, $e_0$ fixed. The reflection in $\delta_c$ is realized at one general plane presentation by the quadratic Cremona involution of @lem:cremona-second-plane-model-general, because in the coordinates of $\Pic(S_b)$ one has $s(H-E_1-E_2-E_3)(H)=H+(H-E_1-E_2-E_3)=2H-E_1-E_2-E_3$ and $s(H-E_1-E_2-E_3)(E_i)=E_i+(E_i\cdot(H-E_1-E_2-E_3))(H-E_1-E_2-E_3)=H-E_j-E_k$ for $i\in\theset{1,2,3}$, with $E_4,\dots,E_{10}$ fixed, which is the frame change displayed at @prop:coble-plane-model-comparison(3). The reflections in the simple system generate the reflection group (@def:reflection-group), so $W(E_{10})\subseteq G$. No arbitrary-point Cremona assertion is needed: $G$ is generated with the arrows at all points of $B$.
3. *The upper bound is the orthochronous part; the sign is outside.* By @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer, $G\subseteq\Stab_{\Orth(M)}(K)$, and restriction injects that stabilizer into $\Orth(K^{\perp M})\cong\Orth(E_{10})$. The isometry group of $E_{10}$ is $\set{\pm1}\times W(E_{10})$ with $W(E_{10})=\Orth^+(E_{10})$, which is the imported input (I) of @thm:coble-monodromy-on-m-classical; the citation [@Vin72, Table 5] carried here earlier does not give it, that paper's tables being for the odd forms (1) and (3) of its introduction. Every generator of $G$ maps the positive cone of $M$ to itself, which is what orthochrony means here. The relabelling $\sigma$ fixes $e_0$, and $e_0^2=2>0$, so it fixes an interior point of the positive cone and therefore permutes its two sheets trivially. A plane-model change is a birational map between plane models of one smooth projective surface, so it pulls a nef and big class back to a nef and big class (@prop:coble-plane-model-comparison(3), where the substitute line class $A=2H-E_1-E_2-E_3$ of the quadratic Cremona is nef and big like $H$); carried to $M$ by $\pi^*$ and halved, that class has positive square, so the induced isometry of $M$ again fixes an interior point of the positive cone. An automorphism of $X_b$ preserves the Kähler cone, which lies in the positive cone, so it too maps the positive cone to itself. Hence every element of $G$ is orthochronous. Hence $G\subseteq\Orth^+(E_{10})=W(E_{10})$, and with (2) that is the equality. The other sign element $-\id_{K^{\perp M}}$ negates the positive line of $K^{\perp M}\tensor\RR$, so it is not orthochronous and lies outside $G$; $-\id_M$ does not fix $K$.
:::

::: {.proof}

(1) The squares are $2\qty(E_i-E_{i+1})^2=2\cdot(-2)$ and $2\qty(H-\tsum_{1}^{3}E_i)^2=2(1-3)$, the factor $2$ being the degree of $\pi$. For the pairings, $\delta_i\cdot\delta_{i+1}=2\qty((E_i-E_{i+1})\cdot(E_{i+1}-E_{i+2}))=2\cdot1$, and $\delta_i\cdot\delta_j=0$ for $j\neq i\pm1$; and $(H-E_1-E_2-E_3)\cdot(E_i-E_{i+1})$ is $1$ for $i=3$ and $0$ for every other $i$, since $H$ is orthogonal to the $E$'s and exactly one of $E_i,E_{i+1}$ meets exactly one of $E_1,E_2,E_3$. (2) The reflection formula is the standard reflection computation, and $\tfrac12(x\cdot\delta)$ is an integer because $M$ is even: in the frame $e_0,\dots,e_{10}$ where the form is $\diag(2,-2,\dots,-2)$ every $x\cdot y$ is even, $x\cdot\delta_i=-2(x_{i+1}-x_i)$ and $x\cdot\delta_c=2(x_0+x_1+x_2+x_3)$; the displayed values on a basis determine a reflection. The last clause is @def:reflection-group. (3) Injectivity is because $K$ is primitive (@def:primitive-embedding) in $M$; $\set{\pm1}\times W(E_{10})$ is the input (I); for the relabelling, $e_0^2=2$ makes $e_0$ an interior point of the positive cone, and an isometry of a lattice of signature $(1,n)$ fixing an interior point of the positive cone preserves that cone; for the plane-model change, its image on $M$ is the reflection $s_{\delta_c}$ of (2), which fixes $\delta_c^{\perp}$ pointwise, and $\delta_c^{\perp}$ has signature $(1,9)$ because $\delta_c^2=-4<0$, so it contains a class of positive square fixed by $s_{\delta_c}$, and the same argument applies; geometrically that class is the one carried from a nef and big class, which a birational map of smooth surfaces preserves, as displayed at @prop:coble-plane-model-comparison(3); and an automorphism of $X_b$ is a Hodge isometry preserving the Kähler cone, which lies in the positive cone, so it is orthochronous on $M$.
:::

::: {.notation #not:paths-of-a-groupoid-quotient title="The fundamental groupoid of a topological stack with a chart" defines="$\Pi_1(\mcY)$; $[p\alpha]$; $[\rho]$"}

Let $\mcY$ be a topological stack [@Noo05, Definition 13.8] for a class of local fibrations under which the inclusions of finite CW complexes are local trivial cofibrations [@Noo05, §17, first paragraph], let $p\colon X\to\mcY$ be a chart by a topological space $X$ [@Noo05, Definition 7.1], and let
$$s,t\colon R\definedas X\times_{\mcY}X\rightrightarrows X$$
be its groupoid, so that $\mcY\cong[X/R]$ [@Noo05, Proposition 3.4].
By the definition of the $2$-fibre product, a point $\rho$ of $R$ is an identification $\rho\colon p(s(\rho))\rightsquigarrow p(t(\rho))$ of points of $\mcY$, and a map $h\colon W\to R$ from a space is an identification $p\circ s\circ h\Rightarrow p\circ t\circ h$.

A path of $\mcY$ from a point $y$ to a point $y'$ is a triple $(\gamma,\epsilon_0,\epsilon_1)$ of a map $\gamma\colon[0,1]\to\mcY$ and identifications $\epsilon_0\colon y\rightsquigarrow\gamma(0)$ and $\epsilon_1\colon\gamma(1)\rightsquigarrow y'$ [@Noo05, Definition 17.2].
$\Pi_1(\mcY)$ is the fundamental groupoid of $\mcY$ [@Noo05, Definition 17.2]: its objects are the points of $\mcY$, and its morphisms $y\to y'$ are the paths from $y$ to $y'$ modulo homotopy relative to the endpoints, that is, homotopy of maps of pairs $([0,1],\theset{0,1})\to(\mcY,y\sqcup y')$ [@Noo05, Definition 17.2].
The composite of $(\gamma,\epsilon_0,\epsilon_1)\colon y\to y'$ and $(\gamma',\epsilon_0',\epsilon_1')\colon y'\to y''$ is $(\gamma\vee_\varphi\gamma',\epsilon_0,\epsilon_1')$, the gluing of $\gamma$ and $\gamma'$ along $\varphi=\epsilon_0'\circ\epsilon_1\colon\gamma(1)\rightsquigarrow\gamma'(0)$ [@Noo05, Proposition 16.1], reparametrized to $[0,1]$.
The group $\pi_1(\mcY,y)$ of [@Noo05, Definition 17.5] is $\Pi_1(\mcY)(y,y)$, a pointed map from the circle being a path from $y$ to $y$ by the same gluing, and the groupoid axioms are verified as the group axioms are verified there.
Products in $\Pi_1(\mcY)$ are written in the order of traversal.
For a path $\alpha$ of $X$ from $a$ to $b$ and a point $\rho$ of $R$, put
$$[p\alpha]\definedas[(p\circ\alpha,\id,\id)]\in\Pi_1(\mcY)\qty(p(a),p(b)),\qquad [\rho]\definedas[(\mathrm{const}_{p(s(\rho))},\id,\rho)]\in\Pi_1(\mcY)\qty(p(s(\rho)),p(t(\rho))),$$
the second being the constant path with the identification $\rho$ at its end [@Noo05, Remark 17.3].
:::

::: {.definition #def:g-path title="$G$-path of an étale groupoid" defines="$G$-path; $[w]$"}

In the notation of @not:paths-of-a-groupoid-quotient, a *$G$-path* of $R\rightrightarrows X$ from $a\in X$ to $b\in X$ is a sequence [@BH99, Definition III.G.3.1]
$$w=(\alpha_0,\rho_1,\alpha_1,\dots,\rho_n,\alpha_n),\qquad n\geq0,$$
of paths $\alpha_i\colon[0,1]\to X$ and points $\rho_i\in R$ with
$$\alpha_0(0)=a,\qquad s(\rho_i)=\alpha_{i-1}(1),\qquad t(\rho_i)=\alpha_i(0),\qquad\alpha_n(1)=b$$
[@Col09, §3.1, where the sequence is written $(g_0,\alpha_1,g_1,\dots,\alpha_n,g_n)$ with an arrow at each end; the two forms differ by constant paths and identity arrows].
Its class is
$$[w]\definedas[p\alpha_0]\,[\rho_1]\,[p\alpha_1]\cdots[\rho_n]\,[p\alpha_n]\in\Pi_1(\mcY)\qty(p(a),p(b)).$$
A $G$-path from $x$ to $x$ is a $G$-loop at $x$ [@BH99, Definition III.G.3.6].
The fundamental groupoid of a Lie groupoid is the groupoid of homotopy classes of $G$-paths [@Col09, Definitions 3.2 and 3.3].
:::

::: {.lemma #lem:g-paths-exhaust-the-fundamental-groupoid title="Every path of $[X/R]$ is represented by a $G$-path, and $\pi_1([X/R])$ is generated by the loops of $X$ and the arrows of $R$"}

In the notation of @not:paths-of-a-groupoid-quotient and @def:g-path:

1. For $a,b\in X$, every element of $\Pi_1(\mcY)\qty(p(a),p(b))$ is the class $[w]$ of a $G$-path $w$ from $a$ to $b$.
   Explicitly, let $(\gamma,\epsilon_0,\epsilon_1)$ be a path from $p(a)$ to $p(b)$, and let $0=t_0<t_1<\dots<t_m=1$, $\beta_j\colon[t_{j-1},t_j]\to X$ and $\theta_j\colon p\circ\beta_j\Rightarrow\gamma|_{[t_{j-1},t_j]}$ be a subdivision with lifts of $\gamma$ on its intervals. Then
   $$[(\gamma,\epsilon_0,\epsilon_1)]=[\rho_0]\,[p\beta_1]\,[\rho_1]\,[p\beta_2]\cdots[p\beta_m]\,[\rho_m],$$
   $$\rho_0=\theta_1(t_0)^{-1}\circ\epsilon_0,\qquad\rho_j=\theta_{j+1}(t_j)^{-1}\circ\theta_j(t_j)\quad(0<j<m),\qquad\rho_m=\epsilon_1\circ\theta_m(t_m),$$
   where $\rho_0$ is an arrow from $a$ to $\beta_1(t_0)$, $\rho_j$ an arrow from $\beta_j(t_j)$ to $\beta_{j+1}(t_j)$, and $\rho_m$ an arrow from $\beta_m(t_m)$ to $b$. Such a subdivision with lifts exists for every path.
2. Let $X$ be path connected, fix $x\in X$, and for every $z\in X$ fix a path $c_z$ of $X$ from $x$ to $z$, with $c_x$ constant. For a path $\alpha$ of $X$ from $a$ to $b$ and a point $\rho$ of $R$ put
   $$\ell_\alpha\definedas[pc_a]\,[p\alpha]\,[pc_b]^{-1}=p_*\qty[c_a\alpha c_b^{-1}]\in p_*\pi_1(X,x),\qquad\lambda_\rho\definedas[pc_{s(\rho)}]\,[\rho]\,[pc_{t(\rho)}]^{-1}\in\pi_1(\mcY,p(x)).$$
   Then every $G$-loop $w=(\alpha_0,\rho_1,\alpha_1,\dots,\rho_n,\alpha_n)$ at $x$ has
   $$[w]=\ell_{\alpha_0}\,\lambda_{\rho_1}\,\ell_{\alpha_1}\cdots\lambda_{\rho_n}\,\ell_{\alpha_n},$$
   and $\pi_1(\mcY,p(x))$ is generated by the subgroup $p_*\pi_1(X,x)$ and the elements $\lambda_\rho$, $\rho\in R$. For $\rho$ with $s(\rho)=t(\rho)=z$, an element of the isotropy group of $p(z)$, the element $\lambda_\rho=[pc_z]\,[\rho]\,[pc_z]^{-1}$ is the conjugate by $[pc_z]$ of the inertial loop $\omega_{p(z)}(\rho)$ of [@Noo05, §17]; the isotropy groups enter the generation through these $\lambda_\rho$.
3. If $h\colon[0,1]\to R$ is a path from $\rho$ to $\rho'$, then
   $$[\rho]=[p(s\circ h)]\,[\rho']\,[p(t\circ h)]^{-1},\qquad\lambda_\rho=\ell_{s\circ h}\,\lambda_{\rho'}\,\ell_{t\circ h}^{-1},$$
   so in (2) one point $\rho$ from each path component of $R$ suffices.
:::

::: {.proof}

*The rules for paths.* Let $(\gamma,\epsilon_0,\epsilon_1)$ be a path from $y$ to $y'$.

(a) For an identification $\Theta\colon\gamma\Rightarrow\gamma'$ of maps $[0,1]\to\mcY$,
$$[(\gamma,\epsilon_0,\epsilon_1)]=[(\gamma',\ \Theta(0)\circ\epsilon_0,\ \epsilon_1\circ\Theta(1)^{-1})]:$$
$\Theta$ is an identification of the two as maps of pairs [@Noo05, Definition 17.1], and an identification is a homotopy [@Noo05, Remark 17.3].

(b) For a continuous $r\colon[0,1]\to[0,1]$ with $r(0)=0$ and $r(1)=1$, $[(\gamma\circ r,\epsilon_0,\epsilon_1)]=[(\gamma,\epsilon_0,\epsilon_1)]$, by the homotopy $\gamma\circ K$ with $K(u,t)=(1-u)r(t)+ut$, which is constant on $u\mapsto(u,0)$ and on $u\mapsto(u,1)$.

(c) A point of an interval is the inclusion of a finite CW complex in another, hence a local trivial cofibration. So gluing data $(\gamma,\gamma',\varphi\colon\gamma(1)\rightsquigarrow\gamma'(0))$ have a glued map $\gamma\vee_\varphi\gamma'$, unique up to a unique identification; and identifications $\Theta\colon\gamma\Rightarrow\delta$, $\Theta'\colon\gamma'\Rightarrow\delta'$ with $\psi\circ\Theta(1)=\Theta'(0)\circ\varphi$ glue to one identification $\gamma\vee_\varphi\gamma'\Rightarrow\delta\vee_\psi\delta'$ restricting to $\Theta$ and $\Theta'$ [@Noo05, Theorem 16.2: the restriction functor to gluing data is an equivalence].

(d) For identifications $\varphi\colon y\rightsquigarrow y'$ and $\varphi'\colon y'\rightsquigarrow y''$ put $[\varphi]\definedas[(\mathrm{const}_y,\id,\varphi)]$. Then $[\varphi]\,[\varphi']=[\varphi'\circ\varphi]$, so $[\id]$ is an identity and $[\varphi^{-1}]=[\varphi]^{-1}$. Indeed the left side is the class of $(\mathrm{const}_y\vee_\varphi\mathrm{const}_{y'},\id,\varphi')$; the pair $(\id,\varphi^{-1})$ is an isomorphism from the gluing data $(\mathrm{const}_y,\mathrm{const}_{y'},\varphi)$ to $(\mathrm{const}_y,\mathrm{const}_y,\id)$, whose glued map is $\mathrm{const}_y$; so (c) gives $\Theta\colon\mathrm{const}_y\vee_\varphi\mathrm{const}_{y'}\Rightarrow\mathrm{const}_y$ with $\Theta$ the identity at the start and $\varphi^{-1}$ at the end, and (a) gives the class of $(\mathrm{const}_y,\id,\varphi'\circ\varphi)$.

(e) $[(\gamma,\epsilon_0,\epsilon_1)]=[\epsilon_0]\,[(\gamma,\id,\id)]\,[\epsilon_1]$. The right side is the class of $(\mathrm{const}_y\vee_{\epsilon_0}\gamma\vee_{\id}\mathrm{const}_{\gamma(1)},\id,\epsilon_1)$. The triple $(\epsilon_0,\id,\id)$ is an isomorphism from its gluing data to the data $(\mathrm{const}_{\gamma(0)},\gamma,\mathrm{const}_{\gamma(1)};\id,\id)$, whose glued map is $\gamma\circ c$ for the map $c\colon[0,3]\to[0,1]$ that is $0$ on $[0,1]$, $t-1$ on $[1,2]$ and $1$ on $[2,3]$. So (c) gives an identification of the glued map with $\gamma\circ c$ that is $\epsilon_0$ at the start and the identity at the end; (a) turns the right side into the class of $(\gamma\circ c,\epsilon_0,\epsilon_1)$, and (b) into that of $(\gamma,\epsilon_0,\epsilon_1)$.

(f) For $0<t<1$, $[(\gamma,\id,\id)]=[(\gamma|_{[0,t]},\id,\id)]\,[(\gamma|_{[t,1]},\id,\id)]$: the map $\gamma$ is the glued map of its two restrictions along the identity, by the uniqueness in (c), and (b) removes the reparametrization.

*(1).* The chart $p$ is an epimorphism [@Noo05, Definitions 7.1 and 3.1]: there are an open cover $\theset{U_i}$ of $[0,1]$, maps $a_i\colon U_i\to X$ and identifications $p\circ a_i\Rightarrow\gamma|_{U_i}$. By the Lebesgue number lemma there is a subdivision $0=t_0<\dots<t_m=1$ with each $[t_{j-1},t_j]$ inside one $U_{i(j)}$, and the restrictions of $a_{i(j)}$ and of its identification are $\beta_j$ and $\theta_j$; this is the existence statement. Now let a subdivision with lifts be given and write $\gamma_j\definedas\gamma|_{[t_{j-1},t_j]}$. By (a) for $\theta_j$, then (e) and (d),
$$[p\beta_j]=[(\gamma_j,\ \theta_j(t_{j-1}),\ \theta_j(t_j)^{-1})]=[\theta_j(t_{j-1})]\,[(\gamma_j,\id,\id)]\,[\theta_j(t_j)]^{-1}.$$
By (e), then (f), then this equation solved for $[(\gamma_j,\id,\id)]$,
$$[(\gamma,\epsilon_0,\epsilon_1)]=[\epsilon_0]\,\prod_{j=1}^m[(\gamma_j,\id,\id)]\,[\epsilon_1]
=[\epsilon_0]\,[\theta_1(t_0)]^{-1}\,[p\beta_1]\,[\theta_1(t_1)]\,[\theta_2(t_1)]^{-1}\,[p\beta_2]\cdots[p\beta_m]\,[\theta_m(t_m)]\,[\epsilon_1],$$
and (d) collects each product of two identification classes into one: $[\epsilon_0]\,[\theta_1(t_0)]^{-1}=[\rho_0]$, $[\theta_j(t_j)]\,[\theta_{j+1}(t_j)]^{-1}=[\rho_j]$ and $[\theta_m(t_m)]\,[\epsilon_1]=[\rho_m]$. Each $\rho_j$ is an identification between the images under $p$ of two points of $X$, that is a point of $R$ with the stated source and target (@not:paths-of-a-groupoid-quotient). The right side is the class of the $G$-path $(\mathrm{const}_a,\rho_0,\beta_1,\rho_1,\dots,\beta_m,\rho_m,\mathrm{const}_b)$, with each $\beta_j$ reparametrized to $[0,1]$ by (b), since the class of a constant path of $X$ is an identity.

*(2).* The equality $\ell_\alpha=p_*[c_a\alpha c_b^{-1}]$ holds because $\alpha\mapsto[p\alpha]$ is compatible with composition and with homotopy of paths of $X$. In the product $\ell_{\alpha_0}\lambda_{\rho_1}\ell_{\alpha_1}\cdots\lambda_{\rho_n}\ell_{\alpha_n}$ the factor $[pc_{\alpha_{i-1}(1)}]^{-1}$ that ends $\ell_{\alpha_{i-1}}$ cancels the factor $[pc_{s(\rho_i)}]$ that begins $\lambda_{\rho_i}$, the factor $[pc_{t(\rho_i)}]^{-1}$ that ends $\lambda_{\rho_i}$ cancels the factor $[pc_{\alpha_i(0)}]$ that begins $\ell_{\alpha_i}$, and the two outer factors are classes of the constant path $c_x$; what remains is $[p\alpha_0]\,[\rho_1]\,[p\alpha_1]\cdots[\rho_n]\,[p\alpha_n]=[w]$, every $[\rho_i]$ being kept inside its $\lambda_{\rho_i}$. By (1) every element of $\pi_1(\mcY,p(x))=\Pi_1(\mcY)(p(x),p(x))$ is such a $[w]$, hence a product of elements of $p_*\pi_1(X,x)$ and elements $\lambda_\rho$. For $s(\rho)=t(\rho)=z$ the class $[\rho]$ is the class of the constant path at $p(z)$ with the identification $\rho$, which is $\omega_{p(z)}(\rho)$.

*(3).* The map $h$ is an identification $\eta\colon p\circ s\circ h\Rightarrow p\circ t\circ h$ with $\eta(0)=\rho$ and $\eta(1)=\rho'$ (@not:paths-of-a-groupoid-quotient). By (a), then (e) and (d),
$$[p(s\circ h)]=[(p\circ t\circ h,\ \rho,\ \rho'^{-1})]=[\rho]\,[p(t\circ h)]\,[\rho']^{-1},$$
which is the first equation; the second follows by multiplying on the left by $[pc_{s(\rho)}]$ and on the right by $[pc_{t(\rho)}]^{-1}$ and inserting $[pc_{s(\rho')}]^{-1}[pc_{s(\rho')}]$ and $[pc_{t(\rho')}]^{-1}[pc_{t(\rho')}]$ around $[\rho']$.
:::

::: {.lemma #lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions title="Generators of $\pi_1$ of the classical Coble substack: the loops of the base $B=V/\PGL_3$ and the arrows of the plane-model groupoid"}

Let $P\colon B\to\bar B\xrightarrow{\ \varphi\ }\mcM^{\mathrm{cl}}_\Co$ be the composite of the $S_{10}$-torsor of @lem:d2-labelling-cover with the smooth cover of @prop:coble-stack-as-quotient, let
$$R_B\definedas B\times_{\mcM^{\mathrm{cl}}_\Co}B\rightrightarrows B$$
be its groupoid, and let $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$, $s\in B$, be the fundamental group of the quotient stack $[B/R_B]$ of the underlying topological groupoid [@Noo05, Definitions 3.3 and 17.5].

1. A point of $R_B$ with source $b$ and target $b'$ is an isomorphism of the objects of @def:coble-moduli-functor over $b$ and $b'$: a pair $(g,\tilde g)$ of an isomorphism $g\colon S_b\to S_{b'}$ and an isomorphism $\tilde g\colon X_b\to X_{b'}$ with $\pi_{b'}\tilde g=g\pi_b$. Every isomorphism $g$ has exactly the two lifts $\tilde g$ and $\tilde g\iota_b$. The points of $R_B$ with $b'=b$ form the isotropy group of $P(b)$, which maps onto $\Aut(S_b)$ with kernel $\theset{\id,\iota_b}$. The points with $b'=\sigma b$, $g=\id_{S_b}$ and $\tilde g=\id_{X_b}$, for $\sigma\in S_{10}$, are the image of $B\times_{\bar B}B=S_{10}\times B$ (@lem:d2-labelling-cover); they are the *relabelling arrows*.
2. $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is generated by $P_*\pi_1(B,s)$ and the elements $\lambda_\rho=[Pc_b]\,[\rho]\,[Pc_{b'}]^{-1}$ of @lem:g-paths-exhaust-the-fundamental-groupoid(2), $\rho\colon b\to b'$ running over the points of $R_B$; every element is a product $\ell_{\alpha_0}\lambda_{\rho_1}\ell_{\alpha_1}\cdots\lambda_{\rho_n}\ell_{\alpha_n}$ in which every arrow $\rho_i$ of the loop is kept.
3. The subgroup generated by $P_*\pi_1(B,s)$ and the $\lambda_\rho$ of the relabelling arrows is the image of $\pi_1(\bar B,[s])$. A point of $R_B$ with source $b$ and target $b'$ is a point of the plane-model groupoid $R=\bar B\times_{\mcM^{\mathrm{cl}}_\Co}\bar B$ of @prop:coble-stack-as-quotient over the points $[b]$ and $[b']$ of $\bar B$, and conversely. Hence $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is generated by the image of $\pi_1(\bar B,[s])$ and the elements $\lambda_\rho$ of the arrows $\rho$ of $R$; the elements of the isotropy groups are the arrows with $b'=b$, and they enter through their $\lambda_\rho$.
:::

::: {.proof}

*The hypotheses of @lem:g-paths-exhaust-the-fundamental-groupoid.* $B$ is a complex space (@lem:d2-plane-sextic-freeness(3)). By @prop:coble-stack-as-quotient and @lem:d2-labelling-cover, $P$ is a smooth cover of $\mcM^{\mathrm{cl}}_\Co$ by a complex space: $R_B$ is a complex space and its two projections to $B$ are smooth. A smooth morphism of complex spaces is, locally on its source, the projection of a product with a polydisc, so the source and target maps of the underlying topological groupoid are locally cartesian with Euclidean fibres, the class of [@Noo05, Example 13.1($3'$)]. The quotient stack $[B/R_B]$ has the chart $B$ [@Noo05, §7, the paragraph after Corollary 7.6], and the groupoid of that chart is $R_B$: the map from the presheaf of groupoids $\lfloor B/R_B\rfloor$ to its stackification $[B/R_B]$ is fully faithful over every space [@Noo05, Propositions 3.6 and 3.7, Definition 3.1], so the identifications between the images of two points of $B$ are the points of $R_B$ over them. The base change of the chart along itself is therefore the source map of $R_B$, so $[B/R_B]$ is a topological stack for that class [@Noo05, Definition 13.8]; this is the construction that [@Noo05, §20] carries out for an algebraic stack with a smooth presentation. For that class the inclusions of finite CW complexes are local trivial cofibrations [@Noo05, §17, first paragraph; Example 13.7($3'$)]. $B$ is path connected (@lem:d2-incidence-connected(3)).

(1) A point of the $2$-fibre product over $(b,b')$ is an identification $P(b)\rightsquigarrow P(b')$, that is an isomorphism of the two objects, which by @def:coble-moduli-functor is a pair of isomorphisms of the surfaces and of the covers commuting with the covering maps; it commutes with the involutions as well, because $\tilde g\iota_b\tilde g^{-1}$ is a deck transformation of $\pi_{b'}$ other than the identity. An isomorphism $g$ carries the unique member $C_b$ of $\abs{-2K_{S_b}}$ to $C_{b'}$ (@lem:d2-unpolarised-family(1)), so it lifts to the double covers branched along them, and two lifts differ by the deck transformation $\iota_b$; this is the argument of @lem:coble-invariant-lattice-in-families(4). The relabelling arrows are the image of the groupoid $B\times_{\bar B}B\rightrightarrows B$ of the chart $B\to\bar B$, which is $S_{10}\times B$ by @lem:d2-labelling-cover: $b$ and $\sigma b$ are the same sextic with its nodes renamed, and they have the same surface and the same cover.

(2) is @lem:g-paths-exhaust-the-fundamental-groupoid(2) for the chart $P$.

(3) By @lem:g-paths-exhaust-the-fundamental-groupoid(2) for the chart $B\to\bar B$, whose groupoid is $S_{10}\times B\rightrightarrows B$, the group $\pi_1(\bar B,[s])$ is generated by the image of $\pi_1(B,s)$ and the elements $\lambda_\sigma$ of the points of $S_{10}\times B$; the map $\varphi_*$ carries the first to $P_*\pi_1(B,s)$ and each $\lambda_\sigma$ to the $\lambda_\rho$ of the relabelling arrow $\rho$ that is the image of $\sigma$, because $\varphi_*[qc]=[Pc]$ for a path $c$ of $B$ and the chart $q\colon B\to\bar B$, and $\varphi_*$ carries the class of an identification to the class of its image. So the image of $\pi_1(\bar B,[s])$ is the subgroup named, and the generation statement follows from (2). A point of $R$ over the points $[b]$ and $[b']$ of $\bar B$ is an identification $\varphi([b])\rightsquigarrow\varphi([b'])$, which is a point of $R_B$ with source $b$ and target $b'$.
:::

::: {.lemma #lem:transport-order-on-the-classical-coble-stack title="Path order and the orthochrony of the generators on $M$"}
Use the notation of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions, put $\bL=\bM$ of @lem:coble-invariant-lattice-in-families, and for a path of $\mcM^{\mathrm{cl}}_\Co$ let $T$ be transport along it (@def:transport-and-monodromy). For $r=(g,\tilde g)\colon b\to b'$ a point of $R_B$, let $H,H'$ be the line classes in the plane frames at $b,b'$, and let $m(r)$ be the matrix of $\tilde g_*$ between the global frames of $\bM$ at $b$ and $b'$, as in @lem:coble-invariant-lattice-in-families(2).

1. *Path order.* The product on $\pi_1(\mcM^{\mathrm{cl}}_\Co,P(s))$ is written in the order of traversal (@not:paths-of-a-groupoid-quotient), whereas the product on $\pi_1(B,s)$ is the one in which $\gamma\delta$ traverses $\delta$ and then $\gamma$ (@def:transport-and-monodromy). Transport reverses concatenation, so on loop classes of the stack
$$
T(\omega\eta)=T(\eta)\circ T(\omega).
$$
Thus $T$ is an anti-homomorphism on that loop group. The map $\omega\mapsto T(\omega^{-1})$ is a homomorphism with the same image.
2. *The arrow loops.* For $\lambda_r=[Pc_{s(r)}]\,[r]\,[Pc_{t(r)}]^{-1}$, whose convention is the traversal order of @not:paths-of-a-groupoid-quotient, the path segments $Pc_{s(r)}$ and $Pc_{t(r)}$ have identity transport in the frame of @lem:coble-invariant-lattice-in-families(2). Therefore
$$
T(\lambda_r)=T([Pc_{t(r)}]^{-1})\circ T([r])\circ T([Pc_{s(r)}])=m(r),
\qquad
T(\lambda_r^{-1})=m(r)^{-1}=m(r^{-1}).
$$
Since $R_B$ is a groupoid, $r\mapsto r^{-1}$ permutes its points, and the subgroup generated by $\{m(r)\st r\in R_B\}$ is unchanged whether one reads the loop group through $T$ or through the homomorphism of 1.
3. *The canonical class.* Every $m(r)$ fixes $K=-3e_0+\sum_i e_i$. Indeed $e_0=\pi_b^*H$ and $m(r)e_0=\pi_{b'}^*g_*H$, and the canonical class is intrinsic to the surface, so
$$
m(r)K=\pi_{b'}^*g_*K_{S_b}=\pi_{b'}^*K_{S_{b'}}=K.
$$
4. *Orthochrony.* Every $m(r)$ preserves the positive cone of $M$. The class $e_0$ has square $2$, hence is interior to one component. Its image $m(r)e_0=\pi_{b'}^*g_*H$ also has square $2$. The class $g_*H$ is the pushforward of a curve class under an isomorphism, and $H'$ is nef, so $g_*H\cdot H'\geq0$; equality would put the positive-square class $g_*H$ in the negative-definite lattice $H'^{\perp M}$, so
$$
m(r)e_0\cdot e_0=2\,g_*H\cdot H'>0.
$$
An isometry of a lattice of signature $(1,10)$ carries positive vectors into positive vectors, and a positive vector has positive pairing with exactly one of the two components; the inequality therefore puts $m(r)e_0$ in the component of $e_0$. Hence $m(r)\in\Orth^+(M)$ (@prop:spinor-plus-cone-components).
5. *Restriction to $K^{\perp M}$.* The sublattice $K^{\perp M}$ is nondegenerate of signature $(1,9)$ because $K^2=-2<0$. Since every $m(r)$ fixes $K$ and preserves a component $C_M$ of the positive cone of $M$, it restricts to an isometry of $K^{\perp M}$ preserving $C_M\cap K^{\perp M}_{\bR}$, one component of the positive cone of $K^{\perp M}$. Hence
$$
m(r)|_{K^{\perp M}}\in\Orth^+\qty(K^{\perp M}).
$$
Consequently the subgroup $H\definedas\langle m(r):r\in R_B\rangle\subseteq\Orth^+(M)$ maps under restriction into $\Orth^+(K^{\perp M})=W(E_{10})$; restriction is injective because $K$ is primitive (@def:primitive-embedding), and $M=K^{\perp M}\oplus\ZZ K$ because $(x\cdot K)/K^2\in\ZZ$ for every $x\in M$: in the frame where the form is $\diag(2,-2,\dots,-2)$ one has $x\cdot K=-6x_0-2\tsum_{i\geq1}x_i$, so $x\cdot K$ is even and $(x\cdot K)/K^2=-(x\cdot K)/2$ is an integer. Primitivity alone does not give this --- on $M=\diag(2,2)$ and $K=e_1+e_2$ the sum $K^{\perp M}+\ZZ K$ has index $2$ (record `computations/reports/coble_799-element-lattice-checks-run.txt`).
:::

::: {.proof}

(1) The identity $T(\omega\eta)=T(\eta)\circ T(\omega)$ is @prop:transport-homotopy-invariant(2) for the concatenation $\omega$ followed by $\eta$, which is the product convention of @not:paths-of-a-groupoid-quotient. The assignment $\omega\mapsto T(\omega^{-1})$ is multiplicative because
$T((\omega\eta)^{-1})=T(\eta^{-1}\omega^{-1})=T(\omega^{-1})\circ T(\eta^{-1})$.

(2) Expanding $\lambda_r$ in traversal order gives $c_{s(r)}$, then $r$, then the inverse of $c_{t(r)}$; transport composes in the reverse function order, with both path transports the identity. The inverse formula follows from the group identity $(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$ in the same traversal convention.

(3) The equality $e_0=\pi_b^*H$ is @prop:coble-invariant-lattice; under the matrix $m(r)$ it goes to $\pi_{b'}^*g_*H$. The canonical classes are related by $g_*K_{S_b}=K_{S_{b'}}$, and $K$ is the pullback of each, so this is the displayed computation.

(4) The pushforward of the nef class $H$ under the isomorphism $g$ is nef, and $H'$ is nef, so their product is nonnegative. Both have square $1$, so $g_*H$ has square $1$; if the product were zero then $g_*H\in H'^{\perp M}$, which is negative definite because $M$ has signature $(1,10)$ and $(H')^2=1>0$. This is impossible for a vector of square $1$, so the product is positive. The factor $2$ is the degree of the K3 cover in $e_0\cdot e_0=2H\cdot H$. The last sentence is @prop:spinor-plus-cone-components.

(5) On $K^{\perp M}_{\bR}$, the set of positive vectors has two components. A positive vector of $K^{\perp M}$ is positive in $M$, so exactly one of those components lies in the chosen component $C_M$; this intersection is $C_M\cap K^{\perp M}_{\bR}$. An isometry preserving both $K^{\perp M}$ and $C_M$ preserves that intersection, and $\Orth^+$ is exactly the subgroup preserving each cone component (@prop:spinor-plus-cone-components). The identification $\Orth^+(K^{\perp M})=W(E_{10})$ is the imported input (I) of @thm:coble-monodromy-on-m-classical, not a computation; that $K^{\perp M}$ is $E_{10}(2)$ is one: the ten classes $\delta_1,\dots,\delta_9,\delta_c$ of @lem:coble-image-on-m-is-the-weyl-group(1) lie in $K^{\perp M}$, are independent, and have Gram matrix $2\qty(-2I+\operatorname{Adj}(T_{2,3,7}))$, twice the Gram matrix of $E_{10}$, of determinant $2^{10}\cdot(-1)=-2^{10}$, while $\det K^{\perp M}=\det M/K^2=2^{11}/(-2)=-2^{10}$; equal determinants of equal rank force $\langle\delta\rangle=K^{\perp M}$, and scaling the form does not change the integral orthogonal group (record `computations/reports/coble_799-element-lattice-checks-run.txt`). Injectivity of the restriction is @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer(4), and the decomposition $M=K^{\perp M}\oplus\ZZ K$ used for it and for surjectivity is the computation of the clause.
:::

::: {.theorem #thm:coble-monodromy-on-m-classical title="The monodromy group of the invariant lattice on the classical Coble substack is $W(E_{10})$"}

Let $\mcM^{\mathrm{cl}}_\Co$ be the classical Coble substack of @prop:coble-stack-as-quotient, let $\bM$ be the local system of invariant lattices $H^2(\mcx)^\iota$ of @lem:coble-invariant-lattice-in-families on its universal family, let $x=P(s)$, $s\in B$, be a base point, with $\bM_x\cong M$ the identification by the frame $\varepsilon_0(s),\dots,\varepsilon_{10}(s)$ of @lem:coble-invariant-lattice-in-families(2), and let
$$\rho\colon\pi_1(\mcM^{\mathrm{cl}}_\Co,x)\too\Aut(M),\qquad M=\generators{e_0,\dots,e_{10}}=\generators{2}\oplus\generators{-2}^{\oplus10},$$
be its monodromy representation, read through the homomorphism $\rho(\omega)=T(\omega^{-1})$ of @lem:transport-order-on-the-classical-coble-stack(1), because the products on $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ are written in the order of traversal (@not:paths-of-a-groupoid-quotient) and transport reverses them (@prop:transport-homotopy-invariant(2)); inversion is a bijection of the loop group, so the image is the monodromy group of @def:transport-and-monodromy. Then, with
$$G\definedas\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x)),$$
$$G=W(E_{10})=\Orth^+\qty(K^{\perp M}),\qquad K=-3e_0+\tsum_{i=1}^{10}e_i .$$
The group $G$ is generated by the image of $\pi_1(B,s)$ and by the classes $\lambda_\rho$ of the arrows $\rho$ of the plane-model groupoid $R_B$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(2)), and each of these acts on $M$ by an isometry that fixes $K$ and is orthochronous: the image of $\pi_1(B,s)$ trivially, in the global frame of @lem:coble-invariant-lattice-in-families(2), and an arrow $r$ as the matrix $m(r)$ of an isomorphism of surfaces between two plane frames (@lem:transport-order-on-the-classical-coble-stack(3)--(4)). That is
$$G\subseteq\Stab_{\Orth(M)}(K)\intersect\Orth^+(M).$$
That stabilizer is $W(E_{10})$: restriction to $K^{\perp M}$ is an isomorphism onto $\Orth(K^{\perp M})$, $-\id_{K^{\perp M}}\oplus\id_K$ being one extension, and its orthochronous part $\Orth^+(K^{\perp M})$ is $W(E_{10})$ [@Dol07, (5.12)], the group generated by the ten simple reflections. The index is
$$\qty[\Stab_{\Orth(M)}(K):G]=2,$$
the equality case of the index bound of @lem:coble-image-on-m-is-the-weyl-group. The other inclusion is the ten simple reflections of @lem:coble-image-on-m-is-the-weyl-group(1)--(2), the nine transpositions together with the quadratic Cremona involution at the general point of @lem:cremona-second-plane-model-general.
Every family of Coble covers over an arcwise connected, locally simply connected complex space, classical or not, has monodromy on its invariant lattice contained in $W(E_{10})$; this is a statement about a local system on a space, and its proof uses no stack (@lem:coble-canonical-class-and-ample-component-in-families(4)). The containing group is **infinite**, so no finite group bounds this monodromy: $W(E_{10})=W_{10}$ contains the image of $\Aut(S_b)$ (@rmk:coble-automorphisms-infinite(1)), which contains the infinite-order element $\sigma_I^*\sigma_J^*$ (@lem:coble-automorphism-group-is-infinite(2)), and by the display the universal family over $\mcM^{\mathrm{cl}}_\Co$ has monodromy exactly $W(E_{10})$. The finite bound in this picture is on the anti-invariant summand, where the isotropy image fixes the period and lies in a finite stabilizer (@lem:coble-invariant-lattice-in-families(4), @lem:period-stabiliser-finite). This is the statement on the classical substack. On the whole of $\mcM_\Co$ the transports of the families over spaces and the isometries of the isomorphisms of objects generate the same group $W(E_{10})$, and that group is the monodromy group of $\bM$ on $\mcM_\Co$ conditional on a chart of $\mcM_\Co$, with the descent supplied by @thm:quotient-local-system-descent (@cor:coble-monodromy-on-m-of-the-whole-stack).
:::

::: {.proof}

Take the base point $x=P(s)$, $s\in B$, in the notation of @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions, and write $r=(g,\tilde g)\colon b\to b'$ for a point of $R_B$. Let $T$ be transport and put $\rho(\omega)=T(\omega^{-1})$; this is the monodromy representation in the path-order convention checked in @lem:transport-order-on-the-classical-coble-stack(1).

*Generators and their transports.* By @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(2), $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is generated by $P_*\pi_1(B,s)$ and the elements $\lambda_r=[Pc_b]\,[r]\,[Pc_{b'}]^{-1}$, $r\in R_B$. The system $\bM$ on $\mcM^{\mathrm{cl}}_\Co$ is the descent of the system of the family over $B$ (@lem:coble-invariant-lattice-in-families(4), whose proof states the descent for a general arrow): its transport along $P\circ\alpha$ is the transport of the system on $B$ along the path $\alpha$ of $B$, and its transport along the identification $r$ is the isometry $\tilde g_*=(\tilde g^*)^{-1}\colon\bM_b\to\bM_{b'}$ of the isomorphism of covers. In the global frame $\varepsilon_0,\dots,\varepsilon_{10}$ of $\bM$ over $B$ the transport along every path of $B$ is the identity matrix (@lem:coble-invariant-lattice-in-families(2)). Hence $\rho$ is trivial on $P_*\pi_1(B,s)$, and @lem:transport-order-on-the-classical-coble-stack(2) gives, for every arrow,
$$
T(\lambda_r)=m(r),\qquad \rho(\lambda_r)=m(r)^{-1}=m(r^{-1}),
$$
where $m(r)$ is the matrix of $g_*\colon\Pic(S_b)\to\Pic(S_{b'})$ in the frames $H,E_1,\dots,E_{10}$ of the two plane presentations; it does not depend on the choice between the two lifts of $g$. The product of @def:transport-and-monodromy and the traversal product of @not:paths-of-a-groupoid-quotient are opposite on the loop group, which is why $\rho=T\circ\mathrm{inv}$ is the homomorphism here; in particular $P_*\colon\pi_1(B,s)\to\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is an anti-homomorphism, and every use of $P_*$ below is through the subgroup it generates. Because the arrows are closed under inverse, the image is the subgroup
$$\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))=H\definedas\langle m(r)\st r\in R_B\rangle\subseteq\Orth(M).$$
For a relabelling arrow $b\to\sigma b$ the matrix $m(r)$ is the permutation of $e_1,\dots,e_{10}$ by $\sigma^{-1}$, that is the map $\varepsilon_i\mapsto\varepsilon_{\sigma^{-1}(i)}$ of the frame. The transport is the identity on the classes of one surface, and the two frames differ by the relabelling $\varepsilon_j(\sigma b)=\varepsilon_{\sigma(j)}(b)$, which is the pushforward $\sigma_*\mcE_i=\mcE_{\sigma^{-1}(i)}$ of @lem:d2-unpolarised-family(3) read at the points $(\sigma b)_j=b_{\sigma(j)}$ of the proof of @lem:d2-labelling-cover, and it is the same permutation that @lem:coble-invariant-lattice-in-families(3) computes as the transport along the orbifold loop. Every relabelling arrow used below is a transposition $(i\ i+1)$, for which the permutation and its inverse agree; for a point with $b'=b$ it is the action of $g\in\Aut(S_b)$ of @lem:coble-invariant-lattice-in-families(4); and for every $r$ it is the change of frame between the plane presentation $b$ of $S_b$ and the plane presentation that $g$ carries back from $b'$, the plane-model equivalence of @lem:coble-monodromy-group-on-m-is-the-canonical-stabilizer(1). These are the relabellings, the automorphisms and the plane-model equivalences of @lem:coble-image-on-m-is-the-weyl-group, taken at all points of $B$.

*Upper bound.* By @lem:transport-order-on-the-classical-coble-stack(3)--(5), every $m(r)$ fixes $K$, lies in $\Orth^+(M)$, and restricts to $\Orth^+(K^{\perp M})$. Restriction therefore identifies $H$ with a subgroup of $\Orth^+(K^{\perp M})$. That group is $W(E_{10})$ by the input (I), with $K^{\perp M}\cong E_{10}(2)$ the computation of @lem:transport-order-on-the-classical-coble-stack(5). Since $\rho$ has the same image as $T$ and the generators of $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ are those above, $\rho(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))\subseteq W(E_{10})$. Restriction is onto $\Orth(K^{\perp M})$: by @lem:transport-order-on-the-classical-coble-stack(5) one has $M=K^{\perp M}\oplus\ZZ K$, so an isometry of $K^{\perp M}$ extends by the identity on $\ZZ K$. Since by (5) the restriction of $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$ lands in $\Orth^+(K^{\perp M})$, and that group has cardinality $\tfrac12\abs{\Orth(K^{\perp M})}$, the two indices in the statement follow: the restriction image of $\Stab_{\Orth(M)}(K)\intersect\Orth^+(M)$ is $\Orth^+(K^{\perp M})$, which is the restriction image of $H$.

*The orthochronous part of the stabilizer.* The group $\Orth^+(\latII_{1,9})$ is $W(E_{10})$. For an Enriques surface $X$ one has $S_X(-1)=U\perp E_8\cong E_{10}$ [@Dol07, §5.4]; the lattice $E_{10}$ is $E_{2,3,7}$ of [@Dol07, Example 4.3], generated by the fundamental root vectors of the Coxeter group $W(2,3,7)$ of [@Dol07, Example 2.7], whose Coxeter graph $T_{2,3,7}$ is the ten-node diagram of $E_{10}$; its fundamental polytope has no non-trivial symmetry, so
$$\Orth(E_{10})^+=\mathrm{Ref}(E_{10})\cong W(2,3,7)$$
[@Dol07, (5.12)], which is the group generated by the ten simple reflections, that is $W(E_{10})$. The sign of the form does not change the isometry group, so the same holds for $\latII_{1,9}$, and scaling by $2$ does not change the integral orthogonal group, so it holds for $K^{\perp M}\cong E_{10}(2)$.

*Lower bound.* The reflections $s_{\delta_1},\dots,s_{\delta_9}$ are the matrices $m(r)$ of the relabelling arrows of the transpositions $(i\ i+1)$, and $s_{\delta_c}$ is, up to a relabelling, the matrix $m(r)$ of the arrow that the quadratic Cremona transformation of three nodes defines at one general point of $B$ where it gives a second plane presentation (@lem:cremona-second-plane-model-general, @lem:coble-image-on-m-is-the-weyl-group(2)). The ten reflections generate $W(E_{10})$ (@lem:coble-image-on-m-is-the-weyl-group(1)--(2)). Since each is an involution, the inverse in the relabelling convention of the preceding paragraph does not change it. Hence $W(E_{10})\subseteq\rho(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$, and this proves the equality.

*Families.* For a family over an arcwise connected, locally simply connected complex space, the transport of its system $\bM$ along a path carries the canonical class to the canonical class and the ample component to the ample component (@lem:coble-canonical-class-and-ample-component-in-families(4)); so its monodromy group lies in the group $G_S$ of that lemma, which a plane frame identifies with $W(E_{10})$ (@lem:coble-canonical-class-and-ample-component-in-families(2)). The final scope sentence is @prop:coble-stack-as-quotient and @rmk:coble-class-smooth-antinbicanonical: the presentation used is the classical substack only.
:::

::: {.proposition #prop:pi1-of-the-plane-model-quotient title="$\pi_1$ of the plane-model quotient: the atlas is not onto on $\pi_1$, and a monodromy group is generated by that of $\bar B$ and the transports of the arrows"}

Let $\varphi\colon\bar B\to\mcM^{\mathrm{cl}}_\Co$ be the smooth cover of @prop:coble-stack-as-quotient, $R$ its plane-model groupoid, and $s\in B$ a base point with images $[s]\in\bar B$ and $x=\varphi([s])=P(s)$. Let $\bL$ be one of the two local systems of lattices on $\mcM^{\mathrm{cl}}_\Co$, the system $\bM$ of invariant lattices (@lem:coble-invariant-lattice-in-families) or the system $\bT$ with fibre $T_\Co$ (@lem:d2-local-system), and let $\rho$ be the monodromy representation of $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ on its fibre at $x$, read through the homomorphism $\rho(\omega)=T(\omega^{-1})$ of @lem:transport-order-on-the-classical-coble-stack(1), as in @thm:coble-monodromy-on-m-classical.

1. *The systems agree by pullback.* $\varphi^*\bL$ is the corresponding system of the family over $\bar B$, and its monodromy representation is $\rho^{\bar B}=\rho\circ\varphi_*$.
2. *$\varphi_*$ is not onto.* $\pi_1(\mcM^{\mathrm{cl}}_\Co,x)$ is generated by $\varphi_*\pi_1(\bar B,[s])$ and the elements $\lambda_r$ of the arrows $r$ of $R$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(3)), and $\varphi_*\pi_1(\bar B,[s])$ is a proper subgroup: for $\bL=\bM$ its image under $\rho$ lies in the finite group of the permutations of $e_1,\dots,e_{10}$, and $\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$ contains an element of infinite order.
3. *The image.* The monodromy group $\rho\qty(\pi_1(\mcM^{\mathrm{cl}}_\Co,x))$ is generated by the monodromy group $\rho^{\bar B}\qty(\pi_1(\bar B,[s]))$ of $\bar B$ and the transports $\rho(\lambda_r)$ of the arrows $r$ of $R$. It is the image of a representation, and $\rho^{\bar B}$ is trivial on $\ker\varphi_*$.
4. *Consequence for $\Gamma_\Co$.* The classical image on $\bT$ is generated by $\Gamma_\Co(\bar B)$ and the transports of all arrows of $R$. By @thm:gamma-co-is-the-stack-monodromy this image is the full positive group, also the image for the wider smooth stack. Equality is obtained by the marked-family proof, not by claiming that $\varphi_*$ is onto.
:::

::: {.proof}

(1) The system on $\mcM^{\mathrm{cl}}_\Co$ is the descent of the system of the family over the base (@lem:d2-local-system, @lem:coble-invariant-lattice-in-families(4)), so its pullback along $\varphi$ is that system; transport along a loop of $\bar B$ is transport along its image loop (@lem:coble-family-base-change, whose argument uses only that the system is a pullback).

(2) The generation is @lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(3), which also identifies $\varphi_*\pi_1(\bar B,[s])$ with the subgroup generated by $P_*\pi_1(B,s)$ and the $\lambda_r$ of the relabelling arrows. For $\bL=\bM$ the representation $\rho$ is trivial on $P_*\pi_1(B,s)$, and it carries the $\lambda_r$ of the relabelling arrow $b\to\sigma b$ to the permutation of $e_1,\dots,e_{10}$ by $\sigma$: by @lem:transport-order-on-the-classical-coble-stack(2) the transport is $m(r)$ and $\rho(\lambda_r)=m(r)^{-1}$, and $m(r)$ is the permutation by $\sigma^{-1}$ of @thm:coble-monodromy-on-m-classical, *Generators and their transports*, which is the pushforward of the divisor at @lem:d2-unpolarised-family(3). So $\rho\qty(\varphi_*\pi_1(\bar B,[s]))$ lies in the group of those permutations, of order $10!$. The product $g=\sigma_I\sigma_J$ of two Bertini involutions is an automorphism of $S_s$ (@prop:coble-plane-model-comparison(2)). A lift of $g$ to the cover is an arrow $r$ of $R$ from $[s]$ to $[s]$ (@lem:pi1-of-a-groupoid-quotient-is-generated-by-three-contributions(1), (3)), and $\rho(\lambda_r)$ is the matrix of $g_*$ in the frame $H,E_1,\dots,E_{10}$, which has infinite order for the pair $I,J$ of @lem:coble-automorphism-group-is-infinite(2). Hence $\lambda_r\notin\varphi_*\pi_1(\bar B,[s])$.

(3) Apply $\rho$ to the generators of (2) and use (1). A loop in $\ker\varphi_*$ has trivial image class, and $\rho^{\bar B}=\rho\circ\varphi_*$.

(4) is (3) for $\bL=\bT$, with $\Gamma_\Co(\bar B)=\rho^{\bar B}\qty(\pi_1(\bar B,[s]))$ (@def:gamma-co-groups(1)).
:::

::: {.proposition #prop:gamma-co-on-the-coble-stack title="The classical universal monodromy and its plane-model generators"}

The universal monodromy of $\bT$ on $\mcM^{\mathrm{cl}}_\Co$ is $\Orth^+(T_\Co)$ and in particular contains $\widetilde\Orth^+(T_\Co)$. It is generated by the chosen presentation image $\Gamma_\Co(\bar B)$ and the transports $\rho(\lambda_r)$ of all arrows $r$ in the plane-model groupoid of @prop:pi1-of-the-plane-model-quotient. This conclusion does not require the former hypothesis **(L)** that a labelled period map be fully faithful and its descended integral monodromy be the entire stable positive group. The integral image of the particular effective labelled family remains the separate question @qst:gamma-co-sign-is-realised.
:::

::: {.proof}

The exact universal image on the classical locus is @thm:gamma-co-is-the-stack-monodromy, proved by paths of actual marked families and their endpoint isomorphisms. The generation statement is @prop:pi1-of-the-plane-model-quotient(3)--(4). The local system of the chosen labelled family is the pullback of $\bT$ along $B\to\mcM^{\mathrm{cl}}_\Co$, so its image is a subgroup of that universal image. Full faithfulness of its period map and equality with the stable positive group are not used.
:::

::: {.lemma #lem:d2a-period-map title="The period map of the plane family and the classical Coble period map"}
Let $\per_B$ be the period map of the actual family on $B$ of @lem:d2-unpolarised-family, in the chosen component $D^+$ of $\bD(T_\Co)$.

1. On the full marking cover its period map is equivariant for transport, and descends to $B\to D^+/\Gamma_\Co(B)$; the composite with $D^+/\Gamma_\Co$ is the period map after forgetting the plane presentation.
2. This composite is the period assignment to the classical Coble surface in [@DK13, Prop. 3.2, with the classical hypothesis at the start of §3]. It factors through the actual classical stack via its period morphism, not an identification of $B$ with the unmarked Coble moduli space.
3. Local lifts of the plane-family period map have open image in $D^+$, and hence its map to $D^+/G$ has open image for any subgroup $G$ containing $\Gamma_\Co(B)$. The precise marked plane locus is $A$ of @lem:d2-degree-two-base, with the quotient groups of @thm:gamma-co-is-stable; the classical unmarked locus is the union of its full-group translates.
:::

::: {.proof}
(1) follows from the full marked Hodge line and its descent along change of marking as in @thm:coble-vhs-marking-cover. (2) follows because the assignment in [@DK13, Prop. 3.2] uses the K3 double cover of the classical surface and its lattice $N=T_\Co$ of (3.6). It forgets the choice of plane model; different plane models can give the same surface (@prop:coble-plane-model-comparison). For (3), [@YZZ25, Theorem 3.4, Proposition 6.5(i), and Proposition 6.6] give the effective period orbifold isomorphism for the irreducible nodal sextic type $10A_1$ (the actual family is its resolved double-plane family). Lifting the resulting period map locally in cohomology markings gives open images, since the effective arithmetic quotient has local charts by open subsets of the complement of its hyperplane arrangement. The label cover is étale as a stack, so the same holds on $B$. The integral central sign does not affect these period charts. Quotient maps by subgroups of the arithmetic isometries are open, so the asserted images are open. The exact classical locus and its translates are proved in @lem:d2-degree-two-base(2).
:::

::: {.lemma #lem:d2-degree-two-polarization title="The degree-$2$ Coble class and the polarization vector in the Enriques lattice"}

Let $S=\Bl_{p_1,\dots,p_{10}}\PP^2$ be a classical Coble surface, $f\colon X\to S$ its K3 double cover with deck involution $\iota'$, and $S_\Co\definedas f^*\Pic(S)\cong M$ and $K_S^{\perp}\cong E_{10}$ (@prop:canonical-perp-is-e10).

1. $f^*\colon\Pic(S)\to H^2(X)$ doubles the form, $f^*(x)\cdot f^*(y)=2\,x\cdot y$; its image is $S_\Co$; and $f^*(K_S^{\perp})$ is the orthogonal complement of $f^*K_S$ in $S_\Co$, of rank $10$, isometric to $U(2)\oplus E_8(2)$.
2. Let $h_\Co\in K_S^{\perp}$ be a degree-$2$ numerical polarization of @def:coble-polarization-classes, $h_\Co=F_1+F_2$ with $F_i^2=0$ and $F_1\cdot F_2=1$. Then $\tilde h\definedas f^*h_\Co$ has $\tilde h^2=4$, $\tilde h=f^*F_1+f^*F_2$ with $(f^*F_i)^2=0$ and $f^*F_1\cdot f^*F_2=2$, and $f^*$ identifies the sublattice $\generators{F_1,F_2}\cong U$ with $\generators{f^*F_1,f^*F_2}\cong U(2)$.
3. Consequently $\tilde h$ is the polarization vector (@def:polarization-vector) $h=e+f$ of [@AEGS25, Def. 2.5], $e,f$ the basis (@def:based-module) of $U(2)$ with $e^2=f^2=0$ and $e\cdot f=2$: the degree-$2$ numerical polarization $h_\Co$ of the Coble surface and the degree-$2$ polarization vector that [@AEGS25, Def. 2.5] fixes are the same vector of $S_\Co$, namely $f^*(h_\Co)$.
4. No automorphism $g$ of $X$ with $g\circ\iota'=\iota'\circ g$ has $H^2(X)^g=f^*(K_S^{\perp})$: the invariant lattice (@def:invariant_coinvariant_lattices) $S_\En$ is not the invariant lattice of an effective involution of $X$ commuting with $\iota'$, so the two degree-$2$ structures are compared through $f^*$ and not through a second involution of the same K3.
:::

::: {.proof}

(1) For a divisor class $x$ on $S$, $f^*(x)\cdot f^*(y)=2\,x\cdot y$ by the projection formula and $\deg f=2$. The image is $S_\Co\cong M$ by [@DK13, §3], where the classes $e_0,\dots,e_{10}$ of $f^*H,f^*E_1,\dots,f^*E_{10}$ generate it. By the projection formula and the integral identification $f^*\Pic(S)=S_\Co$, the image $f^*(K_S^{\perp})$ equals $(f^*K_S)^\perp\cap S_\Co$ integrally. The hyperplane class $H$ is not perpendicular to $K_S$ (their pairing is $-3$), so replacing $f^*K_S$ here by $e_0=f^*H$ would be incorrect. Its isometry class is that of $K_S^{\perp}(2)\cong E_{10}(2)=U(2)\oplus E_8(2)$ (@prop:canonical-perp-is-e10).
(2) is the computation of (1) applied to $F_1,F_2$: $F_i^2=0$ gives $(f^*F_i)^2=0$, and $F_1\cdot F_2=1$ gives $f^*F_1\cdot f^*F_2=2$; $h_\Co^2=(F_1+F_2)^2=2$ gives $\tilde h^2=4$.
(3) In $U(2)$ with basis $e,f$ one has $e^2=f^2=0$, $e\cdot f=2$ and $(e+f)^2=4$, which is (2) under the isometry $\generators{f^*F_1,f^*F_2}\cong U(2)$; the vector $h=e+f\in U(2)=S_{\dP}\subset S_\En$ is the one [@AEGS25, Def. 2.5] fixes as the polarization in both of its period problems, and $S_\En=U(2)\oplus E_8(2)$ is the lattice of (1).
(4) Put $M\definedas H^2(X)^{\iota'}=f^*H^2(S)$, of rank $11$. The class $[R]$ of the ramification curve $R\subset X$ of $f$ is $f^*(-K_S)$: indeed $f^*C_b=2R$ with $C_b=-2K_{S_b}$ (@lem:d2-unpolarised-family(1)), so $R=f^*(-K_S)$, $R^2=2(-K_S)^2=-2$, and $R\cdot f^*(K_S^{\perp})=2(-K_S)\cdot K_S^{\perp}=0$. Since $K_S^2=-1$, the integral orthogonal splitting $\Pic(S)=\ZZ K_S\perp K_S^\perp$ pulls back to $M=\ZZ[R]\perp f^*(K_S^\perp)$. An automorphism $g$ with $g\circ\iota'=\iota'\circ g$ preserves $M=H^2(X)^{\iota'}$, and $H^2(X)^g=f^*(K_S^{\perp})$ forces $g^*=-1$ on the orthogonal complement of $f^*(K_S^{\perp})$ in $M$, that is $g^*[R]=-[R]$. Since $g^*[R]=-[R]$, also $(g^*)^{-1}[R]=-[R]$. Preservation of the intersection pairing therefore gives, for the nef and big class $e_0=f^*H$, $(g^*e_0)\cdot R=e_0\cdot((g^*)^{-1}R)=e_0\cdot(-R)=-2\,H\cdot(-K_S)=-6<0$, while $R$ is an effective curve; so $g^*e_0$ is not nef, and $g^*$ cannot be induced by an automorphism, which carries the nef cone (@def:nef-cone) to itself.
:::

::: {.lemma #lem:d2b-polarization-is-a-class title="The degree-$2$ datum is a class: the decomposition is a case, not a definition"}

1. Let $X$ be an Enriques surface and $h\in E\definedas K_X^{\perp}\isoto U\oplus E_8$ a nef class (@def:nef-cone) with $h^2=2$. Then $h=F_1+F_2$ with $F_1,F_2$ nef, $F_i^2=0$, $F_1\cdot F_2=1$, or $h=2F_1+R$ with $F_1^2=0$ and $R$ a $(-2)$-curve [@CD89, Cor. 4.5.1], quoted in [@DK13, §7], where $h$ is called *non-degenerate* in the first case and *degenerate* otherwise.
2. In the degenerate case $F_1\cdot R=1$ and $h\cdot R=0$. In particular $h$ is not ample, and $X$ carries a $(-2)$-curve.
3. The dichotomy is stated for Enriques surfaces, and for Coble surfaces the source treats only the unnodal case, where by (2) the degenerate alternative cannot occur [@DK13, §8]. A moduli problem of degree-$2$ quasi-polarized Coble surfaces therefore does not have the nondegenerate decomposition available as a definition, and the datum is the class: a nef $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$ (@def:coble-polarization-classes, and @def:coble-family-degree-two).
4. The degenerate locus of the base of @def:coble-family-unpolarized is not empty: at a point whose sextic has three collinear nodes, the proper transform (@def:strict-transform) of the line through them is a $(-2)$-curve with class $R=H-E_1-E_2-E_3\in K_S^{\perp}$ (@lem:d2-s10-not-free).
:::

::: {.proof}

(1) is the cited dichotomy, in the form in which [@DK13, §7] states it.

(2) By (1) $h=2F_1+R$ with $F_1^2=0$ and $R^2=-2$, so
$$h^2=4F_1\cdot R+R^2=4F_1\cdot R-2=2,\qquad h\cdot R=2F_1\cdot R+R^2=2F_1\cdot R-2,$$
hence $F_1\cdot R=1$ and $h\cdot R=0$. Since $R$ is an effective curve meeting $h$ in $0$, $h$ is not ample. The deposited extraction of [@DK13, §7] prints $F_1\cdot R=0$ at this point, which with $R^2=-2$ gives $h^2=-2$; the two displayed equations are what the stated hypotheses $h^2=2$ and $R^2=-2$ force, and they are what is used below. The arithmetic is verified on the lattice $E$ by `computations/reports/coble_787-degenerate-polarization.py`, recorded in `computations/reports/coble_787-degenerate-polarization-run.txt`.

(3) is a statement about the two cited sources: the dichotomy of (1) is [@CD89, Cor. 4.5.1] for Enriques surfaces, and the Coble case is treated in [@DK13, §8] under the hypothesis that $S$ has no $(-2)$-curve, which by (2) excludes the degenerate alternative. Nothing read supplies the dichotomy for a nodal Coble surface, so a definition that required the nondegenerate decomposition would exclude a case that no theorem excludes.

(4) Let $p_1,p_2,p_3$ be collinear nodes and $L$ the line they span. Since $L$ is a line and $\deg Z=6$, $L$ is not a component of $Z$, so its proper transform is a curve $R\subset S$ with class $H-E_1-E_2-E_3$; then $R^2=1-3=-2$ and $R\cdot K_S=-3+3=0$, so $R$ is a $(-2)$-curve with class in $K_S^{\perp}$. The sextic of @lem:d2-s10-not-free has exactly three nodes on the line $z=0$; the computation cited in (2) verifies that the three are collinear and that $R^2=-2$ and $R\cdot K_S=0$.
:::

::: {.remark #rmk:d2b-decomposition-locus title="Where the degree-$2$ class decomposes"}

For the family of @def:coble-family-degree-two the polarization is a class and not a decomposition (@lem:d2-degree-two-polarization(2), @lem:d2b-polarization-is-a-class). On the locus where $h_{\Co,y}$ is nondegenerate it splits as $F_1+F_2$ with $F_i$ nef and $F_i^2=0$, and then $\tilde h_y=f^*F_1+f^*F_2$ is the vector $h=e+f$ of [@AEGS25, Def. 2.5] (@lem:d2-degree-two-polarization(3), @lem:d2b-polarization-is-a-class(2)); on the degenerate locus it does not (@lem:d2b-polarization-is-a-class(3)), and that case is part of that moduli problem.
:::

::: {.definition #def:coble-family-degree-two title="Degree-two quasi-polarized surface and cover families" defines="degree-$2$ quasi-polarized Coble surface; $\mathcal C_2$; $\mathcal K_2$; $\Delta_2$"}

For $f:S\to B$ in $\mathcal C(B)$, a relative degree-two class is a section
$$
h\in\operatorname{Pic}_{S/B}(B)
$$
of the relative Picard fppf sheaf [@stacks-0D24] such that every geometric-fibre class satisfies
$$
h_b\text{ is nef},\qquad h_b^2=2,\qquad h_b\cdot K_{S_b}=0.
$$
The groupoid $\mathcal C_2(B)$ has objects $(f,h)$ and arrows isomorphisms of surface families pulling back the target relative Picard section to the source section. Its cover version $\mathcal K_2(B)$ has objects $(f,\pi,\iota,h)$ with $(f,\pi,\iota)\in\mathcal K(B)$ and the same condition on $h$; arrows also commute with $\pi,\iota$. Pullback in both groupoids is Cartesian base change with pullback of the relative Picard section. In the analytic versions use the holomorphic relative Picard sheaf.

The superscript $\mathrm{cl}$ restricts either groupoid to fibres admitting a plane presentation by ten distinct nodes, without choosing such a presentation. The existing D2b stack is
$\mcM_{\Co,2}=\mathcal K_2^{\mathrm{an},\mathrm{cl}}$.
Its forgetful morphism is
$$
q_2:\mathcal K_2^{\mathrm{an},\mathrm{cl}}
\longrightarrow\mathcal C_2^{\mathrm{an},\mathrm{cl}},
\qquad (f,\pi,\iota,h)\longmapsto(f,h).
$$
The K3 class used in the period calculation is $\tilde h=\pi^*h$. It is a relative Picard class, not a marking or a chosen line bundle on the total space. Write $\Delta_2$ for the arithmetic Heegner divisor of @lem:d2-degree-two-base(1), with its full arithmetic period locus.
:::

::: {.definition #def:coble-ample-family title="Ample polarized Coble families" defines="ample polarized Coble family; $\mathcal C_d^{\mathrm{amp}}$"}

Fix an integer $d>0$ and use the bases of @def:coble-surface-family. The groupoid $\mathcal C_d^{\mathrm{amp}}(B)$ has objects $(f:S\to B,a)$ with $f\in\mathcal C(B)$ and
$$
a\in\operatorname{Pic}_{S/B}(B),\qquad a_b^2=d
$$
on every geometric fibre, such that $a$ is relatively ample: fppf locally on $B$ it has a relatively ample line-bundle representative. Arrows are isomorphisms of surface families pulling back the target class to the source class, and pullback is Cartesian base change. This uses the relative Picard sheaf of [@stacks-0D24] and the relative ampleness condition of [@stacks-0D3D]. No orthogonality to $K_{S_b}$ is imposed.

The line-bundle version $\mathcal C_d^{\mathrm{amp},\mathrm{lb}}$ retains a relatively ample line bundle $A$ on $S$; an arrow includes a chosen isomorphism between the source line bundle and the pullback of the target line bundle. Forgetting $A$ to its relative class gives a morphism to $\mathcal C_d^{\mathrm{amp}}$. The corresponding cover problem is the fibre product $\mathcal C_d^{\mathrm{amp}}\times_{\mathcal C}\mathcal K$. Define $(\mathcal C^{\mathrm{fib}})_d^{\mathrm{amp}}$ by the same class and arrow conditions over the wider fibrewise functor of @qst:coble-relative-branch-locus.

These are ordinary ample polarized problems on the stated one-boundary surface locus. They are distinct from $\mathcal C_2$: its class is not ample by @prop:coble-relative-picard-cohomology(3). Their comparison, with both classes retained where needed, is @qst:coble-ample-quasipolarized-comparison.
:::

::: {.proposition #prop:coble-relative-picard-cohomology title="Relative classes, integral transport, and line-bundle descent"}

Let $f:S\to B$ be a family in $\mathcal C$.

1. On an analytic chart the first Chern class induces an isomorphism of sheaves
   $$
   c_1:\operatorname{Pic}^{\mathrm{an}}_{S/B}
   \xrightarrow{\ \sim\ }R^2f_*\underline{\ZZ}.
   $$
   On a geometric fibre $\Pic(S_b)\cong\Num(S_b)$, and the Picard group is torsion-free. For a cover in $\mathcal K_2$, the pullback $\tilde h$ is the uniquely corresponding section of the invariant K3 cohomology system, with $\tilde h_b^2=4$ and $\tilde h_b\perp\pi^*K_{S_b}$. Thus the relative-Picard definition of D2b is equivalent on analytic families, including its arrows, to the former cohomological description of its class.
2. The stack of line bundles representing a fixed $h\in\operatorname{Pic}_{S/B}(B)$ is a $\mathbb G_m$-gerbe over $B$. Its class $o(h)\in H^2_{\mathrm{fppf}}(B,\mathbb G_m)$ is the obstruction to a representative on all of $S$. The relevant exact sequence is
   $$
   0\longrightarrow\Pic(B)\xrightarrow{f^*}\Pic(S)
   \longrightarrow\operatorname{Pic}_{S/B}(B)
   \xrightarrow{o}H^2_{\mathrm{fppf}}(B,\mathbb G_m)
   \xrightarrow{f^*}H^2_{\mathrm{fppf}}(S,\mathbb G_m).
   $$
   The analogous statement holds analytically. For the specified intrinsic one-boundary family every $o(h)$ vanishes: @thm:coble-branch-normalized-picard supplies a canonical representative rigidified along the intrinsic branch. The unrigidified line-bundle stack still has scalar inertia $\mathbb G_m$ and is the product of the relative-class stack with $B\mathbb G_m$; its branch-rigidified version is equivalent to the relative-class problem.
3. Every class in @def:coble-family-degree-two is big and nef, satisfies $h_b\cdot C_b=0$, and is not ample on the smooth surface. The map $q_2$ is a $\mu_2$-gerbe defined by square roots of the same line bundle $A_f^{-1}$ as $q$.
:::

::: {.proof}

For (1), rationality gives $H^1(S_b,\OO_{S_b})=H^2(S_b,\OO_{S_b})=0$; proper cohomology and base change therefore give $R^1f_*\OO_S=R^2f_*\OO_S=0$. The relative exponential sequence
$\underline{\ZZ}\to\OO_S\to\OO_S^\times$
identifies $R^1f_*\OO_S^\times$, the analytic relative Picard sheaf, with $R^2f_*\underline{\ZZ}$. The construction is natural for base change and isomorphisms. On a rational surface a sequence of point blowups identifies $\Pic(S_b)$ with its unimodular integral intersection lattice, so a numerically trivial class is zero. Pullback is injective because $\pi_*\pi^*=2$ and $\Pic(S_b)$ is torsion-free. Its image in the invariant lattice has rank eleven and determinant $2^{11}$: $\Pic(S_b)$ is unimodular and the pairing is multiplied by two. The invariant lattice of the cover has the same rank and determinant, since its type is $(11,11,1)$ (@prop:coble-period-domain(1)--(2)). The index is therefore one. Intersection numbers multiply by two. The naturality and injectivity of pullback identify the arrows preserving $h$ with those preserving $\tilde h$.

For (2), the relative Picard sheaf is the fppf sheafification of the relative line-bundle classes [@stacks-0D24]. Thus $h$ has local representatives, any two of which are locally isomorphic after tensoring by a base line bundle. Since $f_*\OO_S=\OO_B$ universally, the automorphisms of a representative over the fixed surface are $\mathbb G_m$ on the base. This is the Picard-stack gerbe [@stacks-0DMD]. Its descent class is $o(h)$, and its vanishing is equivalent to a global representative. The displayed sequence is the low-degree Leray sequence for $\mathbb G_m$ [@stacks-0732], using $f_*\mathbb G_m=\mathbb G_m$. It also shows that two global representatives differ by a pullback from $\Pic(B)$. Quotienting line-bundle isomorphisms by their scalar automorphisms and sheafifying gives exactly the relative Picard section and its stated surface-isomorphism arrows.

For (3), $C_b=-2K_{S_b}$ gives $h_b\cdot C_b=0$. An ample divisor has positive intersection with every curve, so $h_b$ is not ample. It is big: for $m\gg0$, $H^0(S_b,K_{S_b}-mh_b)=0$ by intersection with an ample divisor, while Riemann--Roch gives
$\chi(S_b,mh_b)=1+m^2$; hence $h^0(S_b,mh_b)\geq1+m^2$.
The condition $h_b\cdot K_{S_b}=0$ is the one used by the degree-two construction of [@DK13, §8]; it is also necessary for a class pulled back from a contraction of $C_b$, by the projection formula. No invariance under every automorphism of $S_b$ is imposed: an isomorphism is an arrow of the quasi-polarized stack exactly when it preserves the chosen $h$. Finally fixing $h$ changes neither the covers of $f$ nor their deck automorphisms, so the root-gerbe description of @lem:coble-moduli-functor-stack applies to $q_2$.
:::

::: {.theorem #thm:coble-branch-normalized-picard title="The intrinsic branch canonically rigidifies every relative Picard class"}
Let $f:S\to B$ be an object of $\mathcal C(B)$, with intrinsic branch $i:C\hookrightarrow S$ and $p=f\circ i$. For every $a\in\operatorname{Pic}_{S/B}(B)$ there is a representative $L_a$ equipped with
$$
i^*L_a\xrightarrow{\sim}\omega_{C/B}^{\otimes k},
\qquad k_b=K_{S_b}\cdot a_b.
$$
The exponent is locally constant; interpret it on each connected component. The pair is unique up to a unique isomorphism preserving this rigidification, commutes with arbitrary base change and isomorphisms of families, and is multiplicative in $a$. Thus every relative Picard obstruction in @prop:coble-relative-picard-cohomology(2) is zero, and
$$
\Pic(S)\simeq\Pic(B)\oplus\operatorname{Pic}_{S/B}(B)
$$
functorially. For $a=h$ in $\mathcal C_2$ the branch rigidification is a trivialization. For an ordinary ample class the representative is relatively ample. The unrigidified line-bundle refinements are the corresponding relative-class stacks times $B\mathbb G_m$. This statement does not rigidify the deck subgroup of a K3 cover.
:::

::: {.proof}
The intrinsic branch is a smooth proper genus-zero curve over $B$ and $C_b\sim-2K_{S_b}$. Therefore $\deg(i_b^*a_b)=-2K_{S_b}a_b=-2k_b$, equal to the degree of $\omega_{C_b}^{k_b}$. Local constancy follows from Euler characteristic on a proper flat curve, using local line representatives. No section or splitting of the genus-zero curve is required.

Choose an fppf-local representative $L$ of $a$ and put
$$
M=i^*L\otimes\omega_{C/B}^{-k},\qquad N=p_*M.
$$
Every geometric fibre of $M$ is trivial on $\PP^1$. Proper flat perfect cohomology and base change (Stacks Project, Lemma 75.25.4, Tag 0CTM [@stacks-0CTM]) make $Rp_*M$ perfect and compatible with derived base change. Its geometric derived fibres are one-dimensional in degree zero and zero otherwise; cancellation of invertible differential blocks makes it a line in degree zero locally. Hence $N$ is invertible and evaluation $p^*N\to M$ is an isomorphism, including after arbitrary base change. The same reasoning gives $p_*\OO_C=\OO_B$ and $f_*\OO_S=\OO_B$ universally, the latter using rational surface fibres.

Replace $L$ by $L\otimes f^*N^{-1}$. Evaluation gives its canonical branch rigidification. On overlaps, two normalized representatives are locally isomorphic because they represent the same fppf Picard section (Stacks Project, Section 108.9, Tag 0DMD [@stacks-0DMD]). A local isomorphism can be uniquely corrected to preserve the branch rigidifications: its discrepancy is a unit on $C$, hence a unique base unit and therefore a unique unit on $S$. These unique corrected arrows satisfy the cocycle. Effective fppf descent of invertible sheaves gives the global normalized representative. Uniqueness gives base-change compatibility and all tensor coherence.

Every other representative is uniquely the normalized one tensored by a base line; recover that line as $p_*(i^*L\otimes\omega_{C/B}^{-k})$. This proves the direct sum and product-stack assertions, including arrows. Relative ampleness is unchanged by a base twist and is fppf local. The proof uses the intrinsic relative branch of $\mathcal C$, not merely fibrewise conditions on an object of $\mathcal C^{\mathrm{fib}}$. It also works for the arithmetic branch-pair functor wherever the same smooth genus-zero branch, anti-bicanonical relation and rational-fibre hypotheses hold.
:::

::: {.lemma #lem:d2-degree-two-base title="The precise polarized period image and the arithmetic normalization of the Heegner divisor"}

Let $D^+$ be a period component of $T=T_\Co$, $Z_T$ its arrangement of mirrors of roots of square $-2$, $G=\Orth^+(T)$, and $H=R_{\gent}\cap G$. Use the compatible markings of @thm:gamma-co-is-the-stack-monodromy, with ramification label $\alpha\in M=S_\Co$ and numerical polarization pullback $h_M\in\alpha^\perp\cap M$, of squares $-2$ and $4$ respectively. Let $A=D^+\setminus\mathcal H_{10A_1}$ be the nodal-sextic period locus of @thm:gamma-co-is-stable, in a plane frame compatible with this marking, and put
$$
D_{\mathrm{cl}}=\bigcup_{g\in G}gA .
$$
Then:

1. The arithmetic period quotient $D^+/H$ is the normalization of the full Heegner divisor $\Delta_2$ in $F_{\En,2}$.
2. For the wider smooth Coble cover stack of @def:coble-moduli-functor, adding the same nef numerical class as in D2b, the period image in $D^+/H$ is exactly $(D^+\setminus Z_T)/H$. For the **classical** D2b of @def:coble-family-degree-two, the exact image is $D_{\mathrm{cl}}/H$. In particular $D_{\mathrm{cl}}\subset D^+\setminus Z_T$, and the union defining it is a finite union of translates of the open sextic locus. In both assertions every point of the stated locus is realized by an actual polarized cover with these two integral labels.
3. The monodromy of actual D2b is $H$ by @thm:gamma-co-is-the-stack-monodromy.
4. $\Delta_2$ is irreducible. Its assertion as the image of the smooth D2b moduli problem is **false**. There is a point of $\Delta_2$ with no lift from even the wider smooth polarized Coble stack.

:::

::: {.proof}

The finite arithmetic normalization is @thm:normalization, applied to the primitive embedding $T=\delta^{\perp T_{\En}}$, using the actual restricted stabilizer of @prop:gamma-co-images(3). A component-reversing isometry in the discriminant kernel identifies the two-component quotient with $D^+/H$ by @thm:coble-monodromy-versus-enriques(2). The domain is irreducible, so its quotient and finite image are irreducible. The group assertion is @thm:gamma-co-is-the-stack-monodromy.

**Realizing the two labels at an arbitrary smooth period.** Fix one Picard-general polarized classical object with the normalized labels $\alpha,h_M$, and write $C_0$ for its ample chamber in $M_\RR$. As proved in @thm:gamma-co-is-the-stack-monodromy, $h_M$ is in the closure of $C_0$, and the marked objects over the Picard-general period locus with invariant chamber $C_0$ have ramification class $\alpha$. Here the latter assertion uses actual marked families: the fixed curve class is locally constant, and the fixed-chamber section over the path-connected Picard-general locus is continuous. The chosen base object fixes that class.

Take any $x\in D^+\setminus Z_T$ (not necessarily Picard-general), and let $N_x=\Lambda\cap x^\perp$ be its integral algebraic lattice. The real $(1,1)$ space has signature $(1,19)$ and contains $M_\RR$. There is no square-minus-two vector of $N_x$ orthogonal to all of $M$: such a vector would be in the excluded arrangement of $T$. The root mirrors of $N_x$ are locally finite in the positive cone of the real $(1,1)$ space. Indeed, on a compact neighborhood of a positive vector, the orthogonal complements of the positive directions are negative definite with a uniform bound on the Euclidean norm of vectors of square $-2$. Only finitely many integral vectors can satisfy that bound. Choose a small ball about the positive vector $h_M$ so that the only root mirrors meeting the ball are those containing $h_M$. Since $h_M\in\overline{C_0}$, the ball meets the open cone $C_0$ in $M_\RR$. Every one of the finitely many remaining mirrors cuts a proper subspace of $M_\RR$. Choose a rational point $a$ in this intersection outside those subspaces. Then $a$ lies in a chamber $C_x$ of the full $(1,1)$ positive cone and the segment from $a$ towards $h_M$ avoids all mirrors except possibly at its endpoint: the mirrors in the ball contain $h_M$, and none contains $a$. Thus $h_M\in\overline{C_x}$. Scaling $a$ by a positive integer gives an invariant integral class in that same chamber.

The marked period and this chamber give an actual K3 with the involution, by [Alexeev--Engel--Han, *Compact moduli of K3 surfaces with a nonsymplectic automorphism*, Lemmas 2.7--2.8, manuscript pp. 5--6](https://hanchangho.github.io/Papers/nonsympK3.pdf) ([@AEH24]), whose hypotheses are exactly the excluded anti-invariant roots and the existence of this invariant ample class. The quotient is a smooth Coble surface by @thm:coble-period-surjectivity, and $h_M$ is nef. The marked local family around this point, shrinking about the chosen ample class, contains Picard-general periods with the same invariant chamber $C_0$ (the class $a$ stays ample). The ramification class is locally constant on this family and equals $\alpha$ on its Picard-general members, hence equals $\alpha$ at $x$. The integral equality $\Pic(S)(2)=M$ through pullback follows from the rank and determinant argument of @thm:gamma-co-is-the-stack-monodromy. Therefore $h_M$ descends integrally to a nef class on the quotient (by the projection formula against curves), has square two there, and is perpendicular to its canonical class. This gives the required actual object, not only a pair of abstract lattice labels. Necessity of avoiding $Z_T$ follows from @thm:coble-period-surjectivity(5), or directly from the effective-root argument of AEH Lemma 2.7(1): the covering involution would send an effective algebraic root to its negative.

**Keeping the original classical hypothesis.** In the compatible plane frame the effective sextic period theorem in [@YZZ25, Theorem 3.4, Propositions 6.5 and 6.6], used with the actual family in @thm:gamma-co-is-stable, gives precisely the marked period locus $A$ for the nodal type $10A_1$. The union of its $G$-translates is the period locus of classical unmarked Coble covers. In fact any classical cover admits the nodal plane presentation, and any two markings of its invariant and anti-invariant lattices differ by an ambient centralizer isometry, with restriction to $T$ in $G$ after choosing the period component. Conversely each $g\in G$ extends to an ambient centralizer isometry by discriminant gluing and Nikulin surjectivity, as in @thm:gamma-co-is-the-stack-monodromy, so $gx$ for $x\in A$ is realized by re-marking an actual classical cover. The plane frame is a marking of the same primitive invariant lattice, not an extra label of the D2b object. The locus $A$ is invariant under $\Gamma_{10A_1}$, which has finite index in $G$ by @thm:gamma-co-sextic-group(3), so only finitely many translates are required. Now for $x\in D_{\mathrm{cl}}$, the cover constructed with $h_M$ in its nef cone is isomorphic as an unpolarized pair to the classical cover having that period, by @thm:coble-torelli-for-pairs (the chamber comparison commutes with the involutions). Hence its quotient is classical, and it is an object of the original D2b. This proves the exact classical image without declaring every smooth Coble surface classical. Every such polarized point has genuine local polarized families: the ample class and compact-segment root bound in @thm:gamma-co-is-the-stack-monodromy preserve nefness of $h_M$ in sufficiently small marked charts, and the classical condition is open.

**A point of the full Heegner divisor with no smooth lift.** The original all-points assertion of research#787 concerns the divisor in the *full* arithmetic quotient, as in [@AEGS25, Definition 2.7, p. 587] ([@AEGS25]), not its open part obtained by removing additional root hyperplanes. In $T_{\En}=U\perp U(2)\perp E_8(2)$ write $e,f$ for the basis of $U$ and $e',f'$ for that of $U(2)$, and use the marking $\delta=e-f$ of @def:gamma-co-groups. Set
$$
r=e+f+e'-f'.
$$
Then $\delta^2=r^2=-2$ and $(\delta,r)=0$, since $(e+f)^2=2$ and $(e'-f')^2=-4$. Their span $A_0=\ZZ\delta\oplus\ZZ r$ is primitive: projection to the second and third coordinate places has determinant $-1$ (the first two coordinate places have determinant $2$), so an integral complementary projection splits. It is negative definite of type $A_1^2$, and $A_0^\perp\otimes\RR$ has signature $(2,8)$.

Choose a period $x$ in this perpendicular with $T_{\En}\cap x^\perp=A_0$. Such a period exists: for every integral vector not in the rational span of $A_0$ its perpendicular in the type IV domain of $A_0^\perp$ is a proper analytic subset (the domain spans the complexified nondegenerate perpendicular); a countable union of these cannot cover the domain, by the Baire theorem. Primitivity gives the asserted integral equality. The only square-minus-two vectors of $A_0$ are $\pm\delta,\pm r$, by the Gram matrix $-2I_2$. The point $y=[x]$ in the full Enriques arithmetic quotient is in $\Delta_2$, since $x\perp\delta$.

Suppose a smooth polarized Coble cover had period mapping to $y$. In its normalized $T=\delta^\perp$ marking, its period $z$ would equal $gx$ for some $g\in\gent$ (taking both components if necessary). Hence $g^{-1}\delta$ is one of the four roots of $A_0$. There is another square-minus-two vector $v\in A_0$ perpendicular to it: take $r$ for $g^{-1}\delta=\pm\delta$ and $\delta$ for $g^{-1}\delta=\pm r$. Then $gv\in T$ has square $-2$ and is perpendicular to $z$. By necessity of avoiding $Z_T$ no smooth Coble cover with this period exists. This excludes *every* preimage branch over $y$, not just the one with the initially chosen $\delta$. Therefore $y$ is the required counterexample to surjectivity onto the full $\Delta_2$. The arithmetic normalization in (1) remains valid; the failure is the proposed moduli interpretation of all its points, not a failure of that finite arithmetic map.
:::

::: {.theorem #thm:coble-degree-two-torelli title="Torelli for actual nef degree-two Coble pairs on their exact period locus"}

With the marking and the actual groups of @lem:d2-degree-two-base, the period map gives a bijection on isomorphism classes of complex objects of the classical D2b problem with $D_{\mathrm{cl}}/H$, and of the wider smooth polarized problem with $(D^+\setminus Z_T)/H$. Neither statement identifies the actual cover-retaining stack with the quotient stack of its period domain, or asserts that the base of a particular chosen family is this quotient. The map to $\Delta_2$ is the composite of this period map with the arithmetic normalization map, and the full-divisor surjectivity assertion is refuted by @lem:d2-degree-two-base(4).

:::

::: {.proof}
The precise surjectivity assertions onto the two stated loci are @lem:d2-degree-two-base(2). Normalize both marked pairs using the ramification and numerical polarization labels $\alpha,h_M$, as in @thm:gamma-co-is-the-stack-monodromy. This normalization is integral by the orthogonal splitting by the canonical class, the norm-two orbit theorem in $E_{10}$, and unimodular gluing. If their periods coincide modulo $H$, an isometry in $H$ lifts to an ambient isometry preserving $M,\alpha,h_M$ by the two-label computation of that theorem. Thus there is a Hodge isometry $\varphi:H^2(X,\ZZ)\to H^2(X',\ZZ)$ intertwining the covering involutions and carrying the first pulled-back nef class to the second, denoted $h'$. The two relevant Kähler chambers lie in the same positive component because the positive-square vector $h'$ belongs to the closure of both (of the transported first chamber and the second chamber).

There is a unique Weyl element $w$ in the group generated by the algebraic square-minus-two reflections of $X'$ carrying the transported chamber to the Kähler chamber of $X'$; see the chamber theorem and source locators in @thm:coble-torelli-for-pairs. Both chambers are invariant under the second involution, so conjugation by that involution fixes $w$ by uniqueness. The closures of the chambers are fundamental domains for the Weyl action on the positive cone, hence two vectors of the closed Kähler chamber in the same Weyl orbit are equal. Both $h'$ and $w h'$ are in this closed chamber, the latter because $h'$ is also in the transported first chamber's closure. Thus $wh'=h'$. Strong Torelli applied to $w\varphi$ gives an actual isomorphism of the K3 surfaces, respecting the involutions and the numerical polarization (faithfulness of cohomology for the involutions), hence an isomorphism of their quotient Coble pairs respecting their nef classes. Conversely an isomorphism of polarized covers preserves the two labels and the oriented periods, so the two marked periods differ by an element of $H$ by the same integral stabilizer calculation. This proves injectivity on all actual objects, including special Picard lattices, not just a Picard-general open. No identification of arbitrary family bases or the inertia of the period map is needed.
:::

::: {.lemma #lem:d2b-forgets-to-d2a title="Forgetting the numerical polarization preserves the actual local system"}
For a connected base $Y$ and a D2b object of @def:coble-family-degree-two:

1. Forgetting $\tilde h$ gives a D2a object over $Y$, with the identical local system $\bT$. The monodromy representation on $Y$ is unchanged.
2. The resulting family classifies to the classical cover-retaining stack, not in general to the stack $\bar B$ of plane presentations. Its monodromy preserves the period component.
3. The universal degree-two monodromy is $H=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The arithmetic period quotient has the same monodromy image, but equality of images does not identify local systems on different bases or their inertia.
4. The forgetful morphism of actual stacks and their period maps are compatible with the quotient maps. No identification of an arbitrary family base with an arithmetic quotient is implied.

:::

::: {.proof}
The cover and involution have not changed in (1), and their anti-invariant local system is constructed functorially from relative cohomology. The definition of a stack classifying these families gives the actual forgetful map, proving (2); the oriented Hodge two-plane proves the component assertion. The comparison with $\bar B$ formerly used here is invalid by @prop:coble-plane-model-comparison, since a presentation carries additional data. The two equalities and the construction by actual stack paths are @thm:gamma-co-is-the-stack-monodromy. Equivariance of the period maps gives (4).
:::

::: {.remark #rmk:d2b-base-and-group title="The base and the group of D2b"}
The actual polarized stack forgets to the cover-retaining classical stack. In compatible markings its monodromy is $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy, not the image of a purported classifying map to the plane-model stack. The period quotient is the arithmetic normalization of $\Delta_2$; identifying it with a particular base or with a stack is a separate assertion.
:::

::: {.lemma #lem:d2b-family-over-the-labelled-base title="A family of degree-$2$ quasi-polarized Coble surfaces over the base $B=V/\PGL_3$"}

Let $b=(Z;p_1,\dots,p_{10})\in V$ and, for each label $i$, let $C_i\subset\PP^2$ be the cubic through the nine nodes other than $p_i$, with class $F_i=3\varepsilon_0-\sum_{k\neq i}\varepsilon_k$ in the local system $\bM$ of @lem:d2-local-system(2).

1. $F_i^2=0$ and $F_i\cdot K_S=0$; $F_i$ is nef.
2. For $i\neq j$ the class $h_{ij}\definedas F_i+F_j$ is primitive, nef, of square $2$, and lies in $K_S^{\perp}$; hence $(S_b,h_{ij})$ is a degree-$2$ quasi-polarized Coble surface in the sense of @def:coble-polarization-classes and @lem:d2b-polarization-is-a-class.
3. The classes $F_i$ are values of global sections of $\bM$, so the $\tilde h_{ij}\definedas f^*h_{ij}$ are flat sections of the local system $f^*(K^{\perp})$ and $(\mcs_V\to V,\ \mcx_V\to\mcs_V,\ \iota_V,\ \tilde h_{ij})$ is an object of @def:coble-family-degree-two over $V$, descending to the base $B=V/\PGL_3$.
4. Its monodromy group is $\Gamma_\Co(B)$ and is contained in $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$. It is the image of a particular family, not the universal group.
5. The period map of this family lands in $D^+/\Gamma_{\Co,2}$ by (4), and its composite with $D^+/H$ (where $H=R_{\gent}\cap\Orth^+(T_\Co)=\Gamma_{\Co,2}$) has open image. This does not assert that the chosen labelled base maps injectively to the polarized period quotient.
:::

::: {.proof}

(1) Blow up only the nine nodes other than $p_i$, writing
$$
Y_i=\Bl_{\{p_j:j\neq i\}}\PP^2,\qquad f_i=3H-\sum_{j\neq i}E_j=-K_{Y_i},\qquad f_i^2=0 .
$$
The strict transforms $Z'_i$ and $C'_i$ of $Z$ and $C_i$ have classes $2f_i$ and $f_i$. They have no common component: $Z$ is irreducible, so every component of $C_i$ meets it properly. Bézout and the double points of $Z$ give
$$
18=Z\cdot C_i
\geq 2\sum_{j\neq i}\mult_{p_j}(C_i)+2\mult_{p_i}(C_i)
\geq 18 .
$$
Equality holds throughout. Thus $C_i$ is smooth at each of the nine nodes, $p_i\notin C_i$, and there are no further plane intersections or residual tangencies. Consequently $Z'_i$ and $2C'_i$ are distinct effective members of $|2f_i|$ with disjoint supports: their intersection product is $Z'_i\cdot(2C'_i)=4f_i^2=0$, whereas effective divisors without a common component have nonnegative local intersection multiplicities. Their defining sections therefore generate a base-point-free pencil on $Y_i$. This is the index-two Halphen pencil identified for the classical Coble sextic in [@DZ99, §5.1]. Pulling it back to $S=\Bl_{p_i}Y_i$ gives a base-point-free pencil on $S$, so $f_i$, and hence its pullback $F_i$, is nef on every fibre, without assuming $C_i$ irreducible. Finally $F_i^2=0$ and $F_i\cdot K_S=0$.

(2) $F_i\cdot F_j=9-8=1$ for $i\neq j$, so $h_{ij}^2=0+2\cdot1+0=2$, and $h_{ij}\cdot K_S=0+0=0$. The coefficient vector has a coordinate $1$ at $E_i$ and at $E_j$, so it is primitive. Nef is the sum of two nef classes. The identification of $(S_b,h_{ij})$ with a degree-$2$ quasi-polarized Coble surface is @def:coble-polarization-classes together with the class reading of @lem:d2b-polarization-is-a-class(3).

(3) The eleven classes $\varepsilon_0,\dots,\varepsilon_{10}$ are values of global sections of $\bV$ (@lem:d2-local-system(2)), so $F_i$ is a global section of $\bM$ and $\tilde h_{ij}$ one of $f^*(K^{\perp})$; the family is @lem:d2-unpolarised-family(2) with the section added, and it descends to $B$ by @lem:d2-unpolarised-family(3).

(4) The numerical polarization does not change the anti-invariant local system. The family defines a morphism to the actual polarized stack, so the image inclusion also follows by pullback of that local system. The stable containment is @thm:gamma-co-is-stable(1), and the second containment is @thm:gamma-co-is-the-stack-monodromy.

(5) The marked period of this family is that of its underlying unpolarized family. Its local lifts have open image by @lem:d2a-period-map(3), and its transport lies in $H$ by (4). Quotienting these local images by $H$ therefore gives an open image in $D^+/H$. This arithmetic normalization of the Heegner divisor and the actual smooth classical locus therein are distinguished in @lem:d2-degree-two-base. The point-level Torelli theorem @thm:coble-degree-two-torelli concerns actual polarized objects, not the injectivity of this plane-family parameter space.
:::

::: {.lemma #lem:d2b-degree-two-family-carries-the-sign title="A genuine equation-marked degree-two family realizes the sign"}

Let $\widehat V$ consist of a labelled ten-nodal sextic with a nonzero defining polynomial, not merely its projective class. On it take the double cover with the multiplication section given by that polynomial and the numerical polarization $\tilde h_{ij}$ of @lem:d2b-family-over-the-labelled-base(3). Then the monodromy of its $T_\Co$ local system is the full stable positive group and in particular contains $-\id$. This is not a statement that an arbitrary cover lift of the family on $B$ has the same integral image.
:::

::: {.proof}
The scalar-coordinate loop of @prop:sign-is-a-loop-of-the-labelled-base acts as the deck sign. Forgetting the numerical polarization leaves the local system unchanged by @lem:d2b-forgets-to-d2a(1). The full image on $\widehat V$ is proved in that proposition. The actual D2b stack contains this family and retains its covering involution; its sign is also proved independently in @lem:d2b-sign-is-in-gamma-co-2.
:::
::: {.lemma #lem:d2b-sign-is-in-gamma-co-2 title="$-\id_{T_\Co}$ lies in $\Gamma_{\Co,2}$"}

Let $\Gamma_{\Co,2}$ be the universal anti-invariant monodromy group on $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$ of @def:gamma-co-groups(5), with the relative Picard datum of @def:coble-family-degree-two. Then
$$
-\id_{T_\Co}\in\Gamma_{\Co,2}.
$$
:::

::: {.proof}

*The covering involution is an automorphism of every object.* For an object $(\mcs\xrightarrow fY,\mcx\xrightarrow\pi\mcs,\iota,h)$ of $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$, the pair $(\id_\mcs,\iota)$ is an automorphism: $\pi\iota=\pi$, it commutes with $\iota$, and it preserves $h\in\operatorname{Pic}_{\mcs/Y}(Y)$ and $\tilde h=\pi^*h$. It is nonidentity, since the double cover has a nonempty ramification curve mapping isomorphically to its branch curve and its deck involution is nontrivial. The deck automorphism acts identically on the invariant lattice $M$, so it also remains an automorphism when only $M$ is marked (@rmk:coble-labelled-versus-unlabelled(2)). It does not preserve a full cohomology marking, because its anti-invariant action is $-\id$, as shown below; the full-marking space of clause (1) therefore has no such inertia. The effective plane-presentation space and the cover-retaining $\mu_2$-gerbe above it are the distinct objects of @lem:d2a-moduli-stack.

*Its action on $T_\Co$ is $-\id$.* By @lem:d2-local-system(2)--(3) the local system $\bM$ has fibre $M=f^*H^2(S)$, spanned by the classes of $f^*H,f^*E_1,\dots,f^*E_{10}$ and primitive in $H^2(X,\ZZ)$, and $\bT=\bM^{\perp\bV}$ has fibre $T_\Co=M^{\perp}$. By @prop:coble-cover-marking, restated as @ex:marked-classical-coble-cover, the invariant lattice $H^2(X,\ZZ)^\iota$ is $M$ and $\iota$ acts on $T_\Co$ by $-\id$; explicitly, for $x\in T_\Co$ and $y\in M$ one has $\iota x\cdot y=x\cdot\iota y=0$, so $\iota x\in T_\Co$, and then $x+\iota x\in H^2(X,\ZZ)^\iota\cap T_\Co=M\cap M^\perp=0$.

*The automorphism is a loop, and the loop acts as $-\id$.* An automorphism of an object of a stack is an element of the inertia group at that point, and the inertia group of a topological stack maps to its fundamental group: over the constant path at the point, with the automorphism as the endpoint identification, it gives the loop $\omega_x(\gamma)$ of [@Noo05, Definition 17.2], whose action on a covering of stacks is computed in [@Noo05, §18.2, the paragraph before Lemma 18.14] as composition with $\gamma$; the monodromy representation of a local system on a topological stack is $\rho\colon\pi_1(X,x)\to\Aut(T)$ of @thm:monodromy-exact-sequence. A local system on a stack is a functor on its fundamental groupoid, so its monodromy representation assigns to this loop the action of $\gamma$ on the fibre (@def:geometric-monodromy, where the orbifold monodromy group is defined on the fundamental groupoid; the same principle is used in the proof of @thm:sign-is-isotropy, and @rmk:d2-marked-moduli-and-the-sign records the resulting gerbe structure for the marked Coble covers). The same contribution is recorded for the local system of invariant lattices at @lem:coble-invariant-lattice-in-families(4), where an automorphism of an object acts on the fibre and the monodromy group of the system on the stack contains its image. With $\gamma=\iota$ that action is $-\id$ on $T_\Co$, so the image of this loop in $\Gamma_{\Co,2}$ is $-\id$.
:::

::: {.remark #rmk:d2b-sign-is-a-loop-of-a-family title="The loop is realised by a family over $\CC^*$"}

The inertia loop of @lem:d2b-sign-is-in-gamma-co-2 is also the monodromy of a loop of the base of an object of @def:coble-family-degree-two. Let $S$ be a Coble surface of @def:coble-moduli-functor, $\mcC\in\abs{-2K_S}$ its branch curve, $s$ a section of $\OO(-2K_S)$ with $\mcC=\theset{s=0}$, and $h$ a degree-$2$ numerical polarization of $S$ (@def:coble-polarization-classes), which exists for the classical members (@lem:d2b-family-over-the-labelled-base(2)). The double cover of $S$ branched along $\mcC$ is $\Spec_{\OO_S}\qty(\OO_S\oplus\OO_S(K_S))$ with the square of the second summand given by $s$ (@def:coble-moduli-functor, [@EV92, §3, Chapter I]). On $S\times\CC^*$ let $\mcx$ be the relative spectrum of the $\OO_{S\times\CC^*}$-algebra $\OO\oplus\OO(K_S)$ whose multiplication on the second summand is $t\,s$; then $\mcx\to S\times\CC^*$ is a flat projective family of $\mathrm{K3}$ covers branched along $\mcC\times\CC^*$, with covering involution $\iota$, and with the constant section $\tilde h$ it is an object of @def:coble-family-degree-two over $\CC^*$. Over $t=u^2$ the fibre is identified with the fibre at $t=1$ by scaling the second summand by $u$, so the family is isotrivial, and a generator of $\pi_1(\CC^*)$ replaces $u$ by $-u$: its monodromy is the deck involution $\iota$ of the fibre, that is $-\id$ on $T_\Co$ (@prop:coble-cover-marking). The local system of lattices of this family is the pullback of $\bT$ along the classifying map of the family to the moduli stack, so this loop also has image $-\id$ in $\Gamma_{\Co,2}$.
:::

::: {.proposition #prop:d2b-base-covers-delta title="The arithmetic degree-two period quotient is the normalization of the Heegner divisor"}
Put $H=R_{\gent}\cap\Orth^+(T_\Co)$. For the actual D2b stack of @def:coble-family-degree-two:

1. $\Gamma_{\Co,2}=H$. The arithmetic map $D^+/\Gamma_{\Co,2}\to D^+/H$ is an isomorphism (also of the corresponding arithmetic quotient stacks). Its index and generic degree are one.
2. There are no two distinct $\Gamma_{\Co,2}$-orbits in a single $H$-orbit. The strictness and lower bound of $96$ (or $192$) previously asserted here are false for the actual stack.
3. $D^+/H$ is the arithmetic normalization of $\Delta_2$, by @thm:normalization and @prop:gamma-co-images(3). The exact actual classical period image in the arithmetic normalization is $D_{\mathrm{cl}}/H$ by @lem:d2-degree-two-base(2), with the wider smooth image $(D^+\setminus Z_T)/H$. The point of $\Delta_2$ in @lem:d2-degree-two-base(4) has no smooth preimage on any branch. Neither image identifies an arbitrary family base with the normalization.
:::

::: {.proof}
The group equality is @thm:gamma-co-is-the-stack-monodromy, and the exact image and the counterexample are @lem:d2-degree-two-base(2), (4). A positive-square reflection in the discriminant kernel exchanges the two components and belongs to $R_{\gent}$ by @thm:coble-monodromy-versus-enriques(2), so the two-component arithmetic quotient by $R_{\gent}$ is the single-component quotient by $H$. The normalization theorem applies to this arithmetic map, not to an arbitrary family period map. Equality of the subgroups proves (1)--(2). In particular $-\id_T\in\Gamma_{\Co,2}$, also independently proved by @lem:d2b-sign-is-in-gamma-co-2. The general sign-selected degree formula of the preceding argument (research#824) is retained: for a finite-index $G\subseteq H$, the generic degree of the arithmetic map $D^+/G\to D^+/H$ is $[H:G\{\pm\id\}]$, since the generic stabilizer in $H$ is $\{\pm\id\}$. Thus it is $[H:G]$ when $-\id\in G$, and half that index otherwise. For the actual group $G=H$ the first case gives degree one.
:::

::: {.proposition #prop:d2b-index-exact title="The degree-two index for the actual stack"}
In the notation of @def:gamma-co-groups,
$$
[R_{\gent}:\Gamma_{\Co,2}]=2,\qquad
[\Gamma_{\Co,2}:\widetilde\Orth^+(T_\Co)]=696\,729\,600,\qquad
[R_{\gent}:\widetilde\Orth^+(T_\Co)]=1\,393\,459\,200.
$$
The group $\Gamma_{\Co,2}$ contains the stable positive group, and its discriminant image is $P$.
:::

::: {.proof}
The actual equality with $R_{\gent}\cap\Orth^+(T_\Co)$ is @thm:gamma-co-is-the-stack-monodromy. By @prop:gamma-co-images(3), the full group is the preimage of $P$, of order $696\,729\,600$. The positive-square reflection in the discriminant kernel supplies the other component coset (@thm:coble-monodromy-versus-enriques(2)), so restriction to the component-preserving subgroup leaves the discriminant image unchanged. The indices follow by the group isomorphism theorem.
:::

::: {.remark #rmk:d2b-index-not-the-reverse-inclusion title="The index and the reverse inclusion"}
Both are now established for the actual cover-retaining stack by @thm:gamma-co-is-the-stack-monodromy and @prop:d2b-index-exact. These statements do not compute the monodromy of a particular chosen plane-model family.
:::

::: {.remark #rmk:d2-degree-two-vs-DK13 title="The moduli space $\mcm_\Co(2)$ of Dolgachev--Kondo"}

[@DK13, §8] assumes that $S$ is **unnodal** and considers only the **nondegenerate** degree-$2$ polarization $h=[F_1+F_2]$: here $F_1,F_2$ are nef, $F_i^2=0$ and $F_1\cdot F_2=1$. It writes $\mcm_\Co(2)$ for the resulting coarse moduli space, and its rational forgetful map $\Phi'\colon\mcm_\Co(2)\dashrightarrow\mcm_\Co$ has degree $2^7\cdot17\cdot31$ [@DK13, §8]. This is not the whole problem of @def:coble-family-degree-two, which permits nodal Coble surfaces and degenerate nef classes as well as this nondegenerate class.

By @lem:d2-degree-two-polarization the pullback of $h_\Co=F_1+F_2$ has square $4$ and type $\Gamma_{\tilde h}=R_{\gent}$. The arithmetic quotient $D^+/H$ is the normalization of $\Delta_2$ by @lem:d2-degree-two-base(1), while @thm:coble-degree-two-torelli gives the exact classical image $D_{\mathrm{cl}}/H$ of the wider D2b problem. DK13's period image is the further restriction of $D_{\mathrm{cl}}/H$ to unnodal Coble surfaces with this nondegenerate polarization. There is no identification of $\mcm_\Co(2)$ with $D^+/H$, with $(D^+\setminus Z_T)/H$, or with the wider D2b moduli problem.

The degree of $\Phi'$ coincides with the arithmetic index $[\Orth(T_\Co):R_{\gent}]=67\,456$ of @prop:coble-degree-two-space(2). For the actual classical forgetful problem, @prop:coble-polarized-actual-period-loci gives the same generic degree. This arithmetic degree check identifies neither the two marked spaces nor a surjection onto the full normalization or the full $\Delta_2$.
:::

::: {.remark #rmk:degree-two-two-meanings title="The meanings of degree $2$"}

The phrase occurs in three senses. The first two describe one class on the K3 cover, but not one moduli space or one period image.

1. *The Coble polarization.* That of @def:coble-family-degree-two and of @def:coble-polarization-classes: a **nef** class $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$, without requiring a decomposition $F_1+F_2$. The nondegenerate case $h_\Co=F_1+F_2$ with $F_i^2=0$ and $F_1\cdot F_2=1$ is the unnodal nondegenerate problem of [@DK13, §8], not the whole D2b definition. For $H=R_{\gent}\cap\Orth^+(T_\Co)$, the normalization of the full Heegner divisor is the arithmetic period quotient $D^+/H$; the exact classical period image is $D_{\mathrm{cl}}/H$, and the wider smooth image is $(D^+\setminus Z_T)/H$ (@lem:d2-degree-two-base(1)--(3)). In particular $\Delta_2$ is not the base of the smooth D2b problem: the original all-$\Delta_2$ assertion is refuted by @lem:d2-degree-two-base(4).
2. *The Enriques-lattice class.* The pullback $\tilde h=f^*h_\Co$ lies in the sublattice $f^*(K_S^\perp)\cong U(2)\oplus E_8(2)$ and has square $4$. After the integral normalization of @thm:gamma-co-is-the-stack-monodromy, it is the vector $h=e+f$ fixed in the abstract Enriques lattice by [@AEGS25, Definitions 2.5--2.6]. For a nondegenerate decomposition this identification is explicit in @lem:d2-degree-two-polarization(2)--(3). In the singular Enriques boundary construction this is the limiting numerical polarization label (@cor:coble-one-node-boundary-degree-two). The arithmetic quotient $D^+/H$ maps finitely onto $\Delta_2$, with the actual classical and wider smooth period images specified in (1).
3. *The plane model.* The degree is $H^2=2$ of the K3 double cover $X\to\PP^2$ itself, that is the statement that $X$ is a double plane whose branch sextic is $Z$ and whose Coble quotient is $S=\Bl_{10}\PP^2$ (@prop:coble-period-domain(1), @prop:coble-is-the-ten-nodal-sextic-type). It restricts nothing: every classical Coble surface has it, so on this reading the base is the whole of $B$ and not a divisor.

Reading 2 compares the chosen Coble class with an abstract Enriques-lattice class and with its realization in the singular boundary family of @thm:coble-equivariant-one-node-boundary. It does not supply an Enriques quotient of the smooth Coble K3 cover: @lem:d2-degree-two-polarization(4) rules out a commuting automorphism whose invariant lattice is $f^*(K_S^\perp)$. Reading 3 is the plane-presentation degree and is automatic on the classical locus. Retaining only that degree would recover the unpolarized classical problem, not the choice of $h_\Co$.
:::

::: {.remark #rmk:d2-what-is-open title="What no source read supplies"}

1. **The intrinsic period space and presentation families.** The coarse variety $M_\Co$ of @not:coble-classical-moduli-space is distinct from $B_{\mathrm{pts}}=U/\PGL_3\cong B$. The latter carries the specified family of @lem:d2-unpolarised-family. The universal cover family on $\mathcal K^{\mathrm{an}}$ cannot descend to $M_\Co$: deck inertia would have to act trivially on a pullback from a space, whereas it acts by $-\id$ on $T_\Co$. This concerns descent of the universal family; it does not prohibit particular families over a coarse variety. The actual plane-presentation images and the universal image are compared in @thm:gamma-co-is-stable and @thm:gamma-co-is-the-stack-monodromy.
2. **The comparison of the bases.** The map $B\to\bar B$ is the principal $S_{10}$-bundle of stacks of @lem:d2-labelling-cover; the coarse space of $\bar B$ is $V/(\PGL_3\times S_{10})$. The map $B\to B_{\mathrm{pts}}$ forgets the sextic and is an isomorphism (@prop:coble-node-configuration-presentation). The map $\bar B\to M_\Co$ forgets the plane presentation of the blown-up surface; it has additional identifications, including those proved in @prop:coble-plane-model-comparison(3). What is proved is that the base $B=V/\PGL_3$ has group $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ and the unlabelled one $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, with $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ and $[\Gamma_{10A_1}:\widetilde\Orth^+(T_\Co)]=10!$ (@thm:gamma-co-is-stable(1), @lem:gamma-co-labelled-index, @thm:gamma-co-sextic-group(3)--(4)); both inclusions are open as equalities, at @qst:gamma-co-sign-is-realised.
3. **The reverse inclusion for the degree-two family.** The actual equality with the positive restricted stabilizer is proved by @thm:gamma-co-is-the-stack-monodromy. Torelli on actual polarized isomorphism classes and the precise period locus are proved in @thm:coble-degree-two-torelli. This does not identify a particular family base with its period image.
4. **Ample against nef.** [@AEGS25, §1] asks for an *ample* numerical polarization of degree $2$, whereas the degree-$2$ quasi-polarized Coble moduli space is defined with a *nef* class of square $2$ [@DK13, §7], called an almost polarization in [@Ste91, §2]. The two conditions differ on the boundary of the cone of curves: $h=F_1+F_2$ with $F_1,F_2$ nef is nef and big on a Picard-general surface (@prop:coble-degree-two-space(1)) but the degenerate split $h=2F_1+R$ with $R$ a $(-2)$-curve is not ample [@DK13, §7]. The full arithmetic divisor $\Delta_2$ is not the base of the smooth moduli problem: @lem:d2-degree-two-base proves the actual classical period image and refutes all-points surjectivity.
5. **The compactification.** Both definitions are stated over the open base. Their extensions over the boundary, and which boundary strata are Coble, are not part of D2 and are not asserted.
:::

::: {.remark #rmk:d2-corrections title="What this section corrects"}

Five corrections to the earlier form of this section, each at its file and line in the commit that introduces this remark.

1. *The family is constructed, not declared.* @lem:d2-unpolarised-family and @lem:d2-local-system construct the chosen plane family and its local system. The group of this family is $\Gamma_\Co(B)$, not the universal group of @def:gamma-co-groups; the latter is computed by @thm:gamma-co-is-the-stack-monodromy.
2. *The labels are a torsor of stacks, not a principal bundle of coarse spaces.* The finite-cover statement, formerly introduced without proof, is @lem:d2-labelling-cover, which proves the torsor statement for the quotient stacks and records that the induced map of coarse spaces is not a covering.
3. *The degree-$2$ object is the Coble quasi-polarization.* The object retains the relative class $h_\Co$ of @def:coble-family-degree-two, with its fibre condition in @def:coble-polarization-classes. Its pullback is identified with the degree-two Enriques-lattice vector by @lem:d2-degree-two-polarization and the integral normalization in @thm:gamma-co-is-the-stack-monodromy. This is a lattice and boundary comparison, not a choice of an ample class on a second smooth Enriques quotient of the same K3 cover.
4. *Normalization is an arithmetic statement.* The degree-two arithmetic quotient normalizes $\Delta_2$, whereas the actual smooth classical polarized period locus is a proper open locus in that normalization. @lem:d2-degree-two-base identifies the exact image and constructs a point of the full divisor with no smooth lift. The chosen family base is not identified with the entire divisor.
5. *The map $B\to\bar B$ forgetting the order of the labels is a principal $S_{10}$-bundle of stacks.* @lem:d2-labelling-cover and @lem:d2-label-lift prove this and its fundamental-group sequence, not freeness on coarse spaces. Thus $\Gamma_\Co(B)=\Gamma_\Co(\bar B)\cap\ker\bar\rho$ and $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$. The projective image of the effective labelled family is full stable projective monodromy, with its integral sign still at issue (@thm:gamma-co-is-stable and @qst:gamma-co-sign-is-realised); the universal image is already the full positive group by the marked-family theorem.
:::

## Quotient-stack presentations and monodromy {#sec-quotient-stack-presentations}

Research#797 asks, as its items 3 and 4, for two statements: that the moduli stack of lattice-polarized $\mathrm{K3}$ surfaces is a quotient stack of the period domain, and that the monodromy of a local system on a stack is the quotient of its fundamental group that the exact sequence records. This section states both, checks the hypotheses against the numbered statements of the sources, and says where a source stops short.

### Item 3: the quotient-stack presentation

*The data.* Let $M$ be an even lattice of signature $(1,t)$ with $t\leq19$ and a primitive embedding $M\injects L$ into the $\mathrm{K3}$ lattice, and put $N=M^{\perp L}$, of signature $(2,19-t)$ [@Dol96, §3]. Let $\bD_M$ be the period domain of [@Dol96, §3], the set of positive oriented $2$-planes in $N_\RR$, which has two connected components; let $\Delta(N)=\theset{\delta\in N:\delta^2=-2}$ and let $\bD^\circ_M\definedas\bD_M\setminus\bigcup_{\delta\in\Delta(N)}H_\delta$ be the complement of the hyperplanes of the $(-2)$-vectors of $N$ [@Dol96, §3]. Write $\Orth(N)^*\definedas\ker\qty(\Orth(N)\to\Aut(A(N)))$ for the discriminant kernel [@Dol96, Prop. 3.3] and $\Orth(N)^{+,*}\definedas\Orth(N)^*\intersect\Orth^+(N)$ for the subgroup preserving the components of $\bD_M$.

::: {.proposition #prop:quotient-stack-of-periods title="The chamber-retaining and the corrected ample lattice-polarized quotients"}
Over complex spaces fix a primitive embedding of the hyperbolic lattice $M$ into the K3 lattice $L$, put $N=M^{\perp L}$, and let $K=\ker(\Orth(N)\to\Orth(A_N))$.

1. For the corrected lattice-polarization convention of [@AE25, Definitions 4.1–4.2, Theorem 4.7, Corollary 4.8 and Theorem 4.22], fix a very irrational positive vector $h\in M_\RR$ (in no proper rational hyperplane). On the locus where its image is ample, the marked space is $\bD_M^\circ$, and the unmarked-in-$L$ stack with the embedding of $M$ still specified is $[\bD_M^\circ/K]$. For the quasipolarized problem the quotient is instead the quotient of the marked quasipolarized space by $K$; its marked period fibres are the chambers described in Theorem 4.7. In general it is not $[\bD_M/K]$.
2. If $K$ exchanges the two period components, restriction gives the equivalent one-component presentation $[(\bD_M^\circ)^+/K^+]$ in the ample case. For an unpolarized analytic K3 surface the actual stack is $[N_{\mathrm{K3}}/\Orth(L)]$, with the full marked K3 space $N_{\mathrm{K3}}$, not the quotient of the period domain alone.
:::

::: {.proof}
The full markings extending a specified embedding of $M$ are a torsor under the subgroup of $\Orth(L)$ fixing $M$ pointwise. Restriction of this subgroup to $N$ is injective, and its image is exactly $K$ by unimodular gluing: fixing $M$ pointwise forces the identity on its discriminant group, and each such compatible isometry of $N$ extends uniquely. On the given embedding type the marked universal family of Alexeev--Engel, Theorem 4.7, trivializes this torsor locally. A family is thus an equivariant map from its marking torsor to the marked space; conversely one descends the universal marked family along such a torsor. This constructs the mutually inverse functors including arrows over arbitrary complex-space bases, and is the marking construction of their Theorem 4.22. The ample marked period map is an isomorphism by Corollary 4.8, not just an orbit bijection. The unmarked ample quotient retains the actual action of $K$, including elements acting trivially on projective periods.

In the quasipolarized case, transitivity of reflections on a marked period fibre does not identify the quotient stack with the period-domain quotient. At a period with an algebraic root $r\in N$, the reflection in $r$ fixes the period, belongs to $K$, and interchanges $r$ and $-r$. Exactly one of these root signs is effective on a projective K3, by Riemann--Roch and positivity of an ample class. Hence this isometry cannot be the action of an automorphism of that marked object. This is the missing inertia comparison in the former argument. The genuine quasipolarized quotient uses the marked chamber space, as in the cited theorem.

Restriction to one component is the elementary equivalence of torsor groupoids for a disjoint union of components on which the acting group is transitive. The same marking-torsor proof for the full K3 lattice uses the fine marked space of [@AEH24, §2B, Theorem 2.1]. It applies to the analytic K3 functor, not to a claimed algebraic moduli stack of all K3 surfaces over a mixed-characteristic base. A projective K3 with a $(-2)$-curve gives the same reflection obstruction to the unpolarized period-domain quotient. Strong Torelli identifies automorphisms with the Hodge isometries preserving the Kähler cone, not with all period stabilizers.
:::

::: {.proposition #prop:coble-quotient-presentation title="The corrected ample quotient for the Coble invariant lattice"}
For $M=S_\Co$ and $T=T_\Co$ use the primitive embedding of @prop:coble-period-domain.

1. The primitive embedding is unique up to isometry, by the existence and uniqueness hypotheses in [@Dol96, Prop. 5.1]: $t=10$, $l(A(M))=11$, and its $2$-primary discriminant form contains $q_{U(2)}$. Indeed in the diagonal basis of $M$ the classes $(e_0+e_1)/2$ and $(e_0+e_2)/2$ span this nondegenerate hyperbolic finite form.
2. With the very irrational vector convention in @prop:quotient-stack-of-periods, the actual ample $M$-polarized stack is $[(D^+\setminus Z_T)/\widetilde\Orth^+(T)]$, where $Z_T$ is the $(-2)$-arrangement. Its objects have actual covering involutions, not an extra choice of such an involution.
3. Without the ample-vector convention, the full invariant-marked cover stack retains more chamber information. Even fixing an ample-side chamber in $M_\RR$ for its marking does not make the period map injective on objects; see @thm:coble-chamber-stack-presentations(3).
4. Neither the ample quotient in (2) nor the effective plane-model space is the unmarked Coble stack or the degree-two numerical polarization stack. In particular one cannot deduce the universal unmarked VHS monodromy by this ample quotient.
:::

::: {.proof}
The finite quadratic form in (1) has two independent isotropic generators with pairing $1/2\bmod\ZZ$, as follows from the Gram matrix $\operatorname{diag}(2,-2,\ldots,-2)$; its orthogonal complement splits off by nondegeneracy. This supplies the required $2$-primary condition of Proposition 5.1.

For (2), the component-reversing reflection in the square-two generator of $T=\langle2\rangle\perp E_{10}(2)$ is in $K$, so apply @prop:quotient-stack-of-periods. The involution $\id_M\oplus(-\id_T)$ extends to $L$ because the discriminant groups are 2-elementary. It fixes the ample vector and the Hodge structure. Strong Torelli realizes it uniquely by an involution, and the invariant lattice is exactly $M$. The fixed-locus classification of type $(11,11,1)$, and the quotient construction of @thm:coble-period-surjectivity and @rmk:marked-coble-covers-after-huybrechts, give the actual Coble family. The involution is uniquely determined by its action on integral cohomology, so the same marking and descent construction works on families. Conversely a cover with such an embedding and the specified ample vector is an object of this corrected polarized functor. The positive-dimensional open ample chambers contain very irrational positive vectors; no rational vector is assumed to be ample in every fibre of the unmarked problem.

Claims (3) and (4) follow from the explicit chamber and inertia calculations in @thm:coble-chamber-stack-presentations below.
:::

### Item 4: monodromy from a local system on a stack

::: {.theorem #thm:monodromy-exact-sequence title="The monodromy sequence of a local system on a stack, and the covering it defines"}
Let $X$ be a pointed connected topological stack which is locally path connected and semilocally $1$-connected, in the sense of [@Noo05, Definition 18.2], and let $\bL$ be a local system of lattices (@def:local-system-of-lattices) on $X$ with fibre $T$ at $x$, with monodromy representation $\rho\colon\pi_1(X,x)\to\Aut(T)$ (@def:transport-and-monodromy). Put $\operatorname{Mon}(\bL)\definedas\rho\qty{\pi_1(X,x)}$ and $K_\bL\definedas\ker\rho$. Then:

1. The sequence
$$1\too K_\bL\too\pi_1(X,x)\too\operatorname{Mon}(\bL)\too1$$
is exact (@def:exact-complex).
2. By the Galois correspondence between coverings and $\pi_1$-sets [@Noo05, Theorem 18.19 and Corollary 18.20], the subgroup $K_\bL$ corresponds to a pointed connected covering $p\colon(\widetilde X,\tilde x)\to(X,x)$ of topological stacks in the sense of [@Noo05, Definition 18.10], with $p_*\pi_1(\widetilde X,\tilde x)=K_\bL$; its group of deck transformations is $\operatorname{Mon}(\bL)$, and $X$ is the quotient of $\widetilde X$ by that group.
:::

::: {.proof}
1. is the first isomorphism theorem for $\rho$.
2. Coverings of $X$ correspond to $\pi_1(X,x)$-sets by [@Noo05, Theorem 18.19], whose hypotheses are the local ones imposed; the transitive set $\pi_1(X,x)/K_\bL$, on which $\pi_1(X,x)$ acts through $\rho$, corresponds to a connected covering, and [@Noo05, Corollary 18.20] identifies the subgroup as $p_*\pi_1(\widetilde X,\tilde x)$ and supplies the universal cover. The deck transformations of a covering corresponding to a subgroup $K$ are the automorphisms of the $\pi_1$-set $\pi_1/K$, that is $N(K)/K$ by right translations; here $K=K_\bL$ is a kernel (@def:kernel-cokernel) and hence normal, so the deck group is $\pi_1(X,x)/K_\bL=\operatorname{Mon}(\bL)$ and the covering is Galois with that group, so $X$ is its quotient. The exact sequence is a corollary of Theorem 18.19 and is not stated in that paper.
:::

*The case the programme uses, per loop.* Let $\widetilde U$ be a connected manifold and $\Gamma$ a discrete group (@def:group) acting on it properly discontinuously with finite stabilizers, $U=\widetilde U/\Gamma$ the quotient orbifold (@def:orbifold-quotient-structure), $T$ a $\Gamma$-module whose structure $\varphi\colon\Gamma\to\Aut(T)$ is injective, and $\bT=(\widetilde U\times T)/\Gamma$ the equivariant system whose per-loop transport is @lem:orbifold-monodromy-of-a-nonfree-quotient. Then the transport of every loop is $\pi_1^{\mathrm{orb}}(U,\tilde x)\to\Aut(T)$, $(g,\widetilde\gamma)\mapsto\varphi(g)^{-1}$, with image $\varphi(\Gamma)=\Gamma$ and kernel $\pi_1(\widetilde U,\tilde x)$, so the exact sequence is
$$1\too\pi_1(\widetilde U,\tilde x)\too\pi_1^{\mathrm{orb}}(U,\tilde x)\too\Gamma\too1$$
(@lem:orbifold-monodromy-of-a-nonfree-quotient(1)--(2)). Applied with $\widetilde U=\bD(T_\Co)^+$ and $\Gamma=\widetilde\Orth^+(T_\Co)$ acting on $T_\Co$, this gives:

::: {.corollary #cor:monodromy-of-the-descended-local-system-on-f-s title="The tautological descended system on the target $F_S$ has monodromy group $\widetilde\Orth^+(T_\Co)$"}
Let $F_S=\qty[\widetilde\Orth^+(T_\Co)\backslash\bD(T_\Co)^+]$ be the full arithmetic target and equip it with the tautological local system descended from $\bD(T_\Co)^+\times T_\Co$. Its monodromy image is $\widetilde\Orth^+(T_\Co)$ and the kernel is $\pi_1(\bD(T_\Co)^+)$. On the complement of $Z_T$, its restriction is the universal anti-invariant system of the corrected ample invariant-polarized problem of @prop:coble-quotient-presentation(2). The component of the actual invariant-marked cover stack specified in @cor:coble-invariant-marking-monodromy has the same monodromy image, but retains its marked Kähler chambers; it is not identified with this full-domain target (@thm:coble-chamber-stack-presentations(3)). The unmarked and degree-two cover stacks instead have the actual presentations and restriction images of @thm:coble-chamber-stack-presentations(1)--(2).
:::

::: {.proof}
Apply @lem:orbifold-monodromy-of-a-nonfree-quotient with $\widetilde U=\bD(T_\Co)^+$, $\Gamma=\widetilde\Orth^+(T_\Co)$ and its faithful defining action on $T_\Co$. Its per-loop transport has image $\Gamma$ and kernel $\pi_1(\widetilde U)$; @thm:quotient-local-system-descent identifies this with the descended system. On the corrected ample locus, the marking-torsor construction in @prop:coble-quotient-presentation(2) identifies the constant marked system and its descent with the actual universal cohomology system. The path construction of @cor:coble-invariant-marking-monodromy proves the same image for its specified component of the actual invariant-marked problem. Equality of these images does not identify their moduli stacks: the chamber counterexample in @thm:coble-chamber-stack-presentations(3) and the nontrivial degree-two inertia kernel in its clause (2) give the precise obstructions.
:::

### Item 5: Torelli, and the route that supplies it

::: {.proposition #prop:torelli-for-the-coble-lattice title="Torelli in the form the presentation needs, and the route that supplies it"}
Use the full marked spaces of @thm:coble-atlas and the corrected ample invariant-polarization convention of @prop:coble-quotient-presentation. The transfer from K3 covers to their Coble quotients gives the following statements.

1. *Route (b), transfer along $X\to X/\iota$.* The coarse period theorem of [@DK13, Proposition 3.2] identifies the intrinsic classical Coble moduli space with an open subset of the quotient for $N=\langle2\rangle\oplus E_{10}(2)$. For all smooth covers, @thm:coble-torelli-for-pairs proves the needed transfer: a Hodge isometry intertwining the involutions can be adjusted by a sign and a Weyl element commuting with the involution to preserve the Kähler cones. Strong Torelli then gives an isomorphism of covers commuting with their involutions, and it descends to the Coble quotients. The analogous quotient argument in [@DK13, §5 and Theorem 5.2] treats the different lattice $U\oplus D_9$; the Coble claim uses the pair theorem just cited.
2. *Local Torelli.* On full marked Coble charts the period map is locally an analytic isomorphism onto $D^+\setminus Z_T$ [@AEH24, Lemmas 2.7--2.8; @AE25, Theorem 3.11]. The ample invariant-polarized marked problem of @prop:coble-quotient-presentation(2) is identified with that locus. Without this ample convention, an invariant-lattice marking alone need not determine the Kähler chamber (@thm:coble-chamber-stack-presentations(3)).
3. *Route (a) must use the singular boundary, not the smooth Enriques stack.* The Coble periods are the image of the $(-2)$-Heegner divisor of the Enriques period domain under the quotient by $\Orth(U\oplus E(2))$ [@DK13, the paragraph after Prop. 3.2], so a Torelli statement for smooth Enriques surfaces does not itself restrict to the Coble locus. The geometric boundary and its universal family are instead @thm:coble-equivariant-one-node-boundary, and the integral comparison with the actual degenerating Enriques-cover VHS is @thm:coble-boundary-integral-vhs. This does not turn the arithmetic period quotient into the boundary stack, nor give a restriction of the stable arithmetic quotient groupoid.
4. *Image and automorphisms.* The full marked smooth-cover image is exactly $D^+\setminus Z_T$ by @thm:coble-period-surjectivity; the classical image is $D_{\mathrm{cl}}$ by @lem:d2-degree-two-base(2). A root of $T_\Co$ becoming algebraic obstructs the covering involution, so surjectivity onto the whole $D^+$ is false. For a cover $(X,\iota)$, pullback identifies its automorphisms, with composition reversed, with the integral Hodge isometries of $H^2(X,\ZZ)$ commuting with $\iota^*$ and preserving the Kähler cone. The degree-two version further fixes $\tilde h$. These are the stabilizers in the actual marked-space quotients of @thm:coble-chamber-stack-presentations, not the stabilizers in $\Orth(T_\Co)$ of the period alone.
:::

::: {.proof}
For (1), use @thm:coble-torelli-for-pairs and the universal property of the finite quotient; the cited DK13 proposition has precisely the classical hypothesis. For (2), restrict local Torelli to the period preimage and then to the open $\rho$-marked locus, as in @rmk:marked-coble-covers-after-huybrechts; the ample identification is @prop:coble-quotient-presentation(2). For (3), the arithmetic mirror description is the paragraph after [@DK13, Proposition 3.2], while the two stated boundary theorems give the actual geometric comparison. For (4), the two cited image theorems prove necessity and realization on their exact loci. Strong Torelli [@AEH24, Theorem 2.1] identifies cone-preserving Hodge isometries with unique isomorphisms. Commutation on cohomology implies commutation with the involution by faithfulness of the K3 cohomology action, so these isomorphisms descend to the quotient surfaces. Preserving $\tilde h$ is equivalent to preserving the chosen quotient class by @prop:coble-relative-picard-cohomology(1). The arithmetic stabilizer can differ from this actual automorphism group: @thm:coble-chamber-stack-presentations exhibits infinite unpolarized inertia and a nontrivial degree-two inertia kernel.
:::

::: {.lemma #lem:coble-deformations-are-not-all-of-Def-S title="The smooth-boundary Coble deformation germ has codimension three"}
Let $\pi:X\to S$ be a complex Coble K3 cover with involution $\iota$, where $S=\Bl_{10}\PP^2$ and the unique branch curve $C\in|-2K_S|$ is smooth and rational. Then
$$
(\pi_*\Theta_X)^\iota=\Theta_S(-\log C),\qquad
0\to\Theta_S(-\log C)\to\Theta_S\to N_{C/S}\to0,
\qquad N_{C/S}\simeq\OO_{\PP^1}(-4).
$$
The resulting cohomology sequence is
$$
0\to H^1(X,\Theta_X)^\iota
 \to H^1(S,\Theta_S)
 \to H^1(C,N_{C/S})\to0.
$$
Its dimensions are $9,12,3$, respectively, and both $H^2(S,\Theta_S(-\log C))$ and $H^2(S,\Theta_S)$ vanish. The forgetful map from local smooth-branch pair deformations to surface deformations has injective differential. Its image is the smooth codimension-three local locus on which the anti-bicanonical section persists; after shrinking, its zero divisor remains a smooth connected branch and $|-K|$ remains empty.
:::

::: {.proof}
The logarithmic tangent identity and exact sequence are [@CS06a, §2, equation (2.1) and Propositions 2.1--2.2]. The hypotheses are a smooth double cover and a smooth branch divisor, as here. In local coordinates $z^2=f$, an invariant vector field descends exactly to a derivation preserving $(f)$; such a derivation lifts equivariantly. This proves the identity without a cotangent-pullback assertion.

The contraction $\Theta_X\simeq\Omega_X^1$ with the holomorphic two-form reverses the involution eigenspaces. Thus
$$
H^1(X,\Theta_X)^\iota\simeq H^{1,1}(X)^-
$$
has complex dimension $\operatorname{rank}T_\Co-2=9$. The invariant rank is eleven. Serre duality and $H^0(X,\Omega_X^1)=0$ give $H^2(X,\Theta_X)=0$. Finite pushforward and exactness of invariants in characteristic zero therefore give
$$
H^2(S,\Theta_S(-\log C))=0.
$$
Since $C^2=-4$, its normal bundle is $\OO_{\PP^1}(-4)$, with $h^0=0$, $h^1=3$ and $h^2=0$. The logarithmic long exact sequence gives the stated short exact sequence and $H^2(S,\Theta_S)=0$. It also gives $H^0(S,\Theta_S)=0$, since $H^0(\Theta_S(-\log C))=H^0(X,\Theta_X)^\iota=0$. Thus the local deformation germs of the pair and surface are unobstructed of dimensions nine and twelve. These tangent-space conclusions alone do not identify a scheme-theoretic image; we do that next.

Take a smooth versal surface-deformation chart $f:\mathcal S\to B$ at $S$ and put $L=\omega_f^{-2}$. Such projective charts exist locally: $H^2(\OO_S)=0$ lifts a chosen ample line, and sufficiently positive powers and their bases of sections lift by vanishing. At the central fibre,
$$
h^0(L)=1,\qquad h^2(L)=h^0(3K_S)=0,\qquad
\chi(L)=1+3K_S^2=-2,
$$
so $h^1(L)=3$. The perfect complex $Rf_*L$ commutes with derived base change by Stacks Project, Tag 0B91 [@stacks-0B91]. Cancel differential blocks invertible at the central point. On a neighborhood it is represented by $E^0\to E^1$ of ranks one and three, with zero central differential. Let $Z$ be the zero scheme of this differential. A section lifting the central generator is locally a generating section of $E^0$ killed by the differential, so it exists exactly on test bases factoring through $Z$.

The differential of these three equations is the obstruction to lifting the branch section. The sequence
$$
0\to\OO_S\to\OO_S(C)\to N_{C/S}\to0
$$
identifies $H^1(\OO_S(C))$ with $H^1(N_{C/S})$ because $H^1(\OO_S)=H^2(\OO_S)=0$. Under this identification, the section obstruction is the normal obstruction from the logarithmic tangent sequence: restricting differences of local lifts of the section gives the Čech cocycle for lifting its local defining equations. That map is surjective by the cohomology sequence above and versality. Hence $Z$ is smooth of codimension three.

On $Z$, evaluation supplies a relative effective Cartier divisor near the central fibre. The fibrewise Cartier criterion, properness and openness of smoothness retain a smooth connected branch after shrinking, while upper semicontinuity retains $h^0(-K)=0$. Conversely, in a local deformation of $(S,C)$, the line $\OO(C)\otimes\omega_f^2$ is trivial near the central fibre up to a base line: its central fibre is trivial and has no higher cohomology, so evaluation of its pushforward is an isomorphism after shrinking. Thus the local pair deformation is exactly the section-persistence locus $Z$. This is a local smooth-boundary statement; it does not identify a wider fibrewise Coble functor over arbitrary bases.
:::

### The transfer at the level of the stacks

The actual analytic cover-stack presentations, including their inertia, are proved in @thm:coble-chamber-stack-presentations. They quotient the full marked spaces with their Kähler chambers. The period morphisms below are bijective on the stated isomorphism classes, but are not equivalences with the arithmetic quotient stacks: the latter have finite period stabilizers, whereas unnodal unpolarized covers have infinite inertia, and even the numerical degree-two problem has the explicit inertia kernel proved there.

::: {.theorem #thm:coble-period-map-of-the-stack title="The actual period map, with its marking and inertia"}
1. The period map of an actual Coble cover is naturally a map to the arithmetic quotient stack using its anti-invariant marking torsor. For a fully cohomologically marked cover it is a map to $D^+\setminus Z_T$. The eleven invariant classes alone do not give a full marking or a map to an unquotiented period domain.
2. An integral Hodge isometry of covers preserving the labels and intertwining the involutions is induced by a unique isomorphism precisely when it preserves the Kähler cones. The actual unmarked and degree-two stack presentations, including inertia, are @thm:coble-chamber-stack-presentations. The arithmetic period map gives a bijection on isomorphism classes in those two problems, not an equivalence of groupoids.
3. On full marked analytic charts the period map is locally an isomorphism, by [@AEH24, Lemmas 2.7--2.8] and @thm:coble-atlas. Its descent uses the actual marking torsor. The ramification and nef labels of the degree-two problem give the marked subspace described in @thm:coble-chamber-stack-presentations(2).
4. In particular the periods of the actual smooth Coble covers fill $D^+\setminus Z_T$ up to marking, the classical locus is $D_{\mathrm{cl}}$ up to marking, and their degree-two versions have exactly the same respective loci, with the restricted group $H$ as in @lem:d2-degree-two-base. The effective labelled nodal-sextic period problem instead has the locus $A$ of that lemma. No arbitrary parameter space is thereby identified with one of these quotients.
:::

::: {.proof}
The anti-invariant lattice local system and its Hodge line define the asserted equivariant map on the marking torsor; descent of this map is functorial in pullback. Strong Torelli, with the Kähler cone retained, is [@AEH24, Theorem 2.1]; the quotient is recovered from the commuting involution as in @thm:coble-torelli-for-pairs. The point-level and local statements are @thm:coble-torelli-for-pairs, @thm:coble-degree-two-torelli and @thm:coble-atlas. The open loci and all-points assertions are exactly @lem:d2-degree-two-base(2), not an inference from the dimension of a chosen family.
:::

::: {.proposition #prop:coble-enriques-maps-and-the-vhs title="The geometric maps and the arithmetic Heegner restriction are different maps"}
1. For each of the three arithmetic Enriques groups $\Gamma$ of @def:gamma-co-groups, the embedding of domains $D(T_\Co)\to D(T_\En)$ in the mirror of $\delta$ induces the finite normalization of the Heegner divisor on arithmetic quotients by $R_\Gamma$ and $\Gamma$ (@thm:normalization). The map is not an open immersion of the smooth surface moduli stacks.
2. On the arithmetic quotient stack of the root hyperplane by its root-line stabilizer there is an anti-invariant lattice subsystem with fibre $\delta^\perp$, obtained from the equivariant constant lattice $T_\En$. Its action factors through the restricted stabilizer. This is a construction on arithmetic stacks, not a restriction of the universal smooth Enriques family to points outside its smooth period locus. The full-divisor assertion for actual smooth D2b is refuted by @lem:d2-degree-two-base(4).
3. Forgetting the surface quotient while retaining the involution gives the geometric map $(S,X\to S,\iota)\mapsto(X,\iota)$ to K3 surfaces with involution. Over complex spaces this is an equivalence onto the type $(11,11,1)$ problem, with inverse the relative quotient, by @thm:coble-chamber-stack-presentations(1). Forgetting the involution further gives a map to the unpolarized K3 stack, not an assertion of full faithfulness for that further map. The universal K3 cohomology local system pulls back along it, and the Coble local system is the integral kernel of $\iota^*+\id$ in that pullback.
4. No family of smooth K3 surfaces with a fibrewise involution over a connected base in characteristic different from two can have both a free-involution fibre and a nonfree-involution fibre. Thus the smooth involution functor with these two alternatives is a disjoint union of open and closed substacks, not a geometric boundary compactification of the Enriques stack.
:::

::: {.proof}
The primitive mirror embedding and restricted arithmetic group are those of @thm:normalization. Its stack-level restriction uses the subgroup preserving the line of $\delta$ (the sign on the line is immaterial to $\delta^\perp$). The constant lattice and its orthogonal subsystem are equivariant for that group, giving the indicated subsystem on the quotient. No geometric universal family over the full arithmetic quotient is needed for this argument. On the actual family the inverse quotient and its base change are proved in @rmk:marked-coble-covers-after-huybrechts; pullback of the universal cohomology and the integral kernel description commute with local trivialization. In particular the claimed comparison is not obtained by an inclusion into a stable arithmetic group that omits actual unmarked monodromy.

For (4), write $X\to B$ for the smooth proper family and $F$ for the fixed scheme. It is the equalizer of the involution and the identity, hence closed, proper and locally of finite presentation over $B$. It is smooth over $B$: in the infinitesimal lifting criterion for smoothness, take a square-zero extension with ideal $I$ of an affine test scheme and a fixed point over the closed subscheme. Locally a lift to $X$ exists by smoothness. Its difference from its involute belongs to the torsor of lifts under the pullback of $T_{X/B}\otimes I$. If $d$ is the displacement of that lift by the involution, then the linearized involution sends $d$ to $-d$. Translating the lift by $d/2$ makes it fixed. This proves local infinitesimal lifting for $F$, and finite presentation gives smoothness. The image of $F\to B$ is therefore open (smoothness) and closed (properness). The complement is the free locus. The same local argument holds for complex spaces.
:::

A genuine boundary construction connecting the two types must leave the smooth involution family problem; it is the singular family construction of @thm:coble-equivariant-one-node-boundary, whose global smoothing proof and not merely a root embedding or meridian computation establishes the degeneration.


The actual universal Enriques-cover VHS does have a boundary restriction, via the singular partial boundary of @thm:coble-equivariant-one-node-boundary: its meridional invariant extension restricts to the integral Coble VHS by @thm:coble-boundary-integral-vhs, also with the numerical label retained by @cor:coble-one-node-boundary-degree-two.


::: {.proposition #prop:coble-monodromy-is-the-marking-group title="The monodromy of a marking torsor and the different Coble groups"}
1. For a connected period locus $U$ on which an actual marked moduli space is isomorphic to $U$, the stack quotient $[U/G]$ has the marking torsor $U\to[U/G]$. The descended lattice system with faithful action of $G$ has image $G$ in its monodromy.
2. For the corrected ample invariant-polarized problem of @prop:coble-quotient-presentation(2), the locus is $D^+\setminus Z_T$ and the group is $\widetilde\Orth^+(T)$. The cover-retaining invariant-marked problem also has this monodromy image on the specified component by @cor:coble-invariant-marking-monodromy, without requiring its marked space to be the period locus.
3. The corresponding unmarked universal VHS has image $\Orth^+(T)$ and the numerical degree-two universal VHS has image $H$ by @thm:gamma-co-is-the-stack-monodromy. A monodromy image does not determine a marking groupoid: even for degree two the period map has nontrivial kernel on inertia.
4. The chosen families over $B$ and $\bar B$ are the families of @thm:gamma-co-is-stable. Their projective images are computed there, and the integral sign question for a chosen lift is separate. The deck automorphism of the cover-retaining stack induces $-\id_T$ on the local system; this is not a proof that a chosen effective parameter family has a loop with that transport.
:::

::: {.proof}
For (1), the quotient construction gives a representable covering torsor, even in the presence of stabilizers. Connectedness supplies paths from a point to every translate by $G$, hence surjectivity onto the deck group; the exact sequence is @thm:monodromy-exact-sequence. The equivariant lattice system is the local system classified by this representation. For (2), the ample complement is connected: locally finite complex hypersurfaces have real codimension two, and paths can be chosen avoiding them (as in @thm:gamma-co-is-the-stack-monodromy). The other claims use the actual fixed-chamber family loops of that theorem and the inertia computation of @thm:coble-chamber-stack-presentations, not a quotient of a conjecturally injective period map.
:::

::: {.lemma #lem:every-ample-m-polarized-k3-is-a-coble-cover title="Reconstruction from an actual invariant ample class"}
Let $M=S_\Co$ be primitively embedded in the Picard lattice of a K3 surface $X$, and assume that $M_\RR$ contains an ample class of $X$.
1. $\sigma=\id_M\oplus(-\id_T)$ extends integrally and is induced by a unique automorphism.
2. It is nonsymplectic with invariant lattice of type $(11,11,1)$ and fixed locus a smooth rational curve.
3. Its quotient is a Coble surface and the actual K3 double cover is recovered. A ten-nodal plane presentation is an additional condition, not a consequence of this reconstruction.
:::

::: {.proof}
The integral extension follows from the 2-elementary discriminant gluing. It is a Hodge isometry and fixes the given ample class; strong Torelli realizes it uniquely. The fixed-locus assertion uses the type classification in @thm:coble-period-surjectivity, not the Euler characteristic alone, and that theorem gives the quotient. The relative construction is @rmk:marked-coble-covers-after-huybrechts. In particular the mere absence of roots in the anti-invariant algebraic lattice does not say that every algebraic root lies in $M$, and does not prescribe the chamber of an arbitrarily marked surface.
:::

The full family and groupoid calculations distinguish the three cases in @prop:coble-monodromy-is-the-marking-group. In particular the central deck sign on a cover-retaining stack and the monodromy of a specified effective plane-model family are not interchangeable.

::: {.remark #rmk:gamma-co-orbifold-equality title="The stable monodromy conjecture for the unmarked stack is refuted"}
The assertion $\Gamma_\Co=\widetilde\Orth^+(T_\Co)$ for the actual universal stack is false, by @thm:gamma-co-is-the-stack-monodromy. The stable positive group is realized on the invariant-marked problem with the component specified in @cor:coble-invariant-marking-monodromy. The effective chosen plane-model lift has its own sign question.
:::

::: {.remark #rmk:is-iota-a-loop title="The deck automorphism and loops of a parameter family"}
An automorphism of a stack object defines a based stack loop, and the covering involution has transport $-\id_T$. Passing to an effective coarse parameter space loses this arrow. On the nonzero-equation torsor the scalar loop produces the sign, whereas this does not imply the sign occurs for a chosen lift on $B$ (@thm:gamma-co-is-stable and @prop:sign-is-a-loop-of-the-labelled-base).
:::

::: {.remark #rmk:findings-ii-iii-and-the-isotropy title="The chamber, period image and inertia are separate checks"}
The actual ample-vector condition is the one in @prop:quotient-stack-of-periods and @lem:every-ample-m-polarized-k3-is-a-coble-cover, not the assertion that the plane line class itself is ample. The actual smooth and classical period loci are those of @lem:d2-degree-two-base; their identification does not need a constructibility argument on the unmarked stack. The inertia comparison for the unmarked and degree-two stacks has the negative answer in @thm:coble-chamber-stack-presentations: even the degree-two period stack loses a nontrivial inertia subgroup. All these statements use the actual cover-retaining family and its markings.
:::

::: {.proposition #prop:d2a-family-is-pseudo-ample title="An invariant ample class on each actual D2a fibre; the plane line class is only nef and big"}
For the plane frame $j:M\hookrightarrow\Pic(X_b)$ of @lem:d2-local-system(2), the embedding is primitive, and the plane line class $e_0$ is nef and big, not ample. Nevertheless $j(M)$ contains an ample integral class on every fibre. The marked period alone does not determine the full Kähler chamber.
:::

::: {.proof}
Primitivity and the intersection matrix are @prop:coble-period-domain(1)--(2). The map $X_b\to S_b\to\PP^2$ is generically finite, so the pullback of the line is nef with square two, hence big; it pairs to zero with each of the ten exceptional pullback curves, so is not ample. Choose instead any ample line bundle on $S_b$, a projective surface. Its pullback under the finite double cover is ample, and lies in $j(M)$ by @lem:coble-invariant-lattice-in-families(1). In the connected labelled family, every invariant integral root remains algebraic; its effective sign is locally constant since a local invariant ample class has nonzero pairing with it. Thus the invariant ample classes all lie in the chamber determined by the chosen base fibre. This proves the invariant ample-vector condition, not the assertion that a prescribed very irrational vector of this chamber is ample on every special fibre. [@AE25, Definitions 4.1--4.2, Theorem 4.7, Corollary 4.8 and Remark 4.24] distinguish the corrected ample and quasipolarized moduli using such a vector from the Weyl-chamber definition of [@Dol96, Theorem 3.1]. The latter fibre formula is not available under the old chamber hypothesis. The mixed-root example of @thm:coble-chamber-stack-presentations(3) exhibits the failure in the Coble lattice.
:::

::: {.remark #rmk:where-the-sign-is-a-loop title="Deck inertia, equation loops, and the sign of the effective presentation"}
The deck transformation is an automorphism in the actual cover-retaining stack and acts as $-\id_T$. On the nonzero-equation base the scalar loop gives the same transport (@prop:sign-is-a-loop-of-the-labelled-base). These do not establish the sign for the specified resultant lift on the effective projective presentation: @lem:d2-vanishing-reflections distinguishes projective reflection transport from its integral lift, and @thm:gamma-co-is-stable(2)--(3) proves exactly the projective and cover-retaining images. The index on $B$ is one or two, as in @qst:gamma-co-sign-is-realised. The identity $-\id_T\in W(T_\Co)$ is a lattice statement and cannot be used to settle that index without first proving that the chosen integral representation contains those reflections.
:::

::: {.proposition #prop:the-coble-locus-in-the-period-domain title="Which pseudo-ample $M$-polarized $\mathrm{K3}$ surfaces are Coble covers, and why the bad locus is a closed analytic subset"}
Let $\bD=\bD(T_\Co)^+$, let $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$, and let
$$Z\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(H_\delta\intersect\bD),\qquad H_\delta=\theset{\pi\in\bD:\delta\perp\pi}.$$
Then:

1. $Z$ is a closed analytic subset of $\bD$, locally finite: every compact $K\subset\bD$ meets $H_\delta$ for only finitely many $\delta\in\Delta(T_\Co)$.
2. For $\pi\in\bD\sm Z$ the marked surface (@def:flower-pot-degeneration) $X_\pi$ is a labelled Coble cover.
3. For $\pi\in Z$ the marked surface $X_\pi$ is *not* a Coble cover: the class $\delta$ is algebraic of type $(1,1)$ on $X_\pi$ and $\sigma=\id_M\oplus(-\id_{T_\Co})$ acts on it as $-1$, so $\sigma$ is not an automorphism.
4. Hence the locus of periods realised by *some* Coble cover is exactly $\bD\sm Z$; it is open, and it is connected. This is a statement about the period domain. It is **not** a statement about the base $B$ of the D2a family, which is the complement of a strictly larger arrangement; see @rmk:two-arrangements-two-bases.
:::

::: {.proof}
1. *Local finiteness.* Let $K\subset\bD$ be compact. A period in $K$ is a positive $2$-plane, and the family of these is bounded; choose $\pi_0\in\bD$ and let $\beta$ be the positive definite form $\beta(x)=-(x,x)_{\pi_0^{\perp}}+(x,x)_{\pi_0}$ on $T_\Co\otimes\RR$. On the compact $K$ the forms $\beta_\pi$ obtained by replacing $\pi_0$ by $\pi$ are uniformly equivalent to $\beta$: there is $c>0$ with $c^{-1}\beta\le\beta_\pi\le c\beta$ for all $\pi\in K$. If $\delta\perp\pi$ then $\delta\in\pi^{\perp}$, so $\beta_\pi(\delta)=-|\delta|^2$ and the uniform equivalence gives $\beta(\delta)\le c\,\beta_\pi(\delta)=c\abs{\delta}^2$. Since $\Delta(T_\Co)$ is discrete in $T_\Co\otimes\RR$ and $\beta$ is positive definite, the set of $\delta$ with $\beta(\delta)$ bounded is finite. So only finitely many hyperplanes meet $K$, and $Z$ is closed and analytic.
2. This is @thm:coble-period-surjectivity: for $\pi\notin Z$ a marking with period $\pi$ exists for which $\sigma$ is induced by an involution, its fixed locus is one smooth rational curve, and the quotient is a Coble surface whose anti-bicanonical system is a single smooth curve, with $X$ as its double cover. The marking is one whose Kähler chamber meets $M\tensor\RR$ (@thm:coble-period-surjectivity(4)); a $(-2)$-class of $\pi^{\perp}$ need not lie in $M$, and the proof does not use that. Here *labelled* means that the surface carries the isometry $\restrictionof{\varphi^{-1}}{M}$ of $M$ onto its invariant lattice; the theorem does not show that the ten classes $e_1,\dots,e_{10}$ are the classes of exceptional curves of a plane model (@rmk:coble-period-surjectivity-sources).
3. If $\pi\in H_\delta$ then $\delta\in(\pi^{\perp}\intersect T_\Co)$ is of type $(1,1)$, hence algebraic on $X_\pi$; $\sigma$ acts on it as $-1$. An automorphism of a $\mathrm{K3}$ surface preserves the effective cone, but $\delta$ and $-\delta$ cannot both be effective for $\delta^2=-2$, so a $\sigma$ realising the isometry would send an effective class to an anti-effective one, which no automorphism does. So $\sigma$ is not an automorphism and $X_\pi$ is not a Coble cover.
4. is 2 and 3 together. Connectedness is the argument of @thm:gamma-co-is-full: $Z$ is a proper closed analytic subset, a ball minus a proper analytic subset is connected, and a path meeting $Z$ can be diverted inside such a ball.
:::

*The one input that is not a numbered statement.* Local finiteness in 1 is proved above from the discreteness of $T_\Co$ and the compactness of $K$, not cited; the same fact underlies the arrangement $\calH_T$ of [@YZZ25, Thm. 3.4], whose right-hand side is the complement of that arrangement in $\bD_T$. What is *not* claimed is that $Z$ is a finite union: it is countable, and it is closed because it is locally finite. That is what allows $\bD\sm Z$ to be open -- a countable union of closed sets need not be closed, and the local finiteness is doing the work.

::: {.theorem #thm:coble-period-surjectivity title="Every period off $Z$ is the period of a marked Coble cover"}
Fix a primitive embedding $M\oplus T_\Co\subset\lkt$ with $M=\generators{2}\oplus\generators{-2}^{\oplus10}$ and $T_\Co=M^{\perp\lkt}$ (@prop:coble-period-domain), and put
$$\sigma\definedas\id_M\oplus(-\id_{T_\Co})\in\Orth(\lkt),\qquad
\Omega\definedas\theset{[\omega]\in\PP(T_\Co\tensor\CC)\ :\ \omega^2=0,\ \omega\cdot\bar\omega>0},\qquad
Z_\Omega\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(\delta^{\perp}\intersect\Omega),$$
with $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$.

Let $\pi\in\Omega\sm Z_\Omega$. Then there are a $\mathrm{K3}$ surface $X$, a marking $\varphi\colon H^2(X,\ZZ)\iso\lkt$ with $\varphi_\CC\qty(H^{2,0}(X))=\pi$, and an involution $\iota$ of $X$ with $\iota^*=\varphi^{-1}\sigma\varphi$, such that:

1. $\iota$ is nonsymplectic, and $\Fix(\iota)$ is one smooth rational curve $R$.
2. $S\definedas X/\iota$ is a nonsingular projective rational surface. The quotient map $p\colon X\to S$ is the double cover branched along $C\definedas p(R)$, a smooth rational curve with $C^2=-4$, and $K_S^2=-1$.
3. $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{C}$. So $S$ is a Coble surface in the sense of [@DK13, §3] whose anti-bicanonical system is a single smooth curve, and $(S,\ p,\ \iota)$ is an object of $\mcM_\Co$ over a point (@def:coble-moduli-functor).

Moreover:

4. *(Which markings.)* Let $(X,\varphi)$ be any marked $\mathrm{K3}$ surface with period $\pi\in\Omega\sm Z_\Omega$, and let $\mathcal K_X$ be its Kähler cone. Then $\varphi^{-1}\sigma\varphi$ is induced by an automorphism of $X$ if and only if $\varphi(\mathcal K_X)\intersect\qty(M\tensor\RR)\neq\emptyset$. For every such $(X,\varphi)$ the conclusions 1--3 hold.
5. *(Necessity.)* If $(X,\iota)$ is a $\mathrm{K3}$ surface with an involution and $\varphi$ is a marking with $\iota^*=\varphi^{-1}\sigma\varphi$, then the period $\varphi_\CC\qty(H^{2,0}(X))$ lies in $\Omega\sm Z_\Omega$.

So the set of periods of marked Coble covers is exactly $\Omega\sm Z_\Omega$.
:::

::: {.proof}
*The involution of the lattice.* The group $\lkt/(M\oplus T_\Co)$ is a subgroup of $A_M\oplus A_{T_\Co}$, and both summands are $2$-elementary, so $\id_M\oplus(-\id_{T_\Co})$ acts on $A_M\oplus A_{T_\Co}$ as the identity and preserves $\lkt$. This is the involution of [@AN06, §2.3] and [@AE22, §2A].

*Step 1: a marked surface with period $\pi$ and a prescribed chamber.* The point $\pi$ lies in the period domain of $\lkt$, so by the surjectivity of the period map [@Huy16, Theorem 7.4.1] there is a marked $\mathrm{K3}$ surface $(X,\varphi_0)$ with period $\pi$. Put
$$N_\pi\definedas\pi^{\perp}\intersect\lkt,\qquad V_\pi\definedas\pi^{\perp}\intersect\qty(\lkt\tensor\RR),\qquad \Delta_\pi\definedas\theset{\delta\in N_\pi:\delta^2=-2}.$$
Then $\varphi_0(\operatorname{NS}(X))=N_\pi$ by the Lefschetz $(1,1)$-theorem [@AEH24, §2A], $\varphi_0\qty(H^{1,1}(X,\RR))=V_\pi$, and $V_\pi$ has signature $(1,19)$ [@AEH24, §2B]. The set of vectors of positive square in $V_\pi$ has two components $P_\pi$ and $-P_\pi$. A *chamber* is a connected component of $\qty(P_\pi\sqcup-P_\pi)\sm\bigcup_{\delta\in\Delta_\pi}\delta^{\perp}$ [@AEH24, §2B, (1)].

The image $\varphi_0(\mathcal K_X)$ is a chamber. Indeed, let $\mathcal C_X\subset H^{1,1}(X,\RR)$ be the positive cone. For a class $\delta\in\operatorname{NS}(X)$ with $\delta^2=-2$, one of $\pm\delta$ is effective by the Riemann--Roch theorem [@AN06, §2.3], so a Kähler class is nonzero on $\delta$; hence $\mathcal K_X$, which is connected, lies in one connected component $\mathcal C_0$ of $\mathcal C_X\sm\bigcup\delta^{\perp}$. For a smooth rational curve $E\subset X$ the class $[E]$ has square $-2$, so $\alpha\mapsto\alpha\cdot E$ has no zero on $\mathcal C_0$; it is positive on $\mathcal K_X\subseteq\mathcal C_0$, hence positive on $\mathcal C_0$. By the description of the Kähler cone [@Huy16, Theorem 8.5.2], $\mathcal C_0\subseteq\mathcal K_X$. So $\mathcal K_X=\mathcal C_0$.

Let $\mathcal C$ be any chamber. The Weyl group $W_X$, generated by the reflections in the classes of square $-2$ of $\operatorname{NS}(X)$, acts simply transitively on the set of chambers of $\mathcal C_X$ [@Huy16, Proposition 8.5.5], and $-\id$ exchanges $\mathcal C_X$ and $-\mathcal C_X$. So there are $w\in W_X$ and $\epsilon\in\theset{\pm1}$ with $\epsilon\,\varphi_0\qty(w(\mathcal K_X))=\mathcal C$. Put $\varphi\definedas\epsilon\,\varphi_0\circ w$. It is a marking of $X$ with $\varphi(\mathcal K_X)=\mathcal C$. Its period is $\pi$: each reflection of $W_X$ is the identity on $H^{2,0}(X)$ [@Huy16, §8.5.2], and $\epsilon$ acts trivially on $\PP(\lkt\tensor\CC)$.

*Step 2: a chamber that meets $M\tensor\RR$.* The space $M\tensor\RR$ lies in $V_\pi$, because $M\perp T_\Co$ and $\pi\in\PP(T_\Co\tensor\CC)$; it has signature $(1,10)$, so its set $P^M$ of vectors of positive square is open and nonempty in it. Let $\delta\in\Delta_\pi$. If $M\tensor\RR\subseteq\delta^{\perp}$, then $\delta\in M^{\perp\lkt}=T_\Co$, so $\delta\in\Delta(T_\Co)$ and $\delta\perp\pi$, that is $\pi\in Z_\Omega$, which is excluded. Hence $\delta^{\perp}\intersect\qty(M\tensor\RR)$ is a proper linear subspace of $M\tensor\RR$ for every $\delta\in\Delta_\pi$. The set $\Delta_\pi$ is countable, and a countable union of proper linear subspaces has empty interior. So there is $h\in P^M$ with $h\cdot\delta\neq0$ for all $\delta\in\Delta_\pi$, and $h$ lies in exactly one chamber $\mathcal C_h$.

This step uses only that no element of $\Delta_\pi$ lies in $T_\Co$. An element of $\Delta_\pi$ outside $M\cup T_\Co$ is allowed: its hyperplane meets $M\tensor\RR$ in a proper subspace and subdivides the chambers, and it does not obstruct the argument.

*Step 3: $\sigma$ is induced by an involution.* By step 1 take $\varphi$ with $\varphi(\mathcal K_X)=\mathcal C_h$, and put $\sigma_X\definedas\varphi^{-1}\sigma\varphi$. It is a Hodge isometry of $H^2(X,\ZZ)$, because $\sigma$ acts on $T_\Co\tensor\CC$ as $-1$ and so fixes the point $\pi$. The class $\kappa\definedas\varphi^{-1}(h)$ is a Kähler class, and $\sigma_X(\kappa)=\kappa$ because $h\in M\tensor\RR$. So $\sigma_X(\mathcal K_X)\intersect\mathcal K_X\neq\emptyset$, and by the global Torelli theorem [@Huy16, Theorem 7.5.3] there is a unique automorphism $\iota$ of $X$ with $\iota^*=\sigma_X$. Then $(\iota^2)^*=\id$, so $\iota^2=\id$ [@Huy16, Proposition 15.2.1], and $\iota\neq\id$. It acts on $H^{2,0}(X)$ as $-1$, so it is nonsymplectic.

*Step 4: the fixed locus.* The invariant lattice $H^2(X,\ZZ)^{\iota}=\varphi^{-1}(M)$ has rank $r=11$ and discriminant group $(\ZZ/2)^{11}$, so $a=11$. Since $(r,a)$ is neither $(10,8)$ nor $(10,10)$, the fixed locus is $C_g+E_1+\dots+E_k$, a disjoint union of a nonsingular curve of genus $g=(22-r-a)/2$ and $k=(r-a)/2$ nonsingular rational curves [@AN06, §2.3; @AE22, §2A, (1)]. Here $g=0$ and $k=0$: the fixed locus is one smooth rational curve $R$. This is 1.

*Step 5: the quotient.* The pair $\qty(S=X/\iota,\ C=p(R))$ is a right DPN pair [@AN06, §2.1]: $S$ is a nonsingular projective surface with $q(S)=0$, and $C\in\abs{-2K_S}$ is nonsingular [@AN06, Definition 2.1]; since $C\neq\emptyset$, $S$ is rational [@AN06, §2.1]; and $p$ is a double cover branched along $C$, given by a line bundle $L^{-1}$ on $S$ with $L^{-2}\cong\OO_S(C)$ and $p^*L^{-1}\sim R$ [@AN06, §2.1]. The Picard group of a rational surface has no torsion, so $L^{-1}=-K_S$: $p$ is the double cover branched along $C$ defined by $-K_S$, and $p^*(-K_S)\sim R$. The map $p$ restricts to an isomorphism $R\to C$, so $C$ is a smooth rational curve. From $p^*C=2R$, $(p^*C)^2=2C^2$ and $R^2=-2$ one gets $C^2=-4$, and $C\sim-2K_S$ gives $K_S^2=-1$. This is 2.

*Step 6: the anti-canonical systems.* Pullback of sections is an injection $H^0\qty(S,\OO_S(C))\injects H^0\qty(X,\OO_X(2R))$. Let $D\in\abs{2R}$. Then $D\cdot R=-4<0$, so $R$ is a component of $D$; and $(D-R)\cdot R=-2<0$, so $R$ is a component of $D-R$; then $D-2R$ is effective and linearly equivalent to $0$, so $D=2R$. Hence $h^0\qty(X,\OO_X(2R))=1$, so $h^0\qty(S,\OO_S(-2K_S))=1$ and $\abs{-2K_S}=\theset{C}$. If $D'\in\abs{-K_S}$, then $2D'\in\abs{-2K_S}$, so $2D'=C$; this is impossible because $C$ is reduced. Hence $\abs{-K_S}=\emptyset$. So $S$ is a nonsingular projective rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}\neq\emptyset$, which is the definition of a Coble surface [@DK13, §3], and $\abs{-2K_S}$ is the single smooth curve $C$. The triple $(S,p,\iota)$ meets the three clauses of @def:coble-moduli-functor over a point: $p$ is the double cover branched along $C$ defined by $-K_S$, and $\iota$ is its covering involution. This is 3.

*Proof of 4.* If $\varphi(\mathcal K_X)$ contains a point $h\in M\tensor\RR$, then step 3 applies to this $\varphi$ and gives $\iota$; steps 4--6 use only $\iota^*=\varphi^{-1}\sigma\varphi$. Conversely, let $\varphi^{-1}\sigma\varphi=\iota^*$ for an automorphism $\iota$, and let $\kappa\in\mathcal K_X$. An automorphism preserves the Kähler cone, which is convex, so $\kappa+\iota^*\kappa\in\mathcal K_X$; this class is $\iota^*$-invariant, so $\varphi(\kappa+\iota^*\kappa)$ is $\sigma$-invariant and lies in $M\tensor\RR$.

*Proof of 5.* Let $\delta\in\Delta(T_\Co)$ be orthogonal to the period. Then $\varphi^{-1}(\delta)\in\operatorname{NS}(X)$ has square $-2$, so one of $\pm\varphi^{-1}(\delta)$ is effective, and $\iota^*$ maps it to its negative. An automorphism maps effective classes to effective classes, and a nonzero class and its negative are not both effective, because a Kähler class is positive on every effective class. So no such $\delta$ exists [@AN06, §2.3].
:::

So $\Omega$ is the set $\Omega_{T_\Co}$ of @def:type-iv-period-domain, with both components, and the $Z$ of @prop:the-coble-locus-in-the-period-domain is $Z_\Omega\intersect\bD(T_\Co)^+$.


::: {.remark #rmk:coble-period-surjectivity-sources title="What the sources give for the surjectivity onto $\bD\sm Z$, and what the theorem does not state"}
- *The same statement for a general isometry.* For an isometry $\rho$ of finite order of $\lkt$, [@AEH24, Lemma 2.6] states that a marking of a surface with period $x$ is a $\rho$-marking if and only if $x\in\mathbb D_\rho\sm\Delta_\rho$ and the image of the marking contains an ample class in the invariant lattice, and its proof shows that for each $x\in\mathbb D_\rho\sm\Delta_\rho$ a chamber that meets the invariant lattice exists. For $\rho=\sigma$ the domain $\mathbb D_\rho$ is $\Omega$ and the discriminant $\Delta_\rho$ of [@AEH24, Definition 2.5], taken over the roots of the orthogonal complement of the invariant lattice, is $Z_\Omega$. Steps 1--3 above are that proof, with each input referred to a numbered statement of [@Huy16]. For involutions the statement is also the sentence of [@AN06, §2.3] that lifts the lattice involution to the surface by the global Torelli theorem when the orthogonal complement of $S$ in the Picard lattice has no element of square $-2$.
- *The quotient type.* The fixed locus and the rationality of the quotient for the invariants $(r,a,\delta)=(11,11,1)$ are Nikulin's classification as stated in [@AN06, §2.1, §2.3] and [@AE22, §2A]. Step 6 is proved here.
- *What [@DK13] gives.* [@DK13, Prop. 3.2] states that the moduli space of the classical Coble surfaces is isomorphic to an open subset of $\mathcal D(N)/\Orth(N)$. It does not say which open subset, and the source restricts itself to the blow-ups of the ten nodes of a plane sextic [@DK13, §3]. It does not give @thm:coble-period-surjectivity.
- *No lattice-polarized period theorem is used.* The proof uses neither [@Dol96, Thm. 3.1] nor a pseudo-ample polarization. [@AEH24, Remark 2.10] records that [@Dol96, Thm. 3.1] is false as stated.
- *What the theorem does not state.* It does not state that $S$ is the blow-up of $\PP^2$ at the ten nodes of an irreducible sextic. @def:coble-moduli-functor does not ask for a plane model, so the theorem needs none. Every surface of clause 3 has one: it is the blow-up of $\PP^2$ at ten points carrying double points of an irreducible rational sextic (@thm:coble-smooth-antibicanonical-is-a-plane-blowup). The ten double points are ten distinct nodes for the objects of an open dense substack, and not for all objects (@thm:coble-classical-substack-is-open-dense-and-proper).
- *It does not state that the marking is unique.* By clause 4 the marked surfaces over $\pi$ that carry the involution correspond to the chambers that meet $M\tensor\RR$; there is more than one.
:::

::: {.remark #rmk:two-arrangements-two-bases title="Two arrangements, two objects: the Coble locus in the period domain, and the base of the D2a family"}
@prop:the-coble-locus-in-the-period-domain and @lem:d2-vanishing-reflections(2) are both true and are about different things, and the difference is recorded by the volume itself.

- *The Coble locus.* $Z$ is the union of the hyperplanes of the $(-2)$-vectors **of $T_\Co$** (@prop:the-coble-locus-in-the-period-domain). Its complement is the set of periods realised by some Coble cover, because the criterion for the marking's involution to be an automorphism is that no $(-2)$-class of $T_\Co$ become algebraic.
- *The base of the family.* The arrangement of the D2a family, $\calH_T$, is strictly larger: its components are the $\gamma^{\perp}$ for the classes $\gamma$ with $\gamma^2\in\set{0,-4,-6,-8}$ of @lem:d2-arrangement-classes, and the components of $\calH_T$ are the divisors along which a member degenerates (@lem:d2-vanishing-reflections(2)). So $B$ is *not* the complement of $Z$; the page already records the weaker and correct statement, that @lem:d2a-family-is-yzz gives $B$ as the labelled moduli space of the family and @lem:d2a-period-map gives its classifying map into $\bD(T_\Co)/\Gamma_\Co$, with $\calH_T$ not identified with a locus in the period domain independently of the family.

So the D2a base $B$ is **not** all of $\bD\sm Z$ modulo $\Gamma_\Co$: it is the complement of the larger arrangement, and it is a proper open subset of the Coble locus as soon as $Z\neq\calH_T$, which is what @lem:d2-arrangement-classes shows. The passage from a plane presentation to the universal stack cannot be inferred from either arrangement being closed.

*Why $Z$ is closed.* The argument is the one in the proof of @prop:the-coble-locus-in-the-period-domain, and its mechanism is the proper discontinuity of the lattice action rather than a compactness count: $\Orth(T_\Co)$ acts properly discontinuously on $\bD(T_\Co)$, so every compact set meets only finitely many of the hyperplanes $H_\delta$ with $\delta\in\Delta(T_\Co)$; the union is therefore locally finite, and a locally finite union of closed analytic subsets is closed analytic. What is *not* used, and would be false, is that the union is finite: it is countable, and it is closed only because it is locally finite.
:::

*The index of the labelled presentation.* The specified effective family has index one or two in $\widetilde\Orth^+(T_\Co)$ by @thm:gamma-co-is-stable(2); the sign question @qst:gamma-co-sign-is-realised remains. This is distinct from the invariant-marked image and the full unmarked image computed in @cor:coble-invariant-marking-monodromy and @thm:gamma-co-is-the-stack-monodromy.

::: {.remark #rmk:the-two-steps-and-where-they-fail title="Period surjectivity and the distinction between a marking torsor and a period quotient"}
The surjectivity step is @thm:coble-period-surjectivity: each period outside the anti-invariant root arrangement is realized by a full marked cover with an invariant ample chamber. The classical ten-distinct-node locus is a further open condition (@thm:coble-classical-substack-is-open-dense-and-proper); a plane model with the eleven specified classes is not part of the unmarked moduli object.

A period map that is bijective on isomorphism classes need not be an equivalence of stacks. In particular the unmarked stack has infinite inertia at unnodal objects, and even the degree-two stack has an inertia kernel for its map to the arithmetic quotient (@thm:coble-chamber-stack-presentations). The marking torsor used to compute monodromy is the sheaf of full cohomology markings of the actual families, not the period domain. The Picard-general marked paths in @thm:gamma-co-is-the-stack-monodromy realize all of the ambient restriction image. The precise covering defined by the anti-invariant local system is @thm:coble-vhs-marking-cover. The separate problem of integral transport for the chosen effective plane-presentation family is @qst:gamma-co-sign-is-realised.
:::

::: {.remark #rmk:which-coble-surfaces-have-a-plane-model title="Which Coble surfaces are blow-ups of the ten nodes of a plane sextic: the functor's class, and the wider class it is not"}
The reconstruction that @rmk:the-two-steps-and-where-they-fail needs is @thm:coble-smooth-antibicanonical-is-a-plane-blowup: every object of @def:coble-moduli-functor is a blow-up of $\PP^2$ at ten double points of an irreducible rational sextic. What this remark records is that this is a theorem about the functor's class and not about the whole class of Coble surfaces, which is where the earlier doubt about it came from.

There are three surface classes here.

- In the traditional definition [@DZ99, Introduction], a Coble surface is a nonsingular projective rational surface $S$ with $|-K_S|=\varnothing$ and $|-2K_S|\ne\varnothing$.
- The intrinsic surface functor $\mathcal C$ of @def:coble-surface-family restricts to a unique smooth connected anti-bicanonical member and imposes its relative base-change condition in families. The cover functor $\mathcal K$ of @def:coble-moduli-functor adds an actual double cover and its involution.
- The classical locus further requires a plane presentation with ten distinct ordinary nodes. @def:coble-family-unpolarized owns the D2a presentation families on that locus, not the traditional definition. Choosing a plane model or an ordering of its nodes is additional data.

Both restrictions are strict. [@DZ99, Proposition 4.8] supplies traditional Coble surfaces with $h^0(-2K_S)\ge7$; [@DZ99, Theorem 4.7] proves that they admit no birational morphism to $\PP^2$. They are outside $\mathcal C$, whose geometric fibres have $h^0(-2K_S)=1$. The non-classical objects of $\mathcal C$ are exhibited in @thm:coble-classical-substack-is-open-dense-and-proper.

The elliptic/rational distinction of [@DZ99, §2.1 and Definition 2.9] uses the mobile part of $|-2K_S+2E|$ for a specified $(-1)$-curve $E$, or equivalently the anti-bicanonical system after contracting $E$. It is not a distinction using only the mobile part of $|-2K_S|$. The same surface may have different types for different $E$. Separately, [@DZ99, Example 6.10] gives a minimal Coble surface of Halphen type with infinitely many automorphism orbits of $(-1)$-curves; it does not change the three moduli conditions above.

So step 1 of @rmk:the-two-steps-and-where-they-fail produces an object of the functor for every period in $\bD\sm Z$ (@thm:coble-period-surjectivity). Each of these objects has a plane model, by @thm:coble-smooth-antibicanonical-is-a-plane-blowup: it is the blow-up of $\PP^2$ at ten double points of an irreducible rational sextic, which are ten distinct nodes exactly for the classical objects, an open dense substack (@thm:coble-classical-substack-is-open-dense-and-proper). The period map of the D2a family reaches the classical members.

*The log Enriques comparison.* [@DZ99, Proposition 6.4(1)] describes the minimal resolutions of rational log Enriques surfaces of index two as Coble surfaces with a unique reduced anti-bicanonical divisor, each connected component of which is a single $(-4)$-curve or a chain with end self-intersections $-3$ and any intervening self-intersections $-2$; it also gives the converse. The statement does not impose one connected component or exactly two intervening curves. For the surfaces of $\mathcal C$, the divisor is one smooth $(-4)$-curve, so contracting it gives the single-$\tfrac14(1,1)$ boundary surface constructed in @thm:coble-equivariant-one-node-boundary. This identifies a contraction, not a plane presentation. The latter is proved in @thm:coble-smooth-antibicanonical-is-a-plane-blowup, using [@DZ99, Theorem 4.3] after establishing elliptic type with respect to a $(-1)$-curve. Its ten double-point centres need not be distinct nodes (@ex:coble-sextics-with-an-a15-point).

:::

::: {.lemma #lem:every-object-of-the-functor-is-labellable title="Every object of the functor carries a marking of $M$, and $\iota$ preserves it"}
Let $(S,X\xrightarrow{\pi}S,\iota)$ be an object of @def:coble-moduli-functor; by definition its unique anti-bicanonical curve is smooth and connected. Then its invariant lattice $H^2(X,\ZZ)^\iota$ is isometric to $M=S_\Co=\generators{2}\oplus\generators{-2}^{\oplus10}$. Each invariant marking $\psi\colon M\iso H^2(X,\ZZ)^\iota$ is fixed by $\iota$. Such a marking does not specify a plane model. For a disconnected smooth branch divisor with $n$ components the rank would instead be $10+n$ by the fixed-locus formula, so the connectedness hypothesis in the defining functor is essential.
:::

::: {.proof}
The fixed locus of $\iota$ is the ramification curve on $X$, which maps isomorphically to the smooth rational branch curve $C\subset S$, so $\chi(\Fix\iota)=2$; the Lefschetz count $\chi(\Fix\iota)=2\rank H^2(X,\ZZ)^{\iota}-20$ gives rank $11$. The invariant lattice of a nonsymplectic involution is even and $2$-elementary, of signature $(1,10)$ here, and its discriminant form is that of the $(-1)$-eigenspace with the sign reversed; by Nikulin's classification of $2$-elementary lattices [@Nik80, Thm. 3.6.2] the invariants $(\delta;t_+,t_-,a)=(1;1,10,11)$ determine it, and the lattice with those invariants is $\generators{2}\oplus\generators{-2}^{\oplus10}=M$ (@prop:coble-invariant-lattice, @prop:coble-period-domain(1)). A marking is an isometry onto that lattice, and it exists because the two lattices are isometric. Finally $\iota$ acts as $+\id$ on its own invariant lattice, so it preserves every marking of it.
:::

::: {.theorem #thm:gamma-co-labelled-equality title="The invariant-marked monodromy on the Picard-general locus"}
Take the component of the invariant-marked stack containing the base object of @cor:coble-invariant-marking-monodromy. The same stable positive group $\widetilde\Orth^+(T_\Co)$ is realized by loops through Picard-general objects, also when the periods are required to have projective stabilizer trivial in $\Orth^+(T_\Co)$. The arithmetic period stack on that latter locus has inertia $\{\pm\id_T\}$; this assertion about inertia does not imply a global period-stack equivalence for the invariant-marked problem.
:::

::: {.proof}
In the fixed-chamber construction of @thm:gamma-co-is-the-stack-monodromy, omit in addition the countably many fixed loci of the nonscalar elements of $\Orth^+(T_\Co)$ on projective periods. Each is proper analytic, since the irreducible period quadric spans $T_\CC$ and cannot be contained in the finite union of proper eigenspaces of a nonscalar linear map. The complement of these and the Picard-jump hyperplanes remains path connected by the two-segment measure-zero argument in that theorem. It is invariant under the orthogonal group. For any stable positive isometry use the lift acting as the identity on $M$; it preserves the selected chamber and hence gives the required endpoint marking change and loop. The upper inclusion follows from unimodular gluing and period orientation. At a Picard-general object an automorphism fixing $M$ and fixing the projective period has action $\pm\id_T$ on $T$, and both actions are realized (identity and deck). Since the full cohomology action is faithful, these are the only such automorphisms. The path-connected locus used here need not be open, and the argument does not identify an invariant-marked stack with an arithmetic quotient on any larger locus. The mixed-root counterexample in @thm:coble-chamber-stack-presentations(3) shows why invariant chamber data alone do not suffice for such an identification.
:::

::: {.proposition #prop:the-generic-locus-sees-the-whole-group title="Removing a positive-codimension analytic subset preserves surjectivity on stack fundamental groups"}
Let $\mathcal X$ be a connected analytic stack with an étale presentation by a smooth analytic manifold $N$, with locally biholomorphic source and target maps on its arrow space. Let $\mathcal V\subseteq\mathcal X$ be open and suppose that the complement in $N$ of its inverse image is a proper closed analytic subset of positive codimension on each component. For a basepoint in $\mathcal V$, $\pi_1(\mathcal V)\to\pi_1(\mathcal X)$ is surjective.
:::

::: {.proof}
Use the groupoid path description @lem:g-paths-exhaust-the-fundamental-groupoid. Represent a loop by finitely many paths in $N$ and arrows at the junctions; choose small coordinate neighborhoods of the path endpoints and local bisections through the arrows. Move each intermediate junction off the closed analytic subset, using the corresponding bisection to move its partner. This is possible because the inverse image of the open substack is saturated and dense in every such coordinate neighborhood. Keep the basepoint fixed. Subdivide the original paths into finitely many coordinate balls, move the subdivision points into the same dense open set, and join the moved points within the complements in those balls. These complements are path connected by the real-codimension-two argument of @thm:gamma-co-is-the-stack-monodromy. The original and replaced paths with the short endpoint motions are homotopic in the coordinate balls, which are contractible; the bisections give the compatible arrow motions at their ends. Concatenation gives a stack homotopy rel basepoint. The resulting loop lies entirely in $\mathcal V$, as required. Pullback of a local system along the inclusion therefore has the same monodromy image as the original. This result uses the analytic charts, not the étale fundamental group purity theorem for schemes.
:::

::: {.lemma #lem:the-special-isotropy-locus-is-proper title="The special projective period stabilizer locus is proper closed analytic"}
For $G=\Orth^+(T_\Co)$ or its stable positive subgroup acting on $D^+$, the locus
$$
Z_{\mathrm{sp}}=\bigcup_{g\in G\setminus\{\pm\id\}}\operatorname{Fix}(g)
$$
of periods whose stabilizer exceeds the scalar sign is a proper closed analytic subset of positive codimension.
:::

::: {.proof}
The fixed locus of each nonscalar element is proper analytic: the irreducible period quadric spans $T_\CC$, and cannot be contained in a finite union of proper eigenspaces. The integral orthogonal group acts properly discontinuously, since the domain is the homogeneous space of oriented positive two-planes with compact stabilizers; compact subsets meet only finitely many fixed loci. The union is locally finite, hence closed analytic and proper. This statement concerns the arithmetic stabilizer, not the automorphism group of an actual cover. The latter is determined by strong Torelli with its Kähler chamber and can have a kernel on $T$ (@thm:coble-chamber-stack-presentations).
:::

::: {.theorem #thm:gamma-co-is-the-stack-monodromy title="Universal monodromy of the K3 cover stacks"}

Let $\mathcal K^{\mathrm{an}}=\mcM_\Co$ be the K3 cover stack of @def:coble-moduli-functor and $\mathcal K_2^{\mathrm{an},\mathrm{cl}}=\mcM_{\Co,2}$ its classical degree-two version of @def:coble-family-degree-two. The latter retains a relative Picard section $h$ and its pullback $\tilde h$, equivalently the cohomology section by @prop:coble-relative-picard-cohomology(1). Use the universal anti-invariant integral local system $\bT$ and its geometric monodromy groups of @def:gamma-co-groups. Then, in compatible markings,
$$
\Gamma_\Co=\Orth^+(T_\Co),\qquad
\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co).
$$
The first equality holds also on the classical open substack. In particular the universal group on $\mathcal K^{\mathrm{an}}$ is not the stable positive group. The monodromy group of a particular plane-model presentation need not equal the monodromy group of the stack. No equivalence of either stack with a quotient of the period domain by its monodromy image is asserted.
:::

::: {.proof}

**The genuine marked families.** Put $M=S_\Co$, $T=T_\Co$, and fix the involution $\rho=\id_M\oplus(-\id_T)$ of the unimodular K3 lattice $\Lambda$. Its two eigensublattices are primitive; the notation denotes the extension to $\Lambda$ through their discriminant gluing. By [@AEH24, Definition 2.2 and Lemmas 2.7--2.8, manuscript pp. 4--6] and [@AE25, Theorem 3.11], the fine analytic space $M_\rho$ represents marked K3 families with an actual automorphism over the base, its period map is locally an analytic isomorphism, and over a period $x$ its points correspond to the Kähler chambers meeting the invariant lattice. These are statements about marked families, not a separated period quotient. Here $\rho$ has order two, $M$ has signature $(1,10)$ and $T$ has signature $(2,9)$, so the relevant domain is the type IV domain with the anti-invariant root arrangement removed. The fibrewise quotient is the Coble surface by @thm:coble-period-surjectivity(1)--(4); its relative quotient, multiplication and deck involution over small analytic charts are constructed in @rmk:marked-coble-covers-after-huybrechts. In particular, these are actual objects of the cover-retaining stack, not a choice of cover reconstructed from a coarse period point.

On a classical fibre the pullback identifies $\Pic(S)(2)$ integrally with $M$, by @lem:coble-invariant-lattice-in-families(1). On any sufficiently small marked chart about a classical object this identification persists: pullback is a morphism of the two integral cohomology local systems, constant in local frames, and is an isomorphism at the central fibre. For a general Coble fibre the same integral assertion follows from injectivity, equality of ranks and equality of the absolute determinants, since $\Pic(S)$ is the unimodular rank-eleven lattice of a rational surface with $K_S^2=-1$ and $M$ has determinant of absolute value $2^{11}$.

The local family of quotients is projective after shrinking about a fibre: an ample class of the rational central surface extends to a line bundle on the family. Indeed the higher structure-sheaf cohomology of each rational surface vanishes, and proper smooth base change for coherent cohomology, followed by Leray over a small contractible Stein chart, gives $H^2(S_{\rm chart},\mathcal O)=0$. The exponential sequence and the differentiable local trivialization lift the integral class to a line bundle. Relative ampleness is open and gives a local projective morphism. Thus the marked charts are allowed even for the projective-family definition of D2a. Over such a chart the branch half-line bundle is locally the anticanonical one, as in @rmk:marked-coble-covers-after-huybrechts. We use this local original-object description of the stack; we do not require the globally prescribed half-line bundle of the nonstack prestack to descend over arbitrary bases.

**A path-connected locus with fixed chamber.** Write $D^+$ for one period component and put
$$
U=\{x\in D^+:\Lambda\cap x^\perp=M\}.
$$
Its complement is a countable union of proper complex analytic hyperplanes intersected with $D^+$. Indeed for a lattice vector outside the primitive $M$, the rational projection to $T$ is nonzero, and the type IV domain spans $T_\CC$. Each such intersection has real codimension at least two. The complement is dense and path connected, even though it need not be open. For the path assertion, in a convex real coordinate ball in the complex manifold, each proper analytic subset is a countable union of smooth strata of dimension at most $2\dim_\CC D^+-2$. For a fixed endpoint outside those subsets, the possible second endpoints of a segment passing through one stratum lie in the radial cone over that stratum, of measure zero: it is covered by countably many images of locally Lipschitz parametrizations with at most $2\dim_\CC D^+-1$ real parameters. Thus two points outside the subsets in the ball can be joined by two segments through an intermediate point outside the two countable unions of bad cones. Chains of overlapping balls in the connected domain give the assertion globally, with intermediate points chosen in the dense complement.

Choose a chamber $C$ of the positive cone of $M_\RR$ cut by its roots of square $-2$, and choose an integral ample-side vector $a$ in its interior. At every $x\in U$, all algebraic roots belong to $M$. The Kähler chamber of the full real $(1,1)$ space containing $a$ is determined by the positive component and the signs on these roots. It intersects $M_\RR$ in $C$. The chamber description in [@AEH24, §2B, Lemma 2.7] gives precisely one marked point over $x$ with this chamber, and its involution is $\rho$ because $a$ is invariant. Write $s_C(x)$ for that point. This section over $U$ is continuous: at any of its points take a local fine-moduli chart on which the period map is an isomorphism and the fixed class $a$ stays ample. Such a chart exists by the local extension of the corresponding ample quotient class just proved, and openness of ampleness. Restricted to $U$, its inverse period map is $s_C$ by chamber uniqueness. All fibres over $U$ are classical by @thm:coble-classical-substack-is-open-dense-and-proper(1), since their anti-invariant Picard lattice vanishes. Its assertion (2) lets us shrink the local charts to actual classical objects.

**Realizing the unpolarized group.** Let $g\in\Orth^+(T)$. The discriminant gluing of $\Lambda$ identifies $A_M$ with $A_T$ by an anti-isometry. The reduction $\Orth(M)\to\Orth(q_M)$ is onto by [Nikulin, *Integral symmetric bilinear forms and some of their applications*, Theorem 3.6.3, printed p. 144](https://www.mathnet.ru/eng/im1677) ([@Nik80], @thm:two-elementary-surjectivity): $M$ is indefinite, even, and 2-elementary. Choose a compatible isometry of $M$, and extend it with $g$ through the gluing, obtaining $\gamma\in\Orth(\Lambda)$ commuting with $\rho$. We can make $\gamma C=C$ without changing $g$: negation on $M$ acts trivially on its exponent-two discriminant group, and each reflection in a root $r\in M$ of square $-2$ acts trivially there since $s_r(z)-z=(z,r)r$ for $z\in M^\vee$. Both operations extend with identity on $T$. After choosing the positive component, the root Weyl group acts transitively on its chambers, by the chamber description of [@AEH24, §2B]; hence these operations carry the image chamber back to $C$.

Fix a base object with period $x\in U$ and marking in the chamber $C$. A path in $U$ from $x$ to $gx$ lifts by $s_C$ to a path of genuine marked objects. The endpoint is the starting object with marking composed with $\gamma$: their periods and full Kähler chamber agree, since at both endpoints the only algebraic roots lie in $M$. The strong Torelli theorem [@AE25, Theorem 3.4 and Corollary 3.13] identifies these marked objects uniquely. The identification commutes with the involutions because both markings intertwine the same $\rho$ and the cohomology representation of automorphisms is faithful. In particular it identifies the quotient surfaces and their ramification curves. Forgetting the marking and using that endpoint isomorphism produces a loop of the actual moduli stack. Concretely, the path is covered by local analytic families and their marking-compatible comparison isomorphisms; the comparison at the endpoints is the isomorphism of the Coble covers induced by the marked K3 identification. The universal cohomology local system is trivial in the transported marking along the path, so its anti-invariant transport around this loop is $g$ or $g^{-1}$ according to the endpoint convention. Since $g$ was arbitrary, the image contains $\Orth^+(T)$. The opposite inclusion follows from continuity of the oriented real Hodge two-plane along any loop. The construction takes place in the classical substack, and therefore also gives the lower inclusion for the wider stack. Any special object can be joined to a Picard-general object in a local marked chart; the above chamber transitivity after forgetting the marking joins the general objects. This gives the same conclusion at any base object, up to conjugating by transport.

**Keeping the degree-two class.** Take a Picard-general classical object and a nef degree-two class on its quotient, for instance the sum of two of the half-fibre classes of @lem:d2b-family-over-the-labelled-base(1)--(2). These exist on the ten-nodal sextic blow-up. Let $\alpha$ denote its ramification root, so that $\alpha^2=-2$ and $\alpha=-\pi^*K_S$, and let $h_M=\pi^*h$ be the pullback of the numerical polarization, of square $4$. Under the identification of $\Pic(S)(2)$ with $M$, $\alpha^\perp$ is $E_{10}(2)$. The orthogonal splitting by the canonical class follows from $K_S^2=-1$ and unimodularity; its orthogonal complement before scaling is even by the characteristic property of the canonical class. Every square-two vector of the even unimodular lattice $E_{10}$ is primitive, and all such vectors form one orthogonal-group orbit by [Cossec--Dolgachev--Liedtke, *Enriques Surfaces I*, April 19, 2024, Corollary 1.5.4, equation (1.5.6), pp. 241--242](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf). Thus we may use the standard marking $M=\langle\alpha\rangle\perp U(2)\perp E_8(2)$, with $h_M=e+f$ for the standard hyperbolic basis. This normalization is of lattice classes, not a claim that a chosen geometric half-pencil decomposition stays nef everywhere. A change of marking on $M$ extends through the gluing using the corresponding surjectivity on $T$.

Now $h_M^\perp\cap M=\langle\alpha\rangle\perp\langle e-f\rangle\perp E_8(2)$, where the three summands have minimum absolute negative norms $2,4,4$. The only roots in this perpendicular are $\pm\alpha$. In the positive cone component containing $h_M$, there is exactly one chamber with $h_M$ in its closure and $\alpha$ on the effective side, that is, with $(a,\alpha)>0$ in its interior. To see uniqueness, the root hyperplanes in the hyperbolic cone are locally finite: on a compact neighborhood of a positive vector, a root perpendicular to any vector of the neighborhood lies in a negative definite orthogonal space, with a uniform bound on its Euclidean length since its square is $-2$. Only finitely many integral roots satisfy this bound. Near $h_M$ only $\alpha^\perp$ passes through $h_M$. All other root signs of a chamber with $h_M$ in its closure are prescribed by the nonzero pairings with $h_M$. Thus the chosen actual polarized base object determines this chamber $C$.

**The exact polarized ambient image, without a second involution.** We compute the image of the stabilizer of $(M,\alpha,h_M)$ in $\Orth(T)$ directly. Use the K3 model
$$
\Lambda=U_0\perp (U_1\perp E_8^{(1)})\perp(U_2\perp E_8^{(2)}),\quad
M=\ZZ(e_0-f_0)\perp\Delta(E_{10}),\quad
T=\ZZ(e_0+f_0)\perp\Delta^-(E_{10}),
$$
where $e_0,f_0$ is the basis of $U_0$, $E_{10}=U\perp E_8$, and the two diagonal maps are $v\mapsto(v,v)$ and $v\mapsto(v,-v)$ in the last two copies of $E_{10}$. These are primitive orthogonal sublattices: in the last two copies each diagonal quotient is free, and each indicated vector in $U_0$ is primitive. Their forms are respectively $\langle-2\rangle\perp E_{10}(2)$ and $\langle2\rangle\perp E_{10}(2)$. The full overlattice is obtained by adjoining the half-sums of $e_0-f_0,e_0+f_0$ and of corresponding diagonal and anti-diagonal vectors. These half-sums are precisely $e_0$ and $(v,0)$; together with the direct sum they recover the other basis vectors as well. Thus the discriminant anti-isometry sends $[\alpha/2]$ to $[(e_0+f_0)/2]$ and sends each class of $v/2$ in the diagonal to the corresponding class in the anti-diagonal, in both the $U(2)$ and $E_8(2)$ blocks. The half-sum glue has the required negative sign on the discriminant form: on the first factor the two values are $-1/2,1/2$, and on the even $E_{10}(2)$ the values are integral modulo $2$. This model is available for the actual marked data, not just some abstract isometric pair. Choose the isometry of $M$ sending the actual ramification and normalized polarization to $\alpha=e_0-f_0$ and $h_M=\Delta(e+f)$. The actual orthogonal complement is isometric to the displayed $T$ by the two-elementary classification, with signature $(2,9)$, length $11$ and nonintegral discriminant form. Adjust any isometry of that complement by a lift of the discrepancy of the two discriminant anti-isometries, using Nikulin Theorem 3.6.3 for $T$. The resulting pair of isometries respects the unimodular gluing and therefore identifies the actual K3 lattice and labels with this model (Nikulin Proposition 1.6.1, @thm:automorphism-lifting-criterion). This step specifies the compatible marking in the theorem, not an identification under an arbitrary unadjusted discriminant anti-isometry.

Inside $M$, a stabilizer of the two labels fixes $\alpha$ and acts on $E_{10}(2)=\alpha^\perp\cap M$. The orthogonal complement of $h_M$ there is $\ZZ(e-f)\perp E_8(2)$. The vectors of square $-4$ in this complement, with the form divided by $2$, are the roots of the orthogonal root system $A_1\perp E_8$. Its connected root components have different ranks, so every isometry of the complement preserves the $E_8(2)$ factor (the roots generate that factor integrally). Consequently an isometry fixing $h_M$ preserves the orthogonal $U(2)$ summand and the polarization there. In the hyperbolic basis the only isometries fixing $e+f$ are the identity and the exchange of $e,f$: the primitive isotropic generators are precisely $\pm e,\pm f$ and fixing their sum excludes the negative signs. The $E_8(2)$ factor is independent and can be acted on by all of $\Orth(E_8(2))$. Conversely these block actions fix both labels. The exchange induces the nonidentity member of $\Orth(q_{U(2)})$; the reduction of the Weyl group of $E_8$ surjects onto $\Orth(q_{E_8(2)})$ by @lem:weyl-E8-mod-two. Hence the discriminant image of the stabilizer of the two labels is exactly the block group $P_M$. The explicit anti-isometry just computed transports $P_M$ onto the group $P$ of @prop:gamma-co-images(3), with the displayed $T$ marking. The unimodular extension criterion says that a pair extends if and only if its two discriminant actions agree under this anti-isometry, so the image of the ambient two-label stabilizer is exactly $\bar\rho^{-1}(P)=R_{\gent}$. The restriction to the positive component is $H=R_{\gent}\cap\Orth^+(T)$. This calculation neither imposes nor assumes the reflected del Pezzo involution; it compares precisely the two actual numerical labels of D2b.

In particular every $g\in H$ lifts to an ambient isometry preserving $M,\alpha,h_M$. Its restriction to $M$ preserves the unique chamber $C$ described above. We need no assertion of memberwise chamber preservation at a special Picard lattice.

The ramification class remains $\alpha$ along the section $s_C$ over $U$: it is locally constant in marked families, and $U$ is path connected. The vector $h_M$ remains a nef class on every general fibre of this section. We must also have actual analytic families in the polarized moduli problem, not merely classes at the points of a nonanalytic set $U$. To verify this, use a small fine-moduli chart about one such point, with $a$ ample. For every period in a compact small neighborhood and every vector of the compact segment from $a$ to $h_M$, the orthogonal complement of the real period two-plane and that positive vector is negative definite. The positive three-planes vary in a compact family, so negative definiteness gives a uniform Euclidean length bound for square-minus-two integral vectors perpendicular to any one of them. There are finitely many such roots. Shrink the chart to avoid the hyperplanes of those not algebraic at its central point. At the central point all remaining roots have the signs determined by $a$ and $h_M$ in the chamber closure. No remaining root wall intersects the interior of the segment. Hence the open segment remains in the ample chamber on nearby fibres, and $h_M$ is nef. It is the pullback of an integral class on the quotient, perpendicular to $K_S$ and of square two there. Nefness descends through the finite cover by the projection formula on curves. This proves that the path in $s_C(U)$ is covered by genuine D2b charts carrying the constant numerical polarization.

Consequently the same endpoint construction for every $g\in H$ is now a loop in the actual polarized stack: the re-marking fixes $h_M$, and the endpoint isomorphism respects the numerical polarization. Its transport is $g$ up to the inverse convention. Conversely any polarized stack loop preserves $M$, the ramification class and $h_M$. The restriction of such an ambient isometry is in $R_{\gent}$ by the two-label ambient-image calculation above, and preserves the period component. Thus its image lies in $H$.

For completeness, a special polarized object in the given classical moduli problem can be joined to a Picard-general polarized one. Use the same local marked chart argument with its own ample invariant class $a$ and its actual nef positive class $h_M$. The compact segment bound still applies; roots algebraic centrally and vanishing at $h_M$ can meet the endpoint, not the open segment. All other potentially obstructing roots are avoided by shrinking, exactly as above. The classical locus is open, so the deformation to a general period stays in the original family. Normalize the resulting degree-two class by the norm-two orbit theorem and the ramification label; its general chamber is the unique one on the effective ramification side. Hence every such basepoint is connected after forgetting the marking to the general basepoint used above.

This proves both equalities without the hypotheses (A1)--(A4) of the former argument through the plane-model quotient. In particular, we have neither assumed that an object has a globally chosen plane model nor divided out the deck involution. The construction identifies the image of the monodromy representation; it is not a claim about its kernel, full inertia or separatedness of the period map.
:::

Together with @thm:gamma-co-sextic-group(3), this establishes the strict containments of the two presentation monodromy groups in the universal monodromy group.


::: {.corollary #cor:coble-invariant-marking-monodromy title="The stable group is the monodromy of the invariant-marked stack"}

Fix the actual invariant lattice $M_0$ with an ample-side chamber $C_0$ and ramification label $\alpha_0$ taken from a Picard-general cover, and let the invariant-marked stack consist of the cover-retaining objects together with an isometry of their invariant integral cohomology local system to the constant $M_0$. At the component of the indicated basepoint its anti-invariant monodromy image is precisely $\widetilde\Orth^+(T_\Co)$. This holds on the classical locus of that component too. The analogous assertion holds if the degree-two numerical class is retained, with the basepoint carrying the corresponding nef class. This does not identify either invariant-marked stack with a plane-model parameter space.
:::

::: {.proof}
A loop in the invariant-marked stack acts identically on $M_0$, so its discriminant action on $T_\Co$ is trivial by the unimodular gluing criterion. The oriented period component is preserved. Conversely let $g\in\widetilde\Orth^+(T_\Co)$. The pair $(\id_{M_0},g)$ respects the glue and extends integrally to the K3 lattice. The path from a general period $x$ to $gx$ in the fixed-chamber section of @thm:gamma-co-is-the-stack-monodromy uses actual families over analytic charts. Its invariant marking is constant and the endpoint re-marking is the identity on $M_0$, so this is a loop in the invariant-marked stack with anti-invariant transport $g$ up to inversion. In the polarized case the same lift fixes the actual polarization and the local nefness argument of that theorem supplies the required polarized charts. At any other basepoint in this component, conjugation by parallel transport identifies the images; the stable positive subgroup is normal in the positive orthogonal group. No assertion about a component of the invariant-marked stack with another marking chamber is needed.
:::


::: {.theorem #thm:coble-chamber-stack-presentations title="Actual analytic quotient presentations and a degree-two inertia kernel"}
Use $M,T,\Lambda,\rho,\Gamma_\rho,\Gamma_\rho^+$ of @def:coble-marking-change-group and the fine marked space $N_\Co=M_\rho$ of @thm:coble-atlas. Write $N_\Co^+$ for the preimage of the chosen period component $D^+$.

1. Over complex spaces the K3 cover stack is
$$
\mathcal K^{\mathrm{an}}=\mcM_\Co\simeq[N_\Co/\Gamma_\rho]\simeq[N_\Co^+/\Gamma_\rho^+].
$$
It is the type-$(11,11,1)$ K3 involution stack, with the covering involution retained. Its surface stack has the presentation
$$
\mathcal C^{\mathrm{an}}\simeq
[N_\Co^+/(\Gamma_\rho^+/\langle\rho\rangle)].
$$
The monodromy on the anti-invariant lattice is the restriction image of the ambient group, not the ambient group itself.
2. Normalize $\alpha,h_M$ as in @thm:gamma-co-is-the-stack-monodromy. Let $N_{\alpha,h}$ be the subspace of $N_\Co^+$ with ramification class $\alpha$ and with $h_M$ nef, and $N_{\alpha,h}^{\mathrm{cl}}$ its classical part. Write $J=\operatorname{Stab}_{\Gamma_\rho^+}(\alpha,h_M)$. The classical degree-two cover stack is $\mathcal K_2^{\mathrm{an},\mathrm{cl}}\simeq[N_{\alpha,h}^{\mathrm{cl}}/J]$; the wider cover stack is $\mathcal K_2^{\mathrm{an}}\simeq[N_{\alpha,h}/J]$. Their surface stacks are
$\mathcal C_2^{\mathrm{an},\mathrm{cl}}\simeq[N_{\alpha,h}^{\mathrm{cl}}/(J/\langle\rho\rangle)]$
and
$\mathcal C_2^{\mathrm{an}}\simeq[N_{\alpha,h}/(J/\langle\rho\rangle)]$,
by deck rigidification (@prop:coble-relative-picard-cohomology(3)). The period maps to $[D_{\mathrm{cl}}/H]$ and $[(D^+\setminus Z_T)/H]$, where $H=R_{\gent}\cap\Orth^+(T)$, have the point-level Torelli of @thm:coble-degree-two-torelli. Neither is an equivalence of stacks. In fact on the Picard-general locus with projective period stabilizer trivial, the automorphism group of the numerical degree-two object is $(\ZZ/2)^2$, whereas the arithmetic quotient stack has automorphism group $\{\pm\id_T\}$.
3. Even fixing a marking of $M$ and its invariant Weyl chamber does not in general determine the marked Kähler chamber. There are two Coble covers with the same fully marked period and the same invariant Weyl chamber, not isomorphic by an isomorphism preserving the invariant markings.
4. The analytic orbit quotient of the smooth-cover problem is $M_\rho/\Gamma_\rho$ [@AEH24, Theorem 2.10]. Its period map to the separated period space $(D^+\setminus Z_T)/\Orth^+(T)$ is bijective on points and gives its maximal separated orbit-space quotient. This is not a statement of existence of a coarse algebraic space over $\ZZ[1/2]$, nor a period-stack presentation by $\Orth(T)$. In particular the unmarked period quotient stack cannot recover the infinite inertia of actual unnodal Coble surfaces.
:::

::: {.proof}
**Actual marked families.** Alexeev--Engel--Han, Definition 2.2 and Lemmas 2.7--2.8 (manuscript pp. 4--6), give the marked space for the integral involution type, with a universal marked K3 family and its automorphism. The type classification gives a single smooth rational fixed curve, and the relative quotient construction of @rmk:marked-coble-covers-after-huybrechts gives the actual Coble family, including its intrinsic double cover. Conversely from a Coble family the K3 family and its specified involution determine the surface quotient, including in families. The flat proper algebraic-space stackification and the local anticanonical description of its cover must not be replaced by a requirement of a globally trivialized anticanonical eigensummand (@prop:coble-cover-fppf-stackification and @prop:coble-fppf-original-cover-descent-fails).

The central involution $\rho$ acts trivially on the marked moduli space: changing a marking $\varphi$ to $\rho\varphi$ gives the same marked isomorphism class via the deck automorphism, since $\varphi\iota^*=\rho\varphi$. Thus $\langle\rho\rangle$ is exactly the constant deck subgroup in each displayed quotient stack. Rigidifying that subgroup replaces $\Gamma_\rho^+$ and $J$ by their quotients by $\langle\rho\rangle$; the forgetful gerbes of @lem:coble-moduli-functor-stack and @prop:coble-relative-picard-cohomology identify the resulting stacks with the stated surface stacks.

For a family over a complex space $B$ the sheaf of integral markings intertwining its involution with $\rho$ is a covering torsor under $\Gamma_\rho$. Local triviality and the primitive embedding type are the marking and gluing arguments of @thm:coble-atlas and @thm:gamma-co-is-the-stack-monodromy. On this torsor the fine moduli property gives a uniquely determined equivariant map to $N_\Co$. Conversely an equivariant map from a torsor pulls back the universal family, whose marking changes by the torsor action; forgetting the marking gives the descent isomorphisms. The cocycle follows from uniqueness of isomorphisms inducing the specified full markings (faithfulness on K3 cohomology). Descent for the actual analytic cover-retaining functor produces the family over $B$. These operations recover each other on objects and arrows, establishing (1). The reflection in the positive norm-two generator of $T$ has trivial discriminant action and extends by the identity on $M$; it exchanges the period components. This proves the one-component equivalence.

For (2), the marked nef condition is local in the marked family: near a positive nef label $h_M$ the root bound and invariant ample segment of @thm:gamma-co-is-the-stack-monodromy preserve nefness. The ramification label is locally constant, and classicalness is open. The normalization of the pair of integral labels, by the primitive gluing and norm-two orbit calculation of that theorem, means that full markings carrying those labels to the specified ones form a $J$-torsor. The preceding construction now descends the labelled universal family with its nef section; it gives precisely the actual D2b objects of @def:coble-family-degree-two, without choosing a decomposition of their numerical class or a plane model. Restriction $J\to\Orth(T)$ has image $H$ by the two-label computation of @thm:gamma-co-is-the-stack-monodromy. The exact period loci and object-level Torelli are @lem:d2-degree-two-base and @thm:coble-degree-two-torelli. The equivariant period map and the restriction homomorphism give the two arithmetic stack maps.

**The nontrivial kernel on actual inertia.** Use a Picard-general polarized cover (so $\Pic(X)=M$), with
$$
M=\ZZ\alpha\perp U(2)\perp E_8(2),\qquad h_M=e+f.
$$
Its existence, with the original classical hypothesis, is the fixed-chamber construction of @thm:gamma-co-is-the-stack-monodromy. Choose the period also outside the fixed loci of all elements of $\Orth(T)$ acting nontrivially on projective periods. These are countably many proper analytic subsets: a linear isometry fixing every projective point of the smooth quadric is scalar (the eigenspaces of a nonscalar linear transformation are a finite union of proper linear spaces, none of which contains the irreducible spanning quadric). Thus the remaining stabilizer is exactly $\{\pm\id_T\}$, by Baire.

The only roots of $M$ orthogonal to $h_M$ are $\pm\alpha$: the orthogonal complement is $\langle-2\rangle\perp\langle-4\rangle\perp E_8(2)$. The ramification class is effective. Consequently there is a unique Kähler chamber on the positive side containing $h_M$ in its closure with the prescribed sign on $\alpha$: locally only that root mirror meets $h_M$, and every other root sign is determined by pairing with $h_M$. Local finiteness of the root mirrors at positive vectors is the compact negative-definite-perpendicular bound used in @lem:d2-degree-two-base. Every isometry of $M$ fixing these two labels preserves this chamber.

As in the two-label calculation of @thm:gamma-co-is-the-stack-monodromy, such an isometry splits as the identity on $\alpha$, the identity or interchange of $e,f$ on $U(2)$, and an element of $\Orth(E_8(2))$. Indeed the norm-minus-four roots in the complement of $h_M$ in $E_{10}(2)$ split as $A_1\perp E_8$, whose nonisomorphic components force the two factors to be preserved. The two possible period-fixing actions on $T$ have trivial discriminant action. For compatibility of the gluing the action on $U(2)$ must be the identity (the interchange permutes the two distinct isotropic discriminant generators); on $E_8(2)$ it must be in the kernel modulo two. That kernel is exactly $\{\pm\id\}$ by @lem:weyl-E8-mod-two: the full orthogonal group of $E_8$ is its Weyl group since the roots generate the lattice, Weyl chambers are transitive and the $E_8$ Dynkin diagram has no symmetry. The resulting four pairs extend uniquely and integrally, fix the Hodge line, preserve the actual chamber and commute with $\rho$. Strong Torelli gives the four corresponding automorphisms of the K3 cover, and hence of the polarized Coble triple. Conversely every automorphism of that triple has precisely these restrictions. In particular
$$
(\id_{\ZZ\alpha\perp U(2)}\oplus(-\id_{E_8(2)}),\ \id_T)
$$
is a nonidentity automorphism inducing the identity of the entire anti-invariant local system. The other independent involution is the deck automorphism. This proves the inertia claim, and refutes the arithmetic quotient-stack identification even generically on the original classical locus, independently of any special-period phenomena.

**A mixed-root chamber counterexample.** Use the integral K3 model
$$
\Lambda=U_0\perp E_{10}^{(1)}\perp E_{10}^{(2)},\quad
M=\ZZ(e_0-f_0)\perp\{(z,z)\},\quad
T=\ZZ(e_0+f_0)\perp\{(z,-z)\}
$$
of the same two-label computation; $\rho$ exchanges the last two factors and negates the $T$ direction in $U_0$. Choose a primitive $E_8$ root $b$ in $E_{10}$. Then $b_1=(b,0)$ and $b_2=(0,b)$ are orthogonal roots in $\Lambda$, exchanged by $\rho$, and
$$
\lambda=b_1+b_2\in M,\qquad \gamma=b_1-b_2\in T,\qquad
\lambda^2=\gamma^2=-4.
$$
The vector $\gamma$ is primitive in $T$. Choose a period $x$ in its mirror with $T\cap x^\perp=\ZZ\gamma$. Such periods exist by Baire, since the perpendicular has signature $(2,8)$ and its period quadric spans the perpendicular. There are no anti-invariant roots at $x$, but both $b_i$ are algebraic. In the positive cone of $M_\RR$ the mirror of $\lambda$ contains positive vectors and is distinct from every root mirror of $M$ (a root proportional to $\lambda$ over $\QQ$ would require a rational square root of $1/2$). Choose a positive vector on that mirror avoiding all $M$-root mirrors, possible by Baire, and a small ball there avoiding the $M$-root arrangement by local finiteness. The algebraic root mirrors in the full positive cone are likewise locally finite. None contains $M_\RR$, since there are no anti-invariant roots. Hence on each side of $\lambda^\perp$ in that ball choose a rational positive vector avoiding those mirrors. Both vectors belong to the same $M$-root chamber. They lie in two different full Kähler chambers, since $(a,b_i)=(a,\lambda)/2$ for $a\in M_\RR$.

By the marked-fibre description in [@AEH24, Lemma 2.7(2)] these chambers, each meeting $M_\RR$, give actual marked K3 surfaces with involution of the same type, hence Coble covers. Their Kähler cones intersect $M_\RR$ on opposite sides of $\lambda^\perp$. An isomorphism preserving the invariant marking must identify these intersections by the identity of $M$; it cannot do so. This proves (3). Equivalently the Weyl element $s_{b_1}s_{b_2}$ commutes with $\rho$, but acts nontrivially on $T$ (it negates $\gamma$). It is not in the Weyl group generated by the roots of $M$. This is also a concrete instance of the nonseparation criterion following Lemma 2.8 in the cited source.

**Separated quotient versus coarse orbit space.** Apply Theorem 2.10 and Remark 2.11 of Alexeev--Engel--Han to precisely this $\rho$, whose invariant lattice is hyperbolic and whose anti-invariant root arrangement is $Z_T$. The preceding calculation exhibits the mixed-root phenomenon to which their nonseparation distinction applies. The arithmetic restriction image of $\Gamma_\rho$ is $\Orth(T)$ by gluing and surjectivity on $A_M$. Thus the separated period quotient is the indicated one, not the chamber stack. The source describes the separated quotient stack using a quotient by Weyl groups in addition to the period map; the assertion here does not equate that separated stack with the actual stack. The stabilizer of a period in $\Orth(T)$ is finite, because it is a discrete integral subgroup preserving the decomposition into the positive real plane and its negative definite orthogonal complement, hence a subgroup of a compact group. On the unnodal locus the actual automorphism group is infinite by the Coble automorphism theorem cited in @prop:coble-automorphisms. It cannot be isomorphic to the stabilizer in a period quotient stack. This proves (4) and explains why no computation of monodromy image alone proves an inertia comparison.
:::

::: {.proposition #prop:coble-cover-vhs-rigidification title="The integral cover VHS and the surface period data"}

Let $q:\mathcal K^{\mathrm{an}}\to\mathcal C^{\mathrm{an}}$ be the forgetful gerbe, or let $q=q_2$ be its degree-two version, and let $\bT$ be the universal anti-invariant integral local system of @def:gamma-co-groups.

1. The integral local system $\bT$ and the Hodge line bundle $F^2(R^2p_*\underline{\CC}\otimes\OO)$ do not descend along $q$. The cohomology local system $R^2f_*\underline{\ZZ}$ of the universal rational surface does exist on $\mathcal C^{\mathrm{an}}$, but is of type $(1,1)$.
2. The projective integral frame torsor of $\bT$, its associated projective flat bundle and its period section descend to the surface stack. The period section takes values in the projective bundle; it does not retain a chosen vector in the Hodge line. Their projective monodromy images are $\operatorname P\Gamma_\Co$ and $\operatorname P\Gamma_{\Co,2}$, respectively.
3. For either integral group $\Gamma$,
   $$
   \ker\bigl(\Gamma\longrightarrow\operatorname{PO}(T_\Co)\bigr)
   =\Gamma\cap\{\pm\id\}=\{\pm\id\}.
   $$
   Deck rigidification therefore preserves the period orbit space and removes the deck inertia, but it does not identify the surface stack with the effective arithmetic period quotient stack.
:::

::: {.proof}

The deck involution is an automorphism over the identity of the surface family and acts on $\bT$ as $-\id$. A local system pulled back from the surface stack would have trivial action of this relative inertia, so the integral system cannot descend. The same deck involution acts by $-1$ on the Hodge line bundle, which therefore cannot descend either. Rationality gives $H^{2,0}(S_b)=H^{0,2}(S_b)=0$, which proves the assertion about the surface system.

After projectivization the deck action is trivial. Local covers of a surface family are locally isomorphic, and any two lifts of a surface-family isomorphism differ by this deck action. Their induced projective identifications therefore agree and satisfy the descent cocycle; the resulting section of the projective flat bundle is preserved by the same descent. A loop in the surface stack lifts to the cover gerbe locally along its interval. Its two endpoint lifts are isomorphic, so an endpoint identification closes a stack loop; changing that identification by the deck involution does not change projective transport. Hence the descended image is exactly the projective image of the universal cover monodromy.

An isometry acting identically on all period lines is scalar: the irreducible type-IV quadric would otherwise be contained in a finite union of proper eigenspaces, although it spans $T_\CC$. A scalar isometry is $\pm\id$. The deck loop realizes $-\id$, proving (3). The orbit spaces are unchanged because these scalars already act trivially there. The failure of a stack equivalence remains after rigidification: the generic degree-two cover stabilizer in @thm:coble-chamber-stack-presentations(2) has order four; dividing by the deck subgroup leaves order two, while the effective projective arithmetic quotient has trivial stabilizer at the same projectively general period. In the unpolarized case the infinite automorphism groups at unnodal surface objects (@rmk:coble-automorphisms-infinite(1)) also preclude an equivalence with an arithmetic period stack, whose point stabilizers are finite.
:::

::: {.remark #rmk:coble-period-ade-stack-convention title="Weyl quotients and ADE moduli"}

For a primitive lattice polarization $j:L\hookrightarrow\Pic(\overline X)$ and an ample class in a specified small cone, the ADE K3 stack is $[\mathbb D_L:_{W}\Gamma]$, with $\Gamma$ fixing the lattice marking pointwise [@AE25, Definitions 5.1, 5.3 and Theorem 5.5]. Its local chart at $x$ is
$$
[\,U_x/W_x:\Gamma_x/W_x\,],
$$
where $W_x$ is generated by the reflections in the algebraic roots of $L^\perp$. This first takes the coarse reflection quotient and then the quotient stack. The inertia is $\Gamma_x/W_x$, whereas $[\mathbb D_L/\Gamma]$ has inertia $\Gamma_x$.

For an arbitrary positive class, the partial-resolution data of [@AE25, Definition 5.8 and Corollary 5.10] enter the moduli problem. That construction is distinct from forgetting the K3 cover of a Coble surface. It also cannot be replaced by taking separated charts of the smooth quasi-polarized stack: [@AE25, Remark 5.11] explicitly corrects [@AE23, Theorem 2.11] on this point. The actual smooth-cover presentations here remain the marked-family quotients of @thm:coble-chamber-stack-presentations.
:::

::: {.theorem #thm:coble-vhs-marking-cover title="The universal VHS pullback and its monodromy-kernel covering stack"}
Use the actual analytic stack presentations of @thm:coble-chamber-stack-presentations. Write $\mathcal X=[N/L]$ for the K3 cover stack $\mathcal K^{\mathrm{an}}$ or $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$, with $N=N_\Co^+$ or $N=N_{\alpha,h}^{\mathrm{cl}}$ (also $N=N_{\alpha,h}$ for $\mathcal K_2^{\mathrm{an}}$), $L=\Gamma_\rho^+$ or $L=J$, respectively. Let $r:L\to G$ be restriction to $T=T_\Co$, where $G=\Orth^+(T)$ or $G=R_{\gent}\cap\Orth^+(T)$, respectively. Put $K=\ker r$, and write $D_0$ for the corresponding period locus.

1. The period morphism $p:\mathcal X\to[D_0/G]$ is induced by the marked period map and $r$. The actual universal anti-invariant integral VHS is canonically the pullback of the tautological integral VHS on $[D_0/G]$, including its transport along stack arrows.
2. The connected covering corresponding to the kernel of this actual VHS representation is $\mathcal Y=[N/K]\to[N/L]$. It is a representable $G$-torsor, and $\mathcal X\simeq[\mathcal Y/G]$. In particular there is an exact sequence
$$
1\to\pi_1(\mathcal Y)\to\pi_1(\mathcal X)\to G\to1
$$
with compatible basepoints.
3. This covering is not the simply connected universal covering stack. Its fundamental group is nontrivial in both problems, even when the basepoint is Picard-general and classical.
:::

::: {.proof}
By [@AEH24, Definition 2.2 and Lemmas 2.7--2.8] the fine marked family has its specified integral cohomology marking and its fibrewise involution. Thus over $N$ the anti-invariant system is $N\times T$, with $F^2$ at $x$ given by the marked Hodge line $\operatorname{per}(x)$ and $F^1=(F^2)^\perp$ for the K3 intersection form. On an arrow of the action groupoid $L\times N\rightrightarrows N$ the change of marking is the action of $\ell\in L$ on the K3 lattice, restricting to $r(\ell)$ on $T$; the tautological system on $[D_0/G]$ has that same action and Hodge line. The marking therefore identifies the two pullbacks on the atlas, with identical descent comparisons on every arrow. Descent of the equivariant system (@thm:quotient-local-system-descent) gives (1). In particular the period morphism need not be fully faithful for this pullback statement.

The restriction map is onto by the lattice extension computations in @thm:gamma-co-is-the-stack-monodromy, and the actual monodromy image is $G$ by its marked-path argument. For a map $B\to[N/L]$ represented by a principal $L$-bundle $P\to B$ and an equivariant map $P\to N$, the pullback of $[N/K]$ is the associated bundle $P/K\to B$ with fibre $L/K=G$. Indeed a section is a reduction of $P$ to $K$; the equivariant map to $N$ restricts to that reduction. This is a discrete covering over every $B$, not a quotient by the inertia of the period. It is precisely the torsor of orientation-compatible $T$-markings with the prescribed discriminant label orbit in the polarized case, since the $L$-action on those markings is through $r$. The lift of a stack loop closes in this cover exactly when its anti-invariant transport is the identity. The cover is connected: $\mathcal X$ is path connected by the special-to-general deformation and fixed-chamber paths of @thm:gamma-co-is-the-stack-monodromy, and the surjective monodromy acts transitively on the fibre $G$. Path lifting therefore joins any point of the cover to any chosen point above the basepoint. The quotient by the deck group recovers $\mathcal X$ by the same principal-bundle description. The exact sequence follows from the covering path-lifting theorem, equivalently [@Noo05, Theorem 18.19 and Corollary 18.20] as in @thm:monodromy-exact-sequence. Here the local charts of both stacks are open subsets of smooth marked analytic manifolds; arbitrarily small simply connected chart neighborhoods map étale to the stacks, supplying the local path connectedness and semilocal $1$-connectedness for this covering correspondence.

For (3), choose the Picard-general polarized object used in @thm:coble-chamber-stack-presentations(2). There the isometry which negates the $E_8(2)$ block of $M$, fixes its other blocks, and is the identity of $T$, is realized by a nonidentity automorphism of the actual cover (it commutes with the involution and preserves the Kähler chamber). This yields a based inertia loop of $\mathcal X$ with identity transport on $T$, so it lifts to a loop of $\mathcal Y$. Its transport on the full cohomology local system is the indicated nonidentity isometry. A nullhomotopic loop has identity transport in every local system; hence the lifted loop is not nullhomotopic. The same argument after forgetting the polarization proves the unpolarized assertion. Both coverings thus retain a nontrivial fundamental group, irrespective of whether their period domains are simply connected. The topological universal covering corresponds instead to the trivial subgroup in Noohi's Corollary 18.20.
:::

::: {.lemma #lem:pseudo-ample-injectivity-from-the-chamber title="Injectivity for marked pseudo-ample $M$-polarized $\mathrm{K3}$ surfaces, with the chamber in place of the ample class"}
Let $(X,j,\varphi)$ and $(X',j',\varphi')$ be two marked pseudo-ample $M$-polarized $\mathrm{K3}$ surfaces with the same period $\pi$ and the same chamber $\Delta^+_\pi$. Then there is an isomorphism $f\colon X'\iso X$ with $f^*=\varphi^{-1}\circ\varphi'$, and it is unique.
:::

::: {.proof}
Under the markings both $H^2$ are identified with $L$, so the two Hodge structures on $L$ coincide, and $\phi\definedas\varphi^{-1}\circ\varphi'$ is a Hodge isometry. It remains to see that $\phi$ satisfies the hypothesis of the strong Torelli theorem, and this is where the chamber replaces the ample class: an ample class need not exist in $M$, since $e_0=f^*\OO_{\PP^2}(1)$ is nef and not ample (@lem:d2-arrangement-classes(2)), but the Kähler cone does not need one -- it is the chamber of the positive cone of $H^{1,1}(X,\RR)$ cut out by the effective $(-2)$-classes, and the chamber $\Delta^+_\pi$ *is* that choice of signs, by definition of the data $(V^+_\pi,\Delta^+_\pi)$ that [@Dol96, Thm. 3.1] attaches to a period. The equality of chambers is a hypothesis of this lemma, not a function of the marked period alone; hence $\phi$ carries $\Delta^+_\pi$ to itself and hence carries the Kähler cone of $X'$ onto that of $X$. A Kähler class $\omega$ of $X'$ is then carried to the Kähler class $\phi(\omega)$ of $X$, and the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] in its ample form applies to the pair $(\omega,\phi(\omega))$: it produces an isomorphism $f\colon X'\iso X$ with $f^*=\phi$. So the pseudo-ample hypothesis is no obstruction, the ample class being supplied by the chamber rather than by $e_0$. Uniqueness is the faithfulness of the action on $H^2$.
:::

The equality of full Kähler chambers is indispensable, as @thm:coble-chamber-stack-presentations(3) shows. It cannot be replaced by equality of marked periods or of invariant Weyl chambers.

::: {.remark #rmk:the-huybrechts-model title="Full markings, chamber fibres, and the anti-invariant monodromy"}
The full marked K3 family has a trivial integral cohomology local system by its defining marking. [@AE25, Theorems 3.4 and 3.11--3.12, Corollary 3.13] give the strong Torelli criterion, the fine smooth marked space, local and global period surjectivity, and the chamber fibres. For a fixed involution the corresponding marked space is $M_\rho$ of [@AEH24, Definition 2.2 and Lemmas 2.7--2.8], with the centralizer quotient of Theorem 2.10. Monodromy on the unmarked stack is obtained by comparing the endpoint markings of genuine paths; it is not monodromy of the trivial system on the full marked space.

For a primitive invariant sublattice $M$ of the unimodular K3 lattice and $T=M^\perp$, the extension condition on $(u,v)\in\Orth(M)\times\Orth(T)$ is $\bar v=\gamma\bar u\gamma^{-1}$ for the discriminant anti-isometry $\gamma\colon A_M\iso A_T$ (@cor:lifting-unimodular). The restriction image of the centralizer is full because the reduction map on $M$ is surjective, not stable because the reduction map on $T$ might be nontrivial. Fixing $M$ pointwise changes the image to the discriminant kernel. The separate gluing $T_\En=(T_\Co\perp\ZZ\delta)_H$ computes the restricted Enriques arithmetic stabilizers, not the monodromy of the unmarked Coble family (@prop:gamma-co-images). Actual endpoint paths prove the respective images in @thm:gamma-co-is-the-stack-monodromy and @cor:coble-invariant-marking-monodromy. The quotient of the marked space with its chambers, and not a quotient of the period domain alone, is required for the stack presentation.
:::

### Item 6: the groups from the universal families

::: {.proposition #prop:gamma-co-from-the-universal-family title="What the universal families give, and what a restriction gives instead"}
1. The monodromy of a family pulled back from the actual stack is the image of the induced map on fundamental groups under the universal representation. Surjectivity on fundamental groups suffices for equality of images but is not necessary. In the chosen labelled plane presentation the image is contained in the proper stable positive subgroup, so it differs from the actual universal group computed by @thm:gamma-co-is-the-stack-monodromy.
2. *Arithmetic restriction of the stable Enriques group is not the universal boundary restriction.* The Coble locus is the image of the $(-2)$-Heegner divisor of the Enriques period domain (@prop:torelli-for-the-coble-lattice(3)), and $T_\Co=\delta^{\perp T_\En}$ is cut out of $T_\En$ (@prop:gamma-co-images). The image of the restricted stable arithmetic group is the image of $\Stab_{\Gamma_\En}(\delta)$, which is $\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-images(1)--(3)); it is *not* thereby $\Gamma_\Co$, because a loop of the Coble base does not give an element of that stabilizer without knowing that the Coble base is the divisor modulo it, which is not the actual stack presentation by @thm:coble-chamber-stack-presentations. The geometric comparison with the actual Enriques-cover family is instead the isomorphism $\mathbb T_\Co\simeq i^{-1}j_*\mathbb T_U$ of @thm:coble-boundary-integral-vhs; here the boundary groupoid and all its arrows are those of @thm:coble-equivariant-one-node-boundary. It is not a restriction of the stable arithmetic quotient groupoid.
3. The actual groups are computed by @thm:gamma-co-is-the-stack-monodromy: $\Gamma_\Co=\Orth^+(T_\Co)$ and $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$. This proof uses genuine marked families and endpoint comparison, not identification of their stacks with the arithmetic quotient stacks.
:::

::: {.proof}
1. is @def:gamma-co-groups(1) with @lem:coble-family-base-change, which computes the monodromy of a pullback as the image of the subgroup of $\pi_1$; the comparison with $B$ is @lem:d2-labelled-base-monodromy. 2. is @prop:gamma-co-images for the lattice and the stable arithmetic stabilizer, and @thm:coble-boundary-integral-vhs for the different, actual geometric boundary comparison. 3. is the definition and the two numbered statements named.
:::

*What that does and does not give.* For a free quotient, ordinary covering-space theory gives item 4 outright: @lem:orbifold-monodromy-of-a-quotient states the descended local system and its monodromy group, and @cor:monodromy-of-the-descended-local-system is the faithful case. For the non-free quotient stacks of item 3, the per-loop transport is @lem:orbifold-monodromy-of-a-nonfree-quotient(1)--(2), and @thm:quotient-local-system-descent makes it the monodromy of the descended system: a point of $\bD(T_\Co)$ with nontrivial stabilizer contributes an orbifold point and the descended local system still has monodromy image $\Gamma$. The universal VHS is the pullback of the arithmetic local system along the actual period-stack morphism, with the full marking quotient retained on the source, by @thm:coble-vhs-marking-cover. It is not the stable target system on the unmarked problem. For an arbitrary local system on an arbitrary stack the general statement above is the first isomorphism theorem and needs no more; what the Galois correspondence adds is the covering stack. That correspondence exists as a numbered statement for topological stacks: $\pi_1$ of a pointed topological stack is [@Noo05, Definition 17.5]; a covering of stacks is [@Noo05, Definition 18.10]; the functor from coverings of a pointed connected locally path connected and semilocally $1$-connected stack to $\pi_1$-sets is an equivalence by [@Noo05, Theorem 18.19], which is the Galois correspondence; and the bijection between subgroups of $\pi_1$ and pointed connected coverings, with the existence of a universal cover, is [@Noo05, Corollary 18.20]. The exact sequence of this section is a corollary of that theorem and is not stated there. For the target quotient stack $F_S$ of @cor:monodromy-of-the-descended-local-system-on-f-s, the kernel is $K_\bT=\pi_1\qty(\bD(T_\Co)^+)$; since $\bD(T_\Co)^+$ is a bounded symmetric domain, hence contractible, the monodromy representation of the **tautological target system** is an isomorphism $\pi_1(F_S)\iso\widetilde\Orth^+(T_\Co)$. This uses no identification of $F_S$ with the original moduli stack. The restriction of this target to $D^+\setminus Z_T$ is the corrected ample quotient of @prop:coble-quotient-presentation(2). The actual invariant-marked cover problem instead retains the marked Kähler chambers, as in @thm:coble-chamber-stack-presentations(3); the monodromy of the specified component is proved in @cor:coble-invariant-marking-monodromy. The integral comparison with an actual degenerating Enriques-cover family is @thm:coble-boundary-integral-vhs.
