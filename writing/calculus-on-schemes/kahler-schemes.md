# Kähler schemes {#sec-calculus-kahler-schemes}

The @{term:def:scheme-as-lrs/scheme} $X$ and its complexification are as in @conv:calculus-complex-setting. For an $\mathcal O_X$-module $E$ with @{term:def:calculus-connection} $\nabla$, the @{term:cons:calculus-induced-connections/induced-connections} $\tilde\nabla$ on $\operatorname{End}_{\mathcal O_X}(E)$ and on $(E\otimes_{\mathcal O_X}E)^\vee$ are as in @cons:calculus-induced-connections:

\begin{align*}
(\tilde\nabla_vF)(s)&=\nabla_v(F(s))-F(\nabla_v(s)),\\
(\tilde\nabla_v\omega)(s,t)&=\partial_v(\omega(s,t))-\omega(\nabla_v(s),t)-\omega(s,\nabla_v(t)).
\end{align*}


## Kähler structures on modules {#sec-calculus-kahler-structures}

::: {.definition #def:calculus-kahler-structure title="Kähler structures" defines="Kähler structure on an $\mathcal O_X$-module with connection; almost complex Riemannian scheme; kahler-structure|Kähler structure"}
Let $(X,J,g)$ be an @{term:def:calculus-kahler-structure/almost-complex-riemannian-scheme}, an @{term:def:calculus-module-complex-structure/almost-complex-scheme} with a Riemannian metric $g$ (@def:calculus-metric-module), and let $(E,\nabla^E,J^E)$ be an $\mathcal O_X$-module with @{term:def:calculus-connection} and a complex structure. We say $E$ admits a @{term:def:calculus-kahler-structure/kahler-structure} if
$$
\tilde\nabla^E(J^E)=0,\qquad\text{that is,}\qquad\nabla^E\circ J^E=(1\otimes J^E)\circ\nabla^E.
$$
For a smooth vector bundle this is equivalent to invariance of $J^E$ under @{term:def:calculus-connection/parallel-transport}. Indeed $\nabla_{\dot\gamma}(J^Es)=(\tilde\nabla_{\dot\gamma}^EJ^E)s$ along a @{term:def:calculus-horizontal-section/parallel} section $s$, and initial values of $s$ and velocities of $\gamma$ can be prescribed freely.
:::

::: {.remark #rmk:calculus-kahler-skew-form title="Kähler structures and skew-symmetric forms"}
A complex $\mathcal O_X$-module $(E,J^E)$ can admit a @{term:def:skew-symmetric-form/skew-symmetric} bilinear form
$$
\omega\in\operatorname{Hom}_{\mathcal O_X}(E\wedge E,\mathcal O_X)
$$
which is compatible with $J^E$, so $\omega(J^E(s),J^E(t))=\omega(s,t)$ for all $s,t\in E$, and such that $g(s,t):=\omega(s,J^E(t))$ defines a Riemannian metric on $E$. Then $g(t,s)=\omega(t,J^E(s))=-\omega(J^E(s),t)=\omega(s,J^E(t))=g(s,t)$. If $g$ is @{term:def:calculus-real-positivity/positive-definite}, $h:=g-i\omega$ is a @{term:def:calculus-hermitian-metric/hermitian} metric, by the formulas of @rmk:calculus-hermitian-riemannian-symplectic [@Huy05, Lemma 1.2.15].

Let $E$ be @{term:def:finite-locally-free-module/finite-locally-free} and let $\nabla^E$ be compatible with $g$ (@def:calculus-metric-connection). Then $E$ admits a @{term:def:calculus-kahler-structure/kahler-structure} if and only if $\tilde\nabla^E(\omega)=0$. Indeed $\omega(s,t)=g(J^E(s),t)$, so
$$
(\tilde\nabla^E_v\omega)(s,t)=g((\tilde\nabla^E_vJ^E)(s),t),
$$
and $g_1\colon E\to E^\vee$ is @{term:def:injective-map/injective} (@prop:calculus-metric-perfect).
:::

## Kähler schemes {#sec-calculus-kahler-definition}

::: {.definition #def:calculus-kahler title="Kähler schemes" defines="almost Kähler scheme; kahler-scheme|Kähler scheme"}
An @{term:def:calculus-almost-hermitian/almost-hermitian-scheme} $(X,h,J)$ (@def:calculus-almost-hermitian) is an @{term:def:calculus-kahler} if the associated @{term:def:calculus-kahler-form} $\omega$ (@rmk:calculus-hermitian-riemannian-symplectic) is @{term:def:calculus-symplectic/closed}, i.e. $d\omega=0$, and thus $\omega$ is a @{term:def:calculus-symplectic/symplectic-form} on $X$ (@def:calculus-symplectic, @rmk:calculus-symplectic-classical).

An @{term:def:calculus-almost-hermitian/almost-hermitian-scheme} is a @{term:def:calculus-kahler/kahler-scheme} if any of the following equivalent conditions hold:

1. $X$ is both a @{term:def:calculus-almost-hermitian/hermitian-scheme} and an @{term:def:calculus-kahler}, i.e. $J$ is @{term:def:calculus-integrable/integrable} and $d\omega=0$,
2. $(\mathcal T_X,\nabla_{LC})$ admits a @{term:def:calculus-kahler-structure/kahler-structure}, i.e. $\tilde\nabla_{LC}(J)=0$,
3. $\tilde\nabla_{LC}(\omega)=0$,
4. $\nabla_{LC}\circ J=J\circ\nabla_{LC}$.

Here $\nabla_{LC}$ is the Levi-Civita @{term:def:calculus-connection} (@thm:calculus-levi-civita) of the @{term:def:calculus-metric-module/riemannian-scheme} $(X,g)$, $g=\operatorname{Re}(h)$. We write a @{term:def:calculus-kahler/kahler-scheme} as a tuple $(X,h,J)$.
:::

The four conditions are equivalent by @thm:calculus-kahler-equivalences.

::: {.lemma #lem:calculus-closed-form-torsion-free title="The exterior derivative of a 2-form and a torsion-free connection"}
Let $\nabla$ be a @{term:def:calculus-torsion/torsion-free-connection} on $X$ (@def:calculus-torsion) and let $\omega\in\Omega^2_X$. Then
$$
d\omega(u,v,w)=(\tilde\nabla_u\omega)(v,w)+(\tilde\nabla_v\omega)(w,u)+(\tilde\nabla_w\omega)(u,v)
$$
for @{term:def:calculus-tangent/vector-fields} $u,v,w$, where a $3$-form is evaluated by $(\gamma\wedge\beta)(u,v,w)=\gamma(u,v)\beta(w)+\gamma(v,w)\beta(u)+\gamma(w,u)\beta(v)$ for $\gamma\in\Omega^2_X$ and $\beta\in\Omega_X$.
:::

::: {.proof proves="lem:calculus-closed-form-torsion-free"}
Both sides are additive in $\omega$, and $\omega$ is locally a sum of forms $\alpha\wedge\beta$ with $\alpha,\beta\in\Omega_X$. For a one-form $\alpha$, the formula of @lem:calculus-bracket-lie and $[u,v]=\nabla_u(v)-\nabla_v(u)$ give $d\alpha(u,v)=(\tilde\nabla_u\alpha)(v)-(\tilde\nabla_v\alpha)(u)$. The left side for $\alpha\wedge\beta$ is $(d\alpha\wedge\beta-\alpha\wedge d\beta)(u,v,w)$ (@def:calculus-de-rham), and $\tilde\nabla_u(\alpha\wedge\beta)=\tilde\nabla_u\alpha\wedge\beta+\alpha\wedge\tilde\nabla_u\beta$ (@cons:calculus-induced-connections). Expanding both sides gives the same twelve terms. $\square$
:::

::: {.theorem #thm:calculus-kahler-equivalences title="The conditions that define a Kähler scheme are equivalent"}
Let $(X,h,J)$ be an @{term:def:calculus-almost-hermitian/almost-hermitian-scheme}, with $g=\operatorname{Re}(h)$, $\omega=-\operatorname{Im}(h)$ and $\nabla:=\nabla_{LC}$ as in @rmk:calculus-hermitian-riemannian-symplectic. For @{term:def:calculus-tangent/vector-fields} $u,v,w\in\mathcal T_X$,
$$
2g((\tilde\nabla_uJ)(v),w)=d\omega(u,v,w)-d\omega(u,J(v),J(w))+g(N_J(v,w),J(u)),
$$
with $N_J$ as in @lem:calculus-nijenhuis. The four conditions of @def:calculus-kahler are equivalent.
:::

::: {.proof proves="thm:calculus-kahler-equivalences"}
Set $A(u,v,w):=g((\tilde\nabla_uJ)(v),w)$. Since $\nabla$ is compatible with $g$ and $\omega(v,w)=g(J(v),w)$,
$$
(\tilde\nabla_u\omega)(v,w)=A(u,v,w).
$$
The map $g_1\colon\mathcal T_X\to\mathcal T_X^\vee$ is @{term:def:injective-map/injective} (@prop:calculus-metric-perfect), so (2) and (3) are equivalent, and (2) and (4) are equivalent by the formula for $\tilde\nabla$ on $\operatorname{End}_{\mathcal O_X}(\mathcal T_X)$.

The form $\tilde\nabla_u\omega$ is @{term:def:skew-symmetric-form/skew-symmetric}, so $A(u,v,w)=-A(u,w,v)$. Applying $\tilde\nabla_u$ to $J^2=-\operatorname{id}$ gives $(\tilde\nabla_uJ)\circ J=-J\circ(\tilde\nabla_uJ)$, and $g(J(x),J(y))=g(x,y)$, so $A(u,J(v),J(w))=-A(u,v,w)$ and $A(u,v,J(w))=A(u,J(v),w)$. By @lem:calculus-closed-form-torsion-free,
$$
d\omega(u,v,w)=A(u,v,w)+A(v,w,u)+A(w,u,v).
$$
Since $\nabla$ is @{term:def:calculus-torsion/torsion-free}, each @{term:def:calculus-bracket/bracket} in $N_J(v,w)$ is a difference of @{term:def:calculus-covariant-derivative/covariant-derivatives}, and with $\nabla_x(J(y))=(\tilde\nabla_xJ)(y)+J(\nabla_x(y))$ the terms without $\tilde\nabla J$ cancel:
$$
N_J(v,w)=(\tilde\nabla_{J(v)}J)(w)-(\tilde\nabla_{J(w)}J)(v)+J((\tilde\nabla_wJ)(v))-J((\tilde\nabla_vJ)(w)).
$$
With $g(J(x),J(u))=g(x,u)$ and the three symmetries of $A$,
$$
g(N_J(v,w),J(u))=A(J(v),J(w),u)+A(J(w),u,J(v))-A(w,u,v)-A(v,w,u).
$$
On the other side,
$$
d\omega(u,v,w)-d\omega(u,J(v),J(w))=2A(u,v,w)+A(v,w,u)+A(w,u,v)-A(J(v),J(w),u)-A(J(w),u,J(v)).
$$
The sum of the last two displays is $2A(u,v,w)$, which is the stated identity.

If (2) holds, then $A=0$, so $d\omega=0$ and $N_J=0$; then $J$ is @{term:def:calculus-integrable/integrable} (@lem:calculus-nijenhuis), which is (1). If (1) holds, then $d\omega=0$ and $N_J=0$, so $2A=0$ by the identity. Since $2$ is [invertible]{.other-sense} in $\mathcal O_X$ and $g_1$ is @{term:def:injective-map/injective}, $\tilde\nabla_uJ=0$, which is (2). $\square$
:::

::: {.remark #rmk:calculus-kahler-scope title="The setting of the equivalence"}
The proof of @thm:calculus-kahler-equivalences does not use that $g$ is @{term:def:calculus-real-positivity/positive-definite}. For a Kähler manifold, the [equivalence]{.other-sense} of (1), (2) and (3) is [@Huy05, Proposition 4.A.8 and the four conditions after Proposition 4.A.9].
:::

## Primitive cohomology

::: {.definition #def:primitive-cohomology title="Primitive cohomology" defines="primitive cohomology; primitive-cohomology-of-a-kahler-manifold|primitive cohomology of a Kähler manifold; primitive"}
Let $X$ be a compact Kähler manifold (@def:calculus-kahler) of complex dimension $n$, and let $L\colon H^k(X,\mathbb R)\to H^{k+2}(X,\mathbb R)$ be the Lefschetz operator, cup product with the class of the @{term:def:calculus-kahler-form}. For $k\le n$ the @{term:def:primitive-cohomology} is
$$H^k(X,\mathbb R)_{\mathrm{prim}}=\operatorname{Ker}\qty{L^{n-k+1}\colon H^k(X,\mathbb R)\to H^{2n-k+2}(X,\mathbb R)}$$
[@Voi07a, §6.2.3]. For a smooth complex @{term:def:projective-variety} with a chosen embedding $j:X\hookrightarrow\PP^N$, one may take the Kähler class to be the hyperplane class $h=c_1(j^*\mathcal O_{\PP^N}(1))$. With this choice, for $n=2$ and $k=2$, @{term:def:primitive-cohomology} is the @{term:def:orthogonal-complement/orthogonal-complement} of $h$ for the intersection form.
:::
