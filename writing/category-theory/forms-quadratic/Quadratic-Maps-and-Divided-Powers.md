# Quadratic maps and divided powers {#sec-quadratic-divided-powers}

Fix a @{term:def:operation-axioms/commutative} ring $R$ and let $M,W\in R\text{-}\mathbf{Mod}$.

::: {.definition #def:R-quadratic-maps title="Quadratic maps of modules" defines="cross-effect; d-q|$d_q$; second scalar cross-action; q-r|$q_{[r]}$; r-quadratic-map|$R$-quadratic map; homogeneous quadratic map; rquad-r-m-w|$\operatorname{RQuad}_R(M,W)$; hquad-r-m-w|$\operatorname{HQuad}_R(M,W)$; homogeneous-quadratic-maps|homogeneous quadratic maps; r-quadratic|$R$-quadratic; homogeneous quadratic"}

For a map $q\colon M\to W$, define its @{term:def:R-quadratic-maps} and its @{term:def:R-quadratic-maps/second-scalar-cross-action} by
$$
\begin{aligned}
d_q\colon M\times M&\longrightarrow W,&
(x,y)&\longmapsto q(x+y)-q(x)-q(y),\\
q_{[r]}\colon M&\longrightarrow W,&
x&\longmapsto q(rx)-r^2q(x)
\qquad(r\in R).
\end{aligned}
$$
The map $q$ is @{term:def:R-quadratic-maps/r-quadratic} when $d_q$ is $R$-bilinear and $q_{[r]}$ is a @{term:def:cells/morphism} in $R\text{-}\mathbf{Mod}$ for every $r\in R$. It is @{term:def:R-quadratic-maps/homogeneous-quadratic} when $q_{[r]}=0$ for every $r\in R$. Denote the corresponding $R$-modules of maps by $\operatorname{RQuad}_R(M,W)$ and $\operatorname{HQuad}_R(M,W)$, respectively.
:::

::: {.definition #def:quadratic-representing-modules title="Universal quadratic modules" defines="universal $R$-quadratic module; p-r-2-m|$P_R^2(M)$; p-m|$p_M$; degree-two divided-power module; gamma-r-2-m|$\Gamma_R^2(M)$; gamma-m|$\gamma_M$"}

The @{term:def:quadratic-representing-modules} $P_R^2(M)$ and the @{term:def:quadratic-representing-modules/degree-two-divided-power-module} $\Gamma_R^2(M)$ are the representing objects in $R\text{-}\mathbf{Mod}$ for the two functors of @def:R-quadratic-maps. Their universal quadratic maps are $p_M\colon M\to P_R^2(M)$ and $\gamma_M\colon M\to\Gamma_R^2(M)$, with natural @{term:def:isomorphism-of-objects/isomorphisms}
$$
\begin{aligned}
\Hom_{R\text{-}\mathbf{Mod}}\qty{P_R^2(M),W}
&\xrightarrow{\sim}\operatorname{RQuad}_R(M,W),&
f&\longmapsto f\circ p_M,\\
\Hom_{R\text{-}\mathbf{Mod}}\qty{\Gamma_R^2(M),W}
&\xrightarrow{\sim}\operatorname{HQuad}_R(M,W),&
g&\longmapsto g\circ\gamma_M.
\end{aligned}
$$
The latter representing object is the degree-two homogeneous component of the @{term:def:free-module/free} divided-power algebra $\Gamma_R(M)$. Homogeneity of $\gamma_M$ gives a natural epimorphism $P_R^2(M)\twoheadrightarrow\Gamma_R^2(M)$ carrying $p_M(x)$ to $\gamma_M(x)$.
:::

::: {.proposition #prop:universal-quadratic-presentations title="Presentations of the quadratic representing modules"}

Let $F_R(M)$ be the @{term:def:free-module/free} $R$-module on symbols $[x]$ indexed by $x\in M$. Let $K_R(M)\injects F_R(M)$ be the submodule generated, for $x,y,z\in M$ and $r,s\in R$, by
$$
\begin{aligned}
&[x+y+z]-[x+y]-[x+z]-[y+z]+[x]+[y]+[z],\\
&[rx+sy]-[rx]-[sy]-rs\qty{[x+y]-[x]-[y]},\\
&[rsx]-r^2[sx]-s[rx]+r^2s[x].
\end{aligned}
$$
Then there is an @{term:def:exact-pair} in $R\text{-}\mathbf{Mod}$
$$
0\too K_R(M)\too F_R(M)
\xrightarrow{\pi_M}P_R^2(M)\too0,
$$
where $\pi_M([x])=p_M(x)$. The @{term:def:R-quadratic-maps/homogeneous-quadratic} module is presented by the corresponding @{term:def:kernel-cokernel/cokernel} with the additional relations $[rx]-r^2[x]$; equivalently, there is a natural epimorphism $P_R^2(M)\twoheadrightarrow\Gamma_R^2(M)$.
:::

::: {.proof proves="prop:universal-quadratic-presentations"}
An $R$-module @{term:def:cells/morphism} $F_R(M)\to W$ is uniquely determined by its values $q(x)$ on the generators. Its restriction to $K_R(M)$ vanishes if and only if the @{term:def:R-quadratic-maps} $d_q$ is additive in both variables and satisfies $d_q(rx,sy)=rs\,d_q(x,y)$ and each @{term:def:R-quadratic-maps/second-scalar-cross-action} $q_{[r]}$ is $R$-linear. These are the conditions of @def:R-quadratic-maps; the @{term:def:kernel-cokernel/cokernel} universal property (@def:kernel-cokernel) establishes the first representing @{term:def:isomorphism-of-objects/isomorphism}. Adding $[rx]=r^2[x]$ forces homogeneity, giving the second representing @{term:def:isomorphism-of-objects/isomorphism}. The resulting degree-two homogeneous relations are the relations for the degree-two summand of the divided-power algebra.
:::

::: {.proposition #prop:quad-presheaf-homogeneous title="Quadratic forms are homogeneous quadratic maps"}

For $M\in R\text{-}\mathbf{Mod}$, precomposition with $\gamma_M$ is an @{term:def:isomorphism-of-objects/isomorphism} of $R$-modules
$$
\operatorname{Quad}_{R,W}(M)\xrightarrow{\sim}\operatorname{HQuad}_R(M,W),
\qquad
g\longmapsto g\circ\gamma_M,
$$
between the quadratic-form presheaf of @def:form-presheaves and the @{term:def:R-quadratic-maps/homogeneous-quadratic-maps} of @def:R-quadratic-maps.
It is natural in $M$: for $f\colon M\to N$ it takes the @{term:def:pullback-square} $f^*$ of @def:form-presheaves to precomposition with $f$.
:::

::: {.proof proves="prop:quad-presheaf-homogeneous"}

By @def:form-presheaves, $\operatorname{Quad}_{R,W}(M)$ is the $R$-module of $R$-linear maps $\Gamma_R^2(M)\to W$, and $\gamma_M$ is universal among maps $q\colon M\to W$ with $q(rx)=r^2q(x)$ for all $r\in R$ and $R$-bilinear @{term:def:polarization-functors/polarization} $d_q$.
These conditions say that $q_{[r]}=0$ for every $r$ and that $d_q$ is $R$-bilinear; since the zero map is a @{term:def:cells/morphism} of $R$-modules, they are exactly the conditions of @def:R-quadratic-maps for a @{term:def:R-quadratic-maps/homogeneous-quadratic-map}.
So the universal property (@def:universal-arrow) of $\gamma_M$ states that $g\mapsto g\circ\gamma_M$ is a bijection onto $\operatorname{HQuad}_R(M,W)$, and it is $R$-linear in $g$.
In particular the module $\Gamma_R^2(M)$ of @def:form-presheaves and the one of @def:quadratic-representing-modules represent the same functor through the same kind of universal map, so they are isomorphic by a unique @{term:def:isomorphism-of-objects/isomorphism} compatible with the two maps $\gamma_M$.

For $f\colon M\to N$ and $g\in\operatorname{Quad}_{R,W}(N)$, the definition $\Gamma_R^2(f)[x]=[f(x)]$ gives $\Gamma_R^2(f)\circ\gamma_M=\gamma_N\circ f$, so
$$
\qty{f^*g}\circ\gamma_M=g\circ\Gamma_R^2(f)\circ\gamma_M=(g\circ\gamma_N)\circ f.
$$
:::
