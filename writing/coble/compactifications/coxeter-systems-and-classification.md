# Coxeter systems and their classification

::: {#rmk:coxeter-sign-convention .remark title="Sign convention"}

Simple roots are negative-definite directions of @{term:not:lattice-basic-invariants} $-2$, following the algebraic-geometry convention of @def:root-lattice, so a @{term:def:coxeter-system-type/spherical} @{term:def:coxeter-group/coxeter-system} has a @{term:def:definiteness/negative-definite} @{term:def:coxeter-gram-form}.
:::

## Gram forms and geometric representations

::: {.definition #def:coxeter-gram-form title="The Gram form of a Coxeter matrix" defines="Gram form; g-m|$G(M)$; gram-forms|Gram forms"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$.
The @{term:def:coxeter-gram-form} of $M$ is the @{term:def:form-axioms/symmetric} bilinear form $G(M)$ on the real vector space $\RR^S$ with @{term:def:based-module} $\theset{\alpha_s}_{s\in S}$ determined by
$$
G(M)_{st} \definedas \beta(\alpha_s,\alpha_t) = 2\cos\!\qty{\frac{\pi}{m_{st}}}
,
$$
read on the diagonal as $G(M)_{ss} = 2\cos\pi = -2$, and as $G(M)_{st} = 2$ when $m_{st} = \infty$.
:::

The rank-two case is visible in the elementary chamber of angle $\pi/m$:

![Two reflecting lines bound a chamber of angle $\pi/m$.](/rendered/chamber_pi_m.png){#fig-coxeter-rank-two-chamber}

For $m=3$, the roots of $A_2$ meet at angle $2\pi/3$, while their perpendicular @{term:not:hyperbolic-polytope-setting/mirrors} bound a chamber of angle $\pi/3$:

::: {#fig-coxeter-a2-roots-mirrors .figure}
![](/rendered/A2RootSystem.png){fig-alt="The six A₂ roots and three mirror lines"}

The simple roots and reflecting @{term:not:hyperbolic-polytope-setting/mirrors} of $A_2$.
:::

::: {.definition #def:geometric-representation title="Geometric representation of a Coxeter group" defines="geometric representation of a Coxeter group; geometric representation"}

Let $(W,S)$ be a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-matrix} $(m_{st})$ (@def:coxeter-matrix).
Let $V$ be a real vector space with @{term:def:based-module} $\theset{\alpha_s}_{s\in S}$, and let $B$ be the @{term:def:form-axioms/symmetric} bilinear form on $V$ with
$$
B(\alpha_s,\alpha_t)=-\cos\frac{\pi}{m_{st}},
$$
read as $-1$ when $m_{st}=\infty$.
For $s\in S$ put $\sigma_s(\lambda)=\lambda-2B(\alpha_s,\lambda)\alpha_s$.
There is a unique homomorphism $\sigma\colon W\to\operatorname{GL}(V)$ with $\sigma(s)=\sigma_s$, and $\sigma(W)$ @{term:def:group-orbit/preserves} $B$.
This homomorphism is the @{term:def:geometric-representation/geometric-representation} of $W$ [@Hum90, §5.3].
:::

::: {.theorem #thm:coxeter-geometric-representation title="The faithful geometric representation"}
For a @{term:def:coxeter-matrix} $M$, the @{term:def:reflection-in-a-vector/reflections} $s_{\alpha_s}(x)=x+G(M)(x,\alpha_s)\alpha_s$ preserve $G(M)$, and $s\mapsto s_{\alpha_s}$ extends to an @{term:def:injective-map/injective} homomorphism from the @{term:def:coxeter-group} $W(M)$ of @def:coxeter-group to $\Orth(\RR^S, G(M))$ [@Bou08, Ch. V §4 no. 3, Prop. 3, and no. 4, Cor. 2 of Th. 1; @Hum90, §5.3, Proposition, and §5.4, Corollary].
:::

::: {.proof proves="thm:coxeter-geometric-representation"}
The cited @{term:def:geometric-representation/geometric-representation} theorem applies to the real vector space with @{term:def:based-module} indexed by $S$, without an assumption of integrality on its Gram matrix. The cited authors use the form $B_M(\alpha_s,\alpha_t)=-\cos(\pi/m_{st})$, so $G(M)=-2B_M$, and their @{term:def:reflection-in-a-vector/reflection} $\sigma_s(x)=x-2B_M(\alpha_s,x)\alpha_s$ is the @{term:def:reflection-in-a-vector/reflection} $s_{\alpha_s}(x)=x+\beta(x,\alpha_s)\alpha_s$.
:::

::: {.example #ex:coxeter-form-values title="The values at small orders"}

The entries $2\cos(\pi/m)$ of @def:coxeter-gram-form at the orders $m\leq 6$ and $m = \infty$ are
$$
\begin{array}{c|cccccc}
m & 2 & 3 & 4 & 5 & 6 & \infty \\\hline
2\cos(\pi/m) & 0 & 1 & \sqrt2 & \dfrac{1+\sqrt5}{2} & \sqrt3 & 2
\end{array}
$$
:::

## Classification by definiteness

::: {.definition #def:coxeter-system-type title="Spherical Coxeter systems" defines="spherical Coxeter system; elliptic Coxeter system; spherical|spherical; elliptic|elliptic"}
An @{term:def:coxeter-diagram/irreducible} @{term:def:coxeter-group/coxeter-system} is @{term:def:coxeter-system-type/spherical}, also called @{term:def:coxeter-system-type/elliptic}, if the @{term:def:coxeter-gram-form} of its @{term:def:coxeter-matrix} is @{term:def:definiteness/negative-definite}.
:::

::: {.definition #def:euclidean-coxeter-system title="Euclidean Coxeter systems" defines="euclidean Coxeter system; parabolic Coxeter system; euclidean|euclidean; parabolic|parabolic; initial-euclidean|Euclidean"}
An [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} is @{term:def:euclidean-coxeter-system/euclidean}, also called @{term:def:euclidean-coxeter-system/parabolic}, if its @{term:def:coxeter-gram-form} is negative semidefinite with one-dimensional @{term:def:two-witnesses}.
:::

::: {#not:schlafli-matrix-normalization .notation title="The opposite normalization" defines="Schläfli matrix; c|$C$"}

Much of the reflection-group literature normalizes simple roots to $\alpha_s^2 = +2$ and attaches to $M$ the @{term:not:schlafli-matrix-normalization} $C_{st} = -2\cos(\pi/m_{st})$, with $C_{ss} = 2$.
Then $C = -G(M)$, and the definiteness conditions of @def:coxeter-system-type are read with the opposite sign: a @{term:def:coxeter-system-type/spherical} system has $C$ @{term:def:definiteness/positive-definite}.
:::

The @{term:def:definiteness/lorentzian-signature} condition on an [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} of @{term:def:coxeter-group/rank} $n$ is $\operatorname{sig}(\RR^S,G)=(1,n-1,0)$. The more restrictive definition of a @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-system}, which imposes a condition on its chamber, is @def:hyperbolic-coxeter. A form with at least two positive directions satisfies none of the @{term:def:coxeter-system-type/spherical}, @{term:def:euclidean-coxeter-system/euclidean}, or @{term:def:definiteness/lorentzian-signature} conditions.

For @{term:def:coxeter-subdiagram/subdiagrams}, @def:elliptic-subdiagram specifies the terminology for the corresponding conditions. If a @{term:def:elliptic-subdiagram/parabolic-subdiagram} has $k$ vertices in $c$ connected components, its Gram matrix is the direct sum of the component matrices. The @{term:def:two-witnesses} therefore has dimension $c$, and the @{term:def:coxeter-group/rank} is $k-c$.

::: {.proposition #prop:coxeter-type-signature title="The three types by signature"}

Let $(W,S)$ be an [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} of @{term:def:coxeter-group/rank} $n$ with @{term:def:coxeter-gram-form} $G$, and let $\operatorname{sig}(\RR^S, G) = (p,q,r)$ be the @{term:def:signature} of @def:signature.
Then $(W,S)$ is @{term:def:coxeter-system-type/spherical} if and only if $(p,q,r) = (0,n,0)$, @{term:def:euclidean-coxeter-system/euclidean} if and only if $(p,q,r) = (0,n-1,1)$, and its form is @{term:def:definiteness/lorentzian} if and only if $(p,q,r) = (1,n-1,0)$.
:::

::: {.proof proves="prop:coxeter-type-signature"}

By @thm:sylvester, $p+q+r = n$.
The form $G$ is @{term:def:definiteness/negative-definite} exactly when $q = n$.
It is negative semidefinite exactly when $p = 0$, and then $\ker G$ has @{term:def:coxeter-group/rank} $1$ exactly when $r = 1$, that is $q = n-1$.
It is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(1,n-1)$ exactly when $r = 0$, $p = 1$ and $q = n-1$.
:::

::: {.theorem #thm:coxeter-type-and-geometry title="The geometry of the three types"}

Let $(W,S)$ be an [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} of @{term:def:coxeter-group/rank} $n$ with @{term:def:coxeter-gram-form} $G$.

1. $(W,S)$ is @{term:def:coxeter-system-type/spherical} if and only if $W$ is finite.
   In that case $W$ acts on the unit @{term:def:spheres} of the @{term:def:definiteness/positive-definite} space $(\RR^S, -G)$ as a finite @{term:def:reflection-group} (@def:group) whose @{term:def:fundamental-domain} is a @{term:def:coxeter-system-type/spherical} simplex [@Bou08, Ch. V §4 no. 8, Th. 2 and Prop. 9].

2. $(W,S)$ is @{term:def:euclidean-coxeter-system/euclidean} if and only if $W$ is infinite and admits a @{term:def:permutation-representation/faithful} action on a @{term:def:euclidean-structure/euclidean-space} $\EE^{\,n-1}$ as a discrete @{term:def:group/group} generated by $n$ affine @{term:def:reflection-group/reflections}, with @{term:def:fundamental-domain} a @{term:def:euclidean-coxeter-system/euclidean} simplex [@Bou08, Ch. V §4 no. 9, Lemma 2 and Props. 10 and 11].

3. If the @{term:def:coxeter-gram-form} is @{term:def:definiteness/lorentzian}, then $\RR^S$ with the form $G$ is a model of @{term:def:definiteness/hyperbolic} $(n-1)$-space in the sense of @def:hyperbolic-model, and the @{term:def:reflection-in-a-vector/reflections} $s_{\alpha_s}$ generate a discrete subgroup of its isometry @{term:def:group/group} whose @{term:def:fundamental-domain} is the @{term:def:coxeter-polytope}
   $$
   P \definedas \theset{\, [v] \in \HH^{\,n-1} \mid \beta(v,\alpha_s)\geq 0 \text{ for all } s\in S \,}
   $$
   of @def:coxeter-polytope and [@Vin67, §1; @Vin85, Introduction, no. 1].
:::

::: {.proof proves="thm:coxeter-type-and-geometry"}

All three follow from [@Hum90, §§6.4, 6.5 and 6.8] and the cited results of Bourbaki, with $G=-2B$ for their invariant form $B$. Thus positive definiteness for $B$ corresponds to negative definiteness for $G$.

In (1), since $-G=2B$, the homothety $v\mapsto v/\sqrt2$ identifies the $B$-unit @{term:def:path-connectedness/sphere} with the $(-G)$-unit @{term:def:path-connectedness/sphere} and @{term:def:commutative-diagram/commutes} with every @{term:def:reflection-in-a-vector/reflection}. The @{term:def:closed-subset/closed} @{term:def:closed-cone/cone} $\overline{C}_0$ on which every $B(\alpha_s,-)$ is nonnegative is a @{term:def:fundamental-domain} (see [@Bou08, Ch. V §4 no. 8, Prop. 9]). It is a simplicial @{term:def:closed-cone/cone} because the $\alpha_s$ form a @{term:def:based-module}, so it meets the @{term:def:path-connectedness/sphere} in a @{term:def:coxeter-system-type/spherical} simplex.
In (2) the @{term:def:euclidean-structure/euclidean-space} is the affine hyperplane $A$ of [@Bou08, Ch. V §4 no. 9, Prop. 10]. Its translation space is @{term:def:dualizable-object/dual} to $\RR^S/\ker G$, and $G$ identifies it with $\RR^S/\ker G$, of dimension $n-1$. The affine [reflections]{.other-sense} are the restrictions of the contragredient @{term:def:reflection-in-a-vector/reflections} of the $s_{\alpha_s}$ to $A$, and discreteness is properness of the action.
In (3) the hyperboloid inside the @{term:def:polarization/nondegenerate} space $(\RR^S,G)$ is the model of $\HH^{n-1}$ of @def:hyperbolic-model, and $P$ is the chamber of @def:coxeter-polytope.
:::

## Subdiagrams and the inheritance of signature

::: {.definition #def:coxeter-subdiagram defines="subdiagram; sigma-i|$\Sigma_I$; rank of a subdiagram; w-i|$W_I$; standard parabolic subgroup; subdiagrams|subdiagrams; standard-parabolic-subgroups|standard parabolic subgroups; rank; ranks; parabolic subgroups; initial-subdiagram|Subdiagram" title="Subdiagrams of a Coxeter diagram"}

Let $\Sigma$ be the @{term:def:coxeter-diagram} of the @{term:def:coxeter-group/coxeter-system} $(W,S)$ and let $I\iscontainedin S$.
The @{term:def:coxeter-subdiagram} $\Sigma_I$ is the induced diagram on $I$, with @{term:def:coxeter-matrix} $M[I,I]$ and @{term:def:coxeter-gram-form} the principal submatrix $G[I,I]$.
The @{term:def:coxeter-subdiagram/rank} of $\Sigma_I$ is the @{term:def:coxeter-subdiagram/rank} of $G[I,I]$.
The subgroup
$$
W_I \definedas \generators{\, s \mid s\in I \,} \leq W
$$
is the @{term:def:coxeter-subdiagram/standard-parabolic-subgroup} determined by $I$, and $(W_I, I)$ is a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-matrix} $M[I,I]$ [@Bou08, Ch. IV §1 no. 8, Th. 2; @Hum90, §5.5, Theorem].
:::

::: {#rmk:parabolic-subgroups-and-subdiagrams .remark title="Parabolic subgroups and parabolic subdiagrams"}

The subgroup $W_I$ is a @{term:def:coxeter-subdiagram/standard-parabolic-subgroup} for every subset $I\iscontainedin S$, whatever the definiteness of $G[I,I]$.
The @{term:def:coxeter-subdiagram} $\Sigma_I$ is @{term:def:elliptic-subdiagram/parabolic} when each of its connected components is @{term:def:euclidean-coxeter-system/euclidean}.
:::

## Elliptic and parabolic subdiagrams

::: {.definition #def:elliptic-subdiagram defines="elliptic subdiagram; parabolic subdiagram; hyperbolic subdiagram; parabolic-subdiagrams|parabolic subdiagrams; elliptic-subdiagrams|elliptic subdiagrams; elliptic|elliptic; parabolic; hyperbolic; parabolics; initial-parabolic|Parabolic; initial-elliptic-subdiagrams|Elliptic subdiagrams" title="Elliptic subdiagrams"}

Let $G$ be a @{term:def:coxeter-vinberg-diagram} with vertices the simple roots $v_i$.
A @{term:def:coxeter-subdiagram} $D\iscontainedin G$ is:

- @{term:def:elliptic-subdiagram/elliptic} if its Gram matrix $(v_i\cdot v_j)$ is @{term:def:definiteness/negative-definite};

- @{term:def:elliptic-subdiagram/parabolic} (@def:definiteness) if the Gram matrix of each of its connected components is negative semidefinite with a one-dimensional @{term:def:kernel-cokernel};

- @{term:def:elliptic-subdiagram/hyperbolic} (@def:definiteness) if its Gram matrix is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(1, k-1)$, where $k$ is the number of vertices of $D$.
:::

::: {#rmk:subdiagram-opposite-normalization .remark title="The opposite normalization for subdiagrams"}

For roots of @{term:not:lattice-basic-invariants} $+2$, the three conditions of @def:elliptic-subdiagram read @{term:def:definiteness/positive-definite}, @{term:def:definiteness/positive-semidefinite} with a one-dimensional @{term:def:kernel-cokernel} on each connected component, and @{term:def:signature} $(k-1,1)$.
:::

::: {.definition #def:parabolic-subdiagram defines="maximal parabolic subdiagram; maximal-parabolic-subdiagrams|maximal parabolic subdiagrams; initial-maximal-parabolic-subdiagram|Maximal parabolic subdiagram; maximal|maximal; initial-maximal-parabolic-subdiagrams|Maximal parabolic subdiagrams" title="Parabolic subdiagrams"}

A @{term:def:elliptic-subdiagram/parabolic-subdiagram} is @{term:def:parabolic-subdiagram/maximal} if it is not properly contained in a larger @{term:def:elliptic-subdiagram/parabolic-subdiagram}.
:::

::: {.proposition #prop:parabolic-subdiagram-product title="The Coxeter system of a parabolic subdiagram"}

Let $\Sigma_I$ be a @{term:def:elliptic-subdiagram/parabolic-subdiagram} with connected components $\Sigma_{I_1},\dots,\Sigma_{I_r}$.
Then $W_I$ is the direct product of the @{term:def:coxeter-subdiagram/standard-parabolic-subgroups} $W_{I_1},\dots,W_{I_r}$, and each $(W_{I_j}, I_j)$ is an [irreducible]{.other-sense} @{term:def:euclidean-coxeter-system} (@def:coxeter-group).
:::

::: {.proof proves="prop:parabolic-subdiagram-product"}

By @def:coxeter-subdiagram, $(W_I, I)$ is a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-diagram} $\Sigma_I$.
For any @{term:def:coxeter-group/coxeter-system}, $W$ is the direct product of the @{term:def:coxeter-subdiagram/standard-parabolic-subgroups} of the connected components of its @{term:def:coxeter-diagram}, and each of these is an [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} (see [@Hum90, §6.1, Proposition]).
Each $\Sigma_{I_j}$ is @{term:def:euclidean-coxeter-system/euclidean} because $\Sigma_I$ is @{term:def:elliptic-subdiagram/parabolic}.
:::

::: {.proposition #prop:signature-under-restriction title="Restriction cannot increase the positive index"}

Let $\beta$ be a @{term:def:form-axioms/symmetric} bilinear form on a finite-dimensional real vector space $V$, write $n_\pm(\beta)$ for its numbers of positive and negative squares, and let $V'\leq V$ be a subspace of codimension $c$.
Then
$$
n_+(\beta) - c \;\leq\; n_+\!\qty{\restrictionof{\beta}{V'}} \;\leq\; n_+(\beta)
,
$$
and the same inequalities hold for $n_-$.
:::

::: {.proof proves="prop:signature-under-restriction"}
The integer $n_+(\beta)$ is the largest dimension of a subspace of $V$ on which $\beta$ is @{term:def:definiteness/positive-definite}.
A subspace of $V'$ on which $\restrictionof{\beta}{V'}$ is @{term:def:definiteness/positive-definite} is such a subspace of $V$, which gives the upper bound.
If $P\leq V$ is @{term:def:definiteness/positive-definite} of dimension $n_+(\beta)$, then $\beta$ is @{term:def:definiteness/positive-definite} on $P\intersect V'$, and $\dim(P\intersect V')\geq n_+(\beta) - c$, which gives the lower bound.
Applying both to $-\beta$ gives the statement for $n_-$.
:::

::: {.corollary #cor:subdiagram-inheritance title="Inheritance by subdiagrams"}

Let $\Sigma$ be a @{term:def:coxeter-diagram} on $S$ and $J\iscontainedin I\iscontainedin S$.

1. If $\Sigma_I$ is @{term:def:coxeter-system-type/elliptic} then so is $\Sigma_J$.
   Equivalently, a @{term:def:coxeter-subdiagram} that is not @{term:def:elliptic-subdiagram/elliptic} is contained in no @{term:def:elliptic-subdiagram}.

2. If the @{term:def:coxeter-gram-form} of $\Sigma$ has exactly one positive square --- in particular if $\Sigma$ is @{term:def:definiteness/hyperbolic} --- then the @{term:def:coxeter-gram-form} of every @{term:def:coxeter-subdiagram} of $\Sigma$ has at most one positive square, so every @{term:def:coxeter-subdiagram} is negative semidefinite or of @{term:def:signature} $(1,q)$ with a possibly nontrivial @{term:def:kernel-cokernel}.
:::

::: {.proof proves="cor:subdiagram-inheritance"}
For (1), the restriction of a @{term:def:definiteness/negative-definite} form to a subspace is @{term:def:definiteness/negative-definite}.
For (2), apply the upper bound of @prop:signature-under-restriction with $n_+(G) = 1$.
:::

## Faces and normalized pairings

::: {#not:coxeter-polytope-faces .notation defines="wall; h-s|$H_s$; a-i|$A_I$; walls|walls; initial-wall|Wall; initial-walls|Walls" title="Faces of a Coxeter polytope"}

Let $P\iscontainedin\HH^n_L$ be a @{term:def:coxeter-polytope} with @{term:not:coxeter-polytope-faces/walls} $H_s = \alpha_s^{\perp}$ indexed by a finite set $S$, and @{term:def:coxeter-vinberg-diagram} $\Sigma$ (@def:coxeter-vinberg-diagram).
For $I\iscontainedin S$ write
$$
A_I \definedas \spanof_\RR\theset{\, \alpha_s \mid s\in I \,} \iscontainedin L_\RR
.
$$
The Gram matrix $G[I,I]$ is the Gram matrix of a spanning set of $A_I$, so its @{term:def:coxeter-group/rank} equals the @{term:def:coxeter-group/rank} of $\restrictionof{\beta_L}{A_I}$; that common value is the @{term:def:coxeter-group/rank} of $\Sigma_I$ in the sense of @def:coxeter-subdiagram.
:::

::: {.proposition #prop:coxeter-normalized-pairing title="Normalized pairings of a Coxeter matrix"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$ and $s\neq t$ in $S$.
The normalized pairing in the [canonical]{.other-sense} @{term:def:coxeter-gram-form} of @def:coxeter-gram-form, for its @{term:def:based-module} vectors $\alpha_s,\alpha_t$, is
$$
g_{st} = \frac{\beta(\alpha_s,\alpha_t)}{\sqrt{\alpha_s^2\,\alpha_t^2}}
= \frac{G(M)_{st}}{2}
= \cos\!\qty{\frac{\pi}{m_{st}}}
,
$$
read as $g_{st} = 1$ when $m_{st} = \infty$.
In particular $g_{st}\leq 1$.
For actual @{term:not:coxeter-polytope-faces/walls} of a @{term:def:hyperbolic-model/hyperbolic} @{term:def:coxeter-polytope} (@def:coxeter-vinberg-diagram), the normalized Gram entry equals this [canonical]{.other-sense} value when the @{term:not:hyperbolic-polytope-setting/mirrors} intersect or are asymptotically @{term:def:coxeter-vinberg-diagram/parallel}; for ultraparallel @{term:not:hyperbolic-polytope-setting/mirrors} the actual entry is $\cosh d>1$, where $d$ is their distance.
:::

::: {.proof proves="prop:coxeter-normalized-pairing"}

By @def:coxeter-gram-form, $\alpha_s^2 = \alpha_t^2 = -2$, so $\sqrt{\alpha_s^2\,\alpha_t^2} = 2$, and $\beta(\alpha_s,\alpha_t) = G(M)_{st}$ is $2\cos(\pi/m_{st})$ for $m_{st} < \infty$ and $2$ for $m_{st} = \infty$. The [comparison]{.other-sense} with actual @{term:not:coxeter-polytope-faces/walls} follows from @def:coxeter-vinberg-diagram.
:::

::: {.definition #def:covolume defines="covolume; covolumes" title="Covolume"}

Let $\Gamma\leq\Isom(\HH^n_L)$ be a discrete subgroup.
Its @{term:def:covolume} is the @{term:def:hyperbolic-volume} $\vol(\HH^n_L/\Gamma)$ of the @{term:def:orbifold-quotient-structure/quotient-orbifold}.
If $\Gamma$ is generated by the @{term:def:reflection-in-a-vector/reflections} in the @{term:not:coxeter-polytope-faces/walls} of a @{term:def:coxeter-polytope} $P$ (@def:coxeter-polytope), then $P$ is a @{term:def:fundamental-domain/strict-fundamental-domain} and $\vol(\HH^n_L/\Gamma) = \vol(P)$.
:::

## The spherical and euclidean classifications

::: {.theorem #thm:spherical-classification title="Classification of spherical Coxeter systems"}

An [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} is @{term:def:coxeter-system-type/spherical} if and only if its @{term:def:coxeter-diagram} is one of
$$
A_n\ (n\geq 1),\quad
B_n\ (n\geq 2),\quad
D_n\ (n\geq 4),\quad
E_6,\ E_7,\ E_8,\quad
F_4,\quad
H_3,\quad
H_4,\quad
I_2(p)\ (p\geq 5)
,
$$
and diagrams from distinct entries of this list are not isomorphic [@Bou08, Ch. VI §4 no. 1, Th. 1; @Hum90, §2.7, Theorem].
:::

::: {.proof proves="thm:spherical-classification"}

By definition, $(W,S)$ is @{term:def:coxeter-system-type/spherical} exactly when $B=-\tfrac12G$ is @{term:def:definiteness/positive-definite}. The connected @{term:def:coxeter-diagram/coxeter-graphs} with $B$ @{term:def:definiteness/positive-definite} are those of [@Hum90, §2.4, Figure 1, and §2.7, Theorem]. In [@Bou08, Ch. VI §4 no. 1, Ths. 1 and 2] the same list is the list of connected @{term:def:coxeter-diagram/coxeter-graphs} with $W$ finite, and $W$ is finite exactly when $B$ is @{term:def:definiteness/positive-definite} (see [@Bou08, Ch. V §4 no. 8, Th. 2]).

The cited statements classify the connected @{term:def:coxeter-diagram/coxeter-graphs} whose form $B$ is @{term:def:definiteness/positive-definite}, and $G = -2B$.
:::

::: {#not:dihedral-diagrams .notation title="The diagrams $I_2(p)$" defines="$I_2(p)$"}

@{term:not:dihedral-diagrams} denotes the rank-two diagram with $m_{12} = p$, so that $I_2(3)\cong A_2$, $I_2(4)\cong B_2$ and $I_2(6)\cong G_2$.
:::

::: {.theorem #thm:euclidean-classification title="Classification of euclidean Coxeter systems"}

An [irreducible]{.other-sense} @{term:def:coxeter-group/coxeter-system} is @{term:def:euclidean-coxeter-system/euclidean} if and only if its @{term:def:coxeter-diagram} is one of
$$
\tilde A_1,\quad
\tilde A_n\ (n\geq 2),\quad
\tilde B_n\ (n\geq 3),\quad
\tilde C_n\ (n\geq 2),\quad
\tilde D_n\ (n\geq 4),\quad
\tilde E_6,\ \tilde E_7,\ \tilde E_8,\quad
\tilde F_4,\quad
\tilde G_2
,
$$
each of @{term:def:coxeter-group/rank} $n+1$ [@Bou08, Ch. VI §4 no. 2, Th. 4; @Hum90, §2.5, Figure 2].
The diagram $\tilde A_1$ has two vertices joined by a bond with $m_{12} = \infty$, and $\tilde A_n$ for $n\geq 2$ is the cycle on $n+1$ vertices with all bonds $m_{ij} = 3$.
:::

::: {.proof proves="thm:euclidean-classification"}

This is the classification of the connected @{term:def:coxeter-diagram/coxeter-graphs} with $B$ @{term:def:calculus-real-positivity} and @{term:def:definiteness} (see [@Bou08, Ch. VI §4 no. 2, Th. 4; @Hum90, §2.5, Figure 2, §2.7, Theorem, and §6.5]). The graph that Bourbaki calls $\tilde B_2$ is $\tilde C_2$ here. For a connected graph with $B$ @{term:def:definiteness/positive-semidefinite} and @{term:def:definiteness}, $\ker B$ has @{term:def:coxeter-group/rank} $1$ [@Hum90, §2.6, Proposition (a)], so these are the @{term:def:euclidean-coxeter-system/euclidean} diagrams.
:::

::: {.proposition #prop:euclidean-radical title="The radical of a euclidean diagram"}

Let $\Sigma$ be an [irreducible]{.other-sense} @{term:def:euclidean-coxeter-system/euclidean} diagram on the vertex set $I$, with @{term:def:coxeter-gram-form} $G[I,I]$ and simple roots $\theset{\alpha_s}_{s\in I}$.
Then $\ker G[I,I]$ is spanned by a vector
$$
\delta = \Sum_{s\in I} n_s\,\alpha_s
\qquad\text{with all } n_s > 0
,
$$
unique up to scalar, and $\delta^2 = 0$ [@Bou08, Ch. V §4 no. 9, Lemma 2; @Hum90, §2.6, Proposition (a)].
:::

::: {.proof proves="prop:euclidean-radical"}

That $\ker G[I,I]$ is one-dimensional and spanned by a vector of strictly positive coordinates is [@Bou08, Ch. V §4 no. 9, Lemma 2] and [@Hum90, §2.6, Proposition (a)]; the cited statement is for the @{term:def:calculus-real-positivity} form $B$, and $G = -2B$ has the same @{term:def:kernel-cokernel}.
Uniqueness up to scalar is the one-dimensionality, and $\delta^2 = \beta(\delta,\delta) = 0$ because $\delta$ lies in the @{term:def:kernel-cokernel} of the form.
:::

::: {.example #ex:affine-e8-radical title="The radical of $\tilde E_8$"}

Number the vertices of $\tilde E_8$ as $\alpha_0,\alpha_1,\dots,\alpha_8$, with $\alpha_1,\dots,\alpha_8$ the simple roots of $E_8$ in Bourbaki numbering and $\alpha_0$ the added vertex, joined to $\alpha_8$.
The @{term:def:kernel-cokernel} of the @{term:def:coxeter-gram-form} $G[I,I]$ is spanned by
$$
\delta = \alpha_0 + 2\alpha_1 + 3\alpha_2 + 4\alpha_3 + 6\alpha_4 + 5\alpha_5 + 4\alpha_6 + 3\alpha_7 + 2\alpha_8
,
$$
whose coefficients at $\alpha_1,\dots,\alpha_8$ are those of the highest root of $E_8$.
:::

## Crystallographic Coxeter systems

::: {.definition #def:crystallographic-coxeter defines="crystallographic Coxeter matrix; crystallographic|crystallographic" title="Crystallographic Coxeter groups"}

A @{term:def:coxeter-matrix} $M$ on $S$ is @{term:def:crystallographic-coxeter/crystallographic} if $m_{st}\in\theset{2,3,4,6,\infty}$ for all $s\neq t$.
:::

::: {.proposition #prop:bn-cn-coxeter-system title="$B_n$ and $C_n$ have one Coxeter system"}

The @{term:def:root-system-base/root-systems} $B_n$ and $C_n$ of @def:root-system-Bn-Cn are distinct @{term:def:crystallographic-coxeter/crystallographic} @{term:def:root-system-base/root-systems} with the same @{term:def:weyl-group}, the @{term:def:coxeter-group} of type $B_n$ [@Hum90, §2.9].
:::

::: {.proof proves="prop:bn-cn-coxeter-system"}

This is [@Hum90, §2.9].
:::

::: {.theorem #thm:crystallographic-lattice title="A lattice preserved by the reflection group"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$, and let $W(M)$ act on $\RR^S$ by the @{term:def:reflection-in-a-vector/reflections} $s_{\alpha_s}$ of @def:coxeter-gram-form.
If the @{term:def:coxeter-diagram} $\Sigma(M)$ contains no circuit, then $W(M)$ @{term:def:group-orbit/preserves} a @{term:def:lattice/lattice} of full @{term:def:coxeter-group/rank} in $\RR^S$ if and only if $M$ is @{term:def:crystallographic-coxeter/crystallographic}.
In general, $W(M)$ @{term:def:group-orbit/preserves} a @{term:def:lattice/lattice} of full @{term:def:coxeter-group/rank} in $\RR^S$ if and only if $M$ is @{term:def:crystallographic-coxeter/crystallographic} and every circuit in $\Sigma(M)$ has an [even]{.other-sense} number of @{term:def:coxeter-diagram-edge/edges} labelled $4$ and an [even]{.other-sense} number of @{term:def:coxeter-diagram-edge/edges} labelled $6$ [@Hum90, §6.6, Proposition].
:::

::: {.proof proves="thm:crystallographic-lattice"}

This is [@Hum90, §6.6, Proposition], stated there for the @{term:def:geometric-representation/geometric-representation} with form $B$; the @{term:def:reflection-in-a-vector/reflections} of @def:coxeter-gram-form are those of $B$, since $G = -2B$.
:::

::: {.proposition #prop:finite-crystallographic-coxeter-classification title="Crystallographic finite Coxeter systems"}

A finite @{term:def:coxeter-group/coxeter-system} is @{term:def:crystallographic-coxeter/crystallographic} in the sense of @def:crystallographic-coxeter if and only if every off-diagonal Coxeter-matrix entry satisfies $m_{ij}\in\theset{2,3,4,6}$.
Here $m_{ij}=\operatorname{ord}(s_i s_j)$ is the order of the product of two simple @{term:def:reflection-in-a-vector/reflections}, not one of the eigenvalue @{term:def:coxeter-exponent/exponents} $m_1,\ldots,m_n$ in @def:coxeter-exponent.
The remaining @{term:def:coxeter-diagram/irreducible} finite @{term:def:reflection-group/reflection-groups} (@def:group) $H_3$, $H_4$ and $I_2(p)$ for $p\notin\theset{2,3,4,6}$ preserve no @{term:def:lattice/lattice} of full @{term:def:rank-of-free-module/rank} (@thm:crystallographic-lattice), and so are finite @{term:def:coxeter-group/coxeter-systems} that are the @{term:def:weyl-group} of no @{term:def:root-system-base/root-system} in a @{term:def:lattice/lattice}; their @{term:def:coxeter-gram-form/gram-forms} are defined over the real number fields of @ex:noncrystallographic-base-rings rather than over $\ZZ$.
:::

::: {.proof proves="prop:finite-crystallographic-coxeter-classification"}

For a finite @{term:def:coxeter-group}, every product of two generators has finite order. The criterion therefore follows from @def:crystallographic-coxeter by excluding $\infty$. In the finite @{term:def:coxeter-diagram/irreducible} list of @thm:spherical-classification, the diagrams satisfying it are $A_n,B_n,D_n,E_6,E_7,E_8,F_4$ and $I_2(6)=G_2$, with the usual identifications in small @{term:def:rank-of-free-module/ranks}. The excluded diagrams are $H_3,H_4$ and $I_2(p)$ for $p\notin\{2,3,4,6\}$. All these finite diagrams are trees, so @thm:crystallographic-lattice applies. A reducible system is the product of its @{term:def:coxeter-diagram/irreducible} components.
:::

::: {.example #ex:crystallographic-rescaling title="Rescaling to an integral form"}

For a @{term:def:crystallographic-coxeter/crystallographic} $M$ with some $m_{st}\in\theset{4,6}$, the @{term:def:coxeter-gram-form} $G(M)$ is not integral by @prop:gram-form-integrality, and rescaling simple roots makes the pairings integral.
For $m_{st} = 4$ one has $\beta(\alpha_s,\alpha_t) = 2\cos(\pi/4) = \sqrt2$; replacing $\alpha_t$ by $\alpha_t' \definedas \sqrt2\,\alpha_t$ gives
$$
\alpha_s^2 = -2,
\qquad
(\alpha_t')^2 = -4,
\qquad
\beta(\alpha_s,\alpha_t') = 2
,
$$
a @{term:def:2elementary-roots} and a @{term:def:2elementary-long-root}.
For $m_{st} = 6$ the same rescaling by $\sqrt3$ gives @{term:not:lattice-basic-invariants/norms} $-2$ and $-6$ with pairing $3$, which is the ratio occurring in $G_2$.
For $m_{st}\in\theset{2,3}$ the entries $0$ and $1$ are already integral, and the simply-laced diagrams need no rescaling.
:::

::: {.definition #def:coxeter-base-field defines="field of definition; k-m|$K(M)$" title="The field of definition"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$.
Its @{term:def:coxeter-base-field} is the subfield
$$
K(M) \definedas \QQ\!\qty{\, 2\cos(\pi/m_{st}) \;:\; s\neq t,\ m_{st} < \infty \,} \iscontainedin \RR
,
$$
the smallest field over which the @{term:def:coxeter-gram-form} $G(M)$ is defined.
:::

::: {.proposition #prop:coxeter-base-field-degree title="Degree of the field of definition"}

For an integer $m\geq 2$ one has $2\cos(\pi/m) = \zeta_{2m} + \inverseof{\zeta_{2m}}$ for $\zeta_{2m}=\exp(\pi i/m)$, so $\QQ(2\cos(\pi/m))$ is the [maximal]{.other-sense} totally real subfield of $\QQ(\zeta_{2m})$ and
$$
\bqty{\QQ\!\qty{2\cos(\pi/m)} : \QQ} = \tfrac12\,\#\unitsof{(\ZZ/2m\ZZ)}
.
$$
In particular $K(M) = \QQ$ exactly when $m_{st}\in\theset{2,3,\infty}$ for all $s\neq t$.
:::

::: {.proof proves="prop:coxeter-base-field-degree"}

Choose $\zeta=\zeta_{2m}=\exp(\pi i/m)$. Then $\zeta+\zeta^{-1}=2\cos(\pi/m)$. Complex conjugation restricts to the order-two automorphism $\zeta\mapsto\zeta^{-1}$ of $\QQ(\zeta)$, whose @{term:def:degree-of-field-extension/degree} over $\QQ$ is $\varphi(2m)$. The element $\zeta$ satisfies
$$
T^2-(\zeta+\zeta^{-1})T+1=0
$$
over $\QQ(\zeta+\zeta^{-1})$. Since $m\ge2$, $\zeta$ is nonreal, whereas this latter field is real. The extension therefore has @{term:def:degree-of-field-extension/degree} two, and $\QQ(\zeta+\zeta^{-1})$ is the fixed field of conjugation. Every conjugate of $\zeta+\zeta^{-1}$ has the form $\zeta^a+\zeta^{-a}$ and is real, so this is the [maximal]{.other-sense} totally real subfield. Its @{term:def:degree-of-field-extension/degree} is $\varphi(2m)/2$.

For [even]{.other-sense} $n\ge4$, the equality $\varphi(n)=2$ holds exactly for $n=4,6$. Indeed, every prime $p\mid n$ has $p-1\mid\varphi(n)$, so $p\in\{2,3\}$. Writing $n=2^a3^b$ with $a\ge1$, Euler's formula gives $\varphi(n)=2^{a-1}$ if $b=0$, and $\varphi(n)=2^a3^{b-1}$ if $b\ge1$. These equal two only for $(a,b)=(2,0)$ and $(1,1)$. Thus the finite orders giving rational Gram entries are $m=2,3$, with entries $0,1$. The order $m=\infty$ contributes the entry $2$ of @def:coxeter-gram-form. This proves the criterion for $K(M)=\QQ$.
:::

::: {.proposition #prop:gram-form-integrality title="When the Gram form is integral"}

$G(M)$ has all its entries in $\ZZ$ if and only if $m_{st}\in\theset{2,3,\infty}$ for every $s\neq t$.
Among the @{term:def:coxeter-matrix/coxeter-matrices} with every $m_{st}$ finite, these are exactly the simply-laced ones.
:::

::: {.proof proves="prop:gram-form-integrality"}
The entries are the values $2\cos(\pi/m_{st})$ of @def:coxeter-gram-form (@ex:coxeter-form-values), and an entry lies in $\ZZ$ only if it lies in $\QQ$.
By @prop:coxeter-base-field-degree the @{term:def:degree-of-field-extension/degree} of $\QQ(2\cos(\pi/m))$ over $\QQ$ is $\tfrac12\#(\ZZ/2m\ZZ)^\times$, which equals $1$ exactly when $2m\in\theset{4,6}$, that is when $m\in\theset{2,3}$; the value at $m=\infty$ is $2$.
The remaining orders therefore give irrational entries, and the three admissible orders give $0$, $1$ and $2$.
:::

::: {.example #ex:noncrystallographic-base-rings title="The non-crystallographic spherical types"}

Of the @{term:def:coxeter-system-type/spherical} types of @thm:spherical-classification, those that are not @{term:def:crystallographic-coxeter/crystallographic} are $H_3$, $H_4$, and $I_2(p)$ for $p\notin\theset{2,3,4,6}$.

For $m = 5$,
$$
2\cos(\pi/5) = \varphi \definedas \frac{1+\sqrt5}{2},
\qquad
\varphi^2 = \varphi + 1
,
$$
so $H_3$ and $H_4$ both have [base]{.other-sense} field $K = \QQ(\sqrt5)$, and their @{term:def:coxeter-gram-form/gram-forms} have entries in the ring of integers $\ZZ[\varphi]$ of that field.
For $m = 8$ the [base]{.other-sense} field is $\QQ(\sqrt{2+\sqrt2})$, of @{term:def:degree-of-finite-morphism/degree} $4$ over $\QQ$ by @prop:coxeter-base-field-degree.
:::

::: {.example #ex:galois-conjugate-gram-form title="Galois conjugates of a Gram form"}

Let $M$ be a @{term:def:coxeter-matrix} with [base]{.other-sense} field $K = K(M)$, a totally real number field, and let $\sigma\in\gal(K/\QQ)$.
Applying $\sigma$ entrywise to $G(M)$ produces a @{term:def:form-axioms/symmetric} $K$-valued form $\sigma(G(M))$ with the same diagonal $-2$.
It has the same @{term:def:coxeter-group/rank} as $G(M)$, because $\sigma$ maps each minor of $G(M)$ to the corresponding minor of $\sigma(G(M))$ and maps only $0$ to $0$.
Its @{term:def:signature} can differ from that of $G(M)$.
Let $M$ be the rank-three @{term:def:coxeter-matrix} with $m_{12} = 2$, $m_{13} = 3$, $m_{23} = 8$, so that, with $c \definedas 2\cos(\pi/8) = \sqrt{2+\sqrt2}$,
$$
G(M) = \begin{pmatrix} -2 & 0 & 1 \\ 0 & -2 & c \\ 1 & c & -2 \end{pmatrix},
\qquad
\det G(M) = 2c^2 - 6 = 2\sqrt2 - 2 > 0
.
$$
The [base]{.other-sense} field is $K = \QQ(\sqrt{2+\sqrt2})$, which contains $\sqrt2 = c^2 - 2$, and there is $\sigma\in\gal(K/\QQ)$ with $\sigma(c) = \sqrt{2-\sqrt2}$, so $\sigma(\sqrt2) = -\sqrt2$.
Both forms are @{term:def:polarization/nondegenerate}, and on the span of the first two @{term:def:based-module} vectors both restrict to $\operatorname{diag}(-2,-2)$, so each has a @{term:def:definiteness/negative-definite} subspace of dimension $2$.
By @thm:sylvester each form has an @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module}, in which its Gram matrix is $\operatorname{diag}(d_1,d_2,d_3)$, and $d_1d_2d_3$ differs from the determinant in the original @{term:def:based-module} by the square of a nonzero real number, so it has the same sign.
Since $\det G(M) > 0$ and at least two of the $d_i$ are negative, exactly two are, and $G(M)$ has @{term:def:signature} $(1,2)$; its @{term:def:coxeter-gram-form} is @{term:def:definiteness/lorentzian} in the sense of @def:definiteness.
Since $\det\sigma(G(M)) = 2\sigma(c)^2 - 6 = -2 - 2\sqrt2 < 0$, all three $d_i$ are negative, and $\sigma(G(M))$ is @{term:def:definiteness/negative-definite}.
:::
