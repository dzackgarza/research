# Smooth manifolds as schemes {#sec-calculus-manifold-case}

::: {.remark #rmk:calculus-manifold-recovery title="The definitions on a smooth manifold"}
Let $X$ be a smooth manifold, regarded as a scheme $(X,\mathcal O_X):=(X,C^\infty(X,\mathbb R))$ over $k=\mathbb R$ (@conv:calculus-manifold-as-scheme). On this scheme, $\mathcal T_X$ is the sheaf of vector fields and $\Omega_X$ is the sheaf of $1$-forms (@prop:calculus-universal-differentials). Each definition of this part, read on this scheme, unfolds to the notion on the manifold in the table. Where the two are related by a theorem or by a construction of this part, the row names it:

| Definition on the scheme $(X,C^\infty(X,\mathbb R))$ | Notion on the manifold $X$ | Reference |
| --- | --- | --- |
| connection on a finite locally free $E$ (@def:calculus-connection) | connection on a vector bundle | [@Huy05, Definition 4.2.1; @Ram04, Ch. 5, 1.4] |
| connection on $X$ (@def:calculus-connection-on-scheme), on global vector fields (@prop:calculus-covariant) | affine connection | [@Car92, Chapter 2, Definition 2.1] |
| curvature $R_\nabla$ (@def:calculus-curvature) | curvature of a connection | [@Huy05, Definition 4.3.1] |
| torsion $T_\nabla$ (@def:calculus-torsion) | torsion of a connection on the tangent bundle | [@Huy05, Definition 4.A.1] |
| Riemannian scheme (@def:calculus-metric-module) whose metric is symmetric and positive definite (@def:calculus-real-positivity) | Riemannian manifold | [@Car92, Chapter 1, Definition 2.1] |
| Levi-Civita connection (@thm:calculus-levi-civita) | Levi-Civita connection | [@Car92, Chapter 2, Theorem 3.6; @Huy05, Theorem 4.A.3] |
| almost complex scheme (@def:calculus-module-complex-structure) | almost complex manifold | [@Huy05, Definition 2.6.1] |
| complex scheme (@def:calculus-integrable) | almost complex manifold with an integrable structure, which a complex structure induces by the Newlander–Nirenberg theorem | [@Huy05, Theorem 2.6.19] |
| holomorphic $\mathcal O_X$-module with $E_J$ finite locally free (@def:calculus-holomorphic-module) | holomorphic vector bundle | [@Huy05, Theorem 2.6.26] |
| Hermitian $\mathcal O_X$-module (@def:calculus-hermitian-module) | Hermitian vector bundle, with the Hermitian metric on $E_J$ of @prop:calculus-hermitian-complexification | [@Huy05, Definition 4.1.1] |
| Hermitian connection (@def:calculus-hermitian-connection) and Chern connection (@rmk:calculus-chern-connection) | Hermitian connection and Chern connection | [@Huy05, Definition 4.2.9 and Proposition 4.2.14] |
| almost Hermitian scheme $(X,h,J)$ (@def:calculus-almost-hermitian) with its Kähler form | Hermitian structure $g=\operatorname{Re}(h)$ with its fundamental form (@rmk:calculus-hermitian-riemannian-symplectic) | [@Huy05, Definition 3.1.1] |
| symplectic scheme (@def:calculus-symplectic) | symplectic manifold: a closed $2$-form is a $2$-form with $d\omega=0$ (@rmk:calculus-symplectic-classical) | [@Huy05, Exercise 3.1.13] |
| Kähler scheme (@def:calculus-kahler) | Kähler manifold | [@Huy05, Definition 3.1.6] |

The curvature of [@Car92, Chapter 4, Definition 2.1] is $-R_\nabla$.

The notions of Riemannian geometry that are stated with curves and points are used in this volume as in the literature: sections parallel along a curve and parallel transport [@Car92, Chapter 2, Proposition 2.6], geodesics [@Car92, Chapter 3, Definition 2.1], sectional curvature [@Car92, Chapter 4, Definition 3.2], and the universal covers of the complete manifolds of constant sectional curvature [@Car92, Chapter 8, Theorem 4.1].
:::
