# (Almost) complex schemes {#sec-calculus-complex-schemes}

## The complexification {#sec-calculus-complex-setting}

::: {.convention #conv:calculus-complex-setting title="The complexification $X_{\mathbb C}$" defines="$X_{\mathbb C}$; $\mathcal O_{X_{\mathbb C}}$; complexification of a scheme over $\mathbb R$"}
- $c\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb R$ is the étale double cover induced by the inclusion $\mathbb R\hookrightarrow\mathbb C\cong\mathbb R[x]/(x^2+1)$ of $\mathbb R$-algebras,
- $(X,\mathcal O_X)$ is a scheme over $\operatorname{Spec}(\mathbb R)$ where $\mathcal O_X:=C^\infty_X:=C^\infty(X,\mathbb R)$ is the sheaf of smooth real-valued functions on $X$ (@conv:calculus-manifold-as-scheme),
- $X_{\mathbb C}:=X\times_{\operatorname{Spec}\mathbb R}\operatorname{Spec}\mathbb C$,
- $\pi\colon X_{\mathbb C}\to X$ the natural projection,
- $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ the automorphism induced by complex conjugation $\tau\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb C$ where $i\mapsto-i$,
- $\mathcal O_{X_{\mathbb C}}:=\pi^*\mathcal O_X\cong C^\infty(X,\mathbb C)$ is the sheaf of smooth $\mathbb C$-valued functions on $X$,
- $\mathcal O^h_{X_{\mathbb C}}$ is the sheaf of holomorphic functions on $X$ (@rmk:calculus-types),
- $E$ is an $\mathcal O_X$-module, and $s\in E$ denotes a smooth (real) section of $E$,
- $(E,J)$ is a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure), and $s\in E_J$ denotes a smooth (complex) section of $E$,
- if $E$ is an $\mathcal O_{X_{\mathbb C}}$-module, $s\in E$ denotes a smooth complex section of $E$,
- $E^h$ denotes the sheaf of holomorphic sections of $E$ (@def:calculus-holomorphic-module), and $s\in E^h$ denotes a holomorphic section.
:::

::: {.proposition #prop:calculus-complexification-space title="The complexification has the same underlying space"}
Let $(X,\mathcal O_X)=(X,C^\infty(X,\mathbb R))$ be as in @conv:calculus-complex-setting. The fiber product $X_{\mathbb C}$ of locally ringed spaces is $(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$. The projection $\pi$ is the identity on the underlying space and $f\mapsto f\otimes1$ on functions. The automorphism $\tau$ is the identity on the underlying space and $f\otimes z\mapsto f\otimes\bar z$ on functions; we write $\bar f:=\tau^\#(f)$. Thus an $\mathcal O_{X_{\mathbb C}}$-module is a sheaf on $X$, and $\pi^*E=E\otimes_{\mathbb R}\mathbb C$ for an $\mathcal O_X$-module $E$.
:::

::: {.proof}
A section $f+ig$ of $\mathcal O_X\otimes_{\mathbb R}\mathbb C$ near $x$ with $(f(x),g(x))\neq(0,0)$ has the inverse $(f-ig)(f^2+g^2)^{-1}$. Hence each stalk $\mathcal O_{X,x}\otimes_{\mathbb R}\mathbb C$ is a local ring with maximal ideal $\mathfrak m_x\otimes_{\mathbb R}\mathbb C$, and $(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$ is a locally ringed space over $\operatorname{Spec}\mathbb C$.

Let $T$ be a locally ringed space. A morphism $T\to\operatorname{Spec}\mathbb C$ over $\operatorname{Spec}\mathbb R$ is a homomorphism of $\mathbb R$-algebras $\mathbb C\to\mathcal O_T(T)$ [@stacks-01I1]. Together with a morphism $(q,q^\#)\colon T\to X$ it gives a homomorphism $q^{-1}(\mathcal O_X\otimes_{\mathbb R}\mathbb C)\to\mathcal O_T$. On the stalk at $t$, the preimage of $\mathfrak m_t$ contains $\mathfrak m_{q(t)}\otimes_{\mathbb R}\mathbb C$, which is maximal, so the homomorphism is local. Conversely, a morphism $T\to(X,\mathcal O_X\otimes_{\mathbb R}\mathbb C)$ gives such a pair by composition. This is the universal property of the fiber product. $\square$
:::

## Complex structures {#sec-calculus-complex-structures}

::: {.definition #def:calculus-module-complex-structure title="Almost complex structures" defines="complex structure on an $\mathcal O_X$-module; complex $\mathcal O_X$-module; $E_J$; almost complex scheme; almost complex structure"}
Let $(X,\mathcal O_X)$ be a scheme over $\operatorname{Spec}\mathbb R$ and let $E$ be an $\mathcal O_X$-module. A *complex structure on $E$* is an endomorphism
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
so the action respects multiplication and its unit acts as $\operatorname{id}_E$. We call the pair $(E,J_E)$ a *complex $\mathcal O_X$-module* and denote the resulting module by $E_J$. Its underlying sheaf of abelian groups is $E$. In the setting of @conv:calculus-complex-setting, $\mathcal O_X\otimes_{\mathbb R}\mathbb C=\mathcal O_{X_{\mathbb C}}$ on the same underlying space, so $E_J$ is an $\mathcal O_{X_{\mathbb C}}$-module.

An *almost complex scheme $X_{\mathbb C}$* is a scheme $(X,\mathcal O_X)$ with a complex structure $J$ on its tangent sheaf $\mathcal T_X$ over $(X,\mathcal O_X)$, and we write this as a pair $(X,J)$. We call $J$ an *almost complex structure* on $X$.
For a smooth real manifold with $\mathcal O_X=C^\infty_X$, this specializes to an almost complex structure on the tangent bundle [@Hel01, Ch. VIII, §1].
:::

::: {.remark #rmk:calculus-real-structures title="Real structures and descent" defines="real structure on a $\mathbb C$-scheme; real structure on an $\mathcal O_{X_{\mathbb C}}$-module; $\operatorname{Re}(E)$; $E_{\mathbb C}$; $E_{\mathbb R}$"}
Given a $\mathbb C$-scheme $f\colon X\to\operatorname{Spec}\mathbb C$, a *real structure* on $X$ is the data of an involutive isomorphism (@def:isomorphism-of-objects) $\tau\colon X\to X$ of $\mathbb R$-schemes commuting with $f$, so $f\circ\tau=\tau\circ f$. Conversely, if $X_{\mathbb C}/\mathbb C$ is a $\mathbb C$-scheme and $E$ is an $\mathcal O_{X_{\mathbb C}}$-module, a *real structure* on $E$ is an involution $\tau\colon E\to E$ such that $\tau(f.s)=\bar f.\tau(s)$ for all $f\in\mathcal O_{X_{\mathbb C}}$ and $s\in E$. We define
$$
\operatorname{Re}(E):=E^{\tau=1}=\{s\in E\mid\tau(s)=s\}
$$
as the eigensheaf of $E$ where $\tau$ acts by the identity. This is an $\mathcal O_X$-module. There is an isomorphism $E\cong\mathbb C\otimes_{\mathbb R}\operatorname{Re}(E)\cong\operatorname{Re}(E)\oplus i\operatorname{Re}(E)$. Explicitly, one has an isomorphism of $\mathcal O_{X_{\mathbb C}}$-modules

\begin{align*}
\operatorname{Re}(E)\otimes_{\mathbb R}\mathbb C&\xrightarrow{\ \sim\ }E\\
s\otimes\lambda&\mapsto\lambda.s,
\end{align*}

with inverse $s\mapsto\tfrac12(s+\tau(s))\otimes1+\tfrac1{2i}(s-\tau(s))\otimes i$.

Note that if $E$ is an $\mathcal O_X$-module, then $E_{\mathbb C}:=E\otimes_{\mathcal O_X}\mathcal O_{X_{\mathbb C}}$ has a canonical real structure given by $\tau(s\otimes\lambda):=s\otimes\bar\lambda$. Similarly, $X_{\mathbb C}:=X\times_{\operatorname{Spec}\mathbb R}\operatorname{Spec}\mathbb C$ has a natural real structure given by $\tau_X:=\operatorname{id}_X\times\tau$.

Conversely, a $\mathbb C$-scheme with a real structure descends to an $\mathbb R$-scheme in the following sense: one has $\operatorname{Spec}(\mathbb R)=\operatorname{Spec}(\mathbb C)^\tau$, a scheme of invariants $X^\tau$, and a descent of the structure morphism $f$ to $\bar f\colon X^\tau\to\operatorname{Spec}(\mathbb C)^\tau=\operatorname{Spec}\mathbb R$. For $X=\operatorname{Spec}A$, the real structure is a conjugate-linear involution of the ring $A$, and $X^\tau:=\operatorname{Spec}(A^\tau)$ for the ring $A^\tau$ of invariants. For $X_{\mathbb C}$ as in @conv:calculus-complex-setting with $\tau_X$, the scheme of invariants is $(X,\mathcal O_{X_{\mathbb C}}^{\tau})=(X,\mathcal O_X)$ (@prop:calculus-complexification-space). In both cases $(X^\tau)_{\mathbb C}\cong X$, by the isomorphism $\operatorname{Re}(E)\otimes_{\mathbb R}\mathbb C\cong E$ above for the structure sheaf.

Moreover, Galois descent for $c\colon\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb R$ gives an equivalence of categories between $\mathcal O_X$-modules and pairs $(E,\eta)$ where $E$ is an $\mathcal O_{X_{\mathbb C}}$-module and $\eta\colon E\to\tau_X^*E$ is an isomorphism of $\mathcal O_{X_{\mathbb C}}$-modules satisfying $(\tau_X^*\eta)\circ\eta=\operatorname{id}_E$, where $\tau_X^*\tau_X^*E=E$. On $X_{\mathbb C}$ as in @conv:calculus-complex-setting, the sheaf $\tau_X^*E$ has the sections of $E$ with the action $f.s:=\bar f.s$, so such an $\eta$ is a real structure on $E$, and the equivalence is $E\mapsto\operatorname{Re}(E)$ with inverse $E\mapsto E_{\mathbb C}$.

Given an $\mathcal O_{X_{\mathbb C}}$-module $E$, set $F:=E\oplus\tau_X^*E$ and let $\eta\colon F\to\tau_X^*F$ be the isomorphism
$$
E\oplus\tau_X^*E\to\tau_X^*E\oplus\tau_X^*(\tau_X^*E)\cong\tau_X^*E\oplus E
$$
that swaps the two factors. This satisfies $(\tau_X^*\eta)\circ\eta=\operatorname{id}_F$, so we let $E_{\mathbb R}$ be the corresponding $\mathcal O_X$-module.

Note that one obtains that $X_{\mathbb C}(\mathbb C)^{\tau_X}\cong X(\mathbb R)$ is a diffeomorphism in the Euclidean topology.
:::

## The splitting into types {#sec-calculus-types}

::: {.remark #rmk:calculus-eigensheaves title="The splitting of $\pi^*E$" defines="$E^{1,0}$; $E^{0,1}$"}
Concretely, let $(E,J)$ be a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure). Letting $\pi\colon X_{\mathbb C}\to X$, we have a "complexified" $\mathcal O_{X_{\mathbb C}}$-module $\pi^*E$ where $J$ extends to $\pi^*J\in\operatorname{End}_{\mathcal O_{X_{\mathbb C}}}(\pi^*E)$, which yields an eigensheaf decomposition $\pi^*E=E^{1,0}\oplus E^{0,1}$ where
$$
E^{1,0}=\{s\in\pi^*E\mid\pi^*J(s)=i.s\},\qquad E^{0,1}=\{s\in\pi^*E\mid\pi^*J(s)=-i.s\}.
$$
We can thus decompose any section $s\in\pi^*E$ as $s=s^{1,0}+s^{0,1}$, with $s^{1,0}=\tfrac12(s-i.\pi^*J(s))$ and $s^{0,1}=\tfrac12(s+i.\pi^*J(s))$.

There are then isomorphisms of $\mathcal O_{X_{\mathbb C}}$-modules

\begin{align*}
\eta\colon(E,J)&\to(E^{1,0},i)\\
s&\mapsto\tfrac12(s-i.J(s))
\end{align*}

and

\begin{align*}
\bar\eta\colon(E,-J)&\to(E^{0,1},i)\\
s&\mapsto\tfrac12(s+i.J(s)).
\end{align*}

The second map is complex-linear because $\bar\eta(-J(s))=i.\bar\eta(s)$; both target eigensheaves have the scalar multiplication induced from $\mathcal O_{X_{\mathbb C}}$ [@Huy05, Lemma 1.2.5 and the following paragraph].

Moreover, $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ induces an $\mathcal O_X$-linear endomorphism $\tau^*\colon\pi^*E\to\pi^*E$, "conjugation", which restricts to an $\mathcal O_X$-linear isomorphism $\tau^*\colon E^{1,0}\to E^{0,1}$.
:::

::: {.remark #rmk:calculus-types title="Types on the tangent and cotangent sheaves" defines="$J_{\mathbb C}$; holomorphic tangent sheaf; holomorphic cotangent sheaf; $\mathcal T^{p,q}_{X_{\mathbb C}}$; $\Omega^{p,q}_{X_{\mathbb C}}$; $\partial$; $\bar\partial$; $\mathcal O^h_{X_{\mathbb C}}$; holomorphic function on an almost complex scheme; almost complex manifold"}
An almost complex structure $J$ on $X$ (@def:calculus-module-complex-structure) induces a complexified endomorphism $J_{\mathbb C}\in\operatorname{End}_{\mathcal O_{X_{\mathbb C}}}(\mathcal T_{X_{\mathbb C}})$ by defining $J_{\mathbb C}(s\otimes z):=J(s)\otimes z$. Since $J_{\mathbb C}$ has eigenvalues $i,-i$, it induces eigensheaf decompositions (@rmk:calculus-eigensheaves) on the complexifications of the tangent and cotangent sheaves:
$$
\mathcal T_{X_{\mathbb C}}:=\pi^*\mathcal T_X\cong\mathcal T^{1,0}_{X_{\mathbb C}}\oplus\mathcal T^{0,1}_{X_{\mathbb C}},\qquad
\Omega_{X_{\mathbb C}}:=\pi^*\Omega_X\cong\Omega^{1,0}_{X_{\mathbb C}}\oplus\Omega^{0,1}_{X_{\mathbb C}}.
$$
On the cotangent sheaf the endomorphism is $\alpha\mapsto\alpha\circ J_{\mathbb C}$, so $\Omega^{1,0}_{X_{\mathbb C}}$ is the annihilator of $\mathcal T^{0,1}_{X_{\mathbb C}}$. We refer to $\mathcal T^{1,0}_{X_{\mathbb C}}$ as the @rmk:calculus-types and to $\Omega^{1,0}_{X_{\mathbb C}}$ as the @rmk:calculus-types. In the setting of @conv:calculus-complex-setting, these are sheaves of smooth sections of the type-$(1,0)$ bundles [@Huy05, Definitions 2.6.5 and 2.6.7]. Moreover, $\mathcal T_{X_{\mathbb C}}$ inherits a conjugation defined by $\overline{s\otimes z}:=s\otimes\bar z$, yielding equalities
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
On $\Omega^{p,q}_{X_{\mathbb C}}$, the complexified exterior derivative
$$
d\colon\Omega^{p,q}_{X_{\mathbb C}}\to\textstyle\bigwedge^{p+q+1}\Omega_{X_{\mathbb C}}
$$
has projections to $\Omega^{p+1,q}_{X_{\mathbb C}}$ and $\Omega^{p,q+1}_{X_{\mathbb C}}$, which we call $\partial$ and $\bar\partial$ respectively [@Huy05, Definition 2.6.9]. When $J$ is integrable, $d$ has no other component (@prop:calculus-integrable-criteria).

We define a subsheaf $\mathcal O^h_{X_{\mathbb C}}:=\ker(\bar\partial)$, the sheaf of *holomorphic functions on $X$*, and refer to the $\mathbb C$-scheme $(X_{\mathbb C},\mathcal O^h_{X_{\mathbb C}})$ as an *almost complex manifold*. For a complex $\mathcal O_X$-module $(E,J_E)$, the splitting into types induces the target decomposition $\nabla=\nabla^{1,0}+\nabla^{0,1}$ of any real connection. Its two components are complex-linear connection operators when $\nabla$ preserves $J_E$ (@rmk:calculus-compatible-holomorphic); the decomposition does not imply this preservation.

For $X$ as in @conv:calculus-complex-setting and $J$ integrable (@def:calculus-integrable), a smooth section $\sum_j a_j\partial/\partial z_j$ of $\mathcal T^{1,0}_{X_{\mathbb C}}$ is a @def:calculus-holomorphic-module exactly when every $a_j$ is holomorphic in local holomorphic coordinates $z_1,\ldots,z_n$ [@Huy05, Definition 2.2.14, Example 2.2.20 and Proposition 2.6.4]. The sheaf of holomorphic $1$-forms is
$$
\ker\bigl(\bar\partial\colon\Omega^{1,0}_{X_{\mathbb C}}\to\Omega^{1,1}_{X_{\mathbb C}}\bigr).
$$
Indeed, $\bar\partial(\sum_j b_j\,dz_j)=\sum_j\bar\partial(b_j)\wedge dz_j$, which is zero exactly when every $b_j$ is holomorphic [@Huy05, Proposition 2.6.11].
:::

::: {.proposition #prop:calculus-holomorphic-functions-local title="The holomorphic functions form a locally ringed space"}
Let $(X,J)$ be an almost complex scheme with $X$ as in @conv:calculus-complex-setting. The pair $(X_{\mathbb C},\mathcal O^h_{X_{\mathbb C}})$ (@rmk:calculus-types), the underlying space of $X_{\mathbb C}$ with the sheaf $\mathcal O^h_{X_{\mathbb C}}$, is a locally ringed space over $\operatorname{Spec}\mathbb C$. If $J$ is integrable (@def:calculus-integrable), it is locally isomorphic to an open subset of $\mathbb C^n$ with its sheaf of holomorphic functions.
:::

::: {.proof}
The map $\bar\partial$ is a $\mathbb C$-linear derivation, so its kernel is a sheaf of $\mathbb C$-algebras. Let $f$ be a germ of $\mathcal O^h_{X_{\mathbb C}}$ at $x$ with $f(x)\neq0$. Then $f$ has an inverse in $\mathcal O_{X_{\mathbb C},x}$ (@prop:calculus-complexification-space), and $\bar\partial(f^{-1})=-f^{-2}\bar\partial(f)=0$. Hence the germs that vanish at $x$ form the unique maximal ideal of the stalk. If $J$ is integrable, the Newlander–Nirenberg theorem gives complex coordinate charts inducing $J$ [@Huy05, Theorem 2.6.19]. On each chart, $\ker\bar\partial$ is the sheaf of holomorphic functions [@Huy05, Proposition 2.6.11 with $p=0$]. $\square$
:::

## Integrability {#sec-calculus-integrability}

::: {.definition #def:calculus-integrable title="Integrable almost complex structures and complex schemes" defines="integrable almost complex structure; integrable|integrable; complex scheme"}
Let $(X,J)$ be an almost complex scheme (@def:calculus-module-complex-structure). We say $J$ is @def:calculus-integrable if the bracket of local sections of $\mathcal T^{0,1}_{X_{\mathbb C}}$ is again of type $(0,1)$ [@Huy05, Proposition 2.6.17]. In the smooth setting of @conv:calculus-complex-setting these are smooth sections. Equivalently,
$$
[\mathcal T^{1,0}_{X_{\mathbb C}},\mathcal T^{1,0}_{X_{\mathbb C}}]_{\mathcal T_{X_{\mathbb C}}}\subseteq\mathcal T^{1,0}_{X_{\mathbb C}}.
$$
The bracket on $\mathcal T_{X_{\mathbb C}}=\mathcal T_X\otimes_{\mathbb R}\mathbb C$ is the $\mathbb C$-bilinear extension. It commutes with conjugation, and conjugation exchanges $\mathcal T^{1,0}_{X_{\mathbb C}}$ and $\mathcal T^{0,1}_{X_{\mathbb C}}$, so the two conditions are the same.

We say that $(X,J)$ is a *complex scheme* if $J$ is integrable, and write it as a pair $(X_{\mathbb C},\mathcal O^h_{X_{\mathbb C}})$.
:::

::: {.proposition #prop:calculus-integrable-criteria title="Integrability and the exterior derivative"}
Let $(X,J)$ be an almost complex scheme with $X$ as in @conv:calculus-complex-setting. The following are equivalent:

1. $J$ is integrable (@def:calculus-integrable);
2. $d(\Omega^{p,q}_{X_{\mathbb C}})\subseteq\Omega^{p+1,q}_{X_{\mathbb C}}\oplus\Omega^{p,q+1}_{X_{\mathbb C}}$ for all $p,q$, that is, $d=\partial+\bar\partial$ (@rmk:calculus-types);
3. $\bar\partial\circ\bar\partial=0$ on $\mathcal O_{X_{\mathbb C}}$.

For sections $u,v\in\mathcal T^{0,1}_{X_{\mathbb C}}$ and $f\in\mathcal O_{X_{\mathbb C}}$,
$$
(\bar\partial\bar\partial f)(u,v)=\partial f([u,v]).
$$
:::

::: {.proof}
The equivalences are [@Huy05, Proposition 2.6.15, Proposition 2.6.17 and Corollary 2.6.18]. For the formula, $\bar\partial f(v)=df(v)=\partial_v(f)$ for $v\in\mathcal T^{0,1}_{X_{\mathbb C}}$, because $\partial f$ is zero on $\mathcal T^{0,1}_{X_{\mathbb C}}$. The formula for $d\alpha(u,v)$ in @lem:calculus-bracket-lie, extended $\mathbb C$-linearly, gives
$$
d(\bar\partial f)(u,v)=\partial_u\partial_v(f)-\partial_v\partial_u(f)-\bar\partial f([u,v])=df([u,v])-\bar\partial f([u,v])=\partial f([u,v]),
$$
and the left side is $(\bar\partial\bar\partial f)(u,v)$ because $u,v$ are of type $(0,1)$. $\square$
:::

::: {.lemma #lem:calculus-nijenhuis title="Integrability in terms of the bracket on $\mathcal T_X$" defines="$N_J$"}
Let $(X,J)$ be an almost complex scheme (@def:calculus-module-complex-structure). For sections $v,w\in\mathcal T_X$ put
$$
N_J(v,w):=[J(v),J(w)]-J([J(v),w])-J([v,J(w)])-[v,w],
$$
with the bracket of @def:calculus-bracket. Then $J$ is integrable (@def:calculus-integrable) if and only if $N_J(v,w)=0$ for all $v,w\in\mathcal T_X$.
:::

::: {.proof}
The sections $v+i.J(v)=2\bar\eta(v)$, $v\in\mathcal T_X$, generate $\mathcal T^{0,1}_{X_{\mathbb C}}$ as an $\mathcal O_{X_{\mathbb C}}$-module (@rmk:calculus-eigensheaves). For $f,g\in\mathcal O_{X_{\mathbb C}}$ and $Z_1,Z_2\in\mathcal T_{X_{\mathbb C}}$, the rule of @lem:calculus-bracket-lie gives
$$
[f.Z_1,g.Z_2]=fg.[Z_1,Z_2]+f\partial_{Z_1}(g).Z_2-g\partial_{Z_2}(f).Z_1,
$$
so $\mathcal T^{0,1}_{X_{\mathbb C}}$ is closed under the bracket if and only if it contains the brackets of these sections. Now
$$
[v+i.J(v),w+i.J(w)]=a+i.b,\qquad a:=[v,w]-[J(v),J(w)],\quad b:=[J(v),w]+[v,J(w)],
$$
with $a,b\in\mathcal T_X$, and $a+i.b$ is in $\mathcal T^{0,1}_{X_{\mathbb C}}$ if and only if $J(a)+i.J(b)=b-i.a$, that is, $J(a)=b$. Since $J(J(a)-b)=N_J(v,w)$ and $J$ is an isomorphism (@def:isomorphism-of-objects), this holds if and only if $N_J(v,w)=0$. $\square$
:::

## Conjugate modules {#sec-calculus-conjugate}

::: {.definition #def:calculus-conjugate title="Conjugate modules" defines="conjugate structure sheaf; conjugate complex scheme; conjugate $\mathcal O_{X_{\mathbb C}}$-module; conjugate complex $\mathcal O_X$-module; $\tau_E$"}
Let $(X,J)$ be a complex scheme (@def:calculus-integrable) and let $\tau\colon X_{\mathbb C}\to X_{\mathbb C}$ be the morphism induced by conjugation. We define the *conjugate structure sheaf* $\overline{\mathcal O_{X_{\mathbb C}}}:=\mathcal O_{\overline{X_{\mathbb C}}}:=\tau^*\mathcal O_{X_{\mathbb C}}$ and the *conjugate complex scheme* $\overline X:=(X,\mathcal O_{\overline{X_{\mathbb C}}})$. Note that $\mathcal O_{\overline{X_{\mathbb C}}}$ is an $\mathcal O_{X_{\mathbb C}}$-module by the action $f.\overline g:=\overline{fg}$, and similarly $\mathcal O_{X_{\mathbb C}}$ is an $\overline{\mathcal O_{X_{\mathbb C}}}$-module with action $\overline f.g:=fg$.

More generally, given an $\mathcal O_{X_{\mathbb C}}$-module $E$, the *conjugate $\mathcal O_{X_{\mathbb C}}$-module* is defined as $\overline E:=\tau^*E=E\otimes_{\mathcal O_{X_{\mathbb C}}}\overline{\mathcal O_{X_{\mathbb C}}}$. Similarly, given an $\overline{\mathcal O_{X_{\mathbb C}}}$-module $F$, we define the $\mathcal O_{X_{\mathbb C}}$-module $\overline F:=\tau^*F=F\otimes_{\overline{\mathcal O_{X_{\mathbb C}}}}\mathcal O_{X_{\mathbb C}}$.

Conjugating is an involution in the sense that $\overline{\overline E}=\tau^*\tau^*E=E$, and there is an $\mathcal O_{X_{\mathbb C}}$-linear isomorphism $\tau_E\colon E\to\overline E$, $s\mapsto s\otimes\overline1$, for the action of $\mathcal O_{X_{\mathbb C}}$ on the factor $E$. For the action of $\mathcal O_{X_{\mathbb C}}=\tau^*\mathcal O_{X_{\mathbb C}}$ on the other factor, $\tau_E(f.s)=\bar f.\tau_E(s)$. Given a section $s\in E$, we write its image in $\overline E$ as $\overline s:=\tau_E(s)$.

If $(E,J^E)$ is a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure), we define the *conjugate complex $\mathcal O_X$-module* as $(E,-J^E)$ [@HK24] and denote it by $\overline E$ as a complex $\mathcal O_X$-module and $\overline{E_J}$ as an $\mathcal O_{X_{\mathbb C}}$-module. Note that there is again an $\mathcal O_X$-linear isomorphism $\tau_E\colon E_J\to\overline{E_J}$.
:::

::: {.remark #rmk:calculus-conjugation-types title="The conjugation $\tau_E$ in terms of types"}
With $\eta$, $\bar\eta$ and $\tau^*$ as in @rmk:calculus-eigensheaves, we can write $\tau_E\colon E_J\to\overline{E_J}$ (@def:calculus-conjugate) as the composition $\bar\eta^{-1}\circ\tau^*\circ\eta$. It is the identity on the underlying sections of $E$: $\tau^*(\tfrac12(s-i.J(s)))=\tfrac12(s+i.J(s))=\bar\eta(s)$. The map $s\otimes g\mapsto g.s$, with the action of $(E,-J^E)$, is an isomorphism of $\mathcal O_{X_{\mathbb C}}$-modules $\tau^*(E_J)\to\overline{E_J}$, so the two conjugates of @def:calculus-conjugate agree for $E_J$.
:::

## Holomorphic maps and functions {#sec-calculus-holomorphic-maps}

::: {.definition #def:calculus-holomorphic-map title="$J$-holomorphic maps" defines="$J$-holomorphic map; holomorphic map of complex schemes"}
Let $(X_1,J_1)$ and $(X_2,J_2)$ be two almost complex schemes (@def:calculus-module-complex-structure). A *$J$-holomorphic map $f\colon X_1\to X_2$* is a morphism $(f,f^\#)\colon(X_1,\mathcal O_{X_1})\to(X_2,\mathcal O_{X_2})$ of $\mathbb R$-schemes whose differential satisfies
$$
df\circ J_1-f^*J_2\circ df=0\in\operatorname{Hom}_{\mathcal O_{X_1}}(\mathcal T_{X_1},f^*\mathcal T_{X_2}),
$$
where $df\in\operatorname{Hom}_{\mathcal O_{X_1}}(\mathcal T_{X_1},f^*\mathcal T_{X_2})$ is the differential of $f$, the dual of $f^*\Omega_{X_2}\to\Omega_{X_1}$, and
$$
f^*J_2\in f^*\operatorname{End}_{\mathcal O_{X_2}}(\mathcal T_{X_2})\cong\operatorname{End}_{f^*\mathcal O_{X_2}}(f^*\mathcal T_{X_2})\cong\operatorname{End}_{\mathcal O_{X_1}}(f^*\mathcal T_{X_2})
$$
is the induced endomorphism under pullback, where we have used that $f^*\mathcal O_{X_2}:=f^{-1}\mathcal O_{X_2}\otimes_{f^{-1}\mathcal O_{X_2}}\mathcal O_{X_1}\cong\mathcal O_{X_1}$. If $J_1$ and $J_2$ are integrable (@def:calculus-integrable), a *holomorphic map* is simply a morphism of $\mathbb C$-schemes $(f,f^\#)\colon(X_{1,\mathbb C},\mathcal O^h_{X_{1,\mathbb C}})\to(X_{2,\mathbb C},\mathcal O^h_{X_{2,\mathbb C}})$.
:::

::: {.definition #def:calculus-holomorphic-function title="Holomorphic functions" defines="$\bar\partial_J$; $J$-holomorphic function; $\mathcal O^J_{X_{\mathbb C}}$"}
Let $(X,J)$ be an almost complex scheme (@def:calculus-module-complex-structure). Recall that a smooth $\mathbb C$-valued function $f\in\mathcal O_{X_{\mathbb C}}$ can be regarded as a morphism $f\colon X_{\mathbb C}\to\mathbb A^1_{\mathbb C}$ [@stacks-01I1], and since $\mathbb A^1_{\mathbb C}$ is smooth, this yields a morphism $df\colon\mathcal T_{X_{\mathbb C}}\to f^*\mathcal T_{\mathbb A^1_{\mathbb C}}$. Since $\mathcal T_{\mathbb A^1_{\mathbb C}}$ is trivial, we can regard the differential as a map $df\colon\mathcal T_{X_{\mathbb C}}\to\mathcal O_{X_{\mathbb C}}$ and thus an element of $\mathcal T_{X_{\mathbb C}}^\vee\cong\Omega_{X_{\mathbb C}}$. Define

\begin{align*}
\bar\partial_J\colon\mathcal O_{X_{\mathbb C}}&\to\Omega^{0,1}_{X_{\mathbb C}}\\
f&\mapsto\bigl(df\circ J-i\circ df\colon\mathcal T_{X_{\mathbb C}}\to\mathcal O_{X_{\mathbb C}}\bigr),
\end{align*}

where $i$ is the natural complex structure on $\mathbb A^1_{\mathbb C}$ and $J$ acts on $\mathcal T_{X_{\mathbb C}}$ as $J_{\mathbb C}$ (@rmk:calculus-types). A function $f\in\mathcal O_{X_{\mathbb C}}$ is *$J$-holomorphic* if $\bar\partial_J(f)=0$. The *sheaf of $J$-holomorphic (holomorphic) functions on $X$* is defined as
$$
\mathcal O^J_{X_{\mathbb C}}:=\ker(\bar\partial_J).
$$
:::

::: {.proposition #prop:calculus-j-holomorphic-functions title="The two sheaves of holomorphic functions agree"}
For an almost complex scheme $(X,J)$, the operator of @def:calculus-holomorphic-function is $\bar\partial_J=-2i\,\bar\partial$, with $\bar\partial$ as in @rmk:calculus-types. Hence $\mathcal O^J_{X_{\mathbb C}}=\mathcal O^h_{X_{\mathbb C}}$.
:::

::: {.proof}
On $u\in\mathcal T^{1,0}_{X_{\mathbb C}}$, $df(J_{\mathbb C}u)-i\,df(u)=df(i.u)-i\,df(u)=0$. On $u\in\mathcal T^{0,1}_{X_{\mathbb C}}$, $df(J_{\mathbb C}u)-i\,df(u)=-2i\,df(u)=-2i\,\bar\partial f(u)$. Thus $\bar\partial_J(f)$ is of type $(0,1)$ and is $-2i\,\bar\partial f$. $\square$
:::
