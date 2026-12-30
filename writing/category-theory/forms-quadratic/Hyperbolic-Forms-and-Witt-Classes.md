# Hyperbolic forms and Witt classes {#sec-hyperbolic-witt}

Fix a @{term:def:operation-axioms/commutative} ring $R$ and take the value module $W=R$, so that the form category is $\mathcal B_{R,R}$ as in @def:form-categories, and its objects are pairs $(M,b)$ with $b\colon M\times M\to R$ bilinear.
@{term:def:lattice/initial-lattices}, unimodularity, @{term:def:metric-dual/dual-lattices}, and discriminant modules are those of @sec-lattices-discriminant. The ambient bilinear category does not impose symmetry. The classical Witt ring $W(R)=W_{\mathrm{sym}}(R)$ defined in @def:witt-class uses only @{term:def:form-axioms/symmetric} unimodular forms and @{term:def:form-axioms/symmetric} @{term:def:lagrangian/metabolic} summands. The separate @{term:def:group/group} $W_{\mathrm{bil}}(R)$ on the full bilinear @{term:def:codomain-of-a-map/domain} is defined in @def:bilinear-witt-group.

## The hyperbolic form on a module and its dual {#sec-hyperbolic-form}

::: {.definition #def:hyperbolic-form title="Hyperbolic forms" defines="$M^{*}$; hyperbolic form; h-m|$H(M)$; hyperbolic forms; hyperbolic; initial-hyperbolic-forms|Hyperbolic forms"}

Let $M$ be an $R$-module and write $M^{*}=\Hom_R(M,R)$.
The @{term:def:hyperbolic-form/hyperbolic-form} on $M\oplus M^{*}$ is
$$
h_M\qty{(x,\varphi),(y,\psi)}=\psi(x)+\varphi(y).
$$
It is $R$-bilinear and @{term:def:form-axioms/symmetric}, and
$$
H(M):=(M\oplus M^{*},h_M)
$$
is an object of $\mathcal B_{R,R}$.
:::

::: {.proposition #prop:hyperbolic-adjoint title="The adjoint map of a hyperbolic form"}

Let $\operatorname{can}_M\colon M\to M^{**}$ be the biduality map of @def:closed-monoidal, $\operatorname{can}_M(x)(\psi)=\psi(x)$.
Under the [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} $(M\oplus M^{*})^{*}\cong M^{*}\oplus M^{**}$, the @{term:def:pairing-adjoints/adjoint} map of @def:polarization is
$$
h_M^{\sharp}\colon M\oplus M^{*}\too M^{*}\oplus M^{**},
\qquad
h_M^{\sharp}(x,\varphi)=\qty{\varphi,\operatorname{can}_M(x)}.
$$
Hence $h_M$ is @{term:def:polarization/nondegenerate} if and only if $\operatorname{can}_M$ is @{term:def:injective-map/injective}, and @{term:def:polarization/perfect} if and only if $\operatorname{can}_M$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="prop:hyperbolic-adjoint"}

A functional on a @{term:def:preadditive/biproduct} restricts to its two summands, giving the @{term:def:isomorphism-of-objects/isomorphism} $\Hom_R(M\oplus M^{*},R)\cong M^{*}\oplus M^{**}$ that sends $\lambda$ to $(\lambda\circ\iota_M,\lambda\circ\iota_{M^{*}})$.
Apply it to $\lambda=h_M^{\sharp}(x,\varphi)$, whose value on $(y,\psi)$ is $\psi(x)+\varphi(y)$: the restriction to $M\oplus0$ is $y\mapsto\varphi(y)$, which is $\varphi$, and the restriction to $0\oplus M^{*}$ is $\psi\mapsto\psi(x)$, which is $\operatorname{can}_M(x)$.
So $h_M^{\sharp}$ is the @{term:def:cells/morphism} displayed, and its two components are $\varphi$ and $\operatorname{can}_M(x)$.

After interchanging the @{term:def:globular-boundary} summands, $h_M^{\sharp}$ is $\id_{M^{*}}\oplus\operatorname{can}_M$.
In the original order its @{term:def:kernel-cokernel} is $\ker\operatorname{can}_M\oplus0\subseteq M\oplus M^*$, so it is @{term:def:injective-map/injective} exactly when $\operatorname{can}_M$ is. The displayed direct-sum map is an @{term:def:isomorphism-of-objects/isomorphism} exactly when $\operatorname{can}_M$ is, since its other component is $\id_{M^{*}}$.
By @def:polarization, nondegeneracy of $h_M$ is vanishing of $\ker h_M^{\sharp}$ and perfection is vanishing of $\ker h_M^{\sharp}$ and $\operatorname{coker}h_M^{\sharp}$, so the two @{term:def:equivalence-of-objects/equivalences} asserted follow.
:::

::: {.lemma #lem:double-dual-fg-projective title="The double dual of a finitely generated projective module"}

For a @{term:def:finitely-generated-projective-module} $R$-module $M$, the biduality map $\operatorname{can}_M\colon M\to M^{**}$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="lem:double-dual-fg-projective"}

@{term:def:dualizable-object/initial-evaluation} @{term:def:commutative-diagram/commutes} with finite @{term:def:preadditive/biproducts}: $\operatorname{can}_{M\oplus M'}=\operatorname{can}_M\oplus\operatorname{can}_{M'}$, since a functional on a @{term:def:preadditive/biproduct} is a pair of functionals and @{term:def:dualizable-object/evaluation} is componentwise.
For a @{term:def:free-module/free} module of finite @{term:def:rank-of-free-module/rank}, $\operatorname{can}_{R^{n}}\colon R^{n}\to(R^{n})^{**}\cong R^{n}$ is the identity, because a functional is determined by its values on a @{term:def:based-module} and @{term:def:dualizable-object/evaluation} against the @{term:def:dualizable-object/dual} @{term:def:based-module} returns those values.

A @{term:def:finitely-generated-projective-module} module is a summand of a @{term:def:module-subcategories} @{term:def:free-module}, $M\oplus M'\cong R^{n}$.
Then $\operatorname{can}_M\oplus\operatorname{can}_{M'}\cong\operatorname{can}_{R^{n}}\cong\id$, and a summand of an @{term:def:isomorphism-of-objects/isomorphism} is an @{term:def:isomorphism-of-objects/isomorphism}: if $f\oplus g$ is @{term:def:equivalence-of-categories/invertible}, its inverse has components $f^{-1}$ and $g^{-1}$ under the same @{term:def:preadditive/biproduct} decomposition.
Hence $\operatorname{can}_M$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proposition #prop:hyperbolic-lattice title="Hyperbolic lattices"}

Let $R$ be a Dedekind [domain]{.other-sense} and let $M$ be a @{term:def:finitely-generated-projective-module} $R$-module.
Then $H(M)$ is a unimodular $R$-lattice in the sense of @def:lattice and @def:unimodular, and $A_{H(M)}^\sharp=0$ (@def:metric-dual). For $R=\bZ$, its @{term:def:discriminant/bilinear-discriminant-form} is $A_{H(M)}=0$.
:::

::: {.proof proves="prop:hyperbolic-lattice"}

The @{term:def:dualizable-object/dual} $M^{*}=\Hom_R(M,R)$ of a @{term:def:finitely-generated-projective-module} module is @{term:def:finitely-generated-projective-module}: a decomposition $M\oplus M'\cong R^{n}$ gives $M^{*}\oplus M'^{*}\cong(R^{n})^{*}\cong R^{n}$, because $\Hom_R(-,R)$ carries finite @{term:def:preadditive/biproducts} to finite @{term:def:preadditive/biproducts}.
So $M\oplus M^{*}$ is @{term:def:finitely-generated-projective-module} and $H(M)$ is an $R$-lattice in the sense of @def:lattice.

By @lem:double-dual-fg-projective the biduality map $\operatorname{can}_M$ is an @{term:def:isomorphism-of-objects/isomorphism}, so by @prop:hyperbolic-adjoint the @{term:def:pairing-adjoints/adjoint} (@def:polarization) $h_M^{\sharp}$ is an @{term:def:isomorphism-of-objects/isomorphism}.
Vanishing of the @{term:def:polarization/radical} and the @{term:def:polarization/coradical} is then nondegeneracy and perfection by @def:polarization, so $h_M$ is @{term:def:polarization/perfect}.

By @thm:double-complex, $A_{H(M)}^\sharp\cong\operatorname{coker}h_M^\sharp=0$, which is unimodularity by @def:unimodular. For $R=\bZ$, the @{term:def:lattice-level/bilinear-denominator} is $1$, so the discriminant object of @def:discriminant is $(0,0,0)$.
:::

::: {.example #ex:hyperbolic-plane title="The hyperbolic plane"}

Take $M=R$ and the @{term:def:based-module} $e=(1,0)$, $f=(0,\id_R)$ of $R\oplus R^{*}$.
Then
$$
h_R(e,e)=0,\qquad h_R(f,f)=0,\qquad h_R(e,f)=1,
$$
so $H(R)$ has Gram matrix
$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
For $R=\bZ$ the @{term:def:lattice/lattice} $H(\bZ)$ is @{term:def:even-lattice/even}, unimodular, and of @{term:def:signature} $(1,1)$.
:::

::: {.definition #def:hyperbolic-functor title="The hyperbolic functor" defines="$H(u)$; hyperbolic functor; h|$H$"}

For an @{term:def:isomorphism-of-objects/isomorphism} $u\colon M\to N$ of $R$-modules define @{term:def:hyperbolic-functor} by
$$
H(u)(x,\varphi)=\qty{u(x),\varphi\circ u^{-1}}.
$$
Then
$$
h_N\qty{H(u)(x,\varphi),H(u)(y,\psi)}
=\qty{\psi\circ u^{-1}}\qty{u(x)}+\qty{\varphi\circ u^{-1}}\qty{u(y)}
=\psi(x)+\varphi(y),
$$
so $H(u)$ is an isometry $H(M)\to H(N)$.
The assignment defines a functor
$$
H\colon(R\text{-}\mathbf{Mod})^{\simeq}\too(\mathcal B_{R,R})^{\simeq}
$$
between the @{term:def:core/cores} of @def:core.
:::

::: {.definition #def:lagrangian title="Lagrangians and metabolic forms" defines="$N^{\perp}$; lagrangian; metabolic form; lagrangians|lagrangians; metabolic-forms|metabolic forms; metabolic; initial-lagrangian|Lagrangian"}

Let $(M,b)$ be an object of $\mathcal B_{R,R}$ and let $N\iscontainedin M$ be a submodule.
Write
$$
N^{\perp}=\{x\in M\mid b(x,y)=0\text{ for all }y\in N\}.
$$
A @{term:def:lagrangian/lagrangian} of $(M,b)$ is a direct summand $N\iscontainedin M$ with $N=N^{\perp}$.
The form $(M,b)$ is @{term:def:lagrangian/metabolic} if it admits a @{term:def:lagrangian/lagrangian}. This definition is used here on the ambient bilinear category. Its @{term:def:form-axioms/symmetric} specialization is the one in [@MH73, §I.6; @Ran98, Def. 20.1]; those references do not identify arbitrary nonsymmetric @{term:def:lagrangian/metabolic-forms} with @{term:def:form-axioms/symmetric} @{term:def:hyperbolic-form/hyperbolic-forms}.

For a symplectic vector space over a field, the same equation $N=N^\perp$ characterizes a @{term:def:lagrangian/initial-lagrangian} subspace. A submanifold of a symplectic manifold is @{term:def:lagrangian/initial-lagrangian} if its tangent space is @{term:def:lagrangian/initial-lagrangian} at every point. A fibration is @{term:def:lagrangian/initial-lagrangian} when its @{term:def:fiber-over-point/fibres} over [regular]{.other-sense} values have this property.
:::

::: {#not:split-and-metabolic .notation title="Split and metabolic" defines="split form"}
In the @{term:def:form-axioms/symmetric} category, a @{term:def:lagrangian/metabolic-form} is called a @{term:not:split-and-metabolic} in [@MH73, Def. I.6.1] (compare @def:split-form). The term @{term:def:lagrangian/metabolic} is due to Knebusch [@MH73, §I.6].
:::

::: {.proposition #prop:hyperbolic-metabolic title="Hyperbolic forms are metabolic"}

Let $M$ be an $R$-module for which $\operatorname{can}_M$ is @{term:def:injective-map/injective}.
Then $0\oplus M^{*}$ is a @{term:def:lagrangian/lagrangian} of $H(M)$.
:::

::: {.proof proves="prop:hyperbolic-metabolic"}

The submodule $0\oplus M^{*}$ is a direct summand of $M\oplus M^{*}$, with complement $M\oplus0$.
For $\psi\in M^{*}$,
$$
h_M\qty{(x,\varphi),(0,\psi)}=\psi(x)+\varphi(0)=\psi(x),
$$
so $(0\oplus M^{*})^{\perp}$ consists of the pairs $(x,\varphi)$ with $\psi(x)=0$ for every $\psi\in M^{*}$, that is, with $\operatorname{can}_M(x)=0$.
Injectivity of $\operatorname{can}_M$ gives $x=0$, so $(0\oplus M^{*})^{\perp}=0\oplus M^{*}$ and the submodule is a @{term:def:lagrangian/lagrangian} in the sense of @def:lagrangian.
:::

::: {.proposition #prop:metabolic-closure title="Closure of metabolic forms"}

Let $(X,b_X)$ and $(Y,b_Y)$ be @{term:def:lagrangian/metabolic} @{term:def:polarization/perfect} forms on @{term:def:finitely-generated-projective-module} $R$-modules, with @{term:def:lagrangian/lagrangians} $N_X$ and $N_Y$, and let $(Z,b_Z)$ be @{term:def:polarization/perfect} on a @{term:def:finitely-generated-projective-module} module. Symmetry is not needed for the following closures.
Then $X\perp Y$ is @{term:def:lagrangian/metabolic}, with @{term:def:lagrangian/lagrangian} $N_X\perp N_Y$, and $X\otimes Z$, with the tensor product form of @def:form-tensor, is @{term:def:lagrangian/metabolic}, with @{term:def:lagrangian/lagrangian} $N_X\otimes Z$.
:::

::: {.proof proves="prop:metabolic-closure"}

@{term:def:orthogonal-complement/initial-orthogonal} complementation in an @{term:def:orthogonal-sum} is componentwise, so $(N_X\oplus N_Y)^\perp=N_X\oplus N_Y$. It is a direct summand.

For tensor product, restriction after the @{term:def:polarization/perfect} @{term:def:pairing-adjoints/adjoint} gives a @{term:def:split-short-exact-sequence/split-exact-sequence}
$$
0\longrightarrow N_X\longrightarrow X
\xrightarrow{x\mapsto b_X(x,-)|_{N_X}}N_X^*
\longrightarrow0.
$$
Restriction is onto because $N_X$ is a direct summand, and its @{term:def:kernel-cokernel} is $N_X^\perp=N_X$. Tensor with the @{term:def:projective-module} $Z$ and use the @{term:def:pairing-adjoints/perfect-pairing} $Z\simeq Z^*$ to identify the resulting map with
$$
X\otimes Z\longrightarrow(N_X\otimes Z)^*.
$$
Its @{term:def:kernel-cokernel} is $N_X\otimes Z$, which is a direct summand. This proves the tensor-product assertion on the full bilinear @{term:def:codomain-of-a-map/domain}; its @{term:def:form-axioms/symmetric} case is [@MH73, Lem. I.7.2].
:::

::: {.proposition #prop:negation-is-metabolic title="A form orthogonally summed with its twist"}

Let $(X,b_X)$ be a @{term:def:polarization/perfect} form over $R$.
Then $X\perp X(-1)$, with the @{term:def:form-twist} of @def:form-twist, is @{term:def:lagrangian/metabolic}, and
$$
N\definedas\theset{(x,x)\st x\in X}
$$
is a @{term:def:lagrangian/lagrangian}.
:::

::: {.proof proves="prop:negation-is-metabolic"}

This gives additive inverses in $W_{\mathrm{bil}}(R)$, and in $W(R)$ on the @{term:def:form-axioms/symmetric} [domain]{.other-sense} [@MH73, Lem. I.6.2]: the diagonal (@def:diagonal-morphism) $N=\theset{(x,x)}$ is a direct summand with retraction $(x,y)\mapsto x$, it is @{term:def:orthogonal-complement/isotropic} because the two summands carry opposite forms, and an element of its @{term:def:orthogonal-complement/orthogonal-complement} satisfies $b_X(x,z)=b_X(y,z)$ for all $z$, so $x=y$ by perfection.
:::

## Hyperbolic stabilization {#sec-hyperbolic-stabilization}

::: {.definition #def:hyperbolic-stabilization title="Orthogonal sum with a fixed object" defines="$F_M$; iota-m-x|$\iota^{M}_{X}$; hyperbolic stabilization; s|$S$"}

With the @{term:def:orthogonal-sum} of @def:orthogonal-sum, an object $M$ of $\mathcal B_{R,R}$ defines
$$
F_M\colon\mathcal B_{R,R}\too\mathcal B_{R,R},
\qquad
F_M(X)=X\perp M,
\qquad
F_M(f)=f\oplus\id_{M},
$$
together with the inclusion of the first summand
$$
\iota^{M}_{X}\colon X\too F_M(X),
$$
a @{term:def:cells/morphism} of $\mathcal B_{R,R}$ natural in $X$.
The @{term:def:hyperbolic-stabilization/hyperbolic-stabilization} is
$$
S:=F_{H(R)} .
$$
For $R$ a Dedekind [domain]{.other-sense} and $M$ an $R$-lattice, $F_M$ restricts to an endofunctor of $\mathbf{Lat}_R$.
:::

::: {.proposition #prop:orthogonal-sum-unimodular title="Nondegeneracy and unimodularity of orthogonal sums"}

Let $R$ be a ring and let $(L,b_L)$ and $(L',b_{L'})$ be forms over $R$ with @{term:def:finitely-generated-projective-module} underlying modules.
If both are @{term:def:polarization/nondegenerate} then $L\perp L'$ is @{term:def:polarization/nondegenerate}, and if both are unimodular $R$-lattices then $L\perp L'$ is a unimodular $R$-lattice.
:::

::: {.proof proves="prop:orthogonal-sum-unimodular"}

Under $(L\oplus L')^{*}\cong L^{*}\oplus L'^{*}$ the @{term:def:pairing-adjoints/adjoint} (@def:polarization) of the @{term:def:orthogonal-sum} is $b_{L\perp L'}^{\sharp}=b_L^{\sharp}\oplus b_{L'}^{\sharp}$, by @def:orthogonal-sum: the mixed terms vanish, so the components of $b_{L\perp L'}^{\sharp}(x,x')$ are $b_L^{\sharp}(x)$ and $b_{L'}^{\sharp}(x')$.
A @{term:def:preadditive/biproduct} @{term:def:cells/morphism} has zero @{term:def:kernel-cokernel} exactly when both components do, and is an @{term:def:isomorphism-of-objects/isomorphism} exactly when both components are, so the two assertions follow from @def:polarization and @def:unimodular.
The underlying module of an @{term:def:orthogonal-sum} of @{term:def:lattice/lattices} is @{term:def:finitely-generated-projective-module}, being a @{term:def:preadditive/biproduct} of such.
:::

::: {.proposition #prop:stabilization-discriminant title="Stabilization preserves the discriminant"}

Let $R$ be a Dedekind [domain]{.other-sense} with fraction field $K$, and let $L$ be an $R$-lattice.
The [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} $(L\oplus H(R))^{*}\cong L^{*}\oplus H(R)^{*}$ identifies
$$
b_{S(L)}^{\sharp}=b_L^{\sharp}\oplus h_R^{\sharp}.
$$
It induces an @{term:def:isomorphism-of-objects/isomorphism} of $R$-modules
$$
\operatorname{coker}b_{S(L)}^\sharp\cong\operatorname{coker}b_L^\sharp.
$$
If $L$ is @{term:def:polarization/nondegenerate}, this is $A_{S(L)}^\sharp\cong A_L^\sharp$ under @thm:double-complex.
For $R=\bZ$ and $L$ @{term:def:form-axioms/symmetric} and @{term:def:polarization/nondegenerate}, it is an @{term:def:isomorphism-of-objects/isomorphism} $A_{S(L)}\cong A_L$ in $\mathbf{DiscBil}_{\bZ}^{\simeq}$ (@def:discbil). If $L$ is also @{term:def:even-lattice/even}, it gives $A_{S(L),q}\cong A_{L,q}$ in $\mathbf{DiscQuad}_{\bZ}^{\simeq}$ (@def:discquad).
:::

::: {.proof proves="prop:stabilization-discriminant"}

The @{term:def:pairing-adjoints/adjoint} (@def:polarization) of an @{term:def:orthogonal-sum} is the @{term:def:orthogonal-sum} of the @{term:def:pairing-adjoints/adjoints}, as in @prop:orthogonal-sum-unimodular, and the [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:metric-dual/duals} identifies $b_{S(L)}^{\sharp}$ with $b_L^{\sharp}\oplus h_R^{\sharp}$.
By @prop:hyperbolic-lattice, $h_R^{\sharp}$ is an @{term:def:isomorphism-of-objects/isomorphism}. @{term:def:kernel-cokernel/initial-cokernels} in $R\text{-}\mathbf{Mod}$ satisfy $\operatorname{coker}(f\oplus g)\cong\operatorname{coker}f\oplus\operatorname{coker}g$, so the asserted module @{term:def:isomorphism-of-objects/isomorphism} follows from $\operatorname{coker}h_R^{\sharp}=0$. For @{term:def:polarization/nondegenerate} $L$, @thm:double-complex identifies these @{term:def:kernel-cokernel/cokernels} with $A_{S(L)}^\sharp$ and $A_L^\sharp$.

For the discriminant forms assume $R=\bZ$ and $L$ @{term:def:form-axioms/symmetric} and @{term:def:polarization/nondegenerate}. Then $H(R)$ is unimodular by @prop:hyperbolic-lattice, so $H(R)^{\#}=H(R)$ inside $H(R)\tensor_RK$ by @def:metric-dual, and
$$
S(L)^{\#}=L^{\#}\oplus H(R),
\qquad
S(L)^{\#}/S(L)=L^{\#}/L .
$$
After its value-module inclusion into $K/R$, the discriminant pairing of @def:discriminant on an @{term:def:orthogonal-sum} restricts to the @{term:def:orthogonal-sum} of the pairings on the summands, because the mixed terms vanish, and it vanishes identically on the second summand, whose @{term:def:dualizable-object/dual} equals the summand itself.
The @{term:def:lattice-level/bilinear-denominator} is unchanged, so this is an isometry $A_{S(L)}\cong A_L$ in $\mathbf{DiscBil}_{\bZ}^{\simeq}$. When $L$ is @{term:def:even-lattice/even}, $H(\bZ)$ is @{term:def:even-bilinear-form/even} by @ex:hyperbolic-plane; its diagonal values are in $2\bZ$, so the @{term:def:lattice-level} and the quadratic form on the quotient are unchanged. This gives $A_{S(L),q}\cong A_{L,q}$ in $\mathbf{DiscQuad}_{\bZ}^{\simeq}$.
:::

::: {.theorem #thm:stabilization-not-unimodular title="The discriminant along the stabilization tower"}

Let $R$ be a Dedekind [domain]{.other-sense} and let $L$ be an $R$-lattice with $\operatorname{coker}b_L^\sharp\neq0$.
Then $\operatorname{coker}b_{S^{n}(L)}^\sharp\cong\operatorname{coker}b_L^\sharp$ for every $n\geq0$.
Consequently $S^{n}(L)$ is not unimodular, and $S^{n}(L)$ is not isometric to $H(P)$ for any @{term:def:finitely-generated-projective-module} $R$-module $P$ and any $n\geq0$.
:::

::: {.proof proves="thm:stabilization-not-unimodular"}

Iterating @prop:stabilization-discriminant identifies every $\operatorname{coker}b_{S^{n}(L)}^\sharp$ with the nonzero module $\operatorname{coker}b_L^\sharp$.
A @{term:def:unimodular/unimodular-lattice} has @{term:def:equivalence-of-categories/invertible} @{term:def:pairing-adjoints/adjoint} by @def:unimodular and @thm:double-complex, so $S^{n}(L)$ is not unimodular.
An isometry $f\colon L\to L'$ satisfies $b_L^\sharp=f^*b_{L'}^\sharp f$, where $f^*\colon (L')^*\to L^*$ is precomposition with $f$. Both $f$ and $f^*$ are @{term:def:isomorphism-of-objects/isomorphisms}, so they induce an @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:pairing-adjoints/adjoint} @{term:def:kernel-cokernel/cokernels}.
If $S^{n}(L)$ were isometric to $H(P)$ for a @{term:def:finitely-generated-projective-module} $P$, its @{term:def:pairing-adjoints/adjoint} @{term:def:kernel-cokernel/cokernel} would therefore vanish by @prop:hyperbolic-lattice, a contradiction.
:::

::: {.example #ex:stabilizing-rank-one title="Stabilizing a rank-one lattice"}

Let $R=\bZ$ and let $L=\bZ e$ with $b(e,e)=2$.
Then $b^{\sharp}\colon\bZ\to\bZ^{*}\cong\bZ$ is multiplication by $2$, so $A_L^\sharp\cong\bZ/2\bZ$, generated by the class of $e/2\in L^{\#}$, with
$$
\bar b_L\qty{\overline{e/2},\overline{e/2}}=\tfrac12+\bZ .
$$
The @{term:def:lattice/lattice} $L$ is @{term:def:even-lattice/even}, and $q_L(\overline{e/2})=\tfrac12+2\bZ$.
By @prop:stabilization-discriminant, $A_{S^{n}(L)}^\sharp\cong\bZ/2\bZ$ for every $n\geq0$.
:::

## Symmetric Witt classes {#sec-witt-classes}

Throughout this section, $W(R)$ denotes the classical @{term:def:form-axioms/symmetric} Witt ring. Both the forms being compared and the @{term:def:lagrangian/metabolic-forms} used in the [comparison]{.other-sense} are @{term:def:form-axioms/symmetric}; no passage from the broader bilinear category is implicit.

::: {.example #ex:rank-one-forms title="Rank-one forms"}

For $a\in R$ write $\langle a\rangle$ for the object $(R,b_a)$ of $\mathcal B_{R,R}$ with $b_a(x,y)=axy$.
Under the @{term:def:isomorphism-of-objects/isomorphism} $R^{*}\cong R$, $f\mapsto f(1)$, the @{term:def:pairing-adjoints/adjoint} map of @def:polarization is multiplication by $a$.
So $\langle a\rangle$ is @{term:def:polarization/nondegenerate} exactly when $a$ is not a zero divisor, and unimodular exactly when $a$ is a unit.
In particular $\langle1\rangle$ is unimodular over every @{term:def:operation-axioms/commutative} ring.
Over $R=\bZ/4\bZ$ the form $\langle2\rangle$ has $\ker b_2^{\sharp}=2\bZ/4\bZ$, so it is @{term:def:definiteness}.
:::

::: {.definition #def:witt-class title="Witt equivalence" defines="Witt class; Witt equivalence; sim|$\sim$; witt-classes|Witt classes"}

Let $R$ be a Dedekind [domain]{.other-sense}.
Two @{term:def:form-axioms/symmetric} unimodular $R$-lattices $X$ and $X'$ have the same @{term:def:witt-class}, written $X\sim X'$, if there are @{term:def:form-axioms/symmetric} @{term:def:lagrangian/metabolic} unimodular $R$-lattices $Y$ and $Y'$ with
$$
X\perp Y\;\cong\;X'\perp Y'
$$
[@MH73, Def. I.7.1].
:::

::: {.lemma #lem:witt-equivalence title="Witt equivalence is a congruence"}

Let $R$ be a Dedekind [domain]{.other-sense}.
@{term:def:witt-class/witt-equivalence} is an @{term:def:equivalence-relation} on isometry classes of @{term:def:form-axioms/symmetric} unimodular $R$-lattices, and it is a congruence: if $X\sim X'$ and $Z\sim Z'$ then $X\perp Z\sim X'\perp Z'$ and $X\otimes Z\sim X'\otimes Z'$ [@MH73, Lem. I.7.2].
:::

::: {.proof proves="lem:witt-equivalence"}

Reflexivity holds with $Y=Y'=0$, the zero @{term:def:lattice/lattice} being @{term:def:lagrangian/metabolic} with @{term:def:lagrangian/lagrangian} $0$ by @def:lagrangian, and symmetry is symmetry of the defining condition.
Transitivity, and compatibility with @{term:def:orthogonal-sum} and tensor product, are [@MH73, Lem. I.7.2].
:::

::: {.theorem #thm:witt-ring title="The Witt ring"}

The set $W(R)=W_{\mathrm{sym}}(R)$ of @{term:def:witt-class/witt-classes} of @{term:def:form-axioms/symmetric} unimodular $R$-lattices is a @{term:def:operation-axioms/commutative} ring with $1$, with @{term:def:orthogonal-sum} as addition and tensor product as multiplication [@MH73, Thm. I.7.3].
:::

::: {.proof proves="thm:witt-ring"}

The two operations are well defined on @{term:def:witt-class/witt-classes} by @lem:witt-equivalence, and the axioms are [@MH73, Thm. I.7.3].
The tensor product of @{term:def:unimodular/unimodular-lattices} is unimodular by the perfectness clause of @def:form-tensor.
The additive inverse of $[X]$ is $[X(-1)]$, by @prop:negation-is-metabolic.
:::

::: {.proposition #prop:metabolic-witt-trivial title="Metabolic lattices have Witt class zero"}

Let $X$ be a @{term:def:form-axioms/symmetric} @{term:def:lagrangian/metabolic} unimodular $R$-lattice.
Then $[X]=0$ in $W(R)$.
In particular $[H(P)]=0$ for every @{term:def:finitely-generated-projective-module} $R$-module $P$.
:::

::: {.proof proves="prop:metabolic-witt-trivial"}

The zero @{term:def:lattice/lattice} is @{term:def:lagrangian/metabolic}, with @{term:def:lagrangian/lagrangian} $0$.
Taking $Y=0$ and $Y'=X$ in @def:witt-class, both @{term:def:lagrangian/metabolic} by hypothesis, the isometry $X\perp0\cong0\perp X$ of the @{term:def:braided-symmetric/symmetric} monoidal coherence exhibits $X\sim0$, so the class of $X$ is zero in $W(R)$ of @thm:witt-ring.

The @{term:def:hyperbolic-form/hyperbolic-form} $H(P)$ of @def:hyperbolic-form is @{term:def:lagrangian/metabolic} by @prop:hyperbolic-metabolic, applied with the @{term:def:isomorphism-of-objects/isomorphism} $\operatorname{can}_P$ of @lem:double-dual-fg-projective.
:::

::: {.theorem #thm:witt-shift-by-summand title="Which summand shifts the Witt class"}

Let $M$ be a @{term:def:form-axioms/symmetric} unimodular $R$-lattice.
On @{term:def:form-axioms/symmetric} @{term:def:unimodular/unimodular-lattices}, $F_M$ of @def:hyperbolic-stabilization acts on @{term:def:witt-class/witt-classes} by
$$
\bqty{F_M(X)}=[X]+[M],
$$
so it induces translation by $[M]$ on $W(R)$.
This translation is the identity if and only if $[M]=0$.
For $M=H(R)$ it is the identity, so the @{term:def:witt-class} is constant along
$$
L\xrightarrow{\ \iota_L\ }S(L)\xrightarrow{\ \iota_{S(L)}\ }S^{2}(L)\too\cdots.
$$
:::

::: {.proof proves="thm:witt-shift-by-summand"}

The @{term:def:orthogonal-sum} of @{term:def:unimodular/unimodular-lattices} is unimodular by @prop:orthogonal-sum-unimodular, so $F_M$ carries @{term:def:unimodular/unimodular-lattices} to @{term:def:unimodular/unimodular-lattices} and induces a map on $W(R)$.
On classes it is translation by $[M]$, because $[F_M(X)]=[X\perp M]=[X]+[M]$ by the definition of addition in @thm:witt-ring.

In a @{term:def:group/group}, translation by an element is the identity exactly when the element is zero, so translation by $[M]$ is the identity if and only if $[M]=0$.
For $M=H(R)$ the class is zero by @prop:metabolic-witt-trivial, so $[S(L)]=[L]$ for every @{term:def:form-axioms/symmetric} unimodular $L$ and, iterating, $[S^{n}(L)]=[L]$; the class is therefore constant along the displayed tower.
:::

### Witt decomposition over a field

::: {.theorem #thm:witt-decomposition title="Witt decomposition"}

Every @{term:def:polarization/perfect} @{term:def:form-axioms} on a finite-dimensional vector space $V$ over a field $F$ decomposes as
$$
V\cong S\perp A
$$
with $S$ @{term:def:split-form/split} and $A$ anisotropic [@MH73, III §1.1], and $A$ is determined up to @{term:def:isomorphism-of-objects/isomorphism} by the @{term:def:witt-class} of $V$ [@MH73, III §1.7].
Here $\dim S=2\,i(V)$ and $\dim A=\dim V-2\,i(V)$.
:::

::: {.proof proves="thm:witt-decomposition"}

This is [@MH73, III §1.1 and §1.7].

Existence does not need $2$ to be a unit: if $v$ is @{term:def:orthogonal-complement/isotropic} and $b(v,w)=\lambda\neq0$, then $P=\langle v,w\rangle$ has Gram matrix with determinant $-\lambda^2$, nonzero in the field, so @thm:orthogonal-decomposition gives $V=P\perp P^\perp$, and the line $\langle v\rangle$ is a @{term:def:lagrangian/lagrangian} of $P$ because $b(v,\alpha v+\beta w)=\beta\lambda$ vanishes exactly on $\langle v\rangle$ — whatever $b(w,w)$ is.
So the induction produces $S\perp A$ with $A$ anisotropic over any field.

Since $A$ is anisotropic, $i(S\perp A)+i(S)\leq\dim S=2i(S)$ [@MH73, III Lem. 1.3 and the paragraph following its proof].
Every @{term:def:isotropic-subspace/totally-isotropic-subspace} of $S$ is also @{term:def:orthogonal-complement/totally-isotropic} in $S\perp A$, so the reverse inequality gives $i(V)=i(S)$.
The anisotropic representative of a @{term:def:witt-class} is unique up to @{term:def:isomorphism-of-objects/isomorphism} over every field, including @{term:def:characteristic-of-field/characteristic} $2$ [@MH73, III Thm. 1.7].
For $S=0$ and $A=H(F)$ (@def:hyperbolic-form), the standard @{term:def:orthogonal-complement/isotropic} line in $A$ has dimension $1=\tfrac12\dim A$, so $i(S\perp A)=1$ whereas $i(S)=0$.
:::

::: {.example #ex:witt-index-over-Q title="Witt index and signature"}

Over a real [closed]{.other-sense} field every positive element is a square, so by @thm:sylvester a @{term:def:polarization/perfect} @{term:def:form-axioms} of @{term:def:signature} $(p,q,0)$ is $p\langle1\rangle\perp q\langle-1\rangle$.
Each summand $\langle1\rangle\perp\langle-1\rangle$ is @{term:def:split-form/split} (see [@MH73, I §6.1]), so the @{term:def:witt-index} is $\min(p,q)$.

Over $\bQ$ the @{term:def:witt-index} can be strictly smaller.
The form $x^{2}+y^{2}-3z^{2}$ has @{term:def:signature} $(2,1,0)$, so $\min(p,q)=1$, and it is anisotropic over $\bQ$, so its @{term:def:witt-index} is $0$.
For a @{term:def:saturation/primitive} integral solution of $x^{2}+y^{2}=3z^{2}$, reduction modulo $3$ forces $3\mid x$ and $3\mid y$ because $-1$ is not a square modulo $3$; then $9\mid3z^{2}$ gives $3\mid z$, contradicting primitivity.
:::

::: {#not:signature-pair-and-integer .notation title="The signature as a pair and as an integer" defines="signature at the ordering; signature"}
For a @{term:def:polarization/nondegenerate} @{term:def:form-axioms} over an ordered field $F$, the @{term:def:signature} is the pair $(p,q)$ of @def:signature.
[@MH73, III §2.5] calls the integer $p-q$ the @{term:not:signature-pair-and-integer}. This integer depends only on the @{term:def:witt-class}. It is additive over @{term:def:orthogonal-sum/orthogonal-sums} and multiplicative over tensor products, and so defines a ring homomorphism $W(F)\to\bZ$ [@MH73, III Lem. 2.6].
:::

### Metabolic forms over rings

::: {.theorem #thm:metabolic-is-hyperbolic title="Metabolic forms when $2$ is a unit"}

Let $R$ be a ring over which every @{term:def:finitely-generated-projective-module} module is @{term:def:free-module/free} and in which $2$ is a unit.
Then every @{term:def:form-axioms/symmetric} @{term:def:lagrangian/metabolic} unimodular form over $R$ is isometric to an @{term:def:orthogonal-sum} of copies of $H(R)$ [@MH73, Lem. I.6.3].
Conversely such an @{term:def:orthogonal-sum} is @{term:def:lagrangian/metabolic} over any $R$, by @prop:hyperbolic-metabolic and the closure of @{term:def:lagrangian/metabolic-forms} under @{term:def:orthogonal-sum} (@prop:metabolic-closure) [@MH73, Lem. I.6.2].
:::

::: {.proof proves="thm:metabolic-is-hyperbolic"}

This is [@MH73, Lem. I.6.3].

Let $(M,b)$ be @{term:def:form-axioms/symmetric}, @{term:def:lagrangian/metabolic} and @{term:def:polarization/perfect}, with @{term:def:lagrangian/lagrangian} $N$ and complement $W$. The restriction map $M\to N^*$ is onto with @{term:def:kernel-cokernel} $N$, so $W\simeq N^*$. All three modules are @{term:def:free-module/free} by hypothesis, and $\rank N=\rank W=n$.
In an adapted @{term:def:based-module} the Gram matrix is
$$
G=\begin{pmatrix}0&A\\A^{T}&B\end{pmatrix},
$$
$B$ is @{term:def:form-axioms/symmetric}, and the cross-pairings give the transpose blocks $A,A^T$. Swapping the two block rows gives
$$
\det G=(-1)^n\det(A)^2.
$$
Perfectness makes $\det G$ a unit, so $\det(A)^2$, hence $\det(A)$, is a unit. Thus $A$ is @{term:def:equivalence-of-categories/invertible} over $R$; injectivity alone would not justify that conclusion.
Put $\psi\definedas-\tfrac12A^{-T}B$ and $P\definedas\begin{pmatrix}I&\psi\\0&I\end{pmatrix}$; then $A^{T}\psi=-\tfrac12B=\psi^{T}A$, so
$$
P^{T}GP=\begin{pmatrix}0&A\\A^{T}&\psi^{T}A+A^{T}\psi+B\end{pmatrix}=\begin{pmatrix}0&A\\A^{T}&0\end{pmatrix},
$$
and $\operatorname{diag}(A^{-T},I)$ conjugates this to $\begin{pmatrix}0&I\\I&0\end{pmatrix}$, the Gram matrix of $H(R)^{\perp n}$ by @ex:hyperbolic-plane.
:::

::: {.example #ex:metabolic-over-z title="A metabolic lattice over $\mathbb Z$"}

Let $X=\langle1\rangle\perp\langle-1\rangle=\bZ e_1\oplus\bZ e_2$, so that
$$
b(e_1,e_1)=1,\qquad b(e_2,e_2)=-1,\qquad b(e_1,e_2)=0 .
$$
The submodule $N=\bZ(e_1+e_2)$ is a direct summand, and $b(ae_1+be_2,e_1+e_2)=a-b$, so $N^{\perp}=N$ and $X$ is @{term:def:lagrangian/metabolic}.
Both $X$ and $H(\bZ)$ are unimodular of @{term:def:signature} $(1,1)$.
Since $b(e_1,e_1)=1$, the @{term:def:lattice/lattice} $X$ is @{term:def:odd-lattice/odd}, while $H(\bZ)$ is @{term:def:even-lattice/even}, so $X$ and $H(\bZ)$ are not isometric.
In $\bZ$ the element $2$ is not a unit, and the hypothesis of @thm:metabolic-is-hyperbolic fails.
:::

## The full bilinear metabolic group {#sec-bilinear-witt-group}

::: {.definition #def:bilinear-witt-group title="Bilinear metabolic equivalence" defines="$W_{\mathrm{bil}}(R)$"}

For a Dedekind [domain]{.other-sense} $R$, let @{term:def:bilinear-witt-group} be isometry classes of @{term:def:polarization/perfect} bilinear forms on finite @{term:def:projective-module/projective} $R$-modules, modulo the relation
$$
X\perp M\cong X'\perp M'
$$
for @{term:def:polarization/perfect} @{term:def:lagrangian/metabolic} bilinear forms $M,M'$. Neither the forms nor the @{term:def:lagrangian/metabolic} summands are required to be @{term:def:form-axioms/symmetric}. @{term:def:orthogonal-sum/initial-orthogonal-sum} makes this an abelian @{term:def:group/group}: transitivity follows by adjoining the two @{term:def:lagrangian/metabolic} witnesses, closure under sum is @prop:metabolic-closure, and $[X(-1)]$ is the inverse of $[X]$ by @prop:negation-is-metabolic. The same tensor-product closure makes this a @{term:def:operation-axioms/commutative} ring, but it is not the classical @{term:def:form-axioms/symmetric} Witt ring. Inclusion of @{term:def:form-axioms/symmetric-forms} gives a natural homomorphism $W(R)\to W_{\mathrm{bil}}(R)$.
:::

::: {.proposition #prop:bilinear-witt-asymmetry-quotient title="An infinite quotient distinguishing bilinear and symmetric Witt theory"}

There is a surjective homomorphism
$$
W_{\mathrm{bil}}(\ZZ)\longrightarrow\bigoplus_{n\ge3}\ZZ/2
$$
which vanishes on the @{term:def:codomain-of-a-map/image} of $W(\ZZ)$. Consequently $W_{\mathrm{bil}}(\ZZ)$ is not @{term:def:module-subcategories} and the @{term:def:form-axioms/symmetric} inclusion is not surjective.

The proof uses the asymmetry and reciprocal primary decomposition, as in [@CW01, §1].

:::

::: {.proof proves="prop:bilinear-witt-asymmetry-quotient"}

For a unimodular integral Gram matrix $G$, define its rational asymmetry
$$
T_G=G^{-1}G^{\mathsf T}.
$$
Congruence changes $T_G$ by similarity, and @{term:def:orthogonal-sum} changes it by direct sum. For a monic [irreducible]{.other-sense} self-reciprocal polynomial $p\in\QQ[t]$ with nonzero constant term, let $\nu_p(G)\in\ZZ/2$ be its multiplicity in $\det(tI-T_G)$ modulo two. These invariants are additive and invariant under isometries.

They vanish on every @{term:def:lagrangian/metabolic} @{term:def:polarization/perfect} bilinear form. Rationalize and choose a @{term:def:based-module} adapted to a @{term:def:lagrangian/lagrangian}. The map to its @{term:def:dualizable-object/dual} is onto with @{term:def:kernel-cokernel} the @{term:def:lagrangian/lagrangian}, so the latter has half the dimension. The Gram matrix and asymmetry have the block forms
$$
G=\begin{pmatrix}0&A\\ C&D\end{pmatrix},
\qquad
T_G=\begin{pmatrix}C^{-1}A^{\mathsf T}&*\\0&A^{-1}C^{\mathsf T}\end{pmatrix},
$$
where $A,C$ are @{term:def:equivalence-of-categories/invertible}. The second diagonal block is similar to the inverse transpose of the first. Their [characteristic]{.other-sense} polynomials therefore have reciprocal [irreducible]{.other-sense} factors with matching multiplicities; a self-reciprocal factor occurs with [even]{.other-sense} total multiplicity. Thus $\nu_p$ is invariant under the actual [stable]{.other-sense} @{term:def:lagrangian/metabolic} relation of @def:bilinear-witt-group, without a cancellation assumption.

For $n\ge3$, take
$$
G_n=\begin{pmatrix}1&n\\0&1\end{pmatrix}.
$$
It is integrally unimodular, and
$$
T_{G_n}=\begin{pmatrix}1-n^2&-n\\ n&1\end{pmatrix},
\qquad
p_n(t)=\det(tI-T_{G_n})=t^2+(n^2-2)t+1.
$$
The discriminant $n^2(n^2-4)$ is not a rational square, since $(n-1)^2<n^2-4<n^2$. Hence the $p_n$ are distinct monic [irreducible]{.other-sense} self-reciprocal polynomials. The homomorphism $[G]\mapsto(\nu_{p_n}(G))_{n\ge3}$ has finite support for each finite-rank form, and $[G_n]$ maps to the $n$th standard @{term:def:based-module} vector. This proves surjectivity. For a @{term:def:form-axioms} $G$, $T_G=I$, so every displayed invariant vanishes.
:::

::: {.example #ex:bilinear-metabolic-signature-obstruction title="A metabolic nonsymmetric form has no signature class"}

The unimodular bilinear form
$$
J=\begin{pmatrix}0&1\\-1&1\end{pmatrix}
$$
on $\ZZ^2$ is @{term:def:lagrangian/metabolic}: $N=\ZZ e_1$ is a direct summand, and $b((x,y),e_1)=-y$ gives $N^\perp=N$. Its class in $W_{\mathrm{bil}}(\ZZ)$ is zero. But its symmetrization $(J+J^{\mathsf T})/2=\operatorname{diag}(0,1)$ has @{term:not:signature-pair-and-integer/signature} difference one, [even]{.other-sense} if a @{term:def:polarization/radical} is allowed. @{term:def:signature/initial-signature} after symmetrization therefore does not descend to this @{term:def:lagrangian/metabolic} quotient.

The same form is @{term:def:lagrangian/metabolic} over $\QQ$, where $2$ is a unit, but is not isometric to a @{term:def:form-axioms/symmetric} @{term:def:hyperbolic-form/hyperbolic-form}: symmetry is preserved by congruence. Thus the symmetry hypothesis in @thm:metabolic-is-hyperbolic is necessary.
:::
