# Coxeter systems and their classification

::: {#rmk:coxeter-sign-convention .remark title="Sign convention"}

Simple roots are negative-definite directions of norm $-2$, following the algebraic-geometry convention of @def:root-lattice, so a spherical @{term:def:coxeter-group/coxeter-system} has a @{term:def:definiteness/negative-definite} @{term:def:coxeter-gram-form}.
:::

## Coxeter matrices and their Gram forms

::: {.definition #def:coxeter-matrix title="Coxeter matrices" defines="Coxeter matrix; coxeter-matrices|Coxeter matrices"}

Let $S$ be a finite set.
A @{term:def:coxeter-matrix} on $S$ is a symmetric matrix $M = (m_{st})_{s,t\in S}$ with
$$
m_{ss} = 1,
\qquad
m_{st} = m_{ts} \in \theset{2,3,4,\dots}\unioninfty
\quad (s\neq t)
.
$$
:::

::: {.definition #def:coxeter-diagram title="Coxeter diagrams" defines="Coxeter diagram; Coxeter graph; $\Sigma(M)$; coxeter-graphs|Coxeter graphs; coxeter-diagrams|Coxeter diagrams"}
Let $M$ be a @{term:def:coxeter-matrix} on $S$. Its @{term:def:coxeter-diagram} $\Sigma(M)$ is the graph on the vertex set $S$ with an edge $\theset{s,t}$ whenever $m_{st}\geq 3$, labelled by $m_{st}$ when $m_{st}\geq 4$.
:::

::: {.example #ex:four-generator-coxeter-matrix title="Reading a four-generator Coxeter diagram"}

The archived four-vertex example has @{term:def:coxeter-matrix}
$$
M=\begin{pmatrix}
1&3&2&4\\
3&1&7&3\\
2&7&1&2\\
4&3&2&1
\end{pmatrix}.
$$
Thus the @{term:def:coxeter-group} $W(M)$ of @def:coxeter-group has involutory generators $r_1,r_2,r_3,r_4$ and pairwise orders
$$
(r_1r_2)^3=(r_1r_3)^2=(r_1r_4)^4
=(r_2r_3)^7=(r_2r_4)^3=(r_3r_4)^2=e.
$$
The missing edges $1$--$3$ and $3$--$4$ stand for order $2$. The integer matrix $M$ records the exponents in this *group presentation*; it does not present $W(M)$ as the cokernel of a homomorphism of free abelian groups.
:::

The rank-two case is visible in the elementary chamber of angle $\pi/m$:

![Two reflecting lines bound a chamber of angle $\pi/m$.](/rendered/chamber_pi_m.png){#fig-coxeter-rank-two-chamber}

For $m=3$, the roots of $A_2$ meet at angle $2\pi/3$, while their perpendicular mirrors bound a chamber of angle $\pi/3$:

![The simple roots and reflecting mirrors of $A_2$.](/rendered/A2RootSystem.png){#fig-coxeter-a2-roots-mirrors}

::: {.definition #def:coxeter-gram-form title="The Gram form of a Coxeter matrix" defines="Gram form; $G(M)$; gram-forms|Gram forms"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$.
The @{term:def:coxeter-gram-form} of $M$ is the symmetric bilinear form $G(M)$ on the real vector space $\RR^S$ with @{term:def:based-module} $\theset{\alpha_s}_{s\in S}$ determined by
$$
G(M)_{st} \definedas \beta(\alpha_s,\alpha_t) = 2\cos\!\left(\frac{\pi}{m_{st}}\right)
,
$$
read on the diagonal (@def:polarization-functors) as $G(M)_{ss} = 2\cos\pi = -2$, and as $G(M)_{st} = 2$ when $m_{st} = \infty$.
:::

::: {.theorem #thm:coxeter-geometric-representation title="The faithful geometric representation"}
For a @{term:def:coxeter-matrix} $M$, the reflections $s_{\alpha_s}(x)=x+G(M)(x,\alpha_s)\alpha_s$ preserve $G(M)$, and $s\mapsto s_{\alpha_s}$ extends to an @{term:def:injective-map/injective} homomorphism from the @{term:def:coxeter-group} $W(M)$ of @def:coxeter-group to $\Orth(\RR^S, G(M))$ [@Bou08, Ch. V §4 no. 3, Prop. 3, and no. 4, Cor. 2 of Th. 1; @Hum90, §5.3, Proposition, and §5.4, Corollary].
:::

::: {.proof}
The cited @{term:def:geometric-representation/geometric-representation} theorem applies to the real vector space with basis indexed by $S$, without an assumption of integrality on its Gram matrix. The cited authors use the form $B_M(\alpha_s,\alpha_t)=-\cos(\pi/m_{st})$, so $G(M)=-2B_M$, and their reflection $\sigma_s(x)=x-2B_M(\alpha_s,x)\alpha_s$ is the reflection $s_{\alpha_s}(x)=x+\beta(x,\alpha_s)\alpha_s$.
:::

::: {.proposition #prop:coxeter-normalized-pairing title="Normalized pairings of a Coxeter matrix"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$ and $s\neq t$ in $S$.
The normalized pairing of @def:coxeter-vinberg-diagram of the simple roots $\alpha_s,\alpha_t$ of @def:coxeter-gram-form is
$$
g_{st} = \frac{\beta(\alpha_s,\alpha_t)}{\sqrt{\alpha_s^2\,\alpha_t^2}}
= \frac{G(M)_{st}}{2}
= \cos\!\left(\frac{\pi}{m_{st}}\right)
,
$$
read as $g_{st} = 1$ when $m_{st} = \infty$.
In particular $g_{st}\leq 1$.
:::

::: {.proof}

By @def:coxeter-gram-form, $\alpha_s^2 = \alpha_t^2 = -2$, so $\sqrt{\alpha_s^2\,\alpha_t^2} = 2$, and $\beta(\alpha_s,\alpha_t) = G(M)_{st}$ is $2\cos(\pi/m_{st})$ for $m_{st} < \infty$ and $2$ for $m_{st} = \infty$.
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

::: {#not:schlafli-matrix-normalization .notation title="The opposite normalization" defines="Schläfli matrix; $C$"}

Much of the reflection-group literature normalizes simple roots to $\alpha_s^2 = +2$ and attaches to $M$ the @{term:not:schlafli-matrix-normalization} $C_{st} = -2\cos(\pi/m_{st})$, with $C_{ss} = 2$.
Then $C = -G(M)$, and the definiteness conditions of @def:coxeter-system-type are read with the opposite sign: a spherical system has $C$ @{term:def:definiteness/positive-definite}.
:::

## Classification by definiteness

::: {.definition #def:coxeter-system-type title="Spherical Coxeter systems" defines="spherical Coxeter system; elliptic Coxeter system; spherical|spherical; elliptic|elliptic"}
An irreducible @{term:def:coxeter-group/coxeter-system} is @{term:def:coxeter-system-type/spherical}, also called @{term:def:coxeter-system-type/elliptic}, if the @{term:def:coxeter-gram-form} of its @{term:def:coxeter-matrix} is @{term:def:definiteness/negative-definite}.
:::

::: {.definition #def:euclidean-coxeter-system title="Euclidean Coxeter systems" defines="euclidean Coxeter system; parabolic Coxeter system; euclidean|euclidean; parabolic|parabolic"}
An irreducible @{term:def:coxeter-group/coxeter-system} is @{term:def:euclidean-coxeter-system/euclidean}, also called @{term:def:euclidean-coxeter-system/parabolic}, if its @{term:def:coxeter-gram-form} is negative semidefinite with one-dimensional radical.
:::

The @{term:def:definiteness/lorentzian-signature} condition on an irreducible @{term:def:coxeter-group/coxeter-system} of rank $n$ is $\operatorname{sig}(\RR^S,G)=(1,n-1,0)$. The more restrictive definition of a @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-system}, which imposes a condition on its chamber, is @def:hyperbolic-coxeter. A form with at least two positive directions satisfies none of the spherical, euclidean, or @{term:def:definiteness/lorentzian-signature} conditions.

For subdiagrams, @def:elliptic-subdiagram specifies the terminology for the corresponding conditions. If a @{term:def:elliptic-subdiagram/parabolic-subdiagram} has $k$ vertices in $c$ connected components, its Gram matrix is the direct sum of the component matrices. The radical therefore has dimension $c$, and the rank is $k-c$.

::: {.proposition #prop:coxeter-type-signature title="The three types by signature"}

Let $(W,S)$ be an irreducible @{term:def:coxeter-group/coxeter-system} of rank $n$ with @{term:def:coxeter-gram-form} $G$, and let $\operatorname{sig}(\RR^S, G) = (p,q,r)$ be the signature of @def:signature.
Then $(W,S)$ is spherical if and only if $(p,q,r) = (0,n,0)$, euclidean if and only if $(p,q,r) = (0,n-1,1)$, and its form is @{term:def:definiteness/lorentzian} if and only if $(p,q,r) = (1,n-1,0)$.
:::

::: {.proof}

By @thm:sylvester, $p+q+r = n$.
The form $G$ is @{term:def:definiteness/negative-definite} exactly when $q = n$.
It is negative semidefinite exactly when $p = 0$, and then $\ker G$ has rank $1$ exactly when $r = 1$, that is $q = n-1$.
It is @{term:def:polarization/nondegenerate} of signature $(1,n-1)$ exactly when $r = 0$, $p = 1$ and $q = n-1$.
:::

::: {.theorem #thm:coxeter-type-and-geometry title="The geometry of the three types"}

Let $(W,S)$ be an irreducible @{term:def:coxeter-group/coxeter-system} of rank $n$ with @{term:def:coxeter-gram-form} $G$.

1. $(W,S)$ is spherical if and only if $W$ is finite.
   In that case $W$ acts on the unit @{term:def:spheres} of the @{term:def:definiteness/negative-definite} space $(\RR^S, -G)$ as a finite @{term:def:reflection-group} (@def:group) whose @{term:def:fundamental-domain} is a spherical simplex [@Bou08, Ch. V §4 no. 8, Th. 2 and Prop. 9].

2. $(W,S)$ is euclidean if and only if $W$ is infinite and admits a faithful action on a @{term:def:euclidean-structure/euclidean-space} $\EE^{\,n-1}$ as a discrete group generated by $n$ affine reflections, with @{term:def:fundamental-domain} a euclidean simplex [@Bou08, Ch. V §4 no. 9, Lemma 2 and Props. 10 and 11].

3. If the @{term:def:coxeter-gram-form} is @{term:def:definiteness/lorentzian}, then $\RR^S$ with the form $G$ is a model of hyperbolic $(n-1)$-space in the sense of @def:hyperbolic-model, and the reflections $s_{\alpha_s}$ generate a discrete subgroup of its isometry group whose @{term:def:fundamental-domain} is the @{term:def:coxeter-polytope}
   $$
   P \definedas \theset{\, [v] \in \HH^{\,n-1} \mid \beta(v,\alpha_s)\geq 0 \text{ for all } s\in S \,}
   $$
   of @def:coxeter-polytope and [@Vin67, §1; @Vin85, Introduction, no. 1].
:::

::: {.proof}

All three are [@Hum90, §§6.4, 6.5 and 6.8] and the results of Bourbaki cited in the statement, with $G = -2B$ for $B$ the @{term:def:globular-boundary/sources}' invariant form, so that @{term:def:definiteness/definite} for $B$ is the corresponding definite sign for $G$.

In (1) the sphere of the sources is that of $(\RR^S,2B)$, which is $(\RR^S,-G)$; rescaling a metric by a positive constant preserves the sphere, the reflections and their @{term:def:fundamental-domain}. The closed (@def:tits-cone) @{term:def:closed-cone/cone} $\overline{C}_0$ on which every $B(\alpha_s,-)$ is nonnegative is a @{term:def:fundamental-domain}&#32;[@Bou08, Ch. V §4 no. 8, Prop. 9]. It is a simplicial cone because the $\alpha_s$ form a @{term:def:based-module}, so it meets the sphere in a spherical simplex.
In (2) the @{term:def:euclidean-structure/euclidean-space} is the affine hyperplane $A$ of [@Bou08, Ch. V §4 no. 9, Prop. 10]. Its translation space is dual to $\RR^S/\ker G$, and $G$ identifies it with $\RR^S/\ker G$, of dimension $n-1$. The affine reflections are the restrictions of the contragredient reflections of the $s_{\alpha_s}$ to $A$, and discreteness is properness of the action.
In (3) the hyperboloid inside the @{term:def:polarization/nondegenerate} space $(\RR^S,G)$ is the model of $\HH^{n-1}$ of @def:hyperbolic-model, and $P$ is the chamber of @def:coxeter-polytope.
:::

## Subdiagrams and the inheritance of signature

::: {.definition #def:coxeter-subdiagram defines="subdiagram; $\Sigma_I$; rank of a subdiagram; $W_I$; standard parabolic subgroup; subdiagrams|subdiagrams; standard-parabolic-subgroups|standard parabolic subgroups"}

Let $\Sigma$ be the @{term:def:coxeter-diagram} of the @{term:def:coxeter-group/coxeter-system} $(W,S)$ and let $I\iscontainedin S$.
The @{term:def:coxeter-subdiagram} $\Sigma_I$ is the induced diagram on $I$, with @{term:def:coxeter-matrix} $M[I,I]$ and @{term:def:coxeter-gram-form} the principal submatrix $G[I,I]$.
The *rank* of $\Sigma_I$ is the rank of $G[I,I]$.
The subgroup
$$
W_I \definedas \generators{\, s \mid s\in I \,} \leq W
$$
is the @{term:def:coxeter-subdiagram/standard-parabolic-subgroup} determined by $I$, and $(W_I, I)$ is a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-matrix} $M[I,I]$ [@Bou08, Ch. IV §1 no. 8, Th. 2; @Hum90, §5.5, Theorem].
:::

::: {#rmk:parabolic-subgroups-and-subdiagrams .remark title="Parabolic subgroups and parabolic subdiagrams"}

The subgroup $W_I$ is a @{term:def:coxeter-subdiagram/standard-parabolic-subgroup} for every subset $I\iscontainedin S$, whatever the definiteness of $G[I,I]$.
The subdiagram $\Sigma_I$ is parabolic when each of its connected components is euclidean (@def:euclidean-coxeter-system).
:::

::: {.proposition #prop:parabolic-subdiagram-product title="The Coxeter system of a parabolic subdiagram"}

Let $\Sigma_I$ be a @{term:def:elliptic-subdiagram/parabolic-subdiagram} with connected components $\Sigma_{I_1},\dots,\Sigma_{I_r}$.
Then $W_I$ is the direct product of the @{term:def:coxeter-subdiagram/standard-parabolic-subgroups} $W_{I_1},\dots,W_{I_r}$, and each $(W_{I_j}, I_j)$ is an irreducible @{term:def:euclidean-coxeter-system} (@def:coxeter-group).
:::

::: {.proof}

By @def:coxeter-subdiagram, $(W_I, I)$ is a @{term:def:coxeter-group/coxeter-system} with @{term:def:coxeter-diagram} $\Sigma_I$.
For any @{term:def:coxeter-group/coxeter-system}, $W$ is the direct product of the @{term:def:coxeter-subdiagram/standard-parabolic-subgroups} of the connected components of its @{term:def:coxeter-diagram}, and each of these is an irreducible @{term:def:coxeter-group/coxeter-system}&#32;[@Hum90, §6.1, Proposition].
Each $\Sigma_{I_j}$ is euclidean because $\Sigma_I$ is parabolic (@def:elliptic-subdiagram).
:::

::: {.proposition #prop:signature-under-restriction title="Restriction cannot increase the positive index"}

Let $\beta$ be a symmetric bilinear form on a finite-dimensional real vector space $V$, write $n_\pm(\beta)$ for its numbers of positive and negative squares, and let $V'\leq V$ be a subspace of codimension $c$.
Then
$$
n_+(\beta) - c \;\leq\; n_+\!\left(\restrictionof{\beta}{V'}\right) \;\leq\; n_+(\beta)
,
$$
and the same inequalities hold for $n_-$.
:::

::: {.proof}
The integer $n_+(\beta)$ is the largest dimension of a subspace of $V$ on which $\beta$ is @{term:def:definiteness/positive-definite}.
A subspace of $V'$ on which $\restrictionof{\beta}{V'}$ is @{term:def:definiteness/positive-definite} is such a subspace of $V$, which gives the upper bound.
If $P\leq V$ is @{term:def:definiteness/positive-definite} of dimension $n_+(\beta)$, then $\beta$ is @{term:def:definiteness/positive-definite} on $P\intersect V'$, and $\dim(P\intersect V')\geq n_+(\beta) - c$, which gives the lower bound.
Applying both to $-\beta$ gives the statement for $n_-$.
:::

::: {.corollary #cor:subdiagram-inheritance}

Let $\Sigma$ be a @{term:def:coxeter-diagram} on $S$ and $J\iscontainedin I\iscontainedin S$.

1. If $\Sigma_I$ is elliptic then so is $\Sigma_J$.
   Equivalently, a @{term:def:coxeter-subdiagram} that is not elliptic is contained in no @{term:def:elliptic-subdiagram}.

2. If the @{term:def:coxeter-gram-form} of $\Sigma$ has exactly one positive square --- in particular if $\Sigma$ is hyperbolic (@def:definiteness) --- then the @{term:def:coxeter-gram-form} of every subdiagram of $\Sigma$ has at most one positive square, so every subdiagram is negative semidefinite or of @{term:def:signature} $(1,q)$ with a possibly nontrivial @{term:def:kernel-cokernel}.
:::

::: {.proof}
For (1), the restriction of a @{term:def:definiteness/negative-definite} form to a subspace is @{term:def:definiteness/negative-definite}.
For (2), apply the upper bound of @prop:signature-under-restriction with $n_+(G) = 1$.
:::

## The spherical and euclidean classifications

::: {.theorem #thm:spherical-classification title="Classification of spherical Coxeter systems"}

An irreducible @{term:def:coxeter-group/coxeter-system} is spherical if and only if its @{term:def:coxeter-diagram} is one of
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

::: {.proof}

By definition, $(W,S)$ is spherical exactly when $B=-\tfrac12G$ is @{term:def:definiteness/positive-definite}. The connected @{term:def:coxeter-diagram/coxeter-graphs} with $B$ @{term:def:definiteness/positive-definite} are those of [@Hum90, §2.4, Figure 1, and §2.7, Theorem]. In [@Bou08, Ch. VI §4 no. 1, Ths. 1 and 2] the same list is the list of connected Coxeter graphs with $W$ finite, and $W$ is finite exactly when $B$ is @{term:def:definiteness/positive-definite}&#32;[@Bou08, Ch. V §4 no. 8, Th. 2].

The cited statements classify the connected Coxeter graphs whose form $B$ is @{term:def:definiteness/positive-definite}, and $G = -2B$.
:::

::: {#not:dihedral-diagrams .notation title="The diagrams $I_2(p)$" defines="$I_2(p)$"}

@{term:not:dihedral-diagrams} denotes the rank-two diagram with $m_{12} = p$, so that $I_2(3)\cong A_2$, $I_2(4)\cong B_2$ and $I_2(6)\cong G_2$.
:::

::: {.proposition #prop:bn-cn-coxeter-system title="$B_n$ and $C_n$ have one Coxeter system"}

The @{term:def:root-system-base/root-systems} $B_n$ and $C_n$ of @def:root-system-Bn-Cn are distinct crystallographic @{term:def:root-system-base/root-systems} with the same @{term:def:weyl-group}, the @{term:def:coxeter-group} of type $B_n$ [@Hum90, §2.9].
:::

::: {.proof}

This is [@Hum90, §2.9].
:::

::: {.theorem #thm:euclidean-classification title="Classification of euclidean Coxeter systems"}

An irreducible @{term:def:coxeter-group/coxeter-system} is euclidean if and only if its @{term:def:coxeter-diagram} is one of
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
each of rank $n+1$ [@Bou08, Ch. VI §4 no. 2, Th. 4; @Hum90, §2.5, Figure 2].
The diagram $\tilde A_1$ has two vertices joined by a bond with $m_{12} = \infty$, and $\tilde A_n$ for $n\geq 2$ is the cycle on $n+1$ vertices with all bonds $m_{ij} = 3$.
:::

::: {.proof}

This is the classification of the connected @{term:def:coxeter-diagram/coxeter-graphs} with $B$ @{term:def:calculus-real-positivity} and @{term:def:definiteness}&#32;[@Bou08, Ch. VI §4 no. 2, Th. 4; @Hum90, §2.5, Figure 2, §2.7, Theorem, and §6.5]. The graph that Bourbaki calls $\tilde B_2$ is $\tilde C_2$ here. For a connected graph with $B$ positive semidefinite and degenerate, $\ker B$ has rank $1$ [@Hum90, §2.6, Proposition (a)], so these are the euclidean diagrams.
:::

::: {.proposition #prop:euclidean-radical title="The radical of a euclidean diagram"}

Let $\Sigma$ be an irreducible euclidean diagram on the vertex set $I$, with @{term:def:coxeter-gram-form} $G[I,I]$ and simple roots $\theset{\alpha_s}_{s\in I}$.
Then $\ker G[I,I]$ is spanned by a vector
$$
\delta = \Sum_{s\in I} n_s\,\alpha_s
\qquad\text{with all } n_s > 0
,
$$
unique up to scalar, and $\delta^2 = 0$ [@Bou08, Ch. V §4 no. 9, Lemma 2; @Hum90, §2.6, Proposition (a)].
:::

::: {.proof}

That $\ker G[I,I]$ is one-dimensional and spanned by a vector of strictly positive coordinates is [@Bou08, Ch. V §4 no. 9, Lemma 2] and [@Hum90, §2.6, Proposition (a)]; the cited statement is for the @{term:def:calculus-real-positivity} form $B$, and $G = -2B$ has the same @{term:def:kernel-cokernel}.
Uniqueness up to scalar is the one-dimensionality, and $\delta^2 = \beta(\delta,\delta) = 0$ because $\delta$ lies in the kernel of the form.
:::

::: {.example #ex:affine-e8-radical title="The radical of $\tilde E_8$"}

Number the vertices of $\tilde E_8$ as $\alpha_0,\alpha_1,\dots,\alpha_8$, with $\alpha_1,\dots,\alpha_8$ the simple roots of $E_8$ in Bourbaki numbering and $\alpha_0$ the added vertex, joined to $\alpha_8$.
The kernel of the @{term:def:coxeter-gram-form} $G[I,I]$ is spanned by
$$
\delta = \alpha_0 + 2\alpha_1 + 3\alpha_2 + 4\alpha_3 + 6\alpha_4 + 5\alpha_5 + 4\alpha_6 + 3\alpha_7 + 2\alpha_8
,
$$
whose coefficients at $\alpha_1,\dots,\alpha_8$ are those of the highest root of $E_8$.
:::

## Crystallographic Coxeter systems

::: {.definition #def:crystallographic-coxeter defines="crystallographic Coxeter matrix; crystallographic|crystallographic"}

A @{term:def:coxeter-matrix} $M$ on $S$ is @{term:def:crystallographic-coxeter/crystallographic} if $m_{st}\in\theset{2,3,4,6,\infty}$ for all $s\neq t$.
:::

::: {.theorem #thm:crystallographic-lattice}

Let $M$ be a @{term:def:coxeter-matrix} on $S$, and let $W(M)$ act on $\RR^S$ by the reflections $s_{\alpha_s}$ of @def:coxeter-gram-form.
If the @{term:def:coxeter-diagram} $\Sigma(M)$ contains no circuit, then $W(M)$ preserves a lattice of full rank in $\RR^S$ if and only if $M$ is crystallographic.
In general, $W(M)$ preserves a lattice of full rank in $\RR^S$ if and only if $M$ is crystallographic and every circuit in $\Sigma(M)$ has an even number of edges labelled $4$ and an even number of edges labelled $6$ [@Hum90, §6.6, Proposition].
:::

::: {.proof}

This is [@Hum90, §6.6, Proposition], stated there for the @{term:def:geometric-representation/geometric-representation} with form $B$; the reflections of @def:coxeter-gram-form are those of $B$, since $G = -2B$.
:::

::: {.example #ex:crystallographic-rescaling title="Rescaling to an integral form"}

For a crystallographic $M$ with some $m_{st}\in\theset{4,6}$, the @{term:def:coxeter-gram-form} $G(M)$ is not integral by @prop:gram-form-integrality, and rescaling simple roots makes the pairings integral.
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
For $m_{st} = 6$ the same rescaling by $\sqrt3$ gives norms $-2$ and $-6$ with pairing $3$, which is the ratio occurring in $G_2$.
For $m_{st}\in\theset{2,3}$ the entries $0$ and $1$ are already integral, and the simply-laced diagrams need no rescaling.
:::

::: {.definition #def:coxeter-base-field defines="field of definition; $K(M)$"}

Let $M$ be a @{term:def:coxeter-matrix} on $S$.
Its @{term:def:coxeter-base-field} is the subfield
$$
K(M) \definedas \QQ\!\left(\, 2\cos(\pi/m_{st}) \;:\; s\neq t,\ m_{st} < \infty \,\right) \iscontainedin \RR
,
$$
the smallest field over which the @{term:def:coxeter-gram-form} $G(M)$ is defined.
:::

::: {.proposition #prop:coxeter-base-field-degree}

For an integer $m\geq 2$ one has $2\cos(\pi/m) = \zeta_{2m} + \inverseof{\zeta_{2m}}$ for a primitive $2m$-th root of unity $\zeta_{2m}$, so $\QQ(2\cos(\pi/m))$ is the maximal totally real subfield of $\QQ(\zeta_{2m})$ and
$$
\left[\QQ\!\left(2\cos(\pi/m)\right) : \QQ\right] = \tfrac12\,\#\unitsof{(\ZZ/2m\ZZ)}
.
$$
In particular $K(M) = \QQ$ exactly when $m_{st}\in\theset{2,3,\infty}$ for all $s\neq t$.
:::

::: {.proof}

The first identity is $\zeta_{2m} + \zeta_{2m}^{-1} = 2\cos(2\pi/2m) = 2\cos(\pi/m)$ for a primitive $2m$-th root, and $\zeta\mapsto\zeta^{-1}$ generates $\operatorname{Gal}(\QQ(\zeta_{2m})/\QQ)$, a @{term:def:group/group} of order $\#(\ZZ/2m\ZZ)^{\!\times}$.
Complex conjugation is $\zeta\mapsto\zeta^{-1}$, so it is the involution $\sigma$ of that group, and an element $x$ of the cyclotomic field is fixed by $\sigma$ exactly when $x\in\QQ(\zeta_{2m})^{\langle\sigma\rangle}$.
The fixed field of conjugation is the maximal totally real subfield, and $\zeta+\zeta^{-1}$ generates it: it is fixed, and $[\QQ(\zeta):\QQ(\zeta+\zeta^{-1})] = 2$ because $\zeta$ satisfies the quadratic $T^2 - (\zeta+\zeta^{-1})T + 1$ over that field and is not in it.
Hence $\QQ(2\cos(\pi/m))$ is that fixed field, of @{term:def:degree-of-field-extension/degree} $\tfrac12\#(\ZZ/2m\ZZ)^{\!\times}$ over $\QQ$.

For the specializations, Euler's $\varphi$ is $1$ exactly at $1$ and $2$, so $\tfrac12\varphi(2m) = 1$ exactly when $2m\in\{2,4\}$; $2m = 2$ would give $m = 1$, which is not an order $\geq2$, leaving $m = 2$.
The value $m = 3$ gives $\varphi(6) = 2$ and degree $1$ as well, so these two orders give rational values, and they give $2\cos(\pi/2) = 0$ and $2\cos(\pi/3) = 1$; the order $m = \infty$ is not in the index set of the union and contributes the diagonal (@def:polarization-functors) value $2$ of @def:coxeter-gram-form.
Every order $m\geq4$ has $\varphi(2m)\geq 4$ and hence degree $\geq2$, so $K(M) = \QQ$ exactly for the three listed orders.
:::

::: {.proposition #prop:gram-form-integrality title="When the Gram form is integral"}

$G(M)$ has all its entries in $\ZZ$ if and only if $m_{st}\in\theset{2,3,\infty}$ for every $s\neq t$.
Among the @{term:def:coxeter-matrix/coxeter-matrices} with every $m_{st}$ finite, these are exactly the simply-laced ones.
:::

::: {.proof}
The entries are the values $2\cos(\pi/m_{st})$ of @def:coxeter-gram-form (@ex:coxeter-form-values), and an entry lies in $\ZZ$ only if it lies in $\QQ$.
By @prop:coxeter-base-field-degree the @{term:def:degree-of-field-extension/degree} of $\QQ(2\cos(\pi/m))$ over $\QQ$ is $\tfrac12\#(\ZZ/2m\ZZ)^\times$, which equals $1$ exactly when $2m\in\theset{4,6}$, that is when $m\in\theset{2,3}$; the value at $m=\infty$ is $2$.
The remaining orders therefore give irrational entries, and the three admissible orders give $0$, $1$ and $2$.
:::

::: {.example #ex:noncrystallographic-base-rings title="The non-crystallographic spherical types"}

Of the spherical types of @thm:spherical-classification, those that are not crystallographic are $H_3$, $H_4$, and $I_2(p)$ for $p\notin\theset{2,3,4,6}$.

For $m = 5$,
$$
2\cos(\pi/5) = \varphi \definedas \frac{1+\sqrt5}{2},
\qquad
\varphi^2 = \varphi + 1
,
$$
so $H_3$ and $H_4$ both have base field $K = \QQ(\sqrt5)$, and their @{term:def:coxeter-gram-form/gram-forms} have entries in the ring of integers $\ZZ[\varphi]$ of that field.
For $m = 8$ the base field is $\QQ(\sqrt{2+\sqrt2})$, of degree $4$ over $\QQ$ by @prop:coxeter-base-field-degree.
:::

::: {.example #ex:galois-conjugate-gram-form title="Galois conjugates of a Gram form"}

Let $M$ be a @{term:def:coxeter-matrix} with base field $K = K(M)$, a totally real number field, and let $\sigma\in\gal(K/\QQ)$.
Applying $\sigma$ entrywise to $G(M)$ produces a symmetric $K$-valued form $\sigma(G(M))$ with the same diagonal $-2$.
It has the same rank as $G(M)$, because $\sigma$ maps each minor of $G(M)$ to the corresponding minor of $\sigma(G(M))$ and maps only $0$ to $0$.
Its signature can differ from that of $G(M)$.
Let $M$ be the rank-three @{term:def:coxeter-matrix} with $m_{12} = 2$, $m_{13} = 3$, $m_{23} = 8$, so that, with $c \definedas 2\cos(\pi/8) = \sqrt{2+\sqrt2}$,
$$
G(M) = \begin{pmatrix} -2 & 0 & 1 \\ 0 & -2 & c \\ 1 & c & -2 \end{pmatrix},
\qquad
\det G(M) = 2c^2 - 6 = 2\sqrt2 - 2 > 0
.
$$
The base field is $K = \QQ(\sqrt{2+\sqrt2})$, which contains $\sqrt2 = c^2 - 2$, and there is $\sigma\in\gal(K/\QQ)$ with $\sigma(c) = \sqrt{2-\sqrt2}$, so $\sigma(\sqrt2) = -\sqrt2$.
Both forms are nondegenerate, and on the span of the first two basis vectors both restrict to $\operatorname{diag}(-2,-2)$, so each has a @{term:def:definiteness/negative-definite} subspace of dimension $2$.
By @thm:sylvester each form has an orthogonal basis, in which its Gram matrix is $\operatorname{diag}(d_1,d_2,d_3)$, and $d_1d_2d_3$ differs from the determinant in the original basis by the square of a nonzero real number, so it has the same sign.
Since $\det G(M) > 0$ and at least two of the $d_i$ are negative, exactly two are, and $G(M)$ has signature $(1,2)$; its @{term:def:coxeter-gram-form} is Lorentzian in the sense of @def:definiteness.
Since $\det\sigma(G(M)) = 2\sigma(c)^2 - 6 = -2 - 2\sqrt2 < 0$, all three $d_i$ are negative, and $\sigma(G(M))$ is @{term:def:definiteness/negative-definite}.
:::
