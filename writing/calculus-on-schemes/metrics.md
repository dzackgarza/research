# Metrics on $\mathcal O_X$-modules and Riemannian schemes {#sec-calculus-metrics}

The @{term:def:scheme-as-lrs/scheme} $X$, its tangent sheaf $\mathcal T_{X/k}$ and its differentials are as in @conv:calculus-setting.

## Pairings and positivity {#sec-calculus-pairings}

::: {.definition #def:calculus-real-positivity title="Symmetric, positive and nondegenerate pairings" defines="positive semidefinite; positive-definite-at-p|positive definite at $p$; nondegenerate-at-p|nondegenerate at $p$; symmetric; positive-semi-definite-at-p|positive (semi)definite at $p$; positive-semi-definite|positive (semi)definite; nondegenerate; positive definite"}
Let $X/\operatorname{Spec}\mathbb R$ be a @{term:def:scheme-as-lrs/scheme} and let $E_1,E_2$ be $\mathcal O_X$-modules. A pairing $g\colon E_1\otimes_{\mathcal O_X}E_2\to\mathcal O_X$ induces two @{term:def:cells/morphisms} (see [@HK24, Definitions 3.1, 7.1 and 7.3])
$$
g_1\colon E_1\to\operatorname{Hom}_{\mathcal O_X}(E_2,\mathcal O_X),\qquad g_2\colon E_2\to\operatorname{Hom}_{\mathcal O_X}(E_1,\mathcal O_X),
$$
with $g_1(s)=g(s\otimes-)$ and $g_2(t)=g(-\otimes t)$. Setting $E=E_1=E_2$, we say a bilinear pairing
$$
g\colon E\otimes_{\mathcal O_X}E\to\mathcal O_X
$$
is @{term:def:calculus-real-positivity/symmetric} if $g_1=g_2$. Letting $p\colon\operatorname{Spec}\mathbb R\to X$ be an $\mathbb R$-point of $X$, we say $g$ is @{term:def:calculus-real-positivity/positive-semi-definite-at-p} if the induced @{term:def:calculus-real-positivity/symmetric} bilinear form on the finite-dimensional $\mathbb R$-module $p^*E$ is @{term:def:calculus-real-positivity/positive-semi-definite} (@def:definiteness). We say $g$ is @{term:def:calculus-real-positivity/positive-semi-definite} if it is @{term:def:calculus-real-positivity/positive-semi-definite} at every point $p$. We say that $g$ is @{term:def:calculus-real-positivity/nondegenerate-at-p} if the @{term:def:cells/morphism} $p^*E\to\operatorname{Hom}_{\mathbb R}(p^*E,p^*\mathcal O_X)$ induced by $p^*g$ is an @{term:def:isomorphism-of-objects/isomorphism}, and @{term:def:calculus-real-positivity/nondegenerate} if it is @{term:def:calculus-real-positivity/nondegenerate} at every point $p$.
:::

## Metrics and Riemannian schemes {#sec-calculus-riemannian-schemes}

::: {.definition #def:calculus-metric-module title="Metrics on $\mathcal O_X$-modules" defines="metric on an $\mathcal O_X$-module; metric-o-x-module|metric $\mathcal O_X$-module; Riemannian metric on a scheme; Riemannian scheme; riemannian-metric-on-e|(Riemannian) metric on $E$; riemannian-metric|(Riemannian) metric"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$ and $E$ an $\mathcal O_X$-module on $X$. A @{term:def:calculus-metric-module/riemannian-metric-on-e} is a @{term:def:cells/morphism} of $\mathcal O_X$-modules
$$
g\in\operatorname{Hom}_{\mathcal O_X}(E\otimes_{\mathcal O_X}E,\mathcal O_X)=(E\otimes_{\mathcal O_X}E)^\vee
$$
which induces a @{term:def:calculus-real-positivity/nondegenerate} bilinear form on @{term:def:finite-locally-free-module/fibers}
$$
g_x\colon E(x)\otimes_{\kappa(x)}E(x)\to\kappa(x)
$$
for all @{term:def:closed-subset/closed} points $x\in X$. We refer to $(E,g)$ as a @{term:def:calculus-metric-module/metric-o-x-module}. When $E$ is @{term:def:finite-locally-free-module/finite-locally-free}, $(E\otimes_{\mathcal O_X}E)^\vee\cong E^\vee\otimes_{\mathcal O_X}E^\vee$ (@rmk:calculus-duality), and $g$ is a section of $E^\vee\otimes_{\mathcal O_X}E^\vee$.

A @{term:def:calculus-metric-module/riemannian-metric} on a smooth @{term:def:scheme-as-lrs/scheme} $X/k$ is a metric $g$ on $E:=\mathcal T_{X/k}$. We call $(X,g)$ a @{term:def:calculus-metric-module/riemannian-scheme}.
:::

::: {.proposition #prop:calculus-metric-perfect title="A metric identifies a finite locally free module with its dual"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$, or a @{term:conv:calculus-manifold-as-scheme}. Let $E$ be a @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal O_X$-module and let $g\colon E\otimes_{\mathcal O_X}E\to\mathcal O_X$ be a pairing. The following are equivalent:

1. $g$ is a metric on $E$ (@def:calculus-metric-module);
2. $g_1\colon E\to E^\vee$ is an @{term:def:isomorphism-of-objects/isomorphism};
3. $g_2\colon E\to E^\vee$ is an @{term:def:isomorphism-of-objects/isomorphism};
4. $g_x$ is @{term:def:calculus-real-positivity/nondegenerate} at every point $x\in X$.
:::

::: {.proof proves="prop:calculus-metric-perfect"}
The statements are local. Let $U\subseteq X$ be open with a frame $e_1,\ldots,e_r$ of $E|_U$, and let $G:=(g(e_i\otimes e_j))$. In the frame and its @{term:def:dualizable-object/dual} frame, the matrices of $g_1$ and $g_2$ are $G$ and its transpose, and the matrix of $g_x$ in the @{term:def:codomain-of-a-map/images} of the $e_i$ is the @{term:def:codomain-of-a-map/image} $G(x)$ of $G$ in $\kappa(x)$. Thus $g_x$ is @{term:def:calculus-real-positivity/nondegenerate} if and only if $\det G(x)\neq0$. Each of $g_1|_U$, $g_2|_U$ is an @{term:def:isomorphism-of-objects/isomorphism} if and only if $\det G$ is a unit of $\mathcal O_X(U)$. A section of $\mathcal O_X$ is a unit if and only if its @{term:def:codomain-of-a-map/image} in each residue field is not zero, because the @{term:def:stalk/stalks} are local rings. So (2), (3) and (4) are equivalent, and (4) gives (1).

Assume (1), and let $Z\subseteq U$ be the @{term:def:closed-subset} where $\det G(x)=0$. On a manifold each point is @{term:def:closed-subset/closed}, so $Z=\emptyset$. Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$. It is locally of finite type over a field, so its underlying space is Jacobson [@stacks-02J6, Lemma 29.16.10]. Then $U$ is Jacobson, and a @{term:def:closed-subset/closed} point of $U$ is @{term:def:closed-subset/closed} in $X$ [@stacks-005X, Lemma 5.18.5]. If $Z\neq\emptyset$, then $Z$ contains a @{term:def:closed-subset/closed} point of $U$ [@stacks-005U, Definition 5.18.1]. At this @{term:def:closed-subset/closed} point of $X$ the form $g_x$ is @{term:def:definiteness}, which contradicts (1). Hence $Z=\emptyset$, which is (4). $\square$
:::

::: {.definition #def:calculus-isometric-endomorphism title="Endomorphisms compatible with metrics" defines="endomorphism compatible with a metric; compatible-with-g|compatible with $g$"}
Let $X$ be a @{term:def:scheme-as-lrs/scheme} and $F\in\operatorname{End}_{\mathcal O_X}(E)$ for $(E,g)$ a metric $\mathcal O_X$-module (@def:calculus-metric-module). We say $F$ is @{term:def:calculus-isometric-endomorphism/compatible-with-g} if
$$
g(F(s),F(t))=g(s,t)\qquad\forall s,t\in E,
$$
i.e. $F$ induces isometries on all @{term:def:finite-locally-free-module/fibers}. When $X$ is a smooth @{term:def:scheme-as-lrs/scheme} over $k$ or a @{term:def:smooth-manifold/smooth-manifold} and $E$ is @{term:def:finite-locally-free-module/finite-locally-free}, the two conditions are equivalent: for a local frame $e_i$, the functions $g(F(e_i),F(e_j))-g(e_i,e_j)$ are zero in each residue field, and a section of $\mathcal O_X$ with this property is zero because $X$ is reduced.
:::

## Metric connections {#sec-calculus-metric-connections}

::: {.definition #def:calculus-metric-connection title="Metric connections on schemes" defines="compatible with $g$; connection compatible with a metric; orthogonal connection; compatible-with-the-metric-g|compatible with the metric $g$; orthogonal"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} and let $(E,g)$ be a metric $\mathcal O_X$-module (@def:calculus-metric-module). We say a @{term:def:calculus-connection} $\nabla$ on $E$ is @{term:def:calculus-metric-connection/compatible-with-the-metric-g} on $E$ if
$$
\partial_v(g(s,t))=g(\nabla_v(s),t)+g(s,\nabla_v(t))\in\mathcal O_X\qquad\forall v\in\mathcal T_{X/k},\ \forall s,t\in E,
$$
noting that $g(s,t)\in\mathcal O_X$ and $\partial_v\colon\mathcal O_X\to\mathcal O_X$ is the @{term:def:calculus-derivation} associated to $v$. We also say that $\nabla$ is @{term:def:calculus-metric-connection/orthogonal} with respect to $g$. This can be abbreviated
$$
d(g(s,t))=g(\nabla(s),t)+g(s,\nabla(t))\in\Omega_X,
$$
which explicitly acts on vectors as
$$
d(g(s,t))(v)=g(\nabla_v(s),t)+g(s,\nabla_v(t))\in\mathcal O_X\qquad\forall v\in\mathcal T_{X/k}.
$$
This happens precisely if
$$
\tilde\nabla(g)=0,
$$
where $\tilde\nabla$ is the @{term:cons:calculus-induced-connections} on $(E\otimes_{\mathcal O_X}E)^\vee$: by the tensor and @{term:def:dualizable-object/dual} formulas, $(\tilde\nabla_vg)(s\otimes t)=\partial_v(g(s,t))-g(\nabla_v(s),t)-g(s,\nabla_v(t))$.
:::

## The Levi-Civita connection of a Riemannian scheme {#sec-calculus-levi-civita}

::: {.theorem #thm:calculus-levi-civita title="Levi-Civita connection"}
Let $(X,g)$ be a @{term:def:calculus-metric-module/riemannian-scheme} over a field $k$ in which $2$ is [invertible]{.other-sense}, or a @{term:conv:calculus-manifold-as-scheme} with a metric $g$ on $\mathcal T_{X/\mathbb R}$. Let $g$ be @{term:def:calculus-real-positivity/symmetric}, $g_1=g_2$. There exists a unique @{term:def:calculus-connection} $\nabla$ on $X$ (@def:calculus-connection-on-scheme) which is

1. @{term:def:calculus-torsion/torsion-free}:
$$
T_\nabla(u,v)=0\qquad\forall u,v\in\mathcal T_{X/k},\text{ and}
$$
2. compatible with $g$ (@def:calculus-metric-connection): letting $\tilde\nabla$ be the @{term:def:calculus-connection} on $\mathcal T_{X/k}^\vee\otimes\mathcal T_{X/k}^\vee$ induced by $\nabla$,
$$
\tilde\nabla(g)=0.
$$

This @{term:def:calculus-connection} is the Levi-Civita @{term:def:calculus-connection} $\nabla_{LC}$ of $(X,g)$. It is determined by the formula

\begin{align*}
2g(\nabla_uv,w)
&=\partial_u(g(v,w))+\partial_v(g(w,u))-\partial_w(g(u,v))\\
&\quad-g(u,[v,w])+g(v,[w,u])+g(w,[u,v]).
\end{align*}

For a Riemannian manifold this is [@Huy05, Theorem 4.A.3; @Ram04, Ch. 7, Thm. 4.7].
:::

::: {.proof proves="thm:calculus-levi-civita" title="Koszul formula"}
Let $K(u,v,w)$ denote the right-hand side. Expanding the @{term:def:calculus-bracket/brackets} (@lem:calculus-bracket-lie) and the derivatives, and using the symmetry of $g$, gives

\begin{align*}
K(u,v,f.w)&=f.K(u,v,w),\\
K(f.u,v,w)&=f.K(u,v,w),\\
K(u,f.v,w)&=f.K(u,v,w)+2\partial_u(f)g(v,w).
\end{align*}

Thus $K(u,v,-)/2$ is a section of $\mathcal T_{X/k}^\vee$. The map $g_1\colon\mathcal T_{X/k}\to\mathcal T_{X/k}^\vee$ is an @{term:def:isomorphism-of-objects/isomorphism} (@prop:calculus-metric-perfect), because $\mathcal T_{X/k}$ is @{term:def:finite-locally-free-module/finite-locally-free} (@prop:calculus-universal-differentials). Apply $g_1^{-1}$ to define $\nabla_uv$. The other two identities are the identities of @prop:calculus-covariant, so $\nabla$ is a @{term:def:calculus-connection}.

Subtracting $K(v,u,w)$ from $K(u,v,w)$ yields $2g([u,v],w)$. Adding $K(u,w,v)$ to $K(u,v,w)$ yields $2\partial_u(g(v,w))$. Since $g_1$ is @{term:def:injective-map/injective}, these give torsion-freeness and compatibility.

Conversely, let $\nabla$ be @{term:def:calculus-torsion/torsion-free} and compatible with $g$. Write compatibility for the triples $(u,v,w)$, $(v,w,u)$, and $(w,u,v)$. Add the first two equations and subtract the third; replacing differences of @{term:def:calculus-covariant-derivative/covariant-derivatives} by @{term:def:calculus-bracket/brackets} gives the displayed formula. Since $g_1$ is @{term:def:injective-map/injective}, the formula determines $\nabla_uv$. The local solutions therefore agree on overlaps. $\square$
:::
