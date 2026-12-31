# Holomorphic modules and connections {#sec-calculus-holomorphic-modules}

The @{term:def:scheme-as-lrs/scheme} $X$, its complexification $X_{\mathbb C}$ and the sheaves $\mathcal O_{X_{\mathbb C}}$, $\mathcal O^h_{X_{\mathbb C}}$ are as in @conv:calculus-complex-setting.

::: {.definition #def:calculus-holomorphic-module title="Holomorphic modules and sections" defines="holomorphic structure on a complex $\mathcal O_X$-module; holomorphic-o-x-module|holomorphic $\mathcal O_X$-module; holomorphic section; e-h|$E^h$; bar-partial-e|$\bar\partial_E$; holomorphic-structure-on-e|holomorphic structure on $E$; sheaf-of-holomorphic-sections-of-e|sheaf of holomorphic sections of $E$; holomorphic sections"}
Let $(X,J_X)$ be an @{term:def:calculus-module-complex-structure/almost-complex-scheme} and let $(E,J_E)$ be a complex $\mathcal O_X$-module (@def:calculus-module-complex-structure). A @{term:def:calculus-holomorphic-module/holomorphic-structure-on-e} is a $\mathbb C$-linear @{term:def:cells/morphism} of sheaves between $\mathcal O_{X_{\mathbb C}}$-modules
$$
\bar\partial_E\colon E_J\to\Omega^{0,1}_{X_{\mathbb C}}(E_J):=\Omega^{0,1}_{X_{\mathbb C}}\otimes_{\mathcal O_{X_{\mathbb C}}}E_J
$$
satisfying the Leibniz rule
$$
\bar\partial_E(f.s)=(\bar\partial(f)\otimes s)+f.\bar\partial_E(s)\qquad\forall f\in\mathcal O_{X_{\mathbb C}},\ s\in E_J
$$
and $\bar\partial_E^2=0$. Here $\bar\partial_E$ is extended to $\Omega^{0,1}_{X_{\mathbb C}}(E_J)\to\Omega^{0,2}_{X_{\mathbb C}}(E_J)$ by $\alpha\otimes s\mapsto\bar\partial(\alpha)\otimes s-\alpha\wedge\bar\partial_E(s)$, as in @def:calculus-exterior-connection, with $\bar\partial$ as in @def:calculus-types. We refer to $(E,J_E,\bar\partial_E)$ as a @{term:def:calculus-holomorphic-module/holomorphic-o-x-module}.

A smooth section $s\in E$ is said to be a @{term:def:calculus-holomorphic-module/holomorphic-section} if $\bar\partial_E(s)=0$. We write $E^h:=\ker(\bar\partial_E)$ for the @{term:def:calculus-holomorphic-module/sheaf-of-holomorphic-sections-of-e}, which is an $\mathcal O^h_{X_{\mathbb C}}$-module. For a complex vector bundle on a complex manifold, such an operator determines a holomorphic structure [@Huy05, Theorem 2.6.26].
:::

::: {.definition #def:calculus-holomorphic-cotangent title="Holomorphic tangent and cotangent sheaves" defines="holomorphic cotangent sheaf; holomorphic tangent sheaf"}
For $X$ as in @conv:calculus-complex-setting and $J$ @{term:def:calculus-integrable/integrable}, the @{term:def:calculus-holomorphic-cotangent/holomorphic-tangent-sheaf} consists of the @{term:def:calculus-holomorphic-module/holomorphic-sections} of $\mathcal T^{1,0}_{X_{\mathbb C}}$. A smooth section $\sum_j a_j\partial/\partial z_j$ of $\mathcal T^{1,0}_{X_{\mathbb C}}$ is a @{term:def:calculus-holomorphic-module/holomorphic-section} exactly when every $a_j$ is holomorphic in local holomorphic coordinates $z_1,\ldots,z_n$ [@Huy05, Definition 2.2.14, Example 2.2.20 and Proposition 2.6.4]. The @{term:def:calculus-holomorphic-cotangent}, the sheaf of holomorphic $1$-forms, is
$$
\ker\qty{\bar\partial\colon\Omega^{1,0}_{X_{\mathbb C}}\to\Omega^{1,1}_{X_{\mathbb C}}}.
$$
Indeed, $\bar\partial(\sum_j b_j\,dz_j)=\sum_j\bar\partial(b_j)\wedge dz_j$, which is zero exactly when every $b_j$ is holomorphic [@Huy05, Proposition 2.6.11].
:::

::: {.proposition #prop:calculus-holomorphic-module-integrable title="A holomorphic structure and the integrability of $J_X$"}
Let $(E,J_E,\bar\partial_E)$ be a holomorphic $\mathcal O_X$-module (@def:calculus-holomorphic-module) over an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J_X)$. Then
$$
(\bar\partial\bar\partial f)\otimes s=0\qquad\forall f\in\mathcal O_{X_{\mathbb C}},\ s\in E_J.
$$
If $E_J$ is @{term:def:finite-locally-free-module/finite-locally-free} of positive @{term:def:finite-locally-free-module/rank} on an open subset $U\subseteq X$, with $X$ as in @conv:calculus-complex-setting, then $J_X$ is @{term:def:calculus-integrable/integrable} on $U$.
:::

::: {.proof proves="prop:calculus-holomorphic-module-integrable"}
The extension of $\bar\partial_E$ satisfies $\bar\partial_E(f.\beta)=\bar\partial(f)\wedge\beta+f.\bar\partial_E(\beta)$ for $\beta\in\Omega^{0,1}_{X_{\mathbb C}}(E_J)$. Apply it to $\bar\partial_E(f.s)=\bar\partial(f)\otimes s+f.\bar\partial_E(s)$:
$$
\bar\partial_E^2(f.s)=(\bar\partial\bar\partial f)\otimes s-\bar\partial(f)\wedge\bar\partial_E(s)+\bar\partial(f)\wedge\bar\partial_E(s)+f.\bar\partial_E^2(s)=(\bar\partial\bar\partial f)\otimes s+f.\bar\partial_E^2(s).
$$
Both squares are zero. For $s$ in a local frame of $E_J$ this gives $\bar\partial\bar\partial f=0$ on $U$, and $J_X$ is @{term:def:calculus-integrable/integrable} on $U$ by @prop:calculus-integrable-criteria. $\square$
:::

::: {.definition #def:calculus-compatible-holomorphic title="Type decomposition and compatibility with a holomorphic structure" defines="$\nabla^{1,0}$; nabla-0-1|$\nabla^{0,1}$; connection compatible with the holomorphic structure"}
Let $\nabla$ be a real @{term:def:calculus-connection} (@def:calculus-connection, relative to $\mathbb R$) on a complex $\mathcal O_X$-module $(E,J_E)$ in the setting of @conv:calculus-complex-setting. Under the natural identification
$$
\Omega_X\otimes_{\mathcal O_X}E\cong\Omega_{X_{\mathbb C}}\otimes_{\mathcal O_{X_{\mathbb C}}}E_J,
$$
the splitting of $\Omega_{X_{\mathbb C}}$ (@def:calculus-types) gives
$$
\nabla=\nabla^{1,0}+\nabla^{0,1},\qquad\nabla^{1,0}\colon E_J\to\Omega^{1,0}_{X_{\mathbb C}}(E_J),\quad\nabla^{0,1}\colon E_J\to\Omega^{0,1}_{X_{\mathbb C}}(E_J).
$$

We call $\nabla$ a @{term:def:calculus-compatible-holomorphic/connection-compatible-with-the-holomorphic-structure} on $E$ (@def:calculus-holomorphic-module) if it [preserves]{.other-sense} $J_E$ and
$$
\nabla^{0,1}=\bar\partial_E.
$$
:::

::: {.remark #rmk:calculus-compatible-holomorphic title="Connections compatible with a holomorphic structure"}
The projections of @def:calculus-compatible-holomorphic are maps of sheaves of real vector spaces. They are the two complex-linear differential operators of a complex @{term:def:calculus-connection} precisely when $\nabla$ [preserves]{.other-sense} $J_E$:
$$
\nabla\circ J_E=(1\otimes J_E)\circ\nabla.
$$
Indeed, for real smooth functions $a,b$ and a section $s$, the real Leibniz rule then gives
$$
\nabla((a+ib)s)=da\otimes s+db\otimes J_Es+a\nabla s+b(1\otimes J_E)\nabla s
=d_{\mathbb C}(a+ib)\otimes s+(a+ib)\nabla s.
$$
Conversely the complex Leibniz rule applied to the constant $i$ gives preservation of $J_E$. Both projections commute with multiplication by $i$ on the @{term:def:codomain-of-a-map/target}, so projecting the complex Leibniz rule gives the Leibniz rules with $\partial$ and $\bar\partial$, respectively. If both projections are complex-linear, their sum [preserves]{.other-sense} $J_E$. This is the usual notion of a @{term:def:calculus-connection} on a complex vector bundle [@Kob14, Section 1.1, equation (1.1.1)].

For complex @{term:def:calculus-connection/connections} the equation $\nabla^{0,1}=\bar\partial_E$ alone is the condition of [@Huy05, Definition 4.2.12].
:::

::: {.definition #def:calculus-holomorphic-connection title="Holomorphic connections" defines="holomorphic connection; partial-e|$\partial_E$"}
Let $(E,J_E,\bar\partial_E)$ be a holomorphic $\mathcal O_X$-module (@def:calculus-holomorphic-module) over an @{term:def:calculus-module-complex-structure/almost-complex-scheme} $(X,J_X)$. A @{term:def:calculus-holomorphic-connection} on $E$ is a $\mathbb C$-linear @{term:def:cells/morphism} of sheaves between $\mathcal O^h_{X_{\mathbb C}}$-modules
$$
\partial_E\colon E^h\to\Omega^{1,0}_{X_{\mathbb C}}(E^h):=\Omega^{1,0}_{X_{\mathbb C}}\otimes_{\mathcal O^h_{X_{\mathbb C}}}E^h
$$
which satisfies the Leibniz rule
$$
\partial_E(f.s)=(\partial(f)\otimes s)+f.\partial_E(s)\qquad\forall f\in\mathcal O^h_{X_{\mathbb C}},\ s\in E^h.
$$
We write this as a tuple $(E,J_E,\partial_E,\bar\partial_E)$.
:::

::: {.remark #rmk:calculus-holomorphic-and-smooth-connections title="Holomorphic connections and $C^\infty_X$ connections"}
Given a holomorphic $\mathcal O_X$-module with @{term:def:calculus-connection} $(E,J_E,\bar\partial_E,\partial_E)$ (@def:calculus-holomorphic-connection), one can construct a $C^\infty_X$ @{term:def:calculus-connection} on $E$ by setting $\nabla:=\partial_E\oplus\bar\partial_E$. Here $\partial_E$ is extended to $\mathcal O_{X_{\mathbb C}}\otimes_{\mathcal O^h_{X_{\mathbb C}}}E^h$ by $\partial_E(f\otimes s):=\partial(f)\otimes s+f.\partial_E(s)$, and $\nabla$ is defined on $E_J$ when the multiplication $\mathcal O_{X_{\mathbb C}}\otimes_{\mathcal O^h_{X_{\mathbb C}}}E^h\to E_J$ is an @{term:def:isomorphism-of-objects/isomorphism}. For a complex vector bundle on a complex manifold it is one [@Huy05, Theorem 2.6.26].

Suppose $X$ is as in @conv:calculus-complex-setting, $J_X$ is @{term:def:calculus-integrable/integrable}, and $E_J$ is @{term:def:finite-locally-free-module/finite-locally-free}. The subcase of [@Huy05, Definition 4.2.17] is characterized by
$$
\partial_E(E^h)\subseteq\ker\qty{\bar\partial\colon\Omega^{1,0}_{X_{\mathbb C}}\to\Omega^{1,1}_{X_{\mathbb C}}}\otimes_{\mathcal O^h_{X_{\mathbb C}}}E^h.
$$
For a local holomorphic frame $e_a$, write $\partial_E(e_a)=\sum_b A_{ba}\otimes e_b$. The containment holds if and only if every smooth $(1,0)$-form $A_{ba}$ is holomorphic, equivalently $\bar\partial A_{ba}=0$ (@def:calculus-types). The Leibniz rule then makes $\partial_E$ a @{term:def:calculus-connection} with values in the sheaf of holomorphic $1$-forms tensored with $E^h$.

Conversely, let $(X,J_X)$ be a @{term:def:calculus-integrable/complex-scheme}, and let $\nabla$ be a @{term:def:calculus-flat/flat} $C^\infty_X$ @{term:def:calculus-connection} on an $\mathcal O_X$-module $E$ which admits a complex structure $J^E$ with $\nabla\circ J^E=(1\otimes J^E)\circ\nabla$. Setting $\bar\partial_E:=\nabla^{0,1}$ defines a holomorphic structure on $E$, and $\partial_E:=\nabla^{1,0}$ defines a @{term:def:calculus-holomorphic-connection} on $E$. The condition on $J^E$ gives the Leibniz rule of $\nabla^{0,1}$ for $f\in\mathcal O_{X_{\mathbb C}}$; since $d=\partial+\bar\partial$ (@prop:calculus-integrable-criteria), the component of $R_\nabla$ in $\Omega^{0,2}_{X_{\mathbb C}}(E_J)$ is $(\nabla^{0,1})^2$, which is zero.

In the smooth setting, let $s\in E^h$ and write $\nabla^{1,0}s=\sum_j dz_j\otimes s_j$ in local holomorphic coordinates. The $(1,1)$-component of $R_\nabla(s)=0$ and the graded Leibniz rule (@def:calculus-exterior-connection) give $0=\bar\partial_E(\nabla^{1,0}s)=-\sum_j dz_j\wedge\bar\partial_E(s_j)$, hence $\bar\partial_E(s_j)=0$ for each $j$. Thus $\partial_E(s)=\sum_j dz_j\otimes s_j$ takes values in the displayed tensor product with the sheaf of holomorphic $1$-forms. This argument uses local freeness of the cotangent sheaf and applies to arbitrary $E$.
:::

::: {.question #qst:calculus-holomorphic-module-generation title="Which holomorphic $\mathcal O_X$-modules are generated by their holomorphic sections?"}
Let $(E,J_E,\bar\partial_E)$ be a holomorphic $\mathcal O_X$-module (@def:calculus-holomorphic-module) over a @{term:def:calculus-integrable/complex-scheme}. For which $E$ is the multiplication
$$
\mathcal O_{X_{\mathbb C}}\otimes_{\mathcal O^h_{X_{\mathbb C}}}E^h\to E_J
$$
an @{term:def:isomorphism-of-objects/isomorphism}? It is one for a @{term:def:finite-locally-free-module/finite-locally-free} $E_J$ on a complex manifold [@Huy05, Theorem 2.6.26]. The construction $\nabla:=\partial_E\oplus\bar\partial_E$ of @rmk:calculus-holomorphic-and-smooth-connections uses it. What is the criterion for a quasicoherent $E_J$ that is not @{term:def:finite-locally-free-module/finite-locally-free}? [research#884](https://github.com/dzackgarza/research/issues/884).
:::
