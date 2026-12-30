# Basic invariants of a lattice {#sec-basic-invariants}

Throughout, $R$ is a Dedekind [domain]{.other-sense} with fraction field $K$, the main case being $R=\bZ$ and $K=\bQ$, and $L\in\mathbf{Lat}_R$ is a @{term:def:lattice/lattice} as in @def:lattice.

The notation $q_L$ is reserved for the @{term:def:discriminant/quadratic-discriminant-form} of @def:discriminant.

::: {.definition #def:induced-integral-lattice-structure title="Induced integral lattice structure" defines="induced integral lattice structure; induced integral lattice; induced-integral-lattice-structures|induced integral lattice structures; integral-lattice-structure-induced|integral lattice structure induced"}

Let $L$ be a @{term:def:lattice/lattice}, with form $\beta_L$ extended bilinearly to $L\otimes\bQ$, and let $M\subseteq L\otimes\bQ$ be a subgroup that is @{term:def:free-module/free} of finite @{term:def:rank-of-free-module/rank}.
If $\beta_L(M,M)\subseteq\bZ$, the restriction $\beta_L|_{M\times M}$ makes $M$ an integral @{term:def:lattice/lattice}, the @{term:def:induced-integral-lattice-structure/integral-lattice-structure-induced} on $M$ by $L$.
:::

::: {.definition #def:sign-twist-equivalence title="Sign-twist equivalence of lattices" defines="sign-twist equivalence of lattices; sign-twist equivalence; sign twist; sign-twist-equivalent|sign-twist equivalent"}

Two @{term:def:lattice/lattices} $L$ and $M$ are @{term:def:sign-twist-equivalence/sign-twist-equivalent} if $L\cong M$ or $L\cong M(-1)$, where $M(-1)$ is the @{term:def:form-twist} of $M$ by $-1$.
:::

::: {.definition #def:lattice-divisibility title="Divisibility of a vector" defines="divisibility ideal; i-v|$I_v$; divisibility; divisibility-l-v|$\divisibility_L(v)$; divisibility-ideals|divisibility ideals; initial-divisibility|Divisibility"}

Let $v\in L$.
The @{term:def:lattice-divisibility} of $v$ is the @{term:def:codomain-of-a-map/image} of the functional $\beta_L(v,-)$,
$$
I_v\definedas\operatorname{im}\qty{\beta_L(v,-)\colon L\longrightarrow R}\triangleleft R.
$$
For $R=\bZ$ it has a unique nonnegative generator, the @{term:def:lattice-divisibility/divisibility} of $v$,
$$
\divisibility_L(v)\definedas\gcd\theset{\beta_L(v,x)\st x\in L},
\qquad
I_v=\divisibility_L(v)\bZ.
$$
If $I_v\ne0$, then $\divisibility_L(v)$ is the largest positive integer dividing every value $\beta_L(v,x)$. If $I_v=0$, set $\divisibility_L(v)=0$.
:::

::: {.definition #def:lattice-discriminant-class title="Discriminant class of a vector" defines="dual vector; v-star|$v^*$; discriminant class; v-star-2|$[v^*]$; discriminant-classes|discriminant classes; dual-vectors|dual vectors"}

Let $L\in\mathbf{Lat}_{\bZ}^{\mathrm{nd}}$ be integral and let $0\ne v\in L$.
The @{term:def:lattice-discriminant-class} of $v$ is
$$
v^*\definedas\tfrac{1}{\divisibility_L(v)}\,v\in L^\#,
$$
which lies in the metric @{term:def:metric-dual/dual} by @def:lattice-divisibility: every value $\beta_{L}(v^*,x)=\beta_L(v,x)/\divisibility_L(v)$ is an integer.
The @{term:def:lattice-discriminant-class/discriminant-class} of $v$ is its @{term:def:codomain-of-a-map/image}
$$
[v^*]\definedas\pi_L(v^*)\in A_L^\sharp
$$
under the @{term:def:kernel-cokernel/cokernel} @{term:def:cells/morphism} $\pi_L\colon L^\#\twoheadrightarrow A_L^\sharp$ of @def:discriminant.
:::

::: {.definition #def:descent-class title="Descent to the discriminant group" defines="descent class; v-star|$v^*$; isotropic class; c-l|$\mathcal C(L)$; isotropic-classes|isotropic classes"}

Let $L$ be an @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} with @{term:def:metric-dual/discriminant-group} $A_L=L^\sharp/L$ and @{term:def:discriminant/quadratic-discriminant-form} $q_L$.
For $0\ne v\in L$, its @{term:def:descent-class} is the @{term:def:lattice-discriminant-class/discriminant-class} of @def:lattice-discriminant-class. In descent calculations we abbreviate the class $[v^*]$ to $v^*$ when working in $A_L$. Thus in this convention
$$
v^* \definedas \frac{v}{\divisibility_L(v)}+L\in A_L.
$$
Write
$$
\mathcal C(L) \definedas \theset{c \in A_L \st q_L(c) = 0}
$$
for the set of @{term:def:descent-class/isotropic-classes}, the zero class included.
:::

::: {.definition #def:orthonormal-basis title="Orthonormal bases" defines="orthonormal basis; orthonormal-bases|Orthonormal bases; orthonormal-bases-e4afc65|orthonormal bases; orthonormal|orthonormal"}

Let $V$ be a finite-dimensional real inner product space with @{term:not:lattice-basic-invariants} $\|v\|=\sqrt{\langle v,v\rangle}$.
A @{term:def:based-module} $e_1,\ldots,e_n$ of $V$ is @{term:def:orthonormal-basis/orthonormal} if $\|e_i\|=1$ for all $i$ and $\langle e_i,e_j\rangle=0$ for $i\ne j$ [@Axl15, Ch. 6B].
:::

::: {.definition #def:operator-norm title="Operator norm" defines="operator norm; norm of an operator; t|$\|T\|$"}

Let $T\colon X\to Y$ be a linear map of normed spaces.
The @{term:def:operator-norm} of $T$ is
$$
\|T\|\definedas\sup_{x\in X,\ x\ne0}\frac{\|Tx\|}{\|x\|},
$$
which is the smallest $c$ with $\|Tx\|\le c\|x\|$ for all $x\in X$; it is finite exactly when $T$ is bounded [@Kre78, §2.7, (2)].
For a @{term:def:definiteness/positive-definite} @{term:def:lattice/lattice} (@def:definiteness) the @{term:not:lattice-basic-invariants} on its real span is $\|x\|=\sqrt{\beta(x,x)}$, the @{term:def:euclidean-structure/euclidean} [norm]{.other-sense} of @not:lattice-basic-invariants.
:::

::: {.definition #def:maximal-positive-definite-subspace title="Maximal positive definite subspaces" defines="maximal positive definite subspace; positive index; ind-plus-v|$\operatorname{ind}^{+}(V)$; maximal-positive-definite-subspace-dc8bdee|maximal positive-definite subspace; maximal-positive-definite-subspaces|maximal positive definite subspaces; maximal"}

Let $(V,b)$ be a finite-dimensional real @{term:def:form-axioms/symmetric} bilinear space of @{term:def:signature} $(p,q,r)$.
A subspace $P\subseteq V$ is a @{term:def:maximal-positive-definite-subspace} if $b|_P$ is @{term:def:definiteness/positive-definite} and $P$ is [maximal]{.other-sense} under inclusion among such subspaces.
All @{term:def:maximal-positive-definite-subspace/maximal-positive-definite-subspaces} have the same dimension $p$, the @{term:def:maximal-positive-definite-subspace/positive-index} $\operatorname{ind}^{+}(V)$ [@OM00, §61A; @Ger08, Def. 2.41].
:::

::: {.definition #def:negative-index title="Negative index of a lattice" defines="negative index of a lattice; negative index; ind-l|$\operatorname{ind}^{-}(L)$"}

Let $L$ be a @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice} and $L_{\bR}=L\otimes\bR$ its real quadratic space.
The @{term:def:negative-index/negative-index} $\operatorname{ind}^{-}(L)$ is the dimension of a @{term:def:maximal-positive-definite-subspace/maximal} @{term:def:definiteness/negative-definite} subspace of $L_{\bR}$, which is the entry $q$ of the @{term:def:signature} $(p,q,r)$ (@def:signature) of $L$ [@Ger08, Def. 2.41].
:::

::: {.definition #def:isotropic-basis-hyperbolic-plane title="Isotropic basis of a hyperbolic plane" defines="isotropic basis of a hyperbolic plane; isotropic basis; hyperbolic pair; hyperbolic-pairs|hyperbolic pairs; isotropic-bases|isotropic bases; hyperbolic basis; hyperbolic bases"}

Let $H$ be a @{term:def:hyperbolic-plane} over a field.
An @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} of $H$ is a @{term:def:based-module} $e,f$ with
$$
b(e,e)=b(f,f)=0,\qquad b(e,f)=1,
$$
also called a @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} or a @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pair}, as in [@Cas78, Ch. 2, §2, (2.1)].
The defining @{term:def:based-module} $e,f$ of the @{term:def:lattice/lattice} $U$ in @def:hyperbolic-plane is an @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis}.
:::

::: {.definition #def:characteristic-vector title="Characteristic vectors" defines="characteristic vector; characteristic; characteristic vectors"}

Let $L$ be a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice}.
A covector $c$ in the @{term:def:metric-dual/dual-lattice} $L^\#$ is
@{term:def:characteristic-vector/characteristic} if
$$
c\cdot x\equiv x^2\pmod 2
\qquad\text{for every }x\in L.
$$
A vector in $L$ is @{term:def:characteristic-vector/characteristic}
when it satisfies the same congruences. For a
@{term:def:unimodular/unimodular-lattice} the two notions agree since $L=L^\#$.
:::

## Orthogonal splittings and positive cones

::: {.definition #def:lattice-split title="Orthogonal splitting" defines="orthogonal splitting; splits; Split; split-2|split"}

Let $\iota_S:S\hookrightarrow L$ and $\iota_T:T\hookrightarrow L$ be embeddings of bilinear @{term:def:lattice/lattices}. They give an $R$-linear map
$$
j:S\oplus T\longrightarrow L,\qquad (s,t)\longmapsto\iota_S(s)+\iota_T(t).
$$
They give an @{term:def:lattice-split} when this map is an isometry $S\perp T\simeq L$. Equivalently, $j$ is an @{term:def:isomorphism-of-objects/isomorphism} of modules and both mixed pairings $\beta_L(\iota_S S,\iota_T T)$ and $\beta_L(\iota_T T,\iota_S S)$ vanish.
:::

::: {#not:reflection-groups-sign-convention .notation title="Sign convention" defines="hyperbolic lattice; positive cone; c-l|$C_L$; hyperbolic lattices; positive cones; hyperbolic; initial-hyperbolic|Hyperbolic"}

An @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} $L$ of @{term:def:signature} $(1, n)$ is called @{term:not:reflection-groups-sign-convention/hyperbolic} (@def:definiteness); its @{term:not:reflection-groups-sign-convention/positive-cone}
$$
C_L \definedas \theset{ v\in L_\RR \mid v^2 > 0 }
$$
has two connected components. The hyperplane $v^{\perp}$ @{term:def:orthogonal-complement/orthogonal} to a vector $v$ of negative square meets both components.
We fix one component $C_L^+$.
:::
