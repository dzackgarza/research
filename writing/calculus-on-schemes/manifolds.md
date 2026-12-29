# Smooth manifolds as schemes {#sec-calculus-manifold-case}

::: {.remark #rmk:calculus-manifold-recovery title="The definitions on a smooth manifold"}
Let $X$ be a smooth manifold, regarded as a scheme $(X,\mathcal O_X):=(X,C^\infty(X,\mathbb R))$ over $k=\mathbb R$ (@conv:calculus-manifold-as-scheme). On this scheme, $\mathcal T_X$ is the sheaf of vector fields and $\Omega_X$ is the sheaf of $1$-forms (@prop:calculus-universal-differentials).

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
| Hermitian $\mathcal O_X$-module locally of finite type (@def:calculus-hermitian-module; @prop:calculus-hermitian-manifold-recovery) | Hermitian vector bundle, with the Hermitian metric on $E_J$ of @prop:calculus-hermitian-complexification | [@Huy05, Definition 4.1.1] |
| Hermitian connection on a finite locally free complex module (@def:calculus-hermitian-connection); on a holomorphic vector bundle over a complex manifold, the connection of @rmk:calculus-chern-connection | Hermitian connection preserving the @{term:def:finite-locally-free-module/fibre} complex structure; Chern connection | [@Huy05, Definition 4.2.9 and Proposition 4.2.14; @Kob14, Proposition 1.4.9] |
| almost Hermitian scheme $(X,h,J)$ (@def:calculus-almost-hermitian) with its Kähler form | Hermitian structure $g=\operatorname{Re}(h)$ with its fundamental form (@rmk:calculus-hermitian-riemannian-symplectic) | [@Huy05, Definition 3.1.1] |
| symplectic scheme (@def:calculus-symplectic) | symplectic manifold: a closed $2$-form is a $2$-form with $d\omega=0$ (@rmk:calculus-symplectic-classical) | [@Huy05, Exercise 3.1.13] |
| Kähler scheme (@def:calculus-kahler) | Kähler manifold | [@Huy05, Definition 3.1.6] |

The curvature of [@Car92, Chapter 4, Definition 2.1] is $-R_\nabla$.

Parallel transport along curves is defined in [@Car92, Chapter 2, Proposition 2.6], geodesics in [@Car92, Chapter 3, Definition 2.1], and sectional curvature in [@Car92, Chapter 4, Definition 3.2]. The universal covers of complete manifolds of constant sectional curvature are classified in [@Car92, Chapter 8, Theorem 4.1].
:::

## Recovery of Hermitian vector bundles

::: {.proposition #prop:calculus-hermitian-manifold-recovery title="Finite type and the radical of a Hermitian module"}
Let $X$ be a smooth almost complex manifold and $(E,J^E,h)$ a Hermitian $\mathcal O_X$-module as in @def:calculus-hermitian-module, with finite-dimensional residue @{term:def:finite-locally-free-module/fibers}. Put $N=\ker(h_1\colon E\to E^\vee)$, the sheaf radical of the real pairing. Then $E$ is locally of finite type if and only if it is the section sheaf of a finite-rank Hermitian vector bundle. If the @{term:def:finite-locally-free-module/fiber} dimension is locally constant, $E/N$ is the section sheaf of a Hermitian vector bundle with the original @{term:def:finite-locally-free-module/fiber} metrics, and $E$ is locally the direct sum of a finite free complex module and $N$. In that case zero radical, perfectness of the pairing, local finite freeness and local finite type of $E$ are equivalent.
:::

::: {.proof}
Put $R=C^\infty_X(\mathbb R)$ and $A=C^\infty_X(\mathbb C)$. If $E$ is locally of finite type, lift a real @{term:def:based-module} of $E_x/\mathfrak m_xE_x$ to sections $s_1,\ldots,s_r$ on a neighborhood of $x$. Nakayama's lemma gives surjectivity of $R_x^r\to E_x$ [@The25, Tag 00DV, Lemma 10.20.1(6)]; surjectivity extends to a neighborhood because $E$ is of finite type [@The25, Tag 01B4, Lemma 17.9.4]. The Gram matrix $G=(h(s_i,s_j))$ is invertible on a smaller neighborhood, since its determinant is nonzero at $x$. Pairing a relation with each $s_j$ gives $G(a_i)=0$, so every coefficient $a_i$ is zero. This proves local freeness and perfectness, including @{term:def:finite-locally-free-module/rank} zero with the empty frame. Choosing the real @{term:def:based-module} as lifts of a complex @{term:def:based-module} together with their $J^E$-images gives a complex frame for $E_J$; its metric is @prop:calculus-hermitian-complexification. Conversely a finite-rank bundle has a locally finite free section sheaf. Finite type over $R$ and finite type over $A$ for $E_J$ are equivalent since $A$ is finite free over $R$.

A section lies in $N$ exactly when its value in every residue @{term:def:finite-locally-free-module/fiber} on its [domain]{.other-sense} is zero: fiberwise nondegeneracy gives one implication, and smooth functions vanishing at every point are zero, giving the other. In particular $N_x\subseteq\mathfrak m_xE_x$, and $J^E N=N$ by invariance of $h$. Thus the quotient retains the same residue @{term:def:finite-locally-free-module/fibers} and their metrics. Lifting a @{term:def:finite-locally-free-module/fiber} @{term:def:based-module} and using its invertible Gram matrix also shows that @{term:def:finite-locally-free-module/fiber} dimension is lower semicontinuous.

When the @{term:def:finite-locally-free-module/fiber} dimension is locally constant, the lifted @{term:def:based-module} is a @{term:def:based-module} of every nearby @{term:def:finite-locally-free-module/fiber}, without any finite-type hypothesis. Choose the lifts in complex pairs as above. On this neighborhood, for any local section $s$ solve the Gram equations for the smooth coefficients $a_i$ such that $s-\sum_i a_is_i$ pairs to zero with every $s_j$. Its values are zero in every @{term:def:finite-locally-free-module/fiber}, so this remainder belongs to $N$. The Gram inverse gives unique coefficients and hence a local splitting $E\cong R^r\oplus N$, with the first summand stable under $J^E$. The quotient is consequently locally finite free with its induced complex structure and perfect metric; taking @{term:def:finite-locally-free-module/fibers} of the splitting gives $N_x/\mathfrak m_xN_x=0$. The local splittings combine to a global splitting on a paracompact manifold by multiplying by a subordinate smooth partition of unity, extending by zero and summing. This splitting need not be canonical. The canonical bundle is $E/N$. In constant @{term:def:finite-locally-free-module/fiber} @{term:def:finite-locally-free-module/rank}, zero radical now implies local finite freeness, which implies perfectness by the Gram inverse, and perfectness implies zero radical. The finite-type equivalence proved above completes the claim. $\square$
:::

::: {.example #ex:calculus-hermitian-invisible-radical title="A Hermitian module with positive definite fibers and nonzero radical"}
On the complex disc with coordinate $z$, set $A=C^\infty_X(\mathbb C)$, $Q=A[z^{-1}]/A$ and $F=A\oplus Q$ (sheaf localization and quotient). The germ of $z$ is a nonzero divisor at zero, since a smooth germ annihilated by $z$ vanishes off zero and hence everywhere. Thus $q_1=1/z\bmod A$ is nonzero there: otherwise $za=1$ for a smooth germ $a$, impossible at zero. Off zero $Q$ vanishes, and $zQ_0=Q_0$, so every residue @{term:def:finite-locally-free-module/fiber} of $Q$ is zero. It is locally presented by generators $q_n=z^{-n}\bmod A$ for $n\ge1$ and relations $zq_1=0$, $zq_{n+1}=q_n$, since localization is the direct limit along multiplication by $z$ and the quotient kills the initial copy of $A$. With complex structure multiplication by $i$ and real pairing
$$
h((a,q),(b,r))=\operatorname{Re}(a\overline b),
$$
the underlying real module of $F$ is Hermitian: its @{term:def:finite-locally-free-module/fibers} are complex lines with their positive definite metric. The complex pairing of @prop:calculus-hermitian-complexification is $((a,q),\overline{(b,r)})\mapsto\tfrac12a\overline b$. The radical is exactly $Q$, and $Q_0$ is not finitely generated by Nakayama's lemma [@The25, Tag 00DV, Lemma 10.20.1(2)]. Hence $F$ is not locally of finite type or locally free of finite @{term:def:finite-locally-free-module/rank}, and the pairing is not perfect.

The ordinary derivative extends to the localized smooth de Rham complex by the quotient rule $d(z^{-n})=-nz^{-n-1}dz$ and [preserves]{.other-sense} the unlocalized complex, inducing a flat connection $d_Q$ on $Q$. The two connections
$$
\nabla_0=d\oplus d_Q,\qquad \nabla_1=d\oplus(d_Q+dz\otimes\operatorname{id}_Q)
$$
are complex-linear connections preserving the real pairing, hence Hermitian connections (@def:calculus-hermitian-connection). Both are flat, since $d_Q^2=0$, $d(dz)=0$ and $dz\wedge dz=0$. They differ on $(0,q_1)$ at zero, since $dz$ is part of a free @{term:def:based-module} of complex one-forms and $q_1\ne0$. Their $(0,1)$ projections coincide and square to zero, so they give the same holomorphic structure on $F$ in the sense of @def:calculus-holomorphic-module. The finite-rank Chern uniqueness statement of @rmk:calculus-chern-connection therefore does not extend to all Hermitian modules.
:::

::: {.example #ex:calculus-hermitian-variable-rank title="Zero radical without locally constant fiber rank"}
On a complex disc $X$ with coordinate $z$ put $A=C^\infty_X(\mathbb C)$ and take $U=\{\operatorname{Re}z>0\}$, $j:U\hookrightarrow X$, and $I=j_!(A|_U)\subset A$, the extension by zero (sections on $U$ locally zero near the complement, extended by zero). Its stalks are $A_x$ on $U$ and zero off $U$ [@The25, Tag 00A5, Lemma 6.31.6(3)]. The restriction of the ordinary metric on $A^2$ to $A\oplus I$ is fiberwise positive definite, with complex @{term:def:finite-locally-free-module/fiber} dimensions two on $U$ and one elsewhere. Its radical is zero because the squared [norm]{.other-sense} of a nonzero section cannot vanish identically. At a boundary point no finite family generates $I$ on a neighborhood: all its sections in the family have zero germs there and vanish on a common smaller neighborhood, which still meets $U$. The $C^\infty_X(\mathbb R)$-linear functional on $I$ given by the real part of its inclusion into $A$ has no representative by the real metric near that boundary point, since any representing section of $I$ vanishes near the point but the functional does not. Thus the pairing is not perfect. In general a Hermitian module of finite @{term:def:finite-locally-free-module/fiber} dimension is locally finite free exactly when its radical is zero and the @{term:def:finite-locally-free-module/fiber} dimension is locally constant, by @prop:calculus-hermitian-manifold-recovery.
:::

::: {.remark #rmk:calculus-hermitian-radical-connection title="Connections on the radical and its quotient"}
Let $(E,J^E,h)$ be as in @prop:calculus-hermitian-manifold-recovery with a metric connection $\nabla$. If $s$ is a local section of $N$, metric compatibility gives $h(\nabla s,t)=d(h(s,t))-h(s,\nabla t)=0$ for every local $t$. In a real coordinate coframe write $\nabla s=\sum_i dx_i\otimes s_i$; then each $s_i$ lies in $N$. Hence the connection [preserves]{.other-sense} $N$ and induces a metric connection on $E/N$, preserving its complex structure if $\nabla$ [preserves]{.other-sense} $J^E$. The exterior covariant derivatives commute with the quotient map by the graded Leibniz rule (@def:calculus-exterior-connection), so flatness and, for a complex connection over a complex manifold, integrability of its $(0,1)$ part descend.

In locally constant @{term:def:finite-locally-free-module/fiber} @{term:def:finite-locally-free-module/rank} the quotient is the ordinary Hermitian bundle of @prop:calculus-hermitian-manifold-recovery. If $X$ is a complex manifold, $\nabla$ is Hermitian and its $(0,1)$ part is integrable, the induced connection is the Chern connection of the induced holomorphic bundle (@rmk:calculus-chern-connection; @def:calculus-holomorphic-module). With respect to any complex splitting $E_J=V\oplus N_J$ from that proposition, a Hermitian connection has the form
$$
\nabla=\begin{pmatrix}D_V&0\\B&D_N\end{pmatrix},
\qquad B\in\operatorname{Hom}_A(V,\Omega^1_{X_{\mathbb C}}\otimes_A N_J),
$$
where $A=C^\infty_X(\mathbb C)$, $D_V$ is the Hermitian quotient connection and $D_N$ is a connection on the radical. The off-diagonal map is $A$-linear by the Leibniz rule. Conversely such a block connection is Hermitian, since $N_J$ pairs to zero; separate curvature and type conditions must be imposed on the full connection. This is a quotient construction on smooth manifolds, not an assertion of generation by holomorphic sections in @qst:calculus-holomorphic-module-generation.
:::
