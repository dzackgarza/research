# Hyperbolic Coxeter polytopes and finite covolume {#sec-hyperbolic-coxeter-polytopes}

::: {.definition #def:arithmetic-group title="Arithmetic group" defines="arithmetic group; arithmetic groups; arithmetic-groups-2|Arithmetic Groups"}

An @{term:def:arithmetic-group} is a @{term:def:group/group} $\Gamma$ that is an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} of $G(\mathbb Q)$ for a linear algebraic @{term:def:group-object/group} $G$ over $\mathbb Q$ with a fixed @{term:def:faithful-rational-representation/faithful} @{term:def:faithful-rational-representation/rational-representation}: $\Gamma$ is @{term:def:commensurability} with $G(\mathbb Z)$.
:::

## The Tits cone

::: {.definition #def:tits-cone defines="closed fundamental chamber; o-c|$\oC$; Tits cone; u|$U$" title="The Tits cone"}

Let $(W,S)$ be a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-gram-form} $G$ (@def:coxeter-gram-form) on $V \definedas \RR^S$ and simple roots $\theset{\alpha_s}_{s\in S}$, and let $W$ act on the @{term:def:dualizable-object/dual} space $V^*$ by the contragredient of its action on $V$.
The @{term:def:tits-cone} is
$$
\oC \definedas \theset{\, f\in V^* \mid f(\alpha_s)\geq 0 \text{ for all } s\in S \,}
,
$$
and the @{term:def:tits-cone/tits-cone} of $(W,S)$ is
$$
U \definedas \Union_{w\in W} w\!\qty{\oC} \iscontainedin V^*
.
$$
When $G$ is @{term:def:polarization/nondegenerate} it identifies $V$ with $V^*$, and $\oC$ becomes the @{term:def:closed-cone/cone} $\theset{v\in V \mid \beta(v,\alpha_s)\geq 0}$ over the closure of a @{term:def:weyl-chamber} in the sense of @def:weyl-chamber.
:::

::: {.theorem #thm:tits-cone title="Properties of the Tits cone"}

Let $(W,S)$, $\oC$ and $U$ be as in @def:tits-cone, and for $f\in \oC$ write $I(f) \definedas \theset{s\in S \mid f(\alpha_s) = 0}$.

1. $U$ is a convex @{term:def:closed-cone/cone}, and $\oC$ is a @{term:def:fundamental-domain/strict-fundamental-domain} for the action of $W$ on $U$: every $W$-orbit in $U$ meets $\oC$ in exactly one point.

2. The @{term:def:group-orbit/stabilizer} of $f\in\oC$ in $W$ is the @{term:def:coxeter-subdiagram/standard-parabolic-subgroup} $W_{I(f)}$ of @def:coxeter-subdiagram.

3. A point $f\in\oC$ lies in the interior of $U$ if and only if $W_{I(f)}$ is finite, that is, if and only if the @{term:def:coxeter-subdiagram} $\Sigma_{I(f)}$ is @{term:def:elliptic-subdiagram/elliptic}.

4. $W$ acts properly discontinuously on the interior of $U$.
:::

::: {.proof proves="thm:tits-cone"}

Parts (1) and (2) are [@Bou08, Ch. V §4 no. 6, Prop. 6 and Cor. of Prop. 5; @Hum90, §5.13, Theorem]. Part (3) is [@Dav08, Theorem D.2.6(iii)], which states that the interior of $U$ is $W\cdot C^f$, where $C^f$ is the union of the open faces of the chamber (@def:tits-cone) with finite @{term:def:group-orbit/stabilizers}. Part (4) is [@Dav08, App. D.2, "Some Consequences", after Theorem D.2.7].
:::

::: {.proposition #prop:tits-cone-spherical title="The Tits cone of a spherical system"}

Let $(W,S)$ be an [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} with @{term:def:tits-cone/tits-cone} @{term:def:tits-cone/u}.
Then $(W,S)$ is @{term:def:coxeter-system-type/spherical} if and only if $U = V^*$.
:::

::: {.proof proves="prop:tits-cone-spherical"}

By @thm:coxeter-type-and-geometry(1), $(W,S)$ is @{term:def:coxeter-system-type/spherical} if and only if $W$ is finite, and $W$ is finite if and only if $U = V^*$ [@Hum90, §5.13, Exercise, and §6.4].
:::

::: {.proposition #prop:euclidean-affine-hyperplane title="The affine action of a euclidean system"}

Let $(W,S)$ be an [irreducible]{.other-sense} @{term:def:euclidean-coxeter-system} (@def:coxeter-group), and let $\ker G = \RR\delta$ as in @prop:euclidean-radical.
Then $W$ stabilizes the affine hyperplane $E \definedas \theset{f\in V^* \mid f(\delta) = 1}$ and acts on it faithfully.
For the @{term:def:euclidean-structure} on $E$ induced by $G$, each $s\in S$ acts on $E$ as the @{term:def:orthogonal-complement/orthogonal} @{term:def:reflection-group/reflection} in the affine hyperplane $E\intersect\theset{f \mid f(\alpha_s) = 0}$ [@Hum90, §6.5].
:::

::: {.proof proves="prop:euclidean-affine-hyperplane"}

This is [@Hum90, §6.5], where the vector $\lambda$ spanning the @{term:def:two-witnesses} is $\delta$.
:::

## Vertices of a Coxeter polytope

::: {.proposition #prop:polytope-vertex-subdiagram title="Vertices and subdiagrams"}

Let $I\iscontainedin S$.

1. If $\Sigma_I$ is @{term:def:elliptic-subdiagram/elliptic} of @{term:def:coxeter-subdiagram/rank} $n$, then $\dim A_I = n$, the @{term:def:orthogonal-complement/orthogonal-complement} $A_I^{\perp L_\RR}$ is a line spanned by a vector of positive @{term:not:lattice-basic-invariants}, and
   $$
   \Intersect_{s\in I} H_s
   $$
   is a single point of $\HH^n_L$, an [ordinary]{.other-sense} vertex of $P$ when it lies in $\overline{P}$.

2. If $\Sigma_I$ is @{term:def:definiteness/parabolic} of @{term:def:coxeter-subdiagram/rank} $n-1$, then $\dim A_I = n$, the form $\restrictionof{\beta_L}{A_I}$ is negative semidefinite with @{term:def:two-witnesses} a line $\RR\eta$ spanned by an @{term:def:orthogonal-complement/isotropic} vector $\eta$, one has $A_I^{\perp L_\RR} = \RR\eta$, and
   $$
   \Intersect_{s\in I}\overline{H_s}
   $$
   meets the closure of $\HH^n_L$ in the single boundary point $[\eta]\in\del\HH^n_L$, an ideal vertex of $P$ when it lies in $\overline P$.
   In this case the negative-definite @{term:def:lattice/lattice} $\eta^{\perp L}/\eta$ has @{term:def:coxeter-group/rank} $n-1$, and the @{term:def:group-orbit/stabilizer} of $[\eta]$ in $W$ is $W_I$, acting on $(\eta^{\perp L}/\eta)\tensor_\ZZ\RR \cong \EE^{\,n-1}$ as the @{term:def:euclidean-coxeter-system/euclidean} @{term:def:reflection-group} with diagram $\Sigma_I$.
:::

::: {.proof proves="prop:polytope-vertex-subdiagram"}
Suppose first that $\Sigma_I$ is @{term:def:elliptic-subdiagram/elliptic} of @{term:def:coxeter-subdiagram/rank} $n$.
Then $G[I,I]$ is @{term:def:definiteness/negative-definite} of @{term:def:coxeter-group/rank} $n$, so the $\alpha_s$ with $s\in I$ are linearly independent and $\dim A_I = n$.
Since $\restrictionof{\beta_L}{A_I}$ is @{term:def:polarization/nondegenerate}, $L_\RR = A_I\perp A_I^{\perp}$, so $A_I^{\perp}$ is a line of @{term:def:signature} $(1,0)$, spanned by a vector $v$ with $v^2 > 0$.
Now $\Intersect_{s\in I}H_s$ is the @{term:def:codomain-of-a-map/image} of $A_I^\perp$ in $\HH^n_L$, a single point.

Suppose instead that $\Sigma_I$ is @{term:def:elliptic-subdiagram/parabolic} of @{term:def:coxeter-subdiagram/rank} $n-1$.
Each connected component of $\Sigma_I$ has a one-dimensional @{term:def:kernel-cokernel} by @def:elliptic-subdiagram, so $\restrictionof{\beta_L}{A_I}$ is negative semidefinite and @{term:def:definiteness}.
Its @{term:def:two-witnesses} is $A_I\intersect A_I^{\perp}$, a @{term:def:isotropic-subspace/totally-isotropic-subspace} of $L_\RR$, hence of dimension at most $\min(n_+,n_-) = 1$; being nonzero it is a line $\RR\eta$ with $\eta^2 = 0$.
Then $\dim A_I = \rank(\restrictionof{\beta_L}{A_I}) + 1 = n$, so $\dim A_I^{\perp} = (n+1) - n = 1$, and $\RR\eta\iscontainedin A_I^\perp$ forces $A_I^{\perp} = \RR\eta$.
The intersection $\Intersect_{s\in I}\overline{H_s}$ is the @{term:def:codomain-of-a-map/image} of $A_I^\perp$ in $\PP(L_\RR)$, the single point $[\eta]$, which lies on $\del\HH^n_L$ because $\eta$ is @{term:def:isotropic-subspace/isotropic}.
Since $\eta$ is @{term:def:isotropic-subspace/isotropic} and $L$ has @{term:def:signature} $(1,n)$, the form induced on $\eta^{\perp}/\eta$ is @{term:def:definiteness/negative-definite} of @{term:def:coxeter-group/rank} $n-1$; and $A_I\iscontainedin\eta^{\perp}$, with $A_I/\RR\eta$ of dimension $n-1$, so $W_I$ acts on $\eta^{\perp}/\eta$ as the @{term:def:reflection-group} of $\Sigma_I$, which is @{term:def:euclidean-structure/euclidean-2} by @def:coxeter-system-type.
:::

::: {.corollary #cor:ideal-vertices-are-parabolic title="Parabolic diagrams at ideal vertices"}

Sending an ideal vertex $[\eta]$ of $P$ to the set $I$ of all @{term:not:coxeter-polytope-faces/walls} of $P$ through $[\eta]$ is a bijection from the ideal vertices of $P$ onto a set of @{term:def:elliptic-subdiagram/parabolic-subdiagrams} of $\Sigma$ of @{term:def:coxeter-subdiagram/rank} $n-1$, and each such $\Sigma_I$ is @{term:def:parabolic-subdiagram/maximal} among the @{term:def:elliptic-subdiagram/parabolic-subdiagrams} of $\Sigma$, in the sense of @def:parabolic-subdiagram.
:::

::: {.proof proves="cor:ideal-vertices-are-parabolic"}
Let $[\eta]$ be an ideal vertex and $I$ the set of @{term:not:coxeter-polytope-faces/walls} through it, so $A_I \iscontainedin \eta^{\perp}$ and $\Sigma_I$ is @{term:def:definiteness/parabolic} of @{term:def:coxeter-subdiagram/rank} $n-1$ by @prop:polytope-vertex-subdiagram.
Suppose $\Sigma_J$ is @{term:def:elliptic-subdiagram/parabolic} with $J\containing I$.
Writing $r\leq 1$ for the dimension of the @{term:def:two-witnesses} of $\restrictionof{\beta_L}{A_J}$, one has $\dim A_J - r = \rank(\restrictionof{\beta_L}{A_J})\leq n_-(L_\RR) = n$, so $\dim A_J\leq n+1$; and $\dim A_J = n+1$ would make $A_J = L_\RR$, whose form is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(1,n)$ rather than negative semidefinite.
Hence $\dim A_J\leq n = \dim A_I$, so $A_J = A_I$ and every @{term:not:coxeter-polytope-faces} indexed by $J$ contains $A_I^{\perp} = \RR\eta$, that is, passes through $[\eta]$.
By the choice of $I$ this gives $J = I$.
:::

## Covolume, compactness, and finite volume

::: {.theorem #thm:coxeter-polytope-volume title="Finite volume and compactness"}

Let $P\iscontainedin\HH^n_L$ be a @{term:def:coxeter-polytope} with finitely many @{term:not:coxeter-polytope-faces/walls} and @{term:def:coxeter-vinberg-diagram} $\Sigma$ (@def:coxeter-vinberg-diagram).

1. $\vol(P) < \infty$ if and only if, in the @{term:def:hyperbolic-model/projective} (@def:hyperbolic-model) model of @def:hyperbolic-model, the closure of $P$ is the convex hull of finitely many points of $\overline{\HH^n_L}$ --- equivalently, of the [ordinary]{.other-sense} and ideal vertices supplied by @prop:polytope-vertex-subdiagram.

2. $P$ is compact if and only if $\vol(P)<\infty$ and $P$ has no ideal vertex; equivalently, if and only if the closure of $P$ in the @{term:def:hyperbolic-model/projective} model is the convex hull of finitely many [ordinary]{.other-sense} vertices.
   By @cor:ideal-vertices-are-parabolic this is the condition that no @{term:def:elliptic-subdiagram/parabolic-subdiagram} of $\Sigma$ of @{term:def:coxeter-subdiagram/rank} $n-1$ is cut out by a set of @{term:not:coxeter-polytope-faces/walls} meeting in $\overline{P}$.

3. $P$ has infinite volume if and only if its closure in the @{term:def:hyperbolic-model/projective} model has a vertex outside $\overline{\HH^n_L}$ [@Vin67, §3, (9); @Vin85, Ch. I §4, no. 1].
:::

::: {.proof proves="thm:coxeter-polytope-volume"}

This is [@Vin67, §3, eqs. (8) and (9)] and [@Vin85, Ch. I, §4.1].
:::

::: {.corollary #cor:coxeter-simplex-volume title="The simplex case"}

Suppose $\abs{S} = n+1$ and $P$ is a simplex, so that its $n+1$ vertices are cut out by the $n+1$ [maximal]{.other-sense} proper @{term:def:coxeter-subdiagram/subdiagrams} $\Sigma_{S\sm\theset{s}}$, $s\in S$.
Then

1. $P$ is compact if and only if every $\Sigma_{S\sm\theset{s}}$ is @{term:def:elliptic-subdiagram/elliptic};

2. $\vol(P) < \infty$ if and only if every $\Sigma_{S\sm\theset{s}}$ is @{term:def:elliptic-subdiagram/elliptic} or @{term:def:definiteness/parabolic}, the ideal vertices being those $s$ for which $\Sigma_{S\sm\theset{s}}$ is @{term:def:elliptic-subdiagram/parabolic};

3. $\vol(P) = \infty$ if and only if some $\Sigma_{S\sm\theset{s}}$ is @{term:def:definiteness/hyperbolic}.
:::

::: {.proof proves="cor:coxeter-simplex-volume"}

Since $P$ is a simplex, the $\alpha_s$ for $s\in S$ form a @{term:def:based-module} of $L_\RR$, and the closure of $P$ in the @{term:def:hyperbolic-model/projective} (@def:hyperbolic-model) model is the convex hull of the $n+1$ points $v_s$, where $v_s$ spans the line $A_{S\sm\theset{s}}^{\perp}$.
So $A_{S\sm\theset{s}} = v_s^{\perp}$, and $\Sigma_{S\sm\theset{s}}$ has the @{term:def:coxeter-gram-form} $\restrictionof{\beta_L}{v_s^\perp}$.
As $L_\RR$ has @{term:def:signature} $(1,n)$, @thm:sylvester gives: $v_s^2 > 0$ exactly when $v_s^{\perp}$ is @{term:def:definiteness/negative-definite}, that is $\Sigma_{S\sm\theset{s}}$ is @{term:def:elliptic-subdiagram/elliptic}; $v_s^2 < 0$ exactly when $v_s^{\perp}$ is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(1,n-1)$, that is $\Sigma_{S\sm\theset{s}}$ is @{term:def:definiteness/hyperbolic}; and $v_s^2 = 0$ exactly when $v_s^{\perp}$ is @{term:def:definiteness}, with @{term:def:two-witnesses} $\RR v_s$.

By @thm:coxeter-polytope-volume(2), $P$ is compact exactly when every $v_s$ lies in $\HH^n_L$, which is (1).
By @thm:coxeter-polytope-volume(3), $\vol(P) = \infty$ exactly when some $v_s$ lies outside $\overline{\HH^n_L}$, which is (3).
By @thm:coxeter-polytope-volume(1), $\vol(P) < \infty$ exactly when every $v_s^2\geq 0$, and then the ideal vertices are the $v_s$ with $v_s^2 = 0$.
The @{term:not:coxeter-polytope-faces/walls} through such an ideal vertex $v_s$ are those indexed by $S\sm\theset{s}$, because $v_s\perp\alpha_s$ would make $v_s$ @{term:def:orthogonal-complement/orthogonal} to a @{term:def:based-module} of $L_\RR$.
So $\Sigma_{S\sm\theset{s}}$ is @{term:def:elliptic-subdiagram/parabolic} by @cor:ideal-vertices-are-parabolic; conversely a @{term:def:elliptic-subdiagram/parabolic} $\Sigma_{S\sm\theset{s}}$ has @{term:def:definiteness} @{term:def:coxeter-gram-form}, so $v_s^2 = 0$.
This is (2).
:::

::: {.theorem #thm:compact-coxeter-simplices title="Compact hyperbolic Coxeter simplices"}

A compact Coxeter simplex in $\HH^n$, in the sense of @cor:coxeter-simplex-volume(1), exists only for $n\in\theset{2,3,4}$ [@Hum90, §6.9].
In $\HH^2$ the compact Coxeter simplices are the triangles of @ex:hyperbolic-triangle-groups with $p,q,r$ all finite and $\tfrac1p + \tfrac1q + \tfrac1r < 1$, and there are infinitely many.
Up to @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:coxeter-diagram/coxeter-diagrams} there are nine compact Coxeter simplices in $\HH^3$ and five in $\HH^4$.
:::

::: {.proof proves="thm:compact-coxeter-simplices"}

The @{term:def:hyperbolic-coxeter/compact-hyperbolic} @{term:def:coxeter-group/coxeter-groups} of [@Hum90, §6.8] are those of an @{term:def:coxeter-diagram/irreducible} @{term:def:coxeter-group/coxeter-system} with @{term:def:polarization/nondegenerate} form $B$, not @{term:def:definiteness/positive-definite}, such that the diagram with any one vertex removed is @{term:def:definiteness/positive-definite}; under $G = -2B$ this is the condition of @cor:coxeter-simplex-volume(1).
That they exist only in @{term:def:coxeter-group/ranks} $3$, $4$ and $5$ is [@Hum90, §6.9].

In @{term:def:coxeter-group/rank} $3$, @cor:coxeter-simplex-volume(1) requires each rank-two @{term:def:coxeter-subdiagram} to be @{term:def:elliptic-subdiagram/elliptic}, that is each $m_{st}$ finite, and @ex:hyperbolic-triangle-groups gives the @{term:def:definiteness/hyperbolic} condition $\tfrac1p + \tfrac1q + \tfrac1r < 1$; the triples $(2,3,r)$ for $r\geq 7$ give infinitely many.

In @{term:def:coxeter-subdiagram/ranks} $4$ and $5$ every @{term:def:coxeter-diagram-edge/edge} of the connected diagram lies in a connected @{term:def:coxeter-subdiagram} on three vertices, which is @{term:def:elliptic-subdiagram/elliptic} and hence $A_3$, $B_3$ or $H_3$ by @thm:spherical-classification, so every $m_{st}\in\theset{2,3,4,5}$.
An enumeration of the @{term:def:coxeter-matrix/coxeter-matrices} of @{term:def:coxeter-group/ranks} $4$ and $5$ with entries in $\theset{2,3,4,5}$, keeping those with connected diagram, @{term:not:schlafli-matrix-normalization} of @{term:def:signature} $(n-1,1)$ and every diagram with one vertex removed @{term:def:definiteness/positive-definite}, computed with floating-point eigenvalues and reduced modulo permutations of $S$, gives $9$ classes in @{term:def:coxeter-group/rank} $4$ and $5$ classes in @{term:def:coxeter-group/rank} $5$.
:::

::: {.example #ex:hyperbolic-triangle-groups title="Triangle groups"}

Let $2\leq p\leq q\leq r\leq\infty$ and let $\Sigma$ be the rank-three diagram with $m_{12} = p$, $m_{13} = q$, $m_{23} = r$.
A @{term:def:coxeter-polytope} realizing $\Sigma$ is a triangle with angles $\pi/p$, $\pi/q$, $\pi/r$, an angle $0$ being read as an ideal vertex, and the type of $\Sigma$ is decided by the angle sum:
$$
\frac1p + \frac1q + \frac1r
\;\begin{cases}
> 1 & \text{spherical, and the triangle lies in } S^2;\\
= 1 & \text{euclidean, and the triangle lies in } \EE^2;\\
< 1 & \text{hyperbolic, and the triangle lies in } \HH^2.
\end{cases}
$$
In the @{term:def:definiteness/hyperbolic} case the triangle has area $\pi\qty{1 - \tfrac1p - \tfrac1q - \tfrac1r}$ by the Gauss--Bonnet theorem, so every @{term:def:definiteness/hyperbolic} triangle @{term:def:group/group} has finite @{term:def:covolume}; it is cocompact exactly when $p,q,r$ are all finite, and each entry equal to $\infty$ contributes one ideal vertex.
The @{term:def:coxeter-system-type/spherical} solutions are $(2,2,r)$, $(2,3,3)$, $(2,3,4)$ and $(2,3,5)$, which are the rank-three entries $I_2(r)\times A_1$, $A_3$, $B_3$ and $H_3$ of @thm:spherical-classification; the @{term:def:euclidean-structure/euclidean-2} solutions are $(2,3,6)$, $(2,4,4)$ and $(3,3,3)$, which are $\tilde G_2$, $\tilde C_2$ and $\tilde A_2$.
:::

::: {.corollary #cor:coxeter-polytope-acute title="Coxeter polytopes are acute-angled"}

Every dihedral angle of a @{term:def:coxeter-polytope} in $\EE^n$, $S^n$ or $\HH^n$ is at most $\pi/2$.
:::

::: {.proof proves="cor:coxeter-polytope-acute"}

By @def:coxeter-polytope each dihedral angle is $\pi/m$ for an integer $m\geq 2$.
:::

## Vinberg's algorithm

::: {.theorem #thm:vinberg-algorithm title="Vinberg’s algorithm for a fundamental chamber"}

Let $\Gamma\iscontainedin\Orth(L)$ be an @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:reflection-in-a-vector/reflection} subgroup of a @{term:not:reflection-groups-sign-convention} $L$.
Vinberg's algorithm constructs a fundamental chamber (@def:weyl-chamber) $P\iscontainedin\HH^n$ for $\Gamma$ as follows [@Vin75, §1.4 and §3.2].

1. **Control vector.** Choose a generic positive-norm vector $v_0\in C_L^+$.
   Its @{term:def:group-orbit/stabilizer} in $\Gamma$ is the @{term:def:reflection-group} (@def:group) of the finite @{term:def:coxeter-subdiagram} of roots @{term:def:orthogonal-complement/orthogonal} to $v_0$, which are used as the first @{term:not:coxeter-polytope-faces/walls}.

2. **Enumeration by height.** Seek @{term:def:saturation/primitive} vectors $v\in L$ with $v^2 < 0$, $s_v\in\Gamma$, and @{term:not:hyperbolic-polytope-setting/mirror} $H_v$ meeting the current @{term:def:closed-cone/cone} $\tilde P$.
   Order the candidate roots by increasing height
   $$
   h(v) \definedas \frac{-2\,(v_0\cdot v)}{v^2}
   ,
   $$
   and process them in successive batches of increasing height.

3. **Acceptance / pruning.** A candidate root $v$ at the current height is kept only if its @{term:not:hyperbolic-polytope-setting/mirror} bounds the chamber on the side containing $v_0$; equivalently, the inward normals of accepted @{term:not:coxeter-polytope-faces/walls} pair non-negatively, so $v$ is accepted iff $v\cdot r_i \geq 0$ for every previously accepted root $r_i$ (a @{term:not:hyperbolic-polytope-setting/mirror} with some $v\cdot r_i < 0$ would cut into the interior of $\tilde P$). Roots whose hyperplanes do not bound $\tilde P$ are discarded.

4. **Diagram.** The algorithm proceeds until $\tilde P$ becomes a convex polytope of finite volume.
   The Gram matrix of the accepted simple roots then determines the @{term:def:coxeter-vinberg-diagram} of $P$ (@def:coxeter-vinberg-diagram).

The algorithm terminates in finitely many steps if and only if $\Gamma$ has finite @{term:def:covolume} in $\Orth(L)$.
:::

::: {.proof proves="thm:vinberg-algorithm"}

The algorithm is [@Vin75, §1.4]; its form for a @{term:not:reflection-groups-sign-convention}, and the [equivalence]{.other-sense} of finite @{term:def:index} $[\Orth(L):\Gamma]<\infty$ with termination, are [@Vin75, §3.2].
:::

::: {.definition #def:lanner-subgraph title="Lannér subgraph" defines="Lannér subgraph; quasi-lann-r-subgraph|quasi-Lannér subgraph"}

Let $D$ be a @{term:def:elliptic-subdiagram/hyperbolic-subdiagram} of a @{term:def:coxeter-vinberg-diagram}.
Then $D$ is a @{term:def:lanner-subgraph} if all of its proper @{term:def:coxeter-subdiagram/subdiagrams} are @{term:def:elliptic-subdiagram/elliptic}, and a @{term:def:lanner-subgraph/quasi-lann-r-subgraph} if each of its proper @{term:def:coxeter-subdiagram/subdiagrams} is @{term:def:elliptic-subdiagram/elliptic} or connected @{term:def:definiteness/parabolic}.
:::

::: {.proposition #prop:lanner-simplices title="Lannér subgraphs and hyperbolic Coxeter simplices"}

Let $D$ be a @{term:def:coxeter-subdiagram} without @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edges} on $d+1$ vertices.

1. If $D$ is a @{term:def:lanner-subgraph}, respectively a @{term:def:lanner-subgraph/quasi-lann-r-subgraph}, then there is a compact, respectively finite-volume, Coxeter simplex in $\HH^d$ with @{term:def:coxeter-diagram} $D$.

2. Conversely, the @{term:def:coxeter-diagram} of a compact, respectively finite-volume, Coxeter simplex in $\HH^d$ is a @{term:def:lanner-subgraph}, respectively a @{term:def:lanner-subgraph/quasi-lann-r-subgraph}.
:::

::: {.proof proves="prop:lanner-simplices"}

This is [@LM22, §3.4], stated there for the cosine matrix $C_W$ with diagonal entries $2$, which is $-G$ for the @{term:def:coxeter-gram-form} $G$ of @def:coxeter-gram-form.
There a @{term:def:coxeter-group} is Lannér, respectively quasi-Lannér, if $\det C_W < 0$ and every proper subset of $S$ generates a @{term:def:coxeter-system-type/spherical}, respectively @{term:def:coxeter-system-type/spherical} or [irreducible]{.other-sense} affine, @{term:def:coxeter-group}; these are the @{term:def:elliptic-subdiagram/elliptic} and connected @{term:def:elliptic-subdiagram/parabolic-subdiagrams} of @def:coxeter-system-type.
These conditions agree with those of @def:lanner-subgraph.
A Lannér or quasi-Lannér @{term:def:coxeter-group} of @{term:def:coxeter-group/rank} $d+1$ has $C_W$ of @{term:def:signature} $(d,1)$ [@LM22, §3.4], so $D$ is @{term:def:definiteness/hyperbolic}.
Conversely, if $G$ has @{term:def:signature} $(1,d)$, then $C_W$ has exactly one negative eigenvalue and $\det C_W < 0$.
:::

::: {.theorem #thm:vinberg-completeness-criterion title="A sufficient criterion for completeness"}

Let $\Gamma$ be a @{term:def:coxeter-vinberg-diagram} without @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edges}, obtained from a run of @thm:vinberg-algorithm.
If $\Gamma$ contains no @{term:def:lanner-subgraph}, and every connected @{term:def:elliptic-subdiagram/parabolic-subdiagram} of $\Gamma$ is contained in a @{term:def:parabolic-subdiagram} of [maximal]{.other-sense} @{term:def:coxeter-subdiagram/rank}, then $\Gamma$ is [complete]{.other-sense}: the accepted roots bound a finite-volume polytope and the algorithm may be stopped.
:::

::: {.proof proves="thm:vinberg-completeness-criterion"}

This is the sufficient direction of [@Vin75, Thm. 2.6 bis], in the form used in [@Ale22, proof of Thm. 1.5].
:::

## The cusps of the quotient

::: {.proposition #prop:cusp-cross-section title="The stabilizer of an ideal vertex"}

Let $P$ be a finite-volume @{term:def:coxeter-polytope} with @{term:def:reflection-group} $W$, let $[\eta]$ be an ideal vertex of $P$, and let $I$ be the set of @{term:not:coxeter-polytope-faces/walls} of $P$ through $[\eta]$.
Then the @{term:def:group-orbit/stabilizer} of $[\eta]$ in $W$ is $W_I$, and $W_I$ acts on $(\eta^{\perp L}/\eta)\tensor_\ZZ\RR\cong\EE^{\,n-1}$ as a @{term:def:euclidean-coxeter-system/euclidean} @{term:def:reflection-group} with a compact @{term:def:fundamental-domain}.
:::

::: {.proof proves="prop:cusp-cross-section"}

By @cor:ideal-vertices-are-parabolic, $\Sigma_I$ is @{term:def:definiteness/parabolic} of @{term:def:coxeter-subdiagram/rank} $n-1$, and by @prop:polytope-vertex-subdiagram(2) the @{term:def:group-orbit/stabilizer} of $[\eta]$ is $W_I$, acting on $\EE^{\,n-1}$ as the @{term:def:euclidean-coxeter-system/euclidean} @{term:def:reflection-group} with diagram $\Sigma_I$.
By @prop:parabolic-subdiagram-product, $W_I$ is the direct product of the [irreducible]{.other-sense} @{term:def:euclidean-coxeter-system/euclidean} @{term:def:coxeter-group/coxeter-systems} $(W_{I_j}, I_j)$ of the components $\Sigma_{I_j}$ of $\Sigma_I$.
By @thm:coxeter-type-and-geometry(2), each $W_{I_j}$ acts on a @{term:def:euclidean-structure/euclidean-space} of dimension $\abs{I_j} - 1$ with a @{term:def:euclidean-structure/euclidean-2} simplex as @{term:def:fundamental-domain}.
These dimensions add up to $\sum_j(\abs{I_j}-1) = \rank\Sigma_I = n-1$, so the product of these simplices is a compact @{term:def:fundamental-domain} for $W_I$ on $\EE^{\,n-1}$.
:::

::: {.proposition #prop:maximal-parabolic-ideal-vertices title="Maximal parabolic subdiagrams of a finite-volume Coxeter polytope"}

Let $P\iscontainedin\HH^n_L$ be a @{term:def:coxeter-polytope} with finitely many @{term:not:coxeter-polytope-faces/walls} $H_s = \alpha_s^{\perp}$, $s\in S$, and @{term:def:coxeter-vinberg-diagram} $\Sigma$ (@def:coxeter-vinberg-diagram), and suppose $\vol(P) < \infty$.

1. Sending an ideal vertex of $P$ to the set of @{term:not:coxeter-polytope-faces/walls} of $P$ through it is a bijection from the ideal vertices of $P$ onto the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $\Sigma$ (@def:parabolic-subdiagram), and every @{term:def:parabolic-subdiagram} of $\Sigma$ has @{term:def:coxeter-subdiagram/rank} $n-1$.

2. If every $\alpha_s$ lies in $L$, then every ideal vertex of $P$ is $[\eta]$ for a unique @{term:def:saturation/primitive} @{term:def:orthogonal-complement/isotropic} vector $\eta\in L$ in the closure of $C_L^+$.

3. Let $M$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(2,n+1)$, let $I\iscontainedin M$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattice of @{term:def:coxeter-group/rank} $1$, and let $L = I^{\perp M}/I$.
   Then $J\mapsto J/I$ is a bijection from the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} sublattices $J\iscontainedin M$ of @{term:def:coxeter-group/rank} $2$ that contain $I$ onto the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattices of $L$ of @{term:def:coxeter-group/rank} $1$.
   For an @{term:def:arithmetic-group} $\Gamma\leq\Orth(M)$ that @{term:def:group-orbit/preserves} a connected component $D$ of the @{term:def:hsd-period-domain/period-domain} of $M$, the @{term:def:hsd-boundary-component/rational-boundary-component} of each such $J$ contains that of $I$ in its boundary, and the $1$-cusps of $\bbcpt{D/\Gamma}$ incident to the $0$-cusp of $I$, in the sense of [@Sca87, (2.1.10)], are the $\Gamma$-orbits of these $J$.
:::

::: {.proof proves="prop:maximal-parabolic-ideal-vertices"}

(1) By @cor:ideal-vertices-are-parabolic the map is @{term:def:injective-map/injective}, and its values are @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of @{term:def:coxeter-subdiagram/rank} $n-1$.
Let $\Sigma_J$ be a @{term:def:elliptic-subdiagram/parabolic-subdiagram}.
By @cor:coxeter-polytope-acute, $P$ is acute-angled, so [@Vin85, Ch. I, Prop. 3.2] applies: let $c_j > 0$, $j\in J$, be the coefficients of a linear relation among the rows of $G[J,J]$; then $u \definedas \sum_{j\in J} c_j\alpha_j$ is nonzero, @{term:def:isotropic-subspace/isotropic} and @{term:def:orthogonal-complement/orthogonal} to every $\alpha_j$ with $j\in J$, and $[u]\in\overline P$.
Let $\hat P$ be the continuation of $P$ in the @{term:def:hyperbolic-model/projective} @{term:def:spheres}&#32;[@Vin85, Ch. I, §4.1]; it is the convex hull of its finitely many vertices, and since $\vol(P) < \infty$ it equals $\overline P$ [@Vin85, Ch. I, §4.1].
Let $F$ be the face of $\hat P$ that contains $[u]$ in its relative interior.
Then $F\iscontainedin\overline P\iscontainedin\overline{\HH^n_L}$, and in an affine chart $\overline{\HH^n_L}$ is a @{term:def:closed-subset/closed} ellipsoid, which is strictly convex; a segment in it whose interior meets the boundary is a single point, so $F = \theset{[u]}$ is a vertex of $\hat P$.
Since $\vol(P) < \infty$, the complex of $\hat P$ equals the extended complex of $P$ [@Vin85, Ch. I, §4.1], so the vertex $[u]$, which lies on the boundary of $\HH^n_L$, is a vertex at infinity of $P$.
By [@Vin85, Ch. I, Thm. 3.2], the set of @{term:not:coxeter-polytope-faces/walls} through $[u]$ is a @{term:def:elliptic-subdiagram/parabolic-subdiagram} of @{term:def:coxeter-subdiagram/rank} $n-1$, and it contains $J$ because $u\perp\alpha_j$ for $j\in J$.
So every @{term:def:parabolic-subdiagram} $\Sigma_J$ has @{term:def:coxeter-subdiagram/rank} $n-1$ and is the set of @{term:not:coxeter-polytope-faces/walls} through $[u]$.
By @prop:polytope-vertex-subdiagram(2), $[u]$ is the point cut out by $\Sigma_J$, and it lies in $\overline P$, so it is an ideal vertex of $P$ with set of @{term:not:coxeter-polytope-faces/walls} $J$; the map is surjective.

(2) Let $[\eta]$ be an ideal vertex and $K\iscontainedin S$ its set of @{term:not:coxeter-polytope-faces/walls}.
By @prop:polytope-vertex-subdiagram(2), $\RR\eta = A_K^{\perp}$, and $A_K$ is spanned by vectors of $L$, so $A_K^{\perp}$ is spanned by a vector of $L\tensor_\ZZ\QQ$.
Hence $\RR\eta\intersect L$ is a @{term:def:saturation/primitive-sublattice} of @{term:def:coxeter-group/rank} $1$ of $L$, spanned by $\pm\eta_0$ with $\eta_0$ @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}, and exactly one of $\pm\eta_0$ lies in the closure of $C_L^+$.

(3) A @{term:def:isotropic-subspace/totally-isotropic} $J\containing I$ lies in $I^{\perp M}$, and the form of $L$ is induced from that of $I^{\perp M}$, so $J/I$ is @{term:def:isotropic-subspace/isotropic}.
The sublattice $I^{\perp M}$ is @{term:def:saturation/primitive} in $M$, so $J$ is @{term:def:saturation/primitive} in $M$ if and only if it is @{term:def:saturation/primitive} in $I^{\perp M}$, that is, $I^{\perp M}/J\cong L/(J/I)$ is @{term:def:group/torsion-free}, that is, $J/I$ is @{term:def:saturation/primitive} in $L$.
Conversely the preimage in $I^{\perp M}$ of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattice $\ell\iscontainedin L$ of @{term:def:coxeter-group/rank} $1$ is a sublattice $J$ of @{term:def:coxeter-group/rank} $2$ containing $I$; the product of two vectors of $J$ equals the product of their @{term:def:codomain-of-a-map/images} in $\ell$, which is $0$, so $J$ is @{term:def:isotropic-subspace/totally-isotropic}, and it is @{term:def:saturation/primitive} by the previous sentence.
The two constructions are inverse to each other.

The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} sublattices of $M$ correspond to the @{term:def:hsd-boundary-component/rational-boundary-components} of $D$, compatibly with the action of $\Gamma$, and $E\iscontainedin E'$ if and only if the @{term:def:hsd-boundary-component} of $E$ lies in the boundary of that of $E'$ [@Sca87, §2.1]; this gives the first assertion.
The $0$-cusps and $1$-cusps of $\bbcpt{D/\Gamma}$ are the $\Gamma$-orbits of those of @{term:def:coxeter-group/rank} $1$ and $2$ [@Sca87, §2.1, (2.1.3)--(2.1.4)], and the $1$-cusp of $E$ is incident to the $0$-cusp of $I$ when every $\Gamma$-translate of $I$ lies in some $\Gamma$-translate of $E$ [@Sca87, (2.1.10)].
Since $\gamma I\iscontainedin\gamma' E$ implies $\delta\gamma I\iscontainedin\delta\gamma' E$ for every $\delta\in\Gamma$, this holds if and only if $I\iscontainedin\gamma E$ for some $\gamma\in\Gamma$, that is, if and only if the $\Gamma$-orbit of $E$ contains a sublattice $J\containing I$.
:::

## Matrices, graphs and signs

::: {.definition #def:block-diagonal-matrix title="Block diagonal matrix" defines="block diagonal matrix"}

A @{term:def:block-diagonal-matrix} is a square matrix of the form
$$
\begin{pmatrix} A_1 & & 0\\ & \ddots & \\ 0 & & A_k\end{pmatrix}
$$
in which each block $A_i$ is a square matrix and all entries outside the blocks are zero; for $k=2$ it is $\begin{pmatrix} A & 0\\ 0& B\end{pmatrix}$ [@Lee13, Example 10.7].
:::

::: {.definition #def:maximal-clique title="Maximal clique" defines="clique; maximal clique of a graph; maximal clique"}

A @{term:def:maximal-clique} of a graph is a [complete]{.other-sense} subgraph [@Bon06, §13.1].
A @{term:def:maximal-clique/maximal-clique} is a @{term:def:maximal-clique} that is not contained in a larger @{term:def:maximal-clique}.
:::

::: {.definition #def:positive-sign-structure title="Positive sign structure" defines="positive sign structure; positive-sign-structures|positive sign structures"}

Let $N$ be a @{term:def:lattice/lattice}.
A @{term:def:positive-sign-structure} on $N$ is a choice of an @{term:def:free-module-orientation/orientation} of a @{term:def:maximal-positive-definite-subspace} of $N\otimes\RR$.
All such subspaces admit a coherent @{term:def:orientation-classes/orientation}, because the @{term:def:orthogonal-complement/orthogonal} projection of one such subspace onto another is an @{term:def:isomorphism-of-objects/isomorphism}&#32;[@AD15, §3.7].
:::
