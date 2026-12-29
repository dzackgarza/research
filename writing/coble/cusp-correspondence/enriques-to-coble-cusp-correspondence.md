# Enriques to Coble correspondence {#sec-enriques-coble-correspondence}


::: {.theorem #thm:cusp_correspondence title="The map of cusps induced by the lattice embedding"}

Let $\eta\colon T_\Co\injects\ten$ be the @{term:def:primitive-embedding/primitive-embedding}, $v_1, v_2$ the @{term:def:isotropic-subspace/isotropic-vectors} of @lem:divisibilityTcoOne and $\tilde J = \generators{\eta(v_1), \eta(v_2)}$. Then $\tilde J$ is an @{term:def:isotropic-subspace/isotropic} plane, $\eta(v_1)$ is @{term:def:isotropic-subspace/isotropic} with $\divisibility_\ten(\eta(v_1)) = 2$, and
$$\eta(v_1)^{\perp\ten}/\eta(v_1)\cong(10,8,0)_1, \qquad \tilde J^{\perp\ten}/\tilde J\cong(8,6,0)_0,$$
the boundary @{term:def:lattice/lattices} of the $0$-cusp $(10,8,0)_1$ and the $1$-cusp $(8,6,0)_0$ of the Enriques cusp diagram; while
$$v_1^{\perp T_\Co}/v_1\cong(9,9,1)_1, \qquad J^{\perp T_\Co}/J\cong(7,7,1)_0$$
are the corresponding Coble boundary @{term:def:lattice/lattices}.
:::

::: {.proof}

The vector $\eta(v_1)$ is @{term:def:isotropic-subspace/isotropic} with $\divisibility_\ten(\eta(v_1)) = 2$ by @lem:divisibilityTcoOne, and its boundary @{term:def:lattice/lattice} is $(10,8,0)_1$ by @lem:w1_perp_calculation. The plane $\tilde J$ is @{term:def:isotropic-subspace/isotropic} with boundary @{term:def:lattice/lattice} $(8,6,0)_0$ by @lem:1_cusp_correspondence. The Coble boundary @{term:def:lattice/lattices} are computed in the proofs of @lem:divisibilityTcoOne and @lem:1_cusp_correspondence.
:::

::: {#fig-enriques-coble-correspondence .figure}
\input{tikz/fig_Cusp_Correspondence_Co_En.tex}

Cusp correspondence between the boundary @{term:def:lattice/lattices} of $F^{\mathrm{un}}_\Co$ and the cusps $(10,10,0)_1$, $(10,8,0)_1$, $(8,8,0)_0$, $(8,6,0)_0$ of the Enriques diagram of $F^K_\En$.
:::

::: {.lemma #lem:divisibilityAlwaysTwoTco title="Even divisibility in the Coble lattice"}

Every $v\in T_\Co$ has $\divisibility_{T_\Co}(v)$ [even]{.other-sense}; and $\divisibility_{T_\Co}(v) = 2$ exactly when $\divisibility_L(v) = 1$ for $L=\generators{1}\oplus E_{10}$, that is when $v$ is @{term:def:primitive-embedding/primitive} in $L$, equivalently when its coordinates in a $\ZZ$-basis of $L$ have no common divisor.
:::

::: {.proof}

Write $T_\Co=L(2)$ for $L\definedas\generators{1}\oplus E_{10}$, which is unimodular: this is the identity
$$
T_\Co=\generators{2}\oplus E_{10}(2)=\qty{\generators{1}\oplus E_{10}}(2)
$$
of @prop:coble-transcendental. Rescaling the bilinear form does not change the underlying module.
So $T_\Co$ and $L$ have the same underlying $\bZ$-module and $\beta_{T_\Co}=2\,\beta_L$.

For $v,x\in T_\Co$ then $\beta_{T_\Co}(v,x)=2\beta_L(v,x)$, so every value is [even]{.other-sense}, whether or not $v$ pairs nontrivially with something: $\divisibility_{T_\Co}(v)$ is [even]{.other-sense} for every $v$.

For the second, $\divisibility_{T_\Co}(v)=2\divisibility_L(v)$, so $\divisibility_{T_\Co}(v)=2$ exactly when $\divisibility_L(v)=1$, that is when no integer $m>1$ divides every value $\beta_L(v,x)$.
Because $L$ is unimodular, $\beta_L^{\sharp}\colon L\to L^{*}$ is an @{term:def:isomorphism-of-objects/isomorphism}, and $\beta_L(v,-)$ is divisible by $m$ exactly when $v\in mL$; so $\divisibility_L(v)=1$ is the indivisibility of the functional $\beta_L(v,-)$, equivalently the primitivity of $v$ in $L$, and in coordinates it is the statement that the gcd of the coordinates of $v$ is one.
Evaluated in a $\ZZ$-basis with Gram matrix $G$, the @{term:def:lattice-divisibility/divisibility} is the gcd of the entries of $Gv$, which is the gcd of the coordinates of $v$ exactly when $G$ is unimodular; the two gcds are then related by the adjugate, whose entries are integral.
The gcd of the coordinates is itself basis-independent, since one $\ZZ$-basis of $L$ changes to another by a unimodular matrix.
@{term:def:lattice-divisibility/initial-divisibility} one implies primitivity in every integral @{term:def:lattice/lattice}: if $v=mw$ with $m>1$, then every pairing $(v,x)=m(w,x)$ is divisible by $m$. The converse can fail in a nonunimodular @{term:def:lattice/lattice}; the generator of $\generators{2}$ is @{term:def:saturation/primitive} and has @{term:def:lattice-divisibility/divisibility} $2$.
:::

::: {.lemma #lem:divisibilityTcoOne title="Representatives of isotropic lines"}

Fixing notation,

$$
\begin{aligned}
v_1 &\definedas e' & w_1 &\definedas \eta(v_1) = \tilde e' \\
v_2 &\definedas 2h + \alpha_1 + \alpha_2 & w_2 &\definedas \eta(v_2) = 2\tilde e + 2\tilde f + \tilde\alpha_1 + \tilde\alpha_2 \\
J &\definedas \generators{v_1, v_2} & \tilde J &\definedas \generators{w_1, w_2}
\end{aligned}
$$

We then have $\divisibility_{\ten}(w_1) = 2$.
:::

::: {.proof}

By @lem:divisibilityAlwaysTwoTco, $v_1$ has @{term:def:lattice-divisibility/divisibility} $2$ in $T_\Co$; moreover it is @{term:def:isotropic-subspace/isotropic}.
By @thm:unpolarized-cusps and @prop:tco-split-maximal, $\Orth^+(T_\Co)$ is transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, with quotient $\latI_{1,8}(2)$ at any of them, so $v_1$ represents *the* $0$-cusp of $F^{\mathrm{un}}_\Co$ and $$(v_1)^{\perp T_\Co}/v_1 \cong \latI_{1,8}(2) = (9,9,1) \cong \generators{2} \oplus E_8(2).$$ The @{term:conv:stable-subgroup/stable} @{term:def:group/group} $\widetilde\Orth^+(T_\Co)$ has $527$ @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} (@thm:coble-zero-cusp-count(2), one @{term:def:group-orbit/orbit} per nonzero @{term:def:descent-class/isotropic-class} by @thm:coble-integral-lifting-fibre(1), (2)); they lie in one $\Orth^+(T_\Co)$-orbit, so all $527$ $0$-cusps of the @{term:conv:stable-subgroup/stable} quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ have boundary @{term:def:lattice/lattice} $\latI_{1,8}(2)$.

Since $\tilde e' \tilde f' = 2$, and $\tilde e'$ is @{term:def:orthogonal-complement/orthogonal} to the remaining generators of $\ten$, we have

$$
\divisibility_{\ten}(w_1) \definedas \divisibility_{\ten}(\eta(e'))
= \divisibility_{\ten}(\tilde e') = 2.
$$

Explicitly, write $\ten = U \oplus U(2) \oplus E_8(2)$ and $x+y+z\in U \oplus U(2)\oplus E_8(2)$. Then

$$
\tilde e'\cdot(x+y+z) = \tilde e'\cdot y\in 2\bZ
$$

since $y\in U(2)$ and $\tilde e'\in (U\oplus E_8(2))^{\perp \ten}$.
Thus $\beta_{\ten}(\tilde e', \ten) = \beta_{\ten}(\tilde e', U(2)) = 2\bZ$ since $\tilde e'\cdot\tilde f' = 2$.
:::

::: {.lemma #lem:w1_perp_calculation title="The perpendicular quotient at the first cusp"}

The 0-cusp $(9,9,1)_1$ in $F^{\mathrm{un}}_\Co$ maps to the 0-cusp $(10, 8, 0)_1$ in $F^K_\En$.
:::

::: {.proof}

The cusp correspondence follows from computing the @{term:def:lattice/lattice} $w_1^{\perp \ten}/w_1$ under the @{term:def:primitive-embedding/primitive-embedding} $\eta$, since $\eta(v_1) = w_1$ and $v_1$ is the @{term:def:isotropic-subspace/isotropic-vector} corresponding to $(9,9,1)_1$ in $F^{\mathrm{un}}_\Co$:

$$
{(\tilde e')^{\perp \ten} \over \generators{\tilde e'}} =
{
\generators{\tilde{e}, \tilde{f}}
\oplus
\generators{\tilde{e}'}
\oplus
\generators{\tilde{\alpha}_1, \dots, \tilde{\alpha}_8}
\over
\generators{ \tilde{e}' }}\cong\generators{\tilde{e}, \tilde{f}} \oplus\generators{
\tilde{\alpha}_{1}, \dots, \tilde{\alpha}_{8}
} \cong U \oplus E_{8}(2) \cong (10,8,0)_1.
$$

Alternatively, by [@AE22 Prop. 5.5], the @{term:def:isomorphism-of-objects/isomorphism} type of $w_1^{\perp \ten}/w_1$ is determined by $\mathrm{div}_{\ten}(w_1)$, which the @{term:def:lattice-divisibility/divisibility} calculation (@lem:divisibilityTcoOne) gives as $2$.
So $\eta(v_1)$ sits at the $(10,8,0)_1$ cusp.
:::

@{term:def:lattice-divisibility/initial-divisibility} also distinguishes the two Enriques $0$-cusps: $(10,10,0)_1$ has @{term:def:lattice-divisibility/divisibility} $1$ and $(10,8,0)_1$ has @{term:def:lattice-divisibility/divisibility} $2$ [@AEGS25, §3.2 and Fig. 3].

::: {.lemma #lem:1_cusp_correspondence title="Images of isotropic planes"}

The @{term:def:isotropic-subspace/isotropic} plane $\tilde J = \generators{\eta(v_1), \eta(v_2)}$ lies at the Enriques $1$-cusp $(8,6,0)_0$, while $J = \generators{v_1, v_2}$ lies at the Coble $1$-cusp $(7,7,1)_0$.
:::

::: {.proof}

Write $T_\Co = B(2)$ with $B = \latI_{2,9}$ (@prop:tco-as-twist), and let $J$ be a @{term:def:primitive-embedding/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\Co$, for instance $J = \generators{v_1, v_2}$ with $v_1 = e'$ and $v_2 = 2h+\alpha_1+\alpha_2$ in the @{term:def:based-module} $\generators{2}\oplus U(2)\oplus E_8(2)$. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $l\subset J$, the proof of @thm:plane-transitivity-tco gives $l^{\perp B}/l\cong\latI_{1,8}$, and $J/l$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of it; by the proof of @prop:rank-nine-line-transitivity, its quotient is $\latI_{0,7}$. So $J^{\perp T_\Co}/J\cong\latI_{0,7}(2)\cong A_1^{\oplus 7}$, of type $(7,7,1)$, and every $1$-cusp of $\fco$ has boundary @{term:def:lattice/lattice} $(7,7,1)_0$.
It remains to identify the @{term:def:isomorphism-of-objects/isomorphism} type of the @{term:def:codomain-of-a-map/image} $\tilde J^{\perp \ten}/\tilde J$ in $\ten$.
Both $v_2$ and $w_2$ are @{term:def:isotropic-subspace/isotropic}: $v_2^2 = 4h^2+\alpha_1^2+\alpha_2^2 = 8-4-4 = 0$ and $w_2^2 = 8\,\tilde e\cdot\tilde f+\tilde\alpha_1^2+\tilde\alpha_2^2 = 8-4-4 = 0$, since $\alpha_1\perp\alpha_2$ and the roots of $E_8(2)$ have square $-4$. Also $v_2 \in v_1^{\perp T_\Co}/v_1$. So $J$ and $\tilde J$ are @{term:def:isotropic-subspace/isotropic} planes in $T_\Co$ and $\ten$ respectively.
By [@AE22 Prop. 5.5, Lem. 5.9], it suffices to show

$$
\divisibility_{w_1^{\perp \ten} /w_1}(w_2) \definedas \divisibility_{U \oplus E_8(2)}(2\tilde e + 2\tilde f + \tilde \alpha_1 + \tilde \alpha_2)= 2
,
$$

since the @{term:def:isomorphism-of-objects/isomorphism} type of $\tilde J^\perp/\tilde J$ is uniquely determined by the @{term:def:isomorphism-of-objects/isomorphism} type of $w_2^{\perp \ten}/w_2$ in $w_1^{\perp \ten}/w_1$, which is in turn uniquely determined by the characterization of $w_2$ as @{term:def:two-elementary-isotropic-types/odd}, @{term:def:two-elementary-isotropic-types/even-ordinary}, or @{term:def:two-elementary-isotropic-types/even-characteristic} in $w_1^{\perp \ten}/w_1$, which by the $w_1^\perp$ calculation (@lem:w1_perp_calculation) is isomorphic to $U \oplus E_8(2)$.
For $x+y\in U \oplus E_8(2)$, the orthogonality of the summands gives

$$
(x+y)\cdot w_2
= (x+y)\cdot (2\tilde e + 2\tilde f + \tilde \alpha_1 + \tilde \alpha_2 )
= 2x\cdot (\tilde e + \tilde f) + y\cdot (\tilde \alpha_1 + \tilde \alpha_2)
,
$$

The first term is [even]{.other-sense}. The second term is [even]{.other-sense} because every pairing in $E_8(2)$ is @{term:def:even-lattice/even}. Since $\tilde e\cdot w_2 = 2\,\tilde e\cdot\tilde f = 2$, the @{term:def:lattice-divisibility/divisibility} is exactly $2$.
:::

::: {.proposition #prop:enriques-bb-boundary-curves title="The one-dimensional boundary components of the Enriques and Coble moduli spaces"}

Let $\mcm_{\mathrm{Enr}}\subset\Gamma_{\mathrm{Enr}}\backslash\bD(\ten)$ be the moduli space of @{term:def:enriques-surface/enriques-surfaces} in the @{term:def:hsd-period-domain/period} quotient of [@CDL25, Thm. 5.9.8], with @{term:def:period-map/period} @{term:def:lattice/lattice} $\ten = U\oplus U(2)\oplus E_8(2)$, and let $\overline{\mcm}_{\mathrm{Enr}}$ be its Baily--Borel compactification. The complement $\mcm_{\mathrm{Cob}}\definedas\Gamma_{\mathrm{Enr}}\backslash\bD(\ten)\setminus\mcm_{\mathrm{Enr}}$ is an @{term:def:irreducible-closed-subset/irreducible} divisor, isomorphic to the moduli space of @{term:def:coble-surface/coble-surfaces} of K3 type [@CDL25, Thm. 5.9.8(1)]. Let $X\definedas\overline{\SL_2(\bZ)\backslash\bH}$.

1. The boundary $\overline{\mcm}_{\mathrm{Enr}}\setminus(\mcm_{\mathrm{Enr}}\cup\mcm_{\mathrm{Cob}})$ is the union of two curves that meet in one point. They are the @{term:def:hsd-boundary-component/boundary-components} of the two $\Gamma_{\mathrm{Enr}}$-orbits of @{term:def:primitive-embedding/primitive} @{term:def:isotropic-subspace/isotropic} planes of $\ten$. The curve of an @{term:def:isotropic-subspace/isotropic} plane $P_1$ with $P_1^{\perp}/P_1\cong E_8(2)$ is the modular curve $X_0(2)$, and the other curve is $X$ [@CDL25, Thm. 5.9.8 and its proof].
2. The boundary of the closure of $\mcm_{\mathrm{Cob}}$ in $\overline{\mcm}_{\mathrm{Enr}}$ has exactly one $0$-dimensional component and exactly one $1$-dimensional component, and the $1$-dimensional component is isomorphic to $X$ [@CDL25, Cor. 5.9.10].
3. The boundary curve of the @{term:def:isotropic-subspace/isotropic} plane $\tilde J$ of @lem:1_cusp_correspondence is $X$.
:::

::: {.proof}

Items 1 and 2 are the cited results. For item 3, $\tilde J^{\perp}/\tilde J\cong(8,6,0)_0$ by @lem:1_cusp_correspondence. Its discriminant @{term:def:group/group} has order $2^6$, and the @{term:def:metric-dual/discriminant-group} of $E_8(2)$ has order $2^8$. So $\tilde J$ is not in the @{term:def:group-orbit/orbit} of $P_1$, and by item 1 its boundary curve is $X$.
:::

::: {.lemma #lem:cusp_map_dP title="Images in the del Pezzo lattice"}

Let $\tilde w_i$ be the @{term:def:codomain-of-a-map/images} of $v_i$ in $\tdp$ under the embedding of @lem:sequence_of_embeddings, and put $\tilde J_\dP=\generators{\tilde w_1,\tilde w_2}$. Then

$$
\begin{aligned}
\tilde w_1^{\perp \tdp}/\tilde w_1 &\cong (18, 0, 0)_1 \cong U \oplus E_8^2 \\
\tilde J_\dP^{\perp \tdp}/\tilde J_\dP &\cong (16, 0, 0)_0
\end{aligned}
$$

The first identification is forced: $(18,0,0)_1$ is the unique @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of its (@{term:def:definiteness/indefinite})) @{term:def:signature}.
The second @{term:def:lattice/lattice} is @{term:def:even-lattice/even}, unimodular, and negative-definite of @{term:def:rank-of-free-module/rank} $16$, and is thus determined only up to the two such isometry classes.

Under the composite from the @{term:not:hyperbolic-polytope-setting/mirror} quotient for $\gent$ through $\fentwo$ to $\fttz$ (@cons:coble-embedding-extensions), the indicated representatives have the following boundary @{term:def:lattice/lattices}:

$$
\begin{aligned}
    (9, 9, 1)_1 &\mapsto (18, 0, 0)_1 \\
    (7, 7, 1)_0 &\mapsto (16, 0, 0)_0
\end{aligned}
$$
:::

::: {.proof}

The map on 0-cusps follows from identifying $\tilde w_1 = e' \in \tdp = \generators{e,f} \oplus \generators{e', f'}\oplus \generators{\alpha_1,\cdots,\alpha_8}\oplus \generators{\tilde \alpha_1,\cdots, \tilde \alpha_8}$ and noting

$$
\begin{aligned}
{ (e')^{\perp \tdp} \over e'} &\cong {\generators{e,f}
\oplus \generators{e'}\oplus \generators{\alpha_1,\dots,\alpha_8}\oplus \generators{\tilde
\alpha_1,\dots, \tilde \alpha_8} \over e'} \\ &\cong \generators{e,f} \oplus
\generators{\alpha_1,\dots,\alpha_8}\oplus \generators{\tilde \alpha_1,\dots, \tilde
\alpha_8} \\ &\cong U \oplus E_8^2.
\end{aligned}
$$

To determine the map on 1-cusps, it suffices to determine $$\divisibility_{U\oplus E_8^2}(\tilde w_2), \qquad \tilde w_2 = 2e + 2f + \alpha_1 + \alpha_2 + \tilde \alpha_1 + \tilde \alpha_2.$$

However, observing that $\tilde w_2\cdot \alpha_3 = 1$, we immediately obtain that the @{term:def:lattice-divisibility/divisibility} is one.
Thus $\tilde w_2$ is @{term:def:two-elementary-isotropic-types/odd}, and we apply case (a) of [@AE22 Thm. 5.10].
:::

::: {.proposition #prop:rank_16_cusp_D16 title="The rank-sixteen lattice at the del Pezzo cusp"}

The negative-definite @{term:def:lattice/lattice} $\tilde J_\dP^{\perp \tdp}/\tilde J_\dP \cong (16,0,0)_0$ of @lem:cusp_map_dP is isometric to $D_{16}^+$.
:::

::: {.proof}

By @thm:definite-unimodular-class-numbers, the @{term:def:even-lattice/even} negative-definite @{term:def:unimodular/unimodular-lattices} of @{term:def:rank-of-free-module/rank} $16$ are $E_8^{\oplus 2}$ and $D_{16}^+$.
The @{term:def:root-system-base/root-system} of $E_8^{\oplus 2}$ has two @{term:def:orthogonal-complement/orthogonal} components, each of @{term:def:rank-of-free-module/rank} $8$; the @{term:def:root-system-base/root-system} of $D_{16}^+$ is the [irreducible]{.other-sense} system $D_{16}$.
It therefore suffices to exhibit a chain of roots of $\tilde J_\dP^\perp/\tilde J_\dP$ in which consecutive roots are not @{term:def:orthogonal-complement/orthogonal} and which spans a sublattice of @{term:def:rank-of-free-module/rank} greater than $8$.

Label the simple roots of each $E_8$ summand as in Bourbaki, so that $\alpha_1 \perp \alpha_2$, as $\tilde w_2^2 = 0$ requires, and $\alpha_3$ meets $\alpha_1$, as in the proof above.
Put $s = \alpha_3 + \alpha_4$ and $\tilde s = \tilde\alpha_3 + \tilde\alpha_4$.
The twelve vectors

$$
\tilde\alpha_8,\ \tilde\alpha_7,\ \tilde\alpha_6,\ \tilde\alpha_5,\ \tilde s - f,\ \tilde\alpha_1 + f,\ \tilde\alpha_1 + e,\ s - f,\ \alpha_5,\ \alpha_6,\ \alpha_7,\ \alpha_8
$$

have square $-2$ and are @{term:def:orthogonal-complement/orthogonal} to $\tilde w_1 = e'$ and to $\tilde w_2 = 2e + 2f + \alpha_1 + \alpha_2 + \tilde\alpha_1 + \tilde\alpha_2$.
Consecutive vectors in the list pair to $\pm 1$.
Since $\tilde J_\dP$ is @{term:def:isotropic-subspace/isotropic}, it lies in the @{term:def:two-witnesses} of the form on $\tilde J_\dP^\perp$, so the @{term:def:codomain-of-a-map/images} in the quotient are roots with the same pairings.
These twelve classes are independent. In a linear relation among the twelve vectors and $\tilde w_1,\tilde w_2$, the $e'$ and $\alpha_2$ coordinates first force the coefficients of $\tilde w_1,\tilde w_2$ to vanish. The coordinates $\alpha_3,\alpha_5,\ldots,\alpha_8$ and $\tilde\alpha_3,\tilde\alpha_5,\ldots,\tilde\alpha_8$ then eliminate all but $\tilde\alpha_1+f$ and $\tilde\alpha_1+e$; their $f$ and $e$ coordinates eliminate those two as well.
The @{term:def:codomain-of-a-map/images} thus span a rank-$12$ sublattice of one @{term:def:effective-irreducible-root/irreducible} root component. Hence $\tilde J_\dP^\perp/\tilde J_\dP\not\cong E_8^{\oplus2}$, and the quotient is $D_{16}^+$.
:::

## The orbit map on $0$-cusps {#sec-cusp-orbit-map}

Throughout, $\Gamma_\En\definedas\widetilde\Orth^+(\ten)=\Orth^+(\ten)\intersect\discriminantkernel{\ten}$ is the @{term:conv:stable-subgroup/stable} @{term:def:group/group} of @def:gamma-co-groups, $\discriminantkernel{L}$ being the @{term:def:kernel-cokernel} of the map $\phi\colon\Orth(L)\to\Orth(A_L)$ of [@DK13, (2.1)], and $\Gamma^K_\En\definedas\Orth(\ten)$ is the @{term:def:group/group} that [@AEGS25, Def. 2.6] writes $\Gamma_\En$.

Let $K\definedas T_\Co^{\perp\ten}=\ZZ k$, with $k = \tilde e-\tilde f$ and $k^2 = -2$. Then $\eta(T_\Co) = k^{\perp\ten}$ and $\ten/(\eta(T_\Co)\oplus K)\cong\ZZ/2$, so that the gluing subgroup of $\eta(T_\Co)\oplus K\subset\ten$ is the order-two @{term:def:discriminant/isotropic-subgroup} $H = \generators{(h/2,\,k/2)}\leq A_{T_\Co}\oplus A_K$. The embedding $\eta$ carries representatives of the $0$-cusps of $T_\Co$ to representatives of $0$-cusps of $\ten$, on which $\Gamma_\En$ acts, and the induced map of @{term:def:group-orbit/orbit} sets is
$$\Phi\colon\widetilde\Orth^+(T_\Co)\backslash\{\text{primitive isotropic vectors of }T_\Co\}\ \longrightarrow\ \Gamma_\En\backslash\{\text{primitive isotropic vectors of }\ten\}.$$

::: {.theorem #thm:coble-strong-lifting title="The strong lifting over the Coble sublattice"}

1. For every $\varphi\in\widetilde\Orth^+(T_\Co)$ there is exactly one $\mathrm{Ext}(\varphi)\in\Orth(\ten)$ with $\mathrm{Ext}(\varphi)\circ\eta = \eta\circ\varphi$ and $\mathrm{Ext}(\varphi)(k) = k$, and it lies in $\Gamma_\En$. The assignment is a @{term:def:group/group} homomorphism $\mathrm{Ext}\colon\widetilde\Orth^+(T_\Co)\to\Gamma_\En$ with $\mathrm{res}\circ\mathrm{Ext} = \id$, where $\mathrm{res}(\gamma)\definedas\eta^{-1}\gamma\eta$ for $\gamma\in\Orth(\ten)$ preserving $\eta(T_\Co)$; hence $\mathrm{Ext}$ is @{term:def:injective-map/injective} and $\eta$ is $\mathrm{Ext}$-equivariant, $\eta(\varphi v) = \mathrm{Ext}(\varphi)\,\eta(v)$.
2. $\mathrm{Ext}\qty{\widetilde\Orth^+(T_\Co)} = \theset{\gamma\in\Gamma_\En \st \gamma(k) = k} = \Stab_{\Gamma_\En}(k)$; the @{term:def:codomain-of-a-map/image} of $\mathrm{res}\colon\Stab_{\Gamma_\En}(\eta(T_\Co))\to\Orth(T_\Co)$ is $\widetilde\Orth^+(T_\Co)$, and its @{term:def:kernel-cokernel} is $\{1,s_k\}$, $s_k$ the @{term:def:reflection-in-a-vector/reflection} in $k$. Hence
$$\Stab_{\Gamma_\En}(\ZZ k) = \mathrm{Ext}\qty{\widetilde\Orth^+(T_\Co)}\times\generators{s_k}\cong\widetilde\Orth^+(T_\Co)\times\ZZ/2.$$
3. The map $\Phi$ is well defined.
:::

::: {.proof}

The two @{term:def:lattice/lattices} and the gluing. By [@AEGS25, Def. 2.3], $\ten=U\oplus\Delta^-(U)\oplus\Delta^-(E_8)\cong U\oplus U(2)\oplus E_8(2)$ is the @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $(12,10,0)_2$ of @{term:def:signature} $(2,10)$; by [@DK13, (3.6)], the Coble @{term:def:lattice/lattice} is $T_\Co = \generators{2}\oplus\mathbb{E}(2) = \generators{h}\oplus U(2)\oplus E_8(2)$, where $\mathbb{E} = E_8\oplus U$ is the @{term:def:enriques-lattice} --- of @{term:def:rank-of-free-module/rank} $10$, unimodular, so $A_{\mathbb E} = 0$, and doubled to give the $U(2)\oplus E_8(2)$ summand. The @{term:def:lattice/lattice} $T_\Co$ is the @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(2,9)$ of the same display [@DK13, (3.6)]. In the notation of @lem:primitive_embedding_eta, $\eta$ sends $h$ to $\tilde e+\tilde f$ and is the identity on $U(2)\oplus E_8(2)$, the vectors $\tilde e,\tilde f$ being the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} of $U$ with $\tilde e\cdot\tilde f = 1$. Then
$$k^2 = (\tilde e-\tilde f)^2 = -2,\qquad k\cdot\eta(T_\Co) = 0,\qquad \ten/(\eta(T_\Co)\oplus\ZZ k)\cong U/(\ZZ(\tilde e+\tilde f)\oplus\ZZ(\tilde e-\tilde f))\cong\ZZ/2,$$
so $\eta(T_\Co)\subseteq k^{\perp\ten}$ with both of @{term:def:rank-of-free-module/rank} $11$ gives $\eta(T_\Co) = k^{\perp\ten}$, the vector $k$ is @{term:def:primitive-embedding/primitive}, and $\eta(T_\Co)\oplus\ZZ k$ has @{term:def:index} two in $\ten$.
The gluing subgroup of [@Nik80, Prop. 1.5.1] is generated by the class of $\tfrac12(\eta(h)+k) = \tilde e$, that is by $(h/2,k/2)$: the class $h/2$ lies in the @{term:def:dualizable-object/dual} of $T_\Co$ because $h^2 = 2$ and $h\perp E_{10}(2)$, the class $k/2$ generates $A_K\cong\ZZ/2$ because $k^2 = -2$, and $q_{T_\Co}(h/2)+q_K(k/2) = \frac12-\frac12\equiv0\pmod{2\ZZ}$ is the isotropy of $H$ that an @{term:def:overlattice} of @{term:def:index} two requires. Under the two projections $p_{T_\Co}\colon H\to A_{T_\Co}$ and $p_K\colon H\to A_K$ the gluing @{term:def:isomorphism-of-objects/isomorphism} is $\gamma = p_Kp_{T_\Co}^{-1}\colon h/2\mapsto k/2$, and $q_K\circ\gamma = -q_{T_\Co}$ on $H$.

*Existence of the lift.* Apply [@Nik80, Cor. 1.5.2] with $S_1 = S_2 = \eta(T_\Co)\subset\ten$, with the given $\varphi\in\Orth(T_\Co)$ and with $\psi = \id_K$: an extension of $\varphi$ to an automorphism of $\ten$ acting as $\psi$ on $K$ exists if and only if $\bar\psi\circ\gamma = \gamma\circ\bar\varphi$ on $H$, the bars denoting the discriminant actions. Since $A_K\cong\ZZ/2$ carries the nonzero value $q_K(k/2) = -\frac12$, its only isometry is the identity, so $\bar\psi = \id$ and the condition reads $\bar\varphi(h/2) = h/2$. For $\varphi\in\widetilde\Orth^+(T_\Co)$ the discriminant action is trivial on all of $A_{T_\Co}$, by the definition of $\widetilde\Orth$ as the @{term:def:kernel-cokernel} of (2.1) [@DK13, (2.1)], so the condition holds and the lift $\mathrm{Ext}(\varphi)$ exists.

*Uniqueness and the homomorphism property.* Two automorphisms of $\ten$ that agree on $\eta(T_\Co)$ and fix $k$ agree on $\eta(T_\Co)\oplus\ZZ k$, a full-rank sublattice, hence everywhere. So $\mathrm{Ext}(\varphi)$ is unique, $\mathrm{Ext}(\varphi)\mathrm{Ext}(\varphi')$ and $\mathrm{Ext}(\varphi\varphi')$ agree on $\eta(T_\Co)$ and fix $k$, so $\mathrm{Ext}$ is a homomorphism, and $\mathrm{res}\circ\mathrm{Ext} = \id$ holds by construction; in particular $\mathrm{Ext}$ is @{term:def:injective-map/injective}, and $\eta(\varphi v) = \mathrm{Ext}(\varphi)\eta(v)$ is the identity $\mathrm{Ext}(\varphi)\circ\eta = \eta\circ\varphi$.

The lift lies in the @{term:conv:stable-subgroup/stable} @{term:def:group/group}. For $y\in\ten^\vee$ write $y = y_S+y_K$ with $y_S\in\eta(T_\Co)^\vee$ and $y_K\in K^\vee$, the @{term:def:dualizable-object/dual} splitting being that of the @{term:def:lattice-split} $\ten\otimes\QQ = \eta(T_\Co)\otimes\QQ\perp K\otimes\QQ$. Then $\mathrm{Ext}(\varphi)(y)-y = \varphi(y_S)-y_S$, which lies in $\eta(T_\Co)$ because $\bar\varphi = \id$; so $\mathrm{Ext}(\varphi)$ acts trivially on $A_\ten$ and lies in $\discriminantkernel{\ten}$. For the sign, the two $\Orth^+$ are the @{term:def:kernel-cokernel/kernels} of the real spinor @{term:not:lattice-basic-invariants} of @def:spinor-norm and @def:lattice-spinor-kernels; over $\RR$ the lift is $\varphi_\RR\perp\id_{K_\RR}$, so a Cartan--Dieudonné decomposition $\varphi_\RR = s_{u_1}\cdots s_{u_m}$ with $u_i\in\eta(T_\Co)\otimes\RR$ [@Mei13, Theorem 1.1] is one for $\mathrm{Ext}(\varphi)_\RR$ --- the @{term:def:reflection-in-a-vector/reflection} in $u_i$ does not see $K_\RR$, which is @{term:def:orthogonal-complement/orthogonal} to $u_i$ --- whence
$$\spinornorm_\RR\qty{\mathrm{Ext}(\varphi)} = \prod_{i=1}^m\bqty{-\frac{u_i^2}{2}} = \spinornorm_\RR(\varphi),$$
and $\varphi\in\Orth^+$ exactly when $\mathrm{Ext}(\varphi)\in\Orth^+$. Both conditions being inherited, $\mathrm{Ext}$ @{term:def:landing-factorization/lands-in} $\Gamma_\En$.

The @{term:def:group-orbit/stabilizer} [comparison]{.other-sense}. Let $\gamma\in\Gamma_\En$ fix $k$. It then @{term:def:group-orbit/preserves} $k^{\perp\ten} = \eta(T_\Co)$, so $\varphi = \mathrm{res}(\gamma)\in\Orth(T_\Co)$ is defined, and $\gamma = \mathrm{Ext}(\varphi)$ will follow from $\varphi\in\widetilde\Orth^+(T_\Co)$ and uniqueness both ways.
For the sign, $\gamma = \mathrm{Ext}(\varphi)$ is one extension of $\varphi$, so the identity of the previous paragraph gives $\spinornorm_\RR(\varphi) = \spinornorm_\RR(\gamma) = 1$.
For the discriminant action, let $x\in A_{E_{10}(2)}\subseteq A_{T_\Co}$ and take its representative $\tilde x\in E_{10}(2)^\vee\subseteq T_\Co^\vee$, @{term:def:orthogonal-complement/orthogonal} to $h$; the functional $y$ on $\eta(T_\Co)\oplus\ZZ k$ with $y(\eta s) = \beta_{T_\Co}(\tilde x,s)$ and $y(k) = 0$ vanishes on $\eta(h)+k = 2\tilde e$, so it is integral on $\ten$. Since $\gamma\in\discriminantkernel{\ten}$, $\gamma y - y\in\ten$, and restricting to $\eta(T_\Co)$ gives $\bar\varphi^{\,-1}(x) = x$: the class of $(\gamma y)|_{\eta(T_\Co)} = y\circ\gamma^{-1}|_{\eta(T_\Co)}$ is $\bar\varphi^{\,-1}(x)$, the class of $y|_{\eta(T_\Co)}$ is $x$, and their difference lies in $\eta(T_\Co)$. So $\bar\varphi$ fixes every class of $A_{E_{10}(2)}$. It also fixes the class $h/2$: the vector $\tilde e = \tfrac12(\eta(h)+k)$ lies in $\ten^\vee$ because $\tilde e\cdot\ten\subseteq\ZZ$, so $\gamma\tilde e-\tilde e\in\ten$, and
$$\gamma\tilde e-\tilde e = \tfrac12\qty{\eta\varphi(h)-\eta(h)},\qquad \beta_\ten\qty{\gamma\tilde e-\tilde e,\,k} = \beta_\ten(\tilde e,k)-\beta_\ten(\tilde e,k) = 0,$$
using $\gamma k = k$; a vector of $\ten$ @{term:def:orthogonal-complement/orthogonal} to $k$ lies in $\ten\intersect k^{\perp\ten} = \eta(T_\Co)$, both sides having @{term:def:rank-of-free-module/rank} $11$ and $k$ being @{term:def:saturation/primitive}, so $\varphi(h)-h = 2(\gamma\tilde e-\tilde e)\in2T_\Co$, that is $\bar\varphi(h/2) = h/2$. As $A_{T_\Co} = A_{\generators{h}}\oplus A_{E_{10}(2)}$ is the @{term:def:metric-dual/discriminant-group} of the @{term:def:lattice-split} $T_\Co = \generators{h}\perp E_{10}(2)$, $\bar\varphi = \id$, so $\varphi\in\widetilde\Orth^+$, and $\gamma = \mathrm{Ext}(\varphi)$ by uniqueness. So $\mathrm{Ext}\qty{\widetilde\Orth^+(T_\Co)} = \Stab_{\Gamma_\En}(k)$, and $\mathrm{res}$ carries $\Stab_{\Gamma_\En}(\eta(T_\Co))$ onto $\widetilde\Orth^+(T_\Co)$.

The @{term:def:kernel-cokernel} of $\mathrm{res}$ and the line @{term:def:group-orbit/stabilizer}. Let $\gamma\in\Gamma_\En$ act trivially on $\eta(T_\Co)$. Then $\gamma(k) = \pm k$, since $K = \eta(T_\Co)^{\perp\ten}$ is preserved. If $\gamma(k) = k$ then $\gamma = \id$ by the uniqueness step; if $\gamma(k) = -k$ then $s_k\gamma$ fixes $k$ and acts trivially on $\eta(T_\Co)$, hence $s_k\gamma = \id$ and $\gamma = s_k$. Conversely $s_k\in\Gamma_\En$: it is the isometry $y\mapsto y+\beta_\ten(y,k)k$, integral because $k^2 = -2$, it acts trivially on $A_\ten$ because $\beta_\ten(y,k)k\in\ten$ for $y\in\ten^\vee$, and $\spinornorm_\RR(s_k) = [-k^2/2] = [1]$. So $\ker\mathrm{res} = \{1,s_k\}$. An element of $\Gamma_\En$ preserving the line $\ZZ k$ satisfies $\gamma(k) = \pm k$; in the first case $\gamma = \mathrm{Ext}(\mathrm{res}\,\gamma)$ and in the second $s_k\gamma = \mathrm{Ext}(\mathrm{res}\,\gamma)$, so $\Stab_{\Gamma_\En}(\ZZ k) = \mathrm{Ext}\qty{\widetilde\Orth^+(T_\Co)}\generators{s_k}$ with trivial intersection, and $\generators{s_k}$ is centralized by the @{term:def:codomain-of-a-map/image} because $s_{\gamma k} = \gamma s_k\gamma^{-1}$ and $\mathrm{Ext}(\varphi)k = k$. The product is thus direct.

*$\Phi$ is well defined.* If $v' = \varphi v$ with $\varphi\in\widetilde\Orth^+(T_\Co)$, then $\eta(v') = \mathrm{Ext}(\varphi)\eta(v)$ with $\mathrm{Ext}(\varphi)\in\Gamma_\En$, so $\eta(v)$ and $\eta(v')$ lie in one $\Gamma_\En$-orbit.
:::

::: {.lemma #lem:monodromy-is-spinor-positive title="The monodromy of a family of Coble surfaces lies in $\Orth^+(T_\Co)$"}

Let $\mathcal S\to B$ be a Coble family over a connected complex manifold with anti-invariant local system of @{term:def:stalk/fibre} $T_\Co$ (@def:coble-family-unpolarized). Choose the component $D^+\subset\bD(T_\Co)$ containing a marked @{term:def:period-map/period}. The @{term:def:codomain-of-a-map/image} of the monodromy on $T_\Co$ is contained in $\Orth^+(T_\Co)=\Theta_\bR(T_\Co)$.
:::

::: {.proof}

@{term:def:transport-and-monodromy/initial-parallel-transport} is an isometry (@prop:local-system-of-lattices-monodromy). The @{term:def:period-map/period-map} on the connected universal cover of $B$ takes values in $D^+$. By equivariance (@eq-period-map-equivariance), a @{term:def:based-loop} takes a @{term:def:period-map/period} in $D^+$ to another point of $D^+$, hence its isometry @{term:def:group-orbit/preserves} that component.

The component @{term:def:group-orbit/stabilizer}. The @{term:def:lattice/lattice} $T_\Co$ carries the weight-$2$ Hodge structure of its @{term:not:coble-ten-point-blowup/k3-double-cover}, with @{term:def:polarized-integral-vhs/hodge-numbers} $h^{2,0}=1$ --- a holomorphic $2$-form is anti-invariant under the non-symplectic @{term:def:endomorphism-monoid/involution} --- and $h^{1,1}=9$, the @{term:def:signature} being $(2,9)$ (@prop:coble-transcendental). So the case $h^{m,m}>0$ of @thm:period-domain-component-stabilizer applies with $m=1$ and $\epsilon=1$, and
$$\Stab_{G_\bR}(D^+)=\Theta_\bR(T_\Co\otimes\bR).$$
By @conv:spinor-positive-subgroup this is $\Orth^+(T_\Co)$, and $\rho(\gamma)$ lies there.

For the unmarked stack the @{term:def:codomain-of-a-map/image} is all of $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. In particular it contains a @{term:def:reflection-in-a-vector/reflection} in a vector $\delta$ of square $-2$. This @{term:def:reflection-in-a-vector/reflection} has determinant $-1$ and real spinor @{term:def:spinor-norm/norm} $[-\delta^2/2]=[1]$.
:::

::: {.remark #rmk:coble-strong-lifting-group title="The group in the strong lifting"}

The homomorphism $\mathrm{Ext}$ of @thm:coble-strong-lifting fixes $k$ and restricts on $\eta(T_\Co)$ to the given isometry of $T_\Co$. Its [domain]{.other-sense} is the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group}. For a particular Coble family over a connected @{term:def:base-scheme/base} $B$, write $G_B$ for the @{term:def:codomain-of-a-map/image} of its anti-invariant monodromy in $\Orth^+(T_\Co)$ (@lem:monodromy-is-spinor-positive). The following criterion determines when all elements of $G_B$ admit such a lift.
:::

::: {.proposition #prop:gamma-co-strong-lifting title="Criterion for lifting a subgroup to the stable Enriques group"}

Let $G\leq\Orth^+(T_\Co)$. Each $\varphi\in G$ extends to an element of $\Gamma_\En$ fixing $k$ if and only if $G\subseteq\widetilde\Orth^+(T_\Co)$. In that case the extensions are unique and form the subgroup $\mathrm{Ext}(G)$. It equals $\Stab_{\Gamma_\En}(k)$ if and only if $G=\widetilde\Orth^+(T_\Co)$.
:::

::: {.proof}

By @thm:coble-strong-lifting(1), (2), restriction to $\eta(T_\Co)$ and extension fixing $k$ are inverse @{term:def:isomorphism-of-objects/isomorphisms} between $\Stab_{\Gamma_\En}(k)$ and $\widetilde\Orth^+(T_\Co)$. Taking subgroups gives the criterion and the equality assertion.
:::

::: {.corollary #cor:coble-lifting-under-conjecture title="Lifting on the invariant-marked and unmarked Coble stacks"}

On the component of the invariant-marked Coble stack of @cor:coble-invariant-marking-monodromy the entire anti-invariant monodromy lifts, with @{term:def:codomain-of-a-map/image} $\Stab_{\Gamma_\En}(k)$. On the unmarked stack the subgroup admitting this lift is the proper subgroup $\widetilde\Orth^+(T_\Co)$ of $\Gamma_\Co$. On the labelled plane presentation all elements of its monodromy lift.
:::

::: {.proof}

The invariant marking gives precisely the @{term:conv:stable-subgroup/stable} positive @{term:def:codomain-of-a-map/image} by @cor:coble-invariant-marking-monodromy. The unmarked @{term:def:codomain-of-a-map/image} is the full positive @{term:def:group/group} and has nontrivial discriminant action by @thm:gamma-co-is-the-stack-monodromy. The labelled presentation has @{term:def:codomain-of-a-map/image} contained in the @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} by @thm:gamma-co-is-stable(1). Apply @prop:gamma-co-strong-lifting to each @{term:def:group/group}.
:::

::: {.proposition #prop:cusp-correspondence-descends title="Descent of the isotropic-line map to orbit sets"}

Let $\Gamma$ be one of the Enriques @{term:def:group/groups} of @def:gamma-co-groups and let $G\le R_\Gamma$. Write $I(T)$ for the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines in $T$. Then the rule $\ell\mapsto\eta(\ell)$ induces a map
$$G\backslash I(T_\Co)\longrightarrow\Gamma\backslash I(\ten).$$
For $\Gamma=\Gamma_\En$ it applies to the invariant-marked stack and the labelled presentation. For the full and degree-two Enriques @{term:def:group/groups} it applies to the respective unmarked and degree-two Coble @{term:def:transport-and-monodromy/monodromy-groups}.
:::

::: {.proof}

Given $g\in G$, the definition of the restricted @{term:def:group-orbit/stabilizer} supplies $\gamma\in\Gamma$ stabilizing $\ZZ k$ with $\eta g=\gamma\eta$ on $T_\Co$. Thus $\eta(g\ell)$ and $\eta(\ell)$ are in the same @{term:def:codomain-of-a-map/target} @{term:def:group-orbit/orbit}. The stated inclusions of @{term:def:transport-and-monodromy/monodromy-groups} follow from @cor:coble-lifting-under-conjecture, @prop:gamma-co-images and @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.lemma #lem:meridian-kernel title="The reflections and Eichler transvections lie in the discriminant kernel"}

Let $L$ be a @{term:def:polarization/nondegenerate} @{term:def:even-lattice/even} integral @{term:def:lattice/lattice}, $A_L = L^\vee/L$, and $\rho = \rho_L\colon\Orth(L)\too\Orth(A_L,q_L)$ the @{term:def:discriminant-rep/discriminant-representation} of @def:discriminant-rep. Let $\Gamma\leq\Orth(L)$ be generated by elements of the two forms

1. a @{term:def:reflection-in-a-vector/reflection} $s_\delta$ in a vector $\delta\in L$ with $\delta^2 = -2$, that is $s_\delta(x) = x - \frac{2(x,\delta)}{(\delta,\delta)}\delta$ (@def:spinor-norm);
2. an Eichler transvection $\tau_{u,v}(x) \definedas x + (x\cdot u)v - (x\cdot v)u$, for $u,v\in L$ @{term:def:isotropic-subspace/isotropic} with $u\cdot v = 0$.

Then $\Gamma\subseteq\ker\rho$.

Both kinds of isometries therefore satisfy the discriminant condition of @prop:gamma-co-strong-lifting. Under the meridian hypothesis of @prop:monodromy-contains-root-reflections the corresponding Picard--Lefschetz operators are among these @{term:def:reflection-in-a-vector/reflections}. Since the unmarked Coble stack has monodromy $\Orth^+(T_\Co)$ with nontrivial discriminant action (@thm:gamma-co-is-the-stack-monodromy), these two kinds alone cannot generate its monodromy.
:::

::: {.proof}

For $x\in L^\vee$ and $\delta\in L$ one has $(x,\delta)\in\ZZ$ by the definition of $L^\vee$, so
$$s_\delta(x) - x = -\frac{2(x,\delta)}{(\delta,\delta)}\,\delta = (x,\delta)\,\delta \in L .$$
Likewise, for $x\in L^\vee$ and $u,v\in L$, both $(x,u)$ and $(x,v)$ are integers, so
$$\tau_{u,v}(x) - x = (x\cdot u)\,v - (x\cdot v)\,u \in L .$$
Each generator therefore acts trivially on $A_L = L^\vee/L$, and $\rho$ is a homomorphism, so $\rho$ is trivial on the subgroup they generate.
:::

::: {.lemma #lem:coble-discriminant-actions-conjugate title="The two discriminant actions of an isometry of the K3 lattice"}

Choose the ten-point plane presentation of @not:coble-ten-point-blowup for a @{term:def:coble-surface}. On its @{term:not:coble-ten-point-blowup/k3-double-cover} let $M=\generators{e_0,\dots,e_{10}}\cong\generators{2}\oplus\generators{-2}^{\oplus 10}$ be the @{term:def:invariant_coinvariant_lattices/invariant-lattice} in the resulting plane frame, and let $N\definedas M^{\perp\lkt}$ be its @{term:def:orthogonal-complement/orthogonal-complement} in $\lkt = \latII_{3,19}$, so that $N\cong T_\Co$ and $q_N\cong -q_M$ [@DK13, (3.6); @Nik80, Cor. 1.6.2]; in particular $M$ is @{term:def:primitive-embedding/primitive} in $\lkt$ and $A_M\cong(\ZZ/2)^{11}$. Since $\lkt$ is unimodular, the gluing subgroup of $M\oplus N$ is the graph of an isometry $\gamma\colon A_M\isoto A_N(-1)$ (@cor:lifting-unimodular). Let $g\in\Orth(\lkt)$ preserve $M$ and $N$, with $\psi\definedas\restrictionof{g}{M}$, $\varphi\definedas\restrictionof{g}{N}$ and $\bar\psi\definedas\rho_M(\psi)$, $\bar\varphi\definedas\rho_N(\varphi)$. Then
$$\bar\varphi = \gamma\,\bar\psi\,\gamma^{-1}.$$
A subgroup $G\subseteq\Orth(\lkt)$ preserving both summands therefore acts trivially on $A_N = A_{T_\Co}$ exactly when it acts trivially on $A_M$. In particular an isometry carrying $e_i$ to $e_j$ with $i\neq j$ moves the class of $\tfrac12 e_i$, and so acts nontrivially on $A_{T_\Co}$.
:::

::: {.proof}

The isometry $g$ @{term:def:group-orbit/preserves} $M\oplus N$ and $\lkt$, hence @{term:def:group-orbit/preserves} the gluing subgroup, which is the graph $\theset{(x,\gamma x)\st x\in A_M}$ in $A_M\oplus A_N$. For $x\in A_M$ the class $(x,\gamma x)$ is in it, so $(\bar\psi x,\bar\varphi\gamma x)$ is in it as well, and the graph meets the @{term:def:injective-map/fibre} over $\bar\psi x$ in one point: $\bar\varphi\gamma x = \gamma\bar\psi x$. That is $\bar\varphi\circ\gamma = \gamma\circ\bar\psi$, the displayed identity. For the last claim, $\bar\psi$ sends $[e_i/2]$ to $[e_j/2]\neq[e_i/2]$, because $e_j-e_i$ has a coordinate equal to $1$ and so does not lie in $2M$.
:::

::: {.corollary #cor:gamma-co-lifting-criterion title="What decides the lifting for the monodromy group"}

Fix the plane frame of the @{term:not:coble-ten-point-blowup/k3-double-cover} in @lem:coble-discriminant-actions-conjugate, with @{term:def:invariant_coinvariant_lattices/invariant-lattice} $M=\generators{e_0,\dots,e_{10}}$ and anti-invariant @{term:def:lattice/lattice} $N=M^{\perp\lkt}\cong T_\Co$ [@DK13, (3.6)]. For a Coble family over a connected @{term:def:base-scheme/base} $B$, let $G_B$ be its monodromy on $N$. Then
$$G_B\subseteq\discriminantkernel{T_\Co}\quad\Longleftrightarrow\quad\text{the monodromy on }A_M\text{ is trivial}.$$
:::

::: {.proof}

Indeed the two discriminant actions are conjugate by the gluing anti-isometry. Since the classes $[e_i/2]$ generate $A_M$, the criterion holds precisely when transport along every @{term:def:based-loop} fixes each of those classes. A @{term:def:based-loop} interchanging exceptional classes $e_i$ and $e_j$ acts nontrivially. Together with @lem:monodromy-is-spinor-positive this gives the criterion of @prop:gamma-co-strong-lifting for $G_B$.

The equality of the two actions follows from the commuting square for the gluing anti-isometry in @lem:coble-discriminant-actions-conjugate. An automorphism of $A_N$ is the identity if and only if its conjugate on $A_M$ is the identity. Thus triviality of the discriminant action of every element of $G_B$ is exactly the asserted condition.
:::

::: {.remark #rmk:coble-lifting-criterion-not-lattice title="Restriction on the period mirror and transport in a family"}

By @thm:two-elementary-surjectivity and @cor:lifting-unimodular, every permutation of the ten exceptional classes extends to an isometry of the K3 @{term:def:lattice/lattice}. Realization by a @{term:def:based-loop} is a statement about the @{term:def:base-scheme/base} of the family. For instance, on a @{term:def:base-scheme/base} with the ten nodes named, their exceptional classes have trivial permutation monodromy (@thm:gamma-co-is-stable).

On the @{term:def:hsd-arithmetic-subgroup/arithmetic} root @{term:not:hyperbolic-polytope-setting/mirror}, restriction of the equivariant @{term:def:enriques-lattice} to $k^\perp$ gives the local system with action $R_\Gamma$. The smooth Enriques @{term:def:hsd-period-domain/period} locus omits this @{term:not:hyperbolic-polytope-setting/mirror} (see [@DK13, §3, (3.2)]). For Coble families the anti-invariant local system comes from the cohomology of the K3 cover with its @{term:def:endomorphism-monoid/involution} (@prop:coble-enriques-maps-and-the-vhs). Its monodromy on each stack is computed by transport around @{term:def:based-loop/loops} in that stack (@thm:gamma-co-is-the-stack-monodromy, @cor:coble-invariant-marking-monodromy).
:::

The same argument applies to the other gluing of the Coble @{term:def:lattice/lattice}, $S_\Co\oplus T_\Co\subset\lkt$: $\lkt$ is unimodular and the @{term:def:index} is $2^{11} = \abs{A_{S_\Co}} = \abs{A_{T_\Co}}$, so the gluing subgroup is the graph of an anti-isometry $A_{S_\Co}\isoto A_{T_\Co}(-1)$ (@cor:lifting-unimodular), and a subgroup of $\Orth(\lkt)$ preserving both summands acts trivially on $A_{T_\Co}$ exactly when it acts trivially on $A_{S_\Co}$. The monodromy of the one-node construction @{term:def:landing-factorization/lands-in} the @{term:def:group-orbit/stabilizer} of the quadruple $(S_\Co,S_{\mathrm{dP}},H,\alpha)$ (@cor:construction-monodromy), so it @{term:def:group-orbit/preserves} both summands, and the criterion for that family can be read on either side.

::: {.proposition #prop:cusp-map-not-onto title="An orbit outside the image"}

Every vector in the @{term:def:codomain-of-a-map/image} of $\Phi$ has @{term:def:lattice-divisibility/divisibility} $2$ in $\ten$. Hence $\Phi$ is not surjective: the $\Gamma_\En$-orbit of $\tilde e$, which has @{term:def:lattice-divisibility/divisibility} $1$ and boundary @{term:def:lattice/lattice} $\tilde e^{\perp\ten}/\tilde e\cong U(2)\oplus E_8(2) = (10,10,0)_1$, is not in the @{term:def:codomain-of-a-map/image}.
:::

::: {.proof}

@{term:def:lattice-divisibility/initial-divisibility} is an isometry invariant, so it is constant on $\Gamma_\En$-orbits, and $\divisibility_\ten(\tilde e) = 1$ because $\tilde e\cdot\tilde f = 1$. So it suffices to show that $\divisibility_\ten(\eta(v))$ is [even]{.other-sense} for every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in T_\Co$.

Since $\ten = \eta(T_\Co) + \ZZ\tilde e$,
$$\divisibility_\ten(\eta(v)) = \gcd\qty{\divisibility_{T_\Co}(v),\ \beta_\ten(\eta(v),\tilde e)}, \qquad \beta_\ten(\eta(v),\tilde e) = \tfrac12\beta_{T_\Co}(v,h),$$
the second because $\tilde e = \tfrac12(h+k)$ with $\eta(v)\perp k$. Both entries of the gcd are [even]{.other-sense}. $\divisibility_{T_\Co}$ is [even]{.other-sense} for every vector, since the Gram matrix of $T_\Co$ is @{term:def:even-lattice/even} entrywise; and if $v = ah + y$ with $y$ in the $U(2)\oplus E_8(2)$ summand, then $v^2 = 2a^2 + y^2$ with $y^2\equiv0 \pmod 4$, that summand being twice an @{term:def:even-lattice}, so $v^2 = 0$ forces $a$ [even]{.other-sense}. Hence $\divisibility_\ten(\eta(v))$ is [even]{.other-sense}, and since $\eta(v)$ is a @{term:def:saturation/primitive-vector} of a $2$-elementary @{term:def:lattice/lattice}, it is $2$.
:::

The @{term:def:injective-map/fibres} of $\Phi$. The @{term:def:injective-map/fibre} of $\Phi$ over the class $[\tilde w]$ consists of the classes $[v]$ with $\gamma\eta(v) = \tilde w$ for some $\gamma\in\Gamma_\En$. Put
$$Y = \{\gamma\in\Gamma_\En : \gamma^{-1}\tilde w\in\eta(T_\Co)\}, \qquad v_\gamma \definedas \eta^{-1}\qty{\gamma^{-1}\tilde w}.$$
Then the @{term:def:injective-map/fibre} is the double-coset set
$$\Phi^{-1}\qty{[\tilde w]} = \Stab_{\Gamma_\En}(\tilde w)\,\backslash\, Y\, /\, \mathrm{Ext}(\widetilde\Orth^+(T_\Co)).$$
Both actions preserve $Y$. For $h\in\Stab_{\Gamma_\En}(\tilde w)$, $(h\gamma)^{-1}\tilde w = \gamma^{-1}h^{-1}\tilde w = \gamma^{-1}\tilde w$, so $v_{h\gamma} = v_\gamma$. For $\varphi\in\widetilde\Orth^+(T_\Co)$,
$$\qty{\gamma\,\mathrm{Ext}(\varphi)}^{-1}\tilde w = \mathrm{Ext}(\varphi)^{-1}\gamma^{-1}\tilde w = \mathrm{Ext}\qty{\varphi^{-1}}\eta(v_\gamma) = \eta\qty{\varphi^{-1}v_\gamma},$$
so $v_{\gamma \mathrm{Ext}(\varphi)} = \varphi^{-1}v_\gamma$.
Conversely, if $[v_\gamma] = [v_{\gamma'}]$, say $v_{\gamma'} = \varphi v_\gamma$, then $\gamma'^{-1}\tilde w = \eta(\varphi v_\gamma) = \mathrm{Ext}(\varphi)\gamma^{-1}\tilde w$, that is $\gamma \mathrm{Ext}(\varphi)^{-1}\gamma'^{-1}\in\Stab_{\Gamma_\En}(\tilde w)$, which gives $\gamma' \in \Stab_{\Gamma_\En}(\tilde w)\,\gamma\,\mathrm{Ext}(\widetilde\Orth^+(T_\Co))$. So the double cosets are exactly the classes over $[\tilde w]$, and the @{term:def:injective-map/fibre} is empty exactly when $Y$ is.

::: {.proposition #prop:cusp-map-separates-mod-two title="Separation of orbits modulo two"}

Let $v, v'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vectors of $T_\Co$. If $\eta(v)$ and $\eta(v')$ lie in the same $\Gamma_\En$-orbit, then $v\equiv v'\pmod{2T_\Co}$.
:::

::: {.proof}

Put $x = \eta(v)$ and $x' = \eta(v')$, which have @{term:def:lattice-divisibility/divisibility} $2$ in $\ten$ by @prop:cusp-map-not-onto, and let $\gamma\in\Gamma_\En$ with $\gamma x = x'$. The class
$$\bar x \definedas \tfrac12 x \bmod \ten \in A_\ten = \ten^\vee/\ten$$
is defined, and @{term:def:isotropic-subspace/isotropic} because $x^2 = 0$. Then $\gamma(x/2) = x'/2$, and $\gamma$ acts trivially on $A_\ten$ because $\Gamma_\En\subseteq\discriminantkernel{\ten}$, so $\bar x = \overline{x'}$, that is $\tfrac12(x - x')\in\ten$ and $x\equiv x'\pmod{2\ten}$. Since $\eta(T_\Co)$ is @{term:def:saturation/primitive} in $\ten$, $2\ten\intersect\eta(T_\Co) = 2\eta(T_\Co)$, so $v\equiv v'\pmod{2T_\Co}$.
:::

::: {.proposition #prop:cusp-map-injective title="Injectivity on orbits"}

The @{term:def:group-orbit/orbit} map $\Phi$ is @{term:def:injective-map/injective}: if $v, v'$ are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ and $\eta(v)$, $\eta(v')$ lie in one $\Gamma_\En$-orbit, then $v$ and $v'$ lie in one $\widetilde\Orth^+(T_\Co)$-orbit.
:::

::: {.proof}

By @prop:cusp-map-separates-mod-two, $v\equiv v'\pmod{2T_\Co}$, so $\tfrac12 v - \tfrac12 v'\in T_\Co$ and the classes $v^* = \tfrac12 v + T_\Co$ and $v'^*$ of @prop:coble-primitive-isotropic-classes are equal. By @thm:coble-zero-cusp-count, parts 1 and 2, the map $\widetilde\Orth^+(T_\Co) v\mapsto v^*$ is @{term:def:injective-map/injective}. Hence $\widetilde\Orth^+(T_\Co) v = \widetilde\Orth^+(T_\Co) v'$.
:::

::: {.proposition #prop:cusp-map-onto-criterion title="Stable Coble cusps over the divisibility-two Enriques lines"}

The @{term:conv:stable-subgroup/stable} cusp map $\Phi$ is a bijection onto the divisibility-$2$ cusps of $\bD(\ten)/\Gamma_\En$. Its composite with passage to the full Enriques quotient has a single @{term:def:codomain-of-a-map/image} point.
:::

::: {.proof}

By @prop:cusp-map-surjective-on-classes, $v\mapsto[\eta(v)/2]$ identifies the @{term:conv:stable-subgroup/stable} Coble line @{term:def:group-orbit/orbits} with the nonzero @{term:def:descent-class/isotropic-classes} of $A_{\ten}$. For the @{term:def:mm-integral-spinor-data} in $\Orth(\ten)$, @thm:sterk-line-fibres identifies the divisibility-$2$ line @{term:def:group-orbit/orbits} with the same classes. Passing to its positive subgroup $\Gamma_\En$ @{term:def:group-orbit/preserves} these line @{term:def:group-orbit/orbits} by @thm:enriques-spinor-orbit-agreement. In both @{term:def:lattice/lattices} $-\mathrm{id}$ @{term:def:group-orbit/preserves} the component of the @{term:def:hsd-period-domain/period-domain} and acts trivially on the exponent-two @{term:def:metric-dual/discriminant-group}, so the two @{term:def:saturation/primitive} generators of a line define the same @{term:conv:stable-subgroup/stable} @{term:def:group-orbit/orbit}. Under the two identifications $\Phi$ sends each divided class to the corresponding Enriques class. In the full @{term:def:group/group} the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of @{term:def:lattice-divisibility/divisibility} $2$ form one @{term:def:group-orbit/orbit} (see [@Ste91, Prop. 4.5]).

:::

::: {.proposition #prop:cusp-map-surjective-on-classes title="The divisibility-$2$ classes are exactly the classes of the image of $\Phi$"}

The classes of the vectors in the @{term:def:codomain-of-a-map/image} of $\Phi$ are exactly the $527$ nonzero @{term:def:descent-class/isotropic-classes} of $A_{\ten}$: $v\mapsto[\eta(v)/2]$ is a bijection from the $\widetilde\Orth^+(T_\Co)$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ onto them.
:::

::: {.proof}

The @{term:def:codomain-of-a-map/image} lies in the set. For @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in T_\Co$, $\eta(v)$ is @{term:def:saturation/primitive} of @{term:def:lattice-divisibility/divisibility} $2$ (@lem:divisibilityAlwaysTwoTco, @prop:cusp-map-not-onto), so $[\eta(v)/2]$ is defined, and it is @{term:def:isotropic-subspace/isotropic} because $v^2 = 0$. A class is $\Gamma_\En$-invariant, because $\Gamma_\En\subseteq\discriminantkernel{\ten}$ acts trivially on $A_\ten$, so $v\mapsto[\eta(v)/2]$ is well defined on @{term:def:group-orbit/orbits}.

The @{term:def:codomain-of-a-map/image} has $527$ elements. $\Phi$ is @{term:def:injective-map/injective} (@prop:cusp-map-injective) and its @{term:def:codomain-of-a-map/source} is the set of $527$ @{term:def:group-orbit/orbits} of $\widetilde\Orth^+(T_\Co)$ (@thm:coble-zero-cusp-count(2)).

*The class separates them.* If $[\eta(v)/2] = [\eta(v')/2]$ then $\eta(v)-\eta(v')\in 2\ten$, so $v\equiv v'\pmod{2T_\Co}$ by primitivity of $\eta$ (@lem:primitive_embedding_eta), that is the classes $v^* = [v/2]$ and $v'^*$ of @prop:coble-primitive-isotropic-classes agree; by @thm:coble-zero-cusp-count(1) $v$ and $v'$ then lie in one $\widetilde\Orth^+(T_\Co)$-orbit. So distinct @{term:def:codomain-of-a-map/source} @{term:def:group-orbit/orbits} give distinct classes, and the @{term:def:codomain-of-a-map/image} meets $527$ nonzero @{term:def:descent-class/isotropic-classes}.

*There are exactly $527$.* $|A_{\ten}| = 2^{10}$ because $\det\ten = 2^{10}$ (@lem:primitive_embedding_eta's @{term:def:lattice/lattice}) and the count of nonzero @{term:def:descent-class/isotropic-classes} of $A_{\ten}$ is $527$, exactly as for $T_\Co$; both counts are computed from the Gram matrices in `computations/reports/coble_658-image-census-probe-run.txt`, the $T_\Co$ count reproducing the $527$ of @thm:coble-zero-cusp-count(2).

Thus the @{term:def:codomain-of-a-map/image} realizes every nonzero @{term:def:discriminant/isotropic} @{term:def:lattice-discriminant-class/discriminant-class}.
:::

So $\Phi$ embeds the $527$ $0$-cusps of the @{term:conv:stable-subgroup/stable} quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ (@thm:coble-zero-cusp-count(2), one $0$-cusp per nonzero @{term:def:descent-class/isotropic-class}, the @{term:def:injective-map/fibre} over one class being a single @{term:def:group-orbit/orbit}, by @thm:coble-integral-lifting-fibre(1), (2)) into the set of $\Gamma_\En$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of @{term:def:lattice-divisibility/divisibility} $2$ in $\ten$. The @{term:def:group-orbit/orbit} of such a vector $\tilde w$ is in the @{term:def:codomain-of-a-map/image} exactly when some $\gamma\in\Gamma_\En$ carries $\tilde w$ into $\eta(T_\Co)=k^{\perp\ten}$, that is, when
$$\beta_\ten\qty{\tilde w,\ \gamma^{-1}k} = 0$$
for some $\gamma\in\Gamma_\En$: when $\tilde w$ is @{term:def:orthogonal-complement/orthogonal} to a $(-2)$-vector in the $\Gamma_\En$-orbit of $k$.
For example, by @lem:stable-orthogonal-not-transitive the @{term:def:isotropic-subspace/isotropic} generators $e'$ and $f'$ of the $U(2)$ summand lie in different $\widetilde\Orth^+(T_\Co)$-orbits, and $[\tilde e']\neq[\tilde f']$.

For the @{term:conv:stable-subgroup/stable} Enriques @{term:def:group/group}, the @{term:def:codomain-of-a-map/source} of the @{term:not:hyperbolic-polytope-setting/mirror} normalization is $\bD(T_\Co)/R_{\Gamma_\En}$, with $R_{\Gamma_\En}=\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-images). Passing to $F^K_\En$ identifies the divisibility-$2$ cusps in its @{term:def:codomain-of-a-map/image}. The two line @{term:def:group-orbit/orbits} in [@AEGS25, Fig. 3] belong to this full Enriques quotient.
