# (Almost) complex schemes {#sec-calculus-complex-schemes}

## The complexification {#sec-calculus-complex-setting}

::: {.convention #conv:calculus-complex-setting title="The complexification $X_{\mathbb C}$" defines="$X_{\mathbb C}$; o-x-c|$\mathcal O_{X_{\mathbb C}}$; complexification-of-a-scheme-over-r|complexification of a scheme over $\mathbb R$"}
- $c\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb R$ is the étale double cover induced by the inclusion $\mathbb R\hookrightarrow\mathbb C\cong\mathbb R[x]/(x^2+1)$ of $\mathbb R$-algebras,
- $(X,\mathcal O_X)$ is a @{term:def:scheme-as-lrs/scheme} over $\operatorname{Spec}(\mathbb R)$ where $\mathcal O_X:=C^\infty_X:=C^\infty(X,\mathbb R)$ is the sheaf of smooth real-valued functions on $X$ (@conv:calculus-manifold-as-scheme),
- @{term:conv:calculus-complex-setting} is the @{term:conv:calculus-complex-setting/complexification-of-a-scheme-over-r} given by $X_{\mathbb C}:=X\times_{\operatorname{Spec}\mathbb R}\operatorname{Spec}\mathbb C$,
- $\pi\colon X_{\mathbb C}\to X$ the natural projection,
- $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ the automorphism induced by complex conjugation $\tau\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb C$ where $i\mapsto-i$,
- $\mathcal O_{X_{\mathbb C}}:=\pi^*\mathcal O_X\cong C^\infty(X,\mathbb C)$ is the sheaf of smooth $\mathbb C$-valued functions on $X$,
- $E$ is an $\mathcal O_X$-module, and $s\in E$ denotes a smooth (real) section of $E$.
:::

::: {.proposition #prop:calculus-complexification-space title="The complexification has the same underlying space"}
Let $(X,\mathcal O_X)=(X,C^\infty(X,\mathbb R))$ be as in @conv:calculus-complex-setting. The @{term:def:base-scheme/fiber-product} $X_{\mathbb C}$ of locally ringed spaces is $(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$. The projection $\pi$ is the identity on the underlying space and $f\mapsto f\otimes1$ on functions. The automorphism $\tau$ is the identity on the underlying space and $f\otimes z\mapsto f\otimes\bar z$ on functions; we write $\bar f:=\tau^\#(f)$. Thus an $\mathcal O_{X_{\mathbb C}}$-module is a sheaf on $X$, and $\pi^*E=E\otimes_{\mathbb R}\mathbb C$ for an $\mathcal O_X$-module $E$.
:::

::: {.proof proves="prop:calculus-complexification-space"}
A section $f+ig$ of $\mathcal O_X\otimes_{\mathbb R}\mathbb C$ near $x$ with $(f(x),g(x))\neq(0,0)$ has the inverse $(f-ig)(f^2+g^2)^{-1}$. Hence each @{term:def:stalk/stalk} $\mathcal O_{X,x}\otimes_{\mathbb R}\mathbb C$ is a local ring with [maximal]{.other-sense} ideal $\mathfrak m_x\otimes_{\mathbb R}\mathbb C$, and $(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$ is a locally ringed space over $\operatorname{Spec}\mathbb C$.

Let $T$ be a locally ringed space. A @{term:def:cells/morphism} $T\to\operatorname{Spec}\mathbb C$ over $\operatorname{Spec}\mathbb R$ is a homomorphism of $\mathbb R$-algebras $\mathbb C\to\mathcal O_T(T)$ [@stacks-01I1]. Together with a @{term:def:cells/morphism} $(q,q^\#)\colon T\to X$ it gives a homomorphism $q^{-1}(\mathcal O_X\otimes_{\mathbb R}\mathbb C)\to\mathcal O_T$. On the @{term:def:stalk/stalk} at $t$, the preimage of $\mathfrak m_t$ contains $\mathfrak m_{q(t)}\otimes_{\mathbb R}\mathbb C$, which is [maximal]{.other-sense}, so the homomorphism is local. Conversely, a @{term:def:cells/morphism} $T\to(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$ gives such a pair by composition. This is the universal property of the @{term:def:base-scheme/fiber-product}. $\square$
:::

## Complex structures {#sec-calculus-complex-structures}

::: {.definition #def:calculus-module-complex-structure title="Almost complex structures" defines="complex structure on an $\mathcal O_X$-module; complex-o-x-module|complex $\mathcal O_X$-module; e-j|$E_J$; almost complex scheme; almost complex structure; complex-structure-on-e|complex structure on $E$; almost-complex-scheme-x-c|almost complex scheme $X_{\mathbb C}$; almost complex schemes"}
Let $(X,\mathcal O_X)$ be a @{term:def:scheme-as-lrs/scheme} over $\operatorname{Spec}\mathbb R$ and let $E$ be an $\mathcal O_X$-module. A @{term:def:calculus-module-complex-structure/complex-structure-on-e} is an endomorphism
$$
J_E\in\operatorname{End}_{\mathcal O_X}(E),\qquad J_E^2=-\operatorname{id}_E.
$$
It defines an $(\mathcal O_X\otimes_{\mathbb R}\mathbb C)$-module on $X$ by
$$
(u+iv).s:=u.s+v.J_E(s)\qquad\forall s\in E,\ \forall u,v\in\mathcal O_X.
$$
Indeed, $\mathcal O_X$-linearity of $J_E$ and $J_E^2=-1$ give
$$
(u+vJ_E)(a+bJ_E)=(ua-vb)+(ub+va)J_E,
$$
so the action respects multiplication and its unit acts as $\operatorname{id}_E$. We call the pair $(E,J_E)$ a @{term:def:calculus-module-complex-structure/complex-o-x-module} and denote the resulting module by $E_J$. Its underlying sheaf of abelian @{term:def:group/groups} is $E$. In the setting of @conv:calculus-complex-setting, $\mathcal O_X\otimes_{\mathbb R}\mathbb C=\mathcal O_{X_{\mathbb C}}$ on the same underlying space, so $E_J$ is an $\mathcal O_{X_{\mathbb C}}$-module.

An @{term:def:calculus-module-complex-structure/almost-complex-scheme-x-c} is a @{term:def:scheme-as-lrs/scheme} $(X,\mathcal O_X)$ with a complex structure $J$ on its tangent sheaf $\mathcal T_X$ over $(X,\mathcal O_X)$, and we write this as a pair $(X,J)$. We call $J$ an @{term:def:calculus-module-complex-structure/almost-complex-structure} on $X$.
For a smooth real manifold with $\mathcal O_X=C^\infty_X$, this specializes to an @{term:def:calculus-module-complex-structure/almost-complex-structure} on the tangent bundle [@Hel01, Ch. VIII, §1].
:::

For a complex module $(E,J)$ as in @def:calculus-module-complex-structure, we write $s\in E_J$ for a smooth complex section. More generally, $s\in E$ denotes a smooth complex section of an $\mathcal O_{X_{\mathbb C}}$-module $E$. For a holomorphic module, $s\in E^h$ denotes a section of the sheaf of @{term:def:calculus-holomorphic-module/holomorphic-sections}.

::: {.definition #def:calculus-real-structure title="Real structures on schemes and on smooth modules" defines="real structure on a $\mathbb C$-scheme; real-structure-on-an-o-x-c-module|real structure on an $\mathcal O_{X_{\mathbb C}}$-module; re-e|$\operatorname{Re}(E)$; e-c|$E_{\mathbb C}$; real structure; real structures"}
Let $\sigma\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb C$ be induced by complex conjugation. Given a $\mathbb C$-scheme $f\colon V\to\operatorname{Spec}\mathbb C$, a @{term:def:calculus-real-structure/real-structure} on $V$ is an involutive @{term:def:isomorphism-of-objects/isomorphism} $\tau\colon V\to V$ of $\mathbb R$-schemes such that $f\circ\tau=\sigma\circ f$. This is a descent datum for $\mathbb C/\mathbb R$.

In the smooth coefficient-sheaf setting of @conv:calculus-complex-setting, $X_{\mathbb C}$ has the same underlying space as $X$ and conjugation $\tau_X$ acts on the coefficients. A @{term:def:calculus-real-structure/real-structure} on an $\mathcal O_{X_{\mathbb C}}$-module $E$ in this setting is an additive @{term:def:endomorphism-monoid/involution} $\tau\colon E\to E$ of sheaves on $X$ such that $\tau(f.s)=\bar f.\tau(s)$ for all local sections $f$ and $s$. We define
$$
\operatorname{Re}(E):=E^{\tau=1}=\{s\in E\mid\tau(s)=s\}
$$
as the eigensheaf of $E$ where $\tau$ acts by the identity. This is an $\mathcal O_X$-module. There is an @{term:def:isomorphism-of-objects/isomorphism} $E\cong\mathbb C\otimes_{\mathbb R}\operatorname{Re}(E)\cong\operatorname{Re}(E)\oplus i\operatorname{Re}(E)$. Explicitly, one has an @{term:def:isomorphism-of-objects/isomorphism} of $\mathcal O_{X_{\mathbb C}}$-modules

\begin{align*}
\operatorname{Re}(E)\otimes_{\mathbb R}\mathbb C&\xrightarrow{\ \sim\ }E\\
s\otimes\lambda&\mapsto\lambda.s,
\end{align*}

with inverse $s\mapsto\tfrac12(s+\tau(s))\otimes1+\tfrac1{2i}(s-\tau(s))\otimes i$.

If $E$ is an $\mathcal O_X$-module, then $E_{\mathbb C}:=E\otimes_{\mathcal O_X}\mathcal O_{X_{\mathbb C}}$ has a [canonical]{.other-sense} @{term:def:calculus-real-structure/real-structure} given by $\tau(s\otimes\lambda):=s\otimes\bar\lambda$. For an algebraic real @{term:def:scheme-as-lrs/scheme} $X$, the @{term:def:base-scheme/base-change} $X_{\mathbb C}:=X\times_{\operatorname{Spec}\mathbb R}\operatorname{Spec}\mathbb C$ has a natural @{term:def:calculus-real-structure/real-structure} given by $\tau_X:=\operatorname{id}_X\times\sigma$.
:::

::: {.remark #rmk:calculus-real-structures title="Real structures and descent"}
In the notation of @def:calculus-real-structure, for an algebraic $\mathbb C$-scheme $V$ with @{term:def:calculus-real-structure/real-structure} $\tau$, the descent datum is effective in @{term:def:scheme-as-lrs/schemes} if and only if $V$ has a cover by $\tau$-invariant affine open subschemes. Indeed, if $V\cong Y_{\mathbb C}$ compatibly with the descent datum, the @{term:def:codomain-of-a-map/inverse-images} of affine opens of $Y$ give such a cover. Conversely, each invariant affine open $\operatorname{Spec}A$ descends to $\operatorname{Spec}(A^\tau)$ by affine faithfully @{term:def:flat-morphism/flat} descent [@stacks-0245], and the descended opens glue by [@stacks-0AP4]. Here $A^\tau\otimes_{\mathbb R}\mathbb C\cong A$ by the fixed-section decomposition above applied to the conjugate-linear ring @{term:def:endomorphism-monoid/involution}. In particular, quasi-projective $\mathbb C$-schemes with @{term:def:calculus-real-structure/real-structures} descend to @{term:def:scheme-as-lrs/schemes} (see [@stacks-0CCJ]).

In general, the quotient of $V$ as an fppf sheaf over $\mathbb R$ by the descent relation has complex @{term:def:base-scheme/base-change} $V$, since $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\times\mathbb C$ [splits]{.other-sense} the descent cover. Thus the quotient is a real algebraic space [@stacks-04SK], but it need not be a @{term:def:scheme-as-lrs/scheme}. For example, let $V$ be the affine line over $\mathbb C$ with doubled origin, glued along the two punctured affine lines. Exchange the two copies and conjugate coefficients. This is a @{term:def:calculus-real-structure/real-structure}, but its descended algebraic space is not a @{term:def:scheme-as-lrs/scheme} (see [@stacks-03FN]). Indeed, any invariant open containing one origin contains both; an open containing both is not separated over $\mathbb C$, as the two inclusions of $\operatorname{Spec}\mathbb C[t]_{(t)}$ agree on the generic point and differ at the @{term:def:closed-subset/closed} point. Such an open cannot be affine. The invariant affine cover criterion therefore fails.

In contrast, for $X_{\mathbb C}$ in @conv:calculus-complex-setting, the real locally ringed space recovered by coefficient invariants is $(X,\mathcal O_{X_{\mathbb C}}^{\tau_X})=(X,\mathcal O_X)$ (@prop:calculus-complexification-space).

For an algebraic $\mathbb R$-scheme $Y$, let $p\colon Y_{\mathbb C}\to Y$ be the projection and $\tau_Y=\operatorname{id}_Y\times\sigma$. Galois descent gives an @{term:def:equivalence-of-objects} between quasi-coherent $\mathcal O_Y$-modules and quasi-coherent $\mathcal O_{Y_{\mathbb C}}$-modules $E$ with a @{term:def:calculus-real-structure/real-structure}, namely an @{term:def:isomorphism-of-objects/isomorphism} $\eta\colon E\to\tau_Y^*E$ satisfying $(\tau_Y^*\eta)\circ\eta=\operatorname{id}_E$ under the [canonical]{.other-sense} identification $(\tau_Y^*)^2E\cong E$ [@stacks-0CDR]. The corresponding semilinear operation sends sections over $U$ to sections over $\tau_Y^{-1}(U)$, with scalars transported by $\tau_Y^\#$. The descended module is the invariant subsheaf of $p_*E$; its inverse construction is [pullback]{.other-sense} along $p$. In particular the fixed-section decomposition is a same-open formula on invariant opens, not an identification of the Zariski spaces of $Y$ and $Y_{\mathbb C}$.

In the smooth setting of @conv:calculus-complex-setting the same cocycle condition on an arbitrary $\mathcal O_{X_{\mathbb C}}$-module identifies with the additive semilinear @{term:def:endomorphism-monoid/involution} on the common underlying space: $\tau_X^*E$ is identified with the sections of $E$ with scalar action $f.s:=\bar f.s$. The fixed-section decomposition gives the @{term:def:equivalence-of-objects} with $\mathcal O_X$-modules, by $E\mapsto\operatorname{Re}(E)$ and complexification as inverse. Indeed, the displayed decomposition and its inverse commute with restriction; for a real module the invariants of its complexification identify with the original module.

For an algebraic real @{term:def:scheme-as-lrs/scheme} $Y$, one has the natural bijection $Y(\mathbb R)\cong Y_{\mathbb C}(\mathbb C)^{\tau_Y}$, where the action on complex points is $x\mapsto\tau_Y\circ x\circ\sigma$. A real @{term:def:cells/morphism} from $\operatorname{Spec}\mathbb R$ @{term:def:base-scheme/base-changes} to a complex point satisfying the descent condition, and conversely @{term:def:cells/morphisms} descend uniquely by faithfully @{term:def:flat-morphism/flat} descent. The fixed locus of complex points is not the descended @{term:def:scheme-as-lrs/scheme}.
:::

::: {.construction #cons:calculus-realification title="The real module underlying a complex module" defines="e-r|$E_{\mathbb R}$"}
In the smooth setting of @conv:calculus-complex-setting, given an $\mathcal O_{X_{\mathbb C}}$-module $E$, set $F:=E\oplus\tau_X^*E$ and let $\eta\colon F\to\tau_X^*F$ be the @{term:def:isomorphism-of-objects/isomorphism}
$$
E\oplus\tau_X^*E\to\tau_X^*E\oplus\tau_X^*(\tau_X^*E)\cong\tau_X^*E\oplus E
$$
that swaps the two factors. This satisfies $(\tau_X^*\eta)\circ\eta=\operatorname{id}_F$, so we let @{term:cons:calculus-realification} be the corresponding $\mathcal O_X$-module, the sheaf of fixed sections of $F$ under the exchange (@def:calculus-real-structure). The same exchange descent datum gives a quasi-coherent module on an algebraic real @{term:def:scheme-as-lrs/scheme} $Y$ when $E$ is quasi-coherent on $Y_{\mathbb C}$.
:::

## The splitting into types {#sec-calculus-types}

::: {.notation #not:calculus-eigensheaves title="The two eigensheaves of a complex structure" defines="$E^{1,0}$; e-0-1|$E^{0,1}$"}
Let $(E,J)$ be a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure). Letting $\pi\colon X_{\mathbb C}\to X$, we have a complexified $\mathcal O_{X_{\mathbb C}}$-module $\pi^*E$ where $J$ extends to $\pi^*J\in\operatorname{End}_{\mathcal O_{X_{\mathbb C}}}(\pi^*E)$, whose two eigensheaves @{term:not:calculus-eigensheaves} and @{term:not:calculus-eigensheaves/e-0-1} give the decomposition $\pi^*E=E^{1,0}\oplus E^{0,1}$. Explicitly,
$$
E^{1,0}=\{s\in\pi^*E\mid\pi^*J(s)=i.s\},\qquad E^{0,1}=\{s\in\pi^*E\mid\pi^*J(s)=-i.s\}.
$$
:::

::: {.remark #rmk:calculus-eigensheaves title="The splitting of $\pi^*E$"}
The two projections in @not:calculus-eigensheaves decompose any section $s\in\pi^*E$ as $s=s^{1,0}+s^{0,1}$, with $s^{1,0}=\tfrac12(s-i.\pi^*J(s))$ and $s^{0,1}=\tfrac12(s+i.\pi^*J(s))$.

There are then @{term:def:isomorphism-of-objects/isomorphisms} of $\mathcal O_{X_{\mathbb C}}$-modules

\begin{align*}
\eta\colon(E,J)&\to(E^{1,0},i)\\
s&\mapsto\tfrac12(s-i.J(s))
\end{align*}

and

\begin{align*}
\bar\eta\colon(E,-J)&\to(E^{0,1},i)\\
s&\mapsto\tfrac12(s+i.J(s)).
\end{align*}

The second map is complex-linear because $\bar\eta(-J(s))=i.\bar\eta(s)$; both @{term:def:codomain-of-a-map/target} eigensheaves have the scalar multiplication induced from $\mathcal O_{X_{\mathbb C}}$ [@Huy05, Lemma 1.2.5 and the following paragraph].

Moreover, $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ induces an $\mathcal O_X$-linear endomorphism $\tau^*\colon\pi^*E\to\pi^*E$, "conjugation", which restricts to an $\mathcal O_X$-linear @{term:def:isomorphism-of-objects/isomorphism} $\tau^*\colon E^{1,0}\to E^{0,1}$.
:::

::: {.definition #def:calculus-types title="Differential forms by type" defines="$J_{\mathbb C}$; t-p-q-x-c|$\mathcal T^{p,q}_{X_{\mathbb C}}$; omega-p-q-x-c|$\Omega^{p,q}_{X_{\mathbb C}}$; partial|$\partial$; bar-partial|$\bar\partial$; o-h-x-c|$\mathcal O^h_{X_{\mathbb C}}$; holomorphic function on an almost complex scheme; almost complex manifold; holomorphic-functions-on-x|holomorphic functions on $X$"}
An @{term:def:calculus-module-complex-structure/almost-complex-structure} $J$ on $X$ (@def:calculus-module-complex-structure) induces a complexified endomorphism $J_{\mathbb C}\in\operatorname{End}_{\mathcal O_{X_{\mathbb C}}}(\mathcal T_{X_{\mathbb C}})$ by defining $J_{\mathbb C}(s\otimes z):=J(s)\otimes z$. Since $J_{\mathbb C}^2=-1$, it induces eigensheaf decompositions (@rmk:calculus-eigensheaves) on the complexifications of the tangent and cotangent sheaves:
$$
\mathcal T_{X_{\mathbb C}}:=\pi^*\mathcal T_X\cong\mathcal T^{1,0}_{X_{\mathbb C}}\oplus\mathcal T^{0,1}_{X_{\mathbb C}},\qquad
\Omega_{X_{\mathbb C}}:=\pi^*\Omega_X\cong\Omega^{1,0}_{X_{\mathbb C}}\oplus\Omega^{0,1}_{X_{\mathbb C}}.
$$
On the cotangent sheaf the endomorphism is $\alpha\mapsto\alpha\circ J_{\mathbb C}$, so $\Omega^{1,0}_{X_{\mathbb C}}$ is the annihilator of $\mathcal T^{0,1}_{X_{\mathbb C}}$. In the setting of @conv:calculus-complex-setting, $\mathcal T^{1,0}_{X_{\mathbb C}}$ and $\Omega^{1,0}_{X_{\mathbb C}}$ are the sheaves of smooth sections of the tangent and cotangent bundles of type $(1,0)$ [@Huy05, Definitions 2.6.5 and 2.6.7]. Moreover, $\mathcal T_{X_{\mathbb C}}$ inherits a conjugation defined by $\overline{s\otimes z}:=s\otimes\bar z$, yielding equalities
$$
\mathcal T^{1,0}_{X_{\mathbb C}}=\overline{\mathcal T^{0,1}_{X_{\mathbb C}}},\qquad
\Omega^{1,0}_{X_{\mathbb C}}=\overline{\Omega^{0,1}_{X_{\mathbb C}}}.
$$
More generally, we obtain decompositions on the exterior powers of these modules:

\begin{align*}
\textstyle\bigwedge^n\mathcal T_{X_{\mathbb C}}&=\bigoplus_{p+q=n}\mathcal T^{p,q}_{X_{\mathbb C}},&\mathcal T^{p,q}_{X_{\mathbb C}}&:=\textstyle\bigwedge^p\mathcal T^{1,0}_{X_{\mathbb C}}\otimes\bigwedge^q\mathcal T^{0,1}_{X_{\mathbb C}},\\
\textstyle\bigwedge^n\Omega_{X_{\mathbb C}}&=\bigoplus_{p+q=n}\Omega^{p,q}_{X_{\mathbb C}},&\Omega^{p,q}_{X_{\mathbb C}}&:=\textstyle\bigwedge^p\Omega^{1,0}_{X_{\mathbb C}}\otimes\bigwedge^q\Omega^{0,1}_{X_{\mathbb C}}.
\end{align*}

Correspondingly, if we denote the complexification of $d\colon\mathcal O_X\to\Omega^1_X$ as $d_{\mathbb C}\colon\mathcal O_{X_{\mathbb C}}\to\Omega^1_{X_{\mathbb C}}$, then $J_{\mathbb C}$ induces a decomposition $d_{\mathbb C}=\partial\oplus\bar\partial$ where
$$
\partial\colon\mathcal O_{X_{\mathbb C}}\to\Omega^{1,0}_{X_{\mathbb C}},\qquad\bar\partial\colon\mathcal O_{X_{\mathbb C}}\to\Omega^{0,1}_{X_{\mathbb C}}.
$$
On $\Omega^{p,q}_{X_{\mathbb C}}$, the complexified @{term:def:calculus-de-rham/exterior-derivative}
$$
d\colon\Omega^{p,q}_{X_{\mathbb C}}\to\textstyle\bigwedge^{p+q+1}\Omega_{X_{\mathbb C}}
$$
has projections to $\Omega^{p+1,q}_{X_{\mathbb C}}$ and $\Omega^{p,q+1}_{X_{\mathbb C}}$, which we call $\partial$ and $\bar\partial$ respectively [@Huy05, Definition 2.6.9].

We define a subsheaf $\mathcal O^h_{X_{\mathbb C}}:=\ker(\bar\partial)$, the sheaf of @{term:def:calculus-types/holomorphic-functions-on-x}. In the smooth setting of @conv:calculus-complex-setting the pair $(X,J)$ is called an @{term:def:calculus-types/almost-complex-manifold}.
:::

::: {.remark #rmk:calculus-types title="Types of the exterior derivative and of a connection"}
In @def:calculus-types the projections $\partial$ and $\bar\partial$ give the components of $d$ of bidegrees $(1,0)$ and $(0,1)$. When $J$ is @{term:def:calculus-integrable/integrable}, $d$ has no other component (@prop:calculus-integrable-criteria).

For a complex $\mathcal O_X$-module $(E,J_E)$, the splitting into types induces the @{term:def:codomain-of-a-map/target} decomposition $\nabla=\nabla^{1,0}+\nabla^{0,1}$ of any real @{term:def:calculus-connection}. Its two components are complex-linear @{term:def:calculus-connection} operators when $\nabla$ [preserves]{.other-sense} $J_E$ (@rmk:calculus-compatible-holomorphic); the decomposition does not imply this preservation.
:::

## Integrability {#sec-calculus-integrability}

::: {.definition #def:calculus-integrable title="Integrable almost complex structures and complex schemes" defines="integrable almost complex structure; integrable|integrable; complex scheme; complex schemes"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme}. We say $J$ is @{term:def:calculus-integrable/integrable} if the @{term:def:calculus-bracket/bracket} of local sections of $\mathcal T^{0,1}_{X_{\mathbb C}}$ is again of type $(0,1)$ [@Huy05, Proposition 2.6.17]. In the smooth setting of @conv:calculus-complex-setting these are smooth sections. Equivalently,
$$
[\mathcal T^{1,0}_{X_{\mathbb C}},\mathcal T^{1,0}_{X_{\mathbb C}}]_{\mathcal T_{X_{\mathbb C}}}\subseteq\mathcal T^{1,0}_{X_{\mathbb C}}.
$$
The @{term:def:calculus-bracket/bracket} on $\mathcal T_{X_{\mathbb C}}=\mathcal T_X\otimes_{\mathbb R}\mathbb C$ is the $\mathbb C$-bilinear extension. It @{term:def:commutative-diagram/commutes} with conjugation, and conjugation exchanges $\mathcal T^{1,0}_{X_{\mathbb C}}$ and $\mathcal T^{0,1}_{X_{\mathbb C}}$, so the two conditions are the same.

We say that $(X,J)$ is a @{term:def:calculus-integrable/complex-scheme} if $J$ is @{term:def:calculus-integrable/integrable}, and write it as a pair $(X_{\mathbb C},\mathcal O^h_{X_{\mathbb C}})$.
:::

::: {.proposition #prop:calculus-holomorphic-functions-local title="The holomorphic functions form a locally ringed space"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme} with $X$ as in @conv:calculus-complex-setting. The pair $(X_{\mathbb C},\mathcal O^h_{X_{\mathbb C}})$ (@def:calculus-types), the underlying space of $X_{\mathbb C}$ with the sheaf $\mathcal O^h_{X_{\mathbb C}}$, is a locally ringed space over $\operatorname{Spec}\mathbb C$. If $J$ is @{term:def:calculus-integrable/integrable}, it is locally isomorphic to an open subset of $\mathbb C^n$ with its sheaf of holomorphic functions.
:::

::: {.proof proves="prop:calculus-holomorphic-functions-local"}
The map $\bar\partial$ is a $\mathbb C$-linear @{term:def:calculus-derivation}, so its @{term:def:kernel-cokernel} is a sheaf of $\mathbb C$-algebras. Let $f$ be a germ of $\mathcal O^h_{X_{\mathbb C}}$ at $x$ with $f(x)\neq0$. Then $f$ has an inverse in $\mathcal O_{X_{\mathbb C},x}$ (@prop:calculus-complexification-space), and $\bar\partial(f^{-1})=-f^{-2}\bar\partial(f)=0$. Hence the germs that vanish at $x$ form the unique [maximal]{.other-sense} ideal of the @{term:def:stalk/stalk}. If $J$ is @{term:def:calculus-integrable/integrable}, the Newlander–Nirenberg theorem gives complex coordinate charts inducing $J$ [@Huy05, Theorem 2.6.19]. On each chart, $\ker\bar\partial$ is the sheaf of holomorphic functions [@Huy05, Proposition 2.6.11 with $p=0$]. $\square$
:::

::: {.proposition #prop:calculus-integrable-criteria title="Integrability and the exterior derivative"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme} with $X$ as in @conv:calculus-complex-setting. The following are equivalent:

1. $J$ is @{term:def:calculus-integrable/integrable};
2. $d(\Omega^{p,q}_{X_{\mathbb C}})\subseteq\Omega^{p+1,q}_{X_{\mathbb C}}\oplus\Omega^{p,q+1}_{X_{\mathbb C}}$ for all $p,q$, that is, $d=\partial+\bar\partial$ (@rmk:calculus-types);
3. $\bar\partial\circ\bar\partial=0$ on $\mathcal O_{X_{\mathbb C}}$.

For sections $u,v\in\mathcal T^{0,1}_{X_{\mathbb C}}$ and $f\in\mathcal O_{X_{\mathbb C}}$,
$$
(\bar\partial\bar\partial f)(u,v)=\partial f([u,v]).
$$
:::

::: {.proof proves="prop:calculus-integrable-criteria"}
The [equivalences]{.other-sense} are [@Huy05, Proposition 2.6.15, Proposition 2.6.17 and Corollary 2.6.18]. For the formula, $\bar\partial f(v)=df(v)=\partial_v(f)$ for $v\in\mathcal T^{0,1}_{X_{\mathbb C}}$, because $\partial f$ is zero on $\mathcal T^{0,1}_{X_{\mathbb C}}$. The formula for $d\alpha(u,v)$ in @lem:calculus-bracket-lie, extended $\mathbb C$-linearly, gives
$$
d(\bar\partial f)(u,v)=\partial_u\partial_v(f)-\partial_v\partial_u(f)-\bar\partial f([u,v])=df([u,v])-\bar\partial f([u,v])=\partial f([u,v]),
$$
and the left side is $(\bar\partial\bar\partial f)(u,v)$ because $u,v$ are of type $(0,1)$. $\square$
:::

::: {.notation #not:calculus-nijenhuis title="The Nijenhuis tensor" defines="$N_J$"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme}. For sections $v,w\in\mathcal T_X$ put
$$
N_J(v,w):=[J(v),J(w)]-J([J(v),w])-J([v,J(w)])-[v,w],
$$
with the @{term:def:calculus-bracket/bracket} of @def:calculus-bracket. In $N_J(v,fw)$ the terms that differentiate $f$ sum to
$$
(Jv)(f)Jw-(Jv)(f)Jw-v(f)J^2w-v(f)w=0.
$$
Thus @{term:not:calculus-nijenhuis} is $\mathcal O_X$-linear in its second variable, and skew-symmetry gives linearity in its first.
:::

::: {.lemma #lem:calculus-nijenhuis title="Integrability in terms of the bracket on $\mathcal T_X$"}
For an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J)$, the tensor of @not:calculus-nijenhuis vanishes if and only if $J$ is @{term:def:calculus-integrable/integrable}.
:::

::: {.proof proves="lem:calculus-nijenhuis"}
The sections $v+i.J(v)=2\bar\eta(v)$, $v\in\mathcal T_X$, generate $\mathcal T^{0,1}_{X_{\mathbb C}}$ as an $\mathcal O_{X_{\mathbb C}}$-module (@rmk:calculus-eigensheaves). For $f,g\in\mathcal O_{X_{\mathbb C}}$ and $Z_1,Z_2\in\mathcal T_{X_{\mathbb C}}$, the rule of @lem:calculus-bracket-lie gives
$$
[f.Z_1,g.Z_2]=fg.[Z_1,Z_2]+f\partial_{Z_1}(g).Z_2-g\partial_{Z_2}(f).Z_1,
$$
so $\mathcal T^{0,1}_{X_{\mathbb C}}$ is [closed]{.other-sense} under the @{term:def:calculus-bracket/bracket} if and only if it contains the @{term:def:calculus-bracket/brackets} of these sections. Now
$$
[v+i.J(v),w+i.J(w)]=a+i.b,\qquad a:=[v,w]-[J(v),J(w)],\quad b:=[J(v),w]+[v,J(w)],
$$
with $a,b\in\mathcal T_X$, and $a+i.b$ is in $\mathcal T^{0,1}_{X_{\mathbb C}}$ if and only if $J(a)+i.J(b)=b-i.a$, that is, $J(a)=b$. Since $J(J(a)-b)=N_J(v,w)$ and $J$ is an @{term:def:isomorphism-of-objects/isomorphism}, this holds if and only if $N_J(v,w)=0$. $\square$
:::

## Conjugate modules {#sec-calculus-conjugate}

::: {.definition #def:calculus-conjugate title="Conjugate modules" defines="conjugate structure sheaf; conjugate complex scheme; conjugate-o-x-c-module|conjugate $\mathcal O_{X_{\mathbb C}}$-module; conjugate-complex-o-x-module|conjugate complex $\mathcal O_X$-module; tau-e|$\tau_E$"}
Let $(X,J)$ be a @{term:def:calculus-integrable/complex-scheme} and let $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ be the @{term:def:cells/morphism} induced by conjugation. We define the @{term:def:calculus-conjugate} $\overline{\mathcal O_{X_{\mathbb C}}}:=\mathcal O_{\overline{X_{\mathbb C}}}:=\tau^*\mathcal O_{X_{\mathbb C}}$ and the @{term:def:calculus-conjugate/conjugate-complex-scheme} $\overline X:=(X,\mathcal O_{\overline{X_{\mathbb C}}})$. Note that $\mathcal O_{\overline{X_{\mathbb C}}}$ is an $\mathcal O_{X_{\mathbb C}}$-module by the action $f.\overline g:=\overline{fg}$, and similarly $\mathcal O_{X_{\mathbb C}}$ is an $\overline{\mathcal O_{X_{\mathbb C}}}$-module with action $\overline f.g:=fg$.

More generally, given an $\mathcal O_{X_{\mathbb C}}$-module $E$, the @{term:def:calculus-conjugate/conjugate-o-x-c-module} is defined as $\overline E:=\tau^*E=E\otimes_{\mathcal O_{X_{\mathbb C}}}\overline{\mathcal O_{X_{\mathbb C}}}$. Similarly, given an $\overline{\mathcal O_{X_{\mathbb C}}}$-module $F$, we define the $\mathcal O_{X_{\mathbb C}}$-module $\overline F:=\tau^*F=F\otimes_{\overline{\mathcal O_{X_{\mathbb C}}}}\mathcal O_{X_{\mathbb C}}$.

Conjugating is an @{term:def:endomorphism-monoid/involution} in the sense that $\overline{\overline E}=\tau^*\tau^*E=E$, and there is an $\mathcal O_{X_{\mathbb C}}$-linear @{term:def:isomorphism-of-objects/isomorphism} $\tau_E\colon E\to\overline E$, $s\mapsto s\otimes\overline1$, for the action of $\mathcal O_{X_{\mathbb C}}$ on the factor $E$. For the action of $\mathcal O_{X_{\mathbb C}}=\tau^*\mathcal O_{X_{\mathbb C}}$ on the other factor, $\tau_E(f.s)=\bar f.\tau_E(s)$. Given a section $s\in E$, we write its @{term:def:codomain-of-a-map/image} in $\overline E$ as $\overline s:=\tau_E(s)$.

If $(E,J^E)$ is a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure), we define the @{term:def:calculus-conjugate/conjugate-complex-o-x-module} as $(E,-J^E)$ [@HK24] and denote it by $\overline E$ as a complex $\mathcal O_X$-module and $\overline{E_J}$ as an $\mathcal O_{X_{\mathbb C}}$-module. Note that there is again an $\mathcal O_X$-linear @{term:def:isomorphism-of-objects/isomorphism} $\tau_E\colon E_J\to\overline{E_J}$.
:::

::: {.remark #rmk:calculus-conjugation-types title="The conjugation $\tau_E$ in terms of types"}
With $\eta$, $\bar\eta$ and $\tau^*$ as in @rmk:calculus-eigensheaves, we can write $\tau_E\colon E_J\to\overline{E_J}$ (@def:calculus-conjugate) as the composition $\bar\eta^{-1}\circ\tau^*\circ\eta$. It is the identity on the underlying sections of $E$: $\tau^*(\tfrac12(s-i.J(s)))=\tfrac12(s+i.J(s))=\bar\eta(s)$. The map $s\otimes g\mapsto g.s$, with the action of $(E,-J^E)$, is an @{term:def:isomorphism-of-objects/isomorphism} of $\mathcal O_{X_{\mathbb C}}$-modules $\tau^*(E_J)\to\overline{E_J}$, so the two conjugates of @def:calculus-conjugate agree for $E_J$.
:::

## Holomorphic maps and functions {#sec-calculus-holomorphic-maps}

::: {.definition #def:calculus-holomorphic-map title="$J$-holomorphic maps" defines="$J$-holomorphic map; holomorphic map of complex schemes; j-holomorphic-map-f-colon-x-1-to-x-2|$J$-holomorphic map $f\colon X_1\to X_2$; holomorphic map; holomorphic maps"}
Let $(X_1,J_1)$ and $(X_2,J_2)$ be two @{term:def:calculus-module-complex-structure/almost-complex-schemes}. A @{term:def:calculus-holomorphic-map/j-holomorphic-map-f-colon-x-1-to-x-2} is a @{term:def:cells/morphism} $(f,f^\#)\colon(X_1,\mathcal O_{X_1})\to(X_2,\mathcal O_{X_2})$ of $\mathbb R$-schemes whose differential satisfies
$$
df\circ J_1-f^*J_2\circ df=0\in\operatorname{Hom}_{\mathcal O_{X_1}}(\mathcal T_{X_1},f^*\mathcal T_{X_2}),
$$
where $df\in\operatorname{Hom}_{\mathcal O_{X_1}}(\mathcal T_{X_1},f^*\mathcal T_{X_2})$ is the differential of $f$, the @{term:def:dualizable-object/dual} of $f^*\Omega_{X_2}\to\Omega_{X_1}$, and
$$
f^*J_2\in f^*\operatorname{End}_{\mathcal O_{X_2}}(\mathcal T_{X_2})\cong\operatorname{End}_{f^*\mathcal O_{X_2}}(f^*\mathcal T_{X_2})\cong\operatorname{End}_{\mathcal O_{X_1}}(f^*\mathcal T_{X_2})
$$
is the induced endomorphism under [pullback]{.other-sense}, where we have used that $f^*\mathcal O_{X_2}:=f^{-1}\mathcal O_{X_2}\otimes_{f^{-1}\mathcal O_{X_2}}\mathcal O_{X_1}\cong\mathcal O_{X_1}$. If $J_1$ and $J_2$ are @{term:def:calculus-integrable/integrable}, a @{term:def:calculus-holomorphic-map/holomorphic-map} is simply a @{term:def:cells/morphism} of $\mathbb C$-schemes $(f,f^\#)\colon(X_{1,\mathbb C},\mathcal O^h_{X_{1,\mathbb C}})\to(X_{2,\mathbb C},\mathcal O^h_{X_{2,\mathbb C}})$.
:::

::: {.definition #def:calculus-holomorphic-function title="Holomorphic functions" defines="$\bar\partial_J$; j-holomorphic-function|$J$-holomorphic function; o-j-x-c|$\mathcal O^J_{X_{\mathbb C}}$; j-holomorphic|$J$-holomorphic; sheaf-of-j-holomorphic-holomorphic-functions-on-x|sheaf of $J$-holomorphic (holomorphic) functions on $X$"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme}. Recall that a smooth $\mathbb C$-valued function $f\in\mathcal O_{X_{\mathbb C}}$ can be regarded as a @{term:def:cells/morphism} $f\colon X_{\mathbb C}\to\mathbb A^1_{\mathbb C}$ [@stacks-01I1], and since $\mathbb A^1_{\mathbb C}$ is smooth, this yields a @{term:def:cells/morphism} $df\colon\mathcal T_{X_{\mathbb C}}\to f^*\mathcal T_{\mathbb A^1_{\mathbb C}}$. Since $\mathcal T_{\mathbb A^1_{\mathbb C}}$ is trivial, we can regard the differential as a map $df\colon\mathcal T_{X_{\mathbb C}}\to\mathcal O_{X_{\mathbb C}}$ and thus an element of $\mathcal T_{X_{\mathbb C}}^\vee\cong\Omega_{X_{\mathbb C}}$. Define

\begin{align*}
\bar\partial_J\colon\mathcal O_{X_{\mathbb C}}&\to\Omega^{0,1}_{X_{\mathbb C}}\\
f&\mapsto\qty{df\circ J-i\circ df\colon\mathcal T_{X_{\mathbb C}}\to\mathcal O_{X_{\mathbb C}}},
\end{align*}

where $i$ is the natural complex structure on $\mathbb A^1_{\mathbb C}$ and $J$ acts on $\mathcal T_{X_{\mathbb C}}$ as $J_{\mathbb C}$ (@def:calculus-types). A function $f\in\mathcal O_{X_{\mathbb C}}$ is @{term:def:calculus-holomorphic-function/j-holomorphic} if $\bar\partial_J(f)=0$. The @{term:def:calculus-holomorphic-function/sheaf-of-j-holomorphic-holomorphic-functions-on-x} is defined as
$$
\mathcal O^J_{X_{\mathbb C}}:=\ker(\bar\partial_J).
$$
:::

::: {.proposition #prop:calculus-j-holomorphic-functions title="The two sheaves of holomorphic functions agree"}
For an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J)$, the operator of @def:calculus-holomorphic-function is $\bar\partial_J=-2i\,\bar\partial$, with $\bar\partial$ as in @def:calculus-types. Hence $\mathcal O^J_{X_{\mathbb C}}=\mathcal O^h_{X_{\mathbb C}}$.
:::

::: {.proof proves="prop:calculus-j-holomorphic-functions"}
On $u\in\mathcal T^{1,0}_{X_{\mathbb C}}$, $df(J_{\mathbb C}u)-i\,df(u)=df(i.u)-i\,df(u)=0$. On $u\in\mathcal T^{0,1}_{X_{\mathbb C}}$, $df(J_{\mathbb C}u)-i\,df(u)=-2i\,df(u)=-2i\,\bar\partial f(u)$. Thus $\bar\partial_J(f)$ is of type $(0,1)$ and is $-2i\,\bar\partial f$. $\square$
:::
