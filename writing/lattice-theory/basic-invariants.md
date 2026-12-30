# Basic invariants of a lattice {#sec-basic-invariants}

Throughout, $R$ is a Dedekind [domain]{.other-sense} with fraction field $K$, the main case being $R=\bZ$ and $K=\bQ$, and $L\in\mathbf{Lat}_R$ is a @{term:def:lattice/lattice} as in @def:lattice.

::: {.notation #not:lattice-basic-invariants title="Norm and norm shells" defines="norm; norm shell; l-a|$L[a]$; norms; initial-norms|Norms; initial-norm|Norm"}

Let $L$ be an integral @{term:def:lattice/lattice}.
The @{term:not:lattice-basic-invariants} of $v\in L$ is the value of the form at the diagonal (@def:polarization-functors), $\beta_L(v,v)$.
For $a\in\bZ$ the @{term:not:lattice-basic-invariants/norm-shell} of $a$ is the set of vectors of that @{term:not:lattice-basic-invariants},
$$
L[a]\definedas\theset{v\in L\st \beta_L(v,v)=a}\subseteq L.
$$
When $L$ is @{term:def:even-lattice/even} every @{term:not:lattice-basic-invariants} is [even]{.other-sense}, so $L[a]$ is empty for [odd]{.other-sense} $a$.
:::

The notation $q_L$ is reserved for the @{term:def:discriminant/quadratic-discriminant-form} of @def:discriminant.

::: {.definition #def:odd-lattice title="Odd lattices" defines="odd lattice; plural|odd lattices; initial|Odd lattice; odd; initial-odd|Odd"}

An integral @{term:def:lattice/lattice} $L$ is an @term:def:odd-lattice if it is not an @term:def:even-lattice, that is, if some $v\in L$ has [odd]{.other-sense} @{term:not:lattice-basic-invariants} $\beta_L(v,v)$ [@Nik80, §1.1; @CS10, Ch. 2, §2].
:::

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

::: {.definition #def:isotropic-subspace title="Isotropic subspaces" defines="isotropic subspace; totally isotropic subspace; isotropic vector; isotropic-subspaces|isotropic subspaces; isotropic-vectors|isotropic vectors; initial-isotropic-vectors|Isotropic vectors; isotropic; totally isotropic; maximal; isotropics; initial-isotropic|Isotropic; isotropic classes; isotropic class; totally isotropic subspaces"}

Let $(V,b)$ be a finite-dimensional @{term:def:form-axioms/symmetric} bilinear space over a field of @{term:def:characteristic-of-field/characteristic} not $2$ and set $q(v)=b(v,v)$.
A nonzero vector $v$ is @{term:def:isotropic-subspace/isotropic} if $q(v)=0$.
A subspace $W\subseteq V$ is @{term:def:isotropic-subspace/isotropic} (also @{term:def:isotropic-subspace/totally-isotropic}) if $q(w)=0$ for all $w\in W$, equivalently $b|_{W\times W}=0$ [@Ger08, Def. 2.3].
The greatest dimension of an @{term:def:isotropic-subspace} of a [regular]{.other-sense} space is its @{term:def:witt-index} $i(V)$ (@def:witt-index) [@Ger08, Ch. 2, after Prop. 2.42].
An @{term:def:isotropic-subspace} of this greatest dimension is @{term:def:isotropic-subspace/maximal}.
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

::: {.definition #def:connection-index title="Connection index of a root system" defines="connection index; connection index of a root lattice"}

Let $R$ be a @{term:def:root-system-base/root-system} in a real vector space $V$, let $Q(R)\subseteq V$ be the subgroup generated by $R$ (the root @{term:def:lattice/lattice}), and let $P(R)$ be its @{term:def:coroot-weight/weight-lattice}.
The quotient $P(R)/Q(R)$ is finite, and its order is the @{term:def:connection-index} of $R$ [@Bou08, Ch. VI, §1, no. 9].
For a root @{term:def:lattice/lattice} $L$ it is the @{term:def:connection-index} of the @{term:def:root-system-base/root-system} $R(L)$ (@def:root-lattice).
:::

::: {.definition #def:coxeter-exponent title="Coxeter elements and exponents" defines="Coxeter element; Coxeter number; Coxeter exponent; exponents of a finite reflection group; coxeter-elements|Coxeter elements; coxeter-numbers|Coxeter numbers; exponents; Coxeter exponents"}

Let $W$ be an @{term:def:irreducible-closed-subset/irreducible} essential finite @{term:def:reflection-group} (@def:coxeter-group) with simple @{term:def:reflection-in-a-vector/reflections} $s_1,\ldots,s_n$.
A @{term:def:coxeter-exponent} is a product $s_1\cdots s_n$ in some order; all @{term:def:coxeter-exponent/coxeter-elements} are conjugate, and their common order is the @{term:def:coxeter-exponent/coxeter-number} $h$.
Set $\zeta_h=\exp(2\pi i/h)$. The eigenvalues of a @{term:def:coxeter-exponent} are $\zeta_h^{m_1},\ldots,\zeta_h^{m_n}$ with $1\le m_1\le\cdots\le m_n<h$.
The integers $m_i$ are the @{term:def:coxeter-exponent/exponents} of $W$ [@Hum90, §3.16, p. 75, as corrected in the second-printing errata; @Bou08, Ch. V, §6, no. 2, Def. 2].
For another @{term:def:primitive-root-of-unity/primitive} root $\eta=\zeta_h^a$ with $\gcd(a,h)=1$, the eigenvalue labels $r_i\in\{1,\ldots,h-1\}$ satisfying $\eta^{r_i}=\zeta_h^{m_i}$ obey $ar_i\equiv m_i\pmod h$; they need not be the @{term:def:exponent-of-abelian-group/exponents}. Convert the labels to the displayed normalization before using them as @{term:def:coxeter-exponent/coxeter-exponents} or invariant @{term:def:degree-of-polynomial/degrees}.
For $I_2(5)$, the product of the two simple @{term:def:reflection-in-a-vector/reflections} in lines meeting at angle $\pi/5$ is a rotation through $\pm 2\pi/5$, with eigenvalues $\zeta_5,\zeta_5^{-1}$. Its @{term:def:exponent-of-abelian-group/exponents} are $(1,4)$, whereas the increasing labels relative to $\zeta_5^2$ are $(2,3)$.
:::

::: {.definition #def:even-odd-part-reflection-group title="Even and odd parts of a reflection group" defines="even part of a reflection group; odd part of a reflection group; even part; odd part"}

Let $W$ be a finite @{term:def:reflection-group} acting on a real vector space.
The @{term:def:even-odd-part-reflection-group/even-part} $W^{+}$ is the @{term:def:kernel-cokernel} of the determinant: the normal subgroup of elements of determinant $1$ (the rotation subgroup), which are the products of an [even]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections} (see [@Hum90, §2.12 and §5.2]).
If $W$ is nontrivial, $W^+$ has @{term:def:index} $2$ and the @{term:def:even-odd-part-reflection-group/odd-part} is the complementary coset $W\setminus W^{+}$ of elements of determinant $-1$, the products of an [odd]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections}. If $W$ is trivial, its @{term:def:even-odd-part-reflection-group/odd-part} is empty.
:::

::: {.definition #def:nef-cone title="Nef cone" defines="nef cone; nef-x|$\operatorname{Nef}(X)$; nef class; nef-classes|nef classes; nef-cones|nef cones; nef; initial-nef|Nef"}

Let $X$ be a @{term:def:smooth-projective-surface}.
A class $\alpha\in\operatorname{NS}(X)_{\bR}$ is @{term:def:nef-cone/nef} if $(\alpha\cdot C)\ge0$ for every curve $C\subset X$.
The @{term:def:nef-cone} $\operatorname{Nef}(X)\subseteq\operatorname{NS}(X)_{\bR}$ is the @{term:def:closed-cone/cone} of @{term:def:nef-cone/nef-classes}; it is convex and is the closure of the @{term:def:ample-cone} (see [@Huy16, Ch. 8, Def. 1.1; @Laz04, Def. 1.4.20]).
For a @{term:def:k3-surface/k3-surface} the @{term:def:ample-cone} is that of @def:ample-cone.
More generally, a $\QQ$-Cartier divisor on a proper variety is @{term:def:nef-cone/nef} when it has nonnegative intersection with every integral curve [@KM98, Notation 0.4(3)]. Over a @{term:def:base-scheme/base} one tests the curves contracted by the structure @{term:def:cells/morphism}.
:::

::: {.definition #def:lattice-polarization-k3 title="Lattice polarization of a K3 surface" defines="lattice polarization of a K3 surface; lattice polarization; m--polarized-k3-surface|$M$-polarized K3 surface; ample"}

Let $M$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(1,t)$ and $X$ a @{term:def:k3-surface/k3-surface}.
A @{term:def:lattice-polarization-k3/lattice-polarization} of $X$ by $M$ is a @{term:def:primitive-embedding} $j\colon M\hookrightarrow\operatorname{Pic}(X)$ (@def:primitive-embedding); the pair $(X,j)$ is an @{term:def:lattice-polarization-k3/m--polarized-k3-surface}.
Let $C(M)^{+}$ be the set of vectors of $M$ in the @{term:not:reflection-groups-sign-convention/positive-cone} of $M$ that pair positively with a fixed set $\Delta(M)^{+}$ of positive roots, the vectors of @{term:not:lattice-basic-invariants} $-2$.
The @{term:def:numerical-polarization/polarization} is @{term:def:lattice-polarization-k3/ample} when $j(C(M)^{+})$ contains an @{term:def:ample-line-bundle/ample-class} (see [@Dol96, §1, Definition]).
:::

::: {.definition #def:polarization-vector title="Polarization vector" defines="polarization vector"}

Let $X$ be a @{term:def:k3-surface/k3-surface} with a @{term:def:numerical-polarization/polarization} $L$, an @{term:def:ample-line-bundle/ample-line-bundle} that is @{term:def:saturation/primitive} in $\operatorname{Pic}(X)$ and has @{term:def:numerical-polarization/degree} $2d=(L)^2$ [@Huy16, Ch. 2, Def. 4.1].
The @{term:def:polarization-vector} is the class $h=c_1(L)\in\operatorname{Pic}(X)$, a vector of @{term:not:lattice-basic-invariants} $2d$ in the @{term:def:lattice/lattice} $\operatorname{Pic}(X)$.
For a @{term:def:rank-of-free-module/rank} one @{term:def:lattice-polarization-k3/lattice-polarization} $j\colon\bZ\,h_0\hookrightarrow\operatorname{Pic}(X)$ (@def:lattice-polarization-k3) it is $j(h_0)$ [@Dol96, §1].
:::
