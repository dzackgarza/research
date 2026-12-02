# Smooth manifolds as schemes {#sec-calculus-manifold-case}

::: {.remark #rmk:calculus-manifold-recovery title="The definitions on a smooth manifold" defines="affine connection; covariant derivative along a vector field; $\mathfrak X_X$; curvature of an affine connection; Riemannian metric on a smooth manifold; Riemannian manifold"}
Let $X$ be a smooth manifold, regarded as a scheme $(X,\mathcal O_X):=(X,C^\infty(X,\mathbb R))$ over $k=\mathbb R$ (@conv:calculus-manifold-as-scheme).

An *affine connection* on $X$ is a global section of a connection $\nabla$ on $\mathcal T_{X/\mathbb R}$ (@def:calculus-connection-on-scheme). Concretely, letting $\mathfrak X_X:=H^0(\mathcal T_{X/\mathbb R})$ be the $C^\infty(X,\mathbb R)$-module of global vector fields on $X$, this is a map

\begin{align*}
\nabla\colon\mathfrak X_X&\to\operatorname{End}_{\mathbb R}(\mathfrak X_X)\\
V&\mapsto\nabla_V
\end{align*}

which assigns every vector field $V\in\mathfrak X_X$ an $\mathbb R$-linear map $\nabla_V$, the *covariant derivative along $V$* (@def:calculus-covariant-derivative), satisfying

1. $C^\infty(X,\mathbb R)$-linearity: $\nabla_{f\cdot V+g\cdot W}=f\cdot\nabla_V+g\cdot\nabla_W$, and
2. the Leibniz rule: $\nabla_V(f\cdot W)=\partial_V(f)\cdot W+f\cdot\nabla_V(W)$

for all vector fields $V,W\in\mathfrak X_X$ and all smooth functions $f,g\in C^\infty(X,\mathbb R)$ (@prop:calculus-covariant). This is the affine connection of [@Car92, Chapter 2, Definition 2.1].

Let $X$ be a smooth manifold with an affine connection $\nabla$. The *curvature* $R_\nabla$ of $\nabla$ is a global section of the curvature (@def:calculus-curvature) and is determined by the formula

\begin{align*}
R_\nabla\colon\textstyle\bigwedge^2\mathfrak X_X&\to\operatorname{End}_{\mathbb R}(\mathfrak X_X)\\
(V,W)&\mapsto R_\nabla(V,W)=\nabla_V\circ\nabla_W-\nabla_W\circ\nabla_V-\nabla_{[V,W]}
\end{align*}

(@prop:calculus-curvature-formula), where we regard $\nabla_V,\nabla_W,\nabla_{[V,W]}\in\operatorname{End}_{\mathbb R}(\mathfrak X_X)$. Note that $R_\nabla\in\Omega^2(\operatorname{End}_{C^\infty(X,\mathbb R)}(\mathfrak X_X))$ (@prop:calculus-curvature-tensor).

A *Riemannian metric* on a smooth manifold $M$ is a global section of a metric $g$ on $\mathcal T_M$ (@def:calculus-metric-module) such that for every $x\in M$,
$$
g_x\colon\mathcal T_M(x)\otimes_{\mathbb R}\mathcal T_M(x)\to\mathbb R
$$
is a symmetric positive definite bilinear form on the tangent space at $x$, so $g_x\in\operatorname{Sym}^2(\mathcal T_M(x)^\vee)$ for every $x\in M$. A *Riemannian manifold* is a pair $(M,g)$ [@Car92, Chapter 1, Definition 2.1].

On every connected Riemannian manifold $(M,g)$, there exists a unique connection $\nabla$, the Levi-Civita connection, which is

1. torsion-free (@def:calculus-torsion): $T_\nabla(X,Y)=0$ for all $X,Y\in\mathfrak X_M$, and
2. compatible with $g$ (@def:calculus-metric-connection): letting $\tilde\nabla$ be the connection on $\mathcal T_M^\vee\otimes\mathcal T_M^\vee$ induced by $\nabla$, $\tilde\nabla(g)=0$.

@thm:calculus-levi-civita gives this connection on a Riemannian scheme, and the manifold $M$ does not have to be connected.

Each definition of this part, read on this scheme, is the notion of the same name on the manifold:

| Definition on the scheme $(X,C^\infty(X,\mathbb R))$ | Notion on the manifold $X$ | Reference |
| --- | --- | --- |
| connection on a finite locally free $E$ (@def:calculus-connection) | connection on a vector bundle | [@Huy05, Definition 4.2.1; @Ram04, Ch. 5, 1.4] |
| curvature $R_\nabla$ (@def:calculus-curvature) | curvature of a connection | [@Huy05, Definition 4.3.1] |
| torsion $T_\nabla$ (@def:calculus-torsion) | torsion of a connection on the tangent bundle | [@Huy05, Definition 4.A.1] |
| Levi-Civita connection (@thm:calculus-levi-civita) | Levi-Civita connection | [@Car92, Chapter 2, Theorem 3.6; @Huy05, Theorem 4.A.3] |
| almost complex scheme (@def:calculus-module-complex-structure) | almost complex manifold | [@Huy05, Definition 2.6.1] |
| complex scheme (@def:calculus-integrable) | complex manifold | [@Huy05, Theorem 2.6.19] |
| holomorphic $\mathcal O_X$-module with $E_J$ finite locally free (@def:calculus-holomorphic-module) | holomorphic vector bundle | [@Huy05, Theorem 2.6.26] |
| Hermitian $\mathcal O_X$-module (@def:calculus-hermitian-module) | Hermitian vector bundle | [@Huy05, Definition 4.1.1] |
| Hermitian connection (@def:calculus-hermitian-connection) and Chern connection (@rmk:calculus-chern-connection) | Hermitian connection and Chern connection | [@Huy05, Definition 4.2.9 and Proposition 4.2.14] |
| almost Hermitian scheme (@def:calculus-almost-hermitian) with its Kähler form | Hermitian structure with its fundamental form | [@Huy05, Definition 3.1.1] |
| symplectic scheme (@def:calculus-symplectic) | symplectic manifold | [@Huy05, Exercise 3.1.13] |
| Kähler scheme (@def:calculus-kahler) | Kähler manifold | [@Huy05, Definition 3.1.6] |

The curvature of [@Car92, Chapter 4, Definition 2.1] is $-R_\nabla$.

The notions of Riemannian geometry that are stated with curves and points are used in this volume as in the literature: sections parallel along a curve and parallel transport [@Car92, Chapter 2, Proposition 2.6], geodesics [@Car92, Chapter 3, Definition 2.1], sectional curvature [@Car92, Chapter 4, Definition 3.2], and the universal covers of the complete manifolds of constant sectional curvature [@Car92, Chapter 8, Theorem 4.1].
:::
