# Hermitian schemes {#sec-calculus-hermitian-schemes}

The @{term:def:scheme-as-lrs/scheme} $X$, its complexification $X_{\mathbb C}$ and the maps $\pi$, $\tau$ are as in @conv:calculus-complex-setting.

## Sesquilinear pairings {#sec-calculus-sesquilinear}

::: {.definition #def:calculus-sesquilinear title="Sesquilinear pairings" defines="sesquilinear pairing"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme}. Take $A=\mathcal O_X$ with the identity on scalars, or $A=\mathcal O_{X_{\mathbb C}}$ with complex conjugation as in @conv:calculus-complex-setting. For an $A$-module $H$, write $\overline H$ for the module with scalar action $f\cdot\bar u=\overline{\bar f\cdot u}$ (@def:calculus-conjugate). A @{term:def:calculus-sesquilinear} on $H$ is a @{term:def:cells/morphism}
$$
h\in\operatorname{Hom}_A(H\otimes_A\overline H,A).
$$
Thus $h(fu,\overline{gv})=f\bar g\,h(u,\bar v)$. Over $\mathcal O_X$ this is a bilinear pairing. For a complex $\mathcal O_X$-module $(E,J^E)$ the complex-valued pairing uses $H=E_J$ (@def:calculus-module-complex-structure) and is linear in its first argument and conjugate-linear in its second.
:::

::: {.definition #def:calculus-flat-sesquilinear title="Flat sesquilinear pairings" defines="flat sesquilinear pairing; flat"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme} and $(H,\nabla)$ a @{term:def:calculus-flat/flat} $\mathcal O_X$-module (@def:calculus-flat). A @{term:def:calculus-sesquilinear} $h$ (@def:calculus-sesquilinear) is @{term:def:calculus-flat-sesquilinear/flat} if
$$
d(h(a,\overline b))=h(\nabla a,\overline b)+h(a,\overline{\nabla b}).
$$
In the complex-valued case let $H$ have complex structure $J^H$, let $h$ be an $\mathcal O_{X_{\mathbb C}}$-linear pairing on $H_J\otimes_{\mathcal O_{X_{\mathbb C}}}\overline{H_J}$, and require the @{term:def:calculus-flat/flat} real @{term:def:calculus-connection} to preserve $J^H$ so that it induces a complex @{term:def:calculus-connection} on $H_J$ and its conjugate @{term:def:calculus-connection} on $\overline{H_J}$ (@rmk:calculus-compatible-holomorphic). Extend $h$ to forms by $h(\alpha\otimes a,\overline b):=\alpha.h(a,\overline b)$ and $h(a,\overline{\beta\otimes b}):=\overline\beta.h(a,\overline b)$. Then the condition is equivalent to

\begin{align*}
\partial(h(a,\overline b))&=h(\partial^Ha,\overline b)+h(a,\overline{\bar\partial^Hb}),\\
\bar\partial(h(a,\overline b))&=h(\bar\partial^Ha,\overline b)+h(a,\overline{\partial^Hb}),
\end{align*}

where $\partial^H=\nabla^{1,0}$ and $\bar\partial^H=\nabla^{0,1}$ (@def:calculus-compatible-holomorphic). The two lines are the components of the first equation in $\Omega^{1,0}_{X_{\mathbb C}}$ and $\Omega^{0,1}_{X_{\mathbb C}}$, because conjugation exchanges the two types (@def:calculus-types).
:::

## Hermitian modules and Hermitian metrics {#sec-calculus-hermitian-modules}

::: {.definition #def:calculus-hermitian-module title="Hermitian modules" defines="Hermitian pairing on a complex $\mathcal O_X$-module; hermitian-o-x-module|Hermitian $\mathcal O_X$-module; Hermitian"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme} and $(E,J^E)$ a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure). A pairing
$$
h\in\operatorname{Hom}_{\mathcal O_X}(E\otimes_{\mathcal O_X}E,\mathcal O_X)
$$
is @{term:def:calculus-hermitian-module/hermitian} if $h$ is a positive-definite @{term:def:calculus-real-positivity/symmetric} bilinear form (@def:calculus-real-positivity) and is compatible with $J^E$ in the following sense:
$$
h(s,t)=h(J^E(s),J^E(t))\qquad\forall s,t\in E.
$$
We call the tuple $(E,J^E,h)$ a @{term:def:calculus-hermitian-module/hermitian-o-x-module}.
:::

::: {.definition #def:calculus-hermitian-metric title="Hermitian metrics" defines="Hermitian metric on an $\mathcal O_{X_{\mathbb C}}$-module; hermitian-o-x-c-module|Hermitian $\mathcal O_{X_{\mathbb C}}$-module; Hermitian; positive definite; hermitian-metric-on-e|Hermitian metric on $E$"}
Let $E$ be an $\mathcal O_{X_{\mathbb C}}$-module. A @{term:def:calculus-sesquilinear} with values in $\mathcal O_{X_{\mathbb C}}$
$$
h\in\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(E\otimes_{\mathcal O_{X_{\mathbb C}}}\overline E,\mathcal O_{X_{\mathbb C}})
$$
is @{term:def:calculus-hermitian-metric/hermitian} if it is @{term:def:calculus-hermitian-metric/positive-definite} and $h_1\colon E\to\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\overline E,\mathcal O_{X_{\mathbb C}})$ agrees with the [pullback]{.other-sense} of $h_2\colon\overline E\to\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(E,\mathcal O_{X_{\mathbb C}})$ along $\tau$ [@HK24, Definitions 7.2 and 7.3]. Here $h_1$ and $h_2$ are as in @def:calculus-real-positivity, and $h$ is @{term:def:calculus-hermitian-metric/positive-definite} if, at each $\mathbb R$-point $p$ of $X$, regarded as a point of $X_{\mathbb C}$ fixed by $\tau$, the @{term:def:calculus-hermitian-metric/hermitian} form $p^*h$ on the $\mathbb C$-module $p^*E$ is @{term:def:calculus-hermitian-metric/positive-definite}.

We call $h$ a @{term:def:calculus-hermitian-metric/hermitian-metric-on-e}, and call the tuple $(E,h)$ a @{term:def:calculus-hermitian-metric/hermitian-o-x-c-module}.
:::

::: {.remark #rmk:calculus-hermitian-three title="Three ways to specify a Hermitian metric"}
There are three equivalent ways to specify a @{term:def:calculus-hermitian-metric/hermitian} metric on an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J)$:

- A @{term:def:calculus-hermitian-metric/positive-definite} @{term:def:calculus-hermitian-metric/hermitian} structure, satisfying
    - $h(u,v)=\overline{h(v,u)}$,
    - $h(J(u),v)=i\,h(u,v)$,
    - $h(v,v)>0$ for $v\neq0$.
- A Riemannian metric compatible with $J$:
    - $g(u,v)=g(v,u)$,
    - $g(J(u),J(v))=g(u,v)$,
    - $g(v,v)>0$ for $v\neq0$.
- A @{term:def:calculus-symplectic/symplectic-form} compatible with $J$ which is positive-definite with respect to $J$:
    - $\omega(u,v)=-\omega(v,u)$,
    - $\omega(J(u),J(v))=\omega(u,v)$,
    - $\omega(v,J(v))>0$ for $v\neq0$.

The three are related by $h=g-i\omega$, as in @rmk:calculus-hermitian-riemannian-symplectic.
:::

::: {.proposition #prop:calculus-hermitian-complexification title="The complexified form of a Hermitian $\mathcal O_X$-module"}
Let $(E,J^E,h)$ be a @{term:def:calculus-hermitian-module/hermitian} $\mathcal O_X$-module (@def:calculus-hermitian-module). The complexified form

\begin{align*}
\pi^*h\colon\pi^*E\otimes_{\mathcal O_{X_{\mathbb C}}}\pi^*E&\to\mathcal O_{X_{\mathbb C}}\\
s\otimes t&\mapsto\pi^*h(s^{1,0},t^{0,1}),
\end{align*}

which for $s,t\in E$ has the value $\tfrac12(h(s,t)+i.h(s,J(t)))$, defines a @{term:def:calculus-hermitian-module/hermitian} $\mathcal O_{X_{\mathbb C}}$-module (@def:calculus-hermitian-metric): the pairing
$$
h_{\mathbb C}\colon E^{1,0}\otimes_{\mathcal O_{X_{\mathbb C}}}\overline{E^{1,0}}\to\mathcal O_{X_{\mathbb C}},\qquad a\otimes\overline b\mapsto\pi^*h(a,\tau^*b),
$$
is a @{term:def:calculus-hermitian-metric/hermitian} metric on $E^{1,0}$ (@rmk:calculus-eigensheaves). Under $\eta\colon E_J\to E^{1,0}$ it is the @{term:def:calculus-hermitian-metric/hermitian} metric $s\otimes\overline t\mapsto\tfrac12(h(s,t)+i.h(s,J(t)))$ on $E_J$.
:::

::: {.proof proves="prop:calculus-hermitian-complexification"}
For $s,t\in E$, $s^{1,0}=\tfrac12(s-i.J(s))$ and $t^{0,1}=\tfrac12(t+i.J(t))$, so
$$
\pi^*h(s^{1,0},t^{0,1})=\tfrac14\qty{h(s,t)+h(J(s),J(t))+i.h(s,J(t))-i.h(J(s),t)}.
$$
Compatibility gives $h(J(s),J(t))=h(s,t)$ and $h(J(s),t)=h(J^2(s),J(t))=-h(s,J(t))$, which is the stated value.

The map $\overline b\mapsto\tau^*b$ is an @{term:def:isomorphism-of-objects/isomorphism} of $\mathcal O_{X_{\mathbb C}}$-modules $\overline{E^{1,0}}\to E^{0,1}$, so $h_{\mathbb C}$ is linear over $\mathcal O_{X_{\mathbb C}}$. Since $\pi^*h$ is the $\mathbb C$-bilinear extension of the @{term:def:form-axioms} $h$, $\overline{\pi^*h(b,\tau^*a)}=\pi^*h(\tau^*b,a)=\pi^*h(a,\tau^*b)$, which is the condition $h_1=\tau^*h_2$ (@rmk:calculus-hermitian-pullback). For $s\in E$, $h(s,J(s))=h(J(s),J^2(s))=-h(s,J(s))$, so $h_{\mathbb C}(\eta(s)\otimes\overline{\eta(s)})=\tfrac12h(s,s)$, which is positive at each point where $s$ is not zero in the @{term:def:finite-locally-free-module/fiber}. $\square$
:::

::: {.remark #rmk:calculus-hermitian-pullback title="The pullback of $h_2$ along $\tau$"}
The [pullback]{.other-sense} of $h_2$ along $\tau$ (@def:calculus-hermitian-metric) is given by

\begin{align*}
\tau^*h_2
&\in\tau^*\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\overline E,\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(E,\mathcal O_{X_{\mathbb C}}))\\
&\cong\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\tau^*\overline E,\tau^*\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(E,\mathcal O_{X_{\mathbb C}}))\\
&\cong\operatorname{Hom}_{\tau^*\mathcal O_{X_{\mathbb C}}}(E,\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\tau^*E,\tau^*\mathcal O_{X_{\mathbb C}}))\\
&\cong\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(E,\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\overline E,\mathcal O_{X_{\mathbb C}})),
\end{align*}

where we've used that $\tau^*\mathcal O_{X_{\mathbb C}}=\tau^*\pi^*\mathcal O_X=\pi^*\mathcal O_X=\mathcal O_{X_{\mathbb C}}$, since $\pi\circ\tau=\pi$, and for any $\mathcal O_{X_{\mathbb C}}$-modules $A,B$, we have $\tau^*\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(A,B)\cong\operatorname{Hom}_{\mathcal O_{X_{\mathbb C}}}(\tau^*A,\tau^*B)$.

Concretely, the condition $h_1=\tau^*h_2$ enforces
$$
h(s\otimes t)=\tau_{\mathcal O_{X_{\mathbb C}}}(h(\tau_E^{-1}(t)\otimes\tau_E(s)))\qquad\forall s\in E_J,\ t\in\overline{E_J},
$$
with $\tau_E$ as in @def:calculus-conjugate, which on @{term:def:finite-locally-free-module/fibers} reduces to the identity for @{term:def:calculus-hermitian-metric/hermitian} forms
$$
h(s,\overline t)=\overline{h(t,\overline s)}\qquad\forall s\in E,\ \overline t\in\overline E.
$$
Similarly, the @{term:def:calculus-hermitian-metric/positive-definite} condition enforces $h(s,\overline s)>0$ for all nonzero $s$ in a @{term:def:finite-locally-free-module/fiber} of $E_J$. Thus $h$ induces a @{term:def:calculus-hermitian-metric/hermitian} form on each @{term:def:finite-locally-free-module/fiber}
$$
h_x\colon E(x)\otimes_{\kappa(x)}\overline{E(x)}\to\kappa(x)
$$
for all @{term:def:closed-subset/closed} points $x\in X_{\mathbb C}$.
:::

## Hermitian connections {#sec-calculus-hermitian-connections}

::: {.definition #def:calculus-hermitian-connection title="Hermitian connections" defines="Hermitian connection; Hermitian connections"}
Let $(E,J^E,h)$ be a @{term:def:calculus-hermitian-module/hermitian} $\mathcal O_X$-module (@def:calculus-hermitian-module) over an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J)$. A real @{term:def:calculus-connection} $\nabla$ on $E$ is a @{term:def:calculus-hermitian-connection} if it [preserves]{.other-sense} both the complex structure and the real metric (@def:calculus-metric-connection):
$$
\nabla\circ J^E=(1\otimes J^E)\circ\nabla,\qquad\tilde\nabla(h)=0.
$$
Equivalently, in the setting of @conv:calculus-complex-setting it is a complex @{term:def:calculus-connection} on $E_J$ preserving the complex @{term:def:calculus-hermitian-metric/hermitian} metric of @prop:calculus-hermitian-complexification [@Kob14, Sections 1.1 and 1.4]. Indeed, the first equality is equivalent to the complex Leibniz rule (@rmk:calculus-compatible-holomorphic). For such a @{term:def:calculus-connection}, preservation of $h$ implies preservation of the form $(s,t)\mapsto h(s,J^Et)$ by the Leibniz rule and preservation of $J^E$. Therefore it [preserves]{.other-sense} $\tfrac12(h(s,t)+i.h(s,J^Et))$. Conversely, taking the real part of the metric compatibility equation for this complex metric gives compatibility with $\tfrac12h$, hence with $h$.
:::

::: {.definition #def:calculus-chern-connection title="Chern connection of a Hermitian holomorphic bundle" defines="Chern connection; nabla-ch|$\nabla_{Ch}$"}
Let $(E,J^E,\bar\partial_E)$ be the underlying smooth module of a holomorphic vector bundle on a complex manifold, with compatible positive-definite real metric $h$. A @{term:def:calculus-chern-connection} on $E$ is a real @{term:def:calculus-connection} $\nabla_{Ch}$ satisfying
$$
\nabla_{Ch}\circ J^E=(1\otimes J^E)\circ\nabla_{Ch},\qquad
\tilde\nabla_{Ch}(h)=0,\qquad
\nabla_{Ch}^{0,1}=\bar\partial_E.
$$
:::

::: {.remark #rmk:calculus-chern-connection title="Existence and uniqueness of the Chern connection"}
The @{term:def:calculus-chern-connection} exists and is unique. By @def:calculus-hermitian-connection and @rmk:calculus-compatible-holomorphic the three conditions in @def:calculus-chern-connection are precisely the conditions of the existence and uniqueness theorem for complex @{term:def:calculus-connection/connections} on @{term:def:calculus-hermitian-metric/hermitian} holomorphic vector bundles [@Huy05, Proposition 4.2.14; @Kob14, Proposition 1.4.9].
:::

::: {.example #ex:calculus-real-metric-not-chern title="Real metric connections with the same $(0,1)$ projection"}
On a complex disc with $z=x+iy$, let $E$ be the trivial holomorphic bundle of @{term:def:finite-locally-free-module/rank} two, $J^E(s)=is$, and $h(s,t)=\operatorname{Re}(s_1\overline{t_1}+s_2\overline{t_2})$. Define the real-linear endomorphism $B(s_1,s_2)=(\overline{s_2},-\overline{s_1})$. It satisfies $BJ^E=-J^EB$ and $B^2=-1$. It [preserves]{.other-sense} the @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}, so $B^t=B^{-1}=-B$, and $(J^EB)^t=BJ^E=-J^EB$. Thus the distinct real @{term:def:calculus-connection/connections}
$$
\nabla_0=d,\qquad \nabla_1=d+dx\otimes B+dy\otimes J^EB
$$
both preserve $h$. Under the identification of @{term:def:codomain-of-a-map/targets} in @def:calculus-compatible-holomorphic, $(\nabla_1-\nabla_0)(s)=dz\otimes Bs$, so both $(0,1)$ projections equal $\bar\partial_E$ on every smooth section. But $\nabla_1$ does not preserve $J^E$, since $B$ anticommutes with it and is nonzero. Therefore only $\nabla_0$ is a @{term:def:calculus-hermitian-connection}. Likewise the $(0,1)$ projection of $d+dx\otimes B$ is $\bar\partial_E+\tfrac12d\bar z\otimes B$, which is not complex-linear.
:::

## Hermitian schemes {#sec-calculus-hermitian-metrics-on-schemes}

::: {.definition #def:calculus-almost-hermitian title="Hermitian schemes" defines="Hermitian metric on a scheme; almost Hermitian scheme; Hermitian scheme; hermitian-metric-on-x|Hermitian metric on $X$"}
Let $(X,J)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme}. A @{term:def:calculus-almost-hermitian/hermitian-metric-on-x} is a @{term:def:calculus-hermitian-metric/hermitian} metric $h$ (@def:calculus-hermitian-metric) on the $\mathcal O_{X_{\mathbb C}}$-module $E=\mathcal T^{1,0}_{X_{\mathbb C}}$ (@def:calculus-types). The triple $(X,h,J)$ is an @{term:def:calculus-almost-hermitian/almost-hermitian-scheme}, and if $J$ is @{term:def:calculus-integrable/integrable}, we say $X$ is a @{term:def:calculus-almost-hermitian/hermitian-scheme}.
:::

::: {.definition #def:calculus-symplectic title="Symplectic forms and symplectic schemes" defines="symplectic form on an $\mathcal O_X$-module; closed-2-form-on-a-scheme|closed $2$-form on a scheme; underlying-2-form|underlying $2$-form; symplectic form on a scheme; symplectic scheme; symplectic form; closed-2-form-on-x|closed $2$-form on $X$; symplectic-form-on-x|symplectic form on $X$; closed"}
Let $E$ be an $\mathcal O_X$-module. A @{term:def:calculus-symplectic/symplectic-form} on $E$ is a @{term:def:skew-symmetric-form/skew-symmetric} bilinear form
$$
\omega\in\operatorname{Hom}_{\mathcal O_X}(E\wedge E,\mathcal O_X)
$$
which induces a @{term:def:calculus-real-positivity/nondegenerate} form on the @{term:def:finite-locally-free-module/fiber} $E(x)$ for all @{term:def:closed-subset/closed} points $x\in X$, as in @def:calculus-metric-module.

A @{term:def:calculus-symplectic/closed-2-form-on-x} is a class
$$
\omega\in H^2(X,\sigma_{\geq2}\Omega^\bullet_X),
$$
where $\sigma_{\geq2}\Omega^\bullet_X$ is the truncation $\Omega^2_X\xrightarrow{d}\Omega^3_X\xrightarrow{d}\cdots$ of the de Rham complex (@def:calculus-de-rham), with $\Omega^2_X$ in @{term:def:graded-object/degree} $2$ [@stacks-0118, Section 12.15; @stacks-0FM8, Definition 50.7.1]. The @{term:def:calculus-symplectic/underlying-2-form} of $\omega$ is its @{term:def:codomain-of-a-map/image} under the map
$$
H^2(X,\sigma_{\geq2}\Omega^\bullet_X)\to H^0(X,\Omega^2_X)
$$
induced by the quotient $\sigma_{\geq2}\Omega^\bullet_X\to\Omega^2_X[-2]$ by $\sigma_{\geq3}\Omega^\bullet_X$.

A @{term:def:calculus-symplectic/symplectic-form-on-x} is a @{term:def:calculus-symplectic/closed} $2$-form $\omega$ on $X$ whose underlying $2$-form is @{term:def:calculus-real-positivity/nondegenerate}: the map $\omega_1\colon\mathcal T_X\to\Omega_X$, $v\mapsto\omega(v,-)$, is an @{term:def:isomorphism-of-objects/isomorphism}. Then $(X,\omega)$ is a @{term:def:calculus-symplectic/symplectic-scheme}. For a smooth @{term:def:scheme-as-lrs/scheme} over a field of @{term:def:characteristic-of-field/characteristic} zero this is the case $n=0$ of an $n$-shifted symplectic structure [@PTVV11, Definition 1.18]; the classical form of the definition is in @rmk:calculus-symplectic-classical.
:::

::: {.remark #rmk:calculus-symplectic-classical title="Closed $2$-forms and the condition $d\omega=0$"}
The complex $\sigma_{\geq2}\Omega^\bullet_X$ is zero in @{term:def:graded-object/degrees} less than $2$, and its cohomology sheaf in @{term:def:graded-object/degree} $2$ is $\Omega^{2,cl}_X:=\ker(d\colon\Omega^2_X\to\Omega^3_X)$. Hence
$$
H^2(X,\sigma_{\geq2}\Omega^\bullet_X)=H^0(X,\Omega^{2,cl}_X),
$$
and the map to the underlying $2$-form is the inclusion of the $2$-forms $\omega\in\Omega^2_X$ with $d\omega=0$. A @{term:def:calculus-symplectic/symplectic-form} on $X$ (@def:calculus-symplectic) is thus a $2$-form $\omega$ such that

1. $d\omega=0$, and
2. $\omega_1\colon\mathcal T_X\to\Omega_X$ is an @{term:def:isomorphism-of-objects/isomorphism}.

For $X$ as in @prop:calculus-metric-perfect, condition (2) holds if and only if $\omega$ is a @{term:def:calculus-symplectic/symplectic-form} on the $\mathcal O_X$-module $\mathcal T_X$ (@prop:calculus-metric-perfect). For a smooth @{term:def:scheme-as-lrs/scheme} this is the @{term:def:calculus-symplectic/symplectic-form} of [@PTVV11, Introduction], and for a @{term:def:smooth-manifold/smooth-manifold} it is the @{term:def:calculus-symplectic/symplectic-form} of [@Huy05, Exercise 3.1.13].
:::

::: {.definition #def:calculus-shifted-symplectic title="Closed forms on a derived stack and shifted symplectic structures" defines="$n$-shifted symplectic structure; closed"}
Let $k$ be a noetherian ring of residual @{term:def:characteristic-of-field/characteristic} zero, let $F$ be a derived Artin stack that is @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} over $k$, and let $n\in\mathbb Z$. There is a space $\mathcal A^{2,cl}(F,n)$ of @{term:def:calculus-shifted-symplectic/closed} $2$-forms of @{term:def:graded-object/degree} $n$ on $F$, with a map to the space $\mathcal A^2(F,n)$ of $2$-forms of @{term:def:graded-object/degree} $n$ [@PTVV11, Definitions 1.8 and 1.12]. For $F=\operatorname{Spec}A$ affine, the homotopy @{term:def:fiber-over-point/fiber} of this map at a $2$-form is its space of keys [@PTVV11, Definition 1.10]. The map is in general not the inclusion of a union of connected components, so a @{term:def:calculus-shifted-symplectic/closed} $2$-form is a $2$-form together with a key, and "@{term:def:calculus-shifted-symplectic/closed}" is not a property of a $2$-form. An @{term:def:calculus-shifted-symplectic} on $F$ is a @{term:def:calculus-shifted-symplectic/closed} $2$-form of @{term:def:graded-object/degree} $n$ whose underlying $2$-form induces an @{term:def:isomorphism-of-objects/isomorphism} $T_F\to L_F[n]$ from the @{term:def:dualizable-object/dual} of the cotangent complex $L_F$ to its shift [@PTVV11, Definition 1.18]. For a smooth @{term:def:scheme-as-lrs/scheme} $X$ over $k$,
$$
\mathcal A^{2,cl}(X,n)\simeq|R\Gamma(X,\Omega^{\geq2}_{X/k})[n]|,
$$
with $\Omega^2_{X/k}$ in @{term:def:graded-object/degree} $0$. So $\mathcal A^{2,cl}(X,0)$ is the discrete set $H^0(X,\Omega^{2,cl}_{X/k})$, and the key of a $2$-form with $d\omega=0$ is unique [@PTVV11, §1.2, "Smooth schemes"]. For this $X$, $L_X=\Omega_{X/k}$ and $T_X=\mathcal T_{X/k}$ are @{term:def:finite-locally-free-module/finite-locally-free} sheaves in @{term:def:graded-object/degree} $0$, so an @{term:def:isomorphism-of-objects/isomorphism} $T_X\to L_X[n]$ with $n\neq0$ exists only where both are zero. Hence a smooth @{term:def:scheme-as-lrs/scheme} of positive dimension at each point has no $n$-shifted symplectic structure for $n\neq0$ [@PTVV11, Introduction].
:::

::: {.definition #def:calculus-kahler-form title="The fundamental two-form of a compatible metric" defines="Kähler form; omega-of-an-almost-hermitian-scheme|$\omega$ of an almost Hermitian scheme; kahler-forms|Kähler forms"}
Suppose $(X,g,J)$ is a @{term:def:calculus-metric-module/riemannian-scheme} with an @{term:def:calculus-module-complex-structure/almost-complex-structure}, and let $g$ be @{term:def:calculus-real-positivity/symmetric}. If $g$ is compatible with $J$ (@rmk:calculus-hermitian-three), we call the following form the @{term:def:calculus-kahler-form} associated with $g$ and $J$:
$$
\omega(u,v):=g(J(u),v).
$$
:::

::: {.remark #rmk:calculus-hermitian-riemannian-symplectic title="The Riemannian metric and the Kähler form of an almost Hermitian scheme"}
Compatibility gives $g(Ju,v)=-g(u,Jv)$ and $g(u,v)=\omega(u,Jv)$. Thus the @{term:def:calculus-kahler-form} is @{term:def:skew-symmetric-form/skew-symmetric} and @{term:def:calculus-real-positivity/nondegenerate}. It is a @{term:def:calculus-symplectic/symplectic-form} on the module $\mathcal T_X$ (@def:calculus-symplectic). We obtain a complex-valued @{term:def:calculus-sesquilinear} on $(\mathcal T_X,J)$ by
$$
h(u,v):=g(u,v)-i\omega(u,v)=g(u,v)-i\,g(J(u),v)=g(u,v)+i\,g(u,J(v)).
$$
Indeed $h(Ju,v)=ih(u,v)$ and $h(u,Jv)=-ih(u,v)$. We recover $g$ and $\omega$ from $h$ by
$$
g=\operatorname{Re}(h)=\tfrac12(h+\overline h),\qquad\omega=-\operatorname{Im}(h)=\tfrac i2(h-\overline h),
$$
and all of $g,\omega,h$ are compatible with $J$. If $g$ is @{term:def:calculus-real-positivity/positive-definite} (@def:calculus-real-positivity), this determines an @{term:def:calculus-almost-hermitian/almost-hermitian-scheme} $(X,h,J)$ (@def:calculus-almost-hermitian): under $\eta\colon(\mathcal T_X,J)\to\mathcal T^{1,0}_{X_{\mathbb C}}$ (@rmk:calculus-eigensheaves), $h$ is a @{term:def:calculus-hermitian-metric/hermitian} metric on $\mathcal T^{1,0}_{X_{\mathbb C}}$, twice the metric of @prop:calculus-hermitian-complexification [@Huy05, Lemmas 1.2.15 and 1.2.17].

Conversely, given an @{term:def:calculus-almost-hermitian/almost-hermitian-scheme} $(X,h,J)$, write $h(u,v):=h(\eta(u)\otimes\overline{\eta(v)})$ for $u,v\in\mathcal T_X$. One can define a compatible Riemannian metric $g=\operatorname{Re}(h)$ and a compatible @{term:def:calculus-real-positivity/nondegenerate} $(1,1)$-form $\omega=-\operatorname{Im}(h)$. Thus $(X,h,J)$ gives rise to a @{term:def:calculus-metric-module/riemannian-scheme} $(X,g)$ with Levi-Civita @{term:def:calculus-connection} $\nabla_{LC}$ (@thm:calculus-levi-civita), as well as a @{term:def:calculus-symplectic/symplectic-form} $\omega$ on $\mathcal T_X$. The pair $(X,\omega)$ is a @{term:def:calculus-symplectic/symplectic-scheme} if and only if $d\omega=0$ (@rmk:calculus-symplectic-classical), that is, if and only if $(X,h,J)$ is almost Kähler (@def:calculus-kahler).

Finally, any @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J)$ with a @{term:def:calculus-real-positivity/positive-definite} @{term:def:calculus-real-positivity/symmetric} Riemannian metric $g$ admits a metric $\tilde g$ which is compatible with $J$ by averaging:
$$
\tilde g(u,v):=\tfrac12(g(u,v)+g(J(u),J(v))).
$$
:::
